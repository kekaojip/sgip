# -*- coding: utf-8 -*-
"""《朕的豆包》的人和手里的东西。脸和身形不动，只换帽子、胡子、衣服"""
import math, numpy as np, people, wear
from ink import mix, cr
C = people.CAST; LK = people.LOOK; pd = wear.pd; A = wear.A; GO = '#d9a94a'
_old = wear.hair


def hair(P, O, c, ink, k, front):
    h = c['hs']; H = c['hair']
    if h not in ('mian', 'helm', 'guan', 'band', 'tall'): return _old(P, O, c, ink, k, front)
    if not front:
        if h == 'mian': x = -8 * k; P(f'M{x-6:.1f} -50L{x+6:.1f} -50L{x+7:.1f} -30L{x-7:.1f} -30Z', H, ink, 2)
        if h == 'helm': P('M-45 -12Q-52 20 -46 30Q-30 38 -22 30L22 30Q32 38 46 30Q52 18 45 -12Z', mix(c['hatc'], '#14101c', .25), ink, 2)
        if h == 'band': O(-6 * k, -44, 13, 12, H, ink, 2); P(f'M{-30*k-6:.1f} -10Q{-58*k-10:.1f} -4 {-74*k-12:.1f} 14L{-66*k-12:.1f} 20Q{-52*k-8:.1f} 6 {-28*k-4:.1f} 0Z', c['tie'], ink, 1.8)
        return
    wear.ears(P, O, ink, k) if h != 'helm' else None
    zz = lambda *y: [(-41 + 82 * i / (len(y) - 1), v) for i, v in enumerate(y)]
    Q = wear.fringe(k, zz(6, -12, -21, -26, -28, -28, -28, -26, -21, -12, 6)); P(pd(Q, True), H, ink, 2); hc = c.get('hatc', '#26232c'); d = mix(hc, '#000000', .3); l = mix(hc, '#fff0d0', .3)
    if h == 'mian':
        x = 6 * k; P(f'M{x-23:.1f} -34L{x-20:.1f} -60L{x+20:.1f} -60L{x+23:.1f} -34Q{x:.1f} -27 {x-23:.1f} -34Z', hc, ink, 2.2); P(f'M{x-22:.1f} -39Q{x:.1f} -32 {x+22:.1f} -39', None, GO, 4); P(f'M{x-34:.1f} -46h{68}', None, GO, 3.4); O(x - 35, -46, 3.4, 3.4, GO, ink, 1.4); O(x + 35, -46, 3.4, 3.4, GO, ink, 1.4)
        b = 10 * k; P(f'M{-42+x:.1f} -70L{38+x:.1f} -70L{46+x+b:.1f} -59L{-46+x+b:.1f} -59Z', l, ink, 2); P(f'M{-46+x+b:.1f} -59h92v6h-92Z', '#8f2f2a', ink, 2); P(f'M{-44+x+b:.1f} -56h88', None, GO, 1.6)
        for i in range(7):
            u = -39 + i * 13 + x + b
            P(f'M{u:.1f} -53V{-22 if 0 < i < 6 else -12}', None, '#5a4030', 1)
            for j in range(4 if 0 < i < 6 else 6): O(u, -49 + j * 7.4, 2.5, 2.7, ('#f6ecd2', '#d8503c', '#f6ecd2', '#6fb3a6')[j % 4], ink, .9)
    elif h == 'guan':
        x = 5 * k; P(f'M{x-27:.1f} -28Q{x-30:.1f} -52 {x-18:.1f} -60L{x+16:.1f} -66Q{x+30:.1f} -56 {x+27:.1f} -28Q{x:.1f} -20 {x-27:.1f} -28Z', hc, ink, 2.2); P(f'M{x-27:.1f} -31Q{x:.1f} -23 {x+27:.1f} -31', None, c.get('band', GO), 4); [P(f'M{x+q:.1f} -58L{x+q*1.05:.1f} -34', None, d, 1.4, .8) for q in (-10, 4, 16)]; P(f'M-38 -6Q-34 26 -8 42M38 -6Q36 26 10 42', None, d, 2.2, .8)
    elif h == 'helm':
        P(pd(np.array(A(47, -96, 96, 30, 1.06) + [(44, 6), (36, -14), (10 + 4 * k, -18), (4 * k, -10), (-10 + 4 * k, -18), (-36, -14), (-44, 6)]), True), hc, ink, 2.4); [P(f'M{47*math.sin(a)*.3+5*k:.1f} -48Q{47*math.sin(a):.1f} -36 {45*math.sin(a):.1f} -14', None, d, 1.6, .7) for a in (-.75, -.25, .3, .8)]; P('M-42 -14Q0 -24 42 -14', None, l, 3, .8); O(4 * k, -50, 6, 4, GO, ink, 1.5); P(f'M{4*k-3:.1f} -52Q{4*k-26*k-10:.1f} -80 {-30*k-16:.1f} -62Q{-16*k-8:.1f} -62 {4*k+3:.1f} -50Z', c.get('plume', '#c9402c'), ink, 1.8); P('M-41 6Q-36 32 -12 40M41 6Q36 32 14 40', None, d, 3)
    elif h == 'band':
        P(f'M-40 -14Q{4*k:.1f} -24 40 -14L41 -5Q{4*k:.1f} -15 -41 -5Z', c['tie'], ink, 1.8); P(f'M{8*k-14:.1f} -34q-5 9 -2 14M{8*k+6:.1f} -36q4 8 1 14', None, mix(H, '#ffffff', .25), 1.4, .7)
    elif h == 'tall':
        x = 5 * k; P(f'M{x-25:.1f} -30L{x-17:.1f} -88Q{x:.1f} -98 {x+17:.1f} -88L{x+25:.1f} -30Q{x:.1f} -22 {x-25:.1f} -30Z', hc, ink, 2.2); P(f'M{x-25:.1f} -33Q{x:.1f} -25 {x+25:.1f} -33', None, GO, 4); O(x + 2 * k, -60, 11, 11, '#f6ecd2', ink, 1.6); P(f'M{x+2*k:.1f} -71a11 11 0 0 1 0 22a5.5 5.5 0 0 1 0 -11a5.5 5.5 0 0 0 0 -11Z', '#2c2a33'); P('M-38 -6Q-34 26 -8 42M38 -6Q36 26 10 42', None, d, 2.2, .7)


