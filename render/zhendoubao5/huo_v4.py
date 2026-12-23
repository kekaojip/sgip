# -*- coding: utf-8 -*-
"""炭笔火柴人：蛋形脸、毛边粗线、长条身、细胳膊细腿。坐标：脚底 0，向上为负；脸心 HY，脸半径约 41"""
import math, zlib, numpy as np, cv2, subprocess
K = '#0c0b0c'; HY = -196.; U = 1.62; CW, CH, FX, FY = 760, 640, 380, 560
sm_ = lambda P, n=60, closed=False: _cr(np.asarray(P, float), n, closed)
def _cr(P, n, closed):
    m = len(P); t = np.linspace(0, m if closed else m - 1, n, endpoint=not closed); i = np.floor(t).astype(int); u = (t - i)[:, None]; g = (lambda k: P[(i + k) % m]) if closed else (lambda k: P[np.clip(i + k, 0, m - 1)]); a, b, c, d = g(-1), g(0), g(1), g(2); return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)
def nz(n, k, sd, closed=False):
    r = np.random.RandomState(sd); m = max(3, k); v = r.uniform(-1, 1, m); x = np.linspace(0, m, n, endpoint=False) if closed else np.linspace(0, m - 1, n); i = x.astype(int); u = x - i; u = u * u * (3 - 2 * u); return v[i % m] * (1 - u) + v[(i + 1) % m] * u
def res(P, step=2.2, closed=False):
    P = np.asarray(P, float); Q = np.vstack([P, P[:1]]) if closed else P; d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(6, int(d[-1] / step)); s = np.linspace(0, d[-1], n, endpoint=not closed); return np.stack([np.interp(s, d, Q[:, k]) for k in (0, 1)], 1)
def pth(P, z=True): return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in P) + ('Z' if z else '')
sd_ = lambda s: zlib.crc32(s.encode()) % 100000


