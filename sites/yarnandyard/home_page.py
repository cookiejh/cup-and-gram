"""Yarn & Yard home page (index.html). Called by build.py.

Plan (tasteskill): kind software (a free web tool). Deal: hero centred, nav-cards, footer-statement,
close-type, rhythm dark-band (#weights), buttons tonal, radius soft; palette plaster-rose (studio: a warm
plaster ground and one deep rose, the colour of dyed wool; the first deal, blush-aubergine, sat at the
edge of violet), type urbanist (the first pairing, funnel, is Cup & Gram's); moment line-carries-colour
(#weights). The client's yarn-ball logo is the mark, its old violet stroke turned rose.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from home import write_home, footer_closing, close_type, faq, img, ARROW, CHEV, TOGGLE, esc  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
STATIC = os.path.join(ROOT, "static", "yarnandyard")
CREDITS = '<a class="credits" href="/credits.html">Photographs via Wikimedia Commons</a>'
LOGO = ('<svg class="logo-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<circle cx="11" cy="12" r="7"/><path d="M5.5 9.5c3 1 7.5.5 11-2M4.5 13c4 1.5 9 1 12.5-1.5M7 17.5c3-.5 6-2 8.5-4.5"/><path d="M17 18l4 3"/></svg>')


def note(t, lines, big):
    r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in lines)
    return f'<div class="tw__note" aria-hidden="true"><h5>{t}</h5>{r}<div class="tw__big">{big}</div></div>'


def build_home(out, projects, weights, cyc, site_url, ads):
    by = {p["slug"]: p for p in projects}
    n = len(projects)
    ACT = ("Estimate your yarn", "#yarn")
    b = by["beanie"]["yards"]["worsted"]

    inbox = "".join(f'<div class="yy-t{" is-on" if p["slug"] == "beanie" else ""}"><b>{esc(p["name"])}</b><span>{esc(p["size"])}</span></div>'
                    for p in projects[:4])
    hero = f"""<section class="hero hero--centred" data-enter aria-labelledby="hero-h">
<div class="wrap"><div class="hero-text">
<div class="hero__c">
<a class="pill" href="#projects"><span>{n} projects in four yarn weights</span><span class="muted">See the list</span></a>
<h1 id="hero-h">Yarn calculator for knitters</h1>
<p class="hero__lead">Pick a project and a yarn weight to see how many yards and skeins to buy. An adult beanie in worsted takes about {b[0]} to {b[1]} yards.</p>
<div class="btn-row"><a class="btn btn--primary" href="#yarn">Estimate your yarn{ARROW}</a><a class="btn btn--secondary" href="/knitting-needle-sizes/">See needle sizes</a></div>
</div>
<div class="hero__window frame--lit" role="img" aria-label="The Yarn &amp; Yard calculator showing {b[0]} to {b[1]} yards of worsted yarn for an adult beanie, two skeins to buy">
<div class="ly-piece tw" aria-hidden="true">
<div class="tw__bar"><span class="tw__dots"><i></i><i></i><i></i></span><span><b>Yarn &amp; Yard</b> · Yarn calculator</span><span class="sp"></span><span>Worsted · 220 yd skeins</span></div>
<div class="tw__body yy-body"><div class="yy-inbox">{inbox}</div>
<div class="tw__main" data-ly-steps="900">
<div class="tw__head"><p class="tw__title">Adult beanie, worsted</p><span class="tw__chip">adult medium</span></div>
<div class="tw__big" data-step>{b[0]}–{b[1]} yd<small>{round(b[0]*0.9144)}–{round(b[1]*0.9144)} m</small></div>
<div class="tw__line" data-step><i>+10%</i><span>{round(b[1]*1.1)} yd to be safe, so <b>2 skeins</b> of 220 yd</span></div>
<div class="yy-acts" data-step><span class="tw__chip tw__chip--on">Buy 2 skeins</span><span class="tw__chip">Same dye lot</span></div>
</div></div></div>
</div>
</div></div>
</section>"""

    data = json.dumps({p["slug"]: [p["name"], p["size"], p["yards"]] for p in projects})
    picks = "".join(f'<button type="button" data-proj="{p["slug"]}" aria-pressed="{"true" if p["slug"] == "beanie" else "false"}"><span>{esc(p["name"])}</span>'
                    f'<small>{esc(p["size"])}</small></button>' for p in projects)
    popts = "".join(f'<option value="{p["slug"]}"{" selected" if p["slug"] == "beanie" else ""}>{esc(p["name"])}</option>' for p in projects)
    wopts = "".join(f'<option value="{k}"{" selected" if k == "worsted" else ""}>{esc(v)}</option>' for k, v in weights.items())
    yarn = f"""<section class="section" id="yarn" aria-labelledby="yarn-h">
