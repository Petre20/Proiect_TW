"""Habits screen mockups: week grid with stickers, history, new and edit habit, empty state.
Pages are built by build.py through make_pages(). Art comes from stickers.py, so the screens share one sticker set with Activities and Log."""
import json
import random
from datetime import date, timedelta

import log_screen as L
import stickers as S

ALL = S.TYPES + S.HABITS
BY = {t[0]: t for t in ALL}
TODAY = date(2026, 11, 29)
EVERY = tuple(range(7))
WEEKDAYS = tuple(range(5))

# id, name, sticker, scheduled weekdays (Mon = 0), start, chance of a tick, this week Mon..Sun (x done, o pending, . missed, - off), streak, active
_RAW = [
    ("h1", "Drink 8 glasses", "water", EVERY, "2026-06-01", .88, "xxxxxxx", 12, True),
    ("h2", "10-minute stretch", "yog", EVERY, "2026-07-13", .8, "xxxxxxx", 9, True),
    ("h3", "Read 20 pages", "read", EVERY, "2026-08-03", .7, "x.xxxxx", 5, True),
    ("h4", "Walk to campus", "wlk", WEEKDAYS, "2026-06-15", .85, "xxxxx--", 21, True),
    ("h5", "Meal prep", "meal", (6,), "2026-09-06", .75, "------o", 4, True),
    ("h6", "Sleep by 23:30", "sleep", EVERY, "2026-10-05", .62, "xx.xxxo", 3, True),
    ("h7", "No sugar", "sugar", EVERY, "2026-09-14", .55, None, 0, False),
]
ARCHIVED_ON = date(2026, 11, 8)
SUGGEST = {
    "read": "Read 20 pages", "water": "Drink 8 glasses", "sleep": "Sleep by 23:30", "med": "Meditate for 5 minutes", "apple": "Eat a piece of fruit",
    "meal": "Meal prep", "jrnl": "Write in my journal", "vit": "Take my vitamins", "tidy": "Tidy up for 10 minutes", "study": "Study session",
    "sugar": "No sugar", "outdoors": "Go outside", "screen": "Screen-free evening", "run": "Go for a run", "cyc": "Ride my bike",
    "swm": "Swim some laps", "yog": "10-minute stretch", "gym": "Gym session", "wlk": "Walk to campus",
}


def build_habit(raw):
    hid, name, key, wd, start, chance, states, streak, active = raw
    rng = random.Random(hid)
    first = date.fromisoformat(start)
    last = TODAY if active else ARCHIVED_ON
    done, d = set(), first
    while d <= last:
        if d.weekday() in wd and rng.random() < chance:
            done.add(d)
        d += timedelta(days=1)
    if states:
        monday = TODAY - timedelta(days=TODAY.weekday())
        for i, ch in enumerate(states):
            (done.add if ch == "x" else done.discard)(monday + timedelta(days=i))
        back = [TODAY - timedelta(days=n) for n in range(400) if TODAY - timedelta(days=n) >= first and (TODAY - timedelta(days=n)).weekday() in wd]
        if "o" in states and back and back[0] == TODAY and TODAY not in done:
            back = back[1:]
        for day in back[:streak]:
            done.add(day)
        if len(back) > streak:
            done.discard(back[streak])
    return {"id": hid, "name": name, "key": key, "wd": list(wd), "start": start, "active": active, "end": None if active else last.isoformat(),
            "done": sorted(d.isoformat() for d in done)}


HABITS = [build_habit(r) for r in _RAW]


def art(key, fx=False):
    t = BY[key]
    return S.sticker(t[2](t[3]), key, S.FX[key] if fx else ("", ""))


def look(key):
    t = BY[key]
    return {"name": t[1], "c": t[3], "soft": t[4], "deep": t[5]}


FX_ROW = S.CSS[S.CSS.index("/* ---- select effects"):].replace(
    ":is(.tile:hover,.tile.go,.pk[aria-pressed=true])", ":is(.fx:hover,.fx.go)")
assert ".fx.go" in FX_ROW

