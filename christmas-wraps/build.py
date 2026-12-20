#!/usr/bin/env python3
"""Build the Christmas wraps. Needs Pillow, plus Node with Playwright.

python3 build.py            builds all of them
python3 build.py Gift_Wrap  builds only the ones named
"""
import json, math, pathlib, subprocess, sys
from PIL import Image
from kit import *

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "modely-2025-premium" / "template.png"
WHITE, GOLD, RED = "#ffffff", "#f5ca59", "#df4b47"


def reindeer_team():
    navy, coat, dark = "#1f2d4d", "#a87549", "#6b452b"
    team = [(484, 852, .64), (562, 840, .64), (638, 823, .64), (742, 768, .64)]
    side = snow(75, (20, 700, 910, 960), "#8d9bbd", 4, (1, 2.2))
    side += path("M440 866C520 850 620 835 742 768", stroke=GOLD, w=2.6)
    side += put(SLEIGH, 391, 866, .122, -5)
    for i, (x, y, s) in enumerate(team):
        side += put(reindeer(coat, dark, RED if i == 3 else "#24160e", GOLD if i % 2 else RED), x, y, s, -9)
    side += circle(150, 822, 32, GOLD) + circle(164, 813, 28, navy) + star(192, 806, 8, WHITE) + star(843, 737, 9, WHITE)
    antler = "M-24 -52C-34 -78 -66 -72 -70 -104M-43 -73L-38 -100M-59 -80L-86 -84"
    face = (path(antler, stroke=GOLD, w=9) + put(path(antler, stroke=GOLD, w=9), 0, 0, flip=True)
            + path("M-38 -36C-60 -58 -84 -50 -88 -40C-74 -24 -52 -20 -38 -24Z", coat)
            + path("M38 -36C60 -58 84 -50 88 -40C74 -24 52 -20 38 -24Z", coat)
            + path("M-42 -30C-42 -72 42 -72 42 -30C42 0 34 22 32 40C28 72 -28 72 -32 40C-34 22 -42 0 -42 -30Z", coat)
            + path("M-30 36C-30 6 30 6 30 36C30 70 -30 70 -30 36Z", "#d9b48c")
            + circle(-19, -18, 6, "#24160e") + circle(19, -18, 6, "#24160e") + circle(0, 26, 19, RED)
            + circle(-6, 19, 4.5, "#f59a94"))
    hood = snow(35, (380, 110, 645, 335), "#8d9bbd", 8, (1, 2.2)) + put(face, 512, 250, 1.08)
    tail = put(SLEIGH, 440, 975, .05) + path("M465 976H590", stroke=GOLD, w=1.6)
    tail += "".join(put(reindeer(coat, dark, RED if i == 2 else "#24160e"), 498 + 42 * i, 973, .36) for i in range(3))
    return layout(navy, side, hood, snow(40, (240, 10, 780, 115), "#8d9bbd", 6, (1, 2.2)), tail, RED, GOLD)


def ginger_man(dough="#c98447"):
    """About 120 x 170, iced."""
    body = "M0 -34V30M0 -14L-44 -26M0 -14L44 -26M-4 28L-24 66M4 28L24 66"
    def shape(c, g):
        return path(body, stroke=c, w=38 + g) + circle(0, -56, 34 + g / 2, c)
    return (shape(WHITE, 8) + shape(dough, 0) + circle(-12, -62, 4.5, "#4a2814") + circle(12, -62, 4.5, "#4a2814")
            + path("M-15 -47Q0 -33 15 -47", stroke=WHITE, w=4.5) + circle(0, -14, 5.5, RED) + circle(0, 6, 5.5, "#4fa66a")
            + path("M-51 -40L-45 -12M51 -40L45 -12M-37 55L-14 65M37 55L14 65", stroke=WHITE, w=4.5))


