# 场景1：整座城被淹。python3 cheng.py 宽 高 采样
import sys,os,time,json
_B=sys.argv[:];sys.argv=['x']
import zc;from zc import *
import pian,kuai
from pian import che,mats2,body
sys.argv=_B
Q=np.random.default_rng
def waves(x,z,t=0.):
    y=0;q=Q(3)
    for lam,am,n in((46,.95,4),(23,.58,5),(11,.27,6),(5.2,.11,7),(2.4,.040,7)):
        for i in range(n):
            a=.55+q.normal(0,.75);k=2*PI/(lam*(.8+.4*q.random()));p=(x*np.cos(a)+z*np.sin(a))*k-np.sqrt(9.8*k)*t+q.random()*6.28;y=y+am/np.sqrt(n)*1.5*(np.exp(np.sin(p)-1)*1.72-.8)
    return y
BLD=[]   # (x,z,w,d) 水面以上露着的
def tileinst(s,buf,M):
    for a,ms in buf.items():
        for m in ms:s.buf.setdefault(a,[]).append(m.tf(s.M@M))
def rooftop(g,w,d,y,seed,kind=0):
    q=Q(seed);g.b('水泥',w,.25,d,0,y+.0,0,c=(1.15,1.12,1.05),bv=.02)
    for e in(-1,1):g.b('水泥',w+.3,1.0,.3,0,y+.45,e*d/2,c=(1.3,1.27,1.2),bv=.04);g.b('水泥',.3,1.0,d+.3,e*w/2,y+.45,0,c=(1.3,1.27,1.2),bv=.04)
    hx=q.uniform(-.25,.25)*w;g.b('净墙2',4.6,3.0,3.8,hx,y+1.5,-d*.2,bv=.05);g.b('水泥',5.2,.25,4.4,hx,y+3.1,-d*.2,bv=.04);g.b('干漆',1.1,2.1,.08,hx+.6,y+1.1,-d*.2+1.93,c='#3f6a55')
    for i in range(3 if w>15 else 1):
        x=(-.38+i*.34)*w;z=d*(.12+.15*q.random())
        if abs(x-hx)<3.5 and z<0:continue
        if q.random()<.55:g.l('铁',[(0,.5),(1.05,.5),(1.08,.6),(1.08,2.2),(.9,2.5),(.2,2.65),(0,2.65)],x,y,z,c='#b9bfc2',seg=28);[g.b('旧铁',.09,.55,.09,x+a*.75,y+.25,z+b*.75) for a in(-1,1) for b in(-1,1)]
        else:g.b('干漆',2.6,1.5,1.7,x,y+.95,z,c='#c9ccc8',bv=.05);[g.c('黑胶',.55,.08,x+e*.62,y+1.74,z) for e in(-1,1)]
    for i in range(int(w/3.2)):
        if q.random()<.5:g.b('黑玻璃',1.7,.05,1.0,-w/2+2+i*3.1,y+.85,d*.33,rx=.5);g.c('铁',.18,1.8,-w/2+2+i*3.1,y+1.35,d*.33-.52,rz=PI/2,c='#dfe3e6')
    for i in range(3):g.t('铁',[(q.uniform(-.4,.4)*w,y,q.uniform(-.4,.4)*d)]*1+[(q.uniform(-.4,.4)*w,y+3.4,0)] if 0 else [(-w*.3+i*.8,y,-d*.35),(-w*.3+i*.8,y+2.8+i*.4,-d*.35)],.035)
