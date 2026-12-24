# -*- coding: utf-8 -*-
"""《飞一个》运镜版：同一个梗，用真三维镜头重拍"""
import sys,os
from leng import *
from yunjing import *
import film_yangpian as Y
kit.SH.clear(); T=kit.T
from film_yangpian import LAOZU,A,B,LZ,ZZ
G1=1.0
# 0 从天上俯冲到腰带
def _r0(d): return [(0,-7.5,7.5,-13,1.5,3.5,14,1050),(.9*d/3,-6.5,6.0,-9.5,1.2,2.6,12,1050),(1.9*d/3,-3.2,1.7,-.6,.2,1.1,7,1250),(2.5*d/3,-1.0,.62,3.9,.03,.62,6,1950),(d,-.62,.62,4.35,.03,.64,6,2230)]
@fei(0,'PK',PKN,_r0(3.0))
def _(c): LAOZU(c,armR=-.35,eR=-.9); beams(c,.85*ease((c.t-1.9)/.6)); c.t>2.0 and dutch(c,-7*ease((c.t-2.0)/.6),1+.16*ease((c.t-2.0)/.6))
HR=lambda a0,a1,d:rao(0,1.30,6,(2.7,2.5),a0,a1,.34,.30,1430,1500,d,shua)
def hero(c): LAOZU(c,mouth='talk' if c.t<1.1 else 'none'); beams(c,1.)
@fei(1,'PK',PKN,HR(-62,24,2.2))
def _(c): hero(c)
@fei(2,'PK',PKN,[(0,0,1.0,2.2,0,.98,6,2050),(1.4,0,1.0,2.45,0,1.0,6,2050)])
def _(c):
    for i,(ch,x,y) in enumerate((('化',330,330),('神',360,740),('老',1590,330),('祖',1560,740))): slam(brush(ch,400),c,T(2)+.08+.14*i,x,y)
    im=bodyfig(LZ,1750,dict(sR=.35,eR=-1.5,sL=-.35,eL=1.5,lean=0),eyes='half',mouth='none'); put_(c,im,1750,960,1130,sw=2); fg(c,A,1500,960,1290,bl=5); jolt(c,T(2)+.08,10); jolt(c,T(2)+.50,14)
BL=lambda d:[(0,2.4,.62,3.6,.4,.60,6,1700),(.18,-.35,.62,4.15,.03,.60,6,2080),(d,-.62,.62,4.35,.03,.64,6,2230)]
@fei(3,'PK',PKN,BL(.72))
def _(c): LAOZU(c,armR=-.35,eR=-.9); beams(c,.85); dutch(c,-7,1.16)
@fei(4,'PK',PKN,HR(-75,20,.8))
def _(c): hero(c)
@fei(5,'PK',PKN,BL(.44))
def _(c): LAOZU(c,armR=-.35,eR=-.9); beams(c,.85); dutch(c,-7,1.16)
@fei(6,'PK',PKN,[(0,-.30,1.45,3.9,-.55,1.38,6.2,1560),(.16,-.30,1.45,2.85,-.55,1.38,6.2,1560),(1.6,-.30,1.45,3.05,-.55,1.38,6.2,1560)])
def _(c):
    u=c.t; k=1-math.exp(-u*14); c.M(LZ,.95,ZZ+.5,flip=True,eyes='wide' if u>.12 else 'half',mouth='none',armR=-2.0 if u<.3 else -.4,eR=-1.35 if u<.3 else -.2,armL=.3,lean=-.10*k)
    im=bodyfig(A,1500,dict(sR=-1.5,eR=-.7,sL=1.0,eL=.6,lean=.10),psi=9.,eyes='strain',mouth='grin' if int(u*9)%2 or u>1.4 else 'teeth',brow=1); put_(c,im,1500,520-260*(1-k),1700,sw=9); speed(c,.55*min(1,u*8)*(u<1.4),n=60,r0=.80)
# 7 希区柯克变焦：他整个人愣住，山往后退
@fei(7,'PK',PKN,xiqu(0,1.34,6,6.6,1.55,5200,1.15,mode=lambda k:ease(k)))
def _(c): LAOZU(c,eyes='wide',brow=1,armR=-.35,eR=-.3,armL=.3,look=(0,0),tilt=0,mouth='o' if c.t>.75 else 'none',blink=1.4)
# 8 从他腿中间穿过去
@fei(8,'PK',PKN,[(0,-.10,.42,1.5,0,.95,6.2,1500),(.9,-.10,.42,2.35,0,.98,6.2,1500),(1.5,-.05,.62,3.6,0,1.12,6.2,1500),(2.6,0,.95,3.95,0,1.20,6.2,1500)],mo=.4)
def _(c):
    m='talk' if 1.0<c.t<2.0 else 'flat'; c.M(A,0,ZZ,eyes='half' if c.t>2.05 else 'open',look=(0,-5),mouth=m,brow=.5,armR=-.9 if c.t>1. else -.2,eR=-.9,tilt=.08); c.M(B,-.95,ZZ+.9,eyes='open',look=(3,-4),mouth='o'); c.M('jie',.95,ZZ+.9,flip=True,eyes='open',look=(3,-4),mouth='flat')
    ('lg',LZ) in Y.leng._big if hasattr(Y,'leng') else 0
    z=1+3.2*max(0,(c.t-.55)/.85)**2.2
    if c.t<1.5: legsz(c,LZ,z)