def gingerbread():
    base, sweets = "#8a4f2a", [RED, "#4fa66a", GOLD, "#e98bb0", "#6bb7d6"]
    side = band(-.5, .09, WHITE) + scallops(.09, 12, WHITE, vary=True)
    side += band(.93, 1.2, WHITE) + scallops(.93, 9, WHITE)
    side += "".join(gumdrop(x, lane(.91, x) + 1, 19, sweets[i % 5]) for i, x in enumerate(range(335, 500, 27)))
    side += put(ginger_man(), 590, 856, .68, -5)
    house = (path("M-40 45V-8L0 -45L40 -8V45Z", "#c98447", WHITE, 4) + path("M-50 2L0 -45L50 2", stroke=WHITE, w=9)
             + rect(-10, 15, 20, 29, RED, 8) + rect(-31, 10, 14, 14, GOLD, 2) + rect(17, 10, 14, 14, GOLD, 2)
             + circle(0, -13, 7, "#6bb7d6"))
    side += put(house, 385, 853, .88, -3)
    side += put(candy_cane(), 484, 857, .72, -14) + put(candy_cane(), 278, 842, .55, 12)
    side += "".join(circle(x, y, 6.5, sweets[i % 5]) for i, (x, y) in enumerate(
        [(95, 850), (125, 873), (150, 836), (180, 858), (212, 835), (730, 775), (762, 757), (800, 762), (832, 735), (700, 808)]))
    icing = "".join(circle(385 + i * 21, 136 + 24 * (abs(i - 6) / 6) ** 2 * -1 + 8, (13, 17, 11, 15)[i % 4], WHITE) for i in range(13))
    hood = rect(365, 90, 294, 40, WHITE) + icing + put(ginger_man(), 512, 249, .98)
    hood += "".join(circle(x, y, 7, sweets[i % 5]) for i, (x, y) in enumerate(
        [(412, 190), (432, 245), (428, 300), (612, 190), (592, 245), (596, 300)]))
    bumper = "".join(gumdrop(x, 96, 20, sweets[i % 5]) for i, x in enumerate(range(302, 740, 30)))
    bumper += rect(230, 94, 566, 30, WHITE)
    tail = rect(350, 860, 316, 26, WHITE) + "".join(circle(360 + 21 * i, 886, (10, 13, 9)[i % 3], WHITE) for i in range(15))
    tail += put(ginger_man(), 512, 979, .36) + "".join(gumdrop(x, 1000, 20, sweets[i % 5]) for i, x in enumerate((425, 455, 569, 599)))
    return layout(base, side, hood, bumper, tail, WHITE, WHITE)


def gift_wrap():
    base, gold, shade = "#bf2f38", "#f5ca59", "#d9a636"
    def dots(x0, y0, x1, y1, s=26):
        return "".join(star(x, y, 5, "#e2676a") if (r + c) % 2 else circle(x, y, 2.6, "#e2676a")
                       for r, y in enumerate(range(y0, y1, s)) for c, x in enumerate(range(x0, x1, s)))
    side = dots(15, 700, 915, 970) + band(.42, .6, gold) + band(.45, .47, shade) + band(.55, .57, shade)
    side += path("M555 730L573 960", stroke=gold, w=30) + path("M545 730L563 960M565 730L583 960", stroke=shade, w=3)
    side += put(bow(gold, shade), 564, lane(.5, 564), 1.05, -6)
    tag = path("M-32 -15H20L34 0L20 15H-32Z", "#fff6e3") + circle(22, 0, 3.5, base)
    side += path("M546 858Q524 862 513 886", stroke="#fff6e3", w=2) + put(tag + put(tree(0, 13, 25, "#2f7a4d"), -8, 0), 496, 893, .78, -14)
    hood = dots(380, 112, 650, 340)
    hood += rect(495, 100, 34, 240, gold) + rect(365, 208, 294, 34, gold)
    hood += "".join(rect(x, 100, 3, 240, shade) for x in (501, 520)) + "".join(rect(365, y, 294, 3, shade) for y in (214, 233))
    hood += put(bow(gold, shade), 512, 224, 1.5)
    bumper = dots(240, 12, 790, 120) + rect(495, 0, 34, 122, gold) + rect(501, 0, 3, 122, shade) + rect(520, 0, 3, 122, shade)
    tail = dots(360, 872, 660, 1015) + rect(495, 860, 34, 164, gold) + rect(501, 860, 3, 164, shade) + rect(520, 860, 3, 164, shade)
    tail += rect(350, 968, 316, 16, gold) + put(bow(gold, shade), 512, 974, .62)
    return layout(base, side, hood, bumper, tail, gold, gold)


