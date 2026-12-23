# -*- coding: utf-8 -*-
"""现代题材样例《差评》开头：街道、站点、楼道。证明同一套零件能换题材。python3 demo_xiandai.py at 图.jpg 0:1 1:1 …"""
import json, os
from yt import *
from kit import *
import wear
VER = 3


def st_far(g): sky(g, '#6f9fd0', '#f0c9a8', '#ffe6bd', y1=900); clouds(g, 5, 230, 7, '#fff2e0', .6); city(g, 3, 800, 460, '#7f93ad', lit=.35, n=26, op=.9)
def st_mid(g): city(g, 8, 860, 330, '#8a7f8f', lit=.5, op=.95)
def st_shop(g):
    shop(g, 260, 1180, 330, 960, '老王面馆', '#c9543e', seed=3, stock=shelf); shop(g, 1230, 2060, 380, 960, '便利店', '#3f8a7a', '#e6e0cc', seed=8); g.shp(box(2110, 260, 2640, 960), gradx(g, 2110, 2640, '#d9a87f', '#b98563'), 3, LN); [window(g, x, x + 130, y, y + 130, None, '#f2ead8', None) for x in (2180, 2400) for y in (330, 560)]
    [g.shp(box(x, 860, x + 70, 958), '#a8603e', 2.4, LN) for x in (1190,)]; [g.fill(np.stack([1225 + dx + 46 * np.cos(np.linspace(0, 6.28, 16)), 830 + dy + 34 * np.sin(np.linspace(0, 6.28, 16))], 1), c) for dx, dy, c in ((-22, 0, '#4f7f5a'), (24, 6, '#5f936a'), (0, -26, '#6fa87a'))]
def st_road(g): road(g, 950, 1500, '#6a6f7c', 4)
def st_near(g): lamp_post(g, 330, 1500, 1130, 1)
STREET = Scene('m-street', [('far', .15, st_far), ('mid', .4, st_mid), ('shop', .95, st_shop), ('road', 1., st_road), ('near', 1.35, st_near)], VER)
def zd(g):
    room(g, '#dfe3d6', '#a8a49a', 900, tile=True, base='#7f8a8a'); window(g, 380, 860, 200, 560, lambda q: (sky(q, '#86b4d6', '#e8efe6', y1=560), city(q, 5, 520, 260, '#8fa3b8', lit=.1)), cur=None); g.shp(box(1180, 170, 2060, 640), '#f6f2e6', 5, '#7a5a40'); text(g, 1620, 250, '本月差评榜', 62, '#c9402f', 'Noto Sans CJK SC')
    for i, (n, w) in enumerate((('我', 700), ('小李', 150), ('老张', 90), ('阿强', 50))): text(g, 1270, 345 + i * 84, n, 44, '#3a2c2e', 'Noto Sans CJK SC', 700); g.shp(box(1330, 312 + i * 84, 1330 + w * .92, 356 + i * 84), '#e0523a' if i == 0 else '#c9b9a0', 2.4, LN)
def zdf(g): desk(g, 1560, 2300, 960, 200, '#b07a4a', False); monitor(g, 1760, 960, 230, 150)
SITE = Scene('m-site', [('room', .88, zd), ('desk', 1.12, zdf)], VER)
def ld(g):
    room(g, '#c9d0bd', '#9a948a', 960, tile=True, base='#6f7a70'); g.fill(box(-50, 560, 2610, 934), '#8fa892', .75); g.ln([(-50, 560), (2610, 560)], 5, '#6f8a74', 1, 0, 0); door(g, 1110, 1450, 300, 945, '#8a5a40', '603'); door(g, 260, 560, 330, 945, '#6f7f86', '602', -1); g.shp(box(1560, 470, 1690, 560), '#e8dcc0', 2.6, LN); text(g, 1625, 530, '福', 60, '#c9402f'); t = np.linspace(0, 6.28, 24); g.shp(np.stack([1280 + 90 * np.cos(t), 90 + 34 * np.sin(t)], 1), '#fff6d0', 3, LN); g.shp(box(1900, 200, 2300, 640), '#5f7a96', 6, '#e6e0cc'); [g.ln([(1900 + 100 * i, 200), (1900 + 100 * i, 640)], 6, '#e6e0cc', 1, 0, 0) for i in (1, 2, 3)]; g.shp(cr([(1120, 948, 1), (1440, 948, 1), (1470, 985, 1), (1090, 985, 1)], 6, True), '#a8503e', 2.6, LN)
