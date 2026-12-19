"""Shared engine for the calculator sites in this folder.

Each site has its own build.py that creates a Site and calls site.add(...) for every page,
then site.finish(). Output goes to sites/<name>/public.
"""
import html, json, os, re, shutil
from theme import theme
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

# All seven sites, for the About page's "more free calculators" list and IndexNow.
SISTERS = [("Cup & Gram", "https://cup-and-gram.pages.dev", "Cups to grams and kitchen conversions"),
           ("Room Math", "https://roommath.pages.dev", "Paint, tile, flooring and concrete calculators"),
           ("Paw Math", "https://pawmath-clg.pages.dev", "Dog and cat age and food calculators"),
           ("Yarn & Yard", "https://yarnandyard.pages.dev", "Yarn, needle and fabric calculators"),
           ("Pace Math", "https://pacemath.pages.dev", "Running pace and finish time calculators"),
           ("Garden Math", "https://gardenmath.pages.dev", "Raised bed soil and plant spacing calculators"),
           ("Brew Ratio", "https://brewratio-97c.pages.dev", "Coffee to water ratio calculators")]
INDEXNOW_KEY = "6f1c2b8e4d7a49e5b3c0f9a2d8e71c54"


def short_title(t, limit=65):
    """Keep titles inside what search results show: drop a trailing '& …' part, then the part after ' – '."""
    if len(t) > limit and " – " in t and " & " in t.split(" – ")[-1]:
        head, tail = t.rsplit(" – ", 1)
        t = head + " – " + tail.split(" & ")[0]
    if len(t) > limit and " – " in t:
        t = t.split(" – ")[0]
    return t


def seo_head(site_name, url, path, title, desc, crumbs=None):
    """Open Graph, Twitter and breadcrumb tags shared by every page."""
    full = url + path
    tags = (f'<meta name="robots" content="index,follow,max-image-preview:large">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="{html.escape(site_name)}">'
            f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'<meta property="og:url" content="{full}"><meta property="og:image" content="{url}/share.jpg">'
            f'<meta name="twitter:card" content="summary_large_image">')
    if path != "/":
        items = [("Home", url + "/")] + (crumbs or []) + [(title.split(" – ")[0].split(": ")[0], full)]
        data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}
        tags += f'<script type="application/ld+json">{json.dumps(data)}</script>'
    return tags


def indexnow(site_url, out, urls):
    """On a Cloudflare production build, tell Bing and other IndexNow engines about pages that are new since the live sitemap."""
    open(os.path.join(out, f"{INDEXNOW_KEY}.txt"), "w").write(INDEXNOW_KEY)
    if os.environ.get("CF_PAGES_BRANCH") != "main":
        return
    import urllib.request
    try:
        live = urllib.request.urlopen(site_url + "/sitemap.xml", timeout=10).read().decode()
        old = set(re.findall(r"<loc>([^<]+)</loc>", live))
    except Exception:
        old = set()
    new = [site_url + u for u in urls if site_url + u not in old]
    if not new:
        return
    body = json.dumps({"host": site_url.split("//")[1], "key": INDEXNOW_KEY, "keyLocation": f"{site_url}/{INDEXNOW_KEY}.txt",
                       "urlList": new[:10000]}).encode()
    try:
        req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        print("IndexNow:", urllib.request.urlopen(req, timeout=15).status, len(new), "urls")
    except Exception as e:
        print("IndexNow skipped:", e)


HEADERS = """https://:version.:project.pages.dev/*
  X-Robots-Tag: noindex
"""


def sitemap_and_robots(out, url, urls):
    sm = "".join(f"<url><loc>{url}{u}</loc></url>" for u in urls)
    open(os.path.join(out, "sitemap.xml"), "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {url}/sitemap.xml\n")
    open(os.path.join(out, "_headers"), "w").write(HEADERS)


def qa(pairs):
    """A visible FAQ section plus matching FAQPage data, so the structured data always matches what readers see."""
    body = "".join(f"<h3>{html.escape(q)}</h3><p>{a}</p>" for q, a in pairs)
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in pairs]}
    return f'<section class="faq"><h2>Questions</h2>{body}</section><script type="application/ld+json">{json.dumps(data)}</script>'
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')
EXTRA_CSS = """
.result small{display:block;font-family:var(--sans);font-size:.75rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:6px}
.result em{font-style:normal;font-family:var(--sans);font-size:1rem;font-weight:500;color:var(--soft);margin-left:12px;letter-spacing:0}
.tools{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin:8px 0}
.tools a{display:block;padding:18px;background:var(--card);border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink);transition:border-color .15s}
.tools a:hover{border-color:var(--accent)}.tools b{display:block;font-family:var(--serif);font-weight:500;font-size:1.15rem;margin-bottom:4px}
.tools span{font-size:.88rem;color:var(--soft)}
.faq h3{font-family:var(--serif);font-weight:500;font-size:1.12rem;margin:1.4em 0 .35em}.faq p{color:var(--ink)}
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

    def add(self, path, title, desc, body, eyebrow=None, h1=None, lede=None, head="", crumbs=None, in_sitemap=True):
        title = short_title(title)
        head = ("" if "noindex" in head else seo_head(self.name, self.url, path, title, desc, crumbs)) + head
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
        if in_sitemap:
            self.urls.append(path)

    def faq(self, pairs):
        data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
        return f'<script type="application/ld+json">{json.dumps(data)}</script>'

    def finish(self, about):
        others = "".join(f'<li><a href="{u}/">{html.escape(n)}</a> – {html.escape(d)}</li>' for n, u, d in SISTERS if n != self.name)
        self.add("/about/", f"About {self.name} – Free {self.tagline.replace('Free ', '').rstrip('.')}",
                 f"{self.name} is a free, ad-supported set of {self.tagline.replace('Free ', '').rstrip('.')}. How the numbers are worked out and who makes them.",
                 f"<p>{about}</p><p>Every calculator runs in your browser, so nothing you type is sent anywhere. The figures come from the standard formulas and "
                 "widely published reference values described on each page. If you spot a mistake, the page is updated as soon as it is checked.</p>"
                 f"<h2>More free calculators</h2><ul class='steps'>{others}</ul>", h1="About")
        self.add("/privacy/", f"Privacy Policy – {self.name}", f"How {self.name} handles privacy: no accounts, no personal data, calculations run in your browser.",
                 f"<p>{esc(self.name)} does not ask for or store personal information. All calculations run in your browser.</p>"
                 "<p>We may use third-party advertising, such as Google AdSense. Google and its partners use cookies to serve ads based on your visits "
                 "to this and other websites. You can opt out of personalized advertising at <a href='https://adssettings.google.com'>Google Ads Settings</a>.</p>",
                 h1="Privacy Policy")
        self.add("/404/", f"Page not found – {self.name}", f"This page does not exist on {self.name}.",
                 "<p>That page could not be found. It may have moved.</p><p><a href='/'>Go to the home page</a> to find every calculator.</p>",
                 h1="Page not found", head='<meta name="robots" content="noindex">', in_sitemap=False)
        os.replace(os.path.join(self.out, "404", "index.html"), os.path.join(self.out, "404.html"))
        os.rmdir(os.path.join(self.out, "404"))
        from i18n import localize  # translated copies under /<lang>/ for every fully translated page
        self.urls += localize(self.out, self.url, self.urls, getattr(self, "entities", ()))
        sitemap_and_robots(self.out, self.url, self.urls)
        indexnow(self.url, self.out, self.urls)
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
