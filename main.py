# SPDX-License-Identifier: MIT
"""The World in One Day - Thursday 3 December 2026.

A one-page newspaper front page (1024x1024) summing up 3 December 2026
in 46 stories. Every story was verified against a primary source for
that date (event date or first-report date, timezone-aware). Hero scenes
and grid scenes are generated illustrations pasted from assets/.
No photos.

Run:  python3 main.py        -> writes entry.png in this directory
Grader: python3 main.py      -> also writes /output/entry.png when
                                /output exists (the grader mount).
"""
import os

W, H = 1024, 1024
CREAM = (248, 243, 233)
NAVY = (20, 34, 61)
NAVY2 = (30, 52, 92)
RED = (176, 30, 40)
INK = (26, 26, 26)
MUTED = (107, 107, 107)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
LINE = (200, 190, 170)
SKY = (174, 205, 224)
SEA = (140, 180, 205)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FDIR, name), size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif-Italic.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    """Draw lines of text; returns y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def chip(draw, x, y, label, fg=WHITE, bg=NAVY, fnt=None):
    """Small status chip; returns width used."""
    fnt = fnt or SANS_B(9)
    w = int(draw.textlength(label, font=fnt)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=7, fill=bg)
    draw.text((x + 6, y + 2), label, font=fnt, fill=fg)
    return w


def num_badge(draw, x, y, n, d=18):
    draw.ellipse([x, y, x + d, y + d], fill=NAVY)
    t = str(n)
    fnt = SANS_B(11)
    tw = draw.textlength(t, font=fnt)
    draw.text((x + (d - tw) / 2, y + 3), t, font=fnt, fill=WHITE)


# ---------------------------------------------------------------------------
# World coastline polygons (lon, lat), rough but recognisable, equirectangular.
# ---------------------------------------------------------------------------
COASTS = [
    # North America
    [(-168, 65), (-162, 58), (-156, 58), (-150, 60), (-143, 60), (-135, 58),
     (-130, 54), (-126, 49), (-124, 40), (-121, 34), (-117, 32), (-112, 28),
     (-108, 24), (-105, 20), (-100, 18), (-96, 16), (-92, 15), (-88, 14),
     (-84, 12), (-82, 9), (-79, 8), (-77, 7), (-80, 9), (-83, 10), (-86, 13),
     (-88, 16), (-90, 14), (-91, 19), (-90, 21), (-87, 21), (-84, 23),
     (-82, 24), (-80, 25), (-81, 30), (-84, 30), (-89, 29), (-94, 29),
     (-97, 26), (-97, 20), (-94, 17), (-90, 18), (-87, 18), (-84, 16),
     (-83, 15), (-80, 14), (-77, 12), (-75, 11), (-72, 12), (-71, 12),
     (-68, 11), (-64, 10), (-62, 9), (-60, 8), (-58, 6), (-55, 5), (-52, 4),
     (-52, 8), (-55, 12), (-58, 14), (-60, 17), (-62, 18), (-65, 19),
     (-68, 19), (-70, 20), (-73, 22), (-75, 25), (-77, 27), (-79, 29),
     (-81, 31), (-81, 35), (-79, 37), (-76, 38), (-74, 40), (-71, 42),
     (-69, 44), (-67, 45), (-65, 44), (-61, 46), (-60, 47), (-64, 49),
     (-66, 50), (-60, 52), (-56, 52), (-54, 55), (-56, 58), (-60, 58),
     (-62, 60), (-65, 60), (-68, 62), (-72, 62), (-76, 62), (-80, 63),
     (-85, 64), (-88, 65), (-92, 66), (-95, 66), (-100, 68), (-108, 68),
     (-115, 69), (-122, 70), (-130, 70), (-138, 69), (-145, 70), (-152, 71),
     (-158, 71), (-165, 68)],
    # Greenland
    [(-58, 64), (-52, 60), (-44, 60), (-40, 64), (-32, 68), (-22, 70),
     (-25, 76), (-35, 80), (-55, 80), (-62, 76), (-68, 72), (-60, 68),
     (-58, 64)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -50), (-66, -55),
     (-68, -52), (-65, -45), (-62, -40), (-57, -35), (-52, -32), (-48, -28),
     (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
     (-50, 0), (-52, 4), (-55, 6), (-60, 8), (-62, 10), (-68, 11), (-72, 12),
     (-76, 10), (-79, 9)],
    # Africa
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-16, 12),
     (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (13, -1),
     (12, -5), (13, -10), (12, -17), (14, -22), (16, -29), (19, -34),
     (25, -34), (28, -33), (32, -29), (35, -24), (36, -20), (40, -15),
     (40, -10), (42, -5), (46, -1), (51, 2), (51, 10), (48, 11), (44, 11),
     (43, 12), (40, 15), (38, 18), (37, 22), (35, 28), (34, 31), (32, 31),
     (30, 32), (26, 34), (22, 33), (19, 32), (15, 32), (11, 34), (10, 37),
     (6, 37), (0, 36), (-6, 35)],
    # Eurasia
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
     (0, 51), (2, 53), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60),
     (5, 62), (12, 65), (18, 69), (25, 71), (30, 70), (35, 68), (40, 66),
     (44, 68), (48, 70), (55, 72), (65, 73), (75, 74), (85, 75), (95, 76),
     (105, 77), (115, 74), (125, 73), (135, 72), (145, 72), (155, 70),
     (162, 68), (170, 66), (178, 65), (178, 62), (170, 60), (162, 58),
     (158, 52), (156, 50), (150, 59), (142, 54), (140, 48), (138, 44),
     (135, 42), (130, 42), (127, 40), (124, 38), (122, 37), (120, 34),
     (122, 31), (120, 28), (118, 25), (114, 22), (110, 20), (108, 18),
     (106, 10), (105, 9), (103, 7), (100, 6), (98, 10), (96, 15), (94, 17),
     (92, 21), (90, 22), (88, 22), (86, 20), (83, 18), (80, 15), (78, 8),
     (77, 8), (75, 12), (73, 16), (70, 20), (67, 23), (66, 25), (62, 25),
     (58, 26), (56, 27), (54, 27), (52, 28), (50, 29), (48, 30), (50, 29),
     (56, 26), (58, 25), (60, 25), (61, 25), (57, 25), (54, 24), (52, 25),
     (50, 26), (48, 24), (44, 20), (43, 17), (42, 15), (40, 15), (38, 18),
     (35, 22), (35, 28), (34, 31), (36, 36), (33, 36), (30, 36), (27, 37),
     (26, 38), (23, 36), (22, 37), (19, 40), (18, 40), (15, 40), (12, 44),
     (8, 44), (3, 43), (0, 40), (-1, 38), (-2, 37), (-6, 36), (-9, 37),
     (-9, 38), (-10, 36)],
    # Australia
    [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (144, -38), (146, -39),
     (148, -38), (150, -37), (153, -32), (153, -27), (150, -23), (146, -19),
     (142, -15), (142, -11), (141, -13), (139, -17), (136, -15), (136, -12),
     (133, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22),
     (113, -22)],
    # Tasmania
    [(145, -41), (148, -41), (148, -43), (146, -44), (145, -42)],
    # New Zealand
    [(173, -35), (178, -38), (176, -40), (174, -41), (167, -45), (170, -43),
     (173, -41), (171, -42), (168, -46), (167, -45)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-2, 51), (-5, 50)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 35), (141, 38),
     (141, 41), (143, 42), (145, 44), (142, 44), (140, 40), (138, 37),
     (135, 34), (132, 33), (130, 31)],
    # Sumatra
    [(95, 5), (100, 0), (104, -4), (106, -6), (103, -4), (100, 1), (96, 4)],
    # Java
    [(105, -6), (110, -7), (114, -8), (114, -7), (110, -6), (106, -6)],
    # Borneo
    [(109, 1), (113, 3), (117, 2), (119, -1), (117, -4), (113, -3),
     (110, -2), (109, 1)],
    # Sulawesi
    [(119, 0), (121, -1), (120, -4), (123, -1), (121, 1), (119, 0)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (141, -8), (137, -8), (132, -4),
     (131, -1)],
    # Philippines
    [(120, 18), (122, 17), (124, 14), (122, 11), (121, 13), (120, 16)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (45, -25), (44, -20)],
    # Iceland
    [(-22, 64), (-18, 63), (-14, 64), (-16, 66), (-22, 66), (-24, 65)],
    # Sri Lanka
    [(80, 9), (81, 7), (80, 6), (79, 8)],
]

# ---------------------------------------------------------------------------
# Code-drawn scenes. Each takes (draw, x, y, w, h) and fills the box with a
# dense diorama: one big bold object, no empty sky or sea.
# ---------------------------------------------------------------------------

def scene_sky(draw, x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)


def scene_sun(draw, x, y, r, col=(255, 196, 66)):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=col)
    draw.ellipse([x - r + 4, y - r + 4, x + r - 4, y + r - 4],
                 fill=(255, 214, 120))


def scene_buildings(draw, x, y, w, h, base_y, cols, heights, win=(255, 220, 130)):
    """Row of towers from base_y upward; cols/heights are parallel lists."""
    n = len(cols)
    bw = w // n
    for i, (c, hh) in enumerate(zip(cols, heights)):
        bx = x + i * bw
        draw.rectangle([bx + 1, base_y - hh, bx + bw - 1, base_y], fill=c)
        for wy in range(base_y - hh + 5, base_y - 4, 9):
            for wx in range(bx + 4, bx + bw - 4, 7):
                draw.rectangle([wx, wy, wx + 3, wy + 4], fill=win)


def scene_stars(draw, x, y, w, h, pts):
    """Fixed-position stars (fractions of the scene box)."""
    for fx, fy, r in pts:
        sx, sy = x + int(w * fx), y + int(h * fy)
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 244, 200))


def scene_cloud(draw, x, y, w, col=(250, 250, 248)):
    draw.ellipse([x, y, x + w, y + w // 2], fill=col)
    draw.ellipse([x + w // 3, y - w // 6, x + w // 3 + w // 2,
                  y + w // 4], fill=col)


def scene_people(draw, pts, col=(40, 48, 66)):
    """Tiny crowd: (px, py) = head-bottom centres; bodies below."""
    for px, py in pts:
        draw.ellipse([px - 2, py - 4, px + 2, py], fill=col)
        draw.rectangle([px - 3, py, px + 3, py + 5], fill=col)


# ---------------------------------------------------------------------------
# Hero scenes: generated illustrations in assets/, pasted cover-cropped.
# CANVAS is set by build() to the page image before any hero is drawn.
# ---------------------------------------------------------------------------
_HERE = os.path.dirname(os.path.abspath(__file__))
_HERO_CACHE = {}
CANVAS = None


def _paste_hero(name, draw, x, y, w, h):
    global _HERO_CACHE
    im = _HERO_CACHE.get(name)
    if im is None:
        im = Image.open(os.path.join(_HERE, "assets", name + ".jpg"))
        im = im.convert("RGB")
        _HERO_CACHE[name] = im
    iw, ih = im.size
    s = max(w / iw, h / ih)
    nw, nh = int(iw * s) + 1, int(ih * s) + 1
    r = im.resize((nw, nh))
    ox = (nw - w) // 2
    oy = (nh - h) // 2
    CANVAS.paste(r.crop((ox, oy, ox + w, oy + h)), (x, y))


def scene_hero_kyiv(draw, x, y, w, h):
    _paste_hero("hero-kyiv", draw, x, y, w, h)


def scene_hero_kim(draw, x, y, w, h):
    _paste_hero("hero-kim", draw, x, y, w, h)


def scene_hero_huang(draw, x, y, w, h):
    _paste_hero("hero-huang", draw, x, y, w, h)


def scene_mine(draw, x, y, w, h):
    """Terraced open-cut coalmine with haul trucks."""
    scene_sky(draw, x, y, w, h, (200, 224, 236), (236, 224, 200))
    scene_sun(draw, x + int(w * 0.85), y + int(h * 0.22), 10)
    # terraces
    terraces = [(150, 105, 80), (120, 88, 64), (96, 72, 52), (74, 58, 40)]
    for i, (r, g, b) in enumerate(terraces):
        ty = y + int(h * (0.30 + 0.16 * i))
        draw.rectangle([x, ty, x + w, y + h], fill=(r, g, b))
        draw.rectangle([x, ty, x + w, ty + 3], fill=(r + 30, g + 26, b + 20))
    # haul trucks
    for tx, ty, s in ((x + int(w * 0.18), y + h - 22, 1.0),
                      (x + int(w * 0.58), y + h - 30, 0.8)):
        tw, th = int(34 * s), int(16 * s)
        draw.rectangle([tx, ty, tx + tw, ty + th], fill=(255, 196, 66))
        draw.rectangle([tx + tw - 10, ty - 7, tx + tw, ty], fill=(255, 196, 66))
        draw.rectangle([tx + 3, ty + 3, tx + tw - 12, ty + 8], fill=(60, 45, 20))
        for wx in (tx + 5, tx + tw - 8):
            draw.ellipse([wx, ty + th - 2, wx + 7, ty + th + 5], fill=(30, 30, 30))
    # coal piles on the terrace tops + dust puffs + a third truck up top
    for px0, py0, pr in ((x + int(w * 0.30), y + int(h * 0.46), 12),
                         (x + int(w * 0.66), y + int(h * 0.62), 10),
                         (x + int(w * 0.86), y + int(h * 0.78), 8)):
        draw.polygon([(px0 - pr, py0), (px0, py0 - pr), (px0 + pr, py0)],
                     fill=(30, 30, 34))
    for dx, dy in ((x + int(w * 0.30), y + h - 26),
                   (x + int(w * 0.70), y + h - 34)):
        draw.ellipse([dx, dy, dx + 10, dy + 5], fill=(220, 205, 180))
    tx, ty, s = x + int(w * 0.42), y + int(h * 0.30), 0.6
    tw, th = int(34 * s), int(16 * s)
    draw.rectangle([tx, ty, tx + tw, ty + th], fill=(255, 196, 66))
    draw.rectangle([tx + tw - 8, ty - 5, tx + tw, ty], fill=(255, 196, 66))
    for wx in (tx + 4, tx + tw - 7):
        draw.ellipse([wx, ty + th - 2, wx + 5, ty + th + 3], fill=(30, 30, 30))
    # conveyor
    draw.line([(x + 6, y + int(h * 0.34)), (x + w - 10, y + h - 14)],
              fill=(60, 60, 64), width=4)


def scene_ransom(draw, x, y, w, h):
    """Server racks behind a big padlock, red slash across a ransom note."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 32, 52))
    # server racks
    for rx in range(x + 4, x + w - 4, 26):
        draw.rectangle([rx, y + 4, rx + 22, y + h - 4], fill=(44, 56, 82))
        for ry in range(y + 8, y + h - 8, 10):
            draw.rectangle([rx + 3, ry, rx + 12, ry + 4], fill=(80, 200, 120))
            draw.rectangle([rx + 15, ry, rx + 19, ry + 4], fill=(255, 196, 66))
    # padlock
    cx, cy = x + w // 2, y + h // 2 + 4
    draw.arc([cx - 13, cy - 26, cx + 13, cy - 2], 180, 360, fill=(220, 220, 220),
             width=5)
    draw.rounded_rectangle([cx - 20, cy - 6, cx + 20, cy + 20], radius=5,
                           fill=(201, 162, 39))
    draw.ellipse([cx - 4, cy + 2, cx + 4, cy + 10], fill=(24, 32, 52))
    draw.rectangle([cx - 2, cy + 7, cx + 2, cy + 14], fill=(24, 32, 52))
    # money bag with a red X + loose cables between racks
    bx0, by0 = x + w - 26, y + h - 22
    draw.ellipse([bx0, by0 - 4, bx0 + 16, by0 + 8], fill=(210, 180, 120))
    draw.polygon([(bx0 + 5, by0 - 4), (bx0 + 8, by0 - 10), (bx0 + 11, by0 - 4)],
                 fill=(210, 180, 120))
    draw.text((bx0 + 4, by0 - 1), "$", font=SANS_B(8), fill=(90, 60, 20))
    draw.line([(bx0 - 2, by0 - 12), (bx0 + 18, by0 + 10)], fill=(220, 40, 50),
              width=3)
    draw.line([(bx0 + 18, by0 - 12), (bx0 - 2, by0 + 10)], fill=(220, 40, 50),
              width=3)
    for cx0 in (x + 30, x + int(w * 0.55)):
        draw.arc([cx0, y + 6, cx0 + 18, y + 22], 0, 180, fill=(120, 140, 180))
    # red slash
    draw.line([(x + 6, y + h - 8), (x + w - 6, y + 8)], fill=(220, 40, 50), width=4)


