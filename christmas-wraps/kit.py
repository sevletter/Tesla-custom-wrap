"""Shared shapes and panel layout for the Model Y Premium (2025+) wraps.

Artwork is drawn upright and then placed on the template:
  side      nose to the right; the body spans about x 20-910, y 693-970.
            It is mirrored for the left of the car.
  hood      as seen from in front of the car; x 378-647, y 106-335.
  bumper    template coordinates, y 0-120.
  tail      template coordinates, y 865-1015.
"""
import math, random

SIZE = 1024
BELT = [(0, 800), (230, 787), (430, 785), (677, 760), (920, 690)]   # bottom of the windows
SILL = [(0, 975), (320, 952), (677, 914), (920, 860)]               # bottom of the doors


def _at(line, x):
    for (x0, y0), (x1, y1) in zip(line, line[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return line[-1][1]


def lane(f, x):
    """Height on the car side: f=0 at the windows, f=1 at the sill."""
    return _at(BELT, x) * (1 - f) + _at(SILL, x) * f


def band(f0, f1, fill, x0=0, x1=920):
    xs = [x0 + (x1 - x0) * i / 60 for i in range(61)]
    pts = [(x, lane(f0, x)) for x in xs] + [(x, lane(f1, x)) for x in reversed(xs)]
    return poly(pts, fill)


def scallops(f, r, fill, up=False, x0=0, x1=920, vary=False):
    """A fluffy or dripping edge."""
    out, x, i = [], x0, 0
    while x < x1:
        q = r * (1, 1.5, .8, 1.25)[i % 4] if vary else r
        out.append(f'<ellipse cx="{x:.1f}" cy="{lane(f, x):.1f}" rx="{r}" ry="{q:.1f}" fill="{fill}"/>')
        x += r * 1.65
        i += 1
    return "".join(out)


def poly(pts, fill):
    return f'<polygon fill="{fill}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}"/>'


def circle(x, y, r, fill):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'


def rect(x, y, w, h, fill, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'


def path(d, fill="none", stroke="none", w=0):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def put(art, x, y, s=1, rot=0, flip=False):
    """Place artwork whose own centre is at (0, 0)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) '
            f'scale({-s if flip else s} {s})">{art}</g>')


def star(x, y, r, fill, rot=0, inner=.5, n=5):
    return poly([(x + (r if i % 2 == 0 else r * inner) * math.cos(math.radians(rot - 90 + 180 / n * i)),
                  y + (r if i % 2 == 0 else r * inner) * math.sin(math.radians(rot - 90 + 180 / n * i)))
                 for i in range(2 * n)], fill)


def snowflake(x, y, r, color, w=None, rot=0):
    d = ""
    for i in range(6):
        a = math.radians(60 * i + rot)
        d += f"M0 0L{r * math.cos(a):.1f} {r * math.sin(a):.1f}"
        for off in (-.75, .75):
            bx, by = .55 * r * math.cos(a), .55 * r * math.sin(a)
            d += f"M{bx:.1f} {by:.1f}l{.36 * r * math.cos(a + off):.1f} {.36 * r * math.sin(a + off):.1f}"
    return f'<g transform="translate({x} {y})">{path(d, stroke=color, w=w or max(1.8, r * .13))}</g>'


def snow(n, box, fill, seed, r=(1.2, 2.8)):
    rnd = random.Random(seed)
    return "".join(circle(rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]),
                          round(rnd.uniform(*r), 1), fill) for _ in range(n))


def tree(x, base, h, fill, trunk="#7a4f2c", tip=None, balls=()):
    """Three-tier fir with its trunk standing on y = base."""
    w = h * .36
    out = rect(x - h * .05, base - h * .14, h * .1, h * .14, trunk)
    for top, bot, k in ((.36, .88, 1), (.17, .62, .8), (0, .38, .58)):
        out += path(f"M{x} {base - h + top * h:.1f}L{x + w * k:.1f} {base - h + bot * h:.1f}"
                    f"H{x - w * k:.1f}Z", fill, fill, h * .03)
    spots = ((-.12, .3), (.1, .33), (-.18, .54), (.02, .5), (.2, .56), (-.24, .8), (-.05, .74), (.12, .8), (.27, .82))
    for i, (dx, dy) in enumerate(spots if balls else ()):
        out += circle(x + dx * h, base - h + dy * h, round(h * .032, 1), balls[i % len(balls)])
    if tip:
        out += star(x, base - h, h * .1, tip)
    return out


def bow(fill, shade):
    """Ribbon bow, about 120 x 80."""
    return (path("M-6 6L-34 46L-22 44L-16 54L6 10Z", shade) + path("M6 6L34 46L22 44L16 54L-6 10Z", shade)
            + path("M0 0C-20 -36 -58 -38 -58 -8C-58 22 -22 22 0 0Z", fill)
            + path("M0 0C20 -36 58 -38 58 -8C58 22 22 22 0 0Z", fill)
            + path("M-12 -3C-24 -20 -44 -22 -44 -8C-44 6 -26 8 -12 -3Z", shade)
            + path("M12 -3C24 -20 44 -22 44 -8C44 6 26 8 12 -3Z", shade)
            + rect(-11, -12, 22, 23, fill, 7))


def buckle(w, h, gold, dark):
    t = h * .17
    return rect(-w / 2, -h / 2, w, h, gold, h * .12) + rect(-w / 2 + t, -h / 2 + t, w - 2 * t, h - 2 * t, dark, 2)


def candy_cane(red="#d8393f", white="#ffffff"):
    """About 50 x 110."""
    d = "M-14 52V-22C-14 -52 28 -52 28 -22V-14"
    return (path(d, stroke=white, w=17)
            + f'<path d="{d}" fill="none" stroke="{red}" stroke-width="17" stroke-dasharray="11 11"/>')


def gumdrop(x, base, w, fill):
    return (path(f"M{x - w / 2} {base}V{base - w * .5}A{w / 2} {w / 2} 0 0 1 {x + w / 2} {base - w * .5}V{base}Z", fill)
            + circle(x - w * .14, base - w * .6, round(w * .08, 1), "#ffffff"))


def reindeer(coat="#9b6a43", dark="#5f3d26", nose="#2b1c12", collar="#df4b47"):
    """Galloping to the right, about 110 x 105."""
    legs = "M17 14L36 27L47 21M12 16L27 36L38 38M-28 14L-41 30L-54 27M-22 16L-32 38L-45 42"
    antler = "M29 -34C25 -45 17 -46 14 -56M25 -43L34 -52M19 -48L8 -47"
    return (path(antler, stroke=dark, w=4) + path(legs, stroke=dark, w=6.5)
            + path("M-33 -1L-42 -8", stroke="#ffffff", w=6)
            + rect(-36, -8, 60, 27, coat, 13) + path("M6 0L24 -30L38 -24L24 12Z", coat, coat, 3)
            + f'<ellipse cx="37" cy="-26" rx="15" ry="8.5" fill="{coat}" transform="rotate(18 37 -26)"/>'
            + path("M27 -33L15 -36L22 -28Z", coat, coat, 3) + path("M13 -11L29 -4", stroke=collar, w=5.5)
            + circle(39, -28, 1.9, "#1d1510") + circle(51, -21, 5 if nose == "#df4b47" else 3.6, nose))


SLEIGH = """<g transform="translate(-587 -435)">
<path fill="#bf8850" d="M209 132H367L333 221C440 262 506 312 506 420V530H85V400C80 300 140 262 243 221Z"/>
<path fill="#df4b47" d="M473 530C480 420 540 365 664 365C785 365 840 420 856 530Z"/>
<path fill="#f0caa6" d="M575 240H780V340H575Z"/>
<path fill="#fff" d="M558 279Q676 362 795 279C828 402 790 489 692 489C586 489 528 392 558 279Z"/>
<path fill="#df4b47" d="M450 105C530 25 735 10 786 192H559C557 105 520 72 450 105Z"/>
<rect fill="#fff" x="530" y="182" width="294" height="73" rx="36.5"/><circle fill="#fff" cx="436" cy="142" r="50"/>
<path fill="#f5ca59" d="M52 385C110 480 200 514 390 514H810C930 514 930 384 1066 384C1124 384 1126 466 1064 466C1058 620 990 709 840 709H280C120 709 48 560 52 385Z"/>
<path fill="none" stroke="#fff" stroke-width="45" d="M333 705V799M738 705V799"/>
<path fill="none" stroke="#fff" stroke-width="45" stroke-linecap="round" d="M130 799H960C1080 799 1120 730 1086 660"/></g>"""


def layout(base, side="", hood="", bumper="", tail="", mirrors=None, rails=None):
    right = f'<g transform="matrix(0 -1 1 0 0 {SIZE})">{side}</g>'
    clip = "M692 105H1024V1024H728V415H757V370L735 350Z"
    rail = "M676 345H640L625 560L655 815L690 970H728V800L690 805L655 560Z"
    halves = (f'<g clip-path="url(#side)">{right}</g><path d="{rail}" fill="{rails or base}"/>'
              f'<path d="M674 360H732L755 387L732 412H674Z" fill="{mirrors or base}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" width="{SIZE}" height="{SIZE}">
<defs><clipPath id="side"><path d="{clip}"/></clipPath>
<clipPath id="hood"><rect x="365" y="103" width="294" height="240"/></clipPath>
<clipPath id="bumper"><path d="M230 0H795V125H722L706 111.5L640 108L605 103H419L384 108L318 111.5L302 125H230Z"/></clipPath>
<clipPath id="tail"><rect x="350" y="866" width="316" height="158"/></clipPath></defs>
<rect width="{SIZE}" height="{SIZE}" fill="{base}"/>
<g>{halves}</g>
<g transform="matrix(-1 0 0 1 {SIZE} 0)">{halves}</g>
<g clip-path="url(#hood)"><g transform="rotate(180 512 222)">{hood}</g></g>
<g clip-path="url(#bumper)">{bumper}</g>
<g clip-path="url(#tail)">{tail}</g>
</svg>"""
