"""Sticker sheet spike: activity-type art drawn as SVG. Run: python3 stickers.py  ->  stickers.html"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK = "#0F3D2E"
CREAM = "#FFF4DE"
VOLT = "#D8F45A"
W = 3.5   # outline weight
B = 9     # die-cut border, total (half of it shows outside the outline)


def ell(cx, cy, rx, ry):
    return f"M{cx - rx:g} {cy:g}a{rx:g} {ry:g} 0 1 0 {2 * rx:g} 0a{rx:g} {ry:g} 0 1 0 {-2 * rx:g} 0z"


def circ(cx, cy, r):
    return ell(cx, cy, r, r)


def fill(d, c, sw=W):
    return ("fill", d, c, sw)


def flat(d, c, op=1):
    return ("flat", d, c, op)


def line(d, c, w):
    return ("line", d, c, w)


def detail(d, c, w, op=1):
    return ("detail", d, c, w, op)


def hole(d):
    return ("hole", d)


def group(t, *items, cls=None):
    return ("g", t, items, cls)


def gattr(it):
    return (f' class="{it[3]}"' if it[3] else "") + (f' transform="{it[1]}"' if it[1] else "")


def cut_pass(items, c="#fff"):
    out = ""
    for it in items:
        k = it[0]
        if k == "fill":
            out += f'<path d="{it[1]}" fill="{c}" stroke="{c}" stroke-width="{it[3] + B}" stroke-linejoin="round"/>'
        elif k == "line":
            out += f'<path d="{it[1]}" fill="none" stroke="#fff" stroke-width="{it[3] + W + B}" stroke-linecap="round" stroke-linejoin="round"/>'
        elif k == "hole":
            out += f'<path d="{it[1]}" fill="{c}"/>'
        elif k == "g":
            out += f'<g{gattr(it)}>{cut_pass(it[2], c)}</g>'
    return out


def front_pass(items):
    out = ""
    for it in items:
        k = it[0]
        if k == "fill":
            out += f'<path d="{it[1]}" fill="{it[2]}" stroke="{INK}" stroke-width="{it[3]}" stroke-linejoin="round"/>'
        elif k == "flat":
            out += f'<path d="{it[1]}" fill="{it[2]}" opacity="{it[3]}"/>'
        elif k == "line":
            out += (f'<path d="{it[1]}" fill="none" stroke="{INK}" stroke-width="{it[3] + W}" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<path d="{it[1]}" fill="none" stroke="{it[2]}" stroke-width="{it[3]}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif k == "detail":
            out += f'<path d="{it[1]}" fill="none" stroke="{it[2]}" stroke-width="{it[3]}" opacity="{it[4]}" stroke-linecap="round" stroke-linejoin="round"/>'
        elif k == "g":
            out += f'<g{gattr(it)}>{front_pass(it[2])}</g>'
    return out


def sticker(items, key=None, fx=("", "")):
    back, front = fx
    cls = f"stk t-{key}" if key else "stk"
    fxb = f'<g class="fxb">{back}</g>' if back else ""
    fxf = f'<g class="fxf">{front}</g>' if front else ""
    return (f'<svg class="{cls}" viewBox="0 0 96 96" aria-hidden="true" focusable="false">{fxb}'
            f'<g class="body">{cut_pass(items)}{front_pass(items)}</g>{fxf}</svg>')


# ---------------------------------------------------------------- the six objects, 96 x 96, ink outline

def art_run(c="#FF6B3D"):
    laces = []
    for t in (.2, .5, .8):
        x, y = 40 + 18 * t, 38 + 7 * t + 3.6
        laces.append(detail(f"M{x + 1.9:.1f} {y - 3.8:.1f}L{x - 1.9:.1f} {y + 3.8:.1f}", INK, 2.8))
    return [
        fill("M29 36Q28 27 34 25.5Q41 24.5 44 30L45 42Z", CREAM),
        fill("M11 66V42Q11 30 21 29Q27 29.5 32 34Q35 37.5 40 38.5L57 45Q71 47 80 55Q89 60 89 66Z", c),
        fill("M76 53Q87 58 89 66H70Q77 61 76 53Z", "#E24A1B"),
        line("M18 60C36 62 52 57 66 48", VOLT, 5.5),
        *laces,
        detail("M15 44Q15 35 21 33.5", "#fff", 3, .65),
        fill("M9 66H88Q91 66 91 69Q91 76 82 76H19Q9 76 9 69Z", CREAM),
        detail("M16 71.2H82", INK, 2.2, .3),
    ]


def art_cyc(c="#3D8BFF"):
    def wheel(cx):
        return [
            flat(circ(cx, 62, 13), "#EAF2FF"),
            line(circ(cx, 62, 15.5), "#27463A", 5),
            group(None,
                  detail(f"M{cx - 12} 62H{cx + 12}M{cx - 6} 51.6L{cx + 6} 72.4M{cx + 6} 51.6L{cx - 6} 72.4", INK, 1.7, .4),
                  fill(circ(cx, 51.2, 2), VOLT, 1.8), cls="spin"),
            fill(circ(cx, 62, 3), c, 2.5),
        ]
    return [
        *wheel(24), *wheel(72),
        line("M24 62L38 39", c, 4.5),
        line("M24 62H45", c, 4.5),
        line("M45 64L38 39", c, 4.5),
        line("M38 39L61 37", c, 4.5),
        line("M45 64L61 37", c, 4.5),
        line("M61 37L72 62", c, 4.5),
        line("M61 37L59 28", "#27463A", 4),
        line("M53 27H65Q69 27 69 31", "#27463A", 4),
        fill("M29 35.5Q38 31.5 48 35.5Q48 40 38 40Q29 40 29 35.5Z", "#27463A"),
        fill(circ(45, 64, 5.5), VOLT),
    ]


def art_swm(c="#19B8AE"):
    def lens(cx):
        return [
            fill(ell(cx, 52, 18, 15.5), c),
            fill(ell(cx, 52, 12.2, 10), "#C4F6F2", 2.5),
            detail(f"M{cx - 7.5} 50Q{cx - 5} 46.5 {cx - 1} 46.5", "#fff", 3, .95),
        ]
    return [
        line("M16 51H6", VOLT, 7),
        line("M80 51H90", VOLT, 7),
        line("M44 50Q48 44 52 50", c, 5.5),
        *lens(29), *lens(67),
    ]


def art_yog(c="#9B6BFF"):
    star = "M80 12q1.6 6.4 7 7.4q-5.4 1.4-7 7.4q-1.6-6-7-7.4q5.4-1 7-7.4z"
    return [
        fill("M28 31H70A13 21 0 0 1 70 73H28Z", c),
        fill("M57 31H65V73H57Z", VOLT),
        detail("M36 38H50", "#fff", 3, .55),
        fill(ell(28, 52, 13, 21), "#D9C5FF"),
        detail(ell(28, 52, 8.3, 13.2), INK, 2.4, .8),
        detail(ell(28, 52, 3.6, 6), INK, 2.4, .8),
        fill(star, "#D9C5FF", 2.6),
        fill("M14 18q1 4 4.6 4.8q-3.6 1-4.6 4.8q-1-3.8-4.6-4.8q3.6-.8 4.6-4.8z", VOLT, 2.4),
    ]


def art_gym(c="#FFC23D"):
    return [
        hole("M32 47V35Q32 26 41 26H55Q64 26 64 35V47Z"),
        line("M32 49V35Q32 26 41 26H55Q64 26 64 35V49", c, 8),
        fill("M22 74C13 53 29 39 48 39C67 39 83 53 74 74Q73 82 64 82H32Q23 82 22 74Z", c),
        fill(circ(48, 62, 12.8), "#FFF3C4", 2.6),
        detail("M41.8 57.2L44.9 54.3V64.2", INK, 2.7),
        detail(ell(51.8, 59.3, 3.5, 5), INK, 2.7),
        detail("M42.6 68V72.2M46.2 68L42.6 70.1M43.6 69.5L46.4 72.2", INK, 1.5),
        detail("M53.4 68.9Q52.8 67.8 51.2 67.8Q49 67.8 49 70Q49 72.2 51.2 72.2Q53 72.2 53.2 70.6H51.4", INK, 1.5),
        detail("M28 58Q29 51 35 46", "#fff", 3.4, .6),
    ]


def foot(c):
    toes = [fill(circ(-6, -21, 4.1), c, 2.4), fill(circ(.8, -23.2, 3.2), c, 2.4),
            fill(circ(6.4, -21.4, 3), c, 2.4), fill(circ(10.6, -17, 2.6), c, 2.4)]
    return [
        *toes,
        fill("M-10.5 -6C-10.5 -13 -5 -16.5 0 -16.5C6 -16.5 11.5 -13 11.5 -6C11.5 1 7 4 6.8 9C6.8 14 7 17 3.5 21C0 24.5 -4.5 24 -6.4 20C-8.2 16 -6.6 11 -6.6 7C-6.6 3 -10.5 1 -10.5 -6Z", c),
    ]


def art_wlk(c="#7CC62E"):
    return [
        group("translate(34 62) rotate(-10)", group(None, *foot(c), cls="pl")),
        group("translate(62 38) rotate(12) scale(-1 1)", group(None, *foot(c), cls="pr")),
    ]


def crescent(c1, r1, c2, r2):
    (x1, y1), (x2, y2) = c1, c2
    d = hypot(x2 - x1, y2 - y1)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = sqrt(r1 * r1 - a * a)
    xm, ym = x1 + a * (x2 - x1) / d, y1 + a * (y2 - y1) / d
    p1 = (xm + h * (y2 - y1) / d, ym - h * (x2 - x1) / d)
    p2 = (xm - h * (y2 - y1) / d, ym + h * (x2 - x1) / d)
    return f"M{p1[0]:.1f} {p1[1]:.1f}A{r1} {r1} 0 1 0 {p2[0]:.1f} {p2[1]:.1f}A{r2} {r2} 0 1 1 {p1[0]:.1f} {p1[1]:.1f}Z"


def art_read(c="#E8506E"):
    page = "#FFFDF4"
    return [
        fill("M6 35Q6 29 12 29H84Q90 29 90 35V72Q90 78 84 78H12Q6 78 6 72Z", c),
        fill("M48 37Q66 29 84 33V70Q66 66 48 74Z", page),
        group(None, fill("M48 37Q66 29 84 33V70Q66 66 48 74Z", page),
              detail("M54 45Q66 40 78 42M54 53Q66 48 78 50M54 61Q66 56 78 58", INK, 2.4, .45), cls="pg"),
        fill("M48 37Q30 29 12 33V70Q30 66 48 74Z", page),
        detail("M18 42Q30 38 42 45M18 50Q30 46 42 53M18 58Q30 54 42 61", INK, 2.4, .45),
        detail("M48 37V74", INK, 2.6, .85),
        fill("M60 21H69V51L64.5 46.5L60 51Z", VOLT, 2.6),
        detail("M11 36Q11 33.5 14 33", "#fff", 3, .6),
    ]


def art_water(c="#29B6F6"):
    glass = [
        fill("M24 26H72L67 83Q66.6 87 62.5 87H33.5Q29.4 87 29 83Z", "#EAF8FF"),
        flat("M28 44Q38 40 48 44T68 44L65.3 81Q65 84 62 84H34Q31 84 30.7 81Z", c),
        detail("M28 44Q38 40 48 44T68 44", "#fff", 2.4, .7),
        detail("M31 33L34 68", "#fff", 3.4, .8),
        detail(circ(44, 62, 2.6), "#fff", 1.8, .85),
        detail(circ(55, 70, 2), "#fff", 1.8, .85),
    ]
    return [
        group("translate(-4 0)", *glass),
        group(None, fill("M83 10Q90 20 90 25.5Q90 32 83 32Q76 32 76 25.5Q76 20 83 10Z", c),
              detail("M80 24Q80 28 83 29.5", "#fff", 2.4, .85), cls="drop"),
    ]


def art_sleep(c="#5B66E8"):
    return [
        fill(crescent((44, 56), 31, (62, 43), 27), "#FFD84D"),
        detail("M20 62Q24.5 67 29 62", INK, 2.8),
        flat(ell(19.5, 71, 4.4, 2.8), "#FF9AA2", .85),
        detail("M30 72.5Q33 75 36 72.5", INK, 2.4, .9),
        detail("M28 46Q32 38 40 34", "#fff", 3.2, .6),
        group(None, line("M59 35H73L59 49H73", c, 3.6), cls="z1"),
        group(None, line("M76 19H85L76 29H85", c, 3), cls="z2"),
    ]


def art_med(c="#9DBFA6"):
    return [
        fill("M17 75C17 65 31 61 48 61C65 61 79 65 79 75C79 84 65 87 48 87C31 87 17 84 17 75Z", "#E3CFAE"),
        detail("M26 71Q33 67 41 66", "#fff", 3, .6),
        detail("M60 80h.1M70 74h.1M36 81h.1", INK, 2.4, .35),
        fill("M26 57C26 49 36 45 48 45C60 45 70 49 70 57C70 64 60 67 48 67C36 67 26 64 26 57Z", c),
        detail("M33 53Q38 50 44 49.5", "#fff", 3, .6),
        detail("M58 60h.1", INK, 2.4, .35),
        fill("M35 42C35 36 41 33 48 33C55 33 61 36 61 42C61 47 55 50 48 50C41 50 35 47 35 42Z", "#EFA37F"),
        detail("M40 39Q43 37 47 37", "#fff", 2.6, .65),
        group(None, line("M48 34V25", "#3E9B55", 3),
              fill("M48 26Q38 26 34 16Q45 14 48 26Z", "#58C26A", 2.6), fill("M48 26Q58 26 62 16Q51 14 48 26Z", "#58C26A", 2.6), cls="sprout"),
    ]


def art_apple(c="#F0463C"):
    return [
        line("M48 31Q48 22 54 15", "#7A4B2A", 3.4),
        fill("M48 31C41 24 24 25 20 43C16 62 29 84 41 85Q45 86 48 84Q51 86 55 85C67 84 80 62 76 43C72 25 55 24 48 31Z", c),
        fill("M52 26Q60 12 78 15Q72 33 52 26Z", "#58C26A", 2.8),
        detail("M56 25Q64 21 72 18", INK, 1.8, .5),
        detail("M27 45Q29 37 35 34", "#fff", 3.4, .65),
    ]


def art_meal(c=VOLT):
    peas = [fill(circ(x, y, 4.3), "#58C26A", 2.2) for x, y in [(24, 43), (33, 41), (40, 48), (27, 52), (36, 57), (25, 63), (35, 66)]]
    carrots = [fill(circ(x, y, 5.2), "#FF8A3D", 2.2) for x, y in [(57, 42), (68, 43), (62.5, 49.5)]]
    return [
        fill("M10 30Q10 26 14 26H82Q86 26 86 30V72Q86 80 78 80H18Q10 80 10 72Z", c),
        fill("M17 33H79V68Q79 73 74 73H22Q17 73 17 68Z", "#FFF8E4", 2.6),
        detail("M47.5 33V73M47.5 53.5H79", INK, 2.6, .75),
        group(None, *peas, cls="f1"),
        group(None, *carrots, cls="f2"),
        group(None, fill("M52 70Q52 60 64 59Q76 60 76 70Z", "#fff", 2.4), detail("M60 66h.1M66 64h.1M69 68h.1M62 69h.1", INK, 2, .5), cls="f3"),
    ]


def art_jrnl(c="#1D6A4E"):
    rings = [fill(f"M10 {y - 2.8}H25Q27 {y} 25 {y + 2.8}H10Q8 {y} 10 {y - 2.8}Z", CREAM, 2.4) for y in (26, 38, 50, 62, 74)]
    pencil = [
        fill("M0 0L11 -5.5V5.5Z", CREAM, 2.8), fill("M0 0L3.8 -1.9V1.9Z", INK, 1),
        fill("M11 -5.5H44V5.5H11Z", "#FFB92E", 2.8), detail("M13 -2.2H42", "#fff", 2, .6),
        fill("M44 -5.5H50V5.5H44Z", "#CBD5D1", 2.6),
        fill("M50 -5.5H57Q60.5 -5.5 60.5 -2V2Q60.5 5.5 57 5.5H50Z", "#FF8FB3", 2.8),
    ]
    return [
        fill("M24 14H66Q72 14 72 20V76Q72 82 66 82H24Q18 82 18 76V20Q18 14 24 14Z", c),
        *rings,
        fill("M32 24H62Q64 24 64 26V44Q64 46 62 46H32Q30 46 30 44V26Q30 24 32 24Z", CREAM, 2.6),
        detail("M35 30H59M35 37H52", INK, 2.2, .7),
        group("translate(36 80) rotate(-45)", group(None, *pencil, cls="pen")),
    ]


def art_vit(c="#FF9A4D"):
    return [
        group("translate(46 50) rotate(-38)",
              fill("M-32 0A14 14 0 0 1 -18 -14H0V14H-18A14 14 0 0 1 -32 0Z", c),
              fill("M0 -14H18A14 14 0 0 1 32 0A14 14 0 0 1 18 14H0Z", CREAM),
              detail("M-28 -6Q-26 -10 -20 -10.5", "#fff", 3, .7), detail("M4 -10H18", "#fff", 3, .8)),
        group("rotate(28 74 73)", fill(ell(74, 73, 11.5, 8.2), "#FFC23D", 3), detail("M67 70Q70 67.5 75 67.5", "#fff", 2.6, .85)),
        line("M19 18V32M12 25H26", "#43B04A", 4.4),
    ]


def art_tidy(c="#34D3A3"):
    broom = [
        line("M48 6V52", "#C98F52", 5.5),
        fill("M33 52H63Q65 52 65 55V60H31V55Q31 52 33 52Z", c),
        fill("M31 60H65L72 90H24Z", "#F6D365"),
        detail("M38 66L35 86M46 66L45 86M54 66L55 86M62 66L65 86", INK, 2, .45),
        detail("M37 56H59", "#fff", 2.4, .6),
    ]
    return [
        group("translate(48 50) rotate(24) scale(.84) translate(-48 -48)", *broom),
        fill(star(18, 26, 8), "#FFFDF4", 2.4),
        fill(star(80, 70, 6), "#FFFDF4", 2.4),
    ]


def art_study(c="#4F7CFF"):
    return [
        fill("M14 14H62Q66 14 66 18V50H10V18Q10 14 14 14Z", c),
        fill("M16 20H60V45H16Z", "#FFFDF4", 2.4),
        detail("M21 27H38M21 33H50M21 39H32", INK, 2.6, .55),
        fill("M5 50H71Q73 50 73 53Q73 58 68 58H8Q3 58 3 53Q3 50 5 50Z", "#CBD5D1", 2.8),
        group(None,
              line("M68 47V42", "#7A4B2A", 3),
              fill(circ(68, 65, 17.5), "#F0463C"),
              fill("M68 48Q60 45 56.5 50Q62.5 53 68 49.5Q73.5 53 79.5 50Q76 45 68 48Z", "#58C26A", 2.4),
              flat(circ(68, 65, 11.5), "#FFFDF4"), detail(circ(68, 65, 11.5), INK, 2.2, .9),
              detail("M68 65H73.5", INK, 2.8),
              detail("M55 60Q56 55 60 53", "#fff", 3, .55),
              cls="tom"),
        group(None, detail("M68 65V56.5", INK, 2.8), cls="hand"),
        flat(circ(68, 65, 2.2), INK),
    ]


def art_sugar(c="#FF8FB3"):
    candy = [
        fill("M34 50L22 41V59Z", "#FFD84D", 3), fill("M62 50L74 41V59Z", "#FFD84D", 3),
        fill(ell(48, 50, 16, 11.5), c),
        detail("M41 41Q38 50 41 59M48 38.5Q45 50 48 61.5M55 41Q52 50 55 59", "#fff", 3, .85),
    ]
    return [
        flat(circ(48, 48, 34), "#FFFDF4"),
        hole(circ(48, 48, 34)),
        group("translate(48 48) rotate(-30) scale(1.2) translate(-48 -48)", *candy),
        group(None, line(circ(48, 48, 36), "#E5383B", 5.5), detail("M23 23L73 73", INK, 8.5), detail("M23 23L73 73", "#E5383B", 5), cls="slash"),
    ]


def art_out(c="#3DA5F5"):
    rays = "".join(f"M{28 + 15 * ca:.1f} {28 + 15 * sa:.1f}L{28 + 20 * ca:.1f} {28 + 20 * sa:.1f}"
                   for ca, sa in [(1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)])
    return [
        group(None, line(rays, "#FFD84D", 2.6), fill(circ(28, 28, 10), "#FFD84D"), detail("M23 25Q25 21.5 29 21.5", "#fff", 2.6, .8), cls="sun"),
        fill("M32 80L61 28L90 80Z", c),
        fill("M61 28L69 42Q65 39.5 61 43.5Q57 39.5 53 42Z", "#fff", 2.6),
        fill("M6 80L32 52L58 80Z", "#43B97F"),
        fill("M4 78H92V86Q92 89 89 89H7Q4 89 4 86Z", "#8ED16C"),
    ]


def art_screen(c="#8AA0B8"):
    return [
        group("rotate(-6 48 48)",
              fill("M30 8H66Q72 8 72 14V82Q72 88 66 88H30Q24 88 24 82V14Q24 8 30 8Z", c),
              fill("M29 18H67V78H29Z", "#173B30", 2.4),
              flat(circ(48, 48, 17), "#1F4D3F"),
              group(None, detail("M40.6 39A11.6 11.6 0 1 0 55.4 39", VOLT, 4.2), detail("M48 35V47", VOLT, 4.2), cls="pwr"),
              detail("M43 13H53", INK, 2.4, .7),
              detail("M43 73H53", "#fff", 2.2, .4)),
    ]


def star(cx, cy, s):
    k = s * .18
    return (f"M{cx} {cy - s}Q{cx + k:g} {cy - k:g} {cx + s} {cy}Q{cx + k:g} {cy + k:g} {cx} {cy + s}"
            f"Q{cx - k:g} {cy + k:g} {cx - s} {cy}Q{cx - k:g} {cy - k:g} {cx} {cy - s}Z")


def drops(spec):
    return "".join(
        f'<g class="dx" style="--dx:{dx}px;--d:{d}s"><circle class="dy" style="--dy:{dy}px" cx="{cx}" cy="{cy}" r="{r}"/></g>'
        for cx, cy, r, dx, dy, d in spec)


WAVE = "q6-7 12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0"
# (behind the sticker, in front of it). Classes are animated in CSS.
FX = {
    "run": ('<g class="wind"><path d="M-18 45H4q6 0 6-5.5q0-4.5-4.5-4.5"/><path d="M-27 57H-3"/><path d="M-14 69H6q5 0 5 4.6q0 4-4 4"/></g>', ""),
    "cyc": ('<g class="wind"><path d="M-18 38H6"/><path d="M-27 50H0"/><path d="M-15 62H-4"/></g>', ""),
    "swm": (f'<path class="wave w1" d="M-6 85{WAVE}"/><path class="wave w2" d="M0 92{WAVE}"/>',
            drops([(44, 24, 3, -22, -24, 0), (52, 24, 2.4, 18, -30, .03), (36, 27, 2, -31, -14, .06), (60, 27, 2.6, 29, -16, .05),
                   (48, 22, 2.2, 3, -36, .08), (29, 32, 1.8, -34, -6, .1), (67, 32, 2, 34, -8, .12)])),
    "yog": ('<circle class="ring r1" cx="48" cy="52" r="26"/><circle class="ring r2" cx="48" cy="52" r="26"/>',
            "".join(f'<path class="spark s{i + 1}" d="{star(x, y, r)}"/>' for i, (x, y, r) in enumerate([(15, 40, 6.5), (87, 50, 5.5), (12, 72, 5), (64, 86, 5.5)]))),
    "gym": ("", '<g class="hit"><path d="M18 78L9 73M16 85H5"/><path d="M78 78L87 73M80 85H91"/><path d="M30 88L26 93M66 88L70 93"/></g>'),
    "wlk": ("", '<g class="dust"><circle cx="30" cy="83" r="2.4"/><circle cx="45" cy="85" r="1.8"/><circle cx="50" cy="61" r="2.2"/><circle cx="68" cy="59" r="1.7"/></g>'),
}

TYPES = [
    ("run", "Running", art_run, "#FF6B3D", "#FFE4D6", "#7A2608", "wind streaks, a lean forward"),
    ("cyc", "Cycling", art_cyc, "#3D8BFF", "#DCEBFF", "#0F3A78", "wheels spin, wind"),
    ("swm", "Swimming", art_swm, "#19B8AE", "#D2F3F1", "#0B4F4B", "splash and waves"),
    ("yog", "Yoga", art_yog, "#9B6BFF", "#EEDDFF", "#46196E", "a breath, aura, sparkles"),
    ("gym", "Gym", art_gym, "#FFC23D", "#FFF0C2", "#5E4300", "lift, slam, impact"),
    ("wlk", "Walking", art_wlk, "#7CC62E", "#E3F4CC", "#2B5A0A", "step, step, dust"),
]

HABITS = [
    ("read", "Reading", art_read, "#E8506E", "#FFE0E8", "#7A1530", "page flutter, sparkles"),
    ("water", "Water", art_water, "#29B6F6", "#D8F1FC", "#0B4A6B", "a drop and a ripple"),
    ("sleep", "Sleep", art_sleep, "#5B66E8", "#E1E4FF", "#232B8F", "rocking moon, Zs pop"),
    ("med", "Meditation", art_med, "#9DBFA6", "#E8EFDD", "#3F5A2E", "calm aura, swaying sprout"),
    ("apple", "Healthy eating", art_apple, "#F0463C", "#FFE0DE", "#7A1D17", "bounce and shine"),
    ("meal", "Meal prep", art_meal, "#D8F45A", "#F3FAD0", "#4A5A0A", "food hops, steam"),
    ("jrnl", "Journaling", art_jrnl, "#1D6A4E", "#D6EBDD", "#0F3D2E", "the pencil writes"),
    ("vit", "Vitamins", art_vit, "#FF9A4D", "#FFEBD6", "#7A3A0A", "rattle, plus signs"),
]


def plus_shape(cx, cy, s):
    k = s * .32
    return (f"M{cx - k:g} {cy - s:g}H{cx + k:g}V{cy - k:g}H{cx + s:g}V{cy + k:g}H{cx + k:g}V{cy + s:g}H{cx - k:g}V{cy + k:g}"
            f"H{cx - s:g}V{cy - k:g}H{cx - k:g}Z")


def sparks(spec, shape=star):
    return "".join(f'<path class="spark s{i + 1}" d="{shape(x, y, r)}"/>' for i, (x, y, r) in enumerate(spec))


FX.update({
    "read": ("", sparks([(16, 15, 6), (82, 12, 5), (92, 46, 4.5), (5, 48, 4)])),
    "water": ("", '<ellipse class="rip" cx="46" cy="44" rx="9" ry="3"/>'),
    "sleep": ("", ""),
    "med": ('<circle class="ring r1" cx="48" cy="58" r="26"/><circle class="ring r2" cx="48" cy="58" r="26"/>',
            sparks([(14, 34, 5), (84, 40, 4.5), (80, 14, 4), (10, 70, 3.5)])),
    "apple": ("", sparks([(14, 38, 5.5), (86, 50, 4.5), (24, 22, 4)])),
    "meal": ("", '<g class="steam"><path d="M30 19q-4-4 0-8t0-8"/><path d="M48 19q-4-4 0-8t0-8"/><path d="M66 19q-4-4 0-8t0-8"/></g>'),
    "jrnl": ("", '<path class="scr" pathLength="1" d="M24 72q3.5-5 7 0t7 0t7 0"/>'),
    "vit": ("", sparks([(14, 60, 5), (88, 40, 5.5), (30, 12, 4.5), (60, 88, 4)], plus_shape)),
})

HABITS += [
    ("tidy", "Tidy up", art_tidy, "#34D3A3", "#D5F7EA", "#0B5B43", "sweep and sparkle"),
    ("study", "Study", art_study, "#4F7CFF", "#DFE8FF", "#1A3A9C", "the timer ticks, ding"),
    ("sugar", "No sugar", art_sugar, "#FF8FB3", "#FFE3EC", "#7A1E3E", "slash slams, a shake"),
    ("outdoors", "Outdoors", art_out, "#3DA5F5", "#E4F3FF", "#0B4F7A", "sun spins, birds fly"),
    ("screen", "Screen free", art_screen, "#8AA0B8", "#E6ECF2", "#2A3D52", "power-off blink"),
]

FX.update({
    "tidy": ("", sparks([(14, 42, 5), (84, 28, 5.5), (72, 84, 4), (22, 84, 4.5)])),
    "study": ("", sparks([(90, 50, 5), (52, 40, 4)])),
    "sugar": ("", ""),
    "outdoors": ("", '<path class="bird b1" d="M52 12q4-5 8 0q4-5 8 0"/><path class="bird b2" d="M70 22q3-4 6 0q3-4 6 0"/>'),
    "screen": ("", '<circle class="pls" cx="48" cy="48" r="12"/><g transform="rotate(-6 48 48)"><path class="flash" d="M29 18H67V78H29Z"/></g>'),
})

# ---------------------------------------------------------------- page stickers, for beside a screen's heading

def art_act(c="#FF7A3D"):
    return [
        group(None, fill("M39 7H57Q60 7 60 10V16H36V10Q36 7 39 7Z", CREAM, 2.8), cls="crown"),
        fill("M43 16H53V25H43Z", "#CBD5D1", 2.6),
        fill(circ(48, 58, 31), c),
        fill(circ(48, 58, 23), "#FFF8E4", 2.6),
        flat("M48 58V38A20 20 0 0 1 65.3 48Z", VOLT, .95),
        detail("M48 38V42M48 74V78M28 58H32M64 58H68", INK, 2.4, .55),
        group(None, line("M48 58L63 49", "#FF4B3A", 3.2), cls="shand"),
        fill(circ(48, 58, 3.6), "#FF4B3A", 2.2),
        detail("M23 50Q25 42 32 36", "#fff", 3.4, .6),
    ]


def art_hab(c="#34D3A3"):
    cells = []
    for y, done in ((47, 4), (60, 2), (73, 0)):
        for i, x in enumerate((28, 41, 55, 68)):
            if y == 73 and i > 1:
                continue
            cells.append(fill(circ(x, y, 4.4), c, 2) if i < done else detail(circ(x, y, 4.2), INK, 2, .35))
    return [
        fill("M20 20H76Q82 20 82 26V78Q82 84 76 84H20Q14 84 14 78V26Q14 20 20 20Z", "#FFF8E4"),
        fill("M14 26Q14 20 20 20H76Q82 20 82 26V37H14Z", c),
        detail("M20 31H44", "#fff", 3, .6),
        line("M31 11V26", "#fff", 5), line("M65 11V26", "#fff", 5),
        *cells,
        group(None, fill(circ(66, 71, 15.5), VOLT, 3), detail("M58.5 71.5L64.5 77.5L75 64.5", INK, 5), cls="chk"),
    ]


def art_goal(c="#F0463C"):
    return [
        fill(circ(46, 54, 32), c),
        fill(circ(46, 54, 23), CREAM, 2.6),
        fill(circ(46, 54, 14.5), c, 2.6),
        fill(circ(46, 54, 6.5), VOLT, 2.6),
        detail("M22 40Q26 31 35 26", "#fff", 3.4, .6),
        group("translate(46 54) rotate(-45)",
              group(None, line("M0 0H36", "#CBD5D1", 4.2),
                    fill("M27 0L35 -9.5H49L42 0L49 9.5H35Z", "#FFC23D", 2.6),
                    detail("M36 -5.2H44", "#fff", 2.2, .7), cls="dart")),
    ]


def art_sadgoal(c="#F0463C"):
    tear = "#7FD3FF"
    return [
        fill(circ(46, 50, 34), c),
        fill(circ(46, 50, 25), CREAM, 2.6),
        detail("M20 36Q24 26 34 21", "#fff", 3.4, .6),
        fill(ell(37, 47, 3.4, 4.6), INK, 1),
        fill(ell(55, 47, 3.4, 4.6), INK, 1),
        flat(circ(38.3, 45.4, 1.3), "#fff"),
        flat(circ(56.3, 45.4, 1.3), "#fff"),
        detail("M30.5 41.5L42 37.5", INK, 3),
        detail("M61.5 41.5L50 37.5", INK, 3),
        fill("M34 54Q30 60.5 34 64Q38 60.5 34 54Z", tear, 2),
        fill("M58 54Q54 60.5 58 64Q62 60.5 58 54Z", tear, 2),
        detail("M38 67Q46 60 54 67", INK, 3.4),
        group("translate(80 22) rotate(62)",
              line("M0 0H-17", "#CBD5D1", 4.2),
              fill("M-17 0L-25 -9H-38L-32 0L-38 9H-25Z", "#FFC23D", 2.6)),
    ]


def gear(cx, cy, r_out, r_in, teeth):
    step = 2 * pi / teeth
    base, tip = step * .3, step * .17
    pt = lambda r, a: f"{cx + r * cos(a):.1f} {cy + r * sin(a):.1f}"
    d = f"M{pt(r_in, -base)}"
    for i in range(teeth):
        a = i * step
        d += f"L{pt(r_out, a - tip)}L{pt(r_out, a + tip)}L{pt(r_in, a + base)}"
        d += f"A{r_in} {r_in} 0 0 1 {pt(r_in, a + step - base)}"
    return d + "z"


def art_set(c="#7C6CFF"):
    return [
        group(None,
              fill(gear(48, 52, 34, 26, 8), c),
              detail("M22 40Q26 31 35 26", "#fff", 3.4, .6),
              cls="cog"),
        fill(circ(48, 52, 14), CREAM, 2.6),
        fill(circ(48, 52, 5.5), VOLT, 2.4),
    ]


def art_dash(c="#3D8BFF"):
    return [
        fill("M20 14H76Q82 14 82 20V76Q82 82 76 82H20Q14 82 14 76V20Q14 14 20 14Z", CREAM),
        fill("M23 23H46V46H23Z", c, 2.6),
        fill("M52 23H73V36H52Z", VOLT, 2.6),
        fill("M52 42H73V73H52Z", "#FFC23D", 2.6),
        fill("M23 52H46V73H23Z", "#FF7A3D", 2.6),
        detail("M28 29H38", "#fff", 3, .7),
    ]


def art_stat(c="#9B6BFF"):
    return [
        fill("M20 14H76Q82 14 82 20V76Q82 82 76 82H20Q14 82 14 76V20Q14 14 20 14Z", CREAM),
        fill("M24 54H36V70H24Z", c, 2.6),
        fill("M42 40H54V70H42Z", c, 2.6),
        fill("M60 26H72V70H60Z", VOLT, 2.6),
        detail("M20 74H76", INK, 2.6, .35),
        detail("M25 31H44", INK, 2.6, .35),
    ]


def art_learn(c="#FFC23D"):
    return [
        fill("M10 28Q32 18 48 28Q64 18 86 28V76Q64 68 48 78Q32 68 10 76Z", c),
        fill("M16 33Q34 26 46 34V72Q34 65 16 69Z", CREAM, 2.6),
        fill("M80 33Q62 26 50 34V72Q62 65 80 69Z", CREAM, 2.6),
        detail("M21 43Q30 40 40 44M21 52Q30 49 40 53M21 61Q30 58 40 62", INK, 2.6, .35),
        detail("M56 44Q66 40 75 43M56 53Q66 49 75 52", INK, 2.6, .35),
    ]


def art_xfer(c="#19B8AE"):
    return [
        fill("M20 14H76Q82 14 82 20V76Q82 82 76 82H20Q14 82 14 76V20Q14 14 20 14Z", c),
        line("M34 68V30M24 40L34 28L44 40", CREAM, 6),
        line("M62 28V66M52 56L62 68L72 56", VOLT, 6),
    ]


def art_users(c="#3D8BFF"):
    return [
        fill("M44 80Q44 55 63 55Q82 55 82 80Z", "#9B6BFF"),
        fill(circ(63, 35, 12), CREAM),
        fill("M12 86Q12 60 36 60Q60 60 60 86Z", c),
        fill(circ(36, 39, 14), CREAM),
        detail("M24 74Q26 68 31 65", "#fff", 3, .55),
    ]


def art_docs(c="#E8506E"):
    return [
        fill("M24 12H58L78 32V82Q78 88 72 88H24Q18 88 18 82V18Q18 12 24 12Z", CREAM),
        fill("M58 12V28Q58 32 62 32H78Z", c, 2.6),
        fill("M27 42H53V50H27Z", c, 2.4),
        detail("M27 61H69M27 71H69M27 80H52", INK, 3, .35),
    ]


def art_more(c="#FF9A4D"):
    return [
        fill("M20 14H76Q82 14 82 20V76Q82 82 76 82H20Q14 82 14 76V20Q14 14 20 14Z", c),
        fill(circ(29, 48, 6.5), CREAM, 2.6),
        fill(circ(48, 48, 6.5), CREAM, 2.6),
        fill(circ(67, 48, 6.5), CREAM, 2.6),
        detail("M22 24Q25 21 34 21", "#fff", 3, .6),
    ]


PAGES = [
    ("act", "Activities", art_act, "#FF7A3D", "#FFE6D6", "#7A3008", "the hand sweeps, the crown clicks"),
    ("hab", "Habits", art_hab, "#34D3A3", "#D5F7EA", "#0B5B43", "the check stamps down"),
    ("goal", "Goals", art_goal, "#F0463C", "#FFE0DE", "#7A1D17", "a dart thunks into the bullseye"),
    ("sad", "Sad goal", art_sadgoal, "#F0463C", "#FFE0DE", "#7A1D17", "it sobs, tears roll down"),
    ("set", "Settings", art_set, "#7C6CFF", "#E6E3FF", "#2E2480", "the gear clicks one notch"),
    ("dash", "Dashboard", art_dash, "#3D8BFF", "#DCEBFF", "#17408A", "the tiles pop"),
    ("stat", "Statistics", art_stat, "#9B6BFF", "#EBE2FF", "#3B1E8A", "the bars pop"),
    ("learn", "Learn", art_learn, "#FFC23D", "#FFF0C9", "#6B4A00", "the book pops"),
    ("xfer", "Transfer", art_xfer, "#19B8AE", "#D2F3F0", "#0B5C57", "the arrows pop"),
    ("users", "Users", art_users, "#3D8BFF", "#DCEBFF", "#17408A", "the pair pops"),
    ("docs", "Articles", art_docs, "#E8506E", "#FFDDE4", "#7A1730", "the page pops"),
    ("more", "More", art_more, "#FF9A4D", "#FFE9D6", "#7A3A08", "the dots pop"),
]
FX.update({
    "act": ("", sparks([(12, 34, 5.5), (86, 28, 5), (89, 66, 4)])),
    "hab": ("", sparks([(9, 52, 4.5), (88, 12, 5), (91, 54, 4)])),
    "goal": ('<circle class="ring r1" cx="46" cy="54" r="26"/>', sparks([(10, 24, 5), (88, 66, 4.5), (14, 86, 4)])),
    "sad": ("", "".join(f'<circle class="tear k{i + 1}" cx="{x}" cy="{y}" r="2.6"/>' for i, (x, y) in enumerate([(34, 62), (58, 62), (34, 66), (58, 66)]))),
    "set": ("", sparks([(9, 22, 5), (89, 30, 4.5), (87, 84, 4)])),
    **{k: ("", "") for k in ("dash", "stat", "learn", "xfer", "users", "docs", "more")},
})

CSS = """
body{padding:0}
:root{--spring:cubic-bezier(.34,1.56,.64,1)}
.sheet{max-width:1080px;margin:0 auto;padding:1.6rem 1.1rem 5rem;display:grid;gap:2.2rem}
.sheet header p{color:var(--muted-foreground);max-width:62ch;margin-top:.5rem}
.head-row{display:flex;gap:1rem;align-items:flex-end;justify-content:space-between;flex-wrap:wrap}
.tag{display:inline-block;margin-bottom:.7rem;background:var(--brand-ink);color:var(--volt);font:800 .75rem var(--font-ui);letter-spacing:.08em;text-transform:uppercase;padding:.3rem .7rem;border-radius:999px}
.sec{display:grid;gap:.9rem}
.sec>h2{font-size:1.15rem}.sec>p{color:var(--muted-foreground);margin-top:-.5rem;max-width:70ch}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:1rem}
.tile{--soft:#eee;--deep:#222;background:var(--soft);border-radius:var(--r-lg);padding:1.5rem 1rem 1rem;display:grid;justify-items:center;gap:.15rem;position:relative;overflow:hidden;cursor:pointer}
.tile::before{content:"";position:absolute;inset:auto -20% -45% -20%;height:70%;background:radial-gradient(closest-side,rgba(255,255,255,.7),transparent);pointer-events:none}
.tile b{color:var(--deep);font:800 1rem var(--font-display);letter-spacing:-.01em;position:relative;margin-top:.5rem}
.tile small{color:var(--deep);opacity:.75;font-weight:600;position:relative}
[data-theme=dark] .tile{background:color-mix(in srgb,var(--soft) 17%,var(--card))}
[data-theme=dark] .tile b,[data-theme=dark] .tile small{color:var(--foreground)}[data-theme=dark] .tile::before{background:radial-gradient(closest-side,rgba(255,255,255,.07),transparent)}
.stk{display:block;width:56px;height:56px;overflow:visible;filter:drop-shadow(0 3px 0 rgba(15,61,46,.26));
  rotate:var(--tilt,0deg);scale:1;transition:rotate .4s var(--spring),scale .4s var(--spring);position:relative}
[data-theme=dark] .stk{filter:drop-shadow(0 3px 0 rgba(0,0,0,.45))}
.big .stk{width:150px;height:150px;filter:drop-shadow(0 5px 0 rgba(15,61,46,.26))}
.big .tile:nth-child(odd) .stk{--tilt:-5deg}.big .tile:nth-child(even) .stk{--tilt:4deg}
.tile:hover .stk{rotate:0deg;scale:1.1}
.row{display:flex;gap:2rem;flex-wrap:wrap;align-items:flex-start}
.col{display:grid;gap:.6rem}.col small{font-weight:800;color:var(--muted-foreground)}
.picker{display:grid;grid-template-columns:repeat(3,1fr);gap:.6rem;width:min(100%,358px);padding:.9rem;background:var(--card);border:2px solid var(--border);border-radius:var(--r-lg)}
.pk{--soft:#eee;display:grid;justify-items:center;gap:.5rem;padding:.7rem .2rem .6rem;border-radius:18px;border:2px solid var(--border);background:var(--control);
  box-shadow:0 4px 0 var(--control-edge);font:700 .8125rem var(--font-ui);color:var(--foreground);cursor:pointer;
  transition:transform .15s var(--ease),box-shadow .15s var(--ease),background .2s}
.pk .stk{width:56px;height:56px}
.pk:hover{transform:translateY(-1px)}
.pk[aria-pressed=true]{background:var(--soft);border-color:var(--brand-ink);box-shadow:0 4px 0 var(--brand-ink);transform:translateY(-2px)}
[data-theme=dark] .pk[aria-pressed=true]{background:color-mix(in srgb,var(--soft) 20%,var(--card));border-color:var(--volt);box-shadow:0 4px 0 var(--volt-edge)}
.pk[aria-pressed=true] .stk{scale:1.1;rotate:-6deg}
.small-row{display:flex;gap:.9rem;align-items:center;flex-wrap:wrap}
.small-row .stk{width:40px;height:40px}.small-row .stk.s28{width:28px;height:28px}

/* ---- the stickers beside a heading ---- */
.heads{display:grid;gap:1.4rem}
.ph{display:flex;align-items:center;gap:1.1rem;padding:.6rem .8rem;border-radius:var(--r-lg);cursor:pointer;width:fit-content;max-width:100%}
.ph .stk{width:76px;height:76px;flex:none;--tilt:-6deg}
.ph:hover .stk,.ph.go .stk{rotate:0deg;scale:1.08}
.ph h1{font:800 2.25rem/1.05 var(--font-display);letter-spacing:-.02em}
.ph p{color:var(--muted-foreground);margin-top:.3rem}
.ph.sm{gap:.75rem;padding:.4rem .5rem}
.ph.sm .stk{width:48px;height:48px}
.ph.sm h1{font-size:1.625rem}.ph.sm p{font-size:.9375rem;margin-top:.15rem}
.phone{width:min(100%,360px);padding:.8rem;background:var(--card);border:2px solid var(--border);border-radius:var(--r-lg);display:grid;gap:.4rem}

/* ---- select effects: art layers are .fxb (behind) and .fxf (in front); .body is the sticker itself ---- */
.fxb,.fxf{pointer-events:none}
.fxb path,.fxb circle{fill:none;stroke:var(--fx);stroke-linecap:round}
.t-read{--fx:#E8506E}.t-water{--fx:#29B6F6}.t-sleep{--fx:#5B66E8}.t-med{--fx:#6FA27C}.t-apple{--fx:#F0463C}.t-meal{--fx:#A3C21B}.t-jrnl{--fx:#1D6A4E}.t-vit{--fx:#43B04A}
.t-run{--fx:#FF6B3D}.t-cyc{--fx:#3D8BFF}.t-swm{--fx:#19B8AE}.t-yog{--fx:#9B6BFF}.t-gym{--fx:#E0A100}.t-wlk{--fx:#7CC62E}
.body{transform-origin:48px 80px}
.spin,.pl,.pr,.ring,.spark,.hit,.dy,.dust circle,.z1,.z2,.f1,.f2,.f3,.drop,.rip,.pen{transform-box:fill-box;transform-origin:center}
.pg,.sprout{transform-box:fill-box}.pg{transform-origin:0 50%}.sprout{transform-origin:50% 100%}
.wind path,.wave,.ring,.spark,.hit,.dy,.dust circle,.rip,.scr,.steam path,.bird{opacity:0}
.wind path{stroke-width:3.6}

@GO .t-run .body{animation:run-go .85s var(--ease) both}
@GO .t-run .wind path,@GO .t-cyc .wind path{animation:wind .7s ease-out both}
@GO .wind path:nth-child(2){animation-delay:.07s}@GO .wind path:nth-child(3){animation-delay:.14s}
@keyframes run-go{0%{transform:none}22%{transform:translate(-4px,2px) rotate(-6deg)}55%{transform:translate(9px,-7px) rotate(5deg)}100%{transform:none}}
@keyframes wind{0%{opacity:0;translate:14px 0}25%{opacity:1}100%{opacity:0;translate:-14px 0}}

@GO .t-cyc .body{animation:ride .9s var(--ease) both}
@GO .t-cyc .spin{animation:spin .95s cubic-bezier(.2,.7,.2,1) both}
@keyframes ride{0%{transform:none}25%{transform:translate(-3px,0) rotate(-2deg)}60%{transform:translate(8px,0) rotate(2deg)}100%{transform:none}}
@keyframes spin{from{transform:rotate(0)}to{transform:rotate(540deg)}}

.wave{stroke-width:3.2}.wave.w2{stroke-width:2.6}
.dy{fill:#fff;stroke:var(--fx);stroke-width:1.8}
@GO .t-swm .body{animation:bob 1s var(--ease) both}
@GO .t-swm .wave{animation:wave 1.1s ease-out both}
@GO .t-swm .wave.w2{animation-delay:.1s}
@GO .t-swm .dx{animation:dx .85s linear both;animation-delay:calc(var(--d) + .1s)}
@GO .t-swm .dy{animation:dy .85s both;animation-delay:calc(var(--d) + .1s)}
@keyframes bob{0%{transform:none}28%{transform:translate(0,6px) rotate(-3deg)}58%{transform:translate(0,-5px) rotate(2deg)}100%{transform:none}}
@keyframes wave{0%{opacity:0;translate:-10px 0}25%{opacity:1}75%{opacity:1;translate:6px 0}100%{opacity:0;translate:10px 0}}
@keyframes dx{from{translate:0 0}to{translate:var(--dx) 0}}
@keyframes dy{0%{translate:0 0;opacity:0;scale:.4;animation-timing-function:cubic-bezier(.2,.8,.4,1)}12%{opacity:1;scale:1}
  45%{translate:0 var(--dy);animation-timing-function:cubic-bezier(.5,0,.9,.6)}100%{translate:0 12px;opacity:0}}

.ring{stroke-width:3.4}
.spark{fill:var(--fx);stroke:none}
@GO .t-yog .body{animation:breathe 1.2s ease-in-out both}
@GO .ring{animation:aura 1.1s ease-out both}
@GO .ring.r2{animation-delay:.2s}
@GO .spark{animation:rise 1.1s ease-out both}
@GO .spark.s2{animation-delay:.15s}@GO .spark.s3{animation-delay:.3s}@GO .spark.s4{animation-delay:.45s}
@keyframes breathe{0%{transform:none}45%{transform:scale(1.07,1.04)}100%{transform:none}}
@keyframes aura{0%{opacity:1;transform:scale(.72)}100%{opacity:0;transform:scale(1.7)}}
@keyframes rise{0%{opacity:0;transform:translateY(6px) scale(.3)}30%{opacity:1;transform:translateY(0) scale(1)}100%{opacity:0;transform:translateY(-16px) scale(.6)}}

.hit path{fill:none;stroke:var(--fx);stroke-width:3;stroke-linecap:round}
@GO .t-gym .body{animation:lift 1s both}
@GO .t-gym .hit{animation:impact .5s ease-out .5s both}
@keyframes lift{0%{transform:none;animation-timing-function:cubic-bezier(.2,.8,.3,1)}30%{transform:translate(0,-17px) rotate(-5deg);animation-timing-function:cubic-bezier(.6,0,.9,.5)}
  52%{transform:translate(0,1px) scale(1.1,.86);animation-timing-function:cubic-bezier(.22,1,.36,1)}70%{transform:translate(0,-3px) scale(.98,1.04)}100%{transform:none}}
@keyframes impact{0%{opacity:0;transform:scale(.6)}20%{opacity:1}100%{opacity:0;transform:scale(1.3)}}

.dust circle{fill:var(--fx)}
@GO .t-wlk .pl{animation:step .55s var(--ease) both}
@GO .t-wlk .pr{animation:step .55s var(--ease) .28s both}
@GO .t-wlk .dust circle{animation:puff .6s ease-out both}
@GO .t-wlk .dust circle:nth-child(1){animation-delay:.12s}@GO .t-wlk .dust circle:nth-child(2){animation-delay:.2s}
@GO .t-wlk .dust circle:nth-child(3){animation-delay:.4s}@GO .t-wlk .dust circle:nth-child(4){animation-delay:.48s}
@keyframes step{0%{transform:none}40%{transform:translateY(-5px) scale(1.12)}100%{transform:none}}
@keyframes puff{0%{opacity:0;transform:scale(.3)}30%{opacity:.7}100%{opacity:0;transform:translateY(-6px) scale(1.6)}}

/* ---- habit stickers ---- */
@GO .t-read .pg{animation:flutter .75s ease-in-out both}
@keyframes flutter{0%{transform:none}45%{transform:scaleX(.2) skewY(-10deg)}100%{transform:none}}

.rip{fill:none;stroke:#fff;stroke-width:2.6}
@GO .t-water .drop{animation:fall .95s ease-in both}
@GO .t-water .body{animation:slosh .95s ease-out both}
@GO .t-water .rip{animation:rip .95s ease-out both}
@keyframes fall{0%{transform:none;opacity:1}48%{transform:translate(-36px,22px) scale(.8);opacity:1}54%{transform:translate(-36px,22px) scale(.2);opacity:0}84%{transform:none;opacity:0}100%{transform:none;opacity:1}}
@keyframes slosh{0%,48%{transform:none}60%{transform:translateY(2px) scale(1.03,.97)}80%{transform:translateY(-1px) scale(.99,1.01)}100%{transform:none}}
@keyframes rip{0%,48%{opacity:0;transform:scale(.3)}58%{opacity:1}100%{opacity:0;transform:scale(1.7)}}

@GO .t-sleep .body{animation:rock 1.1s ease-in-out both}
@GO .t-sleep .z1{animation:zpop .8s ease-out both}
@GO .t-sleep .z2{animation:zpop .8s ease-out .14s both}
@keyframes rock{0%{transform:none}30%{transform:rotate(-6deg)}65%{transform:rotate(5deg)}100%{transform:none}}
@keyframes zpop{0%{transform:none}35%{transform:translate(2px,-6px) scale(1.3)}100%{transform:none}}

@GO .t-med .body{animation:breathe 1.2s ease-in-out both}
@GO .t-med .sprout{animation:sway 1s ease-in-out both}
@keyframes sway{0%{transform:none}30%{transform:rotate(-10deg)}65%{transform:rotate(8deg)}100%{transform:none}}

@GO .t-apple .body{animation:bounce .9s both}
@keyframes bounce{0%{transform:none;animation-timing-function:cubic-bezier(.2,.8,.3,1)}30%{transform:translate(0,-12px) scale(.96,1.05);animation-timing-function:cubic-bezier(.6,0,.9,.5)}
  55%{transform:scale(1.1,.88);animation-timing-function:cubic-bezier(.22,1,.36,1)}75%{transform:translate(0,-3px) scale(.99,1.02)}100%{transform:none}}

@GO .t-meal .f1{animation:hop .5s ease-out both}
@GO .t-meal .f2{animation:hop .5s ease-out .12s both}
@GO .t-meal .f3{animation:hop .5s ease-out .24s both}
.steam path{fill:none;stroke:var(--fx);stroke-width:3;stroke-linecap:round}
@GO .t-meal .steam path{animation:steam 1s ease-out both}
@GO .t-meal .steam path:nth-child(2){animation-delay:.12s}@GO .t-meal .steam path:nth-child(3){animation-delay:.24s}
@keyframes hop{0%{transform:none}40%{transform:translateY(-8px) scale(1.06)}100%{transform:none}}
@keyframes steam{0%{opacity:0;translate:0 6px}30%{opacity:.9}100%{opacity:0;translate:0 -9px}}

.scr{fill:none;stroke:#D8F45A;stroke-width:3;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1}
@GO .t-jrnl .pen{animation:scribble 1s ease-in-out both}
@GO .t-jrnl .scr{animation:write 1s ease-in-out both}
@keyframes scribble{0%{transform:none}15%{transform:translate(-4px,0)}30%{transform:translate(4px,0)}45%{transform:translate(-4px,0)}60%{transform:translate(4px,0)}78%{transform:translate(-3px,0)}100%{transform:none}}
@keyframes write{0%{opacity:1;stroke-dashoffset:1}70%{opacity:1;stroke-dashoffset:0}100%{opacity:0;stroke-dashoffset:0}}

.t-vit .body{transform-origin:48px 52px}
@GO .t-vit .body{animation:rattle .7s ease-in-out both}
@keyframes rattle{0%{transform:none}15%{transform:rotate(-7deg)}30%{transform:rotate(6deg)}45%{transform:rotate(-5deg)}60%{transform:rotate(4deg)}80%{transform:rotate(-2deg)}100%{transform:none}}

/* ---- habit stickers, batch 2 ---- */
.t-tidy{--fx:#1FA37E}.t-study{--fx:#F0463C}.t-sugar{--fx:#E5383B}.t-outdoors{--fx:#0B4F7A}.t-screen{--fx:#D8F45A}
.t-tidy .body{transform-origin:62px 18px}
@GO .t-tidy .body{animation:sweep .9s ease-in-out both}
@keyframes sweep{0%{transform:none}22%{transform:rotate(-14deg)}50%{transform:rotate(12deg)}78%{transform:rotate(-6deg)}100%{transform:none}}

.hand{transform-box:view-box;transform-origin:68px 65px}
.tom,.slash,.sun,.pwr,.pls{transform-box:fill-box;transform-origin:center}
@GO .t-study .hand{animation:tick .9s cubic-bezier(.5,0,.2,1) both}
@GO .t-study .tom{animation:ding .5s ease-out .7s both}
@GO .t-study .spark{animation-delay:.75s}
@keyframes tick{from{transform:rotate(0)}to{transform:rotate(360deg)}}
@keyframes ding{0%{transform:none}40%{transform:translateY(-6px) rotate(-6deg)}70%{transform:rotate(5deg)}100%{transform:none}}

@GO .t-sugar .slash{animation:slam .5s cubic-bezier(.3,1.4,.5,1) both}
@GO .t-sugar .body{animation:nope .8s ease-in-out .4s both}
.t-sugar .body{transform-origin:48px 48px}
@keyframes slam{0%{opacity:0;transform:scale(1.8)}60%{opacity:1;transform:scale(.94)}100%{opacity:1;transform:none}}
@keyframes nope{0%{transform:none}20%{transform:rotate(-8deg)}40%{transform:rotate(7deg)}60%{transform:rotate(-5deg)}80%{transform:rotate(3deg)}100%{transform:none}}

.bird{fill:none;stroke:var(--fx);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;opacity:0}
@GO .t-outdoors .sun{animation:sunspin 1s cubic-bezier(.3,.7,.2,1) both}
@GO .t-outdoors .bird{animation:fly 1.2s ease-in-out both}
@GO .t-outdoors .bird.b2{animation-delay:.2s}
@keyframes sunspin{0%{transform:rotate(0) scale(1)}40%{transform:rotate(45deg) scale(1.18)}100%{transform:rotate(90deg) scale(1)}}
@keyframes fly{0%{opacity:0;translate:-22px 6px}20%{opacity:1}80%{opacity:1}100%{opacity:0;translate:30px -6px}}

.pls{fill:none;stroke:var(--fx);stroke-width:3;opacity:0}
.flash{fill:#fff;opacity:0}
@GO .t-screen .flash{animation:flash .5s ease-out both}
@GO .t-screen .pwr{animation:pwr .8s cubic-bezier(.34,1.56,.64,1) .25s both}
@GO .t-screen .pls{animation:aura .9s ease-out .25s both}
@keyframes flash{0%{opacity:.9}100%{opacity:0}}
@keyframes pwr{0%{transform:none}40%{transform:scale(1.35)}100%{transform:none}}

/* ---- page stickers: Activities, Habits, Goals ---- */
.t-act{--fx:#FF7A3D}.t-hab{--fx:#1FA37E}.t-goal{--fx:#F0463C}
.shand{transform-box:view-box;transform-origin:48px 58px}
.crown,.chk,.dart{transform-box:fill-box;transform-origin:center}
.t-act .body{transform-origin:48px 58px}
@GO .t-act .crown{animation:press .4s ease-out both}
@GO .t-act .shand{animation:sweepfull 1s cubic-bezier(.3,.7,.2,1) .15s both}
@GO .t-act .body{animation:pop .5s var(--ease) 1s both}
@GO .t-act .spark{animation-delay:1s}
@keyframes press{0%{transform:none}45%{transform:translateY(5px)}100%{transform:none}}
@keyframes sweepfull{from{transform:rotate(0)}to{transform:rotate(360deg)}}
@keyframes pop{0%{transform:none}40%{transform:scale(1.07)}100%{transform:none}}

.chk{opacity:1}
@GO .t-hab .chk{animation:stamp .6s cubic-bezier(.3,1.4,.5,1) both}
@GO .t-hab .body{animation:thud .5s ease-out .22s both}
@GO .t-hab .spark{animation-delay:.3s}
@keyframes stamp{0%{opacity:0;transform:scale(2.1) rotate(-14deg)}55%{opacity:1;transform:scale(.92)}100%{opacity:1;transform:none}}
@keyframes thud{0%{transform:none}35%{transform:translateY(2px) scale(1.02,.98)}100%{transform:none}}

.t-goal .body{transform-origin:46px 54px}
@GO .t-goal .dart{animation:fling .75s cubic-bezier(.2,.8,.3,1) both}
@GO .t-goal .body{animation:thunk .9s ease-out both}
@GO .t-goal .ring{animation-delay:.42s}
@GO .t-goal .spark.s1{animation-delay:.45s}@GO .t-goal .spark.s2{animation-delay:.55s}@GO .t-goal .spark.s3{animation-delay:.65s}
@keyframes fling{0%{opacity:0;transform:translate(30px,-30px)}25%{opacity:1}55%{transform:translate(-3px,3px)}70%{transform:translate(1px,-1px)}100%{opacity:1;transform:none}}
@keyframes thunk{0%,45%{transform:none}55%{transform:rotate(-4deg) scale(.97)}75%{transform:rotate(2deg)}100%{transform:none}}

.t-sad{--fx:#29B6F6}
.t-sad .body{transform-origin:46px 50px}
.tear{transform-box:fill-box;transform-origin:center;opacity:0;fill:#7FD3FF;stroke:var(--fx);stroke-width:1.6}
@GO .t-sad .body{animation:sob 1s ease-in-out both}
@GO .t-sad .tear{animation:cry 1s ease-in both}
@GO .t-sad .tear.k2{animation-delay:.12s}@GO .t-sad .tear.k3{animation-delay:.45s}@GO .t-sad .tear.k4{animation-delay:.57s}
@keyframes sob{0%,100%{transform:none}20%{transform:translateY(2px) scale(1.02,.96)}40%{transform:translateY(-1px)}60%{transform:translateY(2px) scale(1.02,.96)}80%{transform:translateY(-1px)}}
@keyframes cry{0%{opacity:0;translate:0 -4px;scale:.5}20%{opacity:1;scale:1}100%{opacity:0;translate:0 24px}}

.t-set{--fx:#7C6CFF}
.cog{transform-box:fill-box;transform-origin:center}
@GO .t-set .cog{animation:cogturn .8s cubic-bezier(.3,.8,.3,1) both}
@GO .t-set .spark{animation-delay:.5s}
.t-dash .body,.t-stat .body,.t-learn .body,.t-xfer .body,.t-users .body,.t-docs .body{transform-origin:48px 50px}
@GO .t-dash .body,@GO .t-stat .body,@GO .t-learn .body,@GO .t-xfer .body,@GO .t-users .body,@GO .t-docs .body{animation:pop .5s var(--ease) both}
@keyframes cogturn{0%{transform:none}55%{transform:rotate(52deg)}78%{transform:rotate(42deg)}100%{transform:rotate(45deg)}}

@media (prefers-reduced-motion:reduce){.stk,.pk{transition:none}.fxb,.fxf{display:none}.body,.spin,.pl,.pr,.pg,.sprout,.z1,.z2,.f1,.f2,.f3,.pen,.drop,.tom,.hand,.slash,.sun,.pwr,.shand,.crown,.chk,.dart,.cog{animation:none!important}}
""".replace("@GO", ":is(.tile:hover,.tile.go,.pk[aria-pressed=true])")

JS = """<script>
(function(){
function replay(t){t.classList.remove('go');void t.offsetWidth;t.classList.add('go');clearTimeout(t._t);t._t=setTimeout(function(){t.classList.remove('go')},1600)}
var tiles=document.querySelectorAll('.tile,.ph');
tiles.forEach(function(t){t.addEventListener('click',function(){replay(t)})});
var all=document.getElementById('playall');if(all)all.addEventListener('click',function(){tiles.forEach(replay)});
document.querySelectorAll('.picker').forEach(function(p){p.addEventListener('click',function(e){
var b=e.target.closest('.pk');if(!b)return;p.querySelectorAll('.pk').forEach(function(x){x.setAttribute('aria-pressed','false')});void p.offsetWidth;b.setAttribute('aria-pressed','true')})});
if(location.hash==='#play')tiles.forEach(function(t){t.classList.add('go')});
})();
</script>"""


def standalone(t):
    name, items = t[1], t[2](t[3])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-label="{name}">'
            f'<title>{name}</title><g transform="translate(0 3)" opacity=".26">{cut_pass(items, INK)}</g>'
            f'{cut_pass(items)}{front_pass(items)}</svg>\n')


def art_of(t):
    return sticker(t[2](t[3]), t[0], FX[t[0]])


def tile(t):
    return f'<div class="tile" style="--soft:{t[4]};--deep:{t[5]}">{art_of(t)}<b>{t[1]}</b><small>{t[6]}</small></div>'


def picker(selected=0):
    out = ""
    for i, t in enumerate(TYPES):
        out += (f'<button type="button" class="pk" style="--soft:{t[4]}" aria-pressed="{"true" if i == selected else "false"}">'
                f'{art_of(t)}{t[1]}</button>')
    return f'<div class="picker" role="group" aria-label="Type">{out}</div>'


SUBS = {"act": "Every session you have logged.", "hab": "Tap a day to tick it off.", "goal": "What you are aiming for.",
        "sad": "Nothing reached yet.", "set": "Make WellTrack yours.",
        "dash": "Your day at a glance.", "stat": "Your weeks in numbers.", "learn": "Short reads that help.",
        "xfer": "Move your data in and out.", "users": "Everyone who signed up.", "docs": "What the Learn page shows.",
        "more": "Everything else."}


def heads(small=False):
    return "".join(
        f'<div class="ph{" sm" if small else ""}" role="group" aria-label="{t[1]}">{art_of(t)}<div><h1>{t[1]}</h1><p>{SUBS[t[0]]}</p></div></div>'
        for t in PAGES)


def sheet():
    big = "".join(tile(t) for t in TYPES)
    habits = "".join(tile(t) for t in HABITS)
    small = "".join(sticker(t[2](t[3])) for t in TYPES + HABITS)
    tiny = small.replace('class="stk"', 'class="stk s28"')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0F3D2E"><title>Stickers · WellTrack</title>
<script src="theme.js"></script><link rel="stylesheet" href="globals.css"><style>{CSS.replace(":is(.tile:hover,.tile.go,.pk[aria-pressed=true])", ":is(.tile:hover,.tile.go,.pk[aria-pressed=true],.ph:hover,.ph.go)")}</style></head><body>
<main class="sheet">
<header><div class="head-row"><div><span class="tag">Sticker set</span><h1>Stickers</h1></div><button class="btn sm" id="playall" type="button">Play all effects</button></div>
<p>Die-cut objects drawn as SVG: six activity types and thirteen habits. Each has its own select effect: hover or click a tile, or press a picker button. Flip the theme to check dark mode.</p></header>
<section class="sec big" aria-labelledby="a"><h2 id="a">Activity types</h2><p>Chunky ink outline, flat fill in each type's colour, white cut border, hard shadow, a slight tilt. The effect plays once on select and stays out of the way.</p><div class="grid">{big}</div></section>
<section class="sec big" aria-labelledby="h"><h2 id="h">Habits</h2><p>Same drawing system, so a habit row and an activity row look like one product. Effects would play when the habit is ticked.</p><div class="grid">{habits}</div></section>
<section class="sec" aria-labelledby="p"><h2 id="p">Page stickers</h2><p>One per screen, beside the title: Activities, Habits, Goals. Same ink outline, die-cut border and hard shadow as the rest. Hover or click a heading to play it.</p>
<div class="row"><div class="heads">{heads()}</div><div class="phone">{heads(True)}</div></div></section>
<section class="sec" aria-labelledby="c"><h2 id="c">In the type picker, at phone width</h2><p>Press a tile: it lifts, its sticker swells and its effect plays.</p>
<div class="row"><div class="col">{picker()}</div></div></section>
<section class="sec" aria-labelledby="d"><h2 id="d">Even smaller</h2><p>List rows, habit rows and the dashboard recent list would use 40 and 28 px.</p>
<div class="col"><div class="small-row">{small}</div><div class="small-row">{tiny}</div></div></section>
</main>{JS}</body></html>"""


ASSETS = Path(__file__).resolve().parents[2] / "frontend/src/assets/illustrations/stickers"

if __name__ == "__main__":
    here = Path(__file__).parent
    (here / "stickers.html").write_text(sheet(), encoding="utf-8")
    ASSETS.mkdir(parents=True, exist_ok=True)
    for t in TYPES + HABITS + PAGES:
        (ASSETS / f"{t[1].lower().replace(' ', '-')}.svg").write_text(standalone(t), encoding="utf-8")
    print("wrote stickers.html and", len(TYPES + HABITS + PAGES), "svgs to", ASSETS)
