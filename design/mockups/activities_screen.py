"""Activities screen mockups: this week's lane, up next, history table, edit sheet, empty state.
Pages are built by build.py through make_pages(). Art comes from stickers.py, so the mockup and the SVG exports share one source."""
import json

import stickers as S

BY = {t[0]: t for t in S.TYPES}  # key -> (key, name, art, colour, soft, deep, blurb)

# the sticker select effects, re-aimed at the hover and "go" hooks this screen uses
FX_CSS = S.CSS[S.CSS.index("/* ---- select effects"):].replace(
    ":is(.tile:hover,.tile.go,.pk[aria-pressed=true])",
    ":is(.fx:hover,.fx:has(:focus-visible),.fx.go,.pk[aria-pressed=true])")
assert ".fx.go" in FX_CSS

# One story across the app: today is Sunday 29 November, 5 of 6 workouts done (see dashboard and statistics).
# (id, type, iso date, label, time, minutes, km, intensity, notes, planned)
_RAW = [
    ("s1", "run", "2026-11-28", "Sat 28 Nov", "07:15", 42, 6.2, "moderate", "Along the river", False),
    ("s2", "swm", "2026-11-27", "Fri 27 Nov", "18:00", 42, None, "hard", "Intervals", False),
    ("s3", "cyc", "2026-11-25", "Wed 25 Nov", "17:30", 55, 12.2, "moderate", "", False),
    ("s4", "yog", "2026-11-24", "Tue 24 Nov", "08:00", 30, None, "light", "Morning flow", False),
    ("s5", "gym", "2026-11-23", "Mon 23 Nov", "18:45", 45, None, "hard", "Legs", False),
    ("s6", "run", "2026-11-21", "Sat 21 Nov", "08:30", 38, 5.4, "moderate", "", False),
    ("s7", "gym", "2026-11-19", "Thu 19 Nov", "18:30", 45, None, "hard", "Pull day", False),
    ("s8", "wlk", "2026-11-17", "Tue 17 Nov", "16:10", 50, 5.6, "moderate", "Brisk, to campus and back", False),
    ("s9", "yog", "2026-11-16", "Mon 16 Nov", "20:00", 35, None, "light", "", False),
    ("s10", "swm", "2026-11-15", "Sun 15 Nov", "10:00", 40, None, "moderate", "Easy laps", False),
    ("p1", "yog", "2026-11-29", "Sun 29 Nov", "18:30", 30, None, "light", "Evening flow", True),
    ("p2", "run", "2026-12-01", "Tue 1 Dec", "07:00", 40, None, "moderate", "", True),
    ("p3", "swm", "2026-12-03", "Thu 3 Dec", "18:00", 45, None, "moderate", "", True),
]
SESS = {r[0]: dict(type=r[1], name=BY[r[1]][1], date=r[2], label=r[3], time=r[4], dur=r[5], dist=r[6],
                   inten=r[7], notes=r[8], planned=r[9]) for r in _RAW}
INTENSITY = {"light": ("Light", 1), "moderate": ("Moderate", 2), "hard": ("Hard", 3)}
DOW = [("Mon", "M"), ("Tue", "T"), ("Wed", "W"), ("Thu", "T"), ("Fri", "F"), ("Sat", "S"), ("Sun", "S")]
LONG = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
WEEK = ["s5", "s4", "s3", None, "s2", "s1", "p1"]
HISTORY = [("This week", ["s1", "s2", "s3", "s4", "s5"]), ("Last week", ["s6", "s7", "s8", "s9"]), ("9 to 15 Nov", ["s10"])]
UPNEXT = ["p1", "p2", "p3"]

