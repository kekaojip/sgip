# -*- coding: utf-8 -*-
"""样片《倒贴扫雪》：完整例子，新片照这个结构写。
python3 film_saoxue.py sheet 图.jpg | at 图.jpg 镜头:秒 … | go 片.mp4"""
import sys, json, os
from yt import *
from kit import *
import people
VER = 7
B = people.broom


# ================= 场景 =================
def gate_far(g): sky(g, '#7fa9c6', '#bcd5de', '#f6e6d2', y1=900); clouds(g, 3, 210, 8, '#ffffff', .55); ridge(g, 11, 760, 520, fog='#e9eff0')
def gate_mid(g): ridge(g, 5, 860, 300, rock='#5f7888', snow='#e6eff3', shade='#9fb8c9', fog='#eaf0f1', peaks=7); treeline(g, 4, 900, 230, '#5d7d84', n=70)
def gate_house(g):
    pine(g, 420, 990, 900, 5); pine(g, 2180, 1000, 980, 9); pine(g, 130, 1000, 760, 12); pine(g, 2470, 990, 720, 15)
    brick_wall(g, -60, 800, 690, 960, 4); brick_wall(g, 1760, 2620, 690, 960, 7)
    g.fill(box(960, 480, 1600, 960), grad(g, 480, 960, '#b9cfda', '#e8eef0')); ridge(g, 21, 900, 330, peaks=3) if 0 else None; treeline(g, 9, 930, 200, '#7f9ba3', n=60) if 0 else None
    leaf_door(g, 905, 1075, 500, 950, side=1); leaf_door(g, 1485, 1655, 500, 950, side=-1); g.fill(box(1075, 500, 1485, 950), grad(g, 500, 950, '#8fabb9', '#dfe9ed', '#f7fafa')); steps(g, 1200, 1360, 640, 940, 7, spread=95); g.fill(box(1075, 480, 1485, 560), '#1c1420', .35, 16)
    [pillar(g, x, 420, 960, 62) for x in (850, 1710)]; [pillar(g, x, 470, 950, 46) for x in (900, 1660)] if 0 else None
    beam(g, 780, 1780, 420, 500); beam(g, 840, 1720, 372, 420, '#7a3a2c'); tile_roof(g, 860, 1700, 170, 372, 130, 66); plaque(g, 1280, 420, 380, 118, '雪松门')
    lantern(g, 960, 610, 40, rope=80); lantern(g, 1600, 610, 40, rope=80)
def gate_ground(g): ground(g, 945, 3); rock(g, 690, 985, 120, 66, 3); rock(g, 1880, 990, 160, 84, 5); [g.fill(cr([(x - 150, 962), (x, 942), (x + 150, 962), (x, 985)], 8, True), '#ffffff', .8, 6) for x in (850, 1710)]
def branch_near(g):
    trunk(g, -20, 210, 3); trunk(g, 2590, 170, 8); r = R(4)
    for x0, y0, d in ((60, 120, 1), (2520, 60, -1), (2540, 330, -1)):
        for i in range(26): q = i / 26; x = x0 + d * 520 * q; y = y0 + 150 * q * q + r.normal(0, 6); [g.ln([(x, y), (x + d * r.uniform(10, 60), y + r.uniform(30, 100))], 5, r.choice(['#1d3b3d', '#2f5a55', '#3f6f64']), .95) for _ in range(5)]
        X = np.linspace(0, 1, 16); up = np.stack([x0 + d * 520 * X, y0 + 150 * X * X - 20 - 14 * np.sin(X * 22) ** 2], 1); lo = np.stack([x0 + d * 520 * X, y0 + 150 * X * X + 12 + 12 * np.sin(X * 31)], 1); g.fill(np.vstack([up, lo[::-1]]), '#f6fafb')
GATE = Scene('gate', [('far', .12, gate_far), ('mid', .35, gate_mid), ('house', .9, gate_house), ('ground', 1., gate_ground), ('near', 1.5, branch_near)], VER)


def wall_far(g): sky(g, '#86aeca', '#c7dbe2', '#f4e8d6', y1=900); stars(g, 2, 150, 520); moon(g, 1960, 190, 62); ridge(g, 31, 800, 430, fog='#e6eef0')
def wall_mid(g): treeline(g, 14, 920, 330, '#54757c', n=64); pine(g, 1690, 990, 800, 21); pine(g, 2380, 985, 860, 22); pine(g, 1930, 975, 640, 23); pine(g, 2160, 980, 700, 27); pine(g, 1540, 975, 560, 25)
def wall_wall(g):
    [pine(g, x, 900, h, s) for x, h, s in ((190, 760, 31), (820, 640, 32))]; tile_roof(g, 330, 700, 330, 470, 70, 40); g.fill(box(360, 470, 670, 600), '#7a3a2c'); brick_wall(g, -80, 1420, 600, 950, 8, bh=46); g.shp(box(1395, 560, 1465, 955), gradx(g, 1395, 1465, '#c4bfb2', '#9b988f', '#5d5a5c'), 3, LN); g.fill(cr([(1380, 565), (1430, 520), (1480, 565)], 6), '#ffffff')
def wall_ground(kind):
    def f(g):
        ground(g, 935, 6)
        if kind in ('swept',):  # 扫出来的一条
            X = np.linspace(-60, 2100, 60); r = R(5); up = np.stack([X, 962 + 8 * np.sin(X / 170) + r.normal(0, 2, 60)], 1); lo = np.stack([X, 1040 + 14 * np.sin(X / 210 + 1) + r.normal(0, 3, 60)], 1); g.fill(np.vstack([up, lo[::-1]]), '#ffffff', .9, 9); g.shp(np.vstack([up + [0, 6], lo[::-1] - [0, 6]]), grad(g, 960, 1045, '#a79c90', '#c3b8a8'), 2.4, '#8f8a88')
            for i in range(120): x = r.uniform(-40, 2080); y = np.interp(x, X, up[:, 1]) + r.uniform(12, 68); w = r.uniform(24, 60); t = np.linspace(0, 6.28, 12); g.fill(np.stack([x + w / 2 * np.cos(t), y + w * .16 * np.sin(t)], 1), r.choice(['#b9ac9c', '#93897f', '#d2c8b8']), .7)
            for i in range(70): x = r.uniform(-40, 2080); y = np.interp(x, X, up[:, 1]) + r.uniform(10, 60); g.ln([(x, y), (x + r.uniform(30, 90), y + r.uniform(-4, 6))], 2.2, '#7d736c', .35)
            [g.fill(np.stack([x + 62 * np.cos(np.linspace(0, 6.28, 16)), y + 17 * np.sin(np.linspace(0, 6.28, 16))], 1), c, .95, 2) for i in range(26) for x in [-20 + i * 82] for y in [np.interp(x, X, lo[:, 1]) + 6 + 5 * math.sin(i * 2)] for c in ['#fbfdfd' if i % 2 else '#eef5f8']]
        if kind == 'small': prints(g, [(1180, 985), (1420, 1000), (1650, 985), (1900, 992), (2150, 1010)], 19, k0=.9)
        if kind == 'big': prints(g, [(1180, 985), (1420, 1000), (1650, 985), (1900, 992), (2150, 1010)], 33, k0=.9, step=.95)
    return f
