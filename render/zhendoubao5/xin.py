# -*- coding: utf-8 -*-
"""换画风工具箱：崩溃脸 beng、粉泡泡 bubbles、聚光灯 spot、斜光黑底 slash、雷 thunder、蹦迪 disco、
PPT ppt、选字界面 menu、合影 photo、地图 mapout、分屏 split、横幅提醒 note、打分 stars、定格 freeze"""
import math, numpy as np, cv2
import yt, huo, bao, stage
from yt import clamp, ease, seg, W, H, _put, premul, _font
from huo import Pen, sm_, el, mixc, K, WHO
from phone import ras, RR, T as TXT
from ink import Ink
from PIL import Image, ImageDraw
F = np.float32
def aff(fr, im, x, y, z=1., rot=0., ax=.5, ay=.5, zy=None):
    h, w = im.shape[:2]; a = math.radians(rot); c, s = math.cos(a), math.sin(a); zy = zy or z; A = np.array([[c, -s], [s, c]]) @ np.diag([z, zy]); t = np.array([x, y]) - A @ [w * ax, h * ay]; _put(fr, im, F(np.c_[A, t]))
def word(txt, size, col=(255, 255, 255), line=(24, 20, 34), sw=.09, white=False, _c={}):
    k = (txt, size, col, line, sw, white)
    if k not in _c:
        ft = _font('sans', size); w = int(ft.getlength(txt)) + 80; im = Image.new('RGBA', (w, int(size * 1.5) + 40), (0, 0, 0, 0)); g = ImageDraw.Draw(im); a = int(size * sw)
        if white: g.text((40, 10), txt, font=ft, fill=(255, 255, 255, 255), stroke_width=a * 2, stroke_fill=(255, 255, 255, 255))
        g.text((40, 10), txt, font=ft, fill=(*col, 255), stroke_width=a, stroke_fill=(*line, 255)); _c[k] = premul(np.array(im)[..., [2, 1, 0, 3]].copy())
    return _c[k]


