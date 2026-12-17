# -*- coding: utf-8 -*-
"""七日杀第一集：废弃水厂，血月。python3 plant.py 全 桥 标尺 门
俯视：围墙正面在 z=4；水塔中心 (3.6,10.4)，走道高 10 米；楼梯架在院外，顶端 (-9,10,.6)；独木桥从楼梯顶斜着搭到水塔走道，正好从大门头上过"""
import sys,time
from zfolk import *
from parts import t_wood,soft,t_grass
import nature
from nature import limb,grass,rock
R=np.random.RandomState(31); LC='#2e2a30'
BH=10.; TX0,TZ0=3.6,10.4; A0=np.array([-9.,.6]); A1=np.array([1.15,8.35]); DV=A1-A0; LEN=float(np.linalg.norm(DV)); DV=DV/LEN; LN=np.array([-DV[1],DV[0]]) # LN 指桥的左边（面朝水塔）
GX=-4.3; WZ=4. # 大门中线、围墙
def bp(s,side=0.,y=0.): p=A0+DV*s+LN*side; return (p[0],BH+y,p[1]) # 桥上离楼梯顶 s 米处
H1,H2=3.3,7.6 # 两台锤子的位置
def rc(x,y,w,h): return np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],float)
def fr(g,x,y,w,h,c,l=2.2): g.shp(np.array([[x,y],[x+w/2,y],[x+w,y],[x+w,y+h/2],[x+w,y+h],[x+w/2,y+h],[x,y+h],[x,y+h/2]],float),c,l,LC,var=.12)
def crack(g,x,y,n,s,c): 
    P=[[x,y]]
    for _ in range(n): P.append([P[-1][0]+R.normal(0,s*.7),P[-1][1]+R.uniform(.3,1)*s])
    g.ln(np.array(P),2,c,.9,.1,.6); 
    if n>3: q=P[n//2]; g.ln(np.array([q,[q[0]+s,q[1]+s*.6],[q[0]+s*1.3,q[1]+s*1.5]]),1.5,c,.8,.1,.6)
def concrete(n,w,h,c='#a9a294',pan=1.,sc=1.,rust=0):
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rc(0,0,W_,H_),g.lg([(0,mix(c,'#fff2d8',.14)),(1,mix(c,'#3a3440',.16))],0,0,0,H_))
        for _ in range(int(8+w*h*2)): x,y=R.uniform(0,W_),R.uniform(0,H_); q=R.uniform(20,90); g.fill(np.array([[x+q*math.cos(t),y+q*.8*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#8d8678','#c4bca8','#7f8470'][R.randint(3)],R.uniform(.15,.35),10)
        for y in np.arange(pan*U,H_-8,pan*U): g.ln(np.array([[0,y],[W_,y+R.normal(0,2)]]),1.8,'#5f584f',.8,0,0); g.ln(np.array([[0,y+3],[W_,y+3]]),1.2,'#d8cfba',.6,0,0)
        for _ in range(int(3+w*h*1.6)): x,y=R.uniform(0,W_),R.uniform(0,H_); L=R.uniform(30,130); g.ln(np.array([[x,y],[x+R.normal(0,2),y+L]]),R.uniform(2,5),'#6d675c',.35,.1,.8)
        for _ in range(int(4+w*h*6)): x,y=R.uniform(0,W_),R.uniform(0,H_); g.fill(np.array([[x+2.4*math.cos(t),y+2*math.sin(t)] for t in np.linspace(0,6.28,8)]),'#5f584f',.7)
        for _ in range(max(1,int(w*h*.35))): crack(g,R.uniform(.1,.9)*W_,R.uniform(0,.7)*H_,R.randint(3,6),16,'#4a4440')
        for _ in range(rust): x=R.uniform(0,W_); g.ln(np.array([[x,0.],[x+3,H_*.6]]),9,'#9a5a34',.45,.05,.8)
        g.ln(np.vstack([rc(1,1,W_-2,H_-2),[[1,1]]]),2.8,LC,.9,0,0)
    return bake('con_'+n,W_,H_,d,sc,abs(hash(n))%7+1 if 0 else len(n)+2)
def brick(n,w,h,c='#a8624c',sc=1.,ext=None):
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rc(0,0,W_,H_),mix(c,'#d8b79a',.45)); bh,bw=.10*U,.27*U
        for j,y in enumerate(np.arange(0,H_,bh)):
            for x in np.arange(-bw*(.5*(j%2)),W_,bw): v=R.uniform(-.16,.18); g.fill(rc(x+1.3,y+1.3,bw-2.6,bh-2.6),mix(c,'#f0c8a0' if v>0 else '#3a2028',abs(v)))
        for _ in range(int(2+w*h*.35)): # 掉皮的抹灰
            x,y=R.uniform(0,W_),R.uniform(0,H_); q=R.uniform(40,110); g.shp(cr([[x+q*R.uniform(.7,1.2)*math.cos(t),y+q*.6*R.uniform(.7,1.2)*math.sin(t)] for t in np.linspace(0,5.6,8)],5,True),mix('#cdbfa4',c,.12),1.6,'#6b4a3c')
        g.fill(rc(0,H_-.35*U,W_,.35*U),'#3f3038',.35,12)
        if ext: ext(g,W_,H_)
        g.ln(np.vstack([rc(1,1,W_-2,H_-2),[[1,1]]]),2.8,LC,.9,0,0)
    return bake('brk_'+n,W_,H_,d,sc,len(n)+4)
def metal(n,w,h,c,ribs=.2,vert=True,rust=.5,sc=1.,ext=None,rivet=0,flip=0):
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rc(0,0,W_,H_),g.lg([(0,mix(c,'#fff2d8',.2)),(1,mix(c,'#2a2430',.22))],0,0,0,H_))
        for a in np.arange(ribs*U,(W_ if vert else H_)-4,ribs*U): 
            for q,k,o in ((0,mix(c,'#20202a',.5),.9),(4,mix(c,'#ffffff',.4),.6)): g.ln(np.array([[a+q,0],[a+q,H_]] if vert else [[0,a+q],[W_,a+q]],float),2,k,o,0,0)
        for _ in range(int(rust*w*h*3+3)): # 锈斑往下淌
            x,y=R.uniform(0,W_),R.uniform(-.1,.9)*H_; q=R.uniform(10,44); g.fill(cr([[x+q*R.uniform(.7,1.2)*math.cos(t),y+q*.6*R.uniform(.6,1.2)*math.sin(t)] for t in np.linspace(0,5.5,7)],4,True),'#a3552c',.75); g.fill(cr([[x+q*.5*math.cos(t),y+q*.3*math.sin(t)] for t in np.linspace(0,5.5,7)],4,True),'#6d3524',.7); g.ln(np.array([[x,y],[x+R.normal(0,2),y+q*R.uniform(2,4.5)]]),q*.35,'#9a5a34',.5,.05,.85)
        if rivet: [[g.shp(np.array([[x+4*math.cos(t),y+4*math.sin(t)] for t in np.linspace(0,6.28,10)]),mix(c,'#ffffff',.3),1.3,LC) for x in np.arange(14,W_,rivet*U)] for y in (12,H_-12)]
        if ext: ext(g,W_,H_)
        g.ln(np.vstack([rc(1,1,W_-2,H_-2),[[1,1]]]),2.8,LC,.9,0,0)
    return bake('met_'+n,W_,H_,d,sc,len(n)+6,(lambda q:q[:,::-1]) if flip else None)
def txt(g,x,y,s,t,c='#f3ead2',c2=None,f='Noto Serif CJK SC',sp=0):
    for a,q in ((s*.05,c2),(0,c)): q and g.add(f'<text x="{x+a}" y="{y+a}" font-family="{f}" font-weight="900" font-size="{s}" letter-spacing="{sp}" text-anchor="middle" fill="{q}">{t}</text>')
def wear(g,W_,H_,c,n): # 字掉漆
    for _ in range(n): x,y=R.uniform(.05,.95)*W_,R.uniform(.1,.9)*H_; q=R.uniform(4,16); g.fill(cr([[x+q*R.uniform(.6,1.3)*math.cos(t),y+q*R.uniform(.5,1.2)*math.sin(t)] for t in np.linspace(0,5.5,7)],3,True),c,.95)
def mesh(n,w,h,st=.09): # 铁丝网，透空
    W_,H_=w*U,h*U
    def d(g):
        for a in np.arange(-H_,W_,st*U): g.ln(np.array([[a,0.],[a+H_,H_]]),2,'#8a8f92',.95,0,0); g.ln(np.array([[a+H_,0.],[a,H_]]),2,'#6c7276',.95,0,0)
        g.ln(np.vstack([rc(3,3,W_-6,H_-6),[[3,3]]]),8,'#5b6166',1,0,0)
    return bake('mesh_'+n,W_,H_,d,1.,3)
def barb(): # 墙头的带刺铁丝，一圈圈
    W_,H_=4*U,.62*U
    def d(g):
        t=np.linspace(0,1,700); a=t*2*math.pi*11; P=np.stack([t*(W_+120)-60+46*np.cos(a),H_/2+50*np.sin(a)],1); g.ln(P,3.6,LC,1,0,0,0); g.ln(P,1.8,'#b4b9bb',1,0,0,0)
        for q in P[::14]: g.ln(np.array([[q[0]-7,q[1]-6],[q[0]+7,q[1]+6]]),2,'#4a4a52',1,0,0); g.ln(np.array([[q[0]+6,q[1]-7],[q[0]-6,q[1]+7]]),2,'#4a4a52',1,0,0)
    return bake('barb',W_,H_,d,.9,4)
def ground():
    W_=H_=40*U*.5; S=.5*U; X=lambda x:(x+24)*S; Z=lambda z:(28-z)*S # 贴图按半尺寸画：x -24..16，z -12..28
    def d(g):
        g.fill(rc(0,0,W_,H_),'#a08a62')
        for _ in range(260): x,y=R.uniform(0,W_),R.uniform(0,H_); q=R.uniform(40,170); g.fill(np.array([[x+q*math.cos(t),y+q*.6*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#8b7d55','#b59c70','#7d7a50','#94805c'][R.randint(4)],R.uniform(.2,.45),16)
        # 院里的水泥地、通大门的土路、门外的柏油路
        g.fill(rc(X(-13),Z(22),X(13)-X(-13),Z(4.4)-Z(22)),'#968c7c',.85,5)
        for x in range(-13,13,3): g.ln(np.array([[X(x),Z(22)],[X(x),Z(4.4)]],float),2,'#5f574e',.8,0,0)
        for z in range(5,22,3): g.ln(np.array([[X(-13),Z(z)],[X(13),Z(z)]],float),2,'#5f574e',.8,0,0)
        for _ in range(40): crack(g,X(R.uniform(-13,12)),Z(R.uniform(6,21)),R.randint(4,8),13,'#4f473f')
        P=cr([[X(-6.4),Z(6)],[X(-6.2),Z(2)],[X(-6.6),Z(-3)],[X(-2),Z(-3)],[X(-2.2),Z(2)],[X(-2.2),Z(6)]],6,True); g.fill(P,'#7d6a50',.85,9)
        for s in (-5.2,-3.5): [g.ln(cr([[X(s+q),Z(9)],[X(s+q+.1),Z(3)],[X(s+q-.2),Z(-4)]],6),6,'#5d4c3c',.6,.05,.05) for q in (-.12,.12)]
        g.fill(rc(0,Z(-4),W_,Z(-10)-Z(-4)),'#5a565c'); [g.ln(np.array([[0,Z(z)],[W_,Z(z)]],float),3.5,LC,.9,0,0) for z in (-4,-10)]
        for x in np.arange(-24,16,2.4): g.fill(rc(X(x),Z(-6.9),1.4*S,.16*S),'#d9b454',.9)
        for _ in range(60): x,y=R.uniform(0,W_),R.uniform(Z(-4),Z(-10)); q=R.uniform(8,40); g.fill(np.array([[x+q*math.cos(t),y+q*.4*math.sin(t)] for t in np.linspace(0,6.28,12)]),['#46424a','#6d686c'][R.randint(2)],.5,3)
        for _ in range(26): crack(g,X(R.uniform(-24,15)),Z(R.uniform(-9.6,-4.6)),R.randint(3,7),12,'#322e36')
        for _ in range(7000): 
            x,z=R.uniform(-24,16),R.uniform(-12,28)
            if (-13<x<13 and 4.4<z<22 and R.rand()<.9) or -10.2<z<-3.8 or (-6.6<x<-2 and -4<z<6): continue
            s=R.uniform(4,9); a=R.uniform(-.6,.6); g.ln(np.array([[X(x),Z(z)],[X(x)+s*a*.5,Z(z)-s*.6],[X(x)+s*a,Z(z)-s]]),1.3,['#6f6a44','#8f8552','#c0a870','#5d6142'][R.randint(4)],.8,.05,.7,0)
    return bake('zground',W_,H_,d,1.1,9)
def far_house(v): # 镇子，远处，窗户黑着
    W_,H_=9*U*.5,7.5*U*.5
    def d(g):
        c=['#7d5a58','#8a6a5a','#6d5a66','#7f5048'][v]; g.shp(np.array([[40,300],[40,710],[815,710],[815,300]],float),c,3,LC)
        rf=[[[10,300],[230,90],[620,90],[845,300]],[[10,310],[427,60],[845,310]],[[20,250],[20,300],[835,300],[835,250]],[[10,300],[130,130],[430,180],[720,130],[845,300]]][v]; g.shp(np.array(rf,float),mix(c,'#2a1c26',.45),3,LC)
        for i,x in enumerate((90,270,450,650)):
            for y in (350,540):
                if y==540 and i==2: fr(g,x,530,110,180,'#3a2a30',2.4); continue
                fr(g,x,y,96,100,'#c9a98a',2.4); g.fill(rc(x+9,y+9,78,82),'#2c222c'); g.ln(np.array([[x+48,y+4.],[x+48,y+96]]),5,'#c9a98a',1,0,0)
                if (i+y+v)%3==0: [g.shp(np.array([[x-6,y+a],[x+102,y+a-16],[x+102,y+a+2],[x-6,y+a+18]],float),'#a9825a',2,LC) for a in (28,66)]
        crack(g,200,320,9,26,LC); fr(g,650,110+(v==2)*90,50,110,mix(c,'#5a3028',.4),2.6)
    return bake(f'fhouse{v}',W_,H_,d,.8,v+3)
def deadtree(v):
    def d(g):
        c='#5f4a44'; gx=300; q=1 if v else -1
        limb(g,cr([[gx,905],[gx-8*q,700],[gx+14*q,500],[gx-6*q,330],[gx+20*q,180],[gx+6*q,60]],5),52,7,c,LC,'m',3)
        for P,w0 in (([[gx+6*q,560],[gx+110*q,450],[gx+170*q,330],[gx+230*q,280]],24),([[gx,430],[gx-110*q,340],[gx-160*q,210]],22),([[gx+8*q,300],[gx+90*q,210],[gx+100*q,110]],16),([[gx-60*q,380],[gx-160*q,360],[gx-220*q,300]],11),([[gx+120*q,430],[gx+210*q,410],[gx+250*q,360]],11),([[gx-130*q,290],[gx-200*q,240]],8),([[gx+10*q,220],[gx-70*q,140],[gx-70*q,70]],12)): limb(g,cr(P,4),w0,3,c,LC,'m',2.4)
    return bake(f'dtree{v}',600,910,d,.9,v+2)
def sand(): # 沙袋
    def d(g):
        for j,(y,n) in enumerate(((150,4),(104,3),(60,2))):
            for i in range(n): x=40+j*38+i*78; g.shp(cr([[x,y+8],[x+10,y-18],[x+40,y-24],[x+70,y-18],[x+80,y+8],[x+66,y+24],[x+14,y+24]],3,True),mix('#b39a6c','#7d6a4a',R.uniform(0,.4)),2.4,LC); g.ln(np.array([[x+8,y+2.],[x+24,y+5]]),1.6,'#5d4c38',.8)
    return bake('sand',390,180,d,1.1,5)
def barrel():
    def d(g):
        g.shp(cr([[14,16,1],[14,170,1],[60,182],[106,170,1],[106,16,1],[60,28]],4,True),g.lg([(0,'#d4734a'),(.4,'#c25a38'),(1,'#7a3428')],14,0,106,0),3,LC); g.shp(np.array([[60+46*math.cos(t),17+11*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#8a4030',2.6,LC); [g.ln(cr([[14,y],[60,y+11],[106,y]],3),4,LC,.8,0,0) for y in (62,114)]; g.fill(np.array([[26,30],[36,32],[36,168],[26,166]],float),'#f3b48a',.5,2)
    return bake('zbarrel',120,186,d,1.4,2)
def carw(): # 趴窝的破车
    def d(g):
        c='#8a9a94'; W2=860
        for x in (200,650): g.shp(np.array([[x+66*math.cos(t),250+60*math.sin(t)] for t in np.linspace(0,6.28,26)]),'#33303a',4,LC); g.shp(np.array([[x+30*math.cos(t),250+28*math.sin(t)] for t in np.linspace(0,6.28,20)]),'#8d8a88',3,LC)
        g.shp(cr([[30,240,1],[24,170],[60,140],[220,124],[310,40],[540,36],[640,122],[800,146],[836,180],[830,240,1],[728,240,1],[712,200],[650,182],[588,200],[572,240,1],[278,240,1],[262,200],[200,182],[138,200],[122,240,1]],5,True),g.lg([(0,mix(c,'#fff0d8',.3)),(1,mix(c,'#4a3030',.35))],0,30,0,240),4,LC)
        g.shp(cr([[250,124,1],[322,56],[414,54,1],[414,124,1]],4,True),'#2f2c38',3,LC); g.shp(cr([[434,124,1],[434,54,1],[530,54],[606,122,1]],4,True),'#2f2c38',3,LC); [g.ln(np.array(p,float),2,'#b9c9cc',.8) for p in ([[340,110],[380,60]],[[480,120],[470,86],[500,60]],[[470,86],[440,80]])]
        g.ln(np.array([[424,126.],[430,236]]),2.6,LC,.9,0,0); fr(g,446,150,44,9,'#5d605e',2); fr(g,790,158,36,26,'#e9ddb0',2.4)
        for x,y,a in ((90,180,40),(340,200,54),(520,190,36),(700,150,34),(600,60,20)): g.fill(cr([[x+a*R.uniform(.7,1.2)*math.cos(t),y+a*.5*R.uniform(.6,1.2)*math.sin(t)] for t in np.linspace(0,5.5,8)],4,True),'#a3552c',.8)
    return bake('carw',860,314,d,.9,6)
# ---------- 搭：任意方向的方料 ----------
def beam(w,p,q,a,b,t,up=(0,1,0),out=None,fl=3): # 从 p 到 q，宽 a 高 b
    p,q=np.array(p,float),np.array(q,float); d=q-p; d/=np.linalg.norm(d); s=np.cross(up,d); n=np.linalg.norm(s); s=np.array([1.,0,0]) if n<1e-6 else s/n; u=np.cross(d,s); s=s*a/2; u=u*b/2
    for x,y in ((s,u),(-s,-u)): w.quad([p+x+y,q+x+y,q+x-y,p+x-y],t,fl=fl,out=out); 
    for x,y in ((u,s),(-u,-s)): w.quad([p+x-y,q+x-y,q+x+y,p+x+y],t,fl=fl,out=out)
    for e in (p,q): w.quad([e-s+u,e+s+u,e+s-u,e-s-u],t,fl=fl,out=out)
def tube(w,p,q,r,t,out=None,n=10):
    p,q=np.array(p,float),np.array(q,float); d=(q-p)/np.linalg.norm(q-p); a=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0)); a/=np.linalg.norm(a); b=np.cross(d,a)
    for i in range(n):
        f=lambda k:(a*math.cos(k*6.28319/n)+b*math.sin(k*6.28319/n)); e0,e1=f(i),f(i+1); m=w.lt(e0+e1); w.quad([p+e0*r,q+e0*r,q+e1*r,p+e1*r],t,(0,i/n,1,(i+1)/n),L=m,out=out)
def rail(w,P,t,h=1.0,st=1.0): # 沿折线的护栏
    for a,b in zip(P,P[1:]):
        a,b=np.array(a,float),np.array(b,float); n=max(1,round(np.linalg.norm(b-a)/st))
        for i in range(n+1): c=a+(b-a)*i/n; beam(w,c,c+[0,h,0],.05,.05,t,(1,0,0))
        for y in (h,h*.55): beam(w,a+[0,y,0],b+[0,y,0],.045,.045,t)
def build(open_=False):
    R.seed(31)
    w=World(sun=(-.50,.62,-.60),amb=.70,dif=.46); pl=t_wood('zplank',2.4,.3,'#b58a5c',vert=False); po=t_wood('zpost',.2,3,'#8f6846'); st=metal('steel',2,.3,'#7f8b90',.4,True,.3,1.2); rs=metal('pipe',2,.5,'#8a6a58',9,True,1.4,1.2); yl=metal('yel',1,.5,'#e0a52e',9,True,.4,1.6); dk=metal('dark',.6,.6,'#4b4f58',9,True,.4,1.6)
    sd=bake('zfar',300,300,lambda g:(g.fill(rc(0,0,300,300),'#93805c'),[g.fill(np.array([[x+70*math.cos(t),y+26*math.sin(t)] for t in np.linspace(0,6.28,14)]),k,.4,12) for x,y,k in zip(R.uniform(0,300,10),R.uniform(0,300,10),['#7d7550','#a8926a']*5)]),1); w.grid(lambda a,b:(-120+240*a,-.04,140-190*b),1,1,sd,fl=2)
    w.quad([(-24,0,28),(16,0,28),(16,0,-12),(-24,0,-12)],ground(),fl=2)
    # 围墙：砖墙加水泥压顶、墙垛、带刺铁丝
    bw=brick('wall',4,2.3); cp=concrete('cap',4,.2,'#b0a894',9); pi=brick('pier',.5,2.6,'#96543f'); bb=barb()
    def wallx(x0,x1,z):
        n=max(1,round((x1-x0)/4)); L=(x1-x0)/n
        for i in range(n): a=x0+i*L; w.box(a,a+L,0,2.3,z-.14,z+.14,bw); w.box(a-.02,a+L+.02,2.3,2.44,z-.2,z+.2,cp); w.box(a-.22,a+.22,0,2.62,z-.22,z+.22,pi,top=cp); w.quad([(a,3.02,z),(a+L,3.02,z),(a+L,2.40,z),(a,2.40,z)],bb,(0,0,L/4,1),fl=2,key=-.04)
        w.box(x1-.22,x1+.22,0,2.62,z-.22,z+.22,pi,top=cp)
    def wallz(x,z0,z1):
        n=max(1,round((z1-z0)/4)); L=(z1-z0)/n
        for i in range(n): a=z0+i*L; w.box(x-.14,x+.14,0,2.3,a,a+L,bw); w.box(x-.2,x+.2,2.3,2.44,a,a+L,cp); w.quad([(x,3.02,a+L),(x,3.02,a),(x,2.40,a),(x,2.40,a+L)],bb,(0,0,L/4,1),fl=2)
    wallx(-13,GX-1.6,WZ); wallx(GX+1.6,13,WZ); wallz(-13,WZ,22); wallz(13,WZ,22); wallx(-13,13,22)
    # 大门：两扇铁皮门，锁着
    gp=concrete('gpost',.6,3.2,'#b5ab96',.8,1.2)
    for s in (-1,1): w.box(GX+s*1.78-.28,GX+s*1.78+.28,0,3.15,WZ-.3,WZ+.3,gp)
    def leaf(g,W_,H_):
        for y in (.16,.5,.84): fr(g,0,H_*y-12,W_,24,'#5d7a6c',2.2)
        for a,b in (((10,H_*.2),(W_-10,H_*.46)),((10,H_*.80),(W_-10,H_*.54))): g.ln(np.array([a,b],float),13,LC,1,0,0); g.ln(np.array([a,b],float),8,'#5d7a6c',1,0,0)
    lf=metal('leaf',1.48,2.5,'#7fa08c',.16,True,1.2,1.3,leaf)
    if open_:
        for s in (-1,1): # 白天门敞着，往院里开
            a,b=GX+s*1.5,GX+s*1.36; w.quad([(a,2.62,WZ+.05),(b,2.62,WZ+1.5),(b,.1,WZ+1.5),(a,.1,WZ+.05)],lf); w.quad([(b,2.62,WZ+1.5),(a,2.62,WZ+.05),(a,.1,WZ+.05),(b,.1,WZ+1.5)],lf)
    else:
      for s in (-1,1): w.quad([(GX+min(s*1.5,0)+.01,2.62,WZ-.04),(GX+max(s*1.5,0)-.01,2.62,WZ-.04),(GX+max(s*1.5,0)-.01,.1,WZ-.04),(GX+min(s*1.5,0)+.01,.1,WZ-.04)],lf); w.quad([(GX+max(s*1.5,0)-.01,2.62,WZ+.04),(GX+min(s*1.5,0)+.01,2.62,WZ+.04),(GX+min(s*1.5,0)+.01,.1,WZ+.04),(GX+max(s*1.5,0)-.01,.1,WZ+.04)],lf)
    def chain(g):
        for i in range(9): x=14+i*19; g.shp(np.array([[x+13*math.cos(t),34+8*math.sin(t)+6*math.sin(i*.8)] for t in np.linspace(0,6.28,14)]),'#c3c8ca',2.6,LC)
        g.ln(np.array([[84+16*math.cos(t),56+18*math.sin(t)] for t in np.linspace(3.2,6.2,12)]),7,LC,1,0,0); fr(g,62,56,46,40,'#e0b040',3); g.fill(rc(81,70,8,14),LC)
    if not open_: w.quad([(GX-.34,1.62,WZ-.07),(GX+.34,1.62,WZ-.07),(GX+.34,1.24,WZ-.07),(GX-.34,1.24,WZ-.07)],bake('chain',182,104,chain,2,3),fl=2,key=-.03)
    def sg(g,W_,H_): fr(g,8,8,W_-16,H_-16,'#e9ddc0',3); txt(g,W_/2,H_*.70,H_*.52,'镇自来水厂','#a8342c','#e9ddc0',sp=8);
    w.box(GX+2.5,GX+6.1,1.0,1.85,WZ-.22,WZ-.15,metal('sign',3.6,.85,'#e9ddc0',9,True,.3,1.6,sg))
    # 水塔：四根水泥柱、横梁、铁网走道、铁皮水箱
    pc=concrete('pillar',.9,10,'#b3aa98',1.25,1.,2); pb=concrete('pbase',1.2,.5,'#9a9284',9); cb=concrete('cbeam',3.6,.5,'#a39b8a',9)
    for sx in (-1,1):
        for sz in (-1,1): x,z=TX0+sx*1.75,TZ0+sz*1.75; w.box(x-.62,x+.62,0,.4,z-.62,z+.62,pb); w.box(x-.42,x+.42,.4,BH-.4,z-.42,z+.42,pc)
    for y in (4.2,BH-.75):
        for s in (-1,1): w.box(TX0-1.4,TX0+1.4,y,y+.42,TZ0+s*1.75-.2,TZ0+s*1.75+.2,cb); w.box(TX0+s*1.75-.2,TX0+s*1.75+.2,y,y+.42,TZ0-1.4,TZ0+1.4,cb)
    for s in (-1,1):
        for a,b in (((-1.4,.6),(1.4,4.1)),((1.4,.6),(-1.4,4.1)),((-1.4,4.8),(1.4,BH-.9)),((1.4,4.8),(-1.4,BH-.9))): beam(w,(TX0+a[0],a[1],TZ0+s*1.75),(TX0+b[0],b[1],TZ0+s*1.75),.07,.07,st); beam(w,(TX0+s*1.75,a[1],TZ0+a[0]),(TX0+s*1.75,b[1],TZ0+b[0]),.07,.07,st)
    D=3.15; ms=mesh('walk',3.15,3.15,.11)
    for i in (-1,0):
        for j in (-1,0): w.quad([(TX0+i*D,BH,TZ0+(j+1)*D),(TX0+(i+1)*D,BH,TZ0+(j+1)*D),(TX0+(i+1)*D,BH,TZ0+j*D),(TX0+i*D,BH,TZ0+j*D)],ms,fl=2)
    for s in (-1,0,1): beam(w,(TX0+s*(D-.05),BH-.1,TZ0-D),(TX0+s*(D-.05),BH-.1,TZ0+D),.12,.2,st); beam(w,(TX0-D,BH-.1,TZ0+s*(D-.05)),(TX0+D,BH-.1,TZ0+s*(D-.05)),.12,.2,st)
    q=D-.06; rail(w,[(TX0+1.2,BH,TZ0-q),(TX0+q,BH,TZ0-q),(TX0+q,BH,TZ0+q),(TX0-q,BH,TZ0+q),(TX0-q,BH,TZ0-.6)],yl)
    def tk(g,W_,H_):
        for y in (.33,.66): g.ln(np.array([[0,H_*y],[W_,H_*y]]),5,LC,.8,0,0); [g.fill(np.array([[x+4*math.cos(t),H_*y-11+4*math.sin(t)] for t in np.linspace(0,6.28,8)]),LC,.8) for x in np.arange(10,W_,30)]
        for k in (.03,.53,1.03): txt(g,W_*k,H_*.60,H_*.25,'节约用水','#f3ead2','#4a2c28',sp=10)
        wear(g,W_,H_,'#6f979a',40); wear(g,W_,H_,'#9a5a34',14)
    tr=2.25; w.cyl(TX0,TZ0,tr,BH+.25,BH+4.1,metal('tank',2*math.pi*tr,3.85,'#6f979a',1.0,True,.9,.8,tk,flip=1),n=40); w.cyl(TX0,TZ0,tr+.1,BH+.05,BH+.27,dk,n=40); w.cyl(TX0,TZ0,tr+.18,BH+4.05,BH+5.35,metal('roof',6,1.5,'#b0614a',.3,True,.9,.9),n=40,r1=.12); w.cyl(TX0,TZ0,.12,BH+5.3,BH+5.7,dk,n=8)
    tube(w,(TX0,0,TZ0),(TX0,BH,TZ0),.22,rs); beam(w,(TX0-.5,.5,TZ0),(TX0+.5,.5,TZ0),.1,.1,yl)
    # 楼梯架：两跑，入口挨着大门
    X0,X1=-9.,-14.2; zf,zb=-.75,.6; n=24
    for k in range(n):
        u=(k+.5)/n; x=X0+(X1-X0)*u; y=5*(k+1)/n; w.box(x-.15,x+.15,y-.06,y,zf-.55,zf+.55,pl); x2=X1+(X0-X1)*u; w.box(x2-.15,x2+.15,5+y-.06,5+y,zb-.55,zb+.55,pl)
    for s in (-.5,.5): beam(w,(X0+.1,-.05,zf+s),(X1,4.9,zf+s),.07,.26,po); beam(w,(X1,4.95,zb+s),(X0,9.9,zb+s),.07,.26,po)
    w.box(X1-1.3,X1+.05,4.9,5,zf-.6,zb+.6,pl); w.box(X0-.1,X0+1.15,9.9,10,zb-.62,zb+.62,pl)
    for x,h0 in ((X1-1.2,6.),(X1,6.),(-12.5,0),(-10.8,0),(X0,11.),(X0+1.08,11.)):
        for z in (zf-.5,zb+.5):
            top=h0 or (5*(x-X0)/(X1-X0) if z<0 else 5+5*(x-X1)/(X0-X1))+.9
            if x>X0-.5 and z<0: top=11.; z=zb-.56
            beam(w,(x,0,z),(x,top,z),.13,.13,po,(1,0,0))
    for a,b in (((X1-1.2,.3),(X1+2.0,4.6)),((-12.5,.3),(-10.8,3.0)),((X0,.4),(X0+1.08,4.8)),((X0+1.08,5.),(X0,9.6))): beam(w,(a[0],a[1],zb+.56),(b[0],b[1],zb+.56),.06,.12,po); beam(w,(b[0],a[1],zb+.6),(a[0],b[1],zb+.6),.06,.12,po)
    for s,z in ((-.5,zf),): beam(w,(X0,.95,z+s),(X1,5.95,z+s),.06,.1,po)
    beam(w,(X1,5.95,zb+.5),(X0,10.95,zb+.5),.06,.1,po)
    # 独木桥，五十厘米宽
    for k in range(int(LEN/.31)): 
        a,b=k*.31,k*.31+.28; y=BH+R.normal(0,.006); P=[bp(a,.25),bp(b,.25),bp(b,-.25),bp(a,-.25)]; w.quad([(p[0],y,p[2]) for p in P],pl,(0,R.uniform(0,.1),.3,1)); [w.quad([(p[0],y,p[2]),(q_[0],y,q_[2]),(q_[0],y-.06,q_[2]),(p[0],y-.06,p[2])],pl) for p,q_ in ((P[3],P[2]),(P[0],P[1]),(P[1],P[2]),(P[3],P[0]))]
    for s in (-.2,.2): beam(w,bp(0,s,-.15),bp(LEN,s,-.15),.08,.18,po)
    for s in (2.1,8.9): # 桥墩
        [beam(w,(bp(s,k*.22)[0]+0,0,bp(s,k*.75)[2]),bp(s,k*.22,-.2),.14,.14,po,(1,0,0)) for k in (-1,1)]
    # 电动机械锤的底座：架在桥边的小平台
    for s,sd in ((H1,-1),(H2,1)): # 第一台装右边往左打，第二台装左边往右打
        for e in (-.42,.42): beam(w,bp(s+e,0,-.13),bp(s+e,sd*1.5,-.13),.08,.12,st); beam(w,bp(s+e,0,-1.1),bp(s+e,sd*1.4,-.18),.06,.06,st)
        c0,c1=bp(s,sd*.75,0),bp(s,sd*1.5,0); beam(w,bp(s-.5,sd*1.1,-.04),bp(s+.5,sd*1.1,-.04),.8,.05,dk); beam(w,bp(s-.3,sd*1.12,.28),bp(s+.3,sd*1.12,.28),.55,.55,yl); tube(w,bp(s,sd*1.12,.5),bp(s,sd*1.12,1.0),.13,dk)
    # 电线、发电机、开关
    wl=bake('wire',40,10,lambda g:g.fill(rc(0,0,40,10),'#c8493e'),1)
    for s,sd in ((H1,-1),(H2,1)): beam(w,bp(s,sd*.8,.05),bp(s,-.3*1,-.02),.03,.03,wl); beam(w,bp(s,-.3,-.02),bp(LEN,-.3,-.02),.03,.03,wl)
    x,z=1.02,9.15; 
    def gn(g,W_,H_): fr(g,W_*.08,H_*.2,W_*.5,H_*.6,'#3d4147',2.4); [g.ln(np.array([[W_*.1,H_*(.28+.1*i)],[W_*.56,H_*(.28+.1*i)]]),3,'#8a9096',1,0,0) for i in range(5)]; g.shp(np.array([[W_*.78+18*math.cos(t),H_*.36+18*math.sin(t)] for t in np.linspace(0,6.28,16)]),'#f3ead2',2.4,LC); g.ln(np.array([[W_*.78,H_*.36],[W_*.83,H_*.28]]),3,'#c8493e',1,0,0); fr(g,W_*.68,H_*.62,W_*.2,H_*.16,'#c8493e',2)
    def safe(g): fr(g,6,6,208,128,'#e0b040',4); fr(g,18,18,184,104,'#f3ead2',2.4); txt(g,110,64,44,'绝 对','#c8342c'); txt(g,110,110,44,'安 全','#c8342c'); [g.shp(np.array([[a+5*math.cos(t),b+5*math.sin(t)] for t in np.linspace(0,6.28,10)]),'#8d979b',1.6,LC) for a,b in ((13,13),(207,13),(13,127),(207,127))]
    sb=bake('safe',220,140,safe,3); bx,bz=.82,7.42; beam(w,(bx,BH,bz+.05),(bx,BH+1.62,bz+.05),.08,.08,po,(1,0,0)); w.quad([(bx-.55,BH+1.66,bz),(bx+.55,BH+1.66,bz),(bx+.55,BH+.96,bz),(bx-.55,BH+.96,bz)],sb); w.quad([(bx+.55,BH+1.66,bz+.02),(bx-.55,BH+1.66,bz+.02),(bx-.55,BH+.96,bz+.02),(bx+.55,BH+.96,bz+.02)],pl)
    n0=len(w.T); gx=metal('gen',1.1,.66,'#c8493e',9,True,.4,2,gn); w.box(x-.5,x+.5,BH+.08,BH+.74,z-.5,z+.5,gx,gx,yl); [tube(w,(x+i*.42,BH+.04,z-.55),(x+i*.42,BH+.04,z+.55),.045,dk) for i in (-1,1)]; tube(w,(x+.3,BH+.72,z+.35),(x+.3,BH+1.05,z+.35),.05,dk); tube(w,(x+.2,BH+.72,z-.28),(x+.2,BH+.80,z-.28),.09,yl); w.gen=w.T[n0:]; del w.T[n0:]; w.gp=(x,z)
    def sw(g,W_,H_): [(fr(g,W_*(.1+.45*i),H_*.14,W_*.35,H_*.72,'#e9ddc0',2.2),fr(g,W_*(.2+.45*i),H_*.22,W_*.15,H_*.36,c,2),g.fill(rc(W_*(.22+.45*i),H_*.68,W_*.11,H_*.08),'#3f9a72')) for i,c in ((0,'#c8493e'),(1,'#3f8a9a'))]
    sx=TX0+2.1; w.box(sx-.3,sx+.3,BH+.72,BH+1.12,TZ0-q-.1,TZ0-q+.02,metal('switch',.6,.4,'#4b4f58',9,True,.2,3,sw))
    # 泵房：平顶砖房，铁窗，管子
    def wins(g,W_,H_):
        for x in (.08,.30,.72): fr(g,W_*x,H_*.28,W_*.15,H_*.36,'#c9bda0',3); g.fill(rc(W_*x+10,H_*.28+10,W_*.15-20,H_*.36-20),'#2c2a36'); [g.ln(np.array([[W_*x+W_*.15*k,H_*.28],[W_*x+W_*.15*k,H_*.64]]),6,'#c9bda0',1,0,0) for k in (.33,.66)]; g.ln(np.array([[W_*x,H_*.46],[W_*(x+.15),H_*.46]]),6,'#c9bda0',1,0,0); g.shp(np.array([[W_*x+14,H_*.30],[W_*x+52,H_*.30],[W_*x+22,H_*.42]]),'#9fb9bd',1.6,LC)
        fr(g,W_*.52,H_*.34,W_*.13,H_*.66,'#5d7a6c',3); g.fill(rc(W_*.54,H_*.40,W_*.09,H_*.16),'#33403f')
        txt(g,W_*.42,H_*.17,H_*.13,'泵 房','#f3ead2','#4a2c28')
    w.box(-11.5,-4.6,0,3.7,15.5,20.5,brick('pump',6.9,3.7,'#a5644e',.9,wins),brick('pumps',5,3.7,'#96543f',.7)); w.box(-11.8,-4.3,3.7,4.0,15.2,20.8,cp); w.cyl(-9.6,18,.5,4.,5.,dk,n=14)
    for x0 in (-3.4,):
        tube(w,(x0-1.2,.55,17),(x0+5.3,.55,17),.28,rs); tube(w,(x0+5.3,.55,17),(TX0,.55,TZ0+1.),.28,rs); tube(w,(x0+2,.3,17),(x0+2,1.5,17),.14,rs); w.cyl(x0+2,17,.36,1.45,1.55,yl,n=14)
    for x,z in ((9.2,17.2),(9.6,9.0)): w.cyl(x,z,2.6,0,1.3,concrete('basin',8,1.3,'#a39b8a',9,.8,4),n=30); w.grid(lambda a,b:(x+2.6*b*math.cos(a*6.2832),1.12,z+2.6*b*math.sin(a*6.2832)),24,1,bake('water',60,60,lambda g:g.fill(rc(0,0,60,60),'#4a5f52'),1),fl=2)
    return w
def props(w,cam):
    out=[]; B=w.bill; q=np.random.RandomState(4)
    for k,(x,z,s,v) in enumerate(((-46,52,1.5,0),(-33,60,1.6,1),(-20,50,1.4,2),(-6,62,1.6,3),(7,54,1.4,0),(20,60,1.6,1),(33,52,1.5,3),(46,62,1.7,2),(-62,62,1.8,3),(60,56,1.6,0),(-12,78,1.9,1),(26,80,1.9,2))): B(far_house(v),x,z,9*s,7.5*s*.95,cam,y=-.4,fl=2,out=out,flip=bool(k%2))
    for x,z,s,v in ((-17.5,9,1.,0),(-19,25,1.2,1),(15.8,14,1.1,1),(17,2.5,.9,0),(9,30,1.2,0),(-4,32,1.1,1),(-27,18,1.2,1),(25,26,1.3,0),(-22,-1.5,.95,1)): B(deadtree(v),x,z,5.6*s,8.5*s,cam,y=-.1,fl=3,out=out)
    B(carw(),8.8,-1.6,4.3,1.57,cam,y=-.08,fl=1,out=out); 
    for x,z in ((-6.9,3.2),(-7.5,3.4),(-1.3,3.3),(10.5,5.2),(6.4,8.2)): B(barrel(),x,z,.62,.96,cam,y=-.02,out=out)
    for x,z,s in ((-.4,2.6,1.),(2.2,2.4,1.1)): B(sand(),x,z,1.9*s,.88*s,cam,y=-.02,out=out)
    tf=bake('ztuft',120,84,lambda g:(grass(g,40,80,58,14,('#6f6a44','#a8955c','#d0b878')),grass(g,82,81,44,12,('#5d6142','#8f8552','#c0a870'))),2,4); rk=bake('zrock',260,170,lambda g:rock(g,130,150,104,118,'#a3917a',3),1.4,5)
    for _ in range(520):
        x,z=q.uniform(-24,16),q.uniform(-11,27)
        if (-13.3<x<13.3 and 4.3<z<22.3 and q.rand()<.82) or -10.2<z<-3.7 or (-6.6<x<-2 and -4<z<7) or (-15.5<x<-7.5 and -1.5<z<1.5): continue
        s=q.uniform(.7,1.5); B(tf,x,z,.5*s,.35*s,cam,y=-.02,fl=0,out=out)
    for x in np.arange(-12.5,12.5,.55):
        if abs(x-GX)>2.1: B(tf,x+q.normal(0,.1),WZ-.27,.5,.36*q.uniform(.7,1.4),cam,y=-.02,fl=0,out=out)
    for x,z,s in ((-17,4,1.),(14.6,6,1.2),(5.6,1.9,.6),(-18.6,-2.2,.8)): B(rk,x,z,1.3*s,.85*s,cam,y=-.06,out=out)
    return out
def moon(w,out,cam,x=-17,y=66,z=140,r=15):
    def halo(g): g.fill(np.array([[300+240*math.cos(t),300+240*math.sin(t)] for t in np.linspace(0,6.28,40)]),g.rg([(0,'#ff9a6a',.75),(.5,'#e8502f',.45),(1,'#c8301f',0)],300,300,240))
    def md(g):
        C=lambda x,y,q:np.array([[x+q*math.cos(t),y+q*math.sin(t)] for t in np.linspace(0,6.28,48)]); P=C(200,200,180); g.fill(P,g.rg([(0,'#ffd2a0'),(.6,'#f48a5c'),(1,'#d8452f')],160,150,230)); g.clip(P)
        for x,y,q in ((140,130,46),(250,170,62),(180,270,50),(300,280,30),(90,230,26),(240,80,22)): g.fill(C(x,y,q),'#c8402c',.42,6)
        for x,y,q in ((120,190,14),(280,110,12),(220,310,15),(320,210,10)): g.ln(C(x,y,q)[8:34],3,'#a83224',.6)
        g.end(); g.ln(P,3,'#ffdcb0',.8,0,0)
    w.bill(bake('halo',600,600,halo,1),x,z,r*6,r*6,cam,y=y-r*3,fl=36,out=out,L=(1,0)); w.bill(bake('moon',400,400,md,1.5),x,z,2*r,2*r,cam,y=y-r,fl=36,key=-.5,out=out,L=(1.08,0))
SG=-.08
BLOOD=dict(amb=(.56,.54,.66),sun=(.30,.36,.62),lamps=((TX0-1.2,BH+2.2,TZ0-3.4,.22,.50,.80,7.),(GX,3.4,WZ-1.4,.16,.34,.55,5.),(TX0-2.6,BH-1.,TZ0-2.2,.12,.28,.45,6.)),fog=('#7a2628',24,135,.82),sky=sky('#160a18','#a5302c','#ff7a4c',SG,.62),sat=1.06,bright=1.06)
HC=(0,0,0,0)
def hammer(w,out,s,sd,a,ext=1.): # a：0 正对着桥，正数往水塔那边甩
    tb=metal('hhead2',.5,.42,'#98a2a6',9,True,.15,2.6); ar=metal('arm',1.2,.2,'#e0a52e',.12,True,.2,2)
    c=np.array(bp(s,sd*1.12,.92)); d2=-sd*LN*math.cos(a)+DV*math.sin(a); d=np.array([d2[0],0,d2[1]]); e=c+d*1.35*ext; beam(w,c-d*.3,e,.13,.13,ar,out=out); n=np.array([-d[2],0,d[0]]); beam(w,e-d*.14,e+d*.22,.46,.42,tb,out=out); beam(w,c+[0,-.14,0],c+[0,.18,0],.3,.3,tb,(1,0,0),out=out); m=e+d*.04; v=np.array(HC[:3])-m; m=m+v/np.linalg.norm(v)*.36; w.bill(bake('zouni',120,80,lambda g:txt(g,60,60,54,'走你','#c8342c','#f3ead2'),3,2),m[0],m[2],.42,.28,HC,y=m[1]-.14,fl=0,key=-.35,out=out,L=(1.1,0))
def star(): # 打中的爆点
    def d(g):
        P=[]; 
        for i in range(18): a=i*math.pi/9; q=(128 if i%4==0 else 100) if i%2==0 else 56; P.append([140+q*math.cos(a),140+q*math.sin(a)])
        g.shp(np.array(P),'#ffe27a',4,LC); g.fill((np.array(P)-140)*.55+140,'#fffbe0')
    return bake('star',280,280,d,1.2)
def speed(): return bake('speed',400,160,lambda g:[g.ln(np.array([[10+a,y],[390-a*.5,y+4]],float),w_,'#fff0d0',.85,.1,.7) for y,a,w_ in ((20,60,5),(46,10,7),(78,40,5),(108,0,8),(138,80,5))],1.2)
KD=['gong','hushi','pang','ban','hua','nai']
LF=.94
def crowd(w,out,cam,seed=1,fly=True):
    q=np.random.RandomState(seed); W=lambda who,x,z,y=0.,flip=False,**o:put_man(w,who,x,z,cam,out,y=y,flip=flip,step=q.uniform(0,6.28),armR=q.uniform(-1.9,-1.1),armL=q.uniform(-1.6,-.8),tilt=q.uniform(-.1,.28),**o)
    X0,X1,zf,zb=-9.,-14.2,-.75,.6
    for k,u in enumerate((.04,.17,.31,.45,.60,.74,.88)): W(KD[(k*2+1)%6],X0+(X1-X0)*u,zf+q.normal(0,.1),5*u+.16,True)
    for k,x in enumerate((-14.5,-15.1)): W(KD[3+k],x,(-.4,.3)[k],5.)
    for k,u in enumerate((.10,.24,.38,.52,.66,.80,.94)): W(KD[(k*5+2)%6],X1+(X0-X1)*u,zb+q.normal(0,.1),5+5*u+.16)
    return W
def icons(g,T,SA):
    S='#4a3428'; 
    def lab(x,y,a,b): T(g,x,y,34,a,S); T(g,x,y+34,23,b,'#6a5140',f=SA)
    # 机械大锤
    x,y=1130,470; g.fill(np.array([[x+170*math.cos(t),y+10+14*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#4a3030',.3,6); fr(g,x-150,y-14,210,18,'#4b4f58',3.2); fr(g,x-120,y-120,150,108,'#e0a52e',3.4); [g.shp(np.array([[x-106+i*124+6*math.cos(t),y-106+j*80+6*math.sin(t)] for t in np.linspace(0,6.28,12)]),'#f3d27a',2,LC) for i in (0,1) for j in (0,1)]
    g.shp(np.array([[x-45+(38 if i%2 else 30)*math.cos(i*math.pi/12),y-66+(38 if i%2 else 30)*math.sin(i*math.pi/12)] for i in range(24)]),'#8d979b',3,LC); g.shp(np.array([[x-45+11*math.cos(t),y-66+11*math.sin(t)] for t in np.linspace(0,6.28,16)]),'#4b4f58',2.4,LC); fr(g,x-64,y-196,38,78,'#4b4f58',3.2); fr(g,x-110,y-236,250,44,'#e0a52e',3.4); [g.shp(np.array([[x-60+i*46,y-234],[x-38+i*46,y-234],[x-56+i*46,y-194],[x-78+i*46,y-194]],float),'#3d3a40',0) for i in range(4)]
    [g.ln(cr([[x+42+i*13,y-244],[x+52+i*13,y-214],[x+42+i*13,y-184]],4),6,LC,1,0,0) for i in range(4)]; fr(g,x+118,y-290,120,150,'#98a2a6',4); g.fill(rc(x+128,y-282,14,134),'#dfe6e8',.8); txt(g,x+180,y-196,50,'走你','#c8342c','#f3ead2'); g.ln(cr([[x-120,y-50],[x-176,y-40],[x-186,y-4],[x-214,y]],4),7,'#c8493e',1,0,0); lab(x+20,y+54,'电动机械锤','照机械大锤改的加大版，专管把丧尸捶下桥')
    # 发电机
    x,y=1640,470; g.fill(np.array([[x+150*math.cos(t),y+10+13*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#4a3030',.3,6)
    for a,b in (((-130,0),(-130,-190)),((130,0),(130,-190)),((-130,-190),(130,-190)),((-130,-4),(130,-4))): P=np.array([[x+a[0],y+a[1]],[x+b[0],y+b[1]]],float); g.ln(P,17,LC,1,0,0,0); g.ln(P,11,'#5d646c',1,0,0,0)
    fr(g,x-108,y-178,150,54,'#c8493e',3.4); fr(g,x-50,y-194,36,18,'#2c2a30',2.6); fr(g,x-108,y-120,104,104,'#6f777c',3.2); [g.ln(np.array([[x-98,y-104+i*15],[x-16,y-104+i*15]],float),5,'#3d4147',1,0,0) for i in range(6)]; fr(g,x+4,y-120,104,104,'#e0a52e',3.2); g.shp(np.array([[x+56+26*math.cos(t),y-82+26*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#f3ead2',2.8,LC); g.ln(np.array([[x+56,y-82],[x+72,y-96]],float),5,'#c8342c',1,0,0); [g.shp(np.array([[x+30+i*26+8*math.cos(t),y-36+8*math.sin(t)] for t in np.linspace(0,6.28,12)]),'#2c2a30',2,LC) for i in range(3)]; fr(g,x+60,y-172,44,30,'#4b4f58',2.6); g.ln(cr([[x+104,y-158],[x+150,y-166],[x+152,y-206]],4),13,LC,1,0,0); g.ln(cr([[x+104,y-158],[x+150,y-166],[x+152,y-206]],4),8,'#8d979b',1,0,0); [g.ln(cr([[x+152+i*9,y-216-i*22],[x+166+i*9,y-234-i*22],[x+150+i*9,y-246-i*22]],4),5,'#8a8578',.7) for i in range(3)]; lab(x,y+54,'发电机','烧汽油，油加满才敢睡')
    # 双开关、汽油、长矛、锁
    x,y=1000,900; fr(g,x-84,y-170,168,150,'#4b4f58',3.6); [(fr(g,x-66+i*72,y-152,60,114,'#e9ddc0',2.8),fr(g,x-50+i*72,y-140+(0 if i else 34),28,48,c,2.8),txt(g,x-36+i*72,y-44,24,'一二'[i],'#33282b')) for i,c in ((0,'#c8493e'),(1,'#3f8a9a'))]; lab(x,y+30,'两个开关','一台一个')
    x=1240; g.shp(cr([[x-70,y-14,1],[x-70,y-140,1],[x-40,y-168,1],[x+50,y-168,1],[x+70,y-146,1],[x+70,y-14,1]],4,True),g.lg([(0,'#d8553f'),(1,'#8f2f2a')],x-70,0,x+70,0),4,LC); fr(g,x-30,y-196,74,20,'#8f2f2a',3); fr(g,x-64,y-188,26,26,'#e0b040',2.8); g.ln(np.array([[x-52,y-128],[x+52,y-34]],float),9,'#7a2622',.8,0,0); g.ln(np.array([[x+52,y-128],[x-52,y-34]],float),9,'#7a2622',.8,0,0); lab(x,y+30,'汽油','发电机就喝这个')
    x=1470; A=np.array([[x-92,y-10],[x+62,y-150]],float); g.ln(A,16,LC,1,0,0,0); g.ln(A,10,'#a97c4c',1,0,0,0); g.shp(np.array([[x+40,y-150],[x+66,y-124],[x+108,y-196]],float),'#cfd8da',3.4,LC); g.ln(np.array([[x+58,y-142],[x+98,y-186]],float),3,'#8b979c',1,0,0); [g.ln(np.array([[x+26+i*8,y-136-i*7],[x+44+i*8,y-118-i*7]],float),4,'#e9ddc0',1,0,0) for i in range(3)]; lab(x,y+30,'长矛','漏过来的靠它推')
    x=1720; th=np.linspace(math.pi,2*math.pi,20); C=np.stack([x-20+42*np.cos(th),y-118+46*np.sin(th)],1); g.ln(C,22,LC,1,0,0,0); g.ln(C,14,'#b9c3c6',1,0,0,0); fr(g,x-84,y-120,128,104,'#e0b040',4); g.shp(np.array([[x-20+13*math.cos(t),y-76+13*math.sin(t)] for t in np.linspace(0,6.28,16)]),LC,0); g.fill(rc(x-26,y-74,12,32),LC); K2='#d8d2c0'; g.ln(np.array([[x+84,y-90],[x+84,y-20]],float),13,LC,1,0,0,0); g.ln(np.array([[x+84,y-90],[x+84,y-20]],float),7,K2,1,0,0,0); g.shp(np.array([[x+84+22*math.cos(t),y-112+22*math.sin(t)] for t in np.linspace(0,6.28,20)]),K2,3.4,LC); g.fill(np.array([[x+84+9*math.cos(t),y-112+9*math.sin(t)] for t in np.linspace(0,6.28,14)]),'#b9b9a2'); fr(g,x+84,y-38,22,9,K2,2.4); fr(g,x+84,y-22,18,9,K2,2.4); lab(x,y+30,'门锁和钥匙','坏事就坏在它')
if __name__=='__main__':
    w=build(); w.T+=w.gen; V=View(ss=1.5,span=58.,so=(-2,4,6)); V.clean=True
    for a in sys.argv[1:]:
        t0=time.time(); out=[]
        if a in('全','标尺'):
            cam=look_at(-1.2,3.1,-18.8,-2.7,6.75,6,1210); HC=cam; moon(w,out,cam); st=pack(w.T+props(w,cam)+out); out=[]
            if a=='标尺':
                for x,y,z in ((GX,0,WZ-.6),(-9,10,.6),(-14.6,5,0),(TX0-1.8,BH,TZ0-2.7),(TX0,0,TZ0-2.6),(-8,0,14.8),(8,0,-3),(12,0,3.4)): put_man(w,'you',x,z,cam,out,y=y)
            else:
                W=crowd(w,out,cam)
                for s in (.5,1.5): p=bp(s); W(KD[int(s)*3],p[0],p[2],p[1])
                hammer(w,out,H1,-1,.15); hammer(w,out,H2,1,-.9); p=bp(H1+.25,1.5,.7); put_man(w,'gong',p[0],p[2],cam,out,y=p[1],rot=1.1,armR=-2.3,armL=2.0,step=1.2,mouth='o'); p=bp(H1+.1,.45,1.); w.bill(star(),p[0],p[2],1.25,1.25,cam,y=p[1]-.6,fl=36,key=-.5,out=out,L=(1.1,0)); p=bp(H2,-2.2,-3.6); put_man(w,'hua',p[0],p[2],cam,out,y=p[1],rot=-2.2,armR=-2.4,armL=2.2,step=2.)
                p=bp(LEN+.3); put_man(w,'you',p[0]+.35,p[2]-.35,cam,out,y=BH,flip=True,eyes='happy',mouth='grin',armR=-.9,armL=.35,handR='spear',spa=231)
                for k,(x,z,f) in enumerate(((.5,7.7,0),(1.0,7.2,0),(.6,9.2,0),(2.9,7.4,1),(3.6,7.9,1),(-2.6,9.4,0),(-5.2,7.,0))): W(KD[(k*5)%6],x,z,0,bool(f))
                for k,(x,z,f) in enumerate(((-6.9,-.2,1),(-5.2,1.9,1),(-3.0,.4,1),(2.6,-1.5,1),(5.2,-2.7,1),(-17.2,-2.4,0),(-19.6,-.6,0),(11.6,-2.6,1))): W(KD[(k+1)%6],x,z,0,bool(f))
            im=V.draw(w,st,out,cam,li=BLOOD,foc=24,dof=.15)
        elif a=='桥':
            cm=bp(6.5,-7.3,2.2); tg=bp(5.75,0,.75); cam=look_at(cm[0],cm[1],cm[2],tg[0],tg[1],tg[2],1130); HC=cam; moon(w,out,cam,-104,40,112,15); st=pack(w.T+props(w,cam)+out); out=[]; W=crowd(w,out,cam,3)
            hammer(w,out,H1,-1,.1); hammer(w,out,H2,1,-1.15)
            for k,s in enumerate((.3,1.15,2.0)): p=bp(s); W(['ban','pang','nai'][k],p[0],p[2],p[1]) if k<3 else 0
            p=bp(H1+.5,1.15,.75); put_man(w,'gong',p[0],p[2],cam,out,y=p[1],rot=.75,armR=-2.2,armL=2.1,step=1.2,mouth='o'); p=bp(H1+.12,.32,1.02); w.bill(star(),p[0],p[2],1.2,1.2,cam,y=p[1]-.6,fl=36,key=.12,out=out,L=(1.1,0))
            p=bp(LEN-2.9); put_man(w,'you',p[0],p[2],cam,out,y=BH,flip=True,eyes='happy',mouth='grin',armR=-.9,armL=.35,handR='spear',spa=231)
            for k,(x,z) in enumerate(((-9.5,8),(-7.6,7.),(-3.,8.6),(-1.2,9.8),(.6,8.4),(-6.2,10.5))): W(KD[k],x,z,0)
            im=V.draw(w,st,out,cam,li=BLOOD,foc=7.2,dof=.5)
        cv2.imwrite(f'图_{a}.png',im); print(a,round(time.time()-t0,1),'秒',flush=True)
