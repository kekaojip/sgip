# -*- coding: utf-8 -*-
"""第一集《刺秦》混音：换画风就换音乐，吐槽那一下音乐刹停。对白最前"""
from sfx import *
from sfx import _r
from sfx_zhen import pop, msg, tick, shutter, boing
import sfx3 as X3, film4 as F4, bao
from sfx3 import HZ, bass, wood, caw, pz
def sub(f0=150, d=.18, q=26): t = T(d); return nm(np.sin(2 * np.pi * (f0 * .35 * t + f0 * .65 / 30 * (1 - np.exp(-t * 30)))) * np.exp(-t * q))
def hat(d=.05): t = T(d); return nm(bp(nz(d), 5000, 11000) * np.exp(-t * 90))
def clap(): t = T(.16); return nm(bp(nz(.16), 900, 4200) * (np.exp(-t * 40) + .6 * np.exp(-np.abs(t - .018) * 300)))
def lead(n, d=.2): t = T(d); return nm(lp(np.sign(np.sin(2 * np.pi * HZ(n) * t)) + .5 * np.sign(np.sin(2 * np.pi * HZ(n) * 1.006 * t)), 2600) * np.minimum(1, t * 200) * np.exp(-t * 7))
def saw(n, d=.2): t = T(d); return nm(lp(2 * ((HZ(n) * t) % 1) - 1, 700) * np.minimum(1, t * 200) * np.exp(-t * 9))
def piano(n, d=1.8): t = T(d); f = HZ(n); return nm(sum(a * np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-t * (1.6 + .9 * k)) for k, a in ((1, 1), (2, .5), (3, .28), (4, .14), (5, .08))) * np.minimum(1, t * 500))
def pad(ns, d): t = T(d); return nm(sum(np.sin(2 * np.pi * HZ(n) * t + .004 * n * np.sin(2 * np.pi * 5 * t)) + .3 * np.sin(4 * np.pi * HZ(n) * t) for n in ns) * np.minimum(1, t * 3) * np.minimum(1, (d - t) * 4))
def flute(n, d=.5): t = T(d); return nm((np.sin(2 * np.pi * HZ(n) * t + 1.6 * np.minimum(1, t * 3) * np.sin(2 * np.pi * 5.4 * t) * .35) + .22 * np.sin(4 * np.pi * HZ(n) * t)) * np.minimum(1, t * 14) * np.minimum(1, (d - t) * 9))
def bell(f=1568): t = T(1.4); return nm(sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 3), (2.76, .4, 6), (5.4, .2, 11))))
def scratch(): t = T(.34); return nm(bp(nz(.34), 700, 3600) * np.sin(2 * np.pi * (38 * t - 60 * t * t)) * np.sin(np.pi * t / .34) ** .5 + .4 * np.sin(2 * np.pi * np.cumsum(900 - 2200 * t) / SR) * np.exp(-t * 9))
def gong(): t = T(3.); return nm(sum(a * np.sin(2 * np.pi * f * t + 2 * np.exp(-t * 4)) * np.exp(-t * q) for f, a, q in ((92, 1, 1.1), (147, .7, 1.5), (211, .5, 2), (318, .35, 2.8), (467, .2, 4))))
def thund(): t = T(2.2); return nm(lp(nz(2.2), 420) * np.exp(-t * 1.9) * (1 + .7 * np.sin(2 * np.pi * 7 * t)) + bp(nz(2.2), 1500, 7000) * np.exp(-t * 26) * 1.3)
def slashy(): return nm(whoosh(.22, 500, 6500)[:int(.22 * SR)] + 0)
# 镜头 → 音乐
KEY = dict(a1='zhuang', a2='zhuang', a3='zhuang', a5='rao', b1='rao', b2='kefu', b4='kefu', b6='meng', b7='meng', c0='rao', c1='rao', c2='di', c5='rao', d1='rao', d2='xuan', d4='xuan', e1='ku', e2='ku', e3='ku', e5='kefu', e7='kefu', f1='kefu', f2='zei', g1='kefu', g2='meng', g3='meng', g4='xi', h1='xi', h5='kefu')
def music(M, key, a, b):
    n = 0; t = a
    def step(h): return h
    if key == 'zhuang':
        M.add(gong(), a, .30, True); M.add(pad((45, 52, 57), b - a), a, .13, True)
        while t < b - .3: M.add(verb(boom(.7, 60), .4), t, .26, True); (n % 2 == 1) and M.add(verb(pz(57 + (0, 3, 5, 7)[n // 2 % 4], 1.2), .5), t, .2, True); t += .9; n += 1
    elif key == 'rao':
        h = 60 / 176 / 2; me = (69, 72, 76, 72, 69, 72, 77, 72, 68, 71, 76, 71, 69, 0, 69, 0)
        while t < b - .05: m = me[n % 16]; m and M.add(pz(m), t, .2, True); n % 2 == 0 and M.add(sub(120), t, .30, True); n % 4 == 2 and M.add(clap(), t, .10, True); M.add(hat(), t, .05, True); t += h; n += 1
    elif key == 'kefu':   # 客服等待音，甜得发腻
        h = 60 / 112 / 2; me = (76, 0, 79, 0, 84, 0, 79, 76, 77, 0, 81, 0, 79, 0, 0, 0)
        while t < b - .05: m = me[n % 16]; m and M.add(bell(HZ(m)), t, .11, True); n % 4 == 0 and M.add(bass((48, 45, 41, 43)[n // 4 % 4], .4), t, .22, True); n % 4 == 2 and M.add(wood(1300), t, .05, True); t += h; n += 1
    elif key == 'meng':   # 粉色泡泡
        h = 60 / 92 / 4; ch = ((60, 64, 67, 71, 74, 71, 67, 64), (57, 60, 64, 67, 72, 67, 64, 60))
        M.add(pad((60, 64, 67, 71), b - a), a, .10, True); [M.add(ding(2093 + 250 * i, .7), a + .05 * i, .06, True) for i in range(6)]
        while t < b - .05: M.add(piano(ch[n // 8 % 2][n % 8] + 12, .9), t, .13, True); t += h; n += 1
    elif key == 'di':     # 土味舞曲，126 拍
        h = 60 / 126 / 4; me = (69, 0, 69, 72, 0, 72, 76, 0, 74, 0, 74, 72, 0, 69, 67, 0); bs = (45, 45, 41, 43)
        while t < b - .03:
            q = n % 4; q == 0 and M.add(sub(170, .22, 16), t, .85, True); q == 2 and (M.add(hat(.09), t, .22, True), M.add(saw(bs[n // 16 % 4], .2), t, .42, True)); n % 8 == 4 and M.add(clap(), t, .40, True); M.add(hat(), t, .08, True); m = me[n % 16]; m and M.add(lead(m + 12, .2), t, .20, True); t += h; n += 1
    elif key == 'xuan':   # 答题倒计时
        while t < b - .05: M.add(tick(), t, .30, True); M.add(pz((57, 58, 60, 58)[n % 4], .3), t, .16, True); n % 2 == 0 and M.add(sub(90), t, .22, True); t += .26; n += 1
    elif key == 'ku':     # 苦情戏
        h = .42; me = ((57, 76), (64, 0), (60, 74), (64, 72), (53, 0), (60, 71), (57, 72), (60, 0), (48, 67), (55, 0), (52, 69), (55, 71), (52, 0), (59, 68), (56, 0), (59, 0))
        while t < b - .1: x, y = me[n % 16]; M.add(piano(x - 0), t, .15, True); y and (M.add(piano(y, 2.2), t, .20, True), M.add(verb(flute(y + 12 - 12, .8), .4), t, .05, True)); t += h; n += 1
    elif key == 'zei':    # 说悄悄话
        h = 60 / 104 / 2; me = (45, 0, 48, 0, 50, 0, 51, 0, 52, 0, 51, 0, 50, 0, 48, 0)
        while t < b - .05: m = me[n % 16]; m and M.add(pz(m, .25), t, .30, True); n % 2 and M.add(wood(800 + 200 * (n % 4 == 1)), t, .05, True); t += h; n += 1
    elif key == 'xi':     # 夕阳兄弟情
        M.add(pad((53, 57, 60, 64), min(b - a, 2.6)), a, .13, True); b - a > 2.7 and M.add(pad((55, 59, 62, 67), b - a - 2.5), a + 2.5, .13, True); h = .40; me = (72, 0, 76, 77, 79, 0, 0, 76, 74, 0, 76, 74, 72, 0, 0, 0)
        while t < b - .2: m = me[n % 16]; m and M.add(verb(flute(m, .62), .5), t, .17, True); M.add(piano((53, 60, 64, 60, 55, 62, 67, 62)[n // 2 % 8], 1.) if n % 2 == 0 else np.zeros(9), t, .10, True); t += h; n += 1
def mix(S, fn, voice=None):
    st = np.r_[0, np.cumsum([s.dur for s in S])]; N = {s.name: i for i, s in enumerate(S)}; M = Mix(st[-1]); a = lambda n, q=0.: st[N[n]] + q; D = F4.D; V = np.zeros_like(M.x); fin = lambda n: st[N[n] + 1]
    for i, s in enumerate(S):
        for t0, n in s.vo:
            if t0 < 0: continue
            y = np.frombuffer(open(f'{HERE}/vo4/{n}.wav', 'rb').read()[44:], np.int16) / 32768.; k = int((st[i] + t0) * SR); e = min(len(V), k + len(y)); V[k:e] += y[:e - k] * {'35': .75, '30': .9, '31': .9}.get(n, 1.)
    # e2、e3 是同一句话；e2 整句放，e3 不再放（负时间已跳过）
    i = 0
    while i < len(S):
        k = KEY.get(S[i].name); j = i + 1
        while j < len(S) and k and KEY.get(S[j].name) == k: j += 1
        if k:
            A_, B_ = st[i], st[j]
            if S[i].name == 'g4': B_ = a('h1', .05 + D('41') + .28)
            if S[i].name == 'a1': B_ = a('a3', .35 + D('03') * .84)
            if S[i].name == 'f2': B_ = fin('f2') - .3
            if S[i].name == 'h5': A_ += .15
            music(M, k, A_, B_)
        i = j
    P = M.put
    for i, s in enumerate(S):
        for f in list(s.fx) + list(s.props):
            t = st[i]
            if hasattr(f, 'beng'):
                q = t + max(0, s.vo[0][0] - .05); s.name not in ('f4', 'h6') and M.add(scratch(), q - .12, .20); M.add(verb(boom(.6, 70), .3), q, .55); P('punch_heavy_1', q, .30); M.add(boing(190), q + .02, .12)
            elif hasattr(f, 'burst') and s.name in ('a4', 'f5', 'e4'): M.add(verb(boom(.5, 85), .25), t + f.burst, .45); M.add(boing(260), t + f.burst + .02, .16)
            if hasattr(f, 'crow'): [M.add(caw(), t + f.crow + q, .24) for q in (.30, .68, 1.06)]
            if isinstance(getattr(f, 'dots', None), tuple): [M.add(wood(700 + 80 * j), t + f.dots[0] + j * f.dots[1], .34) for j in range(3)]
            if hasattr(f, 'slash'): P('slice_1', t, .55); M.add(verb(boom(.9, 48), .4), t, .5); M.add(slashy(), t + .02, .3)
            if hasattr(f, 'thunder'): [M.add(verb(thund(), .3), t + h, .60) for h in f.thunder[1]]
            if isinstance(f, bao.Bao) or hasattr(f, 'ppt'): M.add(pop(1320), t, .14); M.add(whoosh(.16), t, .15)
            if hasattr(f, 'spot'): s.name == 'e1' and (P('metal_heavy_2', t + .02, .35), M.add(verb(boom(.6, 60), .5), t + .02, .3))
            if hasattr(f, 'menu'): [M.add(pop(700 + 260 * k), t + x, .28) for x, k in f.menu[0]]; f.menu[1] and (M.add(bell(1318), t + f.menu[1][0], .34), M.add(bell(1760), t + f.menu[1][0] + .1, .34))
            if hasattr(f, 'stars') and s.name == 'h5': [M.add(bell(1046 * 2 ** (k_ / 12)), t + f.stars[0] + j * .22, .22) for j, k_ in enumerate((0, 2, 4, 7, 12))]
            if hasattr(f, 'note'): M.add(bell(1318), t + f.note - .04, .34); M.add(bell(1046), t + f.note + .16, .34)
            if hasattr(f, 'crow'): M.bed(wind(s.dur, 200, 1300, 3), t, t + s.dur, .10)
    [P('cloth_1', a('a3', q), .30) for q in (.35 + D('03') * z for z in (.05, .30, .56, .76))]; [M.add(ding(2600 + 300 * j, .6), a('a3', .35 + D('03') * .86 + .07 * j), .16) for j in range(4)]; M.add(pop(500), a('a4', .62), .15); P('draw_knife_1', a('a5', 0), .5)
    for nm_ in ('b3', 'b5', 'h4'): [P('metal_light_1', a(nm_, q), .16, 1.2) for q in np.arange(.15 if nm_ != 'b3' else .8, S[N[nm_]].dur * .8, .37)]
    [P(f'step_stone_{int(q * 50) % 5 + 1}', a('c0', q), .30, 1.1) for q in np.arange(0, S[N['c0']].dur, .16)]; [P(f'step_stone_{int(q * 50) % 5 + 1}', a('b7', q), .10, 1.2) for q in np.arange(.1, 1.9, .23)]
    P('draw_knife_2', a('d1', .05), .4); [P('creak_1', a('d1', q), .22, 1.5) for q in (.4, 1.1)]; P('metal_heavy_2', a('d1', 1.55), .3); P('paper_2', a('e5', .45), .5); P('cloth_1', a('e2', .05), .25); M.bed(wind(6, 160, 1100, 5), a('e3'), fin('e3'), .16)
    M.add(verb(nm(piano(33, 2.) + piano(34, 2.)), .5), a('e6', .30), .45); M.add(heart(), a('e6', .35), .4); M.add(heart(), a('e6', .85), .4); M.add(riser(.9)[:int(.9 * SR)], a('f5', .1), .25); P('punch_heavy_1', a('g1', .02), .5); P('plank_1', a('g1', .03), .35); M.add(shutter(), a('g2', .0), .7); M.add(msg(), a('g3', .5 + D('37') + D('38')), .2); [M.add(ding(2093 + 200 * j, .8), a('g4', .3 + .5 * j), .05) for j in range(6)]
    M.add(scratch(), a('h1', .05 + D('41') + .26), .30); M.bed(wind(4, 90, 420, 7), a('h3'), fin('h3'), .14); P('draw_knife_2', a('h3', .2 + D('43') * .45), .45); M.add(ding(2600, .9), a('h3', .2 + D('43') * .5), .2); q = D('44') + .15; P('slice_1', a('h4', q), .6, .9); M.add(verb(boom(1.5, 45), .5), a('h4', q + .16), .75); [M.add(verb(pluck(HZ(n), 2.), .5), a('h4', q + .18), .20) for n in (45, 52, 57, 60)]; M.add(gong(), a('h4', q + .16), .25)
    P('shatter_1', a('h6', .0), .5); M.add(boing(140), a('h6', D('46') + .1), .3); M.add(ding(660, .8), a('h6', D('46') + .32), .25)
    e = np.convolve(np.abs(V), np.ones(4800) / 4800, 'same'); e = np.convolve(np.minimum(1, e / .02), np.ones(7200) / 7200, 'same'); x = M.x * (1 - .45 * e) * .85 + M.b * (1 - .58 * e) * .95 + V * 1.05
    np.save('/tmp/v4.npy', V); np.save('/tmp/b4.npy', x - V * 1.05); x = np.tanh(x * 1.38); x *= .95 / max(.95, np.abs(x).max()); n = int(.3 * SR); x[-n:] *= np.linspace(1, 0, n); WV.write(fn, SR, (np.stack([x, x], 1) * 32000).astype(np.int16))
