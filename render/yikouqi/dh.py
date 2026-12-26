# -*- coding: utf-8 -*-
"""照动画剧情补的八场，软动作。python3 dh.py one 图 秒 | grid 图 起 止 隔 | seg 起帧 止帧 文件
马车 0 | 爬崖 5.6 | 野狼帮 15 | 吃药 24.6 | 房顶 32.8 | 捡瓶 40.2 | 床空 47.2 | 铁奴 53.2 | 完 60"""
from dh_ren import *
import ruan,dong
from dong import *
from lib6 import jian,pg_
Z=[5.6,15.,24.6,32.8,40.2,47.2,53.2,60.]; S0=[0]+Z; SEC=Z[-1]; shijian(Z,[]); lib6.TOTAL=99.; hg=hong_(); B=lambda t,a,b,d=.3:U_(t,a,d)*(1-U_(t,b,d))
_f=people.LOOK['ztie']['faceExtra']; _f2=people.LOOK['ztie2']['faceExtra']
def ba(P,O,ink,G,E): P('M29 -15L32 11M26 -4l9 -2.5M27 4l9 -2.5',None,'#c0574a',2.6) # 眼角那道疤
def tb(P,O,ink,G,E): _f(P,O,ink,G,E); ba(P,O,ink,G,E)
def tb2(P,O,ink,G,E): _f2(P,O,ink,G,E); ba(P,O,ink,G,E)
people.CAST['ztieb']=people.CAST['ztie']; people.LOOK['ztieb']=dict(people.LOOK['ztie'],faceExtra=tb)
def daoq(P,O,ink,G,E): jian(-45)(P,O,ink,G,E)
def daoz(P,O,ink,G,E): jian(-100)(P,O,ink,G,E)
def daox(P,O,ink,G,E): jian(-15)(P,O,ink,G,E)
def shu_(P,O,ink,G,E): P('M-15 44Q-10 34 4 36Q20 38 24 47Q16 58 2 58Q-12 56 -15 44Z','#a8506a',ink,2); P('M-10 44Q-4 38 4 39L6 55Q-6 55 -10 44Z','#f2b04c',ink,1.2) # 烤红薯
def yaop(P,O,ink,G,E): P('M-3 34h8v7q9 4 9 13q0 9 -13 9q-13 0 -13 -9q0 -9 9 -13Z','#6a4a8a',ink,2); P('M-5 30h12v6h-12Z','#c8372c',ink,1.6)
def denglong(P,O,ink,G,E): P('M0 44L0 58',None,'#5a4030',3); O(0,78,19,21,'#ff9c3c',ink,2.2); O(0,78,9,20,'#ffd27a',None,0); P('M-11 57h22v5h-22ZM-9 97h18v5h-18Z','#5a3426',ink,1.6)
def b_(n,fn,w,h,m): return lambda c:c.S.setdefault(n,(bake('dh_'+n,w,h,fn,3),m,m*h/w))
def _shu(g): g.shp(cr([[6,30],[30,8],[66,10],[92,30],[70,52],[30,54]],5,True),'#a8506a',4,INK); g.fill(cr([[18,30],[34,15],[48,14],[50,48],[32,47]],5,True),'#f2b04c')
def _yp(g): g.shp(cr([[36,30],[64,30],[92,62],[80,98],[20,98],[8,62]],5,True),'#6a4a8a',4,INK); g.shp(R4(32,8,68,30),'#c8372c',4,INK)
def _st(g): g.shp(cr([[8,40],[26,8],[66,6],[94,36],[78,74],[30,78]],3,True),'#8d8a80',5,INK); g.ln(cr([[28,26],[50,22],[66,34]],4),3,'#c9c6ba',.8,.1,.1)
sshu=b_('shu',_shu,100,62,.20); syp=b_('yp',_yp,100,106,.15); sst=b_('shi',_st,100,86,.30)
def hei(c,a): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,(34,22,20)),a,0)))
def fei(t,p,q,h): u=min(1,max(0,t)); return p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u+4*h*u*(1-u) # 抛物线
# ================= 0 马车上：分一块烤红薯，车一颠飞了 =================
ZC=lambda s:4.6+.55*s
@tk(0,0,0,1,'LU',MORN,[(0,u/5.6,R_(.0,1.72,ZC(u)-3.35,0,1.32,ZC(u),1250),2.95) for u in np.linspace(0,5.6,15)],dof=.7,every=.16)
def _(c):
    s=c.T; z=ZC(s); P=che3(c,0,z,0.,roll=z-4.,horse=False); j=.012*math.sin(s*11); b=lambda t0:.20*max(0,math.sin(math.pi*min(1,max(0,(s-t0)/.34)))); fly=2.35<s<3.05; hv=3.05<=s<3.75; gv=s<1.35; la=s>4.05; L=(1.04,0)
    X,_,Z_=P(-.62,-.62,0); c.M('ztie',X,Z_,y=.60+j+b(2.30),sit=True,size=.76,eyes='happy' if s<2.3 or la else 'wide',mouth='grin' if s<2.3 or la else 'o',armR=-.75-.75*U_(s,.35,.35)*(1-U_(s,1.5,.3))-1.2*B(s,2.35,3.2,.12),eR=-.8+.5*U_(s,.35,.35)*(1-U_(s,1.5,.3)),armL=-.6-1.1*B(s,2.35,3.2,.12),eL=-.9,handR=shu_ if gv else None,look=(4,0) if s<2.3 else (4,-8) if s<3.05 else (6,0),hy=2.2*math.sin(s*24)*la,tilt=.06*U_(s,.35,.3)*(s<2.2))
    X,_,Z_=P(-.80,.02,0); eat=B(s,1.65,2.25,.2); c.M('hlq',X,Z_,y=.60+j+b(2.34),sit=True,size=.70,handR=hong_(shu_) if 1.35<=s<2.35 or s>=3.75 else hg,eyes='half' if s<.8 else 'open' if s<1.7 else 'closed' if s<2.3 else 'wide' if s<3.2 else 'happy',mouth='frown' if s<.8 else 'smile' if s<1.7 else 'o' if s<3.2 else 'smile' if s<4.1 else 'grin',brow=.6*(s<.8),armR=-.75-.6*U_(s,1.1,.25)-.55*eat-1.1*B(s,2.35,3.0,.12),eR=-1.05+.6*B(s,1.0,1.5,.2)-.85*eat,armL=-.62-.9*B(s,2.35,3.,.12),eL=-.95,look=(-6,1) if s<1.7 else (0,3) if s<2.3 else (3,-8) if s<3.0 else (5,0),hy=2.*math.sin(s*22+1)*la)
    X,_,Z_=P(-.62,.66,0); c.M('lfk',X,Z_,y=.60+j+b(2.28),sit=True,size=.76,flip=True,eyes='closed' if s<1.7 else 'open' if s<2.3 else 'angry' if s<3.05 else 'happy',mouth='flat' if s<2.3 else 'teeth' if s<3.05 else 'grin',handR=shu_ if hv else None,armR=-.5-1.9*U_(s,2.80,.2)*(1-U_(s,3.3,.3))-.75*U_(s,3.3,.3)*(1-U_(s,3.85,.3)),eR=-1.2+.9*U_(s,2.80,.2)*(1-U_(s,3.85,.3)),armL=-.6,eL=-1.1,lean=-.08+.12*U_(s,2.8,.2),look=(0,0) if s<2.3 else (-3,-8) if s<3.05 else (4,0),hy=2.*math.sin(s*23+2)*la,tilt=-.08*(s<2.2))
    if fly: sshu(c); x,y=fei((s-2.35)/.70,(.22,1.18),(.40,1.62),.42); c.P('shu',x,z-.98,1.,y=y,rot=s*9)
    c.F(lambda F,J:[puff(F,J,s_*1.12,z-.7-1.1*u,u,s_,4,.42,k+(3 if s_>0 else 0)) for s_ in (-1,1) for k in range(3) for u in [((s*1.15+k/3)%1)] if s>.4 and u>.04]); jolt(c,2.32,8)
