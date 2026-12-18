"""Home page shell shared by the four calculator sites.

Each site's build.py writes its own sections and calls write_home(...). The shell adds the head,
the dealt nav, the footer.closing, the kit's scripts, and copies the design kit (sites/kit/assets)
and the site's own files (static/<site>/) into the build folder.
"""
import html, os, shutil
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KIT = os.path.join(HERE, "kit")

ARROW = ('<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/>'
         '<path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>')
CHEV = ('<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" '
        'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
TOGGLE = ('<button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 18 18" '
          'aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>')

# The calculators' own window, drawn as live HTML (page CSS: it only styles what sits inside a visual).
TOOL_CSS = """
.tw{background:#fff;color:#1d1b18;border-radius:var(--r-lg);box-shadow:0 0 0 1px color-mix(in oklab,var(--ink) 12%,transparent),0 24px 60px -30px rgb(0 0 0/.4);overflow:hidden;font:400 15px/1.45 var(--font-text);text-align:left}
.tw__bar{display:flex;align-items:center;gap:10px;height:44px;padding:0 16px;border-bottom:1px solid #ece8e1;font-size:13px;color:#5f5a52}
.tw__bar b{font-weight:500;color:#1d1b18}.tw__bar .sp{flex:1}
.tw__dots{display:flex;gap:6px}.tw__dots i{width:10px;height:10px;border-radius:50%;background:#dedad3}
.tw__body{display:grid;grid-template-columns:184px minmax(0,1fr);min-height:0}
.tw__side{display:grid;align-content:start;gap:2px;padding:14px 10px;border-right:1px solid #ece8e1;font-size:13px;color:#5f5a52}
.tw__side span{display:flex;align-items:center;gap:8px;height:32px;padding:0 10px;border-radius:8px}
.tw__side span.on{background:#f3f0ea;color:#1d1b18;font-weight:500}
.tw__side i{width:12px;height:12px;border-radius:3px;background:currentColor;opacity:.35}
.tw__main{padding:18px 20px;display:grid;align-content:start;gap:14px;min-width:0}
.tw__head{display:flex;justify-content:space-between;align-items:center;gap:12px}
.tw__head h4{margin:0;font:500 16px/1.2 var(--font-text);color:#1d1b18}
.tw__chip{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:99px;background:#f3f0ea;font-size:13px;color:#4a463f;white-space:nowrap}
.tw__chip--on{background:var(--action);color:var(--action-ink)}
.tw__rows{display:grid;border-top:1px solid #ece8e1}
.tw__row{display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:14px;padding:10px 2px;border-bottom:1px solid #ece8e1;font-size:14px}
.tw__row b{font-weight:500}.tw__row small{display:block;color:#6b665e;font-size:13px}
.tw__num{font-family:var(--font-mono);font-size:13px;color:#1d1b18;font-variant-numeric:tabular-nums;white-space:nowrap}
.tw__note{background:#fff;color:#1d1b18;border-radius:var(--r-md);box-shadow:0 0 0 1px rgb(0 0 0/.08),0 18px 40px -20px rgb(0 0 0/.45);padding:16px 18px;display:grid;gap:10px;font:400 14px/1.4 var(--font-text)}
.tw__note h5{margin:0;font:500 15px/1.2 var(--font-text);display:flex;justify-content:space-between;gap:10px;align-items:center}
.tw__line{display:flex;gap:10px;align-items:baseline}.tw__line i{font-style:normal;color:var(--action);font-weight:500}
.tw__big{font:var(--display-weight) 32px/1 var(--font-display);letter-spacing:-.02em;color:#1d1b18;font-variant-numeric:tabular-nums}
.tw__big small{font:400 15px/1.4 var(--font-text);color:#6b665e;margin-left:8px;letter-spacing:0}
.links-grid a span{min-width:6ch;text-align:right}
.panel>.tw__note .tw__line{justify-content:space-between}.panel>.tw__note .tw__line span{color:#6b665e}
/* the questions' side column: its words, then a result card on a panel */
.faq__side{display:flex;flex-direction:column;gap:var(--s-6)}.faq__panel{--p-h:220px;flex:none}
@media (max-width:1023px){.faq__panel{--p-h:240px}}@media (max-width:639px){#faq{--hm:2}#faq>.wrap.grid{display:flex;flex-direction:column;gap:var(--s-6)}.faq__side{display:contents}.faq{order:2}.faq__panel{order:3;--p-h:260px;flex:1 1 auto}}
/* a second fragment for cards: a short list of results */
.tw__list{background:#fff;color:#1d1b18;border-radius:var(--r-md);box-shadow:0 0 0 1px rgb(0 0 0/.08),0 18px 40px -20px rgb(0 0 0/.45);padding:4px 18px;display:grid;font:400 14px/1.4 var(--font-text)}
.tw__list>div{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid #ece8e1}.tw__list>div:last-child{border-bottom:0}
.tw__list span{color:#4a463f}.tw__list b{font-weight:500;font-variant-numeric:tabular-nums}
.panel>.tw__list{position:absolute;left:var(--ax,32px);right:var(--ax,32px);top:var(--ay,32px)}
.panel--low>.tw__note{top:auto;bottom:28px}
.close__word{line-height:1;padding-top:.1em}
@media (max-width:639px){.calc__out output{font-size:30px}.footer__legal{flex-direction:column;align-items:flex-start;gap:4px}.footer__legal>span{display:flex;flex-wrap:wrap;align-items:center;column-gap:20px}}
/* small phones: the nav keeps the logo and the menu button; the long close button wraps */
@media (max-width:379px){html .nav:not(.is-open) .nav__actions{display:none}.close--type .btn{font-size:20px;white-space:normal;height:auto;min-height:64px;padding-block:14px;text-align:left}}
.footer__legal{flex-wrap:wrap;row-gap:8px}.footer__legal>span{display:inline-flex;flex-wrap:wrap;align-items:center;column-gap:20px}
@media (max-width:639px){.hero__art .tw__row small{display:none}}
/* the live calculator in the app frame */
.calc{display:grid;gap:18px;padding:24px 28px;align-content:start;background:#fff;color:#1d1b18;font:400 16px/1.5 var(--font-text)}
.calc__fields{display:grid;grid-template-columns:repeat(var(--cols,3),minmax(0,1fr));gap:12px}
.calc label{display:grid;gap:6px;font-size:14px;font-weight:500;color:#4a463f}
.calc input,.calc select{font:inherit;font-size:16px;height:48px;padding:0 12px;border:1px solid #d9d4cb;border-radius:var(--r-sm);background:#fff;color:#1d1b18;width:100%;min-width:0}
.calc input:focus-visible,.calc select:focus-visible{outline:2px solid var(--action);outline-offset:1px}
.calc__out{display:grid;gap:4px;padding:18px 0 4px;border-top:1px solid #ece8e1}
.calc__out span{font-size:14px;color:#4a463f}
.calc__out output{font:var(--display-weight) 34px/1.1 var(--font-display);letter-spacing:-.03em;color:#1d1b18;font-variant-numeric:tabular-nums}
.calc__out output em{font:400 18px/1.4 var(--font-text);font-style:normal;color:#6b665e;margin-left:10px;letter-spacing:0}
.calc table{width:100%;border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}
.calc th{font-weight:500;color:#6b665e;text-align:left;padding:0 0 8px;border-bottom:1px solid #d9d4cb}
.calc td{padding:9px 0;border-bottom:1px solid #ece8e1}.calc th+th,.calc td+td{text-align:right}
.pick{display:grid;align-content:start;background:#fff;color:#1d1b18}
.pick__head{display:flex;justify-content:space-between;align-items:center;height:48px;padding:0 16px;border-bottom:1px solid #ece8e1;font-size:13px;color:#6b665e}
.pick__head b{font-weight:500;color:#1d1b18;font-size:14px}
.pick button{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:12px;align-items:center;width:100%;min-height:48px;padding:8px 16px;border:0;border-bottom:1px solid #ece8e1;background:none;font:inherit;font-size:15px;color:#1d1b18;text-align:left;cursor:pointer}
.pick button:hover{background:#f7f5f0}.pick button[aria-pressed="true"]{background:#f3f0ea;box-shadow:inset 3px 0 0 var(--action)}
.pick button small{font-family:var(--font-mono);font-size:13px;color:#4a463f;font-variant-numeric:tabular-nums}
.app.ui{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);margin-top:var(--s-7);background:#fff;border:1px solid color-mix(in oklab,var(--ink) 14%,transparent);border-radius:var(--r-lg);box-shadow:0 30px 70px -40px rgb(0 0 0/.45);overflow:hidden}
.app>.app__pane{position:relative;min-width:0;min-height:0;overflow:hidden}.app>.app__pane--list>.pick{position:absolute;inset:0;overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin}
.app>.app__pane+.app__pane{border-left:1px solid #ece8e1}
@media (max-width:1023px){.app.ui{grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr)}.app>.app__pane--list{height:252px}
 .app>.app__pane+.app__pane{border-left:0;border-top:1px solid #ece8e1}}
@media (max-width:639px){.app.ui{grid-template-rows:minmax(0,1fr)}.app>.app__pane--list{display:none}.app>.app__pane+.app__pane{border-top:0}
 .calc{padding:18px}.calc__fields{grid-template-columns:repeat(2,minmax(0,1fr))}.calc__fields>:first-child{grid-column:1/-1}}
/* small result cards on the tool cards' panels */
.rows__name small{display:block;margin-top:2px;font-weight:400;font-size:var(--t-small,14px);color:var(--muted)}
.panel>.tw__note{position:absolute;left:var(--ax,32px);right:var(--ax,32px);top:var(--ay,40px)}
.links-grid{display:grid;grid-template-columns:repeat(var(--lc,3),minmax(0,1fr));column-gap:var(--s-5)}
.links-grid a{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:48px;border-bottom:1px solid var(--line);color:inherit;text-decoration:none;font-size:16px}
.links-grid a span{font-family:var(--font-mono);font-size:14px;color:var(--muted);font-variant-numeric:tabular-nums}
@media (max-width:1023px){.links-grid{--lc:2}}@media (max-width:639px){.links-grid{--lc:1}}
"""


def esc(s):
    return html.escape(str(s))


def nav_mega(name, mark_html, items, menu, primary):
    """items: [(word, href)], the first opens `menu` (html of the panel's grid)."""
    links = []
    for k, (w, h) in enumerate(items):
        if k == 0 and menu:
            links.append(f'<div class="nav__item"><a class="nav__link" href="{h}">{esc(w)} {CHEV}</a>'
                         f'<div class="nav__menu"><div class="wrap grid">{menu}</div></div></div>')
        else:
            links.append(f'<div class="nav__item"><a class="nav__link" href="{h}">{esc(w)}</a></div>')
    return (f'<header class="nav"><div class="wrap nav__bar"><a class="skip-link" href="#top">Skip to content</a>'
            f'<a class="nav__logo" href="#top">{mark_html}{esc(name)}</a>'
            f'<nav class="nav__links" aria-label="Main">{"".join(links)}</nav>'
            f'<div class="nav__actions"><a class="btn btn--primary" href="{primary[1]}">{esc(primary[0])}</a></div>{TOGGLE}</div></header>')


def footer_closing(cls, close_html, name, mark_html, lede, cols, credits):
    colh = "".join(f'<div class="span-2 footer__col"><h3>{esc(t)}</h3><ul>'
                   + "".join(f'<li><a href="{h}">{esc(l)}</a></li>' for l, h in links) + "</ul></div>" for t, links in cols)
    cred = f' &nbsp; {credits}' if credits else ""
    return (f'<footer class="{cls}" id="contact" aria-labelledby="close-h"><div class="wrap">{close_html}'
            f'<div class="closing__links"><div class="grid"><div class="span-4 stack-4"><a class="nav__logo" href="#top">{mark_html}{esc(name)}</a>'
            f'<p class="footer__lede">{esc(lede)}</p></div>{colh}</div>'
            f'<div class="footer__legal"><span><span>&copy; {date.today().year} {esc(name)}</span><a href="/privacy/">Privacy</a><a href="/about/">About</a></span>'
            f'<div class="socials"></div><span>{cred}</span></div></div></div></footer>')


def close_type(h2, line, action):
    return (f'<div class="closing__cta close--type"><div class="section-head"><h2 id="close-h">{esc(h2)}</h2><p>{esc(line)}</p></div>'
            f'<a class="btn btn--primary btn--xl btn--wide" href="{action[1]}">{esc(action[0])}{ARROW}</a></div>')


def close_word(h2, line, action, name):
    return (f'<div class="closing__cta close--word"><div class="section-head--split"><div><h2 id="close-h">{esc(h2)}</h2>'
            f'<p class="t-lead">{esc(line)}</p></div><a class="btn btn--primary" href="{action[1]}">{esc(action[0])}{ARROW}</a></div>'
            f'<p class="close__word" aria-hidden="true">{esc(name)}</p></div>')


def rlist(rows):
    """a short list of results, the second card fragment"""
    return '<div class="tw__list" aria-hidden="true">' + "".join(f'<div><span>{k}</span><b>{v}</b></div>' for k, v in rows) + '</div>'


def faq(qas, lede, link, visual=""):
    """The questions: the h2, its line and a small result card on a panel on span-5, the answers on span-6 start-7."""
    items = "".join(f'<div class="faq__item"><h3>{esc(q)}</h3><p>{a}</p></div>' for q, a in qas)
    vis = f'<div class="panel faq__panel" data-ui="">{visual}</div>' if visual else ""
    return (f'<section class="section" id="faq" aria-labelledby="faq-h"><div class="wrap grid">'
            f'<div class="span-5 faq__side"><div class="stack-4"><h2 id="faq-h">Questions</h2><p>{esc(lede)}</p>{link}</div>{vis}</div>'
            f'<div class="faq span-6 start-7">{items}</div></div></section>')


def website_ld(title, desc, url):
    import json
    name = title.split(" – ")[0].split(":")[0]
    return json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": name, "url": url + "/", "description": desc})


def write_home(out, static, *, lang="en", radius, buttons, ground=None, title, desc, url, css_block, moments=(), page_css="",
               deal_comment, nav, main, footer, ads="", head_extra=""):
    gattr = f' data-ground="{ground}"' if ground else ""
    mo = ""
    if moments:
        mo = ("<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>"
              '<link rel="modulepreload" href="assets/moments/moments.js"><link rel="modulepreload" href="assets/moments/lib.js">'
              + "".join(f'<link rel="modulepreload" href="assets/moments/{m}/moment.js">' for m in moments))
    theme = css_block.split("--p-bg:")[1].split(";")[0].strip()
    doc = f"""<!doctype html>
<html lang="{lang}" data-type="software" data-radius="{radius}" data-buttons="{buttons}"{gattr} data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{url}/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{url}/">
<meta name="robots" content="index,follow,max-image-preview:large">
<script type="application/ld+json">{website_ld(title, desc, url)}</script>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="{theme}">
<link rel="canonical" href="{url}/">
<meta name="site-kind" content="software">
<meta name="page-type" content="software">{ads}
{css_block}
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script src="assets/backgrounds/backgrounds.js"></script>
{mo}{head_extra}
<style>{TOOL_CSS}{page_css}</style>
</head>
<body>
<!-- {deal_comment} -->
{nav}
<main id="top">
{main}
</main>
{footer}
<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
</body>
</html>
"""
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)
    shutil.copytree(os.path.join(KIT, "assets"), os.path.join(out, "assets"), dirs_exist_ok=True)
    if os.path.isdir(static):
        for name in os.listdir(static):
            if name.startswith("."):
                continue
            src = os.path.join(static, name)
            if os.path.isdir(src):
                shutil.copytree(src, os.path.join(out, name), dirs_exist_ok=True,
                                ignore=shutil.ignore_patterns(".*"))
            else:
                shutil.copy(src, os.path.join(out, name))


def img(file, alt, w, h, cls="", lazy=True, sizes="(max-width: 1023px) 100vw, 50vw", pos="", subject="stand-in", big=None):
    """A stand-in photograph from static/<site>/assets/img (photos.mjs fetch wrote the 500 and 960 files)."""
    base = file.rsplit(".", 1)[0].replace("-960", "")
    style = f' style="object-position:{pos}"' if pos else ""
    extra = f", assets/img/{big[0]} {big[1]}w" if big else ""
    lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<img class="{cls}" src="assets/img/{file}" srcset="assets/img/{base}-500.jpg 500w, assets/img/{file} 960w{extra}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{esc(alt)}"{lz} decoding="async"{style} data-source="stand-in" data-subject="{esc(subject)}">')