# ---------------------------------------------------------------- 崩溃脸：下巴掉地上，眼珠子弹出来，小舌头乱抖
_BG = {}
def beng_img(who, lv, ph, R):
    k = (who, lv, ph, R)
    if k in _BG: return _BG[k]
    c = WHO[who]; g = Pen(f'beng{who}{ph}'); m = lv / 6.; J = 8 + 74 * m; jit = [(0, 0), (1.6, -1.2), (-1.4, 1.5)][ph]
    huo.hair_back(g, c, 0); [g.blob(el(q * 44, 2, 6, 9), '#ff9c80', 4) for q in (-1, 1)]
    P = [(-41, -4), (-32, -33), (0, -46), (32, -33), (41, -4), (42, 14), (47 + 3 * m, 24 + J * .6), (38 + 4 * m, 40 + J), (0, 47 + J * 1.05), (-38 - 4 * m, 40 + J), (-47 - 3 * m, 24 + J * .6), (-42, 14)]
    g.blob(sm_(P, 120, True), g.grad('#ff7a58', '#e8452f', (-6, -6, 80 + J), 'r'), 7.5)
    # 嘴
    y0, y1 = 13, 34 + J; w0, w1 = 27, 33 + 4 * m; M = sm_([(-w0, y0 + 3), (0, y0 - 3), (w0, y0 + 3), (w1, (y0 + y1) / 2), (w1 - 6, y1 - 3), (0, y1 + 3), (-w1 + 6, y1 - 3), (-w1, (y0 + y1) / 2)], 90, True); g.blob(M, '#5c0f1c', 6)
    n = 6
    for i in range(n): x = -w0 + 4 + i * (2 * w0 - 8) / (n - 1); g.blob([(x - 4.6, y0 + 1 - 1.5 * math.cos(x * .05)), (x + 4.6, y0 + 1), (x + 4, y0 + 11), (x - 4, y0 + 11)], '#ffffff', 2.4)
    if m > .3:
        for i in range(5): x = -w1 + 12 + i * (2 * w1 - 24) / 4; g.blob([(x - 4.4, y1 - 9), (x + 4.4, y1 - 9), (x + 4.8, y1 - 1), (x - 4.8, y1 - 1)], '#ffffff', 2.4)
        g.blob(sm_([(-19, y1 - 10), (-15, y1 - 26 * m - 8), (-2 + jit[0] * 2, y1 - 22 * m - 4), (12, y1 - 28 * m - 8), (20, y1 - 10), (0, y1 - 5)], 40, True), '#ff6f7d', 3.4)
        ux = 6 * jit[0]; g.line(sm_([(0, y0 + 9), (ux * .5, y0 + 15 + 6 * m), (ux, y0 + 20 + 9 * m)], 14), 5.5, '#ff6f7d', t1=1); g.blob(el(ux, y0 + 23 + 10 * m, 5.5, 6.5), '#ff6f7d', 3)
    huo.hair_front(g, c, 0, who); huo.hat(g, c, 0)
    # 眼珠子弹出眶外
    pop = 1 + .28 * m
    for q, a, b, dy in ((-1, 16, 20, -14), (1, 12.5, 15.5, -10)):
        X, Y = q * 18 + jit[0] * .8, dy - 5 * m + jit[1] * .8; g.blob(el(X, Y, a * pop, b * pop), '#ffffff', 5); [g.line([(X + q * a * pop * .85, Y + d), (X + q * a * pop * .45, Y + d * .6 + 1)], 1.6, '#e2452f') for d in (-6, 1, 7)]; g.blob(el(X - q * 1.5 + jit[0], Y + 1 + jit[1], 2.7, 2.9, 10), K)
        g.line([(X - 13 + (0 if q < 0 else -2), Y - b * pop - 6 - 7 * m + (9 if q > 0 else 0)), (X + 13, Y - b * pop - 6 - 7 * m + (9 if q < 0 else 0))], 6.5)
    b = c.get('beard'); bc = {'king': '#262230'}.get(b)
    if bc: [g.line(sm_([(n_ * 3, 7), (n_ * 20, 5), (n_ * 44, 13 - 4 * m)], 14), 5.6, bc, t0=.9, t1=.15) for n_ in (-1, 1)]; g.blob(sm_([(-7, 45 + J), (7, 45 + J), (5, 60 + J), (jit[0] * 3, 80 + J), (-5, 60 + J)], 30, True), bc, 3)
    for x, y in ((-34, -40), (36, -36)): [g.line(sm_([(x + a0 * 7, y + b0 * 7), (x + a0 * 3 + b0 * 0, y + b0 * 3), (x + a1 * 7, y + b1 * 7)], 10), 3.6, '#a3130c') for a0, b0, a1, b1 in ((-1, -.4, -.4, -1), (.4, -1, 1, -.4), (1, .4, .4, 1), (-.4, 1, -1, .4))]
    for q in (-1, 1): [g.blob(el(q * (57 + i * 15), -4 - i * 9 + 3 * ph, 10 - i * 2, 9 - i * 2, 14), '#ffffff', 3.4) for i in range(3)]
    U = R / 41.; bw, bh = 230, 300; im = yt.raster(f'<g transform="translate(115 100)">{"".join(g.o)}</g>', ''.join(g.d), int(bw * U), int(bh * U), f'0 0 {bw} {bh}')
    if len(_BG) > 60: _BG.clear()
    _BG[k] = im; return im