def wall_near(g): trunk(g, 2560, 240, 13); rock(g, 120, 1470, 420, 150, 9)
def WALL(kind): return Scene('wall-' + kind, [('far', .12, wall_far), ('mid', .6, wall_mid), ('wall', .95, wall_wall), ('ground', 1., wall_ground(kind)), ('near', 1.5, wall_near)], VER)


def kitchen(g):
    room(g, '#d9a873', '#9a6a48', 950); planks(g, -50, 2610, -50, 260, 26, '#8a5d3e', 3); [g.shp(box(x, -50, x + 54, 950), gradx(g, x, x + 54, '#a8744a', '#7a4a30', '#4a2c26'), 2.8, LN) for x in (330, 1500, 2300)]; beam(g, -50, 2610, 240, 300, '#7a4a30', '#c9963e', '#8a3a2c')
    lattice(g, 480, 760, 380, 660, '#cfe3ea'); shelf(g, 900, 1420, 520, 4, 7); shelf(g, 1640, 2220, 470, 6, 7); [(g.ln([(x, 300), (x, 380)], 3, LN), g.shp(cr([(x - 20, 380, 1), (x - 30, 440), (x - 12, 520), (x, 540, 1), (x + 14, 520), (x + 28, 440), (x + 18, 380, 1)], 5, True), c, 2.4, LN)) for x, c in ((1010, '#a8402f'), (1090, '#c9683a'), (1180, '#a8402f'), (1300, '#c98a4a'))]
def kitchen_f(g): stove(g, 1120, 1080, 520, 270); g.shp(box(1560, 880, 2200, 912), grad(g, 880, 912, '#c98f5a', '#9a6a48'), 3, LN); [g.shp(box(x, 912, x + 36, 1090), '#7a4a30', 2.6, LN) for x in (1600, 2130)]; [g.shp(cr([(x - 54, 850, 1), (x - 34, 880, 1), (x + 34, 880, 1), (x + 54, 850, 1)], 5, True), '#f3ead8', 2.6, LN) for x in (1700, 1850)]; [g.shp(np.stack([x + 26 * np.cos(np.linspace(0, 6.28, 18)), y + 20 * np.sin(np.linspace(0, 6.28, 18))], 1), '#fffaf0', 2, LN) for x, y in ((2000, 862), (2050, 862), (2025, 832))]
KIT = Scene('kitchen', [('room', .85, kitchen), ('front', 1., kitchen_f)], VER)


def dorm(g):
    room(g, '#c9a27a', '#8a5d3e', 820); [g.shp(box(x, -50, x + 50, 820), gradx(g, x, x + 50, '#8a5d3e', '#5a3a2c'), 2.8, LN) for x in (240, 1240, 2260)]; lattice(g, 560, 960, 230, 560, '#dfeef6', '#5a3a2c', 5, 5); lattice(g, 1600, 2000, 230, 560, '#dfeef6', '#5a3a2c', 5, 5); beam(g, -50, 2610, 120, 180, '#5a3a2c', '#a8743a', '#6a3226')
def dorm_bed(g):
    g.shp(box(-60, 960, 2620, 1130), grad(g, 960, 1130, '#a8744a', '#6a4632'), 3, LN); g.shp(box(-60, 930, 2620, 975), '#d9c39a', 2.6, LN)
def quilt(col, seed):
    def f(g):
        r = R(seed); g.shp(cr([(10, 268, 1), (14, 190), (70, 120), (230, 92), (430, 110), (520, 180), (540, 268, 1)], 8, True), grad(g, 90, 268, mix(col, '#ffffff', .28), col, mix(col, '#1a0c18', .25)), 3, LN); [g.ln(cr([(80 + i * 90, 120 + 6 * (i % 2)), (100 + i * 90, 190), (84 + i * 92, 262)], 6), 3, mix(col, '#1a0c18', .45), .6) for i in range(5)]
    return f
def pillow(g): g.shp(cr([(10, 88, 1), (4, 46), (60, 14), (190, 10), (250, 42), (246, 88, 1)], 7, True), '#f6efe0', 3, LN)
DORM = Scene('dorm', [('room', .85, dorm), ('bed', .98, dorm_bed)], VER)


def forest_far(g): sky(g, '#86aeca', '#b7d0da', '#dfe9ec', y1=900); moon(g, 1500, 170, 58); treeline(g, 41, 900, 520, '#6d8c92', n=60, op=.8); g.fill(box(-50, 560, 2610, 960), g.lg([(0, '#e6eef0', 0), (1, '#e6eef0', .9)], 0, 560, 0, 940))
def forest_mid(g): [pine(g, x, y, h, s) for x, y, h, s in ((300, 960, 860, 51), (760, 940, 700, 52), (1180, 930, 620, 53), (1640, 945, 760, 54), (2100, 960, 900, 55), (2480, 950, 780, 56))]
def forest_ground(g): ground(g, 925, 12, wave=22); rock(g, 540, 1130, 150, 70, 5)
def forest_near(g): trunk(g, 520, 170, 6); trunk(g, 1980, 200, 7); trunk(g, -40, 220, 9)
def forest_trail(g): forest_ground(g); prints(g, [(-60, 1050), (120, 1040), (700, 1010), (1300, 1030), (1900, 1000), (2600, 1030)], 32, k0=.95)
FOREST = Scene('forest', [('far', .15, forest_far), ('mid', .7, forest_mid), ('ground', 1., forest_ground), ('near', 1.7, forest_near)], VER)      # 没脚印
TRAIL = Scene('trail', [('far', .15, forest_far), ('mid', .7, forest_mid), ('ground', 1., forest_trail), ('near', 1.7, forest_near)], VER)     # 有脚印


