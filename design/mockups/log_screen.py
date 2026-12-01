"""Log activity screen mockups: sticker stage, type tiles, duration stepper, intensity that shifts colour.
Pages are built by build.py through make_pages(). Art comes from stickers.py, so the screen and the SVG exports share one source."""
import json

import stickers as S

# the six sessions plus two that are not physical effort; stickers for the last two come from the habit set
LOG_TYPES = S.TYPES + [h for h in S.HABITS if h[0] in ("read", "med")]
BY = {t[0]: t for t in LOG_TYPES}  # key -> (key, name, art, colour, soft, deep, blurb)
# which fields each type asks for: distance, intensity, and what the notes box prompts. Types without intensity hide the whole control.
FIELDS = {
    "run": (True, True, "How did it feel?"),
    "cyc": (True, True, "Route, weather, how the legs felt"),
    "swm": (True, True, "Pool or open water, drills, how it went"),
    "yog": (False, True, "Which flow, how your body felt"),
    "gym": (False, True, "Lifts, sets, anything to beat next time"),
    "wlk": (True, True, "Where you went, who with"),
    "read": (False, False, "What you read, a line worth keeping"),
    "med": (False, False, "How your mind felt before and after"),
}
TILTS = (-4, 3, -3, 4, -3, 3, -4, 3)
LEVELS = {1: ("Light", "Easy. You could chat the whole way."), 2: ("Moderate", "Steady. Short sentences only."), 3: ("Hard", "Heavy breathing. Hard to talk.")}

# the sticker select effects, aimed at the stage sticker that was just picked
FX_CSS = S.CSS[S.CSS.index("/* ---- select effects"):].replace(
    ":is(.tile:hover,.tile.go,.pk[aria-pressed=true])", ":is(.hs.go)")
assert ":is(.hs.go)" in FX_CSS

# today is Sunday 29 November: five sessions done, Thursday was a rest day, this one makes six
WEEK = [("Mon", "done", "session done"), ("Tue", "done", "session done"), ("Wed", "done", "session done"), ("Thu", "rest", "rest"),
        ("Fri", "done", "session done"), ("Sat", "done", "session done"), ("Sun", "now", "this session")]

