"""Paw Math: dog and cat calculators. Run: python3 sites/pawmath/build.py"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import Site, card, field, select, table, links, tools, fmt, esc, qa

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
        '<ellipse cx="12" cy="15.5" rx="4.2" ry="3.6" stroke="#4F7A52"/><circle cx="6.5" cy="10" r="1.7"/><circle cx="17.5" cy="10" r="1.7"/>'
        '<circle cx="9.5" cy="6.5" r="1.7"/><circle cx="14.5" cy="6.5" r="1.7"/></svg>')
S = Site("pawmath", "Paw Math", "https://pawmath-clg.pages.dev", "#4F7A52", "#E4EEE2", LOGO,
         [("Dog age", "/dog-age-calculator/"), ("Cat age", "/cat-age-calculator/"), ("Food", "/dog-food-calculator/")],
         "Free pet calculators.")

# Human-year estimates: year 1 and 2 fixed, then a per-year step by size class.
# A widely used approximation; individual dogs vary.
SIZES = {"small": ("Small (up to 20 lb)", 15, 24, 4), "medium": ("Medium (21–50 lb)", 15, 24, 5),
         "large": ("Large (51–100 lb)", 15, 24, 6), "giant": ("Giant (over 100 lb)", 12, 22, 7)}


def dog_years(age, size):
    _, y1, y2, step = SIZES[size]
    if age <= 1:
        return y1 * age
    if age <= 2:
        return y1 + (y2 - y1) * (age - 1)
    return y2 + step * (age - 2)


SIZE_JS = "const Z=" + json.dumps({k: v[1:] for k, v in SIZES.items()}) + ";"
dog_js = SIZE_JS + """const a=v('a'),z=Z[s('z')];let h=a<=1?z[0]*a:a<=2?z[0]+(z[1]-z[0])*(a-1):z[1]+z[2]*(a-2);
o.innerHTML='<small>'+a+' dog year'+(a==1?'':'s')+'</small>'+Math.round(h)+'<em>human years</em>'"""


def dog_card(size="medium", age=5):
    return card([[field("a", "Dog's age (years)", age, "0.5"), select("z", "Size", [(k, v[0]) for k, v in SIZES.items()], size)]], dog_js)


breeds = json.load(open(os.path.join(HERE, "data", "breeds.json")))
breeds.sort(key=lambda b: b["name"])
breed_links = [(b["name"], f"/{b['slug']}-age-in-human-years/") for b in breeds]

TOOLS = [("Dog Age Calculator", "Dog years to human years by size", "/dog-age-calculator/"),
         ("Cat Age Calculator", "Cat years to human years", "/cat-age-calculator/"),
         ("Dog Food Calculator", "Daily calories and cups", "/dog-food-calculator/"),
         ("Cat Food Calculator", "Daily calories for your cat", "/cat-food-calculator/")]

# The home page is its own design (home_page.py); the tool pages below keep the document layout.
sys.path.insert(0, HERE)
from home_page import build_home  # noqa: E402
build_home(S.out, breeds, SIZES, dog_years, S.url,
           f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={S.ads}" crossorigin="anonymous"></script>' if S.ads else "")
S.urls.append("/")

def senior(life):
    nums = [int(x) for x in re.findall(r"\d+", life)]
    return round(sum(nums[:2]) / len(nums[:2]) * 0.75) if nums else None


chart_rows = [[f"{a}"] + [str(round(dog_years(a, z))) for z in SIZES] for a in range(1, 17)]
S.add("/dog-age-calculator/", "Dog Age Calculator – Dog Years to Human Years by Size",
      "Convert your dog's age to human years. Small, medium, large and giant dogs age at different rates.",
      dog_card() + "<h2>Dog years chart</h2>" + table(["Dog age", "Small", "Medium", "Large", "Giant"], chart_rows)
      + "<p class='note'>The old “multiply by 7” rule is a myth. Dogs mature quickly in their first two years, and larger breeds age faster after that.</p>"
      + qa([("Is one dog year really seven human years?", "No. Dogs mature much faster in their first two years, then age more slowly. Size matters too: large and giant dogs age faster later in life than small dogs."),
            ("How old is a 1 year old dog in human years?", "About 15 human years for most dogs, roughly the age of a young teenager."),
            ("Which size group is my dog?", "Small is up to 20 lb, medium 21–50 lb, large 51–100 lb and giant over 100 lb, using your dog's adult weight.")])
      + "<h2>By breed</h2>" + links(breed_links),
      eyebrow="Dogs", h1="Dog Age Calculator", lede="Dogs grow up fast in the first two years, then age at a pace set by their size.")

for b in breeds:
    p = f"/{b['slug']}-age-in-human-years/"
    rows = [[f"{a} years", str(round(dog_years(a, b["size"])))] for a in (1, 2, 3, 5, 7, 10, 12, 14)]
    five = round(dog_years(5, b["size"]))
    S.add(p, f"{b['name']} Age in Human Years – Calculator & Chart",
          f"How old is a {b['name']} in human years? A 5 year old {b['name']} is about {five} in human years. Free calculator and chart.",
          f"<p class='answer'><strong>A 5 year old {esc(b['name'])} is about {five} in human years.</strong> "
          f"{esc(b['name'])}{'' if b['name'].endswith('s') else 's'} are a {b['size']} breed, typically {esc(b['weight'])}, with a usual life expectancy of {esc(b['life'])}.</p>"
          + dog_card(b["size"]) + f"<h2>{esc(b['name'])} age chart</h2>" + table(["Dog age", "Human years"], rows)
          + f"<h2>How {esc(b['name'])} years are counted</h2><p>Dogs grow up fast. A {esc(b['name'])}'s first year equals about {SIZES[b['size']][1]} human years "
            f"and the second brings it to about {SIZES[b['size']][2]}. After that, a {b['size']} dog ages roughly {SIZES[b['size']][3]} human years for each calendar year. "
            "Bigger dogs age faster in later life, which is why there is no single “multiply by 7” rule.</p>"
            + (f"<p>Veterinary guidelines often treat the last quarter of a dog's expected lifespan as its senior years. With a typical lifespan of {esc(b['life'])}, "
               f"a {esc(b['name'])} can be thought of as a senior from about age {senior(b['life'])}, when regular check-ups become more important.</p>" if senior(b['life']) else "")
          + qa([(f"How old is a 5 year old {b['name']} in human years?", f"About {five} human years."),
                (f"How old is a 10 year old {b['name']} in human years?", f"About {round(dog_years(10, b['size']))} human years."),
                (f"How long do {b['name']}{'' if b['name'].endswith('s') else 's'} live?", f"Typically {esc(b['life'])}. Genetics, weight, exercise and vet care all make a difference."),
                (f"How big does a {b['name']} get?", f"Adult {esc(b['name'])}{'' if b['name'].endswith('s') else 's'} are typically {esc(b['weight'])}, which puts them in the {b['size']} size group for age estimates.")])
          + "<h2>Other breeds</h2>" + links([x for x in breed_links if x[1] != p]),
          eyebrow="Dog age by breed", h1=f"{esc(b['name'])} Age in Human Years", crumbs=[("Dog Age Calculator", S.url + "/dog-age-calculator/")])

cat_rows = [[str(a), str(15 if a == 1 else 24 + 4 * (a - 2))] for a in range(1, 21)]
S.add("/cat-age-calculator/", "Cat Age Calculator – Cat Years to Human Years",
      "Convert your cat's age to human years. A 1 year old cat is about 15, a 2 year old about 24, then about 4 human years per cat year.",
      card([[field("a", "Cat's age (years)", 5, "0.5")]],
           """const a=v('a');const h=a<=1?15*a:a<=2?15+9*(a-1):24+4*(a-2);o.innerHTML='<small>'+a+' cat year'+(a==1?'':'s')+'</small>'+Math.round(h)+'<em>human years</em>'""")
      + "<h2>Cat years chart</h2>" + table(["Cat age", "Human years"], cat_rows),
      eyebrow="Cats", h1="Cat Age Calculator", lede="Cats reach adulthood in about two years, then age about four human years for each year.")

S.add("/dog-food-calculator/", "Dog Food Calculator – How Much Should I Feed My Dog?",
      "Estimate your dog's daily calories from weight and life stage, and convert to cups using the calories on your food bag.",
      card([[field("w", "Weight (lb)", 40), select("st", "Life stage", [("1.6", "Adult, neutered"), ("1.8", "Adult, intact"), ("1.0", "Weight loss"),
                                                                       ("2.0", "Puppy over 4 months"), ("3.0", "Puppy under 4 months"), ("2.0", "Active / working")], "1.6")],
            [field("k", "Calories per cup (from bag)", 350)]],
           """const kg=v('w')/2.2046,r=70*Math.pow(kg,0.75),cal=r*parseFloat(s('st'));o.innerHTML='<small>about '+Math.round(cal)+' kcal per day</small>'+(cal/(v('k')||1)).toFixed(1)+' cups<em>per day</em>'""")
      + "<h2>How it works</h2><ul class='steps'><li>Resting energy = 70 × (body weight in kg)<sup>0.75</sup>.</li>"
      "<li>That number is multiplied by a life-stage factor (1.6 for a typical neutered adult).</li>"
      "<li>Divide by the calories per cup printed on your food to get cups.</li></ul>"
      "<p class='note'>This is a starting point. Adjust based on your dog's body condition and ask your vet, especially for puppies, seniors or dogs with health conditions.</p>",
      eyebrow="Dogs", h1="Dog Food Calculator", lede="Daily calories and cups of food, based on the formula vets commonly use.")

S.add("/cat-food-calculator/", "Cat Food Calculator – Daily Calories for Your Cat",
      "Estimate how many calories your cat needs per day from weight and life stage.",
      card([[field("w", "Weight (lb)", 10), select("st", "Life stage", [("1.2", "Adult, neutered"), ("1.4", "Adult, intact"), ("0.8", "Weight loss"), ("2.5", "Kitten")], "1.2")],
            [field("k", "Calories per cup or can", 400)]],
           """const kg=v('w')/2.2046,r=70*Math.pow(kg,0.75),cal=r*parseFloat(s('st'));o.innerHTML='<small>about '+Math.round(cal)+' kcal per day</small>'+(cal/(v('k')||1)).toFixed(2)+'<em>cups or cans per day</em>'""")
      + "<p class='note'>A starting point only. Indoor cats often need less; check with your vet before changing your cat's diet.</p>",
      eyebrow="Cats", h1="Cat Food Calculator", lede="A quick estimate of your cat's daily calorie needs.")

S.entities = [b['name'] for b in breeds]
S.finish("Paw Math offers free calculators for dog and cat owners. Results are general estimates and are not a substitute for advice from a veterinarian.")
