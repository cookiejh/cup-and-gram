"""Pace Math home page (index.html). Called by build.py.

Plan (tasteskill): kind software (a free web tool). Deal: hero triptych, nav-cards, footer-dark,
close-type, rhythm space, buttons pill, radius soft; palette three-stones (dealt for wellness, the
nearest trade: a stone ground like a track-side wall and a muted olive accent that reads as outdoor
training kit, not a gym poster), type geist; moment line-carries-colour (#splits). The client's
stopwatch logo stands in for the dealt mark.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from home import write_home, footer_closing, close_type, faq, img, rlist, ARROW, CHEV, TOGGLE, esc  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
STATIC = os.path.join(ROOT, "static", "pacemath")
CREDITS = '<a class="credits" href="/credits.html">Photographs via Wikimedia Commons</a>'
LOGO = ('<svg class="logo-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
        '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5" style="stroke:var(--accent)"/><path d="M10 2h4"/></svg>')
KM_MI = 1.609344


def note(t, lines, big, cls="tw__note"):
    r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in lines)
    return f'<div class="{cls}" aria-hidden="true"><h5>{t}</h5>{r}<div class="tw__big">{big}</div></div>'


def build_home(out, races, targets, hms, nice_time, site_url, ads):
    ACT = ("Calculate your pace", "#pace")

    def pace(key, minutes):
        km = races[key][1]
        sec = minutes * 60
        return hms(sec / km * KM_MI), hms(sec / km)

    p5 = pace("5k", 25)
    pm = pace("marathon", 240)
    ph = pace("half-marathon", 120)

    def card(title, rows, big):
        r = "".join(f'<div class="tw__line"><span>{k}</span><b>{v}</b></div>' for k, v in rows)
        return f'<h5>{title}</h5>{r}<div class="tw__big">{big}</div>'

    sets = [
        (f'<div class="ly-piece" style="left:38%;top:30%;width:58%;height:64%">{img("photo-f116463648-960.jpg", "", 960, 638, lazy=False, sizes="360px", pos="40% 50%")}</div>'
         f'<div class="ly-piece tw__note pm-piece" style="left:4%;top:6%;width:50%">{card("5K in 25 minutes", [("Per mile", p5[0]), ("Per km", p5[1])], p5[0] + "<small>a mile</small>")}</div>'
         f'<div class="ly-piece tw__note pm-piece" style="left:4%;top:62%;width:30%">{card("Speed", [("mph", "7.5"), ("km/h", "12")], "")}</div>'),
        (f'<div class="ly-piece" style="left:4%;top:6%;width:56%;height:52%">{img("photo-f51296913-960.jpg", "", 960, 720, lazy=False, sizes="360px", pos="50% 50%")}</div>'
         f'<div class="ly-piece tw__note pm-piece" style="left:48%;top:44%;width:48%;bottom:4%">{card("Marathon in 4 hours", [("Per mile", pm[0]), ("Per km", pm[1])], pm[0] + "<small>a mile</small>")}</div>'),
        (f'<div class="ly-piece tw__note pm-piece" style="left:4%;top:8%;width:52%">{card("Half in 2 hours", [("Per mile", ph[0]), ("Per km", ph[1])], ph[0] + "<small>a mile</small>")}</div>'
         f'<div class="ly-piece tw__note pm-piece" style="left:44%;top:50%;width:52%;bottom:4%">{card("10K at 9:00 a mile", [("Finish", "55:55"), ("Per km", "5:36")], "55:55")}</div>'),
    ]
    collage = "".join(f'<div class="ly-collage__set{" is-on" if k == 0 else ""}"{"" if k == 0 else " aria-hidden=\"true\""}>{s}</div>' for k, s in enumerate(sets))
    hero = f"""<section class="hero hero--triptych" data-enter aria-labelledby="hero-h">
<div class="wrap"><div class="hero-text grid hero__grid">
<div class="span-3"><h1 id="hero-h">Pace calculators for runners</h1>
<p class="hero__lead">Type a race and a finish time to get the pace per mile and per kilometer. A 25-minute 5K is {p5[0]} a mile, {p5[1]} a kilometer.</p></div>
<div class="ly-collage span-6 start-4" role="img" aria-label="Pace Math results: the pace for a 25 minute 5K, a 4 hour marathon, a 2 hour half marathon and a 10K at 9 minutes a mile">{collage}</div>
<div class="span-3 start-10 hero__cta"><a class="btn btn--primary" href="#pace">Calculate your pace</a></div>
</div></div>
</section>"""

    # ---- app-frame: goal times beside the live pace calculator
    picks = "".join(f'<button type="button" data-goal="{r}:{m}" aria-pressed="{"true" if (r, m) == ("5k", 25) else "false"}"><span>{races[r][0]} in {nice_time(m)[1]}</span>'
                    f'<small>{pace(r, m)[0]} /mi</small></button>' for r, m in targets)
    ropts = "".join(f'<option value="{k}"{" selected" if k == "5k" else ""}>{esc(v[0])}</option>' for k, v in races.items())
    rdata = json.dumps({k: v[1] for k, v in races.items()})
    app = f"""<section class="section" id="pace" aria-labelledby="pace-h">
