"""Goals screen mockups: the list (closest to clearing, goal cards, paused) and its empty state.
Pages are built by build.py through make_pages(). Art comes from stickers.py; the story matches Activities: today is Sunday 29 November."""
import activities_screen as A
import goals_screen as G
import stickers as S

ART = {t[0]: t for t in S.TYPES + S.HABITS}

GLYPHS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="a-more" viewBox="0 0 24 24"><path d="M5.5 12h.01M12 12h.01M18.5 12h.01" stroke-width="4"/></symbol>
<symbol id="a-pause" viewBox="0 0 24 24"><path d="M9 6v12M15 6v12" stroke-width="3.6"/></symbol>
<symbol id="a-play" viewBox="0 0 24 24"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor" fill-opacity=".25"/></symbol>
<symbol id="a-edit" viewBox="0 0 24 24"><path d="m5 19 .9-4L16 4.9a2 2 0 0 1 2.8 0l.3.3a2 2 0 0 1 0 2.8L9 18.1z"/><path d="m14 7 3 3"/></symbol>
<symbol id="a-bin" viewBox="0 0 24 24"><path d="M5 7h14M10 7V5h4v2M7 7l.8 11.2a1.5 1.5 0 0 0 1.5 1.3h5.4a1.5 1.5 0 0 0 1.5-1.3L17 7"/></symbol>
<symbol id="a-cup" viewBox="0 0 24 24"><path d="M8 4h8v6a4 4 0 0 1-8 0zM8 6H5v1.5A3 3 0 0 0 8 10.5M16 6h3v1.5a3 3 0 0 1-3 3M12 14v3.5M8.5 20h7"/></symbol>
</defs></svg>"""

# (id, name, art key, value, target, unit text, period text, when text, status, status text, cta label, cta href)
GOALS = [
    dict(id="g1", name="Yoga twice a week", art="yog", cur="1", tgt="2", unit="sessions", pct=50, state="risk",
         chip="Last day · 1 session to go", when="This week · ends tonight", cta="Log yoga", href="log.html?type=yoga"),
    dict(id="g2", name="Run 20 km in November", art="run", cur="15.1", tgt="20", unit="km", pct=76, state="risk",
         chip="4.9 km to go", when="Until Mon 30 Nov · 2 days left", cta="Log a run", href="log.html?type=running"),
    dict(id="g3", name="Drink water 25 days in December", art="water", cur="0", tgt="25", unit="days", pct=0, state="soon",
         chip="Starts Tue 1 Dec", when="1 to 31 Dec · 31 days", cta="Open habit", href="habits.html"),
    dict(id="g4", name="Be active 150 minutes a week", art="any", cur="214", tgt="150", unit="min", pct=100, state="done",
         chip="Reached", when="This week · cleared on Saturday", cta="Log more", href="log.html"),
]
FOCUS = dict(name="Read 5 days a week", art="read", cur="4", tgt="5", unit="days", pct=80,
             text="One more tick clears your week.", chip="Ends tonight", cta="Tick Read today", href="habits.html")
PAUSED = [dict(id="g5", name="Cycle 100 km a month", art="cyc", cur="31", tgt="100", unit="km", pct=31, when="Paused on 12 Nov")]


def art(key, tilt=0):
    if key == "any":
        svg = G.any_art()
    else:
        t = ART[key]
        svg = S.sticker(t[2](t[3]), key, S.FX[key])
    return svg.replace('class="stk ', f'style="--tilt:{tilt}deg" class="stk ', 1)


def glyph(name):
    return A.glyph(name)


def ring(pct, key, big=False, tilt=-4):
    r = 40
    return (f'<div class="rg{" big" if big else ""}" style="--v:{pct}"><svg viewBox="0 0 88 88" aria-hidden="true" focusable="false">'
            f'<circle class="rt" cx="44" cy="44" r="{r}" pathLength="100"/><circle class="rf" cx="44" cy="44" r="{r}" pathLength="100"/></svg>'
            f'<span class="rs">{art(key, tilt)}</span></div>')


def menu(name, paused=False):
    act = (f'<a href="goal-new.html">{glyph("play")}Resume</a>' if paused else f'<a href="goal-new.html">{glyph("pause")}Pause</a>')
    return (f'<details class="mn"><summary class="ibtn" aria-label="Options for {name}">{glyph("more")}</summary>'
            f'<div class="mn-pop" role="menu"><a href="goal-new.html" role="menuitem">{glyph("edit")}Edit</a>'
            f'{act.replace("<a ", "<a role=menuitem ")}<a class="del" href="#" role="menuitem">{glyph("bin")}Delete</a></div></details>')


def card(g):
    reached = g["state"] == "done"
    chip = (f'<span class="chip st-done">{glyph("cup")}{g["chip"]}</span>' if reached
            else f'<span class="chip st-{g["state"]}">{g["chip"]}</span>')
    pct = "" if g["state"] == "soon" else f'<b class="pct num">{g["pct"]}%</b>'
    return (f'<article class="gc fx {g["state"]}" data-id="{g["id"]}" aria-label="{g["name"]}">'
            f'<div class="gc-ring">{ring(g["pct"], g["art"])}{pct}</div>'
            f'<div class="gc-main"><h3>{g["name"]}</h3>'
            f'<p class="gc-num num"><b>{g["cur"]}</b> / {g["tgt"]} {g["unit"]}</p>{chip}'
            f'<p class="muted small gc-when">{g["when"]}</p></div>'
            f'{menu(g["name"])}'
            f'<a class="btn line sm gc-cta" href="{g["href"]}">{glyph("plus") if g["art"] != "water" else ""}{g["cta"]}</a></article>')


def focus():
    f = FOCUS
    return (f'<section class="lane on-ink focus fx" aria-labelledby="fc">{ring(f["pct"], f["art"], big=True)}'
            f'<div class="fc-main"><span class="kick">Closest to clearing</span><h2 id="fc">{f["name"]}</h2>'
            f'<p><b class="num">{f["cur"]} of {f["tgt"]}</b> {f["unit"]}. {f["text"]}</p>'
            f'<div class="fc-chips"><span class="num">{f["pct"]}%</span><span>{f["chip"]}</span></div></div>'
            f'<a class="btn fc-cta" href="{f["href"]}">{glyph("check")}{f["cta"]}</a></section>')


def paused():
    rows = "".join(
        f'<article class="gc paused fx" data-id="{g["id"]}" aria-label="{g["name"]}"><div class="gc-ring">{ring(g["pct"], g["art"])}</div>'
        f'<div class="gc-main"><h3>{g["name"]}</h3><p class="gc-num num"><b>{g["cur"]}</b> / {g["tgt"]} {g["unit"]}</p>'
        f'<p class="muted small gc-when">{g["when"]}</p></div>{menu(g["name"], True)}'
        f'<a class="btn line sm gc-cta" href="goal-new.html">{glyph("play")}Resume</a></article>' for g in PAUSED)
    return (f'<details class="pz"><summary>Paused ({len(PAUSED)})<span class="chv" aria-hidden="true">{glyph("chev")}</span></summary>'
            f'<div class="gc-grid">{rows}</div></details>')


def head(sub, button=True):
    page = S.sticker(S.art_goal(), "goal", S.FX["goal"])
    new = f'<a class="btn sm" href="goal-new.html">{glyph("plus")}New goal</a>' if button else ""
    return (f'<div class="gh"><span class="fx ph-art" id="hart">{page}</span><div class="gh-t"><h1>Goals</h1><p class="num">{sub}</p></div>{new}</div>')


CSS = """
main.page{grid-template-columns:minmax(0,1fr)}
.gh{display:flex;align-items:center;gap:.9rem;padding:.2rem 0}
.gh-t{min-width:0;flex:1}
.gh .stk{width:56px;height:56px;--tilt:-6deg}
.gh h1{margin:0}
.gh p{color:var(--muted-foreground);margin-top:.15rem;text-wrap:balance}
.gh .btn{flex:none}
@media (min-width:760px){.gh{gap:1.1rem}.gh .stk{width:76px;height:76px}}

