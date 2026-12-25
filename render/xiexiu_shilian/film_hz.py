# -*- coding: utf-8 -*-
"""《假如全修仙界对你的好感每天翻倍》整片，人物不开口。时间在 b_hz.json，配音来了改那里，动作按秒写"""
import sys
from hgdao import *
import film_dj,hgren
from film_dj import hun,yunb
from xijing import *
from changlfy import *
from hgcj import *
from hgcj2 import *
from cj1 import wu
from leng import _svg
from film_lfy2 import dao_
kit.SH[:]=[]
sm_=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1.,max(0.,(t-a)/(b-a))))
S_=math.sin
def R1(a,b,k): return [p+(q-p)*k for p,q in zip(a,b)]
def H(c,x,z,d,k=1,s=44,y=0.,up=0.,n=None): hao(c,x,HD+y+up,z,n or fen(d),k,s)
def G1(i,st,li,c0,c1=None,f=5.,**o): return tk(i,0,i,1,st,li,[(i,0,R_(*c0),f)]+([(i,1,R_(*c1),f-.4)] if c1 else [(i,1,R_(*c0),f)]),**o)
def beng(P,O,ink,G,E): P('M-24 -84L18 -72L19 -63L-24 -75Z','#fbf6ea'); P('M-24 -80L18 -68',None,'#d8ccb4',1.2); P('M-6 -82C2 -84 8 -78 4 -73C-2 -69 -10 -74 -6 -82Z','#d8402e',op=.85)
WSB=n_(lambda *a:(people.LOOK['ws']['front'](*a),beng(*a)),'wsb')
def tou(P,O,ink,G,E): P('M-31 -21C-20 -34 40 -36 52 -20L50 -11C34 -22 -12 -21 -30 -11Z','#fbf6ea'); P('M-30 -16C-14 -27 34 -28 50 -15',None,'#d8ccb4',1.4); O(33,-22,6,4.6,'#d8402e',op=.85) # 头上缠的布
def pugai(P,O,ink,G,E): # 背上的铺盖卷
    G('translate(0 -74) rotate(-14) scale(1.5 1.25)'); P('M-44 -17H44V17H-44Z','#3a5a86'); P('M-44 -17H44V-7H-44Z','#7a9ac4'); O(-44,0,9,17,'#cfd8e4'); O(-44,0,5,10,'#8ea2bc'); [P(f'M{x} -18V18',None,'#c8a25a',4.) for x in(-20,22)]; E()
def leiyan(P,O,ink,G,E): [P(f'M{x-6} 12Q{x} 16 {x+6} 12',None,'#5fb4e0',2.6) for x in(-3,26)]; P('M-14 -10Q-8 -16 0 -17M37 -10Q31 -16 23 -17',None,'#33282b',2.4)
def spark(c,x,y,z,t,T0,n=7,s=1.): # 兵器碰一下的火星
    u=(t-T0)/.28
    if 0<=u<1: c.F(lambda F,J:([F.rib([J(x+q*math.cos(a)*s*(.12+.5*u),y+q*S_(a)*s*(.12+.5*u),z)[0] for q in(.45,1.)],J(x,y,z)[1]*.030*(1-u),(150,225,255),1.,False,ta=.1,tb=.6) for a in np.arange(n)*6.28/n+T0],F.glow(*J(x,y,z)[0],J(x,y,z)[1]*.5*s,(170,225,255),.7*(1-u))))
# ================= 第一天：坊市 =================
CJ=(-.55,1.52,.75,-.05,1.18,6.4,1130)
@G1(0,'JS0',JS0,CJ,(-.45,1.50,1.35,.10,1.18,6.4,1200),4.9)
def _(c):
    t=c.t; u=sm_(.2,3.0,t); x=-3.7+2.75*u; a=sm_(3.4,4.0,t)
    A(c,'dz1',-3.2,8.45,look=(5,0)); A(c,'pa3',4.6,8.4,flip=True,eyes='happy',mouth='smile')
    A(c,'tz',1.55,6.95,flip=True,mouth='none',look=(4,0) if t>2 else (0,2),armR=-.35-.9*a,eR=-.6+.1*a,fR='palm' if a>.5 else 'open',armL=.3,eL=-.4)
    Z(c,x,6.05,look=(5,1) if t>2.6 else (3,0),armR=-.2,eR=-.3,armL=.15,mouth='smile' if t<3.2 else 'flat')
    if t>3.6: H(c,1.55,6.95,1,1,46)
    gun_(c,1,1)
C1=[(1,0,R_(-.25,1.45,1.95,.35,1.15,6.6,1300),4.3),(1,1,R_(-.15,1.42,2.55,.45,1.12,6.6,1370),3.9)]; GP=3.4/7.24
@tk(1,0,1,GP,'JS0',JS0,C1)
def _(c): shoujia(c,c.t)
@tk(1,GP,1,1,'JS',JSL,C1)
def _(c): shoujia(c,c.t+3.4)
def shoujia(c,t): # 手挡在牌子前面抹一下，一百变成九十九
    a=sm_(2.5,3.1,t)*(1-sm_(3.7,4.2,t)); b=sm_(5.0,5.6,t)
    A(c,'tz',1.55,6.95,flip=True,mouth='none',eyes='open' if t<4 else 'happy',look=(4,0),armR=-.35-1.0*a-.9*b,eR=-.6+.2*a,fR='palm',armL=.3,eL=-.4,lean=.08*a)
    Z(c,-.95,6.05,eyes='wide' if 3.5<t<4.8 else 'open',mouth='flat' if t<4.2 else 'smile',look=(5,2) if t<4.6 else (5,0),armR=-.2-1.0*b,eR=-.3,armL=.2,eL=-.4,fR='open',handR=n_(shi,'shi') if b>.15 else None,lean=.05*b)
    H(c,1.55,6.95,1,1,46); gun_(c,1,1)
# ================= 第四天：百药园 =================
CB=(-.35,1.55,.35,.0,1.22,6.3,1090)
@G1(2,'BYY',BYL,CB,(-.25,1.50,1.15,.05,1.22,6.3,1160),5.2,fade=.4)
def _(c):
    t=c.t; u=sm_(.2,3.2,t); x=-2.9+2.05*u; s=sm_(3.2,3.6,t)
    A(c,'hl2',.90,6.2,flip=t>3.2,eyes='open' if t<3.4 else 'wide',look=(3,6) if t<3.2 else (4,0),armR=-.55*(1-s)-.2*s,eR=-1.0*(1-s)-.3*s,armL=.4,eL=-.5,lean=.12*(1-s))
    Z(c,x,6.05,z0=0) if 0 else Z(c,x,6.05,look=(5,0),mouth='smile',armR=-.2-1.6*sm_(3.7,4.1,t)*(1-sm_(5.2,5.6,t)),eR=-.35-.3*S_(t*9)*(3.9<t<5.3),fR='palm' if 3.8<t<5.4 else 'open')
    d=gun_(c,1,4,.55,.5)
    if t>3.9: H(c,.90,6.2,4,1,46)