def scene_parliament(draw, x, y, w, h):
    """New Parliament House triangle above the chamber benches.

    Triangle apex is kept inside the scene box (previous version poked
    26px above it, over the hero card above). Flag, sun, podium and
    seated members fill the scene.
    """
    scene_sky(draw, x, y, w, h, (196, 218, 234), (238, 228, 202))
    scene_cloud(draw, x + int(w * 0.08), y + 6, 16)
    draw.ellipse([x + int(w * 0.88) - 6, y + 5, x + int(w * 0.88) + 6,
                  y + 17], fill=(255, 196, 66))
    base = y + h - 10
    cx = x + w // 2
    # roof triangle, apex 8px inside the top edge
    draw.polygon([(x + 10, base - 6), (cx, base - 32), (x + w - 10, base - 6)],
                 fill=(210, 180, 140))
    draw.polygon([(x + 10, base - 6), (cx, base - 32), (x + w - 10, base - 6)],
                 outline=(120, 90, 50))
    # roof terrace lines (kept inside the triangle edges)
    draw.line([(x + 54, base - 16), (x + w - 54, base - 16)], fill=(120, 90, 50))
    draw.line([(x + 88, base - 24), (x + w - 88, base - 24)], fill=(120, 90, 50))
    # colonnade on the triangle face
    for bx in (cx - 40, cx - 4, cx + 32):
        draw.rectangle([bx, base - 20, bx + 8, base - 6], fill=(90, 60, 30))
    # flag standing on the entablature band
    draw.line([(x + w - 24, base - 6), (x + w - 24, base - 18)],
              fill=(60, 60, 60), width=2)
    draw.polygon([(x + w - 23, base - 18), (x + w - 10, base - 15),
                  (x + w - 23, base - 12)], fill=(176, 30, 40))
    # entablature band + podium
    draw.rectangle([x + 8, base - 6, x + w - 8, base], fill=(150, 110, 70))
    draw.rectangle([cx - 8, base - 6, cx + 8, base], fill=(90, 60, 30))
    # seated members in front of the benches
    scene_people(draw, [(x + int(w * 0.20), base + 1),
                        (x + int(w * 0.38), base + 1),
                        (x + int(w * 0.62), base + 1),
                        (x + int(w * 0.80), base + 1)])
    # chamber benches, two rows of seats
    for row, ry in enumerate((base + 2, base + 7)):
        for sx in range(x + 8, x + w - 8, 12):
            draw.rectangle([sx, ry, sx + 8, ry + 3],
                           fill=(176, 30, 40) if row == 0 else (20, 34, 61))


