"""Pace Math: running pace calculators. Run: python3 sites/pacemath/build.py"""
import json, os, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import Site, card, field, select, table, links, tools, esc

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

S.add("/", "Pace Math – Running Pace, Finish Time & Race Pace Calculators",
      "Free running calculators: pace per mile and per kilometer, finish time from pace, and pace charts for 5K, 10K, half marathon and marathon goals.",
      tools([("Pace Calculator", "Pace per mile and km from any finish time", "/pace-calculator/"),
             ("Finish Time Calculator", "Predict your race time from your pace", "/finish-time-calculator/"),
             ("Race Pace Chart", "Goal times for every distance", "/race-pace-chart/"),
             ("Pace Converter", "Minutes per mile ↔ minutes per km", "/pace-converter/")])
      + "<h2>Goal race paces</h2>" + links(tlinks),
      eyebrow="Running calculators", h1="Know your pace,<br>run your race.", lede="Quick, exact pace math for training runs and race day.")

S.add("/pace-calculator/", "Running Pace Calculator – Pace per Mile and per Km",
      "Calculate your running pace per mile and per kilometer from your finish time for a 5K, 10K, half marathon, marathon or mile.",
      pace_card() + "<h2>Popular goals</h2>" + links(tlinks),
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
S.add("/race-pace-chart/", "Race Pace Chart – 5K, 10K, Half Marathon and Marathon Times by Pace",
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
    S.add(path, f"{name} in {word}: Pace per Mile and Km, With Splits",
          f"To run a {name} in {word} you need a {hms(pm)} per mile pace ({hms(pk)} per km). Mile and kilometer splits included.",
          f"<p class='answer'><strong>To run a {name} in {word}, hold about {hms(pm)} per mile ({hms(pk)} per km).</strong> "
          f"That is {(km / (sec / 3600)) / KM_PER_MI:.1f} mph.</p>" + pace_card(str(km) if km != 21.0975 else "21.0975", clock)
          + f"<div class='cols' style='display:grid;grid-template-columns:1fr 1fr;gap:24px'><div><h2>Mile splits</h2>{table(['Split', 'Time'], split_mi)}</div>"
            f"<div><h2>Km splits</h2>{table(['Split', 'Time'], split_km)}</div></div>"
          + "<h2>Other goals</h2>" + links([x for x in tlinks if x[1] != path]),
          eyebrow=f"{name} pace", h1=f"{name} in {word}",
          head=S.faq([(f"What pace do I need to run a {name} in {word}?", f"About {hms(pm)} per mile, or {hms(pk)} per kilometer.")]))

S.finish("Pace Math is a free set of calculators for runners. Times assume an even pace; hills, weather and course length change real results.")
shutil.copy(os.path.join(HERE, "..", "..", "static", "pacemath", "favicon.svg"), S.out)
