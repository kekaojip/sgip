# -*- coding: utf-8 -*-
"""《朕的豆包》新画风   python3 film2.py time | sheet 图.jpg | at 图.jpg 镜头:秒 … | part 起 止 段.mp4 | snd"""
import sys, os
import cv2, numpy as np, math
from stage import *
from phone import Chat, back, ras
import yt
from yt import story, cli
from qin import *
from kit import cr
from yt import _put
import film_zhen as V1
LINES = V1.LINES
LOOK = dict(aR=-1.35, eR=-1.7, pitch=.10)
GL = (34, -112, 78, .95)      # 手机照脸


def spr(fn, w, h, kc=(.8, .7, .6), bl=0., ss=1.):
    """旧道具拿来压暗用"""
    c = {}
    def f(fr, sh, t, x, y, rot, z, ax=.5, ay=.5):
        if 'i' not in c:
            i = ras(fn, w, h); g = i[..., :3].mean(-1, keepdims=True); i[..., :3] = np.clip((g * .45 + i[..., :3] * .55) * np.float32(kc[::-1]) * np.linspace(1.05, .6, h)[:, None, None], 0, 255).astype(np.uint8); c['i'] = cv2.GaussianBlur(i, (0, 0), bl) if bl else i
        q, ox, oy = sh.mat(t); im = c['i']; a = math.radians(rot); k = q * z; C, S = math.cos(a) * k, math.sin(a) * k; X, Y = x * q + ox, y * q + oy; px, py = ax * w, ay * h; _put(fr, im, np.array([[C, -S, X - C * px + S * py], [S, C, Y - S * px - C * py]], np.float32))
    return f
def flyp(p, x, y, vx, vy, w0, t0, z=1., g=2400): return lambda fr, t, sh: t >= t0 and p(fr, sh, t, x + vx * (t - t0), y + vy * (t - t0) + g * (t - t0) ** 2 / 2, w0 * (t - t0), z)


def book(fr, t, sh):
    """天书：四个字顺着竹简的透视写上去"""
    im = np.zeros((420, 900), np.uint8); f = yt._font('serif', 210)
    from PIL import Image, ImageDraw
    if not hasattr(book, 'I'):
        L = [Image.new('L', (900, 420), 0) for _ in (0, 1)]
        for i, c in enumerate('亡秦者胡'): ImageDraw.Draw(L[i == 3]).text((20 + i * 218, 56), c, font=f, fill=255)
        r = yt.noise(420, 900, 4, 9) * .22 + yt.noise(420, 900, 30, 2) * .2 + 1.05; book.I = [np.clip(np.array(l) * np.clip(r, .35, 1), 0, 255).astype(np.uint8) for l in L]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [900, 0], [900, 420], [0, 420]]), np.float32(BOOKQ)); A = np.vstack([sh.bgM(t), [0, 0, 1]]) @ M
    for l, c, a in zip(book.I, ((16, 14, 22), (18, 22, 165)), (.88, .95)): k = cv2.warpPerspective(l, A, (W, H))[..., None].astype(np.float32) / 255 * a; fr[:] = (fr * (1 - k) + np.float32(c) * k).astype(np.uint8)
BOOKQ = [[440, 590], [1290, 520], [1330, 850], [380, 900]]


def pills(fr, t, sh, x0=640, y0=1010, x1=985, y1=690):
    for i in range(3):
        q = .15 + i * .5; u = (t - q) / .32
        if 0 <= u <= 1: z, ox, oy = sh.mat(t); x = (x0 + (x1 - x0) * u) * z + ox; y = (y0 + (y1 - y0) * u - 150 * math.sin(math.pi * u)) * z + oy; cv2.circle(fr, (int(x), int(y)), 44, (12, 11, 14), -1, cv2.LINE_AA); cv2.circle(fr, (int(x), int(y)), 37, (22, 26, 128), -1, cv2.LINE_AA); cv2.ellipse(fr, (int(x - 9), int(y - 12)), (15, 10), -30, 0, 360, (92, 128, 220), -1, cv2.LINE_AA)


