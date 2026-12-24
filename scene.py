"""Scene: a dog caught red-pawed beside the ruined Christmas dinner.

Story in one glance: gravy pawprints lead from the wrecked table to a
big dog sitting in the spotlight, one cranberry-red paw raised toward
the viewer in a "who, me?" gesture, a drumstick hidden behind its
back, paper crown crooked, eyes sliding sideways away from the mess.
"""
import math

# palette
WALL_T = (24, 62, 58)
WALL_B = (16, 44, 44)
FLOOR = (92, 58, 36)
FLOOR_D = (74, 45, 27)
RUG = (150, 44, 44)
RUG_D = (122, 34, 36)
CREAM = (246, 236, 214)
GOLD = (216, 160, 84)
GOLD_D = (188, 128, 58)
BROWN = (110, 70, 38)
DARK = (52, 34, 22)
RED = (178, 34, 44)       # cranberry
GRAVY = (128, 82, 40)
PEA = (96, 168, 74)
GREEN = (38, 110, 66)
GREEN_D = (28, 84, 50)
SILVER = (206, 214, 220)


def pawprint(c, x, y, s, color, alpha=255, rot=0.0):
    c.ellipse(x, y, 16 * s, 12 * s, color, alpha, rot)
    for dx, dy in ((-20, -14), (-7, -20), (7, -20), (20, -14)):
        rx = dx * math.cos(rot) - dy * math.sin(rot)
        ry = dx * math.sin(rot) + dy * math.cos(rot)
        c.ellipse(x + rx * s, y + ry * s, 6.5 * s, 8.5 * s, color, alpha, rot)


