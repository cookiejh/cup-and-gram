"""Room Math: home improvement material calculators. Run: python3 sites/roommath/build.py"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import Site, card, field, select, table, links, tools, fmt, esc, qa

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M9 20v-5h6v5" stroke="#3D5A80"/></svg>')
S = Site("roommath", "Room Math", "https://roommath.pages.dev", "#3D5A80", "#E3EAF3", LOGO,
         [("Paint", "/paint-calculator/"), ("Tile", "/tile-calculator/"), ("Mulch", "/mulch-calculator/")],
         "Free home project calculators.")

GAL = 350        # sq ft one gallon covers, typical for interior latex paint on smooth walls
DOOR, WINDOW = 20, 15  # sq ft deducted per door / window

TOOLS = [
    ("Paint Calculator", "Gallons of paint for any room", "/paint-calculator/"),
    ("Tile Calculator", "Tiles and boxes for a floor or wall", "/tile-calculator/"),
    ("Flooring Calculator", "Square feet with waste allowance", "/flooring-calculator/"),
    ("Mulch & Gravel", "Cubic yards and bags", "/mulch-calculator/"),
    ("Concrete Calculator", "Cubic yards and 80 lb bags", "/concrete-calculator/"),
    ("Wallpaper Calculator", "Rolls for a room", "/wallpaper-calculator/"),
]

paint_js = f"""const L=v('l'),W=v('w'),H=v('h'),c=v('c')||1;let a=2*(L+W)*H-v('d')*{DOOR}-v('win')*{WINDOW};if(a<0)a=0;
const g=a*c/{GAL};o.innerHTML='<small>'+Math.round(a)+' sq ft of wall · '+c+' coat'+(c==1?'':'s')+'</small>'+(Math.ceil(g*4)/4).toFixed(2).replace(/\\.?0+$/,'')+' gal<em>buy '+Math.ceil(g)+' gallon'+(Math.ceil(g)==1?'':'s')+'</em>'"""


def paint_card(l=12, w=12, h=8):
    return card([[field("l", "Length (ft)", l), field("w", "Width (ft)", w)], [field("h", "Ceiling height (ft)", h), field("c", "Coats", 2, "1")],
                 [field("d", "Doors", 1, "1"), field("win", "Windows", 2, "1")]], paint_js)


def paint_needed(l, w, h=8, doors=1, windows=2, coats=2):
    area = max(0, 2 * (l + w) * h - doors * DOOR - windows * WINDOW)
    return area, area * coats / GAL


rooms = json.load(open(os.path.join(HERE, "data", "rooms.json")))
room_links = [(f"{l}×{w} room", f"/paint-for-{l}x{w}-room/") for l, w in rooms]

# The home page is its own design (home.py); the tool pages below keep the document layout.
sys.path.insert(0, HERE)
from home_page import build_home  # noqa: E402
build_home(S.out, rooms, paint_needed, GAL, DOOR, WINDOW, S.url,
           f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={S.ads}" crossorigin="anonymous"></script>' if S.ads else "")
S.urls.append("/")

S.add("/paint-calculator/", "Paint Calculator – How Many Gallons Do I Need?",
      "Calculate how many gallons of paint you need for a room from its length, width, ceiling height, doors, windows and number of coats.",
      paint_card() + f"<h2>How it works</h2><ul class='steps'><li>Wall area = perimeter × ceiling height.</li>"
      f"<li>Each door removes about {DOOR} sq ft and each window about {WINDOW} sq ft.</li>"
      f"<li>One gallon covers about {GAL} sq ft per coat on smooth, primed walls. Textured or porous surfaces need more.</li></ul>"
      + qa([("How many square feet does a gallon of paint cover?", f"About {GAL} sq ft per coat on smooth, primed walls. Textured or porous surfaces cover less."),
          ("How do I measure a room for paint?", "Measure the length and width of the floor and the ceiling height. The calculator works out the wall area from the perimeter and takes off doors and windows."),
          ("Should I include the ceiling?", "No. This calculator is for walls. A ceiling's area is simply length × width, and ceiling paint is usually bought separately.")])
      + "<h2>Paint for common room sizes</h2>" + links(room_links),
      eyebrow="Paint", h1="Paint Calculator", lede="Enter your room size to see how many gallons of wall paint to buy.")

for l, w in rooms:
    area, gal = paint_needed(l, w)
    one = area / GAL
    rows = [[f"{h} ft", f"{round(max(0, 2*(l+w)*h-DOOR-2*WINDOW))} sq ft", f"{fmt(max(0,2*(l+w)*h-DOOR-2*WINDOW)*2/GAL)} gal"] for h in (8, 9, 10)]
    S.add(f"/paint-for-{l}x{w}-room/", f"How Much Paint for a {l}x{w} Room? – Gallons Calculator",
          f"A {l}x{w} room with 8 ft ceilings needs about {fmt(gal)} gallons of paint for two coats. See the chart for 9 and 10 ft ceilings.",
          f"<p class='answer'><strong>A {l}×{w} ft room with 8 ft ceilings needs about {fmt(gal)} gallons of paint for two coats</strong> "
          f"({fmt(one)} gallons for one coat). That assumes one door and two windows, with about {round(area)} sq ft of paintable wall.</p>"
          + paint_card(l, w) + "<h2>By ceiling height (2 coats)</h2>" + table(["Ceiling", "Wall area", "Paint"], rows)
          + f"<p class='note'>Ceilings are extra: a {l}×{w} ceiling is {l*w} sq ft, about {fmt(l*w/GAL)} gallon per coat.</p>"
          + f"<h2>How this is worked out</h2><p>The four walls of a {l}×{w} ft room add up to {2*(l+w)} ft of perimeter. At an 8 ft ceiling height "
            f"that is {2*(l+w)*8} sq ft of wall. Taking off about {DOOR} sq ft for one door and {WINDOW} sq ft for each of two windows leaves "
            f"about {round(area)} sq ft to paint. One gallon of interior wall paint covers roughly {GAL} sq ft per coat on smooth, primed walls, "
            f"so two coats need about {round(area*2)} ÷ {GAL} = {fmt(gal)} gallons.</p>"
          + "<h2>Before you buy</h2><ul class='steps'><li>Round up to whole gallons. A little leftover paint is useful for touch-ups later.</li>"
            "<li>Prime new drywall, patched areas, or walls where you are covering a dark color with a light one. Primer can save a finish coat.</li>"
            "<li>Rough, textured or very porous walls soak up more paint, so check the coverage range printed on the can and plan toward the low end.</li>"
            "<li>Trim, doors and ceilings usually take a different sheen or color, so buy those separately.</li></ul>"
          + qa([(f"How much paint do I need for a {l}x{w} room?", f"About {fmt(gal)} gallons for two coats on 8 ft walls with one door and two windows, or {fmt(one)} gallons for a single coat."),
                (f"How much paint for a {l}x{w} room with 9 ft ceilings?", f"About {fmt(max(0,2*(l+w)*9-DOOR-2*WINDOW)*2/GAL)} gallons for two coats."),
                (f"How much paint for the ceiling of a {l}x{w} room?", f"The ceiling is {l*w} sq ft, so about {fmt(l*w/GAL)} gallon per coat, or {fmt(l*w*2/GAL)} gallons for two coats."),
                ("Do I need two coats of paint?", "Usually yes. Two coats give even color and better durability, especially when changing colors. A single coat can be enough when repainting the same color over a sound, clean surface.")])
          + "<h2>Other room sizes</h2>" + links([x for x in room_links if x[1] != f"/paint-for-{l}x{w}-room/"]),
          eyebrow="Paint", h1=f"Paint for a {l}×{w} Room", crumbs=[("Paint Calculator", S.url + "/paint-calculator/")])

S.add("/tile-calculator/", "Tile Calculator – How Many Tiles Do I Need?",
      "Calculate how many tiles and boxes you need for a floor or wall, including a waste allowance for cuts.",
      card([[field("l", "Area length (ft)", 10), field("w", "Area width (ft)", 8)], [field("tl", "Tile length (in)", 12), field("tw", "Tile width (in)", 12)],
            [field("wa", "Waste (%)", 10, "1"), field("bx", "Tiles per box", 10, "1")]],
           """const a=v('l')*v('w'),t=v('tl')*v('tw')/144||1,n=Math.ceil(a/t*(1+v('wa')/100));
