# -*- coding: utf-8 -*-
"""《好感每天翻倍》照原著搭的场景：BYY 百药园 / SD 荒山窄道 / XSJ 血色禁地外 / ZY 黄枫谷杂役院 / XTD 虚天殿 / CM 空城门外 / LJ 渡劫孤峰 / CSZ 废矿里的古传送阵"""
import math,numpy as np
import real,setsyr,real3d as R3
from changjing import reg,decal,tx,svgm
from real3d import B,M,box,cyl,E,H,FIRE,part,gridT,tube,cylm,sph,boxm,tuftm,rockm,plane,lattice,tiles,noise3,maple_leaf
from xijing import luan,lun,ping,shu,RN,cong,hua,jue
from changlfy import yuanshan
from hgcj import deng
SF='Noto Serif CJK SC'; HL=lambda c,k=1.:np.array(H(c))*k
def di_(b,k,f,X,Z,mat,col,n=220,m=200): # 高低不平的地
    x,z=np.meshgrid(np.linspace(*X,n),np.linspace(*Z,m)); y=f(x,z); b.put(M(k,lambda:part(np.stack([x,y,z],-1).reshape(-1,3),gridT(m,n)[:,[0,2,1]],(1,1,1)),mat),(0,0,0),tint=col)
def nz(x,z,k=.5,s=3): return noise3(np.stack([x*k,0*x,z*k],-1).reshape(-1,3),s,4).reshape(x.shape)
def gun(b,A,Bp,r,col,mat=48): b.put(M(('gun',round(r,3),tuple(np.round(np.array(Bp)-A,2))),lambda:tube([(0,0,0),tuple(np.array(Bp,float)-A)],[r,r*.92],(1,1,1),12,14),mat),tuple(A),tint=H(col))
def shibi(b,r,n,ok,Z,col,ky=(-.3,6.),kx=(-9,9),s=(.8,1.6),mat=41): # 大石头堆成的山壁
    for i in range(n):
        x,y=r.uniform(*kx),r.uniform(*ky); k=r.uniform(*s)
        if ok(x,y,k): b.put(M(('rk',i%6,mat),lambda i=i:rockm(i%6),mat),(x,y,Z(x,y)+r.uniform(-.15,.35)),r.uniform(0,6),k,tint=HL(col)*r.uniform(.76,1.10))
# ================= 百药园：两座小山夹着一块盆地，一畦一畦的灵药 =================
def lingzhi(): # 灵芝
    V=[lun([(.001,0),(.03,0),(.026,.16),(.03,.22),(.001,.22)],24,30),lun([(.001,.20),(.10,.20),(.17,.23),(.175,.25),(.12,.29),(.05,.305),(.001,.305)],40,40)]; return R3.join(V)
