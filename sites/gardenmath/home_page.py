"""Garden Math home page (index.html). Called by build.py.

Plan (tasteskill): kind software (a free web tool). Deal: hero film (one strong photograph of planted
raised beds, no film, so no play control), nav-cards, footer-statement, close-type, rhythm dark-band
(#squares), buttons solid, radius soft; palette clay-pine (dealt for a workshop, the second palette:
the first, steel and orange, clashed with the client's green leaf logo; a warm soil-coloured ground and
a pine green), type geist; moment line-carries-colour (#squares). The client's leaf logo is the mark.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from home import write_home, footer_closing, close_type, faq, img, rlist, ARROW, CHEV, TOGGLE, esc  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
STATIC = os.path.join(ROOT, "static", "gardenmath")
CREDITS = '<a class="credits" href="/credits.html">Photographs via Wikimedia Commons</a>'
LOGO = ('<svg class="logo-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M12 21v-8"/><path d="M12 13c0-4 3-7 7-7 0 4-3 7-7 7z" style="stroke:var(--accent)"/><path d="M12 15c0-3-2.5-5.5-6-5.5 0 3 2.5 5.5 6 5.5z"/>'
        '<path d="M5 21h14"/></svg>')


def fmt(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def note(t, lines, big):
    r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in lines)
    return f'<div class="tw__note" aria-hidden="true"><h5>{t}</h5>{r}<div class="tw__big">{big}</div></div>'


def build_home(out, beds, soil, depths, sfg, site_url, ads):
    ACT = ("Calculate your soil", "#soil")
    cf48, cy48 = soil(4, 8, 12)
    n = len(beds)

    hero = f"""<section class="hero hero--film" data-enter aria-labelledby="hero-h">
<div class="wrap"><div class="hero-text hero__in">
<div class="hero__media hero__fill">
{img("photo-f2808827-960.jpg", "Raised wooden garden beds full of lettuce, chard and marigolds in summer", 960, 673, lazy=False, sizes="(max-width: 639px) 280vw, (max-width: 1023px) 150vw, 100vw", big=("photo-f2808827-1440.jpg", 1440)).replace('<img class=""', '<img style="--ly-pos: 50% 55%; --ly-pos-phone: 40% 50%"')}
<div class="hero__over"><div>
<h1 id="hero-h">Raised bed soil calculator for gardeners</h1>
<p class="hero__lead">Enter a bed's length, width and depth to get cubic feet, cubic yards and bags. A 4 × 8 ft bed filled 12 inches deep takes {fmt(cf48)} cubic feet.</p>
<div class="btn-row"><a class="btn btn--primary" href="#soil">Calculate your soil{ARROW}</a></div>
</div></div>
</div>
</div></div>
</section>"""

    # ---- app-frame: common bed sizes beside the live soil calculator
    picks = "".join(f'<button type="button" data-bed="{l}x{w}" aria-pressed="{"true" if (l, w) == (4, 8) else "false"}"><span>{l} × {w} ft bed</span>'
                    f'<small>{fmt(soil(l, w, 12)[0])} cu ft</small></button>' for l, w in beds)
    fields = [("gm-l", "Length (ft)", 4), ("gm-w", "Width (ft)", 8), ("gm-d", "Soil depth (in)", 12)]
    fh = "".join(f'<label>{t}<input id="{i}" type="number" inputmode="decimal" min="0" step="any" value="{v}"></label>' for i, t, v in fields)
    app = f"""<section class="section" id="soil" aria-labelledby="soil-h">