# ================= 1 爬崖：上面扔石头，韩立掉到张铁头上，张铁顶着他往上 =================
e=S0[1]
def pa(t,ph,on=1.): a=math.sin(t*4.2+ph); return dict(armR=-2.05-.42*a*on,eR=-.45+.2*a*on,armL=-1.75+.42*a*on,eL=-.35-.2*a*on,contact=0,ying=0,lean=.06)
hit=3.45; land=3.85; push=4.9
def yh(s): return 19.2+1.05*min(s,hit)/hit*1.6-(.52*ez((s-hit-.1)/.30)**2 if s>hit+.1 else 0)+1.05*max(0,min(1,(s-push)/2.9))
def yz(s): return 17.75+1.40*min(s,hit)/hit-.12*B(s,land,land+.5,.1)+1.05*max(0,min(1,(s-push)/2.9))
@tk(1,0,1,1,'LG',DAY,[(1,0,R_(1.6,18.6,5.6,.20,19.9,12.,1000),6.3),(1,.32,R_(1.3,19.6,7.0,.15,21.1,12.,1000),4.9),(1,.45,R_(1.0,20.0,7.7,.10,20.85,12.,1060),4.1),(1,.62,R_(.8,20.2,8.0,.10,20.85,12.,1080),3.8),(1,.80,R_(1.0,20.4,7.6,.20,21.5,12.,1050),4.4),(1,1,R_(1.2,20.2,7.0,.30,21.9,12.,980),5.0)])
def _(c):
    s=c.T-e; pt=dict(contact=0,ying=0); x=.05; Y=yh(s); z=LGZ(x,Y+.6)-.18; ph=s>push
    if s<hit: q=pa(s,0)
    elif s<land: q=dict(armR=-2.6,eR=-.1,armL=2.3,eL=.2,lean=-.1,**pt)
    elif not ph: q=dict(armR=-2.0,eR=-.4,armL=-.4,eL=-.5,lean=.05,**pt)
    else: q=pa(s*.9,0)
    c.M('hlq',x-.36,z-.05,y=Y,size=KID,handR=hg,eyes='strain' if s<2.6 else 'wide' if s<4.4 else 'open' if s<push else 'strain',mouth='teeth' if s<2.6 else 'o' if s<4.4 else 'frown' if s<push else 'teeth',sweat=1,brow=.5*(2.6<s<push),look=(0,-9) if 2.4<s<hit else (0,7) if land<s<push else (0,0),stL=.4,**q)
    y2=yz(s); z2=LGZ(x,y2+.6)-.18; q=pa(s*.8,1.7,1. if s<hit or ph else .15); sq=B(s,land,land+.35,.08)
    c.M('ztie',x-.34,z2-.20,y=y2,size=.80,eyes='strain' if s<hit else 'wide' if s<land else 'strain',mouth='teeth' if s<hit else 'o' if s<land else 'teeth',red=.55*U_(s,land,.4),sweat=1,look=(0,-8),hx=1.6*math.sin(s*34)*(land<s),hy=8*sq,**q)
    top=min(1,s/5.6); y3=20.0+2.75*top; x3=-2.10; up=s>5.6
    if not up: c.M('lfk',x3,LGZ(-1.7,y3+.6)-.2,y=y3,size=.80,eyes='strain' if s<2 else 'open',mouth='teeth' if s<2 else 'flat',look=(6,8) if s>hit else (0,-5),**pa(s*1.2,.6))
    else: v=ez((s-5.6)/.45); c.M('lfk',x3+.35*v,LGZ(-1.7,23.2)-.2+(.9)*v,y=y3+(YH+.05-y3)*v,size=.80,eyes='wide' if s<7 else 'angry',mouth='o',brow=.5*(s<7),armR=-1.2-.8*abs(math.sin(s*6)),eR=-.2,lean=.18*v,look=(6,9),contact=0,ying=0)
    for i,(n,x_) in enumerate((('tong0',-.55),('tong2',1.5))): th=i==0 and 2.1<s<3.0; c.M(n,x_,LGZ(x_,24)+.75,y=YH+.05,size=.78,flip=x_>0,eyes='happy',mouth='grin',armR=(-2.7 if s<2.65 else -.6) if th else -1.5-.7*math.sin(s*6+i*2)*(s>land or s<2),eR=-.3,hy=3*math.sin(s*20+i)*(s>land),look=(3,9))
    if 2.62<s<4.6: # 石头
        sst(c); a=min(1,(s-2.62)/(hit-2.62)); yy=YH+.6+(yh(hit)+1.05-YH-.6)*a*a; xx=-.45+.35*a; w=max(0,s-hit)
        c.P('shi',xx+1.7*w,LGZ(.05,min(yy,YH-.3))-.45-.6*w,1.25,y=yy+1.6*w-5.5*w*w,rot=s*7)
    def f(F,J):
        F.glow(1620,110,330,(150,225,255),.8*U_(s,1.,3.)); F.dot(1620,110,58,(215,250,255),U_(s,1.,3.),False); v=(s-hit)/.45
        if 0<v<1: burst(F,J,-.05,yh(hit)+1.05,11.2,v,1,.9,5)
        v=(s-land)/.5
        if 0<v<1: burst(F,J,-.25,yz(land)+1.35,11.0,v,-1,.8,7,GOLD)
    c.F(f); jolt(c,e+hit,7); jolt(c,e+land,6)