/* ring around a sticker */
.rg{--s:72px;--c:var(--go);--t:var(--border);position:relative;width:var(--s);height:var(--s);flex:none;display:grid;place-items:center}
.rg>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;transform:rotate(-90deg)}
.rg circle{fill:none;stroke-width:8;stroke-linecap:round}
.rg .rt{stroke:var(--t)}
.rg .rf{stroke:var(--c);stroke-dasharray:var(--v) 100;animation:ring-in .9s var(--ease) both}
.rg .rs{width:62%;height:62%;display:grid;place-items:center}
.rg .stk{width:100%;height:100%}
.rg.big{--s:136px;--c:var(--volt);--t:rgba(255,255,255,.16)}
.rg.big .rf{filter:drop-shadow(0 0 6px rgba(216,244,90,.55))}
@keyframes ring-in{from{stroke-dasharray:0 100}}

/* closest to clearing */
.focus{display:grid;grid-template-columns:auto minmax(0,1fr);gap:.9rem 1.2rem;align-items:center;padding:1.1rem}
.focus .kick{display:inline-block;font:800 .75rem var(--font-ui);letter-spacing:.08em;text-transform:uppercase;color:var(--volt)}
.focus h2{font-size:1.375rem;margin:.25rem 0 0;margin-right:0;overflow-wrap:anywhere}
.focus p{margin:.35rem 0 0;color:var(--on-brand-muted);text-wrap:pretty}
.focus p b{color:#fff;font-family:var(--font-display)}
.fc-chips{display:flex;flex-wrap:wrap;gap:.4rem;margin-top:.7rem}
.fc-chips span{border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.1);border-radius:999px;padding:.2rem .7rem;font-weight:700;font-size:.8125rem;color:#DDEBE2}
.fc-cta{grid-column:1/-1;width:100%}
.focus .rg.big{--s:88px}
@media (min-width:760px){.focus{grid-template-columns:auto minmax(0,1fr) auto;padding:1.3rem 1.5rem;gap:1.4rem}.focus .rg.big{--s:128px}.fc-cta{grid-column:auto;width:auto}.focus h2{font-size:1.625rem}}

/* the grid of goals */
.gc-grid,.gl{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(min(100%,21.5rem),1fr))}
.gc{--c:var(--go);display:grid;grid-template-columns:auto minmax(0,1fr) auto;grid-template-areas:"ring main more" "cta cta cta";gap:.8rem .9rem;align-items:start;
  background:var(--card);border:2px solid var(--border);border-radius:var(--r-lg);padding:1rem 1rem 1.05rem;position:relative;min-width:0}