GLYPHS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="a-chev" viewBox="0 0 24 24"><path d="m9.5 6 6 6-6 6"/></symbol>
<symbol id="a-check" viewBox="0 0 24 24"><path d="m5 12.8 4.6 4.6L19 7.4"/></symbol>
<symbol id="a-plus" viewBox="0 0 24 24"><path d="M12 5.5v13M5.5 12h13"/></symbol>
<symbol id="a-x" viewBox="0 0 24 24"><path d="m6.5 6.5 11 11m0-11-11 11"/></symbol>
<symbol id="a-cal" viewBox="0 0 24 24"><path d="M4 9.5V8a3.5 3.5 0 0 1 3.5-3.5h9A3.5 3.5 0 0 1 20 8v1.5z" fill="currentColor" fill-opacity=".3" stroke="none"/><rect x="4" y="4.5" width="16" height="15.5" rx="3.5"/><path d="M4 9.5h16M8.5 2.5v3.5M15.5 2.5v3.5"/></symbol>
</defs></svg>"""


def glyph(name):
    return f'<svg class="g" aria-hidden="true" focusable="false"><use href="#a-{name}"/></svg>'


def stk(key, extra=""):
    t = BY[key]
    svg = S.sticker(t[2](t[3]), key, S.FX[key])
    return svg.replace('class="stk ', f'class="stk {extra} ', 1) if extra else svg


def dist_text(d):
    return f"{d:.1f} km" if d is not None else ""


def dash(what):
    return f'<span aria-hidden="true">–</span><span class="sr">{what}</span>'


# ------------------------------------------------------------------ this week
def day_cell(i, sid, today):
    long_, short = DOW[i]
    if today:
        label = "<b>Today</b>"
    else:
        label = f'<span class="long">{long_}</span><span class="short" aria-hidden="true">{short}</span>'
    plan = False
    if sid is None:
        stack = f'<span class="slot rest" role="img" aria-label="{LONG[i]}, no session"></span>'
        dm = '<span class="dm rest">rest</span>'
        style = ""
    else:
        s = SESS[sid]
        plan = s["planned"]
        what = (f'{s["label"]}, {s["name"]} planned for {s["time"]}, {s["dur"]} min' if plan
                else f'{s["label"]}, {s["name"]}, {s["dur"]} min')
        slot = (f'<button type="button" class="slot fx{" plan" if plan else ""}" data-open="{sid}" '
                f'aria-label="{what}. Edit">{stk(s["type"])}</button>')
        stack = slot + '<span class="pod" aria-hidden="true"></span>'
        dm = f'<span class="dm num">{s["time"]}</span>' if plan else f'<span class="dm num"><b>{s["dur"]}</b><i> min</i></span>'
        style = f' style="--m:{s["dur"]}"'
    cls = "wk-day" + (" today" if today else "") + (" plan" if plan else "")
    return f'<li class="{cls}"{style}><div class="stack">{stack}</div><span class="dl">{label}</span>{dm}</li>'


def lane(slots, bib, sub, tot=None, today=6, quiet=False):
    cells = "".join(day_cell(i, sid, i == today) for i, sid in enumerate(slots))
    foot = ""
    if tot:
        foot = (f'<div class="lane-foot"><span><b class="num" data-tot="sessions">{tot[0]}</b><i class="lbl">sessions</i></span>'
                f'<span><b class="num" data-tot="min">{tot[1]}</b><i class="lbl"><i class="lg-only">active </i>min</i></span><span><b class="num">{tot[2]}</b><i class="lbl">km</i></span></div>')
    return (f'<section class="lane on-ink week{" quiet" if quiet else ""}" aria-labelledby="wk"><div class="wk-head"><div><h2 id="wk">This week</h2><p>{sub}</p></div>'
            f'<div class="bib num" aria-label="{bib[0]} of {bib[1]} sessions this week">{bib[0]}/{bib[1]}</div></div>'
            f'<ol class="track wk-track" style="--n:7" aria-label="Mon 23 to Sun 29 November">{cells}</ol>{foot}</section>')


# ------------------------------------------------------------------ up next
def up_row(sid, today):
    s = SESS[sid]
    d = s["date"].split("-")
    month = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(d[1])]
    top = "Today" if today else s["label"].split()[0]
    stub = f'<span class="stub" aria-hidden="true"><i>{top}</i><b>{int(d[2])}</b><small>{month}</small></span>'
    meta = f'<span class="sr">{s["label"]}, </span>{s["time"]} · {s["dur"]} min'
    if today:
        act = f'<button type="button" class="btn sm go" data-done="{sid}">{glyph("check")}Mark done</button>'
    else:
        act = f'<button type="button" class="ibtn" data-open="{sid}" aria-label="Edit planned {s["name"]}, {s["label"]}">{glyph("chev")}</button>'
    return (f'<li class="up fx{" is-today" if today else ""}" data-id="{sid}">{stub}<span class="ghost">{stk(s["type"])}</span>'
            f'<div class="grow"><div class="t">{s["name"]}</div><div class="muted small num">{meta}</div></div>{act}</li>')


def up_next():
    rows = "".join(up_row(sid, i == 0) for i, sid in enumerate(UPNEXT))
    return (f'<section class="card upnext" aria-labelledby="un"><div class="hd"><h2 id="un">Up next</h2>'
            f'<span class="muted small num" id="upcount">{len(UPNEXT)} planned</span></div>'
            f'<ul class="ups">{rows}<li class="up-add"><a href="log.html?plan">{glyph("plus")}Plan a session</a></li></ul></section>')


# ------------------------------------------------------------------ history
def lvl_bars(inten):
    name, n = INTENSITY[inten]
    return f'<span class="lvl l{n}" role="img" aria-label="{name}"><i></i><i></i><i></i></span><span class="lvl-t">{name}</span>'


def hist_row(sid, k):
    s = SESS[sid]
    notes = s["notes"] or dash("no notes")
    dist = dist_text(s["dist"]) or dash("no distance")
    none_d = "" if s["dist"] is not None else " none"
    none_n = "" if s["notes"] else " none"
    tilt = (-3, 2.5, -2, 3)[k % 4]
    return (f'<tr class="row fx" data-open="{sid}" data-type="{s["type"]}" style="--tilt:{tilt}deg">'
            f'<td class="c-type"><div class="ty"><span class="stkwrap">{stk(s["type"])}</span><b class="tname">{s["name"]}</b></div></td>'
            f'<td class="c-date"><div class="dt"><b>{s["label"]}</b><span class="muted small num">{s["time"]}</span></div></td>'
            f'<td class="c-dur num">{s["dur"]} min</td><td class="c-dist num{none_d}">{dist}</td>'
            f'<td class="c-int">{lvl_bars(s["inten"])}</td><td class="c-notes{none_n}">{notes}</td>'
            f'<td class="c-go"><button type="button" class="ibtn" data-open="{sid}" aria-label="Edit {s["name"]} on {s["label"]}">{glyph("chev")}</button></td></tr>')


def history():
    chips = '<button type="button" class="fchip all" data-type="all" aria-pressed="true">All</button>'
    for key, name, *_ in S.TYPES:
        chips += f'<button type="button" class="fchip fx" data-type="{key}" aria-pressed="false">{stk(key)}{name}</button>'
    body, k = "", 0
    for title, ids in HISTORY:
        rows = ""
        for sid in ids:
            rows += hist_row(sid, k)
            k += 1
        body += f'<tbody><tr class="grp-row"><th class="grp" colspan="7" scope="rowgroup"><div>{title}</div></th></tr>{rows}</tbody>'
    head = ('<thead><tr><th class="c-type">Type</th><th class="c-date">Date</th><th class="c-dur">Duration</th><th class="c-dist">Distance</th>'
            '<th class="c-int">Intensity</th><th class="c-notes">Notes</th><th class="c-go"><span class="sr">Edit</span></th></tr></thead>')
    return (f'<section class="card hist" aria-labelledby="hh"><div class="hist-head"><h2 id="hh">History</h2><span class="muted small num">42 sessions</span></div>'
            f'<div class="hist-tools"><div class="chips" role="group" aria-label="Filter by type">{chips}</div>'
            f'<label class="range">{glyph("cal")}<span class="sr">Date range</span><select class="input" aria-label="Date range">'
            f'<option>All time</option><option>This week</option><option>This month</option><option>Last 30 days</option><option>Custom range</option></select>{glyph("chev")}</label></div>'
            f'<table class="hist-table" role="table">{head}{body}</table>'
            f'<div class="pager"><button type="button" class="btn line sm" disabled>Previous</button><span class="muted small num">Page 1 of 5</span>'
            f'<button type="button" class="btn line sm">Next</button></div></section>')


# ------------------------------------------------------------------ edit sheet
def drawer():
    picks = "".join(
        f'<button type="button" class="pk" data-type="{key}" style="--soft:{soft}" aria-pressed="false">{stk(key)}{name}</button>'
        for key, name, _, _, soft, *_ in S.TYPES)
    seg = "".join(f'<button type="button" data-v="{v}" aria-pressed="false">{n}</button>' for v, (n, _) in INTENSITY.items())
    return f"""<dialog class="drawer" id="drawer" aria-labelledby="dh"><form method="dialog" class="dr" onsubmit="return false">