def house_far(g): sky(g, '#8fb7cf', '#d6e4e6', '#f9e3c6', y1=800); ridge(g, 61, 760, 430, fog='#ece9e4'); treeline(g, 62, 880, 280, '#5d7d84', n=60)
def house_h(g):
    pine(g, 330, 990, 880, 71); pine(g, 2260, 985, 940, 72); g.shp(box(720, 470, 1840, 950), grad(g, 470, 950, '#f3e8d2', '#d9c3a0'), 3, LN); lattice(g, 800, 1030, 560, 800, '#ffdf9a'); lattice(g, 1530, 1760, 560, 800, '#ffdf9a'); planks(g, 740, 1820, 850, 950, 14, '#8a5d3e', 5)
    [(g.shp(box(a, 545, a + 130, 940), gradx(g, a, a + 130, '#a8503a', '#8a3a2c', '#5a241e'), 3, LN), lattice(g, a + 16, a + 114, 570, 780, '#ffdf9a', '#6a2c22', 3, 5), g.shp(box(a + 18, 806, a + 112, 916), '#74302a', 2.6, LN)) for a in (1150, 1280)]; [pillar(g, x, 450, 955, 50) for x in (720, 1090, 1470, 1840)]; beam(g, 660, 1900, 420, 480); tile_roof(g, 740, 1820, 180, 420, 130, 64); plaque(g, 1280, 505, 250, 72, '长老居', '#5a2c26'); lantern(g, 1020, 590, 30, rope=60) if 0 else None; g.shp(box(620, 940, 1940, 975), grad(g, 940, 975, '#d5d4cd', '#9b9d9f'), 3, LN); g.fill(box(620, 934, 1130, 948), '#ffffff'); g.fill(box(1430, 934, 1940, 948), '#ffffff')
def house_ground(g): ground(g, 966, 14, wave=5); steps(g, 1090, 1470, 966, 1046, 2, spread=36, snow=False); prints(g, [(1290, 1050), (1262, 1110), (1190, 1180), (1060, 1260), (860, 1360), (700, 1460)], 40, k0=.62)
HOUSE = Scene('house', [('far', .15, house_far), ('house', .92, house_h), ('ground', 1., house_ground)], VER)


def boots_scene(g): planks(g, -50, 2610, -50, 760, 12, '#8a3a2c', 7); g.shp(box(-60, 740, 2620, 800), grad(g, 740, 800, '#6a2c22', '#4a1f1a'), 3, LN); planks(g, -60, 2620, 800, 1500, 6, '#b08a5e', 8, vert=False); g.fill(cr([(-60, 1240), (400, 1210), (900, 1260), (1500, 1225), (2100, 1260), (2620, 1220), (2620, 1500, 1), (-60, 1500, 1)], 9, True), '#f6fafb'); g.fill(np.stack([1290 + 470 * np.cos(np.linspace(0, 6.28, 40)), 1112 + 62 * np.sin(np.linspace(0, 6.28, 40))], 1), '#5a4030', .55, 6)
BOOT = Scene('boot', [('b', 1., boots_scene)], VER)


def snow_print(g):
    ground(g, -60, 15, wave=0, n=60); prints(g, [(1500, 240), (1430, 480), (1300, 800), (1100, 1160), (980, 1440)], 92, k0=.42, wid=.40)
    r = R(8)
    for x, w in ((420, 150), (1980, 190), (2350, 120)):
        g.fill(np.array([[x, -60], [x + w, -60], [x + w - 420, 1500], [x - 420, 1500]]), '#5f7fa6', .42, 14)
        for i in range(9): yy = 40 + i * 160; q = r.uniform(200, 380); d = r.choice([-1, 1]); a = x + w / 2 - 420 * yy / 1560; g.fill(cr([(a, yy), (a + d * q * .5, yy - 60), (a + d * q, yy - 40), (a + d * q * .55, yy + 26)], 9, True), '#5f7fa6', .34, 12)
PRINT = Scene('print', [('p', 1., snow_print)], VER)


# ================= 道具 =================
def boot(g):
    for dx in (0, 236):
        g.shp(cr([(62 + dx, 30, 1), (166 + dx, 30, 1), (166 + dx, 176), (186 + dx, 216), (240 + dx, 232), (286 + dx, 214, 1), (290 + dx, 262), (272 + dx, 286, 1), (54 + dx, 286, 1), (54 + dx, 180)], 7, True), gradx(g, 50 + dx, 285 + dx, '#5f8794', '#3d5f70', '#223844'), 5, LN); g.shp(cr([(52 + dx, 284, 1), (272 + dx, 284, 1), (294 + dx, 250, 1), (292 + dx, 300), (266 + dx, 322, 1), (56 + dx, 322, 1)], 6, True), '#f3ead8', 4, LN)
        g.shp(cr([(54 + dx, 24, 1), (174 + dx, 24, 1), (174 + dx, 66), (54 + dx, 66)], 6, True), '#d9a24a', 4, LN); [g.ln(cr([(84 + dx, 150 + q), (70 + dx, 132 + q), (92 + dx, 118 + q), (112 + dx, 136 + q), (138 + dx, 126 + q), (142 + dx, 146 + q)], 4), 5, '#d9a24a') for q in (0, 52)]; g.fill(cr([(200 + dx, 226), (240 + dx, 236), (280 + dx, 226), (262 + dx, 250), (214 + dx, 248)], 5, True), '#ffffff', .95); g.fill(cr([(60 + dx, 270), (110 + dx, 258), (170 + dx, 272), (120 + dx, 284)], 5, True), '#ffffff', .95); g.fill(cr([(70 + dx, 70), (82 + dx, 180), (74 + dx, 250), (64 + dx, 180)], 6, True), '#ffffff', .18)
def stones(n):
    def f(P, O, ink, G, E):
        for i in range(n): x = -9 + i * 10; y = 52 - (i % 2) * 7; P(f'M{x-7} {y}L{x-2} {y-8}L{x+5} {y-6}L{x+8} {y+2}L{x} {y+8}Z', '#8fdfe0', ink, 1.6); P(f'M{x-2} {y-8}L{x} {y+1}L{x+8} {y+2}M{x} {y+1}L{x-7} {y}', None, '#eafcfb', 1.1)
    return f
def torch(P, O, ink, G, E): G('translate(1 44) rotate(214)'); P('M-3 -16h7v52h-7Z', '#6a4632', ink, 1.6); P('M-10 36Q-16 58 0 84Q16 58 11 36Z', '#ff8a2a', '#d9481f', 1.6); P('M-5 38Q-8 54 1 68Q9 54 6 38Z', '#ffe27a'); E()
def swordp(g): g.shp(np.array([[90, 22], [560, 27], [600, 33], [560, 39], [90, 44]]), grad(g, 20, 46, '#ffffff', '#dfeaf0', '#8fa6b6'), 3, LN); g.ln([(96, 33), (560, 33)], 2.4, '#8fa6b6', 1, 0, 0); g.shp(box(74, 8, 92, 58), '#d9a24a', 3, LN); g.shp(box(8, 22, 74, 44), '#5a3a2c', 3, LN); g.shp(np.stack([8 + 13 * np.cos(np.linspace(0, 6.28, 16)), 33 + 13 * np.sin(np.linspace(0, 6.28, 16))], 1), '#d9a24a', 2.6, LN)
def zz(g): text(g, 60, 90, 'Z', 80, '#fff6dc', 'Noto Sans CJK SC')


