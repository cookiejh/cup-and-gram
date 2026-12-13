"""Static site generator for the kitchen conversion site.

Run: python3 build.py  -> writes the site into ./public
Add an ingredient to data/ingredients.json and rebuild to get new pages.
"""
import json, html, os, shutil
from datetime import date

SITE_NAME = "Cup & Gram"
SITE_URL = os.environ.get("SITE_URL", "https://cup-and-gram.pages.dev")  # change when a custom domain is added
ADSENSE_CLIENT = os.environ.get("ADSENSE_CLIENT", "")  # e.g. ca-pub-xxxxxxxx, empty = no ads

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "public")
FRACTIONS = [("1/8", 0.125), ("1/4", 0.25), ("1/3", 1/3), ("1/2", 0.5), ("2/3", 2/3), ("3/4", 0.75), ("1", 1), ("1 1/2", 1.5), ("2", 2), ("3", 3)]

CSS = """
*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,-apple-system,Segoe UI,sans-serif;color:#2b2b2b;background:#fdfbf7}
header{background:#fff;border-bottom:1px solid #eee}header .w{display:flex;justify-content:space-between;align-items:center}
.w{max-width:760px;margin:0 auto;padding:16px}a{color:#b5523b}h1{font-size:1.9rem;line-height:1.25;margin:.6em 0 .3em}
.logo{font-weight:700;text-decoration:none;color:#2b2b2b;font-size:1.15rem}nav a{margin-left:14px;font-size:.95rem}
.card{background:#fff;border:1px solid #eee;border-radius:12px;padding:20px;margin:18px 0}
label{display:block;font-weight:600;margin:10px 0 4px}input,select{font:inherit;padding:10px;border:1px solid #ccc;border-radius:8px;width:100%}
.row{display:flex;gap:12px}.row>*{flex:1}.result{font-size:1.5rem;font-weight:700;margin-top:14px;color:#b5523b}
table{width:100%;border-collapse:collapse}td,th{padding:8px;border-bottom:1px solid #eee;text-align:left}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}.muted{color:#777;font-size:.9rem}
footer{border-top:1px solid #eee;margin-top:40px}
"""

def page(title, desc, body, path, extra_head=""):
    ads = f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>' if ADSENSE_CLIENT else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE_URL}{path}">{ads}{extra_head}
<style>{CSS}</style></head><body>
<header><div class="w"><a class="logo" href="/">{SITE_NAME}</a><nav><a href="/recipe-scaler/">Recipe Scaler</a><a href="/oven-temperature/">Oven Temps</a></nav></div></header>
<main class="w">{body}</main>
<footer><div class="w muted">© {date.today().year} {SITE_NAME} · Conversions are approximate; weights vary with how ingredients are measured. · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a></div></footer>
</body></html>"""

def fmt(x):
    return f"{x:.0f}" if x >= 10 else f"{x:.1f}".rstrip("0").rstrip(".")

def write(path, content):
    full = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

def converter_js(ings):
    data = json.dumps({i["slug"]: [i["name"], i["g_per_cup"]] for i in ings})
    return f"""<script>
const D={data};
function conv(){{const s=document.getElementById('ing').value,q=parseFloat(document.getElementById('qty').value)||0,
u=document.getElementById('unit').value,g=D[s][1];let cups=u==='cup'?q:u==='tbsp'?q/16:q/48;
let grams=cups*g;document.getElementById('out').textContent=q+' '+u+' '+D[s][0].toLowerCase()+' = '+(grams>=10?grams.toFixed(0):grams.toFixed(1))+' g ('+(grams/28.35).toFixed(2)+' oz)';}}
</script>"""

def converter_form(ings, selected):
    opts = "".join(f'<option value="{i["slug"]}"{" selected" if i["slug"]==selected else ""}>{html.escape(i["name"])}</option>' for i in ings)
    return f"""<div class="card"><label for="ing">Ingredient</label><select id="ing" onchange="conv()">{opts}</select>