# ================= 2 采药被野狼帮堵住：张铁挨打留疤，厉飞雨杀到 =================
g=S0[2]; W0,W1,CL=1.75,2.95,4.75 # 狼来了、打张铁、刀撞刀
Kh=lian(0,'le')+K(0,hy=14.,lean=.30,bend=10.,aR=-1.0,eR=-.3,aL=-1.1,eL=-.3)+K(.45,hy=17.,sq=.92)+K(.62,hy=0.,lean=-.06,bend=0.,sq=1.08,aR=-2.4,eR=-.2,aL=-2.2,eL=-.3)+K(.85,sq=1.,hy=0.)+K(1.35,aR=-1.2,eR=-.7,aL=-1.0,eL=-1.2,mo=.3)+lian(W0,'pa')+jing(W0)+K(2.65,mo=.4,aR=-1.0,aL=.5)+K(W1+.1,lean=-.15,es=1.36,mo=.8)+K(3.7,lean=-.25,aR=-1.6,eR=-1.2,aL=-1.4,eL=-1.2,mo=.6)+zuo(4.15)+lian(4.2,'pa')+K(4.35,aR=-1.9,eR=-1.0)+K(5.2,aR=.7,aL=.7,mo=.6,psi=24.)+K(6.6,hy=0.,lean=.05,aR=-.3,aL=-.3)+lian(6.8,'le')+K(7.1,sq=1.06,aR=-2.4,aL=2.3,eR=-.2,eL=.2)+K(7.4,sq=.96)+K(7.7,sq=1.,aR=-1.8,aL=1.7)
H2=Yan('hlq',g,9.8,[(0,-1.0,5.9),(2.0,-1.0,5.9),(2.3,-1.25,5.9),(3.6,-1.25,5.9),(4.15,-1.85,5.9),(6.6,-1.85,5.9),(7.3,-1.55,5.9),(9.8,-1.55,5.9)],Kh,size=.80,face=[(0,1)],hold=[(0,hg,None),(.45,hg,lingz),(1.95,hg,None),(9,hg,None)],up=[(0,0),(1.90,0),(2.05,.22),(2.2,0),(7.0,0),(7.15,.16),(7.3,0),(9.8,0)],dou=[(4.3,5.6,.6)])
Kt=lian(0,'xiao')+K(0,aR=-.4,aL=-.3)+K(.62,sq=1.06,mo=.7,sm=1.,aR=-1.6,aL=-1.5)+lian(.8,'le')+K(1.35,aR=-.6,aL=-.4)+lian(W0+.05,'pa')+K(W0+.05,sq=.92)+K(W0+.2,sq=1.05)+lian(2.45,'xiong')+K(2.45,aR=-1.7,eR=-.1,aL=1.7,eL=.1,lean=.05)+zhuang(W1)+K(W1+.02,eo=0.)+zuo(3.35)+K(3.5,eo=0.,mo=.4,sm=-.9,aR=-2.0,eR=-1.7)+K(5.2,eo=1.,es=1.2)+K(6.7,hy=0.,lean=0.)+lian(6.9,'le')+K(6.9,aR=-.4,eR=-.3,sq=1.)+K(7.3,aR=-2.2,eR=-.4)+K(7.7,aR=-1.7)+K(8.1,aR=-2.2)
T2=[Yan(w,g,9.8,[(0,-.05,6.15),(2.35,-.05,6.15),(2.6,.05,6.1),(W1,.05,6.1),(3.35,-.85,6.25),(6.6,-.85,6.25),(9.8,-.85,6.25)],Kt,size=.88,face=[(0,-1),(1.85,1)],up=[(0,0),(W1,0),(W1+.18,.22),(3.35,0),(9.8,0)],hold=[(0,None,None)]) for w in ('ztie','ztieb')]
Kl0=lian(0,'xiong')+K(0,mo=0.,sm=.5,aR=-1.2,eR=-.3)+K(2.5,aR=-1.3)+K(W1-.28,aR=1.2,eR=-.4,lean=-.2,mo=.6)+K(W1-.02,aR=-1.75,eR=-.02,lean=.30,bend=8.,sq=1.05)+K(3.4,lean=.05,bend=0.,aR=-.8,eR=-.5,sq=1.)+daxiao(3.45,3,.2)+K(4.1,lean=0.,pitch=0.,eo=1.,mo=.6,sm=-.3,ba=1.2)+K(4.40,aR=-3.0,eR=-.5,lean=-.18,hy=6.)+K(CL,aR=-1.7,eR=-.1,lean=.20,hy=2.)+lian(CL+.1,'pa')+K(CL+.5,lean=.05,mo=.9)+zhuang(5.55)+K(5.9,eo=0.)
L0=Yan('lang0',g,9.8,[(0,3.6,6.0),(W0,3.6,6.0),(2.55,1.25,6.0),(W1-.05,1.0,6.0),(4.1,.75,6.0),(CL-.1,.0,6.0),(CL+.12,.25,6.0),(5.55,.25,6.0),(6.15,4.2,6.3),(9.8,4.6,6.3)],Kl0,size=1.0,face=[(0,-1)],hold=[(0,None,None),(3.95,daoq,None),(5.55,None,None)],up=[(0,0),(5.55,0),(5.85,.75),(6.15,.1),(9.8,0)],rot=[(5.55,0),(6.1,-2.2),(9.8,-2.4)])
def lk(x0,xa,tb_,z,n,sz,sd): # 另外两个：晃过来，看见头儿飞出去，掉头跑
    k=lian(0,'xiong')+K(0,aR=-.9,eR=-1.0,mo=0.,sm=.4)+daxiao(3.45+sd*.1,3,.2)+K(4.2,lean=0.,pitch=0.)+lian(5.65,'pa')+jing(5.65)+K(6.45,lean=.3,mo=.8,aR=-2.4,aL=-2.2,eR=-.2,eL=-.2)
    return Yan(n,g,9.8,[(0,x0,z),(W0+.1+sd*.12,x0,z),(2.8+sd*.1,xa,z),(6.35,xa,z),(tb_,5.2,z+.3),(9.8,5.6,z+.3)],k,size=sz,face=[(0,-1),(6.35,1)],up=[(0,0),(5.80,0),(5.95,.25),(6.1,0),(9.8,0)])
