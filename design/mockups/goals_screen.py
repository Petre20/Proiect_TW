"""New goal mockup: a four step flow (what counts, target, how often, name). Same shell and preview panel as Log activity and New habit.
Built by build.py through make_pages(). Art comes from stickers.py, so the screen shares one sticker set with the rest."""
import habits_screen as HS
import log_screen as L
import stickers as S

ANY_SOFT = "#F1FAD0"
MY_HABITS = [h for h in HS.HABITS if h["active"]]
STEPS = (("Counts", "What should it count?", "Pick one. You can change it later."),
         ("Target", "How much?", "The number you want to reach in each period."),
         ("Reset", "How often does it reset?", "Progress starts again from zero each period."),
         ("Name", "Name it and check", "Last look before it goes on your Goals screen."))


def any_art():
    bolt = "M57 8 22 55h21L37 88 76 38H55Z"
    return S.sticker([S.fill(bolt, S.VOLT), S.detail("M53 24 38 46", "#fff", 3, 0.85)], "any")


def tile(value, kind, art_key, label, soft, art, checked=False):
    return (f'<label class="tp" style="--soft:{soft}"><input type="radio" name="src" value="{value}" data-kind="{kind}" '
            f'data-art="{art_key}" data-label="{label}"{" checked" if checked else ""}>{art}<span>{label}</span></label>')


def stage():
    ring = ('<svg class="effring" viewBox="0 0 220 220" aria-hidden="true" focusable="false"><circle class="rt" cx="110" cy="110" r="101" pathLength="100"/>'
            '<circle class="rf" cx="110" cy="110" r="101" pathLength="100"/></svg>')
    keys = ["any"] + [t[0] for t in HS.ALL]
    arts = {"any": any_art(), **{t[0]: HS.art(t[0], True) for t in HS.ALL}}
    items = "".join(
        f'<div class="hs{" on" if k == "any" else ""}" data-type="{k}" style="--tilt:{L.TILTS[i % len(L.TILTS)]}deg" aria-hidden="true">{arts[k]}</div>'
        for i, k in enumerate(keys))
    return f'<div class="arena">{ring}{items}</div>'


CSS = """
.gl-card{display:grid;grid-template-rows:auto minmax(0,1fr) auto;gap:1rem;padding:1.1rem}
.gl-steps{--p:0;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));position:relative}
.gl-steps::before,.gl-steps::after{content:"";position:absolute;left:12.5%;top:17px;height:4px;border-radius:4px}
.gl-steps::before{right:12.5%;background:var(--border)}
.gl-steps::after{width:calc(var(--p)*75%);background:var(--go);transition:width .45s var(--ease)}
.gl-steps li{position:relative;z-index:1;display:grid;justify-items:center}
.gl-sbtn{appearance:none;border:0;background:none;padding:0;display:grid;justify-items:center;gap:.35rem;font:800 .75rem var(--font-ui);color:var(--muted-foreground);cursor:pointer}
.gl-sbtn i{width:38px;height:38px;border-radius:13px;display:grid;place-items:center;font:800 .9375rem var(--font-display);font-style:normal;color:var(--muted-foreground);
  background:var(--control);box-shadow:0 3px 0 var(--control-edge),0 0 0 2px var(--border) inset;transition:background-color .25s,color .25s,box-shadow .25s}
.gl-sbtn .g{width:19px;height:19px;stroke-width:3.4}
.gl-sbtn[aria-current=step]{color:var(--foreground)}
.gl-sbtn[aria-current=step] i{background:var(--volt);color:var(--brand-ink);box-shadow:0 3px 0 var(--volt-edge),0 0 0 2px var(--brand-ink) inset}
.gl-sbtn.done i{background:var(--go);color:#fff;box-shadow:0 3px 0 var(--go-edge)}
.gl-sbtn:disabled{cursor:default;opacity:.65}
.gl-sbtn:not(:disabled):hover i{transform:translateY(-1px)}
.gl-sbtn:focus-visible{outline:3px solid var(--ring);outline-offset:3px;border-radius:12px}

.gl-body{min-width:0;min-height:20.5rem}
.gl-pane{display:grid;gap:.75rem;align-content:start;animation:gl-in .38s var(--ease) both}
.gl-pane.back{animation-name:gl-back}
.gl-pane[hidden],.gl-pane [hidden]{display:none}
@keyframes gl-in{from{opacity:0;translate:16px 0}to{opacity:1;translate:0 0}}
@keyframes gl-back{from{opacity:0;translate:-16px 0}to{opacity:1;translate:0 0}}
.gl-ph{font:800 1.25rem/1.15 var(--font-display);letter-spacing:-.02em;margin:0}
.gl-ph:focus{outline:0}
.gl-sub{margin:-.55rem 0 0;color:var(--muted-foreground);font-weight:600}
.gl-pane .field{margin-bottom:0}
.gl-pane .tiles{margin-top:0}
.gl-tiles3{grid-template-columns:repeat(3,minmax(0,1fr))}
.gl-tiles3 .tp span{font-size:.8125rem;line-height:1.15;text-align:center;text-wrap:balance}
.gl-any{display:grid;grid-template-columns:minmax(0,132px) minmax(0,1fr);gap:1rem;align-items:center}
.gl-any p{margin:0;color:var(--muted-foreground);font-weight:600}
.gl-hint{margin:0;min-height:1.3em}
.gl-unitnote{margin:0;padding:.7rem .85rem;border-radius:14px;background:var(--muted);font-weight:600;color:var(--muted-foreground)}
.gl-note{margin:0;padding:.7rem .85rem;border-radius:14px;background:var(--muted);font-weight:600;font-size:.9375rem;color:var(--muted-foreground)}
.gl-note b{color:var(--foreground)}
.gl-end{display:grid;gap:.4rem}
.gl-seg4>button{padding:0 .3rem}
.lg-id .wk-cap{margin:0;color:var(--on-brand-muted);font-size:.9375rem;font-weight:600;text-wrap:balance}

.gl-review{margin:0;display:grid;gap:.4rem}
.gl-review>div{display:grid;grid-template-columns:5.2rem minmax(0,1fr) auto;gap:.6rem;align-items:center;padding:.55rem .75rem;border-radius:14px;background:var(--muted)}
.gl-review dt{font-weight:700;font-size:.875rem;color:var(--muted-foreground)}
.gl-review dd{margin:0;font-weight:800;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.gl-edit{appearance:none;border:0;background:none;padding:.2rem .3rem;font:700 .875rem var(--font-ui);color:var(--foreground);text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:3px;cursor:pointer;border-radius:8px}

.gl-foot{display:grid;grid-template-columns:auto minmax(0,1fr);gap:.6rem}
.gl-foot .btn[hidden]{display:none}
.gl-foot:has(#back[hidden]){grid-template-columns:minmax(0,1fr)}
.lg[data-state=saved] .gl-foot .btn[disabled]{--fill:var(--go);--edge:var(--go-edge);--fg:#fff;opacity:1;cursor:default}
@media (max-width:1023px){.app{padding-bottom:0}}
@media (max-width:759px){
  .lg-head{padding:0}
  .lg-head p,.gl-sub{display:none}
  .lg-form{gap:.75rem;margin-top:.2rem}
  .lg-hero{padding:.75rem .9rem;gap:.2rem .8rem}
  .arena{--st:72px}
  .lg-id{gap:.35rem}
  .lg-name{font-size:1.0625rem}
  .lg-sum span{font-size:.8125rem;padding:.15rem .55rem}
  .lg-sum b{font-size:.8125rem}
  #s-start,.lg-id .wk-cap{display:none}
  .gl-body{min-height:17rem}
  .gl-card{padding:1rem .9rem;gap:.8rem}
  .gl-pane{gap:.65rem}
  .gl-sbtn span{font-size:.6875rem}
  .lg[data-period=custom] .gl-note{display:none}
  .gl-pane .when-chips{gap:.4rem}
  .gl-pane .lgc{padding:0 .65rem}
}
@media (prefers-reduced-motion:reduce){.gl-pane,.gl-pane.back{animation:none}.gl-steps::after{transition:none}}
"""