<div class="row"><div><label for="qty">Amount</label><input id="qty" type="number" step="any" value="1" oninput="conv()"></div>
<div><label for="unit">Unit</label><select id="unit" onchange="conv()"><option value="cup">cups</option><option value="tbsp">tablespoons</option><option value="tsp">teaspoons</option></select></div></div>
<div class="result" id="out"></div></div>{converter_js(ings)}<script>conv()</script>"""

def build():
    ings = json.load(open(os.path.join(ROOT, "data", "ingredients.json")))
    ings.sort(key=lambda i: i["name"])
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    urls = ["/", "/recipe-scaler/", "/oven-temperature/", "/about/", "/privacy/"]

    links = "".join(f'<a href="/{i["slug"]}-cups-to-grams/">{html.escape(i["name"])}</a>' for i in ings)
    write("/", page(f"{SITE_NAME} – Cups to Grams Converter for Baking",
        "Convert cups, tablespoons and teaspoons to grams for flour, sugar, butter and more. Free baking conversion calculator.",
        f"<h1>Cups to Grams Converter</h1><p>Baking by weight is more accurate than by volume. Pick an ingredient, enter an amount, and get the weight in grams and ounces instantly.</p>"
        f"{converter_form(ings, 'all-purpose-flour')}<h2>Conversion charts by ingredient</h2><div class='grid'>{links}</div>", "/"))

    for i in ings:
        p = f"/{i['slug']}-cups-to-grams/"
        urls.append(p)
        rows = "".join(f"<tr><td>{f} cup</td><td>{fmt(i['g_per_cup']*v)} g</td><td>{i['g_per_cup']*v/28.35:.1f} oz</td></tr>" for f, v in FRACTIONS)
        tbsp = i['g_per_cup']/16
        others = "".join(f'<a href="/{o["slug"]}-cups-to-grams/">{html.escape(o["name"])}</a>' for o in ings if o["slug"] != i["slug"])
        name_l = i["name"].lower()
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f"How many grams is 1 cup of {name_l}?",
             "acceptedAnswer": {"@type": "Answer", "text": f"1 US cup of {name_l} weighs about {i['g_per_cup']} grams."}},
            {"@type": "Question", "name": f"How many grams is 1 tablespoon of {name_l}?",
             "acceptedAnswer": {"@type": "Answer", "text": f"1 tablespoon of {name_l} weighs about {fmt(tbsp)} grams."}}]}
        write(p, page(f"{i['name']} Cups to Grams – Conversion Chart & Calculator",
            f"1 cup of {name_l} = {i['g_per_cup']} g. Free chart and calculator for converting {name_l} from cups, tablespoons and teaspoons to grams.",
            f"<h1>{html.escape(i['name'])}: Cups to Grams</h1><p><strong>1 cup of {html.escape(name_l)} weighs about {i['g_per_cup']} grams</strong> "
            f"({i['g_per_cup']/28.35:.1f} oz). 1 tablespoon is about {fmt(tbsp)} g and 1 teaspoon is about {fmt(tbsp/3)} g.</p>"
            f"<p class='muted'>{html.escape(i['note'])}</p>{converter_form(ings, i['slug'])}"
            f"<h2>{html.escape(i['name'])} conversion chart</h2><table><tr><th>US cups</th><th>Grams</th><th>Ounces</th></tr>{rows}</table>"
            f"<h2>Other ingredients</h2><div class='grid'>{others}</div>", p,
            f'<script type="application/ld+json">{json.dumps(faq)}</script>'))

    write("/recipe-scaler/", page("Recipe Scaler – Double, Halve or Resize Any Recipe",
        "Scale recipe ingredient amounts up or down by servings. Paste a recipe and get adjusted quantities instantly.",
        """<h1>Recipe Scaler</h1><p>Paste your ingredient list, set the original and new number of servings, and every amount is recalculated.</p>
