"""Pace Math: running pace calculators. Run: python3 sites/pacemath/build.py"""
import json, os, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import Site, card, field, select, table, links, tools, esc, qa

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5" stroke="#1D4ED8"/><path d="M10 2h4"/></svg>')
S = Site("pacemath", "Pace Math", "https://pacemath.pages.dev", "#1D4ED8", "#E3EAFB", LOGO,
         [("Pace", "/pace-calculator/"), ("Finish time", "/finish-time-calculator/"), ("Races", "/race-pace-chart/")],
         "Free running pace calculators.")

KM_PER_MI = 1.609344
RACES = {"5k": ("5K", 5.0), "10k": ("10K", 10.0), "half-marathon": ("Half Marathon", 21.0975), "marathon": ("Marathon", 42.195)}


def hms(sec, force_h=False):
    sec = int(round(sec))
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if (h or force_h) else f"{m}:{s:02d}"


def nice_time(minutes):
    h, m = divmod(minutes, 60)
    if h and m:
        return f"{h} hour{'s' if h > 1 else ''} {m} minutes", f"{h}:{m:02d}:00"
    if h:
        return f"{h} hour{'s' if h > 1 else ''}", f"{h}:00:00"
    return f"{m} minutes", f"{m}:00"


JS_HELP = "function t(s){const p=s.split(':').map(Number);return p.length==3?p[0]*3600+p[1]*60+p[2]:p.length==2?p[0]*60+p[1]:p[0]*60}" \
          "function f(x){x=Math.round(x);const h=Math.floor(x/3600),m=Math.floor(x%3600/60),s=x%60;return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(s).padStart(2,'0')}"
DIST_OPTS = [("5", "5K"), ("10", "10K"), ("21.0975", "Half marathon"), ("42.195", "Marathon"), ("1.609344", "1 mile")]


def pace_card(dist="5", time="25:00"):
    return card([[select("d", "Distance", DIST_OPTS, dist), field("tm", "Finish time (h:mm:ss)", time, kind="text")]],
                JS_HELP + ";const k=parseFloat(s('d')),T=t(s('tm'));o.innerHTML='<small>average pace</small>'+f(T/k*1.609344)+' /mi<em>'+f(T/k)+' /km</em>'")


targets = json.load(open(os.path.join(HERE, "data", "targets.json")))
tlinks = [(f"{RACES[r][0]} in {nice_time(m)[0]}", f"/{r}-in-{m}-minutes-pace/") for r, m in targets]

# The home page is its own design (home_page.py); the tool pages below keep the document layout.
sys.path.insert(0, HERE)
from home_page import build_home  # noqa: E402
build_home(S.out, RACES, targets, hms, nice_time, S.url,
           f'\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={S.ads}" crossorigin="anonymous"></script>' if S.ads else "")
S.urls.append("/")

S.add("/pace-calculator/", "Running Pace Calculator – Pace per Mile and per Km",
      "Calculate your running pace per mile and per kilometer from your finish time for a 5K, 10K, half marathon, marathon or mile.",
      pace_card() + qa([("How is running pace calculated?", "Pace is your finish time divided by the distance. For example, a 25:00 5K is 25 minutes ÷ 5 km = 5:00 per km, or 8:03 per mile."),
                        ("What is the difference between pace and speed?", "Pace is time per distance (minutes per mile or km). Speed is distance per time (mph or km/h). Runners usually talk in pace; treadmills usually show speed."),
                        ("How many miles is a half marathon?", "13.1 miles (21.0975 km). A marathon is 26.2 miles (42.195 km).")])
      + "<h2>Popular goals</h2>" + links(tlinks),
      eyebrow="Pace", h1="Pace Calculator", lede="Enter a distance and finish time to get your average pace.")

S.add("/finish-time-calculator/", "Race Finish Time Calculator – Predict Your Time From Pace",
      "Calculate your finish time for a 5K, 10K, half marathon or marathon from your pace per mile or per kilometer.",
      card([[field("p", "Pace (m:ss)", "9:00", kind="text"), select("u", "Per", [("mi", "mile"), ("km", "kilometer")], "mi")]],
           JS_HELP + ";const P=t(s('p'))/(s('u')=='mi'?1.609344:1);o.innerHTML='<small>at '+s('p')+' per '+(s('u')=='mi'?'mile':'km')+'</small>'"
                     "+f(P*21.0975)+'<em>half · 5K '+f(P*5)+' · 10K '+f(P*10)+' · marathon '+f(P*42.195)+'</em>'"),
      eyebrow="Finish time", h1="Finish Time Calculator", lede="Hold a steady pace and see where it gets you at every distance.")

