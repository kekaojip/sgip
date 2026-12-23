# -*- coding: utf-8 -*-
"""给圆头小人换发型和衣服。脸、身形、手脚都不动，只换头发和上身。
CAST[名] 里多写两项：hs=发型  top=上衣（不写就是古装长衫、丸子头）
发型 short 短发 / bang 齐刘海 / bob 女生短发 / pony 马尾 / twin 双丫髻 / curl 卷发阿姨 / bald 秃顶 / cap 鸭舌帽 / hood 斗笠
上衣 tee T恤 / jacket 拉链夹克 / vest 马甲(反光条) / suit 西装领带 / apron 围裙 / dress 裙子 / hoodie 卫衣"""
import math, numpy as np
from ink import mix, cr
import people
WH = people.WHITE
pd = lambda P, c=False: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in P) + ('Z' if c else '')
A = lambda r, a, b, n=26, sy=1.: [(r * math.sin(t), -r * sy * math.cos(t)) for t in np.linspace(math.radians(a), math.radians(b), n)]


def ears(P, O, ink, k):
    for e in (-1, 1):
        v = max(0., min(1., .75 - e * k * .75)); x = e * (41 - 5 * abs(k)); v > .05 and O(x, 8, 6 * v, 7, WH, ink, 1.8)


def fringe(k, pts, r=43.5, a=(-98, 98), sy=1.02):
    """头顶一片：外圈是圆弧，里圈是刘海 pts=[(x,y)…]，整片跟着头转"""
    s = 9 * k; out = A(r, a[0] + 4 * k, a[1] + 4 * k, 30, sy); inn = [(max(-41, min(41, x + s * (1 - abs(x) / 60))), y) for x, y in pts]; return np.array(out + inn[::-1])


