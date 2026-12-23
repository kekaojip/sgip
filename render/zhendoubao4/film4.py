# -*- coding: utf-8 -*-
"""《朕的豆包》第一集 刺秦。一场戏闹到底。 python3 film4.py time | part 起 止 段.mp4 | snd"""
import sys, os, json, math
import film3 as F3, film2 as F2
from film3 import *
import bao, huo, yt, script4
from xin import *
from xin import P_ as _p
VO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vo4.json'))); F3.VO = bao.VO = VO; F3.TX.clear(); F3.TX.update({n: t for n, w, t in script4.L}); F3.SOFT.clear(); F3.SOFT.update({'02': .5, '03': .5, '21': .45, '25': .4, '31': .5, '38': .55, '39': .55, '30': .55, '43': .6, '24': .75}); D = F3.D; S = F3.S; NAMES = F3.NAMES
RED = ((255, 120, 90), (235, 52, 40)); YEL = ((255, 226, 90), (255, 176, 40)); BLU = ((170, 205, 255), (112, 150, 235)); PUR = ((214, 150, 255), (120, 50, 200)); GRN = ((190, 240, 130), (110, 190, 70)); WHT = ((255, 255, 255), (226, 232, 240))
LK = dict(aR=-1.35, eR=-1.7, pitch=.10); Y = 'ying'; J = 'jing'; ph = dict(holdR=phoneb, fR='fist'); kn = dict(holdR=dagger, fR='fist'); hall = dict(lt='hall')
SUB = {'06': '豆包豆包 有人要杀朕 怎么办啊', '21': '朕还没统一六国 就要死在语音识别上了', '22': '兄弟我懂', '18': '您说的是哪个 jiàn', '30': '哎 它背后说过我坏话没？', '37': '哎 拍得还挺好看', '38': '咳 发朕一份', '39': '要不 今晚留下吃饭？'}
def st(n): return SUB.get(n) or TX4(n)
def TX4(n): t = F3.TX[n]; return F3.clean(t.replace('？！', '？')).replace('  ', ' ')
def sh(name, dur, pl, bg, men=(), vo=(), sub=None, **k):
    """跟 A 一样，字幕按自然断句"""
    if sub is None: sub = [(max(0, a), min(dur, a + D(n) + .15), st(n)) for a, n in vo]
    return A(name, dur, pl, bg, men, vo, sub, **k)
def rant(name, n, who=Y, x=960, y=330, R=235, bg=RED, lead=.05, tail=.18, pl='hall0', more=(), props=None, rot=0., two=None, **k):
    """崩溃大吼"""
    v = [(lead, n)] if two is None else two; d = v[-1][0] + D(v[-1][1]) + tail; k.setdefault('zoom', (1., 1.10)); k.setdefault('shake', [(max(0, v[0][0]), 26)]); return sh(name, d, pl, push(960, 560, 1.4, 1.5), (), v, props=props if props is not None else (burst(0, 99, *bg, x, y + 120, fade=0),), fx=[beng(who, x, y, R, v, rot=rot)] + list(more), bb=6, **k)
def tip(x, y, rot, z, t0=0, jab=26):
    """从画外戳进来的匕首尖"""
    im = card(lambda g: (_p(g, 'M20 90L360 34L470 90L360 146Z', '#eef4f8', w=11), _p(g, 'M60 90H440', s='#a9bac6', w=6)), 490, 180)
    return lambda fr, t, s_: t >= t0 and aff(fr, im(), x + jab * math.sin(t * 17), y, z, rot)


