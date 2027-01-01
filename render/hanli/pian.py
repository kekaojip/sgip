# -*- coding: utf-8 -*-
"""《假如萧炎的三年之约，换韩立替他去》整片。秒数跟录音走。python3 pian.py one 图 秒 | grid 图 起 止 隔 | seg 起帧 止帧 名"""
import json,os
from fj import *
import kit,film
from ren import *
from film import jolt
from yunlan import DZ
_pf,_rg=puff,ring
YT=[TE]
LJ=lambda J:(lambda x,y,z:J(x,y+YT[0],z))
def puff(F,J,*a,**k): _pf(F,LJ(J),*a,**k)
def ring(F,J,*a,**k): _rg(F,LJ(J),*a,**k)
SEC=109.4; AL=json.load(open('align.json')); CL=AL['clauses']
def zimu(): # 字幕：同一句里短的并一起
    o=[]; i=0
    while i<len(CL):
        k,s,a,b=CL[i]; j=i+1
        while j<len(CL) and CL[j][0]==k and len(s)+len(CL[j][1])+1<=14 and not(len(s)==2 and CL[i][1]==s and k in(1,5,12,16)): s+='，'+CL[j][1]; b=CL[j][3]; j+=1
        o.append([a-.05,b+.12,s]); i=j
    for p,q in zip(o,o[1:]): p[1]=q[0] if q[0]-p[1]<.35 else p[1]
    return o
shijian([SEC-.62],zimu()); kit.SH.clear(); _i=[0]
def S(t0,t1,st,li,cams,dof=.5,**k): # 一个镜头；cams [(秒,相机,对焦)]
    def dec(fn0):
        def fn(c): YT[0]=TE if st=='YL' else 0.; fn0(c); c.F(lambda F,J:YT.__setitem__(0,TE if st=='YL' else 0.)) if 0 else None
        kit.SH.append(dict(t0=t0,t1=t1,b=0,set=st,li=li,cams=cams,A=cams[0][2],fn=fn,hud=None,fade=k.get('fade',0.),dof=dof,every=.32,jie=False)); return fn
    return dec
E=lambda c,a,d=.4:float(ES((c.T-a)/d)); inn=lambda c,a,b:a<=c.T<b
def pai(c,A,w=None,h=.02): x,y,z=A.tou(c); mingpai(c,w or A.who,x,z,y,h)
JK=-.26
def go(c,*L,pz=()):
    for A in L:
        A.fang(c)
    for A in (pz or L): pai(c,A)
def dazi(c,n,t0,d=1.15): # 换境界：屏幕上方闪一下大字
    u=c.T-t0
    if not 0<=u<d: return
    s=JING[n]; col=JC[n]
    def f(V):
        im=kit.pic(('dz',n),620,300,lambda g:(g.add(f'<path d="M30 168Q120 108 320 118Q520 104 592 150Q560 214 330 214Q110 226 30 168Z" fill="#141c2a" fill-opacity=".72"/>'),g.add(f'<text x="310" y="222" font-family="Noto Serif CJK SC" font-weight="900" font-size="190" letter-spacing="26" text-anchor="middle" fill="{col}" stroke="#101826" stroke-width="16" paint-order="stroke">{s}</text>')),1.)
        k=1+.5*max(0,1-u/.14)**2; a=min(1,u/.08,(d-u)/.22); q=cv2.resize(im,None,fx=k,fy=k) if k>1.01 else im; ov(V,q,960-q.shape[1]/2,150-q.shape[0]/2+28,a)
    c.post(f)
from kit import ov
def yan(F,J,t,P,z=7.7,Y0=TE): # 一团团炸开的烟：t 秒，P [(x,y,半径,种子)]
    for x,y,r,s in P:
        u=t-.05*s%.2
        if u<=0 or u>2.6: continue
        g=out3_(u/.5)*(1+.18*u); a=min(1,(2.6-u)/1.3); p,k=J(x+.1*u*(1 if s%2 else -1),Y0+y+.16*u,z); q=np.random.RandomState(s); R=r*g
        for j in range(9): b=j*.7+.25*u; F.dot(p[0]+k*R*.55*math.cos(b),p[1]+k*R*.5*math.sin(b),k*R*q.uniform(.42,.6),(150,178,200),.34*a,False); F.dot(p[0]+k*R*.5*math.cos(b)-k*.06,p[1]+k*R*.45*math.sin(b)-k*.08,k*R*.40,(214,232,242),.38*a,False)
out3_=lambda x:1-(1-min(1,max(0,x)))**3
def fei(c,x,z,y,s=1.,rot=0.,key=-.1): t,a,b=c.S['feij']; c.w.bill(t,x,z,a*s,b*s,c.cam,y=y,rot=rot,piv=(0,b*s*.5),fl=32,key=key,out=c.out)
BAN='ban'
# ---------- 1 开场：萧炎让位，韩立上来 ----------
A1=Ren('xy',0,3.5,-.6,8.7,[(0,'生气'),(1.35,'快走',dict(fl=-1,su=1.3))],y=TE,zou=[(0,-.6,8.7),(1.45,-.6,8.7),(3.4,-5.4,10.6)],lian=lian_((0,'nu'),(1.6,'ping')),hold=[(0,jie_,None)])
A2=Ren('nl',0,3.5,1.9,8.5,[(0,'听人说')],fl=-1,y=TE,lian=lian_((0,'ping'),(2.1,'meng')),hold=[(0,jianx(20),None)])
A3=Ren('hz1',0,3.5,-5.2,7.2,[(0,'快走',dict(su=1.15))],y=TE,lian=lian_((0,BAN)))
@S(0,3.3,'YL',YD,[(0,R_(0,2.3,-2.6,0,1.75,9.,1180),8.4),(3.3,R_(-.5,2.05,.6,-.5,1.62,8.6,1230),7.2)],.3)
def _(c):
    luo(c); M(c,'ys',0,BZ-.1,y=BH,size=1.10,eyes='half',armR=-.3); go(c,A1,A2,A3,pz=(A1,A2,A3) if c.T<1.5 or c.T>2.6 else (A2,A3)); hongd(c); kan(c,np.arange(-7.,7.1,1.0),'open','flat',16.5)
