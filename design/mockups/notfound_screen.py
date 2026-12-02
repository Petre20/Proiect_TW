"""Page not found mockups: the runner trips on a hurdle. Three states share one layout:
a logged-in typo with a "did you mean", a guest, and a missing record (a habit that does not exist).
Pages are built by build.py through make_pages(). Art is drawn with the stickers.py primitives."""
from math import cos, pi, sin

import stickers as S

EMBER, SUN, FOOT = "#FF9A4D", "#FFC23D", "#1D6A4E"


def art_hurdle():
    """A hurdle seen from the front: two posts with feet and a white bar that has coloured ends, like a track hurdle."""
    return [
        S.line("M24 78V42", "#FFFFFF", 7),
        S.line("M72 78V42", "#FFFFFF", 7),
        S.fill("M10 78H38Q42 78 42 82Q42 87 38 87H10Q6 87 6 82Q6 78 10 78Z", FOOT),
        S.fill("M58 78H86Q90 78 90 82Q90 87 86 87H58Q54 87 54 82Q54 78 58 78Z", FOOT),
        S.fill("M12 28H84Q90 28 90 34V42Q90 48 84 48H12Q6 48 6 42V34Q6 28 12 28Z", "#FFFFFF"),
        S.flat("M9.5 30.5H27V45.5H9.5Z", EMBER),
        S.flat("M69 30.5H86.5V45.5H69Z", EMBER),
    ]


def art_hurdle_down():
    """The same hurdle knocked over: it lies on its side with the bar on the ground."""
    return [S.group("translate(48 57) rotate(-76) scale(.78) translate(-47 -59)", *art_hurdle())]


def burst(cx, cy, r_out, r_in, n=9, turn=0.0):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = turn + i * pi / n
        pts.append(f"{cx + r * cos(a):.1f} {cy + r * sin(a):.1f}")
    return "M" + "L".join(pts) + "Z"


def art_bonk():
    return [
        S.fill(burst(48, 48, 42, 25, 9, -.3), SUN),
        S.detail("M48 33V54", S.INK, 6),
        S.detail("M48 64h.1", S.INK, 7),
        S.detail("M24 30Q28 24 35 22", "#fff", 3.2, .75),
    ]


ART = {"hurdle": art_hurdle(), "down": art_hurdle_down(), "bonk": art_bonk(), "run": S.art_run("#FF6B3D")}
ST = {k: S.sticker(v) for k, v in ART.items()}

WIND = ('<g class="nf-wind"><path d="M-18 45H4q6 0 6-5.5q0-4.5-4.5-4.5"/><path d="M-27 57H-3"/><path d="M-14 69H6q5 0 5 4.6q0 4-4 4"/></g>')
RUNNER = ST["run"].replace('<g class="body">', WIND + '<g class="body">', 1)

DUST = ('<svg class="nf-dust" viewBox="0 0 96 40" aria-hidden="true" focusable="false"><circle cx="20" cy="26" r="5"/><circle cx="34" cy="31" r="3.5"/>'
        '<circle cx="74" cy="28" r="4.5"/><circle cx="60" cy="33" r="3"/></svg>')

JUMP = [("dashboard", "Dashboard", "home"), ("activities", "Activities", "activity"), ("habits", "Habits", "habit"),
        ("goals", "Goals", "goal"), ("statistics", "Statistics", "stats")]

JS = """<script>
(function(){
var t=document.querySelector('.nf-arena');
if(!t)return;
function replay(){t.classList.remove('play');void t.offsetWidth;t.classList.add('play')}
t.classList.add('play');
t.addEventListener('click',replay);
t.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();replay()}});
})();
</script>"""


def arena():
    cells = (
        f'<div class="nf-cell"><span class="nf-hurdle">{ST["hurdle"]}</span></div>'
        f'<div class="nf-cell"><span class="nf-hurdle">{ST["hurdle"]}</span></div>'
        f'<div class="nf-cell nf-run"><span class="nf-runner">{RUNNER}</span></div>'
        f'<div class="nf-cell nf-hit"><span class="nf-pre">{ST["hurdle"]}</span><span class="nf-bonk">{ST["bonk"]}</span><span class="nf-down">{ST["down"]}</span>{DUST}</div>'
        '<div class="nf-cell"><span class="nf-ghost" aria-hidden="true"><i>?</i></span></div>'
    )
    return (f'<div class="nf-arena" role="img" aria-label="A runner trips on a hurdle and knocks it over. Tap to watch again." tabindex="0">'
            f'<div class="nf-lanes">{cells}</div></div>')


def bib():
    return ('<div class="nf-bib" aria-hidden="true"><span class="nf-brandline">WELLTRACK</span><span class="nf-digits">404</span></div>')


def page(h, *, title, text, path, suggestion=None, back, back_href, signed_in=True, jump=True):
    did = ""
    if suggestion:
        label, href, icon = suggestion
        did = (f'<p class="nf-did">Did you mean <a class="btn line sm" href="{href}">{h.ico(icon)}{label}</a></p>')
    tried = (f'<p class="nf-path"><span class="nf-tried">You tried</span><code>{path}</code></p>')
    second = ('<a class="btn line" href="javascript:history.back()">Go back</a>' if signed_in
              else '<a class="btn line" href="login.html">Log in</a>')
    jumps = ""
    if jump:
        jumps = ('<nav class="nf-jump" aria-label="Jump to a section"><span class="nf-jl">Or jump to</span>'
                 + "".join(f'<a class="nf-pill" href="{k}.html">{h.ico(i)}{n}</a>' for k, n, i in JUMP) + "</nav>")
    body = f"""<div class="nf">
<header class="nf-top"><a class="nf-brand" href="{'dashboard.html' if signed_in else 'landing.html'}">{h.logo}WellTrack</a></header>
<main class="nf-main" id="main">
{arena()}
{bib()}
<h1>{title}</h1>
<p class="nf-text">{text}</p>
{tried}
{did}
<div class="nf-actions"><a class="btn" href="{back_href}">{back}</a>{second}</div>
{jumps}
</main></div>"""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0F3D2E"><title>Page not found · WellTrack</title>
<script>if(location.hash==="#still")document.documentElement.classList.add("still")</script>
<link rel="stylesheet" href="globals.css"><link rel="stylesheet" href="notfound.css"></head><body>
{h.sprite}
{body}{JS}</body></html>"""


def make_pages(h):
    return {
        "not-found": page(
            h, title="This page tripped us up",
            text="We could not find that page. It may have moved, or the address has a typo.",
            path="/activites", suggestion=("Activities", "activities.html", "activity"),
            back="Back to dashboard", back_href="dashboard.html"),
        "not-found-guest": page(
            h, title="This page tripped us up",
            text="We could not find that page. It may have moved, or the address has a typo.",
            path="/pricing", back="Back to home", back_href="landing.html", signed_in=False, jump=False),
        "not-found-habit": page(
            h, title="We cannot find that habit",
            text="It may have been removed, or the link is old. Your other habits are safe.",
            path="/habits/999/edit", back="Back to habits", back_href="habits.html"),
    }
