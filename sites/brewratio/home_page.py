"""Brew Ratio home page (index.html). Called by build.py.

Plan (tasteskill): kind software (a free web tool). Deal: hero collage (the calculator's window cut by
its frame, the worked dose on a card), nav-centre, footer-statement, close-word, rhythm space, buttons
pill, radius soft; palette flour-terracotta (dealt for a cafe: a warm off-white like a paper filter and
a terracotta red close to the client's roasted-brown logo), type onest; moment liquid-hover (#dose,
on the pour-over photograph). The client's cup logo is the mark.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from home import write_home, footer_closing, close_word, faq, img, rlist, nav_mega, ARROW, esc  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
STATIC = os.path.join(ROOT, "static", "brewratio")
CREDITS = '<a class="credits" href="/credits.html">Photographs via Wikimedia Commons</a>'
LOGO = ('<svg class="logo-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M4 9h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 11h1.5a2.5 2.5 0 0 1 0 5H16"/>'
        '<path d="M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3" style="stroke:var(--accent)"/></svg>')


def note(t, lines, big):
    r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in lines)
    return f'<div class="tw__note" aria-hidden="true"><h5>{t}</h5>{r}<div class="tw__big">{big}</div></div>'


def build_home(out, methods, cups, g_per_tbsp, ml_per_oz, fmt, site_url, ads):
    ACT = ("Calculate your coffee", "#ratio")
    by = {m["slug"]: m for m in methods}
    po = by["pour-over"]
    g500 = 500 / po["ratio"]
    n = len(methods)

    rows = "".join(f'<div class="tw__row"><span>{esc(m["name"])}<small>{esc(m["grind"])} grind</small></span><span class="tw__num">1:{m["ratio"]}</span>'
                   f'<span class="tw__tag">{fmt(500 / m["ratio"])} g</span></div>' for m in methods[:7])
    hero = f"""<section class="hero hero--collage" data-enter aria-labelledby="hero-h">
<div class="wrap"><div class="hero-text grid hero__grid">
<div class="hero__text span-5">
<h1 id="hero-h">Coffee ratio calculator for every brewer</h1>
<p class="hero__lead">Enter your water and a ratio to get the grams of coffee. 500 ml for a pour-over at 1:{po["ratio"]} takes {fmt(g500)} g, about {fmt(g500 / g_per_tbsp)} level tablespoons.</p>
<div class="btn-row"><a class="btn btn--primary" href="#ratio">Calculate your coffee{ARROW}</a><a class="btn btn--secondary" href="/coffee-ratio-chart/">See the ratio chart</a></div>
<p class="hero__proof">Starting ratios for {n} brew methods, from 1:5 cold brew to 1:17 drip.</p>
</div>
<div class="hero__art span-6 start-7 frame--lit" role="img" aria-label="The Brew Ratio calculator listing the starting ratio and grams per 500 ml for each brew method, with 500 ml of pour-over worked out as {fmt(g500)} grams of coffee">
<div class="ly-piece ly-piece--main tw" aria-hidden="true">
<div class="tw__bar"><span class="tw__dots"><i></i><i></i><i></i></span><span><b>Brew Ratio</b> · Ratio chart</span></div>
<div class="tw__body"><div class="tw__side"><span class="on"><i></i>Ratio chart</span><span><i></i>Calculator</span><span><i></i>By the cup</span><span><i></i>Tablespoons</span></div>
<div class="tw__main"><div class="tw__head"><p class="tw__title">Coffee per 500 ml</p><span class="tw__chip">grams</span></div><div class="tw__rows">{rows}</div></div></div>
</div>
<div class="ly-piece ly-piece--note tw__note" aria-hidden="true" data-ly-steps="700">
<h5>Pour-over, 500 ml <span class="tw__chip tw__chip--on" data-step data-step-at="4">{fmt(g500)} g</span></h5>
<div class="tw__line" data-step><i>1</i><span>500 ml of water weighs 500 g</span></div>
<div class="tw__line" data-step><i>2</i><span>500 ÷ {po["ratio"]} = {500 / po["ratio"]:.2f} g</span></div>
<div class="tw__line" data-step><i>3</i><span>About {fmt(g500 / g_per_tbsp)} level tablespoons</span></div>
</div>
</div>
</div></div>
</section>"""

    data = json.dumps({m["slug"]: [m["name"], m["ratio"], m["range"], m["grind"]] for m in methods})
    picks = "".join(f'<button type="button" data-m="{m["slug"]}" aria-pressed="{"true" if m["slug"] == "pour-over" else "false"}"><span>{esc(m["name"])}</span>'
                    f'<small>1:{m["ratio"]}</small></button>' for m in methods)
    app = f"""<section class="section" id="ratio" aria-labelledby="ratio-h">