.gc-ring{grid-area:ring;position:relative;padding-bottom:.55rem}
.gc-main{grid-area:main;min-width:0;display:grid;gap:.3rem;justify-items:start}
.gc h3{font:800 1.0625rem/1.2 var(--font-display);letter-spacing:-.015em;margin:0;overflow-wrap:anywhere;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.gc-num{margin:0;color:var(--muted-foreground);font-weight:600}
.gc-num b{font:800 1.5rem var(--font-display);color:var(--foreground);letter-spacing:-.02em}
.gc-when{margin:0}
.gc-cta{grid-area:cta;width:100%}
.gc .mn{grid-area:more}
.pct{position:absolute;left:50%;bottom:0;translate:-50% 0;background:var(--foreground);color:var(--background);border-radius:999px;padding:.05rem .5rem;font:800 .75rem var(--font-display);box-shadow:0 2px 0 rgba(0,0,0,.2)}
.chip{max-width:100%;overflow-wrap:anywhere}
.st-risk{background:var(--warm-soft);color:var(--warm-soft-text)}
.st-soon{background:var(--muted);color:var(--muted-foreground)}
.st-done{background:var(--sun);color:var(--sun-foreground)}
.st-done .g{width:15px;height:15px}
.gc.risk{--c:var(--ember)}
.gc.risk .rf{stroke:var(--ember)}
.gc.soon .rt{stroke-dasharray:3 6}
.gc.done{background:color-mix(in srgb,var(--go) 7%,var(--card));border-color:color-mix(in srgb,var(--go) 35%,var(--border))}
.gc.done .rf{stroke:var(--go)}
.gc.paused{background:var(--muted);border-style:dashed}
.gc.paused .rg{filter:grayscale(.7);opacity:.75}
.gc:hover{border-color:color-mix(in srgb,var(--foreground) 35%,var(--border))}
@media (min-width:760px){.gc{padding:1.15rem 1.15rem 1.2rem}.gc .rg{--s:80px}}

/* card menu: native details, no script needed to open it */
.mn{position:relative}
.mn summary{list-style:none;cursor:pointer}
.mn summary::-webkit-details-marker{display:none}
.ibtn{display:grid;place-items:center;width:44px;height:44px;margin:-.4rem -.4rem 0 0;border-radius:14px;color:var(--muted-foreground);background:none;border:0}
.ibtn:hover,.mn[open] .ibtn{background:var(--muted);color:var(--foreground)}
.ibtn:focus-visible{outline:3px solid var(--ring);outline-offset:2px}
.mn-pop{position:absolute;right:0;top:calc(100% - .2rem);z-index:5;min-width:10.5rem;background:var(--popover);border:2px solid var(--border);border-radius:16px;padding:.3rem;
  box-shadow:0 12px 28px -10px rgba(15,61,46,.4);display:grid;animation:pop .16s var(--ease) both;transform-origin:top right}
.mn-pop a{display:flex;align-items:center;gap:.6rem;min-height:44px;padding:0 .75rem;border-radius:11px;font-weight:700;color:var(--foreground);text-decoration:none}
.mn-pop a:hover{background:var(--muted)}
.mn-pop a.del{color:var(--destructive)}
@keyframes pop{from{opacity:0;scale:.94}}

/* paused */
.pz summary{display:inline-flex;align-items:center;gap:.4rem;min-height:44px;padding:0 .4rem;font-weight:800;cursor:pointer;list-style:none;color:var(--muted-foreground)}
.pz summary::-webkit-details-marker{display:none}
.pz summary:hover{color:var(--foreground)}
.pz .chv .g{transition:rotate .2s var(--ease)}
.pz[open] .chv .g{rotate:90deg}
.pz .gc-grid{margin-top:.4rem}

/* empty state */
.start{display:grid;gap:1rem}
.start h2{margin:0}
.presets{display:grid;gap:.7rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr))}
.pre{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.8rem;align-items:center;padding:.8rem .9rem;border:2px solid var(--border);border-radius:20px;background:var(--control);
  box-shadow:0 4px 0 var(--control-edge);color:var(--foreground);text-decoration:none;transition:transform .15s var(--ease),box-shadow .15s var(--ease)}