COMMON = """
var TODAY=new Date(2026,10,29),H=__HABITS__,STK=__STK__,LOOK=__LOOK__;
var MS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],D3=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],D1=['M','T','W','T','F','S','S'],
 LONG=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
function q(s,r){return(r||document).querySelector(s)}
function qa(s,r){return[].slice.call((r||document).querySelectorAll(s))}
function p2(n){return(n<10?'0':'')+n}
function iso(d){return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())}
function fromIso(s){var a=s.split('-');return new Date(+a[0],a[1]-1,+a[2])}
function addDays(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
function wdi(d){return(d.getDay()+6)%7}
function mon(d){return addDays(d,-wdi(d))}
function dm(d){return d.getDate()+' '+MS[d.getMonth()]}
var TODAY_ISO=iso(TODAY),reduce=matchMedia('(prefers-reduced-motion:reduce)').matches,FLAME='<svg class="i" aria-hidden="true"><use href="#flame"/></svg>',CHECK='<svg class="i" aria-hidden="true"><use href="#check"/></svg>';
H.forEach(function(h){h.set={};h.done.forEach(function(s){h.set[s]=1})});
function sched(h,d){return h.wd.indexOf(wdi(d))>-1&&iso(d)>=h.start&&(!h.end||iso(d)<=h.end)}
function state(h,d){var k=iso(d);if(k>TODAY_ISO)return'future';if(!sched(h,d))return'off';if(h.set[k])return'done';return k===TODAY_ISO?'today':'missed'}
function streakOf(h){
 var d=TODAY;if(sched(h,d)&&!h.set[iso(d)])d=addDays(d,-1);var n=0;
 for(var g=0;g<500&&iso(d)>=h.start;g++){if(sched(h,d)){if(h.set[iso(d)])n++;else break}d=addDays(d,-1)}return n}
function bestStreak(h){
 var d=fromIso(h.start),best=0,run=0;
 for(;iso(d)<=TODAY_ISO;d=addDays(d,1)){if(!sched(h,d))continue;if(h.set[iso(d)]){run++;if(run>best)best=run}else if(iso(d)!==TODAY_ISO)run=0}return best}
function freqText(h){
 var w=h.wd;if(w.length===7)return'Every day';
 if(w.length===5&&w[4]===4)return'Mon to Fri';if(w.length===2&&w[0]===5)return'Weekends';
 if(w.length===1)return LONG[w[0]]+'s';return w.map(function(i){return D3[i]}).join(', ')}
function streakChip(n){return n>0?'<span class="streak">'+FLAME+n+'<span class="sr"> day streak</span></span>':''}
function play(el){if(!el||reduce)return;el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1600)}
"""

