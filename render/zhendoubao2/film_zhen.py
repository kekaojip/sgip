# -*- coding: utf-8 -*-
"""《朕的豆包》  python3 film_zhen.py time | sheet 图.jpg | at 图.jpg 镜头:秒 … | part 起 止 段.mp4 | snd"""
import sys, json, os
from yt import *
import yt
from kit import *
import people
from qin import *
VER = 4
SANS = 'Noto Sans CJK SC'
EL = lambda x, y, a, b, n=26: np.stack([x + a * np.cos(np.linspace(0, 6.283, n)), y + b * np.sin(np.linspace(0, 6.283, n))], 1)
RR = lambda g, x, y, w, h, r, f, s='none', sw=0, op=1: g.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" opacity="{op}"/>')


def bars(g, x0, x1, y0, y1, wood, n, m):
    [g.ln([(x, y0), (x, y1)], 9, wood, 1, 0, 0) for x in np.linspace(x0, x1, n + 1)[1:-1]]; [g.ln([(x0, y), (x1, y)], 9, wood, 1, 0, 0) for y in np.linspace(y0, y1, m + 1)[1:-1]]
    g.shp(np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]), 'none', 22, LN); g.shp(np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]), 'none', 15, wood)


# ================= 场景 =================
def swirl(g, x, y, r, col, w=6, d=1): t = np.linspace(0, 9, 40); g.ln(np.stack([x + d * r * (1 - t / 10) * np.cos(t), y + r * (1 - t / 10) * np.sin(t)], 1), w, col, .9)
def flame(g, x, y, s=1.): g.fill(EL(x, y - 14 * s, 60 * s, 60 * s), '#ffb85a', .35, 18); g.shp(cr([(x, y - 50 * s, 1), (x + 15 * s, y - 18 * s), (x, y, 1), (x - 15 * s, y - 18 * s)], 6, True), '#ff9a3a', 2, '#c9501f'); g.fill(cr([(x, y - 32 * s, 1), (x + 7 * s, y - 14 * s), (x, y - 4 * s, 1), (x - 7 * s, y - 14 * s)], 6, True), '#ffe99a')
def lamp_tree(g, x, y, h=430):
    g.shp(EL(x, y, 70, 16), grad(g, y - 16, y + 16, '#b8a070', '#6a5a3c'), 2.8, LN); g.shp(box(x - 8, y - h, x + 8, y - 6), gradx(g, x - 8, x + 8, '#d9c08a', '#8a7448', '#54482e'), 2.6, LN)
    for dy, w in ((.42, 86), (.70, 62)):
        for d in (-1, 1): Y = y - h * dy; g.ln(cr([(x, Y + 34), (x + d * w * .6, Y + 26), (x + d * w, Y)], 6), 9, '#8a7448'); g.shp(cr([(x + d * w - 24, Y - 8, 1), (x + d * w + 24, Y - 8, 1), (x + d * w + 10, Y + 8), (x + d * w - 10, Y + 8)], 4, True), '#c9ae74', 2.4, LN); flame(g, x + d * w, Y - 8, .8)
    g.shp(cr([(x - 28, y - h - 10, 1), (x + 28, y - h - 10, 1), (x + 12, y - h + 8), (x - 12, y - h + 8)], 4, True), '#c9ae74', 2.4, LN); flame(g, x, y - h - 10, 1.)
def qpillar(g, x, y0, y1, w): pillar(g, x, y0, y1, w, '#a23a30'); [g.shp(box(x - w * .56, y0 + q, x + w * .56, y0 + q + w * .34), gradx(g, x - w / 2, x + w / 2, '#f0d08a', '#c9963e', '#7a5a2c'), 2.4, LN) for q in (60, 60 + w * 4.2)]; [swirl(g, x, y0 + 60 + w * .34 + w * (.7 + 1.1 * i), w * .26, '#e0b25a', 4) for i in range(3)]
def hall_far(g):
    g.fill(box(-50, -50, 2610, 1000), grad(g, 0, 960, '#7a4038', '#a05a48', '#b87458')); r = R(4)
    for x in range(-40, 2600, 330): g.ln([(x, 120), (x, 940)], 4, '#5a2c2a', .6); g.shp(box(x + 26, 300, x + 304, 900), grad(g, 300, 900, '#8f4a3e', '#a86450'), 2.4, '#5a2c2a'); [swirl(g, x + 165 + d * 62, 470 + j * 170, 44, '#c98a5a', 5, d) for d in (-1, 1) for j in (0, 1)]
    for x0 in (90, 2130): lattice(g, x0, x0 + 340, 330, 760, '#fff0c4', '#5a2c26', 5, 6)
    g.shp(box(900, 210, 1660, 850), grad(g, 210, 850, '#3a3440', '#544a50'), 5, LN); g.shp(box(926, 236, 1634, 850), 'none', 4, '#d9a94a'); g.shp(EL(1280, 480, 190, 190), '#a83a30', 5, '#d9a94a'); g.shp(EL(1280, 480, 150, 150), '#c24a38', 3, '#e8c06a')
    [swirl(g, 1280 + 78 * math.cos(q), 480 + 78 * math.sin(q), 56, '#f0cc7a', 9, 1) for q in (0.3, 2.4, 4.5)]; [swirl(g, 1280 + d * a, y, s, '#d9a94a', 7, d) for d in (-1, 1) for a, y, s in ((270, 320, 58), (280, 500, 70), (262, 680, 58), (150, 740, 44))]
def hall_mid(g):
    beam(g, -50, 2610, 90, 190, '#38424c', '#d9a24a', '#a23a30'); [qpillar(g, x, 180, 965, 84) for x in (560, 2000)]
    P = lambda d: cr([(1280 + d * 760, 170, 1), (1280 + d * 470, 170, 1), (1280 + d * 500, 420), (1280 + d * 690, 640, 1), (1280 + d * 740, 420)], 8, True)
    for d in (-1, 1): g.shp(P(d), gradx(g, 1280 + d * 470, 1280 + d * 760, '#d95a48', '#a83a30', '#7a2826'), 3, LN); [g.ln(cr([(1280 + d * (500 + 60 * i), 175), (1280 + d * (520 + 56 * i), 400), (1280 + d * (640 + 18 * i), 610)], 8), 3, '#6a2022', .6) for i in range(4)]; g.shp(EL(1280 + d * 700, 610, 30, 18), '#d9a94a', 2.6, LN)
    steps(g, 1010, 1550, 830, 958, 4, '#8f8488', 40, False); g.fill(np.array([[1160, 830], [1400, 830], [1440, 958], [1120, 958]]), '#b4402f', .9); [g.ln([(1160 - 10 * i, 830 + 32 * i), (1400 + 10 * i, 830 + 32 * i)], 3, '#7a2826') for i in range(5)]
    g.shp(cr([(1130, 830, 1), (1130, 560), (1190, 470, 1), (1230, 500), (1280, 440, 1), (1330, 500), (1370, 470, 1), (1430, 560), (1430, 830, 1)], 7, True), grad(g, 440, 830, '#f0cc7a', '#c9963e', '#8a6430'), 4, LN); g.shp(box(1170, 570, 1390, 740), '#a83a30', 3, LN); swirl(g, 1280, 655, 60, '#f0cc7a', 7); g.shp(box(1110, 740, 1450, 790), grad(g, 740, 790, '#e0b25a', '#9a7234'), 3.4, LN); [g.shp(box(x, 640, x + 34, 832), '#c9963e', 3, LN) for x in (1106, 1420)]
    lamp_tree(g, 800, 962); lamp_tree(g, 1760, 962)
def hall_ground(g):
    g.fill(box(-60, 950, 2620, 1500), grad(g, 950, 1480, '#8a6458', '#6a4a48', '#503638')); [g.ln([(1280 + (x - 1280) * .55, 950), (1280 + (x - 1280) * 2.1, 1500)], 3, '#4a3032', .7) for x in range(-600, 3200, 210)]; [g.ln([(-60, y), (2620, y)], 3, '#4a3032', .7) for y in (985, 1035, 1110, 1225, 1390)]
    g.shp(np.array([[1090, 952], [1470, 952], [1720, 1500], [840, 1500]]), grad(g, 950, 1500, '#c24a38', '#a03428'), 3.4, LN); [g.ln([(1280 + d * 172, 952), (1280 + d * 400, 1500)], 8, '#e0b25a') for d in (-1, 1)]; r = R(3); [g.ln([(x, y), (x + r.uniform(40, 150), y)], 3, '#e0b49a', r.uniform(.1, .35)) for x, y in zip(r.uniform(-50, 2560, 60), r.uniform(960, 1480, 60))]
def hall_near(g):
    for x in (-10, 2580): qpillar(g, x, -200, 1700, 210)
HL = [('far', .55, hall_far), ('mid', .9, hall_mid), ('ground', 1., hall_ground), ('near', 1.5, hall_near)]
HALL = Scene('hall', HL, VER)
HALLP = Scene('hallp', HL[:3] + [('front', 1.12, lambda g: (qpillar(g, 1280, -100, 1230, 150), g.fill(EL(1280, 1245, 150, 26), '#2a1a20', .5, 10)))], VER)


def scrolls(g, x, y, n=5, seed=1):
    """一堆竹简"""
    r = R(seed)
    for i in range(n):
        w = 150 + r.uniform(-20, 20); X = x + r.uniform(-16, 16); Y = y - i * 30; g.shp(box(X - w / 2, Y - 30, X + w / 2, Y), grad(g, Y - 30, Y, '#e8cf94', '#c9a462', '#94703c'), 2.6, LN); [g.ln([(X - w / 2 + 8 + k * 11, Y - 28), (X - w / 2 + 8 + k * 11, Y - 2)], 1.6, '#7a5a30', .7) for k in range(int(w / 11))]; g.ln([(X - w * .2, Y - 30), (X - w * .2, Y)], 6, '#a83a30'); g.ln([(X + w * .24, Y - 30), (X + w * .24, Y)], 6, '#a83a30')
