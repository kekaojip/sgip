# -*- coding: utf-8 -*-
"""试片：冷着演。方位固定：始皇背靠柱子，荆轲在他对面，大门在远处，侍卫长一直站门口"""
import sys, os, json, math
import film5 as F5, film3 as F3, script6, yt
from film5 import *
import phone as PHN
from xin import P_ as _p
from stage import plate
VO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vo6.json'))); F3.VO = bao.VO = VO; F3.TX.clear(); F3.TX.update({q[0]: q[2] for q in script6.R}); F3.SOFT.clear(); F3.SOFT.update({q[0]: .5 for q in script6.R}); F4.SUB.clear()
def grade(cx=960, cy=460, rx=900, ry=620, lo=.40, warm=(1.04, 1.0, .93), cool=(.80, .86, 1.06)):
    """打光：亮处暖、暗处冷，四周沉下去"""
    yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32); r = np.hypot((xx - cx) / rx, (yy - cy) / ry); k = np.clip(1.18 - r * .62, 0, 1)[..., None] ** 1.3; m = np.float32(cool[::-1]) * lo * (1 - k) + np.float32(warm[::-1]) * k + lo * .55 * (1 - k); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 14), (W, H)); m = (np.clip(m, 0, 1.0) * 255).astype(np.uint8)
    def f(fr, t, s_): cv2.multiply(fr, m, dst=fr, scale=1 / 255.)
    return f
def ots(kind, x, y, R, bl=9, side=1, sway=3, dk=1.0):
    rim = -side
    """过肩：前景虚化的后脑勺"""
    b = PHN.back(kind, x, y, R, side=side); C = []
    def f(fr, t, s_):
        if not C:
            tmp = np.zeros((H, W, 3), np.uint8); b(tmp, 0, s_); im = PHN._BK[(kind, R, side)]; p = int(bl * 3); im = cv2.copyMakeBorder(im, p, p, p, p, cv2.BORDER_CONSTANT); im = cv2.GaussianBlur(im, (0, 0), bl); a_ = im[..., 3].astype(np.float32) / 255; e_ = np.clip(a_ - cv2.warpAffine(a_, np.float32([[1, 0, 16 * rim], [0, 1, 12]]), a_.shape[::-1]), 0, 1); e_ = cv2.GaussianBlur(e_, (0, 0), 5)[..., None]; im[..., :3] = np.minimum(im[..., :3] * dk + np.float32((26, 24, 34)) * a_[..., None] + e_ * np.float32((70, 150, 235)) * .8, a_[..., None] * 255).astype(np.uint8); C.append((im, p))
        im, p = C[0]; h, w = im.shape[:2]; aff(fr, im, x + sway * math.sin(t * 1.3), y + sway * .6 * math.sin(t * 2.1), 1., 0, .5, .4)
    return f
