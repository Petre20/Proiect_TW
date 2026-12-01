"""Date and time picker mockups: three directions each, all live. Pages are built by build.py through make_pages().
Art is drawn with the stickers.py primitives so the pickers share the sticker language of the rest of the app."""
import json
from math import cos, pi, sin, sqrt

import stickers as S

SUN, EMBER, GREEN = "#FFC23D", "#FF9A4D", "#58C26A"


def art_cal():
    return [
        S.fill("M24 26H72Q80 26 80 34V76Q80 84 72 84H24Q16 84 16 76V34Q16 26 24 26Z", "#FFFFFF"),
        S.fill("M16 46V34Q16 26 24 26H72Q80 26 80 34V46Z", S.VOLT),
        S.detail("M22 34Q24 31 30 31", "#fff", 3, .6),
        S.line("M33 15V32", EMBER, 5),
        S.line("M63 15V32", EMBER, 5),
        S.fill(S.circ(48, 65, 11), "#15803D"),
        S.detail("M43 65l4 4.2 7.5-8.4", "#fff", 3.6, 1),
        S.detail("M27 58h.1M27 72h.1M69 58h.1M69 72h.1", S.INK, 3.4, .28),
    ]


def art_watch():
    return [
        S.line("M40 13H56", EMBER, 7),
        S.line("M48 17V27", "#FFFFFF", 6),
        S.line("M71 29l6-6", EMBER, 6),
        S.fill(S.circ(48, 57, 29), "#FFFFFF"),
        S.detail(S.circ(48, 57, 22), S.INK, 2.6, .16),
        S.flat("M48 57V38A19 19 0 0 1 61.4 43.6Z", S.VOLT, .95),
        S.detail("M48 38v4M67 57h-4M48 76v-4M29 57h4", S.INK, 3, .45),
        S.line("M48 57L59 45", "#FF6B3D", 4.5),
        S.fill(S.circ(48, 57, 4.5), S.INK),
        S.detail("M30 46Q33 40 39 37", "#fff", 3, .7),
    ]


def art_dawn(c=SUN, ray=EMBER):
    return [
        S.line("M48 16V27", ray, 5),
        S.line("M21 28l7 7", ray, 5),
        S.line("M75 28l-7 7", ray, 5),
        S.fill("M24 64A24 24 0 0 1 72 64Z", c),
        S.detail("M31 57Q34 50 41 47", "#fff", 3.4, .65),
        S.fill("M12 62H84V70Q84 78 76 78H20Q12 78 12 70Z", GREEN),
        S.detail("M20 70h14", "#fff", 3, .5),
    ]


def art_sun():
    rays = []
    for k in range(8):
        a = k * pi / 4
        rays.append(S.line(f"M{48 + 28 * cos(a):.1f} {48 + 28 * sin(a):.1f}L{48 + 36 * cos(a):.1f} {48 + 36 * sin(a):.1f}", EMBER, 5))
    return rays + [S.fill(S.circ(48, 48, 20), SUN), S.detail("M36 42Q39 35 46 33", "#fff", 3.6, .65)]


