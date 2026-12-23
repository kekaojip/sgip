# -*- coding: utf-8 -*-
"""混搭样片：三个手法库里没有的新镜头，都是两张卡拼出来的"""
import sys
from leng import *
ZZ=6.; A,B,LZ='hanq','dizi','xzlg'
@tk(0,0,1,0,'PK',PKN,[(0,0,R_(.1,1.5,.2,.1,1.42,6.4,1420),6),(0,1,R_(.1,1.5,.35,.1,1.42,6.4,1420),6)])
def _(c): # 仰拍金光 反着用：光打歪了，露出后面举镜子的徒弟
    ok=c.t>2.6; c.M(LZ,.35,ZZ,flip=False,eyes='half',mouth='talk' if 1.4<c.t<2.3 else 'none',brow=-.7,look=(5,2),armR=-2.0,eR=-1.35,armL=.35,tilt=-.05)
    c.M(A,-1.75,ZZ+1.3,eyes='open' if c.t<1.6 else 'wide',mouth='flat' if c.t<1.6 else 'o',look=(4,2),armR=-1.75,eR=-.1,handR=mirror); ray(c,560,470,1420,945,150)
@tk(1,0,2,0,'PK',PKN,[(1,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): kepu(c,'御剑飞行原理',[(.5,'F = 剑 × 灵力²'),(1.4,'v = √(F ÷ 体重)'),(2.3,'h = v × 胆子')],(3.4,'∴ 看缘分'),T(1)) # 科普页 接 露馅
@tk(2,0,2,1,'PK',PKN,[(2,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): # 白眼排排站 加数量：队尾慢慢走进来一只仙鹤
    plain(c); row(c,((B,330,1130),(A,820,1260),('jie',1300,1130)),{A:'talk' if 10.6<c.T<12.2 else 'flat'}); crane(c,1690,1130,860,T(2)+.6)
if __name__=='__main__': run(sys.modules[__name__])
