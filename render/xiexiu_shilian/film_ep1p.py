# -*- coding: utf-8 -*-
"""《假如你穿越凡人修仙传》第 1 集：韩立也在排队，旁白版。由 mkp.py 从 film_ep1.py 改来。时间在 ep1t.py，场景在 cj1.py，出场卡在 ka.py"""
import sys
from leng import *
from leng import _svgn,_svg,_tface
from yunjing import fei,Lu
import chuanyue
from chuanyue import *
from chuanyue import _raw,_c
from riyue import *
import riyue,lib6,ka,cj1,soft,real
import real3d as R3
from cj1 import *
from cj1 import zhan as _z,wood,box,cyl,H,decal,tx,reg
from shouji import ping as PING
from changjing import KGL
from ep1p import T0,DUR,I,L,at,new2old,old2new,TOTAL as TT_
riyue.GL=((-.50,.68,.52),(.68,.73,.78),(.36,.37,.36),(.12,.15,.18)); SFC='Noto Serif CJK SC'
E_=lambda a:ease(min(1.,max(0.,a)))
def J(n,st,li,c0,c1=None,foc=7): # 按名字登记一镜；c1 给了就慢慢推
    class Wp: # 镜头里的动作照旧稿秒数写，这里换成旁白说到的那一刻
        def __init__(s,c): object.__setattr__(s,'c',c)
        def __getattr__(s,k): return new2old(n,s.c.t) if k=='t' else getattr(s.c,k)
        def __setattr__(s,k,v): setattr(s.c,k,v)
    i=I[n]; K=[(i,0,c0,foc)]+([(i,1,c1,foc)] if c1 else []); last=i==len(L)-1; d=tk(i,0,i if last else i+1,1 if last else 0,st,li,K); 
    def dec(fn): d(lambda c:fn(Wp(c))); SH[-1]['raw']=fn; return fn
    return dec
def TX(c,x,y,s,t,f='#fff',st='#7a2d12',w=.16,a=1.,fam=SFC): # 画面上的大字
    if a>.01: q=_svg(f'tx{x}{y}{s}{t}{f}',1920,1080,T2(x,y,s,t,f,fam=fam,ex=f'stroke="{st}" stroke-width="{s*w:.0f}" paint-order="stroke" stroke-linejoin="round"')); c.post(lambda V:ov(V,q,0,0,min(1.,a)))
def biao(who,kind,o=.7): # 崩溃脸直接长在立体的头上
    lv=int(round(min(1,max(0,o))*4))
    def f(P,O,ink,G,E): _raw(G,E,f'<g transform="scale(.41)">{_tface(lv/4,kind)}</g>')
    return dict(eyes='none',mouth='none',faceExtra=people._n(f,f'biao{who}{kind}{lv}'))
def wo_(lv=1): # 等太久，头上筑了鸟窝
    def f(P,O,ink,G,E):
        O(2,-60,10,9.5,'#ffd95a'); O(-1.5,-62,1.5,1.7,'#3a2c2c'); O(5.5,-62,1.5,1.7,'#3a2c2c'); P('M0 -59h4l-2 4Z','#f08a2a'); P('M-24 -53Q0 -45 28 -54Q26 -39 3 -36Q-20 -38 -24 -53Z','#8a5a34'); [P(f'M{-25+i*6} {-50+(i*7)%9}q9 {-5+(i%3)*3} 17 {(-1)**i*2}',None,('#b07c48','#6b4426','#c99a5e')[i%3],2.2) for i in range(7)]
    return people._n(f,'wo_')
def jia(a,b): # 两样东西一起画在头上
    def f(*q): a(*q); b(*q)
    return people._n(f,a.__name__+b.__name__)
def shj(P,O,ink,G,E): # 横着端在胸前的手机，背面朝我们。手不在这里画，soft.py 会把他自己的手盖到手机边上
    P('M-33 -73h68q6 0 6 6v24q0 6 -6 6h-68q-6 0 -6 -6v-24q0 -6 6 -6Z','#1b1e24'); P('M-33 -73h68q6 0 6 6v2h-80v-2q0 -6 6 -6Z','#78818e'); P('M-28 -62h13v13h-13Z','#0c0d10'); O(-24.5,-58.5,2.2,2.2,'#5f7f9a'); O(-18.5,-53,2.2,2.2,'#5f7f9a')