o.innerHTML='<small>'+a.toFixed(0)+' sq ft incl. '+v('wa')+'% waste</small>'+n+' tiles<em>'+(v('bx')?Math.ceil(n/v('bx'))+' boxes':'')+'</em>'""")
      + "<p class='note'>Use 10% waste for straight layouts and 15% or more for diagonal or herringbone patterns.</p>",
      eyebrow="Tile", h1="Tile Calculator", lede="Tiles and boxes for any floor or wall, with extra for cuts and breakage.")

S.add("/flooring-calculator/", "Flooring Calculator – Square Feet With Waste",
      "Calculate square footage of flooring to buy for laminate, vinyl plank or hardwood, including waste.",
      card([[field("l", "Room length (ft)", 14), field("w", "Room width (ft)", 12)], [field("wa", "Waste (%)", 10, "1"), field("bx", "Sq ft per box", 20)]],
           """const a=v('l')*v('w'),t=a*(1+v('wa')/100);o.innerHTML='<small>'+a.toFixed(0)+' sq ft room</small>'+Math.ceil(t)+' sq ft<em>'+(v('bx')?Math.ceil(t/v('bx'))+' boxes':'')+'</em>'"""),
      eyebrow="Flooring", h1="Flooring Calculator", lede="How much laminate, vinyl plank or hardwood to order.")

S.add("/mulch-calculator/", "Mulch & Gravel Calculator – Cubic Yards and Bags",
      "Calculate cubic yards of mulch, gravel or soil and how many 2 cu ft bags you need from area and depth.",
      card([[field("l", "Length (ft)", 20), field("w", "Width (ft)", 4)], [field("d", "Depth (in)", 3), select("b", "Bag size", [("2", "2 cu ft"), ("3", "3 cu ft"), ("1.5", "1.5 cu ft")], "2")]],
           """const cf=v('l')*v('w')*v('d')/12,cy=cf/27;o.innerHTML='<small>'+cf.toFixed(1)+' cubic feet</small>'+cy.toFixed(2)+' yd³<em>'+Math.ceil(cf/v('b'))+' bags</em>'""")
      + table(["Depth", "Covers per cubic yard"], [["2 in", "162 sq ft"], ["3 in", "108 sq ft"], ["4 in", "81 sq ft"]]),
      eyebrow="Landscaping", h1="Mulch & Gravel Calculator", lede="Cubic yards and bag counts for beds, paths and driveways.")

S.add("/concrete-calculator/", "Concrete Calculator – Cubic Yards and 80 lb Bags",
      "Calculate concrete for a slab or patio in cubic yards and the number of 80 lb or 60 lb premix bags.",
      card([[field("l", "Length (ft)", 10), field("w", "Width (ft)", 10)], [field("t", "Thickness (in)", 4), select("b", "Bag", [("0.6", "80 lb bag"), ("0.45", "60 lb bag")], "0.6")]],
           """const cf=v('l')*v('w')*v('t')/12;o.innerHTML='<small>'+cf.toFixed(1)+' cubic feet</small>'+(cf/27).toFixed(2)+' yd³<em>'+Math.ceil(cf*1.1/v('b'))+' bags (+10%)</em>'""")
      + "<p class='note'>An 80 lb bag of premixed concrete yields about 0.6 cubic feet; a 60 lb bag about 0.45 cubic feet.</p>",
      eyebrow="Concrete", h1="Concrete Calculator", lede="Slab, patio or footing volume and bag count.")

S.add("/wallpaper-calculator/", "Wallpaper Calculator – How Many Rolls Do I Need?",
      "Estimate how many double rolls of wallpaper you need for a room from its size and ceiling height.",
      card([[field("l", "Room length (ft)", 12), field("w", "Room width (ft)", 10)], [field("h", "Ceiling height (ft)", 8), field("d", "Doors + windows", 3, "1")]],
           """let a=2*(v('l')+v('w'))*v('h')-v('d')*18;if(a<0)a=0;o.innerHTML='<small>'+a.toFixed(0)+' sq ft of wall</small>'+Math.ceil(a/45)+' double rolls<em>allows for pattern match</em>'""")
      + "<p class='note'>A standard US double roll is about 56 sq ft; after trimming and pattern matching, plan on about 45 usable sq ft.</p>",
      eyebrow="Wallpaper", h1="Wallpaper Calculator", lede="Double rolls for a room, with room for pattern matching.")

S.finish("Room Math is a free set of calculators for home improvement projects. Figures are typical estimates; always check coverage on the product label.")
