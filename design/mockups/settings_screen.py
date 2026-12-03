"""Settings mockups: the section list, and Profile, Appearance and Account as sections that open with a way back.
Pages are built by build.py through make_pages(). Below 1024px the list and a section never show together; from 1024px they sit side by side."""
import activities_screen as A
import stickers as S

LONG_NAME = "Alexandra-Maria Popescu-Ionescu Constantinescu Vasilescu Dumitrescu-Marinescu Stanescu Tudorache"
LONG_EMAIL = "alexandra.maria.popescu.ionescu.constantinescu.vasilescu.dumitrescu@departamentul-de-informatica-aplicata.universitate-politehnica.example.ro"


def art_profile(c="#3D8BFF"):
    return [
        S.fill("M16 86Q16 58 48 58Q80 58 80 86Z", c),
        S.fill(S.circ(48, 36, 18), S.CREAM),
        S.detail("M35 30Q38 24 44 22", "#fff", 3.2, .85),
        S.detail("M26 72Q28 66 33 63", "#fff", 3.2, .55),
    ]


def art_appearance():
    return [
        S.fill(S.circ(48, 50, 33), "#FFC23D"),
        S.flat("M48 17A33 33 0 0 0 48 83Z", "#5B66E8", 1),
        S.flat(S.circ(34, 40, 4.5), "#3B44B8", .8),
        S.flat(S.circ(30, 58, 3), "#3B44B8", .8),
        S.flat(S.circ(40, 68, 2.4), "#3B44B8", .8),
        S.detail("M48 17V83", S.INK, 3, .9),
        S.detail("M60 36L72 30M62 50H76M60 64L72 70", "#fff", 3.2, .85),
        S.detail("M22 34Q26 26 33 22", "#fff", 3.2, .55),
    ]


def art_account(c="#19B8AE"):
    return [
        S.line("M33 46V36A15 15 0 0 1 63 36V46", "#CBD5D1", 6),
        S.fill("M26 46H70Q75 46 75 51V79Q75 85 69 85H27Q21 85 21 79V51Q21 46 26 46Z", c),
        S.fill(S.circ(48, 63, 6.5), S.INK, 1),
        S.line("M48 66V74", S.INK, 3.4),
        S.detail("M28 55H42", "#fff", 3.2, .55),
    ]


ART = {"profile": art_profile(), "appearance": art_appearance(), "account": art_account()}

SECTIONS = [
    ("profile", "Profile", "Your photo and name", art_profile),
    ("appearance", "Appearance", "Light, dark or follow your device", art_appearance),
    ("account", "Account", "Password and signing out", art_account),
]


def art(fn, tilt):
    return S.sticker(fn(), None, ("", "")).replace('class="stk"', f'class="stk" style="--tilt:{tilt}deg"', 1)


def ico(name):
    return f'<svg class="i" aria-hidden="true"><use href="#{name}"/></svg>'


def sticker_head():
    svg = S.sticker(S.art_set(), "set", S.FX["set"])
    return (f'<div class="set-head"><span class="fx ph-art" id="hart">{svg}</span><div class="set-ht">'
            f'<h1>Settings</h1><p>Make WellTrack yours.</p></div></div>')


def rows(active, index):
    out = ""
    for i, (key, label, hint, fn) in enumerate(SECTIONS):
        cur = ' aria-current="page"' if key == active else ""
        on = " on" if index and i == 0 else ""
        out += (f'<a class="srow{on}" href="settings-{key}.html"{cur}><span class="sr-art">{art(fn, (-4, 3, -3)[i])}</span>'
                f'<span class="sr-t"><b>{label}</b><small>{hint}</small></span>{ico("chev")}</a>')
    return f'<nav class="set-nav" aria-label="Settings sections">{out}</nav>'


def pane_head(title, hint):
    return (f'<header class="pane-h"><a class="back" href="settings.html">{ico("chev")}Settings</a>'
            f'<h2>{title}</h2><p class="muted">{hint}</p></header>')


def password_field(fid, label, value="", autocomplete="current-password", error="", hint=""):
    invalid = ' aria-invalid="true"' if error else ""
    msg = f'<p class="err" id="{fid}-m">{ico("alert")}{error}</p>' if error else ""
    help_ = f'<p class="muted small" id="{fid}-h">{hint}</p>' if hint and not error else ""
    return (f'<div class="field"><label for="{fid}">{label}</label><div class="pw"><input class="input" id="{fid}" type="password" '
            f'autocomplete="{autocomplete}" value="{value}"{invalid}><button type="button" class="eye" aria-label="Show password">{ico("eye")}</button></div>{msg}{help_}</div>')


