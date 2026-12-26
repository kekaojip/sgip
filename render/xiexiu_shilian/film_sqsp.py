# -*- coding: utf-8 -*-
"""签死契，16 秒无声试片。人物不开口"""
from film_lfy3t import *
kit.SH[:]=[]
PX,PY,PZ=.98,1.165,6.92 # 红纸中心
def zi(c,col,i,a=1.): # 纸上现写的字：col 第几列名字，i 第几个字
    ch=(('张袖儿','厉飞雨','韩立')[col])[i]; x=PX+(312-col*115-280)/560*1.225; y=PY+(320-(134+i*150))/640*1.40
    if a>0: svb(c,'zi'+ch,f'<text x="60" y="97" font-size="104" text-anchor="middle" font-family="Noto Serif CJK SC" font-weight="900" fill="#140c0e">{ch}</text>',120,120,x,y-.1312,PZ,.2625)
def xie(t,T0,n,p=.80): # 一个字一个字写：返回第几个字、写到几成、抬笔高低
    q=(t-T0)/p; i=int(max(0,min(n-1,math.floor(q)))); return i,min(1,max(0,q-i)),q
def bei_(c,lao=True): # 两边站着的人
    for i,(x,z) in enumerate(((-4.3,9.0),(-3.5,8.8),(-5.3,8.6),(-6.0,9.2),(-1.7,9.2))): c.M(('dz1','dz2')[i%2],x,z,eyes='open',mouth='frown',look=(5,0),brow=.4)
    if lao:
        for i,(x,z) in enumerate(((2.75,9.0),(3.45,8.6),(4.15,9.1),(4.85,8.5),(5.4,9.0))): c.M(('lang','lang2')[i%2],x,z,flip=True,eyes='half',mouth='smile' if i%2 else 'flat',armR=-.5,eR=-1.5,armL=.5,eL=1.4)
        c.M('jtl',3.10,7.55,flip=True,eyes='half',mouth='smile',armR=-.4,eR=-1.6,armL=.4,eL=1.6); c.M('jgs',2.42,7.05,flip=True,size=.66,eyes='half',mouth='smile',armR=-.4,eR=-1.6,armL=.4,eL=1.6)
@tk(0,0,0,1,'SQ1',SQ1L,[(0,0,R_(-4.10,1.08,2.35,-4.15,1.14,6.2,1250),4),(0,.42,R_(-4.05,1.08,2.45,-4.05,1.14,6.2,1250),4),(0,1,R_(-2.35,1.08,2.05,-2.30,1.16,6.4,1130),4)],every=.24)
def _(c): # 拍拍韩立的肩，自己走进去，从袖儿面前过
    t=c.t; bei_(c); p=sm_(.7,1.1,t)*(1-sm_(2.0,2.4,t)); d=.10*max(0,math.sin((t-1.1)*7.2))*(1.1<t<1.98); g=t>2.3; u=sm_(2.4,5.3,t); x=-4.45+3.65*u
    HL(c,-5.52,6.30,eyes='open' if t<2.2 else 'wide' if t<3.0 else 'open',look=(6,-1),mouth='flat' if t<2.8 else 'frown',tilt=.03*p,lean=.02+.03*d*8*(t<2),armR=-.2-.9*sm_(2.7,3.2,t),eR=-.4,armL=.2,eL=-.4,brow=.4*(t>2.6))
    c.M('xiub',-2.62,5.92,flip=x<-2.7,eyes='open' if x<-3.4 else 'wide' if t<4.6 else 'open',mouth='frown',look=(3,-1),armR=-.95-.5*sm_(4.3,4.8,t),eR=-1.35,armL=.5,eL=-1.1,brow=.7)
    LF(c,x,6.10+.18*u,flip=not g and t>.45,eyes='open',look=(5,0) if t<.45 else (3,1),mouth='flat' if t<.9 else 'smile' if t<2.3 else 'flat',faceExtra=mei('ping'),armR=-.25-(1.22-d)*p,eR=-.35+.20*p,fR='palm' if p>.5 else 'open',armL=.2,eL=-.4,tilt=.04*p)