@G1(3,'BYY',BYL,(.05,1.45,1.75,.10,1.22,6.2,1290),(.10,1.42,2.45,.18,1.22,6.2,1370),4.4)
def _(c):
    t=c.t; a=sm_(.7,1.4,t); g=sm_(2.9,3.7,t); b=sm_(4.5,4.75,t); k=g*(1-b) # 掏出来，往前递，猛地缩回去
    A(c,'hl2',.90-.12*k+.10*b,6.2,flip=True,walk=False,eyes='open' if t<4.4 else 'wide',look=(4,1) if t<4.4 else (2,7),brow=.35*b,sweat=t>4.9,armR=-.3-.55*a*(1-g)-1.05*k-.32*b,eR=-.4-1.1*a*(1-g)+.10*k-1.3*b,handR=n_(dan,'dan') if a>.3 else None,armL=.3+.25*b,eL=-.4+1.9*b,fL='palm' if b>.5 else 'open',lean=.10*k-.10*b,tilt=-.05*b)
    Z(c,-.85,6.05,look=(5,2),mouth='smile' if t<4.7 else 'flat',eyes='open' if t<4.7 else 'wide',armR=-.25-1.05*g,eR=-.35+.2*g,fR='palm' if g>.4 else 'open',lean=.06*g)
    H(c,.90-.12*k+.10*b,6.2,4,1,46); gun_(c,4,4)
@G1(4,'BYY',BYL,(1.15,1.42,3.10,1.0,1.30,6.2,1500),(1.12,1.42,3.65,1.0,1.33,6.2,1580),3.)
def _(c): # 他自己给自己把脉
    t=c.t; a=sm_(.5,1.2,t); b=sm_(4.2,4.7,t)
    A(c,'hl2',1.0,6.2,eyes='half' if t<1.6 else 'closed' if t<3.6 else 'open',look=(0,7) if t<4.2 else (-7,0),brow=.4,sweat=t>1.5,armR=-.45-.25*a,eR=-1.2-.3*a,fR='palm',armL=.45+.35*a,eL=1.2+.55*a,fL='fist',tilt=.05*a-.08*b,lean=-.05*b,mouth='flat')
    gun_(c,4,4)
# ================= 第八天：山道，三个劫匪 =================
@G1(5,'SD',SDL,(.05,1.52,.15,.15,1.20,6.4,1060),(.15,1.46,.95,.25,1.18,6.4,1120),5.4,fade=.4)
def _(c):
    t=c.t; u=sm_(.0,2.2,t); x=-3.4+2.3*u; w=t>2.6
    for i,(k,x1,z,x0,t0) in enumerate((('jf',.75,5.95,.5,2.0),('jf1',1.95,6.5,1.0,2.2),('jf2',3.0,6.2,1.7,2.35))):
        q=sm_(t0,t0+1.,t); q<=0 or A(c,k,x0+(x1-x0)*q,z+5.5*(1-q),flip=True,eyes='open',mouth='none' if k=='jf' else 'frown',brow=-.8,armR=-.5-1.5*q,eR=-.2,fR='fist',handR=dao_(-6),armL=.4,eL=-.6,lean=.10,look=(4,0))
    Z(c,x-.18*sm_(2.6,2.9,t),6.0,walk=None if t<2.5 else False,eyes='wide' if w else 'open',mouth='flat',look=(5,0),armR=-.2-1.2*sm_(2.6,3.,t),eR=-.3-.9*sm_(2.6,3.,t),armL=.2+1.0*sm_(2.6,3.,t),eL=.3+.9*sm_(2.6,3.,t),fR='palm' if w else 'open',fL='palm' if w else 'open',lean=-.08*w,sweat=t>3)
    jolt(c,c.T-c.t+2.95,7); gun_(c,4,8,.40,.5)
@G1(6,'SD',SDL,(.10,1.42,1.15,.20,1.10,6.2,1190),(.02,1.38,1.85,.05,1.08,6.2,1260),4.9)
def _(c):
    t=c.t; s=t>1.7; k=sm_(1.7,2.3,t); g=sm_(3.4,4.2,t); g2=sm_(4.6,5.3,t); hd=dai_('#8a5ac0')
    A(c,'jf',.75-.10*g,5.95,flip=True,eyes='none' if s else 'open',mouth='none',brow=0 if s else -.8,**(dict(faceExtra=n_(hgren.leih,'leih')) if s else {}),armR=(-2.2+.1*S_(t*20)*(t<.8))*(1-k)-.35*k-1.05*g*(g<1 or 1)*(1 if t<7.5 else 1),eR=-.2,fR='fist',handR=dao_(-6) if t<2.0 else (hd if g>.05 and t<4.7 else None),armL=.35,eL=-.6,lean=.10+.10*g,hy=12*g,blink=9 if s else 0)
    if 1.95<t<2.7: v=(t-1.95)/.75; c.F(lambda F,J:F.rib([J(.95+.16*q-.0*v,max(.05,1.1-1.4*v*v)+.35*q*(1-v),5.75)[0] for q in(0,.5,1)],J(1,1,5.8)[1]*.05,(225,215,200),1.,False,ta=.05,tb=.4))
    for i,(n,x,z,col,T0) in enumerate((('jf1',1.95,6.5,'#c8503a',2.4),('jf2',3.0,6.2,'#3a8aa8',2.7))):
        e=sm_(T0,T0+.6,t); f=sm_(3.9+.5*i,4.6+.5*i,t); A(c,n,x-.25*f,z,flip=True,eyes='none' if e>.3 else 'open',mouth='frown',brow=-.8*(1-e),faceExtra=n_(hgren.lei(),'leij%d'%(i+1)) if e>.3 else None,armR=-2.0*(1-e)-.3*e-1.15*f,eR=-.2-.1*f,fR='fist',handR=dao_(-6) if e<.35 else dai_(col) if f>.05 else None,armL=.4,eL=-.6,lean=.12,hy=5*f,blink=9 if e>.3 else 0)
    Z(c,-1.2,6.0,eyes='wide',mouth='flat',look=(5,3) if t>3 else (5,0),armR=-1.4*(1-g)-.75*g,eR=-1.2,fR='palm',armL=1.2*(1-g)+.75*g,eL=1.2,fL='palm',handR=hd if t>4.7 else None,handL=dai_('#4a9a5a') if t>6.2 else None,lean=-.06,sweat=t<2.5)
    if t>1.7:
        for x,z,h,q in((.75-.1*g,5.95,-.10*g,1.7),(1.95,6.5,0,2.6),(3.0,6.2,0,2.9)): t>q and H(c,x,z,8,2,38,h)
    gun_(c,8,8)
