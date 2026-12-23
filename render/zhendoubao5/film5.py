# -*- coding: utf-8 -*-
"""《朕的豆包》第一集 天下第一的规矩。 python3 film5.py time | part 起 止 段.mp4 | snd"""
import sys, os, json, math
import film4 as F4, film3 as F3, film2 as F2, huo, script5
from film4 import *
from xin import P_ as _p
from dou import Dou
VO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vo5.json'))); F3.VO = bao.VO = VO; F3.TX.clear(); F3.TX.update({n: t for n, w, t in script5.L}); F3.SOFT.clear(); F3.SOFT.update(dict.fromkeys('03 11 13 15 20 24 26 49 51 53 55 61'.split(), .5)); F3.SOFT.update({'05': .6, '07': .7, '56': .6, '58': .7, '62': .6, '63': .4, '44': .6})
SUB = {n: t.replace('天下第一', '{天下第一}') for n, w, t in script5.L if w == 'bao'}; SUB['41'] = '{并列}第一'; F4.SUB.clear(); F4.SUB.update(SUB)
huo.WHO['tai'] = dict(huo.WHO['chen2'], c='#d9a05a'); huo.WHO['chu'] = dict(c='#6a4a8e', h='#2b2725', t='#c9e27a', hat='guan', beard='goat', robe=1, belt='#c9e27a')
huo.WHO['yingc'] = dict(huo.WHO['ying'], sword=2); B_ = 'bing'; TP = ('#6fae3f', '#e9e2c4'); TT = ('#d9a05a', '#6a3f1c')
# ---------------------------------------------------------------- 手里的道具（手在 0,44）
def ruler(P, O, ink, G, E): P('M-7 -30H9V56H-7Z', '#ffd95a', ink, 2.2); [P(f'M9 {y}h{-9 if i % 2 else -5}', None, ink, 1.6) for i, y in enumerate(range(-22, 56, 9))]
def seal(P, O, ink, G, E): P('M-16 46H18V66H-16Z', '#8fe0b0', ink, 2.4); P('M-16 60H18V67H-16Z', '#e2382b', ink, 2); O(1, 38, 9, 9, '#8fe0b0', ink, 2.4)
def edict(P, O, ink, G, E): P('M-30 30H32V84H-30Z', '#fff3cc', ink, 2.4); P('M-36 24H38V34H-36ZM-36 80H38V90H-36Z', '#e2382b', ink, 2.2); P('M-18 46H20M-18 56H12M-18 66H18', None, ink, 2.4)
def scrollr(P, O, ink, G, E): P('M-44 38h88v15h-88Z', '#f0d99a', ink, 2.4); P('M-50 35h9v21h-9ZM41 35h9v21h-9Z', '#8a3a2c', ink, 2); P('M-8 38h13v15h-13Z', '#d8372a', None)
def mbox(P, O, ink, G, E): P('M-34 40H36V92H-34Z', '#b5713a', ink, 2.8); P('M-14 40Q0 18 16 40', None, ink, 4); P('M1 52V80M-13 66H15', None, '#ffffff', 7)
def boxup(P, O, ink, G, E): G('rotate(180 0 44)'); mbox(P, O, ink, G, E); E()
# ---------------------------------------------------------------- 大件卡片
def _rul(g):
    RR(g, 6, 6, 1288, 128, 12, '#ffd95a', K, 10)
    for i in range(1, 40): _p(g, f'M{6 + i * 32.2:.0f} 8V{62 if i % 4 == 0 else 34}', w=6 if i % 4 == 0 else 4)
    [TXT(g, 6 + i * 128.8 - 64, 118, '一二三四五六七八九十'[i - 1], 50, '#26242a', a='middle') for i in range(1, 11)]
RUL = card(_rul, 1300, 140)
def _dag(g): _p(g, 'M8 90L70 50H250V130H70Z', '#5a3a2c', w=10); _p(g, 'M250 20H290V160H250Z', '#f4b731', w=10); _p(g, 'M290 50H760L900 90L760 130H290Z', '#eef4f8', w=10); _p(g, 'M310 90H850', s='#a9bac6', w=6)
DAG = card(_dag, 910, 180)
def _swd(g): _p(g, 'M8 90L70 56H330V124H70Z', '#4a3228', w=10); _p(g, 'M330 10H376V170H330Z', '#f4b731', w=10); _p(g, 'M376 48H2560L2690 90L2560 132H376Z', '#f4f8fa', w=10); _p(g, 'M400 90H2640', s='#a9bac6', w=7)
SWD = card(_swd, 2700, 180)
def _box(g): _p(g, 'M330 90Q480 -30 630 90', w=30); _p(g, 'M330 90Q480 -30 630 90', s='#8a4e22', w=13); RR(g, 8, 90, 944, 440, 34, '#b5713a', K, 12); _p(g, 'M8 200H952', w=9); RR(g, 380, 240, 200, 200, 20, '#ffffff', K, 9); TXT(g, 480, 395, '药', 150, '#e2382b', a='middle'); [RR(g, x, 170, 60, 60, 8, '#f4b731', K, 8) for x in (180, 720)]
BOX = card(_box, 960, 540)
def _ed(st):
    def f(g):
        RR(g, 30, 40, 1140, 560, 8, '#fff3cc', K, 11); [RR(g, x, 6, 56, 628, 24, '#e2382b', K, 10) for x in (6, 1138)]; TXT(g, 600, 160, '诏 书', 92, '#26242a', a='middle'); _p(g, 'M140 200H1060', w=6)
        TXT(g, 150, 340, '救 命 ！ ！ ！', 150, '#26242a'); TXT(g, 150, 500, '救 朕 ！ ！ 快 ！ ！', 100, '#26242a'); TXT(g, 150, 570, '—— 朕', 50, '#8a909c')
        if st: r = 180 if st == 2 else -8; g.add(f'<g transform="rotate({r} 930 470)">'); RR(g, 830, 370, 200, 200, 14, 'none', '#e2382b', 15); TXT(g, 930, 452, '大王', 76, '#e2382b', a='middle'); TXT(g, 930, 540, '之印', 76, '#e2382b', a='middle'); g.add('</g>')
    return f