def byy():
    b=B(); r=RN(81); f=lambda x,z:np.maximum(np.abs(x)-4.6,0)**1.5*.42*np.clip((z-3)/6,0,1.2)+np.clip(z-15,0,99)*.06+.05*nz(x,z)-.03
    di_(b,'byd',f,(-24,24),(-4,40),56,(1,1,1)); g=lambda x,z:float(f(np.array([[x]]),np.array([[z]]))[0,0])
    b.put(M('byl',lambda:part(np.array([[s*(.82+.10*math.sin(z*1.7+s)),.02,z] for z in np.linspace(-3,13.2,90) for s in(-1,1)],float),gridT(90,2)[:,[0,2,1]],(1,1,1),N=np.tile([0,1.,0],(180,1))),40),(0,.02,0),tint=(.44,.40,.34))
    PL=[('#7a5a9a','#a88ac0','#4a6a3a'),('#7a3024','#b0603c','#4a1a14'),('#5a8a78','#a8c8b0','#3a5a4a'),('#b08a3c','#d8c078','#6a5020'),('#5a74a0','#94a8c8','#486a3c'),('#8a5a30','#b88a50','#4a3018')]; k=0
    for s in(-1,1):
        for j,z in enumerate((5.0,7.05,9.1,11.1)): # 药畦：木框、黑土、一排排灵药
            x0,x1=s*1.15,s*4.35; a,c=min(x0,x1),max(x0,x1); box(b,a,c,-.05,.17,z,z+1.35,40,'#5a4030',.02); C='#8a5e3c'
            for q in((a,c,z-.06,z),(a,c,z+1.35,z+1.41)): box(b,q[0]-.06,q[1]+.06,-.05,.25,q[2],q[3],42,C,.012)
            for q in((a-.06,a),(c,c+.06)): box(b,q[0],q[1],-.05,.25,z,z+1.35,42,C,.012)
            P=PL[k%6]; kind=k%4; k+=1
            for u in np.arange(a+.24,c-.1,.42):
                for v in(.33,.98):
                    X,Z=u+r.uniform(-.05,.05),z+v+r.uniform(-.05,.05); yw=r.uniform(0,6)
                    if kind==0:
                        b.put(M(('yao0',k),lambda k=k:cong(300+k,('#4a6a30','#6a8a3c','#3a5626'),2600,(.09,.15),.34),47),(X,.30,Z),yw,.27*r.uniform(.8,1.2))
                        for _ in range(9): b.put(M(('xh',P[0]),lambda P=P:cong(340,(P[0],P[1]),46,(.35,.6),.62),47),(X+r.normal(0,.12),.40+r.uniform(-.04,.12),Z+r.normal(0,.12)),r.uniform(0,6),.030*r.uniform(.7,1.3))
                    elif kind==1: b.put(M('lzh',lingzhi,50),(X,.16,Z),yw,.85*r.uniform(.6,1.25),(r.normal(0,.12),r.normal(0,.12)),H(P[0])); [b.put(M('lzh',lingzhi,50),(X+r.uniform(-.17,.17),.15,Z+r.uniform(-.16,.16)),yw+q,r.uniform(.28,.6),(r.normal(0,.2),r.normal(0,.2)),H(P[q%2])) for q in range(3)]
                    elif kind==2: b.put(M(('tfy',P[0]),lambda P=P:tuftm(33,60,.30,(P[0],P[1])),47),(X,.14,Z),yw,1.35*r.uniform(.8,1.2)); b.put(M(('zhu',P[1]),lambda:sph(10,14),51),(X,.50,Z),0,.032,tint=HL(P[1],.05))
                    else: b.put(M(('hu9',P[0]),hua(P[1],'#fff2c0',6),47),(X,.15,Z),yw,1.9*r.uniform(.8,1.1)); b.put(M(('jue',1),lambda:jue(1),47),(X+.1,.13,Z),yw,.30)
    for i in range(1500):
        z=r.uniform(-1,13); q=r.choice([-1,1]); x=q*(.82+.10*math.sin(z*1.7+q)+r.normal(.03,.055)); b.put(M(('cp',i%5,0),lambda i=i:tuftm(20+i%5,46,.15,('#4f6a2e','#8a9a4a')),47),(x,.0,z),r.uniform(0,6),r.uniform(.3,.85))
    # 茅屋
    X,Z=2.3,14.2; y=.02; box(b,X-1.9,X+1.9,y-.2,2.05,Z,Z+2.4,43,'#c8a878',.02); [box(b,X+u-.07,X+u+.07,y-.2,2.15,Z-.05,Z+.02,42,'#6a4430',.012) for u in(-1.85,-.62,.62,1.85)]; box(b,X-.5,X+.5,0,1.72,Z-.04,Z,42,'#7a5036',.01); lattice(b,X-1.6,X-.85,.75,1.5,Z-.03,'#5a3a28','#ffd9a0',.7); lattice(b,X+.85,X+1.6,.75,1.5,Z-.03,'#5a3a28','#ffd9a0',.7)
    for s in(-1,1): # 茅草顶
        b.put(M(('mao',s),lambda s=s:(lambda V:part(V.reshape(-1,3),gridT(60,120)[:,[0,2,1]] if s<0 else gridT(60,120),(1,1,1)))(np.array([[[(u*2.5)*(1-.10*v),2.0+1.45*v+.018*math.sin(u*170+math.sin(v*9)*5)-.05*((v*5)%1)-.10*(v<.03),s*1.75*(1-v)] for u in np.linspace(-1,1,120)] for v in np.linspace(0,1,60)])),57),(X,0,Z+1.2),tint=H('#8a6c44'))
    b.put(M('maoj',lambda:tube([(-2.35,0,0),(0,.03,0),(2.35,0,0)],[.15,.17,.15],(1,1,1),14,40),57),(X,3.46,Z+1.2),tint=H('#6e5432'))
    # 竹篱笆、小旗（禁制）
    for i,x in enumerate(np.arange(-7.4,7.5,.34)):
        if abs(x)<.9: continue
        z=13.1-.02*x*x; yy=g(x,z); cyl(b,round(x,2),round(z,2),.035,round(yy-.1,2),round(yy+.95+.08*math.sin(i*2.1),2),48,('#a8b04a','#c4b860')[i%2])
    for s in(-1,1):
        P=[(s*x,g(s*x,13.1-.02*x*x)+.62,13.03-.02*x*x) for x in np.linspace(.9,7.4,14)]; b.put(M(('zhl',s),lambda P=P:tube(P,[.028]*14,(1,1,1),8,60),48),tint=H('#b8a850'))
        for z,c in((12.6,'#2f9a8a'),):
            x=s*.98; cyl(b,x,z,.022,0,1.15,48,'#7a5030'); b.put(M('xqi',lambda:part(np.array([[0,0,0],[.34,-.10,.02],[0,-.26,0]],float),np.array([[0,1,2],[2,1,0]]),(1,1,1)),57),(x,1.12,z),0 if s<0 else math.pi,1.,tint=H(c))
    box(b,-1.05+.0,-.93,0,.01,5,5.01,42,'#7a5030',.001); X2=-3.0
    for i,(x,z,s) in enumerate(((-7.6,12.8,1.0),(7.9,11.4,1.05),(-9.6,17,1.2),(10.8,17,1.2),(-3.6,18.5,1.15),(6.8,19.5,1.2),(-14,22,1.3),(15,23,1.3))): shu(b,x,z,s,i,g(x,z))
    for i in range(1800):
        x,z=r.uniform(-9,9),r.uniform(1.5,15)
        if abs(x)<1.0 or (1.0<abs(x)<4.5 and 4.8<z<12.6): continue
        b.put(M(('cp',i%5,0),lambda i=i:tuftm(20+i%5,46,.15,('#4f7a2e','#9cb84e')),47),(x,g(x,z)-.01,z),r.uniform(0,6),r.uniform(.5,1.15))
    for i in range(9000):
        x=r.choice([-1,1])*r.uniform(4.5,17.5); z=r.uniform(1.,26)
        b.put(M(('pc',i%6),lambda i=i:tuftm(120+i%6,60,.26,(('#4a5e2a','#7a8440'),('#5a6a30','#94904c'))[i%2]),47),(x,g(x,z)-.03,z),r.uniform(0,6),r.uniform(.7,1.7))
    for i in range(46):
        x=r.choice([-1,1])*r.uniform(4.9,11); z=r.uniform(3,20); k=r.uniform(.10,.42); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,g(x,z)+k*.1,z),r.uniform(0,6),k,tint=HL('#8a8478')*r.uniform(.8,1.1))
    yuanshan(b,((-34,62,7.6,1.0,-6),(-14,84,7.,1.15,-6),(12,90,7.,1.3,-6),(36,64,7.8,.95,-6),(-60,90,9.,1.1,-6),(62,92,9.,1.1,-6))); return b
BYL=dict(setsyr.PKN); reg('BYY',byy,'BYL',E((-.62,.56,-.52),(4.5,3.75,2.75),'#2f7cc0','#7cc0e2','#d9ece8','#fff2d2','#dcebe6',fogd=.006,ctop=-60.,cden=0.,expo=.98,sk=.98,gk=.5,cl=1.),BYL,real.DAYL,.60)
# ================= 荒山窄道：两边石壁，翻了的板车 =================
def lunzi(R=.42): # 车轮
    V=[tube([(R*math.cos(a),R*math.sin(a),0) for a in np.linspace(0,6.283,30)],[.045]*30,(1,1,1),10,80),tube([(0,0,-.10),(0,0,.10)],[.07,.07],(1,1,1),12,4)]+[tube([(0,0,0),(R*math.cos(a),R*math.sin(a),0)],[.026,.022],(1,1,1),8,6) for a in np.arange(0,6.28,.785)]; return R3.join(V)
