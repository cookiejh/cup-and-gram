"""Brew Ratio: coffee brewing calculators. Run: python3 sites/brewratio/build.py"""
import json, os, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import Site, card, field, select, table, links, tools, fmt, esc, qa

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M4 9h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 11h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3" stroke="#8A4B22"/></svg>')
S = Site("brewratio", "Brew Ratio", "https://brewratio-97c.pages.dev", "#8A4B22", "#F3E6DA", LOGO,
         [("Calculator", "/coffee-ratio-calculator/"), ("Methods", "/coffee-ratio-chart/"), ("Cups", "/coffee-for-12-cups/")],
         "Free coffee brewing calculators.")

G_PER_TBSP = 5.3   # level tablespoon of medium-ground coffee, approximate
ML_PER_OZ = 29.5735
methods = json.load(open(os.path.join(HERE, "data", "methods.json")))
mlinks = [(f"{m['name']} ratio", f"/{m['slug']}-coffee-ratio/") for m in methods]
CUPS = (1, 2, 4, 6, 8, 10, 12)
clinks = [(f"Coffee for {c} cup{'s' if c > 1 else ''}", f"/coffee-for-{c}-cups/") for c in CUPS]

ratio_js = f"""const W=v('w')*(s('u')=='oz'?{ML_PER_OZ}:1),r=v('r')||16,g=W/r;o.innerHTML='<small>'+Math.round(W)+' ml water at 1:'+r+'</small>'+g.toFixed(1)+' g coffee<em>≈ '+(g/{G_PER_TBSP}).toFixed(1)+' tbsp</em>'"""


def ratio_card(water=500, unit="ml", r=16):
    return card([[field("w", "Water", water), select("u", "Unit", [("ml", "ml / grams"), ("oz", "fl oz")], unit)], [field("r", "Ratio 1 :", r)]], ratio_js)


