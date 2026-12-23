# -*- coding: utf-8 -*-
"""新画风合成：实景打光底图 + 吃光的圆头小人。人物坐标就是屏幕坐标 1920×1080。
镜头慢推，人物 12.5 格一秒；遮挡按底图的深度来。"""
import os, math, numpy as np, cv2
import yt, pup, figs, people, huo, qin
from yt import Man, clamp, ease, seg, track, _put, over, W, H, FPS, premul, sub_img, _font
from ink import Ink, mix
from lit import relight
from PIL import Image, ImageDraw
F = np.float32; PD = os.environ.get('PLATES', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plates'))
for k, (f, z, r) in list(pup.TUNE.items()): pup.TUNE[k] = (f * 1.25, z * .95, r)      # 去弹性，动作沉一点

# 每个场景的光：key 光从哪来；kc 亮面；sh 暗面；rim 硬边光；rs 边光在哪边
LT = dict(
    hall=dict(key=(-.8, -.5), kc=(1.05, 1.0, .94), sh=(.80, .74, .72), rim=(255, 214, 150), rs=1, ra=.45),
    throne=dict(key=(-.6, -.4), kc=(1.05, .99, .92), sh=(.78, .72, .70), rim=(255, 205, 140), rs=1, ra=.45),
    study=dict(key=(.8, -.1), kc=(1.05, .97, .86), sh=(.68, .71, .80), rim=(190, 215, 250), rs=-1, ra=.4),
    dan=dict(key=(.55, .6), kc=(1.08, .95, .80), sh=(.74, .72, .72), rim=(255, 180, 100), rs=1, ra=.5),
    field=dict(key=(.7, -.6), kc=(1.0, .98, .92), sh=(.72, .72, .74), rim=(255, 236, 200), rs=1, ra=.4),
    wall=dict(key=(.8, -.4), kc=(1.06, .99, .88), sh=(.76, .73, .76), rim=(255, 230, 180), rs=1, ra=.4),
    dune=dict(key=(-.9, -.3), kc=(1.05, .92, .80), sh=(.76, .66, .70), rim=(255, 200, 130), rs=-1, ra=.55),
    car=dict(key=(-.9, -.25), kc=(1.05, .95, .83), sh=(.74, .66, .66), rim=(255, 200, 130), rs=-1, ra=.45),
    carn=dict(key=(-.9, -.3), kc=(.86, .93, 1.0), sh=(.52, .57, .68), rim=(170, 205, 245), rs=-1, ra=.45),
    mod=dict(key=(.9, .1), kc=(.90, 1.0, 1.02), sh=(.60, .63, .74), rim=(225, 170, 210), rs=-1, ra=.35))
LIT = lambda v, k: 1 - (1 - v) * k      # 老数值按这个比例提亮
_PL = {}


def plate(n):
    if n not in _PL:
        im = cv2.imread(f'{PD}/{n}.jpg'); z = np.load(f'{PD}/{n}.npz'); _PL[n] = (im, z['z'].astype(F), z['m'])
        if len(_PL) > 4: _PL.pop(next(iter(_PL)))
    return _PL[n]


class P(Man):
    """h 身高；L 改光；glow=(dx,dy,半径,力度) 手机光，单位是小人格子(脚底为 0，头心约 -135)；occ 深度(米)：底图里比它近的挡住它；ocm 底图材质号挡住它；bl 虚化；dark 压暗"""
    def __init__(s, *a, L=None, glow=None, occ=None, ocm=(), bl=0., dark=1., gc=(120, 215, 235), **k): Man.__init__(s, *a, **k); s.L = L or {}; s.glow = glow; s.occ = occ; s.ocm = ocm; s.bl = bl; s.dark = dark; s.gc = gc; s.K = None; s.sk = .84


def head(who, x, y, R, keys=(), **k):
    """按脸摆：脸心在屏幕 (x,y)，脸半径 R"""
    sc = R / 66.5; m = P(who, x, y + 318 * sc, 300 * sc, keys, shadow=0, **k); m.sk = 1.; return m


TN = dict(hall=(1, .99, .96), throne=(1, .98, .95), study=(1, .98, .94), dan=(1, .96, .90), field=(1, 1, .98), wall=(1, .99, .95), dune=(1, .95, .90), car=(1, .97, .93), carn=(.84, .90, 1.), mod=(.93, .98, 1.))
def sprite(sh, m, tq, sc):
    st = m.state(tq); f = 1 if m.facing(tq) > 0 else -1; q = 1. if sc < 3.4 else 3.4 / sc; s2 = sc * q; ph = lambda h: huo.phone if h in (qin.phone, qin.phoneb) else h
    im, x0, y0 = huo.draw(st, m.who, ph(m.holdR), ph(m.holdL), sc=s2); fx, fy = huo.FX * s2 - x0, huo.FY * s2 - y0
    if f < 0: im = np.ascontiguousarray(im[:, ::-1]); fx = im.shape[1] - fx
    dk = m.dark if isinstance(m.dark, (int, float)) else float(track(m.dark, tq)[0]); dk = LIT(dk, .22) if isinstance(m.dark, (int, float)) else dk; t = F(TN[sh.lt][::-1]) * dk * np.linspace(1.02, .95, im.shape[0], dtype=F)[:, None]; raw = im; im = im.copy(); im[..., :3] = np.minimum(raw[..., :3] * t[:, None, :], raw[..., 3:]).astype(np.uint8)
    if m.glow:
        gx, gy, r, a = m.glow; gy -= 60; k = huo.U * s2; cx, cy = fx + f * gx * k, fy + gy * k; yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(F); d = np.clip(1 - np.hypot(xx - cx, yy - cy) / (r * k), 0, 1) ** 1.35 * a; im[..., :3] = np.minimum(im[..., :3] * (1 - .35 * d[..., None]) + raw[..., :3] * d[..., None] * F(m.gc[::-1]) / 255 * .45, im[..., 3:]).astype(np.uint8)
    if m.bl > 1.5: b = max(1, int(m.bl * q * 2)); im = cv2.copyMakeBorder(im, b, b, b, b, cv2.BORDER_CONSTANT); im = cv2.GaussianBlur(im, (0, 0), m.bl * q * .6); fx += b; fy += b
    return im, fx, fy, q


def draw_man(fr, sh, m, t):
    tq = math.floor(t * 12.5 + 1e-4) / 12.5
    if m.show and not (m.show[0] <= t <= m.show[1]): return
    z, ox, oy = sh.mat(t, m.k); sc = m.h / 300 * m.sk; x, y = m.X(tq) * z + ox, m.y * z + oy - m.up(tq) * m.h / 1.62 * z
    if x < -m.h * z or x > W + m.h * z: return
    if m.K is None or m.K[0] != tq: m.K = (tq, sprite(sh, m, tq, sc))
    im, fx, fy, q = m.K[1]; q = z / q; rot = float(track(m.rot, t)[0]) if m.rot else 0.; sqz = clamp(1 + (m.state(tq)['sq'] - 1) * 1.6, .6, 1.5)
    if m.shadow:
        e = np.zeros((48, 200, 4), np.uint8); cv2.ellipse(e, (100, 24), (66, 11), 0, 0, 360, (0, 0, 0, int(170 * m.shadow)), -1); e = cv2.GaussianBlur(e, (0, 0), 7); r_ = m.h * z * .30 / 80; _put(fr, e, F([[r_, 0, x - 100 * r_], [0, r_, y - 24 * r_]]))
    c, s = math.cos(rot) * q, math.sin(rot) * q; A = np.array([[c, -s], [s, c]]) @ np.diag([sqz ** -.7, sqz]); M = F([[A[0, 0], A[0, 1], x - A[0, 0] * fx - A[0, 1] * fy], [A[1, 0], A[1, 1], y - A[1, 0] * fx - A[1, 1] * fy]])
    if m.occ is None and not m.ocm: _put(fr, im, M); return
    lay = np.zeros((H, W, 4), np.uint8); _put4(lay, im, M); k = sh.near(t, m); lay = cv2.multiply(lay, cv2.merge([k] * 4), scale=1 / 255.); over(fr, lay)


def _put4(d, im, M): d[:] = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR)