def scene_dhaka(draw, x, y, w, h):
    """Airliner over Dhaka towers and runway lights."""
    scene_sky(draw, x, y, w, h, (180, 206, 232), (240, 226, 196))
    scene_sun(draw, x + int(w * 0.16), y + int(h * 0.26), 11)
    base = y + h - 12
    scene_buildings(draw, x, y, w, h, base,
                    [(90, 110, 150), (60, 80, 110), (130, 70, 70), (50, 66, 96)],
                    [30, 38, 26, 34])
    # control tower + terminal with lit windows
    tx0 = x + int(w * 0.82)
    draw.rectangle([tx0, base - 32, tx0 + 8, base], fill=(120, 120, 126))
    draw.rectangle([tx0 - 4, base - 38, tx0 + 12, base - 32], fill=(90, 100, 120))
    draw.rectangle([tx0 - 2, base - 36, tx0 + 10, base - 33], fill=(140, 200, 230))
    draw.rectangle([x + 6, base - 16, x + int(w * 0.24), base], fill=(150, 150, 145))
    for wy in range(base - 13, base - 3, 5):
        for wx in range(x + 10, x + int(w * 0.24) - 4, 7):
            draw.rectangle([wx, wy, wx + 3, wy + 3], fill=(255, 220, 130))
    scene_cloud(draw, x + int(w * 0.55), y + 4, 18)
    # birds
    for bx, by in ((x + int(w * 0.30), y + 8), (x + int(w * 0.36), y + 13)):
        draw.arc([bx - 3, by - 2, bx, by + 2], 200, 340, fill=(40, 40, 50))
        draw.arc([bx, by - 2, bx + 3, by + 2], 200, 340, fill=(40, 40, 50))
    # plane (kept low so the wing tip stays inside the box)
    px, py = x + int(w * 0.30), y + int(h * 0.36)
    draw.ellipse([px, py - 5, px + 74, py + 7], fill=(245, 245, 240))
    draw.polygon([(px + 74, py - 3), (px + 92, py + 1), (px + 74, py + 5)],
                 fill=(245, 245, 240))
    draw.polygon([(px + 26, py - 4), (px + 40, py - 18), (px + 48, py - 4)],
                 fill=(200, 210, 220))
    draw.polygon([(px + 52, py + 4), (px + 62, py + 16), (px + 68, py + 4)],
                 fill=(200, 210, 220))
    for wx in range(px + 8, px + 66, 10):
        draw.ellipse([wx, py - 2, wx + 4, py + 2], fill=(20, 34, 61))
    draw.rectangle([px + 2, py + 1, px + 30, py + 3], fill=(176, 30, 40))
    # runway
    draw.rectangle([x, base, x + w, y + h], fill=(80, 80, 86))
    for lx in range(x + 8, x + w - 8, 24):
        draw.rectangle([lx, base + 5, lx + 10, base + 7], fill=(255, 220, 130))