HABITS_JS = """<script>
(function(){
__COMMON__
var wk=0,showArch=false,prm=new URLSearchParams(location.search),listEl=q('#hb-list'),archEl=q('#hb-arch'),live=q('#live'),pend=null,openMenu=null;
var earliest=H.reduce(function(a,h){return h.start<a?h.start:a},'9999');
function weekStart(){return addDays(mon(TODAY),wk*7)}
function active(){return H.filter(function(h){return h.active})}
function lookup(h){return LOOK[h.key]}
function cell(h,d){
 var k=iso(d),st=state(h,d),now=k===TODAY_ISO,lab=D3[wdi(d)]+' '+dm(d),nm=h.name+', '+lab,b;
 if(st==='off'||st==='future')b='<button type="button" class="tick off" disabled aria-label="'+nm+(st==='future'?', not yet':', not scheduled')+'"></button>';
 else b='<button type="button" class="tick'+(now?' today-pop':'')+'" data-h="'+h.id+'" data-d="'+k+'" aria-pressed="'+(st==='done')+'" aria-label="'+nm+'">'+CHECK+'</button>';
 return'<div class="hb-d'+(now?' today':'')+'"><span class="dlab'+(now?' today':'')+'">'+D1[wdi(d)]+'</span>'+b+'</div>'}
function trail(h){
 var out='',d=addDays(TODAY,-27);
 for(var i=0;i<28;i++,d=addDays(d,1)){var s=state(h,d);out+='<i class="'+(s==='done'?'d':s==='off'?'o':'m')+'" title="'+D3[wdi(d)]+' '+dm(d)+'"></i>'}
 return out}
function rate28(h){
 var s=0,n=0,d=addDays(TODAY,-27);
 for(var i=0;i<28;i++,d=addDays(d,1)){if(sched(h,d)){s++;if(h.set[iso(d)])n++}}
 return s?Math.round(n/s*100):0}
function lastDone(h){
 var ks=Object.keys(h.set).sort(),k=ks[ks.length-1];if(!k)return'Not yet';
 if(k===TODAY_ISO)return'Today';if(k===iso(addDays(TODAY,-1)))return'Yesterday';
 var d=fromIso(k);return D3[wdi(d)]+' '+dm(d)}
function nextDay(h){
 for(var i=1;i<8;i++){var d=addDays(TODAY,i);if(sched(h,d))return i===1?'tomorrow':LONG[wdi(d)]}return''}
function action(h){
 if(wk!==0)return'';
 if(!sched(h,TODAY))return'<p class="hb-rest">Not planned today.'+(nextDay(h)?' Next up: '+nextDay(h)+'.':'')+'</p>';
 var on=!!h.set[TODAY_ISO];
 return'<button type="button" class="hb-do" data-h="'+h.id+'" data-d="'+TODAY_ISO+'" aria-pressed="'+on+'">'+CHECK+'<span>'+(on?'Done today':'Mark done today')+'</span></button>'}
function row(h){
 var ws=weekStart(),cells='',done=0,tot=0,lk=lookup(h),sk=streakOf(h);
 for(var i=0;i<7;i++){var d=addDays(ws,i);cells+=cell(h,d);if(sched(h,d)){tot++;if(h.set[iso(d)])done++}}
 return'<article class="hb" data-id="'+h.id+'" style="--c:'+lk.c+';--soft:'+lk.soft+';--deep:'+lk.deep+'">'
  +'<header class="hb-top"><div class="hb-art fx" aria-hidden="true">'+STK[h.key]+'</div>'
  +'<div class="hb-id"><a class="hb-name" href="habit-edit.html">'+h.name+'</a><div class="hb-meta"><span>'+freqText(h)+'</span>'+streakChip(sk)+'</div></div>'
  +'<div class="hb-mw"><button type="button" class="hb-more" aria-haspopup="menu" aria-expanded="false" aria-label="More for '+h.name+'" data-menu="'+h.id+'"><svg class="i" aria-hidden="true"><use href="#more"/></svg></button>'
  +'<div class="hb-menu" role="menu" hidden><a role="menuitem" href="habit-edit.html">Edit habit</a><a role="menuitem" href="habit-history.html?habit='+h.id+'">See history</a><button type="button" role="menuitem" data-archive="'+h.id+'">Archive</button></div></div></header>'
  +'<div class="hb-days">'+cells+'</div>'
  +'<div class="hb-prog"><span class="hb-bar" role="img" aria-label="'+done+' of '+tot+' done"><i style="width:'+(tot?Math.round(done/tot*100):0)+'%"></i></span><span class="num"><b>'+done+'</b> of '+tot+' this week</span></div>'
  +'<dl class="hb-facts"><div><dt>Last 4 weeks</dt><dd class="num">'+rate28(h)+'%</dd></div><div><dt>Best streak</dt><dd class="num">'+bestStreak(h)+' days</dd></div><div><dt>Last done</dt><dd>'+lastDone(h)+'</dd></div></dl>'
  +'<div class="hb-trail" aria-hidden="true">'+trail(h)+'</div>'+action(h)+'</article>'}
function stats(){
 var act=active(),todayN=0,todayDone=0,best=null,bn=0,sd=0,st=0;
 if(!act.length){q('#hb-sub').textContent='Nothing here yet.';q('#hb-stats').innerHTML='';return}
 act.forEach(function(h){
  if(sched(h,TODAY)){todayN++;if(h.set[TODAY_ISO])todayDone++}
  var s=streakOf(h);if(s>bn){bn=s;best=h}
  for(var i=0;i<7;i++){var d=addDays(mon(TODAY),i);if(iso(d)<=TODAY_ISO&&sched(h,d)){st++;if(h.set[iso(d)])sd++}}});
 q('#hb-sub').textContent=todayN?todayDone+' of '+todayN+' done today. Tap a day to tick it off.':'Nothing scheduled today. Tap a day to tick it off.';
 q('#hb-stats').innerHTML='<span class="hb-stat">'+CHECK+'<b class="num">'+todayDone+' of '+todayN+'</b> done today</span>'
  +(best?'<span class="hb-stat">'+FLAME+'<b class="num">'+bn+' days</b> '+best.name+'</span>':'')
  +'<span class="hb-stat"><b class="num">'+(st?Math.round(sd/st*100):0)+'%</b> of this week so far</span>'}
function nav(){
 var ws=weekStart(),we=addDays(ws,6),lab=ws.getMonth()===we.getMonth()?ws.getDate()+' to '+dm(we):dm(ws)+' to '+dm(we);
 q('#wk-label').textContent=wk===0?'This week':lab;q('#wk-sub').textContent=wk===0?lab:'';q('#this-week').hidden=wk===0;
 q('[data-wk="1"]').disabled=wk>=0;q('[data-wk="-1"]').disabled=iso(addDays(ws,-7))<iso(mon(fromIso(earliest)))}
function archived(){
 var a=H.filter(function(h){return!h.active});q('#arch-toggle').textContent=(showArch?'Hide archived':'Show archived')+(a.length?' ('+a.length+')':'');
 q('#arch-toggle').setAttribute('aria-pressed',showArch);archEl.hidden=!showArch;
 archEl.innerHTML=a.length?'<h2>Archived</h2><p class="muted">Archived habits keep their history. Bring one back whenever you like.</p>'+a.map(function(h){
  var last=h.done.length?fromIso(h.done[h.done.length-1]):null,lk=lookup(h);
  return'<article class="hb-arc" style="--c:'+lk.c+'"><div class="hb-art">'+STK[h.key]+'</div><div class="hb-id"><div class="hb-name">'+h.name+'</div><div class="hb-meta"><span>'+freqText(h)+'</span><span>'+(last?'Last done '+D3[wdi(last)]+' '+dm(last):'Never done')+'</span></div></div>'
   +'<div class="hb-arc-act"><a class="btn line sm" href="habit-history.html?habit='+h.id+'">History</a><button type="button" class="btn sm" data-reactivate="'+h.id+'">Reactivate</button></div></article>'}).join(''):'<h2>Archived</h2><p class="muted">Nothing archived.</p>'}
function render(focus){
 var act=active();stats();nav();archived();
 listEl.innerHTML=act.map(row).join('');
 if(pend){play(q('.hb[data-id="'+pend+'"] .hb-art'));pend=null}
 if(focus){var el=q(focus);if(el)el.focus()}}
function closeMenu(){if(!openMenu)return;openMenu.btn.setAttribute('aria-expanded','false');openMenu.menu.hidden=true;openMenu=null}
document.addEventListener('click',function(e){
 var m=e.target.closest('[data-menu]');
 if(m){var menu=m.nextElementSibling,was=openMenu&&openMenu.btn===m;closeMenu();if(!was){menu.hidden=false;m.setAttribute('aria-expanded','true');openMenu={btn:m,menu:menu}}return}
 if(!e.target.closest('.hb-menu'))closeMenu();
 var t=e.target.closest('[data-h][data-d]'),w=e.target.closest('[data-wk]'),a=e.target.closest('[data-archive]'),r=e.target.closest('[data-reactivate]');
 if(t){var h=H.filter(function(x){return x.id===t.dataset.h})[0],k=t.dataset.d,sel=(t.classList.contains('hb-do')?'.hb-do':'.tick');
  if(h.set[k]){delete h.set[k];live.textContent=h.name+', '+k+', unticked.'}else{h.set[k]=1;pend=h.id;live.textContent=h.name+' ticked off.'}
  render(sel+'[data-h="'+h.id+'"][data-d="'+k+'"]')}
 else if(w){wk=Math.min(0,wk+ +w.dataset.wk);render('[data-wk="'+w.dataset.wk+'"]')}
 else if(a){var x=H.filter(function(z){return z.id===a.dataset.archive})[0];x.active=false;closeMenu();live.textContent=x.name+' archived.';render()}
 else if(r){var y=H.filter(function(z){return z.id===r.dataset.reactivate})[0];y.active=true;y.end=null;live.textContent=y.name+' is active again.';render()}
 else if(e.target.closest('#this-week')){wk=0;render('#this-week')}
 else if(e.target.closest('#arch-toggle')){showArch=!showArch;archived()}});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&openMenu){var b=openMenu.btn;closeMenu();b.focus()}});
if(prm.has('archived'))showArch=true;
render();
})();
</script>"""

