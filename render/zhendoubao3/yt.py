# -*- coding: utf-8 -*-
"""圆头小人反转短片 · 出片引擎
场景坐标 2560×1440，镜头正中 (1280,720)、放大 1 倍时画面宽 1920。
Scene 场景(分层) + Man 小人 + Prop 道具 + Shot 镜头 → render() 出片。背景只画一次，每帧只重画小人。"""
import math, os, subprocess, sys, json, hashlib, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import people, figs, pup
from ink import Ink
try:
    from numba import njit
except ImportError:
    njit = None
W, H, FPS = 1920, 1080, 25
SW, SH = 2560, 1440
CACHE = os.environ.get('YT_CACHE', '.cache')
os.makedirs(CACHE, exist_ok=True)
F = np.float32


def _over(d, s):
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            a = s[y, x, 3]
            if a:
                k = 255 - a
                for c in range(3):
                    v = s[y, x, c] + (d[y, x, c] * k + 127) // 255
                    d[y, x, c] = v if v < 255 else 255


if njit:
    over = njit(cache=True)(_over)
else:
    def over(d, s):
        k = 255 - s[..., 3:].astype(np.uint16)
        d[:] = np.minimum(255, s[..., :3] + (d * k + 127) // 255).astype(np.uint8)

clamp = lambda x, a=0., b=1.: a if x < a else b if x > b else x
ease = lambda u: (lambda q: q * q * (3 - 2 * q))(clamp(u))


def seg(t, a, b):
    """t 从 a 到 b 走 0→1，带缓动"""
    return ease((t - a) / max(1e-6, b - a))


def track(K, t):
    """关键帧 [(秒, 值或元组), …]，两帧之间缓动"""
    if t <= K[0][0]: return np.atleast_1d(np.array(K[0][1], float))
    for (a, p), (b, q) in zip(K[:-1], K[1:]):
        if t < b:
            u = seg(t, a, b); return np.atleast_1d(np.array(p, float)) * (1 - u) + np.atleast_1d(np.array(q, float)) * u
    return np.atleast_1d(np.array(K[-1][1], float))


# ---------------------------------------------------------------- 调色
# mul 乘色(r,g,b)  lift 暗部抬起来的颜色  sat 饱和  man 小人吃多少环境色(0~1)  rim 轮廓光
MOOD = {
    '白天': dict(mul=(1.02, 1.0, .97), lift=(0, 0, 0), sat=1.05, man=.35, rim=((255, 246, 222), 1, .55)),
    '清晨': dict(mul=(1.04, .93, .90), lift=(10, 6, 20), sat=1.02, man=.40, rim=((255, 206, 160), 1, .75)),
    '黄昏': dict(mul=(.96, .70, .60), lift=(14, 6, 24), sat=1.10, man=.36, rim=((255, 170, 90), 1, .95)),
    '雪夜': dict(mul=(.29, .40, .62), lift=(3, 6, 18), sat=.92, man=.40, rim=((150, 200, 255), -1, .95), gam=1.16),
    '暖屋': dict(mul=(1.02, .84, .66), lift=(14, 5, 2), sat=1.08, man=.38, rim=((255, 190, 110), 1, .80)),
    '回忆': dict(mul=(.74, .70, .78), lift=(24, 20, 30), sat=.42, man=.55, rim=((210, 220, 255), -1, .60)),
    '霓虹': dict(mul=(.44, .43, .70), lift=(14, 6, 30), sat=1.10, man=.40, rim=((255, 120, 170), 1, .90)),
}


def grade(img, m, amt=1.):
    """img 预乘 BGRA uint8"""
    mul = 1 + (np.array(m['mul'])[::-1] - 1) * amt; lift = np.array(m['lift'])[::-1] * amt; sat = 1 + (m['sat'] - 1) * amt
    M = np.array([[.114, .587, .299]] * 3) * (1 - sat) + np.eye(3) * sat; M = np.diag(mul * (1 - lift / 255)) @ M
    T = np.zeros((4, 4), F); T[:3, :3] = M; T[:3, 3] = lift / 255; T[3, 3] = 1
    o = cv2.transform(img, T)
    if m.get('gam') and amt > .9: o[..., :3] = cv2.LUT(o[..., :3], (255 * 1.12 * (np.arange(256) / 255.) ** m['gam']).clip(0, 255).astype(np.uint8))
    o[..., :3] = np.minimum(o[..., :3], o[..., 3:]); return o


# ---------------------------------------------------------------- 场景
def raster(svg_body, defs, w, h, vb, key=None):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{round(w)}" height="{round(h)}" viewBox="{vb}"><defs>{defs}</defs>{svg_body}</svg>'
    q = subprocess.run(['rsvg-convert', '--unlimited'], input=svg.encode(), capture_output=True)
    if q.returncode: raise RuntimeError(q.stderr.decode()[:400])
    im = cv2.imdecode(np.frombuffer(q.stdout, np.uint8), -1)
    if im.shape[2] == 3: im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    return cv2.cvtColor(im, cv2.COLOR_BGRA2BGRA) if False else premul(im)


def premul(im):
    a = im[..., 3:].astype(np.uint16); o = im.copy(); o[..., :3] = (im[..., :3] * a + 127) // 255; return o


_NZ = {}


def noise(h, w, cell, seed=1):
    k = (h, w, cell, seed)
    if k not in _NZ:
        r = np.random.RandomState(seed).normal(0, 1, (h // cell + 3, w // cell + 3)).astype(F); _NZ[k] = cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC)
    return _NZ[k]


def paint(im, wob=2.2, grain=9, seed=1):
    """手绘感：边缘微微走形，颜色里有水彩的浓淡和纸纹"""
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(F)
    im = cv2.remap(im, xx + noise(h, w, 26, seed) * wob, yy + noise(h, w, 26, seed + 7) * wob, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    n = noise(h, w, 90, seed + 3) * .8 + noise(h, w, 22, seed + 4) * .5 + noise(h, w, 2, seed + 5) * .45
    k = 1 + n * grain / 255.; o = im.astype(F); o[..., :3] *= k[..., None]; o[..., :3] = np.clip(o[..., :3], 0, o[..., 3:]); return o.astype(np.uint8)


class Scene:
    """layers=[(名, 深度k, 画法(g))…]，从远到近。k=1 是小人站的那层；<1 远，>1 近。g 是 ink.Ink"""

    def __init__(s, name, layers, ver=1): s.name = name; s.layers = layers; s.ver = ver

    def get(s, i, ss, mood, blur=0):
        n, k, fn = s.layers[i]; sig = f'{s.name}-{s.ver}-{i}-{ss:.2f}-{mood}-{blur}'; p = f'{CACHE}/{hashlib.md5(sig.encode()).hexdigest()[:12]}.npy'
        if os.path.exists(p): return np.load(p, mmap_mode='r')
        raw = f'{CACHE}/{hashlib.md5(f"{s.name}-{s.ver}-{i}-{ss:.2f}-raw".encode()).hexdigest()[:12]}.npy'
        if os.path.exists(raw): im = np.load(raw)
        else:
            g = Ink(i * 13 + 5); fn(g); im = paint(raster(''.join(g.o), ''.join(g.d), SW * ss, SH * ss, f'0 0 {SW} {SH}'), .95 * ss, seed=i + 1); np.save(raw, im)
        if mood: im = grade(im, MOOD[mood])
        if blur: im = cv2.GaussianBlur(im, (0, 0), blur * ss)
        np.save(p, im); return im


# ---------------------------------------------------------------- 镜头里的东西
class Man:
    """小人。x,y 脚底(场景坐标)，h 身高(场景像素)。
    keys 动作见 pup.py；go=[(秒,x)…] 走位(脚会自己迈)；face 朝向 1右 -1左，或 [(秒,±1)…]
    talk=[(起,止)…] 说话；hop=[(秒,高度)…] 弹跳；k 所在深度；gray 路人灰化 0~1"""

    def __init__(s, who, x, y, h, keys=(), go=None, face=1, talk=(), hop=(), k=1., gray=0., holdR=None, holdL=None, fR='open', fL='open', show=None, speed=1., rot=None, shadow=1., front=False):
        s.__dict__.update(locals()); s.A = None

    def build(s, T):
        m = s.h / 1.62; K = s.go or [(0, s.x)]; N = int(T * FPS * 8) + 20; ts = np.arange(N) / (FPS * 8); xs = np.array([track(K, t)[0] for t in ts]); v = np.abs(np.gradient(xs, ts)) / m; D = np.concatenate([[0], np.cumsum(np.abs(np.diff(xs)))]) / m
        run = np.clip(v / .55, 0, 1); ker = np.ones(25) / 25; run = np.convolve(np.pad(run, 12, mode='edge'), ker, 'valid')
        def up(t):
            if getattr(s, 'up_track', None): return float(track(s.up_track, t)[0])
            return sum(a * math.sin(math.pi * clamp((t - q) / .34)) for q, a in s.hop if 0 < t - q < .34) if s.hop else 0.
        ix = lambda t: min(N - 1, max(0, int(t * FPS * 8)))
        s.X = lambda t: xs[ix(t)]; s.up = up
        s.A = pup.Actor(s.who, list(s.keys) or [(0, {})], T, lambda t: ((xs[ix(t)] - xs[0]) / m, up(t)), lambda t: (D[ix(t)], run[ix(t)]), fps=FPS, sub=6)

    def facing(s, t):
        if not isinstance(s.face, (list, tuple)): return float(s.face)
        c = s.face[0][1]
        for a, d in s.face[1:]:
            if t >= a: u = clamp((t - a) / .20); c = c + (d - c) * u
        return c if abs(c) > .18 else math.copysign(.18, c or 1)

    def state(s, t):
        c = dict(s.A.at(t)); sd = sum(map(ord, s.who)) % 17 / 10; p = (t + sd) % 2.9
        if p < .13 and c['eo'] > .5: c['eo'] = max(.02, abs(p - .065) / .065)
        for a, b in s.talk:
            if a <= t <= b: c['mo'] = max(c['mo'], .10 + .42 * abs(math.sin(t * 13.5)) * (.55 + .45 * math.sin(t * 4.1 + sd)))
        return c


class Prop:
    """道具。fn(g) 在 w×h 的小画布上画；at(t)→(x,y,转角度,放大,透明) 场景坐标，锚点 ax,ay 是 0~1"""

    def __init__(s, fn, w, h, at, ax=.5, ay=.5, k=1., lit=True, front=False, screen=False, name=None): s.__dict__.update(locals()); s.im = {}

    def img(s, ss):
        if ss not in s.im:
            g = Ink(3); s.fn(g); s.im[ss] = raster(''.join(g.o), ''.join(g.d), s.w * ss, s.h * ss, f'0 0 {s.w} {s.h}')
        return s.im[ss]


class Shot:
    """一个镜头。cam=[(秒,(cx,cy,放大))…]；mood 调色；blur={层号:虚化}；fx=[函数(画面,t,镜头)]；
    lamps=[(x,y,半径,(r,g,b),强度,深度k)]；snow 0~3；shake=[(秒,力度)]；subs=[(起,止,字)] 由 story 自动填"""

    def __init__(s, name, dur, scene, men=(), props=(), cam=((0, (1280, 720, 1.)),), mood='白天', blur=None, fx=(), lamps=(), snow=0., wind=-60., shake=(), sway=1., vig=.42, title=None, rim=None, fade=0., over=None):
        s.__dict__.update(locals()); s.men = list(men); s.props = list(props); s.cam = [(c[0], c[1]) for c in cam]; s.blur = blur or {}; s.subs = []

    def prep(s):
        z = max(c[1][2] for c in s.cam); s.ss = 1. if z <= 1.12 else 1.5 if z <= 1.7 else 2.
        s.L = [np.asarray(s.scene.get(i, s.ss, s.mood, s.blur.get(i, 0))) for i in range(len(s.scene.layers))]
        for m in s.men: m.build(s.dur + .1)
        s.vg = _vig(s.vig)

    def view(s, t):
        cx, cy, z = track(s.cam, t); a = 2.2 * s.sway
        cx += a * math.sin(t * .9 + 1); cy += a * .7 * math.sin(t * 1.25)
        for q, p in s.shake:
            if 0 <= t - q < .5: e = p * math.exp(-(t - q) * 9); cx += e * math.sin((t - q) * 75); cy += e * math.cos((t - q) * 88)
        return cx, cy, z

    def mat(s, t, k):
        """场景坐标 → 屏幕：返回 (放大, ox, oy)，屏幕 = 放大*p + o"""
        cx, cy, z = s.view(t); q = z ** (.35 + .65 * k) if k < 1 else z ** (1 + .5 * (k - 1)); px = 1280 + (cx - 1280) * k; py = 720 + (cy - 720) * k
        return q, W / 2 - q * px, H / 2 - q * py


_VG = {}


def _vig(a):
    if a not in _VG:
        yy, xx = np.mgrid[0:H, 0:W].astype(F); r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .47) / (H * .72)) ** 2); v = 1 - a * np.clip(r - .45, 0, 1) ** 1.4; _VG[a] = cv2.merge([(v * 255).astype(np.uint8)] * 3)
    return _VG[a]


def spot(img, x, y, r, col, a):
    """加一团光"""
    r = max(4, r); x0, x1 = int(max(0, x - r)), int(min(W, x + r)); y0, y1 = int(max(0, y - r)), int(min(H, y + r))
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    yy, xx = np.mgrid[y0:y1:4, x0:x1:4].astype(F); d = np.clip(1 - np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r, 0, 1) ** 2.1 * a
    g = cv2.resize(d, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR); reg = img[y0:y1, x0:x1]; add = np.clip(g[..., None] * np.array(col[::-1], F), 0, 255).astype(np.uint8); cv2.add(reg, add, dst=reg)


def _put(frame, im, M):
    """把预乘小图按仿射放进画面，只算盖到的那块"""
    h, w = im.shape[:2]; P = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], float) @ M.T
    x0, y0 = np.floor(P.min(0)).astype(int); x1, y1 = np.ceil(P.max(0)).astype(int) + 1; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    N = M.copy(); N[0, 2] -= x0; N[1, 2] -= y0; o = cv2.warpAffine(im, N, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR); over(frame[y0:y1, x0:x1], o)


