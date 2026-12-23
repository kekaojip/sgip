# -*- coding: utf-8 -*-
"""炭笔火柴人：蛋形脸、毛边粗线、长条身、细胳膊细腿。坐标：脚底 0，向上为负；脸心 HY，脸半径约 41"""
import math, zlib, numpy as np, cv2, subprocess
K = '#0c0b0c'; HY = -196.; U = 1.62; CW, CH, FX, FY = 760, 640, 380, 560
sm_ = lambda P, n=60, closed=False: _cr(np.asarray(P, float), n * 2, closed)
def _cr(P, n, closed):
    m = len(P); t = np.linspace(0, m if closed else m - 1, n, endpoint=not closed); i = np.floor(t).astype(int); u = (t - i)[:, None]; g = (lambda k: P[(i + k) % m]) if closed else (lambda k: P[np.clip(i + k, 0, m - 1)]); a, b, c, d = g(-1), g(0), g(1), g(2); return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)
def nz(n, k, sd, closed=False):
    r = np.random.RandomState(sd); m = max(3, k); v = r.uniform(-1, 1, m); x = np.linspace(0, m, n, endpoint=False) if closed else np.linspace(0, m - 1, n); i = x.astype(int); u = x - i; u = u * u * (3 - 2 * u); return v[i % m] * (1 - u) + v[(i + 1) % m] * u
