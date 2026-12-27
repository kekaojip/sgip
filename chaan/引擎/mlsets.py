# -*- coding: utf-8 -*-
"""马良那条的场景。照 调研.md 第十一节「形象表」搭：鸣煞之地（大阵、炸后）、盖灵城空街、地图桌、云海、大殿、九元观、面壁崖、捡瓶子的落叶坡、冰峰、炼瓶密室、案卷房"""
import numpy as np,math
import real3d as R3
from real3d import *
def swap(f,frm,to): # 借现成的屋子，只换牌匾
    s0=R3.sign
    def s(b,txt,*a,**k):return s0(b,to if txt==frm else txt,*a,**k)
    def g():
        R3.sign=s
        try:return f()
        finally:R3.sign=s0
    return g
def stones(b,n,seed,x=12,z=(.6,24),col='#6d6660',k=1.,keep=None):
    q=np.random.RandomState(seed)
    for i in range(n):
        X,Z=q.uniform(-x,x),q.uniform(*z);s=q.uniform(.02,.15)*(1 if q.rand()<.92 else 2.6)*k
        if abs(X)<4.4 and Z<9:s=min(s*.5,.07)
        if keep and not keep(X,Z):continue
        b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(X,s*.15,Z),q.uniform(0,6),s,tint=np.array(H(col))*q.uniform(.7,1.15))
def pillar(b,x,z,h=5.,r=.42,col='#4c4752',lean=(0,0),yaw=0.,glyph=True): # 阵柱：八角石柱，身上三道金箍
    b.put(M(('zhu',h,r),lambda:cylm(r,r*.8,h,8),41),(x,-.1,z),yaw,1.,lean,H(col))
    if lean==(0,0) and h>2:
        for y in (.3,h*.5,h-.35):b.put(M(('gu',round(y,1),r),lambda:cylm(r*1.12,r*1.10,.16,8),53),(x,y,z),yaw,1.,(0,0),H('#c08a3c'))
        b.put(M(('zt',r),lambda:sph(14,20,sc=(1,1.3,1)),50),(x,h+.18,z),0,r*.72,tint=H('#8a3fb0'))
ZR=[(9.5*math.sin(a),15+8.5*math.cos(a)) for a in np.linspace(0,2*np.pi,9)[:-1]+.39]
def waste(broken):
    b=B();b.put(M('redg',lambda:plane(-400,400,-60,700),46),tint=H('#6a5f5a'));r=R_(3);C1,C2=H('#5d5250'),H('#4e4648')
    for i,(x,z,R,h) in enumerate(((-15,24,4.2,6.),(16,25,4.6,7.5),(-24,38,7,10),(25,42,8,12),(-9,46,5,6),(7,52,6,9))):b.put(M(('ms',i,R,h),lambda:mesa(20+i,R,h,240,150,.26,.10),45),(x,-.15,z),i,1.,tint=C1 if i%2 else C2)
    for i in range(14):z=r.uniform(70,190);x=r.uniform(-1,1)*(z*.9+10);h=r.uniform(7,20);b.put(M(('mf',i%4),lambda i=i:mesa(50+i%4,1.,1.5,220,150,.22,.08),45),(x,-.6,z),r.uniform(0,6),h*.75,tint=C1,sy=h*.8)
    if not broken:
        b.put(M('ztai',lambda:cylm(8.2,8.0,.22,64),41),(0,-.02,15),tint=H('#5b5560'));[pillar(b,x,z) for x,z in ZR]
    else: # 炸过：柱子断的断倒的倒，中间一个坑，坑沿翘着石板
        for i,(x,z) in enumerate(ZR):
            if i%3==0:pillar(b,x,z,1.6,.42,'#3d3940')
            else:b.put(M(('zhu',3.4,.42),lambda:cylm(.42,.34,3.4,8),41),(x*.9,.35,z*.92),i*1.1,1.,(1.45,0),H('#3d3940'))
        q=R_(9)
        for i in range(46):
            a=q.uniform(-1.9,1.9);R=q.uniform(5.6,7.6);x=R*1.25*math.sin(a);z=13+R*math.cos(a);s=q.uniform(.5,1.3);b.put(M(('sl',i%4),lambda i=i:boxm(1.4,.22,1.+.2*(i%4),.05),41),(x,.18*s,z),q.uniform(0,6),s,(q.uniform(-.5,.5),q.uniform(-.6,.6)),np.array(H('#4a444a'))*q.uniform(.7,1.2))
        deadtree(b,-6.6,9.2,.9);deadtree(b,8.6,11.5,1.05,2.)
    stones(b,420,6,col='#544c4a');return b
