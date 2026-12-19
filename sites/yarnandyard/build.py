"""Yarn & Yard: knitting, crochet and sewing calculators. Run: python3 sites/yarnandyard/build.py"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import Site, card, field, select, table, links, tools, fmt, esc, qa

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<circle cx="11" cy="12" r="7"/><path d="M5.5 9.5c3 1 7.5.5 11-2M4.5 13c4 1.5 9 1 12.5-1.5M7 17.5c3-.5 6-2 8.5-4.5" stroke="#8A4F7D"/>'
        '<path d="M17 18l4 3"/></svg>')
S = Site("yarnandyard", "Yarn & Yard", "https://yarnandyard.pages.dev", "#8A4F7D", "#F1E4EE", LOGO,
         [("Yarn", "/yarn-calculator/"), ("Needles", "/knitting-needle-sizes/"), ("Fabric", "/fabric-calculator/")],
         "Free knitting, crochet and sewing calculators.")

SKEIN = {"fingering": 400, "dk": 230, "worsted": 210, "bulky": 125}  # typical yards in a 100 g skein
WEIGHTS = {"fingering": "Fingering (1)", "dk": "DK (3)", "worsted": "Worsted (4)", "bulky": "Bulky (5)"}
projects = json.load(open(os.path.join(HERE, "data", "projects.json")))
plinks = [(f"Yarn for {p['name'].lower()}", f"/how-much-yarn-for-{p['slug']}/") for p in projects]

TOOLS = [("Yarn Calculator", "Yards for hats, scarves, blankets and more", "/yarn-calculator/"),
         ("Skein Calculator", "How many skeins to buy", "/skein-calculator/"),
         ("Needle Size Chart", "US to metric knitting needles", "/knitting-needle-sizes/"),
         ("Crochet Hook Chart", "Letter and metric hook sizes", "/crochet-hook-sizes/"),
         ("Fabric Calculator", "Yards to meters and width changes", "/fabric-calculator/"),
         ("Yarn Weight Chart", "Lace to jumbo, with needle ranges", "/yarn-weight-chart/")]

S.urls.append("/")  # the home page is written by home_page.py, after CYC below

data_js = "const P=" + json.dumps({p["slug"]: [p["name"], p["yards"]] for p in projects}) + ";"
yarn_js = data_js + """const p=P[s('p')],r=p[1][s('y')];if(!r){o.innerHTML='<small>'+p[0]+'</small>—<em>not usually made in this weight</em>';return}
o.innerHTML='<small>'+p[0].toLowerCase()+'</small>'+r[0]+'–'+r[1]+' yd<em>'+Math.round(r[0]*0.9144)+'–'+Math.round(r[1]*0.9144)+' m</em>'"""


def yarn_card(sel="beanie", w="worsted"):
    return card([[select("p", "Project", [(p["slug"], p["name"]) for p in projects], sel), select("y", "Yarn weight", list(WEIGHTS.items()), w)]], yarn_js)


rows = [[esc(p["name"])] + [(f"{p['yards'][k][0]}–{p['yards'][k][1]}" if k in p["yards"] else "—") for k in WEIGHTS] for p in projects]
S.add("/yarn-calculator/", "Yarn Calculator – How Much Yarn Do I Need?",
      "Estimate yards of yarn for a beanie, scarf, blanket, socks or sweater in fingering, DK, worsted or bulky weight.",
      yarn_card() + "<h2>Yardage chart (yards)</h2>" + table(["Project", "Fingering", "DK", "Worsted", "Bulky"], rows)
      + "<p class='note'>Ranges are typical for knitting at standard gauge. Crochet usually uses 20–30% more yarn. Textured stitches and cables use more too.</p>",
      eyebrow="Yarn", h1="Yarn Calculator", lede="Typical yardage for common projects in each yarn weight.")

for p in projects:
    path = f"/how-much-yarn-for-{p['slug']}/"
    w = p["yards"].get("worsted") or p["yards"].get("dk")
    wname = "worsted" if "worsted" in p["yards"] else "DK"
    trows = [[WEIGHTS[k], f"{v[0]}–{v[1]} yd", f"{round(v[0]*0.9144)}–{round(v[1]*0.9144)} m"] for k, v in p["yards"].items()]
    name_l = p["name"].lower()
    S.add(path, f"How Much Yarn for a {p['name']}? – Yardage by Yarn Weight",
          f"A {name_l} ({p['size']}) takes about {w[0]}–{w[1]} yards of {wname} yarn. See yardage for every yarn weight.",
          f"<p class='answer'><strong>A {esc(name_l)} ({esc(p['size'])}) takes about {w[0]}–{w[1]} yards of {wname} yarn.</strong> "
          "Thinner yarn needs more yardage; bulkier yarn needs less.</p>"
          + yarn_card(p["slug"], "worsted" if "worsted" in p["yards"] else "dk")
          + "<h2>By yarn weight</h2>" + table(["Yarn weight", "Yards", "Meters"], trows)
          + "<p class='note'>Buy one extra skein from the same dye lot, so you never run short with a color mismatch.</p>"
          + "<h2>How many skeins to buy</h2>" + table(["Yarn weight", "Typical skein", "Skeins"],
              [[WEIGHTS[k], f"{SKEIN[k]} yd", str(-(-v[1] // SKEIN[k]))] for k, v in p["yards"].items()])
          + "<p>Skein counts use the top of each range and a typical 100 g skein. Labels vary a lot, so divide by the yardage printed on your yarn, "
            "or use the <a href='/skein-calculator/'>skein calculator</a>.</p>"
          + qa([(f"How much yarn do I need for a {name_l}?", f"About {w[0]}–{w[1]} yards of {wname} yarn for a {esc(p['size'])} {esc(name_l)}."),
                (f"How many skeins of {wname} yarn for a {name_l}?", f"About {-(-w[1] // SKEIN['worsted' if wname == 'worsted' else 'dk'])} skeins of {SKEIN['worsted' if wname == 'worsted' else 'dk']} yards each, plus one spare from the same dye lot."),
                (f"Does a crocheted {name_l} use more yarn?", "Yes. Crochet usually takes about 20–30% more yarn than knitting the same item at a similar gauge."),
                ("Can I use a different yarn weight than my pattern says?", "Only if you match the pattern's gauge. Knit a swatch first; a different weight changes the size, drape and the yardage you need.")])
          + "<h2>Other projects</h2>" + links([x for x in plinks if x[1] != path]),
          eyebrow="Yarn", h1=f"Yarn for a {esc(p['name'])}", crumbs=[("Yarn Calculator", S.url + "/yarn-calculator/")])

S.add("/skein-calculator/", "Skein Calculator – How Many Skeins of Yarn Do I Need?",
      "Calculate how many skeins or balls of yarn to buy from the yardage your pattern needs and the yards per skein on the label.",
      card([[field("n", "Yards needed", 900, "1"), field("y", "Yards per skein", 220, "1")], [field("e", "Extra (%)", 10, "1")]],
           """const k=v('n')*(1+v('e')/100)/(v('y')||1);o.innerHTML='<small>'+Math.round(v('n')*(1+v('e')/100))+' yards with extra</small>'+Math.ceil(k)+' skeins<em>'+k.toFixed(1)+' exact</em>'"""),
      eyebrow="Yarn", h1="Skein Calculator", lede="Turn your pattern's yardage into skeins, with a little extra for safety.")

NEEDLES = [("0", 2), ("1", 2.25), ("1.5", 2.5), ("2", 2.75), ("2.5", 3), ("3", 3.25), ("4", 3.5), ("5", 3.75), ("6", 4), ("7", 4.5), ("8", 5),
           ("9", 5.5), ("10", 6), ("10.5", 6.5), ("11", 8), ("13", 9), ("15", 10), ("17", 12), ("19", 15), ("35", 19), ("50", 25)]
S.add("/knitting-needle-sizes/", "Knitting Needle Size Chart – US to Metric (mm)",
      "Knitting needle size conversion chart from US sizes to millimeters, from US 0 (2 mm) to US 50 (25 mm).",
      table(["US size", "Metric"], [[f"US {u}", f"{fmt(m, 2)} mm"] for u, m in NEEDLES])
      + "<p class='note'>Metric size is the true diameter. When a pattern gives both, trust the millimeters.</p>",
      eyebrow="Knitting", h1="Knitting Needle Sizes", lede="US needle sizes and their metric diameters.")

HOOKS = [("B-1", 2.25), ("C-2", 2.75), ("D-3", 3.25), ("E-4", 3.5), ("F-5", 3.75), ("G-6", 4), ("7", 4.5), ("H-8", 5), ("I-9", 5.5),
         ("J-10", 6), ("K-10½", 6.5), ("L-11", 8), ("M/N-13", 9), ("N/P-15", 10)]
S.add("/crochet-hook-sizes/", "Crochet Hook Size Chart – US Letter to Metric (mm)",
      "Crochet hook size conversion chart from US letter sizes to millimeters, B-1 (2.25 mm) through N/P-15 (10 mm).",
      table(["US size", "Metric"], [[u, f"{fmt(m, 2)} mm"] for u, m in HOOKS]),
      eyebrow="Crochet", h1="Crochet Hook Sizes", lede="US letter hook sizes and their metric equivalents.")

CYC = [("0", "Lace", "1.5–2.25 mm"), ("1", "Super Fine (fingering, sock)", "2.25–3.25 mm"), ("2", "Fine (sport)", "3.25–3.75 mm"),
       ("3", "Light (DK)", "3.75–4.5 mm"), ("4", "Medium (worsted, aran)", "4.5–5.5 mm"), ("5", "Bulky", "5.5–8 mm"),
       ("6", "Super Bulky", "8–12.75 mm"), ("7", "Jumbo", "12.75 mm and up")]
# The home page is its own design (home_page.py); the tool pages keep the document layout.
sys.path.insert(0, HERE)
from home_page import build_home  # noqa: E402
build_home(S.out, projects, WEIGHTS, CYC, S.url,
           f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={S.ads}" crossorigin="anonymous"></script>' if S.ads else "")

S.add("/yarn-weight-chart/", "Yarn Weight Chart – Lace to Jumbo With Needle Sizes",
      "Yarn weight categories 0 to 7 (lace, fingering, sport, DK, worsted, bulky, super bulky, jumbo) with recommended knitting needle sizes.",
      table(["Number", "Weight", "Needles"], [list(r) for r in CYC]),
      eyebrow="Yarn", h1="Yarn Weight Chart", lede="The standard yarn weight numbers on labels, and which needles suit each.")

S.add("/fabric-calculator/", "Fabric Calculator – Yards to Meters and Width Conversion",
      "Convert fabric yardage to meters and recalculate how much you need when your fabric is a different width than the pattern calls for.",
      card([[field("l", "Pattern calls for (yards)", 2), field("pw", "Pattern fabric width (in)", 45, "1")], [field("fw", "Your fabric width (in)", 60, "1")]],
           """const n=v('l')*v('pw')/(v('fw')||1);o.innerHTML='<small>'+v('l')+' yd at '+v('pw')+' in = '+(v('l')*0.9144).toFixed(2)+' m</small>'+(Math.ceil(n*8)/8).toFixed(2)+' yd<em>at '+v('fw')+' in wide</em>'""")
      + "<p class='note'>Width conversion works for simple pattern pieces. Directional prints and large pieces may need extra; when in doubt, round up.</p>",
      eyebrow="Sewing", h1="Fabric Calculator", lede="Convert yards and meters, and adjust yardage for a different fabric width.")

S.entities = [p['name'] for p in projects]
S.finish("Yarn & Yard is a free set of calculators for knitters, crocheters and sewists. Yardage figures are typical estimates; your pattern and gauge come first.")
