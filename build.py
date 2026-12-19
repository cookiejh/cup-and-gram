"""Static site generator for the kitchen conversion site.

Run: python3 build.py  -> writes the site into ./public
Add an ingredient to data/ingredients.json and rebuild to get new pages.
"""
import json, html, os, shutil, sys
from datetime import date

SITE_NAME = "Cup & Gram"
SITE_URL = os.environ.get("SITE_URL", "https://cup-and-gram.pages.dev")  # change when a custom domain is added
ADSENSE_CLIENT = os.environ.get("ADSENSE_CLIENT", "")  # e.g. ca-pub-xxxxxxxx, empty = no ads

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "public")
FRACTIONS = [("1/8", 0.125), ("1/4", 0.25), ("1/3", 1/3), ("1/2", 0.5), ("2/3", 2/3), ("3/4", 0.75), ("1", 1), ("1 1/2", 1.5), ("2", 2), ("3", 3)]

CSS = """
__ROOT__
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:400 17px/1.65 var(--sans);color:var(--ink);background:var(--paper);-webkit-font-smoothing:antialiased}
.w{max-width:720px;margin:0 auto;padding:0 22px}
a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px}
h1,h2,h3{font-family:var(--serif);font-weight:500;letter-spacing:-.015em;line-height:1.15;font-variation-settings:"opsz" 96}
h1{font-size:clamp(2rem,6vw,2.75rem);margin:0 0 .45em}
h2{font-size:1.45rem;margin:2.4em 0 .8em}
p{margin:0 0 1em}
.ticks{height:10px;margin:0 0 28px;background:repeating-linear-gradient(90deg,var(--line) 0 1px,transparent 1px 12px) bottom/100% 6px no-repeat,
repeating-linear-gradient(90deg,var(--soft) 0 1px,transparent 1px 60px) bottom/100% 10px no-repeat;opacity:.8}
header{border-bottom:1px solid var(--line);background:var(--paper)}
header .w{display:flex;justify-content:space-between;align-items:center;height:64px}
.logo{display:flex;align-items:center;gap:10px;font-family:var(--serif);font-size:1.2rem;font-weight:600;color:var(--ink);text-decoration:none;letter-spacing:-.01em}
.logo svg{width:22px;height:22px}
nav{display:flex;gap:22px}nav a{color:var(--soft);text-decoration:none;font-size:.9rem;font-weight:500}nav a:hover{color:var(--accent)}
main.w{padding-top:44px;padding-bottom:20px}
.eyebrow{font-size:.75rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--sage);margin:0 0 14px}
.lede{font-size:1.1rem;color:var(--soft);max-width:36em}
.answer{font-size:1.1rem}.answer strong{font-weight:600}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px;margin:28px 0;box-shadow:0 1px 0 rgba(33,28,23,.03),0 12px 32px -18px rgba(33,28,23,.18)}
label{display:block;font-size:.75rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--soft);margin:18px 0 8px}
.card>label:first-child{margin-top:0}
input,select,textarea{font:inherit;font-size:1rem;color:var(--ink);padding:12px 14px;border:1px solid var(--line);border-radius:12px;width:100%;background:#fff;
-webkit-appearance:none;appearance:none;transition:border-color .15s,box-shadow .15s}
select{background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%236E655B' stroke-width='1.5'/%3E%3C/svg%3E") no-repeat right 14px center;padding-right:38px}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-bg)}
.row{display:flex;gap:14px}.row>*{flex:1;min-width:0}
.result{margin-top:24px;padding-top:22px;border-top:1px dashed var(--line);font-family:var(--serif);font-size:clamp(2.4rem,9vw,3rem);
font-weight:500;line-height:1.2;color:var(--accent);font-variant-numeric:tabular-nums;letter-spacing:-.01em}
pre.result{white-space:pre-wrap;font-family:var(--sans);font-size:1.05rem;letter-spacing:0;line-height:1.7;color:var(--ink)}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th{font-size:.72rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);text-align:left;padding:0 12px 10px;border-bottom:1px solid var(--ink)}
td{padding:13px 12px;border-bottom:1px solid var(--line)}
th:not(:first-child),td:not(:first-child){text-align:right}
tr:hover td{background:var(--accent-bg)}
td:first-child{font-weight:500}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.grid a{display:flex;justify-content:space-between;align-items:center;padding:13px 16px;background:var(--card);border:1px solid var(--line);
border-radius:12px;color:var(--ink);text-decoration:none;font-size:.95rem;font-weight:500;transition:border-color .15s,transform .15s}
.grid a::after{content:"\\2192";color:var(--soft);transition:color .15s}
.grid a:hover{border-color:var(--accent);transform:translateY(-1px)}.grid a:hover::after{color:var(--accent)}
.result small{display:block;font-family:var(--sans);font-size:.75rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:6px}
.result em{font-style:normal;font-family:var(--sans);font-size:1rem;font-weight:500;color:var(--soft);margin-left:12px;letter-spacing:0}
.muted{color:var(--soft);font-size:.9rem}
.note{font-size:.92rem;color:var(--soft);border-left:2px solid var(--sage);padding:2px 0 2px 14px;margin:0 0 1em}
footer{border-top:1px solid var(--line);margin-top:56px}
footer .w{padding-top:26px;padding-bottom:40px;font-size:.82rem;color:var(--soft);line-height:1.7}
footer a{color:var(--soft)}
@media (max-width:520px){nav{gap:14px}nav a{font-size:.82rem}.card{padding:20px;border-radius:16px}.row{gap:10px}}
"""