def candy_cane_wrap():
    red, green, white = "#d2323a", "#2f8a55", "#fffaf5"
    def stripes(x0, x1, y0, y1, slope, step=78):
        out, h = "", y1 - y0
        for x in range(x0 - int(abs(slope) * h) - step, x1 + int(abs(slope) * h) + step, step):
            for off, w, c in ((0, 32, red), (43, 5, green), (55, 5, red)):
                a = x + off
                out += poly([(a, y1), (a + w, y1), (a + w + slope * h, y0), (a + slope * h, y0)], c)
        return out
    def chevrons(y0, y1, step=78, d=.75):
        out = ""
        for y in range(y0 - 300, y1 + 100, step):
            for off, w, c in ((0, 32, red), (43, 5, green), (55, 5, red)):
                a = y + off
                out += poly([(512, a + 147 * d), (670, a - 11 * d), (670, a - 11 * d + w), (512, a + 147 * d + w),
                             (354, a - 11 * d + w), (354, a - 11 * d)], c)
        return out
    left = f'<clipPath id="bl"><rect x="230" y="0" width="282" height="124"/></clipPath><g clip-path="url(#bl)">{stripes(230, 512, 0, 124, .8)}</g>'
    bumper = left + f'<g transform="matrix(-1 0 0 1 1024 0)">{left}</g>'
    return layout(white, stripes(0, 920, 680, 985, .8), chevrons(100, 340), bumper,
                  stripes(350, 666, 866, 1024, .8), red, red)


def ugly_sweater():
    red, white, green, cell = "#b3262f", "#fdf3e4", "#1f5b3f", 5
    TREE = ["....#....", "...###...", "..#####..", "...###...", "..#####..", ".#######.", "#########", "....#...."]
    DEER = ["#.#..#.#...", ".##..##....", "..#..#.....", "..####.....", "..#.##.....", "#####......", "..###.....#",
            "..#########", "..########.", "..########.", "..#.#..#.#.", "..#.#..#.#.", "..#.#..#.#."]
    FLAKE = ["...#...", ".#.#.#.", "..###..", "#######", "..###..", ".#.#.#.", "...#..."]
    HEART = [".##.##.", "#######", "#######", ".#####.", "..###..", "...#..."]
    ZIG = ["#...#...", ".#.#.#.#", "..#...#."]
    CHECK = ["#.#.", ".#.#"]
    def grid(rows, x, y, c, k=cell):
        """Knitted cells, drawn as run-length rows."""
        d = ""
        for r, row in enumerate(rows):
            i = 0
            while i < len(row):
                j = i
                while j < len(row) and row[j] == "#":
                    j += 1
                if j > i:
                    d += f"M{x + i * k} {y + r * k}h{(j - i) * k}v{k}h{-(j - i) * k}z"
                i = max(j, i + 1)
        return f'<path d="{d}" fill="{c}" shape-rendering="geometricPrecision"/>'
    def rep(rows, x0, x1, y, c, gap=0, k=cell):
        n = len(rows[0]) + gap
        return "".join(grid(rows, x, y, c, k) for x in range(x0, x1, n * k))
    def knit(x0, y0, x1, y1):
        d = "".join(f"M{x} {y}l2.5 2.5l2.5 -2.5" for y in range(y0, y1, 5) for x in range(x0, x1, 5))
        return f'<path d="{d}" fill="none" stroke="#000" stroke-opacity=".17" stroke-width="1"/>'
    s = rep(ZIG, -60, 1000, 768, white) + rect(-60, 790, 1080, 80, green)
    s += rect(-60, 790, 1080, 5, white) + rect(-60, 865, 1080, 5, white)
    x = -40
    while x < 980:
        s += grid([r[::-1] for r in DEER], x, 797, white) + grid(TREE, x + 72, 812, GOLD)
        x += 135
    s += rep(CHECK, -60, 1000, 875, white) + rep(HEART, -50, 1000, 892, white, 3) + rep(ZIG, -60, 1000, 930, GOLD)
    s += rep(CHECK, -60, 1000, 950, white) + rep(FLAKE, -40, 1000, 725, white, 4) + rep(CHECK, -60, 1000, 708, GOLD)
    side = f'<g transform="rotate(-5 500 850)">{s}{knit(-60, 640, 1000, 1010)}</g>'
    hood = rep(CHECK, 362, 660, 118, GOLD) + rep(ZIG, 352, 660, 136, white) + rect(360, 158, 304, 124, green)
    hood += rect(360, 158, 304, 5, white) + rect(360, 277, 304, 5, white)
    hood += grid([r[::-1] for r in DEER], 468, 168, white, 8) + rect(548, 188, 8, 8, RED)
    hood += grid(TREE, 395, 197, GOLD, 7) + grid(TREE, 574, 197, GOLD, 7)
    hood += rep(CHECK, 362, 660, 288, white) + rep(FLAKE, 392, 640, 302, white, 3) + knit(362, 100, 660, 343)
    bumper = rep(ZIG, 232, 795, 42, white) + rep(CHECK, 232, 795, 62, GOLD) + rep(HEART, 246, 780, 76, white, 3) + knit(230, 0, 795, 122)
    tail = rep(ZIG, 352, 666, 893, white) + rep(CHECK, 352, 666, 912, GOLD) + rect(350, 938, 316, 86, green)
    tail += rep(TREE, 424, 600, 958, white, 4) + rep(CHECK, 352, 666, 1003, GOLD) + knit(350, 866, 666, 1022)
    return layout(red, side, hood, bumper, tail, green, green)