@tk(1,0,1,1,'SQ1',SQ1L,[(1,0,R_(.05,1.12,2.75,.30,1.16,6.9,1330),4),(1,.58,R_(.05,1.12,2.95,.28,1.16,6.9,1330),4),(1,1,R_(-1.05,1.08,2.35,-1.10,1.16,6.6,1230),4)],every=.24)
def _(c): # 写下自己的名字，转身站到袖儿跟前
    t=c.t; bei_(c); i,k,q=xie(t,.55,3); W=0<=q<3.05; [zi(c,1,j) for j in range(3) if q>j+.62]; e=sm_(.1,.5,t)*(1-sm_(3.0,3.35,t)); y=i+sm_(.75,1.,k)*(i<2); g=t>3.35; u=sm_(3.45,4.75,t); x=-.19-1.43*u
    c.M('xiub',-2.62,5.92,eyes='open' if t<4.6 else 'open',mouth='frown' if t<5.0 else 'flat',look=(5,-1),armR=-1.25+.3*sm_(4.7,5.2,t),eR=-1.35,armL=.5,eL=-1.1,brow=.7)
    LF(c,x,6.28,flip=g,eyes='open',mouth='flat' if t<3.2 else 'smile',look=(4,-2+2.*i) if t<3. else (3,1),faceExtra=mei('ping'),armR=(-.25-(2.20-.27*y+.07*math.sin(t*19)*W*(k<.7))*e)*(1-0*u)-.70*sm_(4.6,5.1,t),eR=-.30*(1-e)-.06*e-.25*sm_(4.6,5.1,t),fR='open',handR=n_(bi,'bi') if t<3.2 else None,armL=.25,eL=-.5,lean=.05*e)
@tk(2,0,2,1,'SQ2',SQ2L,[(2,0,R_(-.75,1.04,1.72,-.35,1.26,6.8,1050),4),(2,1,R_(-.40,1.04,1.95,.02,1.24,6.8,1130),4)],every=.24)
def _(c): # 韩立从后面走过来，也拿起笔；厉飞雨回头愣住，笑了
    t=c.t; bei_(c); u=sm_(0,2.3,t); xx,zz=-3.9+3.40*u,7.45-1.15*sm_(1.1,2.3,t); i,k,q=xie(t,2.95,2,.85); W=0<=q<2.05; [zi(c,2,j) for j in range(2) if q>j+.62]; e=sm_(2.45,2.85,t)*(1-sm_(4.75,5.1,t)); y=i+sm_(.75,1.,k)*(i<1); b=t>1.75
    HL(c,xx,zz,flip=t>5.12,eyes='open' if t<5.4 else 'happy',mouth='flat' if t<4.8 else 'smile',look=(4,-1) if t<5.12 else (3,0),armR=-.25-(2.20-.27*y+.07*math.sin(t*19)*W*(k<.7))*e,eR=-.30*(1-e)-.06*e,handR=n_(bi,'bi') if e>.08 else None,armL=.25,eL=-.5,lean=.04*e)
    c.M('xiub',-2.62,5.92,eyes='open' if t<4.4 else 'happy',mouth='flat' if t<3.9 else 'smile',look=(3,0) if not b else (6,-1),armR=-.95,eR=-1.35,armL=.4,eL=-.9,brow=.5*(1-sm_(3.6,4.,t)))
    LF(c,-1.62,6.28,flip=not b,eyes='open' if t<1.95 else 'wide' if t<3.7 else 'open' if t<4.5 else 'happy',mouth='smile' if t<1.75 or t>3.9 else 'flat',faceExtra=mei('ping') if t<1.95 or t>3.7 else mei('jing'),look=(3,1) if not b else (6,-1),armR=-.95 if not b else -.30,eR=-.55 if not b else -.4,armL=.3 if not b else 1.0,eL=-.4 if not b else .35,tilt=.05 if not b else -.02)
if __name__=='__main__': run(sys.modules[__name__])
