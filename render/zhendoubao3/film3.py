# -*- coding: utf-8 -*-
"""《朕的豆包》对白版：没有旁白，角色自己开口。 python3 film3.py time | sheet 图.jpg | at 图.jpg 镜头:秒 … | part 起 止 段.mp4 | snd"""
import sys, os, json, math, random
import film2 as F2
from film2 import *
import stage, huo, bao
from bao import Bao, dots3, gloom, crow, tag, confetti
from phone import Chat, back
import yt
from script3 import L as LINES
VO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vo.json'))); bao.VO = VO; TX = {n: t for n, w, t in LINES}; D = lambda n: VO[n]['d']
huo.WHO['haie'] = dict(huo.WHO['hai'], hat='mian', c='#3d3a5c', belt='#f4b731')


# 嘴跟着配音音量走
class M(P):
    vo = ()
    def state(s, t):
        c = P.state(s, t)
        for t0, n in s.vo:
            if t0 - .02 <= t <= t0 + D(n) + .02: v = bao.mouth(((t0, n),), t); v *= SOFT.get(n, 1.); c['mo'] = 0. if v < .07 else .10 + .62 * v; c['tilt'] = c['tilt'] + .025 * math.sin(t * 9) * v
        return c
SOFT = dict.fromkeys('03 05 06 20 27 31 38 39 41 48 51 52 55 57 69 71 75'.split(), .42); SOFT.update({'25': .6, '53': .55, '61': .5, '63': .6, '65': .55, '67': .4, '43': .5})
def hd(who, x, y, R, keys=(), vo=(), **k): sc = R / 66.5; m = M(who, x, y + 318 * sc, 300 * sc, keys, shadow=0, **k); m.sk = 1.; m.vo = vo; return m
def bd(who, x, y, h, keys=(), vo=(), **k): m = M(who, x, y, h, keys, **k); m.vo = vo; return m
def give(m, vo): m.__class__ = M; m.vo = vo; return m
clean = lambda s: s.replace('，', ' ').replace('。', ' ').replace('！', ' ').replace('、', ' ').strip()
S = []; NAMES = {}
def A(name, dur, pl, bg, men=(), vo=(), sub=None, **k):
    """vo=[(秒,句号)] 这个镜头里响的台词；秒为负=上个镜头说了一半接过来"""
    k.setdefault('zoom', (1., 1.04)); s = Shot(name, dur, pl, bg, men, **k); return reg(s, name, dur, vo, sub)
def reg(s, name, dur, vo=(), sub=None):
    g = [f for f in s.fx if hasattr(f, 'gloom')]; s.fx = [f for f in s.fx if not hasattr(f, 'gloom')]; s.props = tuple(s.props) + tuple(g)
    s.dur = round(dur * 25) / 25; s.vo = list(vo); s.name = name; s.subs = sub if sub is not None else [(max(0, a), min(s.dur, a + D(n) + .12), clean(TX[n])) for a, n in vo]; NAMES[name] = len(S); S.append(s); return s
def BB(name, n, pl, bg, ex, lead=.08, tail=.12, tags=(), off=None, dur=None, sub=None, x=960, rot=-3, dim=.2, more=(), k2=None, vo=None, men=(), cu=False, **k):
    """豆包说话的镜头"""
    k2 = dict(k2 or {}); x = 1370 if men else x
    if cu: k2.update(z=(1.72, 1.86), y=-175, enter=False)
    v = [(lead if off is None else off, n)] if vo is None else vo; d = dur or v[-1][0] + D(v[-1][1]) + tail; return A(name, d, pl, bg, men, v, sub, bb=10, fx=[Bao(ex, tags, v, x=x, rot=rot, dim=dim, **(k2 or {}))] + list(more), **k)
def one(name, n, who, pl, bg, x, y, R, K, lead=.10, tail=.14, face=1, bb=6, hk=None, more=(), **k):
    v = [(lead, n)]; return A(name, lead + D(n) + tail, pl, bg, [hd(who, x, y, R, K, v, face=face, **(hk or {}))], v, bb=bb, fx=list(more), **k)


def cup(P_, O_, ink, G, E): G('rotate(150) translate(0 -88)'); P_('M-17 32Q-15 56 -7 58L9 58Q17 56 19 32Z', '#f4efe2', ink, 2.2); O_(1, 32, 18, 5.5, '#8fbf6a', ink, 2); P_('M-6 22q-5 -7 0 -13M7 22q-5 -7 0 -13', None, '#ffffff', 2.4); E()


