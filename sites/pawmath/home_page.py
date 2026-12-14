"""Paw Math home page (index.html). Called by build.py.

Plan (tasteskill): kind software (a free web tool). Deal: hero product (a photograph edge to edge),
nav-mega, footer-dark, close-word, rhythm surface-pairs (#tools, #breeds), buttons solid, radius round;
palette putty-black-teal (consumer product: neutral putty ground that lets the dog photographs carry the
colour, one teal accent), type geist; moment giant-type-pass (#myth). The client's paw logo is the mark.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from home import rlist, write_home, nav_mega, footer_closing, close_word, faq, img, ARROW, esc  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
STATIC = os.path.join(ROOT, "static", "pawmath")
CREDITS = '<a class="credits" href="/credits.html">Photographs via Wikimedia Commons</a>'
LOGO = ('<svg class="logo-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
        '<ellipse cx="12" cy="15.5" rx="4.2" ry="3.6"/><circle cx="6.5" cy="10" r="1.7"/><circle cx="17.5" cy="10" r="1.7"/>'
        '<circle cx="9.5" cy="6.5" r="1.7"/><circle cx="14.5" cy="6.5" r="1.7"/></svg>')


def note(t, lines, big):
    r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in lines)
    return f'<div class="tw__note" aria-hidden="true"><h5>{t}</h5>{r}<div class="tw__big">{big}</div></div>'


def build_home(out, breeds, sizes, dog_years, site_url, ads):
    n = len(breeds)
    ACT = ("Find your dog's age", "#age")
    l5 = round(dog_years(5, "large"))

    hero = f"""<section class="hero hero--product" data-enter aria-labelledby="hero-h">
<div class="wrap"><div class="hero-text hero__in">
<div class="hero__head"><div><h1 id="hero-h">Dog age and food calculators for owners</h1>
<p class="hero__lead">Turn dog years into human years by size or breed, and work out how many cups to feed each day. A 5-year-old large dog is about {l5}.</p></div>
<div class="btn-row"><a class="btn btn--primary" href="#age">Find your dog's age{ARROW}</a><a class="btn btn--secondary" href="/dog-food-calculator/">Get a feeding amount</a></div></div>
<div class="hero__stage"><img src="assets/img/photo-f105184427-1440.jpg" srcset="assets/img/photo-f105184427-500.jpg 500w, assets/img/photo-f105184427-960.jpg 960w, assets/img/photo-f105184427-1440.jpg 1440w" sizes="100vw" width="1440" height="1080" alt="A tan dog rolling on its back on a gravel path, looking up at the camera" style="--ly-pos: 50% 38%" fetchpriority="high" decoding="async" data-source="stand-in" data-subject="dog"></div>
</div></div>
</section>"""

    data = json.dumps({b["slug"]: [b["name"], b["size"], b["weight"], b["life"]] for b in breeds})
    picks = "".join(f'<button type="button" data-breed="{b["slug"]}" aria-pressed="false"><span>{esc(b["name"])}</span>'
                    f'<small>5 yr = {round(dog_years(5, b["size"]))}</small></button>' for b in breeds)
    zjs = json.dumps({k: v[1:] for k, v in sizes.items()})
    sopts = "".join(f'<option value="{k}"{" selected" if k == "medium" else ""}>{esc(v[0])}</option>' for k, v in sizes.items())
    age = f"""<section class="section" id="age" aria-labelledby="age-h">