<div class="wrap"><div class="grid"><h2 class="span-5" id="pace-h">Pace for {len(targets)} race goals, or your own time</h2>
<p class="span-6 start-7">Pick a goal on the left or type your own finish time as h:mm:ss. The splits assume an even pace from the start line. <a class="link" href="/race-pace-chart/">Open the race pace chart</a></p></div>
<div class="ui app" data-ui="">
<div class="app__pane app__pane--list"><div class="pick" role="group" aria-label="Goal times"><div class="pick__head"><b>{len(targets)} goal times</b><span>pace</span></div>{picks}</div></div>
<div class="app__pane app__pane--open"><form class="calc" onsubmit="return false" aria-label="Pace calculator">
<div class="calc__fields"><label>Race<select id="pm-r">{ropts}</select></label><label>Finish time<input id="pm-t" type="text" inputmode="numeric" value="25:00" autocomplete="off"></label></div>
<div class="calc__out" aria-live="polite"><span id="pm-what"></span><output id="pm-out"></output><span id="pm-buy"></span></div>
<table><thead><tr><th>Split</th><th>Time</th></tr></thead><tbody id="pm-table"></tbody></table>
</form></div></div></div>
<script>(()=>{{const R={rdata},N={json.dumps({k: v[0] for k, v in races.items()})},$=i=>document.getElementById(i),M=1.609344;
const t=s=>{{const p=s.split(":").map(Number);return p.length==3?p[0]*3600+p[1]*60+p[2]:p.length==2?p[0]*60+p[1]:p[0]*60}};
const f=x=>{{x=Math.round(x);const h=Math.floor(x/3600),m=Math.floor(x%3600/60),s=x%60;return (h?h+":"+String(m).padStart(2,"0"):m)+":"+String(s).padStart(2,"0")}};
function run(){{const k=R[$("pm-r").value],T=t($("pm-t").value)||0;if(!T){{$("pm-out").textContent="—";return}}const pk=T/k,pm=pk*M;
$("pm-what").textContent=N[$("pm-r").value]+" in "+f(T);$("pm-out").innerHTML=f(pm)+" /mi<em>"+f(pk)+" /km</em>";$("pm-buy").textContent=(k/(T/3600)/M).toFixed(1)+" mph, "+(k/(T/3600)).toFixed(1)+" km/h";
const sp=[1,2,3,5,10,13.1,20,26.2].filter(x=>x*M<k-0.01).map(x=>"<tr><td>Mile "+x+"</td><td>"+f(pm*x)+"</td></tr>");sp.push("<tr><td>Finish</td><td>"+f(T)+"</td></tr>");$("pm-table").innerHTML=sp.join("");
document.querySelectorAll("[data-goal]").forEach(b=>{{const g=b.dataset.goal.split(":");b.setAttribute("aria-pressed",g[0]==$("pm-r").value&&g[1]*60==T?"true":"false")}})}}
$("pm-r").addEventListener("change",run);$("pm-t").addEventListener("input",run);
document.querySelectorAll("[data-goal]").forEach(b=>b.addEventListener("click",()=>{{const g=b.dataset.goal.split(":");$("pm-r").value=g[0];$("pm-t").value=f(g[1]*60);run()}}));run()}})()</script>
</section>"""

    # ---- the other three calculators
    cards = [
        ("/finish-time-calculator/", "Finish time calculator from your pace", "Hold 9:00 a mile and you finish a half marathon in 1:57:59.",
         note("At 9:00 a mile", [("5K", "27:58"), ("10K", "55:55")], "1:57:59<small>half</small>"), ""),
        ("/race-pace-chart/", "Race pace chart in 30-second steps", "Finish times for four distances at every pace from 6:00 to 14:00 a mile.",
         rlist([("8:00 /mi", "3:29:45"), ("9:00 /mi", "3:55:58"), ("10:00 /mi", "4:22:11")]), " ui-list"),
        ("/pace-converter/", "Pace converter for miles and kilometers", "10:00 a mile is 6:13 a kilometer, or 6 mph.",
         note("Pace converter", [("Per mile", "10:00")], "6:13<small>a km</small>"), " panel--low at-low"),
    ]
    ch = "".join(f'<a class="card card--row card--open span-4" href="{h}"><h3>{t}</h3><p>{p}</p><div class="panel{" ui-note" if not x.strip().startswith("ui-list") else ""}{x}" data-ui="">{nt}</div></a>'
                 for h, t, p, nt, x in cards)
    tools = f"""<section class="section" id="tools" aria-labelledby="tools-h">