def build():
    S.clear(); NAMES.clear(); O = {s.name: s for s in F2.build()}; nop = lambda s, keep=(): [f for f in s.fx if not hasattr(f, 'pop') or f.pop[1] in keep]
    LK = dict(aR=-1.35, eR=-1.7, pitch=.10); ph = dict(holdR=phoneb, fR='fist'); Y = 'ying'; hall = dict(lt='hall')
    RED = ((255, 120, 90), (235, 52, 40)); YEL = ((255, 226, 90), (255, 176, 40)); BLU = ((170, 205, 255), (112, 150, 235)); PNK = ((255, 214, 226), (255, 160, 190))
    # ============ 一、夸朕
    s = O['0']; s.fx = nop(s) + [tag('公元前227年 咸阳宫')]; give(s.men[0], [(.35, '01')]); reg(s, 'kua1', 1.85, [(.35, '01')])
    BB('kua2', '02', 'hall3', push(960, 480, 1.3, 1.34), 'star', k2=dict(z=(1.0, 1.08)))
    one('kua3', '03', Y, 'hall3', push(960, 420, 1.5, 1.52), 980, 500, 300, [(0, dict(psi=8, sm=0, **LK))], lead=.30, tail=.22, hk=ph)
    BB('kua4', '04', 'hall3', push(960, 480, 1.3, 1.34), [(0, 'happy')], rot=4, tail=.16, men=[hd(Y, 530, 510, 265, [(0, dict(psi=16, sm=.1, eo=.8, lx=3)), (.8, dict(sm=1.1, eo=-1))])])
    A('kua5', D('05') + .42, 'hall2', push(960, 480, 1.25, 1.3), [hd('chen2', 1330, 500, 215, [(0, dict(psi=-14, sm=0)), (.9, dict(es=1.2, br=.8, psi=-16))], face=1), hd('chen', 740, 520, 270, [(0, dict(psi=10, sm=-.2, lx=3)), (.4, dict(psi=16, tilt=.12))], [(.18, '05')])], [(.18, '05')], bb=4, **hall)
    one('kua6', '06', Y, 'hall5', push(960, 470, 1.3, 1.42), 960, 480, 380, [(0, dict(psi=-14, sm=-.3, lx=-4, ba=.35, eo=.7, **LK))], lead=.25, tail=.10, hk=ph, lt='throne')
    A('kua7', .95, 'hall2', push(960, 480, 1.25, 1.3), [hd('chen2', 1330, 500, 215, [(0, dict(psi=6, eo=0, sm=0))]), hd('chen', 740, 520, 270, [(0, dict(psi=0, es=1.4, br=1, sm=-.4))])], bb=4, fx=[gloom(.1, 60, 0, 330, 330)], **hall)
    # ============ 二、图穷匕见
    scr = lambda P_, O_, ink, G, E: (P_('M-46 38h92v15h-92Z', '#e8d3a0', ink, 2.4), P_('M-52 35h9v21h-9ZM43 35h9v21h-9Z', '#8a3a2c', ink, 2), P_('M-8 38h13v15h-13Z', '#d8372a', None))
    A('jing1', 1.42, 'hall1', push(960, 560, 1.05, 1.12), [bd('jing', 700, 1180, 800, [(0, dict(psi=16, kn=1, sm=1.1, eo=-1, aR=-1.25, eR=-.3, aL=-1.2, eL=-.3))], [(.12, '07')], holdR=scr)], [(.12, '07')], bb=2, fx=[back(Y, 1560, 830, 330, 4, side=-1)], **hall)
    A('jing2', D('07') - 1.3 + .22, 'hall1', push(960, 520, 1.3, 1.36), [hd('jing', 960, 500, 290, [(0, dict(psi=10, sm=1.2, eo=-1)), (.45, dict(eo=.8, lx=4, sm=1.0))], [(-1.3, '07')])], [(-1.3, '07')], sub=[(0, D('07') - 1.2, '您慢慢打开')], bb=7, **hall); S[-2].subs = [(.12, 1.42, '陛下 燕国土特产 地图')]
    one('jing3', '08', Y, 'hall3', push(960, 420, 1.5, 1.56), 980, 500, 300, [(0, dict(psi=12, sm=.1, br=.4, tilt=.08, **LK))], hk=ph)
    BB('jing4', '09', 'hall3', push(960, 480, 1.3, 1.34), 'happy', tags=[(.35, '{匕首}!!')], tail=.10)
    A('jing5', 1.75, 'hall0', push(960, 560, 1.4, 1.42), [hd('jing', 560, 520, 235, [(0, dict(psi=16, sm=1.0, eo=.9)), (.75, dict(sm=.2)), (1.15, dict(sm=-.5, es=1.25, br=.8))]), hd(Y, 1380, 500, 235, [(0, dict(psi=14, sm=0, **LK)), (.9, dict(es=1.2, br=.7))], face=-1, **ph)], bb=5, fx=[dots3(.35, 850, 300)], **hall)
    one('jing6', '10', 'jing', 'hall0', push(960, 560, 1.5, 1.56), 960, 500, 330, [(0, dict(psi=6, ba=1.2, sm=-.6, aR=-2.3, eR=-.3))], hk=dict(holdR=dagger, fR='fist'), tail=.10, props=(burst(.04, 9, *RED, 960, 500),), shake=[(.06, 16)], **hall)
    s = O['2']; s.fx = nop(s) + [tag('绕柱中', .1, 9)]
    for m in s.men: give(m, [(.12, '11'), (1.62, '13')] if m.who == 'jing' else [(.90, '12')])
    reg(s, 'rao1', 3.5, [(.12, '11'), (.90, '12'), (1.62, '13')])
    BB('rao2', '14', 'hall4', push(700, 540, 1.6, 1.6, 1200), 'star', dur=2.1, tags=[(.55, '绕柱{3}圈')], more=[confetti(.05)], rot=-6, sub=[(.08, 2.1, '恭喜您 绕柱三圈')], shake=[(.3, 7), (.8, 7), (1.3, 7), (1.8, 7)], **hall)
    bob = [(0, dict(psi=14, es=1.3, br=1, mo=.3, lean=.12))] + [(.18 * i, dict(tilt=.06 * (-1) ** i, hy=6 * (i % 2))) for i in range(1, 12)]
    A('rao3', D('14') - 2.02 + .10, 'hall4', push(500, 540, 1.5, 1.5, 1500), [hd('jing', 420, 560, 150, [(0, dict(psi=16, ba=1, mo=.5, lean=.15))] + [(.2 * i, dict(tilt=.08 * (-1) ** i)) for i in range(1, 10)], bl=1.5), hd(Y, 1130, 500, 285, bob, **ph)], [(-2.02, '14')], sub=[(0, D('14') - 1.95, '击败了全国{99%}的皇帝')], bb=4, **hall)
    one('rao4', '15', Y, 'hall4', push(960, 540, 1.6, 1.7), 960, 500, 390, [(0, dict(psi=4, ba=1.3, sm=-.9, sq=1.12))], lead=.05, tail=.12, props=(burst(0, 9, *RED, 960, 500, fade=0),), shake=[(.05, 24)], hk=ph, **hall)
    BB('rao5', '16', 'hall4', push(960, 540, 1.6, 1.64), 'scared', cu=True, tail=.05, rot=5, shake=[(.05, 14)], **hall)
    s = O['5']; s.fx = nop(s, ('锵！',)); [give(m, [(.72, '17')]) for m in s.men[1:]]; reg(s, 'jian1', 1.75, [(.72, '17')])
    A('jian2', D('18') + .95, 'hall0', push(960, 560, 1.5, 1.56), [hd('jing', 1080, 520, 290, [(0, dict(psi=16, es=1.3, br=1, sm=.3, aR=-2.7, eR=.5, aL=2.6, eL=-.5)), (.5, dict(es=1.12, sm=1.0, br=.8)), (D('18') + .45, dict(psi=4, sm=.4, es=1.3))], [(.30, '18')], face=-1), bd(Y, 40, 1560, 1150, [(0, dict(psi=14, aR=-1.42, eR=-.05))], holdR=swordh, fR='fist')], [(.30, '18')], bb=5, **hall)
    s = O['7']; s.fx = nop(s); reg(s, 'title', 1.75)
    # ============ 三、打楚国
    one('chu1', '19', Y, 'hall3', push(960, 420, 1.5, 1.56), 980, 500, 300, [(0, dict(psi=10, sm=0, ba=.3, **LK))], hk=ph, more=[tag('公元前225年')], lead=.30)
    one('chu2', '20', 'wang', 'hall2', push(960, 520, 1.3, 1.34), 900, 480, 300, [(0, dict(psi=8, sm=-.1))], lead=.10, tail=.12, **hall)
    BB('chu3', '21', 'hall2', push(960, 480, 1.3, 1.34), 'smile', tail=.10)
    one('chu4', '22', 'lixin', 'hall2', push(960, 520, 1.3, 1.4), 980, 510, 330, [(0, dict(psi=8, ba=1., sm=-.4, aR=-2.7, eR=-.2))], lead=.08, tail=.16, face=-1, props=(burst(.04, 9, *YEL, 960, 500),), shake=[(.08, 16)], **hall)
    one('chu5', '23', Y, 'hall3', push(960, 420, 1.45, 1.5), 1000, 500, 290, [(0, dict(psi=-12, sm=.8, eo=.8, aL=1.2, eL=1.0)), (.7, dict(eo=-1, sm=1.2))], hk=ph, face=-1, tail=.2)
    BB('chu6', '24', 'hall3', push(960, 480, 1.3, 1.34), 'firm', rot=4, tail=.18, men=[hd(Y, 530, 510, 265, [(0, dict(psi=16, sm=.4, eo=.8, lx=3)), (.6, dict(sm=-.4, ba=.4))])])
    A('chu7', D('25') + .95, 'hall5', push(960, 470, 1.3, 1.5), [hd(Y, 960, 490, 350, [(0, dict(psi=4, ba=.45, sm=-.3, eo=.75, **LK))], [(.45, '25')], **ph)], [(.45, '25')], bb=8, fx=[gloom(D('25') + .5, 1180, 0, 420, 300)], lt='throne', zoom=(1., 1.14), vig=1.4)
    BB('chu8', '26', 'hall5', push(960, 480, 1.3, 1.34), 'happy', lead=.04, tail=.14, lt='throne', cu=True)
    A('chu9', D('27') + .75, 'hall2', push(960, 520, 1.25, 1.3), [hd('lixin', 1390, 510, 220, [(0, dict(psi=4, eo=-1, sm=1.2))], face=-1), hd('wang', 760, 500, 290, [(0, dict(psi=16, sm=-.2, eo=.7, lx=3)), (D('27') + .3, dict(psi=0, eo=.55, lx=0))], [(.2, '27')])], [(.2, '27')], bb=4, **hall)
    s = O['12']; s.fx = nop(s) + [tag('楚国 前线', .05, 2.8)]; s.men += [bd('lixin', 640, 1190, 760, [(0, dict(lean=.2, aR=-2.6, eR=-.1, ba=1, sm=-.4, psi=14)), (1.26, dict(lean=.2, es=1.35, br=1, ba=0, aR=-2.4, aL=2.3))], [(.12, '28'), (1.46, '29')], go=[(0, 380), (1.25, 1220), (1.45, 1220), (3.0, -100)], face=[(0, 1), (1.3, -1)])]; reg(s, 'chu10', 2.75, [(.12, '28'), (1.46, '29')], sub=[(.12, .85, '冲啊'), (1.46, 2.2, '撤啊')])
    jog = lambda o, **k: [(0, k)] + [(.15 * i, dict(tilt=.07 * (-1) ** i, hy=7 * ((i + o) % 2))) for i in range(1, 24)]
    t2 = .12 + D('30') + .18
    A('chu11', t2 + D('31') + .75, 'field0', push(1300, 560, 1.4, 1.4, 700), [hd('bing2', 1330, 540, 215, jog(0, psi=14, br=.7, sm=-.3, es=1.05), [(.12, '30')], face=-1), hd('lixin', 720, 500, 265, jog(1, psi=12, sm=-.3) + [(t2 + D('31') + .1, dict(psi=-4, eo=.6))], [(t2, '31')], face=-1)], [(.12, '30'), (t2, '31')], bb=3, ex=.95, fx=[dust(i * .3, 1650, 1040, 200, seed=i) for i in range(9)])
    one('chu12', '32', Y, 'hall3', push(960, 420, 1.5, 1.6), 960, 500, 340, [(0, dict(psi=8, ba=1.1, sm=-.6, **LK))], hk=ph, props=(burst(.02, 9, *RED, 960, 500),), tail=.10)
    BB('chu13', '33', 'hall3', push(960, 480, 1.3, 1.34), [(0, 'smile'), (.75, 'blank'), (1.5, 'happy')], tail=.14, men=[hd(Y, 530, 510, 265, [(0, dict(psi=14, ba=1.1, sm=-.6)), (.7, dict(ba=.3, sm=-.1, br=.4)), (1.5, dict(ba=0, eo=.6, sm=-.3))])])
    A('chu14', 1.15, 'hall3', push(960, 420, 1.5, 1.52), [hd(Y, 960, 500, 330, [(0, dict(psi=6, sm=-.2, eo=.55, **LK))], **ph)], bb=7, fx=[gloom(.12, 1150, 0, 420, 320)])
    # ============ 四、仙丹
    s = O['17']; s.fx = [f for f in nop(s) if f is not None][:2] + [tag('仙丹 推销现场')]; give(s.men[0], [(.25, '34')]); cut = 1.55; reg(s, 'dan1', cut, [(.25, '34')], sub=[(.25, cut, '陛下 仙丹')])
    A('dan2', D('34') + .25 - cut + .14, 'dan1', push(960, 540, 1.1, 1.2), [hd('fang', 960, 510, 310, [(0, dict(psi=10, sm=1.1, eo=.9, aR=-1.6, eR=-1.2, aL=1.6, eL=1.2)), (.5, dict(eo=-1, tilt=.1)), (1.1, dict(tilt=-.1))], [(.25 - cut, '34')])], [(.25 - cut, '34')], sub=[(0, .72, '吃了活一万年'), (.72, 9, '童叟无欺噻')], bb=5, fx=[])
    one('dan3', '35', Y, 'dan1', push(960, 540, 1.1, 1.16), 1000, 500, 290, [(0, dict(psi=14, sm=0, **LK)), (.5, dict(aR=-1.6, eR=-.9))], face=-1, hk=ph, tail=.42, more=[flash(.10 + D('35') + .10, .2, .9)])
    BB('dan4', '36', 'dan1', push(900, 540, 1.3, 1.36), [(0, 'blank'), (1.0, 'scared')], tags=[(.4, '{水银} 有毒')], tail=.14, k2=dict(size=540))
    one('dan5', '37', 'fang', 'dan1', push(960, 540, 1.1, 1.2), 960, 510, 330, [(0, dict(psi=-8, ba=1.1, sm=-.5, aR=-2.2, aL=2.1, eR=-.4, eL=.4))], tail=.12, props=(burst(.04, 9, *YEL, 960, 500),), shake=[(.06, 12)])
    one('dan6', '38', Y, 'dan1', push(960, 540, 1.1, 1.16), 1000, 500, 290, [(0, dict(psi=14, sm=0, br=.3, **LK))], face=-1, hk=ph, tail=.10)
    A('dan7', 1.05 + D('39') + .35, 'dan1', push(960, 540, 1.15, 1.2), [hd('fang', 960, 510, 310, [(0, dict(psi=10, es=1.25, br=.7, sm=-.2)), (.5, dict(psi=-14, lx=-5, es=1.12)), (.95, dict(sm=.6)), (1.05 + D('39'), dict(psi=-17, lx=-6))], [(1.05, '39')])], [(1.05, '39')], bb=5, fx=[dots3(.2, 1330, 330, .22)])
    BB('dan8', '40', 'dan1', push(900, 540, 1.3, 1.36), 'blank', rot=3, tail=.2, cu=True)
    one('dan9', '41', Y, 'dan1', push(960, 540, 1.15, 1.3), 960, 500, 340, [(0, dict(psi=6, ba=.4, sm=-.2, eo=.8, **LK))], hk=ph, lead=.2, tail=.22)
    BB('dan10', '42', 'dan1', push(900, 540, 1.3, 1.36), 'happy', lead=.04, tags=[(1.45, '一天{3}颗')], tail=.10, k2=dict(size=560, enter=False))
    s = O['21']; s.fx = nop(s, ('一颗', '两颗', '三颗！')); s.props = tuple(p for p in s.props if not hasattr(p, 'burst')); reg(s, 'dan11', 1.72)
    sway = [(0, dict(psi=0, eo=-1, sm=1.2, tilt=-.14)), (.8, dict(tilt=.16)), (1.6, dict(tilt=-.16)), (2.3, dict(tilt=.12))]
    one('dan12', '43', Y, 'dan1', push(960, 540, 1.1, 1.16), 960, 500, 320, sway, lead=.2, tail=.15, props=(burst(0, 9, *PNK, 960, 500, fade=0),), zoom=(1.08, 1.0))
    BB('dan13', '44', 'dan1', push(900, 540, 1.3, 1.36), 'blank', tail=.12, men=[hd(Y, 530, 510, 265, [(0, dict(psi=6, eo=-1, sm=1.2, tilt=-.14)), (.6, dict(tilt=.12)), (1.2, dict(tilt=-.1))])])
    A('dan14', .95, 'dan1', push(960, 540, 1.1, 1.1), [hd(Y, 960, 500, 320, [(0, dict(psi=0, eo=-1, sm=1.0)), (.30, dict(eo=1, es=1.35, br=1, sm=-.5))])], bb=6, fx=[gloom(.32, 1150, 0, 400, 300)])
    # ============ 五、亡秦者胡
    s = O['22']; s.vig = .2; reg(s, 'hu1', 1.45, [(.25, '45')], sub=[(.25, 1.45, '亡秦者 {胡}')]); s.fx.append(tag('天降竹简', 0, 9))
    A('hu2', D('45') - 1.2 + .22, 'hall5', push(1100, 420, 1.35, 1.42), [hd(Y, 960, 500, 310, [(0, dict(psi=10, br=.5, sm=-.1, tilt=.12, **LK))], [(-1.2, '45')], **ph)], [(-1.2, '45')], sub=[(0, 9, '胡 是谁？')], bb=8, lt='throne')
    BB('hu3', '46', 'hall5', push(1000, 430, 1.4, 1.46), 'smile', tags=[(.62, '胡{亥}')], tail=.10, lt='throne', men=[hd(Y, 530, 510, 265, [(0, dict(psi=16, sm=0, br=.3, lx=3)), (.8, dict(es=1.25, br=.8, sm=-.4))])])
    s = O['24']; s.fx = nop(s, ('啪',)); give(s.men[0], [(.35, '47')]); reg(s, 'hu4', 2.45, [(.35, '47')])
    A('hu5', D('48') + 1.75, 'hall5', push(1000, 430, 1.4, 1.42), [hd(Y, 960, 500, 330, [(0, dict(psi=0, eo=.5, sm=-.15, **LK)), (.9, dict(br=.5)), (1.6, dict(tilt=.05))], [(.95, '48')], **ph)], [(.95, '48')], bb=8, lt='throne', fx=[gloom(.15, 1160, 0, 400, 310), dots3(.2, 380, 330, .22)])
    A('hu6', D('49') + .30, 'hall5', [(0, (1000, 430, 1.4)), (.95, (1000, 430, 1.4)), (1.1, (1000, 430, 1.65)), (3, (1000, 430, 1.7))], [hd(Y, 960, 500, 330, [(0, dict(psi=8, sm=-.1, br=0, ba=.3, eo=.9)), (.98, dict(ba=1.3, sm=-.8, aR=-2.6, eR=-.1, psi=2, sq=1.1))], [(.12, '49')])], [(.12, '49')], bb=8, lt='throne', props=(burst(1.05, 9, *RED, 960, 500),), shake=[(1.08, 22)])
    s = O['27']; s.fx = nop(s) + [tag('若干年后')]; s.men = s.men[:4] + [hd('bing', 1130, 560, 200, [(0, dict(psi=14, sm=-.3, eo=.7)), (.5, dict(psi=16, br=.4))], [(.35, '50')], face=-1), hd('bing2', 560, 580, 200, [(0, dict(psi=10, sm=-.2, eo=.6))])]; reg(s, 'hu7', D('50') + .5, [(.35, '50')])
    A('hu8', D('51') + .25, 'wall0', push(900, 560, 1.3, 1.34), [hd('bing2', 900, 510, 280, [(0, dict(psi=14, sm=-.1, eo=.6)), (.5, dict(eo=.9, lx=3))], [(.12, '51')])], [(.12, '51')], bb=3)
    A('hu9', D('52') + 2.15, 'wall0', push(900, 560, 1.12, 1.1), [hd('bing', 1300, 520, 235, [(0, dict(psi=14, br=.5, sm=-.1)), (D('52') + .5, dict(psi=-8, eo=.55, sm=-.2))], [(.12, '52')], face=-1), hd('bing2', 640, 530, 235, [(0, dict(psi=12, sm=-.1)), (D('52') + .5, dict(psi=-6, es=1.1, br=.6)), (D('52') + 1.0, dict(eo=.5, br=0))])], [(.12, '52')], bb=2, fx=[crow(D('52') + .35, 170, 1.75)], zoom=(1., 1.))
    # ============ 六、朕会死吗
    NL = dict(sh=(.20, .24, .34)); N = 'yingn'
    one('si1', '53', N, 'study1', push(1060, 480, 1.5, 1.6), 960, 510, 330, [(0, dict(psi=10, br=.7, sm=-.2, **LK)), (.8, dict(psi=14, tilt=.05))], hk=dict(L=NL, **ph), lead=.35, tail=.2, more=[tag('深夜')], tint=(.8, .92, 1.2))
    c = 1.62; BB('si2', '54', 'study0', push(700, 520, 1.5, 1.6), 'happy', dur=c + .08, tags=[(.55, '{49}岁 {沙丘}')], sub=[(.08, .5, '会'), (.5, c + .08, '四十九岁 死在沙丘')], k2=dict(size=540), lt='study')
    A('si3', D('54') - c + .3, 'study0', push(700, 520, 1.5, 1.6), [hd('zhao', 480, 500, 250, [(0, dict(psi=14, sm=.2, eo=.7)), (.7, dict(sm=1.1, eo=.6))], dark=[(0, 0.), (.5, .9)]), hd(N, 1300, 520, 280, [(0, dict(psi=6, es=1.2, br=.8, sm=-.3, **LK))], L=NL, **ph)], [(-c, '54')], sub=[(0, 9, '{赵高}改您遗诏')], bb=7, lt='study', tint=(.8, .92, 1.2))
    one('si4', '55', 'zhao', 'study0', push(700, 520, 1.5, 1.56), 960, 500, 310, [(0, dict(psi=8, sm=.7, eo=-1, aR=-1.0, eR=-1.5))], lead=.3, tail=.18, hk=dict(holdR=cup), lt='study', tint=(.8, .92, 1.2))
    one('si5', '56', N, 'study1', push(1060, 480, 1.5, 1.6), 960, 510, 340, [(0, dict(psi=-12, es=1.35, br=1, sm=-.5, lx=-3))], hk=dict(L=NL), lead=.32, tail=.12, props=(burst(.02, 9, *BLU, 960, 500),), shake=[(.03, 12)])
    one('si6', '57', 'zhao', 'study0', push(700, 520, 1.5, 1.52), 960, 500, 310, [(0, dict(psi=0, sm=.1, eo=.8))], lead=.3, tail=.18, lt='study', tint=(.8, .92, 1.2))
    BB('si7', '58', 'study0', push(700, 520, 1.5, 1.5), 'blank', tail=.12, lt='study', cu=True)
    A('si8', 1.05, 'study0', push(700, 520, 1.5, 1.5), [hd('zhao', 960, 500, 330, [(0, dict(psi=0, sm=.1, eo=.8)), (.3, dict(psi=14, lx=5)), (.65, dict(sm=1.0))])], bb=7, lt='study', tint=(.8, .92, 1.2), fx=[gloom(.3, 1160, 0, 380, 280)])
    s = O['31']; s.fx = nop(s, ('哐!!',)); s.men[0].talk = (); give(s.men[0], [(.62, '59')]); reg(s, 'si9', 1.95, [(.62, '59')])
    BB('si10', '60', 'study0', push(1500, 940, 1.9, 2.0), 'scared', tail=.30, rot=11, k2=dict(crack=True, sleeve=None, enter=False), lt='study')
    # ============ 七、沙丘
    s = O['33']; s.fx = nop(s) + [tag('公元前210年')]; reg(s, 'qiu1', 1.7)
    s = O['34']; give(s.men[0], [(.35, '61')]); s.men[0].talk = (); reg(s, 'qiu2', D('61') + .55, [(.35, '61')])
    SK = dict(crack=True, sleeve='#7f7a72', trim='#5a2420')
    BB('qiu3', '62', 'car0', push(700, 500, 1.3, 1.34), 'blank', lead=.35, tail=.35, k2=SK, lt='car')
    s = O['36']; s.fx = nop(s); s.men[0].talk = (); give(s.men[0], [(.35, '63')]); reg(s, 'qiu4', D('63') + .5, [(.35, '63')])
    BB('qiu5', '64', 'car0', push(700, 500, 1.4, 1.46), [(0, 'smile'), (.7, 'sorry')], tail=.40, k2=SK, lt='car', rot=3)
    s = O['38']; s.men[0].talk = (); give(s.men[0], [(.40, '65')]); s.men[0].keys = [(0, dict(s.men[0].keys[0][1], br=.9, sm=-.7, eo=.6)), (1.6, dict(psi=16, eo=.75))]; reg(s, 'qiu6', D('65') + .55, [(.40, '65')])
    BB('qiu7', '66', 'car0', push(700, 500, 1.4, 1.46), 'firm', tail=.12, k2=SK, lt='car', cu=True)
    s = {x.name: x for x in F2.build()}['36']; s.fx = [f for f in nop(s)] + [gloom(.2, 1250, 0, 380, 300)]; s.props = (); s.men[0].talk = (); s.men[0].keys = [(0, dict(psi=6, eo=.5, sm=-.3, br=0))]; give(s.men[0], []); reg(s, 'qiu8', 1.0)
    z = {x.name: x for x in F2.build()}; s = z['38']; s.men[0].talk = (); give(s.men[0], [(.35, '67')]); reg(s, 'qiu9', D('67') + .5, [(.35, '67')])
    BB('qiu10', '68', 'car11', push(900, 560, 1.4, 1.46), [(0, 'happy'), (1.0, 'blank')], dur=2.25, tags=[(.3, '备忘 {扶苏}')], k2=dict(SK, fall=1.45, size=540), lt='carn')
    # ============ 八、是胡亥
    s = O['40']; s.fx = nop(s); reg(s, 'gao1', 1.75)
    Z = dict(dark=.8, L=dict(kc=(.78, .8, .9), sh=(.35, .36, .48)))
    one('gao2', '69', 'zhao', 'car10', push(900, 480, 1.4, 1.5), 960, 500, 310, [(0, dict(psi=10, sm=.7, eo=.6, **LK))], lead=.2, tail=.15, hk=dict(**ph, **Z), lt='carn')
    CZ = dict(crack=True, sleeve='#3b2f4c', trim='#5d4b70')
    BB('gao3', '70', 'car10', push(860, 520, 1.4, 1.44), 'firm', tags=[(.3, '{扶苏}!!')], tail=.25, k2=CZ, lt='carn', men=[hd('zhao', 530, 510, 265, [(0, dict(psi=16, sm=.8, eo=.6, lx=3)), (.6, dict(sm=0)), (1.7, dict(psi=8, sm=-.2))], **Z)])
    A('gao4', .7 + D('71') + .35, 'car10', push(900, 480, 1.4, 1.6), [hd('zhao', 960, 490, 390, [(0, dict(psi=2, sm=.1, eo=.7, **LK)), (.7, dict(sm=.4)), (1.5, dict(sm=1.2, eo=.5))], [(.7, '71')], **ph, **Z)], [(.7, '71')], bb=9, lt='carn', zoom=(1., 1.16), vig=1.8)
    BB('gao5', '72', 'car10', push(860, 520, 1.4, 1.44), [(0, 'blank'), (.5, 'think'), (1.25, 'sorry')], lead=1.3, tail=.35, k2=CZ, lt='carn', more=[dots3(.45, 1390, 420, .22)])
    s = O['43']; full = s.fx[0]; s.fx = [lambda fr, t, sh, f=full: f(fr, t + 1.3, sh)]; s.fade = 0; s.chat = None; reg(s, 'gao6', 1.7)
    # ============ 九、收尾
    A('end1', D('73') + .75, 'hall0', push(960, 560, 1.25, 1.5), [bd('haie', 960, 690, 185, [(0, dict(psi=8, sm=1.2, eo=.9, **LK)), (.9, dict(eo=-1, tilt=.1))], [(.5, '73')], shadow=0, **ph)], [(.5, '73')], zoom=(1.25, 1.5), zc=(960, 560), lt='throne', fx=[tag('秦二世 胡亥')])
    BB('end2', '74', 'hall5', push(960, 480, 1.3, 1.34), 'star', tail=.14, lt='throne', k2=dict(crack=True, sleeve='#3d3a5c'), more=[confetti(.1, 50, 4)])
    one('end3', '75', 'zhao', 'hall2', push(960, 480, 1.25, 1.3), 900, 500, 300, [(0, dict(psi=14, sm=-.1, eo=.7, lx=3)), (.4, dict(psi=17, tilt=.12))], lead=.2, tail=.2, **hall)
    A('end4', D('76') + 1.0, 'hall5', push(960, 470, 1.3, 1.42), [hd('haie', 960, 510, 360, [(0, dict(psi=-10, lx=-4, sm=-.3, eo=.8)), (.2, dict(ba=1.3, sm=-.8, psi=0, sq=1.1))], [(.2, '76')])], [(.2, '76')], bb=8, lt='throne', props=(burst(.2, 9, *RED, 960, 500),), shake=[(.22, 22)], fade=.45)
    for s in S: s.chat = None
    return S
def make():
    s = build(); O = []; t = 0.
    for q in s: O += [(t + a, t + b, x) for a, b, x in q.subs]; t += q.dur
    return s, O
if __name__ == '__main__':
    X = None
    if len(sys.argv) > 1 and sys.argv[1] in ('snd', 'go'): import sfx3 as X
    cli(make, X and X.mix)