LX=[lk(4.4,2.15,7.7,7.0,'lang1',1.08,0),lk(4.9,1.2,7.9,7.7,'lang2',.96,1)]
Kf=lian(0,'hen')+K(0,lean=.35,aR=.8,eR=-.2,aL=1.4)+K(CL-.22,aR=-3.0,eR=-.3,lean=-.1)+K(CL,aR=-1.65,eR=-.05,lean=.28,sq=1.05,mo=.6,sm=-.5)+K(5.15,lean=.36,aR=-1.5,sq=.95)+K(5.38,aR=1.0,eR=-.4,lean=-.12,bend=-6.,sq=1.)+K(5.56,aR=-2.1,eR=-.02,lean=.34,bend=10.,sq=1.06)+K(6.2,lean=.08,bend=0.,sq=1.,aR=-1.0,mo=0.)+K(6.9,aR=-.5,eR=-.4,lean=0.)+lian(7.35,'le')+K(7.35,aR=-2.2,eR=-.9,sq=1.03)+K(7.55,sq=1.)
F2=Yan('lfy',g,9.8,[(0,-4.6,5.6),(4.05,-4.6,5.6),(CL-.03,-.62,5.6),(5.35,-.62,5.6),(5.56,-.28,5.6),(6.4,-.28,5.6),(7.1,.38,5.7),(9.8,.38,5.7)],Kf,size=.94,face=[(0,1),(7.25,-1)],hold=[(0,daoq,None),(6.9,daox,None),(7.3,None,None)])
@tk(2,0,2,.24,'SL',DAY,[(2,0,R_(-.55,.95,2.9,-.50,.86,6.,1330),3.1),(2,.16,R_(-.35,1.05,2.7,-.35,.90,6.,1330),3.3),(2,.24,R_(.2,1.25,2.0,.30,1.0,6.,1330),4.)],dof=.7,every=.16)
def _(c): lang_(c)
@tk(2,.24,2,1,'SL',DAY,[(2,.24,R_(.35,1.25,1.9,.35,1.0,6.,1330),4.1),(2,.33,R_(.10,1.15,2.3,.10,.95,6.,1330),3.7),(2,.44,R_(-.55,1.15,2.3,-.50,.95,6.,1330),3.7),(2,.50,R_(-.35,1.05,2.7,-.30,.92,6.,1330),3.2),(2,.57,R_(-.1,1.15,2.3,.1,.98,6.,1330),3.6),(2,.66,R_(.3,1.3,1.6,.45,1.05,6.,1330),4.3),(2,.80,R_(-.7,1.15,2.3,-.75,.95,6.,1330),3.6),(2,1,R_(-.75,1.10,2.6,-.85,.92,6.,1330),3.3)],dof=.7,every=.16)
def _(c): lang_(c)
def lang_(c):
    s=c.T-g; c.S.setdefault('lzh',(bake('dh_lzh',90,70,lambda q:(q.shp(cr([[10,40],[24,12],[64,12],[82,40],[46,58]],5,True),'#b8503a',4,INK),q.ln(cr([[22,36],[46,26],[70,36]],4),4,'#e8a878',.8,.1,.1)),3),.26,.20)); s<.45 and c.P('lzh',-.50,5.75,1.); [A.fang(c) for A in LX]; L0.fang(c); T2[int(s>W1+.05)].fang(c); H2.fang(c); s>4. and F2.fang(c)
    if 1.95<s<9: lzx,lzy=fei((s-1.95)/.5,(-.75,.8),(-.45,.02),.35); pass; c.P('lzh',lzx,5.5,1.,y=lzy,rot=min(1,(s-1.95)/.5)*6.28)
    def f(F,J):
        k=J(0,1,6)[1]; burst(F,J,-.15,1.28,5.9,(s-W1)/.45,-1,.9,4,GOLD); [puff(F,J,-.85,6.1,(s-3.35)/.6,d,6,.8,5+d) for d in (-1,1)]; [puff(F,J,-1.85,5.8,(s-4.18)/.6,d,5,.7,7+d) for d in (-1,1)]
        if 0<(s-CL)<.40: burst(F,J,-.05,1.35,5.5,(s-CL)/.40,1,1.0,3); lines(F,1-(s-CL)/.40,int(s*12),J(-.05,1.3,5.6)[0])
        v=(s-5.44)/.42
        if 0<v<1: u=ez(v/.3); trail(F,[J(-.25+1.2*math.cos(q),.95+1.05*math.sin(q),5.5)[0] for q in np.linspace(-1.1,-1.1+2.5*u,18)],k,(255,245,215),.95*(1-ez((v-.45)/.55)),.26)
        burst(F,J,.75,1.1,5.9,(s-5.56)/.45,1,1.0,8); [puff(F,J,x_,7.3,(s-6.5-i*.18)/.6,-1,6,.9,i) for i,x_ in enumerate((2.2,2.9,3.6,1.5))]
        if 4.05<s<CL: [puff(F,J,-4.4+i*.75,5.6,(s-4.1-i*.13)/.5,-1,4,.6,i) for i in range(5)]
    c.F(f); jolt(c,g+W1,8); jolt(c,g+CL,8); jolt(c,g+5.56,10)