def house(b,x,z,s,yaw,seed,w=3.2,d=2.6,h=2.3): # 沿街的房子，门朝街
    r=R_(seed);W=['#b9a68a','#a8967c','#c4b294','#9c8a72'][seed%4];sx=1 if yaw>0 else -1 # yaw>0 在左边，门朝右
    X0,X1=sorted((x,x-sx*d));f=x
    box(b,X0,X1,0,h,z,z+w,43,W,.01);D='#5a3324'
    for zz in (z+.05,z+w-.17):box(b,*sorted((f+sx*.02,f+sx*.14)),0,h,zz,zz+.12,42,D)
    box(b,*sorted((f+sx*.02,f+sx*.10)),h-.16,h,z,z+w,42,D);dz=z+w*(.30 if seed%2 else .55);box(b,*sorted((f+sx*.01,f+sx*.05)),0,1.75,dz,dz+.95,42,'#3a221a');box(b,*sorted((f+sx*.05,f+sx*.09)),0,1.7,dz+.02,dz+.46,42,'#6d3f2a');box(b,*sorted((f+sx*.02,f+sx*.06)),.95,1.6,z+w*(.70 if seed%2 else .14),z+w*(.70 if seed%2 else .14)+.62,42,'#4a2c20')
    n=int((w+.5)/.24) # 屋顶顺着街，两面坡
    P=[(f+sx*.62,h+.02),(f+sx*.1,h+.25),(x-sx*d/2,h+1.05)];TL=np.array(H(['#5f7371','#66706a','#56666a'][seed%3]))
    for side in (0,1):
        Q=[(px if not side else 2*(x-sx*d/2)-px,py) for px,py in P];c=curve([(a,y,0) for a,y in Q],24);V=np.array([[p[0],p[1],zz] for p in c for zz in (z-.25,z+w+.25)]);nn=np.array([0,1.,0]);b.put(M(('rf',x,z,side),lambda:part(V,gridT(24,2),(1,1,1),N=np.tile(nn,(len(V),1))),55),tint=TL*.7)
        for i in range(n+1):b.put(M(('rt',sx,side,round(d,1),round(h,1),round(x,1)),lambda:tube([(p[0],p[1]+.03,0) for p in c],[.06]*2,(1,1,1),8,24),55),(0,0,z-.25+i*(w+.5)/n),tint=TL)
    box(b,x-sx*d/2-.1,x-sx*d/2+.1,h+1.0,h+1.16,z-.3,z+w+.3,55,'#4a5a5a')
    if seed%2==0:lx,lz=f+sx*.45,z+w*.5;b.put(M('lan',lambda:cylm(0,0,0,64,[(.085+.175*math.sin(math.pi*u)**.62+.0035*math.cos(u*88),.44*u) for u in np.linspace(0,1,60)]),51),(lx,h-.55,lz),tint=np.array([1.,.28,.06])*.006);cyl(b,lx,lz,.006,h-.1,h+.2,50,'#2a1c16')