# ---------- 2 山脚 ----------
B1=Ren('hz1',3.3,8.1,-1.25,6.0,[(3.3,'张望'),(8.35,'听人说')],lian=lian_((3.3,BAN)),gai=[(6.7,8.2,dict(psi=46.,pitch=.05,lean=.10)),(8.4,9.5,dict(aR=-1.05,eR=-.55)),(9.55,10.5,dict(aR=-1.42,eR=-.12,lean=.12))],hold=[(8.45,qians,None),(9.6,xins,None),(10.45,None,None)])
B2=Ren('tf',3.3,8.1,3.9,6.3,[(3.3,'走',dict(su=.9)),(9.1,'听人说'),(10.55,'走',dict(fl=1,su=1.2))],fl=-1,lian=lian_((3.3,'ping'),(9.5,'xiao')),gai=[(9.9,10.9,dict(aR=-1.3,eR=-.2))],hold=[(10.4,xins,None)],zou=[(3.3,7.2,6.3),(7.2,5.2,6.3),(9.3,.72,6.3),(10.55,.72,6.3),(11.5,1.7,7.2)])
def shan(c):
    qiyan(c,1,B1.a[0]+.05,6.05,0); [M(c,f'yd{i}',x,9.4,0,flip=x>0,eyes='angry',mouth='frown',handR=jianx(150),armR=-.9,eR=-.9) for i,x in ((0,-2.3),(1,2.5))]; go(c,B1,B2)
@S(3.3,8.35,'SJ',YD,[(3.3,R_(.7,1.3,-.4,.1,2.9,9,1000),6.4),(5.6,R_(.6,1.35,.3,0,2.4,9,1060),5.7),(8.3,R_(.1,1.4,1.1,-.35,1.8,9,1150),4.9)])
def _(c): shan(c); dazi(c,1,3.42)
@S(8.35,11.2,'SJ',YD,[(8.35,R_(.1,1.4,2.3,-.15,1.28,6.2,1330),3.8),(11.1,R_(.15,1.4,2.6,.0,1.28,6.2,1330),3.6)])
def _(c): shan(c)
# ---------- 3 认输，两清 ----------
C1=Ren('zl0',11.2,4.9,-.55,8.0,[(11.2,'听人说'),(15.0,'发火')],y=TE,lian=lian_((11.2,'ping'),(13.5,'jing'),(14.7,'hou')),gai=[(11.3,13.15,dict(aR=-.95,eR=-1.05,aL=-.85,eL=-1.15)),(13.15,16.3,dict(aR=-1.42,eR=-.08))],hold=[(11.2,xins,None),(13.25,None,None)])
C2=Ren('nl',11.2,4.9,1.7,8.4,[(11.2,'听人说'),(14.6,'吓一跳')],fl=-1,y=TE,lian=lian_((11.2,'ping'),(14.4,'jing')))
@S(11.2,16.05,'YL',YD,[(11.2,R_(.35,1.95,3.0,.1,1.72,9,1330),5.),(13.3,R_(.3,1.9,3.5,.15,1.65,9,1330),4.6),(14.5,R_(.25,1.62,5.1,.33,1.34,7.8,1330),2.8),(15.4,R_(.25,1.62,5.1,.33,1.34,7.8,1330),2.8),(16.0,R_(.1,1.8,4.2,-.1,1.6,8,1330),3.9)])
def _(c):
    k=E(c,13.15,.3)
    if k>.02: c.P('xinm',.34,7.78,.25+.75*k,y=Y+.62+.25*(1-k),fl=0,key=-.35,rot=-.05+.02*math.sin(c.T*5))
    if c.T>14.7: douqi(c,'zl0',-.55,8.0,TE,E(c,14.7,.35),True)
    go(c,C1,C2); M(c,'zl1',-1.95,8.9,eyes='wide',mouth='o',look=(4,2)); M(c,'zl2',2.9,9.2,flip=True,eyes='half',mouth='frown'); kan(c,(-5,-4,-3,-.4,.7,3.9,5),'wide','o',15.8)
# ---------- 4 钉信，追人 ----------
D1=Ren('zl0',16.05,3.9,-2.2,5.1,[(16.05,'快走',dict(su=1.3)),(16.75,'发火',dict(yuan=1)),(18.9,'张望',dict(yuan=1,fl=1))],fl=-1,y=TE,lian=lian_((16.05,'nu'),(17.9,'hou'),(19.0,'meng')),zou=[(16.05,-2.3,5.1),(16.8,-4.0,5.0),(17.6,-4.0,5.0),(18.4,-3.8,5.0),(20,-3.8,5.0)],gai=[(16.3,16.82,dict(aR=-3.1,eR=-.3,lean=-.2)),(16.82,17.5,dict(aR=-2.35,eR=-.02,lean=.16)),(17.95,18.8,dict(aR=.0,aL=1.5,eL=.05))],hold=[(16.05,xins,None),(16.9,None,None)])
D2=[Ren(f'yd{i}',17.9,2.1,-5.0+i*-.8,z,[(17.9,'跑',dict(su=1.15))],y=TE,lian=lian_((17.9,'nu')),hold=[(17.9,jianx(-60),None)]) for i,z in ((0,7.6),(1,8.4),(2,7.1))]
@S(16.05,19.85,'YL',YD,[(16.05,R_(-3.0,1.95,.9,-3.7,1.72,5.1,1120),4.1),(17.6,R_(-3.3,1.95,1.3,-3.9,1.72,5.1,1120),3.7),(18.3,R_(-2.4,1.95,.4,-3.0,1.72,6,1080),5.),(19.8,R_(-2.3,1.95,.3,-2.9,1.72,6,1080),5.)],.6)
def _(c):
    if c.T>=16.88: xinq(c)
    jolt(c,16.88,7); D1.fang(c)
    if c.T>17.9: [a.fang(c) for a in D2]
    pai(c,D1); c.F(lambda F,J:burst(F,J,-4.75,TE+1.72,4.6,(c.T-16.88)/.5,-1,.6,3,GOLD))