<div class="card"><div class="row"><div><label for="o">Original servings</label><input id="o" type="number" value="4" oninput="sc()"></div>
<div><label for="n">New servings</label><input id="n" type="number" value="8" oninput="sc()"></div></div>
<label for="t">Ingredients (one per line)</label><textarea id="t" rows="8" style="width:100%;font:inherit;padding:10px;border:1px solid #ccc;border-radius:8px" oninput="sc()">2 cups flour
1 1/2 tsp baking powder
3/4 cup sugar
2 eggs</textarea><h3>Scaled</h3><pre id="r" style="white-space:pre-wrap;font:inherit"></pre></div>
<script>function pn(s){s=s.trim();let m=s.match(/^(\\d+)\\s+(\\d+)\\/(\\d+)/);if(m)return[+m[1]+m[2]/m[3],m[0]];m=s.match(/^(\\d+)\\/(\\d+)/);if(m)return[m[1]/m[2],m[0]];m=s.match(/^\\d*\\.?\\d+/);if(m)return[+m[0],m[0]];return null}
function f(x){const w=Math.floor(x),r=x-w,fr=[[0,''],[.125,'1/8'],[.25,'1/4'],[1/3,'1/3'],[.5,'1/2'],[2/3,'2/3'],[.75,'3/4'],[1,'']];let b=fr.reduce((a,c)=>Math.abs(c[0]-r)<Math.abs(a[0]-r)?c:a);let W=b[0]===1?w+1:w;return((W?W:'')+(b[1]?(W?' ':'')+b[1]:''))||'0'}
function sc(){const k=(+n.value||0)/(+o.value||1);r.textContent=t.value.split('\\n').map(l=>{const p=pn(l);return p?f(p[0]*k)+l.trim().slice(p[1].length):l}).join('\\n')}sc()</script>""", "/recipe-scaler/"))

    temps = [(250,121,"1/2"),(275,135,"1"),(300,149,"2"),(325,163,"3"),(350,177,"4"),(375,191,"5"),(400,204,"6"),(425,218,"7"),(450,232,"8"),(475,246,"9"),(500,260,"10")]
    rows = "".join(f"<tr><td>{f}°F</td><td>{c}°C</td><td>{int(c)-20}°C</td><td>{g}</td></tr>" for f, c, g in temps)
    write("/oven-temperature/", page("Oven Temperature Conversion – Fahrenheit, Celsius, Fan & Gas Mark",
        "Convert oven temperatures between Fahrenheit, Celsius, fan-assisted and gas mark. Free chart and calculator.",
        f"""<h1>Oven Temperature Converter</h1><p>Convert between °F, °C, fan (convection) ovens and gas marks. Fan ovens usually run about 20°C hotter, so recipes lower the setting.</p>
<div class="card"><label for="tf">Temperature</label><div class="row"><input id="tf" type="number" value="350" oninput="ot()"><select id="tu" onchange="ot()"><option value="f">°F</option><option value="c">°C</option></select></div><div class="result" id="to"></div></div>
<script>function ot(){{const v=+tf.value||0;let c=tu.value==='f'?(v-32)*5/9:v,f=tu.value==='f'?v:v*9/5+32;to.textContent=Math.round(f)+'°F = '+Math.round(c)+'°C · fan '+Math.round(c-20)+'°C'}}ot()</script>
<h2>Oven temperature chart</h2><table><tr><th>Fahrenheit</th><th>Celsius</th><th>Fan oven</th><th>Gas mark</th></tr>{rows}</table>""", "/oven-temperature/"))

    write("/about/", page(f"About {SITE_NAME}", f"About {SITE_NAME}.",
        f"<h1>About</h1><p>{SITE_NAME} is a free set of kitchen conversion tools for home bakers and cooks. Weights are typical averages for US cup measurements; your results can vary with how you fill the cup.</p>", "/about/"))
    write("/privacy/", page("Privacy Policy", "Privacy policy.",
        f"<h1>Privacy Policy</h1><p>{SITE_NAME} does not ask for or store personal information. All calculations run in your browser.</p>"
        "<p>We may use third-party advertising, such as Google AdSense. Google and its partners use cookies to serve ads based on your visits to this and other websites. "
        "You can opt out of personalized advertising at <a href='https://adssettings.google.com'>Google Ads Settings</a>.</p>", "/privacy/"))

    today = date.today().isoformat()
    sm = "".join(f"<url><loc>{SITE_URL}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"built {len(urls)} pages")

if __name__ == "__main__":
    build()