ED0, ED2 = card(_ed(0), 1200, 640), card(_ed(2), 1200, 640)
def _ball(g): _p(g, 'M40 110L60 50L120 20L190 34L236 92L224 168L160 222L84 210Z', '#fff3cc', w=11); _p(g, 'M60 50L110 100L190 34M110 100L90 206M110 100L224 168M160 140L236 92', w=6)
BAL = card(_ball, 260, 240)
def show(C, x, y, z, rot=0., t0=0., dy=700, d=.18):
    def f(fr, t, s_):
        if t >= t0: u = clamp((t - t0) / d); aff(fr, C(), x, y + dy * (1 - u) ** 3, z, rot)
    f.card = t0; return f
def pop_(txt, t0, x, y, size=190, col=(232, 41, 28), rot=-8, t1=99.):
    """大字砸上去"""
    def f(fr, t, s_):
        if t0 <= t < t1: u = clamp((t - t0) / .13); aff(fr, word(txt, size, col, white=True), x, y, 2.1 - 1.1 * u, rot)
    f.stampw = t0; return f
def measure(C, x, y, z, t0, rx, rz=.9, hop=None):
    """尺子从旁边贴过来量；hop=n 量一下挪一下"""
    def f(fr, t, s_):
        aff(fr, C(), x, y, z); u = clamp((t - t0) / .2)
        if t < t0: return
        X = rx + 1500 * (1 - u) ** 3
        if hop: k = min(hop[1], int((t - t0) / hop[0])); q = ((t - t0) / hop[0]) % 1 if k < hop[1] else 0; X = rx + (k + clamp(q * 3)) * hop[2]; aff(fr, RUL(), X, y + 170 - 50 * math.sin(math.pi * clamp(q * 3)), rz, zy=.62); return
        aff(fr, RUL(), X, y + 90 * z + 80, rz)
    f.meas = (t0, hop); return f
def fly(C, t0, d, a, b, z=(1, 1), spin=500, arc=300, stay=False):
    def f(fr, t, s_):
        if t0 <= t < t0 + d or (stay and t >= t0): u = clamp((t - t0) / d); aff(fr, C(), a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - arc * 4 * u * (1 - u), z[0] + (z[1] - z[0]) * u, spin * u)
    f.fly = (t0, d); return f
def cell():
    """牢房"""
    im = np.full((H, W, 3), (104, 84, 78), np.uint8); r = np.random.RandomState(3)
    for j in range(8):
        for i in range(-1, 9): x = i * 250 + (125 if j % 2 else 0); c = int(r.randint(-10, 10)); cv2.rectangle(im, (x + 6, j * 120 + 6), (x + 244, j * 120 + 114), (112 + c, 92 + c, 84 + c), -1); cv2.rectangle(im, (x, j * 120), (x + 250, j * 120 + 120), (52, 38, 34), 7)
    cv2.rectangle(im, (0, 900), (W, H), (70, 74, 96), -1); cv2.line(im, (0, 900), (W, 900), (12, 11, 12), 11)
    for i in range(70): x, y = r.randint(0, W), r.randint(915, H); cv2.line(im, (x, y), (x + r.randint(40, 110), y + r.randint(-14, 14)), (90, 176, 214), 8, cv2.LINE_AA)
    cv2.rectangle(im, (1330, 90), (1620, 330), (12, 11, 12), -1); cv2.rectangle(im, (1346, 106), (1604, 314), (96, 48, 34), -1); cv2.circle(im, (1500, 190), 54, (170, 236, 255), -1, cv2.LINE_AA); [cv2.line(im, (x, 100), (x, 320), (12, 11, 12), 16) for x in (1410, 1475, 1540)]
    return lambda fr, t, s_: fr.__setitem__(slice(None), im)
def cage(fr, t, s_):
    for x in (110, 400, 975, 1550, 1830): cv2.rectangle(fr, (x - 24, 0), (x + 24, H), (12, 11, 12), -1); cv2.rectangle(fr, (x - 14, 0), (x + 14, H), (70, 96, 138), -1); cv2.line(fr, (x - 6, 0), (x - 6, H), (110, 140, 184), 5)
def hail(t0, w, x, y): return lambda fr, t, s_: t >= t0 and aff(fr, word('♥', 90, (255, 90, 130)), x, y - 130 * (t - t0), 1, 10 * math.sin(t * 7))
def bangs(vL, vR, xl=500, xr=1420, y=300, R=205): return [beng(J, xl, y, R, vL, rot=-4), beng(Y, xr, y, R, vR, rot=4)]


