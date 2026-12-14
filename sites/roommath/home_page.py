"""Room Math home page (index.html). Called by build.py.

Plan (tasteskill): kind software (a free web tool). Deal: hero triptych, nav-mega, footer-statement,
close-word, rhythm space, buttons solid, radius sharp; palette cobalt-on-sand (workshop: a builder's
paper-sand ground, blueprint cobalt ink), type instrument; moment liquid-hover (#method). The client's
own house logo stands in for the dealt mark.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from home import rlist, write_home, nav_mega, footer_closing, close_word, faq, img, ARROW, esc  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
STATIC = os.path.join(ROOT, "static", "roommath")
CREDITS = '<a class="credits" href="/credits.html">Photographs via Wikimedia Commons</a>'
LOGO = ('<svg class="logo-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M9 20v-5h6v5"/></svg>')


def fmt(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def build_home(out, rooms, paint_needed, gal, door, window, site_url, ads):
    a12, g12 = paint_needed(12, 12)
    n = len(rooms)
    ACT = ("Calculate your paint", "#paint")

    def card(title, rows, big):
        r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in rows)
        return f'<h5>{title}</h5>{r}<div class="tw__big">{big}</div>'

    sets = [
        (f'<div class="ly-piece" style="left:40%;top:34%;width:56%;height:62%">{img("photo-f7892806-960.jpg", "", 960, 640, lazy=False, sizes="340px", pos="50% 50%")}</div>'
         f'<div class="ly-piece tw__note rm-piece" style="left:4%;top:6%;width:48%">{card("Paint · 12 × 12 ft room", [("Wall area", f"{round(a12)} sq ft"), ("Coats", "2")], f"{fmt(g12)} gal<small>buy {int(-(-g12 // 1))}</small>")}</div>'
         f'<div class="ly-piece tw__note rm-piece" style="left:4%;top:62%;width:32%">{card("Doors and windows", [("1 door", f"−{door} sq ft"), ("2 windows", f"−{2*window} sq ft")], "")}</div>'
         f'<div class="ly-piece tw__note rm-piece" style="left:58%;top:8%;width:38%">{card("Coverage", [("A gallon", f"{gal} sq ft")], "")}</div>'),
        (f'<div class="ly-piece" style="left:4%;top:6%;width:56%;height:52%">{img("photo-f11294046-960.jpg", "", 960, 615, lazy=False, sizes="360px", pos="50% 50%")}</div>'
         f'<div class="ly-piece tw__note rm-piece" style="left:50%;top:46%;width:46%;bottom:4%">{card("Tile · 10 × 8 ft floor", [("Tile", "12 × 12 in"), ("Extra for cuts", "10%")], "88 tiles<small>9 boxes</small>")}</div>'),
        (f'<div class="ly-piece tw__note rm-piece" style="left:4%;top:8%;width:50%">{card("Mulch · 20 × 4 ft bed", [("Depth", "3 in"), ("Bags", "2 cu ft")], "0.74 yd³<small>10 bags</small>")}</div>'
         f'<div class="ly-piece tw__note rm-piece" style="left:46%;top:52%;width:50%;bottom:4%">{card("Concrete · 10 × 10 ft slab", [("Thickness", "4 in"), ("Bag", "80 lb")], "1.23 yd³<small>62 bags</small>")}</div>'),
    ]
    collage = "".join(f'<div class="ly-collage__set{" is-on" if k == 0 else ""}"{"" if k == 0 else " aria-hidden=\"true\""}>{s}</div>' for k, s in enumerate(sets))
    hero = f"""<section class="hero hero--triptych" data-enter aria-labelledby="hero-h">
<div class="wrap"><div class="hero-text grid hero__grid">
<div class="span-3"><h1 id="hero-h">Paint, tile and mulch calculators</h1>
<p class="hero__lead">Enter a room's size and get the gallons, tiles or bags to buy. A 12 × 12 room with 8 ft ceilings takes about {fmt(g12)} gallons for two coats.</p></div>
<div class="ly-collage span-6 start-4" role="img" aria-label="Room Math results: paint for a 12 by 12 foot room, tiles for a 10 by 8 foot floor, mulch for a garden bed and concrete for a slab">{collage}</div>
<div class="span-3 start-10 hero__cta"><a class="btn btn--primary" href="#paint">Calculate your paint</a></div>
</div></div>
</section>"""

    # ---- app-frame: common rooms beside the live paint calculator
    picks = "".join(f'<button type="button" data-room="{l}x{w}" aria-pressed="{"true" if (l, w) == (12, 12) else "false"}"><span>{l} × {w} ft room</span>'
                    f'<small>{fmt(paint_needed(l, w)[1])} gal</small></button>' for l, w in rooms)
    fields = [("rm-l", "Length (ft)", 12, "any"), ("rm-w", "Width (ft)", 12, "any"), ("rm-h", "Ceiling (ft)", 8, "any"),
              ("rm-c", "Coats", 2, "1"), ("rm-d", "Doors", 1, "1"), ("rm-win", "Windows", 2, "1")]
    fh = "".join(f'<label>{t}<input id="{i}" type="number" inputmode="decimal" min="0" step="{s}" value="{v}"></label>' for i, t, v, s in fields)
    paint = f"""<section class="section" id="paint" aria-labelledby="paint-h">