CB={}
def block(kind,w,d,h,seed):
    """一栋楼，楼顶在 0，往下 h 米"""
    k=(kind,w,d,h,seed)
    if k in CB:return CB[k]
    s=Scn(near=0);q=Q(seed);wall=['净墙1','净墙2','净墙3'][seed%3];fh=3.3;nf=int(h/fh)
    if kind=='glass':
        c=['#4f7486','#3f5f74','#5a7f86'][seed%3];s.b('楼玻',w,h,d,0,-h/2,0,c=c,bv=.08)
        for e in(-1,1):
            n=int(w/2);[s.b('塑',.16,h,.2,-w/2+i*w/n,-h/2,e*d/2,c='#b9bec0',bv=.02) for i in range(n+1)];n=int(d/2);[s.b('塑',.2,h,.16,e*w/2,-h/2,-d/2+i*d/n,c='#b9bec0',bv=.02) for i in range(n+1)]
            for i in range(nf):s.b('塑',w+.12,.5,.14,0,-i*fh-.25,e*d/2,c='#9aa0a3',bv=.02);s.b('塑',.14,.5,d+.12,e*w/2,-i*fh-.25,0,c='#9aa0a3',bv=.02)
    else:
        s.b(wall,w,h,d,0,-h/2,0,bv=.06)
        for e in(-1,1):
            for ax,L_,D_ in((0,w,d),(1,d,w)):
                n=max(2,int(L_/3.4));f=s.at(0,0,0,0,(0 if e>0 else PI) if ax==0 else e*PI/2)
                for i in range(nf):
                    y=-i*fh-1.75
                    for j in range(n):
                        x=-L_/2+(j+.5)*L_/n;lit=q.random()<.06
                        f.b('窗亮' if lit else '黑玻璃',1.7,1.45,.06,x,y,D_/2+.02);f.b('塑',1.9,.10,.14,x,y-.78,D_/2+.05,c='#d8d6cc',bv=.02);f.b('塑',.07,1.45,.10,x,y,D_/2+.05,c='#d8d6cc',bv=.01)
                        if kind=='home' and ax==0 and j%2==0:f.b('水泥',2.7,.14,1.2,x,y-.95,D_/2+.6,c=(1.2,1.18,1.12),bv=.02);f.b(wall,2.7,.95,.10,x,y-.45,D_/2+1.18,bv=.02);[f.b(wall,.10,.95,1.2,x+a*1.32,y-.45,D_/2+.6,bv=.02) for a in(-1,1)]
                        elif q.random()<.35:f.b('塑',.85,.6,.34,x+1.35 if n<5 else x,y-1.15,D_/2+.22,c='#cfd0ca',bv=.03)
                    if kind=='hotel':f.b('塑',L_,.55,.10,0,-i*fh-.28,D_/2+.04,c='#e8e2d2',bv=.02)
    rooftop(s,w,d,0,seed);CB[k]=s.buf;return s.buf
def wa(s,x,y,z,w,d,h,ry,seed):
    q=Q(seed);g=s.at(x,y,z,0,ry);n=int(w/.45);c=[(1.0,.42,.30),(.85,.38,.28),(1.1,.55,.38)][seed%3]
    for e in(-1,1):
        L_=np.hypot(d,h);[g.b('哑',.36,.10,L_,-w/2+(i+.5)*w/n,h/2,e*d/2,rx=e*np.arctan2(h,d),c=tuple(np.array(c)*.42*(.75+.5*q.random())),bv=.03) for i in range(n)]
    g.b('水泥',w,.25,.35,0,h+.05,0)
def bus(s,M,c='#d8a020'):
    g=s.at();g.M=g.M@M;k=Clay();cc=(*hexc(c),1);k.bx((0,1.65,0),(1.25,1.35,5.4),.18,col=cc);m=k.mesh((-1.4,.2,-5.6),(1.4,3.1,5.6),.05);g.add('新漆',m);g.b('黑玻璃',2.54,.95,9.6,0,2.1,-.2,bv=.05);[g.b('新漆',2.57,1.0,.12,0,2.1,-4.6+i*1.55,c=c) for i in range(7)];g.b('黑玻璃',2.1,1.3,.1,0,1.95,5.39);g.b('塑',1.6,.25,1.8,0,3.1,-1,c='#dcdcd4',bv=.06);g.b('塑',1.6,.25,1.4,0,3.1,2.4,c='#dcdcd4',bv=.06);g.b('塑',2.56,.3,10.2,0,1.0,0,c='#f0ece0')
    [g.l('黑胶',[(.2,-.16),(.46,-.16),(.5,0),(.46,.16),(.2,.16)],e*1.1,.5,z,rz=PI/2,seg=24) for e in(-1,1) for z in(-3.3,3.5)]
def cont(s,M,c):
    g=s.at();g.M=g.M@M;g.b('干漆',2.44,2.6,6.06,0,0,0,c=c,bv=.03);[g.b('干漆',2.52,2.3,.14,0,0,-2.8+i*.4,c=c,bv=.03) for i in range(15)]
def fl_(x,z,yaw,dip,roll=0,pit=0):
    e=1.2;y=float(waves(x,z));nx=float(waves(x+e,z)-waves(x-e,z))/(2*e);nz_=float(waves(x,z+e)-waves(x,z-e))/(2*e);return T(x,y-dip,z)@R('z',nx*1.0+roll)@R('x',-nz_+pit)@R('y',yaw)