def hair(P, O, c, ink, k, front):
    h = c['hs']; H = c['hair']; hl = '#8d938f' if H < '#8' else '#f3f1ea'; d = mix(H, '#0c0a12', .35); w = c.get('cloth')
    if not front:  # 头后面那部分
        if h == 'bob': P('M-46 -8Q-52 22 -44 38Q-30 46 -20 38L20 38Q32 46 45 38Q52 20 46 -8Z', H, ink, 2)
        elif h == 'pony': x = -26 * k; P(f'M{x-6:.1f} -36Q{x-46*k-8:.1f} -52 {x-52*k:.1f} -18Q{x-50*k:.1f} 12 {x-34*k:.1f} 28Q{x-28*k:.1f} 2 {x-14*k:.1f} -14Z', H, ink, 2); P(f'M{x-30*k:.1f} -34Q{x-44*k:.1f} -12 {x-36*k:.1f} 14', None, hl, 1, .5); O(x - 10 * k, -34, 6, 6, c.get('tie', '#d8604a'), ink, 1.6)
        elif h == 'twin':
            for e in (-1, 1): x = e * 29 - 5 * k; O(x, -37, 15, 14, H, ink, 2); P(f'M{x-8:.1f} -42q8 -8 16 0', None, hl, 1, .6); P(f'M{x-e*12:.1f} -27q{e*8} 8 {e*17} 1', None, c.get('tie', '#d8604a'), 4.5); P(f'M{x+e*4:.1f} -24q{e*7} 9 {e*3} 20', None, c.get('tie', '#d8604a'), 3)
        elif h == 'curl': [O(46 * math.sin(a), -8 - 40 * math.cos(a), 15, 15, H, ink, 2) for a in np.linspace(-2.05, 2.05, 9)]
        return
    if h not in ('bob', 'hood'): ears(P, O, ink, k)
    zz = lambda *y: [(-41 + 82 * i / (len(y) - 1), v) for i, v in enumerate(y)]
    if h == 'short': Q = fringe(k, zz(8, -10, -22, -15, -26, -19, -27, -18, -24, -8, 6)); P(pd(Q, True), H, ink, 2); P(f'M{-24+6*k:.1f} -33Q{-6+6*k:.1f} -42 {14+6*k:.1f} -36', None, hl, 1.2, .55); P(f'M{4+8*k:.1f} -43q{4+3*k:.1f} -10 {12*k+2:.1f} -9q-3 5 1 9', H, ink, 1.8)
    elif h == 'bang': Q = fringe(k, zz(10, -8, -13, -12, -14, -12, -14, -12, -13, -8, 10)); P(pd(Q, True), H, ink, 2); [P(f'M{x+9*k:.1f} -26L{x+9*k-1:.1f} -14', None, d, 1.4, .7) for x in (-24, -10, 4, 18)]; P(f'M{-22+6*k:.1f} -34Q{0+6*k:.1f} -42 {20+6*k:.1f} -34', None, hl, 1.3, .55)
    elif h == 'bob': Q = fringe(k, zz(26, -4, -14, -17, -15, -18, -15, -17, -14, -4, 26), 45, (-125, 125)); P(pd(Q, True), H, ink, 2); P(f'M{-26+6*k:.1f} -31Q{-4+6*k:.1f} -43 {20+6*k:.1f} -34', None, hl, 1.4, .55)
    elif h in ('pony', 'twin'): Q = fringe(k, zz(8, -10, -18, -22, -27, -30, -27, -22, -18, -10, 8)); P(pd(Q, True), H, ink, 2); P(f'M{8*k:.1f} -44Q{8*k:.1f} -36 {9*k:.1f} -30', None, d, 1.4, .7); P(f'M{-28+6*k:.1f} -26Q{-16+6*k:.1f} -37 {-4+6*k:.1f} -38', None, hl, 1.2, .55); O(-36 + 9 * k, 12, 3.2, 9, H) if h == 'twin' else None
    elif h == 'curl': Q = [(41 * math.sin(a) + 7 * k, -40 * math.cos(a) + 6) for a in np.linspace(-1.5, 1.5, 8)]; [O(x, min(y, -6 + abs(x) * .1), 12.5, 11.5, H, ink, 1.8) for x, y in Q]; P(pd(np.array(A(40, -80, 80, 20) + [(30, -18), (0, -27), (-30, -18)]), True), H); [P(f'M{x-5:.1f} {min(y,-6)-1:.1f}q5 -6 10 0', None, hl, 1, .6) for x, y in Q]
    elif h == 'bald':
        for e in (-1, 1): x = e * 38 + 3 * k; P(f'M{x-e*1:.1f} -16Q{x+e*9:.1f} -8 {x+e*5:.1f} 8Q{x-e*5:.1f} 4 {x-e*4:.1f} -14Z', H, ink, 1.8)
        P(f'M{-10+5*k:.1f} -39Q{6+5*k:.1f} -50 {22+5*k:.1f} -36M{-14+5*k:.1f} -38Q{0+5*k:.1f} -47 {14+5*k:.1f} -39', None, H, 1.8); P('M-18 -29Q-10 -35 -2 -35', None, '#ffffff', 3, .8)
    elif h == 'cap':
        cc = c.get('capc', w); Q = fringe(k, zz(8, -8, -14, -16, -16, -16, -16, -16, -14, -8, 8)); P(pd(Q, True), H, ink, 1.8); P(pd(np.array(A(46, -84, 84, 28, 1.05) + [(40, -10), (0, -19), (-40, -10)]), True), cc, ink, 2.2); [P(f'M{46*math.sin(a)*.55:.1f} -46Q{46*math.sin(a):.1f} -32 {44*math.sin(a):.1f} -14', None, mix(cc, '#0c0a12', .35), 1.4, .7) for a in (-.5, .55)]; O(0, -48, 4, 2.6, mix(cc, '#ffffff', .3), ink, 1.4)
        x = 30 * k; P(f'M{x-32:.1f} -14Q{x:.1f} -26 {x+32:.1f} -14Q{x+34+10*k:.1f} -5 {x+20+12*k:.1f} -5Q{x:.1f} -13 {x-20+12*k:.1f} -5Q{x-34+10*k:.1f} -5 {x-32:.1f} -14Z', mix(cc, '#0c0a12', .18), ink, 2.2); O(12 * k, -29, 9 * (1 - .2 * abs(k)), 8, '#fff6dc', ink, 1.4)
    elif h == 'hood': P('M-66 -14Q-30 -48 0 -72Q30 -48 66 -14Q0 -30 -66 -14Z', '#d9b46a', ink, 2.4); P('M-66 -14Q0 -30 66 -14Q0 2 -66 -14Z', '#a87a3a', ink, 1.8); [P(f'M0 -70Q{x*.6:.1f} -44 {x} {-20-abs(x)*-.06:.1f}', None, '#8a5d2c', 1.4, .7) for x in (-44, -26, -9, 9, 26, 44)]; P('M-34 -14L-14 34M34 -14L14 34', None, '#8a5d2c', 1.6, .8)