<div class="wrap"><div class="grid"><h2 class="span-5" id="paint-h">Paint for any room, common sizes beside it</h2>
<p class="span-6 start-7">Pick a room on the left or type your own size. Each door takes off {door} sq ft and each window {window}, and a gallon covers about {gal} sq ft a coat. <a class="link" href="#method">See how the math works</a></p></div>
<div class="ui app" data-ui="">
<div class="app__pane app__pane--list"><div class="pick" role="group" aria-label="Common room sizes"><div class="pick__head"><b>{n} room sizes</b><span>two coats, 8 ft</span></div>{picks}</div></div>
<div class="app__pane app__pane--open"><form class="calc" onsubmit="return false" aria-label="Paint calculator">
<div class="calc__fields">{fh}</div>
<div class="calc__out" aria-live="polite"><span id="rm-what"></span><output id="rm-out"></output><span id="rm-buy"></span></div>
<table><thead><tr><th>Ceiling</th><th>Wall area</th><th>Paint</th></tr></thead><tbody id="rm-table"></tbody></table>
</form></div></div></div>
<script>(()=>{{const $=i=>document.getElementById(i),v=i=>parseFloat($(i).value)||0,G={gal},D={door},W={window},r=x=>(Math.round(x*10)/10).toString();
function area(h){{return Math.max(0,2*(v("rm-l")+v("rm-w"))*h-v("rm-d")*D-v("rm-win")*W)}}
function run(){{const c=v("rm-c")||1,a=area(v("rm-h")),g=a*c/G;$("rm-what").textContent=Math.round(a)+" sq ft of wall, "+c+" coat"+(c==1?"":"s");
$("rm-out").innerHTML=r(g)+" gal<em>buy "+Math.ceil(g)+" gallon"+(Math.ceil(g)==1?"":"s")+"</em>";$("rm-buy").textContent="Ceiling not included: "+Math.round(v("rm-l")*v("rm-w"))+" sq ft more if you paint it.";
$("rm-table").innerHTML=[8,9,10].map(h=>"<tr><td>"+h+" ft</td><td>"+Math.round(area(h))+" sq ft</td><td>"+r(area(h)*c/G)+" gal</td></tr>").join("");
const k=v("rm-l")+"x"+v("rm-w");document.querySelectorAll("[data-room]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.room===k?"true":"false"))}}
document.querySelectorAll(".calc input").forEach(i=>i.addEventListener("input",run));
document.querySelectorAll("[data-room]").forEach(b=>b.addEventListener("click",()=>{{const p=b.dataset.room.split("x");$("rm-l").value=p[0];$("rm-w").value=p[1];run()}}));run()}})()</script>
</section>"""

    # ---- bento: the other five calculators
    def note(t, lines, big):
        r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in lines)
        return f'<div class="tw__note" aria-hidden="true"><h5>{t}</h5>{r}<div class="tw__big">{big}</div></div>'
    cards = [
        ("span-6", "/tile-calculator/", "Tile calculator for floors and walls", "Floor or wall, any tile size, 10% extra for cuts. A 10 × 8 ft floor in 12-inch tiles takes 88.",
         note("Tile · 10 × 8 ft floor", [("Tile", "12 × 12 in"), ("Tiles per box", "10")], "88 tiles<small>9 boxes</small>")),
        ("span-6", "/flooring-calculator/", "Flooring calculator with waste", "A 14 × 12 ft room with 10% extra is 185 sq ft.",
         rlist([("Room, 14 × 12 ft", "168 sq ft"), ("Extra for waste, 10%", "17 sq ft"), ("To order", "185 sq ft")])),
        ("span-4", "/mulch-calculator/", "Mulch calculator in bags", "A 20 × 4 ft bed, 3 in deep, takes ten 2 cu ft bags.",
         note("Mulch", [("Volume", "20 cu ft")], "0.74 yd³")),
        ("span-4", "/concrete-calculator/", "Concrete calculator in 80 lb bags", "A 10 × 10 ft slab, 4 in thick, takes 62 bags with 10% extra.",
         rlist([("Slab, 10 × 10 ft × 4 in", "33.3 cu ft"), ("In cubic yards", "1.23 yd³"), ("80 lb bags, +10%", "62")])),
        ("span-4", "/wallpaper-calculator/", "Wallpaper calculator in rolls", "A 12 × 10 ft room with 8 ft walls takes 7 double rolls.",
         note("Wallpaper", [("Wall", "298 sq ft")], "7 rolls")),
    ]
    ch = [f'<a class="card card--row card--open {sp}" href="{h}"><h3>{t}</h3><p>{p}</p><div class="panel{" ui-list" if "tw__list" in nt else " ui-note"}{" panel--low at-low" if k in (2, 4) else ""}" data-ui="">{nt}</div></a>' for k, (sp, h, t, p, nt) in enumerate(cards)]
    tools = f"""<section class="section" id="tools" aria-labelledby="tools-h">
<div class="wrap"><div class="section-head"><h2 id="tools-h">Five more calculators. <span class="muted">Floors, walls, beds and slabs.</span></h2></div>
<div class="grid tools-grid">{"".join(ch)}</div></div>
</section>"""

    # ---- the method beside the living room photograph (liquid-hover)
    method = f"""<section class="section" id="method" aria-labelledby="method-h">
<div class="wrap"><div class="grid">
<div class="span-5 stack-4"><h2 id="method-h">How the paint number is worked out</h2>
<ol class="rows method-rows">
<li><span class="rows__name">Wall area<small>The room's perimeter times the ceiling height</small></span><span class="rows__value">{round(2*24*8)} sq ft</span></li>
<li><span class="rows__name">Doors and windows<small>{door} sq ft off a door, {window} off a window</small></span><span class="rows__value">−{door + 2*window} sq ft</span></li>
<li><span class="rows__name">Coats<small>The wall area times the number of coats</small></span><span class="rows__value">× 2</span></li>
<li><span class="rows__name">Coverage<small>Divided by {gal} sq ft a gallon, rounded up to buy</small></span><span class="rows__value">{fmt(g12)} gal</span></li>
</ol></div>
<figure class="span-6 start-7 frame frame--photo method__photo" data-moment="liquid-hover" data-moment-opts='{{"strength": 0.7}}'>{img("photo-f96451332-960.jpg", "A living room with a wood floor, a patterned rug and an open kitchen behind it", 960, 640, cls="frame__img", sizes="(max-width: 1023px) 100vw, 60vw", big=("photo-f96451332.jpg", 1280))}</figure>
</div></div>
</section>"""

    links = "".join(f'<a href="/paint-for-{l}x{w}-room/">{l} × {w} ft room<span>{fmt(paint_needed(l, w)[1])} gal</span></a>' for l, w in rooms)
    rooms_s = f"""<section class="section" id="rooms" aria-labelledby="rooms-h">
<div class="wrap"><div class="section-head"><h2 id="rooms-h">Paint for {n} room sizes. <span class="muted">Each page has the chart for 8, 9 and 10 ft ceilings.</span></h2></div>
<div class="grid"><nav class="links-grid span-8" aria-label="Paint by room size">{links}</nav>
<div class="panel rooms__panel span-4 start-9" data-ui="">{rlist([(f"12 × 14 ft room, {c} ft", fmt(paint_needed(12, 14, c)[1]) + " gal") for c in (8, 9, 10)])}</div></div></div>
</section>"""

    faqs = faq([
        ("How much does one gallon of paint cover?", f"About {gal} sq ft a coat on smooth, primed walls. Textured or porous walls take more, so check the coverage printed on the can."),
        ("Do I need two coats?", "Two coats is the usual advice, and it matters most for a color change. The calculator takes any number of coats."),
        ("Does the paint figure include the ceiling?", "No, walls only. A 12 × 12 ceiling is another 144 sq ft, about 0.4 gallon a coat."),
        ("How much extra tile should I buy?", "About 10% for straight layouts and 15% or more for diagonal or herringbone patterns."),
        ("Is Room Math free?", "Yes. Every calculator runs in your browser, with nothing to sign up for."),
    ], "Coverage, coats and extra for cuts, answered briefly.", '<a class="link" href="/about/">Read about Room Math</a>',
       note("Ceiling paint · 12 × 12 ft", [("Ceiling", "144 sq ft"), ("Coverage", f"{gal} sq ft a gallon")], f"{fmt(144 / gal)} gal<small>a coat</small>"))

    menu = ('<div class="menu-col span-3"><p class="t-label">Indoors</p><a href="#paint">Paint<span>Gallons for any room</span></a>'
            '<a href="/tile-calculator/">Tile<span>Tiles and boxes</span></a><a href="/flooring-calculator/">Flooring<span>Square feet with waste</span></a></div>'
            '<div class="menu-col span-3"><p class="t-label">More</p><a href="/wallpaper-calculator/">Wallpaper<span>Double rolls for a room</span></a>'
            '<a href="/mulch-calculator/">Mulch and gravel<span>Cubic yards and bags</span></a><a href="/concrete-calculator/">Concrete<span>Yards and 80 lb bags</span></a></div>'
            f'<a class="menu-card span-3 start-10" href="#rooms"><div class="panel">{note("12 × 14 ft room", [("Two coats", "8 ft ceiling")], fmt(paint_needed(12, 14)[1]) + " gal")}</div>'
            f'<span class="t-card">Room sizes</span><span class="t-small muted">Paint for {n} common rooms</span></a>')
    nav = nav_mega("Room Math", LOGO, [("Paint", "#paint"), ("Tools", "#tools"), ("Method", "#method"), ("Rooms", "#rooms"), ("Questions", "#faq")], menu, ACT)
    footer = footer_closing("footer closing footer--statement",
                            close_word("Calculate the paint for your room", "Free, no account, results as you type.", ACT, "Room Math"),
                            "Room Math", LOGO, "Material calculators for home projects.",
                            [("Paint", [("Calculator", "#paint"), ("Room sizes", "#rooms"), ("Method", "#method")]),
                             ("Floors", [("Tile", "/tile-calculator/"), ("Flooring", "/flooring-calculator/")]),
                             ("Outdoors", [("Mulch", "/mulch-calculator/"), ("Concrete", "/concrete-calculator/")]),
                             ("Site", [("Wallpaper", "/wallpaper-calculator/"), ("Questions", "#faq"), ("About", "/about/")])],
                            CREDITS)
    page_css = """
.nav__logo .logo-svg{width:22px;height:22px;margin-right:8px}
.rm-piece{padding:20px 22px;background:#fff}.rm-piece .tw__line{justify-content:space-between;border-bottom:1px solid #ece8e1;padding-bottom:8px}
.rm-piece .tw__line span{color:#6b665e}.rm-piece .tw__big{margin-top:auto}.rm-piece .tw__big:empty{display:none}.ly-collage .tw__note{display:flex;flex-direction:column}
.panel>.tw__note .tw__line{justify-content:space-between}.panel>.tw__note .tw__line span{color:#6b665e}
#tools .panel{--p-h:172px;--ay:20px;background:var(--surface)}#tools .card>.panel{margin-top:20px}.tools-grid{row-gap:var(--gutter)}#tools .card--row>p{min-height:0}
.method__photo{margin:0;height:100%;min-height:600px}
@media (max-width:1023px){.method__photo{min-height:0;height:auto;aspect-ratio:3/2}}
.rooms__panel{--p-h:100%;height:100%}.rooms__panel>.tw__list{top:50%;transform:translateY(-50%)}@media (max-width:1023px){.rooms__panel{--p-h:200px;height:auto;margin-top:var(--s-5)}.rooms__panel>.tw__list{top:var(--ay,32px);transform:none}}
.hero--triptych .hero__cta .btn{height:var(--btn-h);font-size:var(--t-body);padding-inline:var(--s-5)}
#rooms .links-grid{--lc:2}.method__photo img{width:100%;height:100%;object-fit:cover}
.method-rows{margin:var(--s-5) 0 0;padding:0}
@media (max-width:639px){#tools{--hm:2}#tools .panel{--p-h:158px;--ay:12px}#tools .card>.panel{margin-top:14px}.nav__actions .btn{padding-inline:14px}.nav__logo .logo-svg{margin-right:6px}.close__word{font-size:clamp(48px,15vw,96px)}}
"""
    write_home(out, STATIC, radius="sharp", buttons="solid", ground="sand",
               title="Room Math: paint, tile and mulch calculators for DIY projects",
               desc="Work out the gallons of paint for a room, the tiles and boxes for a floor, and the bags of mulch or concrete for a project, with free calculators that run in your browser.",
               url=site_url, css_block=open(os.path.join(ROOT, "sites", "deals", "roommath.html"), encoding="utf-8").read(),
               moments=("liquid-hover",), page_css=page_css,
               deal_comment="type: software (a free web tool) · deal: hero triptych, nav-mega, close-word, footer-statement, rhythm space, buttons solid, mark: the client's house logo, ground sand · palette cobalt-on-sand, type instrument · moments: liquid-hover (#method) · no shader effect",
               nav=nav, main="\n".join([hero, paint, tools, method, rooms_s, faqs]), footer=footer, ads=ads)