GLYPHS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="l-x" viewBox="0 0 24 24"><path d="m6.5 6.5 11 11m0-11-11 11"/></symbol>
<symbol id="l-minus" viewBox="0 0 24 24"><path d="M6 12h12"/></symbol>
<symbol id="l-plus" viewBox="0 0 24 24"><path d="M12 5.5v13M5.5 12h13"/></symbol>
<symbol id="l-check" viewBox="0 0 24 24"><path d="m5 12.8 4.6 4.6L19 7.4"/></symbol>
<symbol id="l-alert" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7.6v5.4M12 16.5v.1"/></symbol>
</defs></svg>"""


def glyph(name):
    return f'<svg class="g" aria-hidden="true" focusable="false"><use href="#l-{name}"/></svg>'


def stk(key, fx=False):
    t = BY[key]
    return S.sticker(t[2](t[3]), key, S.FX[key] if fx else ("", ""))


def stage():
    ring = ('<svg class="effring" viewBox="0 0 220 220" aria-hidden="true" focusable="false">'
            '<circle class="rt" cx="110" cy="110" r="101" pathLength="100"/><circle class="rf" cx="110" cy="110" r="101" pathLength="100"/></svg>')
    stickers = "".join(
        f'<div class="hs{" on" if i == 0 else ""}" data-type="{t[0]}" style="--tilt:{TILTS[i]}deg" aria-hidden="true">{stk(t[0], True)}</div>'
        for i, t in enumerate(LOG_TYPES))
    return f'<div class="arena">{ring}{stickers}</div>'


def week_strip(saved):
    cells = ""
    for day, kind, what in WEEK:
        mark = glyph("check") if kind in ("done", "now") else ""
        cells += f'<li class="{kind}"><i>{mark}</i><span aria-hidden="true">{day[0]}</span><span class="sr">{day}, {what}</span></li>'
    cap = ("Week cleared. <b>6 of 6</b> sessions this week." if saved
           else "Saves as <b>session 6 of 6</b> this week. That clears your week.")
    return f'<div class="lg-week"><ol class="wkl" aria-label="This week">{cells}</ol><p class="wk-cap" id="wkcap">{cap}</p></div>'


def tiles():
    out = ""
    for i, t in enumerate(LOG_TYPES):
        checked = " checked" if i == 0 else ""
        out += (f'<label class="tp" style="--soft:{t[4]}"><input type="radio" name="type" value="{t[0]}"{checked}>'
                f'{stk(t[0])}<span>{t[1]}</span></label>')
    return out


_B = "M7.4 1.2 2 9.1h3.5L4.6 14.8 10 6.9H6.5z"
DEPTH = 4
BOLT = ('<svg class="bolt" viewBox="0 0 12 17" aria-hidden="true" focusable="false">'
        + "".join(f'<path class="bx b{i}" d="{_B}" transform="translate({.3 * i:.2f} {.3 * i:.2f})"/>' for i in range(DEPTH, 0, -1))
        + f'<path class="bf" d="{_B}"/><path class="bh" d="M7.4 1.2 2 9.1h3.5l1-2.2z"/>'
        '<path class="bs" d="M5.5 9.1 4.6 14.8 10 6.9H6.5z"/><path class="bg" d="M6.5 2.9 3.9 7"/></svg>')


def _facet(k, dx, dy, col, op):
    return (f'<feOffset in="SourceAlpha" dx="{dx}" dy="{dy}" result="o{k}"/><feComposite in="SourceAlpha" in2="o{k}" operator="out" result="e{k}"/>'
            f'<feFlood flood-color="{col}" flood-opacity="{op}"/><feComposite in2="e{k}" operator="in" result="f{k}"/>')


def _bevel(i, d):
    """Lettering bevel: thin strips along each edge of the glyph, lit from the top left."""
    return (f'<filter id="bv{i}" x="-6%" y="-12%" width="112%" height="126%" color-interpolation-filters="sRGB">'
            + _facet("B", 0, -d, "#000", .34) + _facet("R", -d, 0, "#000", .2) + _facet("L", d, 0, "#fff", .5) + _facet("T", 0, d, "#fff", .92)
            + '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="fB"/><feMergeNode in="fR"/><feMergeNode in="fL"/><feMergeNode in="fT"/></feMerge></filter>')


BEVELS = ('<svg class="fdefs" width="0" height="0" aria-hidden="true" focusable="false"><defs>'
          + _bevel(1, .9) + _bevel(2, 1) + _bevel(3, 1.5) + '</defs></svg>')


def effort():
    stops = ""
    for n, (name, _) in LEVELS.items():
        checked = " checked" if n == 2 else ""
        stops += (f'<label class="stop" data-n="{n}"><input type="radio" name="int" value="{n}"{checked}>'
                  f'<span class="bolts" aria-hidden="true">{BOLT * n}</span><span class="nm" data-t="{name}">{name}</span></label>')
    name, text = LEVELS[2]
    return (f'<fieldset class="effort"><legend>Intensity</legend>{BEVELS}<div class="eff-track"><span class="knob" aria-hidden="true"></span>{stops}'
            f'<svg class="arc" aria-hidden="true" focusable="false"></svg><span class="burst" aria-hidden="true"></span></div>'
            f'<p class="eff-desc" id="eff-desc" aria-live="polite"><b>{name}.</b> {text}</p></fieldset>')


JS = """<script>
(function(){
var T=__TYPES__,L=__LEVELS__,
 q=function(s,r){return(r||document).querySelector(s)},qa=function(s,r){return[].slice.call((r||document).querySelectorAll(s))},
 root=q('.lg'),form=q('#lgform'),dur=q('#dur'),dist=q('#dist'),date=q('#date'),err=q('#dur-err'),banner=q('#banner'),live=q('#live'),save=q('#save'),
 reduce=matchMedia('(prefers-reduced-motion:reduce)').matches,prm=new URLSearchParams(location.search),plan=prm.has('plan');
function play(el){if(reduce)return;el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1600)}
function type(){return q('input[name=type]:checked').value}
function level(){return +q('input[name=int]:checked').value}
function valid(){var v=dur.value.trim(),n=+v;return/^\\d+$/.test(v)&&n>=1&&n<=600}
function sum(){var k=type(),ok=valid(),dv=dist.value.trim();
 q('#s-dur').textContent=ok?+dur.value:'\\u2013';
 q('#s-distc').hidden=!(T[k].d&&dv);q('#s-dist').textContent=dv;
 q('#s-int').textContent=L[level()][0];q('#s-int').hidden=!T[k].i;
 qa('.quick .lgc').forEach(function(b){b.setAttribute('aria-pressed',ok&&+b.dataset.v===+dur.value?'true':'false')})}
function check(){var ok=valid();dur.setAttribute('aria-invalid',ok?'false':'true');err.hidden=ok;banner.hidden=ok;return ok}
function setType(user){var k=type();root.dataset.type=k;
 qa('.hs').forEach(function(h){h.classList.toggle('on',h.dataset.type===k)});
 q('#lgname').textContent=T[k].n;
 var w=q('#distwrap');w.classList.toggle('off',!T[k].d);w.firstElementChild.inert=!T[k].d;
 var iw=q('#intwrap');iw.classList.toggle('off',!T[k].i);iw.firstElementChild.inert=!T[k].i;root.dataset.int=T[k].i?'1':'0';
 q('#notes').placeholder=T[k].p;
 sum();if(user)play(q('.hs.on'))}
var cur=2;
function put(parent,el,ms){parent.appendChild(el);setTimeout(function(){el.remove()},ms)}
function zap(a,b){
 if(reduce||a===b)return;
 var tr=q('.eff-track'),arc=q('.arc',tr),burst=q('.burst',tr),box=tr.getBoundingClientRect(),stops=qa('.stop',tr),y=box.height/2,
  mid=function(i){var r=stops[i-1].getBoundingClientRect();return r.left-box.left+r.width/2},x1=mid(a),x2=mid(b);
 for(var k=0;k<b;k++){
  var steps=Math.max(8,Math.round(Math.abs(x2-x1)/12)),d='';
  for(var i=0;i<=steps;i++){var x=x1+(x2-x1)*i/steps,j=(i===0||i===steps)?0:(Math.random()-.5)*box.height*.58;d+=(i?'L':'M')+x.toFixed(1)+' '+(y+j).toFixed(1)}
  ['glow','core'].forEach(function(c){var p=document.createElementNS('http://www.w3.org/2000/svg','path');
   p.setAttribute('d',d);p.setAttribute('pathLength','1');p.setAttribute('class','bz '+c);p.style.animationDelay=(k*70)+'ms';put(arc,p,900)})}
 var n=4+b*3,ring=document.createElement('i');ring.className='shock';ring.style.cssText='left:'+x2+'px;top:'+y+'px';put(burst,ring,700);
 for(var s=0;s<n;s++){var e=document.createElement('i');e.className='sp';
  e.style.cssText='left:'+x2+'px;top:'+y+'px;--a:'+Math.round(s*360/n+Math.random()*24)+'deg;--d:'+Math.round(24+Math.random()*(12+b*9))+'px';put(burst,e,700)}
 root.classList.remove('zap');void root.offsetWidth;root.classList.add('zap');clearTimeout(root._z);root._z=setTimeout(function(){root.classList.remove('zap')},800)}
function setLevel(user){var n=level(),was=cur;cur=n;root.dataset.level=n;q('#eff-desc').innerHTML='<b>'+L[n][0]+'.</b> '+L[n][1];sum();if(user)zap(was,n)}
function bump(d){var n=parseInt(dur.value,10)||0;dur.value=Math.min(600,Math.max(1,n+d));check();sum()}
function syncDay(){qa('.when-chips .lgc').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.date===date.value?'true':'false')})}
function done(go){root.dataset.state='saved';save.disabled=true;
 q('#savelabel').textContent=plan?'Planned':'Saved';
 q('#wkcap').innerHTML='Week cleared. <b>6 of 6</b> sessions this week.';
 live.textContent=plan?'Session planned.':T[type()].n+' saved. Week cleared, 6 of 6 sessions.';
 play(q('.hs.on'));
 if(go)setTimeout(function(){location.href=plan?'activities.html':'streak.html'},reduce?500:1800)}
