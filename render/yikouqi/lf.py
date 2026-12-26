# -*- coding: utf-8 -*-
"""救厉飞雨，反被刀架脖子（原著第 21 章）。10.9 秒。python3 lf.py one|grid|seg"""
from qixuan import *
import ruan
from dong import *
from lib6 import jian,pg_
from d2 import ye
S1=10.9; SEC=16.3; shijian([S1,SEC],[]); lib6.TOTAL=99.; hg=hong_(); B=lambda t,a,b,d=.3:U_(t,a,d)*(1-U_(t,b,d))
def daoz(P,O,ink,G,E): jian(-45)(P,O,ink,G,E)
def daox(P,O,ink,G,E): jian(-20)(P,O,ink,G,E)
yp=hong_(pg_(-.75))
Kl=lian(0,'hen')+K(0,hy=26.,sq=.9,lean=.1,aR=.5)+K(.05,hy=-4.,sq=1.12,aR=-2.3,eR=-.4,lean=-.1)+K(.20,aR=-1.93,eR=-.02,lean=.20,sq=.97,hy=4.,ba=1.4,mo=.35,sm=-.6)+K(.55,mo=0.,sq=1.,lean=.16)+K(1.3,lean=.20,aR=-1.96)+K(3.15,ba=.3,psi=22.,pitch=-.35,br=.3,lean=.12)+K(3.55,ba=0.,es=1.2,br=.7,mo=.25,sm=0.)+K(3.85,aR=-.35,eR=-.3,lean=0.,es=1.)+K(4.2,aR=-.1)+lian(4.25,'le')+K(4.3,aL=2.35,eL=.9,tilt=-.12)+sum([K(4.45+i*.2,aL=2.15,tilt=-.08)+K(4.55+i*.2,aL=2.45,tilt=-.14) for i in range(3)],[])+K(5.05,aL=-.1,eL=-.3,tilt=0.,aR=-.9,eR=-1.2)+K(5.28,aR=-1.42,eR=-.05,lean=.10)
L1=Yan('lfy',4.92,6.1,[(0,.72,5.9),(.12,.72,5.9),(.25,.60,5.9),(6.2,.60,5.9)],Kl,size=.96,face=[(0,-1)],hold=[(0,daoz,None),(3.95,daox,None),(4.95,None,None)],up=[(0,0),(.04,0),(.14,.16),(.25,0),(6,0)])
Kh=K(0,br=.4,sm=-.2)+K(1.5,lean=.12)+K(3.0,lean=.10,aR=-1.0,eR=-.8)+K(3.25,aR=-1.45,eR=-.05,lean=.18,pitch=-.4)+K(3.95,aR=-.3,eR=-.4,lean=0.,pitch=0.)+lian(4.15,'le')+K(4.2,mo=0.,aL=-2.1,eL=-1.3,tilt=.08)+sum([K(4.35+i*.16,aL=-2.2)+K(4.43+i*.16,aL=-1.95) for i in range(3)],[])+lian(5.06,'pa')+K(5.06,sq=.88,hy=6.,tilt=0.,aL=.2,eL=0.)+K(5.18,sq=1.10,hy=-3.,lean=-.20,bend=-6.,aR=-2.35,eR=-.25,aL=2.3,eL=.25,es=1.38,mo=.7,pitch=.25)+K(5.6,mo=.12,ly=2.5,lx=1.5,sq=1.,hy=0.)+K(6.3,mo=.3)+K(6.8,aR=-.85,eR=-1.75,mo=0.,sm=-.3)+K(7.35,aR=-1.05,eR=-.55,sm=.7,mo=.2,mw=1.2,ly=0.,lean=-.12)+K(8.75,es=1.,br=.3,lean=0.,bend=0.,aL=.1,eL=0.,pitch=0.)+K(9.0,eo=0.,mo=.4,sm=0.,hy=5.,lean=.08)+lian(9.45,'le')+K(9.45,hy=0.,mo=.3)+K(9.95,aR=-.9,eR=-1.2)+K(10.18,aR=-1.42,eR=-.05,lean=.12)
H1=Yan('hlq',0,11.2,[(0,-3.6,6.0),(1.45,-3.2,6.0),(2.85,-.52,6.0),(5.1,-.52,6.0),(5.25,-.66,6.0),(9.4,-.66,6.0),(9.9,-.50,6.0),(11.3,-.50,6.0)],Kh,size=.90,face=[(0,1)],hold=[(0,hg,None),(3.0,hong_(yao1),None),(3.72,hg,None),(7.05,yp,None),(9.7,hg,None)],up=[(0,0),(5.06,0),(5.15,.10),(5.26,0),(11,0)],dou=[(5.3,8.6,.9)])
@tk(0,0,0,.462,'SL',DAY,[(0,0,R_(.9,1.35,1.0,.75,.95,6.,1300),5.1),(0,.20,R_(.55,1.15,1.7,.40,.80,6.,1330),4.5),(0,.462,R_(.25,1.05,2.7,.12,.82,6.,1330),3.4)],dof=.7,every=.16)
def _(c): chang(c)
@tk(0,.462,0,1,'SL',DAY,[(0,.462,R_(.15,1.05,2.9,.05,.86,6.,1330),3.2),(0,.50,R_(-.05,1.12,3.7,-.18,1.02,6.,1330),2.4),(0,.66,R_(-.02,1.12,3.95,-.12,1.02,6.,1330),2.2),(0,.80,R_(.0,1.12,3.4,.0,.95,6.,1330),2.7),(0,1,R_(.05,1.25,2.4,.02,.92,6.,1330),3.6)],dof=.8,every=.16)
def _(c): chang(c)
def chang(c):
    s=c.T; dn=s>1.55
    if s<4.92:
        x,z,_,w_,_=way(c,(0,0,2.6,6.2),(0,1.4/S1,.80,6.0)); o=dict(size=.96,flip=True,eyes='strain' if s<3.85 else 'closed',mouth='teeth' if s<3.8 else 'flat',sweat=int(s<4.1))
        if not dn: c.M('lfy',x,z,walk=w_,lean=.24+.10*math.sin(s*5),armR=-1.2,eR=-1.4,armL=.3,**o)
        else: tr=1-U_(s,3.9,.4); c.M('lfy',.72,6.0,sit=True,armR=-1.15+.4*U_(s,3.4,.2)-1.2*B(s,3.6,3.9,.12)+.5*U_(s,4.0,.3),eR=-1.2,armL=-.6,eL=-1.,lean=.18*tr,hx=1.3*math.sin(s*37)*tr,tilt=.10*tr,**o)
    else: L1.fang(c)
    H1.fang(c)
    if 1.1<s<4.92: v=min(1,(s-1.1)/.5); c.P('dao',1.35,5.85,1.,y=.05+.7*(1-v)*(1-v),rot=.1+2.5*(1-v))
    ye(c,-3,3.5,6.8,9,s,seed=7)
    def f(F,J):
        [puff(F,J,.8,5.9,(s-1.58)/.6,d,6,.7,4+d) for d in (-1,1)]
        v=(s-5.0)/.42
        if 0<v<1: u=ez(v/.3); trail(F,[J(.62+1.15*math.cos(q),.86+.95*math.sin(q),5.8)[0] for q in np.linspace(1.5,1.5+1.62*u,18)],J(0,1,6)[1],(255,245,215),.95*(1-ez((v-.45)/.55)),.24)
        if 0<(s-5.16)<.30: lines(F,1-(s-5.16)/.30,int(s*12),J(-.6,.85,5.9)[0])
        g=(s-5.6)%1.5/.5
        if 5.4<s<8.3 and g<1: p=J(-.25-.35*g,.835,5.8)[0]; F.glow(*p,46*math.sin(math.pi*g),(255,255,245),.9*math.sin(math.pi*g))
        burst(F,J,.05,.82,5.8,(s-10.28)/.45,1,.35,4,GOLD)
    c.F(f); jolt(c,5.16,8); jolt(c,10.28,3)