def draw_man(frame, sh, m, t):
    if m.show and not (m.show[0] <= t <= m.show[1]): return
    z, ox, oy = sh.mat(t, m.k); hp = m.h * z; sc = hp / 300.; x = m.X(t) * z + ox; y = m.y * z + oy
    if x < -hp or x > W + hp or y < -40 or y - hp * 1.3 > H: return
    st = m.state(t); im, cx0, cy0 = pup.draw(st, m.who, m.holdR, m.holdL, m.fR, m.fL, sc=sc, crop=True)
    md = MOOD[sh.mood]; im = grade(im, md, md['man'])
    if m.gray: im = grade(im, dict(mul=(.80, .82, .88), lift=(0, 0, 0), sat=.12), m.gray)
    f = m.facing(t); col, side, amt = sh.rim or md['rim']
    if amt:  # 轮廓光：只亮朝光那条边
        w_ = max(2., 5.5 * sc); a = im[..., 3]; T = np.array([[1, 0, -side * np.sign(f) * w_], [0, 1, w_ * .55]], F); b = cv2.warpAffine(a, T, (a.shape[1], a.shape[0])); r = cv2.GaussianBlur(cv2.subtract(a, b), (0, 0), max(.8, 1.1 * sc)); r = cv2.min(r, a); f3 = cv2.merge([r] * 3); b3 = im[..., :3].copy(); add = cv2.multiply(f3, np.array([*[float(v) for v in col[::-1]], 0.]), scale=amt / 255.); sub = cv2.multiply(f3, b3, scale=.55 * amt / 255.); im = np.dstack([cv2.min(cv2.add(cv2.subtract(b3, sub), add), cv2.merge([a] * 3)), a])
    up = m.up(t) * m.h / 1.62 * z; fx, fy = figs.FX * sc - cx0, figs.FY * sc - cy0; rot = float(track(m.rot, t)[0]) if m.rot else 0.
    if m.shadow:  # 影子：脚底一团 + 顺光斜着拉长一条
        so = m.shadow * (1 - clamp(up / (hp * .6))); al = cv2.resize(im[..., 3], None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); al = cv2.GaussianBlur(al, (0, 0), 2.2); S = np.zeros((*al.shape, 4), np.uint8); S[..., 3] = (al * .30 * so).astype(np.uint8); S[..., 0] = (S[..., 3] * .22).astype(np.uint8)
        _put(frame, S, np.array([[4 * f, 4 * .55 * -side, x - f * fx + .55 * side * fy], [0, 4 * .20, y - .20 * fy]], F))
        e = np.zeros((40, 160, 4), np.uint8); cv2.ellipse(e, (80, 20), (52, 9), 0, 0, 360, (40, 26, 20, int(150 * so)), -1); e = premul(cv2.GaussianBlur(e, (0, 0), 4)); r_ = hp * .30 / 80; _put(frame, e, np.array([[r_, 0, x - 80 * r_ + f * 4 * sc], [0, r_, y - 20 * r_]], F))
    c_, s_ = math.cos(rot), math.sin(rot); R = np.array([[c_, -s_], [s_, c_]]) @ np.diag([f, 1.]); o = np.array([x, y - up]) - R @ np.array([fx, fy]); _put(frame, im, np.array([[R[0, 0], R[0, 1], o[0]], [R[1, 0], R[1, 1], o[1]]], F))