def study(g):
    room(g, '#c99a76', '#8a5d48', 930, 3); planks(g, -50, 2610, -50, 170, 22, '#7a4a38', 3); beam(g, -50, 2610, 160, 215, '#5a3a30', '#c9963e', '#8a3a2c'); [pillar(g, x, 210, 940, 58, '#8a3a30') for x in (640, 1930)]
    g.fill(box(150, 300, 540, 760), '#aec9dc'); moon(g, 330, 440, 54); bars(g, 150, 540, 300, 760, '#5a3a2c', 5, 6)
    # 墙上的六国地图，都打了叉
    g.shp(box(860, 290, 1700, 760), grad(g, 290, 760, '#f3e4c0', '#dcc294'), 4, LN); [g.shp(box(840, y, 1720, y + 26), '#7a4a30', 3, LN) for y in (276, 750)]
    r = R(8); cs = [(1100, 420, '#d9b48a', '赵'), (1010, 560, '#c9c08a', '韩'), (1190, 540, '#b8c49a', '魏'), (1330, 660, '#c9a08a', '楚'), (1400, 380, '#a8bcc0', '燕'), (1530, 500, '#d0b0b8', '齐')]
    for x, y, c, n in cs: g.shp(cr([(x + q * math.cos(a), y + q * .72 * math.sin(a)) for a in np.linspace(0, 5.7, 9) for q in [r.uniform(74, 112)]], 6, True), c, 3, '#8a6a44'); text(g, x, y + 24, n, 70, '#5a3a2c')
    for x, y, c, n in cs: g.ln([(x - 48, y - 42), (x + 48, y + 42)], 12, '#c9402c', .9, .3, .3); g.ln([(x + 46, y - 44), (x - 48, y + 40)], 12, '#c9402c', .9, .3, .3)
    shelf(g, 2040, 2480, 520, 5, 5)
def study_g(g): scrolls(g, 330, 1000, 6, 2); scrolls(g, 500, 1010, 4, 3); scrolls(g, 2200, 1000, 7, 4); scrolls(g, 2380, 1012, 4, 5); lamp_tree(g, 1800, 1000, 400)
STUDY = Scene('study', [('room', .85, study), ('f', 1., study_g)], VER)


def dan(g):
    room(g, '#a8a48a', '#7a6a58', 940, 5, '#5a4a40'); planks(g, -50, 2610, -50, 200, 24, '#5a4a44', 4); beam(g, -50, 2610, 190, 250, '#3d5f64', '#d9a24a', '#8a3a2c'); [pillar(g, x, 240, 950, 60, '#6a5a50') for x in (420, 2140)]
    for x, c in ((620, '#3d6f74'), (1960, '#3d6f74')): g.shp(np.array([[x - 80, 260], [x + 80, 260], [x + 80, 740], [x, 800], [x - 80, 740]]), grad(g, 260, 800, '#4f8a8e', '#335a60'), 3.4, LN); text(g, x, 420, '长生', 86, '#f0d08a', sp=10, vert=True); swirl(g, x, 660, 44, '#f0d08a', 6)
    shelf(g, 780, 1080, 560, 7, 4); shelf(g, 1500, 1840, 560, 9, 5)
    [(g.ln([(x, 250), (x, y - 60)], 3, LN), g.shp(cr([(x, y - 62), (x + 20, y - 40), (x + 12, y - 16), (x + 36, y + 20), (x, y + 52), (x - 36, y + 20), (x - 12, y - 16), (x - 20, y - 40)], 6, True), '#d9a25a', 2.8, LN)) for x, y in ((860, 380), (980, 420), (1600, 400), (1740, 370))]
def dan_f(g):  # 炼丹炉
    g.fill(EL(1280, 1010, 330, 40), '#2a1a18', .5, 12); [g.shp(cr([(1280 + d * 120, 900, 1), (1280 + d * 170, 900, 1), (1280 + d * 190, 1010, 1), (1280 + d * 150, 1010, 1)], 4, True), '#6a5a3c', 3.4, LN) for d in (-1, 1)]
    g.shp(cr([(1060, 700, 1), (1500, 700, 1), (1530, 800), (1450, 910), (1280, 936), (1110, 910), (1030, 800)], 8, True), gradx(g, 1030, 1530, '#e0c48a', '#a88a50', '#5d4c30'), 4.4, LN); g.shp(box(1030, 664, 1530, 706), gradx(g, 1030, 1530, '#ecd49c', '#b8985a', '#6a5636'), 3.6, LN); [g.shp(cr([(1280 + d * 200, 664, 1), (1280 + d * 196, 580), (1280 + d * 250, 580), (1280 + d * 246, 664, 1)], 6, False), 'none', 13, '#a88a50') for d in (-1, 1)]
    g.shp(cr([(1200, 890, 1), (1200, 790), (1280, 750), (1360, 790), (1360, 890, 1)], 7, True), '#3a1c18', 3.4, LN); [flame(g, x, 890, s) for x, s in ((1240, 1.5), (1320, 1.4), (1280, 2.))]; [swirl(g, 1280 + d * 170, 790, 40, '#6a5636', 6, d) for d in (-1, 1)]
DAN = Scene('dan', [('room', .85, dan), ('f', .97, dan_f)], VER)


def hills(g, seed, y, amp, c0, c1):
    X = np.linspace(-60, 2620, 60); r = R(seed); Y = y - amp * (.5 + .3 * np.sin(X / r.uniform(260, 380) + r.uniform(0, 6)) + .2 * np.sin(X / 130 + r.uniform(0, 6))); g.shp(np.vstack([np.stack([X, Y], 1), [[2620, 1100], [-60, 1100]]]), grad(g, y - amp, y + 120, c0, c1), 2.4, mix(c1, LN, .5)); [g.ln([(x, np.interp(x, X, Y) + q), (x + r.uniform(-26, 26), np.interp(x, X, Y) + q + r.uniform(30, 80))], 4, mix(c1, LN, .25), .4) for x, q in zip(r.uniform(0, 2560, 50), r.uniform(6, 70, 50))]
def field_far(g): sky(g, '#8fb7c4', '#d6e0cc', '#f6e4b8', y1=820); clouds(g, 5, 230, 8, '#ffffff', .6); hills(g, 3, 780, 190, '#a9bfae', '#c4cfb0')
def field_mid(g): hills(g, 7, 880, 150, '#8fa878', '#a8b484'); treeline(g, 4, 900, 120, '#5f7f58', '#6f8f62', 46)
def field_ground(g):
    ground(g, 930, 6, '#c9c48a', '#94875a', 16, '#e4dca4', '#a89a64'); r = R(5)
    for _ in range(170): x, y = r.uniform(-40, 2600), r.uniform(950, 1470); [g.ln([(x, y), (x + r.uniform(-16, 16), y - r.uniform(16, 40) * y / 1100)], 3, r.choice(['#7a8a4c', '#94a05a', '#6a7440']), .8) for _ in range(3)]
def reeds(g):
    r = R(6)
    for x in np.r_[r.uniform(-60, 360, 26), r.uniform(2240, 2640, 26)]: h = r.uniform(260, 520); d = r.uniform(-50, 50); g.ln(cr([(x, 1500), (x + d * .3, 1500 - h * .6), (x + d, 1500 - h)], 6), 8, '#5f6a40'); g.shp(EL(x + d, 1500 - h - 26, 13, 42), '#a8784a', 2, LN)
FIELD = Scene('field', [('far', .15, field_far), ('mid', .5, field_mid), ('ground', 1., field_ground), ('near', 1.5, reeds)], VER)


def wal_far(g): sky(g, '#8fb0c9', '#e0d9c8', '#f9dcae', y1=800); clouds(g, 9, 240, 8, '#fff6e6', .6); ridge(g, 8, 760, 420, '#8a8f98', '#b8bcae', '#d9d4bc', '#949c9c', '#efe2c8', 7)
def gwall(g, P, W_, seed=1):
    """城墙沿山脊走：P 从远到近，W_ 每点的墙高"""
    Q = cr(P, 10); n = len(Q); H_ = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(W_)), W_); up = Q - np.stack([0 * H_, H_], 1); g.shp(np.vstack([up, Q[::-1]]), grad(g, 400, 1000, '#d9c49a', '#b89a70'), 3.4, LN)
    for f in (.35, .68): g.ln(Q - np.stack([0 * H_, H_ * f], 1), 2, '#8a7050', .6, 0, 0)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; d = 0.
    while d < L[-1]: i = min(n - 1, int(np.searchsorted(L, d))); h = H_[i]; x, y = up[i]; g.shp(box(x - h * .13, y - h * .22, x + h * .13, y + 3), '#d9c49a', 2.2, LN); g.ln([(x + h * .2, y + h * .4), (x + h * .2, y + h * .62)], 1.8, '#8a7050', .6); d += h * .46