<div class="dr-head"><div class="grow"><h2 id="dh" tabindex="-1">Edit activity</h2><p class="muted small" id="dsub"></p></div>
<button type="button" class="ibtn" data-close aria-label="Close">{glyph("x")}</button></div>
<div class="field"><label id="tl">Type</label><div class="picker" role="group" aria-labelledby="tl">{picks}</div></div>
<div class="two"><div class="field"><label for="d-date">Date</label><input class="input" id="d-date" type="date"></div>
<div class="field"><label for="d-time">Start time <span class="muted small">optional</span></label><input class="input" id="d-time" type="time"></div></div>
<div class="two"><div class="field"><label for="d-dur">Duration (min)</label><input class="input num" id="d-dur" inputmode="numeric"></div>
<div class="field"><label for="d-dist">Distance (km) <span class="muted small">optional</span></label><input class="input num" id="d-dist" inputmode="decimal"></div></div>
<div class="field"><label id="il">Intensity</label><div class="seg" role="group" aria-labelledby="il">{seg}</div></div>
<div class="field"><label for="d-notes">Notes</label><textarea class="input" id="d-notes" rows="2" placeholder="How did it feel?"></textarea></div>
<div class="dr-actions"><button type="submit" class="btn go block" data-close>Save activity</button><button type="button" class="btn danger block">Delete activity</button></div>
</form></dialog>"""


JS = """<script>
(function(){
var data=JSON.parse(document.getElementById('sessions').textContent),dr=document.getElementById('drawer'),
 live=document.getElementById('live'),reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
function q(s,r){return(r||document).querySelector(s)}function qa(s,r){return[].slice.call((r||document).querySelectorAll(s))}
function play(el){if(reduce)return;el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1600)}
function openSheet(id){var s=data[id];if(!s)return;
 q('#dh').textContent=s.planned?'Planned session':'Edit activity';q('#dsub').textContent=s.label+' · '+s.name;
 qa('.pk',dr).forEach(function(b){b.setAttribute('aria-pressed',b.dataset.type===s.type?'true':'false')});
 q('#d-date').value=s.date;q('#d-time').value=s.time;q('#d-dur').value=s.dur;q('#d-dist').value=s.dist==null?'':s.dist;q('#d-notes').value=s.notes||'';
 qa('.seg button',dr).forEach(function(b){b.setAttribute('aria-pressed',b.dataset.v===s.inten?'true':'false')});
 dr.showModal();q('#dh').focus()}
window.__wtOpen=openSheet;
function bump(k,n){var e=q('[data-tot='+k+']');if(e)e.textContent=+e.textContent+n}
function markDone(b){var li=b.closest('.up'),s=data[b.dataset.done],day=q('.wk-day.today'),slot=q('.slot',day);
 s.planned=false;day.classList.remove('plan');slot.classList.remove('plan');play(slot);play(li);
 q('.dm',day).innerHTML='<b>'+s.dur+'</b><i> min</i>';
 var bib=q('.week .bib');bib.textContent='6/6';bib.setAttribute('aria-label','6 of 6 sessions this week');
 q('.wk-head p').textContent='Week cleared. That was a full lap.';bump('sessions',1);bump('min',s.dur);
 li.classList.add('is-done');b.outerHTML='<span class="done-chip">__CHECK__Logged</span>';
 live.textContent=s.name+' logged. Week cleared, 6 of 6 sessions.';
 setTimeout(function(){li.classList.add('leaving')},1700);
 setTimeout(function(){li.remove();var n=qa('.up[data-id]').length;q('#upcount').textContent=n+' planned'},2150)}
function filter(c){qa('.fchip').forEach(function(x){x.setAttribute('aria-pressed',x===c?'true':'false')});var t=c.dataset.type,n=0;
 qa('.row').forEach(function(r){var off=t!=='all'&&r.dataset.type!==t;r.hidden=off;if(!off)n++});
 qa('.hist-table tbody').forEach(function(b){b.hidden=!q('.row:not([hidden])',b)});
 live.textContent=n+' sessions shown'}
document.addEventListener('click',function(e){
 var d=e.target.closest('[data-done]');if(d){markDone(d);return}
 if(e.target.closest('[data-close]')){dr.close();return}
 var o=e.target.closest('[data-open]');if(o){openSheet(o.dataset.open);return}
 var c=e.target.closest('.fchip');if(c){filter(c);return}
 var p=e.target.closest('.pk');if(p&&dr&&dr.contains(p)){qa('.pk',dr).forEach(function(x){x.setAttribute('aria-pressed','false')});void p.offsetWidth;p.setAttribute('aria-pressed','true');return}
 if(dr&&e.target===dr)dr.close()});
qa('.sx').forEach(function(el){el.addEventListener('click',function(){play(el)})});
})();
</script>""".replace("__CHECK__", glyph("check"))


# ------------------------------------------------------------------ pages
def head_block(sub):
    return (f'<div class="pagehead"><div><h1>Activities</h1><p class="num">{sub}</p></div>'
            f'<div class="head-actions"><a class="btn line sm" href="import.html">Import / Export</a>'
            f'<a class="btn sm" href="log.html">{glyph("plus")}Log activity</a></div></div>')


def page_head():
    return '<link rel="stylesheet" href="activities.css"><style>' + FX_CSS + "</style>"


def activities_page(h, auto_open=False):
    sessions = f'<script type="application/json" id="sessions">{json.dumps(SESS)}</script>'
    body = (f'{GLYPHS}<main class="page" id="main">{head_block("42 sessions logged · 5 this week")}'
            f'<div class="a-top">{lane(WEEK, (5, 6), "Yoga tonight closes your week.", (5, 214, "18.4"))}{up_next()}</div>'
            f'{history()}<p class="sr" role="status" aria-live="polite" id="live"></p></main>{drawer()}{sessions}')
    script = JS + ('<script>window.addEventListener("load",function(){window.__wtOpen("s1")})</script>' if auto_open else "")
    return h.shell("Activities", "activities", body, head=page_head(), script=script)


def empty_page(h):
    line = "".join(f'<span class="fx sx" style="--tilt:{(-4, 3, -2, 4, -3, 2)[i]}deg">{stk(t[0])}</span>' for i, t in enumerate(S.TYPES))
    quiet = lane([None] * 7, (0, 3), "Your week is open. The first session clears the first hurdle.", quiet=True)
    body = (f'{GLYPHS}<main class="page" id="main">{head_block("Everything you log shows up here.")}{quiet}'
            f'<section class="card empty" aria-labelledby="eh"><div class="startline" aria-hidden="true">{line}</div>'
            f'<h2 id="eh">Your first one is waiting</h2><p class="muted">Pick what you did, add the minutes, done. Or bring your history in from a CSV file.</p>'
            f'<div class="empty-cta"><a class="btn" href="log.html">{glyph("plus")}Log activity</a><a class="btn line" href="import.html">Import from CSV</a></div></section></main>'
            f'<script type="application/json" id="sessions">{{}}</script>{JS}')
    return h.shell("Activities", "activities", body, head=page_head())


def make_pages(h):
    return {"activities": activities_page(h), "activities-edit": activities_page(h, auto_open=True), "activities-empty": empty_page(h)}