def draw_prop(frame, sh, p, t):
    v = p.at(t)
    if v is None: return
    x, y, r, z0, a = (list(v) + [0, 1, 1][len(v) - 2:])[:5]
    if a <= 0: return
    z, ox, oy = (1, 0, 0) if p.screen else sh.mat(t, p.k); ss = 1. if z * z0 < 1.2 else 2.; im = p.img(ss)
    if p.lit and not p.screen: im = grade(im, MOOD[sh.mood], .75)
    if a < 1: im = (im * a).astype(np.uint8)
    q = z * z0 / ss; c, s = math.cos(math.radians(r)) * q, math.sin(math.radians(r)) * q; ax, ay = p.ax * im.shape[1], p.ay * im.shape[0]; X, Y = x * z + ox, y * z + oy
    _put(frame, np.ascontiguousarray(im), np.array([[c, -s, X - c * ax + s * ay], [s, c, Y - s * ax - c * ay]], F))


_FL = {}


def flake(r):
    r = max(1, int(round(r)))
    if r not in _FL:
        n = r * 4 + 3; g = np.zeros((n, n), F); cv2.circle(g, (n // 2, n // 2), r, 1., -1, cv2.LINE_AA); _FL[r] = cv2.GaussianBlur(g, (0, 0), max(.6, r * .42))
    return _FL[r]


def snowfall(frame, sh, t, layer, T0):
    """layer 0 远小 1 中 2 近大"""
    n = int([170, 90, 16][layer] * sh.snow); r = np.random.RandomState(layer * 7 + 1); px = r.uniform(0, W + 400, n); py = r.uniform(0, H + 100, n); sp = r.uniform(.8, 1.25, n); ph = r.uniform(0, 6.28, n); v = [80, 165, 330][layer]; sz = [1.6, 3.2, 8.5][layer]; al = [.55, .85, .40][layer]; cx, cy, z = sh.view(t); tt = t + T0
    X = (px + (sh.wind * [.5, 1, 1.9][layer]) * tt * sp + 18 * np.sin(tt * 1.5 * sp + ph) - (cx - 1280) * [.4, 1, 1.8][layer]) % (W + 400) - 200; Y = (py + v * tt * sp - (cy - 720) * [.4, 1, 1.8][layer]) % (H + 100) - 50
    for i in range(n):
        k = flake(sz * (.7 + .6 * (ph[i] / 6.28))); m = k.shape[0]; x, y = int(X[i]) - m // 2, int(Y[i]) - m // 2
        if x < 0 or y < 0 or x + m > W or y + m > H: continue
        g = frame[y:y + m, x:x + m]; a = (k * al)[..., None]; g[:] = (g * (1 - a) + np.array((255, 250, 246), F) * a).astype(np.uint8)


# ---------------------------------------------------------------- 字
def _font(kind, size):
    for p, i in {'sans': [('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 2), ('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 2)], 'serif': [('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc', 2), ('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc', 2)]}[kind]:
        if os.path.exists(p): return ImageFont.truetype(p, size, index=i)
    q = subprocess.run(['fc-match', '-f', '%{file}', 'Noto Sans CJK SC:bold'], capture_output=True, text=True).stdout; return ImageFont.truetype(q, size)


_SB = {}


def sub_img(txt):
    """字幕。{} 里的字用暖黄"""
    if txt not in _SB:
        f = _font('sans', 60); runs = []; hot = 0; buf = ''
        for ch in txt + '\0':
            if ch in '{}\0':
                if buf: runs.append((buf, hot))
                buf = ''; hot = ch == '{'
            else: buf += ch
        w = int(sum(f.getlength(a) for a, _ in runs)); im = Image.new('RGBA', (w + 60, 120), (0, 0, 0, 0)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); x = 30; d = ImageDraw.Draw(im); ds = ImageDraw.Draw(sh)
        for a, h_ in runs: ds.text((x, 18), a, font=f, fill=(20, 14, 18, 255), stroke_width=9, stroke_fill=(20, 14, 18, 255)); d.text((x, 16), a, font=f, fill=(255, 208, 92) if h_ else (255, 253, 246), stroke_width=5, stroke_fill=(34, 24, 28)); x += f.getlength(a)
        s = cv2.GaussianBlur(np.array(sh), (0, 0), 5); s[..., 3] = (s[..., 3] * .75).astype(np.uint8); s = premul(s[..., [2, 1, 0, 3]].copy()); o = premul(np.array(im)[..., [2, 1, 0, 3]].copy()); k = 255 - o[..., 3:].astype(np.uint16); _SB[txt] = np.minimum(255, o + (s * k + 127) // 255).astype(np.uint8)
    return _SB[txt]


def title_img(txt, size=300, col=(214, 58, 40)):
    f = _font('serif', size); w = int(f.getlength(txt)) + 240; h = int(size * 1.7); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((120, h * .08), txt, font=f, fill=255, stroke_width=8, stroke_fill=255); a = np.array(m).astype(F)
    yy, xx = np.mgrid[0:h, 0:w].astype(F); a = cv2.remap(a, xx + noise(h, w, 46, 3) * 3.4 + noise(h, w, 9, 6) * .7, yy + noise(h, w, 46, 4) * 3.4 + noise(h, w, 9, 7) * .7, cv2.INTER_LINEAR); dry = np.clip(cv2.GaussianBlur(cv2.resize(noise(max(8, h // 3), max(8, w // 14), 3, 5), (w, h)), (0, 0), 1.5) * .55 + noise(h, w, 4, 9) * .22 + 1.35, 0, 1); ink = a * (.55 + .45 * dry)
    o = np.zeros((h, w, 4), F); ed = cv2.GaussianBlur(cv2.dilate(a, np.ones((15, 15))), (0, 0), 1.2); gl = cv2.GaussianBlur(ed, (0, 0), 22) * .8; o[..., 3] = np.maximum(gl, ed); o[..., :3] = np.array((30, 20, 26), F) * (o[..., 3:] / 255); k = (a / 255)[..., None]; o[..., :3] = o[..., :3] * (1 - k) + np.array(col[::-1], F) * (ink / 255)[..., None] * k + np.array((214, 236, 255), F) * (1 - ink / np.maximum(a, 1))[..., None] * k; return np.clip(o, 0, 255).astype(np.uint8)


_TI = {}


def draw_title(frame, txt, t, y=430):
    """片名：砸下来，压住，微微再放大"""
    if t < 0: return
    if txt not in _TI: _TI[txt] = title_img(txt, 300 if len(txt) <= 5 else 230)
    im = _TI[txt]; u = clamp(t / .16); z = 2.1 - 1.1 * (1 - (1 - u) ** 3) + .018 * t; a = clamp(t / .08); im = (im * a).astype(np.uint8) if a < 1 else im; h, w = im.shape[:2]; _put(frame, im, np.array([[z, 0, W / 2 - z * w / 2], [0, z, y - z * h / 2]], F))


# ---------------------------------------------------------------- 小特效（放进 Shot.fx）
def puff(t0, x, y, r=60, k=1., n=9, col=(255, 253, 250), life=.7, seed=1, dirx=0.):
    """扬起一蓬雪/灰"""
    R = np.random.RandomState(seed); A = [(R.uniform(-1, 1), R.uniform(.2, 1.), R.uniform(.5, 1.)) for _ in range(n)]
    def f(fr, t, sh):
        u = (t - t0) / life
        if not 0 <= u < 1: return
        z, ox, oy = sh.mat(t, k); e = 1 - (1 - u) ** 2; c = np.array(col) * np.array([min(1, v + .25) for v in MOOD[sh.mood]['mul']]); im = np.zeros((H // 4, W // 4), F)
        for a, b, q in A: cv2.circle(im, (int(((x + a * r * 1.5 * e + dirx * r * e * q) * z + ox) / 4), int(((y - b * r * 1.05 * e) * z + oy) / 4)), max(1, int(r * q * (.22 + .5 * e) * z / 4)), (1 - u) ** 1.3 * .75, -1)
        im = cv2.resize(cv2.GaussianBlur(im, (0, 0), 2.2), (W, H))[..., None]; fr[:] = (fr * (1 - im) + c[::-1].astype(F) * im).astype(np.uint8)
    return f


def breath(times, x, y, face=1, k=1.):
    """哈气"""
    fs = [puff(q, x + face * 14, y, 22, k, 5, life=1.0, seed=i, dirx=face * 1.6) for i, q in enumerate(times)]
    return lambda fr, t, sh: [f(fr, t, sh) for f in fs]


def flash(t0, d=.12, a=.8):
    def f(fr, t, sh):
        u = (t - t0) / d
        if 0 <= u < 1: cv2.addWeighted(fr, 1, np.full_like(fr, 255), a * (1 - u), 0, dst=fr)
    return f


def rays(x, y, col=(255, 226, 170), a=.22, k=.6, ang=62, n=5, wid=130, seed=2):
    """斜着落下来的光束"""
    R = np.random.RandomState(seed); O = [(R.uniform(-1, 1), R.uniform(.5, 1.2), R.uniform(0, 6)) for _ in range(n)]
    def f(fr, t, sh):
        z, ox, oy = sh.mat(t, k); im = np.zeros((H // 4, W // 4), F); th = math.radians(ang); d = np.array([math.cos(th), math.sin(th)])
        for u, w_, p in O:
            q = np.array([(x + u * wid * 2.6) * z + ox, y * z + oy]) / 4; w2 = w_ * wid * z / 8; nrm = np.array([-d[1], d[0]]); P = np.array([q - nrm * w2 * .5, q + nrm * w2 * .5, q + d * 520 + nrm * w2 * 1.5, q + d * 520 - nrm * w2 * 1.5]); cv2.fillPoly(im, [P.astype(np.int32)], a * (.6 + .4 * math.sin(t * .8 + p)))
        im = cv2.resize(cv2.GaussianBlur(im, (0, 0), 7), (W, H)); im *= np.linspace(1.1, .15, H, dtype=F)[:, None]; cv2.add(fr, np.clip(im[..., None] * np.array(col[::-1], F), 0, 255).astype(np.uint8), dst=fr)
    return f


def lines(t0, d=.5, a=.5):
    """速度线，四周往里冲"""
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        r = np.random.RandomState(int(t * 12)); im = np.zeros((H // 2, W // 2), F)
        for th in r.uniform(0, 6.28, 46): c, s = math.cos(th), math.sin(th); q = r.uniform(.62, .8); p = np.array([W / 4 + c * W * .36 * q, H / 4 + s * H * .44 * q]); e = np.array([W / 4 + c * W * .5, H / 4 + s * W * .5]); n_ = np.array([-s, c]) * r.uniform(1.5, 5); cv2.fillPoly(im, [np.array([p, e + n_, e - n_]).astype(np.int32)], a, cv2.LINE_AA)
        im = cv2.resize(im, (W, H))[..., None]; fr[:] = (fr * (1 - im) + 255 * im).astype(np.uint8)
    return f


# ---------------------------------------------------------------- 合成一帧 / 出片
def frame(sh, t, T0=0.):
    L = sh.scene.layers; fr = np.zeros((H, W, 3), np.uint8); snowed = 0
    front = [i for i, l in enumerate(L) if l[1] > 1.001]; back = [i for i, l in enumerate(L) if l[1] <= 1.001]
    def lay(i):
        z, ox, oy = sh.mat(t, L[i][1]); q = z / sh.ss; M = np.array([[q, 0, ox], [0, q, oy]], F)
        if i == 0: fr[:] = cv2.warpAffine(sh.B0, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        else: over(fr, cv2.warpAffine(sh.L[i], M, (W, H), flags=cv2.INTER_LINEAR))
    if not hasattr(sh, 'L0'): sh.L = [np.ascontiguousarray(l) for l in sh.L]; sh.L0 = 1; sh.B0 = np.ascontiguousarray(sh.L[0][..., :3])
    th = sorted([(m.k, 0 if isinstance(m, Prop) else m.y, i, m) for i, m in enumerate(sh.props + sh.men) if not m.front], key=lambda q: (q[0], q[1], q[2]))
    for i in back:
        while th and th[0][0] < L[i][1] - 1e-6: _one(fr, sh, th.pop(0)[3], t)
        if L[i][1] > .75 and sh.snow and not snowed: snowfall(fr, sh, t, 0, T0); snowed = 1
        lay(i)
    for x, y, r, col, a, k in [(*l, 1.)[:6] for l in sh.lamps]: z, ox, oy = sh.mat(t, k); spot(fr, x * z + ox, y * z + oy, r * z, col, a * (1 + .05 * math.sin(t * 7 + x) + .03 * math.sin(t * 17)))
    for q in th: _one(fr, sh, q[3], t)
    if sh.snow: snowfall(fr, sh, t, 1, T0)
    for i in front: lay(i)
    for m in sh.props + sh.men:
        if m.front: _one(fr, sh, m, t)
    for f in sh.fx: f(fr, t, sh)
    if sh.snow: snowfall(fr, sh, t, 2, T0)
    fr = cv2.multiply(fr, sh.vg, scale=1 / 255.)
    if sh.over: sh.over(fr, t, sh)
    if sh.fade and t > sh.dur - sh.fade: fr = (fr * (1 - (t - sh.dur + sh.fade) / sh.fade)).clip(0, 255).astype(np.uint8)
    if sh.title: draw_title(fr, sh.title[1], t - sh.title[0])
    for a, b, tx in sh.subs:
        if a <= t < b: im = sub_img(tx); _put(fr, im, np.array([[1, 0, W / 2 - im.shape[1] / 2], [0, 1, 915]], F))
    return fr


def _one(fr, sh, m, t): (draw_prop if isinstance(m, Prop) else draw_man)(fr, sh, m, t)


def story(shots, lines_, gap=.12, cps=5.0, times=None):
    """lines_=[(镜头序号, 字), …]。没配音按每秒 cps 字估；times=[(起,止)…] 是配音里每句的实际起止(align.py 给的)。
    镜头按它那几句自动拉长；没旁白的镜头照写的秒数留着，配音由 relay() 按句切开重新摆，不会错位。
    返回每句在全片里的 (起,止,字)"""
    if times and len(times) != len(lines_): raise SystemExit(f'times.json 有 {len(times)} 句，LINES 有 {len(lines_)} 句，对不上')
    out = []; t = 0.
    for i, s in enumerate(shots):
        q = getattr(s, 'lead', .12); s.subs = []
        for n_, (ii, tx) in enumerate(lines_):
            if ii != i: continue
            if times: a, b = times[n_]; d = b - a; g = clamp(times[n_ + 1][0] - b, .08, .45) if n_ + 1 < len(times) else gap
            else: d = max(.75, len([c for c in tx if c not in ' {}，。、']) / cps); g = gap
            s.subs.append((q, q + d + g * .6, tx)); out.append((t + q, t + q + d, tx)); q += d + g
        if s.subs: s.dur = max(s.dur, q + getattr(s, 'tail', .10))
        t += s.dur
    return out


def relay(voice, times, O, fn='voice_cut.wav'):
    """把配音按句切开，摆到每句在片子里的新位置"""
    import sfx, scipy.io.wavfile as WV
    x = sfx.load(os.path.abspath(voice)); R = sfx.SR; y = np.zeros(int((O[-1][1] + 1) * R))
    for n, ((a, b), o) in enumerate(zip(times, O)):
        a0 = max(0, a - .05, (times[n - 1][1] + a) / 2 if n else 0); b0 = min(len(x) / R, b + .10, (times[n + 1][0] + b) / 2 if n + 1 < len(times) else 1e9); c = x[int(a0 * R):int(b0 * R)].copy(); k = min(len(c) // 4, int(.015 * R)); c[:k] *= np.linspace(0, 1, k); c[-k:] *= np.linspace(1, 0, k); p = max(0, int((o[0] - (a - a0)) * R)); e = min(len(y), p + len(c)); y[p:e] += c[:e - p]
    WV.write(fn, R, (np.clip(y / max(1e-6, np.abs(y).max()), -1, 1) * 30000).astype(np.int16)); return fn


def total(shots): return sum(s.dur for s in shots)


def still(shots, pts, fn, cols=3, w=960):
    """pts=[(镜头序号, 秒)…] 拼图自查"""
    I = []
    for i, t in pts:
        s = shots[i]
        if not hasattr(s, 'L'): s.prep()
        im = cv2.resize(frame(s, t, sum(q.dur for q in shots[:i])), (w, w * 9 // 16), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{i} {s.name if s.name.isascii() else ""} {t:.1f}', (8, 22), 0, .6, (0, 255, 255), 2); I.append(im)
    while len(I) % cols: I.append(np.zeros_like(I[0]))
    cv2.imwrite(fn, np.vstack([np.hstack(I[i:i + cols]) for i in range(0, len(I), cols)]), [1, 90])


def sheet(shots, fn, fr=(.15, .6, .95), cols=6, w=480): still(shots, [(i, s.dur * f) for i, s in enumerate(shots) for f in fr], fn, cols, w)


def render_part(shots, a, b, out):
    """渲第 a..b 帧(全片帧号)"""
    cv2.setNumThreads(1); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE); T0 = 0.; n = a; cur = None
    for s in shots:
        i0 = round(T0 * FPS); i1 = round((T0 + s.dur) * FPS)
        while n < b and i0 <= n < i1:
            if cur is not s:
                if cur: cur.L = []; delattr(cur, 'L0') if hasattr(cur, 'L0') else None
                s.prep(); cur = s
            p.stdin.write(frame(s, n / FPS - T0, T0).tobytes()); n += 1
        T0 += s.dur
    p.stdin.close(); p.wait()


def prebake(shots):
    """底图先画好存着，后面几个进程直接读"""
    done = set()
    for s in shots:
        z = max(c[1][2] for c in s.cam); ss = 1. if z <= 1.12 else 1.5 if z <= 1.7 else 2.
        for i in range(len(s.scene.layers)):
            k = (s.scene.name, s.scene.ver, i, ss, s.mood, s.blur.get(i, 0))
            if k not in done: s.scene.get(i, ss, s.mood, s.blur.get(i, 0)); done.add(k)


def join(parts, out, audio=None):
    open(out + '.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', out + '.txt'] + (['-i', audio, '-c:a', 'aac', '-b:a', '192k', '-shortest'] if audio else []) + ['-c:v', 'copy', '-movflags', '+faststart', out], check=True); os.remove(out + '.txt')


def render(shots, out, audio=None, procs=None):
    """每个核开一个独立进程（别用 fork，OpenCV 会锁死）"""
    prebake(shots); N = round(total(shots) * FPS); c = procs or os.cpu_count() or 2; E = [N * i // c for i in range(c + 1)]; ps = [f'{out}.{i}.mp4' for i in range(c)]
    P = [subprocess.Popen([sys.executable, sys.argv[0], 'part', str(E[i]), str(E[i + 1]), ps[i]]) for i in range(c)]
    if any(p.wait() for p in P): raise SystemExit('有一段没渲出来，看上面的报错')
    join(ps, out, audio); [os.remove(p) for p in ps]


def plain_mix(shots, fn, voice=None):
    """没写音效表时的底：远处风声 + 自动脚步、片名、震动 + 配音"""
    from sfx import Mix, wind
    d = total(shots); M = Mix(d); M.bed(wind(min(d, 20.)), 0, d, .05, .8); M.auto(shots); M.save(fn, voice)


def cli(make, mix=None):
    """片子脚本最后一行写 cli(make, mix)。make()→(shots, 字幕表)；mix(shots, 文件, voice)
    time 时长表 | sheet 图.jpg 每镜三张 | at 图.jpg 镜头:秒 … | strip 图.jpg 镜头 逐格看动作 | snd | go 片.mp4 [配音] | part 起 止 文件 | srt 文件"""
    a = sys.argv[1:] or ['time']; mix = mix or plain_mix
    if a[0] == 'part': cv2.setNumThreads(1)
    S, O = make(); v = a[2] if a[0] == 'go' and len(a) > 2 else None
    if a[0] == 'time':
        t = 0.
        for i, s in enumerate(S): print(f'{i:3d} {t:6.2f} {s.dur:5.2f}  ' + ' / '.join(q[2] for q in s.subs)); t += s.dur
        print('全片', round(t, 2), '秒，平均每镜', round(t / len(S), 2), '秒')
    elif a[0] == 'sheet': sheet(S, a[1])
    elif a[0] == 'at': still(S, [(int(q.split(':')[0]), float(q.split(':')[1])) for q in a[2:]], a[1], cols=2 if len(a) < 7 else 3, w=960 if len(a) < 7 else 800)
    elif a[0] == 'strip': i = int(a[2]); n = int(S[i].dur * 8); still(S, [(i, k / 8.) for k in range(n)], a[1], 6, 400)
    elif a[0] == 'srt': f = lambda t: f'{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{int(t % 1 * 1000):03d}'; open(a[1], 'w').write(''.join(f'{i + 1}\n{f(x)} --> {f(y)}\n{z.replace("{", "").replace("}", "")}\n\n' for i, (x, y, z) in enumerate(O)))
    elif a[0] == 'snd': mix(S, 'snd.wav', None)
    elif a[0] == 'part': render_part(S, int(a[1]), int(a[2]), a[3])
    elif a[0] == 'go':
        if v: v = relay(v, json.load(open('times.json')), O)
        mix and mix(S, 'snd.wav', v); render(S, a[1], 'snd.wav' if mix else None)