def city():
    b=B();b.put(M('gr2',lambda:plane(-300,300,-60,400),46),(0,-.012,0),tint=H('#7a6558'));b.put(M('path2',lambda:(lambda m:(m[0],m[1],m[2]*[1,1,1,.4],m[3]))(plane(-2.7,2.7,-10,60)),40),(0,.004,0),tint=(.44,.42,.42))
    z=-4.;i=0
    while z<27:
        for s in (-1,1):r=R_(i*2+(s>0));w=round(r.uniform(2.8,3.8),1);house(b,s*3.3,z+r.uniform(0,.25),1.,-s,i*2+(s>0)+1,w=w,h=round(r.uniform(2.1,2.9),1))
        z+=4.1;i+=1
    G=33. # 街那头的城楼，楼角像一对往上翘的角
    W='#6f625a'
    for s in (-1,1):box(b,*sorted((s*2.1,s*26)),0,6.2,G-1.6,G+1.6,41,W,.04);[box(b,x-.45,x+.45,6.2,7.0,G-1.7,G-1.1,41,W,.03) for x in np.arange(2.8*s,26*s,1.6*s)]
    box(b,-2.2,2.2,4.2,6.2,G-1.6,G+1.6,41,W,.04);box(b,-5,5,6.2,6.5,G-2,G+2,41,'#8a7c70',.03)
    for x in (-4.2,-1.5,1.5,4.2):cyl(b,x,G-1.4,.2,6.5,9.2,50,'#5e2418')
    box(b,-4.4,4.4,6.5,9.2,G-.8,G+1.2,43,'#8f7b66');f=lambda u:9.2+2.3*(u**1.5);tiles(b,-5.6,5.6,f,G-2.8,G,'#43504f');tiles(b,-5.6,5.6,f,G+2.8,G,'#43504f')
    for s in (-1,1):b.put(M(('horn',s),lambda:tube([(s*4.6,11.2,0),(s*6.2,11.5,0),(s*7.4,12.8,0),(s*7.6,14.8,0)],[.34,.30,.20,.04],(1,1,1),14,60),55),(0,0,G),tint=H('#3a3230'))
    for s in (-1,1):b.put(M(('horn2',s),lambda:tube([(s*4.6,0,0),(s*5.6,-.05,-1.),(s*6.4,.9,-2.2),(s*6.6,2.2,-2.7)],[.16,.15,.10,.03],(1,1,1),12,40),55),(0,9.4,G-1.6),tint=H('#3a3230'))
    sign(b,'盖灵城',0,5.35,G-1.64,2.6,.78,'#e6c05c','#1d1a22',border='#a07a34')
    for i,(x,z) in enumerate(((-1.9,5.4),(2.0,8.8),(-1.8,14.))): # 没人管的摊子、翻了的篮子
        tabl(b,x,z,.6,1.5,.62,'#6d4a34');[b.put(M('tao',lambda:sph(10,14),57),(x+q*.12,.68,z-.5+q*.23),0,.07,tint=H('#b8612f')) for q in range(5)]
        for dz in (-.72,.72):cyl(b,x-.2,z+dz,.03,.6,1.95,42,'#5a3a28')
        box(b,x-.55,x+.5,1.92,1.96,z-.95,z+.95,57,['#7a3a30','#4a5a6a','#7a6a3a'][i])
    b.put(M('lanz',lambda:cylm(.16,.22,.24,20,cap=False),48),(.6,.16,4.3),.6,1.,(1.35,0),H('#a07a48'));[b.put(M('tao',lambda:sph(10,14),57),(.75+.16*i,.06,4.0-.2*(i%3)),0,.065,tint=H('#b8612f')) for i in range(6)];b.put(M('fdl',lambda:cylm(.21,.21,.4,18),57),(-1.1,.2,3.7),.9,1.,(1.5,0),H('#8a2a1c'))
    return b