def torso(P, O, c, ink, w_, cl, G, E):
    t = c['top']; C, L = c['cloth'], c['light']; D = mix(C, '#14101c', .28); f = cl(mix(C, '#fff0c8', .18), D, -14, -96, 14, -38); hem = -40 if t != 'dress' else -26; ww = 25 if t != 'dress' else 34
    P(f'M-20 -97Q0 -107 18 -96L{ww-3+w_*.4:.1f} -62L{ww+w_:.1f} {hem}Q{w_*.8:.1f} {hem+7} {-ww+w_:.1f} {hem}L{-ww+4+w_*.4:.1f} -62Z', f, ink, 2.5); P(f'M-17 -93Q-23 -70 {-ww+4+w_:.1f} {hem-3}', None, mix(C, '#fff6dc', .5), 2, .55); [P(f'M{a} -58Q{a+w_*.4:.1f} -50 {a*1.12+w_:.1f} {hem+2}', None, ink, 1.1, .45) for a in (-12, 9, 17)]
    if t == 'tee': P('M-9 -101Q0 -92 9 -101', None, L, 3.4); c.get('logo') and (O(2, -74, 9, 8, L, ink, 1.2))
    elif t in ('jacket', 'hoodie'):
        P(f'M1 -99L{1+w_*.8:.1f} {hem+4}', None, mix(L, '#ffffff', .3), 2.6); P(f'M1 -99L{1+w_*.8:.1f} {hem+4}', None, ink, .9, .7); P('M-13 -100Q0 -92 13 -100L10 -92Q0 -86 -10 -92Z', L, ink, 1.8); [P(f'M{a} -58l{b} 10', None, ink, 1.4, .7) for a, b in ((-17, 5), (17, -5))]
        if t == 'hoodie': P('M-22 -99Q-28 -88 -14 -86Q0 -80 14 -86Q26 -90 20 -99Q0 -90 -22 -99Z', L, ink, 1.9); P('M-5 -87v13M7 -87v11', None, mix(L, '#ffffff', .5), 1.8)
    elif t == 'vest': P('M-20 -97L-8 -99L-4 -40L-24 -40Z', L, ink, 1.8); P(f'M18 -96L8 -99L8 -40L{ww+w_:.1f} -40L22 -62Z', L, ink, 1.8); P(f'M-23.5 -66L-6 -65M8 -65L22.6 -66M-24 -55L-5 -54M8 -54L23.5 -55', None, '#fff6b8', 3.6); P('M-20 -97L-8 -99L-6 -70L-22 -70Z', '#ffffff', op=.10)
    elif t == 'suit': P('M-10 -101L1 -78L12 -100L6 -103L-6 -103Z', '#fffaf0', ink, 1.6); P('M-1.5 -96L4 -96L5.5 -74L1.5 -68L-2.5 -74Z', c.get('tie', '#b4472f'), ink, 1.4); P('M-10 -101L1 -74L-8 -80L-17 -90Z', mix(C, '#ffffff', .12), ink, 1.7); P('M12 -100L1 -74L10 -80L17 -90Z', mix(C, '#ffffff', .12), ink, 1.7); O(1, -58, 1.8, 1.8, ink)
    elif t == 'apron': P('M-11 -88L13 -88L15 -70L25 -64L27 -34Q0 -26 -26 -34L-24 -64L-14 -70Z', L, ink, 2); P('M-11 -88L-15 -98M13 -88L15 -98', None, L, 3); P('M-10 -56h22v14Q1 -38 -10 -42Z', mix(L, C, .25), ink, 1.4)
    elif t == 'dress': P('M-9 -101Q0 -92 9 -101', None, L, 4); P(f'M-22 -66Q0 -61 22 -66', None, L, 4); P(f'M{-ww+1+w_:.1f} {hem-5}Q{w_:.1f} {hem+2} {ww-1+w_:.1f} {hem-5}', None, L, 3, .9)