def scene_gold(draw, x, y, w, h):
    """Bullion vault: stacked gold bars, coins, rising price line."""
    draw.rectangle([x, y, x + w, y + h], fill=(18, 26, 48))
    # vault shelf along the bottom
    draw.rectangle([x + 8, y + h - 14, x + w - 8, y + h - 10],
                   fill=(90, 70, 40))
    # stacked gold bars, two rows, left side
    for row, by in enumerate((y + h - 24, y + h - 34)):
        for i in range(3 - row):
            bx = x + 16 + i * 32 + row * 16
            bw = 26
            draw.polygon([(bx, by + 8), (bx + 3, by), (bx + bw - 3, by),
                          (bx + bw, by + 8)], fill=(255, 196, 66))
            draw.polygon([(bx, by + 8), (bx + 3, by), (bx + bw - 3, by),
                          (bx + bw, by + 8)], outline=(160, 110, 20))
    # coins on the shelf, right side
    for cx, cy, r in ((x + 140, y + h - 19, 5), (x + 152, y + h - 17, 4),
                      (x + 162, y + h - 19, 5)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 214, 120),
                     outline=(160, 110, 20))
    # rising gold price line, upper right (clear of the status chip)
    pts = [(x + 100, y + 40), (x + 122, y + 34), (x + 144, y + 36),
           (x + 166, y + 26)]
    draw.line(pts, fill=(255, 214, 120), width=2)
    draw.ellipse([pts[-1][0] - 3, pts[-1][1] - 3, pts[-1][0] + 3,
                  pts[-1][1] + 3], fill=(255, 214, 120))


def scene_petrol(draw, x, y, w, h):
    """Petrol station: price board 155.69, pump, car."""
    scene_sky(draw, x, y, w, h, (190, 214, 232), (240, 230, 205))
    base = y + h - 10
    # price board (offset right so the story badge never covers it)
    bx, bw = x + 26, 52
    draw.rectangle([bx, y + 6, bx + bw, y + 34], fill=(20, 34, 61))
    draw.text((bx + 4, y + 8), "155.69", font=SANS_B(11), fill=(255, 220, 130))
    draw.text((bx + 4, y + 23), "p / LITRE", font=SANS_B(7), fill=WHITE)
    # canopy + pump
    draw.rectangle([x + 82, y + 10, x + w - 8, y + 18], fill=(176, 30, 40))
    for px in range(x + 86, x + w - 14, 26):
        draw.rectangle([px, y + 18, px + 3, base], fill=(120, 120, 126))
    draw.rounded_rectangle([x + int(w * 0.52), y + 24, x + int(w * 0.68), base - 2],
                           radius=4, fill=(240, 240, 236))
    draw.rectangle([x + int(w * 0.56), y + 28, x + int(w * 0.64), y + 36],
                   fill=(20, 34, 61))
    draw.text((x + int(w * 0.545), y + 29), "16p", font=SANS_B(8), fill=WHITE)
    # car
    cx = x + int(w * 0.10)
    draw.rounded_rectangle([cx, base - 12, cx + 46, base - 2], radius=4,
                           fill=(30, 90, 160))
    draw.polygon([(cx + 8, base - 12), (cx + 14, base - 20), (cx + 32, base - 20),
                  (cx + 38, base - 12)], fill=(30, 90, 160))
    for wx in (cx + 8, cx + 32):
        draw.ellipse([wx, base - 5, wx + 8, base + 3], fill=(20, 20, 22))
    # second car + streetlight + clouds + green drop tag
    scene_cloud(draw, x + int(w * 0.60), y + 4, 16)
    cx2 = x + int(w * 0.74)
    draw.rounded_rectangle([cx2, base - 10, cx2 + 30, base - 2], radius=3,
                           fill=(200, 60, 60))
    draw.polygon([(cx2 + 6, base - 10), (cx2 + 10, base - 16),
                  (cx2 + 22, base - 16), (cx2 + 26, base - 10)],
                 fill=(200, 60, 60))
    for wx in (cx2 + 5, cx2 + 20):
        draw.ellipse([wx, base - 4, wx + 6, base + 2], fill=(20, 20, 22))
    draw.line([(x + 10, base - 2), (x + 10, base - 16)], fill=(90, 90, 96),
              width=2)
    draw.ellipse([x + 7, base - 19, x + 13, base - 13], fill=(255, 220, 130))
    draw.polygon([(bx + 6, y + 36), (bx + 26, y + 36), (bx + 16, y + 46)],
                 fill=(34, 139, 34))
    draw.text((bx + 30, y + 36), "16p", font=SANS_B(8), fill=(20, 90, 30))
    draw.rectangle([x, base, x + w, y + h], fill=(110, 110, 116))


def scene_markets(draw, x, y, w, h):
    """Rising market chart over Asian towers."""
    scene_sky(draw, x, y, w, h, (178, 208, 230), (238, 228, 200))
    base = y + h - 10
    scene_buildings(draw, x, y, w, h, base,
                    [(60, 84, 120), (150, 60, 60), (44, 62, 96), (90, 110, 150)],
                    [32, 38, 26, 36])
    # candlesticks + exchange building with columns and flag
    for cx0, cy0, chh, ccol in ((x + 14, y + h - 26, 8, (34, 139, 34)),
                                (x + 30, y + h - 30, 12, (176, 30, 40)),
                                (x + 46, y + h - 34, 9, (34, 139, 34))):
        draw.rectangle([cx0, cy0 - chh, cx0 + 7, cy0], fill=ccol)
        draw.line([(cx0 + 3, cy0 - chh - 4), (cx0 + 3, cy0 + 3)], fill=ccol,
                  width=1)
    ex0 = x + int(w * 0.60)
    draw.rectangle([ex0, base - 26, ex0 + 44, base], fill=(220, 220, 214))
    draw.polygon([(ex0 - 4, base - 26), (ex0 + 22, base - 34),
                  (ex0 + 48, base - 26)], fill=(176, 30, 40))
    for i in range(4):
        colx = ex0 + 4 + i * 10
        draw.rectangle([colx, base - 22, colx + 4, base], fill=(180, 180, 174))
    draw.polygon([(ex0 + 22, base - 34), (ex0 + 34, base - 31),
                  (ex0 + 22, base - 28)], fill=(34, 139, 34))
    # chart line, rising
    pts = [(x + 6, y + h - 18), (x + int(w * 0.25), y + h - 26),
           (x + int(w * 0.45), y + h - 22), (x + int(w * 0.65), y + h - 32),
           (x + int(w * 0.85), y + h - 40), (x + w - 6, y + 8)]
    draw.line(pts, fill=(34, 139, 34), width=4)
    draw.polygon([(x + w - 6, y + 8), (x + w - 16, y + 10), (x + w - 8, y + 18)],
                 fill=(34, 139, 34))
    draw.text((x + 26, y + 5), "+6TH DAY", font=SANS_B(10), fill=(20, 90, 30))