def beng(who, x, y, R, vo=(), t0=0., t1=99., rot=0., body=True, spit=True):
    """who 崩溃大吼；vo=[(秒,句)] 嘴跟音量"""
    Rn = np.random.RandomState(4); SP = [(Rn.uniform(-1, 1), Rn.uniform(.2, 1.1), Rn.uniform(0, 1), Rn.uniform(5, 15)) for _ in range(12)]; c = WHO[who]
    def f(fr, t, sh):
        if not t0 <= t < t1: return
        tq = math.floor(t * 12.5 + 1e-4) / 12.5; v = bao.mouth(vo, tq); lv = int(round(clamp(v * 1.02) * 6)); ph = int(tq * 12.5) % 3; z, ox, oy = sh.mat(t); U = R / 41.; sk = 5 * v; X, Y = x * z + ox + sk * math.sin(t * 83), y * z + oy + sk * math.cos(t * 71); u = clamp((t - t0) / .14); q = z * (.7 + .3 * u + .16 * math.sin(math.pi * u)) * (1 + .03 * v)
        if body: p = lambda a, b: (int((X + a * U * q) * 8), int((Y + b * U * q) * 8)); poly = np.int32([p(-24, 40), p(24, 40), p(40, 330), p(-40, 330)]); col = tuple(int(c['c'][i:i + 2], 16) for i in (5, 3, 1)); cv2.fillPoly(fr, [poly], col, cv2.LINE_AA, 3); cv2.polylines(fr, [poly], True, (12, 11, 12), int(6 * U * q), cv2.LINE_AA, 3)
        aff(fr, beng_img(who, lv, ph, R), X, Y, q, rot + 2.2 * math.sin(t * 31) * v, .5, 1 / 3)
        if spit and v > .35:
            for a, b, e, r in SP: s = (t * 2.3 + e) % 1; px = X + a * U * 34 + a * 420 * s; py = Y + U * 34 + (b * 330 - 160) * s + 500 * s * s; cv2.circle(fr, (int(px), int(py)), int(r * (1 - .4 * s)), (12, 11, 12), -1, cv2.LINE_AA); cv2.circle(fr, (int(px), int(py)), max(1, int(r * (1 - .4 * s)) - 4), (255, 236, 200), -1, cv2.LINE_AA)
    f.beng = t0; return f


# ---------------------------------------------------------------- 背景
def _full(im, t0, d, fade=.0):
    def f(fr, t, sh):
        if t0 <= t < t0 + d: a = clamp((t - t0) / fade) if fade else 1; fr[:] = im if a >= 1 else cv2.addWeighted(fr, 1 - a, im, a, 0)
    return f