# ---------- 5 筑基：剑到鼻尖，一摞符 ----------
F1=Ren('hz2',19.85,8.4,-1.25,7.6,[(19.85,'等人',dict(yuan=1)),(23.6,'听人说',dict(yuan=1))],y=TE,lian=lian_((19.85,BAN),(23.55,'meng'),(24.3,BAN)),gai=[(23.45,24.35,dict(lean=-.24,pitch=.3,aR=.35,aL=.5)),(24.3,24.62,dict(aR=1.0,eR=-.6,lean=-.18)),(24.62,26.4,dict(aR=-1.62,eR=-.03,lean=.2))],hold=[(24.3,fus,None),(24.85,None,None)])
F2=Ren('nl',19.85,8.4,4.6,7.7,[(19.85,'张望',dict(yuan=1)),(21.9,'跑',dict(su=1.2)),(23.3,'听人说',dict(yuan=1)),(25.45,'踉跄',dict(yuan=1,su=1.3)),(27.0,'张望',dict(yuan=1))],fl=-1,y=TE,lian=lian_((19.85,'nu'),(25.4,'yao'),(26.9,'jing')),zou=[(19.85,3.6,7.8),(21.9,3.6,7.8),(23.35,-.06,7.65),(25.45,-.06,7.65),(26.1,2.0,8.0),(28.3,2.1,8.0)],gai=[(22.2,25.5,dict(aR=-1.86,eR=-.04)),(25.5,26.3,dict(aR=-2.3,aL=1.4,lean=-.36)),(26.7,28.2,dict(pitch=.7))])
@S(19.85,28.1,'YL',YD,[(19.85,R_(.4,1.95,1.6,.7,1.72,8.6,1230),6.),(22.,R_(.4,1.95,2.0,.6,1.7,8.6,1250),5.6),(23.5,R_(-.5,1.85,3.6,-.45,1.72,8.6,1330),4.),(24.5,R_(-.5,1.85,3.5,-.4,1.72,8.6,1330),4.1),(25.3,R_(-.1,1.85,2.6,.3,1.78,8.6,1330),5.),(28.,R_(0,1.85,2.3,.5,1.95,8.6,1330),5.3)])
def _(c):
    qiyan(c,2,-1.25,7.65,k=.55+.45*E(c,24.2,.4)); douqi(c,'nl',F2.tou(c)[0]+.05,7.95,k=.5+.5*E(c,21.9,.5)*(1-E(c,25.5,.3)),yi=c.T<25.4); go(c,F1,F2); kan(c,(-4.6,-3.4,-2.2,-1,.9,3.5,4.6)); dazi(c,2,19.9)
    t,a,b=c.S['yinj']
    if c.T<26.55:
        hx_,hy_,_=F2.shou(c); k=E(c,22.0,.3); c.w.bill(t,hx_-.02,F2.tou(c)[2]-.12,a*.92,b*.92,c.cam,y=hy_-b*.46,ax=.12,flip=True,rot=-(1-k)*1.2+JK*k,piv=(0,b*.46),fl=32,key=-.3,out=c.out)
    else:
        u=c.T-26.55; c.w.bill(t,1.25+1.5*u,7.4,a,b,c.cam,y=Y+1.7+5.0*u-2.4*u*u,rot=u*11,piv=(0,.16),fl=32,key=-.3,out=c.out)
    jolt(c,25.5,10); jolt(c,25.75,7); jolt(c,26.55,5)
    def f(F,J):
        u=c.T-24.72
        for i in range(8): # 甩出去的符：一张张散开，黄纸红字
            v=u-.045*i
            if 0<v<.85-.04*i:
                p,k=J(-.55+(1.0+.16*i)*v*1.3,Y+1.0+(.9*((i*5)%8)/7-.35)*v*1.5,7.45); r=.5*math.sin(i*2+v*6); s=.35+.65*abs(math.cos(i*1.3+v*7)); w,h=k*.052*s,k*.105
                ro=lambda x,y_:(p[0]+x*w*math.cos(r)-y_*h*math.sin(r),p[1]+x*w*math.sin(r)+y_*h*math.cos(r)); F.poly([ro(x*1.25,y_*1.12) for x,y_ in ((-1,-1),(1,-1),(1,1),(-1,1))],(40,70,90),1,False); F.poly([ro(x,y_) for x,y_ in ((-1,-1),(1,-1),(1,1),(-1,1))],(130,220,250),1,False); F.rib([ro(.35*math.sin(q*5),q) for q in np.linspace(-.7,.7,8)],k*.016,(40,50,200),1,False,ta=.05,tb=.05)
        yan(F,J,c.T-25.5,((.25,.75,.62,3),(.75,1.25,.60,4),(.05,1.45,.5,5),(.95,.55,.55,6),(.5,1.85,.45,7),(-.4,.6,.5,8),(1.4,1.2,.5,9)))
        for i,(x,y_) in enumerate(((.4,1.1),(.8,.7),(.15,1.5),(.9,1.4),(.3,.6))): burst(F,J,x,Y+y_,7.4,(c.T-25.5-.13*i)/.55,1,.95,3+i,GOLD)
        burst(F,J,.9,Y+1.2,7.3,(c.T-26.55)/.4,1,.6,9)
    c.F(f)
# ---------- 6 云山一巴掌，拍空 ----------
G1=Ren('ys',28.1,4.,4.6,10.5,[(28.1,'听人说',dict(yuan=1)),(31.0,'张望',dict(yuan=1))],fl=-1,y=TE+3.3,size=1.1,up=[(28.1,4.5),(28.45,4.5),(29.1,0),(32,0)],lian=lian_((28.1,'hou'),(31.1,'meng')),gai=[(29.3,29.95,dict(aR=-2.15,eR=-.1,lean=-.2)),(29.95,31.1,dict(aR=-1.1,eR=-.03,lean=.34)),(31.15,32,dict(lean=.3,pitch=-.5))])
G2=Ren('nl',28.1,4.,-4.4,9.5,[(28.1,'听人说',dict(yuan=1)),(30.3,'吓一跳',dict(yuan=1))],y=TE,lian=lian_((28.1,'ping'),(28.5,'jing')),gai=[(28.6,30.2,dict(pitch=.6))])
G3=Ren('hz2',28.1,4.,-.3,8.4,[(28.1,'张望',dict(yuan=1))],y=TE,lian=lian_((28.1,BAN),(28.7,'meng')),gai=[(28.6,30.5,dict(pitch=.75,psi=25.))])
@S(28.1,31.95,'YL',YD,[(28.1,R_(.3,1.5,-1.5,.5,3.0,9.,1060),8.),(31.9,R_(.3,1.55,-1.9,0,2.6,9.,1080),8.)],.35)
def _(c):
    jolt(c,28.5,8); jolt(c,30.72,14)
    if c.T>28.5: douqi(c,'ys',4.6,10.5,TE+3.3+float(np.interp(c.T,[28.45,29.1],[4.5,0])))
    u=(c.T-29.95)/.75; a=1-E(c,31.05,.45)
    if u>0 and a>.02: v=min(1,u)**2.2; c.w.bill(c.S['juz'][0],-.1+1.7*(1-v),8.2,5.6,6.4,c.cam,y=Y-.1+8.5*(1-v),rot=-.62,piv=(0,3.2),fl=32,key=-.1,out=c.out,op=a)
    if c.T>28.5: G1.fang(c); pai(c,G1)
    G2.fang(c); pai(c,G2)
    if c.T<30.45: qiyan(c,2,-.3,8.45); G3.fang(c); pai(c,G3)
    kan(c,(-7,-6,-5,4.2,5.2,6.2,7.2))
    def f(F,J):
        burst(F,J,4.7,Y+6.6,10.6,(c.T-28.5)/.7,1,1.8,4); yan(F,J,c.T-28.5,((4.2,5.8,.9,3),(5.3,6.4,.9,4),(4.8,7.0,.8,5)),10.7); puff(F,J,-.3,8.3,(c.T-30.4)/.6,-1,12,1.2,2)
        [puff(F,J,-.5+d*.6,7.4,(c.T-30.7)/1.3,d*2.6,40,2.3,s) for d,s in ((1,3),(-1,4),(1,6),(-1,7))]; u_=1-min(1,max(0,(c.T-29.95)/.9))
        0<u_<1 and [F.rib([J(-.5+x+2.6*u+.4,Y+4.2+8*u_+u*3,8.3)[0] for u in np.linspace(0,1,8)],13,(255,246,226),.8,False,ta=.1,tb=.9) for x in (-2.2,-1.2,0,1.1,2.1)]
    c.F(f)