def shandao():
    b=B(); r=RN(91); f=lambda x,z:.10*nz(x,z,.7,2)-.05+np.clip(np.abs(x)-3.6,0,9)**1.2*.5
    di_(b,'sdd_',f,(-14,14),(-3,60),40,(.46,.38,.30))
    for s in(-1,1):
        for i in range(120): z=r.uniform(3.5,34); y=r.uniform(-.2,1)*(4.6+.05*z); k=r.uniform(.9,1.9); y=y*min(1,(z-1.5)/6); x=s*(4.0+.55*math.sin(z*.5+s)+y*.20+r.uniform(0,1.4)+k*.35); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,y,z),r.uniform(0,6),k,tint=HL('#9c8470')*r.uniform(.72,1.08))
    for i in range(260): x,z=r.uniform(-4.4,4.4),r.uniform(1,24); k=r.uniform(.02,.12)*(2 if r.random()<.06 else 1); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,k*.25,z),r.uniform(0,6),k,tint=HL('#948472')*r.uniform(.8,1.1))
    # 翻倒的板车、散落的箱子
    X,Z=3.05,8.6; yw=-.35; c,s_=math.cos(yw),math.sin(yw); b.put(M('ban',lambda:boxm(1.9,.07,1.0,.02),42),(X,.62,Z),yw,1.,(-.95,0),H('#8a5c3a')); [b.put(M(('bant',i),lambda:boxm(1.9,.28,.05,.012),42),(X+u*0,.62+v,Z+w),yw,1.,(-.95,0),H('#74492c')) for i,(u,v,w) in enumerate(((0,.42,-.22),(0,-.38,.30)))]
    b.put(M('lunz',lunzi,48),(X-.72,.80,Z-.62),yw+.1,1.15,(-.95+0,0),H('#7a5030')); b.put(M('lunz',lunzi,48),(1.55,.07,8.35),.6,1.1,(math.pi/2-.06,0),H('#7a5030')); gun(b,(X-.9,.35,Z-.1),(X-2.1,.10,Z-.9),.04,'#8a5c3a')
    for x,z,k,a in((2.0,9.2,.52,.5),(3.9,7.5,.44,-.3),(-2.7,8.7,.50,.8)): b.put(M('mxz',lambda:R3.join([boxm(1,.62,.72,.03)]),42),(x,.31*k,z),a,k,tint=H('#9a6238')); b.put(M('mxb',lambda:boxm(1.04,.09,.76,.012),53),(x,.36*k,z),a,k,tint=H('#8a7a5a'))
    R3.deadtree(b,-3.5,8.2,.82); R3.deadtree(b,4.6,13.5,1.1,1.); R3.deadtree(b,-4.4,16.,1.2,2.)
    for i in range(420):
        x,z=r.uniform(-5,5),r.uniform(1.5,22)
        if abs(x)<2.5 and r.random()<.86: continue
        b.put(M(('kc',i%4),lambda i=i:tuftm(50+i%4,50,.22,('#8a7a3c','#c8b46a')),47),(x,-.01,z),r.uniform(0,6),r.uniform(.6,1.5))
    yuanshan(b,((-16,80,6.,1.5,-8),(4,92,7.,1.5,-8),(22,84,6.4,1.3,-8))); return b
SDL=dict(setsyr.PKN); reg('SD',shandao,'SDL',E((-.46,.40,-.72),(5.2,3.5,2.1),'#5a6cae','#c8a0a0','#f8c890','#ffc070','#e8b898',fogd=.010,ctop=-60.,cden=0.,expo=1.0,sk=.92,gk=1.,cl=1.),SDL,((.60,.60,.64),(.18,.32,.46),(.12,.20,.32),None),.60)
# ================= 血色禁地外：七派的旗子，红雾封着的山 =================
QP=(('黄枫谷','#e0a52a'),('掩月宗','#b8c4e8'),('灵兽山','#4aa050'),('清虚门','#4a8ad0'),('化刀坞','#c8402e'),('天阙堡','#8a58b8'),('巨剑门','#30343c'))
def qizi(b,x,z,t,c,h=3.9,flip=1):
    cyl(b,x,z,.05,0,h+.35,48,'#5a3424'); b.put(M('qtou',lambda:sph(14,20,sc=(.6,1.5,.6)),53),(x,h+.45,z),0,.10,tint=H('#e2b04a')); gun(b,(x-.42,h+.08,z),(x+.42,h+.08,z),.026,'#5a3424')
    dk='#1a1418' if t=='掩月宗' or t=='黄枫谷' else '#fff4dc'; s=f'<rect width="300" height="840" fill="{c}"/><rect x="14" y="14" width="272" height="812" fill="none" stroke="{dk}" stroke-width="7" opacity=".8"/>'+''.join(tx(150,232+i*216,178,ch,dk,900,SF) for i,ch in enumerate(t))
    def f():
        V,N,C,T=svgm(s,300,840,.80,2.24,170); V=V.copy(); u=(V[:,0]+.4); v=(1.12-V[:,1]); d=.10*np.sin(u*6+v*2.2+len(t)+ord(t[0])%5)*np.clip(v/1.2,0,1); V[:,2]+=d; return V,N,C,np.vstack([T,T[:,[0,2,1]]])
    b.put(M(('qz',t),f,57),(x,h-1.06,z-.03),0,1.)