def bubbles(t0=0, d=99, n=26, c1=(255, 205, 226), c2=(255, 244, 205)):
    yy, xx = np.mgrid[0:H, 0:W].astype(F); k = (.5 + .5 * np.sin(xx / 420 + yy / 300))[..., None]; bg = (F(c1[::-1]) * k + F(c2[::-1]) * (1 - k)).astype(np.uint8); R = np.random.RandomState(6); B = [(R.uniform(0, W), R.uniform(0, H + 300), R.uniform(24, 130), R.uniform(30, 90), R.uniform(0, 6)) for _ in range(n)]
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        fr[:] = bg; lay = np.zeros((H // 2, W // 2, 3), np.uint8)
        for x, y, r, v, p in B: X = int(x + 26 * math.sin(t * 1.3 + p)) // 2; Y = int((y - v * t * 1.6) % (H + 300) - 150) // 2; cv2.circle(lay, (X, Y), int(r / 2), (20, 14, 22), -1, cv2.LINE_AA); cv2.circle(lay, (X, Y), int(r / 2), (60, 56, 64), 3, cv2.LINE_AA); cv2.circle(lay, (X - int(r / 6), Y - int(r / 6)), max(2, int(r / 11)), (255, 255, 255), -1, cv2.LINE_AA)
        cv2.add(fr, cv2.resize(lay, (W, H)), dst=fr)
        for i in range(9): star(fr, 140 + (i * 397) % 1700, 90 + (i * 233) % 760, 20 + 16 * math.sin(t * 4 + i * 1.7), (255, 255, 255))
    f.pink = t0; return f
def star(fr, x, y, r, col):
    if r < 3: return
    P = [(x + (r if i % 2 == 0 else r * .28) * math.cos(i * math.pi / 4), y + (r if i % 2 == 0 else r * .28) * math.sin(i * math.pi / 4)) for i in range(8)]; cv2.fillPoly(fr, [np.int32(np.array(P) * 8)], col, cv2.LINE_AA, 3)
def spot(t0=0, d=99, x=960, w=330, y=930):
    """全黑，一束光"""
    lay = np.zeros((H, W), np.uint8); cv2.fillPoly(lay, [np.int32([[x - 90, 0], [x + 90, 0], [x + w, y], [x - w, y]])], 92, cv2.LINE_AA); cv2.ellipse(lay, (x, y), (w, 62), 0, 0, 360, 215, -1, cv2.LINE_AA); lay = cv2.GaussianBlur(lay, (0, 0), 9); im = np.dstack([lay * .98, lay * .96, lay * .9]).astype(np.uint8); im = np.maximum(im, F((26, 16, 14)).astype(np.uint8)); f = _full(im, t0, d); f.spot = t0; return f
def slash(t0=0, d=99, c1=(196, 24, 24), c2=(14, 10, 18)):
    """黑红斜光，杀气"""
    yy, xx = np.mgrid[0:H, 0:W].astype(F)
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        q = (xx[::4, ::4] * .86 - yy[::4, ::4] * .5) / 90 - t * 14; k = np.clip(np.sin(q) * .6 + np.sin(q * 2.37 + 1) * .5 - .15, 0, 1)[..., None]; im = F(c2[::-1]) * (1 - k) + F(c1[::-1]) * k; fr[:] = cv2.resize(im.astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
    f.slash = t0; return f
def thunder(t0=0, d=99, hits=(0., .55)):
    """紫黑乌云打雷"""
    n = yt.noise(H, W, 220, 5) * 1. + yt.noise(H, W, 90, 9) * .5; n = (n - n.min()) / (n.max() - n.min()); yy = np.linspace(.55, 1.1, H, dtype=F)[:, None]; bg = (F((92, 44, 58)) * (n * yy)[..., None] * .95 + F((14, 4, 8))).clip(0, 255).astype(np.uint8); R = np.random.RandomState(8); Z = []
    for h in hits:
        for s in (-1, 1): x = 960 + s * R.uniform(480, 800); P = [(x, -10)]; [P.append((P[-1][0] + R.uniform(-90, 90), P[-1][1] + R.uniform(60, 120))) for _ in range(9)]; Z.append((h, np.int32(P)))
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        fr[:] = np.roll(bg, int(t * 60), 1); q = max([math.exp(-(t - t0 - h) * 7) for h in hits if t - t0 >= h] + [0]); q > .05 and cv2.addWeighted(fr, 1, np.full_like(fr, 190), q * .8, 0, dst=fr)
        for h, P in Z:
            if 0 <= t - t0 - h < .28: cv2.polylines(fr, [P], False, (255, 190, 235), 26, cv2.LINE_AA); cv2.polylines(fr, [P], False, (255, 255, 255), 11, cv2.LINE_AA)
    f.thunder = (t0, hits); return f
def disco(t0=0, d=99, bpm=126):
    C = [(255, 70, 160), (60, 200, 255), (255, 210, 50), (120, 90, 255), (70, 230, 140)]
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        b = (t - t0) * bpm / 60; fr[:] = (fr * .30 + F((60, 14, 40)) * .7).astype(np.uint8); lay = np.zeros((H // 2, W // 2, 3), np.uint8)
        for i in range(5): x = 150 + i * 165; a = .5 * math.sin(b * 1.57 + i * 1.3); c = C[(i + int(b)) % 5]; X = x + 620 * math.tan(a); cv2.fillPoly(lay, [np.int32([[x - 8, 0], [x + 8, 0], [X + 120, 540], [X - 120, 540]])], [int(q * .5) for q in c[::-1]], cv2.LINE_AA)
        cv2.add(fr, cv2.resize(cv2.GaussianBlur(lay, (0, 0), 5), (W, H)), dst=fr); r = 92; cx, cy = 960, 120; cv2.line(fr, (cx, 0), (cx, cy), (20, 16, 20), 8); cv2.circle(fr, (cx, cy), r + 7, (16, 12, 16), -1, cv2.LINE_AA)
        for i in range(-3, 4):
            for j in range(-3, 4):
                if i * i + j * j < 13: cv2.rectangle(fr, (cx + i * 25 - 11, cy + j * 25 - 11), (cx + i * 25 + 11, cy + j * 25 + 11), [int(q) for q in (C[(i * 3 + j + int(b * 2)) % 5] if (i + j + int(b * 2)) % 3 else (255, 255, 255))[::-1]], -1)
        for i in range(6): aff(fr, word('♪♫'[i % 2], 90, C[i % 5]), 180 + i * 310, 300 + 60 * math.sin(b * 1.6 + i * 2), 1 + .2 * abs(math.sin(b * math.pi)), 14 * math.sin(b * 3 + i))
    f.disco = (t0, bpm); return f
def tint(col, a, t0=0):
    def f(fr, t, sh):
        if t >= t0: cv2.addWeighted(fr, 1 - a, np.full_like(fr, col[::-1]), a, 0, dst=fr)
    return f
def gray(t0, a=1., dark=.8):
    def f(fr, t, sh):
        if t >= t0: g = cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); fr[:] = cv2.addWeighted(fr, 1 - a, cv2.convertScaleAbs(g, alpha=dark), a, 0)
    return f


# ---------------------------------------------------------------- 卡片和界面
def P_(g, d, f='none', s=K, w=6, op=1): g.add(f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"/>')
def card(fn, w, h): c = []; return lambda: c[0] if c else (c.append(ras(fn, w, h)) or c[0])
def _ppt(g):
    RR(g, 6, 6, 1388, 788, 26, '#ffffff', K, 10); RR(g, 6, 6, 1388, 130, 26, '#2f6fe0', K, 10); TXT(g, 60, 98, '关于「被刺杀」的三点思考', 70, '#ffffff'); 
    for i, (a, b) in enumerate((('一、', '保持愉快的心情'), ('二、', '多喝热水'), ('三、', '下次注意'))): TXT(g, 70, 260 + i * 120, a, 62, '#e8291c'); TXT(g, 180, 260 + i * 120, b, 62, '#26242a')
    g.add(f'<circle cx="1090" cy="400" r="160" fill="#cfd6e2" stroke="{K}" stroke-width="9"/><path d="M1090 400L1090 240A160 160 0 0 1 1128 244Z" fill="#e8291c" stroke="{K}" stroke-width="7"/>'); TXT(g, 1090, 640, '您的存活率 0.3%', 54, '#e8291c', a='middle'); TXT(g, 60, 740, '— 感谢聆听 —', 40, '#8a909c')
PPT = card(_ppt, 1400, 800)
def ppt(t0, x=880, y=440, vo=()):
    def f(fr, t, sh):
        if t < t0: return
        u = clamp((t - t0) / .22); aff(fr, PPT(), x, y + 900 * (1 - u) ** 3, 1.0, -1.2 + .5 * math.sin(t))
        im = bao.face('smile' if bao.mouth(vo, t) < .09 else 'happy', int(clamp(bao.mouth(vo, math.floor(t * 12.5) / 12.5)) * 5) + (bao.mouth(vo, t) >= .09), False, 430); aff(fr, im, 1640, 760 - 8 * abs(math.sin(t * 8)), min(1, u * 1.1)); a = (int(1500 - 60 * math.sin(t * 2.2)), int(560 - 40 * math.sin(t * 2.2))); cv2.line(fr, (1570, 800), a, (20, 16, 20), 22, cv2.LINE_AA); cv2.line(fr, (1570, 800), a, (70, 150, 240), 10, cv2.LINE_AA)
    f.ppt = t0; return f
def _sword(g): P_(g, 'M140 30L166 78L166 270L114 270L114 78Z', '#e9f1f6', w=8); P_(g, 'M140 60V262', s='#9fb2c0', w=6); P_(g, 'M72 270H208V300H72Z', '#f4b731', w=8); P_(g, 'M122 300H158V372H122Z', '#5a3a2c', w=8); g.add(f'<circle cx="140" cy="386" r="20" fill="#f4b731" stroke="{K}" stroke-width="8"/>')
def _cardbg(col, ch, cap):
    def f(g): RR(g, 8, 8, 564, 604, 44, '#fff8e6', K, 11); RR(g, 30, 30, 520, 400, 30, col, K, 8); TXT(g, 290, 578, cap, 64, '#26242a', a='middle'); g.add(f'<circle cx="86" cy="86" r="50" fill="#ffffff" stroke="{K}" stroke-width="8"/>'); TXT(g, 86, 108, ch, 60, '#26242a', a='middle')
    return f
CA, CB = card(_cardbg('#9ad8ff', '一', '宝剑的「剑」'), 580, 620), card(_cardbg('#ffb3c8', '二', '犯贱的「贱」'), 580, 620); SW = card(_sword, 280, 420)
def _hand(g): P_(g, 'M60 20Q82 14 86 40L92 104Q112 92 122 108Q142 98 150 116Q172 108 178 130L180 178Q176 224 140 232L96 232Q74 222 60 196L30 150Q22 130 42 126Q54 126 66 142Z', '#ffffff', w=9)
HD = card(_hand, 200, 250)
def smug():
    """始皇贱兮兮的脸"""
    s = {**huo_state(), 'eo': -1, 'sm': 1.4, 'tilt': .18, 'psi': 10}; im, x0, y0 = huo.draw(s, 'ying', sc=1.); return im
def huo_state(): m = stage.P('ying', 0, 0, 300, [(0, {})]); m.build(.2); return m.state(0)
_SM = []
def menu(vo, hot, pick=None, cur=()):
    """选字界面。hot=[(秒,0|1)] 高亮；pick=(秒,1) 选定；cur=[(秒,x,y)] 小手走位"""
    def f(fr, t, sh):
        fr[:] = F((94, 52, 44)).astype(np.uint8); s = int(t * 60) % 80
        for i in range(-1, 26): cv2.line(fr, (i * 80 + s, 0), (i * 80 + s - 400, H), (110, 64, 54), 26)
        if not _SM: im = smug(); h = im.shape[0]; _SM.append(im[:int(h * .52)])
        aff(fr, word('您说的是哪个 jiàn ？', 86, (255, 224, 60)), 960, 110, 1, 0); h = [k for a, k in hot if t >= a]; h = h[-1] if h else -1; done = pick and t >= pick[0]
        for i, (C, x) in enumerate(((CA, 560), (CB, 1360))):
            on = (pick[1] == i) if done else h == i; z = 1.08 + .02 * math.sin(t * 14) if on else .94; r = (3 if i else -3) * (1 if on else .5); aff(fr, C(), x, 500, z, r)
            if i == 0: aff(fr, SW(), x, 420, z * .92, 24 + r)
            else: aff(fr, _SM[0], x, 415, z * .95 * 380 / _SM[0].shape[0], r)
            if done and on: u = clamp((t - pick[0]) / .16); aff(fr, word('已选择', 130, (232, 41, 28), white=True), x, 500, 2.4 - 1.4 * u, -14)
        if cur:
            k = [q for q in cur]; x = np.interp(t, [q[0] for q in k], [q[1] for q in k]); y = np.interp(t, [q[0] for q in k], [q[2] for q in k]); aff(fr, HD(), x, y, 1.0, -8, .3, .06)
    f.menu = (hot, pick); return f
def _heart(g, x, y, r, c): P_(g, f'M{x} {y + r}C{x - 2 * r} {y - r * .2} {x - r} {y - 1.5 * r} {x} {y - r * .5}C{x + r} {y - 1.5 * r} {x + 2 * r} {y - r * .2} {x} {y + r}Z', c, w=6)
def _frame(g):
    g.add(f'<path fill-rule="evenodd" d="M10 40Q10 10 40 10H1160Q1190 10 1190 40V860Q1190 890 1160 890H40Q10 890 10 860ZM70 70V700H1130V70Z" fill="#ffffff" stroke="{K}" stroke-width="10"/>'); [_heart(g, x, y, r, c) for x, y, r, c in ((60, 60, 44, '#ff5d8a'), (1140, 66, 52, '#ff5d8a'), (1120, 690, 40, '#ffb0c8'), (76, 700, 34, '#ffb0c8'))]; TXT(g, 600, 820, '好兄弟 一辈子', 92, '#ff4d7d', a='middle')
FRM = card(_frame, 1200, 900)
def frame_(t0, x=960, y=500, rot=-3, z=1.0):
    def f(fr, t, sh):
        if t < t0: return
        u = clamp((t - t0) / .2); aff(fr, FRM(), x, y, z * (1.35 - .35 * u), rot)
    return f
def _map(g):
    RR(g, 0, 0, 2600, 620, 0, '#ecd9a4'); [P_(g, f'M0 {y}H2600', s='#d9c084', w=5) for y in range(70, 620, 110)]
    for i, (x, h) in enumerate(((150, 300), (330, 400), (520, 260), (690, 350))): P_(g, f'M{x - 150} 520Q{x - 60} {520 - h} {x} {520 - h}Q{x + 60} {520 - h} {x + 160} 520Z', ('#6fae5f', '#4f8f58', '#86bf6c', '#5fa062')[i], w=8); P_(g, f'M{x - 40} {560 - h}Q{x} {500 - h} {x + 44} {566 - h}', '#ffffff', w=6)
    for i in range(4): P_(g, f'M880 {230 + i * 84}q60 -50 120 0t120 0t120 0t120 0t120 0', s='#3f8fd0', w=20)
    P_(g, 'M1180 330q60 -70 130 0q-60 70 -130 0ZM1310 330l54 -36v72Z', '#ff8a4a', w=7); TXT(g, 330, 600, '督亢山', 54, '#5a3a22', a='middle'); TXT(g, 1180, 600, '督亢河', 54, '#5a3a22', a='middle')
    P_(g, 'M1800 330L2230 258L2330 322L2230 386L1800 330', '#eef4f8', w=11); P_(g, 'M1860 326L2300 322', s='#a9bac6', w=7); P_(g, 'M1762 246H1808V404H1762Z', '#f4b731', w=10); P_(g, 'M1580 292H1762V360H1580Z', '#5a3a2c', w=10); TXT(g, 1990, 560, '匕首（赠品）', 60, '#e8291c', a='middle')
MAP = card(_map, 2600, 620)
def mapout(keys, t_star=9.):
    """keys=[(秒,露到第几像素)]：地图一点点展开"""
    def f(fr, t, sh):
        im = MAP(); w = float(np.interp(t, [k[0] for k in keys], [k[1] for k in keys])); w = int(max(80, w)); off = max(0, w - 1500); V = im[:, int(off):w]; h, n = V.shape[:2]; x0 = 190; y0 = 210; z = 1.; fr[y0 - 26:y0 + h + 26, x0:x0 + n] = (30, 20, 24); fr[y0:y0 + h, x0:x0 + n] = V[..., :3]
        for X, r in ((x0 - 20, 44), (x0 + n, 74 - 44 * w / 2600)): cv2.rectangle(fr, (int(X - r), y0 - 60), (int(X + r), y0 + h + 60), (24, 18, 22), -1); cv2.rectangle(fr, (int(X - r + 9), y0 - 44), (int(X + r - 9), y0 + h + 44), (150, 205, 232), -1); cv2.rectangle(fr, (int(X - r - 4), y0 - 92), (int(X + r + 4), y0 - 50), (40, 46, 130), -1); cv2.rectangle(fr, (int(X - r - 4), y0 + h + 50), (int(X + r + 4), y0 + h + 92), (40, 46, 130), -1)
        if t > t_star: [star(fr, x0 + n - 1100 + a, y0 + b, 60 * abs(math.sin((t - t_star) * 5 + a)), (255, 255, 255)) for a, b in ((560, 210), (690, 330), (420, 400))]
    f.mapout = keys; return f
def split(vL, vR, exL='happy', exR='happy', on=((0, 0),)):
    """左右各一部手机，同一张脸"""
    A, B = bao.Bao(exL, vo=vL, x=500, rot=-3, sleeve='#3d3a5c', trim='#e2382b', z=(.98, 1.0)), bao.Bao(exR, vo=vR, x=1430, rot=3, sleeve='#6fae3f', trim='#e9e2c4', z=(.98, 1.0))
    def f(fr, t, sh):
        k = ([on[0][1]] + [q for a, q in on if t >= a])[-1]; L = np.full_like(fr, (126, 70, 66)); L[:] = F((150, 96, 84)).astype(np.uint8); A(L, t, sh); R = np.full_like(fr, 0); R[:] = F((96, 160, 112)).astype(np.uint8); B(R, t, sh)
        if k == 0: R = cv2.convertScaleAbs(R, alpha=.5)
        if k == 1: L = cv2.convertScaleAbs(L, alpha=.5)
        M = np.zeros((H, W), np.uint8); cv2.fillPoly(M, [np.int32([[1010, 0], [W, 0], [W, H], [910, H]])], 255, cv2.LINE_AA); m = M[..., None].astype(F) / 255; fr[:] = (L * (1 - m) + R * m).astype(np.uint8); cv2.line(fr, (1010, 0), (910, H), (255, 255, 255), 22, cv2.LINE_AA)
    return f
def halves(cl, cr):
    """左右撞色斜切底"""
    a = np.full((H, W, 3), cl[::-1], np.uint8); cv2.fillPoly(a, [np.int32([[1010, 0], [W, 0], [W, H], [910, H]])], cr[::-1], cv2.LINE_AA); cv2.line(a, (1010, 0), (910, H), (255, 255, 255), 22, cv2.LINE_AA); return lambda fr, t, sh: fr.__setitem__(slice(None), a)
def _note(g): RR(g, 6, 6, 1188, 268, 60, '#ffffff', K, 10); g.add(f'<circle cx="130" cy="140" r="70" fill="#3cc3b4" stroke="{K}" stroke-width="8"/>'); P_(g, 'M100 140L124 166L166 112', s='#ffffff', w=16); TXT(g, 240, 112, '待办提醒　10:00', 54, '#8a909c'); TXT(g, 240, 212, '□ 刺杀秦王（重要）', 86, '#e8291c')
NT = card(_note, 1200, 280)
def note(t0, y=190):
    def f(fr, t, sh):
        if t >= t0: u = clamp((t - t0) / .22); aff(fr, NT(), 960, y - 420 * (1 - u) ** 3 + (10 * math.sin(t * 60) * math.exp(-(t - t0) * 5)), 1.)
    f.note = t0; return f
def stars(t0, n=5, y=640, col=(255, 200, 40), one=None, x0=960, k=1.):
    """五颗星一颗颗亮；one=秒 时变成一星"""
    def f(fr, t, sh):
        for i in range(5):
            on = t >= t0 + i * .22 and not (one and t >= one and i > 0); u = clamp((t - t0 - i * .22) / .15); r = 78 * k * (1 + .4 * math.sin(math.pi * u)); x = x0 + (i - 2) * 190 * k; P = [(x + (r if j % 2 == 0 else r * .45) * math.sin(j * math.pi / 5), y - (r if j % 2 == 0 else r * .45) * math.cos(j * math.pi / 5)) for j in range(10)]; P = [np.int32(np.array(P) * 8)]; cv2.fillPoly(fr, P, (col if on else (120, 120, 130))[::-1], cv2.LINE_AA, 3); cv2.polylines(fr, P, True, (20, 16, 20), 9, cv2.LINE_AA, 3)
    f.stars = (t0, one); return f
def bars(h=110, a=.0):
    def f(fr, t, sh): fr[:h] = 0; fr[H - h:] = 0
    return f