wear.hair = hair
C['ying'] = dict(cloth='#38343f', light='#a83a30', belt=GO, hair='#2a262c', tie=GO, hs='mian')
C['yingb'] = dict(C['ying'])                                                                                                  # 背着剑
C['yingn'] = dict(cloth='#e6dcc6', light='#f6efe0', belt='#a83a30', hair='#2a262c', tie=GO)                                    # 夜里，寝衣
C['yingo'] = dict(cloth='#d8cfbc', light='#efe7d6', belt='#8a3a30', hair='#8f8a86', tie='#a8843c')                             # 四十九，病了，头发花白
C['jing'] = dict(cloth='#8a9a6a', light='#d8cfa8', belt='#7a4a30', hair='#2c2628', tie='#d8c9a0', hs='band')
C['wang'] = dict(cloth='#7a6248', light='#c9a878', belt='#8a3a2c', hair='#cfcac0', tie='#8a3a2c', hs='helm', hatc='#8b9096', plume='#c9402c')
C['lixin'] = dict(cloth='#b4472f', light='#e0a070', belt='#3a3038', hair='#2a262c', tie='#333', hs='helm', hatc='#a08a5c', plume='#f0c050')
C['bing'] = dict(cloth='#8a5a48', light='#c99a78', belt='#3a3038', hair='#2a262c', tie='#333', hs='helm', hatc='#7d8288', plume='#c9402c')
C['bing2'] = dict(cloth='#8a5a48', light='#c99a78', belt='#3a3038', hair='#2a262c', tie='#f6efe0', hs='band')                  # 打败了，头上缠布
C['fang'] = dict(cloth='#4f8a86', light='#e9efe2', belt='#d9a94a', hair='#4a4448', tie='#333', hs='tall', hatc='#3d6f74')
C['zhao'] = dict(cloth='#5c4672', light='#9a80a8', belt='#2c2432', hair='#2a262c', tie='#333', hs='guan', hatc='#2a2632', band='#8f6fb0')
C['hai'] = dict(cloth='#d9803c', light='#ffe0a0', belt='#a83a30', hair='#2f282c', tie='#d8503c', hs='twin')
C['chen'] = dict(cloth='#4f5a68', light='#93a0a8', belt='#2c2a33', hair='#3a3438', tie='#333', hs='guan', hatc='#2f3038')
C['chen2'] = dict(cloth='#6a5a50', light='#b0a08c', belt='#2c2a33', hair='#6a6468', tie='#333', hs='guan', hatc='#2f3038')