<div class="wrap"><div class="section-head"><h2 id="tools-h">Three more calculators. <span class="muted">Finish times, charts and conversions.</span></h2></div>
<div class="grid">{ch}</div></div>
</section>"""

    # ---- even splits for a 4-hour marathon (line-carries-colour)
    mk = races["marathon"][1]
    srows = "".join(f'<li><span class="rows__name">{lbl}</span><span class="rows__value">{hms(14400 / mk * km, True)}</span></li>'
                    for lbl, km in [("Mile 5", 5 * KM_MI), ("10 km", 10), ("Half way, 13.1 mi", mk / 2), ("Mile 20", 20 * KM_MI), ("40 km", 40)])
    splits = f"""<section class="section ground-inverse" id="splits" data-moment="line-carries-colour" data-moment-opts='{{"from": "base"}}' aria-labelledby="splits-h">
<div class="wrap"><div class="grid">
<div class="span-6"><div class="section-head"><h2 id="splits-h">Even splits for a 4-hour marathon</h2><p>{pm[0]} a mile from the start line to the finish, checked at five points.</p></div>
<ul class="rows splits-rows">{srows}</ul><a class="link" href="/marathon-in-240-minutes-pace/">See every split for 4 hours</a></div>
<div class="frame frame--photo span-6 start-7 splits__photo">{img("photo-f182184903-960.jpg", "A runner in a cap and shorts leads a group along a bridge during a road race", 960, 686, cls="frame__img", sizes="(max-width: 1023px) 100vw, 50vw", pos="50% 40%", big=("photo-f182184903.jpg", 1280))}</div>
</div></div>
</section>"""

    links = "".join(f'<a href="/{r}-in-{m}-minutes-pace/">{races[r][0]} in {nice_time(m)[1]}<span>{pace(r, m)[0]}</span></a>' for r, m in targets)
    goals = f"""<section class="section" id="goals" aria-labelledby="goals-h">
<div class="wrap"><div class="section-head"><h2 id="goals-h">{len(targets)} goal pages with splits. <span class="muted">5K to marathon, each with mile and kilometer splits.</span></h2></div>
<div class="grid"><nav class="links-grid span-8" aria-label="Pace by goal time">{links}</nav>
<div class="panel goals__panel span-4 start-9" data-ui="">{rlist([(f"{races[r][0]} in {nice_time(m)[1]}", pace(r, m)[0] + " /mi") for r, m in (("half-marathon", 100), ("half-marathon", 120), ("half-marathon", 150), ("marathon", 180), ("marathon", 210), ("marathon", 240), ("marathon", 270), ("marathon", 300))])}</div></div></div>
</section>"""

    faqs = faq([
        ("Does the pace calculator allow for hills or a slow start?", "No. Every split assumes an even pace. Most runners start a little slower and finish a little faster, which ends at the same time."),
        ("Why does my watch read more than 26.2 miles?", "Marathon courses are measured on the shortest line. Weaving round other runners often adds 1 to 2%, so aim a few seconds a mile faster."),
        ("How do I type a finish time?", "As h:mm:ss or mm:ss. 1:45:00 is an hour and three quarters, and 25:00 is 25 minutes."),
        ("Can the pace calculator use kilometers?", "Yes. Every result shows both, and the pace converter switches between minutes per mile and per kilometer."),
        ("Is Pace Math free?", "Yes. It runs in your browser with no account and no app to install."),
    ], "Short answers about pace, splits and finish times.", '<a class="link" href="/about/">Read about Pace Math</a>',
       note("10K in 50 minutes", [("Per km", "5:00")], "8:03<small>a mile</small>"))

    # nav-cards: one word opens three picture cards
    cards_nav = [
        ("#pace", f'<div class="panel">{img("photo-f149395358-960.jpg", "An empty red running track curving past a sports field", 960, 720, cls="frame__img", sizes="400px")}</div>', "Pace calculator", "Pace from a finish time"),
        ("/finish-time-calculator/", f'<div class="panel">{note("At 8:00 a mile", [("10K", "49:43")], "3:29:45")}</div>', "Finish time", "Time from a pace"),
        ("/pace-converter/", f'<div class="panel">{note("Converter", [("9:00 /mi", "5:36 /km")], "6.7 mph")}</div>', "Pace converter", "Miles to kilometers"),
    ]
    menu = "".join(f'<a class="menu-card span-4" href="{h}">{pnl}<span class="t-card">{t}</span><span class="t-small muted">{d}</span></a>' for h, pnl, t, d in cards_nav)
    items = [("Pace", "#pace"), ("Tools", "#tools"), ("Splits", "#splits"), ("Goals", "#goals"), ("Questions", "#faq")]
    links_nav = "".join(
        (f'<div class="nav__item"><a class="nav__link" href="{h}">{w} {CHEV}</a><div class="nav__menu"><div class="wrap grid">{menu}</div></div></div>' if k == 0
         else f'<div class="nav__item"><a class="nav__link" href="{h}">{w}</a></div>') for k, (w, h) in enumerate(items))
    nav = (f'<header class="nav"><div class="wrap nav__bar"><a class="skip-link" href="#top">Skip to content</a>'
           f'<a class="nav__logo" href="#top">{LOGO}Pace Math</a><nav class="nav__links" aria-label="Main">{links_nav}</nav>'
           f'<div class="nav__actions"><a class="btn btn--primary" href="#pace">Calculate your pace</a></div>{TOGGLE}</div></header>')
    footer = footer_closing("footer closing footer--dark ground-inverse",
                            close_type("Work out the pace for your next race", "Free, no account, in miles and kilometers.", ACT),
                            "Pace Math", LOGO, "Pace calculators for runners.",
                            [("Pace", [("Calculator", "#pace"), ("Splits", "#splits"), ("Goals", "#goals")]),
                             ("Tools", [("Finish time", "/finish-time-calculator/"), ("Pace chart", "/race-pace-chart/"), ("Converter", "/pace-converter/")]),
                             ("Races", [("5K", "/5k-in-25-minutes-pace/"), ("Half", "/half-marathon-in-120-minutes-pace/"), ("Marathon", "/marathon-in-240-minutes-pace/")]),
                             ("Site", [("Questions", "#faq"), ("About", "/about/"), ("Privacy", "/privacy/")])],
                            CREDITS)
    page_css = """