class Pen:
    def __init__(s, key): s.o = []; s.d = []; s.key = key; s.n = 0
    def sd(s): s.n += 1; return sd_(f'{s.key}{s.n}')
    def grad(s, a, b, box, kind='l', m=None):
        i = f'g{len(s.d)}'; st = f'<stop offset="0" stop-color="{a}"/>' + (f'<stop offset=".62" stop-color="{m}"/>' if m else '') + f'<stop offset="1" stop-color="{b}"/>'
        s.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{box[0]}" y1="{box[1]}" x2="{box[2]}" y2="{box[3]}">{st}</linearGradient>' if kind == 'l' else f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{box[0]}" cy="{box[1]}" r="{box[2]}">{st}</radialGradient>'); return f'url(#{i})'
    def line(s, P, w, c=K, wob=.7, t0=.55, t1=.55, op=1, seed=None, dry=.22):
        """毛边笔触：粗细会变，边缘发毛"""
        q = seed or s.sd(); P = res(P); n = len(P); T = np.gradient(P, axis=0); T /= np.maximum(1e-6, np.hypot(*T.T))[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); P = P + N * (nz(n, n // 9 + 3, q) * wob)[:, None]; u = np.linspace(0, 1, n); tp = np.minimum(1, t0 + (1 - t0) * np.minimum(1, u * 6)) * np.minimum(1, t1 + (1 - t1) * np.minimum(1, (1 - u) * 6)); a = w / 2 * tp * (1 + dry * nz(n, n // 6 + 3, q + 1)) + .16 * nz(n, n // 2 + 3, q + 2) * min(1.4, w / 4); b = w / 2 * tp * (1 + dry * nz(n, n // 7 + 3, q + 3)) + .16 * nz(n, n // 2 + 3, q + 4) * min(1.4, w / 4)
        cap = lambda p, r, th: [p + r * np.array([math.cos(th + h), math.sin(th + h)]) for h in np.linspace(-1.2, 1.2, 5)]; th0 = math.atan2(-T[0, 1], -T[0, 0]); th1 = math.atan2(T[-1, 1], T[-1, 0])
        L = np.vstack([P + N * a[:, None], cap(P[-1], (a[-1] + b[-1]) / 2, th1)[::-1], (P - N * b[:, None])[::-1], cap(P[0], (a[0] + b[0]) / 2, th0)[::-1]]); s.o.append(f'<path d="{pth(L)}" fill="{c}" opacity="{op}"/>')
    def blob(s, P, f, w=0, c=K, wob=.8, op=1):
        """闭合形：填色 + 毛边描线（线头不对齐，像一笔绕回来）"""
        q = s.sd(); P = res(P, closed=True); n = len(P); T = np.roll(P, -1, 0) - np.roll(P, 1, 0); T /= np.maximum(1e-6, np.hypot(*T.T))[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); P = P + N * (nz(n, max(4, n // 10), q, True) * wob)[:, None]; s.o.append(f'<path d="{pth(P)}" fill="{f}" opacity="{op}"/>')
        if w: k = q % n; Q = np.roll(P, -k, 0); s.line(np.vstack([Q, Q[:max(3, n // 14)] + .5]), w, c, wob=.25, t0=.5, t1=.4, seed=q + 9)
    def raw(s, t): s.o.append(t)


def el(x, y, a, b, n=30, a0=0): t = np.linspace(0, 2 * math.pi, n, endpoint=False) + a0; return np.stack([x + a * np.cos(t), y + b * np.sin(t)], 1)
def mixc(a, b, t): h = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float); v = h(a) * (1 - t) + h(b) * t; return '#%02x%02x%02x' % tuple(int(round(q)) for q in np.clip(v, 0, 255))


# 人：c 衣服 h 头发 t 点缀 hat 帽子 tall 袍子长短
WHO = dict(
    ying=dict(c='#2b2a2f', h='#2a2829', t='#8c1f1b', hat='mian', beard='king', robe=1, belt='#a8812f'), yingn=dict(c='#a9a294', h='#2f2c2c', t='#7a221d', hat='bun', beard='king', robe=1, belt='#7a221d'),
    yingo=dict(c='#9b9486', h='#85827e', t='#6c2420', hat='bun', beard='old', robe=1, belt='#6c2420'), jing=dict(c='#5a6540', h='#2b2725', t='#9b937c', hat='wild', beard='', robe=.55, belt='#3a2c22'),
    wang=dict(c='#5d5148', h='#c9c5bc', t='#8b2a22', hat='helm', beard='white', robe=.6, belt='#2b2420', arm=1), lixin=dict(c='#6d4a33', h='#2b2725', t='#8b2a22', hat='helm', beard='', robe=.6, belt='#2b2420', arm=1),
    bing=dict(c='#54504b', h='#2b2725', t='#6e2a24', hat='helm', beard='', robe=.5, belt='#2b2420', arm=1), bing2=dict(c='#6a5a48', h='#2b2725', t='#8d8672', hat='wild', beard='', robe=.5, belt='#2b2420', arm=1),
    fang=dict(c='#3f6660', h='#3d3a3a', t='#c0a35a', hat='tall', beard='goat', robe=1, belt='#27413d'), zhao=dict(c='#54406a', h='#2a2829', t='#2c2038', hat='guan', beard='', robe=1, belt='#2c2038', sly=1),
    chen=dict(c='#4d565c', h='#2f2d2e', t='#25292c', hat='guan', beard='', robe=1, belt='#25292c'), chen2=dict(c='#6b6156', h='#8b877f', t='#332e29', hat='guan', beard='white', robe=1, belt='#332e29'),
    hai=dict(c='#b3642c', h='#2b2523', t='#7d2a1c', hat='twin', beard='', robe=.7, belt='#7d2a1c'), xuesheng=dict(c='#3f6f94', h='#33302f', t='#24425a', hat='boy', beard='', robe=.0, belt=None))

WHO['yingb'] = dict(WHO['ying'], sword=1)


def hair_back(g, c, k):
    h = c['h']; t = c['hat']
    if t in ('wild', 'boy'): return
    if t == 'bun' or t == 'king': g.blob(sm_([(-13 - 3 * k, -52), (-3 - 3 * k, -66), (10 - 3 * k, -62), (14 - 3 * k, -48), (0, -42)], 40, True), h, 5)
    if t == 'twin': [g.blob(el(q * 27 - 4 * k, -45, 14, 13), h, 5) for q in (-1, 1)]; [g.line([(q * 20 - 4 * k, -38), (q * 30 - 4 * k, -34)], 4, c['t']) for q in (-1, 1)]


def scallop(cx, cy, R, a0, a1, n, d, sd):
    r = np.random.RandomState(sd); A = np.linspace(a0, a1, n + 1); P = []
    for i in range(n):
        for u in np.linspace(0, 1, 7)[:-1]: th = A[i] + (A[i + 1] - A[i]) * u; q = R + d * math.sin(math.pi * u) * r.uniform(.7, 1.3); P.append((cx + q * math.cos(th), cy + q * 1.05 * math.sin(th)))
    P.append((cx + R * math.cos(a1), cy + R * 1.05 * math.sin(a1))); return P


def hair_front(g, c, k, who):
    h, t = c['h'], c['hat']; x = 7 * k; D = mixc(h, '#ffffff', .22)
    if t in ('wild', 'boy'):
        O = scallop(0, -4, 44, math.pi * .93, math.pi * 2.07, 9 if t == 'wild' else 8, 7 if t == 'wild' else 5, sd_(who)); I = [(36 + x * .3, -4), (30 + x, -15), (22 + x, -9), (13 + x, -21), (3 + x, -12), (-7 + x, -22), (-17 + x, -11), (-26 + x * .6, -17), (-36 + x * .2, -2)]; g.blob(np.array(O + I), h, 6, wob=.6)
    else:   # 往后梳，露额头
        O = [(43 * math.cos(a), -2 + 47 * math.sin(a)) for a in np.linspace(math.pi * .97, math.pi * 2.03, 20)]; I = [(37 + x * .2, 0), (32 + x * .5, -14), (20 + x, -25), (2 + x, -29), (-17 + x, -25), (-31 + x * .5, -14), (-37 + x * .2, 0)]; g.blob(np.array(O + I), h, 6, wob=.5)
        for i in range(4): u = -1 + i * .66; g.line(sm_([(u * 10, -47), (u * 24, -40), (u * 34, -26)], 20), 1.6, D, op=.55)
    r = np.random.RandomState(sd_(who) + 5)      # 喷点高光
    for _ in range(46): a = r.uniform(math.pi * 1.12, math.pi * 1.75); q = r.uniform(33, 43) if t in ('wild', 'boy') else r.uniform(37, 44); g.raw(f'<circle cx="{q * math.cos(a):.1f}" cy="{-3 + q * 1.06 * math.sin(a):.1f}" r="{r.uniform(.4, 1.3):.2f}" fill="{mixc(h, "#ffffff", .38)}" opacity="{r.uniform(.3, .8):.2f}"/>')


def hat(g, c, k):
    t = c['hat']; x = 5 * k
    if t == 'mian':
        g.blob([(-15 + x, -44), (17 + x, -45), (19 + x, -60), (-16 + x, -60)], '#29262a', 5); g.line([(-25 + x, -40), (0 + x, -44), (27 + x, -40)], 6, c['belt'])
        g.blob([(-46 + x * .5, -60), (47 + x * .5, -64), (56 + x, -75), (-38 + x, -72)], '#332f33', 5.4, wob=.9); g.line([(-44 + x * .5, -60.5), (46 + x * .5, -64)], 2.2, c['belt'], op=.9)
        for i in range(6):
            X = -40 + i * 16.4 + x * .6; y0 = -58 - i * .6; L = 27 + 2 * math.sin(i * 2.1); g.line([(X, y0), (X + .8, y0 + L)], 1.3, '#1a1718')
            for j in range(4): g.blob(el(X + .3, y0 + 5 + j * 6.7, 2.5, 2.7, 9), ('#b89f6a', '#7d211b', '#6f7a63', '#b89f6a')[(j + i) % 4], 1.4, wob=.3)
    elif t == 'guan':
        g.blob(sm_([(-31 + x, -29), (-30 + x, -50), (-20 + x, -73), (4 + x, -78), (25 + x, -70), (32 + x, -50), (33 + x, -29), (0 + x, -36)], 60, True), '#201e20', 6); g.line(sm_([(-32 + x, -31), (0 + x, -38), (33 + x, -31)], 20), 6, c['t']); g.line([(-8 + x, -70), (-10 + x, -44)], 1.8, '#4a474a'); g.line([(12 + x, -70), (14 + x, -44)], 1.8, '#4a474a')
    elif t == 'helm':
        g.blob(sm_([(-45, -4), (-44, -30), (-28, -52), (0, -60), (28, -52), (44, -30), (45, -4), (37, -2), (33 + x * .5, -20), (0 + x, -25), (-33 + x * .5, -20), (-37, -2)], 90, True), '#5e5c5a', 6); g.line(sm_([(-38, -20), (0 + x * .4, -30), (38, -20)], 20), 3, '#2a2928'); [g.line([(q * 12, -56 + abs(q) * 3), (q * 17, -30 + abs(q) * 3)], 1.8, '#3b3a39') for q in (-2, -1, 0, 1, 2)]; g.line(sm_([(0, -60), (-3, -72), (-15, -80), (-28, -76)], 20), 6, c['t'], t1=.2)
        r = np.random.RandomState(4); [g.raw(f'<circle cx="{r.uniform(-30, 8):.1f}" cy="{r.uniform(-52, -34):.1f}" r="{r.uniform(.4, 1.2):.2f}" fill="#aaa7a2" opacity=".6"/>') for _ in range(26)]
    elif t == 'tall':
        g.blob([(-23 + x, -36), (-18 + x, -92), (20 + x, -94), (26 + x, -37), (0 + x, -41)], '#2f4c48', 6); g.line([(-24 + x, -39), (0 + x, -44), (27 + x, -40)], 5, c['t']); g.blob(el(2 + x, -66, 9, 9), '#d8d3c6', 3); g.blob(sm_([(2 + x, -75), (10 + x, -66), (2 + x, -57), (6 + x, -66)], 20, True), K)
    elif t == 'bing2': pass


def face(g, s, c, k):
    x = 11 * k; y = 5 + 8 * s['pitch'] * -1 * -1 * (-1) + s['ly']; y = 5 - 12 * s['pitch'] if s['pitch'] > 0 else 5 - 16 * s['pitch']; lx = s['lx'] * 1.1; eo, es = s['eo'], s['es']; sq = 1 - .14 * abs(k); W = 16.5
    br, ba = s['br'], s['ba']; hot = min(1., max(0, es - 1.1) * 4 + max(0, abs(br) - .4) + max(0, ba - .3)); sly = c.get('sly')
    for n in (-1, 1):
        ex = x + n * W * sq + (1.2 if n * k > 0 else 0); w = 1 - .12 * max(0, n * k)
        if eo < .25:
            h = 4.5 * max(0, -eo); g.line(sm_([(ex - 7 * w, y + 1), (ex, y - h + 1), (ex + 7 * w, y + 1)], 14), 3.3)
        elif es > 1.12: g.blob(el(ex, y - 1, 7.4 * w * es ** .3, 9.4 * es ** .4), '#f4f3f0', 2.4, wob=.6); g.blob(el(ex + lx, y - .5, 2.5, 3.2, 10), K, wob=.4)
        else: g.blob(el(ex + lx * .7, y, 4.9 * w, (8.2 if not sly else 5.6) * min(1, eo + .1), 16), K, wob=1.)
        # 眉毛
        yb = y - 14 - 5 * br - (2 if es > 1.12 else 0); inn, out = (ex - n * 8, ex + n * 9); tl = 4.6 * ba + (1.6 if sly else .5) - 2.6 * max(0, br) * (1 if ba < .2 else 0); g.line([(inn, yb + tl), ((inn + out) / 2, yb - .6), (out, yb - tl * .7)], 3.5, t0=.8, t1=.3)
        # 眼袋
        g.line(sm_([(ex - 5.5 * w, y + 11.5), (ex, y + 13.6), (ex + 5 * w, y + 11.8)], 12), 1.3, '#2a2829', op=.62); (hot > .2 or c.get('beard') == 'old') and g.line(sm_([(ex - 4 * w, y + 15), (ex + .5, y + 16.6), (ex + 4 * w, y + 15.2)], 12), 1.1, '#2a2829', op=.6)
    g.line(sm_([(x + 2 + 2 * k, y + 5), (x + 4.5 + 3 * k, y + 12), (x + .5 + 2 * k, y + 13.4)], 12), 1.9, t1=.3)       # 鼻子
    if hot > .15: [g.line([(x - 8 + i * 1.5, y - 25 + i * 3.4), (x + 8 - i, y - 26 + i * 3.4)], 1.5, '#2a2829', op=.75 * hot) for i in range(3)]
    if es > 1.2: [g.line([(x + q, y - 25 + abs(q) * .12), (x + q + .5, y - 13 + abs(q) * .1)], 1.1, '#4a484b', op=.6) for q in (-30, -26, -22, 23, 27, 31)]; g.blob(sm_([(x + 33, y - 9), (x + 36, y - 1), (x + 32, y + 2), (x + 29.5, y - 2)], 16, True), '#b9ccd4', 1.5, wob=.2)
    m = max(0, s['mo']); sm = s['sm']; my = y + 24; mx = x + 1 + 1.5 * k
    if hot > .3 or c.get('beard') == 'old': [g.line(sm_([(mx + n * 11, my - 8), (mx + n * 15, my - 2), (mx + n * 14.5, my + 4)], 12), 1.3, '#2a2829', op=.7) for n in (-1, 1)]
    b = c.get('beard')
    if b in ('king', 'old', 'white'):
        bc = {'king': '#1f1c1d', 'old': '#77736e', 'white': '#c6c2ba'}[b]; bk = K if b != 'white' else '#8d8980'
        if b != 'king': g.blob(sm_([(mx - 19, my + 2), (mx - 9, my + 5), (mx, my + 7), (mx + 10, my + 5), (mx + 19, my + 1), (mx + 15, my + 22), (mx + 7, my + 40), (mx - 1, my + 47), (mx - 9, my + 38), (mx - 16, my + 20)], 60, True), bc, 4); [g.line([(mx + q, my + 12), (mx + q * .6, my + 36)], 1.5, mixc(bc, '#000000', .45), op=.6) for q in (-9, -2, 6)]
        else: g.blob(sm_([(mx - 5, my + 8), (mx + 6, my + 8), (mx + 4, my + 22), (mx, my + 36), (mx - 4, my + 21)], 30, True), bc, 2.6)
    if b == 'goat': [g.line(sm_([(mx + q, my + 7), (mx + q * .7 - 1, my + 22), (mx - 2, my + 38 - abs(q) * 2)], 14), 2, '#3d3a3a') for q in (-4, 0, 4)]
    if m < .07: g.line(sm_([(mx - 8, my - 1.6 * sm), (mx - 1, my + 3 * sm), (mx + 8, my - 1.8 * sm)], 14), 3.2, t0=.5, t1=.4)
    else: h = 3 + 11 * m; g.blob(sm_([(mx - 8.5, my - 1), (mx - 2, my - 3), (mx + 8, my - 2), (mx + 7.5, my + h * .6), (mx, my + h), (mx - 7, my + h * .55)], 30, True), '#4c0f10', 3, wob=.7); m > .35 and g.blob(el(mx, my + h * .72, 4, h * .16, 12), '#8a2d28', wob=.3)
    if b in ('king', 'old', 'white', 'goat'):
        bc = {'king': '#1f1c1d', 'old': '#6d6964', 'white': '#a9a59c', 'goat': '#3d3a3a'}[b]; [g.line(sm_([(mx + n * 1.5, my - 6.5), (mx + n * 10, my - 7), (mx + n * 19, my + 1.5)], 14), 3.6, bc, t0=.8, t1=.15) for n in (-1, 1)]


def draw(s, who, holdR=None, holdL=None, sc=3., phone_glow=0):
    c = WHO[who]; g = Pen(who); k = max(-1., min(1., s['psi'] / 17.5)); lean, tilt = s['lean'], s['tilt'] * .8; hx, hy = s['hx'], s['hy'] * .9
    H = np.array([hx, -92. + hy * .8]); R = lambda a: np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); B = lambda p: R(lean) @ (np.asarray(p, float) - [0, -92]) + H; child = who == 'hai'
    # 腿
    for (fx, fy), q in ((s['fA'], -1), (s['fB'], 1)):
        hp = B((q * 8, -60)); ft = np.array([fx * .85, fy]); L = np.hypot(*(ft - hp)); kb = np.array([1 + .12 * max(0, 74 - L), 0]); g.line(sm_([hp, (hp + ft) / 2 + kb, ft], 24), 5.4, wob=.5, t0=1, t1=.9); g.line(sm_([ft + [-1, -1], ft + [5, -2.4], ft + [11, .2]], 10), 5, t0=.9, t1=.5)
    dk, lt = mixc(c['c'], '#0a0a0c', .45), mixc(c['c'], '#ffffff', .14)
    def arm(q, a, e, hold):
        S = np.array([q * 15., -142.]); L1, L2 = 32., 32.; d = lambda t: np.array([-math.sin(t), math.cos(t)]); E_ = S + d(a) * L1; W_ = E_ + d(a + e) * L2; P = sm_([B(S), B(E_), B(W_)], 26); g.line(P, 13.5, K, wob=.5, t0=1, t1=.8); g.line(P[1:-3], 7.4, mixc(c['c'], '#0a0a0c', .28), wob=.4, t0=1, t1=.9); h = B(W_ + d(a + e) * 4); th = a + e + lean
        def hand(): g.blob(sm_([h + R(th) @ np.array(p) for p in ((-6, -5), (6, -5), (8.5, 4), (3, 11), (-4, 11), (-8.5, 4))], 30, True), K, 0, wob=.9); g.line([h + R(th) @ np.array((6, -1)), h + R(th) @ np.array((11, 4))], 5, K)
        if hold:
            if hold is not phone: hand()
            g.raw(f'<g transform="translate({h[0]:.2f} {h[1]:.2f}) rotate({math.degrees(th):.2f}) translate(0 -44)">'); n0 = len(g.o)
            if hold is phone: phone(g)
            else:
                def P_(d_, f=None, b=None, w=1, op=1): g.raw(f'<path d="{d_}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w * 1.5 if b else 0:.2f}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
                def O_(x, y, a_, b_, f=None, b=None, w=1, op=1): g.raw(f'<ellipse cx="{x}" cy="{y}" rx="{a_}" ry="{b_}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w * 1.5 if b else 0:.2f}" opacity="{op}"/>')
                hold(P_, O_, K, lambda q_: g.raw(f'<g transform="{q_}">'), lambda: g.raw('</g>'))
            g.raw('</g>')
            if hold is phone: hand()
        else: hand()
    back = s['aL'] < -1.9; eR, eL = s['eR'], s['eL']; aR, aL = s['aR'] - eR * .5, s['aL'] - eL * .5
    arm(-1, aL, eL, holdL)
    if c.get('sword'): g.line([B((26, -72)), B((-27, -176))], 9); g.line([B((25, -74)), B((-25, -172))], 4.5, '#4a2f22'); g.line([B((-19, -178)), B((-33, -166))], 6, '#a8812f')
    # 身子：长条，下摆按袍子长短
    rb = c['robe']; yb = -58 + 42 * rb; w0, w1 = 19, 21 + 9 * rb; hm = s['hem'] * .8; T = [(-13, -154), (0, -157), (13, -154), (w0, -138), (w0 + 2, -105), (w1 + hm, yb - 8), (w1 - 5 + hm, yb), (0 + hm, yb + 3), (-w1 + 5 + hm, yb), (-w1 + hm, yb - 8), (-w0 - 2, -105), (-w0, -138)]; T = sm_([B(p) for p in T], 90, True)
    m0, m1 = B((-24, -100)), B((26, -100)); g.blob(T, g.grad(dk, dk, (*m0, *m1), m=lt), 7, wob=.9)
    if rb >= .5: g.line(sm_([B(p) for p in ((-11, -153), (0, -136), (9, -122))], 20), 6, c['t'], t1=.6); g.line(sm_([B(p) for p in ((12, -153), (5, -142), (0, -135))], 16), 6, c['t'])
    else: g.line([B((0, -150)), B((1, -70))], 2, dk); g.line(sm_([B(p) for p in ((-14, -150), (0, -140), (14, -150))], 16), 6, c['t'])
    if c.get('arm'): [g.line([B((-17, y_)), B((18, y_ - 1))], 2.2, '#24201d', op=.8) for y_ in (-126, -112, -84, -72)]; [g.line([B((q, -128)), B((q, -70))], 1.8, '#24201d', op=.7) for q in (-9, 0, 9)]
    if c['belt']: g.line(sm_([B(p) for p in ((-w0 - 1, -99), (0, -96), (w0 + 2, -99))], 16), 8, c['belt'], t0=1, t1=1); g.line([B((3, -95)), B((5, -70 + 20 * rb))], 4, c['belt'])
    if who == 'ying': g.line(sm_([B((q + hm, yb - 7 + abs(q) * .02)) for q in (-w1 + 3, 0, w1 - 3)], 16), 5, c['t'], t0=1, t1=1)
    arm(1, aR, eR, holdR)
    # 头
    C = B((0, -154)) + R(lean + tilt) @ np.array([0, -42.]); g.raw(f'<g transform="translate({C[0]:.2f} {C[1]:.2f}) rotate({math.degrees(lean + tilt):.2f})">'); hair_back(g, c, k)
    if c['hat'] not in ('helm',): [g.blob(sm_([(q * 38, 2), (q * 45, -1), (q * 47, 8), (q * 40, 14)], 20, True), '#c9c6c1', 4, wob=.4) for q in (-1, 1) if .8 - q * k * .9 > .1]
    F_ = sm_([(-39, -6), (-31, -33), (0, -45), (31, -33), (39, -6), (35, 20), (18, 40), (0, 45), (-18, 40), (-35, 20)], 100, True); g.blob(F_, g.grad('#f1f0ec', '#8e8c8b', (-6 + 8 * k, -10, 62), 'r', m='#ebeae6'), 7, wob=.9)
    face(g, s, c, k); hair_front(g, c, k, who); hat(g, c, k); g.raw('</g>'); back and arm(-1, aL, eL, holdL)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(CW * sc)}" height="{round(CH * sc)}" viewBox="0 0 {CW} {CH}"><defs>{"".join(g.d)}</defs><g transform="translate({FX} {FY}) scale({U})">{"".join(g.o)}</g></svg>'
    q = cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert', '--unlimited', '-f', 'png'], input=svg.encode(), capture_output=True, check=True).stdout, np.uint8), -1); x0, y0, w, h = cv2.boundingRect(q[..., 3]); q = q[y0:y0 + h, x0:x0 + w]; a = q[..., 3]; f = q[..., :3].astype(np.float32); n = _tex(h, w, sc); f = f * (1 + n[..., None]); return np.ascontiguousarray(np.dstack([np.clip(f * (a[..., None] / 255.), 0, 255).astype(np.uint8), a])), x0, y0
_TX = {}
def _tex(h, w, sc):
    """颜料的颗粒"""
    if 't' not in _TX: r = np.random.RandomState(2); a = cv2.GaussianBlur(r.normal(0, 1, (1400, 1400)).astype(np.float32), (0, 0), 1.0); b = cv2.GaussianBlur(r.normal(0, 1, (1400, 1400)).astype(np.float32), (0, 0), 16); _TX['t'] = a / a.std() * .022 + b / b.std() * .035
    return _TX['t'][np.arange(h)[:, None] % 1400, np.arange(w)[None] % 1400]
def phone(g): g.blob(sm_([(-13, 22), (12, 22), (14, 25), (14, 70), (12, 73), (-13, 73), (-15, 70), (-15, 25)], 60, True), g.grad('#4a4f57', '#23262b', (-14, 22, 14, 73)), 4.5, wob=.5); g.blob(el(-7, 64, 2.6, 2.6, 12), '#0f1013', .8, wob=.2); g.blob(el(-7, 55.5, 2.1, 2.1, 12), '#0f1013', .8, wob=.2)