HISTORY_JS = """<script>
(function(){
__COMMON__
var RANGES={'4w':4,'12w':12,'26w':26},range='12w',sel=null,prm=new URLSearchParams(location.search);
if(RANGES[prm.get('range')])range=prm.get('range');
function lookup(h){return LOOK[h.key]}
function start(){return addDays(mon(TODAY),-(RANGES[range]-1)*7)}
function days(){var out=[],d=start();for(;iso(d)<=TODAY_ISO;d=addDays(d,1))out.push(d);return out}
function tally(h){var s=0,n=0,wd=[0,0,0,0,0,0,0],wn=[0,0,0,0,0,0,0];
 days().forEach(function(d){if(!sched(h,d))return;s++;wn[wdi(d)]++;if(h.set[iso(d)]){n++;wd[wdi(d)]++}});
 return{sched:s,done:n,rate:s?Math.round(n/s*100):0,wd:wd,wn:wn}}
function activeH(){return H.filter(function(h){return h.active})}
function summary(){
 var act=activeH(),s=0,n=0,wd=[0,0,0,0,0,0,0],wn=[0,0,0,0,0,0,0],best=null,bn=0;
 act.forEach(function(h){var t=tally(h);s+=t.sched;n+=t.done;for(var i=0;i<7;i++){wd[i]+=t.wd[i];wn[i]+=t.wn[i]}var k=streakOf(h);if(k>bn){bn=k;best=h}});
 var bi=-1,br=-1;for(var i=0;i<7;i++){if(wn[i]<3)continue;var r=wd[i]/wn[i];if(r>br){br=r;bi=i}}
 var weeks=RANGES[range];
 q('#hh-sum').innerHTML='<div class="hh-tile lead on-ink"><span class="l">Done, of what you planned</span><span class="v num">'+(s?Math.round(n/s*100):0)+'%</span><span class="s">'+n+' of '+s+' ticks in the last '+(weeks===26?'6 months':weeks+' weeks')+'</span></div>'
  +'<div class="hh-tile"><span class="l">Best current streak</span><span class="v num">'+bn+' <small>days</small></span><span class="s">'+(best?best.name:'')+'</span></div>'
  +'<div class="hh-tile"><span class="l">Ticks</span><span class="v num">'+n+'</span><span class="s">across '+act.length+' habits</span></div>'
  +'<div class="hh-tile"><span class="l">Strongest day</span><span class="v">'+(bi>-1?LONG[bi]+'s':'\\u2013')+'</span><span class="s">'+(bi>-1?Math.round(br*100)+'% done':'')+'</span></div>'}
function strip(h){
 var gap=range==='4w'?4:range==='12w'?2:1;
 return'<span class="hh-strip" style="--g:'+gap+'px" aria-hidden="true">'+days().map(function(d){var st=state(h,d);return'<i class="'+(st==='done'?'d':st==='off'?'o':st==='today'?'t':'m')+'"></i>'}).join('')+'</span>'}
function axis(){
 var ds=days(),out=[],last=-1;
 ds.forEach(function(d,i){if(d.getMonth()!==last&&(i===0||d.getDate()<=7)){out.push({i:i,m:MS[d.getMonth()]});last=d.getMonth()}});
 return out.map(function(o,j){var end=j+1<out.length?out[j+1].i:ds.length;return'<span style="grid-column:'+(o.i+1)+' / '+(end+1)+'">'+o.m+'</span>'}).join('')}
function rows(){
 var ds=days(),gap=range==='4w'?4:range==='12w'?2:1,html='<div class="hh-axis" aria-hidden="true"><span class="hh-ax" style="--g:'+gap+'px;grid-template-columns:repeat('+ds.length+',1fr)">'+axis()+'</span></div>';
 H.forEach(function(h){
  var t=tally(h),lk=lookup(h);
  html+='<button type="button" class="hh-row'+(h.active?'':' off')+'" data-id="'+h.id+'" aria-pressed="'+(sel===h.id)+'" style="--c:'+lk.c+';--soft:'+lk.soft+'">'
   +'<span class="hh-art">'+STK[h.key]+'</span><span class="hh-nm"><b>'+h.name+'</b><small>'+(h.active?freqText(h):'Archived')+'</small></span>'+strip(h)
   +'<span class="hh-rate num"><b>'+t.rate+'%</b></span></button>'});
 q('#hh-rows').innerHTML=html}
function detail(){
 var h=H.filter(function(x){return x.id===sel})[0],t=tally(h),lk=lookup(h),W=RANGES[range],ws=start(),ds=days();
 var months='';
 for(var w=0;w<W;w++){var d0=addDays(ws,w*7),first=null;
  for(var i=0;i<7;i++){if(addDays(d0,i).getDate()===1)first=addDays(d0,i)}
  var lm=first||(w===0?d0:null);
  if(lm)months+='<span style="grid-column:'+(w+2)+' / span '+Math.min(3,W-w)+'">'+MS[lm.getMonth()]+'</span>'}
 var cells='';
 for(var r=0;r<7;r++){cells+='<span class="hd-wl">'+D1[r]+'</span>';
  for(var c=0;c<W;c++){var d=addDays(ws,c*7+r),st=state(h,d),lab=D3[r]+' '+dm(d)+(st==='done'?': done':st==='missed'||st==='today'?': not done':'');
   cells+='<i class="hd-c '+(st==='done'?'d':st==='off'?'o':st==='future'?'f':st==='today'?'t':'m')+(iso(d)===TODAY_ISO?' now':'')+'" title="'+lab+'"></i>'}}
 var max=0,bi=-1;for(var i=0;i<7;i++){if(t.wn[i]){var rr=t.wd[i]/t.wn[i];if(rr>max){max=rr;bi=i}}}
 var bars='';
 for(var i=0;i<7;i++){var on=t.wn[i]>0,p=on?Math.round(t.wd[i]/t.wn[i]*100):0;
  bars+='<div class="hd-bar'+(on?'':' off')+(i===bi?' best':'')+'"><span class="p num">'+(on?p+'%':'')+'</span><span class="b"><i style="height:'+(on?Math.max(p,4):0)+'%"></i></span><span class="l">'+D1[i]+'</span></div>'}
 var cap=h.wd.length===1?h.name+' happens on '+LONG[h.wd[0]]+'s.':bi>-1?LONG[bi]+'s are your strongest day for this habit.':'';
 var since=fromIso(h.start);
 q('#hh-detail').style.cssText='--c:'+lk.c+';--soft:'+lk.soft;
 q('#hh-detail').innerHTML='<div class="hd-head"><span class="hd-art">'+STK[h.key]+'</span><div><h2>'+h.name+'</h2><p class="muted">'+freqText(h)+' \\u00b7 since '+dm(since)+(h.active?'':' \\u00b7 archived')+'</p></div>'
  +(h.active?'<a class="btn line sm" href="habit-edit.html">Edit</a>':'')+'</div>'
  +'<div class="hd-stats"><div><span class="v num">'+t.rate+'%</span><span class="l">done</span></div><div><span class="v num">'+(h.active?streakOf(h):0)+'</span><span class="l">day streak</span></div><div><span class="v num">'+bestStreak(h)+'</span><span class="l">best streak</span></div></div>'
  +'<div class="hd-body"><section aria-label="Day by day"><h3>Day by day</h3><div class="hd-gridwrap" style="--w:'+W+'"><div class="hd-grid" style="--w:'+W+'"><div class="hd-months">'+months+'</div>'+cells+'</div></div>'
  +'<p class="hd-key"><i class="hd-c d"></i>Done <i class="hd-c m"></i>Not done <i class="hd-c o"></i>Not planned</p></section>'
  +'<section aria-label="Which days"><h3>Which days</h3><div class="hd-bars">'+bars+'</div><p class="hd-cap">'+cap+'</p></section></div>'}
function render(){if(!sel)sel=prm.get('habit')||H[0].id;summary();rows();detail();
 qa('[data-range]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.range===range)})}
document.addEventListener('click',function(e){
 var r=e.target.closest('[data-range]'),h=e.target.closest('.hh-row');
 if(r){range=r.dataset.range;render();q('[data-range="'+range+'"]').focus()}
 else if(h){sel=h.dataset.id;rows();detail();q('.hh-row[data-id="'+sel+'"]').focus()}});
render();
})();
</script>"""