def snowman():
    ice, coal, blue = "#f3f8fc", "#27313d", "#8fc3e0"
    side = "".join(snowflake(x, y, r, blue, rot=k) for x, y, r, k in [
        (60, 925, 14, 10), (120, 790, 17, 0), (185, 800, 10, 20), (265, 808, 14, 5), (365, 806, 11, 15), (455, 808, 16, 0),
        (545, 797, 11, 10), (630, 792, 15, 20), (735, 738, 13, 0), (815, 755, 16, 12), (870, 716, 10, 0),
        (345, 922, 15, 8), (425, 925, 10, 0), (505, 916, 15, 16), (590, 908, 11, 4), (655, 898, 13, 0)])
    side += band(.4, .66, RED, 215, 920)
    for x in range(240, 920, 52):
        side += poly([(x, lane(.4, x)), (x + 14, lane(.4, x + 14)), (x + 14, lane(.66, x + 14)), (x, lane(.66, x))], "#2f8a55")
        side += poly([(x + 19, lane(.4, x + 19)), (x + 23, lane(.4, x + 23)), (x + 23, lane(.66, x + 23)), (x + 19, lane(.66, x + 19))], WHITE)
    side += path("".join(f"M217 {lane(.42 + .055 * i, 217):.1f}l-24 {2 + i}" for i in range(5)), stroke=RED, w=5)
    hood = path("M360 90H664V160Q512 188 360 160Z", coal) + path("M360 130Q512 158 664 130V146Q512 174 360 146Z", RED)
    hood += path("M362 160Q512 188 662 160", stroke=coal, w=13)
    hood += circle(470, 212, 11, coal) + circle(554, 212, 11, coal) + circle(474, 208, 3, WHITE) + circle(558, 208, 3, WHITE)
    hood += path("M502 232C516 224 526 236 520 246L596 262Q598 266 594 268L514 262C500 262 494 242 502 232Z", "#ee8a3a")
    hood += path("M530 240L526 250M552 251L549 260", stroke="#c96b22", w=3)
    hood += "".join(circle(512 + 62 * math.sin(math.radians(a)), 251 + 62 * math.cos(math.radians(a)), 6.5, coal) for a in (-58, -36, -13, 13, 36, 58))
    hood += circle(436, 248, 12, "#f6c1c4") + circle(604, 236, 12, "#f6c1c4")
    bumper = rect(230, 52, 566, 34, RED) + "".join(rect(x, 52, 14, 34, "#2f8a55") + rect(x + 19, 52, 4, 34, WHITE) for x in range(245, 790, 52))
    tail = "".join(snowflake(x, y, r, blue) for x, y, r in [(425, 978, 17), (468, 990, 11), (556, 990, 11), (600, 978, 17), (400, 900, 11), (625, 900, 11), (512, 900, 14)])
    tail += circle(512, 994, 17, WHITE) + path("M512 1012a17 17 0 1 1 .1 0M512 978a12 12 0 1 1 .1 0", WHITE, blue, 2.5)
    tail += circle(508, 964, 1.8, coal) + circle(517, 964, 1.8, coal) + path("M512 968l9 2l-9 2z", "#ee8a3a") + rect(501, 976, 23, 5, RED, 2)
    tail += rect(498, 953, 28, 4, coal, 1) + rect(503, 944, 18, 11, coal, 1)
    return layout(ice, side, hood, bumper, tail, RED, coal)


