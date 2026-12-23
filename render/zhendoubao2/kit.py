# -*- coding: utf-8 -*-
"""场景零件。都画在 2560×1440 的场景坐标里，g 是 ink.Ink。颜色按白天画，夜里、黄昏交给 yt.MOOD 去调。
线用褐黑色、有粗细；大面积有渐变和笔触；零件自己带雪/带光，别拿纯色方块凑数。"""
import math, numpy as np
from ink import cr, mix, brush, pth, smoothnoise
LN = '#3a2c2e'


def R(seed): return np.random.RandomState(seed)
def box(x0, y0, x1, y1): return np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], float)
def grad(g, y0, y1, *c): return g.lg([(i / (len(c) - 1), q) for i, q in enumerate(c)], 0, y0, 0, y1)
def gradx(g, x0, x1, *c): return g.lg([(i / (len(c) - 1), q) for i, q in enumerate(c)], x0, 0, x1, 0)
def text(g, x, y, s, size, col, fam='Noto Serif CJK SC', w=900, sp=0, vert=False, op=1, rot=0):
    if vert:
        for i, ch in enumerate(s): g.add(f'<text x="{x}" y="{y + i * (size + sp)}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{col}" text-anchor="middle" opacity="{op}">{ch}</text>')
    else: g.add(f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{col}" text-anchor="middle" letter-spacing="{sp}" opacity="{op}" transform="rotate({rot} {x} {y})">{s}</text>')


# ------------------------------------------------ 天和远处
def sky(g, *c, y1=1000): g.fill(box(-50, -50, 2610, 1490), grad(g, 0, y1, *(c or ('#8fb7cf', '#c9dde2', '#f3ead9'))))


def clouds(g, seed, y, n=7, col='#ffffff', op=.5, sc=1.):
    r = R(seed)
    for _ in range(n):
        x, q = r.uniform(-100, 2660), r.uniform(-70, 70)
        for _ in range(7): a, b = r.uniform(120, 300) * sc, r.uniform(14, 40) * sc; u, v = x + r.uniform(-190, 190) * sc, y + q + r.uniform(-22, 22) * sc; t = np.linspace(0, 6.28, 24); g.fill(np.stack([u + a * np.cos(t), v + b * np.sin(t)], 1), col, op * r.uniform(.25, .6), 16)


def moon(g, x, y, r=70, col='#fff6da'):
    t = np.linspace(0, 6.28, 50); C = np.stack([np.cos(t), np.sin(t)], 1); g.fill([x, y] + C * r * 2.6, col, .22, 40); g.fill([x, y] + C * r * 1.35, col, .35, 14); g.fill([x, y] + C * r, col); [g.fill([x + a * r, y + b * r] + C * r * c, '#e8d9b4', .5, 2) for a, b, c in ((-.3, -.2, .22), (.25, .3, .28), (.35, -.35, .13), (-.2, .45, .12))]


def stars(g, seed=1, n=120, ymax=620):
    r = R(seed); t = np.linspace(0, 6.28, 8)
    for _ in range(n): q = r.uniform(.8, 2.6); g.fill(np.stack([r.uniform(0, 2560) + q * np.cos(t), r.uniform(0, ymax) + q * np.sin(t)], 1), '#fffbe8', r.uniform(.4, 1))


def ridge(g, seed, y, amp, rock='#6f8799', snow='#eef4f6', lit='#ffffff', shade='#b3c7d6', fog=None, peaks=6):
    """雪山：一座座峰，左明右暗，山脊往下甩雪沟"""
    r = R(seed); X = np.sort(r.uniform(-100, 2660, peaks)); P = []
    for i, x in enumerate(np.linspace(-150, 2710, peaks)):
        P.append((x + r.uniform(-120, 120), y - amp * r.uniform(.45, 1.), r.uniform(260, 460)))
    for px, py, w in sorted(P, key=lambda q: q[1]):
        def side(d):
            n = 22; t = np.linspace(0, 1, n); xs = px + d * w * (t ** 1.08) * 1.25; ys = py + (y + 160 - py) * t; j = np.cumsum(r.normal(0, 1, n)); j -= np.linspace(j[0], j[-1], n); return np.stack([xs + j * 7, ys + r.normal(0, 5, n)], 1)
        A, B = side(-1), side(1); mid = np.stack([px + np.cumsum(r.normal(0, 9, 22)) - 5, np.linspace(py, y + 160, 22)], 1); mid[0] = A[0] = B[0] = (px, py); g.fill(np.vstack([A, mid[::-1]]), grad(g, py, y + 100, lit, snow, mix(snow, shade, .6))); g.fill(np.vstack([B, mid[::-1]]), grad(g, py, y + 100, mix(shade, snow, .35), shade, mix(shade, rock, .4)))
        for k in range(16):  # 露出来的岩石，一条条
            d = r.choice([-1, 1]); u = r.uniform(.12, .85); q0 = np.array([px + d * w * u * r.uniform(.15, .95), py + (y + 160 - py) * u]); L = r.uniform(40, 150) * (1 - u * .4); n = 9; t = np.linspace(0, 1, n)[:, None]; Q = q0 + np.array([d * .45, 1.]) * L * t + np.cumsum(r.normal(0, 3, (n, 2)), 0); g.ln(Q, r.uniform(5, 17), rock, r.uniform(.35, .8), .3, .6, .6)
        g.ln(A, 3, mix(rock, LN, .3), .55, .05, .5); g.ln(B, 3, mix(rock, LN, .3), .6, .05, .5)
    if fog: g.fill(box(-50, y - amp * .25, 2610, y + 220), g.lg([(0, fog, 0), (.7, fog, .85), (1, fog, 1)], 0, y - amp * .25, 0, y + 150))


def treeline(g, seed, y, h, col='#54707a', snow='#dfeaee', n=60, op=1.):
    """远处一排松树尖"""
    r = R(seed)
    for x in np.sort(r.uniform(-40, 2600, n)):
        q = h * r.uniform(.55, 1.1); w = q * .24; P = [(x, y - q)]; k = 6
        for i in range(1, k + 1): u = i / k; P += [(x + w * u, y - q + q * u), (x + w * u * .62, y - q + q * u - q * .02)]
        L = [(2 * x - a, b) for a, b in P[1:]][::-1]; g.fill(np.array(P + [(x + w, y + 30), (x - w, y + 30)] + L), mix(col, snow, r.uniform(0, .25)), op); g.ln([(x, y - q), (x - w * .35, y - q * .62), (x - w * .55, y - q * .3)], 5, snow, .55 * op)


# ------------------------------------------------ 树、石、地
def pine(g, x, y, h, seed=1, col='#2f5a55', dark='#1d3b3d', snow='#f4f8f8', trunk='#5b4238', lean=0., load=1.):
    """压着雪的松树，一层层枝条往下垂"""
    r = R(seed); W_ = h * .30; T = lambda u: np.array([x + lean * h * (1 - u) ** 1.0 * 1., y - h * (1 - u)])
    g.shp(np.array([T(.55) + [-h * .016, 0], T(.55) + [h * .016, 0], [x + h * .030, y + 4], [x - h * .030, y + 4]]), gradx(g, x - h * .03, x + h * .03, mix(trunk, '#ffffff', .18), trunk, dark), 2.4, LN)
    n = 8
    for i in range(n - 1, -1, -1):
        u = .06 + .80 * (i + 1) / n; c = T(u); w = W_ * (.16 + .84 * (i + 1) / n) * r.uniform(.92, 1.08); t_ = h * .165 * (.7 + .5 * i / n); tip = T(u) - [0, t_]; m = 9; E = []
        for q in np.linspace(-1, 1, m): E.append([c[0] + w * q + r.normal(0, w * .03), c[1] + t_ * (.10 + .30 * abs(q) ** 1.4) + r.uniform(0, t_ * .06)])
        O = [tip]
        for a, b in zip(E[:-1], E[1:]): O += [a, [(a[0] + b[0]) / 2 + r.normal(0, 3), (a[1] + b[1]) / 2 - t_ * r.uniform(.14, .26)]]
        O += [E[-1]]; P = cr([(p[0], p[1], 1) for p in O], 8, True); g.fill(P + [0, t_ * .16], dark, .55, 3); g.shp(P, gradx(g, c[0] - w, c[0] + w, mix(col, '#9cc7b0', .28), col, dark), 2.2, mix(dark, LN, .5))
        for _ in range(int(20 + 26 * i / n)):  # 松针
            q = r.uniform(-.95, .95); s0 = np.array([c[0] + w * q * .9, c[1] + t_ * (-.42 + .55 * abs(q)) + r.uniform(0, t_ * .3)]); d = np.array([q * .9 + r.normal(0, .15), .75]); g.ln([s0, s0 + d * r.uniform(10, 24) * h / 700], 2.1, mix(col, '#a9d3b7', r.uniform(0, .5)) if q < .2 else dark, .65)
        if load:  # 雪：压在枝条上沿，边上往下坠
            S = [tip + [0, -t_ * .02]]; k = r.uniform(.72, .96)
            up = [[c[0] + w * q * k, c[1] + t_ * (-.95 + 1.18 * abs(q) ** .8) * 1. + t_ * .02] for q in np.linspace(-1, 1, 13)]; lo = [[p[0], p[1] + t_ * load * (.10 + .20 * r.uniform(0, 1) * (1 - abs(q) ** 3)) + 3] for p, q in zip(up, np.linspace(-1, 1, 13))]; Q = cr([tuple(p) for p in up] + [tuple(p) for p in lo[::-1]], 7, True); g.fill(Q, grad(g, tip[1], c[1] + t_ * .3, '#ffffff', snow, '#c3d6e2')); g.ln(cr([tuple(p) for p in lo], 7), 3, '#9db7c9', .55, .2, .2)


def trunk(g, x, w, seed=1, y0=-40, y1=1500, col='#4d3c3a', snow=True):
    """贴着镜头的大树干"""
    r = R(seed); n = 26; y = np.linspace(y0, y1, n); a = np.cumsum(r.normal(0, 4, n)); L = np.stack([x - w / 2 + a - w * .18 * (np.linspace(0, 1, n) ** 5), y], 1); Q = np.stack([x + w / 2 + a + r.normal(0, 3, n) + w * .22 * (np.linspace(0, 1, n) ** 5), y], 1); P = np.vstack([L, Q[::-1]]); g.shp(P, gradx(g, x - w / 2, x + w / 2, mix(col, '#c9b8a8', .25), col, mix(col, '#100c14', .55)), 4, LN)
    for _ in range(34): u = r.uniform(.04, .96); yy = r.uniform(y0, y1); m = 8; g.ln(np.stack([x - w / 2 + w * u + np.interp(yy, y, a) + np.cumsum(r.normal(0, 2, m)), yy + np.linspace(0, r.uniform(60, 190), m)], 1), r.uniform(3, 8), mix(col, '#0c0a10', .6), .55)
    if snow: q = np.linspace(0, 1, 30); X = np.interp(q, np.linspace(0, 1, n), L[:, 0]); g.fill(np.vstack([np.stack([X - 4, y0 + (y1 - y0) * q], 1), np.stack([X + 14 + 12 * np.sin(q * 40) + r.uniform(0, 8, 30), y0 + (y1 - y0) * q], 1)[::-1]]), '#f2f7f9', .92)


def ground(g, y, seed=1, top='#eef4f7', bot='#c5d6e3', wave=14, lit='#ffffff', shade='#a9c0d3', y1=1500, n=26):
    """雪地：一道道起伏，近处笔触大"""
    r = R(seed); x = np.linspace(-60, 2620, 60); e = y + wave * np.interp(x, np.linspace(-60, 2620, 12), r.normal(0, 1, 12)); g.fill(np.vstack([np.stack([x, e], 1), [[2620, y1], [-60, y1]]]), grad(g, y, y1, top, mix(top, bot, .5), bot)); g.ln(np.stack([x, e], 1), 3, shade, .5)
    for i in range(n):
        u = r.uniform(0, 1) ** 1.6; yy = y + 24 + (y1 - y - 60) * u; w = r.uniform(120, 420) * (.5 + 1.3 * u); x0 = r.uniform(-100, 2500); m = 14; t = np.linspace(0, 1, m); h = (8 + 26 * u) * r.uniform(.6, 1.2); up = np.stack([x0 + w * t, yy - h * np.sin(np.pi * t) ** 1.3 + r.normal(0, 1.2, m)], 1); lo = np.stack([x0 + w * t, yy + h * .35 * np.sin(np.pi * t)], 1); g.fill(np.vstack([up, lo[::-1]]), shade if i % 2 else lit, .30 if i % 2 else .75, 3); i % 2 == 0 and g.ln(lo, 2 + 3 * u, shade, .5)
    for _ in range(90): a, b = r.uniform(0, 2560), r.uniform(y + 20, y1); q = r.uniform(1, 3.2); t = np.linspace(0, 6.28, 7); g.fill(np.stack([a + q * np.cos(t), b + q * .7 * np.sin(t)], 1), '#ffffff', .9)


def rock(g, x, y, w, h, seed=1, col='#77828a', snow=True):
    r = R(seed); t = np.linspace(np.pi, 0, 9); P = [(x + w / 2 * np.cos(a) * r.uniform(.88, 1.06), y - h * np.sin(a) ** .8 * r.uniform(.85, 1.05), 1) for a in t]; Q = np.vstack([cr(P, 8), [[x + w / 2, y + 6], [x - w / 2, y + 6]]]); g.shp(Q, gradx(g, x - w / 2, x + w / 2, mix(col, '#ffffff', .3), col, mix(col, '#1c1c2c', .4)), 2.6, LN, lambda: [g.ln([(x + r.uniform(-.3, .4) * w, y - h * r.uniform(.3, .8)), (x + r.uniform(-.3, .4) * w, y - h * r.uniform(.0, .3))], 5, mix(col, '#1c1c2c', .5), .5) for _ in range(5)])
    if snow: up = np.array([[p[0], p[1]] for p in P])[1:-1]; lo = up + [0, 1] * np.array([[h * r.uniform(.12, .30)] for _ in up]); g.fill(cr([tuple(p) for p in np.vstack([up - [0, 5], lo[::-1]])], 6, True), '#fbfdfd'); g.ln(cr([tuple(p) for p in lo], 6), 2.4, '#a9c0d3', .7)


def steps(g, x0, x1, y0, y1, n=5, col='#a9adb0', spread=60, snow=True, seed=3):
    """正面石阶，越近越宽"""
    r = R(seed)
    for i in range(n):
        a, b = i / n, (i + 1) / n; ya = y0 + (y1 - y0) * a ** 1.15; yb = y0 + (y1 - y0) * b ** 1.15; d0 = spread * a; d1 = spread * b; tr = ya + (yb - ya) * .52; g.shp(np.array([[x0 - d0, ya], [x1 + d0, ya], [x1 + d1, tr], [x0 - d1, tr]]), mix(col, '#ffffff', .38), 2, LN); g.shp(box(x0 - d1, tr, x1 + d1, yb), grad(g, tr, yb, mix(col, '#4a4a5a', .15), mix(col, '#4a4a5a', .45)), 2.2, LN)
        for _ in range(7): xx = r.uniform(x0 - d1, x1 + d1); g.ln([(xx, tr), (xx + r.uniform(-3, 3), yb)], 2.2, LN, .45)
        if snow:
            m = 24; X = np.linspace(x0 - d0, x1 + d0, m); g.fill(np.vstack([np.stack([X, np.full(m, ya - 2)], 1), np.stack([np.linspace(x0 - d1, x1 + d1, m), tr + r.uniform(0, 9, m)], 1)[::-1]]), '#f6fafb', .95)


def prints(g, P, s=26, col='#8ea9c0', k0=.55, step=1., seed=4, deep='#6f8cab', wid=.42):
    """一串脚印：P 是路径点(远→近)，远处小近处大"""
    r = R(seed); Q = cr([tuple(p) for p in P], 6); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; y0, y1 = Q[:, 1].min(), Q[:, 1].max(); d = 0.; j = 0; out = []
    while d < L[-1]:
        i = min(len(Q) - 2, np.searchsorted(L, d)); p = Q[i]; v = Q[i + 1] - Q[i]; v = v / (np.linalg.norm(v) + 1e-6); u = (p[1] - y0) / max(1, y1 - y0); q = s * (k0 + (1 - k0) * u); n = np.array([-v[1], v[0]]) * q * .62 * (1 if j % 2 else -1); n[1] *= .5; c = p + n; an = math.atan2(v[1] * 1.0, v[0]); t = np.linspace(0, 6.28, 20); E = np.stack([q * np.cos(t), q * wid * np.sin(t)], 1)
        E = E @ np.array([[math.cos(an), math.sin(an)], [-math.sin(an), math.cos(an)]]); E[:, 1] = E[:, 1] * .62 if abs(math.sin(an)) > .5 else E[:, 1]; g.fill(c + E * 1.22 + [0, 2.], '#ffffff', .9, 1.5); g.fill(c + E, deep, .95); g.fill(c + E * .74 + [q * .07, q * .10], col, .9, 1); out.append((c[0], c[1])); d += q * 2.05 * step; j += 1
    return out


# ------------------------------------------------ 古风屋子
def tile_roof(g, x0, x1, y0, y1, over=70, up=46, col='#56707c', snow=.75, seed=2, ridge_h=26):
    """瓦顶：y0 屋脊 y1 檐口，两角上翘；snow 盖雪多少(0~1)"""
    r = R(seed); m = 46; t = np.linspace(0, 1, m); cur = lambda u: up * (np.abs(2 * u - 1) ** 4); eX = x0 - over + (x1 - x0 + 2 * over) * t; eY = y1 - cur(t); rX = x0 + over * .5 + (x1 - x0 - over) * t; rY = np.full(m, y0) - up * .35 * (np.abs(2 * t - 1) ** 5)
    B = np.vstack([np.stack([rX, rY], 1), np.stack([eX, eY], 1)[::-1]]); g.shp(B, grad(g, y0, y1, mix(col, '#223040', .25), col, mix(col, '#c9dadb', .22)), 3, LN); n = int((x1 - x0 + 2 * over) / 30)
    for i in range(n + 1):  # 瓦垄
        u = i / n; a = np.array([np.interp(u, t, rX), np.interp(u, t, rY)]); b = np.array([np.interp(u, t, eX), np.interp(u, t, eY)]); c = (a + b) / 2 + [0, (y1 - y0) * .07]; q = np.linspace(0, 1, 12)[:, None]; C = a * (1 - q) ** 2 + 2 * c * q * (1 - q) + b * q * q; g.ln(C + [3, 0], 8, mix(col, '#141c28', .55), .8, 0, 0); g.ln(C, 7, mix(col, '#d9e6e6', .24), .95, 0, 0)
        w = 9.5; e = np.linspace(0, 6.28, 14); g.shp(np.stack([b[0] + w * np.cos(e), b[1] + w * np.sin(e)], 1), mix(col, '#d9e6e6', .15), 1.6, LN)
    g.ln(np.stack([eX, eY + 12], 1), 7, mix(col, '#141c28', .5), .9, 0, 0)
    if snow:  # 雪：从屋脊往下铺，下沿一坨坨
        k = snow; lo = []; xs = np.linspace(0, 1, 40)
        for u in xs: a = np.array([np.interp(u, t, rX), np.interp(u, t, rY)]); b = np.array([np.interp(u, t, eX), np.interp(u, t, eY)]); lo.append(a + (b - a) * clip(k + r.normal(0, .07) + .06 * math.sin(u * 50), .1, 1.02))
        P = np.vstack([np.stack([rX, rY - 10], 1), cr([tuple(p) for p in lo[::-1]], 9)]); g.fill(P, grad(g, y0, y1, '#ffffff', '#f3f8fa', '#d3e1ea')); g.ln(cr([tuple(p) for p in lo], 9), 5, '#a5bdd0', .8, .05, .05)
        for i in range(n): u = (i + .5) / n; a = np.array([np.interp(u, t, rX), np.interp(u, t, rY)]); b = np.array([np.interp(u, t, eX), np.interp(u, t, eY)]); g.ln([a + (b - a) * .15, a + (b - a) * (k - .12)], 5, '#c6d7e3', .45)
    g.shp(np.vstack([np.stack([rX, rY - ridge_h], 1), np.stack([rX, rY + 8], 1)[::-1]]), grad(g, y0 - ridge_h, y0 + 8, mix(col, '#d9e6e6', .2), mix(col, '#141c28', .3)), 2.6, LN)
    if snow: X = np.linspace(rX[0] - 6, rX[-1] + 6, 30); g.fill(np.vstack([np.stack([X, np.interp(X, rX, rY) - ridge_h - 12 - r.uniform(0, 6, 30)], 1), np.stack([X, np.interp(X, rX, rY) - ridge_h + 5 + r.uniform(0, 7, 30)], 1)[::-1]]), '#ffffff')
    for s, x in ((-1, rX[0]), (1, rX[-1])): g.shp(cr([(x, y0 - ridge_h - 4, 1), (x + s * 26, y0 - ridge_h - 34), (x + s * 40, y0 - ridge_h - 66), (x + s * 14, y0 - ridge_h - 46), (x - s * 14, y0 - ridge_h - 10, 1)], 5, True), mix(col, '#223040', .2), 2.4, LN)


def clip(v, a, b): return max(a, min(b, v))


def pillar(g, x, y0, y1, w=52, col='#a8402f'):
    g.shp(box(x - w / 2, y0, x + w / 2, y1), gradx(g, x - w / 2, x + w / 2, mix(col, '#ffd9b0', .35), col, mix(col, '#1a0c18', .5)), 2.8, LN); [g.ln([(x + d * w, y0 + 10), (x + d * w + 2, y1 - 10)], 2.4, mix(col, '#1a0c18', .5), .4) for d in (-.12, .1, .24)]; g.shp(box(x - w * .72, y1 - 26, x + w * .72, y1 + 6), gradx(g, x - w, x + w, '#d5d4cd', '#a3a5a6', '#5d626c'), 2.6, LN); g.fill(box(x - w * .72, y1 - 32, x + w * .72, y1 - 22), '#ffffff', .95)


def beam(g, x0, x1, y0, y1, col='#3f6f74', acc='#d9a24a', red='#a8402f'):
    """彩画梁枋"""
    g.shp(box(x0, y0, x1, y1), grad(g, y0, y1, mix(col, '#d9e6e6', .25), col, mix(col, '#101820', .4)), 2.8, LN); h = y1 - y0; n = max(2, int((x1 - x0) / 190)); w = (x1 - x0) / n
    for i in range(n):
        c = x0 + w * (i + .5); P = np.array([[c - w * .40, y0 + h / 2], [c - w * .30, y0 + h * .2], [c + w * .30, y0 + h * .2], [c + w * .40, y0 + h / 2], [c + w * .30, y0 + h * .8], [c - w * .30, y0 + h * .8]]); g.shp(P, mix(red, '#ffb27a', .10), 1.8, acc); t = np.linspace(0, 6.28, 20); g.shp(np.stack([c + h * .22 * np.cos(t), y0 + h / 2 + h * .22 * np.sin(t)], 1), acc, 1.6, LN); [g.ln(cr([(c + s * h * .4, y0 + h * .5), (c + s * h * .8, y0 + h * .3), (c + s * h * 1.1, y0 + h * .55), (c + s * h * .85, y0 + h * .68)], 4), 3, acc, .9) for s in (-1, 1)]
    g.ln([(x0, y0 + 5), (x1, y0 + 5)], 3, acc, .9, 0, 0); g.ln([(x0, y1 - 5), (x1, y1 - 5)], 3, acc, .7, 0, 0)


def plaque(g, x, y, w, h, s, bg='#1f3f45', fg='#eccb7a'):
    g.fill(box(x - w / 2 - 6, y - h / 2 + 10, x + w / 2 + 6, y + h / 2 + 18), '#120c14', .35, 8); g.shp(box(x - w / 2 - 14, y - h / 2 - 14, x + w / 2 + 14, y + h / 2 + 14), grad(g, y - h / 2, y + h / 2, '#e0b76a', '#a8743a'), 3, LN); g.shp(box(x - w / 2, y - h / 2, x + w / 2, y + h / 2), grad(g, y - h / 2, y + h / 2, mix(bg, '#ffffff', .1), bg), 2, LN); z = min(h * .74, w / len(s) * .82); text(g, x + 3, y + z * .36 + 3, s, z, '#0c1418', sp=w / len(s) - z); text(g, x, y + z * .36, s, z, fg, sp=w / len(s) - z)
    r = R(3); X = np.linspace(x - w / 2 - 18, x + w / 2 + 18, 24); g.fill(np.vstack([np.stack([X, y - h / 2 - 28 - r.uniform(0, 6, 24)], 1), np.stack([X, y - h / 2 - 12 + r.uniform(0, 9, 24)], 1)[::-1]]), '#ffffff')


def leaf_door(g, x0, x1, y0, y1, col='#8a3a2c', stud='#e0b25a', side=1):
    """带门钉的大门扇；side 门环在哪边"""
    g.shp(box(x0, y0, x1, y1), gradx(g, x0, x1, mix(col, '#ffcaa0', .16), col, mix(col, '#1a0c18', .28)), 3, LN); r = R(int(x0)); [g.ln([(x0 + (x1 - x0) * u, y0 + 4), (x0 + (x1 - x0) * u + r.uniform(-2, 2), y1 - 4)], 3, mix(col, '#1a0c18', .55), .7) for u in (.2, .4, .6, .8)]; t = np.linspace(0, 6.28, 16)
    for j in range(6):
        for i in range(4): cx = x0 + (x1 - x0) * (i + .5) / 4.; cy = y0 + (y1 - y0) * (j + .6) / 6.4; g.shp(np.stack([cx + 8.5 * np.cos(t), cy + 8.5 * np.sin(t)], 1), g.rg([(0, '#fff0c0'), (.6, stud), (1, '#8a5a24')], cx - 2, cy - 3, 10), 1.6, LN)
    cx = x1 - 26 if side > 0 else x0 + 26; cy = y0 + (y1 - y0) * .56; g.shp(np.stack([cx + 17 * np.cos(t), cy + 17 * np.sin(t)], 1), stud, 2.2, LN); q = np.linspace(.2, 2.94, 16); g.ln(np.stack([cx + 17 * np.cos(q), cy + 8 + 26 * np.sin(q)], 1), 5, '#8a5a24', 1, 0, 0)


def lantern(g, x, y, r=34, col='#e0523a', s='', rope=60):
    g.ln([(x, y - r - rope), (x, y - r)], 3, LN, 1, 0, 0); t = np.linspace(0, 6.28, 40); g.fill(np.stack([x + r * 2.3 * np.cos(t), y + r * 2.1 * np.sin(t)], 1), '#ffb45a', .30, 18); P = np.stack([x + r * 1.14 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .8, y + r * np.sin(t)], 1); g.shp(P, g.rg([(0, '#fff2b8'), (.45, '#ffb347'), (1, col)], x, y + r * .15, r * 1.25), 2.6, LN); [g.ln(np.stack([x + r * 1.1 * k * np.cos(np.linspace(-1.4, 1.4, 12)), y + r * .97 * np.sin(np.linspace(-1.4, 1.4, 12))], 1), 2, '#a8402f', .7) for k in (-.72, -.35, 0, .35, .72)]
    for d in (-1, 1): g.shp(box(x - r * .55, y + d * r - 6, x + r * .55, y + d * r + 6), '#c9963e', 2, LN)
    [g.ln([(x + i * 5, y + r + 6), (x + i * 5.5, y + r + 40 + (i % 2) * 5)], 2.6, '#c9402f') for i in (-2, -1, 0, 1, 2)]; s and text(g, x, y + r * .33, s, r * .9, '#7a2418')
    g.fill(cr([(x - r * .55, y - r - 6), (x, y - r - 17), (x + r * .55, y - r - 6)], 4), '#ffffff')


def brick_wall(g, x0, x1, y0, y1, seed=4, col='#a7a49c', cap='#56707c', snow=True, plaster=None, bh=40):
    """石头院墙，一块块不一样大；上面压瓦"""
    r = R(seed); g.shp(box(x0, y0, x1, y1), mix(col, LN, .55), 3, LN); y = y0 + 4
    while y < y1 - 6:
        h = min(bh * r.uniform(.8, 1.2), y1 - y - 3); x = x0 + 3 - r.uniform(0, 40)
        while x < x1 - 3:
            w = r.uniform(62, 132); a, b = max(x0 + 3, x), min(x1 - 3, x + w - 5)
            if b - a > 10: c = mix(col, r.choice(['#d9c9ac', '#8fa3a8', '#c4b8a4', '#7f8b93']), r.uniform(.1, .6)); P = cr([(a + 5, y + r.uniform(0, 3)), (b - 5, y + r.uniform(0, 3)), (b, y + h * .5), (b - 5, y + h - 5), (a + 5, y + h - 5), (a, y + h * .5)], 6, True); g.shp(P, grad(g, y, y + h, mix(c, '#ffffff', .22), c, mix(c, '#30303c', .28)), 1.8, LN); r.rand() < .5 and g.ln([(a + 12, y + h * r.uniform(.3, .7)), (a + 12 + (b - a) * r.uniform(.2, .5), y + h * r.uniform(.3, .7))], 2, mix(c, '#30303c', .5), .5)
            x += w
        y += h
    if cap:
        n = int((x1 - x0) / 34); g.shp(np.array([[x0 - 8, y0 + 8], [x1 + 8, y0 + 8], [x1, y0 - 34], [x0, y0 - 34]]), grad(g, y0 - 34, y0 + 8, mix(cap, '#d9e6e6', .2), cap), 2.6, LN); t = np.linspace(0, 6.28, 14)
        for i in range(n + 1): xx = x0 + (x1 - x0) * i / n; g.ln([(xx, y0 - 32), (xx, y0 + 6)], 7, mix(cap, '#d9e6e6', .22), 1, 0, 0); g.shp(np.stack([xx + 8.5 * np.cos(t), y0 + 8 + 8.5 * np.sin(t)], 1), mix(cap, '#d9e6e6', .15), 1.6, LN)
    if snow: m = max(8, int((x1 - x0) / 36)); X = np.linspace(x0 - 12, x1 + 12, m); up = np.stack([X, y0 - 50 - r.uniform(0, 14, m)], 1); lo = np.stack([X, y0 - 22 + r.uniform(0, 20, m)], 1); g.fill(np.vstack([cr([tuple(p) for p in up], 9), cr([tuple(p) for p in lo[::-1]], 9)]), grad(g, y0 - 60, y0, '#ffffff', '#dfeaf1')); g.ln(cr([tuple(p) for p in lo], 9), 3.4, '#a5bdd0', .8)


def lattice(g, x0, x1, y0, y1, lit='#ffd88a', wood='#7a4a30', n=4, m=5):
    """窗格，里面透光"""
    g.shp(box(x0, y0, x1, y1), g.rg([(0, '#fff3c4'), (.7, lit), (1, mix(lit, '#c9742f', .5))], (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, y1 - y0) * .7), 5, wood); [g.ln([(x0 + (x1 - x0) * i / n, y0), (x0 + (x1 - x0) * i / n, y1)], 6, wood, 1, 0, 0) for i in range(n + 1)]; [g.ln([(x0, y0 + (y1 - y0) * i / m), (x1, y0 + (y1 - y0) * i / m)], 5 if i in (0, m) else 4, wood, 1, 0, 0) for i in range(m + 1)]; g.shp(np.vstack([box(x0 - 8, y0 - 8, x1 + 8, y1 + 8), box(x0, y0, x1, y1)[[0, 3, 2, 1]]])[:4], 'none', 5, LN)


def planks(g, x0, x1, y0, y1, n=10, col='#8a5d3e', seed=2, vert=True, lw=2.4):
    """木板墙 / 木地板"""
    r = R(seed)
    for i in range(n):
        a, b = i / n, (i + 1) / n; P = box(x0 + (x1 - x0) * a, y0, x0 + (x1 - x0) * b, y1) if vert else box(x0, y0 + (y1 - y0) * a, x1, y0 + (y1 - y0) * b); c = mix(col, r.choice(['#d9a873', '#4a2f2a', '#b98a5c']), r.uniform(.05, .3)); g.shp(P, gradx(g, P[0, 0], P[1, 0], mix(c, '#ffe2b0', .14), c, mix(c, '#1a0c18', .2)) if vert else grad(g, P[0, 1], P[2, 1], mix(c, '#ffe2b0', .16), c), lw, LN)
        for _ in range(4):
            if vert: xx = r.uniform(P[0, 0] + 6, P[1, 0] - 6); yy = r.uniform(y0, y1 - 100); g.ln(np.stack([xx + np.cumsum(r.normal(0, 1, 8)), np.linspace(yy, yy + r.uniform(80, 240), 8)], 1), 2, mix(c, '#1a0c18', .5), .45)
            else: xx = r.uniform(x0, x1 - 200); yy = r.uniform(P[0, 1] + 4, P[2, 1] - 4); g.ln(np.stack([np.linspace(xx, xx + r.uniform(120, 380), 8), yy + np.cumsum(r.normal(0, .8, 8))], 1), 2, mix(c, '#1a0c18', .5), .45)


def stove(g, x, y, w=420, h=230):
    """土灶，灶膛里有火，锅冒气"""
    g.shp(cr([(x - w / 2, y, 1), (x - w / 2 + 14, y - h, 1), (x + w / 2 - 14, y - h, 1), (x + w / 2, y, 1)], 9, True), grad(g, y - h, y, '#d8b48a', '#b3835c', '#7d5540'), 3, LN); t = np.linspace(np.pi, 0, 24); ox = x - w * .12; P = np.vstack([np.stack([ox + 66 * np.cos(t), y - 60 - 74 * np.sin(t)], 1), [[ox + 66, y - 4], [ox - 66, y - 4]]]); g.shp(P, g.rg([(0, '#fff3b0'), (.35, '#ffb03a'), (.75, '#d9481f'), (1, '#4a1a18')], ox, y - 30, 96), 5, '#4a2a24'); r = R(5)
    for i in range(7): a = ox - 46 + i * 15; q = r.uniform(44, 86); g.fill(cr([(a - 13, y - 8), (a - 8, y - q * .5), (a + r.uniform(-6, 6), y - q, 1), (a + 9, y - q * .45), (a + 13, y - 8)], 4, True), r.choice(['#ffe27a', '#ffb23a', '#ff7a2a']), .85)
    [g.shp(box(ox - 60 + i * 9, y - 20 - (i % 2) * 6, ox + 30 + i * 9, y - 8 - (i % 2) * 6), '#5a3a2c', 2, LN) for i in range(3)]; g.shp(cr([(x - w * .36, y - h - 4, 1), (x - w * .30, y - h + 24), (x + w * .30, y - h + 24), (x + w * .36, y - h - 4, 1)], 6, True), '#3a3a42', 3, LN); u = np.linspace(0, 6.28, 40); g.shp(np.stack([x + w * .36 * np.cos(u), y - h - 6 + 20 * np.sin(u)], 1), '#f3e6c4', 3, LN); [g.fill(np.stack([x + d + 26 * np.cos(u), y - h - 10 + 9 * np.sin(u)], 1), '#fffaf0') for d in (-90, -30, 34, 92)]


def shelf(g, x0, x1, y, seed=1, n=6, wood='#7a4a30'):
    """搁板和坛坛罐罐"""
    r = R(seed); g.shp(box(x0, y, x1, y + 18), grad(g, y, y + 18, mix(wood, '#ffe2b0', .2), wood), 2.6, LN)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; w = r.uniform(24, 40); h = r.uniform(50, 96); c = r.choice(['#c9885a', '#5f7f86', '#d9c39a', '#8a4a3a', '#6f8a6a']); g.shp(cr([(x - w * .5, y, 1), (x - w * 1.0, y - h * .5), (x - w * .5, y - h * .9), (x - w * .5, y - h, 1), (x + w * .5, y - h, 1), (x + w * .5, y - h * .9), (x + w * 1.0, y - h * .5), (x + w * .5, y, 1)], 5, True), gradx(g, x - w, x + w, mix(c, '#ffffff', .35), c, mix(c, '#1a0c18', .4)), 2.4, LN); g.shp(box(x - w * .55, y - h - 9, x + w * .55, y - h + 3), '#b4472f' if i % 2 else '#d9c39a', 2, LN)


def goods(g, x0, x1, y, seed=1, n=9, wood='#a8743a'):
    """超市货架：盒子、瓶子、袋子挨着摆"""
    r = R(seed); g.shp(box(x0, y, x1, y + 16), grad(g, y, y + 16, mix(wood, '#ffe2b0', .3), wood), 2.4, LN); w = (x1 - x0) / n
    for i in range(n):
        a = x0 + w * (i + .5); h = r.uniform(58, 96); q = w * r.uniform(.34, .44); c = r.choice(['#d9644a', '#4f8fa0', '#e0b03c', '#6fa06a', '#f3ead4', '#b06a8a']); k = r.randint(3)
        if k == 0: g.shp(box(a - q, y - h, a + q, y), gradx(g, a - q, a + q, mix(c, '#ffffff', .25), c, mix(c, '#1a0c18', .25)), 2.2, LN); g.fill(box(a - q * .7, y - h * .7, a + q * .7, y - h * .38), '#fffaf0', .9)
        elif k == 1: g.shp(cr([(a - q * .7, y, 1), (a - q * .7, y - h * .6), (a - q * .28, y - h * .8), (a - q * .28, y - h, 1), (a + q * .28, y - h, 1), (a + q * .28, y - h * .8), (a + q * .7, y - h * .6), (a + q * .7, y, 1)], 4, True), gradx(g, a - q, a + q, mix(c, '#ffffff', .4), c, mix(c, '#1a0c18', .3)), 2.2, LN); g.fill(box(a - q * .66, y - h * .46, a + q * .66, y - h * .2), '#fffaf0', .85)
        else: g.shp(cr([(a - q, y, 1), (a - q * .86, y - h * .5), (a - q, y - h, 1), (a + q, y - h, 1), (a + q * .86, y - h * .5), (a + q, y, 1)], 5, True), c, 2.2, LN); g.ln([(a - q, y - h + 9), (a + q, y - h + 9)], 2, LN, .5); t = np.linspace(0, 6.28, 14); g.fill(np.stack([a + q * .5 * np.cos(t), y - h * .45 + q * .5 * np.sin(t)], 1), '#fffaf0', .9)


# ------------------------------------------------ 现代场景
def city(g, seed, y, h, col='#5a6f8a', win='#ffe2a0', n=26, lit=.4, op=1.):
    """远处楼群，窗户有亮有灭"""
    r = R(seed); x = -60
    while x < 2620:
        w = r.uniform(70, 170); q = h * r.uniform(.4, 1.); c = mix(col, '#c3d0da', r.uniform(0, .3)); g.shp(box(x, y - q, x + w, y + 40), gradx(g, x, x + w, mix(c, '#ffffff', .14), c, mix(c, '#141826', .25)), 1.8, mix(col, LN, .5), lop=.7); m = max(2, int(w / 24))
        for j in range(int(q / 30)):
            for i in range(m):
                if r.rand() < .82: g.fill(box(x + w * (i + .22) / m, y - q + 14 + j * 30, x + w * (i + .78) / m, y - q + 30 + j * 30), win if r.rand() < lit else mix(c, '#141826', .4), op)
        r.rand() < .3 and g.ln([(x + w * .5, y - q), (x + w * .5, y - q - 60)], 4, c, 1, 0, 0); x += w + r.uniform(-6, 26)


def room(g, wall='#e6cfa8', floor='#b98a5c', hy=930, seed=1, base='#8a5d3e', tile=False):
    """一间屋：墙、踢脚线、地板。hy 是墙地交线"""
    g.fill(box(-50, -50, 2610, hy), grad(g, 0, hy, mix(wall, '#ffffff', .12), wall, mix(wall, '#7a5a4a', .16))); r = R(seed)
    for _ in range(40): x, y = r.uniform(0, 2560), r.uniform(0, hy); g.ln(np.stack([np.linspace(x, x + r.uniform(90, 320), 8), y + np.cumsum(r.normal(0, 2, 8))], 1), r.uniform(8, 26), r.choice(['#ffffff', mix(wall, '#7a5a4a', .5)]), .07)
    g.fill(box(-50, hy, 2610, 1490), grad(g, hy, 1440, mix(floor, '#2a1a20', .22), floor, mix(floor, '#ffe2b0', .12))); c = 1280
    for i in range(-16, 17): g.ln([(c + i * 120, hy), (c + i * 250, 1500)], 2.6, mix(floor, '#1a0c18', .5), .55, 0, 0)
    y = hy; d = 26
    while y < 1450:
        if tile: g.ln([(-50, y), (2610, y)], 2.6, mix(floor, '#1a0c18', .5), .5, 0, 0)
        else: [g.ln([(x, y), (x + r.uniform(60, 180), y)], 2.4, mix(floor, '#1a0c18', .5), .5, 0, 0) for x in r.uniform(0, 2560, 7)]
        y += d; d *= 1.33
    g.shp(box(-50, hy - 26, 2610, hy + 4), grad(g, hy - 26, hy + 4, mix(base, '#ffe2b0', .25), base), 2.4, LN)


def window(g, x0, x1, y0, y1, view=None, frame='#f2ead8', cur='#c9654a'):
    """现代窗：view(g) 画窗外；cur 窗帘颜色，None 不要"""
    g.shp(box(x0 - 18, y0 - 18, x1 + 18, y1 + 18), frame, 3, LN); P = box(x0, y0, x1, y1); g.clip(P); (view or (lambda q: q.fill(P, grad(q, y0, y1, '#8fc0dc', '#e6f0ea'))))(g); g.end(); g.shp(P, 'none', 3, LN); m = (x0 + x1) / 2; g.shp(box(m - 8, y0, m + 8, y1), frame, 2, LN); g.fill(np.array([[x0 + 30, y0], [x0 + 120, y0], [x0 + 20, y1], [x0 - 70, y1]]), '#ffffff', .0); g.shp(box(x0 - 34, y1 + 16, x1 + 34, y1 + 40), mix(frame, '#c9a87a', .25), 2.6, LN)
    if cur:
        g.ln([(x0 - 70, y0 - 40), (x1 + 70, y0 - 40)], 9, '#8a5d3e', 1, 0, 0)
        for s, a, b in ((-1, x0 - 60, x0 + (x1 - x0) * .16), (1, x1 - (x1 - x0) * .16, x1 + 60)): X = np.linspace(a, b, 9); g.shp(np.vstack([np.stack([X, np.full(9, y0 - 38)], 1), np.stack([X[::-1] + 8 * np.sin(np.arange(9) * 2), y1 + 70 + 8 * np.cos(np.arange(9) * 3)], 1)]), gradx(g, a, b, mix(cur, '#ffffff', .2), cur, mix(cur, '#1a0c18', .2)), 2.6, LN); [g.ln([(x, y0 - 34), (x + 5, y1 + 64)], 4, mix(cur, '#1a0c18', .45), .5) for x in X[1:-1]]


def desk(g, x0, x1, y, h=210, col='#b07a4a', legs=True):
    g.shp(box(x0, y, x1, y + 30), grad(g, y, y + 30, mix(col, '#ffe2b0', .35), col), 3, LN); [g.shp(box(a, y + 30, a + 34, y + h), gradx(g, a, a + 34, col, mix(col, '#1a0c18', .4)), 2.6, LN) for a in (x0 + 24, x1 - 58)] if legs else g.shp(box(x0 + 14, y + 30, x1 - 14, y + h), grad(g, y + 30, y + h, mix(col, '#1a0c18', .15), mix(col, '#1a0c18', .4)), 2.6, LN)


def monitor(g, x, y, w=220, h=140, scr='#bfe3ee'):
    g.shp(box(x - 14, y - 34, x + 14, y - 4), '#4a4a55', 2, LN); g.shp(box(x - 50, y - 8, x + 50, y), '#5a5a66', 2, LN); g.shp(box(x - w / 2, y - 34 - h, x + w / 2, y - 30), '#33333d', 3, LN); g.fill(box(x - w / 2 + 10, y - 24 - h, x + w / 2 - 10, y - 42), grad(g, y - h, y - 40, '#ffffff', scr))


def door(g, x0, x1, y0, y1, col='#9a6a48', num='', knob=1):
    """公寓门"""
    g.shp(box(x0 - 20, y0 - 20, x1 + 20, y1), mix(col, '#ffe2b0', .3), 3, LN); g.shp(box(x0, y0, x1, y1), gradx(g, x0, x1, mix(col, '#ffe2b0', .16), col, mix(col, '#1a0c18', .25)), 3, LN); w, h = x1 - x0, y1 - y0; [g.shp(box(x0 + w * .16, y0 + h * a, x1 - w * .16, y0 + h * b), mix(col, '#1a0c18', .10), 2.6, mix(col, '#1a0c18', .6)) for a, b in ((.16, .46), (.56, .90))]; t = np.linspace(0, 6.28, 20); cx = x1 - 28 if knob > 0 else x0 + 28; g.shp(np.stack([cx + 12 * np.cos(t), y0 + h * .53 + 12 * np.sin(t)], 1), g.rg([(0, '#fff3c0'), (1, '#b98a3a')], cx - 3, y0 + h * .53 - 4, 14), 2, LN); num and text(g, (x0 + x1) / 2, y0 + h * .115, num, 44, '#f3dfa4', 'Noto Sans CJK SC')


def road(g, y0, y1, col='#5d6470', seed=1):
    """马路和路沿"""
    g.shp(box(-60, y0, 2620, y0 + 34), grad(g, y0, y0 + 34, '#d9d6cc', '#9a9a9a'), 2.6, LN); [g.ln([(x, y0 + 4), (x, y0 + 32)], 2.4, LN, .6, 0, 0) for x in range(-40, 2620, 150)]; g.fill(box(-60, y0 + 34, 2620, y1), grad(g, y0, y1, mix(col, '#1a1a28', .2), col)); r = R(seed); [g.fill(box(x, (y0 + y1) / 2 + 20, x + 170, (y0 + y1) / 2 + 40), '#f3e6c4', .85) for x in range(-100, 2620, 330)]; [g.ln([(x, y), (x + r.uniform(40, 200), y)], r.uniform(3, 9), '#ffffff', .06) for x, y in zip(r.uniform(0, 2560, 60), r.uniform(y0 + 40, y1, 60))]


def shop(g, x0, x1, y0, y1, name='小卖部', col='#d96a4a', wall='#f0dcb8', lit='#ffeeb8', seed=1, stock=goods):
    """临街小店：招牌、雨棚、亮着的橱窗"""
    g.shp(box(x0, y0, x1, y1), grad(g, y0, y1, mix(wall, '#ffffff', .2), wall, mix(wall, '#7a5a4a', .2)), 3, LN); w = x1 - x0; sy = y0 + (y1 - y0) * .10; g.shp(box(x0 + w * .06, sy, x1 - w * .06, sy + 96), grad(g, sy, sy + 96, mix(col, '#ffffff', .12), col), 3, LN); text(g, (x0 + x1) / 2, sy + 72, name, 66, '#fff6dc', 'Noto Sans CJK SC', 900, 14); ay = sy + 110; n = 10; g.shp(box(x0 + w * .10, ay + 40, x0 + w * .60, y1 - 90), g.rg([(0, '#fffbe0'), (1, lit)], x0 + w * .35, (ay + y1) / 2, w * .5), 4, LN); [stock(g, x0 + w * .12, x0 + w * .58, ay + 40 + (y1 - ay - 130) * u, seed + i, 8, '#a8743a') for i, u in enumerate((.42, .80))]; g.shp(box(x0 + w * .66, ay + 40, x0 + w * .90, y1), g.rg([(0, '#fffbe0'), (1, mix(lit, '#c98a4a', .3))], x0 + w * .78, (ay + y1) / 2, w * .4), 4, LN)
    for i in range(n): a = x0 + w * .04 + w * .92 * i / n; b = x0 + w * .04 + w * .92 * (i + 1) / n; g.shp(cr([(a + 8, ay, 1), (b + 0, ay, 1), (b, ay + 66, 1), ((a + b) / 2, ay + 84), (a, ay + 66, 1)], 6, True), col if i % 2 else '#fff3dc', 2.4, LN)


def lamp_post(g, x, y, h=620, side=1):
    g.shp(box(x - 8, y - h, x + 8, y), gradx(g, x - 8, x + 8, '#7a828c', '#3a3f4a'), 2.4, LN); g.ln(cr([(x, y - h + 6), (x + side * 40, y - h - 34), (x + side * 110, y - h - 30)], 5), 13, '#4a505c', 1, 0, 0); g.shp(cr([(x + side * 80, y - h - 26, 1), (x + side * 96, y - h - 52), (x + side * 150, y - h - 48), (x + side * 160, y - h - 22, 1)], 5, True), '#4a505c', 2.4, LN); t = np.linspace(0, 6.28, 20); g.fill(np.stack([x + side * 120 + 34 * np.cos(t), y - h - 20 + 11 * np.sin(t)], 1), '#fff3c0'); g.fill(np.stack([x + side * 120 + 120 * np.cos(t), y - h + 10 + 90 * np.sin(t)], 1), '#ffdf90', .3, 22)
