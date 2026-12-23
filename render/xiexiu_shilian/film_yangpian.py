# -*- coding: utf-8 -*-
"""样片《飞一个》27 秒，新片照着它的结构写"""
import sys
from leng import *
ZZ=6.0; A,B,D='hanq','dizi','feng'; LZ='xzlg'
def BELT(c): # 装酷特写一：只给腰带和拳头，不给脸
    LAOZU(c,armR=-.35,eR=-.9); beams(c,.85); dutch(c,-7,1.16)
def LAOZU(c,**o): c.M(LZ,0,ZZ,**dict(dict(eyes='half',mouth='none',brow=-.7,look=(3,-3),armR=-2.0,eR=-1.35,armL=.35,tilt=-.06),**o))
def HERO(c): LAOZU(c,mouth='talk' if c.t<1.1 else 'none'); beams(c,1.); dutch(c,6,1.14)
BC=[R_(-.75,.62,4.25,.03,.60,6.0,2150),R_(-.62,.62,4.35,.03,.64,6.0,2230)]; HC=[R_(.95,.30,3.35,-.02,1.28,6.0,1430),R_(.80,.30,3.50,-.02,1.32,6.0,1490)]
@tk(0,0,1,0,'PK',PKN,[(0,0,BC[0],4),(0,1,BC[1],4)])
def _(c): BELT(c)
@tk(1,0,2,0,'PK',PKN,[(1,0,HC[0],4),(1,1,HC[1],4)])
def _(c): HERO(c); flash(c,.5*math.exp(-c.t*16),(190,235,255))
@tk(2,0,3,0,'PK',PKN,[(2,0,R_(0,1.0,2.2,0,.98,6,2050),4),(2,1,R_(0,1.0,2.35,0,1.0,6,2050),4)])
def _(c): # 大字报名号，只拍身子，头不给；前面一个小后脑勺
    for i,(ch,x,y) in enumerate((('化',330,290),('神',360,760),('老',1590,290),('祖',1560,760))): slam(brush(ch,430),c,T(2)+.10+.16*i,x,y)
    im=bodyfig(LZ,1750,dict(sR=.35,eR=-1.5,sL=-.35,eL=1.5,lean=0),eyes='half',mouth='none'); put_(c,im,1750,960,1130,sw=2); fg(c,A,1500,960,1290,bl=5); jolt(c,T(2)+.10,10); jolt(c,T(2)+.58,10)
@tk(3,0,4,0,'PK',PKN,[(3,0,BC[0],4),(3,1,BC[1],4)])
def _(c): BELT(c)
@tk(4,0,5,0,'PK',PKN,[(4,0,HC[0],4),(4,1,HC[1],4)])
def _(c): HERO(c); flash(c,.5*math.exp(-c.t*16),(190,235,255))
@tk(5,0,6,0,'PK',PKN,[(5,0,BC[0],4),(5,1,BC[1],4)])
def _(c): BELT(c)
@tk(6,0,7,0,'PK',PKN,[(6,0,R_(-.30,1.45,3.0,-.55,1.38,6.2,1560),4)])
def _(c): # 打断：脸冲到镜头前喊
    u=c.t; k=1-math.exp(-u*14); LAOZU(c,mouth='none') if 0 else c.M(LZ,.95,ZZ+.5,flip=True,eyes='wide' if u>.12 else 'half',mouth='none',armR=-2.0 if u<.3 else -.4,eR=-1.35 if u<.3 else -.2,armL=.3,lean=-.10*k)
    h=1150+240*k; im=bodyfig(A,1500,dict(sR=-1.5,eR=-.7,sL=1.0,eL=.6,lean=.10),psi=9.,eyes='strain',mouth='grin' if int(u*9)%2 or u>1.7 else 'teeth',brow=1); put_(c,im,1500,520-260*(1-k),1700,sw=9 if u<1.6 else 2); speed(c,.55*min(1,u*8)*(u<1.7),n=60,r0=.80)
@tk(7,0,8,0,'PK',PKN,[(7,0,R_(-.10,.42,2.7,0,.98,6.2,1500),4),(7,1,R_(-.10,.42,2.85,0,1.0,6.2,1520),4)])
def _(c): # 从老祖两条腿中间看三个小的
    m=say(c,(7,.24,.62)); c.M(A,0,ZZ,eyes='half' if c.at(7,.70)>0 else 'open',look=(0,-5),mouth=m,brow=.5,armR=-.9 if c.at(7,.2)>0 else -.2,eR=-.9,tilt=.08); c.M(B,-.95,ZZ+.9,eyes='open',look=(3,-4),mouth='o'); c.M('jie',.95,ZZ+.9,flip=True,eyes='open',look=(3,-4),mouth='flat')
    legs_(c,LZ)