# ================= 3 走着走着他栽倒了，掉出一瓶药 =================
k_=S0[3]
Kd=lian(0,'xiao')+K(0,aR=-2.2,eR=-.5,psi=-8.)+K(.25,aR=-1.8)+K(.5,aR=-2.2)+K(.85,aR=-.3,eR=-.3,psi=17.)+lian(1.1,'hen')+K(1.1,mo=.2,aR=-1.2,eR=-1.9,lean=.2,hy=6.)+K(1.55,lean=.32,hy=12.,eo=0.,mo=.5,sm=-.8)+K(1.95,lean=.1,eo=0.,mo=.3,hy=0.)
D1=Yan('lfy',k_,2.4,[(0,-.35,5.9),(1.0,.95,5.9),(1.5,1.25,5.9),(9,1.25,5.9)],Kd,size=.94,face=[(0,1)],hold=[(0,None,None)],rot=[(0,0),(1.75,0),(2.12,-1.5),(2.2,-1.4),(2.3,-1.5),(9,-1.5)],up=[(0,0),(1.75,0),(2.12,.36),(9,.36)],dou=[(1.15,1.75,.8)])
Kn=lian(0,'le')+K(0,aR=-1.9,eR=-.5)+K(.3,aR=-1.5)+K(.6,aR=-1.9)+K(1.0,aR=-.3)+lian(1.62,'pa')+jing(1.62)+K(2.75,lean=.30,hy=16.,mo=.4,aR=-.8,eR=-.4,bend=8.,aL=.1,eL=-.4)+K(3.05,aR=-.35,eR=-.1,lean=.45,bend=12.)+K(3.35,aR=-1.35,eR=-.9,lean=.12,bend=0.,mo=0.,hy=15.,psi=20.)+K(3.75,lean=.20)+K(4.05,sq=.92)+K(4.18,sq=1.08,es=1.34,br=.9,mo=.6,sm=-.7,lean=.02)+K(4.5,sq=1.)+K(5.3,mo=.2)+K(6.7,mo=0.,sm=-.5,ba=.4,es=1.,br=.4)+K(6.95,pitch=-.6,lean=.12)+K(7.15,pitch=0.,lean=.05)+K(7.35,pitch=-.6)+K(7.55,pitch=0.,sm=.3)
D2=Yan('hlq',k_,8.4,[(0,-1.9,6.0),(1.9,-1.9,6.0),(2.7,-.72,5.7),(9,-.72,5.7)],Kn,size=.80,face=[(0,1)],hold=[(0,hg,None),(3.08,hong_(yaop),None)],up=[(0,0),(1.78,0),(1.92,.18),(2.06,0),(9,0)])
@tk(3,0,3,1,'SL',DAY,[(3,0,R_(-.4,1.2,2.2,-.35,.98,6.,1330),3.8),(3,.22,R_(.10,1.15,2.5,.10,.90,6.,1330),3.6),(3,.38,R_(.10,1.05,2.6,.10,.74,6.,1330),3.3),(3,.52,R_(-.35,1.05,3.5,-.38,.86,6.,1330),2.4),(3,.60,R_(.0,1.05,2.95,.0,.78,6.,1330),2.9),(3,1,R_(.05,1.08,2.7,.02,.80,6.,1330),3.2)],dof=.8,every=.16)
def _(c):
    s=c.T-k_; D2.fang(c); wk=s>4.95; up=ez((s-4.95)/.4)
    if s<2.38: D1.fang(c)
    else:
        sh=U_(s,5.75,.25)*(1-U_(s,7.9,.3)); o=dict(size=.94,flip=False)
        if not wk: c.M('lfy',1.25,5.9,y=.36,sit=True,snap=1,rot=1.5,eyes='closed',mouth='flat',size=.94)
        else: c.M('lfy',1.25-.45*up,5.9,sit=True,snap=s<5.4,flip=s>5.4,y=.36*(1-up),rot=1.5*(1-up),eyes='half' if s<5.5 else 'wide' if s<5.8 else 'open',mouth='frown' if s<5.7 else 'flat',brow=.6,armR=-.6-1.55*sh,eR=-.7-1.25*sh,armL=-.5,eL=-.8,lean=.10*up,look=(5,0),sweat=1,size=.94)
    if 2.0<s<3.08: syp(c); u=min(1,(s-2.0)/.6); c.P('yp',.95-1.35*u,5.5,1.,y=.09*u+.25*math.sin(math.pi*min(1,u*1.3))*(u<.77),rot=-9*u)
    def f(F,J):
        [puff(F,J,.4+d*.4,5.8,(s-2.12)/.6,d,7,.9,5+d) for d in (-1,1)]
    c.F(f); jolt(c,k_+2.12,7); s>4.0 and hei(c,.16*U_(s,4.05,.3)*(1-U_(s,6.6,.8)))