JS = """<script>
(function(){
var q=function(s,r){return(r||document).querySelector(s)},qa=function(s,r){return[].slice.call((r||document).querySelectorAll(s))},
 root=q('.lg'),form=q('#gform'),name=q('#gname'),nerr=q('#name-err'),tgt=q('#gt'),terr=q('#gt-err'),terrt=q('#gt-errt'),
 live=q('#live'),next=q('#next'),back=q('#back'),reduce=matchMedia('(prefers-reduced-motion:reduce)').matches,prm=new URLSearchParams(location.search),
 TODAY=new Date(2026,10,29),MS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],D3=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],
 UNITS={sessions:{s:'sessions',step:1},minutes:{s:'min',step:15},km:{s:'km',step:1},days:{s:'days',step:1}},
 TABLE={minutes:{daily:30,weekly:150,monthly:600,custom:600},sessions:{daily:1,weekly:3,monthly:12,custom:12},km:{daily:5,weekly:20,monthly:60,custom:60},days:{daily:1,weekly:5,monthly:20,custom:14}},
 QUICK={minutes:[30,60,150,300],sessions:[2,3,5,7],km:[5,10,20,50],days:[3,5,7,20]},
 PER={daily:'a day',weekly:'a week',monthly:'a month'},
 PERLBL={daily:'Every day',weekly:'Every week',monthly:'Every month',custom:'One period'},
 CHECK='<svg class="g" aria-hidden="true" focusable="false"><use href="#l-check"/></svg>',
 st={unit:'minutes',period:'weekly',start:0,end:30,tgt:150,nameTouched:false,tgtTouched:false},step=1,reach=1;
function play(el){if(reduce||!el)return;el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1600)}
function addDays(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
function wdi(d){return(d.getDay()+6)%7}
function dm(d){return d.getDate()+' '+MS[d.getMonth()]}
function ld(d){return D3[wdi(d)]+' '+dm(d)}
function fmt(n){return String(Math.round(n*100)/100)}
function src(){var i=q('input[name=src]:checked');return{kind:i.dataset.kind,art:i.dataset.art,label:i.dataset.label}}
function startD(){return addDays(TODAY,st.start)}
function endD(){return addDays(startD(),st.end)}
function span(){
 var s=startD();
 if(st.period==='daily')return[s,s];
 if(st.period==='weekly')return[s,addDays(s,6-wdi(s))];
 if(st.period==='monthly')return[s,new Date(s.getFullYear(),s.getMonth()+1,0)];
 return[s,endD()]}
function days(a,b){return Math.round((b-a)/864e5)+1}
function suggest(){
 var s=src(),n=fmt(st.tgt),per=st.period==='custom'?'by '+dm(endD()):PER[st.period],one=st.tgt===1;
 if(s.kind==='habit')return s.label+' '+n+(one?' day ':' days ')+per;
 if(s.kind==='type')return s.label+' '+n+' '+(st.unit==='sessions'?(one?'time':'times'):UNITS[st.unit].s)+' '+per;
 if(st.unit==='sessions')return n+(one?' workout ':' workouts ')+per;
 if(st.unit==='minutes')return'Active '+n+' min '+per;
 return'Cover '+n+' km '+per}
function maxDays(){var p=st.period;return p==='daily'?1:p==='weekly'?7:p==='monthly'?31:days(startD(),endD())}
function startText(){return st.start===0?'Starts today':st.start===1?'Starts tomorrow':'Starts '+ld(startD())}
function note(){
 var sp=span(),a=sp[0],b=sp[1],full=st.period==='weekly'?wdi(a)===0:st.period==='monthly'?a.getDate()===1:true,t='';
 if(st.period==='custom')return'Counts everything from <b>'+ld(a)+'</b> to <b>'+ld(b)+'</b>, as one period.';
 if(st.period==='daily')return'Counts <b>'+ld(a)+'</b> only, then starts over every midnight.';
 t=(st.period==='weekly'?'First week':'First month')+': <b>'+ld(a)+(a.getTime()===b.getTime()?'</b> only':'</b> to <b>'+ld(b)+'</b>')+'.';
 if(!full)t+=' It is a short one, and the target stays <b>'+fmt(st.tgt)+'</b>.';
 return t+' Then it resets every '+(st.period==='weekly'?'Monday':'1st')+'.'}
function counts(s){
 var of=s.kind==='any'?'every activity you log':'your '+s.label.toLowerCase()+' sessions';
 if(s.kind==='habit')return'Counts the days you tick \\u201c'+s.label+'\\u201d.';
 return st.unit==='minutes'?'Adds up the minutes of '+of+'.':st.unit==='km'?'Adds up the distance of '+of+'.':'Counts '+of+'.'}
function sync(){
 var s=src(),habit=s.kind==='habit',u=UNITS[st.unit],nm;
 if(!st.nameTouched)name.value=suggest();
 nm=name.value.trim()||suggest();
 root.dataset.type=s.art;root.dataset.period=st.period;
 qa('.hs').forEach(function(h){h.classList.toggle('on',h.dataset.type===s.art)});
 qa('[data-grp]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.grp===s.kind)});
 qa('[data-gp]').forEach(function(p){p.hidden=p.dataset.gp!==s.kind});
 q('#srchint').textContent=s.kind==='type'?'Only sessions of this type add to the goal.':s.kind==='habit'?'Only the days you tick this habit add to the goal.':'';
 q('#unitwrap').classList.toggle('off',habit);q('#unitwrap').firstElementChild.inert=habit;q('#unitnote').hidden=!habit;
 qa('[data-unit]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.unit===st.unit)});
 qa('[data-period]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.period===st.period)});
 qa('[data-start]').forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.start===st.start)});
 qa('[data-end]').forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.end===st.end)});
 q('#endwrap').classList.toggle('off',st.period!=='custom');q('#endwrap').firstElementChild.inert=st.period!=='custom';
 q('#gt-unit').textContent=u.s;
 q('#gt-quick').innerHTML=QUICK[st.unit].map(function(v){return'<button type="button" class="lgc" data-v="'+v+'" aria-pressed="'+(v===st.tgt)+'">'+v+'</button>'}).join('');
 q('#lgname').textContent=nm;
 q('#s-target').innerHTML='<b>'+fmt(st.tgt)+'</b> '+u.s;
 q('#s-period').textContent=st.period==='custom'?'Until '+dm(endD()):PERLBL[st.period];
 q('#s-start').textContent=startText();
 q('#gl-cap').textContent=counts(s);
 q('#pernote').innerHTML=note();
 q('#r-src').textContent=s.kind==='any'?'Any activity':s.label+(s.kind==='habit'?' (habit)':'');
 q('#r-tgt').textContent=fmt(st.tgt)+' '+u.s;
 q('#r-per').textContent=PERLBL[st.period];
 q('#r-start').textContent=st.period==='custom'?ld(startD())+' to '+ld(endD()):ld(startD())}
function checkName(){var ok=name.value.trim().length>0;name.setAttribute('aria-invalid',ok?'false':'true');nerr.hidden=ok;return ok}
function checkTarget(){
 var v=parseFloat(tgt.value.replace(',','.')),msg='';
 if(!(v>0))msg='Enter a target above 0.';
 else if(st.unit!=='km'&&v!==Math.floor(v))msg='Use a whole number.';
 else if(st.unit==='km'&&Math.round(v*100)/100!==v)msg='Use at most two decimals.';
 else if(st.unit==='days'&&v>maxDays())msg=st.period==='daily'?'A day only has one tick, so 1 is the most.':st.period==='weekly'?'A week has 7 days, so 7 is the most.':st.period==='monthly'?'A month has up to 31 days.':'That range has '+maxDays()+' days.';
 if(!msg)st.tgt=v;
 tgt.setAttribute('aria-invalid',msg?'true':'false');terr.hidden=!msg;terrt.textContent=msg;return!msg}
function stepOk(n){return n===2?checkTarget():n===4?checkName():true}
function setTarget(v){st.tgt=v;tgt.value=fmt(v)}
function resetTarget(){setTarget(TABLE[st.unit][st.period]);st.tgtTouched=false}
var TITLES=__TITLES__;
function show(n,dir,quiet){
 step=Math.max(1,Math.min(4,n));reach=Math.max(reach,step);
 qa('.gl-pane').forEach(function(p){var on=+p.dataset.pane===step;p.hidden=!on;p.classList.toggle('back',dir<0)});
 qa('.gl-sbtn').forEach(function(b){var s=+b.dataset.s,done=s<step;
  b.setAttribute('aria-current',s===step?'step':'false');b.classList.toggle('done',done);b.disabled=s>reach;
  b.firstElementChild.innerHTML=done?CHECK:String(s)});
 q('.gl-steps').style.setProperty('--p',(step-1)/3);
 back.hidden=step===1;next.classList.toggle('go',step===4);q('#nextlabel').textContent=step===4?'Create goal':'Continue';
 sync();
 if(!quiet){live.textContent='Step '+step+' of 4: '+TITLES[step-1];var h=q('.gl-pane:not([hidden]) .gl-ph');if(h)h.focus({preventScroll:true})}}
function pickGroup(g){
 var cur=src();if(cur.kind===g)return;
 var el=q('[data-gp="'+g+'"] input[name=src]');el.checked=true;onSource()}
function onSource(){
 var habit=src().kind==='habit';
 if(habit&&st.unit!=='days'){st.unit='days';resetTarget()}
 else if(!habit&&st.unit==='days'){st.unit='minutes';resetTarget()}
 else if(!st.tgtTouched)resetTarget();
 sync();checkTarget();play(q('.hs.on'))}
form.addEventListener('change',function(e){if(e.target.name==='src')onSource()});
name.addEventListener('input',function(){st.nameTouched=true;checkName();q('#lgname').textContent=name.value.trim()||suggest()});
tgt.addEventListener('input',function(){st.tgtTouched=true;if(checkTarget())sync()});
form.addEventListener('click',function(e){
 var g=e.target.closest('[data-grp]'),u=e.target.closest('[data-unit]'),p=e.target.closest('[data-period]'),s=e.target.closest('[data-start]'),en=e.target.closest('[data-end]'),
  v=e.target.closest('[data-v]'),sp=e.target.closest('[data-step]'),go=e.target.closest('[data-goto]'),sb=e.target.closest('.gl-sbtn');
 if(g){pickGroup(g.dataset.grp);return}
 if(go){show(+go.dataset.goto,-1);return}
 if(sb){var n=+sb.dataset.s;if(n===step)return;if(n>step&&!stepOk(step))return;show(n,n<step?-1:1);return}
 if(u){st.unit=u.dataset.unit;resetTarget()}
 else if(p){st.period=p.dataset.period;if(!st.tgtTouched)resetTarget()}
 else if(s){st.start=+s.dataset.start}
 else if(en){st.end=+en.dataset.end}
 else if(v){setTarget(+v.dataset.v);st.tgtTouched=true}
 else if(sp){var cur=parseFloat(tgt.value.replace(',','.'))||0,n2=cur+(+sp.dataset.step)*UNITS[st.unit].step;setTarget(n2>0?n2:UNITS[st.unit].step);st.tgtTouched=true}
 else return;
 sync();checkTarget()});
back.addEventListener('click',function(){show(step-1,-1)});
form.addEventListener('submit',function(e){e.preventDefault();
 if(!stepOk(step)){(step===2?tgt:name).focus();return}
 if(step<4){show(step+1,1);return}
 if(!checkTarget()){show(2,-1);tgt.focus();return}
 root.dataset.state='saved';root.style.setProperty('--arc',100);next.disabled=true;back.hidden=true;q('#nextlabel').textContent='Created';
 live.textContent=name.value.trim()+' created.';play(q('.hs.on'));
 if(!prm.has('stay'))setTimeout(function(){location.href='goals.html'},reduce?500:1600)});
var ps=prm.get('src');if(ps){var el=q('input[name=src][value="'+ps+'"]');if(el){el.checked=true;st.unit=el.dataset.kind==='habit'?'days':st.unit}}
if(prm.get('unit')&&UNITS[prm.get('unit')])st.unit=prm.get('unit');
if(prm.get('period')&&PERLBL[prm.get('period')])st.period=prm.get('period');
resetTarget();
if(prm.has('error')){name.value='';st.nameTouched=true}
var s0=+prm.get('step')||1;reach=s0;show(s0,1,true);
if(prm.has('error')){checkName()}
})();
</script>"""