def art_moon():
    c1, r1, c2, r2 = (44, 52), 31, (60, 40), 25
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = sqrt(dx * dx + dy * dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = sqrt(r1 * r1 - a * a)
    mx, my = c1[0] + a * dx / d, c1[1] + a * dy / d
    p = (mx + h * dy / d, my - h * dx / d)
    q = (mx - h * dy / d, my + h * dx / d)
    crescent = f"M{p[0]:.1f} {p[1]:.1f}A{r1} {r1} 0 1 0 {q[0]:.1f} {q[1]:.1f}A{r2} {r2} 0 0 1 {p[0]:.1f} {p[1]:.1f}Z"
    star = "M73 20Q74 28 82 29Q74 30 73 38Q72 30 64 29Q72 28 73 20Z"
    small = "M80 52Q80.6 56 85 56.6Q80.6 57.2 80 61.2Q79.4 57.2 75 56.6Q79.4 56 80 52Z"
    return [S.fill(crescent, S.CREAM), S.detail("M24 44Q27 36 34 31", "#fff", 3.4, .75),
            S.fill(star, SUN, 2.8), S.fill(small, SUN, 2.4)]


def art_dusk():
    return art_dawn("#FF7F3F", SUN)


ART = {"cal": art_cal(), "watch": art_watch(), "dawn": art_dawn(), "sun": art_sun(), "moon": art_moon(), "dusk": art_dusk()}
ST = {k: S.sticker(v) for k, v in ART.items()}

CHEV = '<svg class="pk-chev" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="m6.5 9.5 5.5 5.5 5.5-5.5"/></svg>'
ALERT = '<svg class="pk-al" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/><path d="M12 7.6v5.4M12 16.5v.1"/></svg>'


def field(label, art, value, sub="", state="", opt=False, err=""):
    cls = "pk-fld" + (" open" if state == "open" else "") + (" empty" if state == "empty" else "")
    invalid = ' aria-invalid="true"' if state == "bad" else ""
    expanded = ' aria-expanded="true"' if state == "open" else ' aria-expanded="false"'
    opt_html = ' <span class="muted small">optional</span>' if opt else ""
    sub_html = f'<span class="pk-sub">{sub}</span>' if sub else ""
    err_html = f'<span class="err">{ALERT}{err}</span>' if err else ""
    return (f'<div class="pk-fw"><span class="pk-fl">{label}{opt_html}</span>'
            f'<button type="button" class="{cls}" aria-haspopup="dialog"{expanded}{invalid}>{ST[art]}'
            f'<span class="pk-fv"><b>{value}</b>{sub_html}</span>{CHEV}</button>{err_html}</div>')


def card(tag, name, text, slot):
    return (f'<article class="card pk-card"><header><span class="pk-tag" aria-hidden="true">{tag}</span>'
            f'<div><h3>{name}</h3><p>{text}</p></div></header>'
            f'<div class="pk-stage">{slot}</div></article>')


JS = """<script>
(function(){
var ST=__STICKERS__;
var TODAY=new Date(2026,10,29);
var LOGGED={};
['2026-10-19','2026-10-20','2026-10-22','2026-10-24','2026-10-25','2026-10-27','2026-10-28','2026-10-30',
 '2026-11-02','2026-11-03','2026-11-05','2026-11-06','2026-11-08','2026-11-10','2026-11-11','2026-11-12','2026-11-14','2026-11-16','2026-11-17',
 '2026-11-19','2026-11-20','2026-11-21','2026-11-23','2026-11-24','2026-11-25','2026-11-27','2026-11-28'].forEach(function(s){LOGGED[s]=1});
var MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December'],
 MS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
 DAYS=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],D3=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
var CL='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="m14.5 6-6 6 6 6"/></svg>',
 CR='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="m9.5 6 6 6-6 6"/></svg>',
 MINUS='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 12h12"/></svg>',
 PLUS='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 5.5v13M5.5 12h13"/></svg>';
function q(s,r){return(r||document).querySelector(s)}
function qa(s,r){return[].slice.call((r||document).querySelectorAll(s))}
function p2(n){return(n<10?'0':'')+n}
function iso(d){return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())}
function fromIso(s){var a=s.split('-');return new Date(+a[0],a[1]-1,+a[2])}
function addDays(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
function monday(d){return addDays(d,-((d.getDay()+6)%7))}
function short(d){return D3[d.getDay()]+' '+d.getDate()+' '+MS[d.getMonth()]}
function clamp(v,a,b){return Math.max(a,Math.min(b,v))}
var reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;

function DatePick(root,variant){
 var st={sel:TODAY,rov:null,view:new Date(TODAY.getFullYear(),TODAY.getMonth(),1),week:monday(TODAY),mode:variant==='c'?'week':'month'};
 function grid(){
  if(st.mode==='week'){var w=[];for(var i=0;i<7;i++)w.push(addDays(st.week,i));return[w]}
  var rows=[],m=st.view.getMonth(),last=new Date(st.view.getFullYear(),m+1,0);
  for(var s=monday(st.view);s<=last;s=addDays(s,7)){
   var r=[];for(var i=0;i<7;i++){var d=addDays(s,i);r.push(d.getMonth()===m?d:null)}rows.push(r)}
  return rows}
 function canNext(){
  if(st.mode==='week')return addDays(st.week,7)<=TODAY;
  return st.view.getFullYear()*12+st.view.getMonth()<TODAY.getFullYear()*12+TODAY.getMonth()}
 function title(){
  if(st.mode==='month')return'<span>'+MONTHS[st.view.getMonth()]+'</span> <span class="y">'+st.view.getFullYear()+'</span>';
  var a=st.week,b=addDays(a,6);
  return a.getMonth()===b.getMonth()?'<span>'+a.getDate()+' to '+b.getDate()+' '+MS[b.getMonth()]+'</span>'
   :'<span>'+a.getDate()+' '+MS[a.getMonth()]+' to '+b.getDate()+' '+MS[b.getMonth()]+'</span>'}
 function day(d,rov){
  var k=iso(d),fut=d>TODAY,sel=k===iso(st.sel),now=k===iso(TODAY),log=LOGGED[k],
   label=DAYS[d.getDay()]+' '+d.getDate()+' '+MONTHS[d.getMonth()]+(now?', today':'')+(log?', session logged':'');
  return'<button type="button" class="pk-d" data-d="'+k+'" tabindex="'+(k===rov?0:-1)+'" aria-pressed="'+sel+'"'+(now?' aria-current="date"':'')+(fut?' disabled':'')+' aria-label="'+label+'"><span class="n">'+d.getDate()+'</span>'+(log?'<i class="pk-dot"></i>':'')+'</button>'}
 function render(focus){
  var g=grid(),flat=[].concat.apply([],g).filter(Boolean),ids=flat.map(iso),unit=st.mode==='week'?'week':'month',
   rov=st.rov&&ids.indexOf(st.rov)>-1?st.rov:(ids.indexOf(iso(st.sel))>-1?iso(st.sel):iso(flat.filter(function(d){return d<=TODAY}).pop()||flat[0])),
   y=iso(st.sel),h='';
  h+='<div class="pk-dh"><button type="button" class="pk-nav" data-nav="-1" aria-label="Previous '+unit+'">'+CL+'</button><h4 aria-live="polite">'+title()+'</h4>'
   +'<button type="button" class="pk-nav" data-nav="1" aria-label="Next '+unit+'"'+(canNext()?'':' disabled')+'>'+CR+'</button></div>';
  h+='<div class="pk-dow" aria-hidden="true">'+['M','T','W','T','F','S','S'].map(function(x){return'<span>'+x+'</span>'}).join('')+'</div>';
  h+='<div class="pk-days" role="group" aria-label="Days">';
  g.forEach(function(row){h+='<div class="pk-wk">'+row.map(function(d){return d?day(d,rov):'<span class="pk-void"></span>'}).join('')+'</div>'});
  h+='</div><div class="pk-foot"><div class="pk-chips">'
   +'<button type="button" class="pk-chip" data-chip="0" aria-pressed="'+(y===iso(TODAY))+'">Today</button>'
   +'<button type="button" class="pk-chip" data-chip="-1" aria-pressed="'+(y===iso(addDays(TODAY,-1)))+'">Yesterday</button></div>'
   +'<output class="pk-pick" aria-live="polite">'+short(st.sel)+'</output></div>';
  if(variant==='c')h+='<button type="button" class="pk-more" data-mode aria-expanded="'+(st.mode==='month')+'">'+(st.mode==='month'?'Back to the week':'Show the whole month')+'</button>';
  root.innerHTML=h;
  if(focus){var el=q(focus,root);if(el&&!el.disabled)el.focus()}}
 root.addEventListener('click',function(e){
  var n=e.target.closest('[data-nav]'),d=e.target.closest('.pk-d'),c=e.target.closest('[data-chip]'),m=e.target.closest('[data-mode]');
  if(n){var k=+n.dataset.nav;
   if(st.mode==='week')st.week=addDays(st.week,7*k);else st.view=new Date(st.view.getFullYear(),st.view.getMonth()+k,1);
   render('[data-nav="'+k+'"]')}
  else if(d){st.sel=fromIso(d.dataset.d);st.rov=d.dataset.d;render('[data-d="'+d.dataset.d+'"]')}
  else if(c){st.sel=addDays(TODAY,+c.dataset.chip);st.rov=iso(st.sel);st.view=new Date(st.sel.getFullYear(),st.sel.getMonth(),1);st.week=monday(st.sel);render('[data-chip="'+c.dataset.chip+'"]')}
  else if(m){
   if(st.mode==='week'){st.mode='month';st.view=new Date(st.sel.getFullYear(),st.sel.getMonth(),1)}else{st.mode='week';st.week=monday(st.sel)}
   st.rov=null;render('[data-mode]')}});
 root.addEventListener('keydown',function(e){
  var b=e.target.closest('.pk-d');if(!b)return;
  var step={ArrowLeft:-1,ArrowRight:1,ArrowUp:-7,ArrowDown:7}[e.key];if(!step)return;
  e.preventDefault();var t=addDays(fromIso(b.dataset.d),step);if(t>TODAY)return;
  if(st.mode==='week')st.week=monday(t);else st.view=new Date(t.getFullYear(),t.getMonth(),1);
  st.rov=iso(t);render('[data-d="'+iso(t)+'"]')});
 render()}

var PRESETS=[['Morning',7,0,'dawn'],['Lunch',12,30,'sun'],['Evening',18,30,'dusk']];
function presets(){
 return'<div class="pk-presets" role="group" aria-label="Quick times">'+PRESETS.map(function(p,i){
  return'<button type="button" class="pk-pre" data-pre="'+i+'" aria-pressed="false">'+ST[p[3]]+'<span class="pk-pn">'+p[0]+'</span><span class="pk-pt num">'+p2(p[1])+':'+p2(p[2])+'</span></button>'}).join('')+'</div>'}
function markPresets(root,h,m){qa('.pk-pre',root).forEach(function(b){var p=PRESETS[+b.dataset.pre];b.setAttribute('aria-pressed',p[1]===h&&p[2]===m?'true':'false')})}

function Drums(root){
 var st={h:18,m:30},IH=52,N={h:24,m:60};
 function col(u,label){
  var o='';for(var i=0;i<N[u];i++)o+='<div class="pk-o" role="option" data-i="'+i+'">'+p2(i)+'</div>';
  return'<div class="pk-drum" data-u="'+u+'" role="listbox" tabindex="0" aria-label="'+label+'"><div class="pk-pad"></div>'+o+'<div class="pk-pad"></div></div>'}
 root.innerHTML='<div class="pk-drums"><div class="pk-lit" aria-hidden="true"></div>'+col('h','Hour')+'<span class="pk-colon" aria-hidden="true">:</span>'+col('m','Minute')+'</div>'+presets();
 var el={h:q('[data-u=h]',root),m:q('[data-u=m]',root)};
 function mark(u){qa('.pk-o',el[u]).forEach(function(o,i){var d=Math.abs(i-st[u]);o.className='pk-o'+(d===0?' sel':d===1?' n1':'');o.setAttribute('aria-selected',d===0?'true':'false')})}
 function sync(){markPresets(root,st.h,st.m)}
 function go(u,v,smooth){v=clamp(v,0,N[u]-1);st[u]=v;mark(u);el[u].scrollTo({top:v*IH,behavior:smooth&&!reduce?'smooth':'auto'});sync()}
 ['h','m'].forEach(function(u){
  var tick=0;
  el[u].addEventListener('scroll',function(){
   if(tick)return;tick=requestAnimationFrame(function(){tick=0;
    var i=clamp(Math.round(el[u].scrollTop/IH),0,N[u]-1);if(i!==st[u]){st[u]=i;mark(u);sync()}})});
  el[u].addEventListener('click',function(e){var o=e.target.closest('.pk-o');if(o)go(u,+o.dataset.i,true)});
  el[u].addEventListener('keydown',function(e){
   var s={ArrowUp:-1,ArrowDown:1,PageUp:-5,PageDown:5}[e.key];
   if(s!==undefined){e.preventDefault();go(u,st[u]+s,true)}
   else if(e.key==='Home'){e.preventDefault();go(u,0,true)}else if(e.key==='End'){e.preventDefault();go(u,N[u]-1,true)}})});
 root.addEventListener('click',function(e){var b=e.target.closest('[data-pre]');if(!b)return;var p=PRESETS[+b.dataset.pre];go('h',p[1],true);go('m',p[2],true)});
 mark('h');mark('m');sync();
 requestAnimationFrame(function(){el.h.scrollTop=st.h*IH;el.m.scrollTop=st.m*IH})}

function Keys(root){
 var st={h:18,m:30},ROWS=[['moon','Night'],['dawn','Morning'],['sun','Afternoon'],['dusk','Evening']];
 var h='<div class="pk-read"><span class="pk-big num" aria-live="polite"><b data-r="h"></b>:<b data-r="m"></b></span>'
  +'<div class="pk-bump"><button type="button" class="pk-nav" data-bump="-1" aria-label="One minute earlier">'+MINUS+'</button><button type="button" class="pk-nav" data-bump="1" aria-label="One minute later">'+PLUS+'</button></div></div>';
 h+='<div class="pk-lab" id="kh">Hour</div><div class="pk-hours" role="group" aria-labelledby="kh">';
 ROWS.forEach(function(r,ri){
  h+='<div class="pk-hrow"><span class="pk-rowart" title="'+r[1]+'">'+ST[r[0]]+'<span class="sr">'+r[1]+'</span></span>';
  for(var i=0;i<6;i++){var v=ri*6+i;h+='<button type="button" class="pk-k num" data-h="'+v+'" aria-pressed="false">'+p2(v)+'</button>'}
  h+='</div>'});
 h+='</div><div class="pk-lab" id="km">Minute</div><div class="pk-mins" role="group" aria-labelledby="km">';
 for(var i=0;i<12;i++)h+='<button type="button" class="pk-k num" data-m="'+i*5+'" aria-pressed="false">'+p2(i*5)+'</button>';
 h+='</div>'+presets();
 root.innerHTML=h;
 function upd(){
  q('[data-r=h]',root).textContent=p2(st.h);q('[data-r=m]',root).textContent=p2(st.m);
  qa('[data-h]',root).forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.h===st.h?'true':'false')});
  qa('[data-m]',root).forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.m===st.m?'true':'false')});
  markPresets(root,st.h,st.m)}
 root.addEventListener('click',function(e){
  var a=e.target.closest('[data-h]'),b=e.target.closest('[data-m]'),c=e.target.closest('[data-bump]'),p=e.target.closest('[data-pre]');
  if(a)st.h=+a.dataset.h;else if(b)st.m=+b.dataset.m;
  else if(c){var t=clamp(st.h*60+st.m+ +c.dataset.bump,0,1439);st.h=Math.floor(t/60);st.m=t%60}
  else if(p){var x=PRESETS[+p.dataset.pre];st.h=x[1];st.m=x[2]}else return;
  upd()});
 upd()}

function Dial(root){
 var CX=140,CY=160,RO=88,RI=56,RM=84,NS='http://www.w3.org/2000/svg',
  st={h:18,m:30,mode:'h',ka:0};
 var s='<svg viewBox="0 0 280 300" role="group" aria-label="Stopwatch dial" tabindex="0">'
  +'<rect class="pk-crown" x="122" y="5" width="36" height="17" rx="5"/><rect class="pk-stem" x="133" y="20" width="14" height="16"/>'
  +'<rect class="pk-crown" x="196" y="30" width="30" height="14" rx="5" transform="rotate(42 140 160)"/>'
  +'<circle class="pk-bezel" cx="'+CX+'" cy="'+CY+'" r="128"/>';
 for(var i=0;i<60;i++){var a=i*Math.PI/30,big=i%5===0,r1=big?113:117,r2=122;
  s+='<line class="pk-bt'+(big?' big':'')+'" x1="'+(CX+r1*Math.sin(a)).toFixed(1)+'" y1="'+(CY-r1*Math.cos(a)).toFixed(1)+'" x2="'+(CX+r2*Math.sin(a)).toFixed(1)+'" y2="'+(CY-r2*Math.cos(a)).toFixed(1)+'"/>'}
 s+='<circle class="pk-face" cx="'+CX+'" cy="'+CY+'" r="106"/><line class="pk-hand" x1="'+CX+'" y1="'+CY+'" x2="'+CX+'" y2="'+(CY-100)+'"/>';
 function at(deg,r){var a=deg*Math.PI/180;return[CX+r*Math.sin(a),CY-r*Math.cos(a)]}
 s+='<g class="pk-lh">';
 for(var i=0;i<12;i++){
  var po=at(i*30,RO),pi2=at(i*30,RI);
  s+='<text class="pk-num" x="'+po[0].toFixed(1)+'" y="'+po[1].toFixed(1)+'">'+(i===0?12:12+i)+'</text>'
   +'<text class="pk-num in" x="'+pi2[0].toFixed(1)+'" y="'+pi2[1].toFixed(1)+'">'+p2(i)+'</text>'}
 s+='</g><g class="pk-lm">';
 for(var i=0;i<60;i++){var a=i*6,u=at(a,97),w=at(a,102);
  s+='<line class="pk-mt'+(i%5===0?' big':'')+'" x1="'+u[0].toFixed(1)+'" y1="'+u[1].toFixed(1)+'" x2="'+w[0].toFixed(1)+'" y2="'+w[1].toFixed(1)+'"/>';
  if(i%5===0){var t=at(a,RM-4);s+='<text class="pk-num" x="'+t[0].toFixed(1)+'" y="'+t[1].toFixed(1)+'">'+p2(i)+'</text>'}}
 s+='</g><circle class="pk-hub" cx="'+CX+'" cy="'+CY+'" r="7"/>'
  +'<g class="pk-bead"><circle r="19"/><text></text></g><circle class="pk-hit" cx="'+CX+'" cy="'+CY+'" r="128"/></svg>';
 root.innerHTML='<div class="pk-read c"><div class="pk-segs" role="group" aria-label="Edit"><button type="button" class="pk-seg num" data-seg="h" aria-pressed="true"></button><span class="pk-sc" aria-hidden="true">:</span><button type="button" class="pk-seg num" data-seg="m" aria-pressed="false"></button></div>'
  +'<p class="pk-hint" aria-live="polite"></p></div><div class="pk-watch" data-mode="h">'+s+'</div>'+presets();
 var box=q('.pk-watch',root),svg=q('svg',box),hand=q('.pk-hand',svg),bead=q('.pk-bead',svg),bt=q('text',bead);
 function place(){
  var deg,r,txt;
  if(st.mode==='h'){var i=st.h%12;deg=i*30;r=st.h>=12?RO:RI;txt=p2(st.h)}else{deg=st.m*6;r=RM;txt=p2(st.m)}
  var d=((deg-st.ka)%360+540)%360-180;st.ka+=d;
  hand.style.transform='rotate('+st.ka+'deg) scaleY('+(r/100)+')';
  var p=at(deg,r);bead.style.transform='translate('+p[0]+'px,'+p[1]+'px)';bt.textContent=txt;
  q('[data-seg=h]',root).textContent=p2(st.h);q('[data-seg=m]',root).textContent=p2(st.m);
  qa('[data-seg]',root).forEach(function(b){b.setAttribute('aria-pressed',b.dataset.seg===st.mode?'true':'false')});
  q('.pk-hint',root).textContent=st.mode==='h'?'Pick the hour':'Pick the minute';
  box.dataset.mode=st.mode;markPresets(root,st.h,st.m)}
 function pick(e){
  var rc=svg.getBoundingClientRect(),k=280/rc.width,x=(e.clientX-rc.left)*k-CX,y=(e.clientY-rc.top)*k-CY,
   ang=(Math.atan2(y,x)*180/Math.PI+450)%360,rad=Math.sqrt(x*x+y*y);
  if(st.mode==='h'){var i=Math.round(ang/30)%12;st.h=rad>(RO+RI)/2?12+i:i}else st.m=Math.round(ang/6)%60;
  place()}
 var drag=false;
 svg.addEventListener('pointerdown',function(e){drag=true;svg.setPointerCapture(e.pointerId);pick(e)});
 svg.addEventListener('pointermove',function(e){if(drag)pick(e)});
 svg.addEventListener('pointerup',function(){if(!drag)return;drag=false;if(st.mode==='h')setTimeout(function(){st.mode='m';place()},reduce?0:220)});
 svg.addEventListener('keydown',function(e){
  var s={ArrowUp:1,ArrowRight:1,ArrowDown:-1,ArrowLeft:-1}[e.key];
  if(s){e.preventDefault();if(st.mode==='h')st.h=(st.h+s+24)%24;else st.m=(st.m+s+60)%60;place()}
  else if(e.key==='Enter'||e.key===' '){e.preventDefault();st.mode=st.mode==='h'?'m':'h';place()}});
 root.addEventListener('click',function(e){
  var g=e.target.closest('[data-seg]'),p=e.target.closest('[data-pre]');
  if(g){st.mode=g.dataset.seg;place()}else if(p){var x=PRESETS[+p.dataset.pre];st.h=x[1];st.m=x[2];place()}});
 place()}

qa('[data-pick]').forEach(function(r){
 var k=r.dataset.pick;
 if(k==='date-a')DatePick(r,'a');else if(k==='date-b')DatePick(r,'b');else if(k==='date-c')DatePick(r,'c');
 else if(k==='time-a')Drums(r);else if(k==='time-b')Keys(r);else if(k==='time-c')Dial(r)});
})();
</script>"""


def script():
    return JS.replace("__STICKERS__", json.dumps(ST))


def page(h):
    fields = (
        field("Date", "cal", "Sun 29 Nov", "Today")
        + field("Start time", "watch", "18:30", opt=True)
        + field("Date", "cal", "Sat 28 Nov", "Yesterday", state="open")
        + field("Start time", "watch", "Add a time", state="empty", opt=True)
        + field("Date", "cal", "Pick a day", state="bad", err="Pick a day up to today.")
    )
    body = f"""<main class="page" id="main"><div class="pk">
<header class="pk-head"><h1>Date and time pickers</h1>
<p>Three directions for each. Every panel is live: click, drag the dial, scroll the drums, or use the arrow keys. Today is Sunday 29 November, and days after today are locked, like the Log form. A dot marks a day with a logged session. Flip the theme to check dark mode.</p></header>

<section class="pk-sec" aria-labelledby="pk-h-f"><h2 id="pk-h-f">The fields</h2>
<p>What sits in the form. The native inputs are replaced by one keycap button that opens the panel. On a phone the panel would rise from the bottom as a sheet instead of a popover.</p>
<div class="card pk-fields">{fields}</div></section>

<section class="pk-sec" aria-labelledby="pk-h-d"><h2 id="pk-h-d">Date</h2>
<div class="pk-grid">
{card("A", "Keycaps", "The classic month grid, built from the same keycaps as the ticks and buttons.", '<div class="pk-pop" data-pick="date-a"></div>')}
{card("B", "Lanes", "The month as a running track: chalk lines between weeks, and the chosen day pinned on like a race bib.", '<div class="pk-pop ink" data-pick="date-b"></div>')}
{card("C", "Week strip", "Most logs are from this week, so it opens on seven keycaps. The whole month is one tap away.", '<div class="pk-pop strip" data-pick="date-c"></div>')}
</div></section>

<section class="pk-sec" aria-labelledby="pk-h-t"><h2 id="pk-h-t">Start time</h2>
<div class="pk-grid">
{card("A", "Drums", "Two glass drums in the same trough as the intensity switch. Scroll, tap or use the arrow keys.", '<div class="pk-pop" data-pick="time-a"></div>')}
{card("B", "Keycaps", "Every hour and every five minutes is a keycap, grouped by part of the day. Plus and minus for the odd minute.", '<div class="pk-pop" data-pick="time-b"></div>')}
{card("C", "Stopwatch", "A stopwatch dial. Drag the bead to the hour, and it moves on to the minutes by itself.", '<div class="pk-pop" data-pick="time-c"></div>')}
</div></section>
</div></main>"""
    head = '<link rel="stylesheet" href="pickers.css">'
    return h.shell("Date and time pickers", "activities", body, tabbar=False, head=head, script=script())


def make_pages(h):
    return {"pickers": page(h)}
