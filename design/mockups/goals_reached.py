"""Goals reached mockup: the takeover shown after a log pushes one or more goals over their target.
Pages are built by build.py through make_pages(). Same dark stage and sticker set as Goal created."""
import goals_page as GP
import goals_screen as G
import stickers as S

GOLD, GOLD_DEEP = "#FFC23D", "#E39A12"
CHECK = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" pathLength="1"/></svg>'
CLOSE = ('<a class="close" href="goals.html" aria-label="Close"><svg class="i" viewBox="0 0 24 24" aria-hidden="true">'
         '<path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg></a>')

# name, sticker key, progress before the log, value, target, unit, resets text
GOALS = [
    ("Run 20 km in November", "run", 76, "20.2", "20", "km", "Done for good"),
    ("Move 300 minutes a week", "any", 85, "305", "300", "min", "Starts over Monday"),
    ("Run 3 times a week", "run", 67, "3", "3", "sessions", "Starts over Monday"),
    ("Run a half marathon distance before the end of the year, whatever the weather brings", "run", 91, "21.4", "21.1", "km", "Done for good"),
    ("Cover 1,000 km this year", "cyc", 99, "1,000.4", "1,000", "km", "Done for good"),
    ("Log 100 sessions in 2026", "any", 99, "100", "100", "sessions", "Done for good"),
]


def art_trophy():
    bowl = "M25 16H71V40Q71 62 48 62Q25 62 25 40Z"
    return [
        S.line("M28 26H22Q16 26 16 33Q16 46 31 50", GOLD_DEEP, 5.5),
        S.line("M68 26H74Q80 26 80 33Q80 46 65 50", GOLD_DEEP, 5.5),
        S.fill("M42 60H54V73H42Z", GOLD_DEEP),
        S.fill("M30 72H66Q70 72 70 76V81Q70 85 66 85H30Q26 85 26 81V76Q26 72 30 72Z", "#15803D"),
        S.detail("M38 78.5H58", S.CREAM, 2.8),
        S.fill(bowl, GOLD),
        S.fill("M22 11H74Q77 11 77 14V18Q77 21 74 21H22Q19 21 19 18V14Q19 11 22 11Z", "#FFD35E"),
        S.detail("M32 27Q31 38 36 48", "#fff", 3.4, .7),
        S.fill(S.star(52, 37, 12), S.VOLT, 2.6),
    ]


def trophy():
    return S.sticker(art_trophy(), "trophy")


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;")


def ticket(i, g):
    name, art, before, value, target, unit, resets = g
    ring = ('<svg viewBox="0 0 88 88" aria-hidden="true" focusable="false"><circle class="rt" cx="44" cy="44" r="40" pathLength="100"/>'
            '<circle class="rf" cx="44" cy="44" r="40" pathLength="100"/></svg>')
    return (f'<li class="gr-tk" style="--from:{before}"><div class="gr-in">'
            f'<div class="gr-art">{ring}<span class="gr-stk">{GP.art(art)}</span><i class="gr-ok">{CHECK}</i></div>'
            f'<div class="gr-main"><h3>{esc(name)}</h3>'
            f'<p class="gr-res"><b class="num">{value}</b> of {target} {unit}</p>'
            f'<p class="gr-next">{resets}</p></div></div></li>')


def headline(n):
    lines = (("Goal" if n == 1 else f"{n} goals"), "cleared!")
    k = 0
    out = ""
    for w, cls in zip(lines, ("", " go")):
        letters = ""
        for ch in w:
            letters += f'<span class="l" style="--k:{k}">{"&nbsp;" if ch == " " else ch}</span>'
            k += 1
        out += f'<span class="w{cls}">{letters}</span>'
    return out, f"{n} goals cleared" if n > 1 else "Goal cleared"


COPY = {
    1: [("You rocked it.", "Your {what} took it over the line."), ("Boom. Done.", "That {what} was the push it needed."),
        ("Look at you go.", "Your {what} closed it out.")],
    2: [("You rocked it.", "Your {what} took both over the line."), ("Double trouble.", "One {what}, two goals gone."),
        ("Two for one.", "That {what} cleared both.")],
    3: [("What a session.", "Your {what} took all {n} over the line."), ("You rocked it.", "That {what} cleared all {n} goals."),
        ("Absolute machine.", "One {what}, {n} goals gone.")],
}


def copy_for(n, what):
    return [(a, b.format(what=f"<b>{what}</b>", n=n)) for a, b in COPY[min(n, 3)]]