HALL = Scene('m-hall', [('h', 1., ld)], VER)


def bag(P, O, ink, G, E): G('translate(2 44)'); P('M-7 0Q1 -16 9 0', None, ink, 2.4); P('M-17 0h36v38h-36Z', '#f6ead0', ink, 2); P('M-17 12h36v12h-36Z', '#f0b43c', ink, 1.4); E()
def phone(P, O, ink, G, E): G('translate(2 46) rotate(10)'); P('M-10 -14h20v34h-20Z', '#2f3440', ink, 2); P('M-7 -10h14v25h-14Z', '#bfe3ee', None); P('M-4 -4h8M-4 2h8', None, '#e0523a', 2.4); E()
def build():
    S = []; add = lambda *a, **k: S.append(Shot(*a, **k))
    add('0', 2.2, STREET, [Man('qishou', 1000, 1120, 420, [(0, dict(psi=20, aR=-1.2, eR=-.3, lean=.1))], go=[(0, 700), (2.4, 1500)], holdR=bag, fR='fist')], cam=[(0, (1060, 830, 1.22)), (2.4, (1420, 830, 1.22))], mood='黄昏', lamps=[(720, 700, 420, (255, 190, 100), .45, .95), (1620, 720, 380, (255, 220, 150), .40, .95)])
    add('1', 2.2, STREET, [Man('qishou', 1240, 1130, 460, [(0, dict(psi=12, aR=-1.3, eR=-1.1)), (.5, dict(eo=-1, sm=1.2, mo=.5)), (1.4, dict(eo=1, mo=0, psi=4))], holdR=phone, fR='fist')], cam=[(0, (1250, 860, 1.8)), (2.4, (1250, 850, 1.95))], mood='黄昏', blur={0: 3, 1: 3, 2: 2.5}, lamps=[(720, 700, 420, (255, 190, 100), .45, .95), (1620, 720, 380, (255, 220, 150), .40, .95)])
    add('2', 2.4, SITE, [Man('zhanzhang', 1440, 1120, 450, [(0, dict(psi=22, ba=1, sm=-.6)), (.3, dict(aR=-1.6, eR=-.1, lean=.14)), (1.2, dict(aR=-1.2, eR=-1.2))], face=-1, talk=[(.1, 2.)]), Man('qishou', 960, 1120, 440, [(0, dict(psi=22, sm=.2)), (.5, dict(lean=-.12, es=1.2)), (1.3, dict(eo=-1, sm=1.1, tilt=.12))])], cam=[(0, (1260, 780, 1.22)), (2.6, (1230, 800, 1.36))], mood='白天', blur={1: 2.5})
    add('3', 2.4, HALL, [Man('nainai', 1330, 1010, 420, [(0, dict(psi=10, sm=-.3, br=.7)), (.7, dict(aR=-1.3, eR=-.3, psi=26))], face=-1), Man('qishou', 900, 1040, 440, [(0, dict(psi=24, aR=-1.4, eR=-.15)), (1.1, dict(es=1.25, br=.8, sm=0))], holdR=bag, fR='fist')], cam=[(0, (1130, 800, 1.36)), (2.6, (1180, 800, 1.55))], mood='霓虹', lamps=[(1280, 110, 700, (255, 220, 160), .55, 1.)])
    return S
LINES = [(0, '我送外卖，专抢一个客户的单'), (1, '她天天给我{差评}，一个月扣我两千'), (2, '站长说，你是不是有病'), (3, '我把她的差评，头一个字连起来看了')]
def make(): S = build(); T_ = json.load(open('times.json')) if os.path.exists('times.json') else None; return S, story(S, LINES, times=T_)
if __name__ == '__main__': cli(make)
