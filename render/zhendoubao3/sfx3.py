# -*- coding: utf-8 -*-
"""对白版混音：对白最前，拨弦小曲垫底；冷场(gloom/省略号/乌鸦)时音乐直接断掉"""
from sfx import *
from sfx import _r
from sfx_zhen import pop, msg, tick, shutter, boing
import film3 as F3
HZ = lambda n: 440 * 2 ** ((n - 69) / 12)
def bass(n, d=.3): t = T(d); return nm(np.sin(2 * np.pi * HZ(n) * t) * np.exp(-t * 9) + .3 * np.sin(4 * np.pi * HZ(n) * t) * np.exp(-t * 14))
def wood(f=900): t = T(.09); return nm(np.sin(2 * np.pi * f * t) * np.exp(-t * 70))
def caw(): t = T(.30); return nm(bp(np.sign(np.sin(2 * np.pi * np.cumsum(620 - 420 * t) / SR)) * (1 + .5 * np.sin(2 * np.pi * 62 * t)), 500, 2600) * np.sin(np.pi * t / .30) ** .6)
_P = {}
def pz(n, d=.42):
    if (n, d) not in _P: y = pluck(HZ(n), d); t = np.arange(len(y)) / SR; _P[n, d] = nm(y * np.exp(-t * 6))
    return _P[n, d]
# 段落 → (每分钟拍数, 低音, 旋律, 音量)
ST = dict(kua=(126, (45, 52, 48, 52), (69, 0, 72, 74, 76, 0, 74, 72, 69, 0, 67, 69, 64, 0, 0, 0), .9), rao=(176, (45, 45, 48, 50), (69, 72, 76, 72, 69, 72, 77, 72, 68, 71, 76, 71, 69, 0, 69, 0), 1.), chu=(120, (43, 50, 46, 50), (67, 0, 67, 70, 72, 0, 70, 0, 67, 0, 65, 67, 62, 0, 0, 0), .9),
          dan=(138, (48, 55, 45, 52), (72, 76, 0, 79, 76, 0, 72, 0, 74, 77, 0, 81, 79, 0, 76, 0), .9), hu=(118, (45, 52, 43, 50), (69, 0, 0, 72, 71, 0, 69, 0, 67, 0, 0, 71, 69, 0, 0, 0), .8), si=(84, (40, 0, 41, 0), (64, 0, 0, 0, 65, 0, 0, 0, 64, 0, 0, 0, 59, 0, 0, 0), .7), qiu=(76, (45, 0, 41, 0), (69, 0, 0, 67, 64, 0, 0, 0, 65, 0, 0, 64, 60, 0, 0, 0), .8), gao=(72, (38, 0, 39, 0), (0,) * 16, 1.), end=(126, (45, 52, 48, 52), (69, 0, 72, 74, 76, 0, 74, 72, 69, 0, 67, 69, 64, 0, 0, 0), .9))