CT=[(-2.55,6.2),(-.75,7.9),(1.05,6.3),(2.65,8.0)] # 地图上四座小城
def mapt():
    b=B();b.put(M('mtg',lambda:plane(-60,60,-20,80),42),(0,-.5,0),tint=H('#4a2f22'));r=R_(3);n=90;a=np.linspace(-6.2,6.2,n);c=np.linspace(2.6,11.2,60);X,Z=np.meshgrid(a,c);q=noise3(np.stack([X.ravel()*.5,Z.ravel()*.5,0*X.ravel()],1),4,4);V=np.stack([X.ravel(),.02+.10*np.maximum(0,q)+.25*np.maximum(0,abs(X.ravel())/6.2-.93)*10*.3,Z.ravel()],1);m=part(V,gridT(60,n),(1,1,1));C=m[2];u=np.sin(X.ravel()*1.3+q*3)*np.cos(Z.ravel()*1.1);g=np.array(H('#d9c090'));C[:,:3]=g*(.86+.10*u[:,None])
    riv=np.abs(Z.ravel()-7.1-.55*np.sin(X.ravel()*1.1))<.10;C[riv,:3]=H('#8aa5a0');b.put(M('mtp',lambda:m,57))
    for x,z in ((-4.6,8.9),(-3.9,9.6),(.3,9.8),(1.0,10.3),(4.3,9.7),(4.9,8.8),(-4.9,4.9),(4.7,5.2)):s=r.uniform(.28,.5);b.put(M(('pk',int(s*10)%5),lambda s=s:peak(int(s*10)%5+3),44),(x,-.05,z),s*9,s,sy=s*.42)
    for i,(x,z) in enumerate(CT): # 一圈城墙，几间小屋，一座小楼
        for j in range(12):a=j*math.pi/6;b.put(M('mq',lambda:boxm(.34,.17,.07,.01),41),(x+.60*math.sin(a),.13,z+.60*math.cos(a)),a,1.,tint=H('#a89880'))
        pav(b,x,.06,z,.17,2);[b.put(M(('mh',j%2),lambda:boxm(.15,.12,.11,.008),43),(x+.38*math.sin(j*1.05+.4),.12,z+.38*math.cos(j*1.05+.4)),j,1.,tint=H('#d9c8a4')) for j in range(6)];[b.put(M('mr',lambda:roofm(4),55),(x+.38*math.sin(j*1.05+.4),.18,z+.38*math.cos(j*1.05+.4)),j,.13,tint=H('#4f6f70')) for j in range(6)]
    return b
def yunh():
    b=B();peaks(b,2,-20.);isle_(b,-26,9,74,7.,3);isle_(b,30,16,92,8.,1,2);isle_(b,4,22,130,10.,2,2);r=R_(5)
    for i,(x,z,w) in enumerate(((-15,30,2.4),(17,36,3.),(-30,52,4.),(9,60,3.4),(-6,72,3.2))):b.put(M(('pk',i%5),lambda i=i:peak(i%5+3),44),(x,-21,z),r.uniform(0,6),w,sy=w*.95)
    return b
def hall(nm='议事',rug='#6a2a26',w0='#6f655c',w1='#8d7c68',pc='#6e1f18',lt='#a8c8d0'):
    b=B();X,Hh,Z=6.4,5.2,12.;shell_(b,X,-5,Z,Hh,w0,w1,matw=41,rafter=True)
    for s in (-1,1):
        for z in (1.2,5.0,8.8):cyl(b,s*4.7,z,.34,0,Hh,50,pc);cyl(b,s*4.7,z,.46,0,.28,41,'#8d8778',.40);[cyl(b,s*4.7,z,.36,y,y+.12,53,'#c0903c') for y in (.9,3.9)]
    for z in (1.2,5.,8.8):box(b,-X,X,Hh-.55,Hh-.1,z-.2,z+.2,42,'#4f2a1e',.02,ax=0)
    [lattice(b,s*3.0-1.05,s*3.0+1.05,1.3,3.9,Z-.03,'#4f3022','#a8c8d0',.95) for s in (-1,1)];sign(b,nm,0,4.25,Z-.2,1.9,.62,'#e6c05c','#14302c',border='#b98a38');box(b,-1.05,1.05,3.90,4.60,Z-.18,Z-.05,42,'#4a2a1c')
    for x,z in SEAT: # 太师椅
        box(b,x-.36,x+.36,.40,.47,z-.02,z+.55,42,'#5a3020',.01);box(b,x-.36,x+.36,.47,1.30,z+.50,z+.56,42,'#5a3020',.02);[box(b,x+i*.33-.03,x+i*.33+.03,0,.72 if j<1 else .47,z+j*.5,z+j*.5+.06,42,'#4a2618',.006) for i in (-1,1) for j in (0,1)];[box(b,x+i*.33-.035,x+i*.33+.035,.70,.75,z-.03,z+.55,42,'#5a3020',.008) for i in (-1,1)]
    cyl(b,0,6.4,1.15,.60,.70,42,'#6b3a26');cyl(b,0,6.4,.36,0,.60,42,'#4a2618',.30);b.put(M('xl',lambda:cylm(0,0,0,40,[(.06,0),(.16,.03),(.20,.12),(.17,.22),(.19,.25),(.001,.24)],False),53),(0,.70,6.4),tint=H('#9a7436'))
    for s in (-1,1):cyl(b,s*2.6,11.,.05,0,1.5,53,'#a87a34');lampm(b,s*2.6,1.5,11.,1.8)
    b.put(M('dtan',lambda:plane(-3.6,3.6,2.2,10.6),57),(0,.012,0),tint=H(rug));return b