<div class="wrap"><div class="grid"><h2 class="span-5" id="yarn-h">Yardage for {n} projects in every weight</h2>
<p class="span-6 start-7">Choose a project, a yarn weight and the yards on your skein label. The answer adds 10% so you finish with yarn to spare. <a class="link" href="/skein-calculator/">Open the skein calculator</a></p></div>
<div class="ui app" data-ui="">
<div class="app__pane app__pane--list"><div class="pick" role="group" aria-label="Projects"><div class="pick__head"><b>{n} projects</b><span>size</span></div>{picks}</div></div>
<div class="app__pane app__pane--open"><form class="calc" onsubmit="return false" aria-label="Yarn calculator">
<div class="calc__fields"><label>Project<select id="yy-p">{popts}</select></label><label>Yarn weight<select id="yy-w">{wopts}</select></label>
<label>Yards per skein<input id="yy-s" type="number" inputmode="numeric" min="1" step="1" value="220"></label></div>
<div class="calc__out" aria-live="polite"><span id="yy-what"></span><output id="yy-out"></output><span id="yy-buy"></span></div>
<table><thead><tr><th>Yarn weight</th><th>Yards</th><th>Meters</th></tr></thead><tbody id="yy-table"></tbody></table>
</form></div></div></div>
<script>(()=>{{const P={data},W={json.dumps(weights)},$=i=>document.getElementById(i);
function run(){{const p=P[$("yy-p").value],w=$("yy-w").value,r=p[2][w],s=parseFloat($("yy-s").value)||1;$("yy-what").textContent=p[0]+", "+p[1]+", "+W[w];
if(!r){{$("yy-out").innerHTML="—<em>not usually made in this weight</em>";$("yy-buy").textContent=""}}else{{$("yy-out").innerHTML=r[0]+"–"+r[1]+" yd<em>"+Math.round(r[0]*.9144)+"–"+Math.round(r[1]*.9144)+" m</em>";
const k=Math.ceil(r[1]*1.1/s);$("yy-buy").textContent="Buy "+k+" skein"+(k==1?"":"s")+" of "+s+" yd, with 10% extra."}}
$("yy-table").innerHTML=Object.keys(W).map(k=>{{const x=p[2][k];return "<tr><td>"+W[k]+"</td><td>"+(x?x[0]+"–"+x[1]:"—")+"</td><td>"+(x?Math.round(x[0]*.9144)+"–"+Math.round(x[1]*.9144):"—")+"</td></tr>"}}).join("");
document.querySelectorAll("[data-proj]").forEach(e=>e.setAttribute("aria-pressed",e.dataset.proj===$("yy-p").value?"true":"false"))}}
["yy-p","yy-w"].forEach(i=>$(i).addEventListener("change",run));$("yy-s").addEventListener("input",run);
document.querySelectorAll("[data-proj]").forEach(e=>e.addEventListener("click",()=>{{$("yy-p").value=e.dataset.proj;run()}}));run()}})()</script>
</section>"""

    steps = [
        ("1", "Yardage for the project", "Pick the project and the yarn weight on your pattern. A scarf in DK takes 450 to 550 yards.",
         note("Scarf · DK", [("Size", "6 × 60 in")], "450–550 yd")),
        ("2", "Skeins to buy", "Enter the yards printed on the label; the skein calculator adds your margin and rounds up.",
         note("Skeins", [("Need", "900 yd + 10%"), ("Label", "220 yd")], "5 skeins")),
        ("3", "Needle size for the yarn", "Check the needle range for the weight. Worsted usually knits on 4.5 to 5.5 mm, US 7 to 9.",
         note("Needles · worsted", [("Metric", "4.5–5.5 mm")], "US 7–9")),
    ]
    ch = "".join(f'<article class="card card--row card--open span-4"><span class="step-num">{k}</span><h3>{t}</h3><p>{p}</p><div class="panel" data-ui="">{nt}</div></article>'
                 for k, t, p, nt in steps)
    how = f"""<section class="section" id="how" aria-labelledby="how-h">