TWX,TWZ=9.,-34.
def tianqiong(s):
    """天穹大厦：玻璃塔身往上收，金色竖线，45 层亮着，楼顶停机坪"""
    H=66;D0=30;w=lambda y:12.5-2.8*np.clip((y-14)/52,0,1)**1.6;g=s.at(TWX,0,TWZ,0,.32);ys=np.arange(-30,H+.1,4.);
    for i in range(len(ys)-1):
        a,b=w(ys[i]),w(ys[i+1]);lit=abs(ys[i]-18)<.1;V=[];N_=[]
        for r_,y in((a,ys[i]+.55),(b,ys[i+1])):
            for c in range(16):
                t=(c+.5)*2*PI/16;m=1/max(abs(np.cos(t)),abs(np.sin(t)))*.94;V.append([r_*m*np.cos(t),y,r_*m*np.sin(t)])
        for c in range(16):
            j=(c+1)%16;p=np.array([V[c],V[j],V[16+j],V[16+c]]);n=nz(np.cross(p[2]-p[0],p[1]-p[0]));n=n if n@(p.mean(0)*np.array([1,0,1]))>0 else -n;g.add('命脉层' if lit else '塔玻',Mesh(p,[n]*4,[[0,0],[1,0],[1,1],[0,1]],[[0,1,2],[0,2,3]]))
            g.t('塔金',[p[0]*[1.004,1,1.004],p[3]*[1.004,1,1.004]],.17 if c%2 else .10,seg=6)
            g.add('塔框',tube(np.array([p[0]-[0,.28,0],p[1]-[0,.28,0]]),.30,6))
        k=np.linspace(0,2*PI,17)
    top=w(H);g.b('水泥',top*1.8,.5,top*1.8,0,H+.1,0,bv=.1);g.b('塔框',top*1.95,2.2,.4,0,H+1,top*.96);[g.b('塔框',top*1.95,2.2,.4,0,H+1,-top*.96)];[g.b('塔框',.4,2.2,top*1.95,e*top*.96,H+1,0) for e in(-1,1)]
    g.c('水泥',5.2,.6,1.5,H+2.6,1.5,c='#8f9698');g.c('干漆',4.7,.04,1.5,H+2.94,1.5,c='#2f7a5a');[g.b('线',.7,.03,3.6,1.5+e*1.1,H+2.98,1.5,c='#f4f0e0') for e in(-1,1)];g.b('线',2.2,.03,.7,1.5,H+2.98,1.5,c='#f4f0e0');g.t('铁',[(-6,H,-6),(-6,H+15,-6)],.22);g.t('铁',[(-6,H+15,-6),(-6,H+20,-6)],.08);g.add('红灯',lathe([(0,-.4),(.4,0),(0,.4)],12),None,T(-6,H+20,-6))
    for i,ch in enumerate('天穹大厦'):g.pic('字'+ch,5.6,5.6,0,H-7-i*6.3,w(H-7-i*6.3)*.945+.45,n=2,rx=-.03)
def deck(s,x0,z0,x1,z1,n=8):
    """老高架，桥面刚刚没进水里"""
    for i in range(n):
        a=np.array([x0,z0])+(np.array([x1,z1])-[x0,z0])*(i+.5)/n;L_=np.hypot(x1-x0,z1-z0)/n;s.at(a[0],-2.6-.15*i,a[1],0,np.arctan2(x1-x0,z1-z0)).b('沥青',17,1.2,L_,0,0,0);g=s.at(a[0],-2.6-.15*i,a[1],0,np.arctan2(x1-x0,z1-z0));[g.b('水泥',.4,1.2,L_,e*8.4,.9,0,c=(1.4,1.4,1.3)) for e in(-1,1)];[g.b('线',.25,.05,3,e*4,.64,o) for e in(-1,0,1) for o in(-3,3)];g.b('水泥',2,40,2,0,-20,0)