<div class="wrap"><div class="grid"><h2 class="span-5" id="age-h">Dog years for {n} breeds and four sizes</h2>
<p class="span-6 start-7">Choose a breed on the left or set the size yourself. Year one counts as 15 human years and year two brings it to 24; after that each year adds 4 to 7, more for bigger dogs. <a class="link" href="/cat-age-calculator/">See the cat age chart</a></p></div>
<div class="ui app" data-ui="">
<div class="app__pane app__pane--list"><div class="pick" role="group" aria-label="Breeds"><div class="pick__head"><b>{n} breeds</b><span>at 5 years</span></div>{picks}</div></div>
<div class="app__pane app__pane--open"><form class="calc" onsubmit="return false" aria-label="Dog age calculator" style="--cols:2">
<div class="calc__fields"><label>Dog's age (years)<input id="pm-a" type="number" inputmode="decimal" min="0" step="0.5" value="5"></label>
<label>Size<select id="pm-z">{sopts}</select></label></div>
<div class="calc__out" aria-live="polite"><span id="pm-what"></span><output id="pm-out"></output><span id="pm-breed"></span></div>
<table><thead><tr><th>Dog age</th><th>Human years</th></tr></thead><tbody id="pm-table"></tbody></table>
</form></div></div></div>
<script>(()=>{{const B={data},Z={zjs},$=i=>document.getElementById(i);let breed="";
function hy(a,z){{z=Z[z];return a<=1?z[0]*a:a<=2?z[0]+(z[1]-z[0])*(a-1):z[1]+z[2]*(a-2)}}
function run(){{const a=parseFloat($("pm-a").value)||0,z=$("pm-z").value;$("pm-what").textContent=a+" dog year"+(a==1?"":"s")+", "+$("pm-z").selectedOptions[0].text.toLowerCase();
$("pm-out").innerHTML=Math.round(hy(a,z))+"<em>human years</em>";const b=B[breed];$("pm-breed").textContent=b&&b[1]===z?b[0]+": "+b[2]+", usually lives "+b[3]+".":"";
$("pm-table").innerHTML=[1,2,5,7,10,14].map(x=>"<tr><td>"+x+" years</td><td>"+Math.round(hy(x,z))+"</td></tr>").join("");
document.querySelectorAll("[data-breed]").forEach(e=>e.setAttribute("aria-pressed",e.dataset.breed===breed&&B[breed][1]===z?"true":"false"))}}
$("pm-a").addEventListener("input",run);$("pm-z").addEventListener("change",run);
document.querySelectorAll("[data-breed]").forEach(e=>e.addEventListener("click",()=>{{breed=e.dataset.breed;$("pm-z").value=B[breed][1];run()}}));run()}})()</script>
</section>"""

    g10 = round(dog_years(10, "giant"))
    cards = [
        ("/dog-age-calculator/", "Dog age calculator by size", f"Small, medium, large and giant dogs age at different rates after year two. A 10-year-old giant dog is about {g10}.",
         rlist([("Giant dog, 2 years", f"{round(dog_years(2, 'giant'))}"), ("Giant dog, 6 years", f"{round(dog_years(6, 'giant'))}"), ("Giant dog, 10 years", f"{g10}")])),
        ("/cat-age-calculator/", "Cat age calculator", "A 1-year-old cat is about 15 in human years, a 2-year-old about 24, then 4 more each year.",
         note("Cat age", [("Age", "8 years")], "48<small>human years</small>")),
        ("/dog-food-calculator/", "Dog food calculator in cups", "From your dog's weight, its life stage and the calories per cup printed on the bag.",
         note("Dog food · 40 lb adult", [("Food", "350 kcal a cup")], "2.8 cups<small>a day</small>")),
        ("/cat-food-calculator/", "Cat food calculator in calories", "A 10 lb neutered adult cat needs about 260 calories a day.",
         rlist([("Cat", "10 lb adult"), ("Life stage", "neutered"), ("A day", "261 kcal")])),
    ]
    ch = [f'<a class="card card--row card--open span-3" href="{h}"><h3>{t}</h3><p>{p}</p><div class="panel{" ui-list" if "tw__list" in nt else " ui-note"}{" panel--low at-low" if k == 2 else ""}" data-ui="">{nt}</div></a>' for k, (h, t, p, nt) in enumerate(cards)]
    tools = f"""<section class="section ground-surface" id="tools" aria-labelledby="tools-h">
<div class="wrap"><div class="section-head"><h2 id="tools-h">Four calculators for dogs and cats. <span class="muted">Age and food for each.</span></h2></div>
<div class="grid tools-grid">{"".join(ch)}</div></div>
</section>"""

    links = "".join(f'<a href="/{b["slug"]}-age-in-human-years/">{esc(b["name"])}<span>{b["size"]}</span></a>' for b in breeds)
    breeds_s = f"""<section class="section ground-surface" id="breeds" aria-labelledby="breeds-h">
<div class="wrap"><div class="section-head"><h2 id="breeds-h">Age charts for {n} breeds. <span class="muted">Each with its weight and life span.</span></h2></div>
<div class="grid"><nav class="links-grid span-8" aria-label="Dog age by breed">{links}</nav>
<div class="frame frame--photo span-4 start-9 breeds__photo">{img("photo-f120765202-960.jpg", "A close-up of a brindle dog with a grey muzzle looking straight at the camera", 960, 787, cls="frame__img", sizes="(max-width: 1023px) 100vw, 33vw")}</div></div></div>
</section>"""

    s4 = sizes["small"][3]
    gi = sizes["giant"][3]
    myth = f"""<section class="section statement" id="myth" data-moment="giant-type-pass" data-moment-opts='{{"image": "/assets/img/photo-f153212735-960.jpg", "travel": 60, "focusY": 60}}' aria-labelledby="myth-h">