<div class="wrap"><div class="grid"><h2 class="span-5" id="soil-h">Soil for {n} bed sizes, or your own</h2>
<p class="span-6 start-7">Pick a bed on the left or type its size. The answer comes in cubic feet, cubic yards and the 1.5 and 2 cu ft bags sold at garden centers. <a class="link" href="/compost-calculator/">Open the compost calculator</a></p></div>
<div class="ui app" data-ui="">
<div class="app__pane app__pane--list"><div class="pick" role="group" aria-label="Common bed sizes"><div class="pick__head"><b>{n} bed sizes</b><span>12 in deep</span></div>{picks}</div></div>
<div class="app__pane app__pane--open"><form class="calc" onsubmit="return false" aria-label="Raised bed soil calculator">
<div class="calc__fields">{fh}</div>
<div class="calc__out" aria-live="polite"><span id="gm-what"></span><output id="gm-out"></output><span id="gm-buy"></span></div>
<table><thead><tr><th>Depth</th><th>Volume</th><th>2 cu ft bags</th></tr></thead><tbody id="gm-table"></tbody></table>
</form></div></div></div>
<script>(()=>{{const $=i=>document.getElementById(i),v=i=>parseFloat($(i).value)||0,D={json.dumps(list(depths))},r=x=>(Math.round(x*10)/10).toString();
function run(){{const L=v("gm-l"),W=v("gm-w"),cf=L*W*v("gm-d")/12;$("gm-what").textContent=L+" × "+W+" ft bed, "+v("gm-d")+" in deep";
$("gm-out").innerHTML=r(cf)+" cu ft<em>"+(cf/27).toFixed(2)+" yd³</em>";$("gm-buy").textContent=Math.ceil(cf/1.5)+" bags of 1.5 cu ft, or "+Math.ceil(cf/2)+" of 2 cu ft.";
$("gm-table").innerHTML=D.map(d=>{{const c=L*W*d/12;return "<tr><td>"+d+" in</td><td>"+r(c)+" cu ft</td><td>"+Math.ceil(c/2)+"</td></tr>"}}).join("");
const k=L+"x"+W;document.querySelectorAll("[data-bed]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.bed===k?"true":"false"))}}
document.querySelectorAll(".calc input").forEach(i=>i.addEventListener("input",run));
document.querySelectorAll("[data-bed]").forEach(b=>b.addEventListener("click",()=>{{const p=b.dataset.bed.split("x");$("gm-l").value=p[0];$("gm-w").value=p[1];run()}}));run()}})()</script>
</section>"""

    cards = [
        ("/plant-spacing-calculator/", "Plant spacing calculator for any bed", "A 4 × 8 ft bed at 12-inch spacing holds 32 plants in a square grid.",
         note("Spacing · 4 × 8 ft", [("Every", "12 in"), ("Layout", "square grid")], "32 plants"), " ui-note"),
        ("/square-foot-gardening-chart/", "Square foot gardening chart, 1 to 16 a square", "1, 4, 9 or 16 plants a square, for 20 vegetables, herbs and flowers.",
         rlist([("Tomato, pepper", "1 a square"), ("Lettuce, basil", "4 a square"), ("Carrots, radishes", "16 a square")]), " ui-list"),
        ("/compost-calculator/", "Compost calculator in bags", "Two inches over a 10 × 4 ft bed is 6.7 cubic feet, seven 1 cu ft bags.",
         note("Compost · 10 × 4 ft", [("Layer", "2 in")], "7 bags"), " ui-note panel--low at-low"),
    ]
    ch = "".join(f'<a class="card card--row card--open span-4" href="{h}"><h3>{t}</h3><p>{p}</p><div class="panel{x}" data-ui="">{nt}</div></a>' for h, t, p, nt, x in cards)
    tools = f"""<section class="section" id="tools" aria-labelledby="tools-h">
<div class="wrap"><div class="section-head"><h2 id="tools-h">Three more garden calculators. <span class="muted">Spacing, squares and compost.</span></h2></div>
<div class="grid">{ch}</div></div>
</section>"""

    srows = "".join(f'<li><span class="rows__name">{esc(a)}<small>{esc(", ".join(b[:4]))}</small></span><span class="rows__value">{a.split()[0]}</span></li>' for a, b in sfg)
    squares = f"""<section class="section ground-inverse" id="squares" data-moment="line-carries-colour" data-moment-opts='{{"from": "base"}}' aria-labelledby="squares-h">
<div class="wrap"><div class="grid">
<div class="span-6"><div class="section-head"><h2 id="squares-h">Plants per square foot: 1, 4, 9 or 16</h2><p>A 4 × 8 ft bed has 32 squares. Fill each with one of four counts.</p></div>
<ul class="rows squares-rows">{srows}</ul><a class="link" href="/square-foot-gardening-chart/">See the square foot chart</a></div>
<div class="frame frame--photo span-6 start-7 squares__photo">{img("photo-f37517134-960.jpg", "A three-tier wooden raised bed beside rows of young vegetables and a picket fence", 960, 720, cls="frame__img", sizes="(max-width: 1023px) 100vw, 50vw")}</div>
</div></div>
</section>"""

    links = "".join(f'<a href="/soil-for-{l}x{w}-raised-bed/">{l} × {w} ft bed<span>{fmt(soil(l, w, 12)[0])} cu ft</span></a>' for l, w in beds)
    beds_s = f"""<section class="section" id="beds" aria-labelledby="beds-h">
<div class="wrap"><div class="section-head"><h2 id="beds-h">Soil for {n} bed sizes. <span class="muted">Each page has the chart for 6 to 18 inches deep.</span></h2></div>
<div class="grid"><nav class="links-grid span-6" aria-label="Soil by bed size" style="--lc:2">{links}</nav>
<div class="frame frame--photo span-6 start-7 beds__photo">{img("photo-f5117520-960.jpg", "Long rows of cabbages, lettuce and bean poles in a vegetable garden", 960, 638, cls="frame__img", sizes="(max-width: 1023px) 100vw, 50vw")}</div></div></div>
</section>"""

    faqs = faq([
        ("How deep should a raised bed be?", "Most vegetables do well in 8 to 12 inches of soil. Carrots, parsnips and potatoes like 12 to 18."),
        ("Why add extra soil?", "New soil settles by 10 to 20% after the first few waterings, so top the bed up or buy a little more at the start."),
        ("How many bags is a cubic yard?", "27 cubic feet, so 18 bags of 1.5 cu ft or 14 bags of 2 cu ft."),
        ("Can I mix compost into the soil?", "Yes. A common mix is about one part compost to two parts topsoil. The compost calculator works out the amount."),
        ("Is Garden Math free?", "Yes. It runs in your browser with no account."),
    ], "Short answers about depth, bags and settling.", '<a class="link" href="/about/">Read about Garden Math</a>',
       note("A cubic yard", [("1.5 cu ft bags", "18"), ("2 cu ft bags", "14")], "27 cu ft"))

    cards_nav = [
        ("#soil", f'<div class="panel">{img("photo-f48855892-960.jpg", "A low wooden raised bed planted with herbs and small flowers", 960, 720, cls="frame__img", sizes="400px")}</div>', "Soil calculator", "Cubic feet and bags"),
        ("/plant-spacing-calculator/", f'<div class="panel">{note("Spacing", [("4 × 8 ft", "12 in")], "32 plants")}</div>', "Plant spacing", "Plants that fit a bed"),
        ("/compost-calculator/", f'<div class="panel">{note("Compost", [("10 × 4 ft", "2 in")], "7 bags")}</div>', "Compost", "Bags for a layer"),
    ]
    menu = "".join(f'<a class="menu-card span-4" href="{h}">{pnl}<span class="t-card">{t}</span><span class="t-small muted">{d}</span></a>' for h, pnl, t, d in cards_nav)
    items = [("Soil", "#soil"), ("Tools", "#tools"), ("Squares", "#squares"), ("Beds", "#beds"), ("Questions", "#faq")]
    links_nav = "".join(
        (f'<div class="nav__item"><a class="nav__link" href="{h}">{w} {CHEV}</a><div class="nav__menu"><div class="wrap grid">{menu}</div></div></div>' if k == 0
         else f'<div class="nav__item"><a class="nav__link" href="{h}">{w}</a></div>') for k, (w, h) in enumerate(items))
    nav = (f'<header class="nav"><div class="wrap nav__bar"><a class="skip-link" href="#top">Skip to content</a>'
           f'<a class="nav__logo" href="#top">{LOGO}Garden Math</a><nav class="nav__links" aria-label="Main">{links_nav}</nav>'
           f'<div class="nav__actions"><a class="btn btn--primary" href="#soil">Calculate your soil</a></div>{TOGGLE}</div></header>')
    footer = footer_closing("footer closing footer--statement",
                            close_type("Work out the soil for your bed", "Free, no account, in cubic feet and bags.", ACT),
                            "Garden Math", LOGO, "Calculators for home gardeners.",
                            [("Soil", [("Calculator", "#soil"), ("Bed sizes", "#beds"), ("Compost", "/compost-calculator/")]),
                             ("Planting", [("Spacing", "/plant-spacing-calculator/"), ("Square foot", "/square-foot-gardening-chart/")]),
                             ("Beds", [("4 × 8 ft", "/soil-for-4x8-raised-bed/"), ("4 × 4 ft", "/soil-for-4x4-raised-bed/"), ("3 × 6 ft", "/soil-for-3x6-raised-bed/")]),
                             ("Site", [("Questions", "#faq"), ("About", "/about/"), ("Privacy", "/privacy/")])],
                            CREDITS)
    page_css = """
.nav__logo .logo-svg{width:22px;height:22px;margin-right:8px}
.panel>.tw__note .tw__line{justify-content:space-between}.panel>.tw__note .tw__line span{color:#6b665e}
#tools .panel{--p-h:200px;--ay:24px;background:var(--surface)}#tools .card>.panel{margin-top:20px}#tools .card--row>p{min-height:0}
.squares-rows{margin:0 0 var(--s-5);padding:0}.rows__name small{display:block}
.squares__photo,.beds__photo{height:100%;min-height:0}.squares__photo img,.beds__photo img{width:100%;height:100%;object-fit:cover}
.beds__photo{min-height:540px}#beds .links-grid{grid-auto-rows:1fr}
@media (max-width:1023px){.squares__photo{grid-column:1/-1;height:auto;aspect-ratio:16/9;margin-top:var(--s-5)}#squares .span-6,#beds .links-grid{grid-column:1/-1}
 .beds__photo{grid-column:1/-1;height:auto;min-height:0;aspect-ratio:16/7;margin-top:var(--s-5)}#beds .links-grid{grid-auto-rows:auto}}
@media (max-width:639px){#tools .panel{--p-h:170px;--ay:14px}.nav__actions .btn{padding-inline:14px}.beds__photo{order:-1;margin:0 0 var(--s-5);aspect-ratio:4/3}}
@media (max-width:430px){html .nav:not(.is-open) .nav__actions{display:none}html .nav:not(.is-open) .nav__actions + .nav__toggle{margin-left:auto}}
"""
    write_home(out, STATIC, radius="soft", buttons="solid", ground="sand",
               title="Garden Math: raised bed soil calculator for home gardeners",
               desc=f"Work out how much soil a raised bed takes in cubic feet, cubic yards and bags, with charts for {n} bed sizes, plant spacing, square foot gardening and compost, free in your browser.",
               url=site_url, css_block=open(os.path.join(ROOT, "sites", "deals", "gardenmath.html"), encoding="utf-8").read(),
               moments=("line-carries-colour",), page_css=page_css,
               deal_comment="type: software (a free web tool) · deal: hero film (a photograph, no film), nav-cards, close-type, footer-statement, rhythm dark-band (#squares), buttons solid, mark: the client's leaf logo, ground sand · palette clay-pine, type geist · moments: line-carries-colour (#squares) · no shader effect",
               nav=nav, main="\n".join([hero, app, tools, squares, beds_s, faqs]), footer=footer, ads=ads)