def tower(g, x, y, w, h): g.shp(np.array([[x - w / 2, y - h], [x + w / 2, y - h], [x + w * .58, y], [x - w * .58, y]]), gradx(g, x - w / 2, x + w / 2, '#ecd8ac', '#c9ac7c', '#8f7450'), 3.6, LN); [g.shp(box(x - w * .56 + i * w * .235, y - h * 1.13, x - w * .56 + (i + .62) * w * .235, y - h * .98), '#d9c49a', 2.6, LN) for i in range(5)]; g.shp(cr([(x - w * .1, y - h * .42, 1), (x - w * .1, y - h * .62), (x, y - h * .72), (x + w * .1, y - h * .62), (x + w * .1, y - h * .42, 1)], 5, True), '#3a2c2e', 2.4, LN)
def wal_mid(g): hills(g, 12, 830, 260, '#a8a878', '#bdb487'); gwall(g, [(2620, 560), (2300, 640), (2050, 560), (1800, 650), (1560, 600), (1340, 690)], [34, 40, 44, 52, 58, 64]); [tower(g, x, y, w, h) for x, y, w, h in ((2300, 640, 54, 80), (2050, 566, 60, 90), (1560, 604, 76, 110))]
def wal_wall(g): hills(g, 15, 960, 150, '#b8a870', '#94854e'); gwall(g, [(1340, 720), (1180, 800), (960, 760), (640, 860), (300, 800), (-80, 900)], [70, 96, 118, 150, 180, 220]); tower(g, 960, 770, 170, 250); tower(g, 180, 860, 270, 400)
def wal_ground(g): ground(g, 960, 8, '#d9c488', '#a88f58', 16, '#ecdca8', '#b8a068'); [g.shp(box(x, y, x + 60, y + 30), '#c9ac7c', 2.6, LN) for x, y in ((1500, 1000), (1562, 1000), (1530, 970), (2050, 1040), (2112, 1040), (560, 1060))]
WALLS = Scene('greatwall', [('far', .12, wal_far), ('mid', .45, wal_mid), ('wall', .8, wal_wall), ('ground', 1., wal_ground)], VER)


def modern(g):
    room(g, '#c9b8a8', '#8a7a7a', 940, 4); window(g, 220, 900, 200, 680, lambda g: (g.fill(box(200, 180, 920, 700), grad(g, 180, 700, '#5a6f9a', '#a8a0b8')), city(g, 3, 700, 380, '#4a5a7a')), '#e6ddd0', '#7a6a9a')
    for i, (c, s) in enumerate((('#d9644a', '发财'), ('#4f7f8a', '加油'))): g.shp(box(1120 + i * 260, 240, 1330 + i * 260, 520), c, 3, LN); text(g, 1225 + i * 260, 420, s, 76, '#fff0d0')
    shelf(g, 1800, 2400, 500, 3, 6)
def modern_f(g): desk(g, 1130, 1960, 880, 250, '#a8744a'); monitor(g, 1660, 880, 330, 220, '#8fe0e6'); g.shp(box(1190, 820, 1250, 880), '#d9644a', 2.6, LN)
MOD = Scene('modern', [('room', .85, modern), ('f', 1.02, modern_f)], VER)


def sand_far(g): sky(g, '#c98a7a', '#f0b88a', '#ffe0a4', y1=820); t = EL(1780, 640, 90, 90, 40); g.fill(EL(1780, 640, 260, 260), '#fff0c0', .3, 40); g.fill(t, '#fff4d0'); clouds(g, 11, 300, 7, '#e8a088', .5); hills(g, 21, 800, 110, '#c99a7a', '#d9ae84')
def sand_ground(g):
    ground(g, 900, 16, '#ecc48a', '#b8854e', 24, '#fbe0ac', '#c9945c'); [g.ln(cr([(x, y), (x + 150, y - 12), (x + 320, y + 6)], 7), 4, '#a8743e', .4) for x, y in zip(R(4).uniform(-60, 2500, 26), R(5).uniform(960, 1460, 26))]; [g.ln([(-60, y), (2620, y + 6)], 9, '#94683a', .45) for y in (1096, 1128)]
SAND = Scene('sand', [('far', .15, sand_far), ('ground', 1., sand_ground), ('near', 1.5, reeds)], VER)


def car(g):  # 车里
    g.fill(box(-50, -50, 2610, 1490), grad(g, 0, 1100, '#6a3a34', '#8a4a3e', '#5a302c')); planks(g, -50, 2610, -50, 900, 18, '#7a443a', 6); g.fill(box(420, 230, 980, 640), grad(g, 230, 640, '#f0a878', '#ffd8a0')); hills(g, 23, 620, 60, '#d99a70', '#c98a5c') if 0 else g.fill(cr([(420, 600), (560, 570), (740, 604), (980, 560), (980, 640, 1), (420, 640, 1)], 6, True), '#c98a5c'); bars(g, 420, 980, 230, 640, '#4a2622', 6, 5)
    g.shp(cr([(980, 180, 1), (1130, 180, 1), (1090, 420), (1020, 700, 1), (985, 700, 1)], 7, True), '#a83a30', 3, LN); beam(g, -50, 2610, 130, 190, '#3a3440', '#d9a24a', '#8a3a2c'); [swirl(g, 1400 + i * 230, 420, 70, '#c98a5a', 7, 1 if i % 2 else -1) for i in range(5)]; g.shp(box(-60, 880, 2620, 1500), grad(g, 880, 1300, '#5a3430', '#3a2424'), 3, LN)
def car_bed(g): g.shp(box(820, 960, 2660, 1300), grad(g, 960, 1300, '#8a5a40', '#54342c'), 4, LN); g.shp(box(800, 920, 2660, 985), grad(g, 920, 985, '#e0b25a', '#a8843c'), 3.4, LN); g.shp(cr([(1880, 926, 1), (1860, 830), (1960, 760), (2200, 750), (2300, 840), (2290, 926, 1)], 7, True), '#f0e4c8', 3.4, LN); g.ln(cr([(1900, 860), (2060, 800), (2240, 830)], 6), 4, '#b8a888', .7)
CAR = Scene('car', [('room', .8, car), ('bed', .98, car_bed)], VER)
def table(g): planks(g, -60, 2620, -60, 1500, 9, '#6a4438', 8, vert=False); g.fill(EL(1280, 720, 900, 560), '#e0a060', .25, 90)
TABLE = Scene('table', [('t', 1., table)], VER)


# ================= 道具 =================
def flagp(s, col='#2f2c36'):
    def f(g): g.shp(box(10, 6, 20, 470), '#7a5a3a', 2.4, LN); g.shp(cr([(20, 20, 1), (90, 34), (170, 18), (212, 30, 1), (196, 90), (212, 168, 1), (120, 176), (20, 164, 1)], 5, True), gradx(g, 20, 212, mix(col, '#ffffff', .15), col), 3, LN); text(g, 108, 134, s, 100, '#f0cc7a')
    return f
def tablep(g):  # 书案
    g.shp(cr([(20, 60, 1), (620, 60, 1), (650, 40), (630, 96, 1), (10, 96, 1), (-6, 40)], 5, True), grad(g, 50, 96, '#a8604a', '#7a3a30'), 3.4, LN); [g.shp(cr([(x, 96, 1), (x + 34, 96, 1), (x + 34 + d * 16, 226, 1), (x + 4 + d * 16, 226, 1)], 4, True), '#8a4a3a', 3, LN) for x, d in ((60, -1), (546, 1))]; scrolls(g, 150, 62, 1, 3); g.shp(box(470, 26, 560, 60), '#3a3440', 2.6, LN)
def slip(g): scrolls(g, 90, 40, 1, 6)
def skyp(g):  # 天书
    r = R(3); g.fill(EL(480, 330, 430, 270), '#201418', .5, 24)
    for i in range(15): x = 80 + i * 54; y = 60 + 7 * math.sin(i); g.shp(box(x, y, x + 48, y + 500), gradx(g, x, x + 48, '#f6e2ae', '#dcbc7c', '#a8844a'), 3, LN); [g.ln([(x + r.uniform(8, 40), y + q), (x + r.uniform(8, 40), y + q + 60)], 1.6, '#a8844a', .5) for q in (40, 200, 380)]
    for y in (150, 460): g.ln(cr([(70 + i * 54, y + 5 * math.sin(i * 2)) for i in range(16)], 4), 8, '#a83a30')
    for i, c in enumerate('亡秦者胡'): text(g, 214 + i * 162, 400, c, 160, '#3a1c18' if i < 3 else '#c9301f')
def shoep(c):
    def f(g): [g.shp(cr([(10 + d, 40, 1), (14 + d, 16), (44 + d, 12, 1), (56 + d, 26), (92 + d, 30), (98 + d, 46, 1)], 5, True), c, 3, LN) or g.shp(box(8 + d, 44, 100 + d, 54), '#f3ead8', 2.6, LN) for d in (0, 34)]
    return f
def carriage(g):
    g.shp(box(60, 300, 760, 340), grad(g, 300, 340, '#8a5a40', '#5a382c'), 3.4, LN); g.shp(box(110, 120, 710, 304), grad(g, 120, 304, '#4a4250', '#2f2a34'), 4, LN); g.shp(box(190, 160, 420, 270), '#ffd8a0', 3, LN); [g.ln([(x, 160), (x, 270)], 5, '#4a2622') for x in range(228, 420, 38)]; [g.ln([(190, y), (420, y)], 5, '#4a2622') for y in (196, 234)]; g.shp(box(490, 150, 660, 302), '#a83a30', 3, LN); [g.ln([(x, 156), (x - 4, 298)], 2.6, '#6a2022', .7) for x in (530, 575, 620)]
    g.shp(cr([(40, 124, 1), (130, 40), (410, 6), (690, 40), (780, 124, 1), (410, 100)], 8, True), grad(g, 0, 124, '#5a5262', '#332e3a'), 4, LN); g.ln(cr([(44, 122), (410, 98), (776, 122)], 8), 9, GO); swirl(g, 454, 224, 20, GO, 4); g.shp(box(-20, 316, 80, 332), '#7a5a3a', 3, LN); g.shp(box(740, 316, 990, 332), '#7a5a3a', 3, LN)
