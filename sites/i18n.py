"""Turns a finished English site into translated copies under /<lang>/.

How it works
- Every visible sentence of a built English page becomes a *segment* (a translation key). Inside a key, HTML tags become
  [[0]], [[1]] …, numbers become {0}, {1} …, and data names (ingredients, breeds …) become ⟨0⟩, ⟨1⟩ …, so one translation
  covers every page made from the same template. Data names are translated once, under keys "name:<English name>".
- Translations live in sites/i18n/<lang>.json as {"key": "translation"}. A translation must keep every placeholder.
- Display strings inside inline scripts (calculator output, data shown by JavaScript) are translated through the same keys.
- A language copy of a page is written only when every key on it has a translation, so readers never see a half-English page.
- `python3 sites/i18n.py todo <entities.json> <built site dir> …` writes sites/i18n/todo/<lang>.json listing missing keys.
"""
import html as _html, json, os, re, sys
from bs4 import BeautifulSoup, Comment, Doctype

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "i18n")
LANGS = ["ko", "ja", "fr", "pt", "pt-br", "es", "ru", "hi", "zh", "ar", "de"]
NAMES = {"en": "English", "ko": "한국어", "ja": "日本語", "fr": "Français", "pt": "Português", "pt-br": "Português (Brasil)",
         "es": "Español", "ru": "Русский", "hi": "हिन्दी", "zh": "中文", "ar": "العربية", "de": "Deutsch"}
HTML_LANG = {"pt-br": "pt-BR", "zh": "zh-Hans"}
COMMA_DECIMAL = {"fr", "pt", "pt-br", "es", "ru", "de"}
LOWER_LANGS = {"fr", "es", "pt", "pt-br", "ru"}
INLINE = {"a", "strong", "em", "b", "i", "span", "small", "sup", "sub", "br", "abbr", "time", "mark", "u", "s", "q", "cite", "wbr"}
SKIP = {"script", "style", "noscript", "svg", "template", "code", "pre"}
NUM = re.compile(r"\d+(?:[.,:]\d+)*")
LETTER = re.compile(r"[A-Za-z]")
PH = re.compile(r"\{\d+\}|\[\[\d+\]\]|⟨\d+⟩")
UNITS = re.compile(r"(?<![A-Za-z])(g|kg|oz|lb|ml|l|mm|cm|m|km|mi|ft|in|yd|mph|km/h|°F|°C|F|C|yd³|cu ft|sq ft)(?![A-Za-z])")
ATTRS = [("meta", "content", {"name": "description"}), ("meta", "content", {"property": "og:title"}),
         ("meta", "content", {"property": "og:description"}), ("img", "alt", {}), ("input", "placeholder", {}),
         ("*", "aria-label", {}), ("*", "title", {})]
JS_WORDS = {"cup", "cups", "tablespoon", "tablespoons", "teaspoon", "teaspoons", "of", "plants", "bags", "skeins", "tiles",
            "boxes", "gal", "gallon", "gallons", "exact", "per", "mile", "km", "kilometer", "half"}

ENT, ENT_RE, TMS = [], re.compile(r"(?!x)x"), {}


def set_entities(names):
    global ENT, ENT_RE
    ENT = sorted({n for n in names if n}, key=len, reverse=True)
    if ENT:
        alts = ENT + [n.lower() for n in ENT if n.lower() != n]
        ENT_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(n) for n in alts) + r")(?![\w-])")


def canon(v):
    return next((x for x in ENT if x == v or x.lower() == v), v)


