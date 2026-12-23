# -*- coding: utf-8 -*-
"""豆包手机：用户给的原图 dou_src.png 直接用，只让嘴、眼、招手、声波动起来"""
import math, os, numpy as np, cv2
import bao, xin
from yt import clamp, premul
from phone import ras
K = '#0c0b0c'; KB = (6, 10, 12); _C = {}; HERE = os.path.dirname(os.path.abspath(__file__))
SRC = cv2.imread(HERE + '/dou_src.png', -1); PH, PW = SRC.shape[:2]; SKIN = tuple(int(v) for v in np.median(SRC[840:880, 590:640, :3], (0, 1)))
P = lambda g, d, f='none', w=17, s=K, op=1: g.add(f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"/>')
def _cut(x0, y0, x1, y1, bg, th=46):
    """抠出一块：从边缘漫进来的底色当透明"""
    q = SRC[y0:y1, x0:x1, :3].astype(np.float32); d = np.abs(q - np.float32(bg)).max(2); m = (d < th).astype(np.uint8); n, lb = cv2.connectedComponents(m); e = set(lb[0]) | set(lb[-1]) | set(lb[:, 0]) | set(lb[:, -1]); e.discard(0); out = np.isin(lb, list(e)); a = np.where(out, 0, 255).astype(np.uint8); a = cv2.GaussianBlur(a, (0, 0), .8); return np.dstack([(q * (a[..., None] / 255.)).astype(np.uint8), a])
def _over(b, im, x, y):
    h, w = im.shape[:2]; r = b[y:y + h, x:x + w, :3]; r[:] = (r * (1 - im[..., 3:] / 255.) + im[..., :3]).clip(0, 255)
MOUTH = _cut(405, 758, 580, 922, SKIN); _mm = np.zeros(MOUTH.shape[:2], np.uint8); cv2.fillPoly(_mm, [np.int32([[6, 26], [60, 4], [165, 4], [168, 40], [150, 110], [118, 156], [92, 163], [62, 158], [32, 118], [8, 60]])], 255); MOUTH = (MOUTH * (_mm[..., None] / 255.)).astype(np.uint8); BLUE = lambda y: tuple(int(v) for v in np.median(SRC[max(0, y - 6):y + 6, 780:826, :3], (0, 1)))
def _base():
    b = SRC.copy(); cv2.fillPoly(b, [np.int32([[408, 762], [574, 756], [580, 850], [548, 905], [505, 922], [470, 916], [430, 880], [412, 830]])], (*SKIN, 255), cv2.LINE_AA)
    for y in range(1365, 1530): b[y, 270:660, :3] = SRC[y, 700:720, :3].mean(0)
    return b
def _arm():
    q = SRC[790:1130, 590:828]; bl = SRC[960:1000, 780:826, :3].reshape(-1, 3).mean(0); c = _cut(590, 790, 828, 1130, bl, 60); m = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([[x - 590, y - 790] for x, y in ((652, 880), (725, 812), (828, 794), (828, 950), (735, 984), (668, 962), (641, 950), (638, 905))])], 255); m[:, :10] = 0; return (c * (m[..., None] / 255.)).astype(np.uint8), m