<div class="wrap"><div class="section-head"><h2 id="how-h">Plan a project in 3 steps</h2></div>
<div class="grid">{ch}</div></div>
</section>"""

    rows = "".join(f'<li><span class="rows__name">{k} · {esc(w)}</span><span class="rows__value">{esc(nd)}</span></li>' for k, w, nd in cyc)
    weights_s = f"""<section class="section ground-inverse" id="weights" data-moment="line-carries-colour" data-moment-opts='{{"from": "base"}}' aria-labelledby="weights-h">
<div class="wrap"><div class="grid">
<div class="span-6"><div class="section-head"><h2 id="weights-h">Yarn weights from lace to jumbo</h2><p>The number on the label and the needles that suit it.</p></div>
<ul class="rows weights-rows">{rows}</ul><a class="link" href="/yarn-weight-chart/">See the yarn weight chart</a></div>
<div class="frame frame--photo span-6 start-7 weights__photo">{img("photo-f18608463-960.jpg", "Four twisted hanks of hand-dyed yarn laid side by side, from dark speckles to white and pink", 960, 648, cls="frame__img", sizes="(max-width: 1023px) 100vw, 1100px", big=("photo-f18608463-1440.jpg", 1440))}</div>
</div></div>
</section>"""

    links = "".join(f'<a href="/how-much-yarn-for-{p["slug"]}/">{esc(p["name"])}<span>{esc(p["size"])}</span></a>' for p in projects)
    projects_s = f"""<section class="section" id="projects" aria-labelledby="projects-h">
<div class="wrap"><div class="section-head"><h2 id="projects-h">Yarn for {n} projects. <span class="muted">Hats and socks to throws.</span></h2></div>
<div class="grid"><nav class="links-grid span-6" aria-label="Yarn by project" style="--lc:1">{links}</nav>
<div class="frame frame--photo span-6 start-7 projects__photo">{img("photo-f18608467-960.jpg", "A ball of red worsted wool yarn", 960, 800, cls="frame__img", sizes="(max-width: 1023px) 100vw, 50vw")}</div></div></div>
</section>"""

    faqs = faq([
        ("How much extra yarn should I buy?", "One extra skein from the same dye lot, so a color mismatch never shows up halfway through."),
        ("Does crochet use more yarn than knitting?", "Usually 20 to 30% more. Textured stitches and cables add more again."),
        ("Are metric lengths shown?", "Yes. Every result gives yards and meters, and the fabric calculator converts fabric yardage to meters."),
        ("How do I swap one yarn weight for another?", "Match the gauge on the pattern, not the weight name. A thicker yarn needs fewer yards, so check the yardage again in the calculator."),
        ("Is Yarn & Yard free?", "Yes. It runs in your browser and asks for nothing."),
    ], "Short answers about yardage, skeins and yarn weights.", '<a class="link" href="/about/">Read about Yarn &amp; Yard</a>',
       note("Crochet · adult beanie", [("Knit, worsted", f"{b[0]}–{b[1]} yd")], f"{round(b[0]*1.2)}–{round(b[1]*1.3)} yd<small>crochet</small>"))

    # nav-cards: one word opens three picture cards
    cards = [
        ("#yarn", f'<div class="panel">{img("photo-f18608466-960.jpg", "Two balls of striped and multicolored yarn", 960, 640, cls="frame__img", sizes="400px")}</div>', "Yarn calculator", "Yards and skeins by project"),
        ("/knitting-needle-sizes/", f'<div class="panel">{note("Needles", [("US 8", "5 mm")], "5 mm")}</div>', "Needle sizes", "US sizes to millimeters"),
        ("/fabric-calculator/", f'<div class="panel">{note("Fabric", [("2 yd at 45 in", "1.83 m")], "1.5 yd")}</div>', "Fabric calculator", "Yards, meters and widths"),
    ]
    menu = "".join(f'<a class="menu-card span-4" href="{h}">{pnl}<span class="t-card">{t}</span><span class="t-small muted">{d}</span></a>' for h, pnl, t, d in cards)
    items = [("Yarn", "#yarn"), ("Steps", "#how"), ("Weights", "#weights"), ("Projects", "#projects"), ("Questions", "#faq")]
    links_nav = "".join(
        (f'<div class="nav__item"><a class="nav__link" href="{h}">{w} {CHEV}</a><div class="nav__menu"><div class="wrap grid">{menu}</div></div></div>' if k == 0
         else f'<div class="nav__item"><a class="nav__link" href="{h}">{w}</a></div>') for k, (w, h) in enumerate(items))
    nav = (f'<header class="nav"><div class="wrap nav__bar"><a class="skip-link" href="#top">Skip to content</a>'
           f'<a class="nav__logo" href="#top">{LOGO}Yarn &amp; Yard</a><nav class="nav__links" aria-label="Main">{links_nav}</nav>'
           f'<div class="nav__actions"><a class="btn btn--primary" href="#yarn">Estimate your yarn</a></div>{TOGGLE}</div></header>')
    footer = footer_closing("footer closing footer--statement",
                            close_type("Estimate the yarn for your next project", "Free, no sign-up, in yards and meters.", ACT),
                            "Yarn & Yard", LOGO, "Calculators for knitters, crocheters and sewists.",
                            [("Yarn", [("Calculator", "#yarn"), ("Skeins", "/skein-calculator/"), ("Weights", "#weights")]),
                             ("Tools", [("Needles", "/knitting-needle-sizes/"), ("Hooks", "/crochet-hook-sizes/"), ("Fabric", "/fabric-calculator/")]),
                             ("Projects", [("Beanie", "/how-much-yarn-for-beanie/"), ("Scarf", "/how-much-yarn-for-scarf/"), ("Sweater", "/how-much-yarn-for-sweater/")]),
                             ("Site", [("Questions", "#faq"), ("About", "/about/"), ("Privacy", "/privacy/")])],
                            CREDITS)
    page_css = """