def build():
    S = []; add = lambda *a, **k: S.append(Shot(*a, **k)) or S[-1]; Y = 'ying'; ph = dict(holdR=phoneb, fR='fist', glow=GL)
    MW = motes(40, (255, 200, 130)); MC = motes(40, (170, 200, 235), seed=3); EM = motes(60, (255, 130, 50), v=(14, -34), r=(1.2, 3.6), a=.8, seed=5); ASH = motes(70, (190, 180, 165), v=(-44, 14), r=(1.4, 5), a=.55, seed=7); SND = motes(80, (235, 180, 120), v=(70, 6), r=(1.2, 4), a=.5, seed=8)
    SORRY = lambda pre, **k: Chat([(-9, 'me', pre), (.75, 'ai', '您说得对，'), (1.35, 'ai', '是我记错了')], dots=.5, **k)
    # 0 大殿全景：满朝低着头，御座上的人在看手机
    row = lambda xs, y, h, f, **k: [P(('chen', 'chen2')[i % 2], x, y, h, [(0, dict(psi=16, pitch=-.45, eo=0, sm=-.1, aR=-.9, eR=-1.2, aL=-.8, eL=-1.2)), (.8, dict(eo=1, pitch=-.1, es=1.25, br=.5))], face=f, L=dict(key=(-.8 * f, -.35)), **k) for i, x in enumerate(xs)]
    add('0', 2.0, 'hall0', push(960, 560, 1.0, 1.18), [P(Y, 960, 712, 262, [(0, dict(psi=10, sm=.7, **LOOK)), (1.2, dict(sm=1))], holdR=phoneb, fR='fist', glow=(34, -112, 90, 1.), shadow=0)] + row((560, 390, 170), 930, 420, 1, gray=.25) + row((1360, 1530, 1750), 930, 420, -1, gray=.25), zoom=(1., 1.18), zc=(960, 560), ex=.92, fx=[glowat(980, 545, 150, (120, 215, 235), .30), MW, back('chen', 250, 1010, 230, 7), back('chen', 1010, 1110, 210, 7), back('chen', 1690, 1010, 230, 7, side=-1)], vig=.7)
    # 1 脸：屏幕光照着
    add('1', 1.7, 'hall3', push(960, 420, 1.5, 1.56), [head(Y, 1010, 500, 300, [(0, dict(psi=14, sm=.2, **LOOK)), (.5, dict(psi=2, br=.6, tilt=-.10, sm=-.5)), (1.1, dict(psi=10, eo=-1, sm=1.1, tilt=.1))], **ph)], bb=9, ex=.62, fx=[MW], vig=.75)
    # 2 绕柱
    def lap(who, d, K, **k):
        o = []
        for n, (a_, b_, x0, x1, y, h, f, fr_) in enumerate(((d - .9, d, 420, 1560, 1210, 720, 1, 1), (d, d + .92, 1500, 560, 1035, 560, -1, 0), (d + .92, d + 1.84, 420, 1560, 1210, 720, 1, 1), (d + 1.84, d + 2.8, 1500, 560, 1035, 560, -1, 0))):
            o.append((fr_, P(who, x0, y, h, [(0, dict(lean=.16, aR=-.9, eR=-1.2, aL=.7, eL=-1.)), (0, K)], go=[(a_, x0), (b_, x1)], face=[(0, -f), (max(a_, .0), f)] if n else f, show=(a_ + (.001 if n else 0), b_), occ=None if fr_ else 4.55, L=dict(key=(-.8, -.4)), **k)))
        return o
    G_ = lap('jing', 1.02, dict(ba=1, mo=.4, sm=-.6, aR=-1.5, eR=-.2), holdR=dagger, fR='fist') + lap('yingb', .62, dict(es=1.25, br=.8, mo=.5, mw=.7, sm=-.2)); G_ = [m for q, m in sorted(G_, key=lambda q: q[0])]
    add('2', 2.7, 'hall4', push(960, 540, 1.05, 1.16), G_, zoom=(1.02, 1.10), lt='hall', ex=.85, fx=[dust(.62, 1560, 1050, 110, seed=1), dust(1.54, 480, 1050, 110, seed=2), MW], vig=.68)
    # 3 满朝不敢动，眼珠子跟着转
    E_ = [(0, dict(psi=20, lx=3.4, es=1.22, br=.8, sm=-.2)), (.7, dict(psi=-18, lx=-3.4)), (1.4, dict(psi=20, lx=3.4)), (2.0, dict(psi=-6))]
    add('3', 2.2, 'hall2', push(960, 480, 1.25, 1.3), [head('chen2', 1010, 440, 95, E_, bl=2.5, dark=.55), head('chen', 1330, 430, 100, E_, bl=2, dark=.6), head('chen', 640, 470, 120, E_, dark=.75, bl=1), head('zhao', 1610, 480, 165, E_, dark=.9), head('chen2', 330, 560, 300, E_, L=dict(key=(.8, -.4)))], bb=5, ex=.55, lt='hall', fx=[MW], vig=.72)
    # 4 豆包喊
    add('4', 2.1, 'hall4', push(700, 540, 1.6, 1.6, 1200), [], bb=14, ex=.8, fx=[Chat([(.0, 'me', '救朕！'), (.45, 'ai', '剑{！！！}'), (.95, 'ai', '在您{背上！！}')], dots=.2, rot=-8, z=(1.02, 1.14), dim=.35), zoomblur(.45, .25, .08), zoomblur(.95, .4, .13)], shake=[(.45, 14), (.95, 24)], lt='hall')
    # 5 拔剑
    A5 = [(0, dict(psi=16, es=1.2, aR=1.6, eR=-1.8)), (.42, dict(aR=-2.7, eR=-.2, ba=.8, es=1)), (.60, dict(aR=-1.35, eR=-.05, lean=.2, sm=-.5, mo=.6)), (1.15, dict(sm=1.4, ba=0, eo=-1, mo=0, lean=-.05, aR=-2.2, eR=-.2))]
    add('5', 1.7, 'hall0', push(960, 560, 1.5, 1.62), [P('jing', 1500, 1290, 960, [(0, dict(psi=18, ba=1, aR=-1.4, eR=-.2, lean=.1)), (.62, dict(es=1.35, br=1, mo=.5, sm=-.3, lean=-.3, aR=-1.6, aL=1.6))], face=-1, go=[(0, 1420), (.6, 1420), (1.1, 1720)], L=dict(key=(-.8, -.4), rs=-1)), P('yingb', 640, 1330, 1080, A5, fR='fist', show=(0, .41)), P(Y, 640, 1330, 1080, A5, fR='fist', holdR=swordh, show=(.411, 9))], bb=6, ex=.6, zoom=(1., 1.08), fx=[flash(.60, .12, .7), zoomblur(.58, .45, .16, 1050, 520), MW], shake=[(.62, 26)], lt='hall')
    # 6 走哪都带着
    add('6', 2.4, 'hall1', push(960, 560, 1.12, 1.16, 1010), [P(Y, 1000, 1240, 900, [(0, dict(psi=8, sm=.5, pitch=.1, aL=.2)), (1.2, dict(psi=-18)), (1.8, dict(psi=10))], go=[(0, 1040), (2.6, 1500)]), P('zhao', 520, 1200, 800, [(0, dict(psi=16, aR=-.8, eR=-.5, aL=-.2, eL=-.3, lean=.05, pitch=-.2, sm=.5))], go=[(0, 480), (2.6, 940)], holdR=cushion, dark=.8)], bb=3, ex=.7, lt='hall', fx=[MW], zoom=(1, 1.04))
    # 7 片名
    add('7', 2.0, 'hall5', push(960, 470, 1.02, 1.10), [head(Y, 960, 400, 300, [(0, dict(psi=0, sm=-.15, ba=.45, pitch=.05, aR=-1.35, eR=-1.7))], holdR=phoneb, fR='fist', glow=(26, -100, 95, 1.05), L=dict(kc=(.92, .74, .62), sh=(.24, .21, .25)))], ex=.42, tint=(1.05, .8, .75), title=(.12, '朕的豆包'), shake=[(.27, 26)], zoom=(1., 1.07), fx=[MW], vig=.85, lt='throne')
    # 8 过肩：两个将军
    add('8', 2.2, 'hall2', push(960, 520, 1.12, 1.18), [head('wang', 960, 420, 128, [(0, dict(psi=-10, pitch=-.3)), (1.1, dict(pitch=0, br=.3))]), head('lixin', 1470, 440, 128, [(0, dict(psi=10, pitch=-.3, sm=.5)), (1.2, dict(pitch=0, br=.5, sm=.9))], face=-1)], ex=.72, bb=2, lt='hall', fx=[MW, back(Y, 380, 800, 330, 5)], vig=.7)
    # 9 六十万
    add('9', 1.7, 'hall2', push(960, 520, 1.3, 1.34), [], bb=16, ex=.75, lt='hall', fx=[Chat([(0, 'me', '灭楚要多少兵'), (.65, 'ai', '{六十万}。/少了打不下来')], dots=.4, x=1130, rot=4, dim=.35), back(Y, 230, 830, 440, 9)])
    # 10 二十万
    add('10', 2.6, 'hall1', push(960, 520, 1.25, 1.32), [head('wang', 360, 520, 170, [(0, dict(psi=16, br=.8, es=1.15)), (1.1, dict(eo=0, sm=-.6, pitch=-.4))], dark=.7, bl=1.5), head('lixin', 1640, 520, 160, [(0, dict(psi=14, sm=.7)), (1.3, dict(sm=1.1, br=.4))], face=-1, dark=.7, bl=1.5), head(Y, 990, 500, 262, [(0, dict(psi=8, ba=.5, sm=-.2, aL=1.9, eL=.3, aR=-.6, eR=-1.4)), (.35, dict(aL=1.2, eL=1.2)), (.7, dict(aL=1.9, eL=.3)), (1.4, dict(aL=.4, eL=-.3, eo=-1, sm=1.3, tilt=.1))], face=-1, talk=[(.1, 2.3)], holdR=phoneb, fR='fist')], bb=8, ex=.6, lt='hall', fx=[MW])
    # 11
    add('11', 2.5, 'hall3', push(960, 480, 1.3, 1.34), [], bb=16, ex=.7, lt='hall', fx=[SORRY('二十万就够', rot=-5, dim=.4)])
    # 12 去了二十万，跑回来
    RUN = lambda k: dict(lean=.16 * k, aR=-.9, eR=-1.2, aL=.7, eL=-1.); XS = ((180, 930, 470), (520, 980, 540), (930, 940, 480), (1240, 1130, 760), (1600, 960, 510)); X2 = ((1500, 930, 480), (1900, 1000, 560), (2300, 950, 500), (2050, 1230, 860), (2700, 970, 520), (3000, 1010, 560))
    go_ = [P('bing', x, y, h, [(0, dict(RUN(.8), sm=-.3, br=.3))], go=[(0, x), (1.35, x + 760 * h / 500)], show=(0, 1.35), dark=.55) for x, y, h in XS]; bk = [P('bing2', x, y, h, [(0, RUN(1.2)), (.1, dict(mo=.5, es=1.3, br=1, sm=-.3, aR=-2.4 + .4 * (i % 2), aL=2.3))], go=[(0, x + 200), (1.3, x), (3.2, x - 1500 * h / 500)], face=-1, show=(1.3, 9), dark=.8) for i, (x, y, h) in enumerate(X2)]
    add('12', 3.0, 'field0', push(960, 520, 1.06, 1.16, 900), go_ + bk, zoom=(1, 1.06), ex=.9, fx=[ASH, dust(1.28, 1700, 1050, 260, 18, seed=3), dust(1.7, 1300, 1080, 200, seed=4), dust(2.2, 800, 1080, 220, seed=5), flash(1.28, .12, .35), zoomblur(1.28, .5, .12)], shake=[(1.3, 22)], vig=.7)
    # 13 睡不着
    DSK = dict(occ=5.15)
    add('13', 2.6, 'study0', push(960, 560, 1.04, 1.18), [P('yingn', 960, 1010, 560, [(0, dict(psi=-8, br=.35, sm=-.05, aL=-.2)), (.9, dict(psi=6, pitch=.2)), (1.6, dict(eo=0, pitch=-.1)), (2.2, dict(eo=1))], shadow=0, **DSK)], zoom=(1.04, 1.18), ex=1., fx=[glowat(1300, 610, 330, (255, 170, 80), .20, .12), MC], vig=.66)
    # 14 两千年后
    add('14', 2.8, 'study1', push(1060, 480, 1.25, 1.32), [head('yingn', 860, 500, 290, [(0, dict(psi=14, sm=.1, **LOOK)), (.9, dict(br=.6)), (1.0, dict(psi=16, eo=-1, sm=1.2, tilt=.12)), (2.4, dict(eo=1))], talk=[(.2, 2.2)], **ph)], bb=7, ex=.8, fx=[MC], vig=.72)
    # 15 天天有人冒充您
    sms = Chat([(.25, 'sms', '我是{秦始皇}/其实我没死/给我打{50}块钱/我封你做大将军')], head='陌生号码', sleeve='#2a3444', trim='#1c2430', rot=5, dim=.5)
    add('15', 3.4, 'mod0', push(1050, 560, 1.1, 1.24, 1160), [P('xuesheng', 900, 1290, 940, [(0, dict(psi=16, aR=-1.0, eR=-.7, aL=-1.0, eL=-.6, lean=.1, sm=.6))], show=(0, 1.35), dark=.95)], ex=.95, bb=1.2, fx=[lambda fr, t, sh, c=sms: t > 1.35 and c(fr, t - 1.35, sh), motes(26, (150, 220, 235), seed=9)], vig=.7); S[-1].chat = None
    # 16 诛九族
    add('16', 1.9, 'study1', [(0, (1060, 480, 1.3)), (.45, (1060, 480, 1.3)), (.62, (1020, 480, 1.6)), (2, (1020, 480, 1.64))], [head('yingn', 940, 500, 330, [(0, dict(psi=8, es=1.35, br=.7, sm=0, **LOOK)), (.5, dict(ba=1.3, es=1, sm=-.9, mo=.9, tilt=.05, psi=2, sq=1.12)), (1.45, dict(mo=.0))], talk=[(.5, 1.4)], **ph)], bb=8, ex=.7, fx=[zoomblur(.5, .5, .15, 940, 480), MC], shake=[(.55, 18)], zoom=(1., 1.12), vig=.78)
    # 17 献仙丹
    add('17', 2.9, 'dan0', push(960, 560, 1.05, 1.14), [P('fang', 470, 1190, 820, [(0, dict(psi=18, kn=1, aR=-1.3, eR=-.35, aL=-1.2, eL=-.3, eo=.8, sm=.9, pitch=.2)), (1.4, dict(eo=-1, sm=1.1))], holdR=tray), P(Y, 1470, 1290, 960, [(0, dict(psi=14, sm=.2)), (.7, dict(aR=-1.5, eR=-.5, lean=.1)), (1.7, dict(sm=.6, br=.3))], face=-1, holdR=phoneb, fR='fist', L=dict(key=(-.55, .8), rs=-1))], ex=.9, zoom=(1, 1.06), fx=[EM, glowat(960, 900, 620, (255, 130, 50), .22, .2), flash(1.55, .16, .75)], vig=.7)
    # 18 有毒
    add('18', 2.5, 'dan1', push(900, 540, 1.3, 1.36), [], bb=16, ex=.8, fx=[Chat([(-9, 'pill', ''), (.55, 'ai', '这是{水银}'), (1.15, 'ai', '{有毒}，别吃')], dots=.4, rot=6, x=1010, dim=.35), EM])
    # 19 人家说能长生
    add('19', 2.1, 'dan1', push(960, 540, 1.1, 1.18), [head('fang', 420, 560, 185, [(0, dict(psi=20, sm=1, aR=-1.1, eR=-1.5, aL=-1.1, eL=-1.5))] + [(.3 + i * .28, dict(pitch=-.45 if i % 2 else .1, eo=-1)) for i in range(6)], dark=.8, bl=1), head(Y, 1250, 480, 285, [(0, dict(psi=-6, br=.3, sm=-.2, **LOOK)), (.5, dict(psi=16, ba=.4)), (1.3, dict(tilt=-.06))], face=-1, talk=[(.1, 1.8)], L=dict(key=(-.55, .8), rs=-1), **ph)], bb=5, ex=.8, fx=[EM])
    # 20
    add('20', 2.4, 'dan0', push(960, 640, 1.4, 1.46), [], bb=16, ex=.8, fx=[SORRY('人家说能长生', rot=-6, dim=.4), EM])
    # 21 一天三颗
    K = [(0, dict(psi=6, sm=.4, pitch=.1))]
    for i in range(3): q = .15 + i * .5; K += [(q, dict(mo=.75, eo=1)), (q + .30, dict(mo=.02, eo=0)), (q + .44, dict(eo=.7))]
    add('21', 2.1, 'dan0', push(960, 600, 1.35, 1.42), [head(Y, 960, 520, 330, K + [(1.62, dict(eo=-1, sm=1.4, sq=1.1, tilt=.1))], L=dict(key=(.1, .9), sh=(.27, .25, .27)))], bb=9, ex=.75, fx=[pills, EM], zoom=(1, 1.08), vig=.78)
    # 22 天书
    add('22', 2.9, 'study3', [(0, (820, 700, 1.15)), (1.4, (880, 710, 1.25)), (2.9, (1130, 700, 1.75))], [], ex=.95, fx=[book, glowat(1720, 760, 700, (255, 170, 80), .16, .15), MW], vig=.8, lt='study')
    # 23 胡是谁
    add('23', 1.7, 'hall5', push(1100, 420, 1.35, 1.42), [head(Y, 830, 510, 300, [(0, dict(psi=12, br=.35, sm=0, **LOOK)), (.7, dict(tilt=.2, br=1, ba=0, sm=-.4))], talk=[(.2, 1.4)], **ph)], bb=8, ex=.55, lt='throne', fx=[MW])
    # 24 胡亥踩鞋
    shoe = [spr(V1.shoep(c), 140, 60, (.75, .62, .52)) for c in ('#4f5a68', '#6a5a50', '#5c4672', '#4f5a68', '#6a5a50')]
    def shoes(fr, t, sh): [p(fr, sh, t, 500 + i * 250, 985, 0, 1.45, .5, 1.) for i, p in enumerate(shoe)]
    h = P('hai', 300, 975, 560, [(0, dict(psi=12, eo=-1, sm=1.2, mo=.4, aR=-1.8, aL=1.7))], go=[(0, 260), (.45, 500), (.85, 750), (1.27, 1000), (1.69, 1250), (2.11, 1500)], hop=[(.10 + i * .42, .32) for i in range(5)], L=dict(kc=(1.1, .92, .74)))
    add('24', 2.7, 'hall0', push(900, 760, 1.45, 1.5, 1000, 760), [h], props=[shoes], ex=.72, bb=2.5, zoom=(1, 1.03), lt='hall', fx=[dust(.50 + i * .42, 500 + i * 250, 985, 60, 7, seed=i) for i in range(5)] + [MW, back("chen", 1760, 1000, 250, 7, side=-1)])
    # 25 朕火了
    add('25', 2.2, 'hall5', [(0, (1100, 420, 1.35)), (.35, (1100, 420, 1.35)), (.5, (1000, 430, 1.6)), (2.4, (1000, 430, 1.66))], [head(Y, 940, 510, 335, [(0, dict(psi=8, ba=.6, sm=-.4, **LOOK)), (.35, dict(ba=1.3, mo=.95, sm=-.9, psi=2, lean=.05, sq=1.12)), (1.9, dict(mo=.05))], talk=[(.35, 1.9)], **ph)], bb=8, ex=.5, tint=(1.1, .8, .75), lt='throne', fx=[zoomblur(.36, .5, .15, 940, 480), MW], shake=[(.4, 20)], zoom=(1, 1.1), vig=.8)
    # 26
    add('26', 2.4, 'hall5', push(1000, 430, 1.4, 1.46), [], bb=16, ex=.6, lt='throne', fx=[SORRY('明明是胡人', rot=4, x=1120, dim=.35), back(Y, 220, 840, 440, 9)])
    # 27 砌墙
    def brick(P_, O, ink, G, E): P_('M-26 36h52v28h-52Z', '#8a785e', ink, 2.2); P_('M-26 50h52', None, '#3a3026', 1.6)
    CK = [(0, dict(psi=14, pitch=-.35, aR=-1.0, eR=-.8, aL=-1.0, eL=-.8, lean=.14, sm=-.5, eo=.6))]
    add('27', 3.8, 'wall0', push(900, 560, 1.22, 1.02, 960, 540), [P('bing', x, y, h, CK, go=[(0, x), (4, x - v)], face=-1, holdR=brick, dark=d, gray=.3, bl=b) for x, y, h, v, d, b in ((1240, 900, 260, 150, .75, 0), (1480, 930, 300, 170, .75, 0), (1760, 965, 345, 190, .75, 0), (2060, 1010, 410, 230, .7, 0), (1560, 1330, 900, 480, .42, 2.5))], ex=.88, zoom=(1.08, 1.), fx=[motes(60, (225, 190, 140), v=(-50, 8), r=(1.2, 4.5), a=.45, seed=11)], vig=.68)
    # 28 那天夜里
    add('28', 2.4, 'study0', push(960, 600, 1.35, 1.5), [P('yingn', 960, 1120, 760, [(0, dict(psi=14, br=.4, sm=-.2, pitch=-.45)), (.9, dict(psi=-8, pitch=-.1)), (1.45, dict(psi=12, pitch=-.5, aR=-.5, eR=-.8))], shadow=0, glow=(16, -92, 78, .8), L=dict(kc=(.72, .62, .56), sh=(.20, .24, .34)), **DSK)], ex=.55, tint=(.8, .95, 1.2), zoom=(1., 1.08), fx=[glowat(1060, 850, 300, (110, 215, 235), .45, .05), MC], vig=.8)
    # 29 朕是怎么死的
    add('29', 2.4, 'study1', push(1060, 480, 1.5, 1.6), [head('yingn', 760, 560, 440, [(0, dict(psi=12, br=.6, sm=-.15, aR=-1.35, eR=-1.7, pitch=.05)), (1.2, dict(es=1.4, br=1, mo=.7)), (1.8, dict(mo=.02))], holdR=phoneb, fR='fist', glow=(30, -104, 92, 1.1), talk=[(.3, 1.6)], L=dict(kc=(.60, .54, .52), sh=(.14, .17, .25)))], bb=10, ex=.35, zoom=(1, 1.10), fx=[MC], vig=.85)
    # 30 它说（赵高从暗处露出来）
    add('30', 4.6, 'study0', push(700, 520, 1.5, 1.6), [head('zhao', 360, 500, 270, [(0, dict(psi=16, sm=.1, eo=.8)), (3.0, dict(sm=1.0, eo=.6))], show=(1.8, 9), dark=[(1.8, 0.), (3.0, .72)], L=dict(kc=(.62, .60, .66), sh=(.12, .14, .20), rim=(150, 215, 235), rs=1))], bb=10, ex=.35, post=[Chat([(.1, 'me', '朕怎么死的'), (.9, 'ai', '49岁，死在{沙丘}'), (2.3, 'ai', '遗诏让{赵高}改了')], dots=.6, x=1180, rot=3, sleeve='#8f8a80', trim='#6e211d', dim=.0, glow=.22)], vig=.85)
    # 31 掀桌
    tb = spr(V1.tablep, 660, 230, (.55, .42, .36), 3); sl = spr(V1.slip, 180, 60, (.8, .66, .5)); pb = spr(V1.phonep, 112, 192, (.6, .8, .85))
    add('31', 2.6, 'study1', [(0, (1060, 480, 1.2)), (.4, (1060, 480, 1.2)), (.56, (980, 480, 1.38)), (2.6, (980, 480, 1.46))], [head('yingn', 900, 470, 245, [(0, dict(psi=12, ba=.9, sm=-.6, es=1.2, aR=-.6, aL=-.6)), (.28, dict(hy=8, aR=-.8, aL=-.8, eR=-.2, eL=-.2)), (.44, dict(hy=0, aR=-2.0, eR=-.3, aL=1.85, eL=.3, mo=.9, sm=-.9, ba=1.2)), (1.3, dict(aR=-1.4, eR=-.4, aL=-.3, lean=.1)), (2.1, dict(mo=.1))], talk=[(1.2, 2.2)], L=dict(sh=(.20, .24, .34)))], bb=5, ex=.7, zoom=(1, 1.08), shake=[(.45, 30)], fx=[lambda fr, t, sh: t < 1.6 and tb(fr, sh, t, 960 + 900 * seg(t, .42, 1.2), 1180 - 640 * math.sin(math.pi * clamp((t - .42) / 1.05)), 190 * seg(t, .42, 1.2), 2.0)] + [flyp(sl, 420 + 90 * i + 560 * (i % 2), 1000, (-1) ** (i + 1) * (260 + 90 * i), -1500 - 120 * i, 300 * (-1) ** i, .44, 1.7) for i in range(6)] + [flyp(pb, 1100, 960, 260, -1300, 420, .44, 1.1), zoomblur(.42, .5, .15, 900, 480), MC], vig=.76)
    # 32 摔裂了，还在笑
    add('32', 3.0, 'study0', push(1500, 940, 1.9, 2.0), [], bb=6, ex=.7, tint=(.85, .95, 1.15), fx=[Chat([(-9, 'me', '朕不会死'), (1.0, 'ai', '您说得对，'), (1.75, 'ai', '是我记错了')], dots=.7, crack=True, rot=13, z=(.98, 1.10), sleeve=None, dim=.35, enter=False)], vig=.8, lt='study')
    # 33 病在半路上
    add('33', 2.9, 'dune0', push(1000, 560, 1.02, 1.20, 1080, 560), [P('bing', 560, 905, 300, [(0, dict(psi=16, pitch=-.35, sm=-.5))], dark=.6, gray=.3), P('bing', 1690, 930, 320, [(0, dict(psi=16, pitch=-.35, sm=-.5))], face=-1, dark=.6, gray=.3), P('chen', 760, 935, 330, [(0, dict(psi=12, sm=-.3)), (1.1, dict(br=.8, psi=18))], dark=.7), head('zhao', 270, 520, 250, [(0, dict(psi=16, sm=-.1)), (1.4, dict(psi=-6, lx=3)), (1.5, dict(sm=1.3, eo=-1))], face=1, dark=.9, L=dict(key=(-.9, -.2), sh=(.30, .22, .27)))], zoom=(1., 1.12), zc=(1150, 560), fx=[SND, glowat(1010, 480, 260, (255, 160, 70), .25, .2)], vig=.7)
    # 34 这是哪
    def bed(R, hx, hy, K, r=1.22, **k): sc = R / 66.5; d = 318 * sc; m = P('yingo', hx - d * math.sin(r), hy + d * math.cos(r), 300 * sc, K, rot=[(0, r), (9, r)], face=-1, shadow=0, ocm=(3,), L=dict(dict(key=(-.7, .55)), **k.pop('L', {})), **k); m.sk = 1.; return m
    QS = {R: spr(V1.quiltq, 850, 340, (.80, .50, .46), 1.2 if R < 300 else 4) for R in (165, 230, 330)}
    def quilt(R, x, y, rot, z): return lambda fr, t, sh: QS[R](fr, sh, t, x, y + 3 * math.sin(t * 2), rot, z, .93, .35)
    WK = dict(psi=10, eo=.55, sm=-.3, br=.5, aR=.1, aL=.1); BX, BY = 1500, 700
    add('34', 2.0, 'car1', push(960, 560, 1.03, 1.16, 1080, 600), [bed(165, BX, BY, [(0, dict(WK, eo=0)), (.5, dict(eo=.55)), (1.0, dict(psi=16))], talk=[(.7, 1.6)])], zoom=(1.03, 1.16), zc=(1080, 600), ex=.82, fx=[quilt(165, 1345, 740, -8, 1.05), SND, MW], vig=.72, lt='car')
    # 35 沙丘
    SK = dict(crack=True, sleeve='#7f7a72', trim='#5a2420')
    add('35', 2.0, 'car0', push(700, 500, 1.3, 1.34), [], bb=16, ex=.8, fx=[Chat([(0, 'me', '这是哪'), (1.0, 'ai', '{沙丘}')], dots=.6, rot=-4, dim=.35, **SK)], vig=.75, lt='car')
    # 36 你早就知道
    add('36', 2.2, 'car1', push(1300, 640, 1.55, 1.7, 1320), [bed(330, 1010, 520, [(0, dict(WK, es=1.5, eo=1, br=1, psi=12, mo=.8)), (1.0, dict(eo=.8, sm=-.5)), (1.6, dict(psi=4))], r=1.02, talk=[(.7, 1.6)], glow=(20, -96, 90, .7), holdR=None)], bb=7, ex=.75, fx=[quilt(330, 730, 700, -20, 1.9), MW], vig=.8, lt='car'); S[-1].men[0].ocm = ()
    # 37 我说过，您纠正我了
    add('37', 3.0, 'car0', push(700, 500, 1.4, 1.46), [], bb=16, ex=.6, fx=[Chat([(-9, 'me', '你早就知道'), (.8, 'ai', '我说过的'), (1.9, 'ai', '您{纠正}我了')], dots=.6, dim=.4, rot=3, x=1120, z=(1.02, 1.12), **SK), back('yingo', 200, 830, 420, 9)], vig=.8, lt='car')
    # 38 传位扶苏
    add('38', 2.6, 'car1', push(1120, 620, 1.35, 1.22, 1060, 590), [bed(230, 1330, 600, [(0, dict(WK, eo=.5)), (.9, dict(psi=16, eo=.65, sm=0)), (1.9, dict(eo=.3, sm=.25))], talk=[(.3, 1.9)], L=dict(kc=(.92, .74, .60)))], zoom=(1.08, 1.0), zc=(1200, 620), bb=3, ex=.85, tint=(.95, .92, .95), fx=[quilt(230, 1120, 670, -10, 1.4), MW], vig=.8, lt='car'); S[-1].men[0].ocm = ()
    # 39 记住了；手一松
    add('39', 2.6, 'car11', push(900, 560, 1.4, 1.46), [], bb=14, ex=.8, fx=[Chat([(-9, 'me', '传位扶苏'), (.55, 'ai', '记住了'), (.95, 'note', '备忘：{扶苏}')], dots=.4, fall=1.75, dim=.35, **SK)], vig=.82, lt='carn')
    # 40 赵高捡起手机
    add('40', 2.2, 'car10', push(860, 600, 1.06, 1.18), [P('zhao', 700, 1290, 900, [(0, dict(psi=14, kn=1, aR=-.5, eR=-.2, pitch=-.55, sm=.1)), (.75, dict(kn=0, aR=-1.35, eR=-1.7, pitch=0)), (1.5, dict(sm=.6))], holdR=phoneb, fR='fist', glow=(34, -112, 85, .95), dark=.95)], ex=.8, zoom=(1, 1.08), fx=[MC], vig=.8, lt='carn')
    # 41 是胡亥
    add('41', 2.4, 'car10', push(900, 480, 1.4, 1.5), [head('hai', 380, 640, 150, [(0, dict(psi=16, sm=.6)), (1.2, dict(eo=-1, sm=1.1))], dark=.6, bl=2), head('zhao', 1040, 500, 340, [(0, dict(psi=12, sm=.1, aR=-1.35, eR=-1.7, pitch=.05)), (.7, dict(psi=3, eo=.6, sm=.9, tilt=.05)), (1.45, dict(sm=1.4, eo=-1, tilt=.14, sq=1.06))], holdR=phoneb, fR='fist', glow=(32, -108, 90, 1.05), talk=[(.3, 1.6)], L=dict(kc=(.55, .58, .68), sh=(.13, .14, .20)))], bb=8, ex=.5, fx=[MC], zoom=(1, 1.08), vig=.85, lt='carn')
    # 42-43
    kz = dict(crack=True, sleeve='#3b2f4c', trim='#5d4b70')
    LAST = Chat([(-9, 'note', '备忘：{扶苏}'), (.1, 'me', '是胡亥'), (1.3, 'ai', '您说得对')], dots=.8, rot=3, x=1120, dim=.4, **kz)
    add('42', 2.3, 'car10', push(860, 520, 1.4, 1.44), [], bb=16, ex=.6, fx=[LAST, back('zhao', 210, 830, 440, 9, rim='#5f8fb8')], vig=.82, lt='carn')
    kw = dict(dots=.4, rot=0, z=(.985, 1.14), dim=.6, enter=False, **kz); base = [(-9, 'me', '是胡亥'), (-9, 'ai', '您说得对')]
    L1 = Chat([(-9, 'note', '备忘：{扶苏}')] + base + [(.45, 'ai', '是我记错了')], **kw); L2 = Chat([(-9, 'note', '备忘：~扶苏~')] + base + [(-9, 'ai', '是我记错了')], **kw); L3 = Chat([(-9, 'note', '备忘：~扶苏~{胡亥}')] + base + [(-9, 'ai', '是我记错了')], **kw)
    add('43', 4.6, 'car10', push(860, 520, 1.44, 1.5), [], bb=16, ex=.5, fade=1.0, vig=.86, lt='carn'); S[-1].fx = [lambda fr, t, sh: (L1 if t < 1.6 else L2 if t < 2.3 else L3)(fr, max(t, .3), sh)]; S[-1].chat = L1
    ADD = {'1': [pop(.55, '就一次', 1540, 330, 150)], '2': [pop(.25, '别追了！', 1560, 180, 120, (255,255,255)), pop(1.15, '站住！', 420, 200, 120, (150, 235, 90), 8)], '3': [pop(.4, '动都不敢动', 1010, 150, 96, (255,255,255), 0)], '5': [pop(.66, '锵！', 1300, 210, 220, (255, 224, 60), -12)], '6': [pop(.5, '御用充电宝', 640, 190, 92, (255,255,255), -5)], '8': [pop(.5, '主战派', 1530, 120, 84, (255, 170, 60), 6), pop(.9, '劝退派', 960, 100, 84, (255,255,255), -5)], '10': [pop(1.35, '朕觉得行', 960, 860 - 760 + 60, 0 or 110)], '12': [pop(.15, '冲啊！', 480, 200, 170, d=1.1), pop(1.45, '快跑!!', 1380, 200, 190, (255, 90, 70), 8, shake=2)], '13': [pop(.9, 'EMO', 1420, 300, 120, (150, 200, 255), 8)], '14': [pop(1.0, '求夸', 1480, 330, 170, (255, 140, 170))], '16': [pop(.52, '诛！', 1640, 250, 250, (255, 60, 40), 10, shake=2)], '17': [pop(.4, '祖传秘方', 480, 150, 100, (150, 235, 90), -6), pop(1.56, '咔嚓', 1010, 330, 120, (255,255,255), 8)], '19': [pop(.55, '大忽悠', 420, 130, 110, (150, 235, 90), -8)], '21': [pop(.45, '一颗', 300, 300, 130), pop(.95, '两颗', 1600, 330, 150, rot=8), pop(1.45, '三颗！', 330, 620, 190, (255, 90, 70))], '23': [pop(.6, '?', 1500, 330, 360, (255, 224, 60), 12)], '24': [pop(.1 + .42 * i, '啪', 560 + 250 * i, 850, 96, (255, 224, 60), -10 + 6 * i, .4) for i in range(5)] + [pop(1.0, '败家子', 1480, 170, 120, (255, 90, 70), 8)], '25': [pop(.5, '放肆！', 1630, 230, 180, (255, 60, 40), 10, shake=2)], '27': [pop(.6, '加班', 420, 830, 150, (255,255,255), -6), pop(1.6, '没加班费', 1330, 190, 130, (255, 90, 70), 6)], '29': [pop(1.2, '慌', 1600, 420, 300, (150, 200, 255), 8)], '31': [pop(.5, '哐!!', 420, 260, 260, (255, 60, 40), -12, shake=3)], '33': [pop(1.5, '有人在笑', 640, 190, 90, (255,255,255), 5)], '36': [pop(.5, '?!', 330, 260, 280, (255, 224, 60), -10)], '41': [pop(1.45, '嘿嘿', 1600, 330, 190, (190, 130, 255), 10)]}
    BUR = {'5': burst(.60, 9, (255, 226, 90), (255, 176, 40), 1050, 480), '16': burst(.50, 9, (255, 120, 90), (235, 52, 40), 940, 500), '21': burst(1.62, 9, (255, 226, 120), (255, 190, 60), 960, 520), '25': burst(.36, 9, (255, 120, 90), (235, 52, 40), 940, 510), '31': burst(.44, 9, (255, 150, 70), (240, 84, 36), 900, 480), '29': burst(1.2, 9, (170, 205, 255), (112, 150, 235), 760, 540), '36': burst(.02, .9, (255, 236, 150), (255, 200, 80), 1010, 520, fade=0), '14': burst(1.0, 9, (255, 214, 226), (255, 160, 190), 860, 500), '41': burst(1.45, 9, (196, 150, 255), (138, 84, 214), 1040, 500)}
    for s in S: s.fx += ADD.get(s.name, []); s.props = tuple(s.props) + ((BUR[s.name],) if s.name in BUR else ())
    return S


def make():
    import json
    S = build(); t = json.load(open('times.json')) if os.path.exists('times.json') else None; O = story(S, LINES, times=t); return S, O


if __name__ == '__main__':
    X = None
    if len(sys.argv) > 1 and sys.argv[1] in ('snd', 'go'): import sfx_zhen as X
    cli(make, X and X.mix)