# ================= 4 房顶：三个人看日头落山 =================
m=S0[4]
@tk(4,0,4,1,'SG',dict(DUSK),[(4,0,R_(4.75,5.55,8.4,5.0,5.10,12.,1330),3.0),(4,.45,R_(4.75,5.40,8.1,5.0,5.05,12.,1330),3.3),(4,1,R_(5.0,5.75,6.3,5.0,5.35,12.,1330),5.0)])
def _(c):
    s=c.T-m; y,z=4.30,11.9; hug=ez((s-3.9)/.6); w=math.sin((s-4.4)*2.4)*U_(s,4.4,.5); la=B(s,2.1,3.7,.2); fl=B(s,.4,1.9,.25)
    c.M('ztieb',4.02+.10*hug,z,y=y,size=.88,sit=True,contact=0,eyes='angry' if .5<s<1.8 else 'happy',mouth='teeth' if .5<s<1.8 else 'grin',red=.45*fl,armR=-.6-1.0*fl-.85*hug,eR=-.8-1.35*fl+.45*hug,armL=-.6+2.2*fl,eL=-.8-1.0*fl*0,lean=-.04+.05*w,tilt=.09*w,hy=3*math.sin(s*24)*la+1.5*math.sin(s*30)*fl,look=(4,0) if s<3.9 else (2,-4))
    c.M('hlq',5.0,z-.1,y=y,size=.80,sit=True,contact=0,handR=hg,eyes='open' if s<1.6 else 'happy',mouth='smile' if s<2.1 or s>4.2 else 'grin',armR=-.7,eR=-.9,armL=-.7,eL=-.9,lean=.05*w,tilt=.09*w,hy=3*math.sin(s*22+1)*la,look=(-6,0) if s<2.0 else (0,0) if s<4.4 else (3,-5))
    c.M('lfy',5.98-.10*hug,z,y=y,size=.90,sit=True,contact=0,flip=True,eyes='half' if s<2. else 'happy',mouth='smile' if s<2 else 'grin',armR=-.6-1.9*B(s,1.9,2.9,.2)-.85*hug,eR=-1.0+.5*B(s,1.9,2.9,.2)+.55*hug,fR='palm' if 1.9<s<3 else None,armL=.5,eL=.2,lean=-.10-.05*w,tilt=-.09*w,hy=3*math.sin(s*23+2)*la,look=(4,0) if s<4.4 else (-2,-5))
    c.F(lambda F,J:F.glow(1500,170,620,(90,170,255),.34)); hei(c,.10*U_(s,5.6,1.6))