def profile_pane(name="Ana Popescu", email="ana.popescu@mail.ro", initials="AP"):
    return (f'{pane_head("Profile", "Your photo and name.")}'
            f'<section class="card pane-card" aria-label="Profile">'
            f'<div class="photo"><span class="avatar big" aria-hidden="true">{initials}</span><div class="photo-t">'
            f'<div class="photo-b"><button class="btn line sm" type="button">Upload photo</button><button class="btn ghost sm" type="button">Remove</button></div>'
            f'<p class="muted small">JPEG, PNG or WebP, up to 5 MB.</p></div></div>'
            f'<div class="field"><label for="nm">Name</label><input class="input" id="nm" autocomplete="name" value="{name}"></div>'
            f'<div class="field"><label for="em">Email</label><input class="input" id="em" value="{email}" readonly disabled>'
            f'<p class="muted small">Your email can’t be changed yet.</p></div>'
            f'<button class="btn" type="button" disabled>Save changes</button></section>')


def appearance_pane():
    opts = "".join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if v == "system" else "false"}">{n}</button>'
                   for v, n in (("light", "Light"), ("dark", "Dark"), ("system", "System")))
    return (f'{pane_head("Appearance", "Choose how WellTrack looks.")}'
            f'<section class="card pane-card" aria-label="Appearance"><div class="field"><span class="lab" id="thl">Theme</span>'
            f'<div class="seg" role="group" aria-labelledby="thl" id="themeseg">{opts}</div>'
            f'<p class="muted small">System follows your device and changes with it.</p></div></section>')


def account_pane(variant="default"):
    email = LONG_EMAIL if variant == "long" else "ana.popescu@mail.ro"
    if variant == "google":
        pw = (f'<section class="card pane-card" aria-labelledby="pwh"><h3 id="pwh">Password</h3>'
              f'<p class="gnote">{ico("check")}<span>You sign in with Google, so there is no WellTrack password to change.</span></p></section>')
    else:
        err = "That is not your current password." if variant == "error" else ""
        pw = (f'<section class="card pane-card" aria-labelledby="pwh"><h3 id="pwh">Change password</h3>'
              f'<form onsubmit="return false" novalidate>'
              f'{password_field("cp", "Current password", "old-password-1" if err else "", error=err)}'
              f'{password_field("np", "New password", "", "new-password", hint="Use 8 to 128 characters.")}'
              f'{password_field("rp", "Confirm new password", "", "new-password")}'
              f'<button class="btn" type="button">Change password</button></form></section>')
    return (f'{pane_head("Account", "Password, email and signing out.")}{pw}'
            f'<section class="card pane-card" aria-labelledby="emh"><h3 id="emh">Email</h3><p class="mail">{email}</p>'
            f'<p class="muted small">Your email can’t be changed yet.</p></section>'
            f'<section class="card pane-card" aria-labelledby="soh"><h3 id="soh">Session</h3>'
            f'<a class="btn danger block" href="login.html">{ico("logout")}Log out</a></section>')