def sweep(t0, t1, dt=.52, k=1.):
    """扫地：左一下右一下，身子跟着"""
    K = []; t = t0; i = 0
    while t < t1: K.append((t, dict(aR=(-1.15 if i % 2 else -.25) * k, eR=-.35, aL=(-1.25 if i % 2 else -.45) * k, eL=-.55, lean=.16 if i % 2 else .02, hx=5 if i % 2 else -4, hy=6 if i % 2 else 2, tilt=.05 if i % 2 else -.03))); t += dt; i += 1
    return K
def runarms(): return [(0, dict(lean=.12))]


# ================= 镜头 =================
def build():
    me = 'saoxue'; S = []; add = lambda *a, **k: S.append(Shot(*a, **k)) or S[-1]
    GL = [(960, 612, 210, (255, 150, 60), .42, .9), (1600, 612, 210, (255, 150, 60), .42, .9)]
    NL = [(960, 612, 330, (255, 160, 70), .75, .9), (1600, 612, 330, (255, 160, 70), .75, .9), (1280, 900, 620, (255, 140, 60), .22, .9)]
    DL = [(960, 612, 250, (255, 140, 56), .34, .9), (1600, 612, 250, (255, 140, 56), .34, .9)]
    # 0 第一秒就不对劲：扫地的往外掏钱，收钱的愣住
    add('0', 2.4, GATE, [Man(me, 1080, 1085, 400, [(0, dict(aR=-1.0, eR=-.4, psi=20)), (.10, dict(aR=-1.45, eR=-.12, lean=.14, eo=-1, sm=1.1, mo=.35)), (1.5, dict(tilt=.12))], holdR=stones(3), fR='palm'), Man('guanshi', 1430, 1085, 410, [(0, dict(psi=18, br=0)), (.42, dict(es=1.32, br=1, mo=.35, mw=.7, sm=-.2, lean=-.10, aR=-.6, eR=-1.1)), (1.5, dict(tilt=-.16, br=.6, ba=.3))], face=-1, holdL=wear_book)], cam=[(0, (1250, 850, 1.72)), (2.6, (1262, 842, 1.86))], mood='清晨', snow=.8, lamps=GL, blur={1: 3, 2: 2.2, 0: 3})
    # 1 拉开：他在扫雪
    add('1', 3.2, GATE, [Man(me, 1190, 1075, 330, [(0, dict(psi=8, sm=.9))] + sweep(.05, 3.8), holdR=B, fR='fist')], cam=[(0, (1300, 700, 1.0)), (3.8, (1220, 800, 1.42))], mood='清晨', snow=1.5, wind=-150, lamps=GL, fx=[puff(.55 + i * 1.04, 1290, 1070, 62, seed=i, dirx=1.1) for i in range(4)])
    # 2 师兄们指指点点，他在后头接着扫
    add('2', 2.4, GATE, [Man(me, 1480, 1010, 250, sweep(0, 2.8), face=-1, holdR=B, fR='fist'), Man('zhou', 1010, 1220, 560, [(0, dict(psi=30, aR=-1.3, eR=-.2)), (.5, dict(eo=-1, mo=.8, sm=1.1, bend=-4)), (.9, dict(bend=4)), (1.3, dict(bend=-4)), (1.7, dict(bend=3))], fR='jue', gray=.62), Man('meng', 700, 1240, 570, [(0, dict(psi=25)), (.4, dict(eo=-1, mo=.7, sm=1, aL=-1.9, eL=-1.5)), (1.0, dict(tilt=.16, bend=5)), (1.5, dict(tilt=-.05, bend=-3))], gray=.62)], cam=[(0, (1150, 830, 1.28)), (2.6, (1180, 830, 1.34))], mood='清晨', snow=1., lamps=GL, blur={0: 3, 1: 2})
    # 3 管事可怜他
    add('3', 1.6, GATE, [Man(me, 1130, 1085, 400, sweep(0, 1.2) + [(1.2, dict(aR=-.3, aL=-.3, lean=0, psi=26))], holdR=B, fR='fist'), Man('guanshi', 1420, 1085, 410, [(0, dict(psi=20, br=.7, sm=.2, tilt=.12)), (.5, dict(aR=-1.5, eR=-.3, lean=.10))], face=-1, go=[(0, 1560), (.8, 1420)])], cam=[(0, (1270, 850, 1.75)), (1.8, (1275, 846, 1.85))], mood='清晨', snow=1., lamps=GL, blur={0: 3, 1: 3, 2: 2.2})
    # 4 厨房有火
    add('4', 3.0, KIT, [Man('guanshi', 1610, 1090, 430, [(0, dict(psi=-6)), (.3, dict(aL=2.1, eL=.4, eo=-1, sm=1.1)), (1.3, dict(aL=-.2, aR=-1.4, eR=-.2, eo=1, psi=18, mo=0)), (2.0, dict(tilt=.12, br=.6))], face=-1, talk=[(.15, 2.6)], fR='palm')], cam=[(0, (1240, 800, 1.18)), (3.2, (1330, 800, 1.34))], mood='暖屋', lamps=[(1060, 1010, 520, (255, 150, 50), .60, 1.), (1120, 840, 260, (255, 190, 110), .30, 1.)], fx=[steam(1120, 800)], vig=.5)
    # 5 我就爱扫雪
    add('5', 2.4, GATE, [Man(me, 1280, 1090, 420, [(0, dict(psi=6, br=.3)), (.25, dict(psi=-8, tilt=-.10)), (.55, dict(psi=10, tilt=.10)), (.95, dict(eo=-1, sm=1.15, mo=.5, mw=1.2, sq=1.06, aL=2.1, eL=.5)), (1.9, dict(aL=-.1, mo=0))], holdR=B, fR='fist', talk=[(.1, .8)])], cam=[(0, (1290, 860, 2.0)), (2.5, (1290, 850, 2.2))], mood='清晨', snow=1.6, wind=-190, lamps=GL, blur={0: 4, 1: 4, 2: 3}, fx=[breath([.3, .9], 1335, 905)])
    # 6 片名
    s = add('6', 2.0, GATE, [Man(me, 1280, 1100, 300, [(0, dict(psi=8))] + sweep(.3, 2.2), holdR=B, fR='fist')], cam=[(0, (1280, 740, 1.0)), (2.2, (1280, 760, 1.05))], mood='清晨', snow=2.2, wind=-240, lamps=GL, title=(.12, '倒贴扫雪'), shake=[(.27, 26)], vig=.62, blur={2: 2.5, 1: 3, 0: 3})
    # 7 三更天，提着扫帚出来
    add('7', 1.9, GATE, [Man(me, 1500, 1075, 320, [(0, dict(psi=22, aR=-.5, eR=-.9)), (.9, dict(psi=-12)), (1.3, dict(psi=20))], go=[(0, 1430), (2.0, 1180)], face=-1, holdR=B, fR='fist')], cam=[(0, (1330, 760, 1.12)), (2.1, (1270, 790, 1.22))], mood='雪夜', snow=1.2, lamps=NL)
    # 8 大伙还在被窝里
    Q = [Prop(quilt(c, i), 560, 280, (lambda x, i: lambda t: (x + 200, 962, 0, 1 + .014 * math.sin(t * 2.4 + i)))(x, i), .5, 1., k=.98) for i, (x, c) in enumerate(((560, '#a8505a'), (1220, '#4f7f8a'), (1880, '#c9963e')))]
    Z = [Prop(zz, 120, 120, (lambda x, q: lambda t: (x + 30 * ((t * .5 + q) % 1) + 14 * math.sin(t * 3 + q * 6), 700 - 170 * ((t * .5 + q) % 1), 12, .4 + .6 * ((t * .5 + q) % 1), math.sin(math.pi * ((t * .5 + q) % 1))))(x, q), lit=False) for x, q in ((420, 0), (440, .5), (1080, .3), (1100, .8), (1740, .15), (1760, .65))]
    Q += [Prop(pillow, 260, 90, (lambda x: lambda t: (x - 180, 962, 0, 1))(x), .5, 1., k=.96) for x in (560, 1220, 1880)]
    H = [Man(w, x + 60, 905, 400, [(0, dict(psi=2, eo=0, mo=.05, sm=.6)), (.9, dict(mo=.35, mw=.6)), (1.5, dict(mo=.05))], rot=[(0, -1.52), (3, -1.49)], gray=.3, shadow=0, k=.97) for w, x in (('dizi', 690), ('zhou', 1350), ('meng', 2010))]
    add('8', 2.0, DORM, H, Q + Z, cam=[(0, (1060, 800, 1.22)), (2.2, (1300, 800, 1.26))], mood='雪夜', lamps=[(760, 400, 420, (120, 170, 255), .35, .85), (1800, 400, 420, (120, 170, 255), .35, .85)], vig=.55)
    # 9 正门口的雪不扫，绕过去
    add('9', 1.9, GATE, [Man(me, 1500, 1060, 330, [(0, dict(psi=20, aR=-.5, eR=-.9)), (.55, dict(psi=-20, lx=-2)), (1.0, dict(psi=20, eo=-1, sm=1.1)), (1.5, dict(eo=1))], go=[(0, 1560), (2.1, 1090)], face=-1, holdR=B, fR='fist')], cam=[(0, (1340, 850, 1.45)), (2.1, (1200, 850, 1.45))], mood='雪夜', snow=1.2, lamps=NL, blur={0: 2, 1: 2})
    # 10 专扫墙根，一路扫到松林
    W1 = WALL('swept'); wl = [(1960, 190, 420, (170, 205, 255), .40, .12)]
    add('10', 2.4, W1, [Man(me, 620, 1010, 330, [(0, dict(psi=16))] + sweep(.02, 2.8, .42), go=[(0, 560), (2.6, 860)], holdR=B, fR='fist')], cam=[(0, (760, 840, 1.40)), (2.6, (930, 840, 1.40))], mood='雪夜', snow=1.1, lamps=wl, fx=[puff(.4 + i * .84, 690 + i * 90, 1010, 60, seed=i + 3, dirx=.9) for i in range(3)])
    add('11', 1.9, W1, [Man(me, 1500, 1010, 300, [(0, dict(psi=16))] + sweep(.02, 2.2, .40), go=[(0, 1430), (2.0, 1700)], holdR=B, fR='fist')], cam=[(0, (1500, 760, 1.10)), (2.1, (1660, 750, 1.16))], mood='雪夜', snow=1.1, lamps=wl, fx=[puff(.4 + i * .8, 1570 + i * 110, 1010, 55, seed=i + 13, dirx=.9) for i in range(2)])
    # 12 天一亮，干干净净
    add('12', 2.0, W1, [Man(me, 1010, 1015, 320, [(0, dict(psi=22, aR=-.4, eR=-.7)), (.5, dict(eo=0, sq=1.07, pitch=.4, aL=2.5, mo=.45)), (1.3, dict(eo=-1, aL=-.1, mo=0, sq=1, pitch=0, sm=1.1))], holdR=B, fR='fist')], cam=[(0, (1080, 790, 1.16)), (2.2, (1100, 800, 1.24))], mood='清晨', snow=.35, fx=[rays(1900, -80, ang=122, a=.20)])
    # 13 长老来了
    add('13', 2.0, GATE, [Man('laoda', 1280, 1045, 350, [(0, dict(psi=4, ba=.7, sm=-.4)), (1.3, dict(lean=.04))], hop=()), Man('dizi', 1060, 1010, 320, [(0, dict(psi=12, sm=-.3))], gray=.6), Man('zhou', 1500, 1010, 320, [(0, dict(psi=12, sm=-.3))], face=-1, gray=.6), Man(me, 830, 1130, 400, [(0, dict(psi=24))] + sweep(0, .7) + [(.75, dict(aR=-.3, aL=-.2, es=1.3, br=.9, lean=-.06, sm=0, psi=30, mo=.2))], holdR=B, fR='fist')], cam=[(0, (1190, 860, 1.18)), (.5, (1190, 860, 1.20)), (2.2, (1250, 830, 1.62))], mood='黄昏', snow=.7, wind=-110, lamps=DL, fx=[rays(700, -60, (255, 180, 110), .20, ang=60)])
    # 14 跑了四十一个
    add('14', 2.6, GATE, [Man('laoda', 1350, 1090, 430, [(0, dict(psi=20, ba=.8, sm=-.5)), (.7, dict(pitch=-.3, aR=-1.0, eR=-1.4)), (1.8, dict(lean=.08, pitch=0))], face=-1, talk=[(.15, 2.4)]), Man('dizi', 1610, 1060, 390, [(0, dict(psi=14, sm=-.3)), (1.2, dict(psi=-14)), (1.9, dict(psi=16))], face=-1, gray=.65)], cam=[(0, (1320, 860, 1.9)), (2.8, (1300, 850, 2.08))], mood='黄昏', snow=.6, lamps=DL, blur={0: 4, 1: 4, 2: 3})
    # 15 地上四十一道杠 → 换成远景：空荡荡的山道
    add('15', 1.7, FOREST, [Man('dizi', 1180, 1040, 300, [(0, dict(psi=26, br=.6, sm=-.2)), (.6, dict(psi=-28)), (1.2, dict(psi=22, tilt=.12))], gray=.5), Man('zhou', 1560, 1020, 290, [(0, dict(psi=-20, aR=-1.5, eR=-1.7, sm=-.3)), (.8, dict(psi=20, aR=-.2, hy=5, pitch=-.4))], face=-1, gray=.5)], cam=[(0, (1500, 740, 1.05)), (1.9, (1360, 760, 1.22))], mood='黄昏', snow=1., wind=-200, fx=[rays(1500, -60, (255, 180, 110), .2, ang=70)])
    # 16 看见谁了（长老大半身压在前头，他小小一个）
    add('16', 3.0, GATE, [Man('laoda', 1640, 1330, 800, [(0, dict(psi=26, ba=.9, sm=-.5)), (1.3, dict(lean=.12)), (1.6, dict(ba=1.1))], face=-1, talk=[(.1, 2.7)]), Man(me, 960, 1060, 330, [(0, dict(psi=24, aR=-.3, eR=-.5, sm=.3)), (1.6, dict(hy=5, es=1.25, br=.7, sm=0)), (2.3, dict(lx=-2, psi=10))], holdR=B, fR='fist')], cam=[(0, (1230, 850, 1.22)), (3.2, (1250, 850, 1.34))], mood='黄昏', snow=.7, lamps=DL, blur={0: 3, 1: 3})
    # 17 看见雪了
    add('17', 2.6, GATE, [Man(me, 1280, 1090, 430, [(0, dict(psi=14, br=.5, sm=.1)), (.45, dict(psi=4, pitch=.35, aL=2.4, eL=.5)), (1.0, dict(eo=-1, sm=1.2, mo=.55, mw=1.25, aL=2.0, eL=1.1, tilt=.10)), (1.9, dict(eo=1, pitch=0, mo=0, tilt=0, aL=0, lx=2.2, sm=.6))], holdR=B, fR='fist', talk=[(.15, 1.7)])], cam=[(0, (1290, 865, 2.05)), (2.7, (1290, 855, 2.2))], mood='黄昏', snow=1.5, wind=-160, lamps=DL, blur={0: 4, 1: 4, 2: 3}, fx=[breath([.5, 1.2], 1340, 905)])
    # 18 剑搁在肩膀上
    sw = Prop(swordp, 620, 66, lambda t: None if t < 1.36 else (track([(1.36, 1800), (1.50, 1508)], t)[0], 899 + 2 * math.sin(t * 5), 183.4 + track([(1.35, 0), (1.52, 0), (1.6, 2.), (1.75, 0)], t)[0], .74), .065, .5, k=1., front=True)
    add('18', 3.2, GATE, [Man('laoda', 1700, 1100, 440, [(0, dict(psi=20, eo=-1, sm=1.1, mo=.2)), (1.2, dict(eo=1, ba=1, sm=-.6, mo=0, aR=-1.0, lean=.0)), (1.32, dict(aR=-1.52, eR=-.05, lean=.16))], face=-1, fR='fist'), Man(me, 1210, 1100, 430, [(0, dict(psi=22, sm=.8)), (1.50, dict(es=1.38, br=1.1, sm=-.1, hy=-5, sq=1.05, pitch=.28, mo=.18, mw=.5, psi=30, lx=2)), (2.4, dict(lx=0, psi=8, sq=1.02))], holdR=B, fR='fist')], [sw], cam=[(0, (1440, 850, 1.55)), (1.3, (1440, 850, 1.6)), (1.55, (1330, 870, 1.95)), (3.3, (1320, 865, 2.05))], mood='黄昏', snow=.7, lamps=DL, blur={0: 4, 1: 4, 2: 3}, shake=[(1.52, 16)], fx=[flash(1.50, .10, .5)])
    # 19 不用扫了，扫帚被拿走
    add('19', 2.4, GATE, [Man('laoda', 1560, 1090, 420, [(0, dict(psi=20, ba=.6, sm=-.3, aR=-1.4, eR=-.2)), (.7, dict(aR=-.5, eR=-.7, psi=12)), (1.5, dict(psi=-18))], face=[(0, -1), (1.35, 1)], go=[(0, 1560), (1.3, 1560), (2.6, 1900)], holdR=B, fR='fist', talk=[(.1, 1.3)]), Man(me, 1180, 1090, 410, [(0, dict(psi=22, aR=-1.3, eR=-.2, es=1.2)), (.75, dict(aR=-.9, eR=-.9, aL=-.8, eL=-1., br=.8, sm=-.3, es=1)), (1.7, dict(pitch=-.5, hy=5))], fR='palm')], cam=[(0, (1370, 860, 1.62)), (2.6, (1330, 860, 1.70))], mood='黄昏', snow=.8, lamps=DL, blur={0: 3, 1: 3, 2: 2})
    # 20 小师妹翻墙
    yx = [(0, 1150), (.55, 1150), (.95, 1215), (1.15, 1215), (2.8, 1960)]
    add('20', 2.6, WALL('snow'), [Man('xiaomei', 1150, 1000, 285, [(0, dict(psi=16, hy=10, aR=-1.2, aL=1.6, es=1.2, sq=.96)), (.55, dict(sq=1.10, aR=-2.6, aL=2.2, hy=0)), (.95, dict(sq=.86, hy=18, aR=-.6, aL=.4)), (1.18, dict(sq=1, hy=0, psi=-20, es=1.1)), (1.45, dict(psi=22, lean=.12))], go=yx)], cam=[(0, (1160, 610, 1.42)), (.55, (1165, 610, 1.42)), (1.0, (1235, 830, 1.42)), (1.3, (1260, 830, 1.40)), (2.8, (1660, 800, 1.24))], mood='雪夜', snow=1., lamps=wl, fx=[puff(.93, 1215, 1000, 95, n=14)] + [puff(1.4 + i * .22, 1290 + i * 125, 1003, 34, n=5, life=.5, seed=i) for i in range(5)])
    S[-1].men[0].up_track = [(0, 395 / 285 * 1.62), (.52, 400 / 285 * 1.62), (.70, 2.45), (.93, 0), (3, 0)]
    # 21 一串脚印
    add('21', 2.2, PRINT, [], cam=[(0, (1200, 980, 1.55)), (2.4, (1380, 520, 1.25))], mood='雪夜', snow=.8, lamps=[(1500, 100, 900, (150, 190, 255), .22, 1.)], vig=.6)
    # 22 长老带人追
    T3 = lambda w, x, h, y, d, g_=.55: Man(w, x, y, h, [(0, dict(psi=22, ba=.8, sm=-.5, aR=-1.25, eR=-.30))], go=[(0, x), (2.4, x + d)], holdR=torch, fR='fist', gray=g_)
    TL = lambda v, xs: [(x, y, 340, (255, 140, 50), .55, 1.) for x, y in xs]
    s = add('22', 2.0, GATE, [T3('dizi', 640, 330, 1040, 860), T3('zhou', 360, 340, 1060, 860), T3('laoda', 930, 350, 1075, 900, 0), T3('meng', 90, 335, 1050, 860)], cam=[(0, (1000, 830, 1.32)), (2.2, (1560, 830, 1.32))], mood='雪夜', snow=1.3, wind=-240, lamps=NL, fx=[torchlight()])
    # 23 追进松林
    add('23', 3.0, TRAIL, [T3('dizi', 700, 330, 1050, 1250), T3('laoda', 1000, 350, 1065, 1280, 0), T3('zhou', 420, 335, 1040, 1230), T3('meng', 160, 330, 1060, 1250)], cam=[(0, (900, 800, 1.18)), (3.2, (1800, 790, 1.18))], mood='雪夜', snow=1.2, wind=-260, fx=[torchlight()])
    # 24 脚印停在一扇门跟前
    add('24', 2.4, HOUSE, [Man('laoda', 1040, 1300, 430, [(0, dict(psi=20, lean=.14, pitch=-.4, aR=-1.25, eR=-.3)), (.95, dict(lean=-.08, pitch=.1, sq=1.05)), (1.5, dict(es=1.2, br=.7, sm=0))], go=[(0, 760), (.95, 1010)], holdR=torch, fR='fist'), Man('dizi', 640, 1290, 410, [(0, dict(psi=20, pitch=-.3)), (1.15, dict(lean=.2, sq=.93)), (1.5, dict(lean=0, sq=1, psi=26))], go=[(0, 420), (1.15, 740)], gray=.55)], cam=[(0, (1060, 940, 1.12)), (1.0, (1120, 930, 1.12)), (2.6, (1240, 850, 1.36))], mood='清晨', snow=.6, lamps=[(910, 680, 260, (255, 190, 100), .30, .92), (1645, 680, 260, (255, 190, 100), .30, .92)])
    # 25 是长老自己的房门
    add('25', 2.3, HOUSE, [Man('laoda', 1230, 1160, 430, [(0, dict(psi=12, sm=0, br=.4)), (.45, dict(es=1.42, br=1.2, mo=.55, mw=.7, sm=-.2, sq=1.08, aR=-1.6, eR=-1.4, aL=1.6)), (1.4, dict(psi=-24, lx=-2.4, mo=.15, sq=.97, aR=-.3, aL=0))]), Man('dizi', 820, 1150, 410, [(0, dict(psi=22)), (.8, dict(psi=26, br=.8, es=1.15, sm=0)), (1.5, dict(tilt=-.12))], gray=.5), Man('meng', 1600, 1150, 410, [(0, dict(psi=20)), (.9, dict(br=.8, sm=-.1, tilt=.12))], face=-1, gray=.5)], cam=[(0, (1230, 900, 1.45)), (.42, (1230, 900, 1.48)), (.60, (1230, 920, 2.02)), (2.4, (1230, 915, 2.10))], mood='清晨', snow=.5, blur={0: 3, 1: 2}, shake=[(.5, 12)])
    # 26 靴子
    add('26', 2.5, BOOT, [], [Prop(boot, 570, 340, lambda t: (1290, 1130, 0, 1.45), .5, .95)], cam=[(0, (1290, 900, 1.12)), (2.7, (1290, 940, 1.36))], mood='清晨', fx=[steam(1180, 640, .5), steam(1510, 640, .5, 5), drips([(1040, 1130), (1610, 1130)])], vig=.55)
    # 27 昨晚他穿着长老的靴子，把小脚印一个个盖过去
    add('27', 3.0, WALL('small'), [Man(me, 1300, 1015, 330, [(0, dict(psi=18, aR=-1.0, eR=-1.2, aL=.9, eL=-.6, sm=1.1, lean=-.08, pitch=-.3)), (1.1, dict(psi=-24, es=1.15, pitch=0)), (1.6, dict(psi=20, eo=-1, sm=1.2, pitch=-.2))], go=[(0, 1290), (1.1, 1470), (1.6, 1470), (3.2, 1740)])], cam=[(0, (1400, 900, 1.95)), (3.2, (1640, 900, 1.95))], mood='雪夜', snow=.7, lamps=wl + [(1500, 980, 620, (150, 190, 255), .30, 1.)], fx=[bigprints([(1215 + k * 74, 1003 + (k % 3) * 3) for k in range(8)], [0, 0, .25, .60, 1.75, 2.1, 2.45, 2.8])])
    # 28 扫帚还给我
    add('28', 2.3, GATE, [Man('laoda', 1450, 1090, 425, [(0, dict(psi=-22, aR=-1.45, eR=-.1, ba=.4, sm=-.5)), (.7, dict(aR=-1.5, tilt=-.1)), (1.05, dict(aR=-.3, eR=-.5))], face=-1, fR='fist'), Man(me, 1110, 1090, 410, [(0, dict(psi=22, sm=.4)), (.5, dict(aR=-1.35, eR=-.2)), (.95, dict(aR=-.5, eR=-.7, eo=-1, sm=1.2, mo=.4, sq=1.05)), (1.7, dict(mo=0))], fR='fist')], [Prop(broomp, 120, 420, lambda t: (track([(0, 1345), (.55, 1345), (.95, 1188)], t)[0], track([(0, 960), (.55, 960), (.95, 985)], t)[0], track([(0, 8), (.95, -10)], t)[0], .80), .5, .42)], cam=[(0, (1280, 860, 1.72)), (2.5, (1265, 855, 1.86))], mood='白天', snow=.6, blur={0: 3, 1: 3, 2: 2})
    # 29 换班的钱
    add('29', 4.2, GATE, [Man(me, 1130, 1080, 400, [(0, dict(psi=22, aR=-1.45, eR=-.12)), (1.3, dict(aR=-.6, eR=-1.)), (2.4, dict(aR=-.5, eR=-.8, psi=6, sm=.7)), (3.2, dict(pitch=.2))], holdR=stones(3), fR='palm', show=(0, 1.55)), Man(me, 1130, 1080, 400, [(0, dict(psi=22, aR=-.5, eR=-.8)), (2.2, dict(psi=2, sm=.8, pitch=.15))], holdR=B, fR='fist', show=(1.551, 99)), Man('shou', 1440, 1080, 405, [(0, dict(psi=20, aR=-.4)), (.6, dict(aR=-1.45, eR=-.2, eo=-1, sm=1.)), (1.4, dict(aR=-.6, eR=-1.4)), (1.9, dict(eo=1, psi=-10))], face=[(0, -1), (1.9, 1)], go=[(0, 1440), (2.0, 1440), (3.6, 1960)], gray=.4, holdL=B, fR='palm', show=(0, 1.55)), Man('shou', 1440, 1080, 405, [(0, dict(psi=10, aR=-.6, eR=-1.4))], face=[(0, -1), (1.9, 1)], go=[(0, 1440), (2.0, 1440), (3.6, 1960)], gray=.4, show=(1.551, 99))], cam=[(0, (1280, 850, 1.70)), (2.0, (1270, 850, 1.74)), (4.3, (1150, 850, 1.95))], mood='雪夜', snow=1., lamps=NL, blur={0: 3, 1: 3, 2: 2})
    # 30 十年前，头一个翻墙的
    add('30', 2.8, WALL('small'), [Man('xiaomei', 1320, 1000, 230, [(0, dict(psi=20, lean=.12)), (1.5, dict(psi=-28, lean=0, eo=-1, aL=2.3, eL=.4, sm=1.1)), (2.3, dict(psi=20, eo=1, aL=0, lean=.1))], go=[(0, 1230), (1.35, 1640), (2.25, 1640), (3.0, 1840)])], cam=[(0, (1420, 800, 1.30)), (3.0, (1620, 800, 1.42))], mood='回忆', snow=1.3, lamps=wl, vig=.7)
    # 31 那天夜里，没人扫雪
    add('31', 4.2, WALL('small'), [Man(me, 900, 1035, 300, [(0, dict(psi=20, sm=-.2, br=.5)), (1.0, dict(pitch=-.45, psi=18)), (2.4, dict(pitch=0, psi=-24, es=1.2))])], cam=[(0, (1840, 950, 1.70)), (1.5, (1640, 930, 1.55)), (4.0, (1230, 800, 1.12))], mood='回忆', snow=1.3, lamps=wl, fx=[approach()], fade=.9, vig=.7)
    return S


