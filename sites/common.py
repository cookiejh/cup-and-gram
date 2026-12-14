"""Shared engine for the calculator sites in this folder.

Each site has its own build.py that creates a Site and calls site.add(...) for every page,
then site.finish(). Output goes to sites/<name>/public.
"""
import html, json, os, re, shutil
from theme import theme
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')
EXTRA_CSS = """
.result small{display:block;font-family:var(--sans);font-size:.75rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:6px}
.result em{font-style:normal;font-family:var(--sans);font-size:1rem;font-weight:500;color:var(--soft);margin-left:12px;letter-spacing:0}
.tools{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin:8px 0}
.tools a{display:block;padding:18px;background:var(--card);border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink);transition:border-color .15s}
.tools a:hover{border-color:var(--accent)}.tools b{display:block;font-family:var(--serif);font-weight:500;font-size:1.15rem;margin-bottom:4px}
.tools span{font-size:.88rem;color:var(--soft)}
ul.steps{padding-left:1.1em}ul.steps li{margin:.3em 0}
"""


def esc(s):
    return html.escape(str(s))


def fmt(x, nd=1):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return f"{x:.{nd}f}".rstrip("0").rstrip(".")


class Site:
    def __init__(self, folder, name, default_url, accent, accent_bg, logo_svg, nav, tagline):
        self.folder, self.name, self.tagline = folder, name, tagline
        self.url = os.environ.get("SITE_URL", default_url).rstrip("/")
        self.ads = os.environ.get("ADSENSE_CLIENT", "")
        self.out = os.path.join(HERE, folder, "public")
        # the dealt look of the redesign (sites/deals/<folder>.html); accent and accent_bg are kept for reference only
        self.fonts, root, self.head = theme(folder)
        self.css = open(os.path.join(HERE, "base.css"), encoding="utf-8").read().replace("__ROOT__", root) + EXTRA_CSS
        logo_svg = re.sub(r'stroke="#[0-9A-Fa-f]{6}"', 'style="stroke:var(--accent)"', logo_svg)
        self.logo, self.nav, self.urls = logo_svg, nav, []
        if os.path.exists(self.out):
            shutil.rmtree(self.out)
        os.makedirs(self.out)

    def add(self, path, title, desc, body, eyebrow=None, h1=None, lede=None, head=""):
        top = ""
        if h1:
            top = (f"<p class='eyebrow'>{esc(eyebrow or self.name)}</p><h1>{h1}</h1><div class='ticks'></div>"
                   + (f"<p class='lede'>{lede}</p>" if lede else ""))
        ads = (f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={self.ads}" crossorigin="anonymous"></script>'
               if self.ads else "")
        nav = "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in self.nav)
        doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{self.url}{path}">{ads}{head}
{self.head}{self.fonts}<style>{self.css}</style></head><body>
<header><div class="w"><a class="logo" href="/">{self.logo}{esc(self.name)}</a><nav>{nav}</nav></div></header>
<main class="w">{top}{body}</main>
<footer><div class="w">© {date.today().year} {esc(self.name)}. {esc(self.tagline)} Results are estimates; check product labels and local conditions.<br><a href="/about/">About</a> · <a href="/privacy/">Privacy</a></div></footer>
</body></html>"""
        full = os.path.join(self.out, path.strip("/"), "index.html") if path != "/" else os.path.join(self.out, "index.html")
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(doc)
        self.urls.append(path)

    def faq(self, pairs):
        data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
        return f'<script type="application/ld+json">{json.dumps(data)}</script>'

    def finish(self, about):
        self.add("/about/", f"About {self.name}", f"About {self.name}.", f"<p>{about}</p>", h1="About")
        self.add("/privacy/", "Privacy Policy", "Privacy policy.",
                 f"<p>{esc(self.name)} does not ask for or store personal information. All calculations run in your browser.</p>"
                 "<p>We may use third-party advertising, such as Google AdSense. Google and its partners use cookies to serve ads based on your visits "
                 "to this and other websites. You can opt out of personalized advertising at <a href='https://adssettings.google.com'>Google Ads Settings</a>.</p>",
                 h1="Privacy Policy")
        today = date.today().isoformat()
        sm = "".join(f"<url><loc>{self.url}{u}</loc><lastmod>{today}</lastmod></url>" for u in self.urls)
        open(os.path.join(self.out, "sitemap.xml"), "w").write(
            f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
        open(os.path.join(self.out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {self.url}/sitemap.xml\n")
        print(f"{self.name}: built {len(self.urls)} pages")


def field(id_, label, value, step="any", kind="number"):
    return f'<div><label for="{id_}">{label}</label><input id="{id_}" type="{kind}" step="{step}" value="{value}" oninput="calc()"></div>'


def select(id_, label, options, selected=None):
    opts = "".join(f'<option value="{esc(v)}"{" selected" if v == selected else ""}>{esc(t)}</option>' for v, t in options)
    return f'<div><label for="{id_}">{label}</label><select id="{id_}" onchange="calc()">{opts}</select></div>'


def card(rows_html, js):
    """rows_html: list of rows, each row a list of field html strings. js: body of calc() that sets #out innerHTML."""
    rows = "".join(f'<div class="row">{"".join(r)}</div>' if len(r) > 1 else r[0] for r in rows_html)
    return (f'<div class="card">{rows}<div class="result" id="out"></div></div>'
            f'<script>function v(id){{return parseFloat(document.getElementById(id).value)||0}}'
            f'function s(id){{return document.getElementById(id).value}}'
            f'function calc(){{const o=document.getElementById("out");{js}}}calc()</script>')


def table(head, rows):
    h = "".join(f"<th>{esc(x)}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><tr>{h}</tr>{b}</table>"


def links(items):
    return "<div class='grid'>" + "".join(f'<a href="{u}">{esc(t)}</a>' for t, u in items) + "</div>"


def tools(items):
    return "<div class='tools'>" + "".join(f'<a href="{u}"><b>{esc(t)}</b><span>{esc(d)}</span></a>' for t, d, u in items) + "</div>"