# ================= 第十一天：老祖的洞府 =================
@G1(7,'DF0',DF0,(-.45,1.50,.60,.0,1.32,7.4,1130),(-.30,1.48,1.25,.05,1.32,7.4,1200),5.8,fade=.4)
def _(c):
    t=c.t; u=sm_(3.6,6.3,t); a=sm_(.9,1.6,t); v=sm_(.0,2.2,t)
    x=-2.7+1.5*v+1.15*u; z=6.1+2.15*u
    A(c,'lh',1.55,6.5,flip=True,eyes='happy',mouth='none',look=(4,0),armR=-.3-1.1*a+(.14*S_(t*5) if 1.6<t<6 else 0),eR=-.35-.35*a,fR='palm',armL=.35,eL=.6,lean=.05)
    Z(c,x,z,rear=t>3.75,look=(5,0),mouth='flat' if t<2.4 else 'smile',armR=-.25,eR=-.35,armL=.2,eL=.3)
    gun_(c,8,11,.5,.5); t>2 and H(c,1.55,6.5,11,2,44,.20)
@G1(8,'DF',DFL,(-.55,1.45,1.95,.10,1.32,7.4,1370),(-.45,1.42,2.65,.08,1.34,7.6,1450),5.)
def _(c):
    t=c.t; a=sm_(1.2,1.9,t); r=sm_(.5,.9,t); q=.10*S_(t*13)*(1.1<t<2.6)
    Z(c,.0,8.42,eyes='wide',mouth='flat',look=(3,3) if t<3.6 else (0,0),armR=-.3-.75*r+q,eR=-.4-1.0*r,armL=.3+.75*r-q,eL=.4+1.0*r,fR='fist',fL='fist',lean=.04)
    A(c,'lh',1.62,6.4,flip=True,eyes='happy' if t>1.9 else 'open',mouth='none',look=(4,1),armR=-.4-.75*a,eR=-.6-.5*a,fR='fist',handR=n_(yaoshi,'yaoshi'),armL=.35,eL=.7,lean=-.02,tilt=.04*S_(t*3)*(t>2.4))
    H(c,1.62,6.4,11,2,44,.20); gun_(c,11,11)
@G1(9,'ZYN',ZNL,(-.15,1.42,.35,.0,1.22,6.4,1100),(.35,1.40,.95,.55,1.20,6.4,1160),5.2,fade=.35)
def _(c): # 韩立背着铺盖，踮脚走，回头看一眼，加快
    t=c.t; x=-2.9+2.2*sm_(.2,2.3,t)+4.6*sm_(3.5,5.6,t); l=2.45<t<3.45
    A(c,'hl2',x,6.0,flip=l,back=n_(pugai,'pugai'),eyes='wide' if l else 'open',look=(5,0),armR=-1.0,eR=-1.35,fR='fist',armL=.35,eL=.6,lean=.12,sweat=True,hy=3)
    gun_(c,11,11)
# ================= 第十五天：七派 =================
@G1(10,'DF0',DF0,(-.10,1.55,.15,.0,1.30,7.4,1090),(.05,1.50,.75,.10,1.28,7.2,1140),5.8,fade=.35)
def _(c): # 六派冲到洞口，把你架出来
    t=c.t; b=sm_(.4,1.3,t); e=sm_(2.2,3.6,t); z=8.3-2.2*e
    A(c,'lh',2.9+.5*b,6.7,flip=True,eyes='wide',mouth='none',look=(4,0),armR=-1.6,eR=-.5,fR='palm',armL=.6,eL=.9,lean=-.10*b,tilt=.08*b)
    for i,(w,x0,z0,x1) in enumerate((('pa1',-3.6,6.6,-1.0),('pa4',3.6,6.3,1.0),('pa2',-4.5,6.9,-2.05),('jj',-5.2,7.3,-3.0))): q=sm_(.1+.15*i,1.3+.15*i,t); A(c,w,x0+(x1-x0)*q,z0,flip=x1>0,eyes='happy' if t>3 else 'wide',mouth='smile' if t>3 else 'flat',look=(5,0),armR=-.4-.9*sm_(1.6,2.2,t),eR=-.2,fR='open',lean=.10)
    Z(c,.0,z,eyes='wide',mouth='flat',armR=-.3-1.1*e,eR=-.2,armL=.3+1.1*e,eL=.2,look=(0,0),hy=3*abs(S_(t*8))*(0<e<1),sweat=e>.3)
    if t<.75: c.F(lambda F,J:[F.dot(*J(.0+1.7*t*math.cos(q*2.4),1.0+1.5*t*S_(q*2.4)-1.6*t*t,8.0)[0],J(0,1,8)[1]*(.05+.03*(q%3)),(150,176,190),1-t/.8,False) for q in range(16)])
    jolt(c,c.T-c.t+.04,12); gun_(c,11,15,.42,.5)
    if t>3.2: [H(c,x,z_,15,2,30) for x,z_ in((-1.0,6.6),(1.0,6.3))]
@G1(11,'XSJ',XSL,(0,1.60,.15,0,1.25,6.4,1090),(0,1.50,.95,0,1.22,6.4,1150),5.6)
def _(c):
    t=c.t; q=.22*S_(t*2.6)*sm_(.2,.8,t); L=1.12+.30*sm_(1.2,4.6,t); k=.05*S_(t*15)
    Z(c,q,6.1,walk=False,eyes='strain',mouth='frown',armR=-1.57,eR=0,armL=1.57,eL=0,stR=L,stL=L,sweat=True,tilt=-.10*S_(t*2.6),look=(0,0))
    for s,W in((-1,('pa1','pa4','pa2')),(1,('pa0','pa3','pa6'))):
        for i,w in enumerate(W):
            x=q+s*(1.10+.32*(L-1.12)/.30+.90*i); A(c,w,x,6.1+.10*i,walk=False,flip=s>0,eyes='strain' if i!=1 else 'wide',mouth='frown',armR=-1.55,eR=-.05,armL=-1.15,eL=-.2,fR='fist',lean=-.24+s*q*.25+k*(i%2),brow=-.6,hy=5+2*S_(t*6+i)); i<2 and H(c,x+s*.10,6.1+.1*i,15,2,30,-.06)
    for i,(w,x,z) in enumerate((('jj',-4.0,8.7),('pa5',-2.9,8.8),('pa4',2.9,8.8),('pa1',4.0,8.7))): # 后面两对已经打上了
        h=S_(t*5+(0 if i%2 else math.pi)+(i>1)); A(c,w,x+.08*h,z,walk=False,flip=i%2==1,eyes='open',mouth='frown',brow=-.8,armR=-1.9+.6*h,eR=-.2,fR='fist',handR=jian_(4,62),armL=.4,eL=-.6,lean=.08+.08*h)
    for n in range(12): spark(c,-3.45 if n%2 else 3.45,1.55,8.5,t,.5+.55*n,s=.9)
    gun_(c,15,15)
