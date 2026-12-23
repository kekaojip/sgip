# -*- coding: utf-8 -*-
"""黑玻璃手机 + 后脑勺：聊天镜头"""
import math, numpy as np, cv2
import yt
from yt import clamp, W, H, _put
from ink import Ink, mix
from kit import cr
F = np.float32; SANS = 'Noto Sans CJK SC'; K = '#0b0a0d'
def ras(fn, w, h): g = Ink(3); fn(g); return yt.raster(''.join(g.o), ''.join(g.d), w, h, f'0 0 {w} {h}')
RR = lambda g, x, y, w, h, r, f, s='none', sw=0, op=1: g.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" opacity="{op}"/>')
def T(g, x, y, s, size, f, w=700, a='start', op=1): g.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SANS}" font-weight="{w}" font-size="{size}" fill="{f}" text-anchor="{a}" opacity="{op}">{s}</text>')
def LG(g, a, b, x0, y0, x1, y1, m=None):
    i = g.id(); st = f'<stop offset="0" stop-color="{a}"/>' + (f'<stop offset=".5" stop-color="{m}"/>' if m else '') + f'<stop offset="1" stop-color="{b}"/>'; g.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}">{st}</linearGradient>'); return f'url(#{i})'


class Chat:
    """msgs=[(秒,'me'|'ai'|'pill'|'sms'|'note',字)…]；{}标红 ~划掉~；ai 先冒三个点"""
    PW, PH, FS = 800, 1330, 70
    def __init__(s, msgs, x=960, y=40, rot=-3., z=(1., 1.05), sleeve='#17161b', trim='#a8823a', head='豆包', crack=False, dim=.55, fall=None, dots=.45, glow=.34, persp=.0, enter=True):
        s.__dict__.update(locals()); s.I = None
    def bubble(s, kind, tx):
        FS = s.FS; L = tx.split('/'); n = max(sum(1 if ord(c) > 255 else .55 for c in q if c not in '{}~') for q in L); w = int(n * FS + 68); h = len(L) * int(FS * 1.28) + 46
        if kind == 'pill': w, h = 380, 270
        def f(g):
            RR(g, 5, 5, w, h, 30, {'me': '#2c5a63', 'ai': '#282a31', 'pill': '#2c5a63', 'sms': '#282a31', 'note': '#3a2f1a'}[kind])
            if kind == 'pill':
                RR(g, 22, 22, w - 34, h - 34, 14, LG(g, '#3a2418', '#120b0a', 0, 20, 0, h)); g.add(f'<ellipse cx="195" cy="196" rx="130" ry="30" fill="#5a3a22" stroke="{K}" stroke-width="5"/><ellipse cx="195" cy="188" rx="112" ry="20" fill="#2a1710"/>')
                for a, b in ((140, 170), (195, 176), (250, 170), (168, 128), (222, 128)): g.add(f'<circle cx="{a}" cy="{b}" r="30" fill="#8f1d16" stroke="{K}" stroke-width="5"/><path d="M{a - 18} {b - 6}q6 -14 20 -14" stroke="#e8a08a" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>')
                return
            for i, q in enumerate(L):
                y = 5 + 23 + int(FS * 1.28) * i + FS * .98; x = 39; hot = cut = False
                for c in q:
                    if c in '{}': hot = c == '{'; continue
                    if c == '~': cut = not cut; continue
                    u = FS * (1 if ord(c) > 255 else .55); T(g, x, y, c, FS, '#ff4a38' if hot else '#f3d9a0' if kind == 'note' else '#eceef0', 700, op=.45 if cut else 1); cut and g.add(f'<path d="M{x - 2:.1f} {y - FS * .34:.1f}h{u + 4:.1f}" stroke="#ff4a38" stroke-width="9"/>'); x += u
        return ras(f, w + 12, h + 12), w, h
    def prep(s):
        PW, PH = s.PW, s.PH
        def body(g):
            RR(g, 6, 6, PW - 12, PH + 40, 96, '#050507', K, 8); RR(g, 13, 13, PW - 26, PH + 40, 90, 'none', LG(g, '#8a8f98', '#23252b', 0, 0, PW, PH, '#3a3d45'), 5); RR(g, 32, 32, PW - 64, PH + 40, 72, LG(g, '#191c22', '#101216', 0, 0, 0, PH))
            RR(g, PW / 2 - 78, 52, 156, 40, 20, '#000000'); g.add(f'<circle cx="{PW / 2 + 48}" cy="72" r="9" fill="#141a2a"/>'); T(g, 92, 88, '21:09', 34, '#c8ccd2', 600); RR(g, PW - 148, 62, 54, 26, 7, 'none', '#c8ccd2', 3); RR(g, PW - 143, 67, 30, 16, 3, '#c8ccd2'); g.add(f'<path d="M32 196h{PW - 64}" stroke="#2c3038" stroke-width="3"/>')
            if s.head == '豆包': g.add(f'<circle cx="{PW / 2 - 118}" cy="150" r="32" fill="#2f8f88"/>' + ''.join(f'<ellipse cx="{PW / 2 - 118 + d * 11}" cy="146" rx="4" ry="7" fill="#0e1a1a"/>' for d in (-1, 1)) + f'<path d="M{PW / 2 - 131} 160q13 11 26 0" fill="none" stroke="#0e1a1a" stroke-width="4.5" stroke-linecap="round"/>')
            T(g, PW / 2 + (22 if s.head == '豆包' else 0), 168, s.head, 54, '#eceef0', 700, 'middle'); g.add(f'<path d="M78 128l-20 22 20 22" fill="none" stroke="#9aa0a8" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
        def glass(g):
            g.add(f'<path d="M32 104Q32 32 104 32L{PW * .62} 32L32 {PH * .60}Z" fill="{LG(g, "#ffffff", "#ffffff", 0, 0, 1, 1)}" opacity=".035"/>')
            if s.crack:
                r = np.random.RandomState(5); c0 = np.array([600, 330])
                for a in np.linspace(0, 6, 11):
                    q = c0 + np.cumsum(np.vstack([[0, 0], np.stack([math.cos(a) * r.uniform(40, 120, 6), math.sin(a) * r.uniform(40, 120, 6)], 1) + r.normal(0, 18, (6, 2))]), 0); d = 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in q); g.add(f'<path d="{d}" fill="none" stroke="#000" stroke-width="5" opacity=".7"/><path d="{d}" fill="none" stroke="#c8dfe4" stroke-width="2" opacity=".75"/>')
                for R_ in (46, 96, 170): q = [c0 + np.array([math.cos(a), math.sin(a)]) * R_ * r.uniform(.8, 1.2) for a in np.linspace(0, 6.28, 12)]; g.add('<path d="M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in q) + '" fill="none" stroke="#c8dfe4" stroke-width="1.8" opacity=".5"/>')
        # 手：拳在机身后面，拇指压在屏边
        def fist(g):
            if not s.sleeve: return
            g.shp(cr([(170, 250, 1), (330, 200, 1), (640, 640, 1), (400, 760, 1)], 5, True), LG(g, mix(s.sleeve, '#ffffff', .16), mix(s.sleeve, '#000000', .5), 170, 300, 560, 520), 10, K); g.ln([(178, 256), (334, 204)], 26, s.trim); g.ln(cr([(230, 330), (330, 470), (470, 690)], 5), 5, K, .7)
            g.shp(cr([(60, 60), (150, 10), (270, 40), (330, 150), (290, 250), (170, 270), (60, 190)], 7, True), LG(g, '#e9e6e0', '#6f7178', 40, 40, 330, 230), 10, K)
        def thumb(g):
            g.shp(cr([(190, 190), (90, 170), (14, 96), (10, 40), (56, 18), (110, 62), (210, 100)], 7, True), LG(g, '#f4f2ec', '#8a8c92', 10, 20, 210, 190), 10, K); g.ln(cr([(30, 46), (48, 38), (66, 50)], 5), 5, K, .55)
        s.B = ras(body, PW, PH); s.G = ras(glass, PW, PH); s.Fi = ras(fist, 660, 780); s.Th = ras(thumb, 230, 230)
        s.D = [ras(lambda g, k=k: (RR(g, 5, 5, 180, 92, 30, '#282a31'), [g.add(f'<circle cx="{52 + i * 43}" cy="{51 - (9 if i == k else 0)}" r="12" fill="{"#58c9bf" if i == k else "#5a5e68"}"/>') for i in range(3)]), 192, 104) for k in range(3)]
        s.I = []; y = 226
        for t, k, tx in s.msgs: im, w, h = s.bubble(k, tx); s.I.append((t, k, im, 58 if k in ('ai', 'sms', 'note') else PW - 64 - w, y, w, h)); y += h + 28
    def __call__(s, fr, t, sh):
        if s.I is None: s.prep()
        fr[:] = (fr * (1 - s.dim * .35)).astype(np.uint8); z = s.z[0] + (s.z[1] - s.z[0]) * clamp(t / max(.1, sh.dur)); dy = 180 * (1 - clamp(t / .2)) ** 3 if s.enter and s.fall is None else 0; rot = s.rot
        if s.fall is not None and t > s.fall: q = t - s.fall; dy += 900 * q * q * 2.2; rot += 40 * q
        a = math.radians(rot + .4 * math.sin(t * 1.1)); c_, s_ = math.cos(a) * z, math.sin(a) * z; cx, cy = s.x, s.y + dy + 420
        def put(im, x, y, q=1., ax=0., ay=0.):
            X, Y = x - s.PW / 2, y - 420; _put(fr, im, np.array([[c_ * q, -s_ * q, cx + c_ * X - s_ * Y - (c_ * ax - s_ * ay) * q], [s_ * q, c_ * q, cy + s_ * X + c_ * Y - (s_ * ax + c_ * ay) * q]], F))
        yt.spot(fr, cx, cy + 60, 980, (110, 200, 215), s.glow * .4); hold = s.sleeve and (s.fall is None or t < s.fall)
        hold and put(s.Fi, s.PW - 170, 560); put(s.B, 0, 0)
        for b, k, im, x, y, w, h in s.I:
            d = s.dots if k == 'ai' else 0
            if t < b - d: break
            if t < b: put(s.D[int(t * 6) % 3], x, y); break
            q = clamp((t - b) / .12); q = .82 + .18 * (1 - (1 - q) ** 3); ax = 0 if x < 100 else w; put(im, x + ax, y + h, q, ax, h)
        put(s.G, 0, 0); hold and put(s.Th, s.PW - 96, 650)


_BK = {}
def back(kind='ying', x=430, y=760, R=430, bl=5., rim='#c98a4a', side=1):
    """前景后脑勺：近乎剪影，一侧有光边"""
    def f(fr, t, sh):
        key = (kind, R, bl, rim, side)
        if key not in _BK:
            def d(g):
                c = '#111015' if kind != 'yingn' else '#5a564f'; hr = '#17181b' if kind != 'yingo' else '#4a4a4c'
                g.shp(cr([(40, 900, 1), (90, 640), (250, 520), (400, 470), (550, 520), (710, 640), (760, 900, 1)], 8, True), LG(g, mix(c, '#ffffff', .22), mix(c, '#ffffff', .03), 100, 480, 640, 860), 12, K); kind != 'yingn' and g.ln(cr([(255, 525), (400, 560), (545, 525)], 7), 20, '#7a5a26')
                g.shp(cr([(400, 90), (590, 170), (640, 330), (570, 480), (400, 530), (230, 480), (160, 330), (210, 170)], 9, True), LG(g, mix(hr, '#ffffff', .24), mix(hr, '#ffffff', .04), 180, 100, 600, 480), 12, K)
                for q in (-1, 1): g.shp(cr([(400 + q * 236, 300), (400 + q * 268, 288), (400 + q * 276, 330), (400 + q * 250, 372), (400 + q * 228, 366)], 6, True), LG(g, '#a8a29a' if q == side else '#4c4a50', '#3a383c', 400 + q * 280, 290, 400 + q * 220, 370), 10, K)
                for i in range(5): u = (i - 2) / 2; g.ln(cr([(400 + u * 60, 150), (400 + u * 175, 300), (400 + u * 100, 480)], 7), 3, '#26282c', .5)
                g.ln(cr([(596, 180), (640, 330), (572, 476)] if side > 0 else [(204, 180), (160, 330), (228, 476)], 8), 9, rim, .75)
                if kind in ('ying', 'ying0'): g.shp(cr([(330, 60, 1), (470, 60, 1), (490, 150, 1), (310, 150, 1)], 4, True), '#17161b', 10, K); g.shp(cr([(170, 20, 1), (630, 20, 1), (650, 64, 1), (150, 64, 1)], 4, True), LG(g, '#2f2d34', '#0e0d11', 150, 20, 650, 60), 10, K); g.ln([(156, 60), (644, 60)], 6, rim, .6); g.ln([(300, 120), (500, 120)], 9, '#8a682c'); [g.add(f'<circle cx="{x}" cy="{84 + 26 * j}" r="8" fill="{c}" stroke="{K}" stroke-width="3"/>') for x in (164, 192, 608, 636) for j, c in enumerate(('#b09a6a', '#6a2018', '#3f5a50', '#b09a6a', '#6a2018'))]
                elif kind == 'zhao': g.shp(cr([(280, 30, 1), (520, 30, 1), (560, 170, 1), (240, 170, 1)], 5, True), '#17151b', 10, K); g.ln([(246, 150), (554, 150)], 16, '#4a3a66')
                else: g.shp(cr([(400, 10), (470, 50), (450, 110), (350, 110), (330, 50)], 7, True), '#1b1c20', 10, K); g.ln([(345, 108), (455, 108)], 14, '#6e211d')
            im = ras(d, 800, 900); s = R / 240.; im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); _BK[key] = cv2.GaussianBlur(cv2.copyMakeBorder(im, 30, 30, 30, 30, cv2.BORDER_CONSTANT), (0, 0), bl)
        im = _BK[key]; z, ox, oy = sh.mat(t, 1.6); h, w = im.shape[:2]; _put(fr, im, F([[z, 0, x * z + ox - w / 2 * z], [0, z, y * z + oy - (h * .36) * z]]))
    return f