import leng as _L
def legsz(c,who,z):
    if ('lg',who) not in _L._big: o=c.post; c.post=lambda f:None; _L.legs_(c,who); c.post=o
    im=_L._big[('lg',who)]
    c.post(lambda V:ov(V,cv2.warpAffine(im,np.float32([[z,0,960-z*960],[0,z,470-z*470]]),(1920,1080),flags=cv2.INTER_LINEAR) if z>1.002 else im,0,0))
# 9 精细大脸，钻进瞳孔
@fei(9,'PK',PKN,[(0,-1.05,1.5,3.0,-1.05,1.45,6.2,1660),(1.3,-1.05,1.5,3.0,-1.05,1.45,6.2,1660)])
def _(c): bigface(c,LZ,T(9),mouth=False); flash(c,.55*math.exp(-c.t*22)); z=1+.035*c.t; tongkong(c,(c.t-.86)/.44,960+254*z,560+6*z)
# 10 从瞳孔里出来，镜头追着他上天，追丢了，再追着他摔下来
J0,J1,F0,I=.95,1.75,3.10,3.86
def yy(f):
    if f<J0: return 0.
    if f<J1+.4: return 24*((f-J0)/(J1-J0))**1.7
    if f<F0: return 90.
    return .12+34*(1-min(1,(f-F0)/(I-F0))**1.3)
@fei(10,'PK',PKN,[(0,0,1.55,-1.6,0,1.75,7,1240),(.95,0,1.50,-1.3,.05,1.75,7,1240),(1.12,.05,1.7,-1.2,.35,3.0,6.6,1240),(1.55,.5,7.0,-.6,.9,12.0,6.3,1180),(1.95,.7,11.5,-.4,.9,18.5,6.2,1150),(3.40,.75,12.3,-.4,.9,18.8,6.2,1150),(3.50,.75,12.3,-.4,.9,17.8,6.2,1150),(3.60,.75,12.2,-.4,.9,13.8,6.1,1150),(3.72,.75,11.2,-.2,.9,7.4,6.,1150),(3.86,.8,9.0,.6,.9,.4,6,1200),(4.2,.8,8.6,.8,.9,.2,6,1230)],mo=.6)
def _(c):
    f=c.t; three(c,f-I,f); y=yy(f)
    if f<J0: k=ease(f/.5); OLD(c,.9,ZZ,LZ,flip=True,eyes='half',brow=-.6,hy=15*k,armR=.9*k,armL=.9*k,lean=.16*k)
    elif f<J1+.4: OLD(c,.9,ZZ,LZ,flip=True,y=y,eyes='half',brow=-.6,armR=-2.9,armL=.3,snap=1,contact=0)
    elif F0<f<I: OLD(c,.9,ZZ,LZ,y=y,rot=1.2+f*3,eyes='strain',armR=-2.4,armL=-2.2,snap=1,contact=0)
    elif f>=I: OLD(c,.9,ZZ,LZ,rot=1.36,y=.12,eyes='closed',armR=-2.7,armL=-2.4,snap=1,contact=0)
    c.F(lambda F,J:([puff(F,J,.9,ZZ-.1,(f-J0)/.8,d,8,1.1,3) for d in(-1,1)],[puff(F,J,.9+.4*d,ZZ-.15,(f-I)/1.0,d,12,1.9,7) for d in(-1,1)])); jolt(c,T(10)+I,30); kai(c,f/.34,1080,640)
def three(c,hit,f):
    for w,x,z in ((A,-1.75,5.9),(B,-2.65,6.7),('jie',-3.35,6.0)): c.M(w,x,z,eyes='open' if hit<0 else 'wide',look=(3,0) if f<J0 else (0,-6) if hit<-.2 else (3,5),mouth='o' if f>J0 else 'flat',tilt=-.12 if J0<f and hit<-.2 else 0,blink=0)
# 11 摔地上那一刻，时间停住，镜头绕过去
@fei(11,'PK',PKN,rao(.75,.62,6,(3.2,5.2),66,-12,.55,1.35,1330,1330,1.7,shua),mo=.4)
def _(c):
    q=.09+.03*c.t; three(c,q,I+q); OLD(c,.9,ZZ,LZ,rot=1.36,y=.30,eyes='strain',armR=-2.7,armL=-2.4,snap=1,contact=0)
    c.F(lambda F,J:[puff(F,J,.9+.4*d,ZZ-.15,q+.10,d,16,2.3,7) for d in(-1,1)]); jolt(c,T(11),16)
    if c.t>1.55: bw(c); seal(c,T(11)+1.68,'飞升失败',1330,330)
@fei(12,'PK',PKN,[(0,0,1.55,-1.6,0,1.75,7,1240),(2.4,0,1.55,-1.6,0,1.75,7,1240)])
def _(c): plain(c); f=c.t; row(c,((B,390,1180),(A,960,1280),('jie',1530,1150)),{A:'talk' if 1.1<f<2.0 else 'o' if f<1.1 else 'flat',B:'o'})
# 13 越拉越远，只剩他一个小点
@fei(13,'PK',PKN,[(0,.15,.62,3.6,.75,.35,6,1560),(1.7,.05,.85,3.0,.75,.55,6,1500),(2.5,-1.2,3.2,-1.5,.6,1.0,6.5,1300),(3.9,-6.5,8.5,-13,1.2,2.6,10,1080)])
def _(c): f=c.t; k=ease((f-.45)/.5); OLD(c,.9,ZZ,LZ,rot=1.36,y=.12,eyes='closed' if f<.7 else 'half',mouth='talk' if .95<f<1.9 else 'none',armR=-2.7+1.15*k,armL=-2.4,snap=1,contact=0)
if __name__=='__main__': run(sys.modules[__name__])