# ================= 万小山 =================
def zuo(c,w,x,flip,**o): A(c,w,x,6.80,**dict(dict(y=.17,chair=True,flip=flip),**o))
@G1(12,'ZY',ZYL,(-.05,1.50,1.10,.05,1.08,6.7,1210),(.0,1.42,1.85,.08,1.08,6.7,1290),5.,fade=.5)
def _(c):
    t=c.t; b=max(0,S_(t*2.4)); e=max(0,S_(t*2.4+2.2))
    zuo(c,'zj',-.98,False,mouth='smile' if t>2.6 else 'flat',eyes='open',look=(5,1),armR=-.85-.35*b,eR=-1.15,handR=n_(wan2_,'fan'),armL=.3,eL=-.8)
    zuo(c,'ws',1.18,True,mouth='smile',eyes='happy' if t>2.4 else 'open',look=(4,2),armR=-.85-.35*e,eR=-1.15,handR=n_(wan2_,'fan'),armL=.3,eL=-.8)
    gun_(c,15,15)
@G1(13,'ZY',ZYL,(.05,1.45,1.35,.15,1.10,6.6,1240),(.45,1.38,2.35,.62,1.14,6.6,1360),4.6)
def _(c):
    t=c.t; u=sm_(.1,2.3,t); x=3.4-2.05*u; b=sm_(3.0,3.6,t)
    zuo(c,'zj',-.98,False,eyes='open' if t<2 else 'wide',mouth='smile' if t<1.6 else 'flat',look=(5,0),armR=-.3,eR=-.8,armL=.3,eL=-.8)
    A(c,'ws',x,6.35,flip=True,eyes='open' if t<3.8 else 'happy',mouth='flat' if t<3.6 else 'smile',faceExtra=n_(tou,'tou'),front=WSB,look=(4,1),armR=-.75,eR=-1.0,handR=n_(wan2_,'fan'),armL=.75,eL=1.0,handL=n_(wan2_,'fan'),lean=.03,tilt=.05*S_(t*4)*(u<1))
    gun_(c,15,16,.4,.5)
@G1(14,'ZYF',ZYF,(.10,1.50,.95,.25,1.10,6.7,1170),(-.30,1.32,2.15,-.35,1.08,6.7,1300),4.9)
def _(c): # 你别过脸去摆手；他停一下，低头，转身走了。桌上两碗饭
    t=c.t; m=sm_(.3,.8,t)*(1-sm_(2.6,3.2,t)); u=sm_(3.4,6.6,t); d=sm_(1.9,2.6,t); l=sm_(6.8,7.5,t)
    A(c,'ws',1.35+3.9*u,6.35,flip=t<3.35,eyes='open' if t<2.0 else 'half',mouth='flat' if t<1.2 else 'frown',brow=.6*d,faceExtra=n_(tou,'tou'),front=WSB,look=(4,1) if t<1.9 else (0,6),armR=-.15,eR=-.25,armL=.12,lean=.05*d,tilt=.08*d)
    zuo(c,'zj',-.98,False,eyes='closed' if t<3.0 else 'open',mouth='frown',brow=.45,look=(6,0) if t<6.6 else (5,6),armR=-.3-1.15*m,eR=-.7+.6*m+.22*S_(t*8)*m,fR='palm' if m>.3 else 'open',armL=.3,eL=-.8,tilt=-.10*m+.08*l,lean=.06*l)
    gun_(c,16,16)
# ================= 第十八天：夜里 =================
def chuang(c,**o): Z(c,.20,6.62,**dict(dict(y=.42,contact=0,snap=1,hy=14),**o))
CW=(.10,1.62,1.30,.12,1.05,6.2,1190)
@G1(15,'WS',WSL,CW,(.0,1.55,1.95,.05,1.05,6.2,1260),4.7,fade=.5)
def _(c):
    t=c.t; u=sm_(1.6,4.4,t); w=t>5.4; a=sm_(5.0,5.8,t)
    chuang(c,eyes='closed' if not w else 'wide',mouth='flat',blink=9,look=(-6,0),armR=-.4-.35*w,eR=-.6-.75*w,armL=.4+.35*w,eL=.6+.75*w,sweat=t>6,tilt=.10 if not w else 0)
    c.M('gl',-3.6+2.1*u,5.8,eyes='none',mouth='frown',armR=-.5-1.4*a,eR=-.4+.2*a,fR='fist',handR=jian_(4),armL=.3,eL=-.5,lean=.10,blink=9)
    c.M('gl',-4.6+2.0*u,6.25,eyes='none',mouth='frown',armR=-.5-.5*a,eR=-.4,fR='fist',handR=jian_(16),armL=.3,lean=.08,blink=9)
    t>5.6 and H(c,-.95,5.8,18,3,32,.02); gun_(c,16,18,.45,.5)
@G1(16,'WS',WSL,CW,(.12,1.58,1.75,.14,1.05,6.2,1240),4.7)
def _(c):
    t=c.t; a=sm_(.2,1.1,t); b=sm_(1.4,2.3,t); r=sm_(4.6,5.3,t)
    chuang(c,eyes='wide',mouth='flat',blink=9,look=(-6,0) if t<.7 else (6,0) if t<1.8 else (0,-3) if t<3 else (6,0) if t<4 else (-6,0),armR=-.75,eR=-1.35,armL=.75,eL=1.35,sweat=True)
    for i,(x,z) in enumerate(((-1.5,5.8),(-2.6,6.25))): c.M('gl',x,z,eyes='none',mouth='frown',armR=-1.45-.6*r,eR=-.2,fR='fist',handR=jian_(4+12*i),armL=.3,eL=-.5,lean=.08,blink=9)
    for i,(x,z) in enumerate(((1.95,5.75),(2.95,6.2))): c.M('sk2',x+2.4*(1-a),z,flip=True,eyes='none',mouth='frown',armR=-1.1-.9*r,eR=-.3,fR='fist',handR=dao_(4+10*i),armL=.3,eL=-.5,lean=.10,blink=9)
    for i,x in enumerate((-1.0,1.62)): b>0 and c.M('sk1',x+(1-b)*(1.6 if i else -1.6),7.95,flip=i==1,eyes='none',mouth='none',armR=-1.2-.7*r,eR=-.4,fR='fist',handR=jian_(6),armL=.3,lean=.06,blink=9)
    [t>q and H(c,x,z,18,3,30,y) for x,z,q,y in((-.95,5.8,0,.02),(1.95,5.75,1.2,.26),(1.62,7.95,2.5,.12))]; gun_(c,18,18)