NEW_JS = """<script>
(function(){
var SUG=__SUG__,NAMES=__NAMES__,EDIT=__EDIT__,
 q=function(s,r){return(r||document).querySelector(s)},qa=function(s,r){return[].slice.call((r||document).querySelectorAll(s))},
 root=q('.lg'),form=q('#hform'),name=q('#hname'),err=q('#name-err'),derr=q('#days-err'),banner=q('#banner'),live=q('#live'),save=q('#save'),
 reduce=matchMedia('(prefers-reduced-motion:reduce)').matches,prm=new URLSearchParams(location.search),
 D3=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],LONG=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],
 st={freq:EDIT?'days':'daily',days:EDIT?[0,1,2,3,4]:[0,1,2,3,4],touched:!!EDIT,start:EDIT?-1:0};
function play(el){if(reduce)return;el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1600)}
function key(){return q('input[name=stk]:checked').value}
function picked(){return st.freq==='daily'?[0,1,2,3,4,5,6]:st.days.slice().sort()}
function freqText(){
 var d=picked();if(d.length===7)return'Every day';if(!d.length)return'No days yet';
 if(d.join()==='0,1,2,3,4')return'Mon to Fri';if(d.join()==='5,6')return'Weekends';
 if(d.length===1)return LONG[d[0]]+'s';return d.map(function(i){return D3[i]}).join(', ')}
function startText(){
 if(EDIT)return'Started Mon 15 Jun';
 return st.start===0?'Starts today':st.start===1?'Starts tomorrow':'Starts Sun 6 Dec'}
function sync(){
 var k=key(),d=picked();
 qa('.hs').forEach(function(h){h.classList.toggle('on',h.dataset.type===k)});
 q('#hn-name').textContent=name.value.trim()||NAMES[k];
 q('#s-freq').textContent=freqText();q('#s-start').textContent=startText();
 root.style.setProperty('--arc',Math.round(d.length/7*100));
 qa('.wkl li').forEach(function(li,i){var on=d.indexOf(i)>-1;li.className=on?'done':'rest'});
 q('#wkcap').innerHTML=!d.length?'Pick at least one day.':d.length===7?'Shows up <b>every day</b>.':'Shows up <b>'+d.length+(d.length===1?' day':' days')+' a week</b>. '+freqText()+'.';
 qa('[data-freq]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.freq===st.freq)});
 qa('[data-wd]').forEach(function(b){b.setAttribute('aria-pressed',st.days.indexOf(+b.dataset.wd)>-1)});
 q('#dayswrap').classList.toggle('off',st.freq==='daily');q('#dayswrap').firstElementChild.inert=st.freq==='daily';
 qa('[data-start]').forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.start===st.start)});
 qa('[data-quick]').forEach(function(b){var m=b.dataset.quick==='weekdays'?'0,1,2,3,4':'5,6';b.setAttribute('aria-pressed',st.freq==='days'&&picked().join()===m)})}
function check(){var ok=name.value.trim().length>0,days=st.freq==='daily'||st.days.length>0;
 name.setAttribute('aria-invalid',ok?'false':'true');err.hidden=ok;derr.hidden=days;banner.hidden=ok&&days;return ok&&days}
form.addEventListener('change',function(e){
 if(e.target.name==='stk'){var k=key();if(!st.touched){name.value=SUG[k];}sync();play(q('.hs.on'));check()}});
name.addEventListener('input',function(){st.touched=true;check();sync()});
form.addEventListener('click',function(e){
 var f=e.target.closest('[data-freq]'),w=e.target.closest('[data-wd]'),s=e.target.closest('[data-start]'),qk=e.target.closest('[data-quick]');
 if(f){st.freq=f.dataset.freq;if(st.freq==='days'&&!st.days.length)st.days=[0,1,2,3,4]}
 else if(w){var i=+w.dataset.wd,at=st.days.indexOf(i);if(at>-1)st.days.splice(at,1);else st.days.push(i);st.freq='days'}
 else if(qk){st.freq='days';st.days=qk.dataset.quick==='weekdays'?[0,1,2,3,4]:[5,6]}
 else if(s){st.start=+s.dataset.start}
 else return;
 sync();check()});
form.addEventListener('submit',function(e){e.preventDefault();if(!check()){name.focus();return}
 root.dataset.state='saved';save.disabled=true;q('#savelabel').textContent=EDIT?'Saved':'Created';
 live.textContent=name.value.trim()+(EDIT?' saved.':' created.');play(q('.hs.on'));
 if(!prm.has('stay'))setTimeout(function(){location.href='habits.html'},reduce?500:1600)});
var pk=prm.get('sticker');if(pk&&NAMES[pk])q('input[name=stk][value='+pk+']').checked=true;
if(!EDIT&&!st.touched)name.value=SUG[key()];
if(prm.has('error')){name.value='';st.touched=true}
sync();check();
})();
</script>"""