# ================= 5 夜里提灯，树根底下摸出个发光的瓶子 =================
n=S0[5]; GX,GZ=.92,5.72
Kp=lian(0,'xiao')+K(0,sm=0.,aL=-1.35,eL=-.15,lean=.05,psi=20.)+K(1.35,hy=0.,sq=1.)+lian(1.45,'pa')+K(1.45,hy=12.,sq=.92,sm=-.3)+K(1.62,hy=-3.,sq=1.09,aR=-2.0,mo=.7)+K(1.95,hy=0.,sq=1.)+K(2.3,mo=.3,es=1.2,aL=-1.2,aR=-.3,ly=2.)+K(3.0,hy=16.,lean=.35,bend=8.,aR=-.8,eR=-.2,mo=.2)+K(3.0,aL=-2.0,eL=.0)+K(3.35,hy=18.,lean=.58,bend=14.,aR=-1.25,eR=-.02,sq=.95)+K(3.7,lean=.55,aR=-1.2)+K(4.05,aL=-1.4,eL=-.15,hy=12.,lean=.10,bend=0.,aR=-1.55,eR=-.55,sq=1.05,es=1.34,mo=.6,sm=0.,br=.7)+K(4.3,sq=1.)+K(4.9,aR=-1.75,eR=-.75,pitch=.25)+lian(5.35,'le')+K(5.35,hy=0.,sq=1.06,mo=.5)+K(5.55,sq=1.)
P5=Yan('hlq',n,7.2,[(0,-2.6,5.95),(1.4,-.75,5.95),(2.3,-.75,5.95),(3.0,-.02,5.92),(9,-.02,5.92)],Kp,size=.80,face=[(0,1)],hold=[(0,hg,denglong),(3.65,hong_(pingz),denglong)],up=[(0,0),(1.62,0),(1.76,.16),(1.9,0),(9,0)])
@tk(5,0,5,1,'LN',dict(NIGHT,lamps=[(.92,.35,5.4,.55,.95,.60,2.0),(.1,.8,5.4,.25,.55,.95,1.7)]),[(5,0,R_(-.6,1.15,2.2,-.55,.90,6.,1330),3.8),(5,.20,R_(.05,1.15,2.3,.10,.85,6.,1330),3.7),(5,.44,R_(.40,1.0,2.9,.42,.68,6.,1330),3.1),(5,.60,R_(.30,1.05,3.3,.22,.84,6.,1330),2.6),(5,1,R_(.28,1.10,3.55,.20,.96,6.,1330),2.35)],dof=.7,every=.16)
def _(c):
    s=c.T-n; c.S['lvping']=(bake('qx_lvping',80,120,ping_(0),4),.17,.255); got=s>=3.65; p=1+.10*math.sin(s*3.4)
    P5.fang(c); hx,hy=shou(P5,c.T,float(np.interp(min(7,s),P5.g,P5.X)),0.)
    def f(F,J):
        k=J(0,1,5.9)[1]
        if not got: F.glow(*J(GX-.12,.20,GZ)[0],k*.75*p,(150,255,190),.50); F.glow(*J(GX-.12,.20,GZ)[0],k*.24,(190,255,215),.35)
        else: F.glow(*J(hx+.03,hy+.02,5.8)[0],k*.62*p,(150,255,190),.50)
        x=float(np.interp(s,P5.g,P5.X)); F.glow(*J(x+.55,.60,5.8)[0],k*.42,(90,175,255),.34)
        burst(F,J,hx,hy+.05,5.6,(s-4.05)/.5,1,.6,5) if 4.05<s<4.55 else None
    c.F(f); tree(c.w,'pine',1.42,6.5,c.cam,c.out,1.)
    if not got: c.P('lvping',GX-.12,GZ,1.25,rot=.25)
    for i,(a,b) in enumerate(((.62,1.30),(1.05,1.75))): pass
import qixuan
def wn_build(): # 夜里的屋子：窗纸不透光
    import world; old=qixuan.t_lattice; old(); q=cv2.imread('T_lattice.png',-1); q=np.dstack([(q[...,:3]*np.array([.60,.44,.33])).astype(np.uint8)]+([q[...,3]] if q.shape[2]==4 else [])); N_=world.reg('lattice_ye',world._pm(q)); qixuan.t_lattice=lambda *a:N_
    try: return qixuan.wu_build()
    finally: qixuan.t_lattice=old