def tree(c):
    x = 128
    c.rect(x - 16, 700, 32, 54, BROWN)
    for i, (w, y) in enumerate(((210, 712), (172, 596), (132, 486), (92, 384))):
        c.polygon([(x - w // 2, y), (x + w // 2, y), (x, y - 150)],
                  GREEN if i % 2 == 0 else GREEN_D)
    # star
    pts = []
    for i in range(10):
        r = 30 if i % 2 == 0 else 13
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((x + r * math.cos(a), 238 + r * math.sin(a)))
    c.polygon(pts, (250, 204, 84))
    c.glow(x, 238, 52, (250, 214, 110), 70)
    # ornaments + lights
    spots = [(96, 640, RED), (158, 618, (250, 204, 84)), (120, 548, (84, 150, 220)),
             (76, 700, (250, 204, 84)), (180, 700, RED), (140, 452, RED),
             (104, 470, (240, 140, 190)), (162, 520, (120, 220, 160)),
             (128, 372, (250, 204, 84)), (88, 580, (240, 140, 190))]
    for ox, oy, col in spots:
        c.glow(ox, oy, 17, col, 80)
        c.circle(ox, oy, 10, col)
        c.circle(ox - 3, oy - 3, 3, (255, 255, 255), 200)
    # presents under tree
    c.rrect(28, 742, 76, 52, 6, RED)
    c.rect(60, 742, 12, 52, (250, 204, 84))
    c.rrect(150, 756, 64, 40, 6, (44, 96, 140))
    c.rect(176, 756, 11, 40, CREAM)


def string_lights(c):
    cols = [RED, (250, 204, 84), (120, 220, 160), (84, 150, 220), (240, 140, 190)]
    for strand, (y0, sag) in enumerate(((26, 64), (86, 52))):
        prev = None
        for i in range(41):
            x = i * 1024 / 40
            y = y0 + sag * math.sin(math.pi * (i % 10) / 10)
            if prev:
                c.line(prev[0], prev[1], x, y, 3, (20, 30, 28))
            prev = (x, y)
            if i % 2 == 0 and 0 < i < 40:
                col = cols[(i // 2 + strand * 2) % len(cols)]
                c.glow(x, y + 12, 20, col, 66)
                c.circle(x, y + 12, 7, col)


def table(c):
    # legs + askew cloth
    c.rect(268, 640, 22, 150, BROWN)
    c.rect(548, 640, 22, 150, BROWN)
    c.polygon([(238, 560), (606, 536), (640, 700), (560, 664), (470, 706),
               (372, 660), (292, 700), (252, 646)], CREAM)
    c.polygon([(238, 560), (606, 536), (612, 574), (244, 598)], (232, 218, 190))
    # cranberry splat on cloth
    for dx, dy, r in ((0, 0, 26), (-34, 10, 14), (36, 6, 16), (8, 22, 12)):
        c.ellipse(452 + dx, 612 + dy, r, r * 0.55, RED, 235)
    # toppled turkey on a platter, slid to the table edge
    c.ellipse(372, 548, 118, 26, SILVER)
    c.ellipse(372, 540, 104, 20, (228, 234, 238))
    c.ellipse(360, 496, 92, 58, (176, 108, 52), rot=-0.16)
    c.ellipse(336, 478, 58, 34, (198, 132, 66), rot=-0.16)
    # one drumstick left, bone up; the other is missing (see dog)
    c.ellipse(428, 470, 30, 44, (186, 118, 56), rot=0.5)
    c.line(452, 436, 478, 404, 13, CREAM)
    c.circle(482, 400, 11, CREAM)
    c.circle(468, 396, 10, CREAM)
    # bite taken out of the turkey breast
    for bx, by, br in ((292, 486, 17), (316, 468, 18), (344, 460, 15)):
        c.circle(bx, by, br, (240, 214, 178))
    c.circle(316, 482, 11, (248, 228, 196))
    # tipped gravy boat + gravy pool running off the edge
    c.ellipse(540, 556, 44, 20, (240, 240, 244), rot=0.5)
    c.ellipse(566, 540, 26, 12, GRAVY, rot=0.5)
    c.polygon([(586, 560), (612, 560), (606, 700), (592, 700)], GRAVY, 230)
    c.ellipse(600, 716, 44, 12, GRAVY, 230)
    # fallen candlestick, flame out, wax puddle
    c.line(282, 528, 330, 556, 10, (250, 204, 84))
    c.ellipse(338, 560, 20, 7, CREAM)
    # scattered peas + carrot coins on cloth and floor
    peas = [(300, 606), (332, 628), (508, 640), (560, 616), (420, 656),
            (262, 700), (330, 742), (470, 760), (580, 742), (640, 780),
            (392, 706), (520, 806), (700, 830)]
    for px, py in peas:
        c.circle(px, py, 9, PEA)
        c.circle(px - 3, py - 3, 3, (170, 220, 140))
    for px, py in ((356, 646), (496, 596), (612, 812), (300, 788)):
        c.ellipse(px, py, 13, 8, (232, 128, 48), rot=0.4)
    # toppled chair beside the table: the dinner did not end politely
    c.polygon([(150, 668), (196, 640), (238, 706), (196, 736)], BROWN)
    c.polygon([(162, 664), (194, 646), (224, 700), (196, 720)], (140, 92, 52))
    c.line(196, 736, 168, 796, 13, BROWN)
    c.line(238, 706, 252, 772, 13, BROWN)
    c.line(150, 668, 108, 716, 13, BROWN)
    # broken plate on the floor
    c.polygon([(196, 824), (262, 806), (252, 846), (206, 852)], (240, 240, 244))
    c.polygon([(272, 830), (322, 818), (306, 850)], (228, 232, 236))


def dog(c):
    cx = 742
    # warm spotlight pool behind the dog
    c.glow(cx, 560, 330, (255, 196, 110), 52)
    # tail thumping the floor, guilty wag blur arcs
    c.curve((862, 820), (952, 800), (966, 716), 34, GOLD_D)
    c.curve((862, 820), (968, 838), (992, 770), 30, GOLD, 160)
    # hidden drumstick peeking from behind the back (left side)
    c.ellipse(532, 736, 42, 62, (186, 118, 56), rot=0.45)
    c.ellipse(518, 716, 24, 34, (204, 140, 72), rot=0.45)
    c.line(502, 784, 470, 832, 15, CREAM)
    c.circle(466, 838, 13, CREAM)
    c.circle(482, 848, 12, CREAM)
    # haunches + body (dark underlay = flat outline)
    c.ellipse(cx, 726, 196, 178, DARK)
    c.ellipse(cx, 720, 188, 170, GOLD)
    c.ellipse(cx - 6, 748, 118, 128, (244, 222, 186))       # chest
    c.ellipse(cx - 150, 838, 84, 52, GOLD_D)                 # left haunch
    c.ellipse(cx + 152, 838, 84, 52, GOLD_D)                 # right haunch
    # hind paws
    c.ellipse(cx - 168, 886, 62, 30, (244, 222, 186))
    c.ellipse(cx + 172, 886, 62, 30, (244, 222, 186))
    for sx in (-1, 1):
        for i in (-1, 0, 1):
            c.line(cx + sx * 172 + i * 26, 868, cx + sx * 172 + i * 26, 888, 5, GOLD_D)
    # planted front leg (red-stained paw on the rug)
    c.rrect(cx - 96, 700, 58, 168, 26, GOLD)
    c.ellipse(cx - 67, 878, 44, 26, (244, 222, 186))
    c.ellipse(cx - 67, 884, 34, 17, RED, 200)
    # raised foreleg reaching toward the viewer (paw itself drawn last,
    # on top of the ear, so the red pads read at a glance)
    c.curve((cx + 92, 700), (892, 712), (900, 628), 62, GOLD)
    # head
    hx, hy = cx - 8, 428
    # floppy ears, pinned back guilty
    c.ellipse(hx - 138, hy + 66, 52, 112, BROWN, rot=0.34)
    c.ellipse(hx + 140, hy + 60, 52, 108, BROWN, rot=-0.30)
    c.ellipse(hx - 132, hy + 74, 30, 84, GOLD_D, rot=0.34)
    c.ellipse(hx + 134, hy + 68, 30, 80, GOLD_D, rot=-0.30)
    c.ellipse(hx, hy, 158, 142, DARK)
    c.ellipse(hx, hy, 150, 134, GOLD)
    c.ellipse(hx, hy - 62, 104, 66, (226, 178, 104))         # forehead light
    # muzzle with gravy + cranberry smears
    c.ellipse(hx - 4, hy + 72, 86, 60, (244, 222, 186))
    c.ellipse(hx - 52, hy + 96, 30, 16, GRAVY, 210, rot=0.3)
    c.ellipse(hx + 44, hy + 104, 24, 13, RED, 225, rot=-0.3)
    c.ellipse(hx - 4, hy + 38, 34, 24, DARK)                 # nose
    c.ellipse(hx - 14, hy + 30, 11, 7, (120, 96, 80))
    # small flat guilty mouth, one tooth peeking
    c.line(hx - 4, hy + 62, hx - 4, hy + 82, 6, DARK)
    c.curve((hx - 34, hy + 92), (hx - 4, hy + 84), (hx + 28, hy + 92), 6, DARK)
    c.polygon([(hx + 12, hy + 90), (hx + 26, hy + 90), (hx + 19, hy + 108)], (255, 255, 255))
    # wide eyes, pupils slid sideways AWAY from the table (feigned innocence)
    for sx in (-1, 1):
        ex = hx + sx * 64
        c.ellipse(ex, hy - 26, 37, 42, (255, 255, 255))
        c.ellipse(ex, hy - 26, 37, 42, DARK, 0)  # no-op keeps order clear
        c.circle(ex + 17, hy - 34, 17, (70, 44, 26))          # iris, looking right/up
        c.circle(ex + 17, hy - 34, 9, (24, 16, 10))
        c.circle(ex + 23, hy - 41, 5, (255, 255, 255))
        # raised worried brows
        c.curve((ex - 34, hy - 76), (ex, hy - 92), (ex + 34, hy - 78), 9, BROWN)
    # sweat drop of pure innocence
    c.polygon([(hx + 128, hy - 118), (hx + 112, hy - 76), (hx + 144, hy - 76)],
              (150, 205, 240))
    c.circle(hx + 128, hy - 78, 16, (150, 205, 240))
    c.circle(hx + 122, hy - 84, 5, (235, 248, 255))
    # crooked paper Christmas crown
    c.polygon([(hx - 96, hy - 118), (hx - 58, hy - 196), (hx - 16, hy - 132),
               (hx + 22, hy - 208), (hx + 58, hy - 128), (hx + 92, hy - 182),
               (hx + 104, hy - 104), (hx - 84, hy - 92)], (236, 120, 60))
    c.polygon([(hx - 84, hy - 92), (hx + 104, hy - 104), (hx + 100, hy - 80),
               (hx - 80, hy - 68)], (214, 96, 44))
    # BIG raised paw facing camera, drawn over the ear: cranberry-red pads
    px, py = 902, 592
    c.circle(px, py, 106, DARK)
    c.circle(px, py, 99, (244, 222, 186))
    c.ellipse(px, py + 36, 47, 39, RED)                      # main pad, red
    c.ellipse(px - 13, py + 23, 16, 11, (214, 84, 92), 220)  # wet shine
    for dx, dy in ((-63, -40), (-22, -61), (22, -61), (63, -40)):
        c.ellipse(px + dx, py + dy, 19, 26, RED)
        c.ellipse(px + dx - 5, py + dy - 9, 6, 8, (214, 84, 92), 220)
    # cranberry drips off the raised paw
    c.ellipse(px - 42, py + 112, 8, 14, RED, 235)
    c.circle(px - 42, py + 142, 6, RED, 235)
    c.ellipse(px + 32, py + 106, 6, 10, RED, 220)


def draw(c):
    c.vgradient(WALL_T, WALL_B, 0, 760)
    c.rect(0, 760, 1024, 264, FLOOR)
    for i in range(6):
        c.line(0, 792 + i * 42, 1024, 792 + i * 42, 4, FLOOR_D)
    # rug
    c.ellipse(512, 884, 470, 118, RUG_D)
    c.ellipse(512, 878, 448, 106, RUG)
    for i in range(90):
        a = i * 6.28318 / 90
        c.circle(512 + 408 * math.cos(a), 878 + 92 * math.sin(a), 3, (216, 170, 96), 150)
    string_lights(c)
    tree(c)
    table(c)
    # gravy pawprint trail: table -> dog (the evidence chain)
    trail = [(430, 800, 1.15, 0.5), (492, 842, 1.25, 0.35), (438, 884, 1.2, 0.55),
             (512, 918, 1.3, 0.3), (586, 892, 1.25, 0.45)]
    for x, y, s, r in trail:
        pawprint(c, x, y, s, (196, 138, 74), 240, r)
    pawprint(c, 548, 838, 1.1, RED, 235, 0.4)  # cranberry print mid-trail
    pawprint(c, 386, 756, 0.95, (196, 138, 74), 235, 0.5)
    dog(c)