def build():
    S.clear(); NAMES.clear(); O = {s.name: s for s in F2.build()}; nop = lambda s, keep=(): [f for f in s.fx if not hasattr(f, 'pop') or f.pop[1] in keep]
    # ================= 一、正经得不得了
    s = O['0']; s.fx = [f for i_, f in enumerate(nop(s)) if i_ not in (0, 3)] + [bars(70), tag('公元前227年 咸阳宫', .3, 3)]; s.men[0].keys = [(0, dict(psi=0, sm=0))]; s.men[0].holdR = None; s.men[0].glow = None; s.men.append(bd(J, 960, 1000, 380, [(0, dict(psi=4, kn=1, sm=0, pitch=-.1, aR=-1.3, eR=-.4, aL=1.3, eL=.4))], [(.45, '01')])); s.zoom = (1., 1.10); reg(s, 'a1', D('01') + .75, [(.45, '01')], sub=[(.45, D('01') + .6, st('01'))])
    sh('a2', D('02') + .75, 'hall3', push(960, 420, 1.45, 1.5), [hd(Y, 960, 500, 290, [(0, dict(psi=0, sm=0, ba=.25))], [(.35, '02')])], [(.35, '02')], fx=[bars()])
    q = D('03'); sh('a3', q + .55, 'hall1', push(960, 760, 1.6, 1.7), (), [(.35, '03')], props=(tint((60, 34, 30), .35), mapout([(0, 90), (.35 + q * .10, 300), (.35 + q * .33, 940), (.35 + q * .50, 1000), (.35 + q * .60, 1460), (.35 + q * .74, 1520), (.35 + q * .84, 2600)], .35 + q * .83)), sub=[(.35, .35 + q * .24, '嗯'), (.35 + q * .32, .35 + q * .55, '好山'), (.35 + q * .58, .35 + q * .78, '好水'), (.35 + q * .81, q + .55, '好匕首')], bb=8, zoom=(1., 1.03))
    sh('a4', 1.0 + D('04') + .25, 'hall3', push(960, 420, 1.5, 1.55), [hd(Y, 960, 500, 320, [(0, dict(psi=0, eo=-1, sm=.9)), (.62, dict(eo=1, sm=0)), (1.0, dict(es=1.45, br=1.2, sm=-.6))], [(1.0, '04')])], [(1.0, '04')], props=(burst(1.0, 9, *YEL, 960, 500, fade=0),), shake=[(1.0, 26)], bb=6)
    KILL = lambda name, n, sub=None: sh(name, D(n) + .30, 'hall0', push(960, 560, 1.4, 1.5), [hd(J, 1000, 520, 330, [(0, dict(psi=-6, ba=1.4, sm=-.7, aR=-2.5, eR=-.3))], [(.06, n)], **kn)], [(.06, n)], sub, props=(slash(),), shake=[(.06, 24)], zoom=(1.0, 1.16), bb=5)
    KILL('a5', '05')
    # ================= 二、很好的问题
    sh('b1', D('06') + .25, 'hall4', push(700, 540, 1.6, 1.6, 1200), [hd(J, 380, 560, 165, [(0, dict(psi=16, ba=1.2, mo=.5, lean=.15))] + [(.2 * i, dict(tilt=.09 * (-1) ** i)) for i in range(1, 14)], bl=1.2, **kn), hd(Y, 1120, 500, 290, [(0, dict(psi=12, es=1.35, br=1, **LK))] + [(.17 * i, dict(tilt=.06 * (-1) ** i, hy=6 * (i % 2))) for i in range(1, 16)], [(.08, '06')], **ph)], [(.08, '06')], bb=4, **hall)
    BB('b2', '07', 'hall4', push(960, 540, 1.6, 1.62), 'happy', lead=.30, tail=.30, rot=-3, sub=[(.3, 9, st('07'))], **hall)
    rant('b3', '08', y=300, R=225, more=[tip(1590, 560, 180, 1.15, .75)])
    sh('b4', D('09') + .55, 'hall1', push(960, 760, 1.6, 1.62), (), [(.32, '09')], props=(burst(0, 99, *WHT, 960, 540, fade=0),), fx=[ppt(.02, vo=((.32, '09'),))], zoom=(1, 1))
    rant('b5', '10', y=330, bg=YEL, rot=-6, R=215, more=[tip(1480, 640, 200, 1.1, 0, 60)])
    A('b6', D('11') + .35, 'hall1', push(960, 560, 1.4, 1.4), (), [(.2, '11')], [(.2, 9, st('11'))], props=(bubbles(n=18),), fx=[Bao('happy', (), [(.2, '11')], x=960, rot=0, z=(1.35, 1.42), y=-40, dim=0, sleeve=None)], bb=6)
    sh('b7', 2.0, 'hall1', push(960, 560, 1.4, 1.4), [bd(J, 1330, 860, 470, [(0, dict(psi=12, ba=1.3, mo=.7, aR=-2.7, eR=-.2, aL=1.8, lean=.1))], go=[(0, 1640), (2.2, 1180)], face=-1, hop=[(0.05, .4), (.75, .4), (1.45, .4)], shadow=0, **kn), hd(Y, 660, 520, 280, [(0, dict(psi=-8, eo=-1, sm=1.2, tilt=-.10)), (1.0, dict(tilt=.10)), (2.0, dict(tilt=-.08))])], props=(bubbles(),), zoom=(1, 1.03))
    rant('b8', '12', x=1060, y=250, R=290, rot=6, lead=.02, tail=.22)
    # ================= 三、动感歌单
    s = O['2']; s.fx = nop(s) + [tag('绕柱中', .1, 9)]; [give(m, []) for m in s.men]; reg(s, 'c0', 1.25)
    BB('c1', '13', 'hall4', push(700, 540, 1.6, 1.6, 1000), [(0, 'smile'), (1.5, 'star')], lead=.12, tail=.12, rot=-6, sub=[(.1, 1.45, '检测到您正在跑步'), (1.45, 9, '已为您播放动感歌单')], shake=[(.3 * i, 6) for i in range(9)], **hall)
    bt = 60 / 126
    def groove(o, n=12): return [(0, dict(psi=8, sm=1.1, eo=-1, aR=-2.5, aL=.4, eR=-.4))] + [(bt * i, dict(aR=(-2.6 if (i + o) % 2 else -.6), aL=(.4 if (i + o) % 2 else 2.5), tilt=.14 * (-1) ** (i + o), hx=9 * (-1) ** (i + o), hy=8 * (i % 2), psi=12 * (-1) ** (i + o))) for i in range(1, n)]
    hp = [(bt * i, .13) for i in range(12)]
    sh('c2', bt * 4 + D('14') + .45, 'hall0', push(960, 600, 1.1, 1.14), [bd(J, 600, 1010, 640, groove(0), [(bt * 4, '14')], hop=hp, **kn), bd(Y, 1320, 1010, 700, groove(1), hop=hp, face=-1)], [(bt * 4, '14')], props=(disco(0),), zoom=(1, 1.05), **hall)
    rant('c3', '15', bg=PUR, x=820, y=310, R=225, rot=-9, lead=.35, props=(disco(0), burst(.35, 99, *PUR, 960, 430, fade=0)), shake=[(.36, 26)])
    sh('c4', .85, 'hall0', push(960, 560, 1.4, 1.42), [hd(J, 960, 520, 310, [(0, dict(psi=0, sm=.6, eo=1)), (.35, dict(eo=.9, lx=4, sm=0, br=.5)), (.6, dict(lx=0, br=0))])], fx=[dots3(.12, 1330, 330, .2)], bb=6, **hall)
    KILL('c5', '16')
    # ================= 四、哪个 jiàn
    jit = [(0, dict(psi=6, es=1.3, br=1, ba=.4, aR=-2.9, eR=-.5, aL=2.9, eL=.5, lean=.05))] + [(.12 * i, dict(lean=.10 * (-1) ** i, tilt=.08 * (-1) ** i, hy=5 * (i % 2))) for i in range(1, 26)]
    sh('d1', D('17') + .3, 'hall4', push(960, 540, 1.3, 1.36), [bd('yingb', 1000, 1250, 940, jit, [(.08, '17')]), hd(J, 300, 620, 150, [(0, dict(psi=16, ba=1.2, mo=.4))] + [(.2 * i, dict(tilt=.09 * (-1) ** i)) for i in range(1, 14)], bl=1.2, **kn)], [(.08, '17')], bb=3, **hall)
    q = D('18'); sh('d2', q + .35, 'hall1', push(960, 560, 1.4, 1.4), (), [(.15, '18')], [(.15, .15 + q * .41, '请问您说的是哪个 jiàn？'), (.15 + q * .41, .15 + q * .70, '一 宝剑的{剑}'), (.15 + q * .70, 9, '二 犯贱的{贱}')], fx=[menu((), [(.15 + q * .41, 0), (.15 + q * .71, 1)], cur=[(0, 960, 900), (q, 960, 800)])], zoom=(1, 1))
    rant('d3', '19', bg=YEL, x=1010, y=90, R=400, rot=7, lead=.02, tail=.12)
    q = D('20'); sh('d4', q + 1.0, 'hall1', push(960, 560, 1.4, 1.4), (), [(.45, '20')], [(.45, 9, '好的 已为您选择 {二}')], fx=[menu((), [(0, 0), (.95, 1)], (.45 + q * .72, 1), cur=[(0, 600, 700), (.6, 600, 700), (1.0, 1400, 700)])], zoom=(1, 1))
    # ================= 五、聚光灯
    q = D('21'); sh('e1', q + 1.0, 'hall0', push(960, 560, 1.1, 1.1), [bd(Y, 960, 930, 470, [(0, dict(psi=-6, kn=1, pitch=-.5, sm=-.8, eo=.4, br=.9, aR=-.2, aL=.2, lean=.12))], [(.6, '21')], shadow=0)], [(.6, '21')], [(.6, .6 + q * .42, '朕还没统一六国'), (.6 + q * .42, 9, '就要死在语音识别上了')], props=(spot(),), fx=[gray(0, .55, .95), flake_(960)], zoom=(1.0, 1.35), zc=(960, 760))
    q = D('22'); c = q * .22; sh('e2', c + .30, 'hall0', push(960, 560, 1.1, 1.1), [bd(Y, 1080, 930, 560, [(0, dict(psi=-6, kn=1, pitch=-.4, sm=-.6, eo=.5, br=.8, lean=.10))], shadow=0), bd(J, 730, 930, 590, [(0, dict(psi=16, kn=1, sm=-.1, br=.7, aR=-1.5, eR=-.1))], [(.30, '22')], shadow=0, go=[(0, 560), (.3, 730)])], [(.30, '22')], [(.3, 9, '兄弟 我懂')], props=(spot(),))
    sh('e3', q - c + .55, 'field0', push(900, 560, 1.3, 1.36), [bd(J, 560, 1040, 640, [(0, dict(psi=14, br=.9, sm=-.3, aR=-1.3, eR=-1.6, eo=1)), (1.0, dict(psi=-12)), (1.8, dict(psi=16, es=1.2))], **ph)], [(-c, '22')], [(0, (q - c) * .58, '我来的时候 它给我导航'), ((q - c) * .58, 9, '导到咸鸭蛋厂去了')], props=(eggs(),), fx=[tag('来时路上', 0, 9)], bb=2)
    sh('e4', D('23') + .35, 'hall0', push(960, 560, 1.4, 1.5), [hd(Y, 960, 500, 360, [(0, dict(psi=-8, es=1.4, br=1.2, sm=-.4))], [(.08, '23')])], [(.08, '23')], props=(burst(0, 99, *BLU, 960, 500, fade=0),), shake=[(.08, 20)], zoom=(1, 1.12))
    q = D('24'); sh('e5', q + .30, 'hall0', push(960, 560, 1.4, 1.44), [hd(J, 500, 520, 270, [(0, dict(psi=16, sm=.9, eo=.9)), (.8, dict(eo=-1, sm=1.1))], [(.12, '24')])], [(.12, '24')], fx=[plan_(.45)], bb=6, **hall)
    q = D('25'); sh('e6', q + 1.75, 'hall0', push(960, 560, 1.4, 1.5), [hd(Y, 960, 500, 330, [(0, dict(psi=16, sm=0, eo=1)), (.55, dict(psi=16)), (1.05, dict(psi=0, eo=.55, ba=.7, sm=-.4))], [(1.2, '25')])], [(1.2, '25')], fx=[gloom(.25), dots3(.35, 1350, 320, .24)], zoom=(1, 1.18), bb=6)
    q = D('26'); BB('e7', '26', 'hall1', push(960, 540, 1.6, 1.62), [(0, 'happy'), (q * .5, 'star')], lead=.12, tail=.18, rot=4, sub=[(.1, .1 + q * .5, '这份方案您还满意吗？'), (.1 + q * .5, 9, '需要我帮您润色一下吗？')], k2=dict(sleeve='#6fae3f', trim='#e9e2c4'), **hall)
    q = D('27'); rant('e8', '27', y=260, R=290, lead=.05, tail=.35, props=(thunder(0, 99, (0., .05 + q * .5)),), shake=[(.05, 30), (.05 + q * .5, 36)], zoom=(1., 1.22))
    # ================= 六、它也说我天下第一
    a, b = D('28'), D('29'); sh('f1', a + b + 1.0, 'hall1', push(960, 540, 1.4, 1.4), (), [(.15, '28'), (.55 + a, '29')], fx=[split([(.15, '28')], [(.55 + a, '29')], on=((0, 0), (.40 + a, 1)))], zoom=(1, 1))
    a, b = D('30'), D('31'); t1 = .5 + a; sh('f2', t1 + b + .55, 'hall0', push(960, 600, 1.35, 1.38), [hd(J, 650, 540, 250, [(0, dict(psi=12, sm=0)), (.2, dict(psi=16, tilt=.12, lx=3)), (t1 + b * .9, dict(es=1.35, br=1, sm=-.6))], [(.15, '30')]), hd(Y, 1290, 520, 250, [(0, dict(psi=4, sm=-.2, eo=.7)), (t1 - .1, dict(psi=10, eo=.6, lx=3))], [(t1, '31')], face=-1)], [(.15, '30'), (t1, '31')], bb=4, **hall)
    rant('f3', '32', who=J, x=780, y=330, R=235, rot=-7, bg=GRN, lead=.03, tail=.06)
    rant('f4', '33', bg=RED, x=1140, y=300, R=245, rot=7, lead=.03, tail=.12)
    dk = dict(psi=0, ba=.8, eo=.5, sm=-.5); a = D('34'); sh('f5', 1.0 + a + .25, 'hall0', push(960, 560, 1.4, 1.5), [hd(J, 480, 540, 270, [(0, dict(psi=14, sm=-.2)), (.5, dk), (1.0, dict(ba=1.4, eo=1, aR=-2.5, sm=-.8))], [(1.08, '35')]), hd(Y, 1440, 520, 270, [(0, dict(psi=14, sm=-.2)), (.5, dk), (1.0, dict(ba=1.4, eo=1, aR=-2.5, sm=-.8))], [(1.0, '34')], face=-1)], [(1.0, '34'), (1.08, '35')], [(1.0, 9, '砸了它')], props=(gloom(.4), burst(1.0, 99, *RED, 960, 500, fade=0)), shake=[(1.0, 30)], zoom=(1, 1.1))
    # ================= 七、兄弟合影
    q = D('36'); BB('g1', '36', 'hall0', push(960, 560, 1.4, 1.4), [(0, 'scared'), (.45, 'think'), (.9, 'happy')], lead=.55, tail=.12, rot=2, sub=[(.5, .55 + q * .57, '检测到两位关系融洽'), (.55 + q * .57, 9, '已生成兄弟合影')], shake=[(0, 18)], **hall)
    pose = [hd(J, 700, 500, 200, [(0, dict(psi=8, sm=1.2, eo=-1, tilt=.12, aR=-2.4))]), hd(Y, 1190, 470, 205, [(0, dict(psi=8, sm=1.2, eo=-1, tilt=.10, aR=-2.4))], face=-1)]
    a, b = D('37'), D('38'); sh('g2', 1.1, 'hall1', push(960, 560, 1.4, 1.4), pose, props=(bubbles(),), fx=[flash(.0, .25, 1.), frame_(.0, 950, 520, -2, 1.18)], zoom=(1, 1))
    sh('g3', a + b + .95, 'hall0', push(960, 560, 1.4, 1.44), [hd(J, 640, 530, 260, [(0, dict(psi=14, sm=.4, eo=.8, lx=2)), (.4, dict(sm=1.1, eo=-1, tilt=.1))], [(.2, '37')]), hd(Y, 1300, 510, 260, [(0, dict(psi=6, sm=0, eo=.8)), (.45 + a, dict(psi=-14, lx=-4, sm=.1)), (.45 + a + b * .4, dict(sm=.9))], [(.5 + a, '38')], face=-1)], [(.2, '37'), (.5 + a, '38')], bb=6, **hall)
    a, b = D('39'), D('40'); sh('g4', a + b + 1.5, 'dune0', push(1100, 420, 1.5, 1.42), [bd(J, 720, 1180, 830, [(0, dict(psi=14, sm=.8, aL=-1.4, eL=-.2, eo=1)), (.7 + a, dict(sm=1.2, eo=-1, tilt=.12))], [(.65 + a, '40')]), bd(Y, 1200, 1190, 880, [(0, dict(psi=8, sm=.3, eo=.8, aL=-1.4, eL=-.2)), (a * .5, dict(psi=16, sm=.9))], [(.4, '39')], face=-1)], [(.4, '39'), (.65 + a, '40')], fx=[tint((255, 150, 70), .16), twink()], zoom=(1.06, 1.), bb=3)
    # ================= 八、打卡
    a, b = D('41'), D('42'); sh('h1', a + b + 1.35, 'hall0', push(960, 560, 1.4, 1.4), [hd(J, 600, 640, 230, [(0, dict(psi=12, sm=1.0, eo=-1)), (.35, dict(eo=1, sm=.8)), (a + .9, dict(sm=.2)), (a + b + .6, dict(sm=-.2, lx=3))]), hd(Y, 1320, 630, 230, [(0, dict(psi=12, sm=1.0, eo=-1)), (.35, dict(eo=1, sm=.8)), (a + .9, dict(sm=.1)), (a + b * .8, dict(es=1.3, br=1, sm=-.4))], face=-1)], [(.25, '41'), (a + .55, '42')], [(.25, a + .5, '叮咚 您有一条待办提醒'), (a + .55, 9, '十点整 {刺杀秦王}')], fx=[note(a + .35, 200)], bb=6, **hall)
    sh('h2', 2.05, 'hall0', push(960, 560, 1.4, 1.4), [hd(J, 600, 660, 230, [(0, dict(psi=14, sm=.1, eo=.9)), (1.2, dict(psi=16, lx=3))]), hd(Y, 1320, 650, 230, [(0, dict(psi=14, sm=.1, eo=.9)), (1.2, dict(psi=16, lx=3))], face=-1)], fx=[crow(.15, 150, 1.8)], bb=6, zoom=(1, 1), **hall)
    q = D('43'); sh('h3', q + .55, 'hall0', push(960, 560, 1.4, 1.44), [hd(J, 900, 520, 300, [(0, dict(psi=10, sm=.6, eo=.8, br=.8, aR=.1)), (q * .45, dict(aR=-2.2, eR=-.5, eo=-1, sm=.9, tilt=.12))], [(.2, '43')], **kn)], [(.2, '43')], [(.2, .2 + q * .55, '哥 对不住了'), (.2 + q * .55, 9, '我得打个卡')], bb=6, **hall)
    q = D('44'); s = rant('h4', '44', y=290, R=250, lead=.03, tail=1.75, shake=[(.03, 30), (q + .12, 30)], more=[tip(1560, 560, 180, 1.2, .1, 70), flash(q + .10, .22, 1.), gray(q + .12, 1., .72)], zoom=(1., 1.12)); s.title = (q + .30, '朕的豆包'); s.subs = [(.03, q + .1, st('44'))]
    q = D('45'); sh('h5', q + .75, 'hall0', push(960, 560, 1.4, 1.4), (), [(.35, '45')], [(.35, .35 + q * .54, '本次刺杀服务已完成'), (.35 + q * .54, 9, '请给我五星好评')], props=(black_(),), fx=[baoface(960, 330, 520, [(.35, '45')], 'star'), stars(.35 + q * .45, y=720)], zoom=(1, 1))
    q = D('46'); s = sh('h6', q + .75, 'hall0', push(960, 560, 1.4, 1.4), (), [(.02, '46')], [(.02, q + .3, st('46'))], props=(black_(),), fx=[stars(-9, y=430, one=.01, x0=1370, k=.72), beng(Y, 520, 290, 210, [(.02, '46')])], shake=[(.02, 30)], zoom=(1, 1.06), fade=.35)
    for s in S: s.chat = None
    return S