def build():
    S.clear(); NAMES.clear(); F4.build(); LAP = S[NAMES['c0']]; O = {s.name: s for s in F2.build()}; S.clear(); NAMES.clear(); nop = lambda s: [f for f in s.fx if not hasattr(f, 'pop')]
    def dou(name, n, ex='smile', lead=.10, tail=.14, sl=None, bg=BLU, big=False, sub=None, rot=-3, more=(), **k):
        a, b = sl or ('#3d3a5c', '#e2382b'); v = [(lead, n)]; z = dict(z=(1.02, 1.08), y=770) if big else {}; return sh(name, lead + D(n) + tail, 'hall1', push(960, 560, 1.4, 1.4), (), v, sub, props=(burst(0, 99, *bg, 960, 500, fade=0),), fx=[Dou(ex, v, rot=rot, sleeve=a, trim=b, **z)] + list(more), zoom=(1, 1), **k)
    def guard(name, n, lead=.22, tail=.30, z=(1., 1.05), fx=(), R=235, y=500, sub=None, keys=None, **k):
        """侍卫长：永远正脸、永远没表情"""
        v = [(lead, n)]; return sh(name, lead + D(n) + tail, 'hall2', push(960, 420, 1.9, 2.0), [hd(B_, k.pop('x', 960), y, R, keys or [(0, dict(psi=0, sm=-.05, eo=.8))], v, **k.pop('hk', {}))], v, sub, bb=5, zoom=z, fx=list(fx), **k)
    GW = lambda name, n, lead, tail, **k: sh(name, lead + D(n) + tail, 'hall2', push(960, 480, 1.25, 1.25), [bd(B_, 960, 690, 330, [(0, dict(psi=0, sm=-.05, eo=.8))], [(lead, n)])], [(lead, n)], zoom=(1, 1), **k)
    run = lambda who, x0, x1, d, y, h, f, K_, **k: bd(who, x0, y, h, [(0, dict(lean=.18, aR=-.9, eR=-1.2, aL=.7, eL=-1.)), (.01, K_)], k.pop('vo', ()), go=[(0, x0), (d, x1)], face=f, **k)
    flee = dict(es=1.3, br=.9, mo=.5, sm=-.2); hunt = dict(ba=1.1, mo=.4, sm=-.6, aR=-1.9, eR=-.2)
    # ================= 一、早朝
    q = D('01'); s = O['0']; s.fx = [f for i_, f in enumerate(nop(s)) if i_ not in (0, 3)] + [tag('公元前227年 咸阳宫', .2, 2.4)]; m = s.men[0]; m.keys = [(0, dict(psi=0, sm=.5, aL=.5)), (.5, dict(aR=-2.4, eR=-.2, eo=-1, sm=1))]; m.holdR = None; m.glow = None; give(m, [(.45, '01')]); s.zoom = (1., 1.16); reg(s, 'a1', q + .7, [(.45, '01')], sub=[(.45, q + .65, st('01'))])
    q = D('02'); sh('a2', q + .5, 'hall3', push(960, 420, 1.45, 1.5), [hd(Y, 960, 500, 290, [(0, dict(psi=8, sm=.4, aR=-2.7, eR=-.3)), (.2 + q * .55, dict(psi=-10, eo=-1, sm=1.1, tilt=-.10, aR=-1.2, eR=-1.6))], [(.2, '02')])], [(.2, '02')], [(.2, .2 + q * .55, '超过一尺的都算'), (.2 + q * .55, 9, '朕 也不例外')], fx=[star_(.2 + q * .8, 1330, 330)])
    guard('a3', '03')
    sh('a4', D('04') + .32, 'hall3', push(960, 420, 1.45, 1.5), [hd(Y, 960, 500, 290, [(0, dict(psi=-12, sm=-.1, eo=.5, aR=-1.5, eR=-.6)), (.3, dict(aR=-2.0)), (.5, dict(aR=-1.4)), (.7, dict(aR=-2.0)), (.9, dict(aR=-1.4))], [(.08, '04')])], [(.08, '04')])
    s = O['3']; s.fx = nop(s) + [dots3(.35, 960, 200, .24)]; reg(s, 'a5', 1.45)
    q = D('05'); sh('a6', q + .55, 'hall3', push(960, 420, 1.5, 1.6), [hd(Y, 960, 520, 300, [(0, dict(psi=-16, lx=-3, sm=-.1)), (.22, dict(psi=16, lx=3, tilt=.12, sm=.3, eo=.9, **LK))], [(.35, '05')], **ph)], [(.35, '05')])
    dou('a7', '06', 'smile', bg=YEL, more=[confetti(.10 + D('06') * .5)])
    shy = [(0, dict(psi=0, eo=-1, sm=1.4, tilt=-.14, aR=-2.1, eR=-2.0, aL=2.1, eL=2.0))] + [(.22 * i, dict(tilt=.14 * (-1) ** i, hx=9 * (-1) ** i)) for i in range(1, 12)]
    sh('a8', D('07') + .75, 'hall3', push(960, 420, 1.45, 1.5), [hd(Y, 960, 520, 290, shy, [(.15, '07')])], [(.15, '07')], props=(bubbles(),), fx=[hail(.2, 0, 480, 520), hail(.45, 0, 1450, 460)])
    # ================= 二、献图
    q = D('08'); sh('b1', q + .55, 'hall2', push(960, 520, 1.12, 1.2), [bd(J, 960, 1010, 640, [(0, dict(psi=0, sm=.1, aR=-1.1, eR=-.7, aL=1.1, eL=.7)), (.2 + q * .6, dict(pitch=-.2, eo=.6, lean=.08))], [(.2, '08')], holdR=scrollr)], [(.2, '08')], fx=[tag('燕国', .1, 9)])
    sh('b2', 2.0, 'hall1', push(960, 760, 1.6, 1.7), (), props=(tint((60, 34, 30), .35), mapout([(0, 90), (.30, 900), (.65, 1000), (.95, 1500), (1.15, 1540), (1.4, 2600)], 1.38)), bb=8, zoom=(1., 1.03))
    sh('b3', 1.55, 'hall0', push(960, 560, 1.4, 1.44), [hd(J, 500, 540, 260, [(0, dict(psi=14, sm=.1, eo=1)), (.75, dict(psi=16, sm=.9, lx=3))]), hd(Y, 1420, 520, 260, [(0, dict(psi=14, sm=.1, eo=1)), (.45, dict(es=1.12, br=.6, sm=-.2))], face=-1)], fx=[dots3(.25, 960, 260, .30)], bb=6, zoom=(1, 1.08), **hall)
    KILL = lambda name, n: sh(name, D(n) + .22, 'hall0', push(960, 560, 1.4, 1.5), [hd(J, 1000, 520, 330, [(0, dict(psi=-6, ba=1.4, sm=-.7, aR=-2.5, eR=-.3))], [(.05, n)], **kn)], [(.05, n)], props=(slash(),), shake=[(.05, 24)], zoom=(1.0, 1.16), bb=5)
    KILL('b4', '09')
    rant('b5', '10', y=300, R=225, bg=YEL, tail=.12, more=[tip(1560, 560, 180, 1.1)])
    GW('b6', '11', .55, .35)
    rant('b7', '12', x=1010, y=270, R=265, rot=5, tail=.10)
    guard('b8', '13', lead=.16, tail=.22)
    q = D('14'); sh('b9', 1.55 + q, 'hall0', push(960, 560, 1.4, 1.42), [hd(J, 960, 360, 150, [(0, dict(psi=10, ba=.8, es=1.1, sm=-.3)), (.30, dict(psi=0, sm=0, ba=0)), (.55, dict(pitch=-.25, eo=.7)), (1.05, dict(pitch=0, eo=1, sm=.2))], [(1.12, '14')])], [(1.12, '14')], props=(tint((255, 240, 200), .25),), fx=[lambda fr, t, s_: t >= .45 and measure(DAG, 814, 740, .9, .62, 990)(fr, t, s_), mk('meas', (.62, None)), pop_('七寸', 1.12, 1600, 360, 200)], bb=6, **hall)
    guard('b10', '15', lead=.12, tail=.45, fx=[pop_('合规', .14, 1430, 300, 230, (40, 160, 70), -12)])
    q = D('16'); rant('b11', '16', y=250, R=300, bg=RED, lead=.05, tail=.25, zoom=(1., 1.24), shake=[(.05, 30), (.05 + q * .55, 34)])
    # ================= 三、写诏书
    q = D('17'); s = LAP; s.fx = [f for f in s.fx if not hasattr(f, 'pop')][:-1] + [tag('绕柱中', .05, 9)]; [give(m, [(.05, '17')] if m.who == 'yingb' else []) for m in s.men]; reg(s, 'c1', q + .15, [(.05, '17')], sub=[(.05, 9, st('17'))])
    dou('c2', '18', bg=BLU, lead=.10, tail=.10, rot=-6, shake=[(.25 * i, 7) for i in range(9)])
    rant('c3', '19', bg=YEL, x=900, y=290, R=245, rot=-7, lead=.04, tail=.10, more=[tip(1580, 620, 190, 1.1, 0, 60)])
    q = D('20'); sh('c4', 1.0 + q + .4, 'hall2', push(960, 420, 1.9, 2.0), [hd(B_, 960, 320, 180, [(0, dict(psi=0, sm=-.05, eo=.8)), (.30, dict(psi=0, tilt=.14)), (.48, dict(tilt=0)), (.75, dict(pitch=-.3, eo=.6)), (.95 + q * .5, dict(pitch=0, eo=.8))], [(.95, '20')])], [(.95, '20')], [(.95, .95 + q * .52, '文采不错'), (.95 + q * .52, 9, '没盖章')], fx=[fly(BAL, .0, .30, (-150, 100), (900, 330), (1.1, .8)), fly(BAL, .30, .34, (900, 330), (1240, 1200), (.8, .8), 200, 160), show(ED0, 960, 748, .74, 0, .58)], bb=5, zoom=(1, 1.03))
    a, b = D('21'), D('22'); sh('c5', 1.0 + a + b, 'hall0', push(960, 560, 1.4, 1.42), [hd(J, 520, 540, 250, [(0, dict(psi=14, sm=0, br=.3)), (.35, dict(aR=-1.45, eR=-.05, sm=.2))], [(.45, '21')], holdR=seal), hd(Y, 1400, 520, 250, [(0, dict(psi=14, es=1.15, mo=.3, sm=-.3)), (.30, dict(tilt=.05, mo=.1)), (.55 + a, dict(es=1, sm=.7, eo=-1, pitch=-.2, aR=-1.3, eR=-.3))], [(.6 + a, '22')], face=-1)], [(.45, '21'), (.6 + a, '22')], bb=6, **hall)
    q = D('23'); sh('c6', q + .5, 'hall0', push(960, 560, 1.4, 1.46), [hd(J, 620, 530, 280, [(0, dict(psi=14, sm=-.1, br=.6, eo=.7)), (.12 + q * .5, dict(psi=6, tilt=.12, eo=-1, sm=-.4))], [(.12, '23')]), hd(Y, 1440, 540, 230, [(0, dict(psi=14, sm=-.2, br=.7, eo=.8)), (.6, dict(pitch=-.2)), (.8, dict(pitch=0)), (1.0, dict(pitch=-.2))], face=-1, holdR=seal)], [(.12, '23')], bb=6, **hall)
    q = D('24'); sh('c7', .75 + q + .3, 'hall2', push(960, 420, 1.9, 2.0), [hd(B_, 960, 320, 180, [(0, dict(psi=0, sm=-.05, eo=.8)), (.40, dict(pitch=-.3, eo=.6)), (.65, dict(tilt=.35)), (.75 + q * .5, dict(pitch=0, tilt=0, eo=.8))], [(.7, '24')])], [(.7, '24')], [(.7, .7 + q * .55, '盖倒了'), (.7 + q * .55, 9, '重写')], fx=[fly(BAL, 0, .24, (-150, 100), (960, 760), (1.1, .8)), show(ED2, 960, 748, .74, 0, .24)], bb=5, zoom=(1, 1.03))
    q = D('25'); rant('c8', '25', y=250, R=295, lead=.05, tail=.22, props=(thunder(0, 99, (0., .05 + q * .55)),), shake=[(.05, 30), (.05 + q * .55, 36)], zoom=(1., 1.22))
    guard('c9', '26', lead=.45, tail=.35, z=(1.0, 1.10))
    sh('c10', 1.25, 'hall0', push(960, 560, 1.4, 1.5), [hd(Y, 960, 500, 320, [(0, dict(psi=0, sm=0, eo=1, es=1.1)), (.5, dict(psi=0, lx=-4, sm=-.3, es=1)), (.85, dict(lx=4))])], fx=[gloom(.15), dots3(.3, 1400, 300, .24)], zoom=(1, 1.12), bb=6)
    rant('c11', '27', x=1000, y=280, R=250, rot=6, lead=.04, tail=.10)
    q = D('28'); dou('c12', '28', [(0, 'smile'), (q * .6, 'happy')], bg=YEL, big=True, sub=[(.1, .1 + q * .66, '它可是{天下第一}的规矩'), (.1 + q * .66, 9, '您确定吗')], tail=.2)
    q = D('29'); sh('c13', q + 1.15, 'hall0', push(960, 560, 1.4, 1.5), [hd(Y, 960, 510, 300, [(0, dict(psi=0, ba=.8, sm=-.6, mo=.2)), (.35, dict(ba=0, sm=0, eo=1)), (.60, dict(sm=.5, lx=3)), (.85, dict(eo=-1, sm=1.4, tilt=.16)), (1.3, dict(tilt=-.12)), (1.7, dict(tilt=.12))], [(.8, '29')])], [(.8, '29')], props=(late(bubbles(), .72),), zoom=(1, 1.06), bb=6)
    q = D('30'); rant('c14', '30', who=J, y=260, R=290, bg=GRN, lead=.04, tail=.28, zoom=(1., 1.22), shake=[(.04, 30), (.04 + q * .5, 32)])
    # ================= 四、天下第一
    jog = lambda **k: [(0, k)] + [(.14 * i, dict(tilt=.07 * (-1) ** i, hy=8 * (i % 2))) for i in range(1, 24)]
    sh('d1', D('31') + .2, 'hall4', push(700, 540, 1.6, 1.6, 1200), [hd(J, 330, 560, 140, jog(psi=16, ba=1.2, mo=.5, lean=.15), bl=1.2, **kn), hd(Y, 1120, 500, 280, jog(psi=12, es=1.25, br=1, **LK), [(.06, '31')], **ph)], [(.06, '31')], bb=4, **hall)
    dou('d2', '32', bg=YEL, lead=.06, tail=.10)
    q = D('33'); sh('d3', .5 + q + .55, 'hall0', push(960, 560, 1.4, 1.5), [hd(Y, 960, 500, 320, [(0, dict(psi=16, es=1.2, br=.8, sm=-.2)), (.18, dict(psi=10, es=1, sm=0, lean=-.10)), (.45, dict(psi=0, sm=.6, eo=.7, lean=0)), (.5 + q, dict(psi=-14, ba=1.3, sm=1.2, eo=1, tilt=-.1))], [(.45, '33')])], [(.45, '33')], props=(late(burst(0, 99, *RED, 960, 500, fade=0), .5 + q),), shake=[(.05, 14), (.5 + q, 22)], bb=6, zoom=(1, 1.10))
    q = D('34'); sh('d4', q + .25, 'hall4', push(1200, 540, 1.6, 1.6, 700), [hd(Y, 1610, 540, 150, jog(psi=16, ba=1.2, mo=.5, lean=.15, aR=-2.6, eR=-.2), bl=1.2, face=-1), hd(J, 800, 510, 280, jog(psi=12, es=1.25, br=1, **LK), [(.06, '34')], face=-1, **ph)], [(.06, '34')], bb=4, **hall)
    dou('d5', '35', bg=GRN, lead=.04, tail=.06, sl=TP, rot=4)
    q = D('36'); sh('d6', .3 + q + .4, 'hall0', push(960, 560, 1.4, 1.5), [hd(J, 960, 510, 320, [(0, dict(psi=-14, es=1.2, br=.8, sm=-.2)), (.16, dict(psi=-8, es=1, sm=0)), (.35, dict(psi=0, sm=.8, eo=.7)), (.3 + q, dict(psi=14, ba=1.3, sm=1.1, eo=1))], [(.3, '36')], **kn)], [(.3, '36')], props=(late(burst(0, 99, *GRN, 960, 500, fade=0), .3 + q),), shake=[(.05, 14), (.3 + q, 22)], bb=6, zoom=(1, 1.10))
    for i, d_ in enumerate((.72, .56, .44, .34)):
        f = 1 if i % 2 == 0 else -1; a_, b2 = (J, Y) if i % 2 == 0 else (Y, J); x0, x1 = (900, 2150) if f > 0 else (1020, -230); sh(f'd7{i}', d_, 'hall0', push(960, 600, 1.1, 1.1), [run(b2, x0 - f * 1000, x1 - f * 900, d_, 1010, 660, f, dict(hunt), **(kn if b2 == J else {})), run(a_, x0 - f * 350, x1 - f * 150, d_, 1010, 660, f, dict(flee))], zoom=(1, 1), **hall)
    sh('d8', .75, 'hall0', push(960, 560, 1.3, 1.3), [run(J, -100, 780, .26, 1010, 700, 1, dict(hunt)), run(Y, 2020, 1140, .26, 1010, 700, -1, dict(hunt))], props=(late(burst(0, 99, *WHT, 960, 480, fade=0), .26),), fx=[flash(.24, .16, 1.), late(lambda fr, t, s_: aff(fr, word('砰', 420, (255, 210, 40)), 960, 330, 1.25 - .25 * clamp((t - .26) / .12), -8), .26)], shake=[(.26, 46)], zoom=(1, 1), **hall)
    a, b = D('37'), D('38'); sh('d9', .5 + a + .2 + b + .5, 'hall0', push(960, 560, 1.4, 1.44), [hd(J, 560, 560, 255, [(0, dict(psi=14, sm=-.3, eo=.5, lean=.06)), (.35, dict(eo=1, sm=0)), (.6 + a, dict(psi=8, br=.9, sm=-.4, eo=.8, tilt=.10))], [(.6 + a, '38')], **ph), hd(Y, 1360, 540, 255, [(0, dict(psi=14, sm=-.3, eo=.5)), (.35, dict(eo=1, sm=-.1, br=.4)), (.7 + a + b * .8, dict(es=1.25, br=1, sm=-.5))], [(.4, '37')], face=-1, **ph)], [(.4, '37'), (.6 + a, '38')], fx=[orbit(560, 250), orbit(1360, 210)], bb=6, **hall)
    a, b = D('39'), D('40'); sh('d10', max(a, b) + .22, 'hall0', push(960, 560, 1.4, 1.4), (), [(.06, '40'), (.06, '39')], [(.06, 9, '豆包！我俩谁第一？！')], props=(halves((110, 190, 90), (250, 110, 80)),), fx=bangs([(.06, '40')], [(.06, '39')]), shake=[(.06, 26)], zoom=(1, 1.05))
    dou('d11', '41', 'happy', bg=YEL, big=True, lead=.35, tail=.35, more=[confetti(.4)], sl=None)
    a, b = D('42'), D('43'); sh('d12', max(a, b) + .2, 'hall0', push(960, 560, 1.4, 1.4), (), [(.05, '43'), (.05, '42')], [(.05, 9, '不许并列！')], props=(burst(0, 99, *RED, 960, 500, fade=0),), fx=bangs([(.05, '43')], [(.05, '42')], y=280, R=225), shake=[(.05, 34)], zoom=(1, 1.10))
    jit = [(0, dict(psi=-6, ba=1, sm=-.6, aR=-2.2, eR=-1.2, aL=2.2, eL=1.2, lean=.05))] + [(.11 * i, dict(lean=.12 * (-1) ** i, tilt=.09 * (-1) ** i, hy=6 * (i % 2))) for i in range(1, 26)]
    sh('d13', 1.9, 'hall0', push(960, 560, 1.15, 1.2), [bd('yingc', 1280, 1130, 800, jit, face=-1), bd(J, 560, 1080, 740, [(0, dict(psi=14, ba=1.2, sm=-.5, aR=-2.4, eR=-.3, lean=.12)), (1.0, dict(ba=0, sm=0, eo=.8, lean=0, aR=-.3)), (1.35, dict(eo=.6, tilt=.1))], **kn)], fx=[tag('剑太长 拔不出来', .35, 9), dots3(1.2, 560, 140, .16)], shake=[(.11 * i, 4) for i in range(9)], **hall)
    q = D('44'); sh('d14', q + .55, 'hall4', push(1300, 520, 1.5, 1.6), [bd('tai', 1060, 1190, 800, [(0, dict(psi=-10, sm=-.2, br=.8, lean=-.04)), (.2, dict(psi=-14, tilt=.08, eo=1, **LK))], [(.25, '44')], face=-1, holdR=phoneb, holdL=mbox, fR='fist')], [(.25, '44')], fx=[tag('太医 夏无且', .1, 9)], props=(), **hall)
    dou('d15', '45', bg=YEL, lead=.06, tail=.10, sl=TT)
    sh('d16', 1.15, 'hall0', push(960, 560, 1.3, 1.36), [bd('tai', 960, 1420, 860, [(0, dict(psi=0, sm=0, br=.6)), (.22, dict(ba=1.3, sm=-.4, es=1.15)), (.85, dict(lean=.12, mo=.8))])], props=(late(burst(0, 99, *YEL, 960, 500, fade=0), .22),), fx=[lift(.22, .85)], shake=[(.22, 20)], zoom=(1, 1.06), **hall)
    sh('d17', 1.35, 'hall0', push(960, 560, 1.2, 1.24), [bd(J, 760, 960, 640, [(0, dict(psi=-6, sm=0, br=.3)), (.22, dict(psi=-14, es=1.4, br=1)), (.36, dict(eo=-1, sm=-.6, mo=.6, aR=-2.6, aL=2.6))], rot=[(0, (0.,)), (.36, (0.,)), (.62, (1.45,))])], fx=[fly(BOX, .0, .34, (-300, 700), (640, 430), (.6, .5), 380, 260), fly(BOX, .34, .5, (640, 430), (120, 1300), (.5, .5), -260, 160), flash(.33, .12, 1.), late(lambda fr, t, s_: t < .9 and aff(fr, word('咣', 380, (255, 210, 40)), 1000, 330, 1.2 - .2 * clamp((t - .34) / .12), 8), .34)], shake=[(.34, 40), (.62, 18)], zoom=(1, 1), **hall)
    # ================= 五、规矩来了
    q = D('46'); sh('e1', q + .75, 'hall0', push(960, 560, 1.3, 1.4), [bd(Y, 960, 1330, 900, [(0, dict(psi=0, ba=.4, sm=1.2, aR=-2.75, eR=-.1, aL=.8, eL=1.0)), (.35 + q, dict(eo=-1))], [(.3, '46')], holdR=swordh, fR='fist')], [(.3, '46')], [(.3, 9, '好！重重有赏！')], props=(burst(.0, 99, *YEL, 960, 480, fade=0),), fx=[flash(0, .16, .9), star_(.12, 1330, 120)], shake=[(0, 18)], zoom=(1, 1.06))
    q = D('47'); mm = [bd(B_, x, y, h, [(0, dict(psi=0, sm=-.05, eo=.8, aR=-.6))], v, go=[(0, x), (9, x)], hop=[(.18 * i + .06 * j, .12) for i in range(9)], **k) for j, (x, y, h, v, k) in enumerate(((640, 930, 520, (), {}), (1290, 930, 520, (), {}), (960, 1060, 640, [(.15, '47')], dict(holdR=edict))))]; sh('e2', q + .35, 'hall2', push(960, 500, 1.25, 1.35), mm, [(.15, '47')], [(.15, .15 + q * .55, '批下来了'), (.15 + q * .55, 9, '护驾')], zoom=(.92, 1.14), shake=[(.18 * i, 5) for i in range(8)])
    q = D('48'); sh('e3', q + .3, 'hall0', push(960, 560, 1.4, 1.5), [hd(Y, 960, 510, 300, [(0, dict(psi=10, sm=1.0, ba=.6, aR=-1.5, eR=-.05)), (.1 + q * .55, dict(psi=14, aR=-1.75, lean=.06))], [(.08, '48')])], [(.08, '48')], [(.08, 9, '来得正好！抓人！')], bb=6, **hall)
    q = D('49'); c1, c2 = .55 + q * .42, .55 + q * .72; sh('e4', .55 + q + .3, 'hall0', push(960, 560, 1.4, 1.42), [hd(B_, 430, 380, 150, [(0, dict(psi=10, sm=-.05, eo=.7, pitch=-.2)), (c1, dict(pitch=0, eo=.8))], [(.5, '49')]), hd('tai', 1500, 380, 150, [(0, dict(psi=10, sm=.8, eo=-1)), (c1, dict(eo=1, sm=0, br=.5)), (c2, dict(es=1.35, br=1, sm=-.5))], face=-1)], [(.5, '49')], [(.5, c1, '一尺二'), (c1, c2, '超了'), (c2, 9, '带走')], fx=[measure(BOX, 960, 670, .78, .12, 960, .76), pop_('超了', c1, 960, 300, 240)], bb=6, shake=[(c1, 14)], zoom=(1, 1), **hall)
    haul = lambda name, who, n, x0, x1, dy, lead, tail, sub, **k: sh(name, lead + D(n) + tail, 'hall2', push(960, 480, 1.15, 1.15), [bd(B_, x0 + q_ * 270, 1000, 640, [(0, dict(psi=0, sm=-.05, eo=.8, aR=-1.2 if q_ < 0 else .1, aL=1.2 if q_ > 0 else -.1))], go=[(0, x0 + q_ * 270), (lead + D(n) + tail, x1 + q_ * 270)], hop=[(.2 * i, .06) for i in range(14)]) for q_ in (-1, 1)] + [bd(who, x0, 960 - dy, 600, [(0, dict(psi=0, es=1.35, br=1, sm=-.5, aR=-1.6, aL=1.6))] + [(.12 * i, dict(tilt=.12 * (-1) ** i, lean=.08 * (-1) ** i, fAx=0)) for i in range(1, 30)], [(lead, n)], go=[(0, x0), (lead + D(n) + tail, x1)], shadow=0)], [(lead, n)], sub, zoom=(1, 1), **k)
    haul('e5', 'tai', '50', 760, 1500, 90, .06, .25, None)
    q = D('51'); sh('e6', 2.35 + q, 'hall0', push(960, 560, 1.4, 1.42), [hd(Y, 1500, 370, 165, [(0, dict(psi=10, sm=1.3, eo=-1)), (.9, dict(eo=1, sm=.6, lx=-2, pitch=-.1)), (1.5, dict(sm=0, br=.5)), (1.9 + q, dict(es=1.3, br=1, sm=-.5))], face=-1), hd(B_, 400, 370, 150, [(0, dict(psi=12, sm=-.05, eo=.6, pitch=-.2)), (1.65, dict(pitch=0, eo=.8))], [(1.85, '51')])], [(1.85, '51')], fx=[measure(SWD, 1000, 690, .68, .2, 213, .21, (.22, 6, 262)), pop_('七尺', 1.85, 960, 300, 260)], bb=6, zoom=(1, 1), shake=[(1.85, 14)], **hall)
    q = D('52'); sh('e7', q + .45, 'hall0', push(960, 560, 1.4, 1.5), [hd(Y, 960, 500, 330, [(0, dict(psi=0, es=1.4, br=1.2, sm=-.5, aR=-1.3, eR=-1.8))], [(.15, '52')])], [(.15, '52')], props=(burst(0, 99, *BLU, 960, 500, fade=0),), shake=[(.15, 22)], zoom=(1, 1.12))
    q = D('53'); guard('e8', '53', lead=.5, tail=.55, z=(1., 1.18), sub=[(.5, 9, '朕 也不例外')], fx=[gray(0, .5, .85)])
    haul('e9', Y, '54', 700, 1560, 130, .05, .25, [(.05, 9, '那他呢！！')], shake=[(.2 * i, 5) for i in range(9)])
    q = D('55'); c1, c2 = .75 + q * .32, .75 + q * .68; sh('e10', .75 + q + .7, 'hall0', push(960, 560, 1.4, 1.42), [hd(B_, 1420, 400, 175, [(0, dict(psi=10, sm=-.05, eo=.6, pitch=-.2)), (c1, dict(pitch=0, eo=.8)), (c2, dict(eo=-1, sm=.9, pitch=-.35)), (c2 + .5, dict(pitch=0))], [(.7, '55')], face=-1), hd(J, 480, 420, 170, [(0, dict(psi=10, eo=.4, sm=-.3, tilt=-.1)), (.5, dict(eo=1, es=1.1)), (c2 + .1, dict(sm=.3, br=.6, tilt=.1))])], [(.7, '55')], [(.7, c1, '七寸'), (c1, c2, '{合规}'), (c2, 9, '您忙')], fx=[measure(DAG, 814, 740, .9, .22, 990), pop_('合规', c1, 960, 300, 230, (40, 160, 70), -10)], bb=6, zoom=(1, 1), **hall)
    # ================= 六、空殿
    sh('f1', 1.7, 'hall0', push(960, 560, 1.0, 1.03), [bd(J, 960, 1010, 330, [(0, dict(psi=-14)), (.6, dict(psi=14)), (1.2, dict(psi=0))])], zoom=(1, 1.03))
    q = D('56'); sh('f2', 1.0 + q + .25, 'hall3', push(960, 420, 1.3, 1.36), [hd(J, 620, 560, 260, [(0, dict(psi=14, eo=1, sm=0, br=.5)), (.55, dict(psi=-14, lx=-3)), (.85, dict(psi=12, tilt=.10, sm=.4, **LK))], [(1.0, '56')], **ph)], [(1.0, '56')], bb=2)
    dou('f3', '57', bg=YEL, sl=TP, rot=4, more=[confetti(.10 + D('57') * .5)])
    sh('f4', D('58') + .75, 'hall3', push(960, 420, 1.45, 1.5), [hd(J, 960, 520, 290, shy, [(.15, '58')])], [(.15, '58')], props=(bubbles(),), fx=[hail(.2, 0, 480, 520), hail(.45, 0, 1450, 460)])
    q = D('59'); sh('f5', q + .55, 'hall2', push(960, 520, 1.12, 1.2), [bd('chu', 960, 1010, 640, [(0, dict(psi=0, sm=.1, pitch=-.2, eo=.6, aR=-1.1, eR=-.7, aL=1.1, eL=.7)), (.2 + q * .7, dict(pitch=0, eo=1, sm=.8))], [(.2, '59')], holdR=scrollr)], [(.2, '59')], fx=[tag('楚国', .1, 9)])
    sh('f6', 1.25, 'hall1', push(960, 760, 1.6, 1.7), (), props=(tint((60, 34, 30), .35), mapout([(0, 300), (.25, 1100), (.4, 1200), (.75, 2600)], .74)), bb=8, zoom=(1., 1.05))
    sh('f7', 1.0, 'hall3', push(960, 420, 1.45, 1.5), [hd(J, 960, 520, 290, [(0, dict(psi=0, eo=-1, sm=1.4, tilt=.1, aR=-2.1, eR=-2.0, aL=2.1, eL=2.0)), (.35, dict(eo=1)), (.7, dict(sm=-.4, br=.8, tilt=0, es=1.2))])], fx=[gray(.36, .8, .8)], zoom=(1, 1.10))
    rant('f8', '60', who=J, y=300, R=235, bg=YEL, tail=.12, more=[tip(1560, 560, 180, 1.1)])
    q = D('61'); s = GW('f9', '61', .55, 2.3); s.title = (.55 + q + .35, '朕的豆包'); s.shake = [(.55 + q + .37, 30)]; s.subs = [(.55, .55 + q + .3, st('61'))]
    # ================= 片尾 牢房
    a, b = D('62'), D('63'); s = sh('g1', .7 + a + .75 + b + 1.3, 'study0', push(960, 540, 1, 1), [bd(Y, 660, 1230, 760, [(0, dict(psi=0, sm=-.6, eo=.5, br=.8, pitch=-.1)), (.55, dict(psi=16, lx=3, eo=.8, tilt=.08)), (a + b + 1.7, dict(sm=.6, psi=6)), (a + b + 2.0, dict(eo=-1, sm=1.3, tilt=-.1))], [(.7, '62')], shadow=0), bd('tai', 1290, 1230, 720, [(0, dict(psi=0, sm=-.5, eo=.45)), ], [(1.4 + a, '63')], shadow=0)], [(.7, '62'), (1.4 + a, '63')], [(.7, .8 + a, st('62')), (1.4 + a, 1.9 + a + b, '{天下第一}')], props=(cell(),), fx=[cage], zoom=(1, 1.03), fade=.4)
    for s in S: s.chat = None
    return S