SEAT=[(-3.0,5.6),(-1.95,8.2),(0.,9.2),(1.95,8.2),(3.0,5.6)]
def cliff():
    b=B();b.put(M('redg2',lambda:plane(-400,400,-60,700),46),tint=H('#8a8478'));T_=H('#8d8678')
    b.put(M(('ms',0,15.,20.),lambda:mesa(24,15.,20.,300,200,.10,.06),45),(3.5,-.15,21.),.8,1.,tint=T_);b.put(M(('ms',1,5.,13.),lambda:mesa(21,5.,13.,240,150,.16,.08),45),(-12.5,-.15,17.),1.,1.,tint=T_);peaks(b,5,-10)
    cyl(b,.55,5.2,.55,0,.12,41,'#a59d88',.60);stones(b,260,8,col='#8a8478');pine(b,-5.4,8.6,.8,1);tufts(b,120,5,lambda x,z:abs(x)>1.6 or z>8,9,(1,14),1.,1)
    for i in range(26): # 石壁上一道道划痕，数日子
        x=1.55+.13*(i%13)+.02*(i%3);y=1.25+.42*(i//13);box(b,x,x+.028,y,y+.26,6.985-.0*(i%2),7.0,41,'#e6dfca',.004)
    return b
def leafy():
    b=B();b.put(M('gr',lambda:plane(-300,300,-40,400),56),(0,-.012,0));q=np.random.RandomState(12);n=(70,90);a=np.linspace(-16,16,90);c=np.linspace(5.5,34,70);X,Z=np.meshgrid(a,c);Y=-.02+np.maximum(0,(Z-6.6)*.20+.55*noise3(np.stack([X.ravel()*.2,Z.ravel()*.2,0*X.ravel()],1),3,4).reshape(X.shape))*np.clip((Z-6.2)/2,0,1);b.put(M('po',lambda:part(np.stack([X,Y,Z],-1).reshape(-1,3),gridT(70,90),(1,1,1)),56))
    hy=lambda x,z:float(Y[int(np.clip((z-5.5)/28.5*69,0,69)),int(np.clip((x+16)/32*89,0,89))])
    for i,(x,z,s) in enumerate(((-4.3,7.6,1.),(4.5,8.4,1.1),(-7.5,11,1.2),(7.8,12.5,1.2),(-2.6,14,1.1),(2.2,17,1.2),(-11,17,1.3),(11.5,18,1.3),(-6,20,1.2),(6,23,1.3))):maple(b,x,z,s,i,hy(x,z)-.05)
    for i in range(2600):
        x,z=q.normal(0,4.2),q.uniform(.4,15);b.put(M('fall',lambda:maple_leaf(9,R3.MAP,1),47),(x,hy(x,z)+.02,z),q.uniform(0,6),1.15)
    for i in range(70):x,z=.95+q.normal(0,.28),5.0+q.normal(0,.2);b.put(M('fall',lambda:maple_leaf(9,R3.MAP,1),47),(x,.03+.16*math.exp(-((x-.95)**2+(z-5)**2)*9)*q.uniform(.3,1),z),q.uniform(0,6),1.2)
    for i in range(700):x,z=q.uniform(-10,10),q.uniform(-1,14);j=i%4;b.put(M(('tf',j,1),lambda:tuftm(j,col=('#8a6a3c','#c2a05c')),47),(x,hy(x,z)-.01,z),q.uniform(0,6),q.uniform(.5,1.1))
    for i,(x,z,s) in enumerate(((-3.0,6.4,.4),(3.3,5.9,.34),(-5.2,5.2,.5))):b.put(M(('rk',i),lambda i=i:rockm(i),41),(x,s*.2,z),i,s,tint=H('#8f8b7c'))
    return b
def shardm(seed): # 冰棱：六角尖柱
    r=R_(seed);a=np.linspace(0,2*np.pi,7)[:-1]+r.uniform(-.2,.2,6);R=r.uniform(.75,1.1,6);lo=np.stack([R*np.sin(a),0*a,R*np.cos(a)],1);mi=lo*[.72,1,.72]+[0,.62,0];tp=np.array([[.1*r.normal(),1.,.1*r.normal()]]);V=[];N=[];T=[]
    def f(P):n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n)+1e-9;n=n*np.sign(n@(np.mean(P,0)-[0,.4,0])+1e-9);o=len(V);V.extend(P);N.extend([n]*len(P));T.extend([[o,o+1,o+2]]+([[o,o+2,o+3]] if len(P)==4 else []))
    for i in range(6):j=(i+1)%6;f(np.array([lo[i],lo[j],mi[j],mi[i]]));f(np.array([mi[i],mi[j],tp[0]]))
    V=np.array(V);return V,np.array(N),np.ones((len(V),4)),np.array(T,np.int32)