class Seg:
    """One translatable piece: key plus what is needed to fill a translation back in."""
    __slots__ = ("key", "tags", "nums", "ents", "lead", "trail")

    def __init__(self, raw_html):
        self.tags, self.nums, self.ents, out = [], [], [], []
        stripped = raw_html.strip()
        self.lead = raw_html[:len(raw_html) - len(raw_html.lstrip())]
        self.trail = raw_html[len(raw_html.rstrip()):]
        for part in re.split(r"(<[^>]+>)", stripped):
            if part.startswith("<") and part.endswith(">"):
                out.append(f"[[{len(self.tags)}]]")
                self.tags.append(part)
                continue
            part = NUM.sub(lambda m: (self.nums.append(m.group(0)), "{" + str(len(self.nums) - 1) + "}")[1], part)
            part = ENT_RE.sub(lambda m: (self.ents.append(m.group(0)), "⟨" + str(len(self.ents) - 1) + "⟩")[1], part)
            out.append(part)
        self.key = re.sub(r"\s+", " ", "".join(out)).strip()

    def free(self):
        """No words of its own (only names, numbers, tags, unit symbols): nothing to translate."""
        rest = UNITS.sub(" ", PH.sub(" ", _html.unescape(self.key)))
        return not LETTER.search(rest)

    def needs(self):
        return ([] if self.free() else [self.key]) + ["name:" + canon(e) for e in self.ents]

    def render(self, lang):
        tm = TMS[lang]
        tr = self.key if self.free() else tm[self.key]

        def e(m):
            v = self.ents[int(m.group(1))]
            c = canon(v)
            t = tm.get("name:" + c, c)
            if v != c and lang in LOWER_LANGS and t[:1].isupper() and not t[1:2].isupper():
                t = t[:1].lower() + t[1:]
            return _html.escape(t, quote=False)

        def n(m):
            v = self.nums[int(m.group(1))]
            if lang in COMMA_DECIMAL and re.fullmatch(r"\d+\.\d+", v):
                v = v.replace(".", ",")
            return v
        tr = re.sub(r"⟨(\d+)⟩", e, tr)
        tr = re.sub(r"\{(\d+)\}", n, tr)
        tr = re.sub(r"\[\[(\d+)\]\]", lambda m: self.tags[int(m.group(1))], tr)
        return self.lead + tr + self.trail


def valid(key, tr):
    return sorted(PH.findall(key)) == sorted(PH.findall(tr))


def text_units(soup):
    """Yield (kind, node, Seg). kind 'html': an element whose innerHTML is one segment; 'text': a single text node."""
    seen = set()
    for t in list(soup.find_all(string=True)):
        if isinstance(t, (Comment, Doctype)) or not LETTER.search(t) or t.parent is None:
            continue
        if any(p.name in SKIP for p in t.parents if p.name):
            continue
        host = t.parent
        while host.name in INLINE and host.parent is not None and host.parent.name not in ("body", "[document]"):
            host = host.parent
        if any(getattr(d, "name", None) and d.name not in INLINE for d in host.descendants):
            yield "text", t, Seg(_html.escape(str(t), quote=False))
        elif id(host) not in seen:
            seen.add(id(host))
            yield "html", host, Seg(host.decode_contents())


def attr_units(soup):
    for tag, attr, match in ATTRS:
        for el in soup.find_all(None if tag == "*" else tag, attrs=match):
            v = el.get(attr)
            if isinstance(v, str) and LETTER.search(v):
                yield el, attr, Seg(_html.escape(v, quote=False))


