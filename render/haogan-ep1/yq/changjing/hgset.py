# -*- coding: utf-8 -*-
"""好感修仙 第一集的写实场景：PUZ 棺材铺后堂(夜) YUA 月下后院 FAN 饭桌 PAI 青云山石牌坊(日出)。x 右 y 上 z 往里"""
import math,numpy as np,real3d as R3
from real3d import *
from desert import part
from geo import gridT,tube
def grid(X,Y,Z,col=(1,1,1)): h,w=X.shape; return part(np.stack([X,Y,Z],-1).reshape(-1,3),gridT(h,w)[:,[0,2,1]],col)
def two(m): # 薄片两面都看得见
    V,N,C,T=m; n=len(V); return np.vstack([V,V]),np.vstack([N,-N]),np.vstack([C,C]),np.vstack([T,T[:,[0,2,1]]+n]).astype(np.int32)
def lantern(b,x,y,z,k=1.,top=4.,glow=.036):
    b.put(M('lan',lambda:cylm(0,0,0,64,[(.085+.175*math.sin(math.pi*u)**.62+.0035*math.cos(u*88),.44*u) for u in np.linspace(0,1,60)]),51),(x,y,z),0,k,tint=np.array([1.,.34,.09])*glow)
    for a in (-.05,.43): cyl(b,x,z,.11*k,y+a*k,y+(a+.06)*k,50,'#b8863a')
    cyl(b,x,z,.006,y+.48*k,top,50,'#2a1c16');cyl(b,x,z,.018*k,y-.28*k,y-.05*k,57,'#a8301c')
def planks(b,x0,x1,y0,y1,z,col,w=.24,seed=0,t=.04):
    r=R_(seed);n=max(1,round((x1-x0)/w));w=(x1-x0)/n
    for i in range(n): box(b,round(x0+i*w+.003,3),round(x0+(i+1)*w-.003,3),y0,y1,z-t+round(r.uniform(0,.008),3),z,42,np.array(H(col))*r.uniform(.72,1.15),.006)
def floor_(b,x0,x1,z0,z1,col='#8a5c3c',w=.26,seed=0):
    r=R_(seed);n=round((x1-x0)/w);w=(x1-x0)/n
    for i in range(n): # 一块块长地板，接头错开
        z=z0-r.uniform(0,1.6)
        while z<z1:
            l=r.uniform(1.6,2.8);a,c=max(z,z0),min(z+l,z1)
            if c-a>.05: box(b,round(x0+i*w+.002,3),round(x0+(i+1)*w-.002,3),-.05,0,round(a+.003,2),round(c-.003,2),42,np.array(H(col))*r.uniform(.70,1.18),.005)
            z+=l
def silk(x0,x1,z0,z1,y,amp=.035,col='#b3221c',seed=1): # 棺材里鼓起来的锦缎，绗着菱格
    X,Z=np.meshgrid(np.linspace(x0,x1,150),np.linspace(z0,z1,300));u=(X/.21+Z/.21);v=(X/.21-Z/.21);q=np.abs(np.sin(u*math.pi/2)*np.sin(v*math.pi/2))**.45
    Y=y+amp*q;m=grid(X,Y,Z);C=np.ones((X.size,4));k=(.55+.55*q).reshape(-1,1);C[:,:3]=np.array(H(col))*k;d=((np.abs(np.sin(u*math.pi/2))<.055)|(np.abs(np.sin(v*math.pi/2))<.055)).reshape(-1);C[d,:3]=np.array(H('#c98a3c'))*.8;return m[0],m[1],C,m[3]
def coffin(b,cx,z0,z1,w,rim,body,edge,opened=True,mat=50,base=.0): # 长轴 z；近头高、远头低，两边微微往外撇
    x0,x1=cx-w/2,cx+w/2;t=.10
    for s in (-1,1):
        n=2;xa=cx+s*w/2
        b.put(M(('cofs',round(z1-z0,2),round(rim,2)),lambda:boxm(t,rim-.16-base,z1-z0,.03),mat),(xa,(rim+.16+base)/2,(z0+z1)/2),0,1.,(0,-s*.07),H(body))
        b.put(M(('cofr',round(z1-z0,2)),lambda:boxm(.17,.10,z1-z0+.18,.035),mat),(xa+s*.035,rim+.02,(z0+z1)/2),tint=H(edge))
        for z in np.linspace(z0+.45,z1-.45,3): # 铜环
            a=np.linspace(0,2*np.pi,40);b.put(M(('hg',s),lambda s=s:tube([(0,.075*math.cos(q),.075*math.sin(q)) for q in a],[.014]*2,(1,1,1),10,60),53),(xa+s*(t/2+.045),(rim+base)/2+.10,z),tint=H('#c08a3c'));b.put(M('hgp',lambda:sph(12,18,sc=(.6,1,1)),53),(xa+s*(t/2+.03),(rim+base)/2+.19,z),0,.035,tint=H('#c08a3c'))
    for z,h in ((z0,.0),(z1,.03)): box(b,x0-.02,x1+.02,.16+base,rim+h,z-t/2,z+t/2,mat,body,.03);box(b,x0-.10,x1+.10,rim+h,rim+h+.10,z-t/2-.05,z+t/2+.05,mat,edge,.035)
    for z in (z0+.42,z1-.42): box(b,x0-.12,x1+.12,base,.17+base,z-.10,z+.10,42,'#5d4232',.02)
    box(b,x0,x1,.16+base,.24+base,z0,z1,42,'#3a2a22',.01)
def curlm(seed): # 刨花
    r=R_(seed);n=40;tu=r.uniform(.9,1.9);a=np.linspace(0,tu*2*np.pi,n);R=.034*(1-.45*a/a[-1]);w=np.linspace(-.02,.02,4);A,W=np.meshgrid(a,w,indexing='ij');Rr=np.repeat(R[:,None],4,1);return two(grid(W+A*.0035,.034-Rr*np.cos(A),Rr*np.sin(A)))
def shavings(b,n,seed,ok,x,z):
    r=R_(seed)
    for i in range(n):
        X,Z=r.uniform(*x),r.uniform(*z)
        if ok(X,Z): b.put(M(('curl',i%6),lambda i=i:curlm(i%6),57),(X,.002,Z),r.uniform(0,6.3),r.uniform(.8,1.7),tint=np.array(H('#dcb27a'))*r.uniform(.8,1.15))
def yardwall(b,x0,x1,z,h=2.35,seed=3,col='#8f938c'): # 旧灰泥墙，青石墙脚，瓦顶
    b.put(M(('yw',x0,x1,h),lambda:boxm(x1-x0,h,.26,.01),43),((x0+x1)/2,h/2,z),tint=H(col));r=R_(seed);x=x0
    while x<x1: w=r.uniform(.4,.85);box(b,round(x+.005,2),round(min(x+w,x1)-.005,2),-.1,round(.42+r.uniform(-.02,.02),2),z-.19,z-.10,41,np.array(H('#8d8a80'))*r.uniform(.75,1.1),.022);x+=w
    tiles(b,x0,x1,lambda u:h+.02+.34*u,z-.46,z,'#5b686c');b.put(M(('ywr',x0,x1,h),lambda:tube([(x0,h+.42,0),(x1,h+.42,0)],[.09,.09],(1,1,1),12,20),55),(0,0,z),tint=H('#4c585c'))