def sticker_set(keys, fx):
    return {k: art(k, fx) for k in keys}


def page_habits(h, empty=False):
    data = [] if empty else HABITS
    used = sorted({x["key"] for x in data})
    js = (HABITS_JS.replace("__COMMON__", COMMON)
          .replace("__HABITS__", json.dumps(data)).replace("__STK__", json.dumps(sticker_set(used, True)))
          .replace("__LOOK__", json.dumps({k: look(k) for k in used})))
    plus, chart = h.ico("plus"), h.ico("stats")
    picks = "".join(f'<span class="hb-pick">{art(k)}</span>' for k in ("water", "read", "yog", "wlk", "sleep", "meal"))
    empty_html = (f'<section class="card hb-empty"><div class="hb-picks" aria-hidden="true">{picks}</div><h2>No habits yet</h2>'
                  f'<p>Pick something small you want to do on repeat, like a glass of water or ten pages. Then tick it off each day.</p>'
                  f'<a class="btn" href="habit-new.html">{plus}Create your first habit</a></section>')
    body = f"""<main class="page" id="main"><div class="hb-wrap">
<div class="pagehead"><div><h1>Habits</h1><p id="hb-sub">{"Nothing here yet." if empty else ""}</p></div>
<div class="hb-actions"><a class="btn line sm" href="habit-history.html">{chart}History</a>
<button type="button" class="btn line sm" id="arch-toggle" aria-pressed="false">Show archived</button><a class="btn sm" href="habit-new.html">{plus}New habit</a></div></div>
<div class="hb-stats" id="hb-stats"></div>
{empty_html if empty else ""}
<section class="hb-board" aria-label="Habits this week"{" hidden" if empty else ""}>
<div class="hb-weeknav"><button type="button" class="hb-nav" data-wk="-1" aria-label="Previous week"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6-6 6 6 6"/></svg></button>
<div class="hb-wkt"><b id="wk-label">This week</b><span id="wk-sub" class="muted small"></span></div>
<button type="button" class="hb-nav" data-wk="1" aria-label="Next week"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6 6 6-6 6"/></svg></button>
<button type="button" class="hb-chip" id="this-week">Back to this week</button></div>
<div class="hb-grid" id="hb-list"></div></section>
<section class="card hb-archived" id="hb-arch" hidden></section>
<p class="sr" role="status" aria-live="polite" id="live"></p></div></main>"""
    head = '<link rel="stylesheet" href="habits.css"><style>' + FX_ROW + "</style>"
    return h.shell("Habits", "habits", body, head=head, script=js)