lib6.SETS6['WN']=(wn_build,wind3.grab(lambda w,S,cam:[]))
# ================= 6 跑回来给张铁看，床空着 =================
r=S0[6]
Kr=lian(0,'le')+K(0,aR=-2.0,eR=-.3,lean=.12)+K(1.15,sq=.94,hy=4.)+K(1.3,sq=1.04,hy=0.,lean=0.,aR=-1.9)+K(1.75,mo=.5)+lian(2.0,'xiao')+K(2.0,sm=0.,psi=22.)+K(2.3,br=.4,es=1.15,mo=.2,sq=.97,aR=-1.2,eR=-.5)+K(2.5,sq=1.)+K(3.55,lean=.20,aL=-1.15,eL=-.1,mo=0.,sm=-.5,br=.8,pitch=-.2)+K(4.2,lean=.14)+K(4.7,lean=.05,aL=-.2,eL=-.4,aR=-.5,eR=-.7,pitch=-.7,sm=-.8,eo=.55,hy=3.)
R6=Yan('hlq',r,6.2,[(0,-2.3,3.75),(1.2,-.25,3.75),(2.6,-.25,3.75),(3.3,.12,3.75),(9,.12,3.75)],Kr,size=.80,face=[(0,1),(2.02,-1),(2.42,1)],hold=[(0,hong_(pingz),None)])
@tk(6,0,6,1,'WN',dict(WUL,amb=(.62,.52,.44),lamps=[(-.1,1.2,3.7,.24,.40,.26,3.)]),[(6,0,R_(-.25,1.30,.55,-.15,.98,4.6,1200),3.7),(6,.25,R_(.0,1.30,.85,.10,.98,4.6,1200),3.4),(6,.55,R_(.25,1.28,.95,.45,.95,4.6,1200),3.2),(6,1,R_(.35,1.40,.45,.45,1.0,4.6,1200),3.9)],every=.16)
def _(c):
    s=c.T-r; R6.fang(c); x=float(np.interp(s,R6.g,R6.X)); hx,hy=shou(R6,c.T,x,0.); fd=float(np.interp(s,[0,2.0,2.05,2.4,2.45],[1,1,1,1,1]))
    c.F(lambda F,J:F.glow(*J(hx+.03,hy,3.7)[0],210,(150,255,190),.55)); hei(c,.10+.16*U_(s,4.2,1.2))
# ================= 7 师父领回一个铁奴，说张铁回家了 =================
q0=S0[7]
Ka=lian(0,'xiao')+K(0,aR=-.3,aL=-.2,br=.5,sm=.2)+K(1.9,psi=24.,lean=.08,es=1.2)+K(2.2,lean=.16,hy=-3.,psi=26.,tilt=.12)+K(2.6,lean=.02,psi=12.,tilt=-.12)+K(2.95,lean=0.,tilt=0.,hy=0.,psi=18.,aR=-1.2,eR=-.3,mo=.4)+K(3.5,mo=0.,aR=-1.0)+K(4.5,sm=-.7,br=.8,aR=-.4,pitch=-.2)+K(5.35,lean=.06,psi=24.,ly=-3.,pitch=.3,es=1.2)
A7=Yan('hlq',q0,6.9,[(0,-1.15,4.2),(9,-1.15,4.2)],Ka,size=.84,face=[(0,1)],hold=[(0,hg,None)])
Kb=lian(0,'xiao')+K(0,aR=-.4,aL=-.3)+K(1.8,lean=0.)+K(3.3,sm=1.,eo=0.,aR=-1.5,eR=-.9)+K(3.55,aR=-2.1,eR=-.4,eo=-1.,mo=.4,sm=1.,mw=1.1)+sum([K(3.75+i*.22,aR=-1.8)+K(3.86+i*.22,aR=-2.15) for i in range(3)],[])+K(4.6,aR=-.6,eR=-.9,mo=0.)+K(5.4,eo=.7,sm=.7,ba=.5)
B7=Yan('mo2',q0,6.9,[(0,2.6,4.4),(1.7,.45,4.4),(9,.45,4.4)],Kb,size=TALL,face=[(0,-1)])
Kc=K(0,sq=1.)+K(5.0,tilt=0.,lean=0.)+K(5.6,tilt=-.10,lean=.05)+K(9,tilt=-.10)
C7=Yan('tienu',q0,6.9,[(0,4.6,4.9),(.4,4.6,4.9),(3.1,1.80,4.9),(9,1.80,4.9)],Kc,size=JU,face=[(0,-1)])
@tk(7,0,7,1,'MW',MWL,[(7,0,R_(-.25,1.35,.6,-.30,1.10,4.2,1130),3.6),(7,.30,R_(.15,1.40,.50,.20,1.14,4.2,1130),3.8),(7,.60,R_(-.10,1.35,.85,-.05,1.10,4.2,1130),3.3),(7,.78,R_(.25,1.42,.65,.45,1.18,4.2,1130),3.6),(7,1,R_(.35,1.38,.85,.60,1.22,4.2,1130),3.3)],every=.16)
def _(c):
    s=c.T-q0; C7.fang(c); B7.fang(c); A7.fang(c); c.F(lambda F,J:[puff(F,J,3.2-1.4*i/2,4.8,(s-.95-i*.62)/.5,1,4,.6,i) for i in range(3)])
    for i in range(3): jolt(c,q0+.95+i*.62,3)
if __name__=='__main__': chu(sys.argv,SEC)