def wheel(g): g.shp(EL(110, 110, 100, 100, 40), 'none', 16, '#5a3a2c'); g.shp(EL(110, 110, 106, 106, 40), 'none', 3, LN); g.shp(EL(110, 110, 90, 90, 40), 'none', 3, LN); [g.ln([(110, 110), (110 + 90 * math.cos(q), 110 + 90 * math.sin(q))], 8, '#8a5a40') for q in np.linspace(0, 6.283, 13)]; g.shp(EL(110, 110, 22, 22), GO, 3, LN)
def quiltq(g): g.shp(cr([(10, 330, 1), (14, 190), (80, 110), (300, 70), (600, 60), (780, 120), (830, 240), (840, 330, 1)], 8, True), grad(g, 60, 330, '#c85a48', '#a03a30', '#6a2422'), 3.4, LN); [g.ln(cr([(120 + i * 130, 110 - 6 * i), (150 + i * 125, 210), (130 + i * 130, 322)], 6), 3.4, '#5a1c1e', .6) for i in range(6)]; g.ln(cr([(80, 112), (300, 74), (600, 64), (776, 120)], 8), 14, GO, .95); [swirl(g, 230 + i * 190, 220, 34, '#e0a050', 5) for i in range(3)]
def phonep(g): RR(g, 8, 8, 96, 176, 16, '#2b2f3a', LN, 4); RR(g, 17, 24, 78, 144, 6, '#dff4f2'); RR(g, 44, 34, 44, 20, 8, '#8fd0a0'); RR(g, 24, 66, 52, 26, 8, '#ffffff', '#8aa8a8', 1.5); RR(g, 44, 104, 44, 20, 8, '#8fd0a0')


# ================= 聊天框 =================
def ras(fn, w, h):
    g = Ink(3); fn(g); return yt.raster(''.join(g.o), ''.join(g.d), w, h, f'0 0 {w} {h}')
def face(g, x, y, r): g.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5fb0a8" stroke="{LN}" stroke-width="3"/>'); [g.add(f'<ellipse cx="{x + d * r * .34}" cy="{y - r * .10}" rx="{r * .11}" ry="{r * .17}" fill="#fffdf4"/>') for d in (-1, 1)]; g.add(f'<path d="M{x - r * .38} {y + r * .28}Q{x} {y + r * .66} {x + r * .38} {y + r * .28}" fill="none" stroke="#fffdf4" stroke-width="{r * .13}" stroke-linecap="round"/>')
class Chat:
    """手机聊天。msgs=[(秒, 'me'|'ai'|'pill'|'sms'|'note', 字)…]；ai 的话前 .45 秒先冒三个点。{}里的字标红；~里的字划掉"""
    PW, PH, FS = 800, 1250, 66

    def __init__(s, msgs, x=960, y=48, rot=-3., z=(1., 1.05), sleeve='#a83a30', head='豆包', crack=False, dim=.42, fall=None, dots=.45):
        s.__dict__.update(locals()); s.I = None
    def bubble(s, kind, tx):
        FS = s.FS; L = tx.split('/'); n = max(sum(1 if ord(c) > 255 else .55 for c in q if c not in '{}~') for q in L); w = int(n * FS + 64); h = len(L) * int(FS * 1.28) + 44
        if kind == 'pill': w, h = 330, 250
        def f(g):
            col = {'me': '#8fd49a', 'ai': '#ffffff', 'pill': '#8fd49a', 'sms': '#ffffff', 'note': '#fff0b8'}[kind]; RR(g, 6, 10, w, h, 26, '#1c2430', op=.18); RR(g, 5, 5, w, h, 26, col, LN, 4)
            if kind == 'pill': RR(g, 22, 22, w - 34, h - 34, 12, '#c98a5a'); g.shp(cr([(80, 160, 1), (260, 160, 1), (236, 196), (104, 196)], 5, True), '#8a3a2c', 4, LN); [(g.add(f'<circle cx="{a}" cy="{b}" r="26" fill="#e0523a" stroke="{LN}" stroke-width="4"/><circle cx="{a - 8}" cy="{b - 9}" r="7" fill="#ffd8c0"/>')) for a, b in ((130, 138), (180, 138), (230, 138), (155, 96), (206, 96))]; return
            for i, q in enumerate(L):
                y = 5 + 22 + int(FS * 1.28) * i + FS * .98; x = 37; hot = cut = False; sp = ''
                for c in q:
                    if c in '{}': hot = c == '{'; continue
                    if c == '~': cut = not cut; continue
                    u = FS * (1 if ord(c) > 255 else .55); g.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SANS}" font-weight="700" font-size="{FS}" fill="{"#d0341f" if hot else "#2a2630"}" opacity="{.45 if cut else 1}">{c}</text>'); cut and g.add(f'<path d="M{x - 2:.1f} {y - FS * .34:.1f}h{u + 4:.1f}" stroke="#d0341f" stroke-width="8"/>'); x += u
        return ras(f, w + 14, h + 18), w, h
    def prep(s):
        PW, PH = s.PW, s.PH
        def body(g):
            RR(g, 10, 10, PW - 20, PH, 74, '#2b2f3a', LN, 7); RR(g, 34, 34, PW - 68, PH, 50, '#e6eeec'); g.add(f'<path d="M34 84a50 50 0 0 1 50 -50h{PW - 168}a50 50 0 0 1 50 50v74h-{PW - 68}Z" fill="#fbfdfb"/><path d="M34 158h{PW - 68}" stroke="#b8c6c4" stroke-width="3"/>'); RR(g, PW / 2 - 70, 46, 140, 18, 9, '#2b2f3a')
            s.head == '豆包' and face(g, 104, 112, 34); text(g, PW / 2 + (0 if s.head != '豆包' else 10), 134, s.head, 54, '#2a2630', SANS, 700)
            if s.crack: r = R(5); c0 = np.array([610, 300]); [g.ln(c0 + np.cumsum(np.vstack([[0, 0], np.stack([math.cos(a) * r.uniform(30, 90, 5), math.sin(a) * r.uniform(30, 90, 5)], 1) + r.normal(0, 14, (5, 2))]), 0), 4, '#6a7a80', .8) for a in np.linspace(0, 6, 9)]
        def hand(g):
            if not s.sleeve: return
            g.shp(cr([(150, 210, 1), (300, 150, 1), (520, 470, 1), (330, 560, 1)], 5, True), gradx(g, 150, 520, mix(s.sleeve, '#ffffff', .2), s.sleeve, mix(s.sleeve, '#1a0c18', .35)), 6, LN); g.ln([(160, 214), (300, 158)], 20, GO)
            g.shp(EL(180, 130, 110, 100, 34), '#fbf7ea', 6, LN); g.shp(cr([(60, 96), (24, 40), (52, 10), (96, 30), (128, 80)], 7, True), '#fbf7ea', 6, LN); g.fill(EL(140, 100, 44, 34), '#fbf7ea')
        s.B = ras(body, PW, PH); s.Hd = ras(hand, 560, 600); s.D = [ras(lambda g, k=k: (RR(g, 5, 5, 170, 86, 26, '#ffffff', LN, 4), [g.add(f'<circle cx="{50 + i * 40}" cy="{48 - (9 if i == k else 0)}" r="11" fill="{"#5fb0a8" if i == k else "#a8b8b8"}"/>') for i in range(3)]), 190, 104) for k in range(3)]
        s.I = []; y = 186
        for t, k, tx in s.msgs: im, w, h = s.bubble(k, tx); s.I.append((t, k, im, 52 if k in ('ai', 'sms', 'note') else PW - 60 - w, y, w, h)); y += h + 26
    def __call__(s, fr, t, sh):
        if s.I is None: s.prep()
        fr[:] = (fr * (1 - s.dim)).astype(np.uint8); z = s.z[0] + (s.z[1] - s.z[0]) * clamp(t / max(.1, sh.dur)); u = 1 - (1 - clamp(t / .22)) ** 3; dy = 260 * (1 - u) if s.z[0] >= .99 and t < .25 and s.fall is None else 0; rot = s.rot
        if s.fall is not None and t > s.fall: q = t - s.fall; dy += 900 * q * q * 2.2; rot += 40 * q
        a = math.radians(rot + .5 * math.sin(t * 1.1)); c_, s_ = math.cos(a) * z, math.sin(a) * z; cx, cy = s.x, s.y + dy + 420
        def put(im, x, y, q=1., ax=0., ay=0.):   # x,y 手机上的坐标
            X, Y = x - s.PW / 2, y - 420; M = np.array([[c_ * q, -s_ * q, cx + c_ * X - s_ * Y - (c_ * ax - s_ * ay) * q], [s_ * q, c_ * q, cy + s_ * X + c_ * Y - (s_ * ax + c_ * ay) * q]], F); yt._put(fr, im, M)
        spot(fr, cx, cy, 900, (190, 235, 235), .30); put(s.B, 0, 0)
        for b, k, im, x, y, w, h in s.I:
            d = s.dots if k == 'ai' else 0
            if t < b - d: break
            if t < b: put(s.D[int(t * 6) % 3], x, y); break
            q = clamp((t - b) / .16); q = .6 + .4 * (q + .35 * math.sin(math.pi * q)); ax = 0 if x < 100 else w; put(im, x + ax, y + h, q, ax, h)
        s.sleeve and put(s.Hd, s.PW - 90, 640)


def runarm(k=1.): return [(0, dict(lean=.16 * k, aR=-.9, eR=-1.2, aL=.7, eL=-1.))]
def shine(m, t0=0., a=.5, r=230, col=(150, 230, 235)):
    """手机的光照在脸上"""
    def f(fr, t, sh): t >= t0 and (lambda z, ox, oy: spot(fr, m.X(t) * z + ox + m.facing(t) * m.h * .28 * z, (m.y - m.h * .58) * z + oy, r * z, col, a))(*sh.mat(t, m.k))
    return f
def fly(fn, w, h, x, y, vx, vy, w0, t0, z=1., g=2300): return Prop(fn, w, h, lambda t: None if t < t0 else (x + vx * (t - t0), y + vy * (t - t0) + g * (t - t0) ** 2 / 2, w0 * (t - t0), z))