rows = []
for p in range(6 * 60, 14 * 60 + 1, 30):
    pk = p / KM_PER_MI
    rows.append([f"{hms(p)} /mi", f"{hms(pk)} /km"] + [hms(pk * d, True) if d > 15 else hms(pk * d) for _, d in RACES.values()])
S.add("/race-pace-chart/", "Race Pace Chart – 5K, 10K, Half & Marathon Times",
      "Finish times for 5K, 10K, half marathon and marathon at every pace from 6:00 to 14:00 per mile.",
      table(["Pace /mi", "Pace /km", "5K", "10K", "Half", "Marathon"], rows),
      eyebrow="Chart", h1="Race Pace Chart", lede="Finish times at an even pace, from 6:00 to 14:00 per mile.")

S.add("/pace-converter/", "Pace Converter – Minutes per Mile to Minutes per Km",
      "Convert running pace between minutes per mile and minutes per kilometer, plus speed in mph and km/h.",
      card([[field("p", "Pace (m:ss)", "10:00", kind="text"), select("u", "Per", [("mi", "mile"), ("km", "kilometer")], "mi")]],
           JS_HELP + ";const P=t(s('p')),mi=s('u')=='mi',other=mi?P/1.609344:P*1.609344,mph=3600/(mi?P:P*1.609344);"
                     "o.innerHTML='<small>'+s('p')+' per '+(mi?'mile':'km')+'</small>'+f(other)+(mi?' /km':' /mi')+'<em>'+mph.toFixed(1)+' mph · '+(mph*1.609344).toFixed(1)+' km/h</em>'"),
      eyebrow="Pace", h1="Pace Converter", lede="Switch between per-mile and per-kilometer pace in one step.")

for r, m in targets:
    name, km = RACES[r]
    sec = m * 60
    pk, pm = sec / km, sec / km * KM_PER_MI
    word, clock = nice_time(m)
    path = f"/{r}-in-{m}-minutes-pace/"
    miles = km / KM_PER_MI
    split_mi = [[f"Mile {i}", hms(pm * i, sec >= 3600)] for i in range(1, int(miles) + 1)] + [[name + " finish", clock]]
    split_km = [[f"{i} km", hms(pk * i, sec >= 3600)] for i in (1, 2, 3, 4, 5, 10, 15, 20, 21.0975, 25, 30, 35, 40, 42.195) if i <= km]
    S.add(path, f"{name} in {word}: Pace per Mile and Km",
          f"To run a {name} in {word} you need a {hms(pm)} per mile pace ({hms(pk)} per km). Mile and kilometer splits included.",
          f"<p class='answer'><strong>To run a {name} in {word}, hold about {hms(pm)} per mile ({hms(pk)} per km).</strong> "
          f"That is {(km / (sec / 3600)) / KM_PER_MI:.1f} mph.</p>" + pace_card(str(km) if km != 21.0975 else "21.0975", clock)
          + f"<div class='cols' style='display:grid;grid-template-columns:1fr 1fr;gap:24px'><div><h2>Mile splits</h2>{table(['Split', 'Time'], split_mi)}</div>"
            f"<div><h2>Km splits</h2>{table(['Split', 'Time'], split_km)}</div></div>"
          + f"<h2>Running it on race day</h2><p>A {name} is {km:g} km ({miles:.2f} miles). Finishing in {word} means covering each kilometer in {hms(pk)} "
            f"and each mile in {hms(pm)}. Most runners do best starting a few seconds per mile slower than goal pace and finishing slightly faster "
            "(a negative split), rather than banking time early. GPS watches often measure a little long on real courses, so aim a touch quicker than the number on this page.</p>"
          + qa([(f"What pace do I need to run a {name} in {word}?", f"About {hms(pm)} per mile, or {hms(pk)} per kilometer."),
                (f"What treadmill speed is a {word} {name}?", f"About {(km / (sec / 3600)) / KM_PER_MI:.1f} mph, or {km / (sec / 3600):.1f} km/h."),
                (f"What should my halfway split be for a {word} {name}?", f"At an even pace, you reach halfway in about {hms(sec / 2, sec >= 3600)}. Being a few seconds slower than that is a sensible plan.")])
          + "<h2>Other goals</h2>" + links([x for x in tlinks if x[1] != path]),
          eyebrow=f"{name} pace", h1=f"{name} in {word}", crumbs=[("Pace Calculator", S.url + "/pace-calculator/")])

S.entities = [v[0] for v in RACES.values()]
S.finish("Pace Math is a free set of calculators for runners. Times assume an even pace; hills, weather and course length change real results.")
shutil.copy(os.path.join(HERE, "..", "..", "static", "pacemath", "favicon.svg"), S.out)
