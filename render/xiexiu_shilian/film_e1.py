# -*- coding: utf-8 -*-
"""第二段：偷瞄 → 问向之礼 → 要不起 →（接旧片：悟道、惨败、广告）→ 唰地坐回 → 装会 → 原理页"""
from eh import *
from leng import kepu
import shouji as SJ
# 0 偷瞄旁边
@tk(0,0,1,0,'KSG',KG,[(0,0,R_(.95,2.80,4.4,1.05,2.74,8,1500),6)])
def _(c): u=c.at(0); s=es((u-.35)/.2); c.M('ni',1.0,8.35,y=1.70,snap=1,contact=0,nosh=1,eyes=ey(u,'half' if u>.3 else 'open',.22),mouth='flat',look=(5.5*s,0),lean=.06*s,armL=.5,eL=-.8,armR=-.5,eR=.8,blink=0); zm(c,1+.05*es(u/1.2),1000,470)
# 1 连人带椅滑过去（旧片的椅子动画，词换了）
for _m,_b,_a,_k,_f in [r for r in REC if r[0]=='film_d1' and r[1]==1]: tk(*_a,**_k)(_f)
KFX=[(2,0,R_(2.60,2.40,6.05,2.66,2.22,7.55,1700),3)]
def er(c,u,**o): c.M('ni',1.66,8.0,**dict(dict(y=1.64,snap=1,contact=0,nosh=1,chair=True,zheng=14,eyes=ey(u,'open',.95),mouth='flat',look=(5,2),lean=.02,armL=.5,eL=-.5,armR=-.5,eR=.5,size=1.04,blink=0),**o))
# 2 手机：要不起
@tk(2,0,3,0,'KSF',KF,[(2,0,R_(2.62,2.36,5.75,2.66,2.20,7.55,1750),3)])
def _(c): u=c.at(2); er(c,.3); lao(c,u+.2); sj(c,max(0,math.exp(-max(0,u-.12)*12)) if u>.12 else 0); zm(c,1+.06*es(u/1.2),960,560); jolt(c,T(2)+.12,8)
# 3 你在干嘛
@tk(3,0,4,0,'KSF',KF,[(3,0,R_(1.75,2.72,5.3,1.86,2.66,7.9,1600),5)])
def _(c): u=c.at(3); on=.15<u<1.05; lao(c,u); er(c,u+.4,mouth='talk' if on else 'flat',open=say(c),lean=.05+.10*es(u/.3),eyes='open'); sj(c,0)
# 4 唰地坐回去，显示器是屏保
@tk(4,0,5,0,'KJB',KJB,[(4,0,R_(.42,4.02,.62,.42,1.30,8,1010),9)])
def _(c): jie('film_d1',7,c,c.at(4)); jolt(c,T(4)+.24,10); flash(c,.8*cl(1-c.at(4)/.12))
# 5 目光扫过去，一排全闭着眼
@fei(5,'KJB',KJB,lambda u:R_(-3.4+6.6*ease(u/1.15),2.35,4.0,-3.7+7.2*ease(u/1.15),1.05,8.4,1250),5,mo=.4)
def _(c): quanchang(c)
# 6 那我就放心了
@tk(6,0,7,0,'KSR',KSL,[(6,0,R_(1.0,2.76,5.3,1.04,2.72,8,1480),6)])
def _(c): u=c.at(6); on=.2<u<2.2; k=es((u-1.2)/.4); ni_(c,u,eyes=ey(u,'open',.7) if u<1.45 else 'happy',mouth='talk' if on else 'smile',open=say(c),y=1.70+.03*math.sin(u*5)*(1-k)-.04*k,look=(-2,1),lean=-.04*k,armL=.6,armR=-.6); zm(c,1+.12*es(u/2.6),975,470); u>1.6 and shine(c,960,430,420,280,T(6)+1.6)
# 7 第一题的答案，就是这一页
@tk(7,0,8,0,'PK',setsyr.PKN,[(7,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): u=c.at(7); kepu(c,'御剑飞行原理',[(.5,'F = 剑 × 灵力²'),(1.5,'v = √(F ÷ 体重)'),(2.5,'h = v × 胆子')],(3.9,'∴ 看缘分'),T(7),'御剑'); zm(c,1+.10*es((u-3.9)/.5),1250,640); flash(c,.6*cl(1-u/.12))
@tk(8,0,8,1,'PK',setsyr.PKN,[(8,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): plain(c)
if __name__=='__main__': run_(sys.modules[__name__])