<div class="wrap"><h2 class="mo-gt__type" id="myth-h">Not times<br>seven</h2>
<div class="mo-gt__row"><p>A dog is about 15 in human years at one and 24 at two. After that a small dog adds about {s4} a year and a giant dog about {gi}.</p><a class="link" href="/dog-age-calculator/">See the dog years chart</a></div></div>
</section>"""

    faqs = faq([
        ("Why do big dogs age faster?", f"Larger breeds tend to live shorter lives, so each year after the second adds more: {s4} for small dogs, {sizes['medium'][3]} for medium, {sizes['large'][3]} for large and {gi} for giant ones."),
        ("Where do the food numbers come from?", "Resting energy is 70 × body weight in kg to the power 0.75, multiplied by a life-stage factor such as 1.6 for a neutered adult."),
        ("Should I change my dog's food from this?", "Use it as a starting point. Check your dog's body condition and ask your vet, especially for puppies, seniors or dogs with health conditions."),
        ("Is Paw Math free?", "Yes. Every calculator runs in your browser and asks for nothing."),
    ], "Short answers about dog years and feeding amounts.", '<a class="link" href="/about/">Read about Paw Math</a>',
       note("Dog age · small", [("Age", "10 years"), ("Each year after two", f"+{s4}")], f"{round(dog_years(10, 'small'))}<small>human years</small>"))

    menu = ('<div class="menu-col span-3"><p class="t-label">Dogs</p><a href="#age">Dog age<span>Human years by size</span></a>'
            '<a href="/dog-food-calculator/">Dog food<span>Calories and cups a day</span></a><a href="#breeds">Breeds<span>Age charts by breed</span></a></div>'
            '<div class="menu-col span-3"><p class="t-label">Cats</p><a href="/cat-age-calculator/">Cat age<span>Cat years to human years</span></a>'
            '<a href="/cat-food-calculator/">Cat food<span>Calories a day</span></a></div>'
            '<a class="menu-card span-3 start-10" href="#breeds"><div class="panel">'
            + img("photo-f169451377-960.jpg", "A black, white and tan spaniel looking up", 960, 640, cls="frame__img", sizes="300px", pos="70% 40%")
            + f'</div><span class="t-card">Breed charts</span><span class="t-small muted">{n} breeds, small to giant</span></a>')
    nav = nav_mega("Paw Math", LOGO, [("Age", "#age"), ("Tools", "#tools"), ("Breeds", "#breeds"), ("Questions", "#faq")], menu, ACT)
    footer = footer_closing("footer closing footer--dark ground-inverse",
                            close_word("Find your dog's age in human years", "Free, in your browser, results as you type.", ACT, "Paw Math"),
                            "Paw Math", LOGO, "Age and food calculators for pet owners.",
                            [("Dogs", [("Dog age", "#age"), ("Dog food", "/dog-food-calculator/"), ("Breeds", "#breeds")]),
                             ("Cats", [("Cat age", "/cat-age-calculator/"), ("Cat food", "/cat-food-calculator/")]),
                             ("Popular", [("Labrador", "/labrador-retriever-age-in-human-years/"), ("Beagle", "/beagle-age-in-human-years/")]),
                             ("Site", [("Questions", "#faq"), ("About", "/about/"), ("Privacy", "/privacy/")])],
                            CREDITS)
    page_css = """
.nav__logo .logo-svg{width:22px;height:22px;margin-right:8px}
.panel>.tw__note .tw__line{justify-content:space-between}.panel>.tw__note .tw__line span{color:#6b665e}
#tools .panel{--p-h:240px;background:var(--bg)}#tools .panel>.tw__note{left:20px;right:20px}.tools-grid{row-gap:var(--gutter)}
@media (max-width:1023px){#tools .card{grid-column:span 6}#tools .panel{--p-h:170px}}@media (max-width:639px){#tools .card{grid-column:1/-1}}
.breeds__photo{height:100%;min-height:0}.breeds__photo img{width:100%;height:100%;object-fit:cover}
@media (max-width:1023px){.breeds__photo{grid-column:1/-1;height:auto;aspect-ratio:16/7;margin-top:var(--s-5)}#breeds .links-grid{grid-column:1/-1}}
@media (max-width:639px){.hero--product .hero__stage{aspect-ratio:auto;flex:1 1 auto;min-height:240px}.hero--product h1{font-size:32px}#tools{--hm:2}#tools .panel{--p-h:212px}#breeds .links-grid{--lc:2}#breeds .links-grid a span{display:none}}
"""
    write_home(out, STATIC, radius="round", buttons="solid",
               title="Paw Math: dog age and food calculators for owners",
               desc=f"Convert dog years to human years by size or for {n} breeds, convert cat years, and estimate daily food for dogs and cats, free in your browser.",
               url=site_url, css_block=open(os.path.join(ROOT, "sites", "deals", "pawmath.html"), encoding="utf-8").read(),
               moments=("giant-type-pass",), page_css=page_css,
               deal_comment="type: software (a free web tool) · deal: hero product (photograph edge to edge), nav-mega, close-word, footer-dark, rhythm surface-pairs (#tools, #breeds), buttons solid, mark: the client's paw logo · palette putty-black-teal, type geist · moments: giant-type-pass (#myth) · no shader effect",
               nav=nav, main="\n".join([hero, age, tools, breeds_s, myth, faqs]), footer=footer, ads=ads)