def yface(col='#2a262c'):
    def f(P, O, ink, G, E): P('M12 15Q4 14 -3 21M18 15Q26 14 33 21', None, col, 2.8); P('M11 32Q15 34 19 32Q19 42 15 50Q11 42 11 32Z', col, ink, 1.2)
    return f
def beardw(P, O, ink, G, E): P('M-2 26Q12 33 28 26Q28 42 15 56Q2 42 -2 26Z', '#e6e1d6', ink, 1.8); P('M13 17Q2 16 -4 25M17 17Q28 16 33 24', None, '#e6e1d6', 4); P('M9 23h9', None, ink, 2.4)
def goatee(P, O, ink, G, E): P('M12 14Q4 15 -4 28M18 14Q26 15 34 28', None, '#4a4448', 2.4); P('M10 31Q15 34 20 31Q21 52 13 70Q9 52 10 31Z', '#4a4448', ink, 1.4)
def trims(P, O, ink, G, E):
    P('M-14 -93Q-6 -80 10 -72M12 -95Q8 -84 0 -78', None, GO, 3.2); P('M-24 -45Q0 -38 25 -45', None, GO, 3)
    for x, y in ((-13, -56), (9, -54)): P(f'M{x} {y}q4 -7 9 -2q3 5 -3 6q-4 0 -3 -4', None, GO, 1.7)
def armor(P, O, ink, G, E):
    for j in range(3): [P(f'M{x} {-94+j*8}h8v7h-8Z', '#4f4a4c', '#2a262c', 1) for x in (-14, -5, 4, 13)]
    P('M-22 -58h45M-24 -50h49', None, '#4f4a4c', 2.4, .8)
LK['ying'] = dict(faceExtra=yface(), front=trims)
LK['yingb'] = dict(faceExtra=yface(), front=trims, back=people.sword)
LK['yingn'] = dict(faceExtra=yface())
LK['yingo'] = dict(faceExtra=yface('#8f8a86'))
LK['wang'] = dict(faceExtra=beardw, front=armor); LK['lixin'] = dict(front=armor); LK['bing'] = dict(front=armor); LK['bing2'] = dict(front=armor)
LK['fang'] = dict(faceExtra=goatee); LK['chen2'] = dict(faceExtra=beardw)


