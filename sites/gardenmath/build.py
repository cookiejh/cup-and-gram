"""Garden Math: raised bed and planting calculators. Run: python3 sites/gardenmath/build.py"""
import json, os, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import Site, card, field, select, table, links, tools, fmt, esc, qa

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M12 21v-8"/><path d="M12 13c0-4 3-7 7-7 0 4-3 7-7 7z" stroke="#3F6B2A"/><path d="M12 15c0-3-2.5-5.5-6-5.5 0 3 2.5 5.5 6 5.5z"/>'
        '<path d="M5 21h14"/></svg>')
S = Site("gardenmath", "Garden Math", "https://gardenmath.pages.dev", "#3F6B2A", "#E4ECDC", LOGO,
         [("Soil", "/raised-bed-soil-calculator/"), ("Spacing", "/plant-spacing-calculator/"), ("Square foot", "/square-foot-gardening-chart/")],
         "Free garden calculators.")

DEPTHS = (6, 8, 10, 12, 18)


def soil(l, w, d):
    cf = l * w * d / 12
    return cf, cf / 27


soil_js = """const cf=v('l')*v('w')*v('d')/12;o.innerHTML='<small>'+cf.toFixed(1)+' cubic feet</small>'+(cf/27).toFixed(2)+' yd³<em>'+Math.ceil(cf/1.5)+' bags of 1.5 cu ft · '+Math.ceil(cf/2)+' of 2 cu ft</em>'"""


def soil_card(l=4, w=8, d=12):
    return card([[field("l", "Length (ft)", l), field("w", "Width (ft)", w)], [field("d", "Soil depth (in)", d)]], soil_js)


beds = json.load(open(os.path.join(HERE, "data", "beds.json")))
blinks = [(f"{l}×{w} raised bed", f"/soil-for-{l}x{w}-raised-bed/") for l, w in beds]

SFG = [("1 per square", ["Tomato (staked)", "Pepper", "Broccoli", "Cabbage", "Cauliflower", "Eggplant"]),
       ("4 per square", ["Leaf lettuce", "Swiss chard", "Parsley", "Basil", "Marigold", "Strawberry"]),
       ("9 per square", ["Spinach", "Beets", "Bush beans", "Garlic", "Turnips"]),
       ("16 per square", ["Carrots", "Radishes", "Green onions"])]