@G1(17,'WS',WSL,(.05,1.60,1.05,.05,1.05,6.2,1160),(-.15,1.50,1.75,-.25,1.0,6.2,1230),4.7)
def _(c): # 两边对砍，你从中间蹲着往外溜
    t=c.t; h=lambda p:S_(t*7.2+p); u=sm_(1.8,5.8,t); g=sm_(1.5,1.9,t)
    if t<1.7: chuang(c,eyes='wide',mouth='flat',blink=9,look=(5*S_(t*5),0),armR=-.75,eR=-1.35,armL=.75,eL=1.35,sweat=True)
    else: Z(c,-.10-4.2*u,5.25,y=0,flip=True,eyes='wide',look=(4,0),mouth='flat',hy=20,lean=.26,armR=-.9,eR=-1.2,armL=.6,eL=.9,sweat=True)
    c.M('gl',-1.25+.12*h(0),6.35,walk=False,eyes='none',mouth='frown',armR=-1.75+.65*h(0),eR=-.2,fR='fist',handR=jian_(4),armL=.4,eL=-.6,lean=.12+.08*h(0),blink=9)
    c.M('sk2',.95+.12*h(0),6.35,y=.44,contact=0,walk=False,flip=True,eyes='none',mouth='frown',armR=-1.75-.65*h(.4),eR=-.2,fR='fist',handR=dao_(4),armL=.4,eL=-.6,lean=.12-.08*h(0),blink=9)
    c.M('gl',2.0+.1*h(1.6),7.3,walk=False,eyes='none',mouth='frown',armR=-1.75+.65*h(1.6),eR=-.2,fR='fist',handR=jian_(4),armL=.4,lean=.12,blink=9)
    c.M('sk1',3.6+.1*h(1.6),7.3,walk=False,flip=True,eyes='none',mouth='none',armR=-1.75-.65*h(1.9),eR=-.2,fR='fist',handR=jian_(6),armL=.4,lean=.12,blink=9)
    for n in range(17): spark(c,-.15,1.80,6.1,t,.30+.436*n,s=.8); n%2 or spark(c,2.8,1.55,7.2,t,.5+.436*n,s=.7)
    gun_(c,18,18)
# ================= 第二十一天：虚天殿 =================
def lao(c,x,y,z,w,i,s=.5,**o): q=dict(eyes='open',mouth='flat',rig=dict(sR=-.5,eR=-.4,sL=.3,eL=-.4,lean=.06)); r=o.pop('rot',0.); q.update(o); hun(c,w,x,y+.05*S_(c.T*2.1+i*1.7),z,s,'yy%d%s%s'%(i,q['eyes'],q['mouth']),True,.96,rot=r,h=560,**q)
PD=((1.25,1.55,6.35),(2.05,1.70,6.6),(2.84,1.85,6.9),(3.66,2.0,7.3))
PW=('lh1','xg','lh2','lh3')
@G1(18,'XTD',XTL,(-.10,1.60,-.10,.15,1.65,7.4,1080),(.05,1.55,.75,.25,1.60,7.2,1150),5.8,fade=.45)
def _(c):
    t=c.t; u=sm_(.0,2.4,t); x=-3.4+2.5*u; w=t>4.4
    Z(c,x,6.1,eyes='wide' if w else 'open',mouth='flat',look=(3,0) if t<2.6 else (-5,-2) if t<3.6 else (5,-6),armR=-.25-.7*w,eR=-.4-1.0*w,armL=.2+.6*w,eL=.3+1.0*w,lean=.08 if t<2.4 else -.05*w,sweat=t<3 or w)
    for i,((X,Y0,z),k) in enumerate(zip(PD,PW)): a=sm_(3.2+.35*i,4.5+.35*i,t); a>0 and hun(c,k,X*a+.1*(1-a),2.35+(Y0-2.35)*a+.5*S_(a*3.14)+.05*S_(c.T*2.1+i*1.7),10.2+(z-10.2)*a,.2+.32*a,'yy%dopenflat'%i,True,.96*min(1,a*3),h=560,eyes='open',mouth='flat',rig=dict(sR=-.5,eR=-.4,sL=.3,eL=-.4,lean=.06))
    gun_(c,18,21,.42,.5)
@G1(19,'XTD',XTL,(.55,1.55,1.05,.70,1.62,6.6,1170),(.70,1.52,1.65,.85,1.62,6.6,1230),5.)
def _(c):
    t=c.t; b=t>2.6
    Z(c,-.90,6.1,eyes='wide',mouth='flat',look=(5,-5),armR=-.75,eR=-1.35,armL=.75,eL=1.35,lean=-.06,sweat=True)
    for i,((X,Y0,z),k) in enumerate(zip(PD,PW)): lao(c,X-.12*b*(i>0),Y0,z,k,i,.52,eyes='happy' if (b and i in(0,2)) else 'open',mouth='smile' if (b and i in(0,2)) else 'flat')
    for i,(X,Y0,z) in enumerate(PD): t>1.0+.35*i and hao(c,X,Y0+.98,z,fen(21),3,30)
    gun_(c,21,21)
@G1(20,'XTD',XTL,(.0,1.55,1.75,.05,1.55,6.4,1230),(.10,1.52,2.35,.15,1.50,6.4,1300),4.4)
def _(c):
    t=c.t; a=sm_(.4,1.7,t); p=sm_(2.7,3.3,t); q=S_(t*16)*.05*(2.2<t<3.0)
    X=(1.25-1.75*a)*(1-p)+1.25*p; Y0=1.55+.12*a*(1-p)
    Z(c,-.90,6.1,eyes='strain' if .9<t<3.1 else 'wide',mouth='frown' if t<3.1 else 'flat',look=(5,-6),armR=-.75-1.6*a*(1-p),eR=-1.35+.2*a,armL=.75+1.6*a*(1-p),eL=1.35-.2*a,lean=-.06,sweat=True,tilt=.08*a*(1-p)*S_(t*9))
    lao(c,X+q,Y0,6.25,'lh1',0,.52,eyes='happy' if t<2.5 else 'wide',mouth='smile' if t<2.5 else 'frown',rot=.85*a*(1-p),rig=dict(sR=-1.3,eR=-.1,sL=-1.1,eL=0,lean=.1))
    lao(c,2.05-.95*sm_(1.9,2.5,t)*(1-p)+.05*p,1.70,6.45,'xg',1,.52,eyes='strain' if t>2.1 else 'open',mouth='frown',brow=-1 if t>2.1 else 0,rig=dict(sR=-1.6,eR=-.1,sL=-1.3,eL=0,lean=.12) if t>2.0 else dict(sR=-.5,eR=-.4,sL=.3,eL=-.4,lean=.06))
    for i in(2,3): lao(c,*PD[i],PW[i],i,.52,eyes='happy' if t>3 else 'open',mouth='smile' if t>3 else 'flat')
    t>.9 and t<3.1 and c.F(lambda F,J:F.glow(*J(-.9,1.75,6.0)[0],J(0,1,6)[1]*.75,(255,225,170),.40*a*(1-p))); gun_(c,21,21)