def page_new(h):
    ico = L.glyph
    anyt = tile("any", "any", "any", "Any activity", ANY_SOFT, any_art(), checked=True)
    types = "".join(tile(f"t-{t[0]}", "type", t[0], t[1], t[4], HS.art(t[0])) for t in S.TYPES)
    habits = "".join(tile(f"h-{x['id']}", "habit", x["key"], x["name"], HS.look(x["key"])["soft"], HS.art(x["key"]))
                     for x in MY_HABITS)
    grp = "".join(f'<button type="button" data-grp="{k}" aria-pressed="{"true" if k == "any" else "false"}">{n}</button>'
                  for k, n in (("any", "Everything"), ("type", "Activity type"), ("habit", "Habit")))
    seg_unit = "".join(f'<button type="button" data-unit="{k}" aria-pressed="{"true" if k == "minutes" else "false"}">{n}</button>'
                       for k, n in (("sessions", "Sessions"), ("minutes", "Minutes"), ("km", "Distance")))
    seg_period = "".join(f'<button type="button" data-period="{k}" aria-pressed="{"true" if k == "weekly" else "false"}">{n}</button>'
                         for k, n in (("daily", "Day"), ("weekly", "Week"), ("monthly", "Month"), ("custom", "Custom")))
    starts = "".join(f'<button type="button" class="lgc" data-start="{d}" aria-pressed="{"true" if d == 0 else "false"}">{n}</button>'
                     for d, n in ((0, "Today"), (1, "Tomorrow"), (7, "In a week")))
    ends = "".join(f'<button type="button" class="lgc" data-end="{d}" aria-pressed="{"true" if d == 30 else "false"}">{n}</button>'
                   for d, n in ((14, "In 2 weeks"), (30, "In a month"), (90, "In 3 months")))
    steps_nav = "".join(f'<li><button type="button" class="gl-sbtn" data-s="{i}" aria-current="{"step" if i == 1 else "false"}"'
                        f'{"" if i == 1 else " disabled"}><i>{i}</i><span>{t[0]}</span></button></li>'
                        for i, t in enumerate(STEPS, 1))

    def head(i):
        return f'<h2 class="gl-ph" tabindex="-1">{STEPS[i][1]}</h2><p class="gl-sub">{STEPS[i][2]}</p>'

    def review_row(label, ident, goto):
        return (f'<div><dt>{label}</dt><dd id="{ident}"></dd>'
                f'<button type="button" class="gl-edit" data-goto="{goto}">Change<span class="sr"> {label.lower()}</span></button></div>')

    body = f"""{L.GLYPHS}<main class="page" id="main"><div class="lg" data-level="2" data-int="0" data-type="any" data-mode="log">
<header class="lg-head"><div><h1>New goal</h1><p>Say what counts, how much, and how often.</p></div><a class="lg-x" href="goals.html" aria-label="Close">{ico("x")}</a></header>
<form class="lg-form" id="gform" novalidate><div class="lg-left">
<section class="lg-hero hero on-ink" aria-label="Preview">{stage()}
<div class="lg-id"><h2 class="lg-name" id="lgname" aria-live="polite">Active 150 min a week</h2>
<div class="lg-sum"><span id="s-target"><b>150</b> min</span><span id="s-period">Every week</span><span id="s-start">Starts today</span></div>
<p class="wk-cap" id="gl-cap"></p></div></section></div>
<section class="card lg-card gl-card" aria-label="Goal steps">
<ol class="gl-steps" aria-label="Steps">{steps_nav}</ol>
<div class="gl-body">
<div class="gl-pane" data-pane="1">{head(0)}
<div class="seg" role="group" aria-label="Count by">{grp}</div>
<div data-gp="any" class="gl-any"><div class="tiles" style="grid-template-columns:1fr">{anyt}</div><p>Every session you log counts, whatever the type. Good for goals like moving 150 minutes a week.</p></div>
<div data-gp="type" class="tiles gl-tiles3" hidden>{types}</div>
<div data-gp="habit" class="tiles gl-tiles3" hidden>{habits}</div>
<p class="muted small gl-hint" id="srchint"></p></div>
<div class="gl-pane" data-pane="2" hidden>{head(1)}
<div class="collapse" id="unitwrap"><div><div class="field"><span class="lab" id="unitl">Measured in</span><div class="seg" role="group" aria-labelledby="unitl">{seg_unit}</div></div></div></div>
<p class="gl-unitnote" id="unitnote" hidden>Habit goals count days: one day for each tick.</p>
<div class="field"><label for="gt">Target</label>
<div class="stepper"><button type="button" class="btn line step" data-step="-1" aria-label="Lower the target">{ico("minus")}</button>
<div class="withunit"><input class="input num dur-in" id="gt" inputmode="decimal" autocomplete="off" value="150" aria-describedby="gt-err"><span class="unit" id="gt-unit" aria-hidden="true">min</span></div>
<button type="button" class="btn line step" data-step="1" aria-label="Raise the target">{ico("plus")}</button></div>
<div class="quick" id="gt-quick" role="group" aria-label="Common targets"></div>
<span class="err" id="gt-err" hidden>{ico("alert")}<span id="gt-errt">Enter a target above 0.</span></span></div></div>
<div class="gl-pane" data-pane="3" hidden>{head(2)}
<div class="field"><span class="lab" id="perl">Period</span><div class="seg gl-seg4" role="group" aria-labelledby="perl">{seg_period}</div></div>
<div class="field"><span class="lab" id="startl">Starts</span><div class="when-chips" role="group" aria-labelledby="startl">{starts}</div></div>
<div class="collapse" id="endwrap"><div><div class="field gl-end"><span class="lab" id="endl">Ends</span><div class="when-chips" role="group" aria-labelledby="endl">{ends}</div></div></div></div>
<p class="gl-note" id="pernote"></p></div>
<div class="gl-pane" data-pane="4" hidden>{head(3)}
<div class="field"><label for="gname">Name</label><input class="input" id="gname" maxlength="150" autocomplete="off" value="Active 150 min a week" aria-describedby="name-err"><span class="err" id="name-err" hidden>{ico("alert")}Give your goal a name.</span></div>
<dl class="gl-review">{review_row("Counts", "r-src", 1)}{review_row("Target", "r-tgt", 2)}{review_row("Resets", "r-per", 3)}{review_row("Starts", "r-start", 3)}</dl></div>
</div>
<div class="gl-foot"><button type="button" class="btn line" id="back" hidden>Back</button>
<button type="submit" class="btn" id="next"><span id="nextlabel">Continue</span></button></div>
</section></form><p class="sr" role="status" aria-live="polite" id="live"></p></div></main>"""
    titles = "[" + ",".join('"' + t[1].replace('"', "'") + '"' for t in STEPS) + "]"
    js = JS.replace("__TITLES__", titles)
    head_html = '<link rel="stylesheet" href="log.css"><style>' + L.FX_CSS + CSS + "</style>"
    return h.shell("New goal", "goals", body, tabbar=False, head=head_html, script=js)


