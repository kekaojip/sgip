# 《朕的豆包》音效
from sfx import *
from sfx import _r
def pop(f=880): t = T(.16); return nm(np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-t * 60))) / SR) * np.exp(-t * 26))
def msg(): return np.concatenate([pop(784)[:int(.075 * SR)], pop(1175)])          # 豆包回话：叮咚
def tick(): t = T(.03); return nm(bp(nz(.03), 1800, 6000) * np.exp(-t * 160))
def shutter(): return np.concatenate([tick(), np.zeros(int(.05 * SR)), tick()])
def boing(f=240): t = T(.42); return nm(np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-t * 7) * np.sin(2 * np.pi * 13 * t) + .7 * t)) / SR) * np.exp(-t * 7))
def mix(S, fn, voice=None):
    st = np.r_[0, np.cumsum([s.dur for s in S])]; M = Mix(st[-1]); a = lambda i, q=0.: st[i] + q
    M.auto(S, 'step_stone', .16)
    for i, s in enumerate(S):   # 聊天框自动配：自己发=啵，豆包回=叮咚，三个点=打字
        for c in [getattr(s, 'chat', None)] + [f for f in s.fx if hasattr(f, 'msgs')]:
            if c is None: continue
            if c.fall is None and i not in (42, 43): M.add(whoosh(.2), a(i), .18)
            for t, k, tx in c.msgs:
                if t < 0: continue
                if k == 'me': M.add(pop(620), a(i, t), .22)
                elif k == 'ai':
                    M.add(msg(), a(i, t), .30)
                    for q in np.arange(t - c.dots, t - .05, .11): M.add(tick(), a(i, max(0, q)), .10)
                else: M.put('paper_2', a(i, t), .35)
    fire = load('fire_1')
    for i, s in enumerate(S):   # 吐槽字=啵，反应底=弹簧或咚
        for f in s.fx:
            if hasattr(f, 'pop'): M.add(pop(720 + 90 * (len(f.pop[1]) % 4)), a(i, f.pop[0]), .26); M.add(whoosh(.12), a(i, max(0, f.pop[0] - .04)), .12)
        for f in s.props:
            if hasattr(f, 'burst'): M.add(boing(200 + 40 * (i % 4)), a(i, f.burst), .30); M.add(verb(boom(.4, 90), .2), a(i, f.burst), .3)
    M.bed(fire, 0, a(12), .10); M.bed(wind(8, 200, 1300, 3), a(12), a(13), .16); M.bed(wind(9, 100, 520, 6), a(13), a(15), .13); M.bed(wind(9, 100, 520, 6), a(16), a(17), .13); M.bed(fire, a(17), a(22), .30); M.bed(fire, a(22), a(27), .10); M.bed(wind(8, 200, 1500, 4), a(27), a(28), .20); M.bed(wind(9, 90, 480, 7), a(28), a(33), .16); M.bed(wind(8, 160, 1100, 5), a(33), a(34), .22); M.bed(wind(9, 90, 420, 7), a(34), st[-1], .15, .8)
    M.add(ding(1320, .8), a(0, .05), .10); M.add(pluck(147, 1.6), a(1, .5), .22)
    for q in np.arange(0, 2.6, .19): M.put(f'step_stone_{int(q * 50) % 5 + 1}', a(2, q), .28, 1.1)
    for q in (.62, 1.02, 1.54, 1.94): M.put('leather_1', a(2, q), .4, .8); M.add(whoosh(.2), a(2, q), .2)
    for q in (.05, .75, 1.45): M.add(pluck(330, .4), a(3, q), .16)
    for q in (0, .45, .95): M.add(pop(1500), a(4, q), .3)
    M.put('draw_knife_1', a(5, .30), .6); M.add(whoosh(.18, 600, 6000), a(5, .44), .4); M.put('metal_heavy_2', a(5, .60), .7); M.add(verb(ring(1900), .5), a(5, .61), .34); M.put('metal_light_1', a(5, 1.3), .3)
    M.put('cloth_1', a(6, .4), .25); M.put('cloth_3', a(6, 1.4), .25); M.put('paper_1', a(8, .1), .4); M.put('metal_light_3', a(8, .7), .15); M.put('swish_2', a(10, .3), .25); M.put('swish_3', a(10, .65), .25); M.put('leather_2', a(10, 1.3), .4)
    for q in np.arange(0, 1.3, .13): M.put(f'step_dirt_{int(q * 60) % 5 + 1}', a(12, q), .35)
    M.add(verb(boom(1., 60), .4), a(12, 1.28), .7)
    for q in np.arange(1.35, S[12].dur, .10): M.put(f'step_dirt_{int(q * 70) % 5 + 1}', a(12, q), .32, 1.15)
    M.put('metal_light_2', a(12, 1.7), .3); M.put('metal_heavy_3', a(12, 2.0), .25); M.add(pluck(123, 2.6), a(13, .2), .22); M.add(pluck(165, 2.6), a(14, .3), .18)
    for q in np.arange(.1, 1.2, .09): M.put('latch_1', a(15, q), .10, _r.uniform(1.5, 2.))
    M.add(whoosh(.2), a(15, 1.35), .2); M.add(msg(), a(15, 1.6), .34); M.add(verb(boom(.6, 80), .3), a(16, .52), .5)
    M.put('bowl_1', a(17, .25), .3); M.add(shutter(), a(17, 1.54), .5); M.add(ding(2093, .5), a(18, 1.15), .10); M.add(pluck(110, 1.6), a(18, 1.15), .26)
    for i in range(3): M.put(f'drink_{i % 2 + 1}', a(21, .42 + i * .5), .4); M.add(pop(500), a(21, .46 + i * .5), .2)
    M.put('wood_mid_2', a(22, .02), .4); M.put('rustle_1', a(22, .1), .3); M.add(verb(boom(1.4, 40), .5), a(22, 1.75), .5); M.add(pluck(98, 2.4), a(22, 1.75), .3)
    for i in range(5): M.put(f'soft_drop_{i % 4 + 1}', a(24, .47 + i * .42), .5); M.add(pop(700 + 90 * i), a(24, .16 + i * .42), .14)
    M.add(verb(boom(.6, 80), .3), a(25, .38), .45)
    for q in (.3, .9, 1.5, 2.2, 2.9): M.put(f'rock_{int(q * 10) % 3 + 1}', a(27, q), .22, 1.2); M.put('chop_1', a(27, q + .25), .16)
    M.add(pluck(110, 2.6), a(28, .3), .26); M.add(ding(1568, 1.), a(28, 1.3), .05)
    for q in (.2, 1.05, 1.85): M.add(heart(), a(29, q), .45)
    M.add(pluck(98, 2.6), a(30, .9), .30); M.add(verb(pluck(92, 3) + pluck(98, 3)), a(30, 2.3), .36); M.add(heart(), a(30, 3.2), .4)
    M.add(riser(.4), a(31, .02), .25); M.put('wood_heavy_1', a(31, .44), .8); M.put('plank_1', a(31, .95), .6); M.put('shatter_2', a(31, 1.02), .45)
    for i in range(5): M.put(f'wood_mid_{i % 3 + 1}', a(31, .9 + i * .14), .3, _r.uniform(1.1, 1.5))
    M.put('creak_1', a(33, .1), .35); M.put('creak_2', a(33, .8), .4); M.put('wood_heavy_2', a(33, 1.0), .6); M.put('cloth_2', a(34, .3), .25)
    M.add(verb(pluck(87, 3.2), .5), a(35, 1.0), .36); M.add(heart(), a(36, .3), .35); M.add(heart(), a(36, 1.3), .32); M.add(verb(pluck(110, 3.), .5), a(37, 1.9), .28)
    M.put('cloth_4', a(39, 1.72), .3); M.put('plank_2', a(39, 2.25), .4); M.put('soft_drop_1', a(39, 2.24), .5)
    M.put('cloth_1', a(40, .6), .3); M.add(ding(1175, .9), a(40, .62), .05); M.add(pluck(92, 3), a(41, .7), .28); M.add(heart(), a(42, .5), .35)
    M.put('slice_1', a(43, 1.6), .55, .9); M.add(verb(boom(1.6, 38), .5), a(43, 2.3), .7); M.add(verb(pluck(73, 4) + pluck(78, 4), .5), a(43, 2.3), .42)
    M.save(fn, voice)
