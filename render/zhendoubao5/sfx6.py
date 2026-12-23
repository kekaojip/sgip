# -*- coding: utf-8 -*-
"""冷着演的混音：大殿空响，远处人声带回音，几声稀稀拉拉的弦，剪到门外全停"""
from sfx4 import *
import film3 as F3
FAR = {'02': .42, '06': .38, '08': .38, '10': .38, '14': .45}
def gu(n, d=2.6): t = T(d); f = HZ(n); return nm(sum(a * np.sin(2 * np.pi * f * k * t * (1 + .0006 * np.exp(-t * 9))) * np.exp(-t * (1.1 + .8 * k)) for k, a in ((1, 1), (2, .55), (3, .35), (4, .2), (5, .12))) * np.minimum(1, t * 400))
def mix(S, fn, voice=None):
    st = np.r_[0, np.cumsum([s.dur for s in S])]; N = {s.name: i for i, s in enumerate(S)}; M = Mix(st[-1]); a = lambda n, q=0.: st[N[n]] + q; z = lambda n: st[N[n] + 1]; V = np.zeros_like(M.x); P = M.put
    for i, s in enumerate(S):
        for t0, n in s.vo:
            y = np.frombuffer(open(f'{HERE}/vo6/{n}.wav', 'rb').read()[44:], np.int16) / 32768.; y = np.concatenate([y, np.zeros(int(.9 * SR))])
            w = np.asarray(verb(y, .5 if n in FAR else .16))[:len(y)]; w = w / max(1e-6, np.abs(w).max()) * np.abs(y).max(); y = (y * .55 + w * .45) * .72 if n in FAR else y * .92 + w * .10; k = int((st[i] + t0) * SR); e = min(len(V), k + len(y)); V[k:e] += y[:e - k]
    M.bed(wind(8, 60, 260, 3), 0, a('9'), .10); M.bed(wind(8, 60, 260, 3), a('10'), a('14'), .10); M.bed(wind(6, 260, 1500, 5), a('9'), z('9'), .20)
    [P(f'step_stone_{j % 5 + 1}', a('1', .0 + .15 * j), .42, 1.1) for j in range(6)]; P('cloth_1', a('1', .8), .4); M.add(verb(boom(.4, 80), .4), a('1', .76), .3); P('draw_knife_2', a('1', 1.05), .35)
    # 稀疏的弦
    for t, n in ((a('2', .1), 45), (a('2', .1), 52), (a('3', .05), 43), (a('4', .05), 45), (a('5', .1), 50), (a('6', .05), 45), (a('6', 4.), 41), (a('7', .05), 48), (a('8', .02), 43), (a('11', .1), 45), (a('11', .1), 52), (a('13', .4), 41)): M.add(verb(gu(n), .5), t, .20, True)
    P('metal_light_1', a('5', .4), .10, .8); P('cloth_1', a('7', .25), .22); P('cloth_1', a('8', .3), .22); P('cloth_1', a('11', .3), .22); M.add(pop(1100), a('12', .06), .10); [P(f'step_stone_{j % 5 + 1}', a('9', q), .10, 1.2) for j, q in enumerate((1.4, 1.62, 3.0, 3.9))]; P('paper_2', a('9', 2.5), .14); P('cloth_1', a('13', S[N['13']].vo[0][0] + .2), .2)
    M.add(verb(wood(620), .5), a('13', S[N['13']].vo[1][0] + F3.D('18') + .45), .35); M.add(verb(boom(1.2, 48), .5), a('14', .1), .6); M.add(gong(), a('14', .1), .22)
    x = M.x * .9 + M.b * .9 + V * 1.15; x = np.tanh(x * 1.45); x *= .9 / max(.9, np.abs(x).max()); n = int(.3 * SR); x[-n:] *= np.linspace(1, 0, n); WV.write(fn, SR, (np.stack([x, x], 1) * 32000).astype(np.int16))