CREATED_CSS = """
html,body{height:100%;overflow:hidden}
.behind{position:fixed;inset:0;width:100%;height:100%;border:0;background:var(--background)}
.stage{position:fixed;inset:0;z-index:10;min-height:0;
  transition:opacity .5s var(--ease),scale .5s var(--ease),filter .5s var(--ease),visibility 0s .5s}
.stage.out{opacity:0;scale:1.05;filter:blur(8px);visibility:hidden;pointer-events:none}
.top{justify-content:flex-end}
.skip{appearance:none;min-height:48px;padding:0 1.1rem;border-radius:16px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);
  color:var(--on-brand);font:700 .9375rem var(--font-ui);cursor:pointer;transition:background .2s var(--ease)}
.skip:hover{background:rgba(255,255,255,.16)}
.skip:focus-visible{outline:3px solid var(--volt);outline-offset:3px}

.mid{margin:auto 0;display:grid;justify-items:center;padding-bottom:2rem}
.medal{position:relative;width:min(50vw,190px);aspect-ratio:1;display:grid;place-items:center}
.plate{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 32% 24%,#EDFC9A,var(--volt) 58%);
  box-shadow:0 8px 0 var(--volt-edge),0 30px 40px -14px rgba(0,0,0,.55)}
.pulse{position:absolute;inset:0;border-radius:50%;border:3px solid var(--volt);opacity:0}
.hs{position:relative;width:72%;aspect-ratio:1;rotate:-6deg}
.hs .stk{display:block;width:100%;height:100%;overflow:visible;filter:drop-shadow(0 4px 0 rgba(15,61,46,.3))}

.burst{position:absolute;left:50%;top:50%;width:0;height:0;pointer-events:none}
.burst i{position:absolute;left:calc(var(--w)/-2);top:calc(var(--w)/-2);width:var(--w);height:var(--w);background:var(--c);
  translate:var(--x) var(--y);rotate:var(--rot)}
.burst .sq{border-radius:3px}.burst .dot{border-radius:50%}
.burst .bar{height:calc(var(--w)*.38);top:calc(var(--w)*-.19);border-radius:99px}
.burst .pl{clip-path:polygon(35% 0,65% 0,65% 35%,100% 35%,100% 65%,65% 65%,65% 100%,35% 100%,35% 65%,0 65%,0 35%,35% 35%)}
.burst .st{clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)}

h1.say{margin:1.6rem 0 0;display:grid;justify-items:center;font:800 clamp(2.25rem,12.2vw,3.6rem)/.95 var(--font-display);letter-spacing:-.03em;text-transform:uppercase;white-space:nowrap;position:relative;z-index:2}
.say .w{display:block}
.say .w.go{font-size:1.1em;color:var(--volt);rotate:-4deg;margin-top:.02em;text-shadow:0 .06em 0 var(--volt-edge),0 .14em .3em rgba(0,0,0,.35)}
.say .l{display:inline-block}
.say .w:not(.go){text-shadow:0 .06em 0 rgba(0,0,0,.28)}
.say .o{transform-origin:50% 80%}

.ticket{position:relative;margin-top:1.6rem;width:min(100%,320px);padding:1.1rem 1.4rem 0;border-radius:20px;background:var(--on-brand);color:var(--brand-ink);
  rotate:-2deg;box-shadow:0 6px 0 #A9A596,0 26px 34px -10px rgba(0,0,0,.55)}
.ticket::before,.ticket::after{content:"";position:absolute;top:11px;width:9px;height:9px;border-radius:50%;background:#B9B5A4;box-shadow:inset 0 1px 1px rgba(0,0,0,.25)}
.ticket::before{left:12px}.ticket::after{right:12px}
.gname{margin:.35rem 0 0;font:800 1.25rem/1.2 var(--font-display);letter-spacing:-.02em;text-align:center;text-wrap:balance;overflow-wrap:anywhere;
  display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}
.gmeta{display:flex;flex-wrap:wrap;justify-content:center;gap:.15rem .9rem;margin:.9rem -1.4rem 0;padding:.7rem 1.4rem .8rem;border-top:3px dashed #D1CCBC;
  font-weight:700;font-size:.9375rem;color:#4F5F57}
.gmeta b{font:800 .9375rem var(--font-display);color:var(--brand-ink)}
.more{margin:1.3rem 0 0;max-width:27ch;text-align:center;color:var(--on-brand-muted);font-size:1.0625rem;line-height:1.45;text-wrap:balance}
.more b{display:block;margin-bottom:.15rem;font:800 1.25rem/1.2 var(--font-display);letter-spacing:-.02em;color:var(--on-brand)}
.rays{position:absolute;left:50%;top:34%;width:190vmax;height:190vmax;translate:-50% -50%;z-index:-1;pointer-events:none;
  background:repeating-conic-gradient(rgba(216,244,90,.2) 0 6deg,transparent 6deg 12deg);
  -webkit-mask:radial-gradient(circle,#000 0,rgba(0,0,0,.6) 9%,transparent 24%);mask:radial-gradient(circle,#000 0,rgba(0,0,0,.6) 9%,transparent 24%)}
.flash{position:absolute;inset:0;z-index:5;pointer-events:none;opacity:0;background:radial-gradient(60% 40% at 50% 34%,rgba(246,255,200,.9),rgba(216,244,90,.4) 50%,transparent 80%)}

.timer{margin:auto 0 0;height:6px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden}
.timer i{display:block;height:100%;border-radius:inherit;background:var(--volt);transform-origin:left;scale:.62 1}

.replay{position:fixed;left:50%;bottom:1.25rem;z-index:20;translate:-50% 0}
.replay[hidden]{display:none}

.run .plate{animation:c-pop .6s var(--spring) .05s both}
.run .hs{animation:c-stk .75s var(--spring) .12s both}
.run .rays{animation:c-rays .9s var(--ease) .3s both,c-spin 28s linear .3s infinite}
.run .flash{animation:c-flash .5s ease-out .36s both}
.run .col{animation:c-shake .5s linear .36s both}
.run .pulse{animation:c-pulse 1.1s ease-out .4s both}
.run .pulse+.pulse{animation-delay:.62s}
.run .burst i{animation:c-burst 1.7s cubic-bezier(.15,.7,.3,1) calc(.36s + var(--d)) both}
.run .say .l{animation:c-letter .55s var(--spring) calc(.45s + var(--k)*.055s) both}
.run .say .o{animation:c-letter .55s var(--spring) calc(.45s + var(--k)*.055s) both,c-wob 1s ease-in-out calc(1.3s + var(--k)*.09s) infinite}
.run .ticket{animation:c-ticket .75s var(--spring) 1.25s both}
.run .more{animation:c-fade .6s var(--ease) 1.7s both}
.run .timer i{animation:c-drain var(--dur) linear both}
:root{--spring:cubic-bezier(.34,1.56,.64,1)}
@keyframes c-pop{from{scale:.2;opacity:0}to{scale:1;opacity:1}}
@keyframes c-stk{from{translate:-190% 0;scale:1.25 .8;rotate:-24deg;opacity:0}60%{opacity:1}to{translate:0 0;scale:1;rotate:-6deg;opacity:1}}
@keyframes c-rays{from{opacity:0;scale:.2}to{opacity:1;scale:1}}
@keyframes c-spin{to{rotate:360deg}}
@keyframes c-flash{0%{opacity:0}18%{opacity:.7}100%{opacity:0}}
@keyframes c-shake{0%,100%{translate:0 0}12%{translate:-7px 4px}27%{translate:6px -5px}42%{translate:-5px -3px}57%{translate:4px 4px}72%{translate:-2px 2px}87%{translate:1px -1px}}
@keyframes c-wob{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.16) translateY(-.03em)}}
@keyframes c-pulse{0%{opacity:.9;scale:1}100%{opacity:0;scale:1.85}}
@keyframes c-burst{0%{opacity:0;translate:0 0;scale:.3;rotate:0deg}10%{opacity:1}
  55%{opacity:1;translate:var(--x) var(--y);scale:1;rotate:var(--rot)}
  100%{opacity:0;translate:var(--x) calc(var(--y) + 44px);scale:.8;rotate:calc(var(--rot)*1.5)}}
@keyframes c-letter{from{opacity:0;translate:0 .7em;scale:.3;rotate:-14deg}}
@keyframes c-ticket{from{opacity:0;translate:0 -44px;rotate:-9deg;scale:.92}}
@keyframes c-fade{from{opacity:0;translate:0 8px}}
@keyframes c-drain{from{scale:1 1}to{scale:0 1}}

@media (prefers-reduced-motion:reduce){
  .run *{animation:none!important}
  .burst,.rays,.flash{display:none}
  .stage{transition:opacity .3s linear,visibility 0s .3s}
  .stage.out{scale:1;filter:none}
}
@media (max-height:700px){.medal{width:150px}h1.say{margin-top:1rem}.ticket{margin-top:1rem}.more{margin-top:.9rem}}
"""