.pre:hover{transform:translateY(-2px);box-shadow:0 6px 0 var(--control-edge)}
.pre:active{transform:translateY(3px);box-shadow:0 1px 0 var(--control-edge)}
.pre .stk{width:48px;height:48px}
.pre b{display:block;font:800 1rem/1.2 var(--font-display);letter-spacing:-.015em}
.pre small{display:block;color:var(--muted-foreground);font-weight:600;margin-top:.15rem}
.empty-line{display:flex;gap:.4rem;flex-wrap:wrap}

@media (prefers-reduced-motion:reduce){.rg .rf,.mn-pop{animation:none}.pre,.pz .chv .g{transition:none}}
"""

JS = """<script>
(function(){
var qa=function(s){return[].slice.call(document.querySelectorAll(s))};
function play(el){el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1700)}
window.addEventListener('load',function(){play(document.getElementById('hart'));qa('.gc.done,.focus').forEach(function(c){setTimeout(function(){play(c)},500)})});
document.addEventListener('click',function(e){qa('.mn[open]').forEach(function(m){if(!m.contains(e.target))m.removeAttribute('open')})});
document.addEventListener('keydown',function(e){if(e.key==='Escape')qa('.mn[open]').forEach(function(m){m.removeAttribute('open');m.querySelector('summary').focus()})});
qa('.mn').forEach(function(m){m.addEventListener('toggle',function(){if(m.open)qa('.mn[open]').forEach(function(o){if(o!==m)o.removeAttribute('open')})})});
qa('.pre').forEach(function(p){p.addEventListener('mouseenter',function(){play(p)})});
})();
</script>"""


def page_head():
    return '<link rel="stylesheet" href="activities.css"><style>' + A.FX_CSS + CSS + "</style>"


def goals_page(h):
    body = (f'{A.GLYPHS}{GLYPHS}<main class="page" id="main">{head("1 reached · 3 in progress · 1 starting soon")}{focus()}'
            f'<section aria-label="Your goals"><div class="gl">{"".join(card(g) for g in GOALS)}</div></section>{paused()}</main>')
    return h.shell("Goals", "goals", body, head=page_head(), script=JS)


def empty_page(h):
    presets = [("any", "Move 150 minutes a week", "Any activity · every week", 0),
               ("run", "Run 20 km a month", "Running · every month", -4),
               ("read", "Read 5 days a week", "Reading habit · every week", 3)]
    tiles = "".join(f'<a class="pre fx" href="goal-new.html?preset={i}">{art(k, tilt)}<span><b>{name}</b><small>{sub}</small></span>{glyph("chev")}</a>'
                    for i, (k, name, sub, tilt) in enumerate(presets))
    body = (f'{A.GLYPHS}{GLYPHS}<main class="page" id="main">{head("Pick a number to chase and we will keep score.")}'
            f'<section class="card start" aria-labelledby="eh"><h2 id="eh">Start with one of these</h2><p class="muted">Tap one to open it in the goal builder, then change anything you like.</p>'
            f'<div class="presets">{tiles}</div><div class="empty-line"><a class="btn line" href="goal-new.html">Build your own</a></div></section></main>')
    return h.shell("Goals", "goals", body, head=page_head(), script=JS)


def make_pages(h):
    return {"goals": goals_page(h), "goals-empty": empty_page(h)}