def puzi(): # 第 99 夜：镜头架在棺材枕头这一头，往门口看
    b=B();DZ=5.55;X=3.3;HH=3.15;floor_(b,-X,X,-2.5,DZ,'#7c5238',.27,2);RD='#4a3022'
    d0,d1,dh=-1.92,-.62,2.28 # 门洞
    for a,c,y0,y1 in ((-X-.2,d0,0,HH+.2),(d1,X+.2,0,HH+.2),(d0,d1,dh,HH+.2)): box(b,a,c,y0,y1,DZ,DZ+.18,43,'#b39a74',.004)
    for s in (-1,1): box(b,*sorted((s*X,s*(X+.2))),-.1,HH+.1,-2.5,DZ,43,'#b39a74',.004)
    planks(b,-X,d0-.10,0,1.0,DZ,'#6d4630',.22,1);planks(b,d1+.10,X,0,1.0,DZ,'#6d4630',.22,2)
    for a,c in ((-X,d0-.1),(d1+.1,X)): box(b,a,c,1.0,1.09,DZ-.07,DZ,42,'#5a3826',.012)
    for x in (d0-.05,d1+.05): box(b,x-.09,x+.09,0,dh+.1,DZ-.14,DZ+.24,42,RD,.018)
    box(b,d0-.22,d1+.22,dh,dh+.17,DZ-.16,DZ+.26,42,RD,.02);box(b,d0,d1,0,.13,DZ-.12,DZ+.22,42,RD,.03)
    for i,h in enumerate((.72,1.06,1.40,1.73)): box(b,d1-.02,d1+.05+.05*(i==3),h,h+.012,DZ-.146,DZ-.139,57,'#17120f',.001) # 炭笔记的身高
    lattice(b,.55,2.35,1.25,2.45,DZ-.04,'#4a3022','#6f86c8',.20);[box(b,.42,2.48,*y,DZ-.13,DZ,42,'#5a3826') for y in ((2.45,2.58),(1.12,1.25))];[box(b,x-.06,x+.06,1.12,2.58,DZ-.13,DZ,42,'#5a3826') for x in (.48,2.42)]
    box(b,-X-.2,X+.2,HH+.1,HH+.2,-2.5,DZ,42,'#33231a');[box(b,x-.05,x+.05,HH-.02,HH+.12,-2.5,DZ,42,'#4a3226') for x in np.arange(-X+.2,X,.46)];[box(b,-X,X,HH-.32,HH-.03,z-.14,z+.14,42,'#4f3222',.02,ax=0) for z in (1.4,4.3)]
    for x in (-X+.18,X-.18): cyl(b,x,DZ-.22,.14,0,HH,50,'#5a2a1c')
    # 棺材：黑漆、暗金边，里头红锦缎
    cx=0.;z0,z1,w,rim=.62,3.30,1.12,.92;coffin(b,cx,z0,z1,w,rim,'#1c1718','#2a2122')
    b.put(M('silk',lambda:silk(-.52,.52,z0+.05,z1-.05,.50),57));
    for s in (-1,1): # 两边的锦缎
        def side(s=s):
            Z,Y=np.meshgrid(np.linspace(z0+.05,z1-.05,300),np.linspace(.50,rim-.02,50));f=.5+.5*np.cos(Z*2*np.pi/.17);X_=s*(.505-.026*f*np.sin((Y-.5)/(rim-.52)*math.pi)**.6);m=two(grid(X_,Y,Z));C=np.ones((len(m[0]),4));k=np.tile((.55+.55*f).reshape(-1,1),(2,1));C[:,:3]=np.array(H('#b3221c'))*k;return m[0],m[1],C,m[3]
        b.put(M(('sk',s),side,57));box(b,*sorted((s*.47,s*.525)),rim-.05,rim-.005,z0+.05,z1-.05,57,'#c98a3c',.015)
    for z,a in ((z0+.075,1),(z1-.075,-1)):
        def end(z=z,a=a):
            X_,Y=np.meshgrid(np.linspace(-.5,.5,160),np.linspace(.5,rim-.01,40));f=.5+.5*np.cos(X_*2*np.pi/.17);m=two(grid(X_,Y,z+a*.02*f));C=np.ones((len(m[0]),4));k=np.tile((.55+.55*f).reshape(-1,1),(2,1));C[:,:3]=np.array(H('#b3221c'))*k;return m[0],m[1],C,m[3]
        b.put(M(('se',a),end,57))
    # 枕头：两头扎红绳
    def pil():
        u=np.linspace(-1,1,140)[:,None];a=np.linspace(0,2*np.pi,96,endpoint=False)[None];n=np.abs(u);R=.128*np.clip(1-n**9,0,1)**.45*(1-.24*np.exp(-((n-.74)/.05)**2))+.006*np.cos(a*13)*np.exp(-((n-.74)/.16)**2)+1e-4;m=part(np.stack([.40*u+0*a,R*np.sin(a)*.86,R*np.cos(a)*1.12],-1).reshape(-1,3),gridT(140,96,True),(1,1,1));C=np.ones((len(m[0]),4));q=np.repeat(n,96,1).reshape(-1);C[:,:3]=H('#ecd6a8');C[(q>.70)&(q<.78),:3]=H('#a8231c');return m[0],m[1],C,m[3]
    b.put(M('pil',pil,57),(0,.665,z0+.80))
    # 工作台、刨子、板材、灯
    tabl(b,2.25,4.75,1.5,.62,.86,'#8a5a38');box(b,1.95,2.45,.86,.98,4.68,4.84,42,'#b07a48',.03);box(b,2.15,2.21,.98,1.10,4.70,4.82,53,'#8f9498',.006);lampm(b,2.72,.86,4.70,1.3)
    r=R_(5)
    for i in range(6): b.put(M(('bd',i%3),lambda i=i:boxm(.21,2.35+.12*(i%3),.045,.008),42),(-3.02+.17*i,1.17,5.30-.02*i),0,1.,(.10,0),np.array(H('#a87448'))*r.uniform(.75,1.15))
    for i in range(5): box(b,2.55,3.15,round(.0+.10*i,2),round(.09+.10*i,2),1.2+.06*(i%2),3.6+.05*(i%3),42,np.array(H('#94623e'))*r.uniform(.8,1.1),.01)
    shavings(b,150,7,lambda x,z:abs(x)>.86 or z>3.7,(-3.,3.),(.4,5.3));lantern(b,-2.45,2.0,3.9,.85,HH);lantern(b,2.35,2.12,3.6,.85,HH)
    # 院子
    b.put(M('ygr',lambda:plane(-30,30,DZ,40),40),(0,-.02,0),tint=(.42,.42,.42));yardwall(b,-12,12,11.2);pine(b,-3.6,9.6,.62,1);tufts(b,60,3,lambda x,z:z>9.8,5.,(9.6,11.))
    return b