def xsj():
    b=B(); r=RN(101); f=lambda x,z:.12*nz(x,z,.5,2)-.06
    di_(b,'xsd',f,(-40,40),(-4,70),46,HL('#b0705a')); C='#6a3a38'
    # 裂开的石地台
    for j,z in enumerate(np.arange(3.6,9.3,.95)):
        x=-5.2+(.4 if j%2 else 0)
        while x<5.2:
            w=float(r.uniform(.9,1.6))
            if r.random()>.14: box(b,round(x+.02,2),round(x+w-.02,2),-.08,round(float(r.uniform(.0,.05)),3),z+.02,z+.93,41,HL('#9a7a70')*r.uniform(.72,1.05),.03,round(float(r.normal(0,.012)),3))
            x+=w
    # 禁地石门：两根残柱、一块大碑
    for s in(-1,1):
        X=s*2.35; b.put(M(('cz',s),lambda s=s:lun([(.001,0),(.46,0),(.46,.18),(.36,.26),(.33,.4),(.30,3.7 if s<0 else 2.9),(.24,3.95 if s<0 else 3.05),(.001,3.9 if s<0 else 2.95)],40,90),41),(X,0,11.4),tint=H(C)); [b.put(M('czl',lambda:tube([(.34*math.cos(a),a*.30,.34*math.sin(a)) for a in np.linspace(0,9.4,60)],[.045]*60,(1,1,1),8,160),41),(X,.5,11.4),s,1.,tint=H('#8a4a40'))]
    b.put(M('dbei',lambda:boxm(1.55,2.7,.42,.09),41),(0,1.25,12.1),0,1.,(0,.03),H('#5a3432')); decal(b,'xsjd','<rect width="600" height="1040" fill="#4a2a2a"/>'+''.join(tx(300,235+i*235,216,ch,'#ff5a3c',900,SF) for i,ch in enumerate('血色禁地')),600,1040,0,1.32,11.86,1.22,2.11,57,.95,d=330)
    # 枯骨似的黑石尖
    for i in range(46):
        x=r.uniform(-1,1)*24; z=r.uniform(12,34)
        if abs(x)<3.2 and z<15: continue
        h=r.uniform(1.6,6.5); b.put(M(('jian',i%4),lambda i=i:lun([(.001,0),(.34,0),(.26,.3),(.16,.62),(.07,.9),(.001,1.)],12,40),41),(x,-.1,z),r.uniform(0,6),h*.62,(r.normal(0,.16),r.normal(0,.16)),HL('#5a3a40')*r.uniform(.7,1.1),sy=h)
    for i,(t,c) in enumerate(QP): X_=(-5.7,-4.3,-3.0,-1.8,1.9,3.3,4.8)[i]; qizi(b,X_,9.7-.035*X_*X_,t,c,3.45)
    for i in range(300): x,z=r.uniform(-9,9),r.uniform(1,16); k=r.uniform(.02,.13); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,k*.2,z),r.uniform(0,6),k,tint=HL('#7a4a44')*r.uniform(.8,1.1))
    R3.deadtree(b,-7.4,10.4,1.1); R3.deadtree(b,7.6,10.8,1.15,1.4)
    [b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),45),(x,y,z),i*1.9,w,tint=H('#8a4440'),sy=w*k) for i,(x,z,w,k,y) in enumerate(((-34,60,6.6,1.0,-8),(-15,74,6.6,1.25,-8),(5,84,7.6,1.35,-8),(24,70,6.6,1.15,-8),(44,66,7.,.95,-8)))]; return b
XSL=dict(setsyr.PKN); reg('XSJ',xsj,'XSL',E((-.60,.52,-.56),(4.6,3.5,2.7),'#6a4a78','#c07a80','#f0b098','#ffc090','#d88a80',fogd=.012,ctop=-60.,cden=0.,expo=.98,sk=.90,gk=.9,cl=1.),XSL,((.62,.62,.66),(.20,.32,.46),(.14,.20,.32),None),.60)
# ================= 黄枫谷杂役院：一张石桌两个凳 =================
def zy(fan=0):
    b=B(); r=RN(111); b.put(M('zyg',lambda:plane(-60,60,-10,60),40),(0,-.02,0),tint=(.44,.37,.29))
    for i in range(26): x=.3+1.25*math.sin(i*.9)*(.4+.6*(i%3)/2)+r.uniform(-.3,.3); z=2.0+i*.30; k=r.uniform(.26,.42); b.put(M(('lnf',i%3),lambda i=i:luan(i%3,(1.25,.12,1.)),41),(x,.0,z),r.uniform(0,6),k,tint=HL('#b0a48c')*r.uniform(.8,1.1))
    # 通铺木屋
    X0,X1,Z=-7.2,3.6,10.2; box(b,X0,X1,0,2.35,Z,Z+.25,42,'#8a5a3c',.01); [box(b,x-.08,x+.08,0,2.5,Z-.07,Z+.02,42,'#5d3826',.015) for x in np.arange(X0,X1+.1,1.8)]; box(b,X0,X1,.0,.22,Z-.5,Z+.2,41,'#a89a80',.03); box(b,X0,X1,2.24,2.44,Z-.09,Z+.02,42,'#5d3826',.015)
    for i,x in enumerate(np.arange(X0+.3,X1-1,1.8)):
        if i in(2,5): box(b,x+.1,x+1.1,.22,2.05,Z-.05,Z,42,'#6a4028',.012); box(b,x+.98,x+1.02,1.0,1.2,Z-.07,Z-.05,53,'#c89a4a',.004)
        else: lattice(b,x,x+1.2,.95,1.95,Z-.03,'#4f3022','#ffc880',1.6 if i in(1,3) else .5)
    tiles(b,X0-.4,X1+.4,lambda u:2.36+1.35*u**1.15,Z-1.25,Z+1.0,'#66707a'); b.put(M('zyj',lambda:tube([(X0-.6,.12,0),(X0,0,0),(X1,0,0),(X1+.6,.12,0)],[.13,.11,.11,.13],(1,1,1),12,60),55),(0,3.72,Z+1.0),tint=H('#4c565c'))
    deng(b,-1.9,1.55,Z-.72,2.3)
    # 石桌石凳，两碗饭，一碟菜
    TX,TZ=.10,6.75; b.put(M('zyt',lambda:lun([(.001,0),(.30,0),(.30,.05),(.20,.12),(.17,.30),(.24,.46),(.62,.52),(.64,.60),(.60,.64),(.001,.64)],60,70),41),(TX,0,TZ),tint=H('#b8ad96'))
    for s in(-1,1): b.put(M('zyd',lambda:lun([(.001,0),(.17,0),(.22,.12),(.22,.28),(.17,.39),(.001,.40)],40,40),41),(TX+s*1.02,0,TZ+.12),tint=H('#a89d86'))
    b.put(M('dz',lambda:lun([(.001,.01),(.08,.012),(.15,.045),(.156,.052),(.09,.0),(.001,.0)],60,40),50),(TX+.02,.64,TZ-.08),0,1.,tint=H('#e4ecee')); [b.put(M('cai3',lambda:sph(10,14,.08,2),57),(TX+.02+.06*math.cos(i*1.3)*(i>0),.69,TZ-.08+.06*math.sin(i*1.3)),i,.034,tint=H(('#6a9a3c','#c8502e')[i%2])) for i in range(6)]
    if fan: # 他留下的那碗饭，上面堆着肉
        for s in(-1,1):
            X=TX+s*.33; b.put(M('fwan',lambda:lun([(.001,0),(.07,0),(.08,.03),(.15,.09),(.17,.16),(.155,.16),(.13,.10),(.001,.08)],50,40),50),(X,.64,TZ-.22),tint=H('#e8eef2')); b.put(M('fan3',lambda:sph(18,26,.05,3,(1,.62,1)),57),(X,.79,TZ-.22),0,.148,tint=H('#fffaf0'))
            if s>0: [b.put(M('rou',lambda:boxm(.10,.045,.07,.014),50),(X+u,.875+v,TZ-.22+w),q,1.,(.12,.1),H('#a8442a')) for u,v,w,q in((-.05,0,-.03,.3),(.05,.0,-.02,-.4),(0,.045,-.03,.1),(.01,.0,.06,1.))]
    # 水缸、柴火垛、扫帚
    b.put(M('shg',lambda:lun([(.001,0),(.30,0),(.44,.2),(.46,.48),(.40,.72),(.44,.78),(.37,.78),(.33,.7),(.001,.62)],60,60),50),(4.15,0,8.2),tint=H('#5a4034'))
    for j in range(6):
        for i in range(9-j%2): b.put(M('chai',lambda:tube([(0,0,-.32),(0,.0,.32)],[.075,.07],(1,1,1),12,8),48),(-5.2+i*.158+.08*(j%2),.08+j*.135,8.55),0,1.,tint=HL('#8a5e3c')*r.uniform(.8,1.15)); b.put(M('chaid',lambda:cylm(.066,.066,.006,20),42),(-5.2+i*.158+.08*(j%2),.08+j*.135,8.225),0,1.,(-math.pi/2,0),H('#e0b880'))
    gun(b,(4.75,.0,9.0),(4.95,1.55,9.9),.022,'#a87a44'); b.put(M('szt',lambda:tuftm(77,120,.55,('#b08a44','#d8b870')),57),(4.72,.02,8.98),0,1.)
    for i,(x,z,s) in enumerate(((5.9,11.5,1.05),(-9.3,12.5,1.1),(8.8,15,1.25),(4.9,17,1.2),(-4.,18.5,1.25),(-13,18,1.3),(13,19,1.3))): R3.maple(b,x,z,s,i)
    RX=[]
    for i in range(2600): b.put(M(('fl3',i%3),lambda i=i:maple_leaf(i%3,('#c8882c','#a85a22','#d8b050'),1),47),(r.normal(2.2,4.2),.012+.02*r.random(),r.uniform(.6,10.)),r.uniform(0,6),r.uniform(.8,1.7),(r.normal(0,.35),r.normal(0,.35)))
    for i in range(160):
        x,z=r.uniform(-8,8),r.uniform(2,10)
        if abs(x)<3.2: continue
        b.put(M(('cp',i%5,2),lambda i=i:tuftm(20+i%5,46,.15,('#6a8a34','#b8c460')),47),(x,-.012,z),r.uniform(0,6),r.uniform(.6,1.3))
    yuanshan(b,((-30,66,7.,1.05,-7),(-8,84,7.,1.2,-7),(18,78,7.,1.15,-7),(42,72,7.6,1.,-7))); return b