# ================= 第二十五天：城空了 =================
RQ=('man','wan2','shusheng','yatou','laotou','fen','tz','dz1','chan','lv','dz2','diao')
def renqun(c,z0,t,go,rows=5,x0=0.,seed=8,wid=.92,hs=1.,zs=.85):
    r=np.random.RandomState(seed)
    for j in range(rows):
        m=4+j
        for i in range(m):
            x=x0+(i-(m-1)/2)*wid+.16*(j%2)+r.uniform(-.08,.08); w=RQ[(i*7+j*5+(i*j)%3)%len(RQ)]; a=r.uniform(-1.5,-1.1); z=z0+j*zs+r.uniform(-.1,.1); h=(i+j*2)%4==0
            A(c,w,x,z,flip=x>0,walk=bool(go),eyes='happy',mouth='smile' if w not in('tz','laotou','man') else 'none',look=(0,0),armR=a+.08*S_(t*5+i),eR=-.25,armL=-a if (i+j)%3==0 else .4,eL=.25,handR=n_(chu,'chu') if h else None,fR='fist' if h else 'palm',lean=.04)
            if j==0 and i%2==0: H(c,x,z,25,3,28)
@G1(21,'CM',CML,(.0,2.35,-1.0,.0,2.45,14.,1180),(.0,2.10,.0,.0,1.90,12.,1230),6.4,fade=.45)
def _(c):
    t=c.t; g=min(1.,t/8.5); renqun(c,15.2-5.6*g,t,1,6,0.,8,.92)
    w=t>3.6; Z(c,-.05,4.9,rear=t<6.6,armR=-.2-.75*w,eR=-.3-.7*w,armL=.2+.75*w,eL=.3+.7*w,lean=-.04*w,eyes='wide',look=(0,0),mouth='flat',sweat=True)
    gun_(c,21,25,.42,.5)
def bu(t): return sm_(.5,2.6,t)+sm_(4.2,6.2,t)
@G1(22,'CM',CML,(.0,1.70,.20,.0,1.35,7.,1190),(.0,1.62,.45,.0,1.32,6.6,1200),5.6)
def _(c): # 走一段停，全都停；再走，全都走
    t=c.t; k=bu(t); go=.55<t<2.55 or 4.25<t<6.15; z=7.4-1.25*k; s=2.7<t<4.2 or t>6.4
    kk=bu(t-.22); go2=.75<t<2.8 or 4.45<t<6.4; renqun(c,z+1.75+1.25*(k-kk),t,go2,5,0.,8,.95)
    Z(c,-.02,z,walk=bool(go),eyes='wide' if s else 'open',look=(-7,0) if s else (0,0),mouth='flat',armR=-.2,eR=-.35,armL=.2,eL=.35,sweat=True,tilt=-.06*s)
    gun_(c,25,25)
@G1(23,'CM',CML,(.25,1.30,1.35,.05,1.42,5.4,1250),(.20,1.18,1.75,.05,1.52,5.4,1250),3.)
def _(c):
    t=c.t; k=sm_(1.0,1.6,t); renqun(c,6.75,t,0,4,0.,8,.95) if 0 else renqun(c,6.9,t,0,4,0.,8,.95)
    Z(c,-.02,5.2,eyes='closed' if t<.9 else 'open',look=(2,-8*k),mouth='frown' if t<1.4 else 'flat',brow=-.3*k,armR=-.3-.55*k,eR=-.4-1.1*k,fR='fist' if k>.4 else 'open',armL=.2,eL=.3,tilt=-.06*k,lean=-.05*k)
# ================= 第三十一天：孤峰 =================
YUN=((-26,14,60,36,.96),(26,15,60,36,.96),(-9,21,64,34,.92),(11,21.5,64,34,.92),(-38,8,66,32,.9),(38,8,66,32,.9),(-18,9,70,26,.8),(19,9,70,26,.8))
def tian_(c,k,cx=0.): # 天上的口子：k=1 全开，0 合上
    for i,(x,y,z,w,o) in enumerate(YUN): yunb(c,x*(.72+.28*k)+cx+1.2*S_(c.T*.12+i),y,z,w,i,o,(.34,.24,.27))
    if k>.02:
        def f(F,J):
            for w,col,a in((8.6,(255,200,150),.22),(5.2,(255,226,170),.45),(2.9,(240,248,255),.95)):
                P=[J(cx+(-12+24*u)+.5*S_(u*9),31+1.0*S_(u*5+1),60.)[0] for u in np.linspace(0,1,26)]; F.rib(P,J(0,24,60)[1]*w*k,col,a*min(1,k*2),True,ta=.5,tb=.5)
            F.glow(*J(cx,31,60)[0],J(0,31,60)[1]*8*k,(255,220,165),.55*k)
        c.F(f)
def dcam(z,ly=2.42,f=1010): return (0,1.05,z,0,ly,7.,f)
@G1(24,'LJ',LJL,(-.2,1.75,-.55,.0,1.95,7.,1010),(-.05,1.25,.05,.0,2.45,7.,980),6.4,fade=.45)
def _(c):
    t=c.t; u=sm_(.2,3.0,t); x=-2.6+2.6*u; k=sm_(3.4,4.2,t); tian_(c,sm_(3.6,5.6,t)); storm(c,(c.T-c.t+5.9,),.40)
    Z(c,x,6.35-.0*u,eyes='open' if t<5.8 else 'closed',look=(2,-7*k),mouth='flat' if t<4.6 else 'smile',armR=-.25-1.1*k*.9,eR=-.4,fR='palm' if k>.4 else 'open',armL=.2+1.1*k,eL=.4,fL='palm' if k>.4 else 'open',lean=.10*(1-u)-.06*k)
    gun_(c,25,31,.36,.5)