def jsonld_strings(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("name", "text", "description", "headline") and isinstance(v, str) and LETTER.search(v):
                yield obj, k
            else:
                yield from jsonld_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from jsonld_strings(v)


JS_LIT = re.compile(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'')


def js_literals(code):
    """Display strings in an inline script. Strings compared with ==/=== or used as code are left alone."""
    for m in JS_LIT.finditer(code):
        raw = m.group(1) if m.group(1) is not None else m.group(2)
        around = code[max(0, m.start() - 4):m.start()] + "|" + code[m.end():m.end() + 4]
        if "==" in around or code[max(0, m.start() - 5):m.start()].endswith("case "):
            continue
        try:
            val = json.loads('"' + raw.replace("\\'", "'") + '"')
        except Exception:
            continue
        core = val.strip()
        if not LETTER.search(core):
            continue
        if re.fullmatch(r"[\w\-.#:/]+", core) and core.lower() not in JS_WORDS and not (core[:1].isupper() and core.isalpha()):
            continue
        if re.search(r"(^|\s)(function|return|const|let|var)\s|[{};]|=>|\.js$|^https?:|^assets/|^[\[.#]", core):
            continue
        yield m, val


def js_seg(val):
    return Seg(val)


# ---------- keys a page needs ----------
def page_needs(doc):
    soup = BeautifulSoup(doc, "lxml")
    need = set()
    for _, _, sg in text_units(soup):
        need |= set(sg.needs())
    for _, _, sg in attr_units(soup):
        need |= set(sg.needs())
    for sc in soup.find_all("script"):
        if sc.get("type") == "application/ld+json":
            try:
                data = json.loads(sc.string)
            except Exception:
                continue
            for o, k in jsonld_strings(data):
                need |= set(Seg(_html.escape(o[k], quote=False)).needs())
        elif not sc.get("src") and sc.string:
            for _, val in js_literals(sc.string):
                need |= set(js_seg(val).needs())
    return need


def load(lang):
    p = os.path.join(DIR, f"{lang}.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


# ---------- rendering ----------
def lang_href(href, lang, exists):
    if not href.startswith("/") or href.startswith("//"):
        return href
    path = href.split("#")[0].split("?")[0]
    return f"/{lang}{href}" if path in exists else href


SWITCH_CSS = (".lang-switch{position:fixed;right:14px;bottom:14px;z-index:9999;font:500 13px/1 system-ui,sans-serif}"
              "[dir=rtl] .lang-switch{right:auto;left:14px}"
              ".lang-switch select{appearance:auto;-webkit-appearance:auto;padding:8px 10px;border-radius:999px;border:1px solid rgba(0,0,0,.2);"
              "background:#fff;color:#222;box-shadow:0 4px 14px rgba(0,0,0,.12);font:inherit;width:auto;max-width:none}"
              ":lang(ko) body{word-break:keep-all;overflow-wrap:break-word}"
              "[dir=rtl] .result,[dir=rtl] #cg-out{direction:ltr;text-align:right}[dir=rtl] td,[dir=rtl] th{unicode-bidi:plaintext}")


def switcher(current, alts):
    opts = "".join(f'<option value="{u}"{" selected" if l == current else ""}>{NAMES[l]}</option>' for l, u in alts)
    return (f'<div class="lang-switch"><label style="position:absolute;left:-9999px" for="lang-pick">Language</label>'
            f'<select id="lang-pick" onchange="try{{localStorage.setItem(\'lang-choice\',\'1\')}}catch(e){{}};location.href=this.value">{opts}</select></div>')


def auto_script(alts):
    """English pages only: send readers whose browser language has a translated copy there, unless they picked a language.
    Crawlers browse in English, so search engines keep indexing the English page and find the others through hreflang."""
    m = json.dumps({l: u for l, u in alts if l != "en"})
    return ("<script>(function(){try{if(localStorage.getItem('lang-choice'))return}catch(e){}var M=" + m + ";"
            "var L=navigator.languages||[navigator.language||''];for(var i=0;i<L.length;i++){var c=(L[i]||'').toLowerCase(),"
            "k=c=='pt-br'?'pt-br':c.split('-')[0];if(k=='en')return;if(M[k]){location.replace(M[k]+location.hash);return}}})()</script>")


def translate_doc(doc, lang, exists):
    soup = BeautifulSoup(doc, "lxml")
    for kind, node, sg in list(text_units(soup)):
        tr = sg.render(lang)
        if kind == "html":
            node.clear()
            node.append(BeautifulSoup(tr, "html.parser"))
        else:
            node.replace_with(_html.unescape(tr))
    for el, attr, sg in list(attr_units(soup)):
        el[attr] = _html.unescape(sg.render(lang))
    for sc in soup.find_all("script"):
        if sc.get("type") == "application/ld+json":
            data = json.loads(sc.string)
            for o, k in jsonld_strings(data):
                o[k] = _html.unescape(Seg(_html.escape(o[k], quote=False)).render(lang))
            txt = json.dumps(data, ensure_ascii=False)
            txt = re.sub(r'"(https://[^"/]+)(/[^"]*)"', lambda m: f'"{m.group(1)}{lang_href(m.group(2), lang, exists)}"', txt)
            sc.string = txt
        elif not sc.get("src") and sc.string:
            code, out, last = sc.string, [], 0
            for m, val in js_literals(code):
                out += [code[last:m.start()], json.dumps(js_seg(val).render(lang), ensure_ascii=False).replace("</", "<\\/")]
                last = m.end()
            sc.string = "".join(out) + code[last:]
    for a in soup.find_all("a", href=True):
        a["href"] = lang_href(a["href"], lang, exists)
    for el in soup.find_all(["img", "script", "link", "source"]):
        for at in ("src", "srcset", "href"):
            v = el.get(at)
            if isinstance(v, str) and v and not re.match(r"^(https?:|/|#|data:)", v):
                el[at] = re.sub(r"(^|,\s*)(?!https?:|/)(\S+)", lambda m: m.group(1) + "/" + m.group(2), v)
    soup.html["lang"] = HTML_LANG.get(lang, lang)
    if lang == "ar":
        soup.html["dir"] = "rtl"
    return soup


def page_file(out, u, lang=None):
    base = os.path.join(out, lang) if lang else out
    return os.path.join(base, u.strip("/"), "index.html") if u != "/" else os.path.join(base, "index.html")


def localize(out, site_url, urls, entities=()):
    """Write translated copies of every fully translated page and add hreflang links. Returns the new URLs."""
    set_entities(entities)
    for l in LANGS:
        TMS[l] = load(l)
    pages = {u: open(page_file(out, u), encoding="utf-8").read() for u in urls if os.path.exists(page_file(out, u))}
    needs = {u: page_needs(d) for u, d in pages.items()}

    def good(l, k):
        tm = TMS[l]
        return k in tm and (k.startswith("name:") or valid(k, tm[k]))
    ok = {l: {u for u in pages if all(good(l, k) for k in needs[u])} for l in LANGS}
    new = []
    for u, doc in pages.items():
        rel = [("en", u)] + [(l, f"/{l}{u}") for l in LANGS if u in ok[l]]
        if len(rel) == 1:
            continue
        links = "".join(f'<link rel="alternate" hreflang="{HTML_LANG.get(l, l)}" href="{site_url}{p}">' for l, p in rel)
        links += f'<link rel="alternate" hreflang="x-default" href="{site_url}{u}"><style>{SWITCH_CSS}</style>'
        en = doc.replace("</head>", links + auto_script(rel) + "</head>", 1).replace("</body>", switcher("en", rel) + "</body>", 1)
        open(page_file(out, u), "w", encoding="utf-8").write(en)
        for l in LANGS:
            if u not in ok[l]:
                continue
            soup = translate_doc(doc, l, ok[l])
            for c in soup.find_all("link", rel="canonical"):
                c["href"] = f"{site_url}/{l}{u}"
            for mt in soup.find_all("meta", property="og:url"):
                mt["content"] = f"{site_url}/{l}{u}"
            txt = str(soup)
            if not txt.lstrip().lower().startswith("<!doctype"):
                txt = "<!DOCTYPE html>\n" + txt
            txt = txt.replace("</head>", links + "</head>", 1).replace("</body>", switcher(l, rel) + "</body>", 1)
            dst = page_file(out, u, l)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            open(dst, "w", encoding="utf-8").write(txt)
            new.append(f"/{l}{u}")
    # what is still untranslated, for whoever fills in sites/i18n/<lang>.json next
    allneed = set().union(*needs.values()) if needs else set()
    tdir = os.path.join(DIR, "todo", site_url.split("//")[1].split(".")[0])
    os.makedirs(tdir, exist_ok=True)
    for l in LANGS:
        miss = sorted(k for k in allneed if not good(l, k))
        json.dump(miss, open(os.path.join(tdir, f"{l}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"  i18n: {len(new)} translated pages ({' '.join(f'{l}:{len(ok[l])}' for l in LANGS)}); "
          f"missing keys: {max(len([k for k in allneed if not good(l, k)]) for l in LANGS)} (see {os.path.relpath(tdir, HERE)})")
    return new


def todo(outs, entities=()):
    set_entities(entities)
    need = set()
    for out in outs:
        for root, dirs, files in os.walk(out):
            rel = os.path.relpath(root, out).split(os.sep)
            if rel[0] in LANGS or "assets" in rel:
                dirs[:] = []
                continue
            if "index.html" in files:
                need |= page_needs(open(os.path.join(root, "index.html"), encoding="utf-8").read())
    os.makedirs(os.path.join(DIR, "todo"), exist_ok=True)
    for l in LANGS:
        tm = load(l)
        miss = sorted(k for k in need if k not in tm or (not k.startswith("name:") and not valid(k, tm[k])))
        json.dump(miss, open(os.path.join(DIR, "todo", f"{l}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print(l, len(miss), "missing")
    return need


if __name__ == "__main__" and sys.argv[1:2] == ["todo"]:
    todo(sys.argv[3:], json.load(open(sys.argv[2])))
