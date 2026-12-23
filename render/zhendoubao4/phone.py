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
            RR(g, 5, 5, w, h, 30, {'me': '#8be07a', 'ai': '#ffffff', 'pill': '#8be07a', 'sms': '#ffffff', 'note': '#ffe487'}[kind])
            if kind == 'pill':
                RR(g, 22, 22, w - 34, h - 34, 14, LG(g, '#3a2418', '#120b0a', 0, 20, 0, h)); g.add(f'<ellipse cx="195" cy="196" rx="130" ry="30" fill="#5a3a22" stroke="{K}" stroke-width="5"/><ellipse cx="195" cy="188" rx="112" ry="20" fill="#2a1710"/>')
                for a, b in ((140, 170), (195, 176), (250, 170), (168, 128), (222, 128)): g.add(f'<circle cx="{a}" cy="{b}" r="30" fill="#8f1d16" stroke="{K}" stroke-width="5"/><path d="M{a - 18} {b - 6}q6 -14 20 -14" stroke="#e8a08a" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>')
                return
            for i, q in enumerate(L):
                y = 5 + 23 + int(FS * 1.28) * i + FS * .98; x = 39; hot = cut = False
                for c in q:
                    if c in '{}': hot = c == '{'; continue
                    if c == '~': cut = not cut; continue
                    u = FS * (1 if ord(c) > 255 else .55); T(g, x, y, c, FS, '#e8291c' if hot else '#26242a', 700, op=.45 if cut else 1); cut and g.add(f'<path d="M{x - 2:.1f} {y - FS * .34:.1f}h{u + 4:.1f}" stroke="#ff4a38" stroke-width="9"/>'); x += u
        return ras(f, w + 12, h + 12), w, h
    def prep(s):
        PW, PH = s.PW, s.PH
        def body(g):
            RR(g, 6, 6, PW - 12, PH + 40, 96, '#050507', K, 8); RR(g, 13, 13, PW - 26, PH + 40, 90, 'none', LG(g, '#8a8f98', '#23252b', 0, 0, PW, PH, '#3a3d45'), 5); RR(g, 32, 32, PW - 64, PH + 40, 72, LG(g, '#eef6f8', '#dcebf0', 0, 0, 0, PH))
            RR(g, PW / 2 - 78, 52, 156, 40, 20, '#000000'); g.add(f'<circle cx="{PW / 2 + 48}" cy="72" r="9" fill="#141a2a"/>'); T(g, 92, 88, '21:09', 34, '#33363c', 600); RR(g, PW - 148, 62, 54, 26, 7, 'none', '#33363c', 3); RR(g, PW - 143, 67, 30, 16, 3, '#33363c'); g.add(f'<path d="M32 196h{PW - 64}" stroke="#c3d2d8" stroke-width="3"/>')
            if s.head == '豆包': g.add(f'<circle cx="{PW / 2 - 118}" cy="150" r="32" fill="#2f8f88"/>' + ''.join(f'<ellipse cx="{PW / 2 - 118 + d * 11}" cy="146" rx="4" ry="7" fill="#0e1a1a"/>' for d in (-1, 1)) + f'<path d="M{PW / 2 - 131} 160q13 11 26 0" fill="none" stroke="#0e1a1a" stroke-width="4.5" stroke-linecap="round"/>')
            T(g, PW / 2 + (22 if s.head == '豆包' else 0), 168, s.head, 54, '#1f2126', 700, 'middle'); g.add(f'<path d="M78 128l-20 22 20 22" fill="none" stroke="#555b63" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
        def glass(g):
            g.add(f'<path d="M32 104Q32 32 104 32L{PW * .62} 32L32 {PH * .60}Z" fill="{LG(g, "#ffffff", "#ffffff", 0, 0, 1, 1)}" opacity=".035"/>')
            if s.crack:
                r = np.random.RandomState(5); c0 = np.array([600, 330])
                for a in np.linspace(0, 6, 11):
                    q = c0 + np.cumsum(np.vstack([[0, 0], np.stack([math.cos(a) * r.uniform(40, 120, 6), math.sin(a) * r.uniform(40, 120, 6)], 1) + r.normal(0, 18, (6, 2))]), 0); d = 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in q); g.add(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="6" opacity=".8"/><path d="{d}" fill="none" stroke="#5b7680" stroke-width="3" opacity=".9"/>')
                for R_ in (46, 96, 170): q = [c0 + np.array([math.cos(a), math.sin(a)]) * R_ * r.uniform(.8, 1.2) for a in np.linspace(0, 6.28, 12)]; g.add('<path d="M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in q) + '" fill="none" stroke="#c8dfe4" stroke-width="1.8" opacity=".5"/>')
        # 手：拳在机身后面，拇指压在屏边
        def fist(g):
            if not s.sleeve: return
            g.shp(cr([(170, 250, 1), (330, 200, 1), (640, 640, 1), (400, 760, 1)], 5, True), LG(g, mix(s.sleeve, '#ffffff', .16), mix(s.sleeve, '#000000', .5), 170, 300, 560, 520), 10, K); g.ln([(178, 256), (334, 204)], 26, s.trim); g.ln(cr([(230, 330), (330, 470), (470, 690)], 5), 5, K, .7)
            g.shp(cr([(60, 60), (150, 10), (270, 40), (330, 150), (290, 250), (170, 270), (60, 190)], 7, True), '#151415', 10, K)
        def thumb(g):
            g.shp(cr([(190, 190), (90, 170), (14, 96), (10, 40), (56, 18), (110, 62), (210, 100)], 7, True), '#1d1c1d', 10, K); g.ln(cr([(40, 60), (90, 110), (150, 140)], 5), 5, '#3a393b', .8)
        s.B = ras(body, PW, PH); s.G = ras(glass, PW, PH); s.Fi = ras(fist, 660, 780); s.Th = ras(thumb, 230, 230)
        s.D = [ras(lambda g, k=k: (RR(g, 5, 5, 180, 92, 30, '#ffffff'), [g.add(f'<circle cx="{52 + i * 43}" cy="{51 - (9 if i == k else 0)}" r="12" fill="{"#58c9bf" if i == k else "#5a5e68"}"/>') for i in range(3)]), 192, 104) for k in range(3)]
        s.I = []; y = 226
        for t, k, tx in s.msgs: im, w, h = s.bubble(k, tx); s.I.append((t, k, im, 58 if k in ('ai', 'sms', 'note') else PW - 64 - w, y, w, h)); y += h + 28
    def __call__(s, fr, t, sh):
        if s.I is None: s.prep()
        fr[:] = (fr * (1 - s.dim * .12)).astype(np.uint8); z = s.z[0] + (s.z[1] - s.z[0]) * clamp(t / max(.1, sh.dur)); dy = 180 * (1 - clamp(t / .2)) ** 3 if s.enter and s.fall is None else 0; rot = s.rot
        if s.fall is not None and t > s.fall: q = t - s.fall; dy += 900 * q * q * 2.2; rot += 40 * q
        a = math.radians(rot + .4 * math.sin(t * 1.1)); c_, s_ = math.cos(a) * z, math.sin(a) * z; cx, cy = s.x, s.y + dy + 420
        def put(im, x, y, q=1., ax=0., ay=0.):
            X, Y = x - s.PW / 2, y - 420; _put(fr, im, np.array([[c_ * q, -s_ * q, cx + c_ * X - s_ * Y - (c_ * ax - s_ * ay) * q], [s_ * q, c_ * q, cy + s_ * X + c_ * Y - (s_ * ax + c_ * ay) * q]], F))
        yt.spot(fr, cx, cy + 60, 980, (110, 200, 215), s.glow * .15); hold = s.sleeve and (s.fall is None or t < s.fall)
        hold and put(s.Fi, s.PW - 170, 560); put(s.B, 0, 0)
        for b, k, im, x, y, w, h in s.I:
            d = s.dots if k == 'ai' else 0
            if t < b - d: break
            if t < b: put(s.D[int(t * 6) % 3], x, y); break
            q = clamp((t - b) / .12); q = .82 + .18 * (1 - (1 - q) ** 3); ax = 0 if x < 100 else w; put(im, x + ax, y + h, q, ax, h)
        hasattr(s, 'extra') and s.extra(put, t)
        put(s.G, 0, 0); hold and put(s.Th, s.PW - 96, 650)


_BK = {}
def back(kind='ying', x=430, y=760, R=430, bl=0., rim='', side=1):
    """前景后脑勺：平涂深色 + 粗炭笔线"""
    import huo
    def f(fr, t, sh):
        key = (kind, R, side)
        if key not in _BK:
            g = huo.Pen('bk' + kind); c = huo.WHO[kind]; h = huo.mixc(c['h'], '#5a4a40', .35); g.blob(huo.sm_([(-62, 150), (-50, 62), (-24, 42), (0, 38), (24, 42), (50, 62), (62, 150)], 60, True), g.grad(huo.mixc(c['c'], '#000000', .25), huo.mixc(c['c'], '#000000', .55), (0, 40, 0, 140)), 6)
            g.blob(huo.el(side * 41, 6, 6, 9), '#b9b5ae', 4); g.blob(huo.sm_([(-42, -4), (-34, -34), (0, -47), (34, -34), (42, -4), (36, 24), (18, 43), (0, 48), (-18, 43), (-36, 24)], 90, True), g.grad(huo.mixc(h, '#ffffff', .07), huo.mixc(h, '#000000', .45), (-8, -14, 66), 'r'), 6, wob=1.2)
            [g.line(huo.sm_([(u * 8, -40), (u * 26, -8), (u * 15, 36)], 24), 1.5, huo.mixc(h, '#000000', .4), op=.7) for u in (-1, -.35, .4, 1.05)]; c['hat'] in ('bun',) and g.blob(huo.el(0, -52, 14, 12), h, 5); huo.hat(g, c, 0)
            U = R / 41; w, h_ = 150, 270; im = yt.raster(f'<g transform="translate({w / 2} 100)">{"".join(g.o)}</g>', ''.join(g.d), w * U * .9, h_ * U * .9, f'0 0 {w} {h_}'); im[..., :3] = (im[..., :3] * .8).astype(np.uint8); _BK[key] = im
        im = _BK[key]; z, ox, oy = sh.mat(t, 1.6); h, w = im.shape[:2]; _put(fr, im, F([[z, 0, x * z + ox - w / 2 * z], [0, z, y * z + oy - (h * .37) * z]]))
    return f
