# -*- coding: utf-8 -*-
"""四种梗的机关，各演一个：半句话陷阱、同音埋雷、神秘东西一看就漏底、背景早就在了。34 秒"""
import sys
from leng import *
ZZ=6.; A,B,D,LZ='hanq','dizi','jie','xzlg'
# ---- 一 半句话陷阱：全用渡劫的口气铺，停住，观众自己补「天劫」 ----
@tk(0,0,1,0,'PK',PKN,[(0,0,R_(.9,.35,3.0,0,1.3,6,1330),4),(0,1,R_(.75,.35,3.2,0,1.33,6,1380),4)])
def _(c): c.M(LZ,0,ZZ,eyes='half',mouth='talk' if .5<c.t<2.4 else 'none',brow=-.7,look=(3,-3),armR=-.3,armL=.3,tilt=-.05); storm(c,(.15,1.5)); jolt(c,.15,12); jolt(c,1.5,9)
@tk(1,0,2,0,'PK',PKN,[(1,0,R_(0,1.5,1.6,0,1.35,6,1500),5),(1,1,R_(0,1.5,1.9,0,1.35,6,1500),5)])
def _(c):
    for w,x,z in ((B,-1.05,6.3),(A,0,6.),(D,1.05,6.3)): c.M(w,x,z,eyes='wide',mouth='frown',look=(0,-5),brow=.8,sweat=1,armR=-.6,eR=-.8,tilt=.03*math.sin(c.T*30))
    storm(c,(T(1)+1.2,)); jolt(c,T(1)+1.2,8)
@tk(2,0,3,0,'PK',PKN,[(2,0,R_(-1.05,1.5,3.0,-1.05,1.45,6.2,1660),4)])
def _(c): bigface(c,LZ,T(2),mouth=False); storm(c,(T(2),),.5) # 字幕停在半句，空一秒
@tk(3,0,4,0,'PK',PKN,[(3,0,R_(-.2,1.5,2.4,-.1,1.42,6,1500),4)])
def _(c): c.M(LZ,.0,ZZ,flip=True,eyes='half',mouth='talk' if .15<c.t<1. else 'none',armR=-.2,armL=.15,snap=1) # 天一下子晴了，口气平得像报菜名
@tk(4,0,5,0,'PK',PKN,[(4,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c):
    k=ease((c.t-.75)/.3); plain(c)
    for w,x,h in ((B,390,1150),(D,1530,1120)): put_(c,bodyfig(w,h,dict(sR=.12,eR=-.12,sL=.12,eL=-.1),lt=LTW,eyes='blank',mouth='flat'),h,x,1500)
    q=round(k*5)/5; put_(c,bodyfig(A,1260,dict(sR=.12-2.95*q,eR=-.12-.1*q,sL=.12,eL=-.1),lt=LTW,eyes='blank',mouth='o' if c.t>1.15 else 'flat'),1260,960,1500)
# ---- 二 同音埋雷：灵石 / 零食 ----
@tk(5,0,6,0,'PK',PKN,[(5,0,R_(-.2,1.45,1.6,0,1.25,6,1420),5)])
def _(c): c.M(A,-.75,ZZ,eyes='open',mouth=say(c,(5,.05,.75)),look=(3,0),brow=.2,armR=-1.35,eR=-.2,handR=sack); c.M(LZ,.95,ZZ,flip=True,eyes='half',mouth='none',look=(3,0),armR=-.2)
@tk(6,0,7,0,'PK',PKN,[(6,0,R_(.95,.45,3.4,.05,1.3,6,1430),4)])
def _(c): c.M(LZ,0,ZZ,eyes='half',brow=-.7,mouth='talk' if .4<c.t<1.4 else 'none',look=(3,-2),armR=-2.0,eR=-1.3,armL=.35); beams(c,.95); dutch(c,6,1.14)
@tk(7,0,8,0,'PK',PKN,[(7,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): halo_(c,960,560,min(1,c.t*3)*(1-.75*ease((c.t-1.15)/.4))); snacks(c,(c.t-.95)/.35)
@tk(8,0,9,0,'PK',PKN,[(8,0,R_(0,1.45,1.7,.1,1.28,6,1480),5)])
def _(c): c.M(A,-.85,ZZ,eyes='happy',mouth='smile',look=(3,0),armR=-.3); c.M(LZ,.85,ZZ,flip=True,eyes='half',mouth='talk' if .1<c.t<1.9 else 'none',look=(2,1),armR=-2.05+.12*math.sin(c.T*11),eR=-1.35,armL=.2)
# ---- 三 神秘东西一看就漏底：推了三百年的门 ----
@tk(9,0,10,0,'PK',PKN,[(9,0,R_(.2,1.7,-.9,0,1.9,7,1180),7),(9,1,R_(.2,1.7,-.6,0,1.9,7,1180),7)])
def _(c):
    gate(c); s=.03*math.sin(c.T*17)
    for i,(w,x) in enumerate(((B,-1.35),(A,-.45),(D,.5))): c.M(w,x,6.9,rear=True,faceExtra=NF,armR=-1.75+s,armL=-1.6-s,lean=.10,hy=4+2*math.sin(c.T*8+i))
    c.M(LZ,2.35,6.2,flip=True,eyes='half',brow=-.6,mouth='talk' if .4<c.t<2.3 else 'none',armR=-2.0,eR=-1.35)
@tk(10,0,11,0,'PK',PKN,[(10,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): tablet(c,'拉',max(0,min(1,(c.t-.55)/.95)))
@tk(11,0,12,0,'PK',PKN,[(11,0,R_(.2,1.7,-.9,0,1.9,7,1180),7)])
def _(c): # 谁也不说话
    gate(c); k=c.t>1.5
    for i,(w,x) in enumerate(((B,-1.35),(A,-.45),(D,.5))): c.M(w,x,6.9,flip=False,eyes='blank',mouth='flat',look=(4,0),armR=-.1,armL=.1,tilt=0)
    c.M(LZ,2.35,6.2,flip=not k,eyes='half',mouth='none',look=(0,-5) if k else (3,0),armR=-.2,armL=.2)
# ---- 四 背景早就在了：山睁眼 ----
def FOUR(c,late):
    f=c.T
    for w,x,z in ((B,-1.5,6.3),(A,-.6,6.),(D,.3,6.3)): c.M(w,x,z,eyes='open' if not late else 'wide',mouth=('talk' if w==A and T(12)+.3<f<T(12)+2.0 else 'flat') if not late else 'o',look=((3,0) if f<T(12)+1. else (-3,-2)) if not late else (3,-5),armR=-.3,tilt=0 if not late else -.12,snap=1)
@tk(12,0,13,0,'PK',PKN,[(12,0,R_(0,1.55,-1.6,0,1.75,7,1240),8)])
def _(c): FOUR(c,False)
@tk(13,0,13,1,'PK',PKN,[(13,0,R_(0,1.55,-1.6,0,1.75,7,1240),8)])
def _(c): FOUR(c,c.t>1.35); wake(c,MX,MY,MS,(c.t-.75)/.45,look=(-1.2,1.1)); jolt(c,T(13)+.75,7)
MX,MY,MS=1396,478,.98
if __name__=='__main__': run(sys.modules[__name__])