CREATED_JS = """<script>
(function(){
var st=document.getElementById('stage'),rp=document.getElementById('replay'),skip=document.getElementById('skip'),stk=document.getElementById('stk'),
  still=/still/.test(location.hash+location.search),DUR=3800,t1,t2,n=0,cheer=document.getElementById('cheer'),rest=document.getElementById('rest'),
  LINES=[['The hardest step is done.','You started something. From here it is one session at a time.'],['Starting is the hard part.','You just did it. Keep that feeling going.'],['You showed up for yourself.','A goal on paper is already a step ahead of yesterday.']];
st.style.setProperty('--dur',DUR+'ms');
function end(){clearTimeout(t1);clearTimeout(t2);st.classList.add('out');rp.hidden=false}
function play(){
  clearTimeout(t1);clearTimeout(t2);
  var m=LINES[n++%LINES.length];cheer.textContent=m[0];rest.textContent=m[1];
  rp.hidden=true;stk.classList.remove('go');st.classList.remove('out','run');void st.offsetWidth;st.classList.add('run');
  t2=setTimeout(function(){stk.classList.add('go')},700);
  t1=setTimeout(end,DUR);skip.focus({preventScroll:true})}
st.addEventListener('click',end);
document.addEventListener('keydown',function(e){if(e.key==='Escape')end()});
rp.addEventListener('click',play);
if(still){stk.classList.add('go')}else{play()}
})();
</script>"""