.nav__logo .logo-svg{width:22px;height:22px;margin-right:8px}
.pm-piece{padding:20px 22px;background:#fff;color:#1d1b18}.pm-piece .tw__line{justify-content:space-between;border-bottom:1px solid #ece8e1;padding-bottom:8px}
.pm-piece .tw__line span{color:#6b665e}.pm-piece .tw__big{margin-top:auto}.pm-piece .tw__big:empty{display:none}.ly-collage .tw__note{display:flex;flex-direction:column}
.panel>.tw__note .tw__line{justify-content:space-between}.panel>.tw__note .tw__line span{color:#6b665e}
#tools .panel{--p-h:200px;--ay:24px;background:var(--surface)}#tools .card>.panel{margin-top:20px}#tools .card--row>p{min-height:0}
.hero--triptych .hero__cta .btn{height:var(--btn-h);font-size:var(--t-body);padding-inline:var(--s-5)}
.splits-rows{margin:0 0 var(--s-5);padding:0}
.splits__photo{height:100%;min-height:0}.splits__photo img{width:100%;height:100%;object-fit:cover}
#goals .links-grid{--lc:3}
.goals__panel{--p-h:100%;height:100%}.goals__panel>.tw__list{top:50%;transform:translateY(-50%)}
@media (max-width:1023px){.splits__photo{grid-column:1/-1;height:auto;aspect-ratio:16/9;margin-top:var(--s-5)}#splits .span-6{grid-column:1/-1}#goals .links-grid{--lc:2;grid-column:1/-1}.goals__panel{--p-h:300px;height:auto;margin-top:var(--s-5);grid-column:1/-1}.goals__panel>.tw__list{top:var(--ay,32px);transform:none}}
@media (max-width:639px){#tools .panel{--p-h:170px;--ay:14px}.nav__actions .btn{padding-inline:14px}#goals .links-grid{--lc:2}#goals .links-grid a span{display:none}.goals__panel{--p-h:760px}#goals{--hm:2}}
@media (max-width:430px){html .nav:not(.is-open) .nav__actions{display:none}html .nav:not(.is-open) .nav__actions + .nav__toggle{margin-left:auto}}
"""
    write_home(out, STATIC, radius="soft", buttons="pill", ground="sand",
               title="Pace Math: running pace calculators for 5K to marathon",
               desc="Work out your running pace per mile and per kilometer from a finish time, with even splits and goal pages for the 5K, 10K, half marathon and marathon, free in your browser.",
               url=site_url, css_block=open(os.path.join(ROOT, "sites", "deals", "pacemath.html"), encoding="utf-8").read(),
               moments=("line-carries-colour",), page_css=page_css,
               deal_comment="type: software (a free web tool) · deal: hero triptych, nav-cards, close-type, footer-dark, rhythm space, buttons pill, mark: the client's stopwatch logo, ground sand · palette three-stones, type geist · moments: line-carries-colour (#splits) · no shader effect",
               nav=nav, main="\n".join([hero, app, tools, splits, goals, faqs]), footer=footer, ads=ads)