# ---------------------------------------------------------------- 零碎
def black_(): return lambda fr, t, s_: fr.__setitem__(slice(None), (18, 12, 14))
def flake_(x0):
    def f(fr, t, s_): x = x0 + 230 + 90 * math.sin(t * 1.7); y = 120 + 190 * t; a = t * 2.2; cv2.fillPoly(fr, [np.int32([[x + 30 * math.cos(a), y + 30 * math.sin(a)], [x + 13 * math.cos(a + 1.57), y + 13 * math.sin(a + 1.57)], [x - 30 * math.cos(a), y - 30 * math.sin(a)], [x - 13 * math.cos(a + 1.57), y - 13 * math.sin(a + 1.57)]])], (120, 140, 150), cv2.LINE_AA)
    return f
def twink():
    def f(fr, t, s_): [star(fr, 120 + (i * 421) % 1720, 80 + (i * 197) % 560, 26 * max(0, math.sin(t * 3.4 + i * 1.9)), (200, 240, 255)) for i in range(12)]
    return f
def _fac(g):
    _p(g, 'M60 700V250H300V160H420V250H560V120H680V250H1000V700Z', '#b98a5a', w=11); _p(g, 'M40 250H1020', w=11); [_p(g, f'M{x} 470h110v110h-110Z', '#ffe9a8', w=8) for x in (120, 270, 680, 830)]; _p(g, 'M450 700V480H610V700', '#5a3a2c', w=10); RR(g, 130, 286, 800, 140, 16, '#d8372a', K, 10); TXT(g, 530, 392, '咸阳第一咸鸭蛋厂', 88, '#fff3c4', a='middle')
    for i in range(14): g.add(f'<ellipse cx="{70 + i * 72}" cy="{740 - 34 * (i % 2)}" rx="36" ry="46" fill="{("#cfe6e2", "#e6f1ea")[i % 2]}" stroke="{K}" stroke-width="7"/>')