def page_history(h):
    used = sorted({x["key"] for x in HABITS})
    js = (HISTORY_JS.replace("__COMMON__", COMMON)
          .replace("__HABITS__", json.dumps(HABITS)).replace("__STK__", json.dumps(sticker_set(used, False)))
          .replace("__LOOK__", json.dumps({k: look(k) for k in used})))
    body = """<main class="page" id="main"><div class="hb-wrap hh">
<div class="pagehead"><div><a class="hh-back" href="habits.html">Back to habits</a><h1>Habit history</h1><p>How often you did each habit, and on which days.</p></div>
<div class="seg hh-range" role="group" aria-label="Range"><button type="button" data-range="4w" aria-pressed="false">4 weeks</button><button type="button" data-range="12w" aria-pressed="true">12 weeks</button><button type="button" data-range="26w" aria-pressed="false">6 months</button></div></div>
<div class="hh-sum" id="hh-sum"></div>
<section class="card hh-card" aria-label="Every habit"><div class="hd"><h2>Every habit</h2><p class="muted small">Tall bar: done. Short bar: not done. Pick a habit for the details.</p></div><div id="hh-rows"></div></section>
<section class="card hh-detail" id="hh-detail" aria-label="Habit details" aria-live="polite"></section>
</div></main>"""
    return h.shell("Habit history", "habits", body, head='<link rel="stylesheet" href="habits.css">', script=js)


