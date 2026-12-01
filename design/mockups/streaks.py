"""Streak and profile mockups. Pages are built by build.py through make_pages()."""

# One story across every page. A streak day is any habit tick or logged activity.
DEMO = dict(current=13, best=21, sessions=42, next_milestone=14, counted_by="Drink 8 glasses")

FLAME_PATH = ("M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5"
              "a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z")
CHECK = '<svg class="i" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg>'
FLAME_ICON = f'<svg class="i" viewBox="0 0 24 24"><path d="{FLAME_PATH}"/></svg>'
TROPHY = ('<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/>'
          '<path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>')
CLOSE = ('<button class="close" aria-label="Close"><svg class="i" viewBox="0 0 24 24" aria-hidden="true">'
         '<path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg></button>')

FLAME_ART = """<div class="flame{cls}" aria-hidden="true">
<svg viewBox="0 0 120 140" overflow="visible"><defs>
<linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB347"/><stop offset=".55" stop-color="#FF8A2E"/><stop offset="1" stop-color="#E5531A"/></linearGradient>
<linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE27A"/><stop offset="1" stop-color="#FFC23D"/></linearGradient>
<linearGradient id="g3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFBE6"/><stop offset="1" stop-color="#FFE9A8"/></linearGradient>
<radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF9A4D" stop-opacity=".75"/><stop offset="1" stop-color="#FF9A4D" stop-opacity="0"/></radialGradient></defs>
<ellipse class="glow" cx="60" cy="96" rx="64" ry="58" fill="url(#gl)"/>
<path class="tongue tl" fill="url(#g1)" d="M27 98C13 76 24 55 30 38c6 14 17 25 17 52z"/>
<path class="tongue tr" fill="url(#g1)" d="M94 98c13-23 3-44-4-64-6 15-17 27-16 56z"/>
<path class="body" fill="url(#g1)" d="M62 2C66 28 98 42 98 84c0 31-17 52-38 52S22 115 22 84c0-22 12-32 21-47 4 11 9 17 15 20-3-18-2-37 4-55z"/>
<path class="mid" fill="url(#g2)" d="M60 52c3 16 24 26 24 50 0 19-10 30-24 30S36 121 36 102c0-13 8-19 13-28 3 6 6 9 10 11-2-11-1-22 1-33z"/>
<path class="heart" fill="url(#g3)" d="M60 88c2 10 13 15 13 28 0 10-5 16-13 16s-13-6-13-16c0-7 4-10 7-15 2 3 3 5 6 6-1-6-1-12 0-19z"/>
<path class="wisp w1" fill="url(#g2)" d="M60 14c4 8 6 14 0 22-6-8-4-14 0-22z"/>
<path class="wisp w2" fill="url(#g2)" d="M60 14c4 8 6 14 0 22-6-8-4-14 0-22z"/>
</svg></div>"""
EMBERS = '<div class="embers" aria-hidden="true">' + "<i></i>" * 8 + "</div>"


def stage_page(title, body, *, script=""):
    """Full-screen takeover page: no sidebar, no tab bar. Always the dark stage."""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0B2E22"><title>{title} · WellTrack</title>
<script>document.documentElement.dataset.theme="light";if(location.hash==="#still")document.documentElement.classList.add("still")</script>
<link rel="stylesheet" href="globals.css"><link rel="stylesheet" href="stage.css"></head><body>
<main class="stage"><div class="col">
{body}
</div></main>{script}</body></html>"""


def bib(prev, cur, label, unit="DAY STREAK"):
    """Number bib. The last digit rolls from prev to cur; both share the tens digit."""
    tens = "" if cur < 10 else f'<span class="d">{cur // 10}</span>'
    return (f'<div class="bib" role="img" aria-label="{label}"><div class="brandline">WellTrack</div>'
            f'<div class="digits" aria-hidden="true">{tens}<span class="roll"><span>{prev % 10}</span><span>{cur % 10}</span></span></div>'
            f'<div class="unit" aria-hidden="true">{unit}</div></div>')


def week_lane(states, label):
    """states: 7 letters, c cleared, t today (flame), n quiet day. Quiet days are calm, not red."""
    names = "MTWTFSS"
    cells = ""
    for k, s in enumerate(states):
        inner = {"c": CHECK, "t": FLAME_ICON, "n": ""}[s]
        cls = {"c": "day", "t": "day today", "n": "day quiet"}[s]
        cells += f'<div class="{cls}" style="--k:{k}"><i>{inner}</i><span>{"Today" if s == "t" else names[k]}</span></div>'
    return f'<div class="lane" role="img" aria-label="{label}">{cells}</div>'


def milestone_bar(done, total, label, row_left="Next milestone", row_right=""):
    segs = "".join(f'<i style="--k:{k}"></i>' for k in range(done)) + "<i></i>" * (total - done)
    return (f'<div class="milestone"><div class="row"><span>{row_left}</span><span>{row_right}</span></div>'
            f'<div class="segs" style="--n:{total}" role="img" aria-label="{label}">{segs}</div></div>')


def fact(icon, text):
    return f'<span class="fact">{icon}{text}</span>'


def streak_extended(d=DEMO):
    cur, best, nxt = d["current"], d["best"], d["next_milestone"]
    body = f"""<header class="top"><span class="date">Sunday 29 November</span>{CLOSE}</header>
<section class="burst" aria-labelledby="t">{EMBERS}{FLAME_ART.format(cls="")}{bib(cur - 1, cur, f"{cur} day streak")}</section>
<div class="msg"><h1 id="t">Streak extended</h1>
<p><b>{d["counted_by"]}</b> counted for today. Tomorrow is hurdle {nxt}, two weeks in a row.</p></div>
{week_lane("cccccct", "This week: Monday to Saturday cleared, Sunday counted")}
{milestone_bar(cur, nxt, f"{cur} of {nxt} days toward the two-week milestone", row_right=f"<b>{nxt} days</b> · {nxt - cur} to go")}
<div class="facts">{fact(TROPHY, f"Best <b>{best}</b> days")}</div>
<div class="actions"><a class="btn block" href="dashboard.html">Keep going</a><button class="btn share">Share streak</button></div>"""
    return stage_page("Streak extended", body)


def make_pages(h):
    """h carries the helpers defined in build.py (shell, ico, minutes_chart, ...)."""
    return {
        "streak": streak_extended(),
    }
