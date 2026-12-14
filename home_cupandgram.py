"""Cup & Gram home page (index.html). Called by build.py.

Plan (tasteskill): kind software (a free web tool). Deal: hero collage, nav-mega, footer-statement,
close-type, rhythm dark-band, buttons solid, mark wordmark, radius soft, ground sand;
palette moss-sand (bakery: warm flour-coloured ground, olive accent), type funnel; moment pinned-chapters.
"""
import html, json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sites"))
from home import write_home, nav_mega, footer_closing, close_type, faq, ARROW, esc  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(ROOT, "static", "cupandgram")
CREDITS = '<a class="credits" href="/credits.html">Photographs via Wikimedia Commons</a>'


def img(file, alt, w, h, cls="", lazy=True, sizes="(max-width: 1023px) 100vw, 50vw", pos=""):
    base = file.rsplit(".", 1)[0].replace("-960", "")
    style = f' style="object-position:{pos}"' if pos else ""
    return (f'<img class="{cls}" src="assets/img/{file}" srcset="assets/img/{base}-500.jpg 500w, assets/img/{file} 960w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{esc(alt)}"{" loading=\"lazy\"" if lazy else ""} decoding="async"{style} data-source="stand-in" data-subject="baking">')


def g(x):
    return f"{x:.0f}" if x >= 10 else f"{x:.1f}".rstrip("0").rstrip(".")