# ================= 夜里练剑：头一剑把自己带倒，最后一剑成了 =================
def ji(P,O,ink,G,E): jian(-62)(P,O,ink,G,E)
CUT=[(.70,0),(2.75,1),(3.35,2),(4.15,3)] # 几秒劈下去
pi_=lambda t,big=1.:K(t-.26,aR=-3.0,eR=-.5,lean=-.20*big,hy=6.,aL=.9,sq=.96,bend=-8.)+K(t-.02,aR=-.75,eR=-.05,lean=.36*big,hy=9.,aL=1.5,sq=1.04,bend=9.)
Kj=lian(0,'hen')+K(0,mo=0.,ba=.8,aR=-1.2,eR=-.2)+pi_(.70,1.5)+K(.86,lean=.75,eo=0.,mo=.7,ba=0.,br=.8,aL=2.1)+K(1.05,lean=-.2,bend=0.)+zuo(1.22)+K(1.3,eo=1.,es=1.25,mo=.2,aR=-.7)+K(1.65,psi=22.,es=1.,sm=-.7,mo=0.)+K(2.12,hy=0.,lean=0.,ba=1.2,br=-.2,aR=-1.0,aL=.2,bend=0.)+pi_(2.75)+pi_(3.35)+K(3.62,hy=0.,lean=0.,bend=0.)+K(3.80,hy=15.,sq=.88)+pi_(4.15,1.2)+K(4.55,hy=0.,lean=0.,bend=0.,sq=1.,aR=-.5,aL=-.1)+lian(4.65,'le')+K(4.65,mo=.4)
J1=Yan('hlz',S1,5.6,[(0,-1.0,6.1),(.60,-1.0,6.1),(.80,-.45,6.1),(1.2,.0,6.1),(2.2,.0,6.1),(2.60,-.7,6.1),(2.80,-.25,6.1),(3.2,-.25,6.1),(3.4,.15,6.1),(3.80,.10,6.1),(4.2,.72,6.1),(5.7,.72,6.1)],Kj,size=.93,face=[(0,1)],hold=[(0,ji,None)],up=[(0,0),(.92,0),(1.06,.14),(1.22,0),(3.86,0),(4.02,.42),(4.18,0),(5.6,0)])
Kk=lian(0,'xiao')+K(0,aR=-1.0,eR=-1.4,aL=-1.0,eL=-1.4,lean=-.04)+K(.95,es=1.2,mo=.4)+daxiao(1.35,4,.22)+lian(2.45,'xiao')+K(2.45,lean=0.,pitch=0.,aR=-1.0,eR=-1.4,aL=-1.0,eL=-1.4)+K(4.15,es=1.3,br=.8,mo=.5,sm=.2,lean=-.10)+lian(4.6,'le')+sum([K(4.6+i*.18,aR=-1.35,eR=-.9,aL=-1.0,eL=-1.2)+K(4.69+i*.18,aR=-1.0,eR=-1.2,aL=-1.35,eL=-.9) for i in range(5)],[])
J2=Yan('lfy',S1,5.6,[(0,2.35,6.6),(9,2.35,6.6)],Kk,size=.98,face=[(0,-1)])
@tk(1,0,1,1,'LN',dict(NIGHT,amb=(.90,.82,.76)),[(1,0,R_(.55,1.20,2.2,.45,.95,6.2,1330),4.),(1,.30,R_(.75,1.05,2.6,.70,.82,6.2,1330),3.6),(1,.55,R_(.80,1.15,2.5,.75,.95,6.2,1330),3.7),(1,1,R_(1.15,1.12,3.0,1.20,.98,6.2,1330),3.2)],every=.16)
def _(c):
    s=c.T-S1; J2.fang(c); J1.fang(c); X=lambda t:float(np.interp(t,J1.g,J1.X))
    def f(F,J):
        for t,i in CUT:
            v=s-t-.02
            if 0<v<.42: u=ez(v/.13); k=1.25 if i==3 else 1.; x=X(t); F_=[J(x+.05+k*1.15*math.cos(q),.92+k*1.05*math.sin(q),6.0)[0] for q in np.linspace(2.3,2.3-2.6*u,18)]; trail(F,F_,J(0,1,6)[1],(255,240,205),.95*(1-ez((v-.18)/.24)),.26 if i==3 else .20)
        [puff(F,J,.05,6.0,(s-1.24)/.6,d,6,.8,4+d) for d in (-1,1)]; [puff(F,J,.75,6.0,(s-4.18)/.6,d,8,1.,6+d) for d in (-1,1)]
        v=(s-4.24)/.5
        if 0<v<1: burst(F,J,1.45,.75,5.9,v,1,.8,5)
    c.F(f); t,a,b=c.S['leaf']
    if 3.1<s<5.4: # 一片落叶，劈成两半
        cut=s>4.24; y=2.0-1.25*min(1,(s-3.1)/1.02); w=max(0,s-4.24)
        for d in ((-1,1) if cut else (0,)): c.w.bill(t,1.42+d*.55*min(1,w*2.2),5.95,a*(2.6 if not cut else 1.7),b*(2.6 if not cut else 1.7),c.cam,y=max(.02,y-.9*w*w-.1*w),rot=(s*2 if not cut else s*2+d*3*w),piv=(0,b),fl=0,out=c.out)
    jolt(c,S1+1.22,5); jolt(c,S1+4.24,7)
if __name__=='__main__': chu(sys.argv,SEC)