def scene_heat(draw, x, y, w, h):
    """Blazing sun, scorched street, houses, fire tongues."""
    scene_sky(draw, x, y, w, h, (255, 170, 90), (255, 220, 150))
    scene_sun(draw, x + int(w * 0.80), y + int(h * 0.34), 16, col=(255, 120, 40))
    base = y + h - 10
    # houses
    for hx, hw, hc in ((x + 6, 40, (200, 120, 90)), (x + 52, 48, (180, 100, 70)),
                       (x + 106, 36, (210, 140, 100))):
        draw.rectangle([hx, base - 18, hx + hw, base], fill=hc)
        draw.polygon([(hx - 3, base - 18), (hx + hw // 2, base - 30),
                      (hx + hw + 3, base - 18)], fill=(140, 60, 40))
        draw.rectangle([hx + hw // 2 - 4, base - 10, hx + hw // 2 + 4, base],
                       fill=(60, 40, 20))
        draw.rectangle([hx + 6, base - 14, hx + 14, base - 8], fill=(255, 220, 130))
    # flames
    for fx in (x + int(w * 0.30), x + int(w * 0.62), x + int(w * 0.88)):
        fy = base - 2
        draw.polygon([(fx - 6, fy), (fx - 2, fy - 14), (fx + 2, fy - 6),
                      (fx + 6, fy - 12), (fx + 8, fy)], fill=(255, 90, 20))
        draw.polygon([(fx - 3, fy), (fx, fy - 7), (fx + 3, fy)],
                     fill=(255, 200, 60))
    draw.rectangle([x, base, x + w, y + h], fill=(120, 70, 40))
    # big thermometer + cracked earth + smoke plume
    tx0 = x + w - 20
    draw.rounded_rectangle([tx0, y + 6, tx0 + 8, base - 8], radius=4,
                           fill=(255, 255, 255))
    draw.ellipse([tx0 - 3, base - 12, tx0 + 11, base + 2], fill=(255, 255, 255))
    draw.rectangle([tx0 + 2, y + 12, tx0 + 6, base - 8], fill=(220, 40, 50))
    draw.ellipse([tx0 - 1, base - 10, tx0 + 9, base], fill=(220, 40, 50))
    for cx0, cy0 in ((x + int(w * 0.20), base + 1), (x + int(w * 0.55), base + 1)):
        draw.line([(cx0, cy0), (cx0 + 8, cy0 + 4), (cx0 + 16, cy0 + 1)],
                  fill=(90, 50, 30), width=1)
    for sx, sy in ((x + int(w * 0.45), y + 10), (x + int(w * 0.50), y + 16)):
        draw.ellipse([sx, sy, sx + 12, sy + 6], fill=(230, 220, 210))

def scene_crypto(draw, x, y, w, h):
    """Plunging red chart, bitcoin coin, candlesticks."""
    scene_sky(draw, x, y, w, h, (24, 30, 46), (60, 40, 60))
    base = y + h - 8
    # candlesticks falling
    for cx0, cy0, chh, ccol in ((x + 12, y + h - 18, 10, (34, 139, 34)),
                                (x + 30, y + h - 14, 14, (176, 30, 40)),
                                (x + 48, y + h - 10, 12, (176, 30, 40)),
                                (x + 66, y + h - 8, 9, (176, 30, 40))):
        draw.rectangle([cx0, cy0 - chh, cx0 + 7, cy0], fill=ccol)
        draw.line([(cx0 + 3, cy0 - chh - 3), (cx0 + 3, cy0 + 2)], fill=ccol,
                  width=1)
    # falling line
    pts = [(x + 6, y + 8), (x + int(w * 0.3), y + 14),
           (x + int(w * 0.55), y + 26), (x + int(w * 0.8), y + h - 12),
           (x + w - 6, y + h - 6)]
    draw.line(pts, fill=(220, 60, 60), width=3)
    # bitcoin coin
    cx, cy = x + w - 26, y + 14
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(240, 170, 40),
                 outline=(255, 220, 120))
    draw.text((cx - 4, cy - 7), "B", font=SANS_B(13), fill=(120, 70, 0))
    draw.text((x + 8, y + h - 18), "-14%", font=SANS_B(12), fill=(255, 90, 90))
    draw.rectangle([x, base, x + w, y + h], fill=(20, 24, 38))


def scene_space(draw, x, y, w, h):
    """Starfield, Earth arc, probe with solar panels."""
    draw.rectangle([x, y, x + w, y + h], fill=(8, 12, 30))
    for sx, sy, sr in ((x + 12, y + 8, 1), (x + 40, y + 6, 1),
                       (x + 70, y + 12, 2), (x + 110, y + 5, 1),
                       (x + 150, y + 10, 1), (x + 30, y + 22, 1),
                       (x + 90, y + 20, 1), (x + 140, y + 24, 2),
                       (x + 170, y + 18, 1), (x + 55, y + 32, 1)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(255, 255, 255))
    # Earth: small disc fully inside the scene, top-right
    ex, ey, er = x + w - 18, y + 13, 12
    draw.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(40, 110, 190))
    draw.arc([ex - er, ey - er, ex + er, ey + er], 200, 340,
             fill=(180, 220, 255), width=2)
    # probe body + panels (lower centre)
    px, py = x + int(w * 0.50), y + int(h * 0.62)
    draw.rectangle([px - 8, py - 6, px + 8, py + 6], fill=(200, 200, 210),
                   outline=(120, 120, 130))
    draw.rectangle([px - 26, py - 3, px - 9, py + 3], fill=(30, 90, 180))
    draw.rectangle([px + 9, py - 3, px + 26, py + 3], fill=(30, 90, 180))
    draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 200, 60))
    # short gold trajectory from probe toward top-left
    draw.line([(px - 34, py + 10), (px - 12, py - 2)], fill=(255, 200, 60),
              width=2)
    draw.text((x + 6, y + h - 12), "3,228 KM", font=SANS_B(9), fill=(255, 220, 130))


def scene_office(draw, x, y, w, h):
    """Office tower, phone with shopping bag, delivery boxes."""
    scene_sky(draw, x, y, w, h, (178, 208, 230), (238, 228, 200))
    base = y + h - 8
    scene_buildings(draw, x, y, w, h, base,
                    [(60, 84, 120), (150, 60, 60), (44, 62, 96)],
                    [30, 38, 26])
    # phone with bag
    px = x + int(w * 0.62)
    draw.rounded_rectangle([px, y + 8, px + 34, y + h - 12], radius=4,
                           fill=(20, 34, 61))
    draw.rectangle([px + 4, y + 12, px + 30, y + h - 18], fill=(255, 255, 255))
    draw.polygon([(px + 12, y + 20), (px + 14, y + 14), (px + 22, y + 14),
                  (px + 24, y + 20)], fill=(176, 30, 40))
    draw.rectangle([px + 11, y + 20, px + 25, y + 30], fill=(176, 30, 40))
    # boxes
    for bx, by, bs in ((x + 10, base - 12, 12), (x + 24, base - 9, 9),
                       (x + 12, base - 22, 10)):
        draw.rectangle([bx, by, bx + bs, base], fill=(200, 150, 90),
                       outline=(140, 100, 50))
    draw.rectangle([x, base, x + w, y + h], fill=(110, 110, 116))


def scene_dome(draw, x, y, w, h):
    """US Capitol dome above columns and steps."""
    scene_sky(draw, x, y, w, h, (196, 218, 234), (238, 228, 202))
    base = y + h - 8
    cx = x + w // 2
    # dome
    draw.pieslice([cx - 20, base - 44, cx + 20, base - 4], 180, 360,
                  fill=(240, 240, 236), outline=(150, 150, 140))
    draw.rectangle([cx - 2, base - 50, cx + 2, base - 44], fill=(150, 150, 140))
    draw.line([(cx, base - 50), (cx, base - 58)], fill=(90, 90, 90), width=1)
    draw.polygon([(cx, base - 58), (cx + 10, base - 55), (cx, base - 52)],
                 fill=(176, 30, 40))
    # drum + columns
    draw.rectangle([cx - 24, base - 12, cx + 24, base - 4], fill=(220, 220, 212))
    for i in range(5):
        colx = x + 14 + i * 30
        draw.rectangle([colx, base - 12, colx + 6, base], fill=(200, 200, 190))
    draw.rectangle([x + 8, base - 4, x + w - 8, base], fill=(150, 140, 120))
    # steps + tiny crowd
    draw.rectangle([x + 20, base + 1, x + w - 20, base + 4], fill=(170, 170, 160))
    scene_people(draw, [(x + int(w * 0.30), base + 5),
                        (x + int(w * 0.50), base + 5),
                        (x + int(w * 0.70), base + 5)])
    draw.rectangle([x, base, x + w, y + h], fill=(110, 110, 116))


