"""Dashboard mockups: the week as six hurdles, today's check-in, goals, minutes, recent sessions, and the comeback state.
Pages are built by build.py through make_pages(). Same story as Activities: today is Sunday 29 November (comeback: Tuesday 2 December)."""
import activities_screen as A
import goals_page as GP
import habits_screen as H

RING_CSS = GP.CSS[GP.CSS.index("/* ring around a sticker */"):GP.CSS.index("/* closest to clearing */")]

# (sticker, short day) for the workouts that cleared a hurdle, in order
CLEARED = [("gym", "Mon"), ("yog", "Tue"), ("cyc", "Wed"), ("swm", "Fri"), ("run", "Sat")]
# (id, sticker, name, streak, done)
HABITS = [("h6", "sleep", "Sleep by 23:30", 3, False), ("h5", "meal", "Meal prep", 4, False),
          ("h3", "read", "Read 20 pages", 5, True), ("h2", "yog", "10-minute stretch", 9, True), ("h1", "water", "Drink 8 glasses", 12, True)]
COMEBACK_HABITS = [("h6", "sleep", "Sleep by 23:30", 0, False), ("h2", "yog", "10-minute stretch", 0, False), ("h1", "water", "Drink 8 glasses", 0, False)]
RECENT = [("s1", "Sat 28 Nov", "07:15", "42 min · 6.2 km"), ("s2", "Fri 27 Nov", "18:00", "42 min"), ("s3", "Wed 25 Nov", "17:30", "55 min · 12.2 km")]
# minutes per day, Mon to Sun
THIS = [45, 30, 55, 0, 42, 42, 0]
LAST = [35, 50, 0, 45, 0, 38, 0]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