ZYL=dict(setsyr.PKN); _zy=lambda:E((-.74,.30,-.44),(5.2,3.3,1.75),'#4a70a8','#a8b4bc','#f8d09a','#ffc878','#e8c8a0',fogd=.007,ctop=-60.,cden=0.,expo=1.02,sk=.90,gk=1.,cl=1.,lamps=[FIRE(-1.9,1.75,9.3,1.2,.15)]); ZYF=dict(setsyr.PKN)
for _k,_f,_n,_d in(('ZY',zy,'ZYL',ZYL),('ZYF',lambda:zy(1),'ZYF',ZYF)): reg(_k,_f,_n,_zy(),_d,((.60,.61,.64),(.18,.33,.47),(.12,.21,.32),None),.60)
ZNL=dict(setsyr.PKN); reg('ZYN',zy,'ZNL',E((.42,.60,-.52),(.62,.78,1.10),'#0f1c38','#2c4468','#5f7ba0','#b9cfe6','#4a6484',fogd=.010,ctop=-60.,cden=0.,star=1.,expo=1.55,sk=.62,cl=.6,lamps=[FIRE(-1.9,1.75,9.2,2.6,.15)]),ZNL,((.60,.60,.66),(.26,.34,.44),(.16,.24,.34),None),.44)
# ================= 虚天殿：大鼎，蓝火 =================
def xtd():
    b=B(); X,Z,Hh=8.5,17.,9.5; b.put(M('xtf',lambda:plane(-X,X,-4,Z),58),tint=H('#5a7480')); W='#4a6470'
    box(b,-X,X,-.1,Hh,Z,Z+.3,41,W,.02); [box(b,*sorted((s*X,s*(X+.3))),-.1,Hh,-4,Z,41,W,.02) for s in(-1,1)]
    for i in range(9): # 后墙一格格石砖浮线
        box(b,-X,X,i*1.05,i*1.05+.05,Z-.04,Z,41,'#5f7c88',.01)
    for s in(-1,1): # 两排盘龙玉柱
        for j,z in enumerate((5.6,9.0,12.4)):
            x=s*4.55; b.put(M('yzh',lambda:lun([(.001,0),(.72,0),(.72,.22),(.56,.34),(.50,.5),(.46,7.6),(.56,7.8),(.62,8.0),(.001,8.0)],90,260),41),(x,0,z),tint=H('#a8b4ac')); [b.put(M('yzq',lambda:lun([(.475,0),(.53,.03),(.53,.17),(.475,.20)],50,16),53),(x,y,z),tint=H('#d8b050')) for y in(.62,3.6,6.9)]
            P=[(.56*math.cos(a),.95+a*.40,.56*math.sin(a)) for a in np.linspace(0,14,90)]; b.put(M('long',lambda:tube(P,[.03]+[.10]*70+[.07]*19,(1,1,1),12,320),53),(x,0,z),j*1.2,1.,tint=H('#8a6a34'))
    # 三层祭台
    CZ=10.6
    for i,q in enumerate((3.3,2.75,2.2)): b.put(M(('jt',i),lambda q=q:lun([(.001,0),(q,0),(q+.03,.04),(q+.03,.24),(q-.04,.30),(.001,.30)],96,40),41),(0,.28*i,CZ),tint=HL('#7f9ea4')*(.92+.05*i)); b.put(M(('jtl',i),lambda q=q:tube([(q*math.cos(a),0,q*math.sin(a)) for a in np.linspace(0,6.283,60)],[.028]*60,(1,1,1),8,160),53),(0,.28*i+.30,CZ),tint=H('#d8b050'))
    # 虚天鼎：圆肚、三足、双耳
    G='#4f8a80'; y0=.86; b.put(M('xtd',lambda:lun([(.001,.72),(.55,.74),(.98,.95),(1.20,1.30),(1.24,1.62),(1.14,1.90),(1.06,2.02),(1.22,2.10),(1.24,2.20),(1.02,2.20),(.98,2.05),(.001,1.5)],96,120),53),(0,y0,CZ),tint=H(G))
    for y,q in((1.28,1.215),(1.72,1.235)): b.put(M(('dw',q),lambda q=q:tube([(q*math.cos(a),0,q*math.sin(a)) for a in np.linspace(0,6.283,50)],[.035]*50,(1,1,1),8,160),53),(0,y0+y,CZ),tint=H('#c8a850'))
    for i in range(16): a=i*2*math.pi/16; b.put(M('dwen',lambda:sph(12,18,sc=(1,1,.4)),53),(1.23*math.sin(a),y0+1.50,CZ-1.23*math.cos(a)),-a,.105,tint=H('#c8a850'))
    for i in range(3): a=math.pi+i*2.094+.0; b.put(M('zu',lambda:tube([(0,1.02,0),(.16,.80,0),(.10,.40,0),(.16,.08,0),(.24,.0,0)],[.24,.20,.14,.15,.17],(1,1,1),20,50),53),(.72*math.cos(a+.52),y0,CZ+.72*math.sin(a+.52)),-(a+.52),1.,tint=H(G))
    for s in(-1,1): b.put(M('er',lambda:tube([(-.26,0,0),(-.28,.42,0),(-.18,.60,0),(.18,.60,0),(.28,.42,0),(.26,0,0)],[.075]*6,(1,1,1),14,60),53),(s*.98,y0+2.12,CZ),.35*s,1.,tint=H(G))
    for s in(-1,1): # 长明灯
        for z in(4.2,7.4): b.put(M('cmd',lambda:lun([(.001,0),(.26,0),(.26,.08),(.09,.16),(.06,1.05),(.20,1.18),(.24,1.30),(.001,1.24)],40,60),53),(s*2.9,0,z),tint=H('#8a9a8a')); b.put(M('cmh',lambda:sph(14,18,sc=(.7,1.5,.7)),51),(s*2.9,1.42,z),0,.10,tint=np.array([.20,.62,1.])*.10)
    return b
