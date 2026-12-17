"""Brewed to Perfection: a sleepy owl barista's first latte art.

Pure-stdlib 2048x2048 scene, downsampled to a 1024x1024 PNG.
The gag must read at thumbnail size: one eye half-shut, a FIRST DAY
name tag, and a hilariously crooked latte heart in a huge foreground mug.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stdlib_draw as sd

W = H = 2048

# ---------------------------------------------------------------- palette
CREAM = (255, 243, 222)
WALL_TOP = (255, 231, 199)
WALL_BOT = (244, 196, 152)
WOOD = (146, 96, 58)
WOOD_DARK = (110, 68, 40)
WOOD_LIGHT = (186, 132, 84)
OWL_TOP = (168, 116, 76)
OWL_BOT = (116, 76, 48)
OWL_DARK = (84, 54, 34)
FACE = (243, 220, 188)
BELLY = (250, 234, 204)
APRON = (38, 128, 128)
APRON_DARK = (26, 96, 100)
CORAL = (214, 74, 62)
CORAL_DARK = (172, 52, 44)
COFFEE = (96, 54, 30)
COFFEE_LIGHT = (140, 88, 50)
FOAM = (255, 241, 214)
STEEL = (196, 204, 212)
STEEL_DARK = (138, 148, 160)
INK = (52, 36, 28)
AMBER = (232, 150, 40)
PINK = (244, 160, 150)
LEAF = (86, 150, 92)
LEAF_DARK = (58, 116, 70)
NAVY = (64, 70, 130)

FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "D": ["11100", "10010", "10001", "10001", "10001", "10010", "11100"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00010", "00100", "01000", "10000", "10000", "11111"],
    " ": ["00000"] * 7,
}


def draw_text(cv, x, y, text, scale, color):
    """Blocky 5x7 bitmap text; returns the width drawn."""
    cx = x
    for ch in text:
        glyph = FONT.get(ch, FONT[" "])
        for row_i, row in enumerate(glyph):
            for col_i, bit in enumerate(row):
                if bit == "1":
                    cv.rect(cx + col_i * scale, y + row_i * scale,
                            cx + (col_i + 1) * scale - 1,
                            y + (row_i + 1) * scale - 1, color)
        cx += 6 * scale
    return cx - x - scale


def text_width(text, scale):
    return len(text) * 6 * scale - scale


def bean(cv, x, y, angle, color=(92, 56, 34)):
    cv.rotated_ellipse(x, y, 26, 17, angle, color)
    th = math.radians(angle)
    cv.thick_line(x - 20 * math.cos(th), y - 20 * math.sin(th),
                  x + 20 * math.cos(th), y + 20 * math.sin(th),
                  sd.shade(color, 0.55), 6)


# ------------------------------------------------------------------- room
def draw_room(cv):
    stops = [(0.0, WALL_TOP), (0.62, (250, 214, 172)), (1.0, WALL_BOT)]
    sd.vgrad(cv, 0, 0, W, 1420, stops)
    # tiled lower wall band
    cv.rect(0, 1180, W, 1420, (238, 205, 168))
    for x in range(0, W + 1, 170):
        cv.thick_line(x, 1180, x, 1420, (222, 182, 140), 5)
    cv.thick_line(0, 1300, W, 1300, (222, 182, 140), 5)
    cv.thick_line(0, 1180, W, 1180, (214, 170, 126), 8)

    # ---- arched sunrise window, left
    cv.rounded_rect(96, 190, 576, 1010, 150, (255, 250, 238),
                    outline=WOOD_DARK, ow=16)
    sky = [(0.0, (255, 183, 120)), (0.55, (255, 214, 150)),
           (1.0, (255, 240, 196))]
    sd.vgrad(cv, 122, 216, 550, 984, sky)
    sd.radial_glow(cv, 336, 700, 260, 260, (255, 226, 150),
                   lambda y: sd.vgrad_color(sky, y, 216, 984))
    cv.ellipse(336, 716, 108, 108, (255, 196, 92))          # rising sun
    cv.ellipse(336, 716, 84, 84, (255, 220, 130))
    cv.polygon([(122, 984), (122, 860), (300, 780), (470, 870),
                (550, 830), (550, 984)], (150, 168, 118))   # hills
    cv.polygon([(122, 984), (122, 920), (340, 850), (550, 930),
                (550, 984)], (112, 146, 96))
    for bx, by in ((210, 420), (300, 360), (430, 440)):     # dawn birds
        cv.arc(bx - 26, by, 28, 16, 200, 340, INK, 7)
        cv.arc(bx + 26, by, 28, 16, 200, 340, INK, 7)
    cv.thick_line(336, 216, 336, 984, WOOD_DARK, 14)        # mullions
    cv.thick_line(122, 600, 550, 600, WOOD_DARK, 14)
    # curtains
    for side, x0 in ((0, 96), (1, 486)):
        for i in range(5):
            cv.rounded_rect(x0 + i * 18, 190, x0 + 34 + i * 18, 760, 16,
                            (206, 96, 84) if i % 2 == 0 else (188, 78, 68))
    cv.rounded_rect(196, 742, 416, 824, 18, (255, 250, 238),
                    outline=CORAL_DARK, ow=6)               # OPEN sign
    draw_text(cv, 306 - text_width("OPEN", 8) // 2, 760, "OPEN", 8,
              CORAL_DARK)
    # plant on the sill
    cv.polygon([(150, 1010), (250, 1010), (232, 1096), (168, 1096)],
               (196, 104, 72))
    for ang in (-55, -28, 0, 28, 55):
        th = math.radians(ang - 90)
        cv.thick_line(200, 1016, 200 + 120 * math.cos(th),
                      1016 + 120 * math.sin(th), LEAF_DARK, 12)
        cv.rotated_ellipse(int(200 + 132 * math.cos(th)),
                           int(1016 + 132 * math.sin(th)), 42, 20,
                           ang - 90, LEAF)

    # ---- menu board, right
    cv.rounded_rect(1440, 170, 1960, 580, 26, (52, 76, 70),
                    outline=WOOD_DARK, ow=14)
    draw_text(cv, 1700 - text_width("MENU", 11) // 2, 216, "MENU", 11,
              (255, 238, 200))
    cv.thick_line(1530, 330, 1870, 330, (255, 238, 200), 6)
    rng = sd.LCG(41)
    for row in range(4):
        y = 372 + row * 52
        cv.thick_line(1520, y, 1520 + rng.randint(150, 230), y,
                      (226, 232, 214), 10)
        cv.thick_line(1810, y, 1880, y, (255, 205, 130), 10)
    # chalk cup doodle with a wobbly heart
    cv.arc(1700, 540, 52, 30, 0, 180, (255, 238, 200), 7)
    cv.thick_line(1648, 540, 1662, 566, (255, 238, 200), 7)
    cv.thick_line(1752, 540, 1738, 566, (255, 238, 200), 7)

    # ---- shelf with jars and cups under the menu
    cv.rect(1420, 760, 1980, 792, WOOD)
    cv.rect(1420, 760, 1980, 770, WOOD_LIGHT)
    jar_cols = [(214, 120, 84), (120, 168, 140), (232, 180, 96),
                (150, 130, 190)]
    for i, col in enumerate(jar_cols):
        x = 1470 + i * 128
        cv.rounded_rect(x, 640, x + 92, 760, 16, sd.tint(col, 0.45),
                        outline=sd.shade(col, 0.7), ow=5)
        cv.rect(x + 8, 692, x + 84, 752, col)
        cv.rounded_rect(x + 12, 618, x + 80, 646, 10, WOOD_DARK)
    # hanging mugs under the shelf
    for i, col in enumerate((CORAL, APRON, (232, 170, 60))):
        x = 1500 + i * 170
        cv.thick_line(x + 40, 792, x + 40, 836, WOOD_DARK, 7)
        cv.rounded_rect(x, 836, x + 84, 922, 14, col)
        cv.arc(x + 96, 878, 24, 30, -80, 80, col, 12)

    # ---- wall clock, painfully early
    cv.ellipse(1052, 330, 128, 128, (255, 250, 238), outline=WOOD_DARK,
               ow=16)
    for k in range(12):
        a = math.radians(k * 30)
        cv.ellipse(int(1052 + 100 * math.cos(a)),
                   int(330 + 100 * math.sin(a)), 8, 8, INK)
    cv.thick_line(1052, 330, 1052 - 52, 330 + 58, INK, 15)   # hour ~6
    cv.thick_line(1052, 330, 1052 + 26, 330 - 84, CORAL_DARK, 10)
    cv.ellipse(1052, 330, 14, 14, CORAL_DARK)

    # ---- pendant lamps + string lights
    for x in (760, 1240):
        cv.thick_line(x, 0, x, 118, INK, 8)
        cv.polygon([(x - 118, 232), (x + 118, 232), (x + 48, 118),
                    (x - 48, 118)], (58, 92, 96))
        cv.polygon([(x - 118, 232), (x - 20, 232), (x - 48, 118)],
                   (84, 122, 126))
        cv.ellipse(x, 244, 40, 30, (255, 224, 150))
    rng = sd.LCG(7)
    prev = None
    for i in range(25):
        x = 40 + i * 82
        y = 66 + int(46 * math.sin(i * 0.9))
        if prev:
            cv.thick_line(prev[0], prev[1], x, y, (120, 88, 60), 4)
        bulb = [(255, 214, 130), (255, 170, 140), (170, 220, 190)][i % 3]
        cv.ellipse(x, y + 20, 13, 17, bulb)
        prev = (x, y)


def draw_counter_back(cv):
    """Counter top surface (owl stands behind it)."""
    cv.polygon([(0, 1420), (W, 1420), (W, 1540), (0, 1540)], WOOD_LIGHT)
    cv.polygon([(0, 1420), (W, 1420), (W, 1464), (0, 1464)],
                sd.tint(WOOD_LIGHT, 0.25))
    for x in range(120, W, 300):
        cv.thick_line(x, 1430, x - 40, 1530, sd.shade(WOOD_LIGHT, 0.82), 6)


def draw_counter_front(cv):
    cv.grad_rect(0, 1540, W, H, WOOD, WOOD_DARK)
    for x in range(0, W + 1, 256):
        cv.thick_line(x, 1540, x, H, sd.shade(WOOD_DARK, 0.8), 8)
    rng = sd.LCG(31)  # wavy wood grain
    for plank in range(8):
        for _ in range(5):
            gx = plank * 256 + rng.randint(36, 220)
            gy = rng.randint(1600, 1900)
            sd.bezier(cv, (gx, gy), (gx + rng.randint(-26, 26), gy + 60),
                      (gx + rng.randint(-26, 26), gy + 120),
                      (gx + rng.randint(-18, 18), gy + 180),
                      sd.shade(WOOD, 0.82), 5)
    cv.rect(0, 1540, W, 1572, sd.shade(WOOD, 0.75))
    # chalk heart doodled on the counter front, also crooked
    cv.ellipse(300, 1760, 62, 52, (255, 238, 214))
    cv.ellipse(408, 1792, 34, 28, (255, 238, 214))
    cv.polygon([(246, 1784), (438, 1816), (392, 1924), (300, 1856)],
               (255, 238, 214))
    draw_text(cv, 180, 1968, "MENU", 7, (255, 226, 190))


# -------------------------------------------------------------------- owl
def draw_owl(cv):
    cx, cy = 860, 1020
    # ruffled ear tufts (one flopped over, sleepy)
    for pts in (
            [(560, 560), (470, 330), (640, 470)],
            [(620, 520), (580, 300), (720, 460)],
            [(1060, 520), (1180, 340), (1130, 560)],
            [(1120, 580), (1300, 500), (1170, 660)]):  # flopped tuft
        cv.polygon(pts, OWL_DARK)
        cv.polygon([(pts[0][0] + 26, pts[0][1] - 8), pts[1],
                    (pts[2][0] - 20, pts[2][1] - 6)], OWL_TOP)

    # body
    cv.grad_ellipse(cx, cy, 430, 560, OWL_TOP, OWL_BOT,
                    outline=OWL_DARK, ow=10)
    sd.fur_tufts(cv, cx, cy, 428, 558,
                 [OWL_TOP, sd.shade(OWL_TOP, 0.85), OWL_DARK],
                 90, 34, seed=13, width=9)
    # scalloped chest feathers above the apron
    for row in range(3):
        for i in range(6):
            x = 620 + i * 96 + (48 if row % 2 else 0)
            y = 980 + row * 44
            cv.arc(x, y, 44, 30, 15, 165, sd.shade(OWL_BOT, 0.8), 8)

    # face disc
    cv.grad_ellipse(cx, 790, 348, 308, sd.tint(FACE, 0.25), FACE)
    # heart-shaped brow markings
    cv.arc(700, 640, 150, 105, 180, 355, sd.shade(OWL_TOP, 0.9), 20)
    cv.arc(1020, 640, 150, 105, 185, 360, sd.shade(OWL_TOP, 0.9), 20)
    # stray ruffled feathers on the crown
    for x0, y0, x1, y1 in ((760, 500, 700, 400), (860, 480, 860, 372),
                           (960, 500, 1030, 404)):
        cv.thick_line(x0, y0, x1, y1, OWL_DARK, 16)
        cv.ellipse(x1, y1, 17, 17, OWL_TOP)

    # ---- left eye: wide open, staring at the mug
    cv.ellipse(700, 780, 138, 138, (255, 252, 244), outline=OWL_DARK, ow=9)
    cv.ellipse(728, 800, 92, 92, AMBER)
    cv.ellipse(742, 812, 48, 48, INK)
    cv.ellipse(716, 772, 22, 22, (255, 255, 255))
    cv.ellipse(766, 838, 11, 11, (255, 255, 255))
    # ---- right eye: half-shut, heavy lid, lashes
    cv.ellipse(1020, 780, 138, 138, (255, 252, 244), outline=OWL_DARK, ow=9)
    cv.ellipse(1036, 838, 88, 62, AMBER)
    cv.ellipse(1046, 852, 44, 40, INK)
    cv.ellipse(1022, 828, 16, 16, (255, 255, 255))
    # lid sweeping down over the top two-thirds
    cv.polygon([(882, 742), (900, 660), (1000, 624), (1108, 656),
                 (1158, 742), (1140, 806), (1020, 838), (902, 806)],
               sd.shade(OWL_TOP, 0.92))
    cv.arc(1020, 796, 136, 66, 8, 172, OWL_DARK, 17)     # lid crease line
    for lx, ly, dx in ((920, 838, -26), (1020, 862, 0), (1120, 838, 26)):
        cv.thick_line(lx, ly, lx + dx, ly + 40, OWL_DARK, 11)  # lashes
    # sleepy eye-bags
    cv.arc(700, 912, 96, 40, 20, 160, sd.shade(FACE, 0.78), 10)
    cv.arc(1020, 912, 96, 40, 20, 160, sd.shade(FACE, 0.78), 10)
    # blush
    cv.ellipse(596, 920, 62, 36, PINK)
    cv.ellipse(1124, 920, 62, 36, PINK)

    # tiny beak, slightly open in a yawn
    cv.polygon([(812, 892), (908, 892), (860, 952)], (240, 150, 52))
    cv.polygon([(826, 946), (894, 946), (860, 990)], (214, 116, 40))
    cv.ellipse(860, 946, 26, 13, (146, 66, 52))

    # ---- apron
    cv.thick_line(668, 1010, 760, 1150, APRON_DARK, 34)   # straps
    cv.thick_line(1052, 1010, 960, 1150, APRON_DARK, 34)
    cv.polygon([(612, 1120), (1108, 1120), (1176, 1560), (544, 1560)],
               APRON)
    cv.polygon([(612, 1120), (720, 1120), (668, 1560), (544, 1560)],
               sd.tint(APRON, 0.16))
    cv.polygon([(1000, 1120), (1108, 1120), (1176, 1560), (1064, 1560)],
               APRON_DARK)
    cv.thick_line(612, 1120, 1108, 1120, APRON_DARK, 14)
    # pocket with a spoon and a pencil
    cv.rounded_rect(664, 1386, 864, 1536, 22, APRON_DARK,
                    outline=sd.shade(APRON_DARK, 0.75), ow=6)
    cv.thick_line(726, 1396, 712, 1340, STEEL_DARK, 16)
    cv.ellipse(710, 1330, 22, 28, STEEL)
    cv.thick_line(806, 1396, 824, 1344, (240, 180, 60), 15)
    cv.polygon([(824, 1344), (812, 1316), (838, 1326)], (250, 226, 180))
    # stitched heart on the apron (neat -- the latte one is the disaster)
    cv.ellipse(1018, 1406, 34, 30, (255, 238, 214))
    cv.ellipse(1082, 1406, 34, 30, (255, 238, 214))
    cv.polygon([(990, 1422), (1110, 1422), (1050, 1496)], (255, 238, 214))

    # ---- FIRST DAY name tag (left chest, clear of the pouring wing)
    cv.rounded_rect(628, 1146, 880, 1312, 20, (255, 252, 244),
                    outline=CORAL_DARK, ow=8)
    cv.ellipse(648, 1166, 11, 11, CORAL)
    draw_text(cv, 754 - text_width("FIRST", 7) // 2, 1172, "FIRST", 7,
              CORAL_DARK)
    draw_text(cv, 754 - text_width("DAY", 7) // 2, 1240, "DAY", 7,
              CORAL_DARK)

    # ---- left wing holding a striped towel
    cv.rotated_ellipse(500, 1240, 120, 300, 18, OWL_BOT, outline=OWL_DARK,
                       ow=8)
    for i in range(4):
        cv.arc(486, 1120 + i * 84, 78, 44, 100, 250,
               sd.shade(OWL_BOT, 0.75), 9)
    cv.polygon([(430, 1330), (580, 1300), (606, 1520), (452, 1546)],
               (250, 246, 236))
    for i in range(3):
        cv.thick_line(446 + i * 8, 1386 + i * 52, 594 - i * 4,
                      1356 + i * 52, CORAL, 15)

    # ---- right wing reaching out with the pitcher
    cv.rotated_ellipse(1236, 1130, 290, 118, -24, OWL_BOT,
                       outline=OWL_DARK, ow=8)
    for i in range(4):
        cv.arc(1130 + i * 78, 1166 - i * 34, 62, 34, 300, 70,
               sd.shade(OWL_BOT, 0.75), 9)

    # Zzz drifting from the sleepy side
    draw_text(cv, 1186, 486, "Z", 8, NAVY)
    draw_text(cv, 1264, 408, "Z", 11, NAVY)
    draw_text(cv, 1348, 306, "Z", 14, NAVY)


def draw_pitcher_and_stream(cv):
    # steel milk pitcher, tilted hard toward the mug
    cv.polygon([(1318, 966), (1506, 902), (1572, 1122), (1396, 1186)],
               STEEL)
    cv.polygon([(1318, 966), (1396, 940), (1460, 1162), (1396, 1186)],
               sd.tint(STEEL, 0.35))
    cv.polygon([(1470, 1078), (1572, 1122), (1548, 1176), (1452, 1136)],
               STEEL_DARK)
    cv.ellipse(1412, 934, 102, 34, sd.shade(STEEL, 0.8))   # rim
    cv.ellipse(1412, 930, 84, 26, FOAM)                     # milk surface
    cv.arc(1330, 1052, 62, 92, 90, 275, STEEL_DARK, 24)     # handle
    # wing-tip feathers gripping the handle
    for i in range(3):
        cv.rotated_ellipse(1300 + i * 26, 1010 + i * 44, 52, 24, -40,
                           OWL_DARK)
    # the brave little milk stream
    sd.bezier(cv, (1548, 1160), (1586, 1260), (1552, 1330), (1566, 1412),
              (255, 250, 238), 17)
    sd.bezier(cv, (1548, 1160), (1586, 1260), (1552, 1330), (1566, 1412),
              (255, 255, 255), 8)
    cv.ellipse(1566, 1418, 30, 12, FOAM)                    # splash pool


def draw_mug(cv):
    cx = 1580
    sd.soft_shadow(cv, cx, 1906, 330, 56, 26, 10, (60, 36, 20), 0.34,
                   lambda y: WOOD_DARK)
    cv.ellipse(cx, 1896, 372, 62, (250, 244, 230), outline=(206, 190, 166),
               ow=6)                                        # saucer
    cv.ellipse(cx, 1888, 300, 44, (238, 226, 206))
    # handle behind the body edge
    cv.arc(cx + 322, 1652, 104, 148, -82, 82, CORAL_DARK, 52)
    cv.arc(cx + 322, 1652, 104, 148, -82, 82, CORAL, 34)
    # body
    cv.rounded_rect(cx - 306, 1420, cx + 306, 1872, 74, CORAL)
    cv.rounded_rect(cx - 306, 1420, cx - 120, 1872, 74,
                    sd.tint(CORAL, 0.22))
    cv.rounded_rect(cx + 150, 1420, cx + 306, 1872, 74, CORAL_DARK)
    cv.rect(cx - 306, 1746, cx + 306, 1800, (255, 240, 214))  # cream stripe
    cv.rounded_rect(cx - 306, 1420, cx + 306, 1506, 40, CORAL)
    # a neat printed heart on the mug -- nothing like the latte art
    cv.ellipse(cx - 44, 1618, 46, 40, (255, 240, 214))
    cv.ellipse(cx + 44, 1618, 46, 40, (255, 240, 214))
    cv.polygon([(cx - 84, 1640), (cx + 84, 1640), (cx, 1736)],
               (255, 240, 214))

    # ---- latte surface with the hilariously crooked heart
    cv.ellipse(cx, 1426, 306, 98, (255, 250, 240), outline=(214, 196, 170),
               ow=7)
    cv.grad_ellipse(cx, 1426, 278, 84, COFFEE_LIGHT, COFFEE)
    # crema swirls
    cv.arc(cx - 150, 1412, 110, 34, 150, 330, sd.tint(COFFEE_LIGHT, 0.4), 13)
    cv.arc(cx + 168, 1448, 96, 30, 330, 150, sd.tint(COFFEE_LIGHT, 0.4), 13)
    # THE heart: parametric heart, left half inflated, right half shrunk
    # and dropped, tip bent sideways like a hook -- crooked but readable.
    heart = []
    for i in range(72):
        t = 2.0 * math.pi * i / 72.0
        hx = 16.0 * math.sin(t) ** 3
        hy = (13.0 * math.cos(t) - 5.0 * math.cos(2 * t)
              - 2.0 * math.cos(3 * t) - math.cos(4 * t))
        if hx < 0:
            px = cx - 30 + hx * 12.0
            py = 1446 - (hy + 2.5) * 5.4
        else:
            px = cx - 30 + hx * 7.6
            py = 1470 - (hy + 2.5) * 4.1
        if hy < 0:  # lower half: tip hooks off to the right
            px += -hy * 6.5
        heart.append((px, py))
    cv.polygon(heart, FOAM)
    for i in range(len(heart)):
        x0, y0 = heart[i]
        x1, y1 = heart[(i + 1) % len(heart)]
        cv.thick_line(x0, y0, x1, y1, (226, 196, 152), 7)
    # drip trail escaping to the rim + splatters
    for dx, dy, r in ((216, 1496, 17), (248, 1488, 12), (172, 1506, 10),
                      (-226, 1466, 11), (-248, 1440, 8), (60, 1368, 9)):
        cv.ellipse(cx + dx, dy, r, max(5, r * 2 // 3), FOAM)
    # foam highlight so the heart pops
    cv.rotated_ellipse(cx - 138, 1386, 44, 15, -20, (255, 255, 255))

    # one steam curl, clear of the milk stream so it never reads as a
    # second pour
    sd.bezier(cv, (cx + 224, 1326), (cx + 300, 1226), (cx + 196, 1146),
              (cx + 268, 1046), (214, 224, 232), 19)
    sd.bezier(cv, (cx + 224, 1326), (cx + 300, 1226), (cx + 196, 1146),
              (cx + 268, 1046), (242, 246, 250), 9)


def draw_props(cv):
    # croissant on a plate, foreground left
    sd.soft_shadow(cv, 400, 1830, 250, 44, 20, 8, (60, 36, 20), 0.32,
                   lambda y: WOOD_DARK)
    cv.ellipse(400, 1816, 272, 58, (250, 244, 230), outline=(206, 190, 166),
               ow=6)
    cv.ellipse(400, 1806, 212, 42, (238, 226, 206))
    for i, (dx, r) in enumerate(((-150, 62), (-76, 84), (0, 96), (76, 84),
                                 (150, 62))):
        col = (222, 158, 84) if i % 2 == 0 else (206, 138, 66)
        cv.ellipse(400 + dx, 1746 - (r - 62) // 2, r, r * 3 // 4, col,
                   outline=(170, 108, 48), ow=5)
    for dx in (-110, -38, 38, 110):
        cv.arc(400 + dx, 1740, 40, 52, 250, 110, (170, 108, 48), 9)
    # alarm clock that failed its one job
    cv.ellipse(196, 1568, 86, 86, (255, 250, 238), outline=CORAL_DARK, ow=14)
    cv.ellipse(140, 1486, 36, 28, (240, 190, 80))
    cv.ellipse(252, 1486, 36, 28, (240, 190, 80))
    cv.thick_line(196, 1568, 196, 1514, INK, 11)
    cv.thick_line(196, 1568, 238, 1592, INK, 11)
    cv.thick_line(150, 1640, 128, 1692, CORAL_DARK, 13)
    cv.thick_line(242, 1640, 264, 1692, CORAL_DARK, 13)
    # coffee bag + stacked cups behind the plate
    cv.rounded_rect(252, 1218, 424, 1440, 20, (150, 104, 66),
                    outline=WOOD_DARK, ow=6)
    cv.rect(252, 1218, 424, 1274, (124, 84, 50))
    cv.ellipse(338, 1352, 52, 52, (250, 240, 220))
    bean(cv, 338, 1352, 30)
    for i in range(3):
        y = 1452 - i * 62
        cv.polygon([(1084, y), (1214, y), (1196, y - 56), (1102, y - 56)],
                   (250, 246, 236) if i % 2 == 0 else (238, 226, 206))
        cv.rect(1084, y - 14, 1214, y, CORAL if i == 1 else APRON)
    # tip jar with coins, right edge
    cv.rounded_rect(1896, 1560, 2024, 1780, 24, (222, 236, 238),
                    outline=(160, 184, 190), ow=6)
    for i, (dx, dy) in enumerate(((30, 190), (76, 196), (52, 168),
                                  (92, 172), (36, 146))):
        cv.ellipse(1896 + dx, 1560 + dy, 24, 24, (244, 196, 84),
                   outline=(196, 148, 52), ow=4)
    draw_text(cv, 1960 - text_width("TIPS", 5) // 2, 1600, "TIPS", 5,
              (90, 110, 116))
    # sugar cubes + spoon near the mug
    for x, y in ((1140, 1820), (1212, 1844), (1176, 1772)):
        cv.rounded_rect(x, y, x + 62, y + 56, 10, (255, 252, 246),
                        outline=(214, 200, 180), ow=4)
    cv.thick_line(1080, 1920, 1246, 1886, STEEL_DARK, 15)
    cv.rotated_ellipse(1062, 1926, 42, 26, -12, STEEL)
    # scattered beans on the counter, kept clear of apron and mug
    for bx, by, ba in ((726, 1906, 24), (806, 1952, 96), (884, 1892, 150),
                       (958, 1966, 58), (1036, 2010, 118), (560, 1988, 76),
                       (1180, 1506, 40)):
        bean(cv, bx, by, ba)
    # sparkles of morning optimism
    for x, y, s in ((1180, 620, 22), (640, 300, 18), (1880, 1050, 20),
                    (300, 1160, 16)):
        sd.sparkle(cv, x, y, s, (255, 216, 140))


def main():
    cv = sd.Canvas(W, H, CREAM)
    draw_room(cv)
    draw_counter_back(cv)
    draw_owl(cv)
    draw_counter_front(cv)
    draw_pitcher_and_stream(cv)
    draw_mug(cv)
    draw_props(cv)
    # watercolour grain over everything
    sd.speckle(cv, 0, 0, W, H, 17000,
               [(255, 248, 232), (232, 204, 170), (206, 176, 140),
                (188, 152, 116)],
               seed=2026, rmin=1, rmax=3)
    sd.speckle(cv, 0, 0, W, H, 2600,
               [(240, 214, 178), (222, 190, 150), (198, 164, 126)],
               seed=5150, rmin=3, rmax=6)
    out = sd.output_path("entry.png")
    sd.save(cv, out, 1024, 1024)
    print("wrote", out)


if __name__ == "__main__":
    main()