# ---------- 这部片子自己的小东西 ----------
from wear import book as wear_book
def broomp(g):
    g.shp(box(52, 6, 66, 260), gradx(g, 52, 66, '#d9b07a', '#8a5d3e'), 3, LN); P = cr([(40, 255, 1), (78, 255, 1), (104, 402, 1), (14, 402, 1)], 6, True); g.shp(P, grad(g, 250, 402, '#d9ba74', '#a8824a'), 3, LN); [g.ln([(46 + i * 5, 262), (22 + i * 13, 398)], 2.6, '#7a5a34', .8) for i in range(7)]; g.shp(box(38, 262, 80, 276), '#a8402f', 2.6, LN)
def steam(x, y, k=1., seed=1):
    fs = [puff(i * .42 - .8, x + (i % 3 - 1) * 26, y - i % 2 * 12, 60 * k, 1., 5, (255, 246, 232), 1.5, seed=seed + i) for i in range(16)]
    return lambda fr, t, sh: [f(fr, t, sh) for f in fs]
def drips(P):
    def f(fr, t, sh):
        for i, (x, y) in enumerate(P):
            u = (t * .9 + i * .45) % 1; z, ox, oy = sh.mat(t, 1.); r = u * 70 * z; a = 1 - u; c = (int(x * z + ox), int(y * z + oy)); q = fr.copy(); cv2.ellipse(q, c, (int(r) + 2, int(r * .28) + 1), 0, 0, 360, (250, 244, 236), 3, cv2.LINE_AA); cv2.addWeighted(q, a * .7, fr, 1 - a * .7, 0, dst=fr)
    return f