FAC = card(_fac, 1060, 800)
def eggs(): return lambda fr, t, s_: aff(fr, FAC(), 1290, 560, 1.02)
def _plan(g):
    RR(g, 6, 6, 888, 1088, 30, '#ffffff', K, 11); TXT(g, 450, 130, '刺秦方案 第8版', 88, '#e8291c', a='middle'); _p(g, 'M60 170H840', w=6)
    for i, t in enumerate(('1. 带上地图', '2. 地图里藏匕首', '3. 假装很有礼貌', '4. 追，绕柱追', '5. 记得微笑')): TXT(g, 70, 280 + i * 120, t, 66, '#26242a')
    g.add(f'<circle cx="700" cy="940" r="110" fill="none" stroke="#e8291c" stroke-width="13"/>'); TXT(g, 700, 930, '豆包', 62, '#e8291c', a='middle'); TXT(g, 700, 992, '出品', 50, '#e8291c', a='middle'); TXT(g, 70, 980, '祝您刺杀愉快~', 50, '#8a909c')
PLN = card(_plan, 900, 1100)
def plan_(t0):
    def f(fr, t, s_):
        if t >= t0: u = clamp((t - t0) / .2); aff(fr, PLN(), 1360 + 900 * (1 - u) ** 3, 545, .88, 4)
    return f
def baoface(x, y, q, vo, ex):
    def f(fr, t, s_): v = bao.mouth(vo, math.floor(t * 12.5) / 12.5); aff(fr, bao.face(ex, 0 if v < .09 else int(clamp(v / .95) * 5) + 1, False, q), x, y - 9 * v, 1.)
    f.vo = vo; return f
def make():
    s = build(); O_ = []; t = 0.
    for q in s: O_ += [(t + a, t + b, x) for a, b, x in q.subs]; t += q.dur
    return s, O_
if __name__ == '__main__':
    X = None
    if len(sys.argv) > 1 and sys.argv[1] in ('snd', 'go'): import sfx4 as X
    cli(make, X and X.mix)