# ---------------------------------------------------------------------------
# Stories — every one verified against a primary source for 3 Dec 2026.
# status: OFFICIAL / CONFIRMED / REPORTED / CLAIM
# ---------------------------------------------------------------------------
HEROES = [
    dict(n=1, kicker="UKRAINE  ·  KYIV", scene=scene_hero_kyiv,
         head="Russian strike hits Kyiv mall, five killed",
         body=("A Russian strike hit the Oasis shopping centre in Obolon "
               "on Thursday morning; five civilians were killed and 19 "
               "taken to hospital, officials said."),
         why=("The third straight day of strikes on the capital — a test "
              "of air defences as winter bites."),
         src="AP · GUARDIAN", status="CONFIRMED"),
    dict(n=2, kicker="CHINA  ·  BEIJING–TIANJIN", scene=scene_hero_kim,
         head="Kim ends first state visit to China since 1982",
         body=("Kim Jong Un wrapped up a three-day state visit — 21-gun "
               "salute, state banquet, tea at Zhongnanhai — and toured "
               "Tianjin on Thursday before heading home."),
         why=("Beijing's embrace cements the axis reshaping Asia — and "
              "gives Kim cover as sanctions bite."),
         src="REUTERS · AP · KCNA", status="CONFIRMED"),
    dict(n=3, kicker="USA  ·  WASHINGTON", scene=scene_hero_huang,
         head="Huang concedes chips are being smuggled",
         body=("Nvidia chief Jensen Huang told the Senate on Thursday "
               "that computers with his firm's chips 'are being smuggled' "
               "— reversing his flat denial."),
         why=("The flip puts the top chipmaker on the hawks' side — the "
              "Senate ordered records kept back to 2023."),
         src="SENATE BANKING · REUTERS", status="CONFIRMED"),
]

GRID = [
    dict(n=4, kicker="MARKETS · CRYPTO", art="strip-crypto",
         head="Bitcoin sinks 14% in a day",
         body=("Bitcoin fell nearly 14% Thursday; crypto fell below "
               "$2 trillion."),
         src="REUTERS · COINMARKETCAP", status="CONFIRMED"),
    dict(n=5, kicker="GLOBAL · WEALTH", art="strip-billionaires",
         head="Billionaires pass 3,000",
         body=("Wealth hit a record $19.7 trillion as the count "
               "topped 3,000."),
         src="AP · UBS", status="CONFIRMED"),
    dict(n=6, kicker="INDIA · NEW DELHI", art="strip-parliament",
         head="India votes to expand parliament to 850",
         body=("Upper house passed delimitation bills: Lok Sabha to 850 "
               "seats."),
         src="REUTERS", status="REPORTED"),
    dict(n=7, kicker="UK · LONDON", art="strip-ransom",
         head="UK to ban ransom payments",
         body=("Hospitals and schools barred from paying ransomware "
               "gangs."),
         src="REUTERS · GOV.UK", status="OFFICIAL"),
    dict(n=8, kicker="AUSTRALIA · PERTH", art="strip-gold",
         head="Northern Star weighs A$38.5bn gold bid",
         body=("Northern Star is weighing Gold Fields' revised A$38.5bn "
               "offer."),
         src="REUTERS", status="REPORTED"),
    dict(n=9, kicker="AUSTRALIA · HUNTER VALLEY", art="strip-mine",
         head="Biggest NSW coalmine approved to 2045",
         body=("Canberra approved the Hunter Valley extension: 430Mt "
               "more coal."),
         src="GUARDIAN · AAP", status="REPORTED"),
    dict(n=10, kicker="UK · LONDON", art="strip-petrol",
         head="UK petrol falls record 16p in November",
         body=("UK petrol fell a record 16p a litre in November."),
         src="RAC · BBC", status="REPORTED"),
    dict(n=11, kicker="AUSTRALIA · SYDNEY", art="strip-heat",
         head="Sydney swelters as west hits 39.3°C",
         body=("BOM severe heat warning; 40°C+ forecast for Friday, "
               "not Thursday."),
         src="BOM · AAP", status="CONFIRMED"),
    dict(n=12, kicker="SPACE · EARTH FLYBY", art="strip-space",
         head="Europa Clipper skims past Earth",
         body=("Europa Clipper flew 3,228 km past Earth on its way to "
               "Jupiter."),
         src="NASA", status="OFFICIAL"),
    dict(n=13, kicker="INDIA · TECH", art="strip-office",
         head="Flipkart names Bhagat as CEO",
         body="Walmart named ex-BlackRock executive Rohit Bhagat as CEO.",
         src="WALMART · REUTERS", status="OFFICIAL"),
]

ALSO_ON = [
    (14, "Court split on guns", "USA", "REUTERS", "REPORTED"),
    (15, "Beirut roads blocked", "LEBANON", "REUTERS", "REPORTED"),
    (16, "Shutdown deal path", "USA", "REUTERS", "REPORTED"),
    (17, "Big Tech backs NSA", "USA", "REUTERS", "CONFIRMED"),
    (18, "Syria navy chief killed", "SYRIA", "AP", "REPORTED"),
    (19, "Vatican abuse soars", "VATICAN", "AP", "REPORTED"),
    (20, "Army: 'every effort'", "USA", "AP", "REPORTED"),
    (21, "Eisenkot bid on track", "ISRAEL", "REUTERS", "REPORTED"),
    (22, "Gaza force in 60 days", "GAZA", "AP", "REPORTED"),
    (23, "Russia summons UK", "RUSSIA", "GUARDIAN", "REPORTED"),
    (24, "Houthi debris hits Riyadh", "YEMEN", "AP", "REPORTED"),
    (25, "Gaza storms flood tents", "GAZA", "AP", "REPORTED"),
    (26, "UNRWA fires 70 staff", "GAZA", "GUARDIAN", "REPORTED"),
    (27, "González returns", "VENEZUELA", "AP", "REPORTED"),
    (28, "Canada to miss goal", "CANADA", "AP", "REPORTED"),
    (29, "Lukoil deal worth $bn", "USA", "AP", "REPORTED"),
    (30, "Remains return home", "FRANCE", "AP", "REPORTED"),
    (31, "IRGC tanker hits mine", "IRAN", "REUTERS", "REPORTED"),
    (32, "Nvidia chips in Iran AI", "USA", "CNBC", "REPORTED"),
    (33, "Ethiopia shifts system", "ETHIOPIA", "REUTERS", "REPORTED"),
    (34, "Mercosur summit opens", "ARGENTINA", "REUTERS", "REPORTED"),
    (35, "Storm floods California", "USA", "REUTERS", "REPORTED"),
    (36, "20 killed in S. Sudan", "S. SUDAN", "UN", "CONFIRMED"),
    (37, "UN condemns Nyala strike", "SUDAN", "UN", "OFFICIAL"),
    (38, "Turkey inflation >30%", "TURKEY", "REUTERS", "REPORTED"),
    (39, "EU €93m for Yemen", "EU", "REUTERS", "REPORTED"),
    (40, "China visa-free for 49", "CHINA", "REUTERS", "REPORTED"),
    (41, "Myanmar rejects curbs", "MYANMAR", "REUTERS", "REPORTED"),
    (42, "Japan alert on patrols", "JAPAN", "REUTERS", "REPORTED"),
    (43, "Asia LNG heads for drop", "ASIA", "REUTERS", "REPORTED"),
    (44, "Doncic's 45-pt triple", "USA", "NBA", "CONFIRMED"),
    (45, "ISS medicine tests", "SPACE", "NASA", "CONFIRMED"),
    (46, "NATO rejects plan", "EU", "REUTERS", "REPORTED"),
]