# The home page is its own design (home_page.py); the tool pages below keep the document layout.
sys.path.insert(0, HERE)
from home_page import build_home  # noqa: E402
build_home(S.out, methods, CUPS, G_PER_TBSP, ML_PER_OZ, fmt, S.url,
           f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={S.ads}" crossorigin="anonymous"></script>' if S.ads else "")
S.urls.append("/")

S.add("/coffee-ratio-calculator/", "Coffee to Water Ratio Calculator – Grams and Tablespoons",
      "Calculate how much coffee to use for any amount of water at your chosen ratio, in grams and tablespoons.",
      ratio_card() + qa([("What is the golden coffee ratio?", "Around 1:16 to 1:18 for filter coffee, roughly 55–60 g of coffee per liter of water. It is a starting point; adjust to taste."),
                         ("Do I measure water in grams or ml?", "Either. 1 ml of water weighs 1 gram, so the numbers are the same."),
                         ("How many grams is a tablespoon of coffee?", f"About {G_PER_TBSP:g} g for a level tablespoon of medium-ground coffee, though it varies with grind and roast.")])
      + "<p class='note'>Lower ratio numbers (1:12) make stronger coffee; higher numbers (1:18) make lighter coffee. 1 ml of water weighs 1 gram.</p>"
      + "<h2>By brew method</h2>" + links(mlinks),
      eyebrow="Ratio", h1="Coffee Ratio Calculator", lede="Enter your water and ratio to get the dose of coffee.")

S.add("/coffee-ratio-chart/", "Coffee Ratio Chart – Starting Ratios for Every Brew Method",
      "Coffee-to-water ratios, grind sizes and grams per 500 ml for pour-over, drip, French press, AeroPress, Chemex, cold brew and moka pot.",
      table(["Method", "Start at", "Range", "Grind", "Coffee per 500 ml"],
            [[f"<a href='/{m['slug']}-coffee-ratio/'>{esc(m['name'])}</a>", f"1:{m['ratio']}", esc(m["range"]), esc(m["grind"]), f"{fmt(500 / m['ratio'])} g"] for m in methods])
      + "<p class='note'>These are common starting points. Taste, then adjust the ratio by one step at a time.</p>",
      eyebrow="Chart", h1="Coffee Ratio Chart", lede="Where to start for each brewer, and which grind to use.")

S.add("/coffee-grams-to-tablespoons/", "Coffee Grams to Tablespoons – Scoop Without a Scale",
      "Convert grams of ground coffee to tablespoons and coffee scoops. A level tablespoon of medium-ground coffee is about 5 grams.",
      card([[field("g", "Coffee (g)", 30)]], f"""const g=v('g');o.innerHTML='<small>'+g+' g ground coffee</small>'+(g/{G_PER_TBSP}).toFixed(1)+' tbsp<em>'+(g/({G_PER_TBSP}*2)).toFixed(1)+' standard scoops</em>'""")
      + table(["Grams", "Tablespoons", "Scoops (2 tbsp)"], [[f"{g} g", fmt(g / G_PER_TBSP), fmt(g / G_PER_TBSP / 2)] for g in (10, 15, 20, 25, 30, 40, 50, 60)])
      + "<p class='note'>Tablespoon weight varies with grind and roast. A kitchen scale is the most reliable way to repeat a great cup.</p>",
      eyebrow="Conversion", h1="Coffee Grams to Tablespoons", lede="Approximate tablespoons for when the scale is out of reach.")

for m in methods:
    path = f"/{m['slug']}-coffee-ratio/"
    rows = [[f"{w} ml ({w / ML_PER_OZ:.0f} fl oz)", f"{fmt(w / m['ratio'])} g", fmt(w / m["ratio"] / G_PER_TBSP)] for w in (250, 350, 500, 750, 1000)]
    S.add(path, f"{m['name']} Coffee Ratio – Grams of Coffee per Water",
          f"The {m['name'].lower()} coffee ratio starts at 1:{m['ratio']} ({fmt(500 / m['ratio'])} g of coffee for 500 ml of water). Chart, grind size and calculator.",
          f"<p class='answer'><strong>Start at 1:{m['ratio']} for {esc(m['name'].lower())}: {fmt(500 / m['ratio'])} g of coffee for 500 ml of water.</strong> "
          f"Most people like somewhere in {esc(m['range'])}, with a {esc(m['grind'].lower())} grind.</p>" + ratio_card(500, "ml", m["ratio"])
          + "<h2>Amounts</h2>" + table(["Water", "Coffee", "Tablespoons"], rows) + f"<p class='note'>{esc(m['note'])}</p>"
          + f"<h2>Dialing it in</h2><p>A ratio of 1:{m['ratio']} means 1 gram of coffee for every {m['ratio']} grams of water (1 ml of water weighs 1 g). "
            "If the cup tastes weak or sour, use a little more coffee or grind a step finer. If it tastes harsh or bitter, use a little less coffee or grind a step coarser. "
            "Change one thing at a time so you can tell what made the difference.</p>"
          + qa([(f"What is the coffee to water ratio for {m['name'].lower()}?", f"Start at 1:{m['ratio']}, within a range of {esc(m['range'])}."),
                (f"How much coffee for 1 liter of {m['name'].lower()}?", f"About {fmt(1000 / m['ratio'])} g of coffee for 1,000 ml of water at 1:{m['ratio']}."),
                (f"What grind is best for {m['name'].lower()}?", f"{esc(m['grind'])}. Adjust finer for more strength and coarser if the coffee turns bitter.")])
          + "<h2>Other methods</h2>" + links([x for x in mlinks if x[1] != path]),
          eyebrow="Brew method", h1=f"{esc(m['name'])} Ratio", crumbs=[("Coffee Ratio Chart", S.url + "/coffee-ratio-chart/")])

for c in CUPS:
    path = f"/coffee-for-{c}-cups/"
    oz6, mug = c * 6 * ML_PER_OZ, c * 8 * ML_PER_OZ
    g6, g8 = oz6 / 17, mug / 16
    S.add(path, f"How Much Coffee for {c} Cup{'s' if c > 1 else ''}? – Grams and Tablespoons",
          f"For {c} cup{'s' if c > 1 else ''} of coffee (6 fl oz each) use about {fmt(g6)} g, or {fmt(g6 / G_PER_TBSP)} tablespoons, of ground coffee.",
          f"<p class='answer'><strong>For {c} coffee-maker cup{'s' if c > 1 else ''} (6 fl oz each), use about {fmt(g6)} g of ground coffee</strong> — "
          f"roughly {fmt(g6 / G_PER_TBSP)} level tablespoons at a 1:17 ratio.</p>"
          + table(["Cup size", "Water", "Coffee", "Tablespoons"],
                  [["Coffee-maker cup (6 fl oz)", f"{fmt(oz6)} ml", f"{fmt(g6)} g", fmt(g6 / G_PER_TBSP)],
                   ["Mug (8 fl oz)", f"{fmt(mug)} ml", f"{fmt(g8)} g", fmt(g8 / G_PER_TBSP)]])
          + ratio_card(round(oz6), "ml", 17)
          + "<p class='note'>Many coffee makers count a “cup” as 5–6 fl oz, smaller than a typical mug, so a 12-cup carafe holds about 60–72 fl oz.</p>"
          + qa([(f"How many scoops of coffee for {c} cup{'s' if c > 1 else ''}?", f"About {fmt(g6 / G_PER_TBSP / 2)} standard 2-tablespoon scoops ({fmt(g6 / G_PER_TBSP)} level tablespoons) for {c} coffee-maker cup{'s' if c > 1 else ''}."),
                (f"How much coffee for {c} mug{'s' if c > 1 else ''}?", f"For {c} full 8 oz mug{'s' if c > 1 else ''}, use about {fmt(g8)} g of coffee at a 1:16 ratio."),
                ("How do I make the coffee stronger?", "Use a lower ratio number, such as 1:15 instead of 1:17, which means more coffee for the same water.")])
          + "<h2>Other amounts</h2>" + links([x for x in clinks if x[1] != path]),
          eyebrow="Coffee by the cup", h1=f"Coffee for {c} Cup{'s' if c > 1 else ''}")

S.entities = [m['name'] for m in methods]
S.finish("Brew Ratio is a free set of coffee calculators. Ratios are starting points; your beans, grinder and taste come first.")
shutil.copy(os.path.join(HERE, "..", "..", "static", "brewratio", "favicon.svg"), S.out)
