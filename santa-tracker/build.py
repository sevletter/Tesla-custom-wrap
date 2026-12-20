#!/usr/bin/env python3
"""Build the Santa Tracker wrap for the Model Y Premium (2025+).

Writes Santa_Tracker.svg (editable artwork) and Santa_Tracker.png (the wrap).
Needs Pillow, plus Node with Playwright to rasterise the SVG.
"""
import math, pathlib, subprocess
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "modely-2025-premium" / "template.png"
SIZE = 1024

# Colours sampled from the widget screenshot
GREEN, GOLD, RED = "#22362a", "#f5ca59", "#df4b47"
SACK, SKIN, GREY, WHITE = "#bf8850", "#f0caa6", "#6d7d73", "#ffffff"

HEAD = f"""
<path fill="{SKIN}" d="M575 240H780V340H575Z"/>
<path fill="{WHITE}" d="M558 279Q676 362 795 279C828 402 790 489 692 489C586 489 528 392 558 279Z"/>
<path fill="{RED}" d="M450 105C530 25 735 10 786 192H559C557 105 520 72 450 105Z"/>
<rect fill="{WHITE}" x="530" y="182" width="294" height="73" rx="36.5"/>
<circle fill="{WHITE}" cx="436" cy="142" r="50"/>"""
SLEIGH = f"""
<path fill="{SACK}" d="M209 132H367L333 221C440 262 506 312 506 420V530H85V400C80 300 140 262 243 221Z"/>
<path fill="{RED}" d="M473 530C480 420 540 365 664 365C785 365 840 420 856 530Z"/>
{HEAD}
<path fill="{GOLD}" d="M52 385C110 480 200 514 390 514H810C930 514 930 384 1066 384C1124 384 1126 466 1064 466C1058 620 990 709 840 709H280C120 709 48 560 52 385Z"/>
<path fill="none" stroke="{WHITE}" stroke-width="45" d="M333 705V799M738 705V799"/>
<path fill="none" stroke="{WHITE}" stroke-width="45" stroke-linecap="round" d="M130 799H960C1080 799 1120 730 1086 660"/>"""


def star(x, y, r, rot=0):
    pts = []
    for i in range(10):
        a = math.radians(rot - 90 + 36 * i)
        q = r if i % 2 == 0 else r * .5
        pts.append(f"{x + q * math.cos(a):.2f},{y + q * math.sin(a):.2f}")
    return f'<polygon fill="{WHITE}" points="{" ".join(pts)}"/>'


def trail(knots, gap, r, gold_until):
    """Evenly spaced dots along a Catmull-Rom curve; grey past x = gold_until."""
    k = [knots[0], *knots, knots[-1]]
    curve = []
    for a, b, c, d in zip(k, k[1:], k[2:], k[3:]):
        for i in range(200):
            t = i / 200
            curve.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t
                + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    dots, dist, prev = [curve[0]], 0, curve[0]
    for p in curve:
        dist += math.dist(p, prev)
        prev = p
        if dist >= gap:
            dots.append(p)
            dist = 0
    return "".join(f'<circle fill="{GOLD if x <= gold_until else GREY}" '
                   f'cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>' for x, y in dots)


# Side artwork, drawn upright with the car's nose to the right.
SIDE = (trail([(22, 905), (110, 858), (225, 832), (330, 868), (430, 908), (545, 918),
               (640, 888), (700, 822), (762, 773)], 19, 4.2, 640)
        + star(791, 755, 20, 8)
        + f'<g transform="translate(541 838) rotate(-7) scale(.15) translate(-587 -435)">{SLEIGH}</g>')
# Tailgate: the widget in miniature.
TAIL = (trail([(415, 1003), (512, 995), (592, 1002)], 11.5, 2.4, 540)
        + star(609, 1001, 9)
        + f'<g transform="translate(512 968) scale(.052) translate(-587 -435)">{SLEIGH}</g>')
# Hood: Santa upright for someone standing in front of the car.
HOOD = (f'<g transform="translate(512 222) rotate(180) scale(.40) translate(-650 -270)">'
        f'<path fill="{RED}" d="M455 700C455 440 540 365 664 365C790 365 865 440 865 700Z"/>{HEAD}</g>')
BUMPER = trail([(275, 92), (380, 72), (512, 66), (644, 72), (749, 92)], 19, 4.2, 9999)

RIGHT = f'<g transform="matrix(0 -1 1 0 0 {SIZE})">{SIDE}</g>'
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" width="{SIZE}" height="{SIZE}">
<rect width="{SIZE}" height="{SIZE}" fill="{GREEN}"/>
<g id="right-side">{RIGHT}</g>
<g id="left-side" transform="matrix(-1 0 0 1 {SIZE} 0)">{RIGHT}</g>
<clipPath id="hood-area"><rect x="360" y="103" width="300" height="240"/></clipPath>
<g id="hood" clip-path="url(#hood-area)">{HOOD}</g>
<g id="front-bumper">{BUMPER}</g>
<g id="tailgate">{TAIL}</g>
<g id="mirrors" fill="{RED}"><path d="M266 388L290 360H347V412H290Z"/><path d="M755 387L732 360H674V412H732Z"/></g>
</svg>"""
(HERE / "Santa_Tracker.svg").write_text(svg)

png = HERE / "Santa_Tracker.png"
subprocess.run(["node", "-e", """
const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1024,height:1024}});
await p.setContent('<style>body{margin:0}svg{display:block}</style>'+fs.readFileSync(process.argv[1],'utf8'));
await p.screenshot({path:process.argv[2]});await b.close()})()""",
                str(HERE / "Santa_Tracker.svg"), str(png)], check=True)
img = Image.open(png).convert("RGBA")
img.putalpha(Image.open(TEMPLATE).convert("RGBA").getchannel("A"))  # keep only the body panels
img.save(png, optimize=True)
print(png.name, img.size, png.stat().st_size, "bytes")