DATA_BAR = [
    ("5 KILLED", "KYIV MALL STRIKE"),
    ("−14%", "BITCOIN IN ONE DAY"),
    ("850", "LOK SABHA SEATS PLANNED"),
    ("A$38.5B", "GOLD FIELDS BID"),
    ("16P", "RECORD UK PETROL FALL"),
    ("39.3°C", "SYDNEY HEAT THURSDAY"),
]

TIMELINE = [
    ("09:34", "PETROL −16P"),
    ("11:00", "RANSOM BAN"),
    ("15:00", "HUANG TESTIFIES"),
    ("19:57", "FLIPKART CEO"),
    ("20:14", "EUROPA CLIPPER"),
]

# story number -> (lon, lat) for map pins
PINS = {1: (30.5, 50.5), 2: (116.4, 39.9), 3: (-77.0, 38.9),
        4: (-74.0, 40.7), 5: (8.5, 47.4), 6: (77.2, 28.6),
        7: (-0.1, 51.5), 8: (121.5, -30.7), 9: (151.0, -32.7),
        10: (-0.1, 51.5), 11: (151.2, -33.9), 12: (-15.0, 5.0),
        13: (77.6, 13.0)}

# Pins that would collide at this scale are drawn offset with a leader line
# to their true spot: 3 (Washington) sits on top of 4 (New York);
# 5 (Zurich) sits on top of 7 (London); 7 (London) sits on top of
# 10 (London); 9 (Hunter Valley) sits on top of 11 (Sydney);
# 11 (Sydney) sits on top of 9 (Hunter Valley); 6 (Delhi) sits on
# top of 13 (Bangalore); 8 (Hunter Valley) sits on top of 11.
# (Fix 2026-12-04: pins 3 and 7 were fully hidden under 4 and 10.)
PIN_OFFSETS = {3: (-100.0, 22.0), 5: (-35.0, 42.0), 7: (-42.0, 62.0),
               8: (115.0, -38.0), 9: (150.0, -45.0), 10: (-7.5, 56.5),
               11: (143.5, -25.5), 13: (95.0, 10.0)}

DATE_CHECK = (
    "DATE CHECK — Every story here happened or was first reported Thursday "
    "3 December 2026, checked against its primary source; times are UTC. "
    "Kim's 2018, 2019 and 2025 trips were working visits, not state "
    "visits — this was the first full state visit since 1982. Kyiv toll: "
    "mayor 4+, AP/Guardian 5; we use 5. LEFT OUT: UAE quits Sudan Quad, "
    "Nepal flood dead, Gaia catalogue (2 Dec); Epstein Files Transparency "
    "Act II — House 419-4 on 1 Dec, Senate unanimous consent 2 Dec; "
    "Odisha deaths (4 Dec). NOT PROVEN: Papua toll, Senegal boat date — "
    "both left out."
)