# ---- 手里的 ----
def phone(P, O, ink, G, E): G('translate(2 44) rotate(200)'); P('M-13 -6Q-13 -10 -9 -10L9 -10Q13 -10 13 -6L13 34Q13 38 9 38L-9 38Q-13 38 -13 34Z', '#2b2f3a', ink, 1.8); P('M-10 -6h20v38h-20Z', '#dff4f2', None); P('M-7 26h9v5h-9ZM-1 17h9v5h-9ZM-7 8h11v5h-11Z', '#5fb0a8'); E()
def phoneb(P, O, ink, G, E): G('translate(2 44) rotate(200)'); P('M-13 -6Q-13 -10 -9 -10L9 -10Q13 -10 13 -6L13 34Q13 38 9 38L-9 38Q-13 38 -13 34Z', '#4a5260', ink, 1.8); P('M3 24a4 4 0 1 0 .1 0M3 33a3 3 0 1 0 .1 0', '#1c1f28', None); E()   # 背面朝外（拍照）
def dagger(P, O, ink, G, E): G('translate(1 44) rotate(180)'); P('M-3 -14h7v16h-7Z', '#5a3a2c', ink, 1.6); P('M-7 2h15v4h-15Z', GO, ink, 1.4); P('M-4 6L5 6L4 34L.5 42L-3 34Z', '#eef4f7', ink, 1.6); E()
def swordh(P, O, ink, G, E): G('translate(1 44) rotate(186)'); P('M-3 -16h7v18h-7Z', '#4a3228', ink, 1.6); P('M-10 2h21v5h-21Z', GO, ink, 1.6); P('M-5 7L6 7L5 92L.5 102L-4 92Z', '#f4f8fa', ink, 1.8); P('M.5 10V92', None, '#93a8b4', 1.4); E()
def tray(P, O, ink, G, E): P('M-30 44L30 44L24 52L-24 52Z', '#8a3a2c', ink, 1.8); [O(x, y, 7.5, 7.5, '#e0523a', ink, 1.6) or O(x - 2, y - 2.5, 2.2, 1.8, '#ffd8c0') for x, y in ((-13, 37), (3, 37), (18, 37), (-5, 25), (10, 25))]
def cushion(P, O, ink, G, E): P('M-34 46Q0 36 34 46Q38 58 32 64Q0 72 -32 64Q-38 58 -34 46Z', '#c9402c', ink, 2); O(-34, 62, 4, 5, GO, ink, 1.2); O(34, 62, 4, 5, GO, ink, 1.2); P('M-17 45L-13 34L19 34L17 45Z', '#2b2f3a', ink, 1.8); P('M-13 43L-10 36L15 36L13.5 43Z', '#dff4f2')
def pill(P, O, ink, G, E): O(1, 54, 7.5, 7.5, '#e0523a', ink, 1.6); O(-1, 51.5, 2.2, 1.8, '#ffd8c0')


# ---- 新画风：整体压灰压暗，每人只留一块颜色 ----
def _dull(h, s=.55, v=.80):
    import colorsys
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; H, S, V_ = colorsys.rgb_to_hsv(r, g, b); r, g, b = colorsys.hsv_to_rgb(H, S * s, V_ * v); return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))
for n, c in C.items():
    for k in ('cloth', 'light', 'belt', 'hair', 'tie', 'hatc', 'plume', 'band'):
        if isinstance(c.get(k), str) and len(c[k]) == 7: c[k] = _dull(c[k], .55 if k != 'hair' else .5, .80 if k != 'hair' else .95)
C['ying'].update(cloth='#232228', light='#7d1f1c', belt='#a8823a', hair='#2b3032', hatc='#1c1b20'); C['yingb'].update(C['ying'])
C['yingn'].update(cloth='#8f8a80', light='#b5b0a5', belt='#6e211d', hair='#2b3032'); C['yingo'].update(cloth='#7f7a72', light='#a39e94', belt='#5a2420', hair='#77777a')
C['zhao'].update(cloth='#3b2f4c', light='#5d4b70', band='#6a4f8a', hatc='#19171d'); C['chen'].update(cloth='#33383d', light='#565d62', hatc='#1d1e22'); C['chen2'].update(cloth='#3b3733', light='#5f5a53', hatc='#1d1e22')
C['jing'].update(cloth='#4a5340', light='#7c7a63', tie='#8d8672'); C['hai'].update(cloth='#8a4a22', light='#b58a4e', tie='#8a2a20')