form.addEventListener('change',function(e){
 if(e.target.name==='type')setType(true);else if(e.target.name==='int')setLevel(true);else if(e.target===date)syncDay()});
form.addEventListener('input',function(e){if(e.target===dur){check();sum()}else if(e.target===dist)sum()});
form.addEventListener('click',function(e){
 var s=e.target.closest('[data-step]');if(s){bump(+s.dataset.step);return}
 var k=e.target.closest('.quick .lgc');if(k){dur.value=k.dataset.v;check();sum();return}
 var c=e.target.closest('.when-chips .lgc');if(c){date.value=c.dataset.date;syncDay()}});
form.addEventListener('submit',function(e){e.preventDefault();if(!check()){dur.focus();return}done(!prm.has('stay'))});
if(plan){root.dataset.mode='plan';q('#pt').textContent='Plan a session';q('#ps').textContent='Pick a day and what you will do';
 date.value='2026-11-30';q('#savelabel').textContent='Save plan'}
var pt=prm.get('type'),pl=prm.get('level');
if(pt&&T[pt])q('input[name=type][value='+pt+']').checked=true;
if(pl&&L[pl])q('input[name=int][value="'+pl+'"]').checked=true;
if(prm.get('dur'))dur.value=prm.get('dur');
setType(false);setLevel(false);check();syncDay();
if(root.dataset.state==='saved')done(false);
})();
</script>"""


def script():
    types = {t[0]: {"n": t[1], "d": FIELDS[t[0]][0], "i": FIELDS[t[0]][1], "p": FIELDS[t[0]][2]} for t in LOG_TYPES}
    levels = {n: [name, text] for n, (name, text) in LEVELS.items()}
    return JS.replace("__TYPES__", json.dumps(types)).replace("__LEVELS__", json.dumps(levels))


def page(h, error=False, saved=False):
    dur = 900 if error else 42
    state = ' data-state="saved"' if saved else ""
    invalid = ' aria-invalid="true"' if error else ""
    hidden = "" if error else " hidden"
    quick = "".join(f'<button type="button" class="lgc" data-v="{m}" aria-pressed="false">{m}</button>' for m in (15, 30, 45, 60))
    body = f"""{GLYPHS}<main class="page" id="main"><div class="lg" data-level="2" data-int="1" data-type="run" data-mode="log"{state}>