# ---------- 7 石头少了，人在三十里外 ----------
@S(31.95,33.8,'YL',YD,[(31.95,R_(1.3,1.6,2.9,2.25,.98,5.7,1330),2.9),(33.8,R_(1.5,1.5,3.5,2.3,.9,5.7,1330),2.3)],.8)
def _(c):
    n=5-sum(c.T>t for t in (32.35,32.7,33.05)); hongd(c,n); kan(c,(2.5,3.5,4.5,5.5))
    c.F(lambda F,J:[puff(F,J,2.33+dx,5.5,(c.T-t)/.5,1,7,.5,i) or gl_dian(F,J,2.33+dx,TE+.3,5.5,c.T-t) for i,(t,dx) in enumerate(((32.35,.2),(32.7,-.12),(33.05,.34)))])
def gl_dian(F,J,x,y,z,u): 0<u<.35 and burst(F,J,x,y,z,u/.35,1,.3,5)
@S(33.8,37.45,'CY',YD,[(33.8,R_(-3.6,.72,1.9,-3.2,.72,6,1330),4.1),(37.45,R_(4.5,.72,2.1,4.9,.72,6,1330),3.9)])
def _(c):
    x=float(np.interp(c.T,[33.8,37.45],[-3.9,5.0])); y=.30+.07*math.sin(c.T*6); mingpai(c,'hz2',x+.93,6.0,y,1.12); HN(c,2,x,6.0,y,pai=0,rot=-1.22+.05*math.sin(c.T*5),tilt=-.85,armR=-2.9,eR=-.05,armL=.25,eL=-.9,handL=hongs,eyes='open',look=(3,-1) if c.T<35.6 else (-4,-1),contact=0)
    def f(F,J):
        for i in range(16): q=np.random.RandomState(i+int(c.T*12)); y_=.12+q.rand()*1.25; x_=x-.75-q.rand()*.6; F.rib([J(x_-u*(1.1+1.5*q.rand()),y_,5.9)[0] for u in np.linspace(0,1,8)],9*q.uniform(.5,1.2),(250,255,246),.7,False,ta=.05,tb=.9)
        for k in range(9): t=math.floor((c.T-33.8)/.16)*.16+33.8-k*.16; t>33.8 and puff(F,J,float(np.interp(t,[33.8,37.45],[-3.9,5.0]))-.3,6.,(c.T-t)/1.4,-1,7,1.,k+int(t*6))
    c.F(f)
# ---------- 8 结丹：被围，七十二把剑 ----------
HP=[('zl0',-2.7,7.6),('zl1',-3.5,9.2),('zl2',-1.5,10.0),('zl1',1.4,10.0),('zl2',3.3,9.2),('zl0',2.7,7.5)]
H1=Ren('hz3',37.45,7.2,0,8.3,[(37.45,'等人',dict(yuan=1)),(38.9,'张望',dict(yuan=1)),(40.6,'听人说',dict(yuan=1))],y=TE,lian=lian_((37.45,BAN)),gai=[(40.75,41.05,dict(aR=.9,aL=-.9,lean=-.12)),(41.05,42.0,dict(aR=-2.35,eR=-.1,lean=.08))])
def _el(i,n,x,z):
    d=1 if x<0 else -1; t=38.75+.1*i; return Ren(n,38.6,6.2,x-d*5.5,z,[(38.6,'跑',dict(su=1.15)),(t+1.25,'张望',dict(yuan=1,qi=.6*i)),(43.1,'害怕',dict(yuan=1,qi=.3*i,su=.6))],fl=d,y=TE,zou=[(38.6,x-d*5.5,z+.3),(t,x-d*5.5,z+.3),(t+1.3,x,z),(45,x,z)],lian=lian_((38.6,'hou'),(40.3,'nu'),(42.2,'pa')),gai=[(39,43.1,dict(aR=-1.4,eR=-.15)),(43.0,45,dict(pitch=.55))],hold=[(38.6,jianx(-60),None)],dou=[(43.3,45,.5)])
H2=[_el(i,*p) for i,p in enumerate(HP)]
def jian72(c,t0,t1,t2,src,top=3.1,lo=1.95): # 从袖子里飞出来，散开，落到各人头顶
    q=np.random.RandomState(2); n=0; u=c.T-t0
    if u<0: return
    for r in range(6):
        for i in range(12):
            x=-4.7+i*.85+(r%2)*.4; z=7.2+r*.7; d=(n*7%72)/72*.55; v=E(c,t0+d,.55); w=E(c,t1+.1*q.rand(),t2-t1); yy=top+q.uniform(-.2,.3); y=yy+(lo-.1+.05*r-yy)*w+.02*math.sin(c.T*3+n); j=q.uniform(-.04,.08); n+=1
            if v<=.01: continue
            X=src[0]+(x-src[0])*v; Z=src[2]+(z-src[2])*v; yb=src[1]+(y-src[1])*v+1.2*math.sin(math.pi*v)*.6; fei(c,X,Z,yb+j,1.,(1-v)*(2.2 if x<0 else -2.2))
@S(37.45,44.6,'YL',YD,[(37.45,R_(0,2.3,1.6,0,1.75,9,1230),6.7),(39.,R_(0,2.5,.5,0,1.8,9,1180),7.8),(40.9,R_(0,2.5,.5,0,1.85,9,1180),7.8),(42.4,R_(.2,2.3,-.5,0,2.3,9,1130),8.6),(44.5,R_(.3,2.45,.4,0,2.05,9,1180),7.6)],.3)
def _(c):
    qiyan(c,3,0,8.35,k=.6+.4*E(c,40.9,.4)); M(c,'nl',-1.9 if 0 else 1.75,7.0,sit=True,flip=True,eyes='strain',mouth='frown',armR=-.4,armL=-.5) if c.T<38.95 else None
    if c.T>38.7: [douqi(c,a.who,a.tou(c)[0],a.a[1]+.1,TE,.8*E(c,39.2,.4)) for i,a in enumerate(H2) if i in (0,1,4,5)]; [a.fang(c) for a in H2]; pai(c,H2[0])
    H1.fang(c); pai(c,H1); jian72(c,41.12,43.1,43.55,(.35,TE+1.6,8.2)); dazi(c,3,37.5); jolt(c,43.5,5); kan(c,(-6,-5,-4,4,5,6))
    c.F(lambda F,J:([F.glow(*J(-4.2+i*1.2,Y+2.6,8.5)[0],150,(190,255,205),.20*E(c,42,.5)) for i in range(8)],ring(F,J,0,8.2,(c.T-41.1)/.7,3.2,QI,1.,.1)))