def santa_suit():
    red, coal, fur = "#c92f36", "#22262b", "#fffaf3"
    side = band(.86, 1.3, fur) + scallops(.87, 13, fur) + band(.36, .62, coal)
    side += path("M" + "L".join(f"{x} {lane(.39, x):.1f}" for x in range(0, 921, 20)) +
                 "M" + "L".join(f"{x} {lane(.59, x):.1f}" for x in range(0, 921, 20)), stroke="#4a515a", w=1.6)
    side += put(buckle(84, 66, GOLD, coal), 555, lane(.49, 555), 1, -6)
    side += "".join(circle(x, lane(.49, x), 3.6, GOLD) for x in (430, 455, 480, 625, 650))
    hood = rect(484, 95, 56, 245, fur) + "".join(circle(512 + s * 28, y, 11, fur) for y in range(105, 345, 18) for s in (-1, 1))
    hood += circle(512, 143, 11, coal) + circle(512, 180, 11, coal) + circle(512, 311, 11, coal)
    hood += rect(360, 218, 304, 58, coal) + rect(360, 224, 304, 2, "#4a515a") + rect(360, 268, 304, 2, "#4a515a")
    hood += put(buckle(108, 86, GOLD, coal), 512, 247)
    bumper = rect(230, 62, 566, 62, fur) + "".join(circle(x, 63, 14, fur) for x in range(236, 800, 23))
    tail = rect(350, 860, 316, 32, fur) + "".join(circle(x, 892, 11, fur) for x in range(356, 670, 18))
    tail += rect(350, 960, 316, 32, coal) + put(buckle(58, 48, GOLD, coal), 512, 976)
    return layout(red, side, hood, bumper, tail, fur, fur)


def house(w, h, wall, roof="#ffffff", door="#8c3b34"):
    """Snow-roofed cottage standing on y = 0."""
    win = lambda x, y: rect(x - 6, y, 12, 13, "#ffd873", 1.5) + path(f"M{x} {y}v13M{x - 6} {y + 6.5}h12", stroke=wall, w=1.6)
    out = rect(w * .2, -h * 1.62, w * .14, h * .5, "#7c4a3e") + rect(w * .17, -h * 1.66, w * .2, 5, WHITE, 2)
    out += path(f"M{-w / 2} 0V{-h}L0 {-h * 1.62}L{w / 2} {-h}V0Z", wall)
    out += path(f"M{-w * .58} {-h * .95}L0 {-h * 1.62}L{w * .58} {-h * .95}", stroke=roof, w=8)
    return out + rect(-6, -21, 12, 21, door, 3) + win(-w * .3, -h * .72) + win(w * .3, -h * .72) + circle(0, -h * 1.17, 5, "#ffd873")