XTL=dict(setsyr.CJN); reg('XTD',xtd,'XTL',E((0,1,0),(0,0,0),'#2a4456','#2a4456','#34566a','#ffffff','#000000',fogd=.0,cl=0,gk=0,expo=1.35,sk=.55,lamps=[(0,4.0,10.4,4.0,7.0,9.4,.5)]+[(s*2.9,1.62,z,.8,2.0,3.2,.12) for s in(-1,1) for z in(4.2,7.4)]+[(-.5,4.6,1.2,14.,13.4,12.8,.9)]),XTL,((.62,.62,.64),(.34,.32,.30),(.30,.24,.18),(0,3.2,9.,(.62,.42,.20),.8)),.42,(-.35,.75,-.5))
# ================= 空城：人都从城门里出来了 =================
def cm():
    b=B(); r=RN(121); f=lambda x,z:.06*nz(x,z,.4,2)-.03; di_(b,'cmd_',f,(-60,60),(-6,90),56,(1.05,1.0,.85))
    b.put(M('cml',lambda:part(np.array([[s*(1.75+.12*math.sin(z*.9+s)+.02*max(0,z-10)),.045,z] for z in np.linspace(-6,30,140) for s in(-1,1)],float),gridT(140,2)[:,[0,2,1]],(1,1,1),N=np.tile([0,1.,0],(280,1))),40),tint=(.50,.43,.33))
    Z=23.; WC='#a8998a'; r2=RN(4)
    for s in(-1,1): # 城墙
        for y in range(11):
            x=1.9
            while x<34: w=float(r2.uniform(.9,1.5)); a,c=(s*x,s*(x+w)); box(b,round(min(a,c)+.015,2),round(max(a,c)-.015,2),y*.5,y*.5+.485,Z+.02*y,Z+1.2,41,HL(WC)*r2.uniform(.78,1.08),.02); x+=w
        for i in range(24): x=s*(2.2+i*1.35); box(b,x-.45,x+.45,5.5,6.25,Z+.18,Z+.6,41,HL(WC)*r2.uniform(.85,1.05),.03)
    # 门洞、门楼
    b.put(M('mdq',lambda:tube([(1.95*math.cos(a),1.95*math.sin(a),0) for a in np.linspace(0,math.pi,40)],[.26]*40,(1,1,1),8,80),41),(0,2.3,Z-.02),tint=H('#c8bba4')); [box(b,s*1.95-.25,s*1.95+.25,0,2.35,Z-.22,Z+.3,41,'#c8bba4',.03) for s in(-1,1)]
    V=[]; b.put(M('mdt',lambda:(lambda P:part(P,np.array([[0,i+2,i+1] for i in range(len(P)-2)]+[[0,i+1,i+2] for i in range(len(P)-2)]),(1,1,1),N=np.tile([0,0,-1.],(len(P),1))))(np.array([[0,1.5,0],[-1.9,0,0],[-1.9,2.3,0]]+[[-1.9*math.cos(a),2.3+1.9*math.sin(a),0] for a in np.linspace(0,math.pi,40)]+[[1.9,0,0],[-1.9,0,0]],float)),43),(0,0,Z+1.3),tint=(.05,.04,.035))
    for x0,x1,y0 in((-1.9,1.9,4.25),): box(b,x0-.4,x1+.4,y0,5.5,Z+.03,Z+1.2,41,'#a8998a',.02)
    box(b,-1.3,1.3,4.55,5.25,Z-.10,Z+.02,50,'#23344a',.03); decal(b,'cmz','<rect width="640" height="170" fill="#23344a"/><rect x="9" y="9" width="622" height="152" fill="none" stroke="#e2b04a" stroke-width="8"/>'+''.join(tx(150+i*170,128,120,ch,'#ffe08a',900,SF) for i,ch in enumerate('嘉元城')),640,170,0,4.90,Z-.106,2.4,.64,57,1.,d=300)
    box(b,-4.4,4.4,6.0,8.0,Z+.5,Z+3.5,42,'#9a3a28',.02); [box(b,x-.12,x+.12,5.9,8.2,Z+.3,Z+.55,50,'#8e2e20',.02) for x in np.arange(-4.4,4.5,1.1)]; [lattice(b,x+.18,x+.92,6.5,7.7,Z+.46,'#5a2a1c','#ffd9a0',.5) for x in np.arange(-4.4,4.,1.1)]; box(b,-4.8,4.8,5.55,5.95,Z+.0,Z+.5,41,'#c0b29c',.03)
    tiles(b,-5.6,5.6,lambda u:8.0+1.9*u**1.35,Z-.8,Z+2.,'#4f6a66'); b.put(M('cmj',lambda:tube([(-5.7,.4,0),(-5.,.05,0),(0,0,0),(5.,.05,0),(5.7,.4,0)],[.2,.17,.17,.17,.2],(1,1,1),12,60),55),(0,9.95,Z+2.),tint=H('#3f5654'))
    for s in(-1,1): deng(b,s*2.6,3.2,Z-.6,4.6)
    # 麦田、扔下的锄头和犁
    MA=('#c89a34','#f0cc68')
    for i in range(5200):
        x=r.uniform(-1,1)*18; z=r.uniform(3.2,20)
        if abs(x)<2.5+.03*z or (z%3.6)<.35: continue
        b.put(M(('mai',i%5),lambda i=i:tuftm(60+i%5,44,.42,MA),47),(x,-.02,z),r.uniform(0,6),r.uniform(.95,1.45))
    for i in range(700): x=r.choice([-1,1])*r.uniform(1.75,2.6); z=r.uniform(-1,21); b.put(M(('cp',i%5,2),lambda i=i:tuftm(20+i%5,46,.15,('#6a8a34','#b8c460')),47),(x,0,z),r.uniform(0,6),r.uniform(.6,1.4))
    for x,z,a in((-3.1,5.6,.25),(3.35,6.4,-.3),(-3.9,8.6,-.2),(4.4,9.6,.22)): gun(b,(x,0,z),(x+a,1.35,z+.1),.026,'#8a5a32'); b.put(M('cht',lambda:boxm(.22,.05,.17,.012),53),(x+a,1.36,z+.02),0,1.,(.5,0),H('#8a96a2'))
    [shu(b,x,z,s,i,0.) for i,(x,z,s) in enumerate(((-9.5,13.5,1.2),(10.5,12.5,1.25),(-14.5,18.5,1.3),(15.5,18.,1.3)))]
    yuanshan(b,((-46,110,9.,1.0,-8),(-20,130,9.,1.2,-8),(22,126,9.,1.25,-8),(50,112,9.,1.,-8))); return b