@tk(8,0,9,0,'PK',PKN,[(8,0,R_(-1.05,1.5,3.0,-1.05,1.45,6.2,1660),4)])
def _(c): bigface(c,LZ,T(8),mouth=False); flash(c,.55*math.exp(-c.t*22))
J0,J1,J2=16.75,17.15,19.0 # 起跳、出画、摔下来
@tk(9,0,10,0,'PK',PKN,[(9,0,R_(0,1.55,-1.6,0,1.75,7,1240),8)])
def _(c):
    f=c.T; hit=f-J2; wd=f>J0; look=(3,0) if not wd else (0,-6) if hit<-.25 else (3,5)
    for w,x,z in ((A,-1.75,5.9),(B,-2.65,6.7),('jie',-3.35,6.0)): c.M(w,x,z,eyes='open' if hit<0 else 'wide' if hit<.62 else 'blank',look=look,mouth='o' if J0<f<J1+.5 or 0<hit<.6 else 'flat',tilt=-.12 if wd and hit<-.25 else 0)
    if f<J0: k=ease((f-T(9))/.45); OLD(c,.9,ZZ,LZ,flip=True,eyes='half',brow=-.6,hy=15*k,armR=.9*k,armL=.9*k,lean=.16*k)
    elif f<J1+.1: v=(f-J0)/(J1-J0); OLD(c,.9,ZZ,LZ,flip=True,y=6.5*v**1.1,eyes='half',brow=-.6,armR=-2.9,armL=.3,snap=1,contact=0)
    elif hit<0: 
        v=max(0,1+hit/.22); hit>-.22 and OLD(c,.9,ZZ,LZ,y=6.5*(1-v**1.6)+.1,rot=1.2,eyes='strain',armR=-2.4,armL=-2.2,snap=1,contact=0)
    else: b=.35*math.exp(-hit*9)*abs(math.sin(hit*16)); OLD(c,.9,ZZ,LZ,rot=1.36,y=.12+b,eyes='closed',armR=-2.7,armL=-2.4,snap=1,contact=0)
    c.F(lambda F,J:([puff(F,J,.9,ZZ-.1,(f-J0)/.8,d,8,1.1,3) for d in(-1,1)],[puff(F,J,.9+.4*d,ZZ-.15,hit/1.0,d,12,1.9,7) for d in(-1,1)],J0<f<J0+.5 and [F.rib([J(.9+x,.2+h,ZZ)[0] for h in np.linspace(0,5.5*min(1,(f-J0)*5),6)],J(0,1,ZZ)[1]*.03,(255,250,235),.7*(1-(f-J0)*2),False,ta=.6,tb=.2) for x in(-.4,-.15,.2,.45)])); jolt(c,J2,26)
    fz=J2+.62
    if f>fz: # 黑白定格，盖章
        bw(c); seal(c,fz+.12,'飞升失败')
@tk(10,0,11,0,'PK',PKN,[(10,0,R_(0,1.55,-1.6,0,1.75,7,1240),8)])
def _(c): # 全员白眼，站一排，背景只剩一块渐变
    plain(c); row(c,((B,390,1180),(A,960,1280),('jie',1530,1150)),{A:'talk' if T(10)+1.3<c.T<T(10)+2.35 else 'o' if c.T<T(10)+1.3 else 'flat',B:'o'})
@tk(11,0,11,1,'PK',PKN,[(11,0,R_(-.35,1.25,1.9,-.15,.62,6,1560),5),(11,1,R_(-.35,1.35,1.3,-.15,.80,6,1500),5)])
def _(c): # 趴着，慢慢举起一根手
    f=c.T; k=ease((f-T(11)-.55)/.5); OLD(c,.9,ZZ,LZ,rot=1.36,y=.12,eyes='closed' if f<T(11)+.8 else 'half',mouth='talk' if T(11)+1.2<f<T(11)+2.7 else 'none',armR=-2.7+1.15*k,armL=-2.4,snap=1,contact=0)
if __name__=='__main__': run(sys.modules[__name__])