def _cand(g):
    _p(g, 'M200 900V120', w=44); _p(g, 'M200 900V120', s='#e8b23a', w=22); _p(g, 'M60 330Q200 420 340 330', w=36); _p(g, 'M60 330Q200 420 340 330', s='#e8b23a', w=16)
    for x, y in ((200, 90), (60, 290), (340, 290)): g.add(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="50" fill="#fff6c0" stroke="#ff9a2a" stroke-width="12"/>')
CAN = card(_cand, 400, 900); _CB = []
def candle(x, y, z=1.2, bl=16):
    def f(fr, t, s_):
        if not _CB: im = cv2.copyMakeBorder(CAN(), 60, 60, 60, 60, cv2.BORDER_CONSTANT); _CB.append(cv2.GaussianBlur(im, (0, 0), bl))
        yt.spot(fr, x, y - 330 * z, 300, (255, 170, 60), .32 + .05 * math.sin(t * 11)); aff(fr, _CB[0], x, y, z)
    return f
# ---------------------------------------------------------------- 殿外：宫墙 + 长队
EW = 4300
def _ext(g):
    g.add('<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb7c9"/><stop offset="1" stop-color="#f3dcae"/></linearGradient></defs>'); g.add(f'<rect width="{EW}" height="500" fill="url(#sk)"/>'); g.add(f'<rect y="250" width="{EW}" height="560" fill="#b8402f"/><rect y="700" width="{EW}" height="110" fill="#8d3226"/>')
    _p(g, f'M0 250H{EW}V170H0Z', '#4b5a63', w=9); [_p(g, f'M{x} 172V250', w=5) for x in range(20, EW, 46)]; _p(g, f'M0 152H{EW}V176H0Z', '#5f717b', w=8); [g.add(f'<circle cx="{x}" cy="250" r="19" fill="#5f717b" stroke="{K}" stroke-width="6"/>') for x in range(20, EW, 46)]
    for x in range(560, EW, 760): _p(g, f'M{x} 262H{x + 90}V806H{x}Z', '#c9523b', w=8); _p(g, f'M{x - 16} 806H{x + 106}V850H{x - 16}Z', '#d9cbb0', w=8)
    g.add(f'<rect y="806" width="{EW}" height="300" fill="#cdbd9d"/>'); _p(g, f'M0 808H{EW}', w=9); _p(g, f'M0 930H{EW}', s='#9d8d70', w=6); [_p(g, f'M{x} 930L{x - 90} 1090', s='#9d8d70', w=6) for x in range(100, EW + 200, 240)]; [_p(g, f'M{x} 810L{x - 50} 930', s='#9d8d70', w=6) for x in range(0, EW + 200, 200)]
EXT = card(_ext, EW, 1100)
def _desk(g): _p(g, 'M20 190H600V240H20Z', '#8a5a32', w=11); _p(g, 'M60 240V470M560 240V470', w=30); _p(g, 'M60 240V470M560 240V470', s='#8a5a32', w=12); _p(g, 'M330 190V150H520V190Z', '#fff3cc', w=9); _p(g, 'M70 190L96 60M96 60L112 190', w=8); RR(g, 120, 6, 200, 150, 10, '#fff3cc', K, 9); TXT(g, 220, 72, '登记', 62, '#e2382b', a='middle'); TXT(g, 220, 132, '请排队', 46, '#26242a', a='middle')
DSK = card(_desk, 620, 480)
def pan(ks): return lambda t: float(np.interp(t, [k[0] for k in ks], [k[1] for k in ks]))
def ext_(X):
    def f(fr, t, s_): M = np.float32([[1, 0, -X(t)], [0, 1, 0]]); fr[:] = cv2.warpAffine(EXT()[..., :3], M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    return f
def smooth(t, a, b, x0, x1): u = clamp((t - a) / (b - a)); u = u * u * (3 - 2 * u); return x0 + (x1 - x0) * u


def build():
    S.clear(); NAMES.clear(); Z = dict(zoom=(1., 1.035)); st_ = dict(sm=-.05, eo=.85); G = grade
    def seq(t, *q):
        """q=(停几秒, 句号)…"""
        o = []
        for g, n in q: t += g; o.append((t, n)); t += D(n)
        return o, t
    P = lambda *q: [x for x in q]
    def one_(name, dur, pl, bg, men, vo, sub=None, **k): fx = k.pop('fx', []); g = k.pop('g', G()); k.setdefault('zoom', (1., 1.03)); return sh(name, dur, pl, bg, men, vo, sub, fx=fx + [g], **k)
    arm = dict(aR=-1.52, eR=-.04)
    # 1 追到柱子边，没路了
    one_('1', 1.9, 'hall4', push(960, 560, 1.0, 1.04), [bd(J, -420, 1060, 700, [(0, dict(lean=.16, aR=-1.6, eR=-.2, ba=.6, sm=-.3)), (1.05, dict(lean=.02, ba=.2, sm=-.1, **arm))], go=[(0, -420), (.25, -300), (1.1, 560)], **kn), bd(Y, 200, 1070, 700, [(0, dict(lean=.18, es=1.2, br=.8, mo=.3, aR=-.8, eR=-1.2, aL=.7, eL=-1.)), (.72, dict(lean=-.05, psi=0, mo=0)), (1.05, dict(psi=8, es=1.08, sm=-.2, aR=.2, aL=-.2, eR=0, eL=0))], go=[(0, 200), (.75, 1010)], face=[(0, 1), (.8, -1)])], (), fx=[candle(1760, 900, 1.3)], shake=[(.76, 9)], g=G(900, 480, 900, 620), bb=1)
    # 2 过荆轲的肩看始皇
    v, e = seq(.55, (0, '01')); one_('2', e + .75, 'hall4', push(990, 430, 1.5, 1.56), [hd(Y, 1130, 520, 225, [(0, dict(psi=10, es=1.05, br=.5, sm=-.25, lx=-2)), (e + .25, dict(psi=10, lx=2.5))], v, face=-1)], v, fx=[ots(J, 330, 760, 400), lambda fr, t, s_: aff(fr, tipk(), 770 + 3 * math.sin(t * 2.4), 700 + 2 * math.sin(t * 3.1), .8, -7)], g=G(1120, 480, 720, 560), bb=5)
    # 3 过始皇的肩看大门：侍卫长很远
    v, e = seq(.5, (0, '02'), (.55, '03')); one_('3', e + .55, 'hall2', push(960, 480, 1.18, 1.24), [bd(B_, 960, 690, 330, [(0, dict(psi=0, **st_))], [v[0]])], v, fx=[ots('ying', 1560, 760, 380, side=-1), ots(J, 170, 860, 330)], g=G(960, 430, 640, 520, .34), bb=1)
    # 4 侍卫长中景
    v, e = seq(.35, (0, '04')); q = D('04'); one_('4', e + .5, 'hall2', push(960, 400, 1.75, 1.82), [bd(B_, 1010, 1330, 1000, [(0, dict(psi=-6, **st_)), (.35 + q * .45, dict(psi=-3, pitch=-.06))], v)], v, [(.35, .35 + q * .36, '他那把七寸'), (.35 + q * .40, e + .3, '一尺以下 算文具')], fx=[ots('ying', 160, 980, 330, 14)], g=G(1010, 420, 700, 560), bb=4)
    # 5 荆轲低头看刀
    v, e = seq(.75, (0, '05')); one_('5', e + .7, 'hall0', push(700, 430, 1.55, 1.6), [bd(J, 860, 1290, 960, [(0, dict(psi=12, sm=-.1, eo=.9, **arm)), (.35, dict(psi=16, pitch=-.28, eo=.7, lx=2, aR=-1.25, eR=-.5)), (e + .2, dict(pitch=-.05, eo=1, br=.4, psi=10))], v, **kn)], v, fx=[ots('ying', 1660, 830, 400, 12, side=-1)], g=G(860, 460, 720, 560), bb=5)
    # 6 两个人一起扭头看门口（同一个机位待很久）
    two = lambda name, dur, vj, vy, kj, ky, vo, **k: one_(name, dur, 'hall4', push(960, 520, 1.22, 1.27), [bd(J, 560, 1210, 860, kj, vj, **kn), bd(Y, 1250, 1230, 880, ky, vy, face=-1, **k.pop('hy', {}))], vo, fx=k.pop('more', []) + [candle(1850, 960, 1.25)], g=G(930, 460, 820, 600), bb=3, **k)
    v, e = seq(.45, (0, '06'), (.45, '07'), (.5, '08')); a7, a8 = v[1][0], v[2][0]
    two('6', e + 1.25, [], [v[1]], [(0, dict(psi=10, sm=-.05, **arm)), (.4, dict(psi=-12, lx=-2)), (a8 + D('08') * .8, dict(psi=6, lx=1, pitch=-.12)), (e + .7, dict(pitch=0, eo=.9))], [(0, dict(psi=12, sm=-.2, br=.3)), (.4, dict(psi=-12, lx=-3)), (a7 + D('07'), dict(ba=.25, sm=-.3)), (e + .25, dict(psi=-2, lx=0, eo=.75, ba=0)), (e + .75, dict(psi=10, lx=2, eo=1))], v)
    # 7 荆轲举手请教
    v, e = seq(.4, (0, '09'), (.4, '10'), (.35, '11')); hu = dict(aL=2.55, eL=.35)
    two('7', e + .35, [v[0], v[2]], [], [(0, dict(psi=-6, sm=-.05, br=.2, **arm)), (.25, dict(psi=-12, **hu)), (e + .1, dict(sm=.1))], [(0, dict(psi=-12, lx=-2, sm=-.2)), (.5, dict(psi=12, lx=3, br=.7)), (v[1][0] + .3, dict(psi=-12, lx=-3)), (v[2][0] + .2, dict(psi=12, lx=3, eo=.8))], v)
    # 8 侍卫长往门外一指
    v, e = seq(.25, (0, '12')); q = D('12'); one_('8', e + .3, 'hall2', push(960, 400, 1.75, 1.8), [bd(B_, 1010, 1330, 1000, [(0, dict(psi=-6, **st_)), (.3, dict(psi=10, aR=-1.5, eR=-.5)), (.25 + q * .5, dict(psi=-4))], v)], v, [(.25, .25 + q * .3, '门口'), (.25 + q * .33, e + .3, '今天人多 得排队')], fx=[ots('ying', 160, 980, 330, 14)], g=G(1010, 420, 700, 560), bb=4)
    # 9 门外：长队，横移
    T9 = 4.6; X = lambda t: smooth(t, .5, 4.1, 0, 2300); W_ = [('chu', {}), ('fang', {}), ('lixin', {}), ('chen2', {}), ('zhao', {}), ('chen', {}), ('wang', {}), ('hai', {}), ('xuesheng', {}), ('fang', {}), ('chu', {}), ('chen2', {})]; Q_ = []
    for i, (w, kk) in enumerate(W_):
        x0 = 1080 + i * 262; Q_.append(bd(w, x0, 1010 - 6 * (i % 2), 500 if w != 'hai' else 380, [(0, dict(psi=10, sm=-.08, eo=.8, aR=-.9, eR=-.9, **kk)), (1.2 + .23 * i, dict(psi=4 if i % 3 else -10, tilt=.05 if i % 4 == 1 else 0)), (2.6 + .1 * i, dict(psi=12))], go=[(j * .1, x0 - X(j * .1)) for j in range(48)], face=-1, holdR=scrollr if w != 'xuesheng' else phoneb))
    for m in Q_: m.noleg = 1
    s = one_('9', T9, 'hall0', push(960, 540, 1, 1), [bd('chen', 330, 960, 480, [(0, dict(psi=8, **st_))], go=[(j * .1, 330 - X(j * .1)) for j in range(48)])] + Q_, (), props=(ext_(X),), fx=[lambda fr, t, s_: aff(fr, DSK(), 560 - X(t), 850, .82)], g=G(960, 520, 1300, 800, .62, (1.03, 1., .95), (.9, .92, 1.02)), zoom=(1, 1))
    # 10 回到始皇肩后：门口的人影
    v, e = seq(.8, (0, '13'), (.35, '14')); far = [bd(w, x, y, h, [(0, dict(psi=6 * f, sm=-.05))], dark=.45, face=f, holdR=scrollr) for w, x, y, h, f in (('fang', 1075, 600, 190, -1), ('lixin', 850, 600, 185, 1), ('chu', 1010, 606, 200, -1))]
    one_('10', e + .9, 'hall2', push(960, 480, 1.18, 1.26), far + [bd(B_, 925, 690, 330, [(0, dict(psi=0, **st_)), (v[1][0] - .1, dict(psi=12)), (e + .1, dict(psi=0))], [v[1]])], v, fx=[ots('ying', 1560, 760, 380, side=-1), ots(J, 170, 860, 330)], g=G(960, 430, 640, 520, .34), bb=1)
    # 11 始皇掏手机，刀还在脖子边
    v, e = seq(.55, (0, '15')); q = D('15'); one_('11', e + .25, 'hall4', push(990, 430, 1.5, 1.56), [bd(Y, 1080, 1290, 960, [(0, dict(psi=10, sm=-.25, eo=.9)), (.3, dict(LK, psi=16, pitch=-.2, eo=.7, lx=2, br=.5)), (.55 + q * .35, dict(tilt=.05))], v, face=-1, **ph)], v, [(.55, .55 + q * .2, '豆包'), (.55 + q * .24, e + .2, '朕现在改规矩 还来得及吗')], fx=[ots(J, 200, 900, 380, 12), lambda fr, t, s_: aff(fr, tipk(), 660 + 3 * math.sin(t * 2.4), 640, .8, -9)], g=G(1080, 470, 720, 560), bb=5)
    # 12 手机：背景还是那根柱子
    v, e = seq(.45, (0, '16')); q = D('16'); one_('12', e + .5, 'hall4', push(1100, 470, 1.7, 1.74), (), v, [(.45, .45 + q * .32, '来得及哦'), (.45 + q * .38, e + .4, '您前面还有 {十二位}')], fx=[Dou('smile', v, x=1000, z=(.60, .625), rot=-4)], g=G(1000, 520, 800, 640, .5), bb=16)
    # 13 沉默，然后他俩和解
    v, e = seq(1.25, (0, '17'), (.75, '18')); a, b = v[0][0], v[1][0]
    two('13', e + 1.15, [v[0]], [v[1]], [(0, dict(psi=10, sm=-.05, pitch=-.1, lx=2, eo=.8, **arm)), (.55, dict(psi=12, pitch=0, eo=1, br=.4)), (a + .2, dict(aR=-.5, eR=-.2)), (b + .3, dict(sm=.25))], [(0, dict(psi=14, pitch=-.22, eo=.65, sm=-.35, br=.6, aR=-1.0, eR=-1.3)), (a + D('17') * .8, dict(pitch=0, eo=1, psi=10, lx=1, br=.7)), (b + .1, dict(sm=.1, eo=.8, pitch=-.12))], v, hy=ph)
    s = S[-1]; s.fade = .35
    s = sh('14', 1.7, 'hall0', push(960, 540, 1, 1), (), (), props=(black_(),), zoom=(1, 1)); s.title = (.12, '朕的豆包')
    for s in S: s.chat = None
    return S
def _tip(g): _p(g, 'M10 80L60 58H150V102H60Z', '#5a3a2c', w=9); _p(g, 'M150 30H178V130H150Z', '#f4b731', w=9); _p(g, 'M178 56H520L600 80L520 104H178Z', '#eef4f8', w=9); _p(g, 'M196 80H560', s='#a9bac6', w=5)
tipk = card(_tip, 610, 160)
def make():
    s = build(); O_ = []; t = 0.
    for q in s: O_ += [(t + a, t + b, x) for a, b, x in q.subs]; t += q.dur
    return s, O_
if __name__ == '__main__':
    X = None
    if len(sys.argv) > 1 and sys.argv[1] in ('snd', 'go'): import sfx6 as X
    cli(make, X and X.mix)