GLYPHS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="d-bolt" viewBox="0 0 24 24"><path d="m13 3-8 11h6l-1 7 8-11h-6z"/></symbol>
</defs></svg>"""


def glyph(name):
    return A.glyph(name)


def hurdles(cleared, planned, count=6):
    out = ""
    for i in range(count):
        if i < len(cleared):
            key, day = cleared[i]
            out += (f'<li class="d-h c"><span class="d-s fx">{A.stk(key)}<i class="d-ok">{glyph("check")}</i></span><b>{day}</b></li>')
        elif planned and i == len(cleared):
            out += (f'<li class="d-h n plan" id="dlast"><span class="d-s">{A.stk(planned)}<i class="d-ok">{glyph("check")}</i></span><b>Today</b></li>')
        else:
            out += f'<li class="d-h n"><span class="d-s"><em class="num">{i + 1}</em></span><b></b></li>'
    return out


def lane(comeback):
    if comeback:
        return (f'<section class="lane on-ink d-lane calm" aria-labelledby="lh"><h2 id="lh">A short one counts too</h2>'
                f'<p>3 days since your last workout. Your week is still open.</p>'
                f'<ol class="track d-track" style="--n:6" aria-label="This week: 0 of 6 workouts">{hurdles([], None)}</ol>'
                f'<div class="d-quick"><a class="btn sm" href="log.html">{glyph("plus")}Log a short one</a>'
                f'<a class="btn sm line" href="log.html?type=walking&amp;min=10">10-min walk</a>'
                f'<a class="btn sm line" href="log.html?type=yoga&amp;min=5">5-min stretch</a></div></section>')
    return (f'<section class="lane on-ink d-lane" aria-labelledby="lh"><h2 id="lh">5 of 6 workouts</h2><p id="lp">Yoga tonight finishes your week.</p>'
            f'<div class="bib num" id="lbib" aria-label="83 percent of the weekly goal">83%</div>'
            f'<ol class="track d-track" style="--n:6" aria-label="This week: 5 of 6 workouts">{hurdles(CLEARED, "yog")}</ol>'
            f'<div class="lane-foot"><span><b class="num" id="lmin">214</b> active min</span><span><b class="num">18.4</b> km</span></div></section>')


def habit_row(h):
    hid, key, name, streak, done = h
    chip = f'<span class="streak"><svg class="i" aria-hidden="true"><use href="#flame"/></svg>{streak}<span class="sr"> day streak</span></span>' if streak else ""
    return (f'<li class="d-row fx{" done" if done else ""}" data-id="{hid}"><button type="button" class="tick" aria-pressed="{"true" if done else "false"}" aria-label="{name}">'
            f'<svg class="i" aria-hidden="true"><use href="#check"/></svg></button>'
            f'<span class="d-art">{H.art(key, fx=True)}</span><span class="d-name"><b>{name}</b></span>{chip}</li>')


def today(comeback):
    rows = COMEBACK_HABITS if comeback else HABITS
    done = sum(1 for r in rows if r[4])
    plan = ""
    if not comeback:
        plan = (f'<li class="d-plan fx" id="dplan"><span class="d-ghost">{A.stk("yog")}</span>'
                f'<span class="d-name"><b>Yoga</b><small class="num">18:30 · 30 min · planned</small></span>'
                f'<button type="button" class="btn sm go" id="ddone">{glyph("check")}Mark done</button></li>')
    pct = round(done / len(rows) * 100)
    return (f'<section class="card d-today" aria-labelledby="th"><div class="hd"><h2 id="th">Today</h2>'
            f'<span class="muted small num" id="dcount" data-n="{len(rows)}">{done} of {len(rows)} habits done</span></div>'
            f'<div class="bar d-bar" aria-hidden="true"><i id="dbar" style="width:{pct}%"></i></div>'
            f'<ul class="d-list">{plan}{"".join(habit_row(h) for h in rows)}</ul>'
            f'<a class="d-foot" href="habits.html">Open habits{glyph("chev")}</a></section>')


def goals(comeback):
    if comeback:
        items = [("yog", "Yoga twice a week", "0", "2", "sessions", 0, "2 to go · ends Sun", "risk"),
                 ("any", "Be active 150 minutes a week", "0", "150", "min", 0, "Ends Sun 6 Dec", "plain")]
    else:
        items = [("yog", "Yoga twice a week", "1", "2", "sessions", 50, "Last day · 1 to go", "risk"),
                 ("run", "Run 20 km in November", "15.1", "20", "km", 76, "2 days left · 4.9 km to go", "risk"),
                 ("any", "Be active 150 minutes a week", "214", "150", "min", 100, "Reached", "done")]
    rows = ""
    for key, name, cur, tgt, unit, pct, chip, st in items:
        c = f'<span class="chip st-{st}">{glyph("cup") if st == "done" else ""}{chip}</span>' if st != "plain" else f'<span class="muted small">{chip}</span>'
        rows += (f'<li><a class="d-goal fx" href="goals.html">{GP.ring(pct, key)}<span class="d-name"><b>{name}</b>'
                 f'<small class="num"><i>{cur}</i> / {tgt} {unit}</small>{c}</span></a></li>')
    return (f'<section class="card" aria-labelledby="gh"><div class="hd"><h2 id="gh">Goals</h2><a href="goals.html">Manage</a></div>'
            f'<ul class="d-list">{rows}</ul></section>')


def minutes(comeback):
    this = [0] * 7 if comeback else THIS
    now = 1 if comeback else 6
    cols = ""
    for i, (c, p) in enumerate(zip(this, LAST)):
        cls = " now" if i == now else ""
        planned = not comeback and i == 6
        v = 30 if planned else c
        bar = ""
        if v:
            bar = (f'<i class="cur{" plan" if planned else ""}" style="--h:{v / 60 * 100:.0f}%"></i>'
                   f'<span class="d-v num" style="--h:{v / 60 * 100:.0f}%">{v}</span>')
        mark = f'<i class="prev" style="--h:{p / 60 * 100:.0f}%"></i>' if p else ""
        cols += f'<div class="d-c{cls}"><div class="d-b">{mark}{bar}</div><span class="d-d">{DAYS[i]}</span></div>'
    total = sum(this)
    if comeback:
        sub, label = "Nothing yet this week. Last week was 168 min.", "Active minutes per day this week: none yet. Last week: 35, 50, 0, 45, 0, 38, 0"
    else:
        sub = f'<b id="mtot">{total}</b> so far, <span id="mdiff">46 more</span> than last week.'
        label = "Active minutes per day this week: 45, 30, 55, 0, 42, 42, and 30 planned for Sunday. Last week: 35, 50, 0, 45, 0, 38, 0"
    return (f'<section class="card" aria-labelledby="mh"><div class="hd"><h2 id="mh">Active minutes</h2><a href="statistics.html">Statistics</a></div>'
            f'<p class="muted small d-sub num" id="msub">{sub}</p>'
            f'<div class="d-chart" role="img" aria-label="{label}">{cols}</div>'
            f'<div class="d-legend small muted" aria-hidden="true"><span><i class="k1"></i>This week</span><span><i class="k2"></i>Last week</span></div></section>')


def recent():
    rows = ""
    for sid, when, time, meta in RECENT:
        s = A.SESS[sid]
        rows += (f'<li><a class="d-rec fx" href="activities.html">{A.stk(s["type"])}<span class="d-name"><b>{s["name"]}</b>'
                 f'<small class="num">{when} · {time}</small></span><span class="d-meta num">{meta}</span></a></li>')
    return (f'<section class="card" aria-labelledby="rh"><div class="hd"><h2 id="rh">Recent</h2><a href="activities.html">See all</a></div>'
            f'<ul class="d-list">{rows}</ul></section>')


CSS = """
.d-head{display:flex;align-items:flex-end;justify-content:space-between;gap:1rem;padding:.3rem 0 .1rem}
.d-head>div{min-width:0}
.d-head h1{overflow-wrap:anywhere}
.d-head p{color:var(--muted-foreground);margin-top:.2rem;text-wrap:balance}
.d-head .btn{flex:none}
.d-grid{display:grid;gap:1rem}
.d-grid>div{display:grid;gap:1rem;align-content:start;min-width:0}
@media (min-width:1024px){.d-grid{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:1.2rem}.d-grid>div{gap:1.2rem}}