CML=dict(setsyr.PKN); reg('CM',cm,'CML',E((-.58,.50,-.58),(4.8,3.8,2.5),'#2f78bc','#86bede','#e4e8d8','#fff0c8','#e4e6d4',fogd=.0052,ctop=-60.,cden=0.,expo=.98,sk=.98,gk=.6,cl=1.),CML,real.DAYL,.60)
# ================= 渡劫孤峰：云海里一根石柱 =================
def lj():
    b=B(); r=RN(131)
    b.put(M('ljt',lambda:lun([(.001,-.02),(2.9,-.03),(3.5,-.10),(3.75,-.45),(3.5,-1.4),(3.9,-3.2),(3.3,-6),(4.4,-11),(5.,-20)],90,200),41),(0,0,6.4),tint=H('#8a8296'))
    for i in range(70): a=r.uniform(0,6.28); d=r.uniform(3.0,3.8); k=r.uniform(.2,.62); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(d*math.cos(a),-.12-.5*r.random(),6.4+d*math.sin(a)),r.uniform(0,6),k,tint=HL('#8a8494')*r.uniform(.75,1.1))
    s='<rect width="1000" height="1000" fill="#7c7688"/>'+''.join(f'<circle cx="500" cy="500" r="{q}" fill="none" stroke="#ffd27a" stroke-width="{w}"/>' for q,w in((480,14),(430,5),(230,9)))+''.join(f'<g transform="rotate({a} 500 500)"><path d="M500 84L540 170L486 176L524 262" fill="none" stroke="#ffd27a" stroke-width="13" stroke-linejoin="round"/></g>' for a in range(0,360,45))+'<path d="M500 280L690 610H310Z M500 720L310 390H690Z" fill="none" stroke="#ffd27a" stroke-width="11"/>'
    b.put(M('ljz',lambda:(lambda V,N,C,T:(V,N,C,T[np.all(np.hypot(V[T][:,:,0],V[T][:,:,2])<2.45,axis=1)]))(*svgm(s,1000,1000,5.,5.,130,True)),41),(0,.012,6.4))
    for i in range(8): # 引雷的铜柱，有几根劈断了
        a=i*math.pi/4+.39; x,z=2.75*math.cos(a),6.4+2.75*math.sin(a); h=(2.6,1.0,2.6,2.3,.7,2.6,2.5,1.3)[i]
        if z<4.6: continue
        b.put(M('yld',lambda:lun([(.001,0),(.22,0),(.20,.16),(.10,.22),(.001,.22)],30,30),41),(x,0,z),tint=H('#8a8494')); cyl(b,x,z,.055,.2,h,53,'#c08040',.04); h>2 and b.put(M('ylj',lambda:lun([(.001,0),(.13,.05),(.06,.16),(.001,.55)],20,30),53),(x,h-.05,z),tint=H('#e2a85a'))
    for i,(x,y,z,w,k) in enumerate(((-26,-24,46,5.,1.4),(24,-26,56,5.6,1.4),(-52,-26,90,8.,1.3),(50,-26,100,8.,1.4),(4,-30,120,9.,1.1))): b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,y,z),i*1.9,w,tint=(.62,.58,.74),sy=w*k)
    return b
LJL=dict(setsyr.PKN); reg('LJ',lj,'LJL',E((.18,.80,-.56),(2.3,2.35,3.0),'#1c1a34','#3c345c','#8a6a98','#c8b0e0','#5a4a78',fogd=.006,ctop=-3.0,cden=1.,expo=1.10,sk=.80,gk=.3,cl=0.,lamps=[(1.1,3.4,5.2,4.5,5.0,7.0,.4)]),LJL,((.80,.78,.80),(.40,.34,.32),(.34,.24,.24),None),.52,(.35,.8,-.45))
# ================= 废矿深处的古传送阵 =================
def jing_(b,x,y,z,k,c,r): # 一簇灵石晶
    for i in range(6): a=i*1.05; h=(1.,.7,.55,.62,.45,.5)[i]; b.put(M('jk',lambda:lun([(.001,0),(.13,0),(.15,.62),(.001,1.)],6,12),50),(x+.10*k*math.cos(a)*(i>0),y,z+.10*k*math.sin(a)*(i>0)),a,k*h,(.35*math.sin(a)*(i>0),-.35*math.cos(a)*(i>0)),H(c)); 
    b.put(M('jkg',lambda:sph(10,12),51),(x,y+.22*k,z-.12*k),0,.05*k,tint=HL(c,.10))