def lift(t0, t1):
    """太医把药箱举过头顶，再甩出去"""
    def f(fr, t, s_):
        if t < t0: return
        u = clamp((t - t0) / .14); w = clamp((t - t1) / .2); by = 640 - 470 * u + 5 * math.sin(t * 50); bx = 960 + 900 * w * w
        for q in (-1, 1): P = np.int32([[960 + q * 78, 860], [960 + q * 300, 640], [bx + q * 215, by + 60]]); cv2.polylines(fr, [P], False, (12, 11, 12), 58, cv2.LINE_AA); cv2.polylines(fr, [P], False, (90, 160, 217), 32, cv2.LINE_AA); cv2.circle(fr, (int(bx + q * 215), int(by + 60)), 42, (12, 11, 12), -1, cv2.LINE_AA)
        aff(fr, BOX(), bx, by - 20, .52 * (1 + .5 * w), 30 * w)
    f.lift = (t0, t1); return f
def mk(k, v): f = lambda fr, t, s_: None; setattr(f, k, v); return f
def late(g, t0):
    f = lambda fr, t, s_: t >= t0 and g(fr, t, s_)
    f.late = t0; return f
def star_(t0, x, y):
    def f(fr, t, s_):
        if t0 <= t < t0 + .5: star(fr, x, y, 90 * math.sin(math.pi * (t - t0) / .5), (255, 255, 255))
    f.ting = t0; return f
def orbit(x, y): return lambda fr, t, s_: [star(fr, x + 170 * math.cos(t * 6 + i * 2.1), y + 34 * math.sin(t * 6 + i * 2.1), 34, (70, 220, 255)) for i in range(3)]
def make():
    s = build(); O_ = []; t = 0.
    for q in s: O_ += [(t + a, t + b, x) for a, b, x in q.subs]; t += q.dur
    return s, O_
if __name__ == '__main__':
    X = None
    if len(sys.argv) > 1 and sys.argv[1] in ('snd', 'go'): import sfx5 as X
    cli(make, X and X.mix)