ICE=(.40,.66,.82)
def ice():
    b=B();b.put(M('igr',lambda:plane(-60,60,-20,60),50),(0,0,0),tint=(.16,.26,.34));R0='#38424c'
    for i,(x,z,R,h) in enumerate(((-9.5,9,4.2,11),(9.8,10,4.4,11),(-8,19,5,13),(8.5,20,5.2,13),(0,27,9,14))):b.put(M(('ms',i,R,h),lambda:mesa(20+i,R,h,240,150,.10,.10),45),(x,-.15,z),i*1.3,1.,tint=H(R0))
    b.put(M('itop',lambda:plane(-60,60,-20,60),45),(0,11.,0),tint=H('#20262c'));r=R_(4)
    for i in range(44):x=r.uniform(-8,8);z=r.uniform(6,20);h=r.uniform(.5,2.6);b.put(M(('ic',i%5),lambda i=i:shardm(i%5),50),(x,11.05,z),r.uniform(0,6),h*.16,sy=-h,tint=ICE)
    for i,(x,z,s,h,l) in enumerate(((0,12.2,2.5,7.4,(0,0)),(-1.7,11.9,1.25,4.9,(0,.10)),(1.8,12.0,1.35,5.3,(0,-.10)),(-2.9,11.4,.95,3.1,(0,.18)),(3.0,11.3,1.,3.4,(0,-.18)),(-.4,14.5,2.4,8.6,(0,0)))):b.put(M(('ic',i%5),lambda i=i:shardm(i%5),50),(x,-.1,z),i*.9,s,l,ICE,sy=h) # 冰峰
    for i in range(40):
        a=r.uniform(-2.4,2.4);R=r.uniform(3.0,5.4);x=R*math.sin(a);z=11.4-R*.55*math.cos(a)
        if abs(x)<2.2 and z<9.8:continue
        s=r.uniform(.12,.34);b.put(M(('ic',i%5),lambda i=i:shardm(i%5),50),(x,-.05,z),r.uniform(0,6),s,(r.uniform(-.2,.2),r.uniform(-.2,.2)),ICE,sy=s*r.uniform(2.,4.4))
    for k in range(9):box(b,-5.6-.0*k,-3.4,.24*k-.1,.24*k+.22,5.6+.42*k,6.05+.42*k,41,'#5a646c',.02) # 从上头下来的石阶
    return b
