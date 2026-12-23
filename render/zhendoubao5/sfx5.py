# -*- coding: utf-8 -*-
"""第一集《天下第一的规矩》混音。换画风就换音乐，吐槽时音乐刹停；侍卫长一出来全场安静"""
from sfx4 import *
import film3 as F3
KEY = dict(a1='zhuang', a2='zhuang', a3='zhuang', a4='zhuang', a6='zei', a7='kefu', a8='meng', b1='zhuang', b2='zhuang', b4='rao', b5='rao', b7='rao', b9='xuan', b11='rao', c1='rao', c2='kefu', c3='rao', c5='zei', c6='zei', c11='rao', c12='kefu', d1='rao', d2='kefu', d4='rao', d5='kefu', d70='di', d71='di', d72='di', d73='di', d9='zei', d10='rao', d11='kefu', d12='rao', d13='xuan', d14='zei', d15='kefu', e1='zhuang', e2='zhuang', e3='zhuang', e4='xuan', e5='ku', e6='xuan', e9='ku', f2='zei', f3='kefu', f4='meng', f5='zhuang', f6='zhuang', f8='rao', g1='ku')
def mix(S, fn, voice=None):
    st = np.r_[0, np.cumsum([s.dur for s in S])]; N = {s.name: i for i, s in enumerate(S)}; M = Mix(st[-1]); a = lambda n, q=0.: st[N[n]] + q; D = F3.D; V = np.zeros_like(M.x); P = M.put
    for i, s in enumerate(S):
        for t0, n in s.vo: y = np.frombuffer(open(f'{HERE}/vo5/{dict([("35", "32"), ("61", "11")]).get(n, n)}.wav', 'rb').read()[44:], np.int16) / 32768.; k = int((st[i] + t0) * SR); e = min(len(V), k + len(y)); V[k:e] += y[:e - k] * {'39': .8, '40': .8, '42': .8, '43': .8}.get(n, 1.)
    i = 0
    while i < len(S):
        k = KEY.get(S[i].name); j = i + 1
        while j < len(S) and k and KEY.get(S[j].name) == k: j += 1
        if k:
            A_, B_ = st[i], st[j]
            if S[i].name == 'b1': B_ = a('b2', 1.36)
            if S[i].name == 'f5': B_ = a('f6', .72)
            if S[i].name == 'b9': A_ += .35; B_ = a('b9', 1.1)
            if S[i].name == 'e6': B_ = a('e6', 1.75)
            if S[i].name == 'e4': B_ = a('e4', .55 + D('49') * .42)
            if S[i].name == 'g1': A_ += .3; B_ = a('g1', 1.3 + D('62'))
            if S[i].name == 'd9': A_ += .35
            music(M, k, A_, B_)
        i = j
    boom_ = lambda t, g=.45, d=.5, f=85: M.add(verb(boom(d, f), .25), t, g)
    for i, s in enumerate(S):
        t = st[i]; B1 = 0
        for f in list(s.fx) + list(s.props):
            if hasattr(f, 'beng') and not B1: B1 = 1; q = t + max(0, s.vo[0][0] - .05); M.add(scratch(), q - .10, .18); M.add(verb(boom(.6, 70), .3), q, .5); P('punch_heavy_1', q, .28); M.add(boing(190), q + .02, .12)
            if isinstance(getattr(f, 'dots', None), tuple): [M.add(wood(700 + 80 * j), t + f.dots[0] + j * f.dots[1], .32) for j in range(3)]
            if hasattr(f, 'slash'): P('slice_1', t, .55); boom_(t, .5, .9, 48); M.add(slashy(), t + .02, .3)
            if hasattr(f, 'thunder'): [M.add(verb(thund(), .3), t + h, .60) for h in f.thunder[1]]
            if hasattr(f, 'dou'): M.add(pop(1320), t, .16); M.add(whoosh(.16), t, .16)
            if hasattr(f, 'stampw'): P('plank_1', t + f.stampw + .08, .5); boom_(t + f.stampw + .08, .45, .4, 90)
            if hasattr(f, 'card'): P('paper_2', t + f.card, .5)
            if hasattr(f, 'fly'): M.add(whoosh(f.fly[1]), t + f.fly[0], .30)
            if hasattr(f, 'ting'): M.add(ding(2600, .9), t + f.ting, .18)
            if hasattr(f, 'late') and s.name not in ('c13',): boom_(t + f.late, .4); M.add(boing(260), t + f.late + .02, .12)
            if getattr(f, 'pink', None) is not None and False: pass
            if hasattr(f, 'meas') and f.meas:
                P('plank_1', t + f.meas[0] + .16, .3); h = f.meas[1]
                if h: [M.add(wood(900 + 70 * j), t + f.meas[0] + (j + .33) * h[0], .36) for j in range(h[1])]
            if hasattr(f, 'lift'): M.add(whoosh(.2), t + f.lift[0], .3); M.add(whoosh(.25, 400, 5000), t + f.lift[1], .4); [M.add(verb(pz(n, 1.), .5), t + f.lift[0], .2) for n in (57, 64, 69)]
        if s.name in ('b6', 'f9', 'a5', 'b3', 'f1', 'c9', 'e8', 'f7'): M.bed(wind(s.dur, 160, 1100, 5), t, t + s.dur, .13)
    M.add(ding(2093, .8), a('a8', .2), .10); [P('cloth_1', a('b2', q), .30) for q in (.05, .7, 1.16)]; [P('cloth_1', a('f6', q), .32) for q in (.02, .42)]; [M.add(ding(2600 + 300 * j, .6), a(n, q + .07 * j), .18) for n, q in (('b2', 1.4), ('f6', .76)) for j in range(4)]; P('draw_knife_1', a('b4'), .5)
    M.add(scratch(), a('b9', .22), .3); M.add(pop(700), a('c4', .28), .4); P('paper_2', a('c7', .2), .4); M.add(pop(520), a('c5', .5), .2); M.add(verb(nm(piano(33, 2.) + piano(34, 2.)), .5), a('c10', .12), .5); M.add(scratch(), a('c13', .3), .25); music(M, 'meng', a('c13', .72), st[N['c13'] + 1])
    for nm_ in ('d3', 'd6'): M.add(scratch(), a(nm_, .02), .35); M.add(boing(150), a(nm_, .1), .15)
    for nm_ in ('d70', 'd71', 'd72', 'd73', 'c1', 'd1', 'd4'): [P(f'step_stone_{int(q * 50) % 5 + 1}', a(nm_, q), .28, 1.15) for q in np.arange(0, S[N[nm_]].dur, .13)]
    P('punch_heavy_1', a('d8', .26), .8); P('shatter_1', a('d8', .28), .3); boom_(a('d8', .26), .7, 1.1, 55); [M.add(ding(1900 + 260 * j, .5), a('d9', .06 + .16 * j), .08) for j in range(4)]
    [P('creak_1', a('d13', q), .28, 1.5) for q in (.1, .7, 1.2)]; P('metal_heavy_2', a('d17', .34), .6); P('punch_heavy_1', a('d17', .34), .7); P('plank_1', a('d17', .62), .6); boom_(a('d17', .62), .5)
    P('draw_knife_2', a('e1'), .6); M.add(gong(), a('e1', .02), .3); [P(f'step_stone_{j % 5 + 1}', a('e2', .1 + .18 * j), .34) for j in range(8)]; [P(f'step_stone_{j % 5 + 1}', a(n, .1 * j * 2), .26) for n in ('e5', 'e9') for j in range(7)]; M.add(heart(), a('e8', .3), .4); M.add(ding(1568, .8), a('e10', .75 + D('55') * .7), .2)
    M.add(heart(), a('f7', .45), .45); M.add(scratch(), a('f7', .3), .3); q = .55 + D('61') + .35; boom_(a('f9', q + .1), .8, 1.5, 45); M.add(gong(), a('f9', q + .1), .3); [M.add(verb(pluck(HZ(n), 2.), .5), a('f9', q + .12), .22) for n in (45, 52, 57, 60)]; P('metal_heavy_2', a('g1', .0), .5); M.add(bell(1318), a('g1', 1.4 + D('62') + D('63') + .35), .2)
    e = np.convolve(np.abs(V), np.ones(4800) / 4800, 'same'); e = np.convolve(np.minimum(1, e / .02), np.ones(7200) / 7200, 'same'); x = M.x * (1 - .45 * e) * .85 + M.b * (1 - .58 * e) * .95 + V * 1.05
    np.save('/tmp/v5.npy', V); np.save('/tmp/b5.npy', x - V * 1.05); x = np.tanh(x * 1.38); x *= .95 / max(.95, np.abs(x).max()); n = int(.3 * SR); x[-n:] *= np.linspace(1, 0, n); WV.write(fn, SR, (np.stack([x, x], 1) * 32000).astype(np.int16))