def torchlight():
    def f(fr, t, sh):
        for m in sh.men:
            if m.holdR is torch: z, ox, oy = sh.mat(t, 1.); spot(fr, m.X(t) * z + ox + m.h * .36 * z, (m.y - m.h * .72) * z + oy, 330 * z, (255, 140, 50), .42 + .05 * math.sin(t * 19 + m.x))
    return f
def bigprints(P, T):
    def f(fr, t, sh):
        z, ox, oy = sh.mat(t, 1.)
        for i, ((x, y), q) in enumerate(zip(P, T)):
            if t < q: continue
            cx, cy = x * z + ox, (y + (13 if i % 2 else -9)) * z + oy; a = z * (.6 + .4 * clamp((t - q) / .08))
            for dy, m, col in ((3, 1.16, (206, 166, 128)), (0, 1., (78, 42, 22)), (2.5, .72, (104, 62, 34))):   # 前掌 + 后跟，雪沿亮一圈
                for ex, w, h_ in ((9, 21, 9.5), (-19, 10.5, 7.5)): cv2.ellipse(fr, (int(cx + ex * a), int(cy + dy * a)), (int(w * a * m), int(h_ * a * m)), 0, 0, 360, col, -1, cv2.LINE_AA)
                if m <= 1: cv2.rectangle(fr, (int(cx - 18 * a), int(cy + (dy - 4.6 * m) * a)), (int(cx), int(cy + (dy + 4.6 * m) * a)), col, -1, cv2.LINE_AA)
    return f
