# -*- coding: utf-8 -*-
"""定妆卡：python3 card.py 输出.png"""
import sys
from zfolk import *
SF='font-family="Noto Serif CJK SC" font-weight="900"'; SA='font-family="Noto Sans CJK SC" font-weight="700"'
def T(g,x,y,s,t,c='#33282b',a='middle',f=SF): g.add(f'<text x="{x}" y="{y}" {f} font-size="{s}" text-anchor="{a}" fill="{c}">{t}</text>')
def sh(g,x,y,w=62): g.fill(np.array([[x+w*math.cos(t),y+8*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#4a3030',.35,4)

R=lambda x,y,w,h:np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],float)
def grime(g,c,n): # 纸上的脏印子
    q=np.random.RandomState(8)
    for _ in range(n): x,y=q.uniform(0,1920),q.uniform(0,1080); a=q.uniform(20,130); g.fill(np.array([[x+a*math.cos(t),y+a*.6*math.sin(t)] for t in np.linspace(0,6.28,14)]),c,.10,14)
def zcard(g): # 丧尸一张
    g.fill(R(0,0,1920,1080),g.lg([(0,'#2a1420'),(.55,'#6d2630'),(1,'#a8503e')],0,0,0,1080)); grime(g,'#1a0c14',60); T(g,60,92,56,'丧尸','#ffe9c4','start'); T(g,200,88,28,'上排第一集就来，下排留给后面的血月','#ffcf9e','start',SA)
    L=(('gong','砸东西最狠，还抗打',dict(step=.9)),('hushi','见人就尖着嗓子哼',dict(step=2.2,armL=-1.5)),('pang','血厚、拳重、走得慢',dict(step=.4,armR=-1.1,armL=-.7)),('ban','一来就是一群',dict(step=4.,armR=-1.6,armL=-1.3)),('hua','比别人走得快',dict(step=1.4,armR=-2.,armL=-1.)),
       ('nai','块头大，堵路',dict(step=3.6,armR=-1.2,armL=-.8)),('jing','远处吐酸，快死了会炸',dict(step=.6,armR=-1.2,armL=-.6)),('jian','一嗓子喊来一群',dict(armR=-2.5,armL=2.5,tilt=-.12)),('zhi','四脚爬，能扑人',dict(step=.8)),('pa','半截身子，专伤你的腿',dict()))
    for i,(w,d,o) in enumerate(L):
        x,y=210+(i%5)*376,490+(i//5)*478; sh(g,x,y,88); draw(g,w,x+(10 if w=='pa' else 0),y,1.95,o); T(g,x,y+48,34,NAME[w],'#fff0d0'); T(g,x,y+82,24,d,'#ffcf9e',f=SA)
def hcard(g): # 主角加道具
    import plant as PL
    g.fill(R(0,0,1920,1080),g.lg([(0,'#d9dccb'),(1,'#b9b9a2')],0,0,0,1080)); g.fill(R(0,0,860,1080),g.lg([(0,'#cfe0da'),(1,'#a3c1bd')],0,0,0,1080)); grime(g,'#6a6a52',36)
    T(g,60,96,58,'你','#23474a','start'); T(g,136,92,28,'《七日杀》看了三千小时，一把没玩过','#23474a','start',SA); sh(g,250,960,130); draw(g,'you',240,960,3.6,dict(eyes='happy',mouth='grin',armR=-.9,armL=.35,handR='spear',spa=231))
    for y,o,n in ((520,dict(eyes='wide',mouth='yell',brow=1,sweat=1,armR=-2.2,armL=2.2),'慌了'),(940,dict(eyes='half',mouth='flat',armR=-1.2,armL=.3,handR='torch'),'看穿了')): sh(g,700,y); draw(g,'you',700,y,1.75,o); T(g,700,y+46,28,n,'#23474a',f=SA)
    T(g,920,96,58,'家当','#4a3428','start'); T(g,1060,92,28,'按游戏里有的东西来，样子自己设计','#4a3428','start',SA)
    PL.icons(g,T,SA)
if __name__=='__main__':
    for f,k in ((hcard,'主角道具'),(zcard,'丧尸')): g=Ink(1); f(g); g.render('card_',1.); os.replace('card_.png',f'图_{k}.png')