CSS = """
.stage{overflow:clip;
  background:radial-gradient(70% 36% at 50% 22%,rgba(255,194,61,.26) 0%,rgba(255,194,61,0) 70%) fixed,radial-gradient(90% 50% at 100% 0%,rgba(61,168,118,.4) 0%,rgba(61,168,118,0) 60%) fixed,
    linear-gradient(180deg,#145238 0%,#0B2E22 55%,#071E16 100%) fixed}
.col{width:min(100%,480px);position:relative}
.top{gap:1rem}

.gr-rays{position:absolute;left:50%;top:210px;width:190vmax;height:190vmax;translate:-50% -50%;z-index:-1;pointer-events:none;
  background:repeating-conic-gradient(rgba(255,194,61,.2) 0 6deg,transparent 6deg 12deg);
  -webkit-mask:radial-gradient(circle,#000 0,rgba(0,0,0,.55) 8%,transparent 21%);mask:radial-gradient(circle,#000 0,rgba(0,0,0,.55) 8%,transparent 21%);
  animation:gr-rays .9s var(--ease) .25s both,gr-spin 40s linear .25s infinite}
.gr-flash{position:absolute;left:0;right:0;top:0;height:460px;z-index:5;pointer-events:none;opacity:0;
  background:radial-gradient(60% 42% at 50% 210px,rgba(255,244,200,.85),rgba(255,194,61,.35) 50%,transparent 80%);animation:gr-flash .55s ease-out .32s both}

.gr-hero{display:grid;justify-items:center;margin-top:.4rem;text-align:center}
.gr-medal{position:relative;width:min(36vw,140px);aspect-ratio:1;display:grid;place-items:center}
.gr-glow{position:absolute;inset:-22%;border-radius:50%;background:radial-gradient(circle,rgba(255,194,61,.5),rgba(255,194,61,0) 66%)}
.gr-pulse{position:absolute;inset:6%;border-radius:50%;border:3px solid var(--sun);opacity:0;animation:gr-pulse 1.1s ease-out .4s both}
.gr-pulse+.gr-pulse{animation-delay:.62s}
.gr-trophy{position:relative;width:100%;height:100%;rotate:-5deg;animation:gr-trophy .8s var(--spring) .08s both}
.gr-trophy .stk{display:block;width:100%;height:100%;overflow:visible;filter:drop-shadow(0 5px 0 rgba(0,0,0,.3)) drop-shadow(0 22px 20px rgba(0,0,0,.35))}

.gr-cf{position:absolute;left:50%;top:50%;width:0;height:0;pointer-events:none}
.gr-cf i{position:absolute;left:calc(var(--w)/-2);top:calc(var(--w)/-2);width:var(--w);height:var(--w);background:var(--c);translate:var(--x) var(--y);rotate:var(--rot);
  animation:gr-burst 1.7s cubic-bezier(.15,.7,.3,1) calc(.36s + var(--d)) both}
.gr-cf .sq{border-radius:3px}.gr-cf .dot{border-radius:50%}
.gr-cf .bar{height:calc(var(--w)*.38);top:calc(var(--w)*-.19);border-radius:99px}
.gr-cf .pl{clip-path:polygon(35% 0,65% 0,65% 35%,100% 35%,100% 65%,65% 65%,65% 100%,35% 100%,35% 65%,0 65%,0 35%,35% 35%)}
.gr-cf .st{clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)}

h1.gr-say{margin:1.2rem 0 0;display:grid;justify-items:center;font:800 clamp(2rem,11.2vw,3.25rem)/.98 var(--font-display);letter-spacing:-.03em;text-transform:uppercase;white-space:nowrap;position:relative;z-index:2;animation:gr-slam .75s cubic-bezier(.16,1,.3,1) .4s both}
.gr-say .w{display:block}
.gr-say .w:not(.go){text-shadow:0 .06em 0 rgba(0,0,0,.28)}
.gr-say .w.go{font-size:1.1em;color:var(--sun);rotate:-4deg;margin-top:.04em;text-shadow:0 .06em 0 var(--sun-edge),0 .14em .3em rgba(0,0,0,.35)}
.gr-say .l{display:inline-block}
.gr-lede{margin:1rem 0 0;max-width:28ch;color:var(--on-brand-muted);font-size:1.0625rem;line-height:1.45;text-wrap:balance;animation:gr-fade .6s var(--ease) 1s both}
.gr-lede>b{display:block;margin-bottom:.2rem;animation:gr-slam-s .65s cubic-bezier(.16,1,.3,1) .95s both;font:800 1.25rem/1.2 var(--font-display);letter-spacing:-.02em;color:var(--on-brand)}
.gr-lede span b{color:var(--on-brand);font-weight:700}

.gr-list{list-style:none;margin:0;padding:1.25rem 0 .5rem;display:grid;gap:.85rem;flex:1;align-content:start}
.gr-tk{--r:-1.2deg;position:relative;rotate:var(--r);scroll-margin-bottom:9rem;
  filter:drop-shadow(0 5px 0 #A9A596) drop-shadow(0 14px 12px rgba(0,0,0,.22));
  animation:gr-ticket .55s var(--spring) both}
.gr-tk::before{content:"";position:absolute;inset:0;z-index:-1;border-radius:20px;pointer-events:none;opacity:0;
  box-shadow:0 0 0 3px var(--sun),0 0 34px 8px rgba(255,194,61,.8);animation:gr-place 1.5s ease-out .28s both}
.seq .gr-tk:not(.on){display:none}
.gr-tk:nth-child(even){--r:1deg}
.gr-in{display:grid;grid-template-columns:5.25rem minmax(0,1fr);align-items:center;background:var(--on-brand);color:var(--brand-ink);border-radius:20px;
  -webkit-mask:radial-gradient(circle 8px at 5.25rem 0,#0000 97%,#000) top/100% 51% no-repeat,radial-gradient(circle 8px at 5.25rem 100%,#0000 97%,#000) bottom/100% 51% no-repeat;
  mask:radial-gradient(circle 8px at 5.25rem 0,#0000 97%,#000) top/100% 51% no-repeat,radial-gradient(circle 8px at 5.25rem 100%,#0000 97%,#000) bottom/100% 51% no-repeat}
.gr-art{position:relative;justify-self:center;width:62px;height:62px;display:grid;place-items:center;margin:.85rem 0}
.gr-art>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;transform:rotate(-90deg)}
.gr-art circle{fill:none;stroke-width:8;stroke-linecap:round}
.gr-art .rt{stroke:var(--border)}
.gr-art .rf{stroke:var(--go);stroke-dasharray:100 100;animation:gr-ring .5s var(--ease) .3s both}
.gr-stk{width:62%;height:62%;display:grid;place-items:center}
.gr-stk .stk{display:block;width:100%;height:100%;overflow:visible;rotate:-4deg;filter:drop-shadow(0 2px 0 rgba(15,61,46,.26))}
.gr-ok{position:absolute;right:-7px;bottom:-5px;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:var(--sun);color:var(--sun-foreground);
  box-shadow:0 2px 0 var(--sun-edge),0 0 0 2.5px var(--on-brand);animation:gr-stamp .4s var(--spring) .55s both}
.gr-ok .i{width:15px;height:15px;stroke-width:3.4}
.gr-ok path{stroke-dasharray:1;stroke-dashoffset:0;animation:gr-draw .3s cubic-bezier(.4,0,.2,1) .8s both}
.gr-main{min-width:0;padding:.85rem 1rem .85rem 1rem;border-left:2.5px dashed #D1CCBC;align-self:stretch;display:grid;align-content:center;gap:.2rem}
.gr-main h3{margin:0;font:800 1rem/1.2 var(--font-display);letter-spacing:-.015em;overflow-wrap:anywhere;
  display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}
.gr-res{margin:0;font-weight:600;color:#4F5F57;overflow-wrap:anywhere}
.gr-res b{font:800 1.25rem var(--font-display);letter-spacing:-.02em;color:var(--brand-ink)}
.gr-next{margin:0;font-weight:700;font-size:.8125rem;color:var(--muted-foreground)}

.gr-actions{position:sticky;bottom:0;z-index:6;margin:auto -1.25rem 0;padding:1.4rem 1.25rem max(1.25rem,env(safe-area-inset-bottom));
  animation:gr-fade .6s var(--ease) 1.2s both}
.gr-actions::before{content:"";position:absolute;inset:0 -48px;z-index:-1;pointer-events:none;background:linear-gradient(to bottom,rgba(7,30,22,0),#071E16 34%);
  -webkit-mask:linear-gradient(90deg,transparent,#000 48px,#000 calc(100% - 48px),transparent);mask:linear-gradient(90deg,transparent,#000 48px,#000 calc(100% - 48px),transparent)}
.gr-actions .btn{min-height:52px}
.gr-actions .btn.share{min-height:48px}

@keyframes gr-trophy{from{opacity:0;translate:0 -70px;scale:.45;rotate:-22deg}}
@keyframes gr-rays{from{opacity:0;scale:.2}to{opacity:1;scale:1}}
@keyframes gr-spin{to{rotate:360deg}}
@keyframes gr-flash{0%{opacity:0}18%{opacity:.7}100%{opacity:0}}
@keyframes gr-pulse{0%{opacity:.9;scale:1}100%{opacity:0;scale:1.9}}
@keyframes gr-burst{0%{opacity:0;translate:0 0;scale:.3;rotate:0deg}10%{opacity:1}
  55%{opacity:1;translate:var(--x) var(--y);scale:1;rotate:var(--rot)}
  100%{opacity:0;translate:var(--x) calc(var(--y) + 44px);scale:.8;rotate:calc(var(--rot)*1.5)}}
@keyframes gr-ticket{from{opacity:0;translate:0 -46px;rotate:-9deg;scale:.92}}
@keyframes gr-place{0%{opacity:0;scale:.97}18%{opacity:1;scale:1.01}100%{opacity:0;scale:1.05}}
@keyframes gr-ring{from{stroke-dasharray:var(--from) 100}}
@keyframes gr-slam{from{opacity:0;scale:3.6}30%{opacity:1}}
@keyframes gr-slam-s{from{opacity:0;scale:2.4}30%{opacity:1}}
@keyframes gr-stamp{0%{opacity:0;scale:2.2}55%{opacity:1;scale:.88}100%{scale:1}}
@keyframes gr-draw{from{stroke-dashoffset:1}}
@keyframes gr-fade{from{opacity:0;translate:0 8px}}

@media (min-width:760px){.gr-rays{top:230px}.gr-medal{width:148px}}
@media (max-height:700px){.gr-medal{width:120px}h1.gr-say{margin-top:1rem}.gr-list{padding-top:1rem}}
@media (prefers-reduced-motion:reduce){
  .gr-rays,.gr-flash,.gr-pulse,.gr-cf,.gr-trophy,.gr-say,.gr-lede,.gr-lede>b,.gr-tk,.gr-tk::before,.gr-art .rf,.gr-ok,.gr-ok path,.gr-actions{animation:none!important}
  .gr-cf,.gr-flash{display:none}
}
.still .gr-rays,.still .gr-flash,.still .gr-pulse,.still .gr-cf,.still .gr-trophy,.still .gr-say,.still .gr-lede,.still .gr-lede>b,.still .gr-tk,.still .gr-tk::before,.still .gr-art .rf,.still .gr-ok,.still .gr-ok path,.still .gr-actions{animation:none!important}
.still .gr-cf,.still .gr-flash{display:none}
"""