def build_home(out, ings, site_url, ads):
    by = {i["slug"]: i for i in ings}
    n = len(ings)

    # ---- hero: collage (the converter window cut by its frame, one result card that loops)
    rows = "".join(f'<div class="tw__row"><div><b>{esc(by[s]["name"])}</b><small>1 US cup</small></div><span class="tw__num">{by[s]["g_per_cup"]} g</span>'
                   f'<span class="tw__chip">{by[s]["g_per_cup"]/28.35:.1f} oz</span></div>'
                   for s in ("all-purpose-flour", "bread-flour", "granulated-sugar", "brown-sugar", "butter", "cocoa-powder", "rolled-oats"))
    bf = by["bread-flour"]["g_per_cup"]
    hero = f"""<section class="hero hero--collage" data-enter aria-labelledby="hero-h">
<div class="wrap"><div class="hero-text grid hero__grid">
<div class="hero__text span-5">
<h1 id="hero-h">Cups to grams converter for home bakers</h1>
<p class="hero__lead">Pick an ingredient and an amount in cups, tablespoons or teaspoons, and read the weight in grams and ounces. Charts for {n} ingredients, free in your browser.</p>
<div class="btn-row"><a class="btn btn--primary" href="#converter">Convert cups to grams{ARROW}</a><a class="btn btn--secondary" href="/oven-temperature/">See the oven chart</a></div>
<p class="hero__proof">1 cup of all-purpose flour, spooned and leveled, weighs {by['all-purpose-flour']['g_per_cup']} g.</p>
</div>
<div class="hero__art span-6 start-7 frame--lit" role="img" aria-label="The Cup &amp; Gram converter listing grams per cup for flour, sugar and butter, with 2 1/4 cups of bread flour worked out as {g(bf*2.25)} grams">
<div class="ly-piece ly-piece--main tw" aria-hidden="true">
<div class="tw__bar"><span class="tw__dots"><i></i><i></i><i></i></span><span><b>Cup &amp; Gram</b> · Converter</span></div>
<div class="tw__body"><div class="tw__side"><span class="on"><i></i>Converter</span><span><i></i>Charts</span><span><i></i>Recipe scaler</span><span><i></i>Oven</span></div>
<div class="tw__main"><div class="tw__head"><h4>Grams per cup</h4><span class="tw__chip">US cup</span></div><div class="tw__rows">{rows}</div></div></div>
</div>
<div class="ly-piece ly-piece--note tw__note" aria-hidden="true" data-ly-steps="700">
<h5>2 1/4 cups bread flour <span class="tw__chip tw__chip--on" data-step data-step-at="4">{g(bf*2.25)} g</span></h5>
<div class="tw__line" data-step><i>1</i><span>Bread flour weighs {bf} g a cup</span></div>
<div class="tw__line" data-step><i>2</i><span>2.25 × {bf} g = {bf*2.25:.1f} g</span></div>
<div class="tw__line" data-step><i>3</i><span>Rounded: {g(bf*2.25)} g, or {bf*2.25/28.35:.1f} oz</span></div>
</div>
</div>
</div></div>
</section>"""

    # ---- app-frame: the live converter beside every ingredient
    data = json.dumps({i["slug"]: [i["name"], i["g_per_cup"], i["note"]] for i in ings})
    picks = "".join(f'<button type="button" data-ing="{i["slug"]}" aria-pressed="{"true" if i["slug"] == "all-purpose-flour" else "false"}">'
                    f'<span>{esc(i["name"])}</span><small>{i["g_per_cup"]} g</small></button>' for i in ings)
    opts = "".join(f'<option value="{i["slug"]}"{" selected" if i["slug"] == "all-purpose-flour" else ""}>{esc(i["name"])}</option>' for i in ings)
    converter = f"""<section class="section" id="converter" aria-labelledby="converter-h">
<div class="wrap"><div class="grid"><h2 class="span-5" id="converter-h">Every ingredient, one converter</h2>
<p class="span-6 start-7">Tap an ingredient in the list, then set the amount and the unit. Weights are for US cups filled with a spoon and leveled. <a class="link" href="/recipe-scaler/">Open the recipe scaler</a></p></div>
<div class="ui app" data-ui="">
<div class="app__pane app__pane--list"><div class="pick" role="group" aria-label="Ingredients"><div class="pick__head"><b>{n} ingredients</b><span>grams per cup</span></div>{picks}</div></div>
<div class="app__pane app__pane--open"><form class="calc" onsubmit="return false" aria-label="Cups to grams converter">
<div class="calc__fields"><label>Ingredient<select id="cg-ing">{opts}</select></label>
<label>Amount<input id="cg-qty" type="number" inputmode="decimal" step="any" min="0" value="1"></label>
<label>Unit<select id="cg-unit"><option value="cup">cups</option><option value="tbsp">tablespoons</option><option value="tsp">teaspoons</option></select></label></div>
<div class="calc__out" aria-live="polite"><span id="cg-what"></span><output id="cg-out" for="cg-ing cg-qty cg-unit"></output><span id="cg-note"></span></div>
<table><thead><tr><th>US cups</th><th>Grams</th><th>Ounces</th></tr></thead><tbody id="cg-table"></tbody></table>
</form></div>
</div></div>
<script>(()=>{{const D={data},$=id=>document.getElementById(id),F=[["1/4",.25],["1/3",1/3],["1/2",.5],["2/3",2/3],["3/4",.75],["1",1],["2",2]],
N={{cup:["cup","cups"],tbsp:["tablespoon","tablespoons"],tsp:["teaspoon","teaspoons"]}},r=x=>x>=10?x.toFixed(0):x.toFixed(1).replace(/\\.0$/,"");
function run(){{const s=$("cg-ing").value,q=parseFloat($("cg-qty").value)||0,u=$("cg-unit").value,d=D[s],c=u==="cup"?q:u==="tbsp"?q/16:q/48,gr=c*d[1];
$("cg-what").textContent=q+" "+N[u][q==1?0:1]+" of "+d[0].toLowerCase();$("cg-out").innerHTML=r(gr)+" g<em>"+(gr/28.35).toFixed(2)+" oz</em>";$("cg-note").textContent=d[2];
$("cg-table").innerHTML=F.map(f=>"<tr><td>"+f[0]+" cup</td><td>"+r(d[1]*f[1])+" g</td><td>"+(d[1]*f[1]/28.35).toFixed(1)+" oz</td></tr>").join("");
document.querySelectorAll("[data-ing]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.ing===s?"true":"false"))}}
["cg-ing","cg-unit"].forEach(i=>$(i).addEventListener("change",run));$("cg-qty").addEventListener("input",run);
document.querySelectorAll("[data-ing]").forEach(b=>b.addEventListener("click",()=>{{$("cg-ing").value=b.dataset.ing;run()}}));run()}})()</script>
</section>"""

    # ---- pinned chapters: three tools in the order a bake uses them
    steps = [
        ("Weigh what the recipe lists in cups", f"The converter turns cups, tablespoons and teaspoons into grams for {n} ingredients. A tablespoon of butter is about {g(by['butter']['g_per_cup']/16)} g.",
         img("photo-f121280355-960.jpg", "Three measuring cups, a quarter, a half and a whole cup, side by side on a wooden table", 960, 722)),
        ("Recipe scaler for a new pan size", 'The <a href="/recipe-scaler/">recipe scaler</a> rewrites every amount for a new number of servings: 3/4 cup for four becomes 1 1/2 cups for eight.',
         img("photo-f186476339-960.jpg", "Hands pressing cookie cutters into rolled dough on a floured counter", 960, 640)),
        ("Oven chart in °F, °C and gas mark", 'The <a href="/oven-temperature/">oven chart</a> puts °F, °C, fan and gas mark side by side. 350°F is 177°C, or about 157°C in a fan oven.',
         img("photo-f10235269-960.jpg", "A tray of golden muffins baking in a lit oven", 960, 640)),
    ]
    lis = "".join(f'<li class="mo-pc__step"><h3>{t}</h3><p>{p}</p><figure class="mo-pc__visual">{im}</figure></li>' for t, p, im in steps)
    kitchen = f"""<section class="section" id="kitchen" style="--h: 2" data-moment="pinned-chapters" aria-labelledby="kitchen-h">
<div class="wrap mo-pc__grid"><div class="mo-pc__text"><h2 id="kitchen-h">The converter, the recipe scaler and the oven chart</h2><ol class="mo-pc__steps">{lis}</ol></div>
<div class="mo-pc__visuals frame"></div></div>
</section>"""

    # ---- dark band: the index of charts, the flour photograph beside it
    links = "".join(f'<a href="/{i["slug"]}-cups-to-grams/">{esc(i["name"])}<span>{i["g_per_cup"]} g</span></a>' for i in ings)
    charts = f"""<section class="section ground-inverse" id="charts" aria-labelledby="charts-h">
<div class="wrap"><div class="section-head"><h2 id="charts-h">Charts for {n} ingredients. <span class="muted">Each one runs from 1/8 cup to 3 cups.</span></h2></div>
<div class="grid"><nav class="links-grid span-8" aria-label="Ingredient charts">{links}</nav>
<div class="frame frame--photo span-4 start-9 charts__photo">{img("photo-f199001910-960.jpg", "Flour being sifted through a fine sieve into a wooden bowl", 960, 1433, cls="frame__img", sizes="(max-width: 1023px) 100vw, 33vw")}</div></div></div>
</section>"""

    qas = [
        ("Why weigh flour instead of using cups?", "A cup of flour weighs noticeably more when it is scooped straight from the bag than when it is spooned in. Grams take that out, so a recipe comes out the same each time."),
        ("Which cup do the charts use?", "The US customary cup, about 237 ml. A metric cup holds 250 ml, so its weights run about 6% higher."),
        ("How are the cups filled for these charts?", "Spoon the ingredient in and level it with a knife, unless its note says otherwise, as for packed brown sugar."),
        ("Are liquids in the list too?", "Yes. Water, milk, heavy cream, honey, maple syrup, molasses and vegetable oil each have their own weight per cup."),
        ("Does Cup & Gram cost anything?", "No. Every chart and calculator is free and runs in your browser; nothing you type is sent anywhere."),
    ]
    ap = by["all-purpose-flour"]["g_per_cup"]
    card = (f'<div class="tw__note" aria-hidden="true"><h5>All-purpose flour</h5><div class="tw__line"><span>1 US cup, 237 ml</span><b>{ap} g</b></div>'
            f'<div class="tw__line"><span>1 metric cup, 250 ml</span><b>{round(ap * 250 / 236.6)} g</b></div><div class="tw__big">{ap} g<small>spooned and leveled</small></div></div>')
    faqs = faq(qas, "Short answers about cups, grams and how the charts are measured.", '<a class="link" href="/about/">Read about Cup &amp; Gram</a>', card)

    main = "\n".join([hero, converter, kitchen, charts, faqs])

    menu = ('<div class="menu-col span-3"><p class="t-label">Convert</p>'
            '<a href="#converter">Cups to grams<span>Grams and ounces, 28 items</span></a>'
            '<a href="/recipe-scaler/">Recipe scaler<span>Resize a recipe by servings</span></a>'
            '<a href="/oven-temperature/">Oven temperature<span>°F, °C, fan and gas mark</span></a></div>'
            '<div class="menu-col span-3"><p class="t-label">Popular charts</p>'
            f'<a href="/all-purpose-flour-cups-to-grams/">All-purpose flour<span>1 cup is {by["all-purpose-flour"]["g_per_cup"]} g</span></a>'
            f'<a href="/granulated-sugar-cups-to-grams/">Granulated sugar<span>1 cup is {by["granulated-sugar"]["g_per_cup"]} g</span></a>'
            f'<a href="/butter-cups-to-grams/">Butter<span>1 cup is {by["butter"]["g_per_cup"]} g</span></a></div>'
            '<a class="menu-card span-3 start-10" href="/recipe-scaler/"><div class="panel">'
            + img("photo-f203768808-960.jpg", "Batter being whisked in a white bowl", 960, 640, cls="frame__img", sizes="300px")
            + '</div><span class="t-card">Recipe scaler</span><span class="t-small muted">Double or halve any recipe</span></a>')
    nav = nav_mega("Cup & Gram", "", [("Converter", "#converter"), ("Kitchen", "#kitchen"), ("Charts", "#charts"), ("Questions", "#faq")],
                   menu, ("Convert cups to grams", "#converter"))
    footer = footer_closing("footer closing footer--statement",
                            close_type("Convert your next recipe to grams", "Free, in your browser, no account needed.", ("Convert cups to grams", "#converter")),
                            "Cup & Gram", "", "Kitchen conversions for home bakers.",
                            [("Tools", [("Converter", "#converter"), ("Recipe scaler", "/recipe-scaler/"), ("Oven", "/oven-temperature/")]),
                             ("Flours", [("All-purpose", "/all-purpose-flour-cups-to-grams/"), ("Bread", "/bread-flour-cups-to-grams/"), ("Cake", "/cake-flour-cups-to-grams/")]),
                             ("Sugars", [("Granulated", "/granulated-sugar-cups-to-grams/"), ("Brown", "/brown-sugar-cups-to-grams/"), ("Powdered", "/powdered-sugar-cups-to-grams/")]),
                             ("Site", [("Charts", "#charts"), ("Questions", "#faq"), ("About", "/about/")])],
                            CREDITS)
    page_css = """
#converter .app{min-height:0}
.hero--collage h1{font-size:min(var(--ly-h1-col),60px)}
.charts__photo{height:100%;min-height:0}.charts__photo img{width:100%;height:100%;object-fit:cover}
#charts .links-grid a{border-color:color-mix(in oklab,var(--ink) 18%,transparent)}
@media (max-width:1023px){.charts__photo{grid-column:1/-1;height:auto;aspect-ratio:16/7;margin-top:var(--s-5)}.charts__photo img{object-position:50% 40%}#charts .links-grid{grid-column:1/-1}}
@media (max-width:639px){.charts__photo{order:-1;margin:0 0 var(--s-5);aspect-ratio:4/3}#charts .links-grid{--lc:2}#charts .links-grid a span{display:none}}
"""
    write_home(out, STATIC, radius="soft", buttons="solid", ground="sand",
               title="Cup & Gram: cups to grams converter for home bakers",
               desc=f"Convert cups, tablespoons and teaspoons to grams and ounces for {n} baking ingredients, with a chart for each, a recipe scaler and an oven temperature chart.",
               url=site_url, css_block=open(os.path.join(ROOT, "sites", "deals", "cupandgram.html"), encoding="utf-8").read(),
               moments=("pinned-chapters",), page_css=page_css,
               deal_comment="type: software (a free web tool) · deal: hero collage, nav-mega, close-type, footer-statement, rhythm dark-band (#charts), buttons solid, mark wordmark, ground sand · palette moss-sand, type funnel · moments: pinned-chapters (#kitchen) · no shader effect: the page leads with the working converter",
               nav=nav, main=main, footer=footer, ads=ads)