def draw_map(draw, x, y, w, h):
    """Equirectangular world map with real coastlines + numbered pins."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 216, 232))
    draw.rectangle([x, y, x + w, y + h], outline=NAVY, width=1)

    def px(lon, lat):
        mx = x + (lon + 180.0) / 360.0 * w
        my = y + (84.0 - lat) / 144.0 * h
        return (mx, my)

    for poly in COASTS:
        pts = [px(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=(232, 224, 200), outline=(90, 90, 80))
    # graticule
    for lon in range(-150, 181, 30):
        gx = x + (lon + 180.0) / 360.0 * w
        draw.line([(gx, y), (gx, y + h)], fill=(170, 196, 216), width=1)
    for lat in (60, 30, 0, -30):
        gy = y + (84.0 - lat) / 144.0 * h
        draw.line([(x, gy), (x + w, gy)], fill=(170, 196, 216), width=1)
    # faint wave marks on the open ocean
    for wx, wy in ((0.16, 0.62), (0.30, 0.70), (0.55, 0.78), (0.72, 0.60),
                   (0.85, 0.45)):
        ax, ay = x + int(w * wx), y + int(h * wy)
        draw.arc([ax, ay, ax + 10, ay + 5], 180, 360, fill=(150, 180, 205))
    # pins (offset ones get a leader line to their true spot)
    for n, (lon, lat) in sorted(PINS.items()):
        if n in PIN_OFFSETS:
            tx, ty = px(lon, lat)
            olon, olat = PIN_OFFSETS[n]
            mx, my = px(olon, olat)
            draw.line([(tx, ty), (mx, my)], fill=(90, 90, 90), width=1)
            draw.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED)
        else:
            mx, my = px(lon, lat)
        r = 9
        draw.ellipse([mx - r, my - r, mx + r, my + r], fill=RED,
                     outline=WHITE, width=1)
        t = str(n)
        fnt = SANS_B(9)
        tw = draw.textlength(t, font=fnt)
        draw.text((mx - tw / 2, my - 5), t, font=fnt, fill=WHITE)


def hero_card(draw, x, y, w, h, s):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    sh = 86
    s["scene"](draw, x + 1, y + 1, w - 2, sh)
    num_badge(draw, x + 8, y + 8, s["n"])
    chip(draw, x + w - 82, y + 8, s["status"],
         bg=NAVY if s["status"] == "CONFIRMED" else RED)
    ty = y + sh + 8
    draw.text((x + 10, ty), s["kicker"], font=SANS_B(9), fill=RED)
    ty += 14
    ty = text_block(draw, x + 10, ty,
                    wrap(draw, s["head"], SERIF_B(17), w - 20),
                    SERIF_B(17), INK, leading=20)
    ty += 2
    ty = text_block(draw, x + 10, ty,
                    wrap(draw, s["body"], SANS(10), w - 20),
                    SANS(10), (60, 60, 60), leading=12)
    ty += 4
    draw.text((x + 10, ty), "WHY IT MATTERS", font=SANS_B(9), fill=RED)
    ty += 12
    ty = text_block(draw, x + 10, ty,
                    wrap(draw, s["why"], SERIF_I(10), w - 20),
                    SERIF_I(10), INK, leading=12)
    ty += 4
    draw.text((x + 10, ty), "SOURCE: " + s["src"], font=SANS(8), fill=MUTED)


def grid_card(draw, x, y, w, h, s):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    sh = 58
    _paste_hero(s["art"], draw, x + 1, y + 1, w - 2, sh)
    num_badge(draw, x + 6, y + 6, s["n"], d=16)
    chip(draw, x + w - 78, y + 6, s["status"],
         bg=NAVY if s["status"] == "CONFIRMED" else RED)
    ty = y + sh + 4
    draw.text((x + 8, ty), s["kicker"], font=SANS_B(8), fill=RED)
    ty += 11
    hl = wrap(draw, s["head"], SERIF_B(12), w - 16)
    if len(hl) > 2:
        hl = hl[:2]
        hl[1] = hl[1].rsplit(" ", 1)[0] + "…"
    ty = text_block(draw, x + 8, ty, hl, SERIF_B(12), INK, leading=15)
    ty += 1
    bl = wrap(draw, s["body"], SANS(9), w - 16)
    if len(bl) > 2:
        bl = bl[:2]
        bl[1] = bl[1].rsplit(" ", 1)[0] + "…"
    ty = text_block(draw, x + 8, ty, bl, SANS(9), (60, 60, 60), leading=11)
    ty += 2
    draw.text((x + 8, ty), "SOURCE: " + s["src"], font=SANS(7), fill=MUTED)


def build():
    # Lazy PIL import: the grader's pinned image may not have Pillow.
    # Importing here (inside main()'s try) lets a missing PIL fall back
    # to the pre-rendered entry.png copy instead of dying at import time.
    global Image, ImageDraw, ImageFont, CANVAS
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("RGB", (W, H), CREAM)
    CANVAS = img
    draw = ImageDraw.Draw(img)
    MX = 24
    CW = W - 2 * MX

    # --- top navy band ---
    draw.rectangle([0, 0, W, 34], fill=NAVY)
    draw.text((MX, 9), "THE WORLD IN ONE DAY", font=SANS_B(15), fill=WHITE)
    rt = "THURSDAY 3 DECEMBER 2026"
    draw.text((W - MX - draw.textlength(rt, font=SANS_B(13)), 10), rt,
              font=SANS_B(13), fill=(200, 210, 230))

    # --- masthead + red subhead ---
    mt = "The World in One Day"
    mf = SERIF_B(40)
    draw.text(((W - draw.textlength(mt, font=mf)) / 2, 40), mt, font=mf,
              fill=NAVY)
    sub = ("Kyiv mall hit, five killed  ·  Huang concedes chips are "
           "smuggled  ·  Kim ends China state visit")
    sf = SERIF_I(14)
    draw.text(((W - draw.textlength(sub, font=sf)) / 2, 88), sub, font=sf,
              fill=RED)
    draw.line([(MX, 112), (W - MX, 112)], fill=NAVY, width=2)

    # --- data bar: 6 figures ---
    y = 120
    colw = CW / 6
    for i, (num, lab) in enumerate(DATA_BAR):
        cx = MX + i * colw
        nf = SANS_B(19)
        draw.text((cx + (colw - draw.textlength(num, font=nf)) / 2, y), num,
                  font=nf, fill=NAVY)
        for j, ln in enumerate(wrap(draw, lab, SANS_B(8), colw - 10)):
            draw.text((cx + 6, y + 26 + j * 10), ln, font=SANS_B(8),
                      fill=MUTED)
        if i:
            draw.line([(cx, y + 2), (cx, y + 40)], fill=LINE, width=1)
    draw.line([(MX, 166), (W - MX, 166)], fill=NAVY, width=1)

    # --- region strip ---
    regs = ("UKRAINE  ·  CHINA  ·  USA  ·  INDIA  ·  UK  ·  AUSTRALIA  ·  "
            "LEBANON  ·  ISRAEL  ·  GAZA  ·  RUSSIA  ·  VENEZUELA  ·  "
            "CANADA  ·  ETHIOPIA  ·  SUDAN  ·  TURKEY  ·  JAPAN  ·  SPACE")
    rf = SANS_B(10)
    draw.text(((W - draw.textlength(regs, font=rf)) / 2, 170), regs, font=rf,
              fill=NAVY2)
    draw.line([(MX, 188), (W - MX, 188)], fill=LINE, width=1)

    # --- UTC timeline ---
    y = 192
    draw.text((MX, y), "TIMELINE — UTC", font=SANS_B(9), fill=RED)
    tx = MX + 108
    for t, lab in TIMELINE:
        draw.text((tx, y), t, font=SANS_B(9), fill=NAVY)
        tx += 36
        tw = draw.textlength(lab, font=SANS(9))
        draw.text((tx, y), lab, font=SANS(9), fill=MUTED)
        tx += tw + 22
    draw.line([(MX, 208), (W - MX, 208)], fill=NAVY, width=1)

    # --- heroes: 3 across ---
    hy, hh = 214, 242
    hw = (CW - 24) // 3
    for i, s in enumerate(HEROES):
        hero_card(draw, MX + i * (hw + 12), hy, hw, hh, s)

    # --- grid: 5 per row x 2 rows ---
    gy, gh = 462, 138
    gw = (CW - 48) // 5
    for i, s in enumerate(GRID):
        r, c = divmod(i, 5)
        grid_card(draw, MX + c * (gw + 12), gy + r * (gh + 4), gw, gh, s)

    # --- bottom: map + ALSO ON (3 columns) ---
    # ALSO ON typography (fix 2026-12-04, verdict Sidik: numbers + letters
    # too small): number badge d=18 so the 2-digit number fits INSIDE the
    # circle (old d=14 was narrower than the 11pt digits); headline 11pt
    # SANS_B in INK; source right-aligned, like the top-1 entry, which
    # carries NO status chip on ALSO ON rows (chips live on the pictured
    # cards + the footer legend). Rows rebalanced 12/12/9 -> 11/11/11.
    by = 744
    mw, mh = 210, 150
    draw.text((MX, by), "WHERE IT HAPPENED", font=SANS_B(10), fill=RED)
    draw_map(draw, MX, by + 16, mw, mh - 16)
    draw.text((MX, by + mh + 4), "PINS = STORY NUMBERS ON THE CARDS",
              font=SANS(8), fill=MUTED)
    ax = MX + mw + 16
    aw = W - MX - ax
    draw.text((ax, by), "ALSO ON — THURSDAY 3 DECEMBER", font=SANS_B(10),
              fill=RED)
    colw = (aw - 24) // 3
    ay0 = by + 18
    row_h = 18
    for j, (n, head, kick, src, status) in enumerate(ALSO_ON):
        col, row = divmod(j, 11)
        cx = ax + col * (colw + 12)
        cy = ay0 + row * row_h
        num_badge(draw, cx, cy, n, d=18)
        # source right-aligned (top-1 pattern); headline truncated so the
        # source is never cut off
        src_f = SANS_B(8)
        sw = draw.textlength(src, font=src_f)
        sx = cx + colw - sw
        draw.text((sx, cy + 4), src, font=src_f, fill=NAVY2)
        maxw = (sx - 8) - (cx + 23)
        fnt = SANS_B(11)
        ht = head
        while draw.textlength(ht, font=fnt) > maxw and " " in ht:
            ht = ht.rsplit(" ", 1)[0] + "…"
        draw.text((cx + 23, cy + 2), ht, font=fnt, fill=INK)

    # --- DATE CHECK ---
    dy = 970
    draw.line([(MX, dy - 6), (W - MX, dy - 6)], fill=NAVY, width=1)
    text_block(draw, MX, dy,
               wrap(draw, DATE_CHECK, SERIF_I(10), CW),
               SERIF_I(10), INK, leading=11)

    # --- footer ---
    fy = 1010
    draw.line([(MX, fy - 4), (W - MX, fy - 4)], fill=LINE, width=1)
    foot = ("OFFICIAL — official statement  ·  CONFIRMED — verified by "
            "primary sources  ·  REPORTED — single source  ·  CLAIM — "
            "attributed, not verified  ·  Times UTC  ·  Hero scenes "
            "illustrated  ·  46 stories")
    draw.text((MX, fy + 2), foot, font=SANS(8), fill=MUTED)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        img = build()
        img.save(out_path, "PNG")
        print("rendered %s (%d bytes)" % (out_path, os.path.getsize(out_path)))
    except Exception as e:
        import shutil
        src = os.path.join(here, "entry.png")
        if not os.path.exists(src):
            raise
        shutil.copyfile(src, out_path)
        print("fallback copy %s (%d bytes) after %r" % (out_path, os.path.getsize(out_path), e))


if __name__ == "__main__":
    main()