def lei31(c,t,T0,L=1.1): # 雷从口子里下来，到头顶拐个弯飞走
    u=(t-T0)/L
    if not 0<=u<1.45: return
    fr=int(t*25)//2
    def f(F,J):
        r=np.random.RandomState(40+fr); P=[]
        for q in np.linspace(0,1,18): P.append((-.1+.14*S_(q*9)+r.uniform(-.13,.13),8.6-5.75*q,6.35))
        for q in np.linspace(.06,1,20): a=q*math.pi*.60; P.append((-.1+4.4*q**1.15+r.uniform(-.06,.06),2.85-.32*S_(q*3.14)+2.1*q*q+r.uniform(-.08,.08),6.35+.6*q))
        n=int(len(P)*min(1.,u*1.9)); b0=int(len(P)*max(0.,(u-.95)/.5)); Q=[J(*p)[0] for p in P[b0:max(b0+2,n)]]; k=J(0,1,6.35)[1]
        if len(Q)>2:
            for w,col,a in((.44,(255,190,150),.30),(.20,(255,226,180),.60),(.085,(255,250,235),1.)): F.rib(Q,k*w,col,a,True,ta=.02,tb=.25)
            for i0,sg in((5,-1),(9,1),(14,-1),(25,1),(30,-1)):
                if b0+2<i0<n: 
                    p=np.array(P[i0]); B_=[p]
                    for _ in range(6): p=p+[sg*r.uniform(.08,.24),r.uniform(-.24,.02),0]; B_.append(p)
                    F.rib([J(*q)[0] for q in B_],k*.035,(255,240,215),.9,True,ta=.05,tb=.6)
        .45<u<1.2 and F.glow(*J(-.1,2.72,6.35)[0],k*1.4,(255,220,170),.5)
    c.F(f)
@G1(25,'LJ',LJL,dcam(.0),dcam(.35),6.4)
def _(c):
    t=c.t; tian_(c,1.); T0=2.5; storm(c,(),.45); m=T0+.55; w=t>m
    Z(c,-.10,6.35,eyes='closed' if t<m+.25 else 'wide',look=(6,-6),mouth='smile' if t<m else 'flat',armR=-1.35-.4*sm_(1.4,2.2,t)*(not w),eR=-.35,fR='palm',armL=1.35,eL=.35,fL='palm',lean=-.05,tilt=.10*sm_(m,m+.4,t))
    lei31(c,t,T0); lei31(c,t,T0+2.0,.9); jolt(c,c.T-c.t+m,14); flash(c,.28*max(0,1-abs(t-m)/.12)); flash(c,.35*max(0,1-abs(t-T0-2.45)/.12)); gun_(c,31,31)
@G1(26,'LJ',LJL,dcam(.35),(0,1.25,.85,0,2.15,7.,1010),6.2)
def _(c):
    t=c.t; k=1-sm_(1.6,5.2,t); tian_(c,k); storm(c,(),.45+.15*(1-k)); d=sm_(4.8,5.6,t); a=sm_(2.2,2.8,t)*(1-d)
    Z(c,-.10,6.35,eyes='wide' if t<5. else 'half',look=(3,-8) if t<5 else (0,6),mouth='flat' if t<3 else 'frown',brow=.4,armR=-.3-1.9*a,eR=-.4+.2*a,fR='palm' if a>.3 else 'open',armL=.2+1.9*a,eL=.4-.2*a,fL='palm' if a>.3 else 'open',lean=-.05*a+.10*d,tilt=.08*d)
    t>4.6 and hao(c,0,3.75,6.8,fen(31),3,66); gun_(c,31,31)
# ================= 第三十二天：古传送阵 =================
def zgx(c,a,b=0.): # 阵上的光：a 平时的微光，b 开阵那一下的光柱
    def f(F,J):
        b>.02 and F.glow(*J(1.05,.6,8.9)[0],J(1,1,8.9)[1]*2.2,(200,245,140),.4*b)
        for i in range(10 if a else 0): u=(c.T*.35+i*.37)%1; q=i*2.4+c.T*.2; F.dot(*J(1.05+1.7*math.cos(q),.55+1.9*u,8.9+1.7*S_(q))[0],J(1,1,8.9)[1]*.028*(1-u*.6),(215,255,190),.8*(1-u)*(.4+a),False)
        if b>.02:
            for w,al in((3.6,.30),(2.4,.45),(1.2,.75)): p,k=J(1.05,.45,8.9); q=J(1.05,5.6,8.9)[0]; F.rib([p+(q-p)*u for u in np.linspace(0,1,8)],k*w*b,(225,255,190),al*min(1,b*1.5),True,ta=.0,tb=.3)
    c.F(f)
@G1(27,'CSZ',CSL,(-.35,1.55,-.15,.10,1.35,7.4,1050),(-.15,1.50,.65,.15,1.32,7.2,1120),5.8,fade=.5)
def _(c):
    t=c.t; zgx(c,.35); n=t>6.4; x=4.3-2.2*sm_(6.6,9.2,t)
    Z(c,-1.45,6.35,flip=False,eyes='wide' if n else 'half' if 3.4<t<5.4 else 'open',look=(6,0) if n else (0,4) if t>3.2 else (4,-1),mouth='flat',armR=-.35-.5*n,eR=-.9-.4*n,armL=.35,eL=.9,hy=9+4*n,lean=.06-.10*n,tilt=.05*S_(t*1.2),sweat=n)
    if x<4.25: A(c,'hl2',x,5.95,flip=True,eyes='half',look=(0,0),armR=-.2,eR=-.3,armL=.15)
    gun_(c,31,32,.5,.5)
@G1(28,'CSZ',CSL,(-.10,1.42,1.25,.0,1.15,6.4,1190),(-.05,1.40,1.85,.02,1.15,6.4,1260),4.8)
def _(c): # 走近，停在你面前；眼睛没往你身上落
    t=c.t; zgx(c,0); x=2.9-2.05*sm_(.0,2.6,t); s=t>3.0; q=sm_(3.2,3.7,t)
    A(c,'hl2',x,5.95,flip=True,eyes='half',look=(-1,0),armR=-.2-.75*q*(1-sm_(5.2,5.8,t)),eR=-.3-.35*q,fR='palm' if q>.3 else 'open',armL=.2,eL=-.3)
    Z(c,-.95,6.15,eyes='wide' if t<4.6 else 'open',look=(5,0) if t<3 else (5,-6),mouth='flat',armR=-.6,eR=-1.3,armL=.6,eL=1.3,lean=-.04)
    s and hao(c,x,HD,5.95,'0',0,54); gun_(c,32,32)
@G1(29,'CSZ',CSL,(-.55,1.42,2.75,-.85,1.28,6.2,1430),(-.62,1.42,3.35,-.88,1.32,6.2,1500),3.4)
def _(c):
    t=c.t; zgx(c,0); k=sm_(2.8,3.6,t)
    Z(c,-.95,6.15,eyes='wide' if t<2.9 else 'happy' if t>5.0 else 'open',look=(5,-4),mouth='flat' if t<3.0 else 'smile',faceExtra=n_(leiyan,'leiyan') if t>2.9 else None,brow=.4*k,armR=-.75*k-.2,eR=-1.7*k-.2,armL=.75*k+.2,eL=1.7*k+.2,tilt=.06*k)
    gun_(c,32,32)