<div class="wrap"><div class="grid"><h2 class="span-5" id="ratio-h">Grams of coffee for {n} brew methods</h2>
<p class="span-6 start-7">Pick a brewer on the left to load its starting ratio, then set your water. A lower number makes stronger coffee. <a class="link" href="/coffee-grams-to-tablespoons/">Convert grams to tablespoons</a></p></div>
<div class="ui app" data-ui="">
<div class="app__pane app__pane--list"><div class="pick" role="group" aria-label="Brew methods"><div class="pick__head"><b>{n} methods</b><span>ratio</span></div>{picks}</div></div>
<div class="app__pane app__pane--open"><form class="calc" onsubmit="return false" aria-label="Coffee ratio calculator">
<div class="calc__fields"><label>Water<input id="br-w" type="number" inputmode="decimal" min="0" step="any" value="500"></label>
<label>Unit<select id="br-u"><option value="ml" selected>ml or grams</option><option value="oz">fl oz</option></select></label>
<label>Ratio 1 :<input id="br-r" type="number" inputmode="decimal" min="1" step="0.5" value="{po["ratio"]}"></label></div>
<div class="calc__out" aria-live="polite"><span id="br-what"></span><output id="br-out"></output><span id="br-buy"></span></div>
<table><thead><tr><th>Water</th><th>Coffee</th><th>Tablespoons</th></tr></thead><tbody id="br-table"></tbody></table>
</form></div></div></div>
<script>(()=>{{const M={data},$=i=>document.getElementById(i),v=i=>parseFloat($(i).value)||0,T={g_per_tbsp},OZ={ml_per_oz},r=x=>(Math.round(x*10)/10).toString();
function run(){{const W=v("br-w")*($("br-u").value=="oz"?OZ:1),R=v("br-r")||16,g=W/R;$("br-what").textContent=Math.round(W)+" ml of water at 1:"+R;
$("br-out").innerHTML=r(g)+" g<em>about "+r(g/T)+" tbsp</em>";$("br-buy").textContent="Weigh the water too: 1 ml weighs 1 g.";
$("br-table").innerHTML=[250,350,500,750,1000].map(w=>"<tr><td>"+w+" ml</td><td>"+r(w/R)+" g</td><td>"+r(w/R/T)+"</td></tr>").join("");
document.querySelectorAll("[data-m]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.m===$("br-r").dataset.m?"true":"false"))}}
["br-w","br-r"].forEach(i=>$(i).addEventListener("input",()=>{{$("br-r").dataset.m="";run()}}));$("br-u").addEventListener("change",run);
document.querySelectorAll("[data-m]").forEach(b=>b.addEventListener("click",()=>{{$("br-r").value=M[b.dataset.m][1];$("br-r").dataset.m=b.dataset.m;run()}}));$("br-r").dataset.m="pour-over";run()}})()</script>
</section>"""

    c12 = 12 * 6 * ml_per_oz / 17
    cards = [
        ("/coffee-ratio-chart/", "Coffee ratio chart for every method", "Starting ratio, range and grind for each brewer, with grams per 500 ml.",
         rlist([(f'{by["french-press"]["name"]}', f'1:{by["french-press"]["ratio"]}'), ("Pour-over", f'1:{po["ratio"]}'), ("Drip coffee maker", f'1:{by["drip-coffee-maker"]["ratio"]}')]), " ui-list"),
        ("/coffee-for-12-cups/", "Coffee by the cup, 1 to 12", f"A 12-cup coffee maker takes about {fmt(c12)} g of ground coffee.",
         note("12 coffee-maker cups", [("Water", f"{fmt(12 * 6 * ml_per_oz)} ml")], f"{fmt(c12)} g"), " ui-note"),
        ("/coffee-grams-to-tablespoons/", "Coffee grams to tablespoons", f"A level tablespoon of medium-ground coffee weighs about {g_per_tbsp} g.",
         note("30 g of coffee", [("Scoops", fmt(30 / g_per_tbsp / 2))], f"{fmt(30 / g_per_tbsp)} tbsp"), " ui-note panel--low at-low"),
    ]
    ch = "".join(f'<a class="card card--row card--open span-4" href="{h}"><h3>{t}</h3><p>{p}</p><div class="panel{x}" data-ui="">{nt}</div></a>' for h, t, p, nt, x in cards)
    tools = f"""<section class="section" id="tools" aria-labelledby="tools-h">
<div class="wrap"><div class="section-head"><h2 id="tools-h">Three more coffee calculators. <span class="muted">Charts, cups and tablespoons.</span></h2></div>
<div class="grid">{ch}</div></div>
</section>"""

    dose = f"""<section class="section" id="dose" aria-labelledby="dose-h">
<div class="wrap"><div class="grid">
<div class="span-5 stack-4"><h2 id="dose-h">How a pour-over dose is worked out</h2>
<ol class="rows dose-rows">
<li><span class="rows__name">Water<small>Weigh it: 1 ml of water is 1 gram</small></span><span class="rows__value">500 g</span></li>
<li><span class="rows__name">Ratio<small>One part coffee to {po["ratio"]} parts water</small></span><span class="rows__value">1:{po["ratio"]}</span></li>
<li><span class="rows__name">Coffee<small>The water divided by the ratio</small></span><span class="rows__value">{fmt(g500)} g</span></li>
<li><span class="rows__name">Without a scale<small>A level tablespoon holds about {g_per_tbsp} g</small></span><span class="rows__value">{fmt(g500 / g_per_tbsp)} tbsp</span></li>
</ol></div>
<figure class="span-6 start-7 frame frame--photo dose__photo" data-moment="liquid-hover" data-moment-opts='{{"strength": 0.7}}'>{img("photo-f58799075-960.jpg", "A barista pours water from a gooseneck kettle into a paper filter over a glass brewer at a coffee bar", 960, 640, cls="frame__img", sizes="(max-width: 1023px) 100vw, 60vw", big=("photo-f58799075.jpg", 1280))}</figure>
</div></div>
</section>"""

    mlinks = "".join(f'<a href="/{m["slug"]}-coffee-ratio/">{esc(m["name"])}<span>1:{m["ratio"]}</span></a>' for m in methods)
    clinks = "".join(f'<a href="/coffee-for-{c}-cups/">{c} cup{"s" if c > 1 else ""}<span>{fmt(c * 6 * ml_per_oz / 17)} g</span></a>' for c in cups)
    pages = f"""<section class="section" id="methods" aria-labelledby="methods-h">
<div class="wrap"><div class="section-head"><h2 id="methods-h">A page for {n} brew methods. <span class="muted">And for 1 to 12 cups.</span></h2></div>
<div class="grid"><nav class="links-grid span-4" aria-label="Coffee ratio by method" style="--lc:1">{mlinks}</nav>
<nav class="links-grid span-4" aria-label="Coffee by number of cups" style="--lc:1">{clinks}</nav>
<div class="frame frame--photo span-4 methods__photo">{img("photo-f94158196-960.jpg", "Hot water poured from a black kettle into a single-cup paper dripper over a glass mug", 960, 640, cls="frame__img", sizes="(max-width: 639px) 180vw, (max-width: 1023px) 100vw, 33vw", pos="45% 50%")}</div></div></div>
</section>"""

    faqs = faq([
        ("What does a ratio like 1:16 mean?", "One gram of coffee for every 16 grams of water. 500 ml of water at 1:16 takes about 31 g of coffee."),
        ("Should I weigh the coffee or use tablespoons?", "Weigh it if you can. A tablespoon holds 4 to 7 g depending on the grind and roast, so scoops drift from cup to cup."),
        ("How big is a coffee-maker cup?", "Usually 5 to 6 fl oz, smaller than a mug. A 12-cup carafe holds about 60 to 72 fl oz."),
        ("Is the ratio different for iced or cold brew?", "Yes. Cold brew starts strong, about 1:5, and is diluted to taste. Iced pour-over swaps part of the water for ice."),
        ("Is Brew Ratio free?", "Yes. It runs in your browser with no account."),
    ], "Short answers about ratios, scoops and cups.", '<a class="link" href="/about/">Read about Brew Ratio</a>',
       note("A tablespoon of coffee", [("Fine grind", "about 6 g"), ("Coarse grind", "about 4.5 g")], f"{g_per_tbsp} g<small>medium</small>"))

    menu = ('<div class="menu-col span-3"><p class="t-label">Calculators</p><a href="#ratio">Coffee ratio<span>Grams for any water</span></a>'
            '<a href="/coffee-for-12-cups/">By the cup<span>1 to 12 cups</span></a><a href="/coffee-grams-to-tablespoons/">Tablespoons<span>Grams to scoops</span></a></div>'
            '<div class="menu-col span-3"><p class="t-label">Methods</p>'
            + "".join(f'<a href="/{m["slug"]}-coffee-ratio/">{esc(m["name"])}<span>Start at 1:{m["ratio"]}</span></a>' for m in methods[:3]) + '</div>'
            f'<a class="menu-card span-3 start-10" href="/coffee-ratio-chart/"><div class="panel">{img("photo-f27275646-960.jpg", "Ground coffee poured into a glass Chemex brewer standing on a scale", 960, 640, cls="frame__img", sizes="300px")}</div>'
            f'<span class="t-card">Ratio chart</span><span class="t-small muted">Every method on one page</span></a>')
    nav = nav_mega("Brew Ratio", LOGO, [("Coffee", "#ratio"), ("Tools", "#tools"), ("Dose", "#dose"), ("Methods", "#methods"), ("Questions", "#faq")], menu, ACT)
    nav = nav.replace('<header class="nav">', '<header class="nav nav--centre">', 1)
    footer = footer_closing("footer closing footer--statement",
                            close_word("Weigh the coffee for your next brew", "Free, no account, in grams and tablespoons.", ACT, "Brew Ratio"),
                            "Brew Ratio", LOGO, "Coffee calculators for home brewers.",
                            [("Coffee", [("Calculator", "#ratio"), ("Ratio chart", "/coffee-ratio-chart/"), ("Dose", "#dose")]),
                             ("Methods", [("Pour-over", "/pour-over-coffee-ratio/"), ("French press", "/french-press-coffee-ratio/"), ("Drip", "/drip-coffee-maker-coffee-ratio/")]),
                             ("Amounts", [("12 cups", "/coffee-for-12-cups/"), ("Tablespoons", "/coffee-grams-to-tablespoons/")]),
                             ("Site", [("Questions", "#faq"), ("About", "/about/"), ("Privacy", "/privacy/")])],
                            CREDITS)
    page_css = """
.nav__logo .logo-svg{width:22px;height:22px;margin-right:8px}
.panel>.tw__note .tw__line{justify-content:space-between}.panel>.tw__note .tw__line span{color:#6b665e}
.hero--collage h1{font-size:min(var(--ly-h1-col),60px)}.tw__title{margin:0;font:500 15px/1.2 var(--font-text)}
#tools .panel{--p-h:200px;--ay:24px;background:var(--surface)}#tools .card>.panel{margin-top:20px}#tools .card--row>p{min-height:0}
.dose__photo{margin:0;height:100%;min-height:600px}.dose__photo img{width:100%;height:100%;object-fit:cover}
.dose-rows{margin:var(--s-5) 0 0;padding:0}.rows__name small{display:block}
.methods__photo{height:100%;min-height:0}.methods__photo img{width:100%;height:100%;object-fit:cover}
@media (max-width:1023px){.dose__photo{min-height:0;height:auto;aspect-ratio:3/2}#methods .links-grid{grid-column:span 6}.methods__photo{grid-column:1/-1;height:auto;aspect-ratio:16/7;margin-top:var(--s-5)}}
@media (max-width:639px){#tools .panel{--p-h:170px;--ay:14px}.nav__actions .btn{padding-inline:14px}#methods .links-grid{grid-column:1/-1}.methods__photo{order:-1;margin:0 0 var(--s-5);aspect-ratio:3/4}#methods{--hm:2}#methods .links-grid a{min-height:60px}
 .hero__art .tw__row small{display:none}.close__word{font-size:clamp(48px,15vw,96px)}}
@media (max-width:430px){html .nav:not(.is-open) .nav__actions{display:none}html .nav:not(.is-open) .nav__actions + .nav__toggle{margin-left:auto}}
"""
    write_home(out, STATIC, radius="soft", buttons="pill", ground="sand",
               title="Brew Ratio: coffee to water ratio calculator for every brew method",
               desc=f"Work out the grams of coffee for any amount of water, with starting ratios for {n} brew methods, coffee by the cup and grams to tablespoons, free in your browser.",
               url=site_url, css_block=open(os.path.join(ROOT, "sites", "deals", "brewratio.html"), encoding="utf-8").read(),
               moments=("liquid-hover",), page_css=page_css,
               deal_comment="type: software (a free web tool) · deal: hero collage, nav-centre, close-word, footer-statement, rhythm space, buttons pill, mark: the client's cup logo, ground sand · palette flour-terracotta, type onest · moments: liquid-hover (#dose) · no shader effect",
               nav=nav, main="\n".join([hero, app, tools, dose, pages, faqs]), footer=footer, ads=ads)
