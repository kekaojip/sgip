# 《倒贴扫雪》音效表：每行 = 镜头里第几秒响什么
from sfx import *
from sfx import _r
def mix(S, fn, voice=None):
    st = np.r_[0, np.cumsum([s.dur for s in S])]; M = Mix(st[-1]); a = lambda i, q=0.: st[i] + q
    M.auto(S)
    def sw(i, t0, t1, dt, g=.26):
        t = t0
        while t < t1: M.add(sweep(dt * .8), a(i, t), g * _r.uniform(.8, 1.1)); t += dt
    M.bed(wind(8), 0, a(4), .13); M.bed(wind(8, 200, 1500, 3.4), a(5), a(7), .17); M.bed(wind(9, 120, 700, 6), a(7), a(12), .13); M.bed(load('amb_birds_1'), a(12), a(13), .20); M.bed(wind(8, 140, 900), a(13), a(20), .15); M.bed(wind(8, 120, 800, 4), a(20), a(24), .18); M.bed(wind(8), a(24), a(27), .08); M.bed(wind(8, 120, 700), a(27), a(28), .13); M.bed(load('amb_birds_1'), a(28), a(29), .18); M.bed(wind(8, 120, 700), a(29), a(30), .12); M.bed(wind(9, 90, 500, 7), a(30), st[-1], .24, .6)
    sw(1, .05, S[1].dur, .52); M.put('coins_2', a(0, .16), .6); M.put('coins_1', a(0, .45), .4); sw(2, .1, 2.2, .52, .10); sw(3, 0, 1., .52)
    M.bed(load('fire_1'), a(4), a(5), .5, .1); M.put('bowl_1', a(4, .3), .25); M.put('pot_1', a(4, 1.1), .25)
    M.put('swish_2', a(5, .95), .25); sw(6, .5, 2., .52, .2); M.put('swish_3', a(7, .1), .2)
    for q in (.2, 1.2): t = T(.7); M.add(nm(lp(nz(.7), 420) * np.sin(np.pi * t / .7) * (1 + np.sin(t * 160))), a(8, q), .22)
    sw(10, .02, S[10].dur, .42, .30); sw(11, .02, S[11].dur, .40, .26); M.add(ding(1568, 1.4), a(12, .1), .06); M.put('cloth_2', a(12, .5), .3)
    M.add(verb(boom(1.2, 44), .5), a(13, .55), .5); M.add(pluck(98, 2.2), a(13, .55), .28); M.put('step_dirt_2', a(13, .1), .3); M.put('step_dirt_4', a(13, .5), .35)
    M.add(heart(), a(16, 1.3), .40); M.add(heart(), a(16, 2.1), .5); M.put('swish_1', a(17, .45), .2)
    M.put('draw_knife_2', a(18, 1.22), .55); M.add(whoosh(.2, 600, 6000), a(18, 1.36), .4); M.add(verb(ring(), .5), a(18, 1.50), .34); M.put('metal_light_2', a(18, 1.50), .4); M.add(heart(), a(18, 2.3), .5)
    M.put('wood_mid_1', a(19, .65), .35); M.put('cloth_1', a(19, 1.35), .35)
    M.put('cloth_3', a(20, .10), .4); M.put('soft_drop_2', a(20, .52), .3); M.put('body_fall_1', a(20, .92), .5, 1.2); M.put('step_dirt_1', a(20, .93), .5)
    M.add(pluck(147, 2.4), a(21, .05), .30); M.add(pluck(139, 2.4), a(21, 1.1), .24)
    for i in (22, 23): M.bed(load('fire_1'), a(i), a(i + 1), .30, .1); M.put('metal_light_1', a(i, .5), .15)
    M.put('step_dirt_5', a(24, 1.0), .5); M.put('body_fall_2', a(24, 1.15), .22, 1.3)
    M.add(whoosh(.2), a(25, .36), .4); M.add(verb(pluck(196, 1.6) + pluck(207, 1.6)), a(25, .48), .32)
    for q in (.35, 1.2, 1.9): t = T(.18); M.add(nm(np.sin(2 * np.pi * np.cumsum(700 + 900 * (t / .18)) / SR) * np.exp(-t * 26)), a(26, q), .18)
    for q in (.25, .60, 1.75, 2.1, 2.45, 2.8): M.put('step_grass_2', a(27, q), .5, .8); M.put('leather_1', a(27, q), .2)
    for i, f in enumerate((523, 659, 784)): M.add(pluck(f / 2, .9), a(27, 1.15 + i * .10), .20)
    M.put('wood_mid_2', a(28, .92), .45); M.put('coins_3', a(29, .55), .45)
    M.add(pluck(147, 3), a(30, .1), .28); M.add(pluck(196, 3), a(30, 1.4), .22); M.add(pluck(110, 3.4), a(31, .2), .30); M.add(pluck(98, 3.4), a(31, 2.0), .30); M.bed(load('fire_1'), a(31, 1.8), st[-1], .25, .8)
    M.save(fn, voice)