def cell_(): # 密室：石头屋子，地上刻阵
    b=B();b.put(M('dgf',lambda:(lambda m:(m[0],m[1],m[2]*[1,1,1,.4],m[3]))(plane(-5,5,-4,7.2)),40),tint=(.34,.36,.40));r=R_(4)
    def wall_(f,L0,L1):
        y=-.05
        while y<4.3:
            h=round(r.uniform(.34,.5),2);x=L0-r.uniform(0,.5)
            while x<L1:w=r.uniform(.5,1.05);a,c=max(x,L0),min(x+w,L1);c-a>.1 and f(round(a+.005,2),round(c-.005,2),y,y+h-.01,round(r.uniform(-.02,.03),2),np.array(H('#7d8488'))*r.uniform(.66,1.1));x+=w
            y+=h
    wall_(lambda a,c,y0,y1,d,k:box(b,a,c,y0,y1,8.6-d,8.8,41,k,.025),-4.6,4.6);[wall_(lambda a,c,y0,y1,d,k,s=s:box(b,*sorted((s*(4.4-d),s*4.6)),y0,y1,a,c,41,k,.025),-4,8.6) for s in (-1,1)]
    box(b,-4.6,4.6,4.3,4.4,-4,8.8,42,'#2a201c');[(cyl(b,x,7.7,.22,0,4.2,41,'#6b7276'),cyl(b,x,7.7,.32,0,.2,41,'#8d8778',.26)) for x in (-3.3,3.3)]
    b.put(M('zpan',lambda:cylm(1.75,1.70,.14,56),41),(0,0,6.0),tint=H('#6d6a60'));return b
def desk_():
    b=swap(lambda:lib_(0),'藏经阁','案卷房')();return b
