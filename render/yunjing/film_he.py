# -*- coding: utf-8 -*-
"""画风三级跳加借壳：一，仙鹤破案，每说一句它就更写实一档；二，飞舟和飞粥。29 秒"""
import sys
from leng import *
ZZ=6.; A,B,D='hanq','dizi','jie'
def table(c): # 供桌
    q=_he_t(); c.w.bill(tex('gongzhuo',lambda:q),-1.35,6.5,1.9,1.33,c.cam,y=0,fl=1,L=(1.,0),out=c.out)
def _he_t():
    from leng import _svg
    b='<path d="M30 150H570V186H30Z" fill="#8a4a2c"/><path d="M30 150L70 118H530L570 150Z" fill="#b56a3e"/><path d="M56 186H96V410H56ZM504 186H544V410H504Z" fill="#74391f"/><path d="M96 186H504V240Q300 270 96 240Z" fill="#c33a2c"/><path d="M96 232Q300 262 504 232V246Q300 276 96 246Z" fill="#e6b24a"/><path d="M170 118H430L410 140H190Z" fill="#dfe6ea"/>'+''.join(f'<g transform="translate({x} {y}) scale(.72)"><path d="M-62 30C-70 -20 -20 -52 0 -52S70 -20 62 30Q0 54 -62 30Z" fill="#fff6e6"/><path d="M0 -50q-6 26 -26 40M0 -50q0 30 0 46M0 -50q6 26 26 40" stroke="#d2b07c" stroke-width="6" fill="none"/></g>' for x,y in ((230,96),(370,96)))+'<path d="M262 118h76l-8 10h-60Z" fill="#b8c2c8"/>'
    q=_svg('gz',600,420,b).copy(); a=q[...,3:]; q[...,:3]=np.where(a>0,q[...,:3]/np.maximum(a,1)*255,0); return np.clip(q,0,255).astype(np.uint8)
@tk(0,0,1,0,'PK',PKN,[(0,0,R_(-.35,1.5,1.4,-.35,1.22,6,1380),5)])
def _(c):
    table(c); c.M(A,.05,ZZ,flip=True,eyes='wide',mouth=say(c,(0,.12,.85)),brow=.6,armR=-1.4,eR=-.1); c.M(B,.95,6.4,flip=True,eyes='open',mouth='o',look=(2,0)); c.M(D,1.75,6.7,flip=True,eyes='open',mouth='flat',look=(2,0))
@tk(1,0,2,0,'PK',PKN,[(1,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): dim(c,.80,4); crane(c,960,1240,1080,T(1)-9); flash(c,.35*math.exp(-c.t*16)) # 第一档：圆滚滚
@tk(2,0,3,0,'PK',PKN,[(2,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): dim(c,.45); crane2(c,T(2)); flash(c,.5*math.exp(-c.t*18)) # 第二档
@tk(3,0,4,0,'PK',PKN,[(3,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): dim(c,.26,12); crane3(c,T(3)); flash(c,.7*math.exp(-c.t*18)) # 第三档：真的
@tk(4,0,5,0,'PK',PKN,[(4,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): # 小人还是小人，旁边那只还是真的
    plain(c); row(c,((B,1480,1010),(A,1180,1130),(D,1760,1000)),{A:'talk' if T(4)+1.<c.T<T(4)+2.4 else 'flat'})
    if 'he3s' not in _big: import zhenhe; q=zhenhe.make(); _big['he3s']=cv2.warpAffine(q,np.float32([[-.74,0,800],[0,.74,300]]),(1920,1080),flags=cv2.INTER_AREA)
    c.post(lambda V:ov(V,_big['he3s'],0,0))
# ---- 第二条：同音实物。嘴上说飞舟，来的是飞粥，谁也不解释 ----
LZ='xzlg'
@tk(5,0,6,0,'PK',PKN,[(5,0,R_(1.0,.55,2.9,.1,1.38,6,1400),4)])
def _(c): c.M(LZ,.35,ZZ,eyes='half',brow=-.6,mouth=say(c,(5,.10,.80)),look=(3,-3),armR=-2.0,eR=-1.35,armL=.3); c.M(A,-1.25,6.3,eyes='open',mouth='smile',look=(3,-2)); c.M(B,-2.05,6.5,eyes='open',mouth='o',look=(3,-2)); beams(c,.7)
@tk(6,0,7,0,'PK',PKN,[(6,0,R_(0,1.2,-1.,.1,3.1,7,1150),8)])
def _(c): # 天边金光里飞来一个影子，看着真像船
    u=c.t; k=ease(u/2.4); halo_(c,1300-240*k,420,min(1,u*2.5)); porridge(c,1300-240*k,430+16*math.sin(u*3),.10+.17*k**2,oar=u*7,steam=0,sil=.97)
@tk(7,0,8,0,'PK',PKN,[(7,0,R_(0,1.5,.2,0,1.6,6.4,1300),6)])
def _(c): # 落地。静。
    u=c.t; k=min(1,u/.22); y=520-900*(1-k)**2+18*math.exp(-u*7)*math.sin(u*40); porridge(c,960,y,1.0,oar=0,steam=min(1,u*2),shade=k); jolt(c,T(7)+.2,16)
@tk(8,0,9,0,'PK',PKN,[(8,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): plain(c); row(c,((B,600,1060),(A,960,1150),(D,1330,1040)),{})
@tk(9,0,10,0,'PK',PKN,[(9,0,R_(0,1.5,.2,0,1.6,6.4,1300),6)])
def _(c): talk=T(9)+.25<c.T<T(9)+1.4; porridge(c,960,545,.98,((LZ,0,318,dict(eyes='half',mouth='talk' if talk and int(c.T*9)%2 else 'flat')),),shade=1.,steam=.6)
@tk(10,0,10,1,'PK',PKN,[(10,0,R_(0,5.2,-3,0,5.7,8,1180),9),(10,1,R_(.5,5.3,-3,.6,5.8,8,1180),9)])
def _(c): # 还是上去了
    u=c.t; t2=T(10)+1.5<c.T<T(10)+2.7; W=dict(eyes='blank',mouth='flat'); porridge(c,930+26*math.sin(u*1.3),600+20*math.sin(u*2.6),.92,((B,-265,288,W),(D,265,288,W),(LZ,15,336,dict(eyes='half',mouth='flat')),(A,-120,292,dict(eyes='blank',mouth='o' if t2 and int(c.T*8)%2 else 'flat'))),rot=round(2.2*math.sin(u*1.9),1),oar=u*5.5,steam=.55); speed(c,.35)
from leng import _big,_svg
if __name__=='__main__': run(sys.modules[__name__])