I1=Ren('hz3',44.6,4.6,1.0,6.3,[(44.6,'捡起',dict(su=.95,yuan=1,qi=.0))],y=TE,lian=lian_((44.6,BAN)),hold=[(46.3,hongs,None)],gai=[(47.3,49.3,dict(psi=-20.,pitch=.1))])
@S(44.6,49.1,'YL',YD,[(44.6,R_(.9,2.4,.6,.3,1.8,9,1230),6.),(46.2,R_(.9,2.1,2.0,.75,1.55,8,1280),4.5),(48.9,R_(.9,2.0,2.6,.85,1.6,8,1300),3.9)],.5)
def _(c):
    for i,(n,x,z) in enumerate((('zl0',-2.9,8.9),('zl1',-1.7,9.7),('zl2',-.5,9.0),('zl1',.7,10.0),('zl2',2.2,9.3),('zl0',3.3,9.0))): c.M(n,x,z,y=Y,blink=1.,eyes='wide',mouth=['teeth','o'][i%2],sweat=1,flip=x>1.3,armR=-1.05,eR=-.4,handR=jianx(-60),armL=-.3,look=(0,-5) if c.T<47.4 else (3 if x<1 else -3,2))
    mingpai(c,'zl0',-2.9,8.9,Y,1.8); q=np.random.RandomState(2)
    for r in range(5):
        for i in range(12): fei(c,-4.6+i*.83+(r%2)*.4,8.2+r*.7,Y+1.86+q.uniform(-.04,.1)+.04*r+.015*math.sin(c.T*3+i+r))
    qiyan(c,3,1.0,6.35,k=.8); I1.fang(c); pai(c,I1); hongd(c,5-sum(c.T>t for t in (46.2,46.5,46.8)),1.95,6.35)
# ---------- 9 元婴：云山来拦，剑阵罩山，倒茶 ----------
J1=Ren('ys',49.1,6.2,-2.0,8.4,[(49.1,'听人说',dict(yuan=1)),(51.3,'吵架',dict(yuan=1))],y=TE,size=1.1,up=[(49.1,5.),(50.3,4.2),(51.2,.5),(56,.5)],lian=lian_((49.1,'nu'),(52.2,'hou')),gai=[(52.3,55.4,dict(aR=-2.05,eR=-.05,lean=-.06))])
J2=Ren('hz4',49.1,6.2,1.5,8.2,[(49.1,'等人',dict(yuan=1)),(53.0,'听人说',dict(yuan=1))],fl=-1,y=TE,lian=lian_((49.1,BAN)),gai=[(50.2,51.4,dict(pitch=.4)),(53.7,55.4,dict(aR=-.62,eR=-.02,lean=.24))])
@S(49.1,55.1,'YL',YD,[(49.1,R_(.2,1.9,1.5,0,2.1,8.8,1230),6.8),(51.3,R_(.1,1.95,2.3,-.1,1.85,8.8,1260),6.),(53.6,R_(.2,1.9,2.9,-.1,1.85,8.8,1280),5.4),(55.,R_(.5,1.9,2.9,.4,1.7,8.8,1280),5.4)])
def _(c):
    qiyan(c,4,1.5,8.25,k=.62); douqi(c,'ys',-2.0,8.5,TE+float(np.interp(c.T,[49.1,50.3,51.2],[5,4.2,.5])),.8); J1.fang(c,contact=0) if 0 else J1.fang(c); J2.fang(c); pai(c,J1); mingpai(c,'hz4',1.5,8.2,TE,2.12)
    [M(c,f'zl{i}',x,11.2,pai=0,flip=x>0,eyes='angry',mouth='frown') for i,x in enumerate((-3.6,-.4,3.4))]; dazi(c,4,49.18); jolt(c,54.35,6)
    c.F(lambda F,J:([ring(F,J,1.2,7.9,(c.T-54.3-.18*i)/.9,4.5,QI,1.,.11) for i in range(3)],burst(F,J,1.05,TE+.1,7.9,(c.T-54.3)/.5,1,.7,4)))
@S(55.1,57.05,'YL',dict(YD,amb=(1.0,1.0,.86)),[(55.1,R_(0,2.5,-1.2,0,2.8,10,930),8.),(57.,R_(0,2.5,-2.6,0,3.6,10,880),9.4)],.15)
def _(c):
    g=E(c,55.15,.9); qiyan(c,4,1.2,7.4); HN(c,4,1.2,7.4,flip=True,ph=2.78,armR=-.7,eR=-.02,armL=-.2,lean=.24); M(c,'ys',-2.4,9.4,y=Y+1.2,size=1.10,eyes='wide',mouth='o',sweat=1,armR=-2.1,eR=-.1,armL=.9,contact=0,ying=0); kan(c,np.arange(-9,9.1,1.0),z=16.4); [M(c,f'zl{i}',x,11.,flip=x>0,eyes='wide',mouth='o',sweat=1) for i,x in enumerate((-4.4,3.2,4.4))]
    for i in range(26):
        a=i/26*6.283; x,z=11*math.cos(a),12+9*math.sin(a)
        if z>5 and abs(x)>6.6: fei(c,x,z,.5-3.5*(1-E(c,55.1+.02*i,.4))+.25*math.sin(i*2.),2.3)
    def f(F,J):
        R,H=12.5,10.5; pt=lambda a,b:J(R*math.cos(b)*math.cos(a),H*math.sin(b),11+R*math.cos(b)*math.sin(a))[0]; top=.03+1.54*g
        for i in range(16):
            a=i/16*6.283
            if math.sin(a)>=-.3: B_=[pt(a,b) for b in np.linspace(.02,top,26)]; F.rib(B_,6,(165,225,120),.85,False,ta=.02,tb=.02); F.rib(B_,10,(150,235,130),.5,ta=.02,tb=.02)
        for b in (.03,.36,.72,1.06): b<top and F.rib([pt(a,b) for a in np.linspace(-.25,math.pi+.25,50)],6,(170,230,130),.8,False,ta=.02,tb=.02)
        g>.9 and F.glow(*pt(0,1.57),230,(190,255,190),.35*min(1,(g-.9)*10)); ring(F,J,1.2,7.3,(c.T-55.1)/1.2,5.,QI,1.,.12)
    c.F(f)
