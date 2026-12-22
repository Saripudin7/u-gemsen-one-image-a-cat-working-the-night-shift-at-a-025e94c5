#!/usr/bin/env python3
"""Render the entry picture locally with Pillow (build-time only).

Scene: 3 a.m. in a convenience store. Mochi, a small orange tabby in a
teal uniform and cap, works the till with half-closed eyes, one paw on
the barcode scanner, a coffee going cold beside him, while a tiny mouse
customer pays with a single coin. The shipped program (main.py) is
stdlib-only and copies the pre-rendered entry.png to the output folder;
Pillow is never imported at grading time.

The picture is drawn at 3x and downscaled to 1024x1024 for smooth edges.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                      # supersampling factor
W = H = 1024
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# palette
INK = (58, 38, 32)         # warm dark outline
WALL_TOP = (24, 52, 74)
WALL_BOT = (38, 92, 104)
FLOOR = (30, 62, 74)
CREAM = (255, 243, 214)
ORANGE = (244, 154, 62)
ORANGE_D = (214, 112, 38)
CREAM_FUR = (255, 232, 196)
PINK = (244, 140, 150)
TEAL = (20, 150, 150)
TEAL_D = (12, 110, 116)
RED = (226, 72, 72)
YELLOW = (250, 200, 70)

img = Image.new("RGB", (W * S, H * S), WALL_TOP)
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(b):
    return [sc(b[0]), sc(b[1]), sc(b[2]), sc(b[3])]


def pts(p):
    return [(sc(x), sc(y)) for x, y in p]


def ell(b, fill, outline=None, width=0):
    d.ellipse(box(b), fill=fill, outline=outline,
              width=int(sc(width)) if width else 1)


def rr(b, r, fill, outline=None, width=0):
    d.rounded_rectangle(box(b), radius=sc(r), fill=fill, outline=outline,
                        width=int(sc(width)) if width else 1)


def poly(p, fill, outline=None, width=0):
    d.polygon(pts(p), fill=fill)
    if outline and width:
        d.line(pts(p + [p[0]]), fill=outline, width=int(sc(width)),
               joint="curve")


def line(p, fill, width):
    d.line(pts(p), fill=fill, width=int(sc(width)), joint="curve")


def arc(b, a0, a1, fill, width):
    d.arc(box(b), a0, a1, fill=fill, width=int(sc(width)))


def font(size):
    return ImageFont.truetype(FONT, int(sc(size)))


def text(xy, s, size, fill, anchor="mm"):
    d.text((sc(xy[0]), sc(xy[1])), s, font=font(size), fill=fill,
           anchor=anchor)


def shadow(b, alpha=70):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(b), fill=(10, 20, 30, alpha))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
                                    layer.filter(ImageFilter.GaussianBlur(sc(10)))).convert("RGB"),
              (0, 0))


def gradient(top, bottom, y0, y1):
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, sc(y)), (sc(W), sc(y))], fill=c, width=S)


# ---------------------------------------------------------------- background
gradient(WALL_TOP, WALL_BOT, 0, 800)
rr([0, 792, 1024, 1024], 0, FLOOR)
for x in range(-200, 1200, 170):            # floor tile seams
    line([(x, 1024), (x + 120, 792)], (22, 48, 60), 5)
line([(0, 792), (1024, 792)], (18, 44, 56), 6)

# ceiling light glow
for cx in (250, 512, 774):
    rr([cx - 120, 26, cx + 120, 52], 13, (255, 250, 220))
    rr([cx - 120, 26, cx + 120, 52], 13, None, INK, 4)
glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box([112, -160, 912, 560]), fill=(255, 240, 190, 46))
img.paste(Image.alpha_composite(img.convert("RGBA"),
                                glow.filter(ImageFilter.GaussianBlur(sc(60)))).convert("RGB"),
          (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# window with night sky, moon and stars (top left)
rr([36, 84, 286, 330], 22, (14, 26, 58), INK, 7)
for sx, sy, sr in [(80, 130, 5), (150, 105, 4), (235, 150, 5), (105, 205, 4),
                   (205, 240, 4), (70, 280, 4), (250, 300, 4), (160, 300, 3)]:
    ell([sx - sr, sy - sr, sx + sr, sy + sr], (255, 244, 190))
ell([196, 108, 262, 174], (252, 230, 150))          # moon
ell([222, 96, 280, 162], (14, 26, 58))
line([(161, 84), (161, 330)], INK, 6)
# neon sign in the window
rr([56, 252, 266, 316], 16, (20, 34, 70), (90, 230, 220), 5)
text((161, 285), "OPEN 24H", 35, (140, 245, 235))

# wall clock showing 3:00 (top right)
ell([806, 84, 966, 244], CREAM, INK, 8)
for a in range(0, 360, 30):
    x1 = 886 + 62 * math.sin(math.radians(a))
    y1 = 164 - 62 * math.cos(math.radians(a))
    x2 = 886 + 72 * math.sin(math.radians(a))
    y2 = 164 - 72 * math.cos(math.radians(a))
    line([(x1, y1), (x2, y2)], INK, 5)
line([(886, 164), (886, 112)], INK, 9)              # minute hand up
line([(886, 164), (932, 164)], RED, 9)              # hour hand on 3
ell([876, 154, 896, 174], INK)
text((886, 272), "3 A.M.", 34, (255, 230, 160))

# hanging store sign (top centre)
line([(420, 52), (420, 92)], INK, 5)
line([(604, 52), (604, 92)], INK, 5)
rr([356, 90, 668, 168], 20, (255, 250, 235), INK, 7)
ell([376, 106, 434, 152], TEAL)                     # paw logo disc
for px, py in [(392, 114), (405, 109), (418, 114)]:
    ell([px - 5, py - 5, px + 5, py + 5], CREAM)
ell([393, 124, 417, 144], CREAM)
text((550, 130), "PAW MART", 36, TEAL_D)

# ------------------------------------------------------------- snack shelves
SNACK = [(226, 72, 72), (250, 200, 70), (90, 190, 120), (90, 150, 230),
         (240, 130, 180), (150, 110, 220), (245, 150, 60)]


def shelf(x0, x1, y):
    rr([x0, y, x1, y + 16], 6, (240, 230, 205), INK, 4)
    n = max(2, int((x1 - x0) // 52))
    for i in range(n):
        px = x0 + 10 + i * ((x1 - x0 - 20) / n)
        pw = (x1 - x0 - 20) / n - 8
        c = SNACK[(i + int(y)) % len(SNACK)]
        rr([px, y - 62, px + pw, y - 2], 7, c, INK, 3)
        rr([px + 5, y - 50, px + pw - 5, y - 34], 4, (255, 255, 255, 200))


shelf(28, 300, 452)
shelf(28, 300, 580)
shelf(724, 996, 452)
# fridge with drinks (right)
rr([738, 492, 990, 800], 18, (200, 232, 240), INK, 7)
rr([758, 516, 970, 700], 12, (170, 220, 235), INK, 4)
for row, fy in enumerate((600, 692)):
    for i in range(5):
        bx = 776 + i * 40
        c = SNACK[(i + row * 3) % len(SNACK)]
        rr([bx, fy - 58, bx + 26, fy], 8, c, INK, 3)
        rr([bx + 8, fy - 70, bx + 18, fy - 56], 3, INK)
    line([(758, fy + 4), (970, fy + 4)], INK, 4)
line([(964, 560), (964, 660)], INK, 8)              # fridge handle
text((864, 752), "COLD!", 34, TEAL_D)

# ---------------------------------------------------------------------- cat
CX = 512
shadow([300, 760, 724, 830], 60)

# body in a teal uniform vest
ell([356, 520, 668, 830], ORANGE, INK, 7)
poly([(420, 560), (604, 560), (648, 830), (376, 830)], TEAL, INK, 6)
poly([(462, 560), (562, 560), (512, 660)], CREAM_FUR, INK, 5)   # chest bib
line([(512, 660), (512, 830)], TEAL_D, 6)
for by in (700, 758):
    ell([500, by, 524, by + 24], YELLOW, INK, 4)    # buttons
# name tag: the comic detail
rr([350, 574, 452, 622], 10, (255, 250, 235), INK, 5)
text((401, 599), "MOCHI", 22, INK)

# ears
poly([(336, 340), (352, 138), (490, 248)], ORANGE, INK, 7)
poly([(688, 340), (672, 138), (534, 248)], ORANGE, INK, 7)
poly([(368, 302), (380, 188), (454, 256)], PINK)
poly([(656, 302), (644, 188), (570, 256)], PINK)

# head
ell([322, 216, 702, 596], ORANGE, INK, 8)
# forehead stripes
for sx, tilt in [(452, -8), (512, 0), (572, 8)]:
    line([(sx, 238), (sx + tilt, 292)], ORANGE_D, 15)
# cheek stripes
for sx, sy, ex in [(348, 420, 404), (356, 472, 408),
                   (676, 420, 620), (668, 472, 616)]:
    line([(sx, sy), (ex, sy + 8)], ORANGE_D, 12)
# cream muzzle
ell([408, 424, 616, 578], CREAM_FUR)
# blush
ell([368, 462, 436, 506], (250, 160, 150, 170))
ell([588, 462, 656, 506], (250, 160, 150, 170))

# sleepy half-lidded eyes: dark eyes, heavy orange lids, tired brows
for ex in (438, 586):
    ell([ex - 34, 368, ex + 34, 436], (40, 28, 24))
    ell([ex - 12, 380, ex + 8, 402], (255, 255, 255))
    rr([ex - 44, 340, ex + 44, 398], 18, ORANGE)    # drooping lid
    arc([ex - 44, 356, ex + 44, 420], 15, 165, INK, 8)
    line([(ex - 40, 338), (ex + 36, 326)], ORANGE_D, 11)   # tired brow
# nose + flat unimpressed mouth, tiny fang
poly([(492, 452), (532, 452), (512, 476)], PINK, INK, 4)
line([(512, 476), (512, 492)], INK, 6)
line([(468, 500), (556, 500)], INK, 7)              # deadpan mouth
poly([(532, 500), (548, 500), (540, 524)], (255, 255, 255), INK, 3)
# whiskers
for wy, tilt in [(452, -14), (482, 0), (512, 14)]:
    line([(404, wy), (292, wy + tilt)], (255, 250, 240), 6)
    line([(620, wy), (732, wy + tilt)], (255, 250, 240), 6)

# uniform cap, worn slightly crooked
arc([366, 150, 658, 330], 180, 360, TEAL, 64)
rr([352, 228, 672, 262], 17, TEAL_D, INK, 5)        # brim band
ell([486, 158, 538, 200], YELLOW, INK, 4)           # cap badge
text((512, 180), "24", 26, INK)

# "Zzz" drifting up: he is barely awake
text((720, 322), "z", 40, (190, 230, 240))
text((752, 272), "z", 54, (190, 230, 240))
text((786, 214), "Z", 68, (210, 240, 248))

# ------------------------------------------------------------------- counter
rr([64, 724, 960, 1024], 26, (250, 240, 218), INK, 8)
rr([64, 724, 960, 786], 26, TEAL, INK, 6)           # counter top band
# promo posters on the counter front: milk, onigiri, fish
for px, bg in [(220, (214, 238, 248)), (512, (255, 236, 196)),
               (804, (220, 246, 226))]:
    rr([px - 92, 824, px + 92, 972], 18, bg, INK, 5)
poly([(196, 856), (244, 856), (244, 944), (196, 944)], (255, 255, 255), INK, 5)
poly([(196, 856), (220, 832), (244, 856)], (90, 150, 230), INK, 5)
rr([196, 892, 244, 922], 0, (90, 150, 230))
poly([(512, 838), (566, 932), (458, 932)], (255, 255, 255), INK, 6)
rr([488, 886, 536, 932], 6, (38, 58, 52), INK, 4)   # nori
poly([(748, 898), (812, 862), (812, 934)], (120, 190, 230), INK, 5)
ell([796, 862, 872, 934], (120, 190, 230), INK, 5)
ell([838, 884, 854, 900], INK)
arc([806, 876, 838, 920], 90, 270, INK, 5)
shadow([120, 730, 920, 800], 40)

# till / register (left) with glowing total
rr([108, 596, 330, 742], 18, (70, 84, 96), INK, 7)
rr([132, 556, 306, 646], 14, (46, 58, 70), INK, 6)  # screen
rr([146, 570, 292, 632], 8, (170, 245, 200))
text((219, 602), "3.03", 44, (24, 90, 60))
for r in range(3):                                  # keypad
    for c in range(4):
        kx, ky = 140 + c * 46, 662 + r * 26
        rr([kx, ky, kx + 34, ky + 18], 5,
           YELLOW if (r, c) == (2, 3) else (215, 226, 232), INK, 3)
rr([286, 516, 318, 566], 6, CREAM, INK, 4)          # receipt
for i in range(3):
    line([(292, 528 + i * 12), (312, 528 + i * 12)], (150, 150, 150), 4)

# instant-noodle cup being scanned (centre), barcode facing the scanner
poly([(428, 640), (556, 640), (540, 756), (444, 756)], (250, 250, 248), INK, 6)
rr([420, 622, 564, 650], 12, RED, INK, 5)
poly([(436, 676), (548, 676), (544, 716), (440, 716)], YELLOW)
text((492, 697), "RAMEN", 27, INK)
rr([566, 664, 626, 736], 6, (255, 255, 255), INK, 4)   # barcode card
bx = 574
for bw in (4, 2, 6, 3, 2, 5, 3, 4):
    rr([bx, 676, bx + bw, 716], 0, INK)
    bx += bw + 4

# cat's right paw holding the scanner, red scan lines on the barcode
line([(640, 640), (700, 696)], ORANGE, 64)
line([(664, 660), (702, 734)], (52, 62, 74), 36)    # scanner handle
rr([612, 612, 700, 676], 16, (52, 62, 74), INK, 6)  # scanner head
rr([624, 626, 660, 662], 8, RED)                    # scanner window
ell([664, 682, 744, 756], ORANGE, INK, 6)           # paw gripping handle
for tx in (690, 710, 730):
    line([(tx, 742), (tx, 722)], ORANGE_D, 6)       # toe lines
for sy in (682, 700, 718):                          # red scan beams
    line([(626, 644), (600, sy)], (255, 60, 60, 220), 6)
ell([588, 676, 612, 724], (255, 90, 90, 120))       # scan glow

# cat's left paw resting on the counter by his coffee
line([(392, 640), (352, 716)], ORANGE, 64)
ell([306, 694, 394, 762], ORANGE, INK, 6)
for tx in (330, 352, 374):
    line([(tx, 748), (tx, 728)], ORANGE_D, 6)

# coffee cup with steam, keeping him alive
poly([(238, 668), (306, 668), (296, 756), (248, 756)], (255, 252, 246), INK, 6)
rr([232, 650, 312, 676], 10, (120, 80, 56), INK, 5)
rr([244, 696, 300, 730], 6, (196, 140, 96))
text((272, 714), "☕", 26, (90, 56, 34))
for sx in (262, 286):                               # steam curls
    arc([sx - 11, 606, sx + 11, 642], 270, 90, (255, 255, 255, 190), 6)

# tiny mouse customer (right) paying with one big coin
shadow([756, 736, 916, 776], 60)
line([(884, 724), (946, 668)], PINK, 10)            # tail
ell([772, 640, 892, 762], (168, 172, 186), INK, 6)  # body
ell([756, 560, 824, 628], (168, 172, 186), INK, 6)  # ear
ell([770, 574, 810, 614], PINK)
ell([824, 556, 892, 624], (168, 172, 186), INK, 6)  # ear
ell([838, 570, 878, 610], PINK)
ell([756, 596, 892, 716], (178, 182, 196), INK, 6)  # head
ell([792, 648, 856, 706], (240, 240, 246))          # muzzle
ell([814, 652, 834, 672], PINK, INK, 3)             # nose
for ex in (790, 858):                               # sleepy mouse eyes
    arc([ex - 16, 622, ex + 16, 646], 10, 170, INK, 7)
for wy in (664, 682):
    line([(796, wy), (736, wy - 8)], (240, 240, 246), 4)
    line([(852, wy), (912, wy - 8)], (240, 240, 246), 4)
ell([726, 676, 790, 740], YELLOW, INK, 6)           # the coin
text((758, 709), "1", 40, (150, 105, 20))
ell([772, 700, 816, 736], (178, 182, 196), INK, 5)  # paw holding coin up

# a fish snack waiting its turn, and a tip jar with one coin in it
poly([(648, 752), (724, 724), (724, 780)], (120, 190, 230), INK, 5)
ell([700, 736, 772, 782], (120, 190, 230), INK, 5)
ell([744, 748, 758, 762], INK)
rr([880, 640, 952, 756], 14, (210, 238, 244, 160), INK, 5)  # tip jar
text((916, 676), "TIP", 26, TEAL_D)
ell([898, 706, 936, 744], YELLOW, INK, 4)

# soft vignette to keep the 3 a.m. mood
vig = Image.new("RGBA", img.size, (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse(box([-260, -260, 1284, 1284]), fill=(0, 0, 0, 0),
           outline=(8, 16, 34, 120), width=int(sc(190)))
img = Image.alpha_composite(img.convert("RGBA"),
                            vig.filter(ImageFilter.GaussianBlur(sc(70)))).convert("RGB")

out = img.resize((W, H), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(path, "PNG", optimize=True)
print(path, out.size, os.path.getsize(path), "bytes")