RF=[]
def scene(roofs_only=0):
    lay=[ # x z 宽 深 露出多高 种类 种子 转向
     (-34,8,24,13,7.5,'home',1,.12),(-62,-8,20,18,15,'glass',2,-.1),(38,6,26,14,4.6,'hotel',3,-.18),(66,-14,18,18,22,'glass',4,.2),(-20,-62,22,14,12,'home',5,.05),(-52,-58,26,15,8,'hotel',6,.3),(44,-52,22,20,28,'glass',7,-.12),(84,-62,24,14,13,'home',8,.1),(-92,-46,22,20,24,'glass',9,.1),(-6,28,17,11,1.6,'home',10,-.25),(58,34,20,12,2.2,'home',11,.22),(-60,34,18,12,1.2,'hotel',12,.1),(14,-98,30,15,16,'home',13,0),(-44,-104,22,20,30,'glass',14,.2),(72,-112,24,20,34,'glass',15,-.1),(-104,-104,28,15,18,'home',16,.1),(118,-96,26,16,20,'hotel',17,.2),(-86,8,20,12,5.,'home',18,.25),(100,8,22,13,6.,'hotel',19,-.2),(28,-150,24,20,36,'glass',20,0),(-14,-150,28,15,20,'home',21,.1),(112,-150,24,20,40,'glass',22,.2),(-80,-150,26,18,30,'glass',23,-.1)]
    RF[:]=[[x,h+.13,z,w,d,n] for (x,z,w,d,h,k,sd,ry),n in zip(lay,(13,0,12,0,6,0,0,0,0,11,9,8))if n]
    lay=[(x,z,w,d,h if h<9 else 6+(h-6)*.55,k,sd,ry) for x,z,w,d,h,k,sd,ry in lay]
    RF[:]=[[x,(h if h<9 else 6+(h-6)*.55)+0,z,w,d,n] for x,h,z,w,d,n in RF]
    if roofs_only:return lay
    s=Scn(near=0)
    for i,ch in enumerate('天穹大厦'):im=Image.new('RGB',(400,400),'#16303c');d=ImageDraw.Draw(im);d.text((200,192),ch,'#ffe9b0',font=F(350),anchor='mm');sign_('字'+ch,im,5.6,e=(1.3,1.1,.75))
    im=Image.new('RGB',(1500,300),'#a8241c');d=ImageDraw.Draw(im);d.text((750,145),'海景大酒店','#fff2c8',font=F(235),anchor='mm');sign_('海景',im,17,e=(.5,.45,.35))
    im=Image.new('RGB',(1200,560),'#e8c23a');d=ImageDraw.Draw(im);d.text((600,200),'海景新城','#1c2a3a',font=F(210),anchor='mm');d.text((600,420),'推窗见海 首付八万','#a8241c',font=F(110),anchor='mm');sign_('楼盘',im,14)
    plates();mat('塔玻',c='#2f6478',ro=.10,f0=.30,me=.35,coat=.4,fl=16);mat('塔金',c='#e2b86a',ro=.28,me=.8,fl=16);mat('塔框',c='#cfd6d8',ro=.4,fl=16);mat('命脉层',c='#60ffb0',ro=.3,e=(.7,5.2,2.6));mat('海面',c='#ffffff',f0=.045,fl=33);mat('远海',c='#2b5a58',ro=.35,f0=.05,fl=16);mat('白沫',c='#f2f6f4',ro=.8,fl=16)
    for x,z,w,d,h,k,sd,ry in lay:
        tileinst(s,block(k,w,d,h+20,sd),T(x,h,z)@R('y',ry));BLD.append((x,z,w,d,ry))
    g=s.at(38,4.6,6,0,-.18);g.pic('海景',17,3.4,0,3.4,6.6,n=2);[g.t('旧铁',[(a,0,6.5),(a,5,6.5)],.12) for a in(-7.5,0,7.5)];g=s.at(-34,7.5,8,0,.12);g.pic('楼盘',14,6.5,-2,4.6,6.4,n=2);[g.t('旧铁',[(a-2,0,6.3),(a-2,7.6,6.3)],.14) for a in(-6,0,6)];BLD.append((TWX,TWZ,25,25,.32));tianqiong(s)
    # 水底下：街、矮楼的红瓦顶、老高架
    s.add('沥青',quad((-260,-34,120),(520,0,0),(0,0,-420),1,(520,420)));q=Q(8);deck(s,-118,52,96,18,16)
    for i in range(70):
        x,z=q.uniform(-130,130),q.uniform(-150,58);h=q.uniform(-13,-2.2)
        if any(abs(x-a)<c/2+9 and abs(z-b)<e/2+9 for a,b,c,e,_ in BLD):continue
        w,d=q.uniform(9,15),q.uniform(8,11);ry=q.normal(0,.2);s.at(x,h-12,z,0,ry).b('净墙%d'%(1+i%3),w,24,d,0,0,0);wa(s,x,h,z,w+.6,d/2+.5,1.9,ry,i)
    # 漂的东西
    CARS=['#eceae4','#9c2422','#2d62a8','#d8a83a','#1e2024','#9aa1a6','#3c5550'];pts=[(-14,46,.6),(-23,38,2.1),(2,49,1.2),(21,34,2.8),(12,41,.2),(30,44,1.8),(-44,24,.9),(-31,30,2.6),(75,22,.7),(47,20,2.2),(-8,12,.4),(20,14,1.5),(-72,22,2.),(24,-8,.8),(-10,-12,2.4),(-40,-20,.3),(46,-22,1.1),(64,8,2.9),(-20,56,1.),(40,54,.3),(10,60,2.2)]
    for i,(x,z,a) in enumerate(pts):
        M=fl_(x,z,a,1.02,q.normal(0,.16),q.normal(0,.16));t=Scn(M,0);t.buf=s.buf;che(t,0,0,0,CARS[i%7],[0,2,0,1][i%4],y=0,seed=i,load=0)
    for x,z,a,c,rr in((7,24,1.15,'#d8a020',.10),(-50,16,-.5,'#2f7a5a',-.12),(33,26,2.0,'#c8402f',.35)):bus(s,fl_(x,z,a,1.55,rr,.08),c)
    for i,(x,z,a) in enumerate(((-3,38,.5),(3,42,1.4),(52,16,.3),(-26,44,2.),(70,30,.9),(-66,18,1.2),(26,52,.2),(-38,48,.7),(84,20,.4))):cont(s,fl_(x,z,a,.35,q.normal(0,.3),q.normal(0,.15)),['#b8432f','#2f6a9a','#d89a2a','#3f7a5a','#8a8f92'][i%5])
    for i in range(70):x,z=q.uniform(-70,70),q.uniform(-10,60);s.at().add('木',box(q.uniform(2,5),.18,.5,.02,1),['#b08a5a','#8a6a48','#c8b08a'][i%3],fl_(x,z,q.random()*6,-.02))
    # 橡皮艇和船
    for x,z,a,c in((-17,22,.6,'#e8622a'),(16,30,2.4,'#e8622a')):
        M=fl_(x,z,a,-.15);t=Scn(M,0);t.buf=s.buf;b=np.linspace(0,2*PI,50);t.t('塑',np.stack([1.0*np.sign(np.cos(b))*np.abs(np.cos(b))**.6,.15+0*b+.25*np.clip(np.sin(b)-.6,0,1),2.1*np.sin(b)],-1),.30,c=c,seg=14);t.b('黑胶',1.8,.08,3.6,0,.02,0)
    s.flush()
    # 海面
    nu,nv=900,780;a,b=np.meshgrid(np.linspace(-150,150,nu)*1.,np.linspace(-190,72,nv),indexing='ij');y=waves(a,b);L.grime(C.c_float(.7));put(sheet(np.stack([a,y,b],-1)),'海面')
    for x0,z0,w_,d_ in((-1500,-190,3000,1500),(-1500,72,1350,262),(150,72,1350,262)):put(quad((x0,-.4,z0),(w_,0,0),(0,0,-d_)),'远海')
    import tie;h_,w_=700,2400;yy_=np.linspace(0,1,h_)[:,None];f1=tie.fbm(h_,w_,900,31,7,.55);f2=tie.fbm(h_,w_,260,32,6,.6);cl=np.clip((f1*.7+f2*.45-.42)*2.6,0,1);hor=np.exp(-((yy_-.10)/.13)**2);c0=np.array([.60,.68,.76])*(1-yy_[...,None])+np.array([.30,.40,.52])*yy_[...,None];c0=c0+hor[...,None]*np.array([.36,.20,.02]);dk=np.array([.17,.20,.25])+.30*(f2[...,None]-.4)+hor[...,None]*np.array([.42,.24,.08]);im_=np.clip(c0*(1-cl[...,None])+dk*cl[...,None],0,1);tex('云天',im_.astype(np.float32),np.full((h_,w_),.9,np.float32),np.zeros((h_,w_),np.float32),0,2600,760,0);mat('云天','云天',ro=1,e=(.95,.95,.95),fl=20);put(quad((-1300,-6,-1150),(2600,0,0),(0,760,0),1,(2600,760)),'云天')
    # 浪尖和楼边的白沫
    n=2600000;px,pz=q.uniform(-120,120,n),68-250*q.random(n)**1.7;yy=waves(px,pz);md=np.full(n,99.)
    for x,z,w,d,ry in BLD:
        c_,s_=np.cos(ry),np.sin(ry);u=(px-x)*c_-(pz-z)*s_;v=(px-x)*s_+(pz-z)*c_;dx,dz=np.maximum(np.abs(u)-w/2,0),np.maximum(np.abs(v)-d/2,0);ins=(np.abs(u)<w/2)&(np.abs(v)<d/2);md=np.minimum(md,np.where(ins,99,np.hypot(dx,dz)))
    nn=lambda x,z,f,sd:np.sin(x*f+sd+1.7*np.sin(z*f*.7+sd*2))*np.sin(z*f*1.1-sd+1.5*np.sin(x*f*.6+sd));web=1-np.abs(nn(px,pz,.55,1)+.6*nn(px,pz,1.25,2)+.35*nn(px,pz,2.9,3));crest=np.clip((yy-1.25)/1.2,0,1);pr=crest**1.3*(.15+.85*(web>.66))+np.exp(-md/.55)*.95+np.exp(-md/3.2)*.6*(web>.74)+.45*(web>.945)
    k=q.random(n)<pr*.8;px,pz,yy=px[k],pz[k],yy[k];m=len(px);sz=.035+.115*q.random(m)**2.5;an=q.random(m)*6.28;ca,sa=np.cos(an)*sz,np.sin(an)*sz;g_=.05;lift=.03+.05*q.random(m)
    V=np.stack([np.stack([px+i*ca-j*sa,waves(px+i*ca-j*sa,pz+i*sa+j*ca)+lift,pz+i*sa+j*ca],-1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],1);t_=(np.arange(m)[:,None]*4+np.array([0,2,1,0,3,2])).reshape(-1,3);put(Mesh(V.reshape(-1,3),np.tile([[0,1,0.]],(4*m,1)),np.zeros((4*m,2)),t_),'白沫');print('白沫',m)
    # 楼角溅起来的浪花
    s=Scn(near=0)
    for i,(x,z,w,d,ry) in enumerate(BLD):
        if z<-70:continue
        c_,s_=np.cos(ry),np.sin(ry)
        for j in range(3):u,v=(-w/2-.3,q.uniform(-.5,.5)*d) if j else (q.uniform(-.5,.5)*w,d/2+.3);X_,Z_=x+u*c_+v*s_,z-u*s_+v*c_;spray(s,(X_,float(waves(X_,Z_)),Z_),(-1.6*(j>0),6.5+3*q.random(),1.4*(j==0)),3400,100+i*3+j,.30,1.2,.038,-1)
    s.flush()
SC=(0,0,(5.,17.5,-10.),165.,.245,-.10,33.5,.55,1.5)
if __name__=='__main__':
    W,H,spp=map(int,sys.argv[1:4]);t0=time.time();RN.BELT=0
    if W==0:scene(1);f=open('../zc2/film.js').read();open('../zc2/film.js','w').write(f.replace('__ROOF__',json.dumps(RF)));sys.exit()
    start();basemats();mats2();scene();print('搭好 %.0f'%(time.time()-t0),flush=True)
    f_=1.1;sky((.50*f_,.47*f_,.42*f_),(.42*f_,.55*f_,.74*f_),0.);D=sun([-.70,.46,-.38],(1.,.66,.36),17500.) if 0 else None
    D=nz([-.62,.50,.28]);cc=D*900;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(cc,u*16,-v*16 if np.cross(u,v)@D>0 else v*16,(1.,.70,.42),11000.);L.gob(C.c_float(0.),fp(f32(D)));L.murk(C.c_float(.115),fp(f32([.070,.175,.150])))
    ready(SC,W,H,1.0);RN.KEEP=None;ren(0,near=0);L.neeall(1);print(L.build(),'三角形 %.0f秒'%(time.time()-t0),flush=True);e,t,fv,ap,fd,ex=cam(SC);x=kuai.ai(shoot(e,t,fv,W,H,spp,ap,fd,seed=3,mb=5));kuai.cun(9000,x,ex);os.replace(f'{HERE}/zhen/9000.jpg',f'{HERE}/../zc2/cheng.jpg');print('好了 %.0f秒'%(time.time()-t0))