def zhen2(P,O,ink,G,E_): G('rotate(56 0 44)'); zhen(P,O,ink,G,E_); E_()
K1=Ren('ys',57.05,7.3,-1.05,8.0,[(57.05,'听人说',dict(yuan=1)),(60.5,'解释',dict(yuan=1,su=.8))],y=TE,size=1.1,lian=lian_((57.05,'pa'),(58.95,'xiao')),gai=[(57.0,58.85,dict(aR=-1.95,eR=-.06,lean=.1,psi=17.)),(58.85,59.35,dict(aR=-.5,eR=-1.0,lean=.08)),(59.35,60.75,dict(aR=-1.18,eR=-.1,lean=.22,aL=-.9,eL=-.9)),(60.75,61.8,dict(lean=.3,aL=-1.3,eL=-.2,aR=-.8,eR=-.8)),(61.8,64.6,dict(lean=.16,aR=-.75,eR=-1.0,aL=-.6,eL=-1.1))],hold=[(59.15,chahu,None)],dou=[(57.2,58.8,.8)])
K2=Ren('hz4',57.05,7.3,1.0,7.9,[(57.05,'听人说',dict(yuan=1))],fl=-1,y=TE,lian=lian_((57.05,BAN)),gai=[(59.3,64.6,dict(aL=-1.2,eL=-.2)),(61.85,63.15,dict(aR=-1.5,eR=-.7,pitch=-.1)),(63.15,64.6,dict(aR=lambda T:-1.5+.05*np.sin(T*13),eR=-1.2,pitch=-.35))],hold=[(59.4,None,chaz),(61.95,zhen,chaz),(63.1,None,chaz)])
@S(57.05,64.3,'YL',YD,[(57.05,R_(.1,1.85,3.9,-.2,1.75,9,1330),4.1),(59.2,R_(.1,1.85,4.3,-.05,1.68,9,1330),3.8),(61.8,R_(.2,1.82,4.5,.1,1.62,9,1330),3.6),(63.9,R_(.45,1.78,4.9,.55,1.55,8.6,1330),3.1)])
def _(c):
    qiyan(c,4,1.0,7.95,k=.55); douqi(c,'ys',-1.05,8.1,TE,.75*(1-E(c,58.7,.5))+.02) if c.T<59.2 else None; K1.fang(c); K2.fang(c); pai(c,K1); pai(c,K2); [M(c,f'zl{i}',x,10.4,flip=x>0,pai=0,eyes='wide',mouth='o',look=(0,2)) for i,x in enumerate((-2.9,0,2.9))]; kan(c,(-5,-4,4,5))
    if c.T>63.1:
        a,b=K2.shou(c),K2.shou(c,1)
        def q(F,J): p,k=J(a[0],a[1],a[2]-.1); r,_=J(b[0]-.06,b[1]+.02+.02*math.sin(c.T*13),b[2]-.1); C=[p+(r-p)*u for u in np.linspace(0,1,8)]; F.rib(C,k*.045,(50,45,40),1,False,ta=.01,tb=.15); F.rib(C,k*.024,(252,250,244),1,False,ta=.01,tb=.15)
        c.F(q)
# ---------- 10 化神：没人敢来，全宗抱腿 ----------
L1=Ren('hz5',64.3,4.1,0,8.2,[(64.3,'等人',dict(yuan=1)),(65.9,'伸懒腰',dict(yuan=1,su=1.5,qi=.5))],y=TE,lian=lian_((64.3,BAN),(66.3,dict and 'yao'),(67.2,BAN)))
@S(64.3,68.25,'YL',BIAN5,[(64.3,R_(0,2.2,.8,0,2.1,9,1130),7.5),(68.2,R_(0,2.0,2.4,0,1.85,9,1230),5.9)],.4)
def _(c):
    qiyan(c,5,0,8.25,k=.8); L1.fang(c); pai(c,L1); dazi(c,5,64.4); [M(c,f'zl{i%3}',x,11.6+.3*(i%2),pai=0,flip=x>0,eyes='wide',mouth='teeth',sweat=1,armR=-.6,eR=-1.2,armL=-.5,eL=-1.2) for i,x in enumerate((-4.6,-3.6,-2.7,2.7,3.6,4.6))]; mingpai(c,'zl0',-4.6,11.6,TE,1.8); kan(c,(-7,-6,-5,5,6,7))
N1=Ren('hz5',68.25,8.1,0,5.95,[(68.25,'走',dict(yuan=1)),(69.5,'拖腿走',dict(yuan=1,su=.7)),(73.0,'耸肩',dict(yuan=1,qi=.4)),(74.9,'听人说',dict(yuan=1))],lian=lian_((68.25,BAN),(69.5,'meng'),(73.,BAN)),zou=[(68.25,0,8.6),(69.45,0,6.1),(71,.0,6.0),(77,0,5.95)],gai=[(69.6,72.9,dict(psi=lambda T:22*np.sin(T*2.6),pitch=-.2,hy=1.,lean=lambda T:.10*np.sin(T*3.4))),(73.2,74.6,dict(psi=lambda T:20*np.sin(T*9))),(74.8,76.4,dict(pitch=-.25))],size=1.)
def bao(c):
    k=E(c,69.0,.5); j=.05*math.sin(c.T*9); qiyan(c,5,N1.tou(c)[0],N1.tou(c)[2]+.12,0,k=.62); N1.fang(c); pai(c,N1)
    if k>.02:
        for n,x,f in (('zl0',-1.12,False),('zl2',1.14,True)): c.M(n,x+(x*5)*(1-k),5.9,blink=1.,sit=True,flip=f,eyes='strain' if c.T<74.8 else 'wide',mouth='o',armR=-1.5+j,eR=-.05,armL=-1.3-j,eL=-.1,lean=.34)
        mingpai(c,'zl0',-1.38-5*(1-k),5.9,0,1.42)
    for r in range(5):
        for i in range(-4,5):
            x=i*.95+(r%2)*.45; z=7.3+r*.95
            if abs(x)<1.0 and r<3 or abs(x)>4.6: continue
            v=E(c,68.9+.06*r+.05*abs(i),.45); w=.10*math.sin(c.T*7+i*2+r)
            if v>.02: c.M((DZ+('zl1',))[(i+r*2)%4],x+(7 if x>0 else -7)*(1-v),z,blink=1.,sit=True,flip=x>0,eyes=['happy','strain'][(i+r)%2],mouth=['grin','o'][(i+r)%2],armR=[-2.3,-1.6][(i+r)%2]+w,armL=-1.5-w,lean=.16)
    c.F(lambda F,J:[puff(F,J,d*.9,6.0,(c.T-69.25)/.9,-d*-1.,18,1.3,s) for d,s in ((1,3),(-1,4))])