BURST = [("#D8F45A", "sq"), ("#FFC23D", "dot"), ("#FF9A4D", "pl"), ("#F7F5EF", "st"), ("#D8F45A", "bar"), ("#FFC23D", "st"),
         ("#FF9A4D", "sq"), ("#F7F5EF", "dot"), ("#D8F45A", "pl"), ("#FFC23D", "bar"), ("#FF9A4D", "st"), ("#F7F5EF", "sq")]


def burst():
    import math
    out = []
    n = len(BURST) * 2
    for k in range(n):
        colour, shape = BURST[k % len(BURST)]
        a = math.radians(-90 + k * 360 / n + (6 if k % 2 else -5))
        r = (125, 175, 230)[k % 3]
        w = (20, 14, 17, 12)[k % 4]
        out.append(f'<i class="{shape}" style="--c:{colour};--w:{w}px;--x:{r * math.cos(a):.0f}px;--y:{r * math.sin(a):.0f}px;'
                   f'--rot:{(-1) ** k * (60 + k * 17)}deg;--d:{k % 6 * .03:.3f}s"></i>')
    return "".join(out)


def page_created(name="Run 20 km a week", target="20", unit="km", period="Every week", art="run"):
    esc = name.replace("&", "&amp;").replace("<", "&lt;")
    k = 0
    words = ""
    for w, cls in (("Let's", ""), ("Gooooo!", " go")):
        letters = ""
        for ch in w:
            letters += f'<span class="l{" o" if ch == "o" else ""}" style="--k:{k}">{ch}</span>'
            k += 1
        words += f'<span class="w{cls}">{letters}</span>'
    label = "Let's go!"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0B2E22"><title>Goal created · WellTrack</title>