def north_pole():
    sky, hill, pine = "#1b2a49", "#dfeaf5", "#2c6b58"
    side = snow(80, (20, 695, 910, 900), "#c9d6ea", 21, (.9, 2.1))
    pts = [(x, 905 + 11 * math.sin(x / 47) - max(0, x - 560) * .1 - (50 if x < 330 else 0) * (1 if x < 260 else (330 - x) / 70)) for x in range(0, 925, 5)]
    ground = lambda x: min(pts, key=lambda p: abs(p[0] - x))[1]
    side += poly([(x, y - 17 + 9 * math.sin(x / 29)) for x, y in pts] + [(920, 1000), (0, 1000)], "#a9bfdc")
    for x, h in ((95, 62), (185, 72), (215, 52), (300, 82), (420, 88), (447, 62), (668, 66), (705, 58)):
        side += tree(x, ground(x) + 4, h, pine, "#5a3a26", GOLD if h > 80 else None, (RED, GOLD, WHITE) if h > 80 else ())
    for x, w, h, c in ((362, 58, 42, "#b5524a"), (505, 66, 48, "#c67f3f"), (590, 56, 40, "#4f7da8"), (140, 50, 36, "#c67f3f")):
        side += put(house(w, h, c), x, ground(x) + 4)
    side += poly(pts + [(920, 1000), (0, 1000)], hill)
    side += put(candy_cane(), 548, ground(548) - 12, .36) + put(candy_cane(), 632, ground(632) - 12, .36)
    side += star(800, 742, 12, GOLD, inner=.35, n=4) + star(850, 722, 7, WHITE, inner=.35, n=4)
    hood = snow(45, (375, 105, 650, 335), "#c9d6ea", 5, (.9, 2.1)) + circle(512, 212, 70, "#fbe6a8")
    hood += circle(485, 185, 11, "#f1d489") + circle(545, 240, 15, "#f1d489") + circle(540, 175, 7, "#f1d489")
    fly = put(SLEIGH, -62, 10, .062) + path("M-30 8L62 -14", stroke=GOLD, w=1.6)
    fly += "".join(put(reindeer("#8a5a38", "#53341f", RED if i == 2 else "#24160e"), 0 + i * 41, 1 - i * 9, .4, -9) for i in range(3))
    hood += put(fly, 502, 214, 1.12)
    hood += path("M360 310Q440 275 520 300T664 292V345H360Z", hill) + "".join(tree(x, y, h, pine, "#5a3a26") for x, y, h in ((432, 305, 42), (455, 306, 30), (580, 310, 44)))
    bumper = snow(45, (240, 5, 785, 70), "#c9d6ea", 9, (.9, 2.1)) + path("M230 88Q300 62 380 80T540 76T690 80T796 74V124H230Z", hill)
    tail = snow(40, (355, 870, 662, 975), "#c9d6ea", 12, (.9, 2.1)) + path("M350 1000Q430 982 512 996T666 990V1024H350Z", hill)
    tail += put(house(40, 26, "#b5524a"), 512, 998, .95) + tree(465, 996, 44, pine, "#5a3a26") + tree(560, 998, 44, pine, "#5a3a26") + tree(430, 994, 30, pine, "#5a3a26") + tree(592, 996, 30, pine, "#5a3a26")
    return layout(sky, side, hood, bumper, tail, "#b5524a", hill)