class Shot:
    """一个镜头。bg=[(秒,(cx,cy,放大))…] 底图取景(底图像素)；zoom=(起,止) 人物层慢推；lt 用哪套光；ex 底图亮度；bb 底图虚化"""
    def __init__(s, name, dur, pl, bg, men=(), zoom=(1., 1.05), lt=None, ex=1., bb=0., fx=(), shake=(), title=None, fade=0., vig=.62, chat=None, zc=(960, 560), post=(), tint=(1, 1, 1), props=(), lead=.12, tail=.10):
        s.__dict__.update(locals()); s.men = list(men); s.ex = LIT(ex, .10) if ex < 1 else 1.; s.vig = vig * .26; s.tint = tuple(LIT(v, .25) for v in tint); s.lt = lt or pl.rstrip('0123456789'); s.subs = []; s.fx = list(fx)
    def prep(s):
        im, z, mt = plate(s.pl); im = (im.astype(F) * s.ex * np.float32(s.tint)[::-1]).clip(0, 255).astype(np.uint8)
        if s.bb: im = cv2.GaussianBlur(im, (0, 0), s.bb * .45)
        s.im = im; s.Z = z; s.MT = mt; s.L = [1]
        for m in s.men: m.build(s.dur + .2); m.K = None
    def sway(s, t):
        dx, dy = 2.4 * math.sin(t * .9 + 1), 1.7 * math.sin(t * 1.25)
        for q, p in s.shake:
            if 0 <= t - q < .5: e = p * math.exp(-(t - q) * 9); dx += e * math.sin((t - q) * 75); dy += e * math.cos((t - q) * 88)
        return dx, dy
    def mat(s, t, k=1.):
        u = clamp(t / s.dur); z = s.zoom[0] + (s.zoom[1] - s.zoom[0]) * u; z = 1 + (z - 1) * k; dx, dy = s.sway(t); cx, cy = s.zc; return z, cx - z * cx + dx * k, cy - z * cy + dy * k
    def bgM(s, t):
        K = s.bg; u = clamp(t / s.dur)
        if len(K) == 2 and K[1][0] >= 1e3: cx, cy, z = np.array(K[0][1]) * (1 - u) + np.array(K[1][1]) * u
        else: cx, cy, z = track(K, t)
        dx, dy = s.sway(t); cx = min(max(cx, 960 / z + 3), 1917 - 960 / z) if z > 1.004 else 960; cy = min(max(cy, 540 / z + 3), 1077 - 540 / z) if z > 1.004 else 540; q = max(z, 1.008); return F([[q, 0, 960 - q * cx + dx * .5], [0, q, 540 - q * cy + dy * .5]])
    def near(s, t, m):
        a = np.full(s.Z.shape, 255, np.uint8)
        if m.occ is not None: a[s.Z < m.occ] = 0
        for i in m.ocm: a[s.MT == i] = 0
        M = s.bgM(t); f = s.Z.shape[1] / 1920; M = M @ np.float32([[1 / f, 0, 0], [0, 1 / f, 0], [0, 0, 1]]); return cv2.GaussianBlur(cv2.warpAffine(a, F(M), (W, H), borderMode=cv2.BORDER_REPLICATE), (0, 0), 1.)