<script>document.documentElement.dataset.theme="light"</script>
<link rel="stylesheet" href="globals.css"><link rel="stylesheet" href="stage.css">
<style>{L.FX_CSS}{CREATED_CSS}</style></head><body>
<iframe class="behind" src="goals.html" title="Goals" tabindex="-1" aria-hidden="true"></iframe>
<main class="stage" id="stage"><div class="rays" aria-hidden="true"></div><div class="flash" aria-hidden="true"></div><div class="col">
<header class="top"><button type="button" class="skip" id="skip">Skip</button></header>
<div class="mid">
<div class="medal" aria-hidden="true"><div class="plate"></div><div class="pulse"></div><div class="pulse"></div>
<div class="hs" id="stk">{HS.art(art, True)}</div><div class="burst">{burst()}</div></div>
<h1 class="say" id="t" aria-label="{label}"><span aria-hidden="true" style="display:contents">{words}</span></h1>
<div class="ticket" role="group" aria-label="New goal"><h2 class="gname">{esc}</h2>
<div class="gmeta"><span><b>0</b> of {target} {unit}</span><span>{period}</span></div></div>
<p class="more"><b id="cheer">The hardest step is done.</b><span id="rest">You started something. From here it is one session at a time.</span></p></div>
<div class="timer" aria-hidden="true"><i></i></div>
<p class="sr" role="status">Goal created: {esc}</p>
</div></main>
<button type="button" class="btn sm replay" id="replay" hidden>Replay</button>
{CREATED_JS}</body></html>"""


def make_pages(h):
    return {"goal-new": page_new(h), "goal-created": page_created()}