def tree_delivery():
    cream, green, pine, red, coal = "#f4e8d2", "#2f6b4a", "#2f7a4d", "#cf3a3a", "#2a2d31"
    wheel = circle(0, 0, 16, coal) + circle(0, 0, 8.5, WHITE) + circle(0, 0, 3.5, red)
    lying = put(tree(0, 62, 124, "#3b8a58"), 0, 0, .82, -84)
    truck = (put(lying, -48, -28) + path("M-92 -10H10V-46C10 -52 14 -54 20 -54H44C52 -54 56 -48 60 -38L66 -22C90 -22 98 -16 98 -2V18H-92Z", red)
             + path("M20 -45H42C47 -45 49 -40 52 -33L56 -22H20Z", "#cfe7ef") + rect(-92, -10, 102, 5, "#a62a2c")
             + rect(-97, 13, 200, 6, "#e6e0d5", 3) + circle(94, -4, 5.5, GOLD) + path("M20 -8h9", stroke="#e6e0d5", w=3)
             + put(wheel, -56, 20) + put(wheel, 62, 20))
    side = snow(60, (20, 700, 910, 930), WHITE, 31, (1.5, 3))
    side += path("M0 905Q120 850 250 868T470 880T700 830T920 790V1000H0Z", "#cfe0cf")
    for x, y, h in ((60, 925, 60), (110, 898, 88), (160, 888, 68), (212, 882, 92), (262, 893, 64), (310, 915, 94), (352, 915, 66), (398, 915, 82), (712, 815, 62), (752, 792, 54)):
        side += tree(x, y, h, pine if h > 75 else "#4c9468", tip=GOLD if h > 87 else None)
    side += band(.86, 1.3, WHITE, 0, 920) + put(truck, 556, 879, .98, -6)
    n, wreath = 26, ""
    for ring, r, c in ((66, 16, green), (62, 11, "#3f8c5c")):
        wreath += "".join(circle(ring * math.cos(2 * math.pi * i / n), ring * math.sin(2 * math.pi * i / n), r, c) for i in range(n))
    wreath += "".join(circle(64 * math.cos(math.radians(a)), 64 * math.sin(math.radians(a)), 6, (red, GOLD)[i % 2]) for i, a in enumerate(range(-240, 61, 30)))
    wreath += put(bow(red, "#a62a2c"), 0, 62, .8)
    hood = snow(30, (380, 110, 645, 335), WHITE, 3, (1.5, 3)) + put(wreath, 512, 216, 1.02)
    garland = "M262 78Q325 104 387 66Q450 100 512 62Q574 100 637 66Q700 104 762 78"
    bumper = path(garland, stroke=green, w=13) + "".join(put(bow(red, "#a62a2c"), x, y, .3) for x, y in ((387, 66), (512, 62), (637, 66)))
    bumper += "".join(circle(x, y, 3.6, GOLD) for x, y in ((295, 88), (325, 90), (355, 83), (420, 81), (450, 84), (481, 77), (543, 77), (574, 84), (604, 81), (669, 83), (699, 90), (729, 88)))
    tail = rect(350, 1000, 316, 24, WHITE) + put(truck, 512, 983, .42) + tree(432, 1002, 42, pine) + tree(592, 1002, 42, pine) + tree(612, 1002, 30, "#4c9468") + tree(412, 1002, 30, "#4c9468")
    return layout(cream, side, hood, bumper, tail, red, green)


WRAPS = {"Reindeer_Team": reindeer_team, "Gingerbread": gingerbread, "Gift_Wrap": gift_wrap,
         "Candy_Cane": candy_cane_wrap, "Ugly_Sweater": ugly_sweater, "Snowman": snowman,
         "Santa_Suit": santa_suit, "North_Pole": north_pole, "Tree_Delivery": tree_delivery}

if __name__ == "__main__":
    names = sys.argv[1:] or list(WRAPS)
    for d in ("svg", "png"):
        (HERE / d).mkdir(exist_ok=True)
    for n in names:
        (HERE / "svg" / f"{n}.svg").write_text(WRAPS[n]())
    subprocess.run(["node", "-e", """
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const d=process.argv[1];
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1024,height:1024}});
for(const n of JSON.parse(process.argv[2])){
await p.setContent('<style>body{margin:0}svg{display:block}</style>'+fs.readFileSync(`${d}/svg/${n}.svg`,'utf8'));
await p.screenshot({path:`${d}/png/${n}.png`})}await b.close()})()""", str(HERE), json.dumps(names)], check=True)
    alpha = Image.open(TEMPLATE).convert("RGBA").getchannel("A")
    for n in names:
        f = HERE / "png" / f"{n}.png"
        img = Image.open(f).convert("RGB")
        if f.stat().st_size > 900_000:  # stay well under the 1 MB limit
            img = img.quantize(64, dither=Image.Dither.NONE).convert("RGB")
        img.putalpha(alpha)
        img.save(f, optimize=True)
        print(f"{n}: {img.size[0]}x{img.size[1]}, {f.stat().st_size // 1024} KB")