# ================= 镜头 =================
def build():
    S = []; add = lambda *a, **k: S.append(Shot(*a, **k)) or S[-1]; Y = 'ying'
    HLp = [(800, 520, 330, (255, 170, 80), .34, .9), (1760, 520, 330, (255, 170, 80), .34, .9)]; ray = lambda x=300, a=.18: rays(x, 100, (255, 226, 170), a, ang=48)
    LOOK = dict(aR=-.95, eR=-1.25, pitch=-.15)     # 举着手机看
    row = lambda xs, y=1010, h=330, g=.55, K=None, f=1: [Man(('chen', 'chen2')[i % 2], x, y, h, K or [(0, dict(psi=16, sm=-.1))], face=f if x < 1280 else -f, gray=g) for i, x in enumerate(xs)]
    SL = [(1800, 560, 520, (255, 170, 80), .62, 1.), (330, 440, 420, (150, 195, 255), .30, .85)]
    # 0 皇帝盘在御座上跟手机聊天，满朝看着
    m = Man(Y, 1280, 838, 330, [(0, dict(psi=16, sm=1, **LOOK)), (.5, dict(eo=-1, mo=.5)), (1.3, dict(eo=1, mo=0, tilt=.12))], holdR=phone, fR='fist')
    add('0', 2.0, HALL, [m] + row((760, 960, 1620, 1820), 1070, 350, .55, [(0, dict(psi=-24, sm=-.2)), (.8, dict(psi=-30, br=.6))]), cam=[(0, (1280, 780, 1.30)), (2.2, (1280, 750, 1.52))], mood='白天', lamps=HLp, fx=[ray(), shine(m, 0, .35)])
    # 1 只听了一次
    m = Man(Y, 1280, 1080, 430, [(0, dict(psi=16, **LOOK)), (.5, dict(psi=-4, sm=.2, br=.6, tilt=-.10)), (1.1, dict(psi=6, pitch=.1))], holdR=phone, fR='fist')
    add('1', 1.7, HALL, [m], cam=[(0, (1290, 850, 1.95)), (1.9, (1290, 840, 2.15))], mood='白天', blur={0: 4, 1: 4}, lamps=HLp, fx=[shine(m, 0, .35)])
    # 2 绕柱
    def lap(who, d, **k):   # 往右跑在柱子前头，往左跑在柱子后头，真的绕圈
        o = []; K = lambda q: runarm() + [(q, dict(es=1.25, mo=.5, mw=.7, sm=-.2) if who != 'jing' else dict(ba=1, mo=.4, sm=-.6, aR=-1.5, eR=-.2))]
        for n, (a_, b_, x0, x1, y, h, f, fr_) in enumerate(((d - .9, d, 920, 1650, 1095, 400, 1, 1), (d, d + .92, 1650, 920, 1055, 385, -1, 0), (d + .92, d + 1.84, 920, 1650, 1095, 400, 1, 1), (d + 1.84, d + 2.8, 1650, 920, 1055, 385, -1, 0))):
            o.append(Man(who, x0, y, h, K(0 if n else .3), go=[(a_, x0), (b_, x1)], face=[(0, -f), (max(a_, .0), f)] if n else f, show=(a_ + (.001 if n else 0), b_), front=bool(fr_), **k))
        return o
    add('2', 2.7, HALLP, lap('jing', 1.02, holdR=dagger, fR='fist') + lap('yingb', .62), cam=[(0, (1280, 840, 1.38)), (3, (1280, 850, 1.48))], mood='白天', lamps=HLp, blur={0: 2}, fx=[puff(.62, 1650, 1085, 80, seed=1), puff(1.02, 1650, 1085, 80, seed=4), puff(1.54, 920, 1085, 80, seed=2), puff(1.94, 920, 1085, 80, seed=5), ray()])
    # 3 满朝不敢动，只有眼珠子跟着转
    E_ = [(0, dict(psi=26, lx=3, es=1.2, br=.8, sm=-.2)), (.7, dict(psi=-24, lx=-3)), (1.4, dict(psi=26, lx=3)), (2.0, dict(psi=-10))]
    add('3', 2.2, HALL, [Man(w, 840 + i * 220, 1100, 420, E_, gray=.5) for i, w in enumerate(('chen', 'chen2', 'zhao', 'chen', 'chen2'))], cam=[(0, (1280, 860, 1.62)), (2.4, (1280, 855, 1.72))], mood='白天', blur={0: 3, 1: 3}, lamps=HLp)
    # 4 豆包喊
    add('4', 2.1, HALLP, [], cam=[(0, (1100, 860, 1.5)), (2.2, (1300, 860, 1.5))], mood='白天', blur={0: 5, 1: 5}, sway=7, fx=[Chat([(.0, 'me', '救朕！'), (.45, 'ai', '剑{！！！}'), (.95, 'ai', '在您{背上！！}')], dots=.2, rot=-5)], shake=[(.45, 14), (.95, 22)])
    # 5 拔剑，赢了
    k1 = Man('yingb', 1150, 1090, 430, [(0, dict(psi=22, es=1.2, aR=1.6, eR=-1.8)), (.42, dict(aR=-2.7, eR=-.2, sq=1.08, ba=.8, es=1)), (.62, dict(aR=-1.35, eR=-.05, lean=.2, sm=-.3, mo=.6)), (1.25, dict(eo=-1, sm=1.1, mo=.5, lean=0, aR=-1.9))], fR='fist', show=(0, .41)); k2 = Man(Y, 1150, 1090, 430, k1.keys, fR='fist', holdR=swordh, show=(.411, 9))
    j = Man('jing', 1560, 1090, 420, [(0, dict(psi=22, ba=1, aR=-1.4, eR=-.2, lean=.1)), (.62, dict(es=1.35, br=1, mo=.5, sm=-.3, lean=-.3, aR=-2.2, aL=1.8)), (1.0, dict(kn=1, eo=0, mo=0, pitch=-.4, aR=-.2, aL=.1, lean=.1))], face=-1, go=[(0, 1500), (.6, 1500), (.95, 1700)])
    add('5', 1.7, HALL, [k1, k2, j], [fly(lambda g: (g.shp(box(4, 14, 34, 26), '#5a3a2c', 2.4, LN), g.shp(np.array([[36, 10], [92, 14], [104, 20], [92, 26], [36, 30]]), '#f4f8fa', 2.6, LN)), 110, 40, 1420, 860, 520, -900, 900, .62, 1.)], cam=[(0, (1330, 860, 1.70)), (.6, (1330, 860, 1.78)), (1.9, (1300, 850, 1.92))], mood='白天', blur={0: 4, 1: 3}, lamps=HLp, shake=[(.62, 18)], fx=[flash(.60, .10, .6), lines(.55, .35, .5)])
    # 6 走哪都带着它：赵高捧着垫子跟在后头
    add('6', 2.4, HALL, [Man(Y, 1000, 1090, 410, [(0, dict(psi=10, sm=.9, pitch=.15, aL=.3)), (1.2, dict(psi=-26, eo=-1)), (1.8, dict(psi=14, eo=1))], go=[(0, 1100), (2.6, 1620)]), Man('zhao', 760, 1080, 390, [(0, dict(psi=18, aR=-1.12, eR=-.15, aL=-.2, eL=-.3, lean=.05, pitch=-.1, sm=.6))], go=[(0, 830), (2.6, 1350)], holdR=cushion)] + row((520,), 1070, 370, .5, [(0, dict(psi=20, lean=.1))]), cam=[(0, (1040, 860, 1.62)), (2.6, (1480, 860, 1.62))], mood='白天', blur={0: 3, 1: 2}, lamps=HLp)
    S[-1].men[2].go = [(0, 560), (2.6, 1080)]
    # 7 片名
    m = Man(Y, 1280, 1190, 330, [(0, dict(psi=10, sm=1, **LOOK)), (.9, dict(eo=-1, mo=.4))], holdR=phone, fR='fist')
    add('7', 2.0, HALL, [m], cam=[(0, (1280, 760, 1.02)), (2.2, (1280, 780, 1.08))], mood='黄昏', lamps=HLp, title=(.12, '朕的豆包'), shake=[(.27, 26)], vig=.6, blur={0: 3, 1: 2})
    # 8 打楚国要多少兵
    mapp = lambda g: (g.shp(np.array([[60, 20], [740, 20], [800, 230], [0, 230]]), grad(g, 20, 230, '#f3e4c0', '#dcc294'), 4, LN), g.shp(cr([(430, 90), (560, 70), (660, 120), (600, 200), (450, 200), (380, 150)], 6, True), '#e08a6a', 3, '#8a4a34'), text(g, 525, 165, '楚', 76, '#5a2018'), g.shp(cr([(130, 80), (250, 60), (300, 130), (220, 200), (90, 180)], 6, True), '#5a5464', 3, LN), text(g, 200, 160, '秦', 76, '#f0cc7a'))
    m = Man(Y, 1280, 1040, 400, [(0, dict(psi=10, **LOOK)), (.8, dict(tilt=.12))], holdR=phone, fR='fist', talk=[(.2, 1.6)])
    add('8', 2.2, HALL, [m, Man('wang', 850, 1100, 415, [(0, dict(psi=24, pitch=-.3, aL=-.3)), (1.1, dict(psi=26, pitch=0))]), Man('lixin', 1710, 1100, 410, [(0, dict(psi=22, pitch=-.3, sm=.6)), (1.2, dict(pitch=0, br=.4))], face=-1)], [Prop(mapp, 800, 250, lambda t: (1280, 1062, 0, .86), .5, .5, front=True)], cam=[(0, (1280, 890, 1.42)), (2.4, (1280, 880, 1.52))], mood='白天', blur={0: 3, 1: 2}, lamps=HLp, fx=[shine(m, 0, .3)])
    # 9 六十万
    add('9', 1.7, HALL, [], cam=[(0, (1280, 760, 1.4)), (2, (1290, 760, 1.4))], mood='白天', blur={0: 6, 1: 6}, fx=[Chat([(0, 'me', '灭楚要多少兵'), (.65, 'ai', '{六十万}。/少了打不下来')], dots=.4)])
    # 10 太多了，二十万
    add('10', 2.6, HALL, [Man(Y, 1330, 1090, 420, [(0, dict(psi=14, ba=.5, sm=-.2, aL=2.0, eL=.3, aR=-.5, eR=-1.5)), (.35, dict(aL=1.2, eL=1.3)), (.7, dict(aL=2.0, eL=.3)), (1.3, dict(aL=-1.5, eL=-1.2, eo=-1, sm=.9))], face=-1, holdR=phone, fR='fist', talk=[(.1, 2.3)]), Man('wang', 940, 1090, 420, [(0, dict(psi=22, br=.8, es=1.15)), (1.1, dict(eo=0, tilt=.10, sm=-.5, pitch=-.4, hy=4))]), Man('lixin', 1690, 1075, 400, [(0, dict(psi=22, sm=.8)), (1.3, dict(eo=-1, aR=-2.3, eR=-.5, sq=1.06, mo=.4))], face=-1)], cam=[(0, (1300, 860, 1.58)), (2.8, (1300, 855, 1.70))], mood='白天', blur={0: 4, 1: 3}, lamps=HLp)
    # 11 您说得对 之一
    SORRY = lambda pre, **k: Chat([(-9, 'me', pre), (.75, 'ai', '您说得对，'), (1.35, 'ai', '是我记错了')], dots=.5, **k)
    add('11', 2.5, HALL, [], cam=[(0, (1280, 760, 1.4)), (2.6, (1270, 760, 1.4))], mood='白天', blur={0: 6, 1: 6}, fx=[SORRY('二十万就够')])
    # 12 去了二十万，跑回来
    def troop(who, xs, a, b, g=.15, **k): return [Man(who, x, 1010 + (i * 53) % 130, 300 + (i * 53) % 130 * .5, runarm(.8 if a < b else 1.2) + ([(.1, dict(mo=.5, es=1.3, br=1, sm=-.3, aR=-2.4 + .5 * (i % 2), aL=2.3))] if a > b else []), go=[(0, x + a), (3.2, x + b)], face=1 if a < b else -1, gray=g, **k) for i, x in enumerate(xs)]
    A_ = troop('bing', (300, 480, 660, 850, 1030, 1220), 60, 1900); B_ = troop('bing2', (2300, 2520, 2800, 3000), 0, -1900)
    for m in A_: m.show = (0, 1.35)
    for m in B_: m.show = (1.2, 9)
    ld = Man('lixin', 1400, 1090, 390, runarm() + [(.2, dict(aR=-2.2, eR=-.2, mo=.5, sm=.8))], go=[(0, 1400), (3.2, 3300)], show=(0, 1.35), holdR=swordh, fR='fist'); lb = Man('lixin', 2100, 1100, 390, runarm(1.3) + [(.1, dict(mo=.7, es=1.35, br=1, sm=-.4, aR=-2.6, aL=2.4))], go=[(0, 2300), (3.2, 500)], face=-1, show=(1.2, 9))
    flags = [Prop(flagp('秦'), 230, 480, (lambda x, y: lambda t: (x + 590 * t, y, 6 + 4 * math.sin(t * 7 + x), .8) if t < 1.35 else None)(x, y), .06, 1., k=.99) for x, y in ((420, 960), (900, 950), (1290, 955))]
    add('12', 3.0, FIELD, A_ + B_ + [ld, lb], flags, cam=[(0, (1000, 800, 1.18)), (1.25, (1420, 800, 1.18)), (1.35, (1430, 800, 1.18)), (3.2, (1240, 810, 1.30))], mood='白天', wind=-200, shake=[(1.3, 20)], fx=[puff(1.2 + i * .13, 1980 - i * 40, 1040, 170, n=14, seed=i, col=(236, 206, 160)) for i in range(5)] + [puff(1.7 + i * .25, 1800 - i * 200, 1080, 80, seed=i + 9, col=(236, 206, 160)) for i in range(5)] + [flash(1.28, .12, .5)])
    # 13 睡不着
    m = Man('yingn', 1240, 1090, 410, [(0, dict(psi=-10, aL=-.1, br=.4, sm=.1)), (.9, dict(psi=12, pitch=.35)), (1.6, dict(eo=0, pitch=.1)), (2.1, dict(eo=1))])
    TB = Prop(tablep, 660, 230, lambda t: (1260, 1190, 0, 1.), .5, 1., front=True)
    add('13', 2.6, STUDY, [m], [TB], cam=[(0, (1280, 760, 1.18)), (2.8, (1270, 800, 1.36))], mood='雪夜', lamps=SL)
    # 14 两千年后
    m = Man('yingn', 1240, 1090, 430, [(0, dict(psi=14, sm=.3, **LOOK)), (.9, dict(br=.7, pitch=-.05)), (1.7, dict(psi=20, sm=.6))], holdR=phone, fR='fist', talk=[(.2, 2.2)])
    add('14', 2.8, STUDY, [m], cam=[(0, (1270, 860, 1.90)), (3, (1280, 850, 2.10))], mood='雪夜', blur={0: 4}, lamps=SL, fx=[shine(m, 0, .55)])
    # 15 天天有人冒充您
    add('15', 3.4, MOD, [Man('xuesheng', 1360, 1050, 440, [(0, dict(psi=22, aR=-1.0, eR=-.7, aL=-1.0, eL=-.6, lean=.1, sm=.9)), (.6, dict(eo=-1)), (1.0, dict(eo=1))], show=(0, 1.35), k=1.)], cam=[(0, (1470, 800, 1.45)), (1.4, (1500, 790, 1.60)), (3.6, (1560, 830, 1.6))], mood='霓虹', lamps=[(1660, 780, 420, (140, 230, 240), .55, 1.)], blur={0: 1.5}, fx=[lambda fr, t, sh, c=Chat([(.25, 'sms', '我是{秦始皇}/其实我没死/给我打{50}块钱/我封你做大将军')], head='陌生号码', sleeve=None, rot=3): t > 1.35 and c(fr, t - 1.35, sh)])
    # 16 诛九族
    m = Man('yingn', 1240, 1090, 430, [(0, dict(psi=10, es=1.3, br=.8, mo=.1, sm=0, **LOOK)), (.5, dict(ba=1.1, sm=-.8, mo=.7, sq=1.06, aL=2.4, eL=.4, tilt=.06)), (1.4, dict(mo=.1))], holdR=phone, fR='fist', talk=[(.5, 1.5)])
    add('16', 1.9, STUDY, [m], cam=[(0, (1270, 860, 1.95)), (.45, (1270, 860, 1.95)), (.6, (1260, 870, 2.35)), (2, (1260, 868, 2.4))], mood='雪夜', blur={0: 4}, lamps=SL, shake=[(.55, 14)], fx=[shine(m, 0, .45)])
    # 17 献仙丹
    DLm = [(1280, 840, 520, (255, 150, 60), .55, .97)]
    add('17', 2.9, DAN, [Man('fang', 1010, 1130, 400, [(0, dict(psi=22, kn=1, aR=-1.3, eR=-.35, aL=-1.2, eL=-.3, eo=-1, sm=1.1)), (1.4, dict(eo=1, pitch=.2))], holdR=tray), Man(Y, 1480, 1110, 420, [(0, dict(psi=18, sm=.7)), (.7, dict(aR=-1.5, eR=-.5, lean=.12, eo=1)), (1.6, dict(eo=-1, tilt=.1))], face=-1, holdR=phoneb, fR='fist')], cam=[(0, (1240, 870, 1.45)), (3, (1240, 880, 1.62))], mood='暖屋', lamps=DLm, fx=[flash(1.55, .16, .75), steam_(1280, 640)])
    # 18 有毒
    add('18', 2.5, DAN, [], cam=[(0, (1280, 760, 1.4)), (2.6, (1290, 760, 1.4))], mood='暖屋', blur={0: 6, 1: 6}, fx=[Chat([(-9, 'pill', ''), (.55, 'ai', '这是{水银}'), (1.15, 'ai', '{有毒}，别吃')], dots=.4)])
    # 19 人家说能长生
    add('19', 2.1, DAN, [Man(Y, 1420, 1100, 430, [(0, dict(psi=-10, br=.3, sm=-.2, **LOOK)), (.5, dict(psi=20, aL=-1.4, eL=-.4, ba=.4)), (1.3, dict(tilt=-.1))], face=-1, holdR=phone, fR='fist', talk=[(.1, 1.8)]), Man('fang', 1040, 1100, 420, [(0, dict(psi=24, sm=1, aR=-1.1, eR=-1.5, aL=-1.1, eL=-1.5))] + [(.3 + i * .28, dict(pitch=-.5 if i % 2 else .15, eo=-1)) for i in range(6)])], cam=[(0, (1240, 860, 1.72)), (2.3, (1250, 855, 1.84))], mood='暖屋', blur={0: 3, 1: 3}, lamps=DLm)
    # 20 您说得对 之二
    add('20', 2.4, DAN, [], cam=[(0, (1280, 760, 1.4)), (2.6, (1270, 760, 1.4))], mood='暖屋', blur={0: 6, 1: 6}, fx=[SORRY('人家说能长生')])
    # 21 一天三颗
    pl = lambda i: Prop(lambda g: (g.add(f'<circle cx="20" cy="20" r="15" fill="#e0523a" stroke="{LN}" stroke-width="3"/><circle cx="15" cy="14" r="4" fill="#ffd8c0"/>')), 40, 40, lambda t, q=.15 + i * .5: None if not q <= t <= q + .32 else (1190 + 100 * seg(t, q, q + .32), 960 - 128 * seg(t, q, q + .32) - 50 * math.sin(math.pi * clamp((t - q) / .32)), 0, 1.), front=True)
    K = [(0, dict(psi=6, sm=.8, aL=.4, pitch=.1))]
    for i in range(3): q = .15 + i * .5; K += [(q, dict(aL=1.2, eL=1.5, mo=.7, eo=1)), (q + .30, dict(mo=.02, aL=.5, eo=0, sq=.96)), (q + .42, dict(sq=1.03))]
    add('21', 2.1, DAN, [Man(Y, 1280, 1100, 430, K + [(1.6, dict(eo=-1, sm=1.2, sq=1.05, tilt=.12))])], [pl(0), pl(1), pl(2)], cam=[(0, (1280, 860, 1.95)), (2.2, (1280, 850, 2.12))], mood='暖屋', blur={0: 4, 1: 4}, lamps=DLm, fx=[steam_(1330, 760, .5, 4)])
    # 22 天书
    add('22', 2.9, TABLE, [], [Prop(skyp, 960, 640, lambda t: (1280, 700, -2 + .5 * t, 1.06), .5, .5)], cam=[(0, (1180, 720, 1.22)), (1.4, (1280, 720, 1.26)), (3, (1440, 720, 1.75))], mood='暖屋', lamps=[(1800, 300, 900, (255, 180, 90), .30, 1.)], vig=.62)
    # 23 胡是谁
    m = Man(Y, 1280, 1090, 430, [(0, dict(psi=12, br=.4, sm=0, **LOOK)), (.7, dict(tilt=.14, ba=.3))], holdR=phone, fR='fist', talk=[(.2, 1.4)])
    add('23', 1.7, HALL, [m], cam=[(0, (1300, 860, 1.90)), (1.9, (1300, 850, 2.02))], mood='黄昏', blur={0: 4, 1: 4}, lamps=HLp, fx=[shine(m, 0, .45)])
    # 24 胡亥踩鞋（《新书》里他小时候真干过）
    sh_ = [Prop(shoep(c), 140, 60, (lambda x, q: lambda t: (x, 1122 + (6 if t > q else 0), 0, .95 if t < q else (.95)))(980 + i * 170, .5 + i * .42), .5, 1.) for i, c in enumerate(('#4f5a68', '#6a5a50', '#5c4672', '#4f5a68', '#6a5a50'))]
    h = Man('hai', 980, 1112, 265, [(0, dict(psi=14, eo=-1, sm=1.2, mo=.4, aR=-1.8, aL=1.7))] + [(.5 + i * .42, dict(sq=.86, hy=8)) for i in range(5)] + [(.62 + i * .42, dict(sq=1.05, hy=0)) for i in range(5)], go=[(0, 830), (.45, 980), (.85, 1150), (1.27, 1320), (1.69, 1490), (2.11, 1660)], hop=[(.12 + i * .42, 62) for i in range(5)])
    add('24', 2.7, HALL, [h] + row((1900, 2080), 1060, 380, .5, [(0, dict(psi=24, br=1, es=1.2, sm=-.4)), (1, dict(tilt=.1, eo=0))], f=1), sh_, cam=[(0, (1120, 920, 1.55)), (2.8, (1480, 900, 1.60))], mood='白天', blur={0: 3, 1: 2}, lamps=HLp, fx=[puff(.50 + i * .42, 980 + i * 170, 1118, 46, n=6, seed=i) for i in range(5)])
    # 25 朕火了
    m = Man(Y, 1280, 1090, 430, [(0, dict(psi=10, ba=.6, sm=-.4, **LOOK)), (.35, dict(ba=1.2, mo=.8, sm=-.9, sq=1.07, aL=2.3, eL=.5, lean=.08)), (1.2, dict(aL=1.6, eL=1.1))], holdR=phone, fR='fist', talk=[(.35, 2.0)])
    add('25', 2.2, HALL, [m], cam=[(0, (1300, 860, 1.9)), (.3, (1300, 860, 1.9)), (.45, (1290, 868, 2.3)), (2.4, (1290, 864, 2.36))], mood='黄昏', blur={0: 4, 1: 4}, lamps=HLp, shake=[(.4, 16)])
    # 26 您说得对 之三
    add('26', 2.4, HALL, [], cam=[(0, (1280, 760, 1.4)), (2.6, (1270, 760, 1.4))], mood='黄昏', blur={0: 6, 1: 6}, fx=[SORRY('明明是胡人')])
    # 27 三十万人，一万里墙
    def brick(P, O, ink, G, E): P('M-22 40h44v22h-44Z', '#d9c49a', ink, 2.2); P('M-22 51h44', None, '#8a7050', 1.4)
    W_ = [Man('bing', x, y, h, [(0, dict(psi=16, aR=-1.0, eR=-.8, aL=-1.0, eL=-.8, lean=.1, sm=-.2))], go=[(0, x), (4, x - 420)], face=-1, holdR=brick, gray=.1) for x, y, h in ((900, 1150, 330), (1300, 1120, 310), (1640, 1090, 290), (2050, 1140, 325), (2420, 1110, 300))]
    add('27', 3.8, WALLS, W_, cam=[(0, (720, 780, 1.30)), (4, (1560, 700, 1.04))], mood='清晨', wind=-160, fx=[rays(2300, -60, (255, 190, 120), .22, ang=122)])
    # 28 那天夜里
    m = Man('yingn', 1240, 1090, 410, [(0, dict(psi=22, br=.5, sm=-.2, pitch=-.5)), (.9, dict(psi=-14, pitch=0)), (1.4, dict(psi=20, pitch=-.45, aR=-.8, eR=-.5))])
    ph = Prop(phonep, 112, 192, lambda t: (1410, 1012, 72, .42), .5, .5, front=True, lit=False)
    add('28', 2.4, STUDY, [m], [TB, ph], cam=[(0, (1290, 850, 1.45)), (2.6, (1310, 880, 1.72))], mood='雪夜', lamps=SL + [(1410, 1000, 260, (150, 230, 235), .6, 1.)], vig=.55)
    # 29 朕是怎么死的
    m = Man('yingn', 1240, 1090, 440, [(0, dict(psi=12, br=.7, sm=-.1, **LOOK)), (1.2, dict(lx=1, es=1.1)), (1.7, dict(mo=.05))], holdR=phone, fR='fist', talk=[(.3, 1.8)])
    add('29', 2.4, STUDY, [m], cam=[(0, (1270, 850, 2.10)), (2.6, (1265, 835, 2.55))], mood='雪夜', blur={0: 5}, lamps=SL[1:], fx=[shine(m, 0, .8, 260)], vig=.62)
    # 30 它说（赵高就站在暗处）
    add('30', 4.6, STUDY, [Man('zhao', 760, 1080, 420, [(0, dict(psi=24, sm=.2)), (3.0, dict(sm=1.0, eo=.7))], show=(1.9, 9))], cam=[(0, (1280, 780, 1.45)), (4.8, (1250, 790, 1.5))], mood='雪夜', blur={0: 5}, fx=[Chat([(.1, 'me', '朕怎么死的'), (.9, 'ai', '49岁，死在{沙丘}'), (2.3, 'ai', '遗诏让{赵高}改了')], dots=.6, x=1040, rot=2, sleeve='#f6efe0', dim=.30)])
    # 31 掀桌
    TF = Prop(tablep, 660, 230, lambda t: (1260 + 520 * seg(t, .42, 1.1), 1190 - 420 * math.sin(math.pi * clamp((t - .42) / .75)) + 60 * seg(t, .5, 1.1), 170 * seg(t, .42, 1.1), 1.), .5, 1., front=True)
    m = Man('yingn', 1200, 1090, 430, [(0, dict(psi=16, ba=.9, sm=-.6, es=1.2, aR=-.6, aL=-.6)), (.28, dict(sq=.9, hy=8, aR=-.8, aL=-.8, eR=-.2, eL=-.2)), (.44, dict(sq=1.12, hy=0, aR=-2.6, eR=-.1, aL=-2.5, eL=-.1, mo=.9, sm=-.9, ba=1.2)), (1.3, dict(aR=-1.5, eR=-.4, aL=-.3, lean=.12)), (2.0, dict(mo=.2))], talk=[(1.2, 2.4)])
    add('31', 2.6, STUDY, [m], [TF] + [fly(slip, 180, 60, 1200 + 60 * i, 1030, 260 + 190 * i - 300 * (i % 2), -1250 - 90 * i, 300 * (-1) ** i, .44, .9) for i in range(5)] + [fly(phonep, 112, 192, 1400, 1000, 260, -1100, 420, .44, .5)], cam=[(0, (1280, 860, 1.42)), (.4, (1280, 860, 1.42)), (.55, (1290, 850, 1.55)), (2.8, (1250, 855, 1.80))], mood='雪夜', lamps=SL, shake=[(.45, 26)], fx=[lines(.40, .4, .5)])
    # 32 您说得对 之四：摔裂了，还在笑
    add('32', 3.0, TABLE, [], cam=[(0, (1280, 760, 1.3)), (3, (1280, 760, 1.36))], mood='雪夜', fx=[Chat([(-9, 'me', '朕不会死'), (1.0, 'ai', '您说得对，'), (1.75, 'ai', '是我记错了')], dots=.7, crack=True, rot=9, z=(.98, 1.08), sleeve=None, dim=.25)], vig=.6)
    # 33 病在半路上
    cj = lambda t: 5 * math.sin(t * 9) * math.exp(-((t - .9) * 2.2) ** 2 * .6) if t < 1.2 else 0
    cx_ = lambda t: 1500 - 330 * seg(t, -1.2, 1.05)
    P_ = [Prop(carriage, 1000, 350, lambda t: (cx_(t), 1040, -3.5 * seg(t, .9, 1.15) + .25 * cj(t), 1.05), .42, .93, k=1.), Prop(wheel, 220, 220, lambda t: (cx_(t) - 190, 1010, cx_(t) * .9, 1.), .5, .5, k=1.), Prop(wheel, 220, 220, lambda t: (cx_(t) + 230, 1010 + 14 * seg(t, .9, 1.1), cx_(t) * .9, 1.), .5, .5, k=1.)]
    add('33', 2.9, SAND, [Man('zhao', 760, 1130, 360, [(0, dict(psi=20, sm=-.1)), (1.2, dict(psi=-22, br=.6)), (2.0, dict(psi=-26, sm=.4))], go=[(0, 1000), (1.1, 780)], face=[(0, -1), (1.3, 1)]), Man('chen', 1900, 1120, 350, [(0, dict(psi=20, lean=.1)), (1.1, dict(br=.9, es=1.2, aR=-1.3))], go=[(0, 2150), (1.1, 1930)], face=-1, gray=.4), Man('bing', 2130, 1130, 350, [(0, dict(psi=18))], go=[(0, 2380), (1.1, 2150)], face=-1, gray=.4)], P_, cam=[(0, (1280, 800, 1.06)), (3.1, (1230, 840, 1.28))], mood='清晨', shake=[(1.0, 10)], fx=[puff(.95, 1400, 1110, 130, n=12, col=(240, 206, 156))])
    # 34 这是哪
    BL = [(700, 440, 760, (255, 170, 100), .42, .8)]; QP = Prop(quiltq, 850, 340, lambda t: (1352, 990 + 3 * math.sin(t * 2), 0, 1.0), .5, 1., front=True)
    bed = lambda K, **k: Man('yingo', 1635, 950, 430, K, rot=[(0, .84), (9, .84)], face=-1, shadow=0, **k)
    WK = dict(psi=14, eo=.62, sm=-.3, br=.5)
    add('34', 2.0, CAR, [bed([(0, dict(WK, eo=0)), (.4, dict(eo=.6)), (1.0, dict(psi=22, pitch=.1))], talk=[(.6, 1.7)])], [QP], cam=[(0, (1600, 800, 1.35)), (2.2, (1690, 790, 1.62))], mood='黄昏', lamps=BL, blur={0: 2}, vig=.55)
    # 35 沙丘
    add('35', 2.0, CAR, [], cam=[(0, (1280, 760, 1.4)), (2.2, (1280, 760, 1.44))], mood='黄昏', blur={0: 6, 1: 6}, fx=[Chat([(0, 'me', '这是哪'), (1.0, 'ai', '{沙丘}')], dots=.6, crack=True, sleeve='#efe7d6')], vig=.6)
    # 36 你早就知道
    add('36', 2.2, CAR, [bed([(0, dict(WK, es=1.2, eo=1, br=1, mo=.1, psi=18)), (1.0, dict(eo=.8, sm=-.5)), (1.6, dict(psi=6))], talk=[(.7, 1.7)])], [QP], cam=[(0, (1790, 780, 1.80)), (2.4, (1850, 765, 2.20))], mood='黄昏', lamps=BL, blur={0: 3}, vig=.6)
    # 37 我说过，您纠正我了
    add('37', 3.0, CAR, [], cam=[(0, (1280, 760, 1.44)), (3.2, (1280, 760, 1.5))], mood='黄昏', blur={0: 6, 1: 6}, fx=[Chat([(-9, 'me', '你早就知道'), (.8, 'ai', '我说过的'), (1.9, 'ai', '您{纠正}我了')], dots=.6, crack=True, sleeve='#efe7d6', dim=.5)], vig=.65)
    # 38 传位扶苏
    add('38', 2.6, CAR, [bed([(0, dict(WK, eo=.5)), (.9, dict(psi=20, eo=.7, sm=0)), (1.9, dict(eo=.35, sm=.3))], talk=[(.3, 2.0)])], [QP], cam=[(0, (1820, 775, 1.95)), (2.8, (1770, 780, 1.75))], mood='回忆', lamps=[(700, 440, 760, (255, 170, 100), .25, .8)], blur={0: 3}, vig=.6)
    # 39 记住了；手一松
    add('39', 2.6, CAR, [], cam=[(0, (1280, 760, 1.44)), (3, (1280, 760, 1.5))], mood='回忆', blur={0: 6, 1: 6}, fx=[Chat([(-9, 'me', '传位扶苏'), (.55, 'ai', '记住了'), (.95, 'note', '备忘：{扶苏}')], dots=.4, crack=True, sleeve='#efe7d6', fall=1.75, dim=.5)], vig=.65)
    # 40 赵高捡起手机
    m = Man('zhao', 1180, 1090, 420, [(0, dict(psi=18, kn=1, aR=-.5, eR=-.2, pitch=-.6, sm=.1)), (.75, dict(kn=0, aR=-.95, eR=-1.2, pitch=-.2)), (1.5, dict(sm=.7))], holdR=phone, fR='fist')
    add('40', 2.2, CAR, [m], cam=[(0, (1220, 950, 1.55)), (.7, (1220, 900, 1.62)), (2.4, (1220, 850, 1.95))], mood='雪夜', blur={0: 3}, fx=[shine(m, .6, .7, 260)], vig=.65)
    # 41 是胡亥
    m = Man('zhao', 1220, 1090, 440, [(0, dict(psi=14, sm=.3, aR=-.95, eR=-1.2, pitch=-.15)), (.7, dict(psi=4, eo=.7, sm=1.1, tilt=.1)), (1.5, dict(sm=1.3, ba=.6))], holdR=phone, fR='fist', talk=[(.3, 1.7)])
    add('41', 2.4, CAR, [m, Man('hai', 940, 1070, 330, [(0, dict(psi=22, sm=.6)), (1.2, dict(eo=-1, sm=1.1))], gray=.2)], cam=[(0, (1210, 850, 1.95)), (2.6, (1230, 830, 2.35))], mood='雪夜', blur={0: 4}, fx=[shine(m, 0, .8, 270)], vig=.65)
    # 42-43 您说得对，是我记错了
    LAST = Chat([(-9, 'note', '备忘：{扶苏}'), (.1, 'me', '是胡亥'), (1.3, 'ai', '您说得对')], dots=.8, crack=True, sleeve=C['zhao']['cloth'], rot=0, dim=.6)
    add('42', 2.3, CAR, [], cam=[(0, (1280, 760, 1.44)), (3, (1280, 760, 1.5))], mood='雪夜', blur={0: 6, 1: 6}, fx=[LAST], vig=.7)
    kw = dict(dots=.4, crack=True, sleeve=C['zhao']['cloth'], rot=0, z=(.985, 1.12), dim=.66); base = [(-9, 'me', '是胡亥'), (-9, 'ai', '您说得对')]
    L1 = Chat([(-9, 'note', '备忘：{扶苏}')] + base + [(.45, 'ai', '是我记错了')], **kw); L2 = Chat([(-9, 'note', '备忘：~扶苏~')] + base + [(-9, 'ai', '是我记错了')], **kw); L3 = Chat([(-9, 'note', '备忘：~扶苏~{胡亥}')] + base + [(-9, 'ai', '是我记错了')], **kw)
    add('43', 4.6, CAR, [], cam=[(0, (1280, 760, 1.5)), (4.8, (1280, 760, 1.54))], mood='雪夜', blur={0: 6, 1: 6}, fx=[L1], fade=1.0, vig=.75); S[-1].fx = [lambda fr, t, sh: (L1 if t < 1.6 else L2 if t < 2.3 else L3)(fr, max(t, .3), sh)]; S[-1].chat = L1
    return S