def page(goals, what="5.1 km run", date="Sunday 29 November"):
    n = len(goals)
    words, label = headline(n)
    plural = n != 1
    items = "".join(ticket(i, g) for i, g in enumerate(goals))
    lines = copy_for(n, what)
    data = "[" + ",".join('["' + a + '","' + b + '"]' for a, b in lines) + "]"
    body = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0B2E22"><title>{label} · WellTrack</title>
<script>var d=document.documentElement;d.dataset.theme="light";if(location.hash==="#still")d.classList.add("still");else if(!matchMedia("(prefers-reduced-motion:reduce)").matches)d.classList.add("seq")</script>
<link rel="stylesheet" href="globals.css"><link rel="stylesheet" href="stage.css"><style>{CSS}</style></head><body>
<main class="stage"><div class="gr-rays" aria-hidden="true"></div><div class="gr-flash" aria-hidden="true"></div><div class="col">
<header class="top"><span class="date">{date}</span>{CLOSE}</header>
<section class="gr-hero" aria-labelledby="t">
<div class="gr-medal" aria-hidden="true"><div class="gr-glow"></div><div class="gr-pulse"></div><div class="gr-pulse"></div>
<div class="gr-trophy">{trophy()}</div><div class="gr-cf">{G.burst()}</div></div>
<h1 class="gr-say" id="t" aria-label="{label}"><span aria-hidden="true" style="display:contents">{words}</span></h1>
<p class="gr-lede"><b id="cheer">{lines[0][0]}</b><span id="said">{lines[0][1]}</span></p></section>
<ol class="gr-list" aria-label="{"Goals" if plural else "Goal"} reached">{items}</ol>
<div class="gr-actions"><a class="btn block" id="go" href="goals.html">See my goals</a><a class="btn share block" href="goal-new.html">Set a new goal</a></div>
<p class="sr" role="status">{label}: {", ".join(esc(g[0]) for g in goals)}</p>
</div></main>
<script>
(function(){{
var L={data},m=new URLSearchParams(location.search).get('m'),i=m!==null?+m%L.length:Math.floor(Math.random()*L.length);
document.getElementById('cheer').textContent=L[i][0];document.getElementById('said').innerHTML=L[i][1];
document.getElementById('go').focus({{preventScroll:true}});
var tk=[].slice.call(document.querySelectorAll('.gr-tk')),k=0;
function next(){{
 if(k>=tk.length)return;
 var t=tk[k++],ok=t.querySelector('.gr-ok path'),moved=false;
 function go(){{if(moved)return;moved=true;setTimeout(next,350)}}
 t.classList.add('on');t.scrollIntoView({{block:'nearest',behavior:'smooth'}});
 ok.addEventListener('animationend',go,{{once:true}});setTimeout(go,1800)}}
if(d.classList.contains('seq'))setTimeout(next,1100);
}})();
</script></body></html>"""
    return body


def make_pages(h):
    return {"goal-reached": page(GOALS[:2]), "goal-reached-one": page(GOALS[:1]), "goal-reached-many": page(GOALS)}