# The home page is its own design (home_page.py); the tool pages below keep the document layout.
sys.path.insert(0, HERE)
from home_page import build_home  # noqa: E402
build_home(S.out, beds, soil, DEPTHS, SFG, S.url,
           f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={S.ads}" crossorigin="anonymous"></script>' if S.ads else "")
S.urls.append("/")

S.add("/raised-bed-soil-calculator/", "Raised Bed Soil Calculator – Cubic Feet, Yards and Bags",
      "Calculate how much soil you need to fill a raised garden bed, in cubic feet, cubic yards and 1.5 or 2 cubic foot bags.",
      soil_card() + "<h2>Common bed sizes</h2>" + links(blinks)
      + "<p class='note'>Soil settles. Add about 10–20% more when filling a new bed, or top it up after the first few waterings.</p>",
      eyebrow="Soil", h1="Raised Bed Soil Calculator", lede="Length × width × depth, turned into bags you can buy.")

for l, w in beds:
    cf, cy = soil(l, w, 12)
    rows = [[f"{d} in", f"{fmt(soil(l, w, d)[0])} cu ft", f"{soil(l, w, d)[1]:.2f} yd³", str(-(-soil(l, w, d)[0] // 1.5).__int__()), str(-(-soil(l, w, d)[0] // 2).__int__())] for d in DEPTHS]
    path = f"/soil-for-{l}x{w}-raised-bed/"
    S.add(path, f"How Much Soil for a {l}x{w} Raised Bed? – Cubic Feet and Bags",
          f"A {l}x{w} raised bed 12 inches deep needs {fmt(cf)} cubic feet of soil ({cy:.2f} cubic yards), about {-(-cf // 2):.0f} bags of 2 cu ft.",
          f"<p class='answer'><strong>A {l}×{w} ft raised bed filled 12 inches deep needs {fmt(cf)} cubic feet of soil</strong> "
          f"({cy:.2f} cubic yards), or about {-(-cf // 2):.0f} bags of 2 cu ft.</p>" + soil_card(l, w)
          + "<h2>By depth</h2>" + table(["Depth", "Volume", "Cubic yards", "1.5 cu ft bags", "2 cu ft bags"], rows)
          + f"<p class='note'>In square foot gardening, a {l}×{w} bed has {l*w} squares.</p>"
          + f"<h2>How this is worked out</h2><p>Volume is length × width × depth. A {l}×{w} ft bed is {l*w} sq ft, and 12 inches is 1 ft, so it holds "
            f"{l*w} × 1 = {fmt(cf)} cubic feet. There are 27 cubic feet in a cubic yard, so that is {cy:.2f} yd³. Bagged soil is sold by the cubic foot, "
            "while bulk soil from a landscape yard is sold by the cubic yard, which is usually cheaper once you need more than a yard or so.</p>"
          + "<h2>What to fill it with</h2><ul class='steps'><li>A common mix is roughly 60% screened topsoil and 40% compost, or a bagged raised-bed mix.</li>"
            "<li>Square foot gardeners often use equal parts compost, peat moss or coconut coir, and vermiculite.</li>"
            "<li>Most vegetables do well in 8–12 inches of good soil; carrots, parsnips and potatoes like 12 inches or more.</li>"
            "<li>Soil settles, so expect to top it up by an inch or two after the first season.</li></ul>"
          + qa([(f"How much soil do I need for a {l}x{w} raised bed?", f"{fmt(cf)} cubic feet ({cy:.2f} cubic yards) to fill it 12 inches deep."),
                (f"How many bags of soil for a {l}x{w} raised bed?", f"About {-(-cf // 1.5):.0f} bags of 1.5 cu ft or {-(-cf // 2):.0f} bags of 2 cu ft at 12 inches deep. Buy 10–20% extra for settling."),
                (f"How much soil for a {l}x{w} bed 6 inches deep?", f"{fmt(soil(l, w, 6)[0])} cubic feet, about {-(-soil(l, w, 6)[0] // 2):.0f} bags of 2 cu ft.")])
          + "<h2>Other bed sizes</h2>" + links([x for x in blinks if x[1] != path]),
          eyebrow="Raised bed soil", h1=f"Soil for a {l}×{w} Raised Bed", crumbs=[("Soil Calculator", S.url + "/raised-bed-soil-calculator/")])

S.add("/plant-spacing-calculator/", "Plant Spacing Calculator – How Many Plants Fit in a Bed?",
      "Calculate how many plants fit in a garden bed at a given spacing, in a square grid or a staggered (triangular) layout.",
      card([[field("l", "Bed length (ft)", 8), field("w", "Bed width (ft)", 4)], [field("sp", "Spacing (in)", 12), select("lay", "Layout", [("sq", "Square grid"), ("tri", "Staggered")], "sq")]],
           """const L=v('l')*12,W=v('w')*12,sp=v('sp')||1;let n;if(s('lay')=='sq'){n=Math.floor(L/sp)*Math.floor(W/sp)}else{const rh=sp*0.866,rows=W>=sp?Math.floor((W-sp)/rh)+1:0;let c=0;for(let r=0;r<rows;r++){c+=Math.floor((L-(r%2?sp/2:0))/sp)}n=c}
o.innerHTML='<small>'+v('l')+' × '+v('w')+' ft at '+sp+' in</small>'+n+' plants<em>'+(s('lay')=='sq'?'square grid':'staggered rows')+'</em>'""")
      + "<p class='note'>Plants sit in from the edges by half the spacing. Staggered rows often fit more plants in wide beds, but can fit fewer in narrow ones, so compare both.</p>",
      eyebrow="Spacing", h1="Plant Spacing Calculator", lede="Seedlings or bulbs: see how many fit before you buy.")

S.add("/square-foot-gardening-chart/", "Square Foot Gardening Chart – Plants per Square",
      "How many plants to put in each square foot: 1, 4, 9 or 16 per square for common vegetables, herbs and flowers.",
      table(["Per square", "Plants"], [[f"<strong>{a}</strong>", ", ".join(b)] for a, b in SFG])
      + "<p class='note'>Vining crops such as cucumbers, squash and melons need a trellis or several squares. These are common starting points; adjust for your variety.</p>",
      eyebrow="Square foot gardening", h1="Plants per Square Foot", lede="The classic 1-4-9-16 spacing for a square foot garden.")

S.add("/compost-calculator/", "Compost Calculator – How Much Compost to Add to a Garden Bed",
      "Calculate cubic feet and bags of compost to spread a given depth over a garden bed or lawn area.",
      card([[field("l", "Length (ft)", 10), field("w", "Width (ft)", 4)], [field("d", "Depth to add (in)", 2)]],
           """const cf=v('l')*v('w')*v('d')/12;o.innerHTML='<small>'+cf.toFixed(1)+' cubic feet</small>'+Math.ceil(cf/1)+' bags<em>of 1 cu ft · '+(cf/27).toFixed(2)+' yd³</em>'""")
      + "<p class='note'>A 1–3 inch layer of compost worked into the top of a bed each season is a common amount.</p>",
      eyebrow="Compost", h1="Compost Calculator", lede="Spread an even layer without running short.")

S.finish("Garden Math is a free set of calculators for home gardeners. Figures are estimates; check bag labels and your local growing conditions.")
shutil.copy(os.path.join(HERE, "..", "..", "static", "gardenmath", "favicon.svg"), S.out)