SEC = dict(jing='kua', jian='rao', title='')
def mix(S, fn, voice=None):
    st = np.r_[0, np.cumsum([s.dur for s in S])]; N = {s.name: i for i, s in enumerate(S)}; M = Mix(st[-1]); a = lambda n, q=0.: st[N[n]] + q
    V = np.zeros_like(M.x)
    for i, s in enumerate(S):
        for t0, n in s.vo:
            if t0 < 0: continue
            y = load(f'{HERE}/vo/{n}.wav') if False else np.frombuffer(open(f'{HERE}/vo/{n}.wav', 'rb').read()[44:], np.int16) / 32768.; g = {'05': .8, '75': .8, '51': .85, '39': .85, '61': .9}.get(n, 1.); k = int((st[i] + t0) * SR); e = min(len(V), k + len(y)); V[k:e] += y[:e - k] * g
    # 音乐：遇到冷场就停
    mute = []
    for i, s in enumerate(S):
        for f in list(s.fx) + list(s.props):
            for at in ('gloom', 'crow'):
                if hasattr(f, at): mute.append((st[i] + getattr(f, at) - .05, st[i + 1]))
            if isinstance(getattr(f, 'dots', None), tuple): mute.append((st[i] + f.dots[0] - .05, st[i + 1])); [M.add(wood(700 + 80 * j), st[i] + f.dots[0] + j * f.dots[1], .30) for j in range(3)]
            if hasattr(f, 'gloom') and not any(isinstance(getattr(q, 'dots', None), tuple) for q in s.fx): M.add(verb(nm(pz(50, .8)[:int(.7 * SR)]) + 0, .4), st[i] + f.gloom, .34); M.add(boing(150), st[i] + f.gloom + .02, .13)
            if hasattr(f, 'crow'): [M.add(caw(), st[i] + f.crow + q, .20) for q in (.30, .68, 1.06)]
            if hasattr(f, 'pop'): M.add(pop(800), st[i] + f.pop[0], .22)
            if hasattr(f, 'burst'): M.add(verb(boom(.4, 90), .2), st[i] + f.burst, .34); M.add(whoosh(.2), st[i] + max(0, f.burst - .08), .22)
            if isinstance(f, F3.Bao): M.add(whoosh(.16), st[i], .13); [M.add(msg(), st[i] + t, .20) for t, k, x in f.msgs]; (f.vo and f.vo[0][0] >= 0) and M.add(pop(1320), st[i] + .0, .10)
    mute += [(a('title') - .05, a('chu1')), (a('si9'), a('qiu1')), (a('qiu9') + 1.6, a('gao1')), (a('gao4') + .6, a('end1')), (a('jing4') + .1, a('jing6')), (a('kua5') + 1.3, a('jing1')), (a('end4'), st[-1])]; off = lambda t: any(p <= t < q for p, q in mute)
    i = 0
    while i < len(S):
        key = S[i].name.rstrip('0123456789'); j = i
        while j < len(S) and S[j].name.rstrip('0123456789') == key: j += 1
        k = SEC.get(key, key)
        if k: 
            bpm, B, Ml, g = ST[k]; h = 30 / bpm; t = st[i]; n = 0
            while t < st[j] - .05:
                if not off(t):
                    m = Ml[n % 16]; m and M.add(pz(m), t, .20 * g, True); b = B[(n // 4) % 4]
                    if b and n % 4 == 0: M.add(bass(b, .5 if bpm < 100 else .3), t, .34 * g, True)
                    if bpm > 100 and n % 4 == 2: M.add(pz(B[(n // 4) % 4] + 12, .2), t, .13 * g, True); M.add(wood(1100), t, .05 * g, True)
                t += h; n += 1
        i = j
    M.auto(S, 'step_stone', .14); fire = load('fire_1'); M.bed(fire, 0, a('chu10'), .05); M.bed(wind(8, 200, 1300, 3), a('chu10'), a('chu12'), .13); M.bed(fire, a('dan1'), a('hu1'), .16); M.bed(wind(8, 200, 1500, 4), a('hu7'), a('si1'), .15); M.bed(wind(9, 90, 480, 7), a('si1'), a('qiu1'), .12); M.bed(wind(8, 160, 1100, 5), a('qiu1'), a('qiu2'), .20); M.bed(wind(9, 90, 420, 7), a('qiu2'), a('end1'), .10); M.bed(fire, a('end1'), st[-1], .05)
    P = M.put; P('cloth_1', a('jing1', .1), .25); P('paper_2', a('jing1', .5), .4); P('draw_knife_2', a('jing6', .02), .4)
    for q in np.arange(0, 3.4, .17): P(f'step_stone_{int(q * 50) % 5 + 1}', a('rao1', q), .24, 1.1)
    for q in np.arange(0, 3.6, .17): P(f'step_stone_{int(q * 50) % 5 + 1}', a('rao2', q), .14, 1.1)
    P('draw_knife_1', a('jian1', .30), .6); P('metal_heavy_2', a('jian1', .60), .6); M.add(verb(ring(1900), .5), a('jian1', .61), .28); P('metal_light_1', a('jian2', .1), .2)
    for q in np.arange(0, 1.2, .13): P(f'step_dirt_{int(q * 60) % 5 + 1}', a('chu10', q), .3)
    M.add(verb(boom(1., 60), .4), a('chu10', 1.28), .5)
    for q in np.arange(1.35, 2.75 + S[N['chu11']].dur, .11): P(f'step_dirt_{int(q * 70) % 5 + 1}', a('chu10', q), .26 if q < 2.75 else .12, 1.15)
    P('metal_light_2', a('chu10', 1.7), .3); M.add(shutter(), a('dan3', .10 + F3.D('35') + .10), .4); P('pot_1', a('dan1', .1), .3)
    for i_ in range(3): M.add(pop(520 + 90 * i_), a('dan11', .15 + i_ * .5), .2); P('drink_1', a('dan11', .42 + i_ * .5), .4, 1.2)
    P('wood_mid_1', a('hu1', .02), .5); P('book_2', a('hu1', .15), .4)
    for i_ in range(5): P(f'soft_drop_{i_ % 4 + 1}', a('hu4', .48 + i_ * .42), .5); M.add(boing(300 + 40 * i_), a('hu4', .12 + i_ * .42), .12)
    P('rock_1', a('hu7', .3), .25); P('rock_2', a('hu7', 1.1), .25); P('bowl_1', a('si4', .1), .35); M.add(heart(), a('si1', .1), .4); M.add(heart(), a('si1', 1.0), .4); M.add(verb(pluck(98, 2.5), .5), a('si3', .15), .35)
    P('punch_heavy_1', a('si9', .44), .6); P('wood_heavy_1', a('si9', .5), .6); P('plank_1', a('si9', 1.1), .5); P('shatter_1', a('si9', 1.5), .45); P('creak_1', a('qiu1', .2), .3); P('cloth_4', a('qiu10', 1.45), .3); P('soft_drop_1', a('qiu10', 1.95), .6); P('plank_2', a('qiu10', 1.96), .35); P('cloth_1', a('gao1', .5), .3); M.add(verb(pluck(73, 3.5), .5), a('gao1', .1), .4); M.add(heart(), a('gao4', .1), .4); M.add(heart(), a('gao5', .5), .35)
    P('slice_1', a('gao6', .30), .5, .9); M.add(verb(boom(1.4, 38), .5), a('gao6', 1.0), .6); M.add(verb(pluck(73, 3) + pluck(78, 3), .5), a('gao6', 1.0), .35)
    M.add(verb(nm(sum(pluck(HZ(n), 1.6) for n in (57, 64, 69, 72))), .4), a('end4', F3.D('76') + .35), .5)
    # 对白在前，说话时别的让一让
    e = np.convolve(np.abs(V), np.ones(4800) / 4800, 'same'); e = np.convolve(np.minimum(1, e / .02), np.ones(7200) / 7200, 'same'); x = M.x * (1 - .50 * e) * .85 + M.b * (1 - .55 * e) * .85 + V * 1.05
    x = np.tanh(x * 1.38); x *= .95 / max(.95, np.abs(x).max()); n = int(.4 * SR); x[-n:] *= np.linspace(1, 0, n); WV.write(fn, SR, (np.stack([x, x], 1) * 32000).astype(np.int16))