CSS = """
main.page{grid-template-columns:minmax(0,1fr)}
.set{display:grid;gap:1rem}
.set-head{display:flex;align-items:center;gap:.9rem;padding:.2rem 0}
.set-ht{min-width:0}.set-ht h1{margin:0}.set-ht p{color:var(--muted-foreground);margin-top:.15rem}
.set-head .stk{width:56px;height:56px;--tilt:-6deg}
.set-list{display:grid;gap:1rem;align-content:start;min-width:0}
.set-nav{display:grid;gap:.7rem}
.srow{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.9rem;align-items:center;min-height:76px;padding:.7rem .9rem;
  border:2px solid var(--border);border-radius:20px;background:var(--control);box-shadow:0 4px 0 var(--control-edge);color:var(--foreground);text-decoration:none;
  transition:transform .15s var(--ease),box-shadow .15s var(--ease),background-color .2s}
.srow:hover{transform:translateY(-2px);box-shadow:0 6px 0 var(--control-edge)}
.srow:active{transform:translateY(3px);box-shadow:0 1px 0 var(--control-edge)}
.srow .stk{width:48px;height:48px}
.sr-t{min-width:0}
.sr-t b{display:block;font:800 1rem/1.2 var(--font-display);letter-spacing:-.015em;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sr-t small{display:block;color:var(--muted-foreground);font-weight:600;margin-top:.15rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.srow>.i{color:var(--muted-foreground)}
.set-pane{display:grid;gap:1rem;align-content:start;min-width:0;max-width:640px}
.pane-h{display:grid;gap:.1rem}
.pane-h h2{margin:0}
.back{display:inline-flex;align-items:center;gap:.2rem;min-height:44px;margin-left:-.4rem;padding:0 .6rem 0 .3rem;border-radius:12px;font-weight:800;color:var(--muted-foreground);text-decoration:none;width:fit-content}
.back:hover{color:var(--foreground);background:var(--muted)}
.back .i{rotate:180deg}
.pane-card{display:grid;gap:0}
.pane-card h3{font:800 1.125rem var(--font-display);margin-bottom:.8rem}
.pane-card .field:last-child{margin-bottom:0}
.pane-card>.btn{justify-self:start;margin-top:.4rem}
.photo{display:flex;flex-wrap:wrap;align-items:center;gap:1.1rem;margin-bottom:1.2rem}
.avatar.big{width:96px;height:96px;border-radius:30px;font-size:2rem;box-shadow:0 5px 0 #06241A}
.photo-t{display:grid;gap:.5rem;min-width:0}
.photo-b{display:flex;gap:.5rem;flex-wrap:wrap}
.photo-b .btn.ghost{border:0;outline:0;background-image:none}
.pw{position:relative}.pw .input{padding-right:3.6rem}
.eye{position:absolute;right:.3rem;top:4px;width:44px;height:44px;border:0;border-radius:12px;background:none;color:var(--muted-foreground);display:grid;place-items:center;cursor:pointer}
.eye:hover{background:var(--muted);color:var(--foreground)}
.eye:focus-visible{outline:3px solid var(--ring);outline-offset:1px}
.mail{font-weight:700;overflow-wrap:anywhere;margin-bottom:.2rem}
.gnote{display:flex;gap:.7rem;align-items:flex-start;font-weight:600}
.gnote .i{flex:none;margin-top:.1rem;color:var(--go)}
.lab{font-weight:700;font-size:.9375rem}
@media (max-width:1023.98px){
  .is-index .set-pane{display:none}
  .is-section .set-list{display:none}
}
@media (min-width:1024px){
  .set{grid-template-columns:minmax(260px,320px) minmax(0,1fr);gap:2.4rem;align-items:start}
  .set-list{position:sticky;top:1.8rem}
  .back{display:none}
  .srow.on,.srow[aria-current=page]{background:var(--muted);border-color:var(--brand-ink);box-shadow:0 4px 0 var(--brand-ink);transform:translateY(-1px)}
  [data-theme=dark] .srow.on,[data-theme=dark] .srow[aria-current=page]{border-color:var(--volt);box-shadow:0 4px 0 var(--volt-edge)}
  .srow.on>.i,.srow[aria-current=page]>.i{color:var(--foreground)}
}
@media (prefers-reduced-motion:reduce){.srow{transition:none}}
"""

JS = """<script>
(function(){
var qa=function(s){return[].slice.call(document.querySelectorAll(s))};
function play(el){el.classList.remove('go');void el.offsetWidth;el.classList.add('go');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('go')},1700)}
window.addEventListener('load',function(){var h=document.getElementById('hart');if(h)play(h)});
qa('.srow').forEach(function(r){r.addEventListener('mouseenter',function(){var a=r.querySelector('.stk');a&&play(r)})});
qa('.eye').forEach(function(b){b.addEventListener('click',function(){var i=b.parentNode.querySelector('input');var show=i.type==='password';i.type=show?'text':'password';b.setAttribute('aria-label',show?'Hide password':'Show password')})});
var seg=document.getElementById('themeseg');
if(seg){var r=document.documentElement;seg.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
qa('#themeseg button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
var v=b.dataset.v;try{v==='system'?localStorage.removeItem('wt-theme'):localStorage.setItem('wt-theme',v)}catch(_){}
r.setAttribute('data-theme',(v==='system'?matchMedia('(prefers-color-scheme: dark)').matches:v==='dark')?'dark':'light')})}
})();
</script>"""


def page(h, active, pane, index=False, title="Settings"):
    mode = "is-index" if index else "is-section"
    body = (f'<main class="page" id="main"><div class="set {mode}"><div class="set-list">{sticker_head()}{rows(active, index)}</div>'
            f'<div class="set-pane">{pane}</div></div></main>')
    head = '<link rel="stylesheet" href="activities.css"><style>' + A.FX_CSS + CSS + "</style>"
    return h.shell(title, "more", body, head=head, script=JS)


def make_pages(h):
    return {
        "settings": page(h, None, profile_pane(), index=True),
        "settings-profile": page(h, "profile", profile_pane()),
        "settings-profile-long": page(h, "profile", profile_pane(LONG_NAME, LONG_EMAIL, "AM")),
        "settings-appearance": page(h, "appearance", appearance_pane()),
        "settings-account": page(h, "account", account_pane()),
        "settings-account-error": page(h, "account", account_pane("error")),
        "settings-account-google": page(h, "account", account_pane("google")),
        "settings-account-long": page(h, "account", account_pane("long")),
    }