def yuan(mode=0): # 0 大红棺材 1 点刨花 2 阴沉木； 第 43 夜：月下后院，木棚底下一口大红棺材
    b=B();b.put(M('yg',lambda:plane(-60,60,-20,80),40),tint=(.44,.44,.44));yardwall(b,-14,14,10.6,2.5,4);pine(b,-5.2,9.0,.86,0);pine(b,7.6,12.4,1.15,2,flip=-1);WD='#5d4636'
    for x in (-.55,3.75):
        for z in (4.9,7.6): cyl(b,x,z,.095,0,2.62 if z<6 else 2.95,42,WD);cyl(b,x,z,.17,0,.14,41,'#8d8a80',.14)
    for z,y in ((4.9,2.55),(7.6,2.88)): box(b,-.95,4.15,y,y+.17,z-.08,z+.08,42,WD,.015,ax=0)
    r=R_(3)
    for i in range(9): z=4.55+.42*i;k=(z-4.9)/2.7;b.put(M('shr',lambda:boxm(5.5,.035,.47,.006),42),(1.6+r.uniform(-.05,.05),2.80+.33*k,z),0,1.,(-.12,0),np.array(H('#6d5442'))*r.uniform(.7,1.1))
    for x in (.45,1.6,2.75): box(b,x-.05,x+.05,2.62,2.72,4.5,8.0,42,WD,.01)
    for i in range(7): b.put(M(('bd2',i%3),lambda i=i:boxm(.22,2.0+.13*(i%3),.05,.008),42),(1.7+.25*i,1.0,7.9),0,1.,(.12,0),np.array(H('#8a6446'))*r.uniform(.75,1.15))
    if mode in(1,3): b.put(M(('moon',mode==3),lambda:cylm(*((14.,14.) if mode==3 else (3.4,3.4)),.05,96),51),(9.,37.5,96.) if mode==3 else (-15.,27.,96.),0,1.,(-math.pi/2,0),np.array([1.,.94,.78])*.075)
    if mode==1: # 一堆刨花
        shavings(b,130,8,lambda x,z:(x-.35)**2+((z-4.35)*1.3)**2<.55,(-.6,1.4),(3.6,5.1));shavings(b,50,9,lambda x,z:True,(-1.8,3.0),(3.4,6.4))
        for i in range(4): box(b,1.2,3.4,round(.10*i,2),round(.09+.10*i,2),6.0+.05*(i%2),6.9,42,np.array(H('#94623e'))*r.uniform(.8,1.1),.01)
    if mode==2: # 三个人才抱得过来的阴沉木
        def logm():
            a_=np.linspace(0,2*np.pi,160,endpoint=False)[None];u=np.linspace(-1,1,140)[:,None];R=.74*(1+.05*np.sin(a_*3+1)+.035*np.sin(a_*7+u*2)+.02*np.sin(a_*19+np.sin(u*5)))*(1-.10*u);return part(np.stack([u*2.35+0*a_,R*np.sin(a_),R*np.cos(a_)],-1).reshape(-1,3),gridT(140,160,True),(1,1,1))
        b.put(M('ycm',logm,48),(1.55,.86,6.05),0,1.,tint=H('#4a4440'));b.put(M('ycme',lambda:cylm(.80,.80,.02,64),42),(-.80,.86,6.05),0,1.,(0,math.pi/2),H('#6a5a48'));[b.put(M('ycr',lambda k=k:cylm(0,0,0,64,[(.12+.12*k,.0),(.12+.12*k,.026),(.135+.12*k,.026),(.135+.12*k,0)],False),42) if 0 else M(('ycr',k),lambda k=k:cylm(0,0,0,64,[(.12+.12*k,.0),(.12+.12*k,.026),(.135+.12*k,.026),(.135+.12*k,0)],False),42),(-.80,.86,6.05),0,1.,(0,math.pi/2),H('#2f2722')) for k in range(5)]
        [box(b,x-.12,x+.12,0,.16,5.4,6.7,42,'#5d4232',.02) for x in (.3,2.9)]
    if mode in(1,2): lantern(b,3.35,1.72,4.9,.72,2.6,.036 if mode==1 else .008);tufts(b,220,5,lambda x,z:z>9.2 or (x<-4.2 and z>5) or (x>4.6),9.,(3.,10.4));return b
    # 大红棺材横着放：在自己坐标里搭好再转 90 度
    q=B();coffin(q,0.,-1.32,1.32,1.10,.92,'#b3261a','#8e1c14');box(q,-.5,.5,.93,.96,-1.27,1.27,51,np.array([.10,1.,.55])*.045,.002)
    n=48;a=np.linspace(-1.28,1.28,n)[None];v=np.linspace(-1.44,1.44,60)[:,None] # 弧形棺盖
    def lid():
        X_=.66*np.sin(a)/math.sin(1.28)*np.ones_like(v);Y=.34*(np.cos(a)-math.cos(1.28))/(1-math.cos(1.28))*np.clip((1.44-np.abs(v))/.10,0,1)**.4;m=part(np.stack([X_,Y,np.broadcast_to(v,X_.shape)],-1).reshape(-1,3),gridT(60,n)[:,[0,2,1]],(1,1,1));return two(m)
    q.put(M('lid',lid,50),(0,1.165,.02),0.03,1.,(-.10,.02),H('#b3261a'));q.put(M('lidb',lambda:boxm(1.34,.09,2.92,.03),50),(0,1.135,.02),.03,1.,(-.10,.02),H('#8e1c14'))
    for z in (-.8,.8): q.put(M('lidg',lambda:two(part(np.stack([.668*np.sin(a)/math.sin(1.28)*np.ones((2,1)),.345*(np.cos(a)-math.cos(1.28))/(1-math.cos(1.28))*np.ones((2,1)),np.array([[-.05],[.05]])*np.ones_like(a)],-1).reshape(-1,3),gridT(2,n)[:,[0,2,1]],(1,1,1))),53),(0,1.170+z*.10,.02+z),.03,1.,(-.10,.02),H('#c08a3c'))
    c,s=math.cos(math.pi/2),math.sin(math.pi/2);Rm=np.array([[0,0,1.],[0,1,0],[-1.,0,0]])
    for m,x,t in q.L:
        x=np.asarray(x,float);A=x.reshape(3,4) if x.size==12 else x;W=np.zeros((3,4));W[:,:3]=Rm@A[:,:3];W[:,3]=Rm@A[:,3]+[1.95,0,6.05];b.L.append((m,W.reshape(x.shape),t))
    # 柴堆
    for j in range(5):
        for i in range(6-j%2): X_,Y=-3.55+.225*i+.112*(j%2),.105+.19*j;b.put(M('lg',lambda:cylm(.108,.108,1.,28),48),(X_,Y,4.15),0,1.,(math.pi/2,0),np.array(H('#7a5a44'))*r.uniform(.8,1.2));b.put(M('lge',lambda:cylm(.099,.099,.012,28),42),(X_,Y,4.142),r.uniform(0,6),1.,(math.pi/2,0),np.array(H('#c79a66'))*r.uniform(.8,1.1))
    lantern(b,3.35,1.72,4.9,.72,2.6);tufts(b,220,5,lambda x,z:z>9.2 or (x<-4.2 and z>5) or (x>4.6),9.,(3.,10.4))
    for i,(x,z,s_) in enumerate(((-4.6,6.2,.34),(4.9,7.2,.4),(-1.9,9.9,.28))): b.put(M(('rk',i),lambda i=i:rockm(i),41),(x,s_*.25,z),i,s_,tint=H('#8f8b7c'))
    q_=R_(9)
    for i in range(160): x,z=q_.uniform(-6,6),q_.uniform(1.5,10);sz=q_.uniform(.01,.035);b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,sz*.15,z),q_.uniform(0,6),sz,tint=H('#8f8b7c'))
    return b