<header class="lg-head"><div><h1 id="pt">Log activity</h1><p id="ps">Sunday 29 November</p></div>
<a class="lg-x" href="activities.html" aria-label="Close">{glyph("x")}</a></header>
<div class="banner bad" role="alert" id="banner"{hidden}>{glyph("alert")}<div>One thing to fix before saving: the duration.</div></div>
<form class="lg-form" id="lgform" novalidate>
<div class="lg-left">
<section class="lg-hero hero on-ink" aria-label="Preview">{stage()}
<div class="lg-id"><h2 class="lg-name" id="lgname" aria-live="polite">Running</h2>
<div class="lg-sum"><span><b id="s-dur">{dur}</b> min</span><span id="s-distc"><b id="s-dist">6.2</b> km</span><span class="lvw" id="s-int">Moderate</span></div></div>
{week_strip(saved)}<p class="lg-plan-cap">It will show up in Up next on the Activities screen.</p></section>
<fieldset class="lg-types"><legend>Type</legend><div class="tiles">{tiles()}</div></fieldset>
</div>
<section class="card lg-card" aria-label="Details">
<div class="field when-field"><span class="lab" id="whenl">When</span><div class="when-chips" role="group" aria-labelledby="whenl">
<button type="button" class="lgc" data-date="2026-11-29" aria-pressed="true">Today</button><button type="button" class="lgc" data-date="2026-11-28" aria-pressed="false">Yesterday</button></div></div>
<div class="two"><div class="field"><label for="date">Date</label><input class="input" id="date" type="date" value="2026-11-29"></div>
<div class="field"><label for="time">Start time <span class="muted small">optional</span></label><input class="input" id="time" type="time" value="18:30"></div></div>
<div class="field"><label for="dur">Duration</label>
<div class="stepper"><button type="button" class="btn line step" data-step="-5" aria-label="5 minutes less">{glyph("minus")}</button>
<div class="withunit"><input class="input num dur-in" id="dur" inputmode="numeric" autocomplete="off" value="{dur}" aria-describedby="dur-err"{invalid}><span class="unit" aria-hidden="true">min</span></div>
<button type="button" class="btn line step" data-step="5" aria-label="5 minutes more">{glyph("plus")}</button></div>
<div class="quick" role="group" aria-label="Quick durations">{quick}</div>
<span class="err" id="dur-err"{hidden}>{glyph("alert")}Enter a duration between 1 and 600 minutes.</span></div>
<div class="collapse" id="distwrap"><div><div class="field"><label for="dist">Distance <span class="muted small">optional</span></label>
<div class="withunit"><input class="input num dist-in" id="dist" inputmode="decimal" autocomplete="off" value="6.2"><span class="unit" aria-hidden="true">km</span></div></div></div></div>
<div class="collapse" id="intwrap"><div>{effort()}</div></div>
<div class="field"><label for="notes">Notes <span class="muted small">optional</span></label><textarea class="input" id="notes" rows="2" placeholder="How did it feel?"></textarea></div>
<div class="lg-actions"><button type="submit" class="btn go block" id="save">{glyph("check")}<span id="savelabel">{"Saved" if saved else "Save activity"}</span></button></div>
</section></form>
<p class="sr" role="status" aria-live="polite" id="live"></p></div></main>"""
    head = '<link rel="stylesheet" href="log.css"><style>' + FX_CSS + "</style>"
    return h.shell("Log activity", "activities", body, tabbar=False, head=head, script=script())


def make_pages(h):
    return {"log": page(h), "log-error": page(h, error=True), "log-saved": page(h, saved=True)}