R3.SC.update(ZHEN=lambda:waste(0),KENG=lambda:waste(1),CITY=city,MAPT=mapt,YUN=yunh,DIAN=hall,ZIQI=lambda:hall('紫气殿','#3a3462','#54506e','#7a7494','#2c4a5a'),GUAN=swap(gate,'黄枫谷','九元观'),BI=cliff,LUO=leafy,BING=ice,MISHI=cell_,SHU=desk_)
R3.LITS.update(
 ZHE=E((-.55,.42,-.45),(1.9,1.5,1.35),'#2a2a3c','#5a5266','#a08a86','#e0b090','#8a7c80',fogd=.007,expo=1.12,sk=.72,gk=.7,cl=1.),
 KEN=E((.62,.46,-.50),(2.5,2.15,1.8),'#4a4a55','#7a7478','#b8a89c','#f0d0a8','#a0948e',fogd=.009,expo=1.08,sk=.80,gk=.6,cl=1.),
 XUE=E((-.35,.30,.60),(1.7,.42,.26),'#2c0c12','#6e1c1c','#d0482e','#ff6a3a','#8a2c24',fogd=.010,expo=1.15,sk=.70,gk=1.1,cl=1.),
 MAP=E((-.5,.8,-.4),(.55,.50,.45),'#20242c','#2c3038','#3c4048','#ffffff','#101014',fogd=0.,cl=0,gk=0,expo=1.25,sk=.55,lamps=[(x,.62,z,1.5,.85,.34,.10) for x,z in CT]+[(0,4.6,1.5,6.0,5.2,4.4,.8)]),
 YUNL=E((.80,.42,-.40),(4.2,3.5,2.6),'#3a70ac','#7fb0d2','#d0dde0','#fff0cf','#d8e2e4',fogd=.0026,ctop=-3.4,cden=1.,expo=.96,sk=.92,gk=.6,cl=1.),
 DIA=E((0,1,0),(0,0,0),'#6a6a6a','#6a6a6a','#7a766e','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.25,sk=.8,lamps=[FIRE(-2.6,1.85,10.9,2.6,.1),FIRE(2.6,1.85,10.9,2.6,.1),(-3.,2.6,11.2,5.4,6.4,6.8,.5),(3.,2.6,11.2,5.4,6.4,6.8,.5),(0,4.4,2.6,11.,9.4,7.6,.9)]),
 BIL=E((-.70,.55,-.55),(4.1,3.6,2.9),'#3f78b0','#86b3d0','#d2dcd8','#fff1d4','#d3dcd8',fogd=.0030,expo=.95,sk=.9,cl=1.),
 XUR=E((-.62,.30,-.45),(3.0,.55,.32),'#3a1014','#7a2420','#e0583a','#ff7a48','#94382c',fogd=.006,expo=1.05,sk=.66,gk=1.1,cl=1.),
 YUE=E((.35,.72,-.40),(.62,.78,1.05),'#0c1834','#22385c','#54708e','#c0d4ea','#33496a',fogd=.008,star=1.,expo=1.55,sk=.46,cl=.5),
 BNG=E((0,1,0),(0,0,0),'#2c4a5e','#2c4a5e','#3a5a6e','#ffffff','#20343f',fogd=.012,cl=0,gk=0,expo=1.35,sk=.62,lamps=[(0,3.2,9.3,2.6,5.2,7.4,.5),(-2.6,.5,9.9,.8,2.6,3.8,.3),(2.7,.5,9.9,.8,2.6,3.8,.3),(1.0,4.5,1.5,5.0,6.2,7.0,.9)]),
 MIS=E((0,1,0),(0,0,0),'#3a4a4c','#3a4a4c','#4a5856','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.3,sk=.5,lamps=[(0,1.9,5.9,1.6,4.6,3.0,.35),(0,.35,5.6,3.4,2.5,.9,.5),(-.4,3.4,.4,3.6,3.6,3.4,.7)]),
 SHL=R3.LITS['CJL'],
 XIY=E((-.78,.30,-.40),(3.3,1.9,1.05),'#4a5a86','#a08aa0','#f0b078','#ffc070','#c89a80',fogd=.004,expo=1.05,sk=.7,gk=1.,cl=1.),
 BAO=E((-.5,.35,.5),(.9,.8,1.1),'#14161f','#2a2c3c','#5a5668','#a08aa0','#3c3a48',fogd=.005,ctop=-3.2,cden=1.,expo=1.25,sk=.62,gk=.8,cl=1.),
 YUEY=E((.5,.6,-.45),(.42,.52,.72),'#0f1c38','#2c4468','#6f8bab','#b9cfe6','#5d7896',fogd=.004,ctop=-3.2,cden=1.,star=1.,expo=1.35,sk=.55,cl=.6),
 MAR=E((-.5,.8,-.4),(1.5,.30,.18),'#24060a','#3a0c10','#4a1416','#ffffff','#160406',fogd=0.,cl=0,gk=0,expo=1.2,sk=.6,lamps=[(0,4.6,1.5,6.5,1.2,.8,.8)]))
R3.SETLIT=dict(ZHEN='ZHE',KENG='KEN',CITY='XUE',MAPT='MAP',YUN='YUNL',DIAN='DIA',ZIQI='DIA',GUAN='DAY',BI='BIL',LUO='YUE',BING='BNG',MISHI='MIS',SHU='SHL')
R3.SHOPX=dict(ZHE=.45,KEN=.55,XUE=.45,XIY=.5,YUNL=.5,DAY=.66,BIL=.66,XUR=.5,YUE=.35,BAO=.2,YUEY=.2,MAR=.3)
if __name__=='__main__':
    import sys,cv2;from world import look_at
    V=dict(ZHE=('ZHEN',look_at(.3,3.2,-6,0,2.2,12,1000)),KEN=('KENG',look_at(.4,1.6,-.6,.1,1.6,8,1150)),XUE=('CITY',look_at(.2,1.6,-1,.0,3.0,14,1000)),MAP=('MAPT',look_at(0,3.0,1.2,0,.4,7.2,1150)),YUNL=('YUN',look_at(0,2.,-4,0,2.4,20,1100)),DIA=('DIAN',look_at(0,1.9,-1.4,0,1.6,8,1150)),DAY=('GUAN',look_at(1.2,1.7,-1.5,-.1,2.8,11,1150)),BIL=('BI',look_at(-.8,1.7,-1.5,.8,2.2,8,1150)),YUE=('LUO',look_at(.2,1.5,-.6,.2,1.6,8,1150)),BNG=('BING',look_at(.2,1.8,-.4,0,2.6,11,1050)),MIS=('MISHI',look_at(.2,1.6,-.2,0,1.4,6,1150)),SHL=('SHU',look_at(-.6,1.55,-.5,-.15,1.42,5.6,1330)))
    s=float(sys.argv[1]);sp=int(sys.argv[2]);W=int(1920*s);Hh=int(1080*s);O=[]
    for a in sys.argv[4:]:
        k,c=V[a];t=time.time();im,z=render(k,a,c,W,Hh,3.,sp);O.append(im);print(a,'%.1fs'%(time.time()-t),flush=True)
    while len(O)%3:O.append(O[-1]*0)
    cv2.imwrite(sys.argv[3],np.vstack([np.hstack(O[i:i+3]) for i in range(0,len(O),3)]),[1,92])