@S(68.25,73.0,'SJ',BIAN5,[(68.25,R_(.1,1.55,-.4,0,2.5,9,1030),6.5),(69.6,R_(.1,1.55,.3,0,2.3,9,1030),5.7),(72.9,R_(.1,1.5,1.1,0,1.8,9,1120),4.9)],.5)
def _(c): bao(c)
@S(73.0,76.3,'SJ',BIAN5,[(73.0,R_(.1,1.5,2.3,0,1.22,6,1280),3.7),(76.3,R_(.05,1.5,2.7,0,1.25,6,1280),3.3)],.6)
def _(c): bao(c)
# ---------- 11 那小子身上就有 ----------
O1=Ren('ys',76.3,3.8,-1.05,7.8,[(76.3,'解释',dict(yuan=1))],y=TE,size=1.1,lian=lian_((76.3,'xiao')),gai=[(76.55,80.2,dict(aR=-1.52,eR=-.03,lean=.12,aL=-.15,eL=-.3))])
O2=Ren('hz5',76.3,3.8,-2.45,7.9,[(76.3,'听人说',dict(yuan=1))],y=TE,lian=lian_((76.3,BAN),(77.9,'ping')),gai=[(77.3,80.2,dict(psi=34.,lean=.1))])
@S(76.3,80.05,'YL',YD,[(76.3,R_(-1.5,1.9,2.9,-1.1,1.65,9,1300),4.9),(77.5,R_(-.9,1.9,2.6,-.1,1.6,9,1300),5.1),(78.8,R_(1.3,1.7,4.2,2.1,1.35,8.6,1330),3.7),(80.,R_(1.4,1.7,4.4,2.15,1.33,8.6,1330),3.5)])
def _(c):
    k=E(c,77.7,.5); douqi(c,'xy',2.25,8.0,Y,.72*k+.02,False); M(c,'xy',2.25,8.0,0+Y,sit=True,flip=True,eyes='open' if c.T<78.9 else 'wide',mouth='frown' if c.T<78.9 else 'o',armR=-.9,eR=-.9,handR=jie_,armL=-.7,eL=-.8); c.P('yhuo',2.62,7.75,.6+.75*k,y=Y+.42+.03*math.sin(c.T*5),fl=36,key=-.25); qiyan(c,5,-2.45,7.95,k=.55); O1.fang(c); O2.fang(c); pai(c,O1); pai(c,O2); kan(c,(-5,-4,-3,3.4,4.5)); c.F(lambda F,J:F.glow(*J(2.62,Y+.7,7.7)[0],150,(120,200,255),.3+.35*k))
# ---------- 12 大乘落地，捧地契 ----------
P1=Ren('ys',80.05,4.2,-7,7.4,[(80.05,'跑',dict(su=1.1)),(82.45,'弯腰走',dict(yuan=1,su=.4))],y=TE,size=1.1,zou=[(80.05,-7,7.4),(81.4,-7,7.4),(82.5,-2.4,7.3),(85,-2.3,7.3)],lian=lian_((80.05,'xiao')),gai=[(82.3,84.4,dict(aR=-1.45,eR=-.1,aL=-1.2,eL=-.2,lean=.38))],hold=[(80.05,diqi,None)])
@S(80.05,84.2,'YL',BIAN6,[(80.05,R_(.2,1.5,-1.9,.1,3.9,10,900),9.5),(81.6,R_(.2,1.5,-1.7,0,3.5,10,930),9.4),(84.1,R_(-.3,1.7,.4,-.7,2.3,9,1080),7.6)],.3)
def _(c):
    v=min(1,max(0,(c.T-80.1)/.38)); y=TE+9*(1-v*v); g=E(c,80.45,.6)
    if g>.02: qiyan(c,6,0,8.4,k=.35+.65*g,fa=c.T>80.5)
    HN(c,6,0,8.4,y,pai=0,armR=-.3-2.*(1-v)*(v>0),armL=-.2,contact=int(v>.98),ying=int(v>.98)); (c.T>80.5 and mingpai(c,'hz6',0,8.4,y,1.8)); hongd(c); jolt(c,80.5,18); dazi(c,6,80.5)
    if c.T>81.4: P1.fang(c); pai(c,P1)
    M(c,'xy',4.1,7.7,flip=True,eyes='wide',mouth='o',armR=-.9,eR=-.9,handR=jie_); [c.M(DZ[i%3],x,CZ+math.sqrt(9.8**2-x*x),y=1.15,blink=.3,sit=True,lean=.6*g,flip=x>0,eyes='strain',mouth='teeth',armR=-1.6,armL=-1.5) for i,x in enumerate((-7.5,-6.4,-5.3,-4.2,-3.1,3.1,4.2,5.3,6.4,7.5))]
    c.F(lambda F,J:([puff(F,J,d*.4,8.2,(c.T-80.5)/1.2,d*3.,40,2.3,s) for d,s in ((1,3),(-1,4))],[ring(F,J,0,8.3,(c.T-80.5-.15*i)/1.,6.,GOLD,1.,.14) for i in range(3)]))
SP=[84.9,85.3,85.7,86.1] # 捡石头的时候
Q1=Ren('ys',84.2,4.2,-1.0,8.1,[(84.2,'弯腰走',dict(yuan=1,su=.35))],y=TE,size=1.1,lian=lian_((84.2,'xiao'),(85.0,'meng')),gai=[(84.1,88.5,dict(aR=-1.45,eR=-.1,aL=-1.2,eL=-.2,lean=.3))],hold=[(84.2,diqi,None)])
@S(84.2,88.25,'YL',BIAN6,[(84.2,R_(.9,2.0,2.0,.7,1.5,8,1250),4.9),(86.4,R_(1.1,1.8,2.5,1.0,1.35,8,1280),4.),(88.2,R_(1.1,1.8,2.2,1.5,1.55,8.6,1280),4.6)],.4)
def _(c):
    a=-.75+.32*math.sin((c.T-84.7)*15.7)*(84.7<c.T<86.3); qiyan(c,6,1.15,6.35,k=.42,fa=False); HN(c,6,1.15,6.3,hy=24,lean=.3 if c.T<86.5 else .12,armR=a,eR=-.1,armL=-.9,eL=-.7,handR=hongs if c.T>84.9 else None,look=(3,5) if c.T<86.55 else (5,-3),eyes='half' if c.T<87.3 else 'open'); hongd(c,5-sum(c.T>t for t in SP),2.15,6.1); Q1.fang(c); pai(c,Q1); M(c,'xy',3.0,9.2,flip=True,eyes='open',mouth='frown',armR=-.9,eR=-.9,handR=jie_); c.P('yhuo',3.5,9.0,1.,y=Y+.6+.03*math.sin(c.T*5),fl=36,key=-.25); kan(c,(-5,-4,-3,4.4,5.4),'strain','teeth')