.nav__logo .logo-svg{width:22px;height:22px;margin-right:8px}
.panel>.tw__note .tw__line{justify-content:space-between}.panel>.tw__note .tw__line span{color:#6b665e}
.hero__window .tw{color:#1d1b18}.yy-body{grid-template-columns:240px minmax(0,1fr)}
.yy-inbox{display:grid;align-content:start;border-right:1px solid #ece8e1}
.yy-t{display:grid;gap:2px;padding:10px 14px;border-bottom:1px solid #ece8e1;font-size:13px;color:#6b665e}.yy-t b{font-weight:500;color:#1d1b18;font-size:14px}
.yy-t.is-on{background:#f6f1ee;box-shadow:inset 3px 0 0 var(--action)}
.yy-acts{display:flex;gap:8px}
#how .panel{--p-h:240px;background:var(--surface)}
.weights-rows{margin:0 0 var(--s-5);padding:0}
.weights__photo,.projects__photo{height:100%;min-height:0}.weights__photo img,.projects__photo img{width:100%;height:100%;object-fit:cover}
@media (max-width:1023px){.yy-body{grid-template-columns:minmax(0,1fr)}.yy-inbox{display:none}.weights__photo{display:none}.projects__photo{grid-column:1/-1;height:auto;aspect-ratio:16/7;margin-top:var(--s-5)}
 #weights .span-6,#projects .links-grid{grid-column:1/-1}}
@media (max-width:639px){#how{--hm:2}#how .panel{--p-h:330px}}
.hero--centred .hero__lead{color:var(--ink)}.tw__title{margin:0;font:500 15px/1.2 var(--font-text)}
#projects .links-grid a{min-height:60px}
"""
    write_home(out, STATIC, radius="soft", buttons="tonal", ground="sand",
               title="Yarn & Yard: yarn calculator for knitters and crocheters",
               desc=f"See how many yards and skeins of yarn {n} common projects take in fingering, DK, worsted or bulky, with needle, hook and fabric charts, free in your browser.",
               url=site_url, css_block=open(os.path.join(ROOT, "sites", "deals", "yarnandyard.html"), encoding="utf-8").read(),
               moments=("line-carries-colour",), page_css=page_css,
               deal_comment="type: software (a free web tool) · deal: hero centred, nav-cards, close-type, footer-statement, rhythm dark-band (#weights), buttons tonal, mark: the client's yarn logo, ground sand · palette plaster-rose, type urbanist · moments: line-carries-colour (#weights) · no shader effect",
               nav=nav, main="\n".join([hero, yarn, how, weights_s, projects_s, faqs]), footer=footer, ads=ads)