def frame(ex, mo, bl, arm):
    k = (ex, mo, bl, arm)
    if k in _C: return _C[k]
    if 'b' not in _C: _C['b'] = _base(); _C['arm'] = _arm()
    b = _C['b'].copy()
    if arm:
        c, m = _C['arm']; y, x = np.where((m > 0) & (c[..., 3] > 0)); M = np.zeros((PH, PW), np.uint8); M[y + 790, x + 590] = 255; M = cv2.dilate(M, np.ones((5, 5), np.uint8)); b[M > 0, :3] = SRC[960:1000, 780:826, :3].reshape(-1, 3).mean(0)
        L = np.zeros((PH, PW, 4), np.uint8); L[790:1130, 590:828] = c; R = cv2.warpAffine(L, cv2.getRotationMatrix2D((698, 990), (0, 11, -13)[arm], 1), (PW, PH), flags=cv2.INTER_LINEAR); R[:, 836:] = 0; b[..., :3] = (b[..., :3] * (1 - R[..., 3:] / 255.) + R[..., :3]).clip(0, 255)
    if arm: cv2.line(b, (680, 966), (716, 976), (*KB, 255), 20, cv2.LINE_AA)
    if mo == 0: cv2.ellipse(b, (494, 792), (50, 40), -4, 22, 158, (*KB, 255), 15, cv2.LINE_AA)
    else: z = .38 + .15 * mo; h, w = MOUTH.shape[:2]; _over(b, cv2.resize(MOUTH, (w, int(h * z)), interpolation=cv2.INTER_AREA), 405, 758 + int(20 * (1 - z)))
    if bl or ex == 'happy':
        for x, y in ((389, 708), (590, 684)): cv2.ellipse(b, (x, y), (36, 62), 0, 0, 360, (*SKIN, 255), -1, cv2.LINE_AA); cv2.ellipse(b, (x, y + (18 if ex == 'happy' else -6)), (28, 34 if ex == 'happy' else 8), -5, *((200, 340) if ex == 'happy' else (20, 160)), (*KB, 255), 15, cv2.LINE_AA)
    a = b[..., 3:].astype(np.float32) / 255; b[..., :3] = b[..., :3] * a; _C[k] = b; return b
def hand(g, sl, tr): P(g, 'M60 330Q-20 120 120 40Q250 -10 300 100Q330 240 220 330Z', '#1b1a1b'); P(g, 'M40 300L250 270L470 900L120 900Z', sl); P(g, 'M52 330L262 300', s=tr, w=34)
def _im(k, fn, w, h):
    if k not in _C: _C[k] = ras(fn, w, h)
    return _C[k]
class Dou:
    """x,y 手机中心；z=(起,止) 缩放；sleeve=None 不画手"""
    def __init__(s, ex='smile', vo=(), x=960, y=545, z=(.60, .63), rot=-3., sleeve='#3d3a5c', trim='#e2382b', enter=True): s.__dict__.update(locals()); s.exk = [(0, ex)] if isinstance(ex, str) else ex; s.dou = True
    def image(s, t):
        tq = math.floor(t * 12.5 + 1e-4) / 12.5; ex = [e for a, e in s.exk if a <= tq + 1e-6][-1]; v = bao.mouth(s.vo, tq); mo = 0 if v < .09 else int(clamp(v / .95) * 4) + 1; im = frame(ex, min(mo, 4), (tq + .7) % 2.6 < .1, (1 + int(tq * 6) % 2) if mo else 0).copy()
        for i, x in enumerate((297, 349, 405, 462, 523, 579, 630)): h = (22, 44, 72, 116, 72, 38, 20)[i] * (.35 + 1.0 * v * (.6 + .4 * math.sin(tq * 31 + i * 1.9))); cv2.line(im, (x, int(1446 - h / 2)), (x, int(1446 + h / 2)), (255, 255, 255, 255), 26, cv2.LINE_AA)
        return im, v
    def __call__(s, fr, t, sh):
        im, v = s.image(t); u = clamp(t / .16) if s.enter else 1; e = 1 - (1 - u) ** 3; z = s.z[0] + (s.z[1] - s.z[0]) * clamp(t / (getattr(sh, 'dur', 3) or 3)); y = s.y + 700 * (1 - e) - 8 * v
        if s.sleeve: xin.aff(fr, _im(('h', s.sleeve), lambda g: hand(g, s.sleeve, s.trim), 500, 920), s.x + 460 * z + 20, y + 420 * z + 250, z * 1.05, s.rot)
        xin.aff(fr, im, s.x, y, z, s.rot)
        if s.sleeve: xin.aff(fr, _im('th', lambda g: P(g, 'M210 190Q110 180 30 110Q0 60 60 30Q150 40 224 110Z', '#1b1a1b'), 240, 220), s.x + 405 * z, y + 330 * z, z * 1.0, s.rot)