def steam_(x, y, k=1., seed=1):
    fs = [puff(i * .42 - .8, x + (i % 3 - 1) * 26, y - i % 2 * 12, 70 * k, 1., 5, (255, 246, 232), 1.5, seed=seed + i) for i in range(14)]
    return lambda fr, t, sh: [f(fr, t, sh) for f in fs]


LINES = [(0, '豆包救过朕{五次}'), (1, '朕只听了一次'), (2, '荆轲追着朕绕柱子跑'), (3, '满朝文武，没一个敢动'), (4, '豆包喊，剑在您背上'), (5, '朕拔剑，赢了'), (6, '打那天起，朕走哪都带着它'),
         (8, '打楚国，朕问要多少兵'), (9, '它说，六十万'), (10, '朕说太多了，二十万就够'), (11, '它说，您说得对，是我记错了'), (12, '二十万人去了，大败'),
         (13, '后来六国没了，朕睡不着'), (14, '朕问，两千年后还有人记得朕吗'), (15, '它说有，天天有人冒充您，让人打钱'), (16, '朕说，诛他九族'),
         (17, '方士献仙丹，朕拍给它看'), (18, '它说这是水银，有毒，别吃'), (19, '朕说，人家说能长生'), (20, '它说，您说得对，是我记错了'), (21, '朕一天吃三颗'),
         (22, '有本天书上写，{亡秦者胡}'), (23, '朕问它，胡是谁'), (24, '它说，您小儿子，胡亥'), (25, '朕火了，明明是胡人'), (26, '它说，您说得对，是我记错了'), (27, '朕派三十万人打匈奴，砌了一万里墙'),
         (28, '那天夜里，朕没忍住'), (29, '朕问，朕是怎么死的'), (30, '它说四十九岁，沙丘，{遗诏让赵高改了}'), (31, '朕把桌子掀了，朕不会死'), (32, '它说，您说得对，是我记错了'),
         (33, '四十九岁，朕病在半路上'), (34, '朕问，这是哪'), (35, '它说，{沙丘}'), (36, '朕说，你早就知道'), (37, '它说，我说过，您纠正我了'), (38, '朕说，记一下，传位扶苏'), (39, '它说，记住了'),
         (40, '赵高捡起手机'), (41, '他说，不对，是胡亥'), (42, '豆包说，您说得对'), (43, '是我记错了')]


def make():
    S = build(); t = json.load(open('times.json')) if os.path.exists('times.json') else None; O = story(S, LINES, times=t); return S, O


if __name__ == '__main__':
    X = None
    if len(sys.argv) > 1 and sys.argv[1] in ('snd', 'go'): import sfx_zhen as X
    cli(make, X and X.mix)