def approach():
    """火把的光从左边一点点照过来"""
    def f(fr, t, sh):
        u = seg(t, 1.5, 4.0)
        if u > 0: spot(fr, -300 + 520 * u, 620, 1150, (255, 130, 50), .62 * u * (1 + .1 * math.sin(t * 15)))
    return f


LINES = [(0, '我自己掏钱，给宗门{扫雪}'), (1, '扫了十年，没领过一块灵石'), (1, '每个月，还{倒交三块}'), (2, '师兄们都说，我脑子冻坏了'), (3, '管事的也可怜我'), (4, '他说厨房缺人，有火，你来不来'), (5, '我说不去，我就爱扫雪'), (7, '这活儿得三更天干'), (8, '那会儿大伙还在被窝里'), (9, '正门口的雪，我不扫'), (10, '我专扫墙根底下那一条'), (11, '一直扫到松林边上'), (12, '天一亮，地上干干净净'), (13, '那天，长老来了'), (14, '他说十年，跑了四十一个弟子'), (15, '一个都没追回来'), (16, '他问我，三更天你在门口，看见谁了'), (17, '我说看见雪了，下得可大了'), (18, '长老笑了笑，把剑搁在我肩膀上'), (19, '他说，从今晚起，你不用扫了'), (20, '当天夜里，小师妹翻墙跑了'), (21, '雪地里一串脚印，清清楚楚'), (22, '天没亮，长老就带着人追'), (23, '追进松林，绕过后山，追了三里地'), (24, '脚印停在一扇门跟前'), (25, '那是{长老自己}的房门'), (26, '门口搁着他的靴子，还是湿的'), (27, '昨晚我没扫，{借他的靴子}走了一趟'), (28, '第二天，扫帚又还给我了'), (29, '那三块灵石，是我跟人换班的钱'), (29, '就为了守三更这一班'), (30, '十年前，头一个翻墙的是我妹妹'), (31, '那天夜里，没人扫雪')]


def make():
    S = build(); t = json.load(open('times.json')) if os.path.exists('times.json') else None; O = story(S, LINES, times=t); return S, O


if __name__ == '__main__':
    import sfx_saoxue as X   # 别写 from … import mix，会盖掉 kit 里调色的 mix
    cli(make, X.mix)