# ---------- 13 萧炎身上这几样，戒指里的老头 ----------
R1=Ren('xy',88.25,7.1,0,7.8,[(88.25,'难过',dict(yuan=1)),(89.3,'听人说',dict(yuan=1)),(91.3,'听人说',dict(yuan=1,qi=1.5))],fl=-1,y=TE,lian=lian_((88.25,'meng'),(90.3,'ping'),(92.8,BAN)),gai=[(89.4,90.25,dict(aL=-.45,eL=.3,pitch=-.45)),(91.45,95.4,dict(aR=-1.28,eR=-.3,pitch=-.1))],hold=[(88.25,jie_,None),(89.45,jie_,None)])
@S(88.25,95.25,'YL',BIAN6,[(88.25,R_(.15,1.75,3.5,.0,1.55,8.5,1330),4.3),(90.3,R_(.15,1.7,4.1,.05,1.45,8.5,1330),3.7),(91.6,R_(-.1,1.65,4.5,-.15,1.42,8.5,1330),3.3),(92.9,R_(-.5,1.6,5.1,-.45,1.35,8.,1330),2.7),(94.2,R_(-.45,1.65,4.5,-.4,1.55,8.,1330),3.3)])
def _(c):
    k=E(c,90.35,.35); R1.fang(c); pai(c,R1); k>.02 and c.P('yhuo',.72,7.6,1.15*k,y=Y+.62+.04*math.sin(c.T*5),fl=36,key=-.3)
    hx_,hy_,_=R1.shou(c); g=E(c,93.0,.6)
    if g>.02: c.P('yaol',hx_-.18,7.45,1.05*g,y=hy_+.02+.03*math.sin(c.T*3),fl=36,key=-.4); mingpai(c,'yaol',hx_-.18,7.45,hy_,1.0*g)
    if inn(c,89.3,90.3): # 空口袋
        def q(F,J): p,s=J(.33,Y+.48,7.55); F.poly([(p[0]-s*.09,p[1]-s*.05),(p[0]+s*.08,p[1]-s*.06),(p[0]+s*.12,p[1]+s*.15),(p[0]-s*.01,p[1]+s*.19),(p[0]-s*.12,p[1]+s*.14)],(60,70,90),1,False); F.poly([(p[0]-s*.075,p[1]-s*.035),(p[0]+s*.065,p[1]-s*.045),(p[0]+s*.10,p[1]+s*.135),(p[0]-s*.01,p[1]+s*.17),(p[0]-s*.10,p[1]+s*.125)],(214,232,246),1,False)
        c.F(q)
    kan(c,(-5,-4,-3,3,4,5),'open','flat'); c.F(lambda F,J:(F.glow(*J(.72,Y+.9,7.5)[0],150,(120,200,255),.5*k),F.glow(*J(hx_,hy_+.1,7.4)[0],90+170*g,(250,240,170),.5*E(c,91.6,.5)*(1-.3*g))))
# ---------- 14 脸都白了 ----------
@S(95.25,98.98,'YL',YD,[(95.25,R_(-.9,1.5,4.9,-.95,1.72,8,1330),2.7),(96.5,R_(-.9,1.5,4.9,-.95,1.72,8,1330),2.7),(97.6,R_(-.1,1.35,4.2,.25,1.48,8,1330),3.4),(98.95,R_(-.1,1.35,4.1,.25,1.48,8,1330),3.4)],.6)
def _(c):
    s=.14*E(c,96.5,.6); j=.03*math.sin(c.T*44); M(c,'xy',1.25,7.6,pai=c.T>97.,eyes='half',mouth='frown',flip=True,armR=-1.15,eR=-.35,handR=jie_,armL=-.2); qiyan(c,6 if c.T<95.5 else 1,-1.05-s,7.55,k=.4 if c.T<95.5 else 1.,fa=False); HN(c,6,-1.05-s,7.5,hy=4,lean=-.10-.10*E(c,96.5,.5),blink=.3,eyes='wide',mouth='flat' if c.T<95.6 else 'teeth',sweat=1,blush=0,tilt=j*.6,armR=-.8+j,eR=-1.1,armL=-.6-j,eL=-.9,handL=hongs,look=(3,0))
    c.P('yaol',.32,7.25,1.05,y=Y+.74+.03*math.sin(c.T*3),fl=36,key=-.4); mingpai(c,'yaol',.32,7.25,Y+.74,.97); c.P('yhuo',1.75,7.35,.9,y=Y+.5+.03*math.sin(c.T*5),fl=36,key=-.3); kan(c,(-4,),'open','flat'); c.F(lambda F,J:F.glow(*J(.35,Y+1.2,7.2)[0],240,(250,240,170),.35))
# ---------- 15 摆回去，还倒贴两块 ----------
TP=[99.3,99.65,100.0,100.4,100.8]
@S(98.98,103.0,'YL',YD,[(98.98,R_(1.0,1.9,2.3,1.35,1.3,7,1280),3.9),(101.,R_(1.2,1.75,2.9,1.5,1.2,7,1300),3.3),(103,R_(1.2,1.75,3.0,1.5,1.2,7,1300),3.2)],.6)
def _(c):
    n=sum(c.T>=t for t in TP); w=101.05<c.T<101.75; busy=c.T<101.0 or 101.75<c.T<102.75; a=-.78+.34*math.sin((c.T-99.2)*17) if busy else -.5; qiyan(c,1,.95,6.35); HN(c,6,.95,6.3,hy=24 if not w else 20,lean=.34 if not w else .1,armR=a if not w else -1.7,eR=-.1 if not w else -1.5,armL=-.9,eL=-.7,handR=None if w else hongs,eyes='open' if not w else 'half',mouth='frown',sweat=1,look=(3,5) if not w else (2,-4)); hongd(c,n,2.05,6.1)
    for i,(t,x,z) in enumerate(((101.98,1.62,5.95),(102.45,2.62,6.0))): c.T>=t and c.P('hongt',x,z,1.15,y=Y-.02,fl=0,key=-.05)
    kan(c,(-3,-2,-1,1,2,3,4,5),'wide','o'); M(c,'xy',3.6,9.6,flip=True,eyes='open',mouth='frown',pai=1)
    c.F(lambda F,J:[puff(F,J,2.05,6.,(c.T-t)/.4,1,5,.4,i) for i,t in enumerate(TP)])
# ---------- 16 人没了，一封信 ----------
U1=Ren('ys',103.0,6.6,-2.3,7.4,[(103.0,'弯腰走',dict(yuan=1,su=.3)),(103.5,'张望',dict(yuan=1,su=1.2))],fl=-1,y=TE,size=1.1,lian=lian_((103.,'xiao'),(103.6,'meng'),(105.3,'jing')),gai=[(102.8,103.55,dict(lean=.5,pitch=-.5)),(102.8,110,dict(aR=-1.1,eR=-.3,aL=-1.0,eL=-.3))],hold=[(103.,diqi,None)])
@S(103.0,SEC,'YL',YD,[(103.0,R_(-3.2,1.95,1.9,-2.6,1.7,6.8,1120),5.2),(104.3,R_(-3.3,1.95,1.7,-2.8,1.72,6.6,1110),5.3),(105.6,R_(-3.4,1.95,1.4,-3.95,1.74,5.1,1130),3.7),(108.2,R_(-4.4,1.95,2.2,-4.85,1.86,4.72,1280),2.55)],.6)
def _(c):
    xinq(c); hongd(c,5,-.9,6.6); c.P('hongt',-1.33,6.5,1.15,y=Y-.02,fl=0); c.P('hongt',-.33,6.55,1.15,y=Y-.02,fl=0,key=-.05); U1.fang(c); pai(c,U1); kan(c,(-5,-4,-3,-2,-1,0,1)); c.F(lambda F,J:puff(F,J,-1.6,6.6,(c.T-102.95)/.9,1.2,16,1.2,3))
if __name__=='__main__': chu(sys.argv,SEC)