def push(cx, cy, z0, z1, cx1=None, cy1=None): return [(0, (cx, cy, z0)), (1e3, (cx if cx1 is None else cx1, cy if cy1 is None else cy1, z1))]


_V = {}; _T = {}
def vig(a):
    if a not in _V: yy, xx = np.mgrid[0:H, 0:W].astype(F); r = np.hypot((xx - W / 2) / W * 1.12, (yy - H * .46) / H * 1.08); _V[a] = cv2.merge([((1 - a * np.clip((r - .22) / .56, 0, 1) ** 1.45) * 255).astype(np.uint8)] * 3)
    return _V[a]
def canvas(i):
    """画布纹：整片压一层，人和底图就像画在一张布上"""
    if i not in _T:
        r = np.random.RandomState(40 + i); a = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(F), (0, 0), 1.1); b = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(F), (0, 0), sigmaX=9, sigmaY=1.3); c = cv2.GaussianBlur(r.normal(0, 1, (H // 8, W // 8)).astype(F), (0, 0), 3); c = cv2.resize(c, (W, H)); n = a / a.std() * 3.0 + b / b.std() * .7 + c / c.std() * 2.0; _T[i] = (np.clip(128 + n, 0, 255)).astype(np.uint8)
    return _T[i]


def motes(n=46, col=(255, 214, 150), v=(10, -16), r=(1.2, 4.2), a=.5, seed=1):
    """光里的浮尘 / 火星 / 灰"""
    R = np.random.RandomState(seed); X, Y, S, Q, K = R.uniform(0, W, n), R.uniform(0, H, n), R.uniform(*r, n), R.uniform(0, 6.28, n), R.uniform(.5, 1.4, n)
    if v[0] != 14 and v[0] != -44 and v[0] != 70: return lambda fr, t, sh: None
    n = n // 3; X, Y, S, Q, K = X[:n], Y[:n], S[:n], Q[:n], K[:n]
    def f(fr, t, sh):
        lay = np.zeros((H // 2, W // 2, 3), np.uint8)
        for x, y, s, q, k in zip(X, Y, S, Q, K):
            px = (x + v[0] * k * t * 6 + 26 * math.sin(t * .8 * k + q)) % W; py = (y + v[1] * k * t * 6) % H; b = a * (.45 + .55 * math.sin(t * 2.1 * k + q) ** 2); cv2.circle(lay, (int(px * 8), int(py * 8)), max(4, int(s * 8)), [int(c * b) for c in col[::-1]], -1, cv2.LINE_AA, 4)
        lay = cv2.resize(cv2.GaussianBlur(lay, (0, 0), 1.1), (W, H)); cv2.add(fr, lay, dst=fr)
    return f
def zoomblur(t0, d=.3, a=.10, cx=960, cy=520):
    """往里冲的放射虚化"""
    def f(fr, t, sh):
        u = (t - t0) / d
        if not 0 <= u < 1: return
        k = a * (1 - u) ** 1.5; s = cv2.resize(fr, (W // 2, H // 2)); acc = s.astype(F)
        for i in range(1, 9): z = 1 + k * i / 8 * 2; acc += cv2.warpAffine(s, F([[z, 0, cx / 2 * (1 - z)], [0, z, cy / 2 * (1 - z)]]), (W // 2, H // 2), borderMode=cv2.BORDER_REFLECT)
        b = cv2.resize((acc / 9).astype(np.uint8), (W, H)); yy, xx = np.mgrid[0:H, 0:W].astype(F); m = np.clip((np.hypot(xx - cx, (yy - cy) * 1.3) - 220) / 420, 0, 1)[..., None]; fr[:] = (fr * (1 - m) + b * m).astype(np.uint8)
    return f
def burst(t0, d=9., c1=(255, 214, 64), c2=(255, 168, 32), cx=960, cy=480, n=18, fade=.06):
    """漫画放射底：把背景整个换掉，专给大反应用"""
    yy, xx = np.mgrid[0:H:2, 0:W:2].astype(F); th = np.arctan2(yy - cy, xx - cx); R = np.hypot(xx - cx, yy - cy)
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        k = np.clip(np.sin(th * n + (t - t0) * 1.6) * R * .055 + .5, 0, 1)[..., None]; im = F(c1[::-1]) * k + F(c2[::-1]) * (1 - k); im = im + (255 - im) * np.clip(1 - R / 620, 0, 1)[..., None] ** 1.6 * .75; im = cv2.resize(im.astype(np.uint8), (W, H)); r = clamp((t - t0) / fade) if fade else 1; fr[:] = im if r >= 1 else cv2.addWeighted(fr, 1 - r, im, r, 0)
    f.burst = t0; return f
_PO = {}
def pop(t0, txt, x, y, size=150, col=(255, 224, 60), rot=-8, d=9., line=(24, 20, 34), shake=0):
    """吐槽大字：蹦出来，粗白边"""
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        k = (txt, size, col)
        if k not in _PO:
            ft = _font('sans', size); w = int(ft.getlength(txt)) + 90; h = int(size * 1.5) + 40; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g = ImageDraw.Draw(im); a = int(size * .085)
            g.text((45, 10), txt, font=ft, fill=(255, 255, 255, 255), stroke_width=a * 2, stroke_fill=(255, 255, 255, 255)); g.text((45, 10), txt, font=ft, fill=(*col, 255), stroke_width=a, stroke_fill=(*line, 255)); _PO[k] = premul(np.array(im)[..., [2, 1, 0, 3]].copy())
        im = _PO[k]; u = clamp((t - t0) / .22); z = u * (1 + .55 * math.sin(math.pi * u)) if u < 1 else 1 + .015 * math.sin(t * 5); r = math.radians(rot + (shake * math.sin(t * 40) if shake else 0)); c, s = math.cos(r) * z, math.sin(r) * z; h, w = im.shape[:2]
        if z > .05: _put(fr, im, F([[c, -s, x - c * w / 2 + s * h / 2], [s, c, y - s * w / 2 - c * h / 2]]))
    f.pop = (t0, txt); return f
def dark(t0, t1, a0, a1):
    def f(fr, t, sh): fr[:] = (fr * (1 - (a0 + (a1 - a0) * seg(t, t0, t1)))).astype(np.uint8)
    return f
def flash(t0, d=.12, a=.6):
    def f(fr, t, sh):
        u = (t - t0) / d
        if 0 <= u < 1: cv2.addWeighted(fr, 1, np.full_like(fr, 255), a * (1 - u), 0, dst=fr)
    return f
def glowat(x, y, r, col, a, fl=0.):
    def f(fr, t, sh): z, ox, oy = sh.mat(t); yt.spot(fr, x * z + ox, y * z + oy, r * z, col, a * (1 + fl * (.6 * math.sin(t * 7) + .4 * math.sin(t * 17))))
    return f
def dust(t0, x, y, r=90, n=12, col=(190, 165, 130), life=.9, seed=1, a=.6):
    R = np.random.RandomState(seed); A = [(R.uniform(-1, 1), R.uniform(.1, 1.), R.uniform(.5, 1.)) for _ in range(n)]
    def f(fr, t, sh):
        u = (t - t0) / life
        if not 0 <= u < 1: return
        z, ox, oy = sh.mat(t); e = 1 - (1 - u) ** 2; im = np.zeros((H // 4, W // 4), F)
        for p, b, q in A: cv2.circle(im, (int(((x + p * r * 1.7 * e) * z + ox) / 4), int(((y - b * r * e) * z + oy) / 4)), max(1, int(r * q * (.25 + .5 * e) * z / 4)), (1 - u) ** 1.2 * a, -1)
        im = cv2.resize(cv2.GaussianBlur(im, (0, 0), 4), (W, H))[..., None]; fr[:] = (fr * (1 - im) + F(col[::-1]) * im).astype(np.uint8)
    return f


# ---------------------------------------------------------------- 片名：粗黑体，血红，压在画面底下
def title_img(txt, size=340, col=(255, 214, 40)):
    f = _font('sans', size); gap = -int(size * .02); w = int(sum(f.getlength(c) + gap for c in txt)) + 200; h = int(size * 1.6) + 60; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g = ImageDraw.Draw(im); P = []; x = 100
    for i, c in enumerate(txt): P.append((x, 20 + (12 if i % 2 else -6), c)); x += f.getlength(c) + gap
    for dy, sw, cl in ((16, 40, (40, 16, 40)), (0, 40, (255, 255, 255)), (0, 24, (200, 32, 24)), (0, 0, col)): [g.text((a, b + dy), c, font=f, fill=(*cl, 255), stroke_width=sw, stroke_fill=(*cl, 255)) for a, b, c in P]
    return premul(np.array(im)[..., [2, 1, 0, 3]].copy())
_TI = {}
def draw_title(fr, txt, t, y=610):
    if t < 0: return
    if txt not in _TI: _TI[txt] = title_img(txt)
    im = _TI[txt]; u = clamp(t / .26); z = (u * (1 + .5 * math.sin(math.pi * u)) if u < 1 else 1.) + .012 * t; a = clamp(t / .06); im = (im * a).astype(np.uint8) if a < 1 else im; h, w = im.shape[:2]; _put(fr, im, F([[z, 0, W / 2 - z * w / 2], [0, z, y - z * h * .1]]))


# ---------------------------------------------------------------- 合成一帧
def frame(sh, t, T0=0.):
    if not hasattr(sh, 'im'): sh.prep()
    fr = cv2.warpAffine(sh.im, sh.bgM(t), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    for f in sh.props: f(fr, t, sh)
    for m in sh.men: draw_man(fr, sh, m, t)
    for f in sh.fx: f(fr, t, sh)
    fr = cv2.multiply(fr, vig(sh.vig), scale=1 / 255.)
    for f in sh.post: f(fr, t, sh)
    if sh.title: draw_title(fr, sh.title[1], t - sh.title[0])
    
    if sh.fade and t > sh.dur - sh.fade: fr = (fr * (1 - (t - sh.dur + sh.fade) / sh.fade)).clip(0, 255).astype(np.uint8)
    for a, b, tx in sh.subs:
        if a <= t < b: im = sub_img(tx); _put(fr, im, F([[1, 0, W / 2 - im.shape[1] / 2], [0, 1, 925]]))
    return fr
yt.frame = frame


def bake(fn, out, **k):
    """渲染器的 .bin → 底图 jpg + 深度/材质"""
    import sys; sys.path.insert(0, '/root/w/rt'); import post
    os.makedirs(PD, exist_ok=True); im = post.finish(fn, '/tmp/_b.png', **k); G, I, fg = post.load(fn); cv2.imwrite(f'{PD}/{out}.jpg', im, [1, 95]); np.savez_compressed(f'{PD}/{out}.npz', z=G[::2, ::2, 9].astype(np.float16), m=G[::2, ::2, 10].astype(np.int8)); return im


def edges(fn, out):
    """从立体数据里取轮廓，给色块背景补漫画线"""
    import sys; sys.path.insert(0, '/root/w/rt'); import post
    G, I, fg = post.load(fn); G = G if G.shape[1] == 1920 else np.dstack([cv2.resize(G[..., i], (1920, 1080), interpolation=cv2.INTER_LINEAR) for i in range(11)]); z = np.log(G[..., 9]); z = cv2.GaussianBlur(z, (0, 0), .8); n = cv2.GaussianBlur(G[..., 6:9], (0, 0), 1.4); m = G[..., 10]; dz = np.abs(cv2.Laplacian(z, cv2.CV_32F, ksize=3)); dn = np.sqrt(sum(cv2.Sobel(n[..., i], cv2.CV_32F, 1, 0) ** 2 + cv2.Sobel(n[..., i], cv2.CV_32F, 0, 1) ** 2 for i in range(3)))
    e = np.maximum(np.clip((dz - .04) / .08, 0, 1), np.clip((dn - 2.0) / 1.0, 0, 1)); far = np.exp(-(G[..., 9] / 26)); e = e * (.25 + .75 * far) * (m >= 0); k = np.clip(3.6 - G[..., 9] * .06, 1.6, 3.4); e1 = cv2.GaussianBlur(cv2.dilate(e, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))), (0, 0), 1.3); e1 = np.clip((e1 - .22) / .4, 0, 1); cv2.imwrite(out, (np.clip(e1, 0, 1) * 255).astype(np.uint8))