shj.shou='RL'
SHJ=dict(armR=-.68,eR=1.40,armL=.68,eL=-1.40,over=shj)
def cuns(P,O,ink,G,E): P('M-34 10C-36 30 -30 52 -14 62C-4 70 16 70 24 60C36 48 40 28 38 8C30 20 18 20 12 15C4 20 -4 20 -12 15C-20 20 -30 18 -34 10Z','#2e2320'); P('M-24 24C-22 42 -14 54 -4 58M0 24C0 40 4 52 10 58M20 24C20 38 20 48 18 54',None,'#5a463e',2.2,.8); P('M-8 17C-2 10 6 10 12 15C20 9 28 12 32 18C24 22 14 21 12 17C6 22 -4 22 -8 17Z','#40312c'); P('M-24 -13L-8 -6M36 -14L20 -6',None,'#2e2320',5)
people.CAST['huhan']=dict(cloth='#8a2f2a',light='#b85240',belt='#2c2420',hair='#2a2022',tie='#2c2420',tan=.30); people.LOOK['huhan']=dict(faceExtra=people._n(cuns,'cuns'))
def dui(c,a,n,gap=1.32,k0=0,**k): # 台阶上的长队
    r=np.random.RandomState(6)
    for i in range(n-1,-1,-1): x,y,z=_z(a+i*gap,r.uniform(-.32,.32)); w=QUE[(i*5+i//6+2+k0)%6]; c.M(w,x,z,y=y,**dict(dict(flip=i%5==2,eyes='half' if i%4==1 else 'open',mouth='o' if i%7==3 else 'flat',look=(3,-3),armR=-.9 if i%3==0 else -.2,eR=-.7 if i%3==0 else -.2,handR=slip(1) if i%3==0 else None),**k))
def yw(c,a=.5): wu(c,[(-9,1.2,24,15,a),(9,4.,30,14,a*.9),(-6,6.5,40,18,a),(11,10,48,20,a*.9)])
tk_=lambda c,a,b,m='talk',e='flat':m if a<c.t<b else e # 说话的时候张嘴
# ---------- 多出来的几个场景 ----------
def dong(): # 大厅，地板开了
    b=dating(); d=1.35; s='<defs><linearGradient id="g" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".75" stop-color="#0b0c10"/><stop offset="1" stop-color="#4a5054"/></linearGradient></defs><rect width="400" height="400" fill="url(#g)"/><path d="M0 0H400L340 70H60Z" fill="#6a7274"/><path d="M0 0L60 70V400H0Z" fill="#3a4042"/><path d="M400 0L340 70V400H400Z" fill="#24282a"/>'
    decal(b,'dongk',s,400,400,-1.1,.012,6.35,1.16,1.16,57,1.,d=200,flat=True); [box(b,-1.1+k*.60-.02,-1.1+k*.60+.02,-.62,.0,5.78,6.92,50,'#c9cdca',.004) for k in (-1,1)]; return b
DTKL=dict(DTYL); reg('DTK',dong,'DTKL',R3.LITS['DTYL'],DTKL,real.REL['DTYL'],.50,real.DIR['DTYL'])
def ytb(): # 队里多了一张占位的板凳
    b=cj1.yunti(0); X,Z=1.02,6.95; bs='#c8925a'; box(b,X-.27,X+.27,.46,.52,Z-.16,Z+.16,42,bs,.014); [box(b,X+i*.20-.026,X+i*.20+.026,0,.47,Z+j*.10-.026,Z+j*.10+.026,42,'#94643a',.006) for i in (-1,1) for j in (-1,1)]
    decal(b,'zhanwei','<rect width="100%" height="100%" fill="#fff6d0"/><rect x="8" y="8" width="284" height="184" fill="none" stroke="#c5281c" stroke-width="8"/>'+tx(150,138,106,'有人','#c5281c',900,SFC),300,200,X,.74,Z-.05,.56,.373,57,1.,d=600); cyl(b,X,Z-.03,.012,.5,.6,48,'#7c5636'); return b
YTBL=dict(YTL); reg('YTB',ytb,'YTBL',R3.LITS['YTL'],YTBL,real.REL['YTL'],.66)
def jyc(): # 瓶子转过来，露出标签
    b=cj1.jiyuan(); w=.262; s='<rect width="600" height="430" fill="#fdfbf0"/><rect width="600" height="88" fill="#d8402e"/><rect y="352" width="600" height="78" fill="#d8402e"/>'+tx(300,66,60,'清凉 提神 醒脑','#fff')+tx(300,280,166,'风油精','#14663a',900,SFC)+tx(300,408,46,'外用 · 切勿入眼','#fff')
    def lab():
        V,N,C,T=cj1_svgm(s,600,430,w,.188,2600); a=V[:,0]/.187; return np.stack([np.sin(a)*.1885,V[:,1],-np.cos(a)*.1885],1),np.stack([np.sin(a),0*a,-np.cos(a)],1),C,T
    b.put(M('bqz',lab,57),(0,1.44+.115*1.05,7.4)); return b
from changjing import svgm as cj1_svgm
JYCL=dict(JYL); reg('JYC',jyc,'JYCL',R3.LITS['JYL'],JYCL,real.REL['JYL'],.66)
# ================= 一、大厅 =================
HC=R_(2.15,1.58,.9,-.95,1.38,7.2,1130); NX,NZ=-1.12,6.32
def jie(c,**k): c.M('dajie',-1.1,8.45,y=.18,**dict(dict(eyes='closed',mouth='flat',tilt=.10,armR=-.8,eR=-1.),**k))
@J('ting','DTY',DTYL,R_(1.9,1.75,-.6,-.9,1.45,7.2,1060),R_(2.0,1.62,.4,-.95,1.40,7.2,1110))
def _(c):
    s=.5+.5*math.sin(min(1,max(0,(c.t-.95)/.3))*math.pi); jie(c,armR=-1.5+.9*E_((c.t-.95)/.12)-.9*E_((c.t-1.4)/.3)); c.M('ni',NX,NZ,flip=c.t<.9,eyes='open',mouth='smile',look=(-2,-1),armR=-1.3,eR=-.5,handR=slip(1)); c.M('cy4',2.9,6.7,flip=True,eyes='half',mouth='flat')
    r=c.T; a=min(1,max(0,1.62-r)*6)*min(1,r*6+.2); TX(c,960,150,92,'假如你穿越凡人修仙传','#ffe9a0','#7a2d12',.18,a); TX(c,960,236,50,'第 1 集　韩立也在排队','#ffffff','#7a2d12',.2,a); jolt(c,at('ting',1.07),9)
@J('jie1','DTY',DTYL,R_(.25,1.55,4.3,-1.02,1.50,8.45,1500),R_(.05,1.55,4.8,-1.05,1.50,8.45,1560))
def _(c): jie(c,mouth=tk_(c,.1,1.9),armR=-.9,eR=-1.2,tilt=.12)
@J('gou','KONG',KGL,R_(0,1.5,.2,0,1.5,6.4,1300))
def _(c): advert(c)
@J('xun','KONG',KGL,R_(0,1.5,.2,0,1.5,6.4,1300))
def _(c): wanted(c)
@J('lian','DTY',DTYL,R_(-1.1,1.65,3.4,-.95,1.6,8,1500))
def _(c): bigface(c,'dajie2',T0['lian'])
@J('kua','DTY',DTYL,R_(.45,1.30,3.3,-1.05,1.28,6.35,1330),R_(.35,1.30,3.6,-1.05,1.28,6.35,1380))
def _(c): jie(c); c.M('ni',NX,NZ,flip=False,eyes='happy' if c.t>.9 else 'open',mouth=tk_(c,.25,3.4,e='grin') if not 2.6<c.t<2.95 else 'grin',armR=-2.6+.12*math.sin(c.t*7)*(c.t>1.2) if c.t>.5 else -.4,eR=-.5,armL=.5,eL=.9,brow=-.5,lean=-.05)
@J('diban','DTK',DTKL,HC)
def _(c):
    u=c.t; f=max(0,u-.62); y=-7.5*f*f; jie(c,armR=-1.5+1.1*E_((u-.25)/.1),mouth=tk_(c,.05,.6)); wob=u<.62
    y>-2.4 and c.M('ni',NX,NZ,y=y,eyes='wide' if u>.3 else 'happy',mouth='o' if u>.3 else 'grin',look=(0,5) if .3<u<.62 else (0,-5),armR=-.3 if wob else -2.9,armL=.3 if wob else 2.9,snap=0 if wob else 1,contact=0); jolt(c,at('diban',.30),14)
@J('diao','KONG',KGL,R_(0,8.,0,0,10.2,9,900),foc=8)
def _(c): # 往下掉，连掉都在排队
    r=np.random.RandomState(2+int(c.t*25)); u=c.t
    def wind(V):
        m=np.zeros((1080,1920),np.uint8); [cv2.line(m,(int(x),int(y)),(int(x+r.uniform(-6,6)),int(y+l)),int(a),int(w),cv2.LINE_AA) for x,y,l,a,w in zip(r.uniform(0,1920,46),r.uniform(-300,1000,46),r.uniform(160,480,46),r.uniform(50,150,46),r.choice([2,3,5],46))]; q=m[...,None]/255.; V.out[:]=(V.out*(1-q)+255*q).astype(np.uint8)
    for i in range(9,0,-1): z=4.5+1.15*i; c.M(QUE[(i*2+1)%6],.35+.50*i,z,y=7.75+.60*i+.07*math.sin(u*3+i),snap=1,contact=0,eyes='half' if i%3 else 'closed',mouth='flat',armR=-.9,eR=-.8,armL=.2,handR=slip(1),rot=.05*math.sin(u*2.3+i))
    c.M('ni',-.95,3.7,y=7.35+2.6*(1-E_(u/.45)),snap=1,contact=0,**(dict(eyes='none',faceExtra=jia(zhong,wo_())) if getattr(c,'wz',0) else dict(eyes='wide')),mouth='o' if u<.9 else tk_(c,.9,1.6),brow=1,armR=-2.5+.35*math.sin(u*21),eR=-.4,armL=2.5+.35*math.sin(u*21+1),eL=.4,rot=.20*math.sin(u*5)); c.post(wind)
# ================= 二、落地 =================
TIAN=dict(eyes='half',brow=-.7,mouth='flat',armR=-2.25,eR=-.1,armL=.5,eL=.9)
@J('tian','YT',YTL,R_(1.15,.34,2.5,.28,1.50,5.2,1180),R_(1.05,.34,2.7,.28,1.52,5.2,1220),4)
def _(c):
    u=c.t; h=max(0,.32-u)**2*60; c.M('ni',.30,5.2,y=h,snap=1 if u<.32 else 0,contact=0 if u<.32 else 1,**(dict(TIAN,mouth=tk_(c,.4,1.0)) if u>.5 else dict(eyes='closed',hy=16,armR=.4,armL=.4)))
    u>.5 and beams(c,.7*E_((u-.5)/.3)); dutch(c,5,1.12); u<1. and c.F(lambda F,J_:[puff(F,J_,.3,5.0,(u-.32)/.7,d,9,1.2,3) for d in (-1,1)] if u>.32 else None)
    if u>.8: [slam(brush(ch,330,(70,205,255)),c,at('tian',.8+.13*i),x,y) for i,(ch,x,y) in enumerate((('天',260,300),('命',260,700),('之',1690,300),('子',1690,700)))]
@J('ren','YT',YTL,R_(.9,1.62,.4,.9,1.42,6,1330),R_(.9,1.85,-1.9,.9,1.52,6,1120))
def _(c): # 镜头一拉开，人人都是天命之子
    for x,z,w in ((-3.9,9.2,'cy6'),(5.4,9.4,'cy5'),(-1.0,8.3,'cy2'),(-3.3,6.3,'cy4'),(4.5,5.4,'cy1'),(-1.4,5.6,'cy5'),(2.6,5.8,'cy3'),(.55,5.0,'ni')): c.M(w,x,z,**dict(TIAN,look=(5,0) if w=='ni' and c.t>1.2 else (0,0),eyes='wide' if w=='ni' and c.t>1.2 else 'half'))
    c.M('dama',3.75,4.1,flip=True,eyes='happy',mouth=tk_(c,.8,2.1,e='grin'),armR=-1.9+.25*math.sin(c.t*9),eR=-.5)
@J('dui','YT',YTL,R_(-1.45,1.15,1.6,-1.2,1.55,7.7,1250),R_(-1.05,.95,.2,1.15,3.05,11,1020))
def _(c): yw(c); dui(c,1.2,22); c.M('dama',4.45,6.4,flip=True,eyes='happy',mouth='grin',armR=-1.9+.2*math.sin(c.t*7),eR=-.6); c.M('ni',-.55,4.9,rear=True,faceExtra=NF,armR=-.4+1.0*E_((c.t-1.6)/.5),armL=.4,tilt=.06*math.sin(c.t*2))
# ================= 三、韩立 =================
KC=R_(-.95,1.30,2.7,.42,1.36,6.9,1330)
def hk(c,x=1.02,z=6.75,**o): c.M('hanli',x,z,**dict(dict(flip=True,eyes='open',mouth='flat',look=(3,0),armR=-.9,eR=-.7,handR=slip(1)),**o))
def nk(c,x=-.42,z=6.15,**o): c.M('ni',x,z,**dict(dict(eyes='open',mouth='flat',look=(5,0)),**o))
@J('shi','YT',YTL,KC,foc=5)
def _(c): yw(c); dui(c,1.9,15,k0=0); u=c.t; c.M('hanli',1.02,6.75,rear=True,faceExtra=NF,armR=-.9); nk(c,eyes='half' if u<.95 else 'wide',mouth='flat' if u<.95 else 'o',brow=-.4 if u<.95 else .8,look=(5,0),armR=-.3,lean=.05 if u<.95 else -.04)
@J('fei','YT',YTL,R_(-.35,1.36,3.75,.92,1.18,6.75,1420),R_(-.28,1.36,3.95,.93,1.18,6.75,1450),4)
def _(c):
    r=c.T-T0['fei'] # 他说「我叫厉飞雨」：你一脸精细，他三笔画完
    if 1.62<r<2.98: huafeng.lian(c,'ni','hanli',T0['fei']+1.62); return
    yw(c); dui(c,1.9,15); u=c.t; hk(c,look=(3,0) if u<.35 else (-6,0) if u<.62 else (5,0) if u<2.2 else (-6,-1),mouth=tk_(c,.75,1.9))
@J('ka','YT',YTL,KC,foc=5)
def _(c): # 卡片盖上去之前定住的那一帧
    yw(c); dui(c,1.9,15); hk(c,look=(-6,-1)); nk(c,eyes='half',mouth='frown',armR=-.3)
@J('sheifang','YT',YTL,KC,foc=5)
def _(c): yw(c); dui(c,1.9,15); u=c.t; hk(c,look=(-6,-2) if u<.8 else (4,-4),mouth=tk_(c,.95,1.6)); nk(c,eyes='half',mouth='flat',brow=-.4,armR=-.3); c.post(lambda V:ov(V,_svgn(1920,1080,'<path d="M930 330q-26 44 0 58q26 -14 0 -58Z" fill="#bfe8f8" stroke="#6fb2d2" stroke-width="4"/>'),180,int(30*E_(u/1.5)))) if u>.3 else None
WC=R_(2.05,1.52,1.75,.42,1.28,6.6,1210)
@J('huzi','YT',YTL,WC,foc=5)
def _(c): # 大胡子要位置，他让
    yw(c); dui(c,2.3,14); u=c.t; q=E_(u/.55); bx=5.6-4.05*q; k=E_((u-1.75)/.55); c.M('huhan',bx,7.35,size=1.38,flip=True,eyes='half',mouth='none',brow=-1,armR=-1.7 if .5<u<1.6 else -.2,eR=-.2,armL=.6,eL=.9,look=(4,3)); hk(c,1.02-.42*k,6.75-.65*k,flip=u<1.75,eyes='open',look=(-4,-5) if .4<u<1.7 else (0,4),mouth=tk_(c,1.95,2.5),armR=-.9 if u<1.9 else -1.6); nk(c,-.42-.40*k,6.15-.55*k,eyes='wide' if .5<u<2.2 else 'half',mouth='o' if .5<u<2.2 else 'flat',look=(5,-3)); jolt(c,at('huzi',.5),12)
@J('he','YTB',YTBL,WC,foc=5)
def _(c): # 仙鹤要，让；板凳占着，也让
    yw(c); dui(c,3.1,13); u=c.t; c.M('huhan',1.15,8.75,y=_z(.35)[1],size=1.38,flip=True,eyes='half',mouth='none',brow=-1,armL=.6,eL=.9); k=E_((u-.55)/.4); k2=E_((u-2.1)/.4); x,z=.60-.22*k-.25*k2,6.10-.45*k-.45*k2
    hk(c,x,z,look=(-4,-3) if u<1.5 else (-4,3),mouth='talk' if .75<u<1.2 or 2.25<u<2.7 else 'flat',armR=-1.6 if u%1.5>.6 else -.9); u<2.95 and nk(c,-.82-.25*k-.2*k2,5.60-.35*k-.4*k2,**dict(eyes='wide' if u>.5 else 'half',mouth='o'),look=(5,0),armR=-1.6 if u>2.95 else -.3,eR=-.1,armL=1.2 if u>2.95 else .2)
    if u>2.95: tucao(c,'ni',at('he',2.95),x=400,y=600,r=285,kind='hou',left=False,rig=dict(sR=-1.9,eR=-.1,sL=1.3,eL=1.2),say=lambda q:.55+.45*abs(math.sin(q*13)))
    xianhe(c,2.80+(1-E_(u/.35))*2.6,6.25,2.15,rot=.05*math.sin(u*2.)+(1-E_(u/.35))*.16)
# ================= 四、日月 =================
CAM=R_(0,6.2,-3.,0,7.6,16,1180); Z=90
@J('ri1','PK',PKN,CAM,foc=14)
def _(c): u=c.t; q=E_((u-.15)/.95); w=math.sin(min(1,max(0,(u-.95)/1.3))*math.pi); y=-3.5+16.0*q; x=-5+1.6*q; guang(c,x,Z,y,30); ren(c,'ri',x,Z,y,4.4,'haqian',w,cap=True,rot=.10*w,spin=u*.3); h=1.3+6.2*w; shou(c,'ri',x-6.3,Z-1,y-1.+h*.8,1.15); shou(c,'ri',x+(6.3-3.0*(w>.2)*w),Z-1,y-1.-1.2*w,1.15)
@J('ri2','PK',PKN,CAM,foc=14)
def _(c): # 摸鱼；头顶落下来一块牌子，他一下坐直
    u=c.t; y=11.6; f=math.sin(u*7.5)*(u<1.15); z=u>1.15; guang(c,0,20,y,27,a=.6); ren(c,'ri',0,20,y+.12*math.sin(u*2.6)+.5*z*math.exp(-(u-1.15)*8),4.4,'mo' if not z else 'jing',.5+.5*math.sin(u*2.1),tie=True,spin=u*.3+.7); yun(c,0,19.6,-2.6,25); yy=-9*E_((u-1.2)/.2); yu(c,7.2,19.4,4.4+yy,6.4,rot=.07*f); shou(c,'ri',7.2+1.7*f if not z else 5.2,19.2,8.7 if not z else 7.4,1.15); pai_(c,'sb',-7.6,19.4,4.6,5.4,'上班中',rot=.08); shou(c,'ri',-4.6,19.2,7.3,1.15)
    d=(1-E_((u-.75)/.35)); u>.75 and pai_(c,'kq',9.6,19.,14.6+9*d,5.8,'考勤','检查',bg='#3a4a8a',rot=.04*math.sin(u*6))
@J('ri3','PK',HSN,CAM,foc=14)
def _(c): # 下山，把睡着的月亮拽起来，自己躺下
    u=c.t; q=E_(u/1.0); X=-4.+5.6*q; Y=12.6-3.6*q; g=E_((u-.9)/.28); pull=min(1.,max(0.,(u-1.36)/.58)); pl=1-(1-pull)**2.2; dn=E_((u-2.2)/.5); mx,my=10.6,12.2; MX=mx-6.6*pl; MY=my+3.4*math.sin(pl*math.pi/2)+1.6*math.sin(pl*math.pi); ju=.18*math.sin(u*45)*(1.15<u<1.4); hm=(MX-3.7*(1-.35*pl),MY-1.6-1.7*pl)
    y=Y-13.5*dn+ju; guang(c,X,Z,y,28,'#ffc060',.7*(1-dn)); mk=dict(rot=-.15+.45*pl+.10*math.sin(u*34)*(0<pull<1),cap=True); ren(c,'yue',MX,20,MY,3.5,'shui' if u<1.38 else 'jing',.5+.5*math.sin(u*4),**mk); shou(c,'yue',hm[0],19.4,hm[1],1.0)
    ren(c,'ri',X+ju,Z-1,y,4.3,'kun' if u<1.1 else 'ka' if u<2.1 else 'haqian',1. if u<2.1 else .7,tie=True,rot=.09*math.sin(u*5)*(u<1.)-.16*pl*(1-dn),spin=u*.3+1.); hx,hy=X+5.2+(hm[0]-X-5.2)*g,Y-1.5+(hm[1]-Y+1.5)*g; b=E_((pl-.80)/.2); shou(c,'ri',hx+(X+5.6-hx)*b,18.6,hy+(Y+2.5-hy)*b-13.5*dn,1.15); shou(c,'ri',X-5.4,Z-2,Y-1.8+2*g-13.5*dn,1.1)
    if u<1.3: zzz(c,13.4,19,14.6,s=1.5)
@J('nian','PK',TJN,CAM,foc=14)
def _(c): u=c.t; y=11.6; guang(c,0,20,y,26,'#fff2c0',.5); ren(c,'yue',0,20,y,4.2,'kun',1.,cap=True,rot=-.12+.06*math.sin(u*2)); yun(c,0,19.6,-2.6,25,3,tone=('#e6ecfa','#7f8fb4')); shou(c,'yue',-5.,19.2,7.3,1.05); shou(c,'yue',5.,19.2,7.3,1.05); pai_(c,'yb',7.4,19.4,4.4,5.4,'夜班',bg='#3a4a8a',rot=-.08)
def shengguang(c,a,x,z,y=2.02): # 好人，背后有光，头上有圈
    beams(c,.42*a); X,Y=kit.proj(c.cam,x,y,z); k=c.cam[5]/3.; q=_svgn(420,160,'<ellipse cx="210" cy="80" rx="150" ry="40" fill="none" stroke="#fff6c8" stroke-width="34" opacity=".45"/><ellipse cx="210" cy="80" rx="150" ry="40" fill="none" stroke="#ffd95a" stroke-width="16"/><ellipse cx="210" cy="78" rx="150" ry="40" fill="none" stroke="#fffbe0" stroke-width="5"/>'); c.post(lambda V:ov(V,q,X-210,Y-80+5*math.sin(c.T*4),a)); shine(c,X,Y+190,260,260,0.,n=8)
# ================= 五、三年后，手机 =================
KC3=R_(-.95,1.30,2.7,.42,1.36,6.9,1330); WN=dict(faceExtra=wo_())
def d3(c): wu(c,[(-9,1.2,24,15,.42),(9,4.,30,14,.4)]); dui(c,1.9,15,eyes='half')
@J('sannian','YT3',YT3L,R_(-.75,1.40,3.1,-.20,1.72,6.3,1300),R_(-1.05,.98,.4,1.0,2.9,10.4,1040))
def _(c):
    u=c.t; d3(c); c.M('dama',4.45,6.4,flip=True,eyes='happy',mouth='grin',armR=-1.9+.2*math.sin(u*7),eR=-.6); hk(c,eyes='half'); nk(c,eyes='half',mouth='flat',tilt=.08,**WN); TX(c,1480,300,150,'三年后','#ffffff','#7a2d12',.2,min(1,u*5)*min(1,max(0,1.5-u)*5))
@J('hou','YT3',YT3L,R_(-.80,1.42,3.3,.20,1.38,6.6,1330),R_(-.72,1.42,3.6,.18,1.38,6.6,1390),5)
def _(c): d3(c); hk(c,look=(2,6),**SHJ,handR=None); nk(c,eyes='half',mouth='flat',look=(5,2) if c.t>.2 else (-3,0),tilt=.05,**WN) if c.t<1.38 else nk(c,**dict(biao('ni','hou',.7+.3*math.sin(c.t*21)),faceExtra=jia(biao('ni','hou',.7+.3*math.sin(c.t*21))['faceExtra'],wo_())),armR=-1.65+.05*math.sin(c.t*25),eR=-.1,armL=1.4,eL=.6,lean=-.10,tilt=.02*math.sin(c.t*31)); jolt(c,T0['hou']+1.45,16)
@J('jian','YT3',YT3L,R_(-.35,1.36,3.75,.92,1.18,6.75,1420),R_(-.28,1.36,3.95,.93,1.18,6.75,1450),4)
def _(c): d3(c); u=c.t; hk(c,look=(2,6) if u<1.28 else (-2,-3),eyes='open' if u<1.28 else 'half',brow=0 if u<1.28 else -.35,mouth=tk_(c,.25,1.2),**SHJ,handR=None); u>1.36 and (beams(c,.42*min(1,(u-1.36)*5)),shine(c,960,640,330,200,1.4,n=9),dutch(c,6*min(1,(u-1.36)*6),1.12))
@J('bai','YT3',YT3L,KC3)
def _(c): d3(c); PING(c,'bai',c.t)
@J('tan','YT3',YT3L,KC3)
def _(c): d3(c); PING(c,'tan',c.t)
@J('ad','YT3',YT3L,R_(.25,1.35,2.35,.62,1.62,6.2,1230),foc=4)
def _(c): # 从手机往外看：一群人凑过来看广告。左边和下面空出来给素材
    u=c.t; wu(c,[(-9,1.2,24,15,.4)]); W=[('cy1',2.85,7.0,3.0,.62),('cy4',1.02,7.0,4.4,.66),('cy3',-.02,7.05,5.4,.60),('cy6',1.98,7.1,6.4,.70),('cy2',.62,8.3,7.6,1.38),('cy5',2.72,8.3,8.8,1.36),('huhan',1.66,8.5,10.2,1.10),('dama',2.10,5.85,3.6,.0),('ni',1.18,5.80,1.6,.0),('hanli',.25,5.80,-1.,.0)]
    for i,(w,x,z,t0,y) in enumerate(sorted(W,key=lambda a:-a[2])):
        if u<t0: continue
        q=back_((u-t0)/.4); bl=((u+i*.37)%3.1)<.12; c.M(w,x,z,y=y-2.6*(1-q),contact=0,snap=1,flip=x>.6,eyes='closed' if bl else 'wide' if i%2 else 'open',look=(-5 if x>.6 else 3,5),mouth='o' if (i%3==0 or w=='ni') else 'flat',tilt=.05*math.sin(u*.9+i),armR=-.2,armL=.2,**(WN if w=='ni' else {}))
    def lit(V): g=.09+.03*math.sin(u*7); V.out[:]=np.clip(V.out.astype(np.float32)*(.90,.90,.90)+np.array((58,54,26))*g*2.2,0,255).astype(np.uint8)
    c.post(lit)
back_=ka.back
@J('dao','YT3',YT3L,KC3)
def _(c): d3(c); PING(c,'dao',c.t)
@J('zaikan','YT3',YT3L,R_(-.80,1.42,3.3,.20,1.38,6.6,1330),R_(-1.1,1.55,2.3,.45,1.60,6.9,1180),5)
def _(c): # 你在崩溃；他和全队都还要看
    u=c.t; h=u>2.15; d3(c) if not h else (wu(c,[(-9,1.2,24,15,.42)]),dui(c,1.9,15,eyes='happy',mouth='grin',armR=-2.7+.2*math.sin(u*13),eR=-.1)); hk(c,look=(2,6),mouth=tk_(c,2.2,2.8),**SHJ,handR=None)
    b=biao('ni','ku' if not h else 'wu',.7+.3*math.sin(u*19)); nk(c,**dict(b,faceExtra=jia(b['faceExtra'],wo_())),armR=-2.3 if not h else -.1,eR=-.7,armL=2.3 if not h else .1,eL=.7)
from dianliang import mei,chong
import huafeng
@J('mei','YT3',YT3L,KC3)
def _(c): d3(c); mei(c,c.t)
@J('jiao','YT3',YT3L,R_(-1.5,1.45,2.6,.55,1.32,6.8,1280),R_(-1.35,1.45,2.9,.45,1.32,6.7,1320),5)
def _(c): # 终于轮到他，他说您先
    u=c.t; k=E_((u-1.75)/.6); rr=c.T-T0['jiao']; k2=E_((rr-2.95)/.35) # 他让，后面整条队伍跟着一起让
    if rr<2.95: d3(c)
    else: wu(c,[(-9,1.2,24,15,.42),(9,4.,30,14,.4)]); dui(c,1.9,15,eyes='open',mouth='talk' if rr<3.6 else 'flat',flip=True,handR=None,armR=-1.6*k2,eR=-.2,armL=.2)
    hk(c,1.02+.75*k,6.75+.15*k,flip=u>1.1 or u<.2,eyes='wide' if .4<u<1.7 else 'open',look=(0,-3) if .4<u<1.2 else (4,0),mouth='o' if .4<u<1.2 else tk_(c,1.95,2.4),armR=-1.7 if u>1.8 else -.3,eR=-.2); s=u>3.0; nk(c,-.42+.35*E_((u-3.)/.5),6.15+.1*E_((u-3)/.5),eyes='wide' if 1.9<u<3. else 'happy' if s else 'half',mouth='o' if 1.9<u<3. else tk_(c,3.1,4.0,e='smile'),armR=-1.5 if s else -.2,eR=-.6 if s else 0,**WN)
    r=c.T-T0['jiao']; r>4.0 and shengguang(c,min(1,(r-4.0)*4),1.77,6.9)
    if u<1.6: a=E_(u/.2)*min(1,(1.6-u)*6); TX(c,960,210,130,'叮咚　3701 号','#ffe07a','#a04a10',.2,a)
@J('yuanli','YT3',YT3L,R_(0,1.5,.2,0,1.5,6.4,1300))
def _(c): kepu(c,'捡机缘原理',[(old2new('yuanli',.35),'机缘 = 天意 × 腿速'),(old2new('yuanli',1.25),'腿速 = 你 ÷ 3701 人'),(old2new('yuanli',2.15),'瓶子 = 1 个')],(old2new('yuanli',3.5),'∴ 早点睡'),T0['yuanli'],'机缘')
# ================= 六、机缘 =================
@J('tai','JY',JYL,R_(.2,.62,-.6,0,1.75,7.4,1000),R_(-.55,.90,2.2,.10,1.62,7.4,1250),6)
def _(c):
    u=c.t; wu(c,[(-6,.2,13,9,.5),(6,.4,14,9,.5)]); q=min(1,u/2.4); z=2.6+3.05*q; r=math.floor((c.T-T0['tai'])*25+.01)/25<2.45; c.M('ni',.92,z,y=.20*E_((z-5.05)/.28),**(dict(rear=True,faceExtra=wo_(),armR=-.3,armL=.3) if r else dict(flip=True,eyes='wide' if u<3.4 else 'happy',mouth=tk_(c,2.7,4.4,e='grin'),look=(-4,-4),armR=-1.9-.1*math.sin(u*9),eR=-.5,armL=1.6,eL=.8,faceExtra=wo_()))); beams(c,.22+.26*E_((u-1.)/1.5))
@J('biao','JYC',JYCL,R_(.30,1.80,5.35,0,1.665,7.4,2600),R_(.12,1.74,5.65,0,1.655,7.4,3000),2)
def _(c): # 先是一道金光，转过来是标签
    u=c.t; a=max(0,1-max(0,u-.55)/.5); beams(c,.55); 0 and c.post(lambda V:V.out.__setitem__(slice(None),np.clip(V.out.astype(np.float32)*(1+.35*a)+np.array((70,120,150))*a*.8,0,255).astype(np.uint8)))
@J('ban','JY',JYL,R_(1.35,1.65,3.4,.82,1.62,5.7,1500),foc=3)
def _(c): c.M('ni',.82,5.7,y=.20,eyes='half' if c.t>.5 else 'happy',mouth='flat' if c.t>.5 else 'grin',look=(-5,0),armR=-1.2 if c.t<.6 else -.1,armL=1.2 if c.t<.6 else .1,**WN); (gloom(c,E_((c.t-.8)/.9),700,1220) if c.t>.8 else None)
@J('tishen','JY',JYL,R_(.55,1.60,2.6,.95,1.52,5.8,1330),R_(.60,1.60,2.8,.95,1.52,5.8,1360),4)
def _(c): u=c.t; c.M('ni',.50,5.7,y=.20,eyes='half',mouth='flat',look=(5,0),armR=-.1,armL=.1,**WN); c.M('hanli',1.55+1.6*(1-E_(u/.35)),5.95,y=.20,flip=True,eyes='open',mouth=tk_(c,.4,2.0),look=(3,0),armR=-1.0,eR=-.9); oil(c,985,560,.40) if u>.45 else None
@J('rou','JY',JYL,R_(.60,1.60,2.8,.95,1.52,5.8,1360),R_(.60,1.60,2.8,.95,1.52,5.8,1360),4)
def _(c): # 揉了
    u=c.t; ru=.35<u<1.75; sh=math.sin(u*38); c.M('hanli',1.55,5.95,y=.20,flip=True,eyes='wide' if u>1.1 else 'open',mouth=tk_(c,1.3,1.8,e='o' if u>1.2 else 'flat'),look=(3,0),armR=-1.7 if u>1.2 else -.3,eR=-.1)
    k=dict(eyes='closed',mouth='talk' if u<1. else 'flat',armR=-2.55+.12*sh,eR=-1.75,armL=2.55+.12*sh,eL=1.75) if ru else dict(eyes='closed',mouth='flat',armR=-.3,armL=.3) if u<1.95 and u>=1.75 else dict(eyes='strain',mouth='teeth',brow=1,armR=-2.2+.2*sh,eR=-.5,armL=2.2-.2*sh,eL=.5,red=.5) if u>=1.95 else dict(eyes='half',mouth='flat')
    c.M('ni',.50,5.7,y=.20,**k,faceExtra=wo_()); u>1.95 and (fount(c,786,608,1.05,u),jolt(c,at('rou',1.95),16))
@J('dian','JY',JYL,R_(.45,1.62,3.3,.55,1.56,5.7,1500),foc=3)
def _(c): c.M('hanli',1.62,6.3,y=.20,flip=True,eyes='blank',mouth='flat',look=(3,0)); c.M('ni',.50,5.7,y=.20,snap=1,eyes='strain',mouth='teeth',brow=1,armR=-2.2,eR=-.5,armL=2.2,eL=.5,faceExtra=wo_()); fount(c,960,540,1.25,2.2); c.T-T0['dian']>1.18 and bw(c); seal(c,at('dian',.35),'早说过',1420,300)
# ================= 七、回大厅 =================
RED=dict(eyes='closed',mouth='flat',red=.0)
def zhong(P,O,ink,G,E): [ (O(x,4,13,10,'#e2604a',op=.75),O(x,4,9,6.4,'#f08a70',op=.8),P(f'M{x-7} 5q7 3.4 14 0',None,'#5a1a14',2.6)) for x in (-15,17)] # 眼睛揉肿了
@J('huan','DTY',DTYL,R_(2.0,1.62,.4,-.95,1.40,7.2,1110),R_(1.6,1.58,1.7,-.98,1.42,7.4,1250))
def _(c): u=c.t; jie(c,mouth=tk_(c,2.2,3.6),armR=-.8-.9*(2.4<u<3.6)); c.M('ni',NX,NZ,flip=True,eyes='none',mouth=tk_(c,.35,1.4,e='frown'),armR=-1.4 if u<2 or u>3.4 else -.2,eR=-.5,handR=slip(1) if u>3.4 else None,faceExtra=jia(zhong,wo_()),tilt=.06); c.M('dama',2.25,6.2,flip=True,eyes='happy',mouth='grin',armR=-1.9+.2*math.sin(u*7),eR=-.6); c.post(lambda V:ov(V,_svg('wubai',1920,1080,'<g transform="translate(1180 400) rotate(-4)"><path d="M150 180V470" stroke="#7a4a28" stroke-width="20"/><rect width="300" height="200" rx="12" fill="#8a5a34"/><rect x="10" y="8" width="280" height="180" rx="8" fill="#e4bd82"/>'+T2(150,84,64,'板凳','#2a1a10',fam=SFC)+T2(150,168,74,'五百文','#c5281c',fam=SFC)+'</g>'),0,0))
def shenmi(c,a): # 屏幕先是一片神光，退掉才看见在打牌
    if a<=.01: return
    def f(V):
        q=_svg('shenmi',1920,1080,'<defs><radialGradient id="g" gradientUnits="userSpaceOnUse" cx="1330" cy="500" r="900"><stop offset="0" stop-color="#fff"/><stop offset=".26" stop-color="#fff" stop-opacity=".98"/><stop offset=".45" stop-color="#e6fff4" stop-opacity=".62"/><stop offset="1" stop-color="#bff5dc" stop-opacity="0"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#g)"/>'+''.join(f'<path d="M1330 500L{1330+1700*math.cos(b):.0f} {500+1700*math.sin(b):.0f}L{1330+1700*math.cos(b+.08):.0f} {500+1700*math.sin(b+.08):.0f}Z" fill="#fff" opacity=".22"/>' for b in np.linspace(0,6.28,19)[:-1])); V.out[:]=cv2.convertScaleAbs(V.out,alpha=1-.45*a); ov(V,q,0,0,a)
    c.post(f)
@J('gui','GT',GTL,R_(-.86,1.78,9.36,-1.27,1.17,7.43,1010),R_(-1.05,1.72,9.15,-1.42,1.27,7.5,1080),2)
def _(c): u=c.t; c.M('cy3',-1.75,5.6,eyes='half',mouth='flat',look=(0,2)); c.M('cy1',-.95,5.9,eyes='open',mouth='o'); c.M('ni',-.30,5.3,eyes='none',mouth='flat',faceExtra=jia(zhong,wo_())); shenmi(c,1-E_((c.T-T0['gui']-.95)/.30)); c.M('dajie',-.42,8.62,y=-.34,rear=True,faceExtra=NF,armR=-1.0,eR=-.9,armL=.8,eL=.9,tilt=.05*math.sin(u*9)*(.6<u<3.))
@J('zai','DTK',DTKL,HC)
def _(c):
    u=c.t; f=max(0,u-1.75); y=-7.5*f*f; jie(c,armR=-1.5+1.1*E_((u-.55)/.1),mouth=tk_(c,.2,.9)); y>-2.4 and c.M('ni',NX,NZ,y=y,eyes='none',mouth=tk_(c,1.4,1.75,e='o' if u>1.75 else 'flat'),faceExtra=jia(zhong,wo_()),armR=-.3 if u<1.75 else -2.9,armL=.3 if u<1.75 else 2.9,snap=0 if u<1.75 else 1,contact=0,look=(0,5)); jolt(c,at('zai',.60),14)
@J('luo','KONG',KGL,R_(0,8.,0,0,10.2,9,900),foc=8)
def _(c): SH[I['diao']]['raw'](_Sh(c))
def sh1(P,O,ink,G,E): # 一只手托着手机，黑屏朝上；另一只手空出来拿瓶子
    P('M-33 -73h48q6 0 6 6v24q0 6 -6 6h-48q-6 0 -6 -6v-24q0 -6 6 -6Z','#1b1e24'); P('M-33 -73h48q6 0 6 6v2h-60v-2q0 -6 6 -6Z','#78818e')
sh1.shou='L'
DC=R_(-.35,1.36,3.75,.92,1.18,6.75,1420)
@J('di','YT3',YT3L,DC,R_(-.10,1.36,4.25,.93,1.20,6.75,1480),4)
def _(c): # 掏出那瓶风油精
    u=c.t; d3(c); k=E_((u-.12)/.22); hk(c,eyes='open',look=(4,-3) if u>.3 else (2,6),mouth='flat' if u<.9 else 'smile',armR=-.3-1.1*k,eR=-.9*k,armL=.68,eL=-1.40,handR=None,over=sh1); oil(c,PX0,PY0+260*(1-k),.32) if k>.02 else None
@J('chong','YT3',YT3L,KC3)
def _(c): d3(c); chong(c,c.t)
@J('xiao','YT3',YT3L,R_(-.10,1.36,4.25,.93,1.20,6.75,1480),foc=5)
def _(c): # 拉远，整条队伍人手一部
    u=c.t; wu(c,[(-9,1.2,24,15,.42),(9,4.,30,14,.4)]); dui(c,1.9,20,**dict(SHJ,eyes='open',look=(2,6),mouth='flat',handR=None,flip=True)); hk(c,look=(2,6),eyes='happy',mouth='grin',**SHJ,handR=None)
    for t,s,i in HAN: # 一个个喊
        if t<u<t+.62: x,y,z=_z(1.9+i*1.32); X,Y=kit.proj(c.cam,x,y+1.95,z); 60<X<1860 and Y>70 and hanpao(c,s,X,Y,u-t)
    if u>2.98: c.post(lambda V:V.out.__setitem__(slice(None),0))
HAN=((1.20,'叫地主',1),(1.52,'不要',5),(1.80,'管上',7),(2.08,'要不起',9),(2.34,'炸弹',11),(2.62,'叫地主',12))
def hanpao(c,s,X,Y,v): # 头顶冒出来的喊牌
    w=70*len(s)+70; q=_svg('hp'+s,w,130,f'<path d="M34 8H{w-34}Q{w-6} 8 {w-6} 36V68Q{w-6} 94 {w-34} 94H{w/2+22}L{w/2} 124L{w/2-16} 94H34Q6 94 6 68V36Q6 8 34 8Z" fill="#fffaf0" stroke="#7a2d12" stroke-width="7"/>'+T2(w/2,74,62,s,'#c8372a',fam=SFC)); z=1+.4*math.exp(-v*14)*math.cos(v*22); im=cv2.resize(cv2.warpAffine(q,np.float32([[z,0,w/2-z*w/2],[0,z,124-z*124]]),(w,130)),None,fx=1.4,fy=1.4); c.post(lambda V:ov(V,im,X-w*.7,Y-174,min(1,(.62-v)*9)))
PX0,PY0=664,640
class _Sh: # 借用别的镜头的演法，时间错开一点
    wz=1 # 眼睛还肿着，鸟窝也还在
    def __init__(s,c): s.c=c
    def __getattr__(s,k): return (s.c.t+1.7 if k=='t' else getattr(s.c,k))
# ================= 出场卡、扇子 =================
KP=dict(who='hanli',name='韩立',zi='凡',tou='能跑就跑　绝不逞强',xiao='七玄门弟子，爱好排队，擅长跑路',zhi=[('排队','第 3701 号'),('跑路','9999'),('寿命','未完待续')],zhu=[('木','#2f9a4a',0),('火','#d8402a',0),('土','#c8902a',0),('缺','#999',1),('水','#2f7fc8',0)])
g=T0['ka']; TT=dict(gun=g+.02,men=g+.55,zhuan=g+.88,ban=g+1.2,jian=(g+1.42,g+3.85,g+4.65,g+5.35),tui=g+DUR['ka']-.46); KA=ka.Ka(KP,TT,int(os.environ.get('KSPP','16')))
from jingp import CAM
for q in SH:
    n=L[q['b']][0]
    if n in CAM: lu,mo=CAM[n]; q.update(lu=lu if callable(lu) else Lu(lu),mo=mo)
if __name__=='__main__':
    t=T0; riyue.install([(t['ri1'],.45,'kai'),(t['ri2'],.35,'kai'),(t['ri3'],.4,'he'),(t['nian'],.22,'he'),(t['sannian'],.45,'kai')],years=(at('nian',.42),(at('nian',2.46)-at('nian',.42))/6,at('ri2',.4),T0['nian']+.05,['第一年','第二年','第三年']))
    f0=lib6.frame; keep={}
    def cue(t,V):
        q=next((x[2] for x in CUES if x[0]<=t<x[1]),''); q and kit.V.put(*kit.V.text('cue',q))
    def fr(t):
        if not(TT['gun']<=t<TT['tui']+.44): return f0(t)
        if 'z' not in keep: C=list(CUES); CUES[:]=[]; keep['z']=f0(g+.01).copy(); CUES[:]=C
        u=t-g; b=keep['z'].astype(np.float32); m=b.mean(2,keepdims=True); k=.32*min(1,u*7)*min(1,max(0,(TT['tui']+.44-t)*6)); b=(b*(1-k)+m*k)*(1-.4*k); fl=max(0,1-u*9)*.55; b=b*(1-fl)+255*fl; V=kit.V; V.out[:]=KA.draw(t,b); cue(t,V); return V.out
    lib6.frame=fr; run(sys.modules[__name__])