def csz():
    b=B(); box(b,-12,12,-1,12,15.2,15.6,41,'#4a443c',.02);  r=RN(141); f=lambda x,z:.09*nz(x,z,.8,2)-.05; di_(b,'csd',f,(-10,10),(-4,16),41,HL('#8a8478')); C='#827c74'
    shibi(b,r,230,lambda x,y,k:not(abs(x-.1)<1.0 and 5.6<y),lambda x,y:12.6-.07*x*x,C,(-.4,8.),(-8,8),(1.0,2.0))
    for s in(-1,1):
        for i in range(120): z=r.uniform(2.,12.5); y=r.uniform(-.3,8); k=r.uniform(.9,1.8); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(s*(5.4+k*.4-.05*y*y*.5+r.uniform(0,.7)),y,z),r.uniform(0,6),k,tint=HL(C)*r.uniform(.70,1.06))
    for i in range(90): x,z=r.uniform(-6,6),r.uniform(3,13); (abs(x+.2)>.8 or abs(z-7.4)>.8) and b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,7.6+r.uniform(-.2,.6),z),r.uniform(0,6),r.uniform(1.,1.9),tint=HL(C)*r.uniform(.6,.95))
    # 阵台：两层八角石，上面刻着阵纹，六根石柱
    CX,CZ=1.05,8.9
    for i,q in enumerate((2.75,2.35)): b.put(M(('zt8',i),lambda q=q:lun([(.001,0),(q,0),(q,.20),(q-.06,.24),(.001,.24)],8,20),41),(CX,.22*i,CZ),math.pi/8,1.,tint=HL('#a8a494')*(.95+.08*i))
    P='<path d="M500 90L855 705H145Z M500 910L145 295H855Z" fill="none" stroke="#fff" stroke-width="17"/>'+''.join(f'<circle cx="500" cy="500" r="{q}" fill="none" stroke="#fff" stroke-width="{w}"/>' for q,w in((470,20),(415,8),(205,16),(80,14)))+''.join(f'<g transform="rotate({a} 500 500)"><path d="M480 52h40M486 66h28M480 80h40M500 46v40" stroke="#fff" stroke-width="7"/><circle cx="500" cy="200" r="30" fill="none" stroke="#fff" stroke-width="10"/></g>' for a in range(0,360,30))
    def zw():
        V,N,C_,T=svgm('<rect width="1000" height="1000" fill="#000"/>'+P,1000,1000,4.2,4.2,170,True); l=C_[:,0].copy(); C_[:,:3]=np.array([.20,1.,.86])*1.; C_[:,3]=.02*l+1e-5; m=np.all(l[T]>.10,axis=1); return V,N,C_,T[m]
    b.put(M('zwen',zw,51),(CX,.468,CZ),0,1.)
    for i in range(6):
        a=i*math.pi/3+math.pi/6; x,z=CX+2.12*math.cos(a),CZ+2.12*math.sin(a); h=(1.9,2.1,1.6,1.95,.0,.85)[i]
        if h<.1: continue
        box(b,x-.17,x+.17,.44,.44+h,z-.17,z+.17,41,'#a09a8a',.035,a); box(b,x-.23,x+.23,.44,.60,z-.23,z+.23,41,'#908a7a',.03,a)
        if h>1.6: box(b,x-.22,x+.22,.44+h,.58+h,z-.22,z+.22,41,'#a09a8a',.03,a); b.put(M('zls',lambda:lun([(.001,0),(.11,.10),(.001,.30)],6,8),50),(x,.60+h,z),a,1.,tint=H('#5ad8c8')); b.put(M('zlg',lambda:sph(10,12),51),(x,.74+h,z),0,.05,tint=np.array([.2,1.,.86])*.12)
        for q in(.55,1.0): h>q+.3 and box(b,x-.05,x+.05,.44+q,.52+q,z-.182,z-.168,51,'#0a2a26',.004,a)
    # 矿洞木架、铁镐、灵石晶、藤
    for z in(3.7,): 
        for x in(-3.6,): box(b,x-.13,x+.13,0,4.4,z+2.2,z+2.46,42,'#6a4a30',.03)
    box(b,-4.6,-1.8,3.9,4.16,5.88,6.18,42,'#5d4028',.03); gun(b,(-2.0,4.0,6.0),(-3.5,2.9,6.0),.08,'#5d4028')
    jing_(b,-3.0,.0,8.6,1.35,'#4ab8d8',r); jing_(b,-4.1,.0,7.5,.9,'#58d0c0',r); jing_(b,4.35,.0,7.3,1.1,'#4ab8d8',r); jing_(b,-2.2,.0,10.6,1.6,'#6a9ae8',r); jing_(b,4.3,1.9,10.6,1.2,'#58d0c0',r)
    gun(b,(-2.75,.03,7.1),(-2.05,.06,7.5),.028,'#8a5a32'); b.put(M('gao',lambda:tube([(-.30,-.06,0),(0,.05,0),(.30,-.06,0)],[.015,.045,.015],(1,1,1),8,20),53),(-2.75,.06,7.1),1.1,1.,tint=H('#8a96a2'))
    for i in range(130): x,z=r.uniform(-5,5),r.uniform(2.5,11); k=r.uniform(.03,.16); (x-CX)**2+(z-CZ)**2>8 and abs(x-.1)+abs(z-6)>1.6 and b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,k*.2,z),r.uniform(0,6),k,tint=HL(C)*r.uniform(.8,1.1))
    for i in range(260):
        x,z=r.uniform(-5.4,5.4),r.uniform(3,11.5)
        if (x-CX)**2+(z-CZ)**2<8.2 or (abs(x)<2 and z<7.2 and r.random()<.8): continue
        b.put(M(('tai',i%4),lambda i=i:tuftm(90+i%4,50,.13,('#4a7a3c','#90b858')),47),(x,-.01,z),r.uniform(0,6),r.uniform(.6,1.5))
    return b
CSL=dict(setsyr.PKN); reg('CSZ',csz,'CSL',E((.10,.93,-.34),(2.6,2.5,2.2),'#5a7480','#5a7480','#6a8890','#ffffff','#26363a',fogd=.0,ctop=-60.,cden=0.,expo=1.30,sk=.55,gk=0.,cl=0.,lamps=[(1.05,1.5,8.6,.25,1.1,1.0,.5),(-3.0,.6,8.1,.4,1.3,1.8,.15),(4.3,.6,6.9,.4,1.3,1.8,.15),(-.4,4.4,1.2,12.5,11.8,10.8,.9)]),CSL,((.62,.62,.62),(.30,.34,.34),(.22,.28,.24),(1.05,1.2,8.9,(.08,.14,.10),.6)),.50,(.25,.85,-.45))