def sign_h(b,t,x,y,z,w,h,fg,bg,yaw): # 平躺在桌上的字签
    b.put(M(('txh',t,w,h),lambda:(lambda m:(np.stack([m[0][:,0],0*m[0][:,0],m[0][:,1]],1),np.tile([0,1.,0],(len(m[0]),1)),m[2],m[3]))(textm(t,w,h,fg,bg,True,.70,None)),57),(x,y,z),yaw)
def fan(mode=0): # 0 晚饭 1 睡觉的屋 2 早饭 3 量身的铺子
    b=B();X,Z,HH=3.4,6.6,3.1;floor_(b,-X,X,-3,Z,'#8a5c3c',.27,4);r=R_(6)
    box(b,-X-.2,X+.2,-.1,HH+.2,Z,Z+.2,43,'#c4a678',.004);[box(b,*sorted((s*X,s*(X+.2))),-.1,HH+.1,-3,Z,43,'#c4a678',.004) for s in (-1,1)];planks(b,-X,X,0,1.0,Z,'#744a30',.22,3);box(b,-X,X,1.0,1.09,Z-.07,Z,42,'#5a3826',.012)
    box(b,-X-.2,X+.2,HH+.1,HH+.2,-3,Z,42,'#3a281e');[box(b,x-.05,x+.05,HH-.02,HH+.12,-3,Z,42,'#4a3226') for x in np.arange(-X+.2,X,.46)];[box(b,-X,X,HH-.32,HH-.03,z-.14,z+.14,42,'#5a3826',.02,ax=0) for z in (2.,5.4)];[cyl(b,x,Z-.2,.14,0,HH,50,'#6a2a1c') for x in (-2.35,2.35)]
    lattice(b,-.95,.95,1.35,2.45,Z-.04,'#4a3022',*(('#f4ecd6',.95) if mode in(2,3) else ('#6f86c8',.22)));[box(b,-1.08,1.08,*y,Z-.13,Z,42,'#5a3826') for y in ((2.45,2.58),(1.22,1.35))];[box(b,x-.06,x+.06,1.22,2.58,Z-.13,Z,42,'#5a3826') for x in (-1.02,1.02)]
    jar=lambda i:M(('jar',i),lambda:cylm(0,0,0,32,[(.05,0),(.075+.01*i,.05),(.105+.01*i,.14),(.10,.22),(.06,.27),(.055,.29),(.068,.31),(.001,.31)],False),50)
    for s in (-1,1):
        x0,x1=sorted((s*1.35,s*2.15));box(b,x0,x1,1.72,1.77,Z-.32,Z-.02,42,'#6b432c',.008)
        for k in range(3): i=int(r.integers(3));b.put(jar(i),(x0+.15+.26*k,1.77,Z-.18),k,r.uniform(.8,1.15),tint=H(('#7c4a30','#46504a','#8f6a3c','#5a6d70')[(k+2*(s>0))%4]))
    for i in range(7): b.put(M('garl',lambda:sph(10,14,sc=(1,.9,1)),57),(2.78+.045*(i%2),2.35-.10*i,Z-.13),i,.052,tint=H('#e6dcc4' if i%3 else '#c0452c'))
    if mode==1: # 木床、棉被、装灵石的小箱子
        box(b,-3.2,-1.15,.0,.46,4.4,6.4,42,'#7a5034',.02);box(b,-3.2,-1.15,.46,.58,4.42,6.4,57,'#c9b48c',.05);box(b,-3.1,-2.2,.58,.80,4.5,6.2,57,'#3f6f8c',.10);b.put(M('zt',lambda:sph(24,32,sc=(1,.42,.6)),57),(-1.75,.66,6.0),0,.34,tint=H('#e6d6b0'))
        b.put(M('dian',lambda:cylm(0,0,0,48,[(.001,0),(.40,0),(.45,.035),(.45,.075),(.40,.11),(.001,.12)],False),57),(-.25,0,4.35),tint=H('#a8874e'));x0,z0=.85,4.05
        box(b,x0-.34,x0+.34,0,.05,z0-.2,z0+.2,42,'#6b3f28',.01);[box(b,x0+s*.33-.02,x0+s*.33+.02,0,.27,z0-.2,z0+.2,42,'#7d4a2e',.01) for s in (-1,1)];[box(b,x0-.34,x0+.34,0,.27,z0+s*.19-.02,z0+s*.19+.02,42,'#7d4a2e',.01) for s in (-1,1)];b.put(M('gai',lambda:boxm(.72,.40,.04,.01),42),(x0,.44,z0+.26),0,1.,(-.22,0),H('#7d4a2e'))
        q=R_(3)
        for i in range(13): b.put(M(('ls',i%3),lambda i=i:rockm(i%3),50),(x0-.24+.08*(i%7)+q.uniform(-.01,.01),.20+.05*(i//7),z0-.09+.13*(i//7)+q.uniform(-.03,.03)),q.uniform(0,6),q.uniform(.050,.068),tint=np.array(H('#8fdcd2'))*q.uniform(.7,1.2))
        for i in range(3): b.put(M('ping',lambda:cylm(0,0,0,32,[(.001,0),(.05,.0),(.075,.04),(.075,.09),(.035,.14),(.028,.17),(.036,.18),(.001,.18)],False),50),(x0+.56+.19*i,0,z0-.02+.05*(i%2)),0,1.05,tint=H('#e6ecea'));b.put(M('sai',lambda:sph(10,14),57),(x0+.56+.19*i,.20,z0-.02+.05*(i%2)),0,.034,tint=H('#b8322a'))
        lampm(b,2.0,.86,5.6,1.4);tabl(b,2.0,5.6,1.0,.6,.86,'#8a5a38');lantern(b,-.9,2.25,5.6,.8,HH);return b
    if mode==3: # 柱子上的炭笔印、板材、工作台
        tabl(b,2.3,5.6,1.5,.62,.86,'#8a5a38');box(b,2.0,2.5,.86,.98,5.5,5.68,42,'#b07a48',.03);shavings(b,60,4,lambda x,z:abs(x)>1.2 or z>5.6,(-3,3),(2.6,6.2))
        box(b,1.32,1.56,0,2.3,5.9,6.05,42,'#c79a68',.01);[box(b,1.35,1.35+(.16 if i==3 else .10),h,h+.016,5.892,5.899,57,'#17120f',.001) for i,h in enumerate((.72,1.08,1.42,1.76))]
        for i in range(5): b.put(M(('bd4',i%3),lambda i=i:boxm(.22,2.35+.12*(i%3),.05,.008),42),(-3.0+.2*i,1.18,6.3),0,1.,(.10,0),np.array(H('#a87448'))*r.uniform(.75,1.12))
        lantern(b,-1.55,2.1,5.3,.8,HH);return b
    TZ=4.35;box(b,-1.05,1.05,.70,.765,TZ-.42,TZ+.42,42,'#94603a',.014,ax=0);box(b,-.95,.95,.60,.69,TZ-.36,TZ-.32,42,'#6f4429',.008);[box(b,x-.045,x+.045,0,.70,z-.045,z+.045,42,'#6f4429',.010) for x in (-.92,.92) for z in (TZ-.33,TZ+.33)]
    if mode==2: # 早饭：两碗粥、那本卷了边的小册子
        for x in (-.72,.74): b.put(M('bwl',lambda:cylm(0,0,0,64,[(.05,0),(.055,.014),(.05,.02),(.10,.055),(.128,.115),(.130,.121),(.123,.119),(.10,.075),(.001,.05)],False),50),(x,.765,TZ-.08),tint=H('#d8d6c8'));b.put(M('zhou_',lambda:cylm(.112,.112,.004,40),57),(x,.765+.100,TZ-.08),tint=H('#efe6cf'))
        def cov():
            X_,Z_=np.meshgrid(np.linspace(-.17,.17,60),np.linspace(-.235,.235,60));Y=.055+.050*np.clip((X_-.05)/.12,0,1)**2.2+.012*np.clip((-Z_-.12)/.11,0,1)**2;return two(grid(X_,Y,Z_))
        b.put(M('shu',cov,57),(0,.765,TZ-.10),.12,1.,tint=H('#36586e'));[b.put(M(('ye',i),lambda i=i:two(grid(*[a_ for a_ in (lambda X_,Z_:(X_,.008+.011*i+(.05+.0*i)*np.clip((X_-.05)/.12,0,1)**2.2*i/4,Z_))(*np.meshgrid(np.linspace(-.165,.165,40),np.linspace(-.23,.23,12)))])),57),(0,.765,TZ-.10),.12,1.,tint=H('#d9c79a')) for i in range(4)]
        sign_h(b,'引气诀',-.055,.765+.0575,TZ-.09,.115,.33,'#1d1814','#e6d8b0',.12);lantern(b,-1.55,1.95,5.3,.95,HH,.008);lantern(b,1.75,2.05,5.0,.85,HH,.008);return b
    # 砂锅、鸡、碗
    b.put(M('pot2',lambda:cylm(0,0,0,72,[(.13,0),(.19,.02),(.225,.08),(.225,.145),(.245,.165),(.242,.182),(.215,.175),(.205,.13),(.001,.125)],False),50),(0,.765,TZ),tint=H('#6b3d28'));[b.put(M(('eh',s),lambda s=s:tube([(s*.21,.13,-.05),(s*.30,.14,-.04),(s*.30,.14,.04),(s*.21,.13,.05)],[.018]*2,(1,1,1),10,30),50),(0,.765,TZ),tint=H('#6b3d28')) for s in (-1,1)]
    b.put(M('soup',lambda:cylm(.21,.21,.004,48),50),(0,.765+.142,TZ),tint=H('#c98a2c'))
    def hen():
        A=sph(60,80);V=A[0].copy();y,z,x=V[:,1].copy(),V[:,2].copy(),V[:,0].copy();V[:,0]=x*.155*(1-.16*np.exp(-(x/.25)**2)*(y>0));V[:,1]=y*.105+.018*np.exp(-((np.abs(x)-.45)/.25)**2)*(y>0);V[:,2]=z*.125;V*=(1+.022*noise3(V*26,3,3))[:,None];return part(V,gridT(60,80,True),(1,1,1))
    b.put(M('hen',hen,50),(0,.945,TZ),.3,1.,tint=H('#d98f3e'));[b.put(M('wing',lambda:sph(24,30,.05,4,(.045,.04,.085)),50),(s*.135,.965,TZ-.02),s*.35,1.,tint=H('#d08336')) for s in (-1,1)]
    for i in range(9): a=i*.72;b.put(M('scal',lambda:cylm(.013,.013,.006,14),57),(.175*math.sin(a),.912,TZ+.175*math.cos(a)),a,1.,tint=H('#6f9a3c'))
    for x in (-.16,.30): b.put(M('sau',lambda:cylm(0,0,0,40,[(.04,0),(.045,.008),(.085,.022),(.088,.027),(.08,.026),(.001,.012)],False),50),(x,.765,TZ-.24),tint=H('#cfcab8'))
    def bw(x,z,leg):
        b.put(M('bwl',lambda:cylm(0,0,0,64,[(.05,0),(.055,.014),(.05,.02),(.10,.055),(.128,.115),(.130,.121),(.123,.119),(.10,.075),(.001,.05)],False),50),(x,.765,z),tint=H('#d8d6c8'));b.put(M('bwb',lambda:cylm(0,0,0,64,[(.1115,.072),(.1215,.094)],False),50),(x,.765,z),tint=H('#2f5f92'))
        b.put(M('ric',lambda:part(sph(40,60)[0]*(1+.03*noise3(sph(40,60)[0]*18,5,3))[:,None]*[.108,.052,.108],gridT(40,60,True),(1,1,1)),57),(x,.765+.112,z),tint=H('#efeadb'))
        for s in ((-1,1) if leg else ()): # 鸡腿：肉、骨头、骨节
            P=[(0,0,0),(s*.05,.015,-.01),(s*.13,.055,-.03),(s*.185,.095,-.045)];b.put(M(('leg',s),lambda P=P:tube(P,[.052,.070,.036,.017],(1,1,1),20,50),50),(x+s*.012,.765+.155,z-.03),tint=H('#cf7f30'));b.put(M(('legb',s),lambda P=P:ball_(P[0]),50),(x+s*.012,.765+.155,z-.03),tint=H('#cf7f30'));b.put(M(('bone',s),lambda s=s:tube([(s*.17,.085,-.042),(s*.235,.13,-.056)],[.011,.012],(1,1,1),12,12),57),(x+s*.012,.765+.155,z-.03),tint=H('#efe4cc'));[b.put(M('knk',lambda:sph(12,16),57),(x+s*(.012+.240)+d*.010,.765+.155+.135-s*d*.010,z-.087),0,.0165,tint=H('#efe4cc')) for d in (-1,1)]
    ball_=lambda p:sph(20,28,sc=(.052,.052,.052))
    bw(-.62,4.30,1);bw(.66,4.30,0)
    for x in (.80,): [b.put(M('chp',lambda:tube([(0,0,0),(.20,.0,.10)],[.0055,.0045],(1,1,1),8,8),42),(x,.772+.0*i,4.16+.03*i),.2*i,1.,tint=H('#7a3f22')) for i in range(2)]
    lantern(b,-1.55,1.95,5.3,.95,HH);lantern(b,1.75,2.05,5.0,.85,HH)
    return b
def hh(x,z): # 山坡：两边和后头往上抬，中间让出一条路
    x=np.asarray(x,float);z=np.asarray(z,float);side=np.clip((np.abs(x)-2.6)/9,0,1)**1.35;back=np.clip((z-12.5)/60,0,1);y=1.7*side*np.clip((z-2)/9,0,1)+27*back**1.12*(.40+.60*np.clip((np.abs(x)+6)/30,0,1))+.22*np.sin(x*.55+1.3)*np.sin(z*.42)*side
    return y*(1-np.clip(1-(np.abs(x)-1.9)/.7,0,1)*(z>12.3)*(z<26))
def hill_(b):
    X,Z=np.meshgrid(np.linspace(-100,100,340),np.r_[np.linspace(-6,26,200),np.linspace(26.5,130,160)]);b.put(M('hill',lambda:grid(X,hh(X,Z)-.015,Z),56),tint=(1.,1.,1.))
    z=np.linspace(-6,12.9,120)[:,None];u=np.linspace(-1,1,24)[None];w=2.35+.35*np.sin(z*1.3)+.15*np.sin(z*3.1);b.put(M('dao',lambda:grid(u*w,np.full((120,24),.012)-.02*np.abs(u)**6,z+0*u),40),tint=(.47,.46,.44))
def paif(): # 青云山：石牌坊、飞檐、云海仙山，天刚亮
    b=B();G=10.4;hill_(b);S_='#cdc4b0';D_='#a9a08c';r=R_(8)
    for i in range(3): box(b,-3.9+.28*i,3.9-.28*i,round(.15*i-.1,2),round(.15*i+.15,2),G-1.5+.3*i,G+1.5-.3*i,41,np.array(H('#bdb39c'))*r.uniform(.92,1.05),.02)
    B0=.45
    for x,h in ((-2.75,3.7),(-1.25,4.7),(1.25,4.7),(2.75,3.7)):
        y=B0
        while y<h: a=min(h,y+r.uniform(.8,1.2));box(b,x-.19,x+.19,round(y,2),round(a-.006,2),G-.19,G+.19,41,np.array(H(S_))*r.uniform(.86,1.06),.03);y=a
        box(b,x-.30,x+.30,B0,B0+.34,G-.62,G+.62,41,D_,.03)
        for s in (-1,1): b.put(M('drum',lambda:cylm(0,0,0,64,[(.001,-.085),(.17,-.085),(.18,-.11),(.255,-.105),(.275,-.08),(.275,.08),(.255,.105),(.18,.11),(.17,.085),(.001,.085)],False),41),(x,B0+.58,G+s*.42),math.pi/2,1.,(math.pi/2,0),H(S_)) # 抱鼓石
    for x0,x1,y in ((-1.25,1.25,3.35),(-1.25,1.25,4.25),(-2.95,-1.06,2.75),(1.06,2.95,2.75),(-2.95,-1.06,3.35),(1.06,2.95,3.35)): box(b,x0-.05,x1+.05,y,y+.27,G-.16,G+.16,41,S_,.025)
    box(b,-1.03,1.03,3.62,4.25,G-.09,G+.09,41,D_,.02);sign(b,'青云山',0,3.93,G-.125,1.72,.50,'#e9c25a','#23453f',border='#c9973c');box(b,-.95,.95,3.64,4.22,G-.118,G-.05,41,'#8f8672',.02)
    for s in (-1,1): box(b,*sorted((s*1.44,s*2.56)),3.02,3.35,G-.07,G+.07,41,D_,.02);[box(b,x-.07,x+.07,3.08,3.29,G-.09,G-.06,41,S_,.012) for x in (s*1.68,s*2.0,s*2.32)]
    def roof(x0,x1,y,rise=.62,dep=.95):
        for i,x in enumerate(np.linspace(x0+.15,x1-.15,int((x1-x0)/.34))): box(b,x-.085,x+.085,y-.20,y,G-.34,G+.34,41,S_ if i%2 else D_,.02)
        box(b,x0-.02,x1+.02,y,y+.10,G-.52,G+.52,41,S_,.02);f=lambda u:y+.12+rise*u**1.5
        for s in (-1,1): tiles(b,x0-.22,x1+.22,f,G+s*dep,G,'#56706c')
        t=y+.12+rise;b.put(M(('pr',x0,x1),lambda:tube([(x0-.42,.30,0),(x0-.05,.06,0),((x0+x1)/2,0,0),(x1+.05,.06,0),(x1+.42,.30,0)],[.08,.10,.10,.10,.08],(1,1,1),12,70),55),(0,t+.05,G),tint=H('#46605c'))
        for s in (-1,1):
            for e,xe in ((-1,x0),(1,x1)): b.put(M(('ph',s,e,round(x1-x0,2)),lambda s=s,e=e:tube([(0,rise+.05,0),(e*.12,rise*.30,s*dep*.55),(e*.24,.05,s*dep),(e*.42,.24,s*(dep+.34))],[.07,.065,.06,.03],(1,1,1),12,40),55),(xe+e*.12,y+.12,G),tint=H('#46605c'))
    roof(-1.62,1.62,4.98);[roof(*sorted((s*1.50,s*3.18)),3.90,.5,.8) for s in (-1,1)]
    q_=R_(21)
    for k in range(30): box(b,-1.75+.02*(k%3),1.75-.02*(k%2),round(.17*k-.5,2),round(.17*k+.17,2),round(12.6+.40*k,2),round(13.12+.40*k,2),41,np.array(H('#a9a493'))*q_.uniform(.8,1.12),.022) # 上山的石阶
    for k in range(0,30,5):
        for s in (-1,1): z=12.8+.40*k;y=.17*k+.17;box(b,*sorted((s*1.86,s*2.12)),round(y-.4,2),round(y+.55,2),round(z,2),round(z+.26,2),41,'#99947f',.03)
    for i,(x,z,s) in enumerate(((-4.9,9.2,1.05),(5.3,10.4,1.15),(-7.6,13.5,1.25),(7.9,14.2,1.2),(-3.9,16.8,1.1),(4.2,17.6,1.15),(-10.8,11.8,1.2),(11.2,11.5,1.15),(-6.6,19.5,1.3),(6.9,21.,1.3),(-12.5,20,1.4),(13.4,21,1.4))): pine(b,x,z,s,i,hh(x,z),1 if x<0 else -1)
    for i,(x,z,s) in enumerate(((-6.0,11.2,.62),(6.7,8.6,.60),(-9.2,16.5,.8),(9.8,17.5,.8),(3.1,20.5,.7))): maple(b,x,z,s,i,hh(x,z))
    for i in range(80): # 远处一层层的林子
        z=q_.uniform(24,95);x=q_.uniform(-1,1)*(z*.95+6)
        if abs(x)<3.2 and z<30: continue
        k=q_.uniform(1.1,1.7)*(1+z*.006);pine(b,x,z,k,i%6,hh(x,z)-.2,1 if i%2 else -1) if i%4 else maple(b,x,z,k,i%6,hh(x,z)-.2)
    for i in range(1500):
        x,z=q_.uniform(-13,13),q_.uniform(.5,19)
        if abs(x)<2.5+.35*math.sin(z*1.3) or (abs(x)<4.4 and abs(z-G)<1.7) or (abs(x)<2.2 and z>12): continue
        j=i%4;b.put(M(('tf',j,0),lambda j=j:tuftm(j),47),(x,hh(x,z)-.01,z),q_.uniform(0,6),q_.uniform(.6,1.35))
    for i in range(46): x=q_.uniform(1.9,8)*(1 if i%2 else -1);z=q_.uniform(2.,18);s=q_.uniform(.05,.42)**1.0*(1 if i%5 else 1.6);b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,hh(x,z)+s*.22,z),i,s,tint=H('#8b8876'))
    return b
def menk():
    b=B();b.put(M('mg',lambda:plane(-80,80,-30,120),40),tint=(.47,.465,.45));G=8.3;W='#6d4630';r=R_(4)
    box(b,-4.5,4.5,-.1,.16,G-1.15,G+.2,41,'#a59f8c',.03);box(b,-4.2,4.2,.16,.32,G-.75,G+.2,41,'#b1ab98',.03);[box(b,-1.5,1.5,-.1+.0,.16,G-1.6,G-1.15,41,'#a59f8c',.03)]
    box(b,-4.1,4.1,.3,3.5,G+2.6,G+2.8,43,'#8f7a5c');box(b,-4.1,4.1,.28,.32,G,G+2.8,42,'#5d4030')
    for x in (-4.0,-1.45,1.45,4.0): cyl(b,x,G-.42,.12,.32,3.32,42,'#5a3826');cyl(b,x,G-.42,.20,.30,.44,41,'#99927e',.17)
    box(b,-4.25,4.25,2.98,3.22,G-.50,G-.34,42,W,.02,ax=0);box(b,-4.3,4.3,3.24,3.36,G-.62,G+.1,42,'#5a3826',.02,ax=0)
    for s in (-1,1): # 一扇扇的铺板门，中间敞着
        x0,x1=sorted((s*1.45,s*4.0));planks(b,x0+.12,x1-.12,.34,1.35,G-.05,'#7c5036',.26,3+s);box(b,x0,x1,1.35,1.46,G-.12,G,42,'#5a3826',.012);lattice(b,x0+.18,x1-.18,1.52,2.86,G-.05,'#4a3022','#c9b48a',.22)
        for k in range(3): box(b,*sorted((s*(1.42-.035*k),s*(1.385-.035*k))),.36,2.95,round(G-.05+.30*k,2),round(G+.24+.30*k,2),42,np.array(H('#7c5036'))*(1+.1*k),.006)
    box(b,-1.45,1.45,2.86,2.98,G-.1,G+.02,42,'#5a3826',.012)
    coffin(b,-.05,G+.85,G+2.35,1.0,1.12,'#8f2018','#6f1812',base=.32);[box(b,x,x+.2,.32,2.4,G+2.42,G+2.5,42,np.array(H('#a87448'))*r.uniform(.8,1.15),.006) for x in np.arange(1.0,2.4,.23).round(2)]
    sign(b,'棺材铺',0,3.0,G-.80,1.9,.56,'#e9c25a','#1f1a18',border='#b98a38');box(b,-1.03,1.03,2.69,3.31,G-.795,G-.52,42,'#2a1c16',.02)
    f=lambda u:3.42+1.95*u**1.45;tiles(b,-4.9,4.9,f,G-1.25,G+1.4,'#5d6a6c');tiles(b,-4.9,4.9,f,G+4.1,G+1.4,'#5d6a6c')
    b.put(M('mrg',lambda:tube([(-5.2,5.85,0),(-4.5,5.50,0),(0,5.42,0),(4.5,5.50,0),(5.2,5.85,0)],[.15,.15,.15,.15,.15],(1,1,1),14,80),55),(0,0,G+1.4),tint=H('#4c585a'));[box(b,x-.045,x+.045,3.28,3.38,G-1.15,G+.2,42,'#6d4a36') for x in np.linspace(-4.5,4.5,30).round(2)]
    for s in (-1,1): lantern(b,s*1.62,2.05,G-.95,.80,3.3,.010)
    # 招工的木牌、立着的板材、半口没上漆的棺材
    b.put(M('zg',lambda:boxm(.50,1.02,.045,.012),42),(-2.62,1.92,G-.80),0,1.,(0,.02),H('#a97a4c'));sign(b,'招工',-2.62,1.92,G-.828,.40,.88,'#2a1812','#c9a878',vert=True,size=.62);cyl(b,-2.62,G-.80,.006,2.4,3.3,50,'#3a2a1c')
    q=B();coffin(q,0,-1.05,1.05,.92,.80,'#9a7048','#8a6340',mat=42)
    Rm=np.array([[0,0,1.],[0,1,0],[-1.,0,0]])
    for m,x,t in q.L: x=np.asarray(x,float);A=x.reshape(3,4) if x.size==12 else x;w=np.zeros((3,4));w[:,:3]=Rm@A[:,:3];w[:,3]=Rm@A[:,3]+[3.35,0,6.35];b.L.append((m,w.reshape(x.shape),t))
    for i in range(6): b.put(M(('bd3',i%3),lambda i=i:boxm(.22,2.5+.16*(i%3),.05,.008),42),(-4.75+.2*i,1.3,G-.98),0,1.,(.13,0),np.array(H('#8f6a48'))*r.uniform(.75,1.12))
    # 隔壁烧饼摊
    X=-6.7;[cyl(b,X+s*1.05,z,.045,0,2.35 if z<7 else 2.6,42,'#7a5a40') for s in (-1,1) for z in (6.4,7.9)]
    def awn(): 
        x=np.linspace(-1.35,1.35,120)[None];v=np.linspace(0,1,40)[:,None];m=two(grid(x+0*v,2.30+.42*v-.10*np.sin(v*math.pi)-.025*np.cos(x*6)**2*(1-v),0*x+v*2.0));C=np.ones((len(m[0]),4));k=((np.tile((x+0*v).reshape(-1),2)+1.35)/.27).astype(int)%2;C[:,:3]=np.where(k[:,None]==0,H('#b8402c'),H('#e6d9b8'));return m[0],m[1],C,m[3]
    b.put(M('awn',awn,57),(X,0,6.1));box(b,X-1.05,X+1.05,0,.80,6.75,7.45,42,'#8a5c3c',.014);box(b,X-1.12,X+1.12,.80,.86,6.68,7.52,42,'#a06c44',.014)
    for i in range(3): b.put(M('zl',lambda:cylm(0,0,0,48,[(.24,0),(.26,.02),(.26,.13),(.24,.15),(.001,.15)],False),57),(X-.55,.86+.15*i,7.1),i,1.,tint=np.array(H('#c79a5a'))*(1-.06*i))
    for i in range(9): b.put(M('sb',lambda:sph(16,24,sc=(1,.30,1)),57),(X+.12+.19*(i%4),.895+.045*(i//4),6.95+.17*(i//4)),i,.088,tint=np.array(H('#c98a42'))*r.uniform(.85,1.1))
    sign(b,'烧饼',X+.52,.44,6.742,.62,.40,'#7a2c1c','#e0c99a',size=.7)
    # 两边的院墙、树、远处的屋顶和青山
    yardwall(b,-22,-4.6,9.6,2.3,5,'#a59f90');yardwall(b,4.6,22,9.6,2.3,6,'#a59f90');maple(b,6.9,11.4,1.2,0);pine(b,-9.4,11.8,1.15,1);maple(b,-5.2,13.5,1.15,1);pine(b,10.8,13.6,1.25,2,flip=-1)
    for x,z,w,h in ((-13,19,4.5,3.4),(12.5,20,5,3.6),(-21,25,5,3.8)): box(b,x-w,x+w,0,h,z,z+5,43,'#a59f90');tiles(b,x-w-.5,x+w+.5,lambda u,h=h:h+2.*u**1.4,z-.8,z+2.5,'#5d6a6c')
    q_=R_(6)
    for i in range(260): x,z=q_.uniform(-9,9),q_.uniform(0,7);sz=q_.uniform(.01,.04)*(1 if i%14 else 2.4);b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,sz*.12,z),q_.uniform(0,6),sz,tint=np.array(H('#b0987a'))*q_.uniform(.7,1.1))
    tufts(b,120,3,lambda x,z:(abs(x)>4.6 and z>8.4) or (abs(x)>4.8 and z>5.8 and q_.random()<.3),12.,(4,9.4));shavings(b,60,3,lambda x,z:True,(1.6,4.8),(5.0,7.2))
    X_,Z_=np.meshgrid(np.linspace(-160,160,300),np.linspace(48,190,140));b.put(M('mh',lambda:grid(X_,(np.clip((Z_-48)/70,0,1)**1.2)*(17+9*np.sin(X_*.045+1)+6*np.sin(X_*.11+2)+3*np.sin(X_*.23+Z_*.05)),Z_),56),tint=(.9,1.,1.))
    return b
R3.SC.update(WUZ=lambda:fan(1),FAD=lambda:fan(2),LIA=lambda:fan(3),YUH=lambda:yuan(1),YUD=lambda:yuan(2),YUQ=lambda:yuan(3),MEN=menk,PUZ=puzi,YUA=yuan,FAN=fan,PAI=paif)
F_=R3.FIRE
R3.LITS.update(
 MEN=E((-.62,.60,-.52),(4.4,3.75,2.85),'#3a77b0','#78aed3','#cfe0e2','#fff1d4','#d8e2e0',fogd=.0040,expo=.96,sk=.92,cl=1.),
 PUZ=E((-.20,.50,.82),(.55,.75,1.15),'#101d3c','#22385f','#4a6a96','#a8c4ea','#2c4468',fogd=.004,star=1.,expo=1.30,sk=.55,cl=.4,lamps=[F_(-2.35,2.0,3.6,2.6,.2),F_(2.3,2.1,3.3,2.2,.2),F_(2.72,1.05,4.6,.5,.04),(-.5,2.9,-.5,5.6,4.1,2.8,.6)]),
 YUA=E((-.62,.62,-.40),(.50,.72,1.22),'#0c1a3c','#1f3a6c','#4c70a4','#c4d6ee','#4a6488',fogd=.006,star=1.,expo=1.08,sk=.60,cl=.5,lamps=[F_(3.35,1.8,4.75,3.6,.16),(1.2,1.02,5.25,.10,1.25,.72,.2),(2.6,1.02,5.25,.06,.8,.45,.2),(1.9,1.06,6.05,.2,3.0,1.7,.3)]),
 FAN=E((0,1,0),(0,0,0),'#6a5a50','#6a5a50','#7a6858','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.22,sk=.62,lamps=[F_(-1.55,1.95,5.1,2.6,.2),F_(1.75,2.05,4.8,2.3,.2),(.2,2.75,.6,8.2,6.1,4.2,.6)]),
 PAI=E((-.62,.42,-.42),(4.9,3.45,2.05),'#4a80b8','#9dbdd8','#f2dcc0','#ffd79c','#ddd8cc',fogd=.0120,expo=1.0,sk=.86,gk=1.0,cl=.8))

_w=lambda x,y,z,k,r=.35:(x,y,z,1.02*k,.98*k,.90*k,r)
R3.LITS.update(
 WUZ=E((0,1,0),(0,0,0),'#6a5a50','#6a5a50','#7a6858','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.20,sk=.60,lamps=[F_(-.9,2.2,5.3,2.6,.2),F_(2.0,1.08,5.4,.6,.04),(.95,.50,3.75,.05,.20,.18,.12),(.2,2.75,.6,7.4,5.6,4.0,.6)]),
 FAD=E((0,1,0),(0,0,0),'#8a8a86','#8a8a86','#9a948a','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.22,sk=.95,lamps=[_w(-.4,2.0,6.1,4.2),_w(.4,2.0,6.1,4.2),(-1.6,2.8,.6,8.6,7.6,6.2,.7)]),
 LIA=E((0,1,0),(0,0,0),'#8a8a86','#8a8a86','#9a948a','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.22,sk=.95,lamps=[_w(-.4,2.0,6.0,4.0),_w(.4,2.0,6.0,4.0),(-1.8,2.8,.6,8.8,7.4,5.8,.7)]),
 YUH=E((-.72,.24,-.45),(1.5,.80,.50),'#2f3f74','#7a6f9c','#e29a72','#ffb070','#a88a98',fogd=.006,star=.3,expo=1.18,sk=.60,gk=.9,cl=.9,lamps=[F_(3.35,1.8,4.75,2.6,.16),F_(.35,.35,4.15,2.6,.18),F_(-.55,.95,4.2,.5,.05)]),
 YUD=E((-.62,.62,-.45),(4.1,3.6,2.85),'#3a77b0','#78aed3','#cfe0e2','#fff1d4','#d8e2e0',fogd=.004,expo=.96,sk=.92,cl=1.))
R3.LITS.update(PAD=E((-.62,.42,-.42),(1.25,1.05,1.0),'#3d5c8c','#8f9fc0','#e8bfa8','#ffc49a','#c2c4d0',fogd=.0135,expo=1.06,sk=.80,gk=.8,cl=.8))
R3.LITS['YUQ']=R3.LITS['YUA']