def res(P, step=1.3, closed=False):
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
        q = seed or s.sd(); P = res(P); n = len(P); T = np.gradient(P, axis=0); T /= np.maximum(1e-6, np.hypot(*T.T))[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); wob *= .12; dry *= .15; w *= .9; P = P + N * (nz(n, n // 14 + 3, q) * wob)[:, None]; u = np.linspace(0, 1, n); tp = np.minimum(1, t0 + (1 - t0) * np.minimum(1, u * 6)) * np.minimum(1, t1 + (1 - t1) * np.minimum(1, (1 - u) * 6)); a = w / 2 * tp * (1 + dry * nz(n, n // 6 + 3, q + 1)); b = w / 2 * tp * (1 + dry * nz(n, n // 7 + 3, q + 3))
        cap = lambda p, r, th: [p + r * np.array([math.cos(th + h), math.sin(th + h)]) for h in np.linspace(-1.5, 1.5, 11)]; th0 = math.atan2(-T[0, 1], -T[0, 0]); th1 = math.atan2(T[-1, 1], T[-1, 0])
        L = np.vstack([P + N * a[:, None], cap(P[-1], (a[-1] + b[-1]) / 2, th1)[::-1], (P - N * b[:, None])[::-1], cap(P[0], (a[0] + b[0]) / 2, th0)[::-1]]); s.o.append(f'<path d="{pth(L)}" fill="{c}" opacity="{op}"/>')
    def blob(s, P, f, w=0, c=K, wob=.8, op=1):
        """闭合形：填色 + 毛边描线（线头不对齐，像一笔绕回来）"""
        q = s.sd(); P = res(P, closed=True); n = len(P); T = np.roll(P, -1, 0) - np.roll(P, 1, 0); T /= np.maximum(1e-6, np.hypot(*T.T))[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); P = P + N * (nz(n, max(4, n // 16), q, True) * wob * .10)[:, None]; s.o.append(f'<path d="{pth(P)}" fill="{f}" opacity="{op}"/>')
        if w: k = q % n; Q = np.roll(P, -k, 0); s.o.append(f'<path d="{pth(Q)}" fill="none" stroke="{c}" stroke-width="{w * .9:.2f}" stroke-linejoin="round"/>')
    def raw(s, t): s.o.append(t)


def el(x, y, a, b, n=30, a0=0): t = np.linspace(0, 2 * math.pi, n, endpoint=False) + a0; return np.stack([x + a * np.cos(t), y + b * np.sin(t)], 1)
def mixc(a, b, t): h = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float); v = h(a) * (1 - t) + h(b) * t; return '#%02x%02x%02x' % tuple(int(round(q)) for q in np.clip(v, 0, 255))


# 人：c 衣服 h 头发 t 点缀 hat 帽子 tall 袍子长短
WHO = dict(
    ying=dict(c='#3d3a5c', h='#2a2829', t='#e2382b', hat='mian', beard='king', robe=1, belt='#f4b731'), yingn=dict(c='#fbf0d2', h='#2f2c2c', t='#e2382b', hat='bun', beard='king', robe=1, belt='#e2382b'),
    yingo=dict(c='#f3e6c6', h='#85827e', t='#c9453a', hat='bun', beard='old', robe=1, belt='#c9453a'), jing=dict(c='#6fae3f', h='#2b2725', t='#e9e2c4', hat='wild', beard='', robe=.55, belt='#5a3a22'),
    wang=dict(c='#c0503c', h='#c9c5bc', t='#f4b731', hat='helm', beard='white', robe=.6, belt='#4a2c22', arm=1), lixin=dict(c='#e07a2c', h='#2b2725', t='#e2382b', hat='helm', beard='', robe=.6, belt='#4a2c22', arm=1),
    bing=dict(c='#4f8fc4', h='#2b2725', t='#e2382b', hat='helm', beard='', robe=.5, belt='#2f4a66', arm=1), bing2=dict(c='#8aa35a', h='#2b2725', t='#f0ead2', hat='wild', beard='', robe=.5, belt='#4f5c34', arm=1),
    fang=dict(c='#1fa79a', h='#3d3a3a', t='#ffd24a', hat='tall', beard='goat', robe=1, belt='#0f6a62'), zhao=dict(c='#8a4fc0', h='#2a2829', t='#ffd24a', hat='guan', beard='', robe=1, belt='#4f2a78', sly=1),
    chen=dict(c='#4c86b8', h='#2f2d2e', t='#24405e', hat='guan', beard='', robe=1, belt='#24405e'), chen2=dict(c='#c98a48', h='#8b877f', t='#6a3f1c', hat='guan', beard='white', robe=1, belt='#6a3f1c'),
    hai=dict(c='#ff9a2e', h='#2b2523', t='#e2382b', hat='twin', beard='', robe=.7, belt='#e2382b'), xuesheng=dict(c='#ff6a55', h='#33302f', t='#ffffff', hat='boy', beard='', robe=.0, belt=None))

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


def hat(g, c, k):
    t = c['hat']; x = 5 * k
    if t == 'mian':
        g.blob([(-15 + x, -44), (17 + x, -45), (19 + x, -60), (-16 + x, -60)], '#29262a', 5); g.line([(-25 + x, -40), (0 + x, -44), (27 + x, -40)], 6, c['belt'])
        g.blob([(-46 + x * .5, -60), (47 + x * .5, -64), (56 + x, -75), (-38 + x, -72)], '#332f33', 5.4, wob=.9); g.line([(-44 + x * .5, -60.5), (46 + x * .5, -64)], 2.2, c['belt'], op=.9)
        for i in range(6):
            X = -40 + i * 16.4 + x * .6; y0 = -58 - i * .6; L = 27 + 2 * math.sin(i * 2.1); g.line([(X, y0), (X + .8, y0 + L)], 1.3, '#1a1718')
            for j in range(4): g.blob(el(X + .3, y0 + 5 + j * 6.7, 2.5, 2.7, 9), ('#ffd24a', '#f0452f', '#46c2a8', '#ffffff')[(j + i) % 4], 1.4, wob=.3)
    elif t == 'guan':
        g.blob(sm_([(-31 + x, -29), (-30 + x, -50), (-20 + x, -73), (4 + x, -78), (25 + x, -70), (32 + x, -50), (33 + x, -29), (0 + x, -36)], 60, True), '#201e20', 6); g.line(sm_([(-32 + x, -31), (0 + x, -38), (33 + x, -31)], 20), 6, c['t']); g.line([(-8 + x, -70), (-10 + x, -44)], 1.8, '#4a474a'); g.line([(12 + x, -70), (14 + x, -44)], 1.8, '#4a474a')
    elif t == 'helm':
        g.blob(sm_([(-45, -4), (-44, -30), (-28, -52), (0, -60), (28, -52), (44, -30), (45, -4), (37, -2), (33 + x * .5, -20), (0 + x, -25), (-33 + x * .5, -20), (-37, -2)], 90, True), '#9fb0bd', 6); g.line(sm_([(-38, -20), (0 + x * .4, -30), (38, -20)], 20), 3, '#2a2928'); [g.line([(q * 12, -56 + abs(q) * 3), (q * 17, -30 + abs(q) * 3)], 1.8, '#3b3a39') for q in (-2, -1, 0, 1, 2)]; g.line(sm_([(0, -60), (-3, -72), (-15, -80), (-28, -76)], 20), 6, c['t'], t1=.2)
    elif t == 'tall':
        g.blob([(-23 + x, -36), (-18 + x, -92), (20 + x, -94), (26 + x, -37), (0 + x, -41)], '#2f4c48', 6); g.line([(-24 + x, -39), (0 + x, -44), (27 + x, -40)], 5, c['t']); g.blob(el(2 + x, -66, 9, 9), '#d8d3c6', 3); g.blob(sm_([(2 + x, -75), (10 + x, -66), (2 + x, -57), (6 + x, -66)], 20, True), K)
    elif t == 'bing2': pass


def mood(s):
    return dict(shock=max(0., min(1., (s['es'] - 1.08) * 5)), rage=max(0., min(1., (s['ba'] - .55) * 2.5)), glee=max(0., min(1., (s['sm'] - .85) * 4)) * (s['ba'] < .5))
def face(g, s, c, k):
    M = mood(s); sh, rg, gl = M['shock'], M['rage'], M['glee']; x = 11 * k; y = 3 - (12 if s['pitch'] > 0 else 16) * s['pitch'] - 5 * sh; lx = s['lx'] * 1.3; eo = s['eo']; sq = 1 - .14 * abs(k); W = 17 + 2 * sh; br, ba = s['br'], s['ba']; sly = c.get('sly')
    if gl > .4: [g.blob(el(max(-29, min(29, x * .6 + n * 25)), y + 15, 6, 4), '#ff9b8c', op=.8) for n in (-1, 1)]
    for n in (-1, 1):
        ex = x + n * W * sq + (1.2 if n * k > 0 else 0); w = 1 - .12 * max(0, n * k)
        if eo < .25: h = 7 * max(0, -eo); g.line(sm_([(ex - 9 * w, y + 2), (ex, y - h), (ex + 9 * w, y + 2)], 14), 4.2)
        elif sh > .2: r = 1 + .18 * (n == 1); g.blob(el(ex, y - 2, (9.5 + 6 * sh) * w * r, (11 + 8 * sh) * r), '#ffffff', 3.6, wob=.7); g.blob(el(ex + lx * 1.6, y - 1, 2.7, 3.1, 10), K, wob=.3)
        elif rg > .3: g.blob(sm_([(ex - 9 * w, y - 3 + n * 4), (ex + 9 * w, y - 3 - n * 4), (ex + 8 * w, y + 7), (ex, y + 10), (ex - 8 * w, y + 7)], 30, True), '#ffffff', 3); g.blob(el(ex - n * 1.5, y + 2.5, 2.8, 3.2, 10), K, wob=.3)
        else:
            g.blob(el(ex + lx, y, 5.6 * w, (9.4 if not sly else 6.2) * min(1, eo + .1), 18), K, wob=.7); g.blob(el(ex + lx - 1.6, y - 3.4, 1.9, 2.3, 9), '#ffffff', wob=.2)
        yb = y - 15 - 8 * br - 15 * sh; inn, out = ex - n * 9, ex + n * 10; tl = 6.5 * ba + (2.4 if sly else .5) - 4 * max(0, br) * (1 if ba < .2 else 0) - 3 * sh; g.line([(inn, yb + tl), ((inn + out) / 2, yb - 1), (out, yb - tl * .8)], 4.4 + 1.5 * rg, t0=.8, t1=.35)
    if sh < .5: g.line(sm_([(x + 2 + 2 * k, y + 6), (x + 5 + 3 * k, y + 12), (x + .5 + 2 * k, y + 13.6)], 12), 2.1, t1=.3)
    if c.get('beard') in ('old', 'white') or c['hat'] == 'mian' and rg > .3: [g.line([(x - 9 + i * 1.5, y - 27 + i * 3.6), (x + 9 - i, y - 28 + i * 3.6)], 1.7, '#7a5a62', op=.8) for i in range(2)]
    if rg > .5:    # 井字青筋
        for a, b in (((-7, -3), (-3, -7)), ((3, -7), (7, -3)), ((7, 3), (3, 7)), ((-3, 7), (-7, 3))): g.line(sm_([(24 + a[0], -30 + a[1]), (24 + a[0] * .3 + b[0] * .3, -30 + a[1] * .3 + b[1] * .3), (24 + b[0], -30 + b[1])], 10), 3.4, '#d3261c', wob=.2)
    m = max(0, s['mo']); sm = s['sm']; my = y + 24 + 5 * sh; mx = x + 1 + 1.5 * k; b = c.get('beard'); bc = {'king': '#262230', 'old': '#a19c94', 'white': '#f1ede2', 'goat': '#3a3540'}.get(b)
    drop = (6 + 30 * m) if m >= .07 else 4; drop *= 1 + .7 * sh + .35 * rg
    if b in ('old', 'white'): g.blob(sm_([(mx - 20, my + 1), (mx - 9, my + 5), (mx, my + 6), (mx + 10, my + 5), (mx + 20, my), (mx + 16, my + 20 + drop * .5), (mx + 7, my + 38 + drop * .7), (mx - 1, my + 45 + drop * .7), (mx - 9, my + 36 + drop * .7), (mx - 16, my + 18 + drop * .5)], 60, True), bc, 4.4)
    if b == 'king': g.blob(sm_([(mx - 6, my + drop * .8 + 4), (mx + 7, my + drop * .8 + 4), (mx + 5, my + drop * .8 + 18), (mx + 1, my + drop * .8 + 33), (mx - 4, my + drop * .8 + 17)], 30, True), bc, 3)
    if b == 'goat': [g.line(sm_([(mx + q, my + drop * .8 + 4), (mx + q * .7 - 1, my + drop * .8 + 18), (mx - 2, my + drop * .8 + 33 - abs(q) * 2)], 14), 2.4, bc) for q in (-4, 0, 4)]
    if m < .07:
        if gl > .5: P = sm_([(mx - 17, my - 7), (mx - 8, my - 3.5), (mx, my - 2.5), (mx + 9, my - 3.5), (mx + 17, my - 8), (mx + 12, my + 5), (mx, my + 11), (mx - 12, my + 5)], 40, True); g.blob(P, '#ffffff', 3.4, wob=.3); g.line(sm_([(mx - 14, my), (mx, my + 4), (mx + 14, my - 1)], 12), 1.6, '#8d8792'); [g.line([(mx + q, my - 3), (mx + q * .9, my + 7 - abs(q) * .3)], 1.3, '#8d8792') for q in (-8, 0, 8)]
        elif rg > .5: g.blob(sm_([(mx - 13, my - 3), (mx, my - 5), (mx + 13, my - 3), (mx + 13, my + 6), (mx, my + 8), (mx - 13, my + 6)], 40, True), '#ffffff', 3.4, wob=.3); g.line([(mx - 12, my + 1.5), (mx + 12, my + 1.5)], 1.6, '#8d8792'); [g.line([(mx + q, my - 4), (mx + q, my + 7)], 1.3, '#8d8792') for q in (-7, 0, 7)]
        elif sh > .4: g.line([(mx - 11 + i * 3.7, my + 2 + 2.6 * (-1) ** i) for i in range(7)], 3.2, wob=.2)      # 哆嗦的波浪嘴
        else: g.line(sm_([(mx - 10, my - 2.4 * sm), (mx - 1, my + 4.5 * sm), (mx + 10, my - 2.6 * sm)], 14), 3.8, t0=.5, t1=.4)
    else:
        w = 11 + 7 * m * (1 - .4 * sh) + 5 * rg; h = drop; P = sm_([(mx - w, my - 1 - 3 * gl), (mx, my - 4), (mx + w, my - 1 - 3 * gl), (mx + w * .92, my + h * .6), (mx + w * .4, my + h), (mx - w * .4, my + h), (mx - w * .92, my + h * .6)], 50, True); g.blob(P, '#6b1420', 4, wob=.5); h > 9 and g.blob(sm_([(mx - w * .6, my + h * .74), (mx, my + h * .58), (mx + w * .6, my + h * .74), (mx, my + h * .95)], 24, True), '#ff6f6a', wob=.3); h > 12 and g.blob(sm_([(mx - w * .8, my + .5), (mx, my - 2), (mx + w * .8, my + .5), (mx + w * .7, my + 5), (mx, my + 4.5), (mx - w * .7, my + 5)], 24, True), '#ffffff', wob=.2)
    if bc: up = 7 + 2 * m; [g.line(sm_([(mx + n * 1.5, my - up), (mx + n * 12, my - up - 1 - 5 * rg - 3 * gl), (mx + n * 24, my + 2 - 14 * rg - 8 * gl + 5 * sh)], 14), 4.6, bc if b != 'white' else '#d5d0c4', t0=.8, t1=.15) for n in (-1, 1)]
def sweat(g, s):
    M = mood(s)
    if M['shock'] > .4:
        for x, y, r in ((44, -30, 1.1), (53, -12, .8), (-46, -24, .9)): g.blob(sm_([(x, y - 9 * r), (x + 5 * r, y + 2 * r), (x, y + 7 * r), (x - 5 * r, y + 2 * r)], 20, True), '#7fd3f7', 2.6, wob=.2)
    if M['rage'] > .5:
        for n in (-1, 1): [g.blob(el(n * (54 + i * 13), 0 - i * 7, 8 - i, 7 - i, 14), '#ffffff', 3, wob=.8) for i in (0, 1)]


def draw(s, who, holdR=None, holdL=None, sc=3., phone_glow=0):
    c = WHO[who]; g = Pen(who); k = max(-1., min(1., s['psi'] / 17.5)); lean, tilt = s['lean'], s['tilt'] * .8; hx, hy = s['hx'], s['hy'] * .9
    H = np.array([hx, -92. + hy * .8]); R = lambda a: np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); B = lambda p: R(lean) @ (np.asarray(p, float) - [0, -92]) + H; child = who == 'hai'
    # 腿
    for (fx, fy), q in ((s['fA'], -1), (s['fB'], 1)):
        hp = B((q * 8, -60)); ft = np.array([fx * .85, fy]); L = np.hypot(*(ft - hp)); kb = np.array([1 + .12 * max(0, 74 - L), 0]); g.line(sm_([hp, (hp + ft) / 2 + kb, ft], 24), 5.4, wob=.5, t0=1, t1=.9); g.line(sm_([ft + [-1, -1], ft + [5, -2.4], ft + [11, .2]], 10), 5, t0=.9, t1=.5)
    dk, lt = mixc(c['c'], '#1a1030', .28), mixc(c['c'], '#ffffff', .16)
    def arm(q, a, e, hold):
        S = np.array([q * 15., -142.]); L1, L2 = 32., 32.; d = lambda t: np.array([-math.sin(t), math.cos(t)]); E_ = S + d(a) * L1; W_ = E_ + d(a + e) * L2; P = sm_([B(S), B(E_), B(W_)], 26); g.line(P, 13.5, K, wob=.5, t0=1, t1=.8); g.line(P[1:-3], 7.4, mixc(c['c'], '#1a1030', .10), wob=.4, t0=1, t1=.9); h = B(W_ + d(a + e) * 4); th = a + e + lean
        def hand(): g.blob(sm_([h + R(th) @ np.array(p) for p in ((-6, -5), (6, -5), (8.5, 4), (3, 11), (-4, 11), (-8.5, 4))], 30, True), K, 0, wob=.9); g.line([h + R(th) @ np.array((6, -1)), h + R(th) @ np.array((11, 4))], 5, K)
        if hold:
            hand()
            g.raw(f'<g transform="translate({h[0]:.2f} {h[1]:.2f}) rotate({math.degrees(th) + (180 if getattr(hold, '__name__', '') in ('swordh', 'dagger') else 0):.2f}) translate(0 -44)">'); n0 = len(g.o)
            if hold is phone: phone(g)
            else:
                def P_(d_, f=None, b=None, w=1, op=1): g.raw(f'<path d="{d_}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w * 1.5 if b else 0:.2f}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
                def O_(x, y, a_, b_, f=None, b=None, w=1, op=1): g.raw(f'<ellipse cx="{x}" cy="{y}" rx="{a_}" ry="{b_}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w * 1.5 if b else 0:.2f}" opacity="{op}"/>')
                hold(P_, O_, K, lambda q_: g.raw(f'<g transform="{q_}">'), lambda: g.raw('</g>'))
            g.raw('</g>')
        else: hand()
    back = s['aL'] < -1.9; eR, eL = s['eR'], s['eL']; aR, aL = s['aR'] - eR * .5, s['aL'] - eL * .5
    arm(-1, aL, eL, holdL)
    if c.get('sword') == 2: g.line([B((62, -30)), B((-74, -232))], 13); g.line([B((60, -33)), B((-72, -229))], 7, '#4a2f22'); g.line([B((-40, -196)), B((-62, -181))], 10); g.line([B((-41, -195)), B((-61, -182))], 6, '#f4b731')
    elif c.get('sword'): g.line([B((26, -72)), B((-27, -176))], 9); g.line([B((25, -74)), B((-25, -172))], 4.5, '#4a2f22'); g.line([B((-19, -178)), B((-33, -166))], 6, '#a8812f')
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
    MD = mood(s); fcol = mixc('#fff8ee', '#ff6b4e', .85 * MD['rage']); fcol = mixc(fcol, '#b9dcf2', .45 * MD['shock'])
    C = B((0, -154)) + R(lean + tilt) @ np.array([0, -42.]); g.raw(f'<g transform="translate({C[0]:.2f} {C[1]:.2f}) rotate({math.degrees(lean + tilt):.2f}) scale({1.06 + .10 * MD["rage"] - .04 * MD["shock"]:.3f} {1.06 + .07 * MD["rage"] + .14 * MD["shock"]:.3f})">'); hair_back(g, c, k)
    if c['hat'] not in ('helm',): [g.blob(sm_([(q * 38, 2), (q * 45, -1), (q * 47, 8), (q * 40, 14)], 20, True), '#c9c6c1', 4, wob=.4) for q in (-1, 1) if .8 - q * k * .9 > .1]
    F_ = sm_([(-39, -6), (-31, -33), (0, -45), (31, -33), (39, -6), (35, 20), (18, 40), (0, 45), (-18, 40), (-35, 20)], 100, True); g.blob(F_, g.grad(fcol, mixc(fcol, '#b9a9b8', .55), (-6 + 8 * k, -10, 62), 'r', m=fcol), 7, wob=.9)
    face(g, s, c, k); sweat(g, s); hair_front(g, c, k, who); hat(g, c, k); g.raw('</g>'); back and arm(-1, aL, eL, holdL)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(CW * sc)}" height="{round(CH * sc)}" viewBox="0 0 {CW} {CH}"><defs>{"".join(g.d)}</defs><g transform="translate({FX} {FY}) scale({U})">{"".join(g.o)}</g></svg>'
    q = cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert', '--unlimited', '-f', 'png'], input=svg.encode(), capture_output=True, check=True).stdout, np.uint8), -1); x0, y0, w, h = cv2.boundingRect(q[..., 3]); q = q[y0:y0 + h, x0:x0 + w]; a = q[..., 3]; f = q[..., :3].astype(np.float32); n = _tex(h, w, sc); f = f * (1 + n[..., None]); return np.ascontiguousarray(np.dstack([np.clip(f * (a[..., None] / 255.), 0, 255).astype(np.uint8), a])), x0, y0
_TX = {}
def _tex(h, w, sc):
    """颜料的颗粒"""
    if 't' not in _TX: r = np.random.RandomState(2); a = cv2.GaussianBlur(r.normal(0, 1, (1400, 1400)).astype(np.float32), (0, 0), 1.0); b = cv2.GaussianBlur(r.normal(0, 1, (1400, 1400)).astype(np.float32), (0, 0), 16); _TX['t'] = (a * 0)
    return _TX['t'][np.arange(h)[:, None] % 1400, np.arange(w)[None] % 1400]
def phone(g): g.blob(sm_([(-13, 22), (12, 22), (14, 25), (14, 70), (12, 73), (-13, 73), (-15, 70), (-15, 25)], 60, True), g.grad('#4a4f57', '#23262b', (-14, 22, 14, 73)), 4.5, wob=.5); g.blob(el(-7, 64, 2.6, 2.6, 12), '#0f1013', .8, wob=.2); g.blob(el(-7, 55.5, 2.1, 2.1, 12), '#0f1013', .8, wob=.2)