# the dealt look of the redesign (sites/deals/cupandgram.html), shared with the home page
sys.path.insert(0, os.path.join(ROOT, "sites"))
from theme import theme  # noqa: E402
from common import short_title, seo_head, sitemap_and_robots, indexnow, qa, SISTERS  # noqa: E402
THEME_FONTS, THEME_ROOT, THEME_HEAD = theme("cupandgram")
CSS = CSS.replace("__ROOT__", THEME_ROOT)

LOGO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<path d="M4 6h13l-1.2 13.2a1 1 0 0 1-1 .8H6.2a1 1 0 0 1-1-.8z"/><path d="M17 8h1.5a2 2 0 0 1 0 4H16.6"/>'
        '<path d="M8 10h3M8 13h2M8 16h3" style="stroke:var(--accent)"/></svg>')

def page(title, desc, body, path, extra_head=""):
    title = short_title(title)
    if "noindex" not in extra_head:
        extra_head = seo_head(SITE_NAME, SITE_URL, path, title, desc) + extra_head
    ads = f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>' if ADSENSE_CLIENT else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE_URL}{path}">{ads}{extra_head}
{THEME_HEAD}{THEME_FONTS}
<style>{CSS}</style></head><body>
<header><div class="w"><a class="logo" href="/">{LOGO}{SITE_NAME}</a><nav><a href="/">Converter</a><a href="/recipe-scaler/">Scaler</a><a href="/oven-temperature/">Oven</a></nav></div></header>
<main class="w">{body}</main>
<footer><div class="w">© {date.today().year} {SITE_NAME}. Conversions are approximate; weights vary with how ingredients are measured.<br><a href="/about/">About</a> · <a href="/privacy/">Privacy</a></div></footer>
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
let grams=cups*g;const o=document.getElementById('out');const N={{cup:['cup','cups'],tbsp:['tablespoon','tablespoons'],tsp:['teaspoon','teaspoons']}};o.innerHTML='<small>'+q+' '+N[u][q==1?0:1]+' of '+D[s][0].toLowerCase()+'</small>'+(grams>=10?grams.toFixed(0):grams.toFixed(1))+' g<em>'+(grams/28.35).toFixed(2)+' oz</em>';}}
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

    # The home page is its own design (home_cupandgram.py); the tool pages below keep the document layout.
    from home_cupandgram import build_home
    ads = f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>' if ADSENSE_CLIENT else ""
    build_home(OUT, ings, SITE_URL, ads)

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
            f"<p class='eyebrow'>Cups to grams</p><h1>{html.escape(i['name'])}</h1><div class='ticks'></div><p class='answer'><strong>1 cup of {html.escape(name_l)} weighs about {i['g_per_cup']} grams</strong> "
            f"({i['g_per_cup']/28.35:.1f} oz). 1 tablespoon is about {fmt(tbsp)} g and 1 teaspoon is about {fmt(tbsp/3)} g.</p>"
            f"<p class='note'>{html.escape(i['note'])}</p>{converter_form(ings, i['slug'])}"
            f"<h2>{html.escape(i['name'])} conversion chart</h2><table><tr><th>US cups</th><th>Grams</th><th>Ounces</th></tr>{rows}</table>"
            f"<h2>Other ingredients</h2><div class='grid'>{others}</div>", p,
            f'<script type="application/ld+json">{json.dumps(faq)}</script>'))

    write("/recipe-scaler/", page("Recipe Scaler – Double, Halve or Resize Any Recipe",
        "Scale recipe ingredient amounts up or down by servings. Paste a recipe and get adjusted quantities instantly.",
        """<p class="eyebrow">Kitchen tools</p><h1>Recipe Scaler</h1><div class="ticks"></div><p class="lede">Paste your ingredient list, set the original and new servings, and every amount is recalculated.</p>
<div class="card"><div class="row"><div><label for="o">Original servings</label><input id="o" type="number" value="4" oninput="sc()"></div>
<div><label for="n">New servings</label><input id="n" type="number" value="8" oninput="sc()"></div></div>
<label for="t">Ingredients (one per line)</label><textarea id="t" rows="7" oninput="sc()">2 cups flour
1 1/2 tsp baking powder
3/4 cup sugar
2 eggs</textarea><pre id="r" class="result"></pre></div>
<script>function pn(s){s=s.trim();let m=s.match(/^(\\d+)\\s+(\\d+)\\/(\\d+)/);if(m)return[+m[1]+m[2]/m[3],m[0]];m=s.match(/^(\\d+)\\/(\\d+)/);if(m)return[m[1]/m[2],m[0]];m=s.match(/^\\d*\\.?\\d+/);if(m)return[+m[0],m[0]];return null}
function f(x){const w=Math.floor(x),r=x-w,fr=[[0,''],[.125,'1/8'],[.25,'1/4'],[1/3,'1/3'],[.5,'1/2'],[2/3,'2/3'],[.75,'3/4'],[1,'']];let b=fr.reduce((a,c)=>Math.abs(c[0]-r)<Math.abs(a[0]-r)?c:a);let W=b[0]===1?w+1:w;return((W?W:'')+(b[1]?(W?' ':'')+b[1]:''))||'0'}
function sc(){const k=(+n.value||0)/(+o.value||1);r.textContent=t.value.split('\\n').map(l=>{const p=pn(l);return p?f(p[0]*k)+l.trim().slice(p[1].length):l}).join('\\n')}sc()</script>""", "/recipe-scaler/"))

    temps = [(250,121,"1/2"),(275,135,"1"),(300,149,"2"),(325,163,"3"),(350,177,"4"),(375,191,"5"),(400,204,"6"),(425,218,"7"),(450,232,"8"),(475,246,"9"),(500,260,"10")]
    rows = "".join(f"<tr><td>{f}°F</td><td>{c}°C</td><td>{int(c)-20}°C</td><td>{g}</td></tr>" for f, c, g in temps)
    write("/oven-temperature/", page("Oven Temperature Conversion – Fahrenheit, Celsius, Fan & Gas Mark",
        "Convert oven temperatures between Fahrenheit, Celsius, fan-assisted and gas mark. Free chart and calculator.",
        f"""<p class="eyebrow">Kitchen tools</p><h1>Oven Temperature</h1><div class="ticks"></div><p class="lede">Convert between °F, °C, fan (convection) ovens and gas marks. Fan ovens usually run about 20°C hotter, so recipes lower the setting.</p>
<div class="card"><label for="tf">Temperature</label><div class="row"><input id="tf" type="number" value="350" oninput="ot()"><select id="tu" onchange="ot()"><option value="f">°F</option><option value="c">°C</option></select></div><div class="result" id="to"></div></div>
<script>function ot(){{const v=+tf.value||0;let c=tu.value==='f'?(v-32)*5/9:v,f=tu.value==='f'?v:v*9/5+32;to.innerHTML='<small>'+Math.round(f)+'°F in Celsius</small>'+Math.round(c)+'°C<em>fan oven '+Math.round(c-20)+'°C</em>'}}ot()</script>
<h2>Oven temperature chart</h2><table><tr><th>Fahrenheit</th><th>Celsius</th><th>Fan oven</th><th>Gas mark</th></tr>{rows}</table>""", "/oven-temperature/"))

    write("/about/", page(f"About {SITE_NAME} – Free Kitchen Conversions", f"{SITE_NAME} is a free set of kitchen conversion tools: cups to grams, recipe scaling and oven temperatures. How the numbers are worked out.",
        f"<p class='eyebrow'>{SITE_NAME}</p><h1>About</h1><div class='ticks'></div><p>{SITE_NAME} is a free set of kitchen conversion tools for home bakers and cooks. Weights are typical averages for US cup measurements; your results can vary with how you fill the cup.</p>" + "<h2>More free calculators</h2><ul class='steps'>" + "".join(f"<li><a href='{u}/'>{n}</a> – {d}</li>" for n, u, d in SISTERS if n != SITE_NAME) + "</ul>", "/about/"))
    write("/privacy/", page(f"Privacy Policy – {SITE_NAME}", f"How {SITE_NAME} handles privacy: no accounts, no personal data, conversions run in your browser.",
        f"<p class='eyebrow'>{SITE_NAME}</p><h1>Privacy Policy</h1><div class='ticks'></div><p>{SITE_NAME} does not ask for or store personal information. All calculations run in your browser.</p>"
        "<p>We may use third-party advertising, such as Google AdSense. Google and its partners use cookies to serve ads based on your visits to this and other websites. "
        "You can opt out of personalized advertising at <a href='https://adssettings.google.com'>Google Ads Settings</a>.</p>", "/privacy/"))

    write("/404/", page(f"Page not found – {SITE_NAME}", "This page does not exist.",
        f"<p class='eyebrow'>{SITE_NAME}</p><h1>Page not found</h1><div class='ticks'></div><p>That page could not be found. It may have moved.</p>"
        "<p><a href='/'>Go to the converter</a> or pick an ingredient from the home page.</p>", "/404/", '<meta name="robots" content="noindex">'))
    os.replace(os.path.join(OUT, "404", "index.html"), os.path.join(OUT, "404.html"))
    os.rmdir(os.path.join(OUT, "404"))
    from i18n import localize  # translated copies under /<lang>/ for every fully translated page
    urls += localize(OUT, SITE_URL, urls, [i["name"] for i in ings])
    sitemap_and_robots(OUT, SITE_URL, urls)
    indexnow(SITE_URL, OUT, urls)
    print(f"built {len(urls)} pages")

if __name__ == "__main__":
    build()