def page_new(h, edit=False):
    cur = "wlk" if edit else "water"
    cur_name = "Walk to campus" if edit else SUGGEST[cur]
    stages = "".join(
        f'<div class="hs{" on" if t[0] == cur else ""}" data-type="{t[0]}" style="--tilt:{L.TILTS[i % len(L.TILTS)]}deg" aria-hidden="true">{art(t[0], True)}</div>'
        for i, t in enumerate(ALL))
    ring = ('<svg class="effring" viewBox="0 0 220 220" aria-hidden="true" focusable="false"><circle class="rt" cx="110" cy="110" r="101" pathLength="100"/>'
            '<circle class="rf" cx="110" cy="110" r="101" pathLength="100"/></svg>')

    def tiles(group):
        return "".join(
            f'<label class="tp" style="--soft:{t[4]}"><input type="radio" name="stk" value="{t[0]}"{" checked" if t[0] == cur else ""}>{art(t[0])}<span>{t[1]}</span></label>'
            for t in group)
    wk = "".join(f'<li class="{"done" if (i < 5 or not edit) else "rest"}"><i>{L.glyph("check")}</i><span aria-hidden="true">{d}</span><span class="sr">{n}</span></li>'
                 for i, (d, n) in enumerate(zip("MTWTFSS", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])))
    pills = "".join(f'<button type="button" class="lgc" data-wd="{i}" aria-pressed="false">{d}</button>'
                    for i, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]))
    title = "Edit habit" if edit else "New habit"
    sub = "Change the name, picture or schedule. Your history stays." if edit else "Pick a picture, name it, and choose the days."
    freq_daily, freq_days = ("false", "true") if edit else ("true", "false")
    start_row = (f'<div class="field"><span class="lab">Started</span><p class="muted when-note">Mon 15 Jun 2026. Changing it keeps every tick you made.</p></div>' if edit else
                 '<div class="field"><span class="lab" id="startl">Starts</span><div class="when-chips" role="group" aria-labelledby="startl">'
                 '<button type="button" class="lgc" data-start="0" aria-pressed="true">Today</button><button type="button" class="lgc" data-start="1" aria-pressed="false">Tomorrow</button>'
                 '<button type="button" class="lgc" data-start="7" aria-pressed="false">In a week</button></div></div>')
    archive = (f'<div class="hb-danger"><div><b>Archive this habit</b><p class="muted small">It leaves your Habits list, and your history stays. You can bring it back later.</p></div>'
               '<a class="btn danger sm" href="habits.html?archived">Archive</a></div>' if edit else "")
    body = f"""{L.GLYPHS}<main class="page" id="main"><div class="lg" data-level="2" data-int="0" data-type="{cur}" data-mode="log">
<header class="lg-head"><div><h1>{title}</h1><p>{sub}</p></div><a class="lg-x" href="habits.html" aria-label="Close">{L.glyph("x")}</a></header>
<div class="banner bad" role="alert" id="banner" hidden>{L.glyph("alert")}<div>One thing to fix before saving.</div></div>
<form class="lg-form" id="hform" novalidate><div class="lg-left">
<section class="lg-hero hero on-ink" aria-label="Preview"><div class="arena">{ring}{stages}</div>
<div class="lg-id"><h2 class="lg-name" id="hn-name" aria-live="polite">{cur_name}</h2><div class="lg-sum"><span id="s-freq">Every day</span><span id="s-start">Starts today</span></div></div>
<div class="lg-week"><ol class="wkl" aria-label="Days it shows up">{wk}</ol><p class="wk-cap" id="wkcap">Shows up every day.</p></div></section>
<fieldset class="lg-types hb-pickset"><legend>Picture</legend><p class="muted small hb-pickhint">It only decorates the habit. Ticking it never logs an activity.</p>
<div class="hb-group"><span class="hb-gl">Everyday</span><div class="tiles">{tiles(S.HABITS)}</div></div>
<div class="hb-group"><span class="hb-gl">Movement</span><div class="tiles">{tiles(S.TYPES)}</div></div></fieldset></div>
<section class="card lg-card" aria-label="Details">
<div class="field"><label for="hname">Name</label><input class="input" id="hname" maxlength="150" autocomplete="off" value="{cur_name}" aria-describedby="name-err"><span class="err" id="name-err" hidden>{L.glyph("alert")}Give your habit a name.</span></div>
<div class="field"><span class="lab" id="freql">How often</span><div class="seg" role="group" aria-labelledby="freql"><button type="button" data-freq="daily" aria-pressed="{freq_daily}">Every day</button><button type="button" data-freq="days" aria-pressed="{freq_days}">Specific days</button></div></div>
<div class="collapse" id="dayswrap"><div><div class="field"><span class="lab" id="daysl">Which days</span><div class="pillrow" role="group" aria-labelledby="daysl">{pills}</div>
<div class="when-chips hb-quick"><button type="button" class="lgc" data-quick="weekdays" aria-pressed="false">Weekdays</button><button type="button" class="lgc" data-quick="weekends" aria-pressed="false">Weekends</button></div>
<span class="err" id="days-err" hidden>{L.glyph("alert")}Pick at least one day.</span></div></div></div>
{start_row}
<div class="lg-actions"><button type="submit" class="btn go block" id="save">{L.glyph("check")}<span id="savelabel">{"Save changes" if edit else "Create habit"}</span></button></div>
{archive}
</section></form><p class="sr" role="status" aria-live="polite" id="live"></p></div></main>"""
    js = (NEW_JS.replace("__SUG__", json.dumps(SUGGEST)).replace("__NAMES__", json.dumps({t[0]: t[1] for t in ALL}))
          .replace("__EDIT__", "true" if edit else "false"))
    head = '<link rel="stylesheet" href="log.css"><link rel="stylesheet" href="habits.css"><style>' + L.FX_CSS + "</style>"
    return h.shell(title, "habits", body, tabbar=False, head=head, script=js)


def make_pages(h):
    return {"habits": page_habits(h), "habits-empty": page_habits(h, empty=True), "habit-history": page_history(h),
            "habit-new": page_new(h), "habit-edit": page_new(h, edit=True)}