/* the week, as hurdles */
.d-lane h2{font-size:1.5rem}
.d-lane.calm h2{margin-right:0}
@media (max-width:400px){.d-lane h2{font-size:1.3125rem}}
.d-lane p{margin-top:.3rem;text-wrap:pretty;max-width:34ch}
.d-track{list-style:none;padding:0;--sk:40px}
.d-h{display:grid;justify-items:center;align-content:center;gap:.4rem;min-width:0;padding:.8rem 0 .65rem}
.d-h b{font:800 .75rem/1 var(--font-ui);color:var(--on-brand-muted);min-height:.75rem}
.d-s{position:relative;width:var(--sk);height:var(--sk);display:grid;place-items:center}
.d-s .stk{width:100%;height:100%}
.d-ok{position:absolute;right:-6px;bottom:-5px;width:20px;height:20px;border-radius:50%;background:var(--volt);color:var(--brand-ink);display:grid;place-items:center;box-shadow:0 2px 0 var(--volt-edge)}
.d-ok .g{width:12px;height:12px;stroke-width:4.5}
.d-h.n .d-ok{display:none}
.d-h.n .d-s{border:3px dashed #5E8D78;border-radius:14px}
.d-h.n .d-s em{font:800 1rem var(--font-display);font-style:normal;color:#8FB5A1}
.d-h.plan .d-s{border-color:var(--volt);background:rgba(216,244,90,.1)}
.d-h.plan .stk{width:72%;height:72%;opacity:.7;filter:grayscale(.5) drop-shadow(0 2px 0 rgba(0,0,0,.3));transition:opacity .4s,filter .4s}
.d-h.plan b{color:var(--volt)}
.d-h.plan{background:linear-gradient(180deg,rgba(216,244,90,.2),rgba(216,244,90,0) 92%)}
.d-h.n.plan.cleared .d-s{border-color:transparent;background:none}
.d-h.plan.cleared .stk{width:100%;height:100%;opacity:1;filter:drop-shadow(0 3px 0 rgba(0,0,0,.45))}
.d-h.plan.cleared .d-ok{display:grid;animation:okpop .45s var(--ease) both}
@keyframes okpop{from{scale:.2;opacity:0}}
.d-quick{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}
.d-quick .btn.line{--fill:rgba(255,255,255,.1);--fg:#fff;--edge:rgba(0,0,0,.28);box-shadow:0 4px 0 var(--edge),0 0 0 2px rgba(255,255,255,.28) inset}
@media (min-width:760px){.d-track{--sk:52px}.d-h b{font-size:.8125rem}}
@media (min-width:1024px){.d-track{--sk:60px}.d-h{padding:1rem 0 .8rem}}

/* lists */
.d-list{list-style:none;padding:0;display:grid}
.d-list>li{border-top:2px solid var(--muted)}
.d-list>li:first-child{border-top:0}
.d-name{min-width:0;display:grid;gap:.15rem;justify-items:start}
.d-name b{font-weight:800;font-size:1.0625rem;line-height:1.25;overflow-wrap:anywhere;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.d-name small{color:var(--muted-foreground);font-weight:600;font-size:.875rem}
.d-row{display:grid;grid-template-columns:auto auto minmax(0,1fr) auto;align-items:center;gap:.75rem;padding:.65rem 0;min-height:68px;border-top:2px solid var(--muted)}
.d-row:first-child{border-top:0}
.d-row .stk{width:36px;height:36px}
.d-row.done .d-name b{color:var(--muted-foreground)}
.d-row .streak{justify-self:end}
.d-bar{height:8px;margin:.2rem 0 .5rem}
.d-bar>i{transition:width .45s var(--ease)}
.d-plan{display:flex;flex-wrap:wrap;align-items:center;gap:.75rem;padding:.65rem .7rem .65rem .6rem;margin:0 -.2rem .35rem;border-radius:var(--r-md);border-top:0!important;
  background:color-mix(in srgb,var(--volt) 24%,var(--card));box-shadow:0 0 0 2px color-mix(in srgb,var(--volt-edge) 60%,transparent) inset;transition:background .3s}
.d-plan .d-name{flex:1 1 7rem}
.d-plan .btn{flex:1 0 100%}
.d-ghost{flex:none;width:52px;height:52px;display:grid;place-items:center;border:2px dashed var(--control-edge);border-radius:16px;transition:border-color .3s}
.d-ghost .stk{width:38px;height:38px;opacity:.62;filter:grayscale(.55) drop-shadow(0 2px 0 rgba(15,61,46,.2));transition:all .35s var(--ease)}
.d-plan.is-done{background:color-mix(in srgb,var(--go) 12%,var(--card));box-shadow:0 0 0 2px color-mix(in srgb,var(--go) 40%,transparent) inset}
.d-plan.is-done .d-ghost{border-color:transparent}
.d-plan.is-done .d-ghost .stk{opacity:1;filter:drop-shadow(0 3px 0 rgba(15,61,46,.26));width:48px;height:48px}
[data-theme=dark] .d-plan{background:color-mix(in srgb,var(--volt) 11%,var(--card));box-shadow:0 0 0 2px color-mix(in srgb,var(--volt) 50%,transparent) inset}
[data-theme=dark] .d-plan.is-done{background:color-mix(in srgb,var(--go) 22%,var(--card));box-shadow:0 0 0 2px color-mix(in srgb,var(--go) 55%,transparent) inset}
.d-done-chip{display:inline-flex;align-items:center;justify-content:center;gap:.4rem;flex:1 0 100%;min-height:44px;font-weight:800;color:var(--go-text)}
.d-done-chip .g{width:20px;height:20px;stroke-width:3.4}
@media (min-width:480px){.d-plan .btn,.d-done-chip{flex:0 0 auto}.d-plan .d-name{flex:1 1 0}}
.d-foot{display:flex;align-items:center;justify-content:center;gap:.2rem;min-height:44px;margin-top:.4rem;border-top:2px solid var(--muted);padding-top:.3rem;font-weight:800;text-decoration:none;color:var(--muted-foreground)}
.d-foot:hover{color:var(--foreground)}
.d-foot .g{width:18px;height:18px}

.d-goal,.d-rec{display:grid;align-items:center;gap:.9rem;padding:.7rem 0;text-decoration:none;color:inherit;border-radius:var(--r-md)}
.d-goal{grid-template-columns:auto minmax(0,1fr)}
.d-goal .rg{--s:64px}
.d-goal .rg[style="--v:0"] .rf{display:none}
.d-goal small i{font:800 1rem var(--font-display);font-style:normal;color:var(--foreground);letter-spacing:-.02em}
.d-goal .chip,.d-goal .muted{margin-top:.15rem}
.st-risk{background:var(--warm-soft);color:var(--warm-soft-text)}
.st-done{background:var(--sun);color:var(--sun-foreground)}
.st-done .g{width:15px;height:15px}
.d-rec{grid-template-columns:auto minmax(0,1fr) auto}
.d-rec .stk{width:40px;height:40px}
.d-meta{font-weight:700;color:var(--muted-foreground);font-size:.9375rem;text-align:right;white-space:nowrap}
.d-goal:hover,.d-rec:hover{background:var(--muted)}

/* active minutes */
.d-sub{margin:-.2rem 0 .9rem}
.d-sub b{color:var(--foreground);font:800 1rem var(--font-display)}
.d-chart{display:grid;grid-template-columns:repeat(7,1fr);gap:.4rem;border-bottom:3px solid var(--foreground);padding-top:1.3rem}
.d-c{display:grid;gap:.4rem;justify-items:center;margin-bottom:-.2rem;padding-bottom:.35rem;border-radius:12px 12px 0 0}
.d-c.now{background:linear-gradient(180deg,color-mix(in srgb,var(--volt) 0%,transparent),color-mix(in srgb,var(--volt) 24%,transparent))}
.d-b{position:relative;width:100%;height:132px;display:flex;align-items:flex-end;justify-content:center}
.d-b .cur{display:block;width:min(100%,34px);height:var(--h);border-radius:9px 9px 0 0;background:var(--go);box-shadow:inset 0 2px 0 rgba(255,255,255,.25);transition:height .5s var(--ease)}
.d-b .cur.plan{background:transparent;border:3px dashed var(--go-text);border-bottom:0;box-shadow:none}
.d-b .prev{position:absolute;left:8%;right:8%;bottom:var(--h);height:0;border-top:3px dashed color-mix(in srgb,var(--muted-foreground) 70%,transparent);z-index:2}
.d-v{position:absolute;bottom:calc(var(--h) + 6px);font:800 .75rem/1 var(--font-display);color:var(--foreground);transition:bottom .5s var(--ease)}
.d-d{font-size:.8125rem;font-weight:700;color:var(--muted-foreground)}
.d-c.now .d-d{color:var(--foreground)}
.d-legend{display:flex;gap:1.1rem;margin-top:.8rem;font-weight:600}
.d-legend span{display:inline-flex;align-items:center;gap:.4rem}
.d-legend i{display:block;width:14px;height:10px;border-radius:3px}
.d-legend .k1{background:var(--go)}
.d-legend .k2{height:0;width:16px;border-top:3px dashed color-mix(in srgb,var(--muted-foreground) 70%,transparent);border-radius:0}
@media (min-width:1024px){.d-b{height:150px}}
@media (prefers-reduced-motion:reduce){.d-bar>i,.d-b .cur,.d-v,.d-ghost .stk,.d-h.plan .stk,.d-h.plan.cleared .d-ok{transition:none;animation:none}}
"""

JS = """<script>
(function(){
var q=function(s,r){return(r||document).querySelector(s)},qa=function(s){return[].slice.call(document.querySelectorAll(s))},
 live=q('#live'),reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
function play(el){if(!el||reduce)return;el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1600)}
function count(){
 var rows=qa('.d-row'),n=rows.length,d=rows.filter(function(r){return q('.tick',r).getAttribute('aria-pressed')==='true'}).length,
  t=d+' of '+n+' habits done';
 q('#dcount').textContent=t;q('#dbar').style.width=Math.round(d/n*100)+'%';
 var s=q('#dsub');if(s)s.textContent=s.dataset.day+' · '+t;
 live.textContent=d===n?'All habits done for today.':t}
document.addEventListener('click',function(e){
 var t=e.target.closest('.d-row .tick');
 if(t){var r=t.closest('.d-row');r.classList.toggle('done',t.getAttribute('aria-pressed')==='true');if(r.classList.contains('done'))play(r);count();return}
 var b=e.target.closest('#ddone');
 if(b){
  var p=q('#dplan'),h=q('#dlast');
  p.classList.add('is-done');play(p);
  b.outerHTML='<span class="d-done-chip">__CHECK__Logged</span>';
  h.classList.add('cleared');play(h);
  q('#lbib').textContent='100%';q('#lbib').setAttribute('aria-label','100 percent of the weekly goal');
  q('#lh').textContent='6 of 6 workouts';q('#lp').textContent='Week cleared. That was a full lap.';
  q('#lmin').textContent='244';
  var bar=q('.d-b .cur.plan');if(bar)bar.classList.remove('plan');
  q('#mtot').textContent='244';q('#mdiff').textContent='76 more';
  live.textContent='Yoga logged. Week cleared, 6 of 6 workouts.'}
});
window.addEventListener('load',function(){play(q('.d-h.c:last-child .d-s'))});
})();
</script>""".replace("__CHECK__", glyph("check"))


def page(h, comeback=False):
    day = "Tuesday 2 December" if comeback else "Sunday 29 November"
    sub = f"{day} · 0 of 3 habits done" if comeback else f"{day} · 3 of 5 habits done"
    hello = "Welcome back, Ana" if comeback else "Good evening, Ana"
    body = (f'{A.GLYPHS}{GLYPHS}{GP.GLYPHS}<main class="page" id="main"><div class="d-head"><div><h1>{hello}</h1>'
            f'<p class="num" id="dsub" data-day="{day}">{sub}</p></div>'
            f'<a class="btn only-desk" href="log.html">{h.ico("plus")}Log activity</a></div>'
            f'{lane(comeback)}'
            f'<div class="d-grid"><div>{today(comeback)}{recent()}</div><div>{goals(comeback)}{minutes(comeback)}</div></div>'
            f'<p class="sr" role="status" aria-live="polite" id="live"></p></main>')
    head = '<link rel="stylesheet" href="activities.css"><style>' + A.FX_CSS + RING_CSS + CSS + "</style>"
    return h.shell("Dashboard", "dashboard", body, head=head, script=JS)


def make_pages(h):
    return {"dashboard": page(h), "dashboard-comeback": page(h, comeback=True)}