@G1(30,'CSZ',CSL,(.45,1.42,2.85,.85,1.18,6.0,1420),(.55,1.36,3.55,.88,1.14,6.0,1500),3.)
def _(c): # 他摸出玉简，低头看；画面上放大那块玉简
    t=c.t; zgx(c,0); a=sm_(.4,1.1,t); k=sm_(2.5,3.0,t)*(1-sm_(7.75,7.95,t))
    A(c,'hl2',.85,5.95,flip=True,eyes='open' if t>1 else 'half',look=(2,7) if t>.9 else (0,0),armR=-.3-.60*a,eR=-.4-1.15*a,handR=n_(yujian,'yj') if a>.3 else None,armL=.25,eL=-.4,tilt=.06*a)
    if k>.01: dim(c,1-.45*k,1+11*k); yj(c,k)
    gun_(c,32,32)
def yj(c,k):
    s='<defs><linearGradient id="y" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8ffe8"/><stop offset=".35" stop-color="#86dcb0"/><stop offset="1" stop-color="#2f9068"/></linearGradient></defs><g transform="rotate(-5 400 420)"><rect x="132" y="72" width="560" height="760" rx="36" fill="#123a2a" opacity=".45"/><rect x="120" y="50" width="560" height="760" rx="34" fill="#1f6a4c"/><rect x="120" y="44" width="560" height="752" rx="34" fill="url(#y)"/><rect x="152" y="76" width="496" height="688" rx="20" fill="none" stroke="#1f7a56" stroke-width="7" opacity=".8"/><path d="M170 110Q220 300 176 700" stroke="#fff" stroke-width="16" opacity=".4" fill="none" stroke-linecap="round"/>'
    for i,l in enumerate(('见到此人','快跑！')):
        for j,ch in enumerate(l): x=(530,305)[i]+(-5,6,-3,5)[j]; y=(190+j*160) if i==0 else (225+j*205); z=(150,196)[i]; s+=f'<text transform="translate({x} {y+z*.36:.0f}) rotate({(-5,4,-3,6)[j]})" font-family="Noto Serif CJK SC" font-weight="900" font-size="{z}" text-anchor="middle" fill="{("#123a2a","#b8182a")[i]}">{ch}</text>'
    im=_svg('yujian2',800,860,s+'</g>'); f=.86*(.88+.12*k); q=cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); c.post(lambda V:ov(V,q,960-q.shape[1]/2,455-q.shape[0]/2+60*(1-k),k))
@G1(31,'CSZ',CSL,(-.05,1.42,1.95,.05,1.18,6.2,1290),(.25,1.40,2.75,.45,1.20,6.2,1380),4.2)
def _(c):
    t=c.t; zgx(c,0); l=t>1.6; w=t>4.3; b=sm_(4.3,4.6,t)
    A(c,'hl2',.85+.12*b,5.95,walk=False,flip=True,eyes='open' if t<3.6 else 'half' if not w else 'wide',look=(2,7) if not l else (5,0),armR=-.9-.2*b,eR=-1.55,handR=n_(yujian,'yj'),armL=.25+.4*b,eL=-.4+1.6*b,fL='palm' if w else 'open',lean=-.10*b,brow=.4*b,sweat=t>4.7,tilt=.04*(l and not w))
    Z(c,-.95,6.15,eyes='happy' if 2.2<t<4.6 else 'open' if t<2.3 else 'wide',mouth='smile' if 2.2<t<4.8 else 'flat',look=(5,0),armR=-.2-1.6*sm_(2.3,2.7,t)*(1-sm_(4.6,5.0,t)),eR=-.35-.3*S_(t*9)*(2.5<t<4.7),fR='palm' if 2.4<t<4.9 else 'open',armL=.2)
    hao(c,.85+.12*b,HD+.10*math.exp(-max(0,t-4.2)*6)*(t>4.2),5.95,'0' if t<4.2 else '1',0 if t<4.2 else 2,54); gun_(c,32,32)
@G1(32,'CSZ',CSL,(-.20,1.55,.35,.25,1.25,7.2,1110),(.0,1.55,.95,.45,1.25,7.4,1160),5.8)
def _(c): # 拔腿就跑，冲进阵里，一道光，人没了
    t=c.t; u=sm_(.25,1.55,t); T1_=2.1; b=sm_(T1_-.2,T1_+.15,t)*(1-sm_(T1_+.7,T1_+1.5,t)); x=.97+.55*S_(u*3.14)+.08*u; z=5.95+2.75*u; y=.46*sm_(6.35,6.95,z)
    zgx(c,.35+.5*sm_(1.2,2.0,t)*(t<T1_+1),b)
    if t<T1_: A(c,'hl2',x,z,y=y,rear=u<.98 and t>.25,eyes='wide',flip=t>1.7,look=(3,0),sweat=True,lean=.16 if u<1 else 0,armR=-1.2 if u<1 else -.6,eR=-1.2,armL=1.0 if u<1 else .5,eL=1.0); H(c,x,z,1,2,46,y)
    c.F(lambda F,J:[puff(F,J,.95+.12*i,5.9+.35*i,min(1.,max(0,(t-.3-.13*i)/.8)),-1,7,.7,3+i) for i in range(4) if t>.3+.13*i and t<1.5+.13*i])
    r=sm_(.5,.9,t); Z(c,-.95,6.15,eyes='wide',mouth='flat',look=(6,0),armR=-.25-1.25*r*(1-sm_(3.4,4.2,t)),eR=-.3,fR='palm' if .1<r and t<3.6 else 'open',armL=.2,lean=.06*r)
    flash(c,.55*max(0,1-abs(t-T1_)/.22)); gun_(c,32,32)
@G1(33,'CSZ',CSL,(-.60,1.42,2.0,-.40,1.22,6.4,1260),(-.45,1.50,.30,.0,1.40,7.,1130),4.6)
def _(c): # 只剩你一个，手里捡起他掉的玉简
    t=c.t; zgx(c,.35*(1-sm_(1.5,4.2,t))); d=sm_(2.2,3.0,t)
    Z(c,-.95,6.15,eyes='open' if t<4.4 else 'half',mouth='flat',look=(6,0) if t<2.2 else (0,5),armR=-.2,eR=-.35,armL=.2,eL=.35,tilt=.06*d,lean=.04*d)
    gun_(c,32,33 if t>3.6 else 32,.3,3.7)
if __name__=='__main__': run(sys.modules[__name__])