C = people.CAST
C['xiaomei'] = dict(cloth='#d98a7a', light='#f6d3bd', belt='#7a5a86', hair='#33272c', tie='#d8503c', hs='twin')                                  # 小师妹(古装双丫髻)
C['laoda'] = dict(cloth='#4a6a78', light='#86a9b0', belt='#c9963e', hair='#c9c6bd', tie='#3a4f5c')                                             # 白发长老
C['guanshi'] = dict(cloth='#7a5a86', light='#ab8db4', belt='#3a2c44', hair='#3a3036', tie='#d9b25a')                                           # 紫衣管事
C['saoxue'] = dict(cloth='#5f8f8a', light='#a3c9bd', belt='#a8623a', hair='#30383e', tie='#d9a24a')                                            # 扫雪的(主角，青绿)
C['qishou'] = dict(cloth='#f0b43c', light='#3f4a58', belt='#333', hair='#2c2a30', tie='#333', hs='cap', top='vest', capc='#f0b43c')             # 外卖小哥
C['zhanzhang'] = dict(cloth='#5a7a9a', light='#e6eef0', belt='#333', hair='#3a3436', tie='#333', hs='bald', top='jacket')                       # 站长
C['nainai'] = dict(cloth='#a86a7a', light='#ead0c0', belt='#333', hair='#cfcac4', tie='#333', hs='curl', top='jacket')                          # 老太太
C['laoban'] = dict(cloth='#3f4a5c', light='#8a97a8', belt='#333', hair='#2b2a30', tie='#b4472f', hs='short', top='suit')                        # 西装老板
C['nv'] = dict(cloth='#e08a6a', light='#fff0dc', belt='#333', hair='#4a3330', tie='#e0a63c', hs='bob', top='dress')                             # 女孩
C['xuesheng'] = dict(cloth='#6f9a7a', light='#f3ead4', belt='#333', hair='#2c2a30', tie='#333', hs='short', top='hoodie')                       # 学生
C['chushi'] = dict(cloth='#e9e2d2', light='#d9644a', belt='#333', hair='#3a3036', tie='#d9644a', hs='pony', top='apron')                        # 店员


def beard(P, O, ink, G, E): P('M-2 24Q12 32 28 24Q30 44 22 60Q15 72 11 58Q-2 46 -2 24Z', '#dedbd2', ink, 1.8); P('M6 34Q8 48 13 58M18 34Q20 46 17 58', None, '#a9a69d', 1.2, .8); P('M13 17Q2 16 -4 25M17 17Q28 16 33 24', None, '#dedbd2', 4); P('M9 23h9', None, ink, 2.6)
def tache(P, O, ink, G, E): P('M12 15Q5 14 0 19M18 15Q25 14 30 19', None, '#33272c', 2.4)
def book(P, O, ink, G, E): G('translate(3 48) rotate(-8)'); P('M-13 -13h27v24h-27Z', '#4a6a86', ink, 1.8); P('M-9 -9h19v16h-19Z', '#f6ecd2', ink, 1.2); P('M-6 -5h13M-6 -1h13M-6 3h9', None, '#8a7a6a', 1.2); E()
people.LOOK['laoda'] = dict(faceExtra=beard, back=people.sword)
people.LOOK['guanshi'] = dict(faceExtra=tache)
