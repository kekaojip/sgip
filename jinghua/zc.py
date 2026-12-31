# 《涨潮纪元》第1集样图：A 高架  B 泵房  P 手机
#   python3 zc.py A 960 540 12
import sys,os,inspect
import tie,ren as RN,jie,lou,wu,guang
_A=sys.argv[:];sys.argv=_A[:1]
import pai
from xian import *
from kuai import ready,cam,crisp
from PIL import Image,ImageDraw
sys.argv=_A
G0=jie.Y                     # 地面 -6.44，桥面 0
def sign_(name,img,wm,ro=.7,**k):
    c=np.asarray(img.convert('RGB'),np.float32)[::-1]/255;h,w=c.shape[:2];tex(name,c,np.full((h,w),ro),np.zeros((h,w)),0,wm,wm*h/w,0);mat(name,name,**k);return name
def F(sz,k='sans'):return tie.font(int(sz),k)
def basemats():
    mat('石砖','石砖',bump=1.6);mat('瓦','灰墙',ro=.9,bump=2.);mat('污',c='#1d1a17',ro=.35);mat('车漆',ro=.32,coat=.7);mat('干漆',ro=.55,coat=.15);mat('板','铁漆',ro=.7);jie.outmats()
    for n in('包子铺','小炒','面包房','文具'):mat(n,n)
    mat('尾灯',c='#ff2a14',ro=.3,e=(13.,.6,.2));mat('路灯影',c='#ffb060',e=(2.6,1.45,.5));mat('红灯影',c='#ff3020',e=(2.4,.22,.12));mat('白灯',c='#ffffff',ro=.3,e=(5.,4.6,3.8));mat('红灯',c='#ff2010',ro=.3,e=(22.,.9,.4));mat('绿灯',c='#40ff70',ro=.3,e=(.5,4.,1.));mat('管灯',c='#ffffff',e=(7.,8.4,8.));mat('沫',c='#eef4f4',ro=.5)
    mat('水面',c='#86aaa2',f0=.13,fl=1);mat('湿',c='#ffffff',ro=.16,f0=.05);mat('楼玻',c='#51707f',ro=.07,f0=.35,me=.25);mat('沥青','水泥',c='#85868b',ro=1.);mat('净墙1','灰墙',c='#e6d8c0');mat('净墙2','灰墙',c='#cfd8dc');mat('净墙3','灰墙',c='#e0c2a4');mat('线',c='#d9d6c8',ro=.8)
# ---------- 车
_src=inspect.getsource(jie.car).replace("du=np.clip(du,0,.75)[:,None]","du=np.clip(du,0,.75)[:,None]*.30").replace("if q.random()<.8:","if 0:").replace("Lc/2+.1,1.8,Wc/2+.1),.020)","Lc/2+.1,1.8,Wc/2+.1),RES)").replace('def car(','def car_(');jie.RES=.024;exec(_src,jie.__dict__)
CC={}
def che(s,x,z,ry,c,k=0,tall=1.,y=0,tail=1,door=0,load=0,seed=0):
    key=(c,k)
    if key not in CC:
        t=Scn(near=0);jie.car_(t,0,0,0,c,k=k,y=0);CC[key]={a:join(b) for a,b in t.buf.items()}
    g=s.at(x,y,z,0,ry);h=g.at();h.M=g.M@Sc(1,tall,1)
    for a,m in CC[key].items():h.add(a,m)
    L_,W=(4.4,1.72) if k==0 else (3.9,1.6);q=np.random.default_rng(seed)
    for e in(-1,1):
        h.b('尾灯' if tail else '塑',.03,.15,.34,-L_/2-.005,.76,e*(W/2-.26),c=None if tail else '#a02018',bv=.01);h.b('白灯' if tail==2 else '塑',.03,.12,.30,L_/2-.0,.70,e*(W/2-.28),c=None if tail==2 else '#e8e6da',bv=.01)
    g.pic('车牌%d'%(seed%3),.44,.14,-L_/2-.075,.50*tall,0,ry=-PI/2,n=3)
    for e in(-1,1):
        if door>>(0 if e<0 else 1)&1: # 车门敞着
            d=h.at(.98 if k==0 else 1.5,0,e*(W/2-.02),0,e*(-1.05));u=d.at(-.52,0,0);u.b('车漆',1.04,.52,.06,0,.62,0,c=c,bv=.02);[u.b('车漆',.05,.46,.05,a,1.08,0,c=c) for a in(-.48,.44)];u.b('车漆',.96,.05,.05,0,1.31,0,c=c);u.b('玻璃',.86,.40,.008,0,1.08,0);u.b('塑',.9,.36,.03,0,.62,-e*.045,c='#4a4640')
    top=1.41*tall if k==0 else 1.58
    if load:
        for a in(-.55,.35):h.b('铁',.04,.04,W*.72,a-.15,top/tall+.03,0)
        for i in range(load):w,d,hh=.55+.3*q.random(),.42+.2*q.random(),.24+.16*q.random();g.at(-.45+(i%2)*.68,top+.07+hh/2+(i//2)*.30,(-.28 if i%4<2 else .28),0,q.normal(0,.2)).b(['纸板','塑','布','漆木'][q.integers(4)],w,hh,d,0,0,0,c=[None,'#3a6ea8','#b8433a','#c08a4a','#d8c8a0'][q.integers(5)],bv=.03)
        [g.t('黑胶',[(a,top,-W*.4),(a,top+.42,-.2),(a,top+.42,.2),(a,top,W*.4)],.012,n=14) for a in(-.5,.2)]
def suitcase(s,p,yaw,c,ground=0.):
    """手里拖着的箱子：拉杆连到手上"""
    b=np.array([-np.sin(yaw),0,-np.cos(yaw)]);q=np.array([p[0],ground,p[2]])+b*.42;g=s.at(*q,0,yaw,0).at(0,.05,0,-.42);g.b('塑',.38,.54,.23,0,.30,0,c=c,bv=.05);[g.b('塑',.02,.46,.245,x,.30,0,c=c,bv=.008,wear=1.4) for x in(-.11,0,.11)];[g.c('黑胶',.035,.03,x,0,z_,rz=PI/2) for x in(-.14,.14) for z_ in(-.08,.08)]
    t=(g.M@[0,.57,0,1])[:3]-0;s.t('铁',[t+[.06*np.cos(yaw),0,0],p+[.06*np.cos(yaw),0,0]],.009);s.t('铁',[t-[.06*np.cos(yaw),0,0],p-[.06*np.cos(yaw),0,0]],.009)
def drum(s,x,y,z,c='#2458a0',lie=0):
    g=s.at(x,y,z) if not lie else s.at(x,y+.29,z,PI/2);a=.44
    g.l('干漆',[(0,0),(.27,0),(.285,.02),(.28,.05),(.28,.28),(.295,.30),(.28,.32),(.28,.56),(.295,.58),(.28,.60),(.28,.84),(.285,.87),(.27,.885),(.262,.865),(0,.865)],c=c,seg=36);g.c('铁',.035,.03,.14,.88,.05);g.c('铁',.02,.03,-.12,.88,-.08)
def truck(s,x,z,ry=0):
    """红色平板货车，头朝 +z"""
    g=s.at(x,0,z,0,ry);R_='#c4261d';W=2.12
    k=Clay();rc=(*hexc(R_),1);k.bx((0,1.02,1.0),(W/2,.46,.92),.10,col=rc);k.bx((0,2.36,.86),(W/2-.05,.09,.80),.07,k=.02,col=rc);k.bx((0,1.75,.08),(W/2-.05,.68,.045),.03,k=.03,col=rc)
    for e in(-1,1):k.cap((e*(W/2-.075),1.42,1.80),(e*(W/2-.12),2.32,1.52),.050,.045,k=.05,col=rc);k.cap((e*(W/2-.07),1.42,.78),(e*(W/2-.10),2.32,.78),.05,.045,k=.04,col=rc)
    for e in(-1,1):k.el((e*W/2,.44,1.12),(.30,.54,.54),k=.02,op=1,col=(.05,.05,.05,1.5))
    m=k.mesh((-W/2-.1,.4,-.1),(W/2+.1,2.6,2.1),.018);du=np.clip(.95-m.v[:,1],0,1)[:,None]*.7;m.c[:,:3]=m.c[:,:3]*(1-du)+hexc('#7a6a58')*du;g.add('车漆',m)
    g.b('玻璃',W-.26,.86,.012,0,1.86,1.68,rx=-.30);[g.b('玻璃',.012,.80,.70,e*(W/2-.085),1.86,1.18) for e in(-1,1)];g.b('塑',W-.2,.10,.34,0,1.47,1.52,c='#26262a',bv=.03);g.b('黑胶',W-.3,.14,.5,0,1.42,.55);g.b('黑胶',W-.3,.62,.12,0,1.75,.27);
    a=np.linspace(0,2*PI,30);g.t('黑胶',np.stack([.42+.20*np.cos(a),1.66+.17*np.sin(a),1.30-.11*np.sin(a)],-1),.016)
    g.b('塑',W-.02,.24,.16,0,.62,1.93,c='#d8d6ce',bv=.04);g.b('塑',1.1,.26,.03,0,1.02,1.93,c='#26262a',bv=.01);[g.b('铁',1.0,.02,.02,0,.94+.07*i,1.95) for i in range(3)];[g.b('白灯',.30,.17,.04,e*.80,1.02,1.925,bv=.02) for e in(-1,1)];[g.b('塑',.10,.12,.04,e*1.0,1.02,1.90,c='#e08a20') for e in(-1,1)];g.pic('车牌0',.44,.14,0,.60,2.015,n=3);[g.b('黑胶',.10,.34,.16,e*(W/2+.20),1.95,1.62,bv=.03) for e in(-1,1)];[g.t('黑胶',[(e*(W/2-.03),1.75,1.62),(e*(W/2+.18),1.85,1.62)],.015) for e in(-1,1)];[g.t('黑胶',[(e*.35,1.50,1.86),(e*.05-.1,2.05,1.72)],.010) for e in(-1,1)]
    # 底盘、轮子、货厢
    [g.b('旧铁',.10,.18,6.3,e*.42,.70,-2.0,c='#6a6058') for e in(-1,1)]
    for z_,dd in((1.12,0),(-3.4,1)):
        for e in(-1,1):
            for o in((0,) if not dd else (0,.28)):g.l('黑胶',[(.22,-.12),(.36,-.125),(.42,-.09),(.43,0),(.42,.09),(.36,.125),(.22,.12)],e*(W/2-.17-o),.43,z_,rz=PI/2,seg=36);g.l('铁',[(0,-.05),(.10,-.06),(.20,-.02),(.23,-.09),(.23,.09),(.20,.02),(.10,.06),(0,.05)],e*(W/2-.17-o),.43,z_,rz=PI/2,c='#9a9c9e',seg=28)
    bl=5.0;b0=-.12-bl/2;g.b('木',W+.06,.07,bl,0,.98,b0,c='#a88458');[g.b('板',W+.10,.09,.07,0,.93,b0+q*.9,c=R_) for q in(-2.7,-1.8,-.9,0,.9,1.8,2.7)]
    for e in(-1,1):[g.b('干漆',.045,.13,bl,e*(W/2+.05),1.10+.155*i,b0,c=R_,bv=.008) for i in range(3)];[g.b('旧铁',.06,.50,.06,e*(W/2+.085),1.22,b0+q) for q in(-2.4,-1.2,0,1.2,2.4)]
    [g.b('干漆',W+.1,.13,.045,0,1.10+.155*i,b0+e*bl/2,c=R_,bv=.008) for i in range(3) for e in(-1,1)];[g.t('铁',[(e*.95,1.0,-.16),(e*.95,2.5,-.16)],.025) for e in(-1,1)];[g.t('铁',[(-.95,h_,-.16),(.95,h_,-.16)],.02) for h_ in(1.9,2.5)]
    y=1.015
    for i in range(10):drum(g,-.72+(i%3)*.63 if i<9 else 0,y,-.60-(i//3)*.62,'#2458a0' if i!=4 else '#c89a20')
    # 电焊机
    w=g.at(-.52,y,-2.85,0,.08);w.b('干漆',.78,.72,.62,0,.44,0,c='#e8a818',bv=.03);w.b('塑',.60,.34,.02,0,.55,.318,c='#23262a');[w.c('黑胶',.045,.03,-.18+.18*i,.52,.335,rx=PI/2) for i in range(3)];w.t('铁',[(-.36,.80,0),(-.36,.95,0),(.36,.95,0),(.36,.80,0)],.018,n=24)
    for i in range(7):a=np.linspace(0,2*PI,40);w.t('黑胶',np.stack([.28*np.cos(a),.83+.028*i+0*a,.22*np.sin(a)],-1),.016,seg=6)
    # 钢缆盘
    def reel(x_,z_,r_,ry_):
        q=g.at(x_,y+r_,z_,0,ry_);[q.c('木',r_,.05,0,0,e*.24,rx=PI/2,c='#c79a62',seg=40) for e in(-1,1)];
        for i in range(9):q.l('铁',[(r_*.62,-.024),(r_*.70+.012,0),(r_*.62,.024)],0,0,-.20+.05*i,rx=PI/2,c='#8f9498',seg=36)
        q.c('旧铁',.05,.60,0,0,0,rx=PI/2)
    reel(.55,-2.95,.50,PI/2);reel(.55,-3.75,.44,PI/2)
    # 净水膜：白色长筒，成捆
    for i in range(9):j=i//4;g.t('塑',[(-.95+.235*(i%4)+.11*j,y+.12+.20*j,-3.35),(-.95+.235*(i%4)+.11*j,y+.12+.20*j,-4.65)],.105,c='#e9eef0',seg=20);[g.c('塑',.112,.06,-.95+.235*(i%4)+.11*j,y+.12+.20*j,q,rx=PI/2,c='#2f7fc0') for q in(-3.38,-4.62)]
    for i in range(3):g.at(.55,y+.16+.32*i,-4.55,0,.1*i).b('纸板',.62,.31,.46,0,0,0,bv=.01)
    for z_ in(-.95,-1.6,-3.0):g.t('布',[(-W/2-.09,1.5,z_),(-W/2+.15,1.98,z_),(0,2.02,z_),(W/2-.15,1.98,z_),(W/2+.09,1.5,z_)],.018,c='#e07a20',n=30)
def tower(s,x,z,w,d,h,seed,c='#51707f'):
    g=s.at(x,G0,z);g.b('楼玻',w,h,d,0,h/2,0,c=c,bv=.05);n=int(w/1.6);[g.b('塑',.10,h,.14,-w/2+i*w/n,h/2,d/2,c='#a9adae',bv=.01) for i in range(n+1)];[g.b('塑',w+.06,.42,.10,0,1.5+i*3.4,d/2+.02,c='#8a8f92',bv=.01) for i in range(int(h/3.4))];n=int(d/1.6)
    for e in(-1,1):[g.b('塑',.14,h,.10,e*w/2,h/2,-d/2+i*d/n,c='#a9adae',bv=.01) for i in range(n+1)];[g.b('塑',.10,.42,d,e*(w/2+.02),1.5+i*3.4,0,c='#8a8f92',bv=.01) for i in range(int(h/3.4))]
def sun(D,c,I):
    D=nz(D);cc=D*110;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(cc,u*1.9,-v*1.9 if np.cross(u,v)@D>0 else v*1.9,c,I);return D
def plates():
    for i,t in enumerate(('海A·7K302','海A·T8816','海B·50D29')):
        im=Image.new('RGB',(440,140),'#1f4fa8');d=ImageDraw.Draw(im);d.rectangle((6,6,433,133),outline='#e8eef8',width=5);d.text((220,70),t,'#f4f6fa',font=F(74),anchor='mm');sign_('车牌%d'%i,im,.44)
def hands(t):d=np.load(f'{HERE}/ren_{t:g}.npz');return d['pelvis.m'],d['hand.m']
# ================= A 高架
def road(s):
    z0,z1=30,-110;Lz=z0-z1
    s.add('沥青',quad((-9.3,0,z0),(18.6,0,0),(0,0,-Lz),1,(18.6,Lz)));q=np.random.default_rng(3)
    for x in(-8.0,-.95,.95,8.0):s.add('线',quad((x-.075,.006,z0),(.15,0,0),(0,0,-Lz)))
    for x in(-4.75,4.75):
        for i in range(24):s.add('线',quad((x-.075,.006,z0-i*6),(.15,0,0),(0,0,-3.2)))
    for i in range(13): # 伸缩缝
        z=22-i*10.;s.b('旧铁',18.6,.012,.10,0,.004,z,c='#4a4644')
    for i in range(34): # 补过的路面
        x,z=q.uniform(-8,8),q.uniform(-70,22);s.add('水泥',quad((x,.004,z),(q.uniform(.6,2.4),0,0),(0,0,-q.uniform(1,6))),(.36,.36,.38))
    for x in(-3.4,-6.2):s.t('污',[(x-.7,-.004,z0),(x-.7,-.004,z1)],.012) if 0 else None
    # 护栏
    n=int(Lz/2.5)
    for e in(-1,1):
        for i in range(n):z=z0-1.25-i*2.5;s.b('水泥',.36,.62,2.47,e*9.48,.31,z,bv=.04,wear=1.3,c=(1.25,1.23,1.18));s.b('水泥',.24,.34,2.47,e*9.50,.76,z,bv=.04,wear=1.3,c=(1.25,1.23,1.18));s.b('铁漆',.07,.5,.07,e*9.5,1.16,z,c='#c9cfd0')
        [s.t('铁漆',[(e*9.5,y,z0),(e*9.5,y,z1)],.035,c='#d4dadb') for y in(1.18,1.40)]
        for i in range(10):
            z=(24 if e>0 else -3)-i*13.;g=s.at(e*9.55,.9,z);g.l('铁漆',[(.09,0),(.055,7.6),(0,7.65)],c='#8e979a',seg=14);g.t('铁漆',[(0,7.5,0),(-e*.6,7.95,0),(-e*2.1,8.05,0)],.04,c='#8e979a',n=14);g.b('塑',.75,.10,.26,-e*2.3,8.04,0,c='#c9ced0',bv=.03)
        s.b('水泥',.5,1.5,Lz,e*9.45,-.75,(z0+z1)/2,c=(1.05,1.03,1.),bv=.02)
    s.b('水泥',17,1.7,Lz,0,-1.0,(z0+z1)/2,bv=.05)
    for i in range(7):z=16-i*18;s.b('水泥',11,1.2,1.8,0,-2.4,z,bv=.1);[s.b('水泥',1.4,4.6,1.6,x,G0+2.0,z,bv=.12) for x in(-4,4)]
    # 中间隔离带：水泥槽里种灌木
    for i in range(n):z=z0-1.25-i*2.5;[s.b('水泥',.14,.55,2.46,e*.52,.27,z,bv=.03,wear=1.3,c=(1.2,1.18,1.12)) for e in(-1,1)]
    s.b('灰',.94,.40,Lz,0,.2,(z0+z1)/2);nn=70000;z=q.uniform(-75,z0,nn);a=q.uniform(0,2*PI,nn);r_=.46*np.sqrt(q.random(nn))*(1+.18*np.sin(z*2.3));P=np.stack([r_*np.cos(a),.72+.34*np.sin(z*1.4)*.25+r_*np.sin(a)*.9,z],-1);guang.leaves(s,P,.075,q,(1.35,1.6,.65))
    # 指示牌
    g=s.at(0,0,-15.5);[g.t('铁漆',[(x,0,0),(x,7.2,0)],.13,c='#aab2b4') for x in(.0,9.5)];[g.t('铁漆',[(0,y,0),(9.5,y,0)],.08,c='#aab2b4') for y in(5.3,7.0)];[g.t('铁漆',[(i*.95,5.3,0),(i*.95+.95,7.0,0)],.03,c='#aab2b4') for i in range(10)]
    g.b('铁漆',7.6,2.5,.10,4.8,6.15,.14,c='#c8d0d0');g.pic('路牌',7.5,2.4,4.8,6.15,.20,n=3)
def low(s):
    """桥底下的老街"""
    s.add('街',quad((-60,G0-.02,40),(120,0,0),(0,0,-170),1,(120,170)),(.9,.9,.92));[s.add('铺路砖',quad((x,G0+.03,40),(w,0,0),(0,0,-160),1,(w,160)),(1.15,1.12,1.08)) for x,w in((-14.6,5.2),(9.6,5.2))];s.add('沥青',quad((-60,G0+.0,40),(45,0,0),(0,0,-170),1,(45,170)));s.add('沥青',quad((14.8,G0+.0,40),(45,0,0),(0,0,-170),1,(45,170)))
    for e,mts in((-1,('外墙1','外墙3','外墙2')),(1,('外墙2','外墙1','外墙3'))):
        for i in range(5):
            h=(13,19,24,17,22)[i]+(e>0)*(2 if i%2 else -2);z=-9-i*17;d=14;guang.wall_b(s,e*(19.5+i%2*1.5),z,-e*PI/2,15,h,('净墙1','净墙2','净墙3')[(i+(e>0))%3],20+i+(e>0)*7)
    for i,(x,z,ry,n,c,k) in enumerate(((-13.9,3.5,PI/2,'包子铺','#d0703a',1),(-13.9,10.5,PI/2,'小炒','#3a6a58',0),(14.2,4.,-PI/2,'面包房','#9a2f38',1),(14.2,10.8,-PI/2,'文具','#c98a4a',0))):guang.shop(s,x,z,ry,6.0,n,c,kind=k,seed=i);guang.roof(s,x+(-1.2 if x<0 else 1.2),G0+3.62,z,6.4,1.6,.8,PI/2,i)
    # 近处屋顶和水塔，压在画面下边
    for x,z,w,d,h,sd in((-20.5,17.5,10,3.2,1.7,21),(-20,7,9,3.,1.6,22),(20.5,8,9,3.,1.6,23),(20.5,17,9,3.2,1.6,24)):s.b('外墙3',w-.4,5.0,2*d-.5,x,G0+2.5,z,bv=.01);guang.roof(s,x,G0+4.9,z,w,d,h,0,sd)
    for x,z,h,R_,sd,n in((-12.4,-1.5,7.4,2.6,3,15000),(-12.2,-15,8.0,2.7,5,13000),(12.6,-3.,7.6,2.6,8,14000),(12.4,-20,8,2.7,9,12000),(-12.6,14.6,7.0,2.4,15,14000),(12.6,15,7.2,2.6,21,14000),(-12.4,-32,8,2.8,30,9000),(12.5,-38,8,2.8,31,9000),(-12.4,-50,8,2.8,32,7000),(12.5,-56,8,2.8,33,7000)):
        q=np.random.default_rng(sd);jie.tree(s,x,z,h,sd,0,y=G0);C_=np.array([x,G0+h*.86,z])+q.normal(size=(9,3))*[R_*.38,R_*.26,R_*.42];d=nz(q.normal(size=(n,3)));guang.leaves(s,C_[q.integers(9,size=n)]+d*R_*.5*(.55+.5*q.random((n,1)))*[1,.75,1],.09,q,(1.7,1.9,.7))
    tower(s,-44,-62,22,18,70,1);tower(s,43,-70,20,18,82,2,'#5a6a78');tower(s,-40,-100,18,18,95,3,'#6a7a80');tower(s,34,-118,20,18,90,4);
CJ=['#e8e6e0','#26282c','#8e9599','#2f5a92','#ece9e2','#a8aeb0','#7c2422','#e2dfd6','#3b4a44','#c8a24a']
def jam(s):
    q=np.random.default_rng(12);n=0
    for ln,x in enumerate((2.92,6.62)):
        z=19.5-ln*2.4
        while z>-72:
            k=1 if q.random()<.28 else 0;t=1.13 if (k==0 and q.random()<.35) else 1.;near=z>-30
            if not(ln==1 and -6.6-2<z-0<-6.6+2 and k==1):che(s,x+q.normal(0,.10),z,PI/2+q.normal(0,.03),CJ[n%10],k,t,door=(q.integers(0,4) if near and q.random()<.62 else 0),load=(q.integers(2,6) if near and q.random()<.42 else 0),seed=n)
            z-=(4.4 if k==0 else 3.9)+q.uniform(.75,1.7);n+=1
def litterA(s):
    q=np.random.default_rng(31);paperbits(s,1.,9,-22,16,.012,110,('启事','报纸'));paperbits(s,-9,-1,-26,18,.012,22,('报纸',))
    for i in range(17): # 丢下的箱子、包、鞋
        x,z=[1.1,4.8,8.7][i%3]+q.normal(0,.2),q.uniform(-20,15);g=s.at(x,.0,z,0,q.random()*6);c=['#b8433a','#2f6a8a','#d8a83a','#4a4a52','#5f8f68'][i%5]
        if i%3==0:g.b('塑',.40,.24,.60,0,.12,0,c=c,bv=.05);g.add('布',soft(.5,.12,.4,1.,0,i,.02),['#e0dccf','#5a7fa8','#c8a040'][i%3],T(.45,.07,.1)@R('y',i))
        elif i%3==1:g.add('布',soft(.46,.26,.34,1.2,0,i,.02),c,T(0,.14,0))
        else:[g.add('黑胶' if i%2 else '布',soft(.11,.08,.26,1.,0,i+j,.015),['#d8d4cc','#8a3a30'][j],T(.2*j,.04,.1*j)@R('y',j)) for j in(0,1)]
SA=(0,0,(-.1,.8,-5.2),42.5,.425,-.36,30.5,.12,1.42)
def sceneA():
    im=Image.new('RGB',(1500,480),'#12633f');d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,1485,465),30,outline='#eef4ee',width=9);d.text((480,170),'西山 出城',"#f4f8f4",font=F(170),anchor='mm');d.text((480,345),'XISHAN  ·  OUT OF CITY','#f4f8f4',font=F(62),anchor='mm')
    for x in(1040,1300):d.polygon([(x,90),(x-75,205),(x-28,205),(x-28,390),(x+28,390),(x+28,205),(x+75,205)],fill='#f4f8f4')
    sign_('路牌',im,7.5);plates();s=Scn(near=0);road(s);low(s);jam(s);litterA(s);truck(s,-4.75,6.2)
    pl,hd=hands(0);n=len(pl);q=np.random.default_rng(2)
    for i in range(1,n):
        p=hd[2*i+1][:3,3]
        if i%5 in(0,2) and p[1]>.45 and pl[i][1,3]<1.4 and p[1]<1.25:
            yw=np.arctan2(pl[i][0,2],pl[i][2,2]);suitcase(s,p,yw,['#b8433a','#2f6a8a','#d8a83a','#4a4a52','#cf7f92','#3f7a5a'][q.integers(6)])
        elif i%5==1 and .4<p[1]<1.3:s.add('布',soft(.42,.34,.24,1.4,0,i,.02),['#c0402f','#e8d8b0','#3a5a8a','#6a7a3a'][i%4],T(p[0],p[1]-.24,p[2])@R('y',q.random()*3))
    s.flush();L.grime(C.c_float(.8));f_=1.15;sky((.42*f_,.42*f_,.42*f_),(.66*f_,.78*f_,.98*f_),0.);D=sun([-.62,.62,.30],(1.,.68,.38),13800.);L.gob(C.c_float(.42),fp(f32(D)));[sph_light((x,G0+2.6,z),.05,(1.,.62,.28),420) for x,z in((-15,3.5),(-15,10.5),(15.4,4),(15.4,10.8))]
    ready(SA,W_,H_);ren(0,near=0);return SA
# ================= B 泵房
SB=(0,0,(-.35,1.35,-.35),23.,.60,.12,27.5,.05,1.6)
WL=.46
def pipe(s,P,r_,c,fl=()):
    s.t('干漆',P,r_,c=c,seg=28,n=max(40,len(P)*16) if len(P)>2 else 0);P=np.asarray(P,float)
    for f,d in fl:M=T(*f)@(R('z',PI/2) if d=='x' else R('x',PI/2) if d=='z' else np.eye(4));[s.add('干漆',cyl(r_*1.42,.05,32),c,M@T(0,o,0)) for o in(-.03,.03)];[s.add('铁',cyl(.022,.17,8),None,M@T(np.cos(a)*r_*1.24,0,np.sin(a)*r_*1.24)) for a in np.linspace(0,2*PI,9)[:-1]]
def bend(a,b,c,r_=.35):
    a,b,c=map(lambda q:np.asarray(q,float),(a,b,c));u,v=nz(a-b),nz(c-b);t=np.linspace(0,1,12)[:,None];p,q=b+u*r_,b+v*r_;return np.concatenate([[a],(1-t)**2*p+2*t*(1-t)*b+t*t*q,[c]])
def pump(s,x,z,i):
    g=s.at(x,0,z);g.b('水泥',1.25,.28,2.3,0,.14,0,bv=.03,c=(1.15,1.12,1.05));[g.b('线',1.27,.05,.06,0,.255,e*1.13,c='#e0b020') for e in(-1,1)]
    k=Clay();b=(*hexc('#2c6fb0'),1);k.cap((0,.74,.05),(0,.74,.95),.33,.33,k=.03,col=b);k.bx((0,.42,.5),(.30,.12,.40),.04,k=.05,col=b)
    [g.b('干漆',.70,.022,.80,0,.74,.5,rz=j*PI/9,c='#2c6fb0',bv=.004) for j in range(9)]
    g.add('干漆',k.mesh((-.5,.25,-.35),(.5,1.2,1.35),.016));g.c('干漆',.30,.07,0,.74,1.32,rx=PI/2,c='#23262a');g.b('干漆',.24,.18,.28,.30,1.05,.55,c='#d8d4c8',bv=.02)
    k=Clay();b=(*hexc('#2f8f6a'),1);k.el((0,.74,-.45),(.44,.44,.28),k=.05,col=b);k.cap((0,.74,-.45),(0,1.30,-.45),.17,.17,k=.08,col=b);k.cap((0,.74,-.45),(0,.74,-.95),.18,.18,k=.06,col=b);k.bx((0,.40,-.45),(.26,.12,.2),.03,k=.05,col=b);g.add('干漆',k.mesh((-.6,.2,-1.2),(.6,1.5,-.05),.016));g.c('铁',.05,.30,0,.74,-.08,rx=PI/2);g.pic('泵号%d'%i,.30,.30,0,.78,1.36,n=3)
def stairs(s):
    n=20
    for i in range(n):x=1.75+i*.26;y=(i+1)*3.9/n;s.b('水泥',.27,.10,1.3,x,y-.05,-4.6,bv=.012,wear=1.4,c=(1.2,1.18,1.12));s.b('线',.05,.012,1.28,x-.10,y+.004,-4.6,c='#e0b020')
    s.add('水泥',Mesh([[1.6,-.1,-3.95],[6.9,3.75,-3.95],[6.9,3.45,-3.95],[2.0,-.1,-3.95]],[[0,0,1]]*4,[[0,0],[5,0],[5,.4],[0,.4]],[[0,2,1],[0,3,2]]));s.b('水泥',1.5,.18,1.35,7.55,3.82,-4.6,bv=.02)
    for z in(-3.98,):
        P=[(1.6+i*.52,i*.39,z) for i in range(11)]+[(8.2,3.9,z)];[s.t('铁漆',[p,(p[0],p[1]+1.0,p[2])],.022,c='#e0b020') for p in P];[s.t('铁漆',[(p[0],p[1]+h,p[2]) for p in P],.026,c='#e0b020') for h in(1.0,.55)]
def spray(s,p0,v0,n,seed,sp=.12,t1=1.2,sz=.016,floor=WL):
    """一股水：长短不一的水丝和水珠"""
    q=np.random.default_rng(seed);t=q.random(n)**.75*t1;v=np.asarray(v0)[None]*(1+q.normal(0,.07,(n,1)))+q.normal(0,1,(n,3))*sp*np.linalg.norm(v0);p=np.asarray(p0)[None]+q.normal(0,.05,(n,3))+v*t[:,None]+np.array([0,-4.9,0])*t[:,None]**2;ok=p[:,1]>floor;p,v,t=p[ok],v[ok],t[ok];d=nz(v+np.array([0,-9.8,0])*t[:,None]);l=(.05+.16*q.random(len(p)))[:,None]*np.exp(-t*.6)[:,None];w=sz*(.35+q.random(len(p)))[:,None]
    a=nz(np.cross(d,q.normal(size=d.shape)));b=np.cross(d,a);V=np.stack([p-d*l,p+a*w,p+b*w,p-a*w,p-b*w,p+d*l*.7],1);m=len(p);N_=np.stack([-d,a,b,-a,-b,d],1);tt=np.array([[0,2,1],[0,3,2],[0,4,3],[0,1,4],[5,1,2],[5,2,3],[5,3,4],[5,4,1]]);s.add('沫',Mesh(V.reshape(-1,3),N_.reshape(-1,3),np.zeros((6*m,2)),(np.arange(m)[:,None,None]*6+tt).reshape(-1,3)))
def foam(s,x,z,r0,r1,n,seed,y=WL):
    q=np.random.default_rng(seed);a=q.random(n)*2*PI;r_=r0+(r1-r0)*q.random(n)**1.6;k=np.sin(a*5+r_*6)*np.sin(a*3-r_*4)>-.25;a,r_=a[k],r_[k];P=np.stack([x+r_*np.cos(a),np.full(len(a),y+.004),z+r_*np.sin(a)*.85],-1);m=lathe([(0,-.5),(.9,0),(0,.6)],6);n=len(P);sz=(.010+.028*q.random(n)**2)[:,None,None];s.add('沫',Mesh((m.v[None]*sz+P[:,None]).reshape(-1,3),np.repeat(m.n[None],n,0).reshape(-1,3),np.zeros((n*len(m.v),2)),(m.t[None]+np.arange(n)[:,None,None]*len(m.v)).reshape(-1,3)))
def sceneB():
    s=Scn(near=0);X,Z,H=8.4,5.4,4.2
    im=Image.new('RGB',(1600,420),'#c9c4b4');d=ImageDraw.Draw(im);d.text((800,215),'B4  水泵房','#a8281e',font=F(250),anchor='mm');sign_('字泵房',im,3.4)
    for i in range(3):im=Image.new('RGB',(200,200),'#e8e4d6');d=ImageDraw.Draw(im);d.text((100,96),str(i+1),'#a8281e',font=F(170),anchor='mm');sign_('泵号%d'%i,im,.30)
    im=Image.new('RGB',(600,220),'#0f7a3a');d=ImageDraw.Draw(im);d.text((300,108),'安全出口','#e8fff0',font=F(125),anchor='mm');sign_('出口',im,.9,e=(1.6,1.6,1.6))
    S_=700;im=Image.new('RGB',(S_,S_),'#eeeade');d=ImageDraw.Draw(im);c=S_/2;d.ellipse((8,8,S_-9,S_-9),fill='#f2efe4',outline='#20242a',width=30);d.arc((70,70,S_-70,S_-70),-35,45,fill='#d0201a',width=70)
    for i in range(28):a=np.radians(135+i*10);r1=S_*.40;r2=S_*(.33 if i%3==0 else .365);d.line((c+r1*np.cos(a),c+r1*np.sin(a),c+r2*np.cos(a),c+r2*np.sin(a)),fill='#20242a',width=12 if i%3==0 else 6)
    a=np.radians(22);d.line((c-60*np.cos(a),c-60*np.sin(a),c+S_*.36*np.cos(a),c+S_*.36*np.sin(a)),fill='#16181c',width=20);d.ellipse((c-34,c-34,c+34,c+34),fill='#16181c');d.text((c,S_*.70),'水压','#20242a',font=F(84),anchor='mm');sign_('压力表',im,1.0)
    # 房子：掀了顶，前面和右边切开
    s.add('水磨石',quad((-X,0,Z),(2*X,0,0),(0,0,-2*Z),1,(2*X,2*Z)),(1.05,1.12,1.10));wz(s,'楼道后墙',-Z,-X,X,0,H,0,.2,1);wx(s,'破墙',-X,-Z,Z,0,H,0,.4,1);wx(s,'破墙',X,-Z,Z,0,H,0,1.4,-1) if 0 else None
    s.b('水泥',2*X+1.2,.02,.5,0,H+.01,-Z-.25,c=(1.3,1.27,1.2));s.b('水泥',.5,.02,2*Z+.6,-X-.25,H+.01,0,c=(1.3,1.27,1.2));s.b('水泥',2*X+1.2,H+1,.5,0,H/2-.5,-Z-.26,bv=.02);s.b('水泥',.5,H+1,2*Z+.5,-X-.26,H/2-.5,0,bv=.02)
    s.b('水泥',2*X+.9,1.9,.34,0,-.10,Z+.17,bv=.03,wear=1.3,c=(1.2,1.17,1.1));s.b('水泥',.34,1.9,2*Z+.4,X+.17,-.10,0,bv=.03,wear=1.3,c=(1.2,1.17,1.1));s.add('线',quad((-X,.86,Z+.0),(2*X,0,0),(0,0,.34)),(.8,.55,.05))
    # 周围的土层
    q=np.random.default_rng(6);nu,nv=160,90;a,b=np.meshgrid(np.linspace(-34,30,nu),np.linspace(0,30,nv),indexing='ij');s.add('断面',sheet(np.stack([a,H+.05+.25*np.sin(a*.9)*np.sin(b*.7)+.08*np.sin(a*3.1+b*2.3),-Z-.5-b],-1),flip=False if 0 else True),(.42,.33,.26));a,b=np.meshgrid(np.linspace(-34,-X-.5,60),np.linspace(-Z-1,20,80),indexing='ij');s.add('断面',sheet(np.stack([a,H+.05+.2*np.sin(a*.9)*np.sin(b*.7)+.08*np.sin(a*3.1+b*2.3),b],-1),flip=True),(.42,.33,.26));s.add('断面',quad((-40,-1.05,40),(80,0,0),(0,0,-60),1,(80,60)),(.16,.13,.12))
    # 泵、管子
    for i,x in enumerate((-1.2,1.5,4.2)):
        pump(s,x,.2,i);pipe(s,bend((x,1.25,-.25),(x,2.75,-.25),(x,2.75,-3.2)),.15,'#2f8f6a',(((x,1.62,-.25),'y'),((x,2.75,-1.6),'z')));pipe(s,bend((x,.74,-.7),(x,.74,-2.5),(x-1,.74,-2.5),.3),.16,'#2c6fb0',(((x,.74,-1.5),'z'),))
        g=s.at(x,2.18,-.25);g.b('干漆',.30,.30,.30,0,0,0,c='#c8302a',bv=.04);g.t('铁',[(0,0,.12),(0,0,.36)],.03);a=np.linspace(0,2*PI,30);g.t('干漆',np.stack([.20*np.cos(a),.20*np.sin(a),0*a+.36],-1),.022,c='#c8302a')
    pipe(s,[(-X,2.75,-3.2),(X-.4,2.75,-3.2)],.27,'#2f8f6a',tuple(((x,2.75,-3.2),'x') for x in(-6.5,-3,0,2.9)));pipe(s,[(-X,.74,-2.5),(3.4,.74,-2.5)],.24,'#2c6fb0',tuple(((x,.74,-2.5),'x') for x in(-6,-3.4,.2)));
    for x in(-6.9,-2.1,.9):s.b('旧铁',.10,2.5,.10,x,1.25,-3.2);s.b('旧铁',.5,.08,.4,x,2.45,-3.2)
    # 他要关的总阀：从左墙进来的粗管
    pipe(s,bend((-X,.62,1.55),(-2.2,.62,1.55),(-2.2,.62,-2.3),.5),.34,'#2c6fb0',(((-6.6,.62,1.55),'x'),((-4.25,.62,1.55),'x'),((-3.35,.62,1.55),'x')))
    k=Clay();b=(*hexc('#c8302a'),1);k.el((-3.8,.62,1.55),(.42,.44,.44),k=.05,col=b);k.cap((-3.8,.7,1.55),(-3.8,1.0,1.55),.20,.15,k=.06,col=b);s.add('干漆',k.mesh((-4.4,.1,1.),(-3.2,1.2,2.1),.016));s.t('铁',[(-3.8,.95,1.55),(-3.8,1.26,1.55)],.04);a=np.linspace(0,2*PI,48);s.t('干漆',np.stack([-3.8+.42*np.cos(a),0*a+1.14,1.55+.42*np.sin(a)],-1),.030,c='#e03a2c');[s.t('干漆',[(-3.8,1.14,1.55),(-3.8+.41*np.cos(e),1.14,1.55+.41*np.sin(e))],.022,c='#e03a2c') for e in np.arange(5)*2*PI/5+.3]
    # 墙上：字、压力表、电柜、裂缝
    s.pic('字泵房',3.4,.89,-1.2,3.3,-Z+.01,n=3) if 0 else s.pic('字泵房',3.4,.89,-4.7,3.62,-Z+.012,n=3);g=s.at(-1.5,3.62,-Z+.06);g.c('铁',.56,.12,0,0,0,rx=PI/2,seg=48);g.pic('压力表',1.0,1.0,0,0,.065,n=3)
    stairs(s);s.b('干漆',.95,2.05,.08,7.75,4.9,-Z+.06,c='#3f6a55');s.b('水泥',2.2,2.6,.4,7.6,H+1.25,-Z-.2);s.b('出口',.9,.33,.06,7.7,6.2,-Z+.12) if 0 else s.pic('出口',.9,.33,7.7,6.2,-Z+.12,n=3)
    for i in range(4):
        g=s.at(7.75,0,-2.6+i*1.0,0,-PI/2);g.b('水泥',.98,.14,.7,0,.07,0);g.b('干漆',.94,2.0,.62,0,1.14,0,c='#b9beb4',bv=.02);g.b('干漆',.84,1.86,.02,0,1.14,.315,c='#c8ccc2',bv=.01);g.b('黑玻璃',.46,.22,.015,0,1.75,.33);[g.c(['绿灯','红灯','红灯','红灯'][(i+j)%4],.035,.03,-.24+.16*j,1.45,.34,rx=PI/2) for j in range(4)];g.b('黑胶',.03,.16,.03,.32,1.1,.34)
    # 左墙裂开，海水喷进来
    c0=np.array([-X,2.55,-.55]);[s.b('断面',.16+.2*q.random(),.10+.16*q.random(),.12+.2*q.random(),-X+.03,2.55+.55*np.sin(a)*(.8+.4*q.random()),-.55+.48*np.cos(a)*(.8+.4*q.random()),rx=q.random()*3,ry=q.random()*3,c=(.8,.8,.8)) for a in np.linspace(0,2*PI,22)];s.add('黑玻璃',lathe([(0,-.01),(.5,0),(0,.02)],24),None,T(-X+.015,2.55,-.55)@R('z',PI/2))
    for i in range(9):
        a=i*.7;P=[np.array([-X+.012,2.55+.45*np.sin(a),-.55+.4*np.cos(a)])]
        for j in range(6):a+=q.normal(0,.35);P.append(P[-1]+np.array([0,np.sin(a),np.cos(a)])*(.16+.2*q.random()))
        s.t('黑胶',P,np.linspace(.022,.004,7),seg=5)
    spray(s,c0,(6.4,1.0,.35),46000,1,.05,1.3,.020);spray(s,c0,(5.6,.9,.3),16000,2,.15,1.2,.013);x,z=-3.55,-.32;x=-X+6.4*.80
    foam(s,x,-.25,0,1.5,16000,4);foam(s,x,-.25,.8,3.4,9000,5);spray(s,(x,WL,-.25),(.9,3.0,.1),9000,6,.55,.7,.013)
    for i,(yy,zz) in enumerate(((1.7,3.2),(3.0,4.1),(1.2,-3.9))):spray(s,(-X,yy,zz),(2.3,.4,0),4200,20+i,.07,.8,.010);foam(s,-X+1.25,zz,0,.6,1500,30+i)
    foam(s,-2.9,1.8,.15,.75,2600,40);foam(s,.55,-3.1,.1,.7,2600,41);spray(s,(.45,WL,-3.1),(-.4,2.,.4),1500,42,.5,.5,.010)
    # 水面上的泡沫纹、墙根的浪边
    q=np.random.default_rng(77);N0=150000;px,pz=q.uniform(-X,X,N0),q.uniform(-Z,Z,N0);wv=np.sin(px*1.1+pz*.9+2*np.sin(pz*.8+1)+1.3*np.sin(px*.6))+.7*np.sin(px*-1.7+pz*2.3+1.5*np.sin(px*1.3));ln=np.exp(-(wv/.055)**2)*(.35+.65*(np.sin(px*2.7+3)*np.sin(pz*3.3)>-.2));dn=np.exp(-np.hypot(px-x,pz+.25)*.22);ed=np.exp(-np.minimum(np.minimum(px+X,X-px),np.minimum(pz+Z,Z-pz))/.05)*.8;kp=q.random(N0)<np.maximum(ln*dn,ed);px,pz=px[kp],pz[kp];m=lathe([(0,-.5),(.9,0),(0,.6)],6);n=len(px);sz=(.008+.017*q.random(n)**2)[:,None,None];s.add('沫',Mesh((m.v[None]*sz+np.stack([px,0*px+WL+.012,pz],-1)[:,None]).reshape(-1,3),np.repeat(m.n[None],n,0).reshape(-1,3),np.zeros((n*len(m.v),2)),(m.t[None]+np.arange(n)[:,None,None]*len(m.v)).reshape(-1,3)))
    # 水面
    nu,nv=420,270;a,b=np.meshgrid(np.linspace(-X,X,nu),np.linspace(-Z,Z,nv),indexing='ij');d=np.hypot(a-x,b+.25);d2=np.hypot(a+2.9,b-1.8);d3=np.hypot(a-.55,b+3.1);y=WL+.045*np.sin(d*7.5)*np.exp(-d*.33)+.014*np.sin(d2*15)*np.exp(-d2)+.014*np.sin(d3*15)*np.exp(-d3)+.022*np.sin(a*3.1+b*2.2+np.sin(b*1.7)*2)+.016*np.sin(a*-2.3+b*4.7)+.007*np.sin(a*9+b*7+2*np.sin(a*2))+.005*np.sin(a*-6+b*13);m=sheet(np.stack([a,y,b],-1));s.add('水面',m)
    # 漂着的东西
    drum(s,2.4,.22,3.3,'#c89a20',1);drum(s,6.2,.20,2.9,'#2458a0',1);g=s.at(-.2,WL-.10,3.7,.35,.6);g.l('塑',[(0,0),(.15,0),(.19,.30),(.20,.31),(.18,.31),(.14,.02),(0,.02)],c='#d04a30',seg=30);carton(s,4.4,WL-.12,4.2,.5);carton(s,-5.9,WL-.14,3.9,1.2);paperbits(s,-6,7,2.4,5,WL+.02,16,('启事','报纸'));[s.at(xx,WL+.0,zz,0,r_).b('木',1.4,.05,.16,0,0,0,c='#b08a5a') for xx,zz,r_ in((1.2,2.6,.4),(-1.0,4.6,-.3),(5.4,3.9,1.1))]
    for i in range(3):g=s.at(-6.9+i*.55,WL-.1,4.5-.2*i,.3*i,i);g.l('塑',[(0,.02),(.15,.0),(.155,.05),(.12,.13),(0,.17)],c='#f0ece0',seg=24)
    # 灯
    s.c('干漆',.16,.10,-X+.14,3.75,2.9,rz=PI/2,c='#26262a');s.l('红灯',[(0,0),(.10,0),(.10,.12),(.06,.2),(0,.22)],-X+.2,3.75,2.9,rz=-PI/2,seg=24);s.l('红灯',[(0,0),(.10,0),(.10,.12),(.06,.2),(0,.22)],1.0,3.25,-Z+.12,rx=PI/2,seg=24)
    s.flush();L.grime(C.c_float(1.));sky((.07,.09,.12),(.15,.21,.30),0.)
    rect_light((-4.6,4.7,1.6),(1.1,0,0),(0,0,.09),(.80,.95,1.),105.,1);rect_light((.4,4.7,1.6),(1.1,0,0),(0,0,.09),(.80,.95,1.),90.,1);rect_light((5.2,4.7,.8),(1.1,0,0),(0,0,.09),(1.,.86,.62),80.,1)
    sph_light((-X+.75,3.9,2.9),.07,(1.,.10,.05),1500,0);sph_light((1.0,3.35,-Z+.75),.07,(1.,.10,.05),900,0);sph_light((7.6,5.7,-4.6),.06,(1.,.80,.50),900,0);rect_light((6,14,16),(4,0,0),(0,2.4,-2.4),(.50,.64,.95),2.2)
    ready(SB,W_,H_,.6);RN.KEEP=None;ren(1,near=0);return SB
# ================= P 手机
def ui(kind):
    W,H=1080,2200;im=Image.new('RGB',(W,H),'#eceef1');d=ImageDraw.Draw(im);tx='#16181c'
    d.text((90,62),'23:47',tx,font=F(56),anchor='lm');d.rounded_rectangle((915,38,1005,84),12,outline=tx,width=5);d.rectangle((923,46,945,76),fill='#d8342a')
    d.rectangle((0,120,W,290),fill='#f8f9fa');d.text((W/2,208),'发小（海洋局）',tx,font=F(76),anchor='mm');d.line((92,180,62,208,92,236),fill=tx,width=12);d.line((0,290,W,290),fill='#d4d7dc',width=3)
    d.text((W/2,370),'23:46','#8d929a',font=F(48),anchor='mm')
    def av(x,y,c,t):d.rounded_rectangle((x,y,x+150,y+150),30,fill=c);d.text((x+75,y+72),t,'#ffffff',font=F(84),anchor='mm')
    if kind=='voice':
        av(44,470,'#1f6f8f','海');d.polygon([(236,545),(204,520),(236,500)],fill='#ffffff');d.rounded_rectangle((226,470,1000,680),44,fill='#ffffff')
        d.ellipse((262,517,378,633),fill='#1f8f6a');[d.rectangle((301+q,548,316+q,602),fill='#ffffff') for q in(0,24)]
        r=np.random.default_rng(4)
        for i in range(25):h=14+62*abs(np.sin(i*.9)*np.sin(i*.37+.6))+r.random()*14;d.rounded_rectangle((410+i*17,575-h,420+i*17,575+h),5,fill='#1f8f6a' if i<17 else '#b9c0c6')
        d.text((960,575),'9″',tx,font=F(60),anchor='rm')
    else:d.rounded_rectangle((210,500,870,610),30,fill='#dcdfe4');d.text((W/2,554),'对方已撤回一条消息','#5d636c',font=F(62),anchor='mm')
    d.rectangle((0,1980,W,H),fill='#f8f9fa');d.rounded_rectangle((150,2020,820,2140),30,fill='#ffffff',outline='#d4d7dc',width=3)
    return im
SP_=(0,0,(.014,.634,.018),.46,1.02,.08,22.6,.0068,1.25)
def oil(m,sd):
    """手上的机油：细碎的黑渍，指节缝里最重"""
    v=m.v;q=np.random.default_rng(sd);n=0
    for i,f in enumerate((38,70,300,700,1500)):
        d=q.normal(size=(5,3));d/=np.linalg.norm(d,axis=1,keepdims=True);n=n+sum(np.sin((v@e)*f+q.random()*6+1.7*np.sin((v@d[(j+1)%5])*f*.6)) for j,e in enumerate(d))/5*.8**i
    k=(np.clip((n-.10)/1.1,0,1)*.62)[:,None];nail=(m.c[:,2]>.44)[:,None];k=np.where(nail,k*.4,k);m.c[:,:3]=m.c[:,:3]*(1-k)+hexc('#1d1916')*k;m.v=v+m.n*(.00016*np.sin(v[:,[0]]*900+3*np.sin(v[:,[1]]*500)))
    return m
def sceneP(kind):
    PW,PH=.0800,.1630;sign_('屏幕',ui(kind),PW-.004,ro=.12,f0=.05,e=(1.25,1.25,1.3));mat('肤',ro=.5,sss=0.,sheen=.1);mat('手机壳',c='#15171b',ro=.4,coat=.5)
    s=Scn(near=1);M=T(0,.62,0)@R('x',-1.02);g=Scn(M,1);g.buf=s.buf;hs=(PW-.004)*2200/1080
    g.b('手机壳',PW+.004,hs+.008,.0088,0,0,-.0046,bv=.0042);g.pic('屏幕',PW-.004,hs,0,0,.0002,n=3);g.b('玻璃',PW-.002,hs+.002,.0004,0,0,.0010,bv=.0001) if 0 else None
    # 手：左手托着，右手食指点
    sk=(*hexc('#dba47e'),1);gr=(*hexc('#2a2420'),1);nl=(*hexc('#eec0a4'),1)
    def fin(k,P,r_,kk=.004):
        for i in range(len(P)-1):k.cap(P[i],P[i+1],r_[i],r_[i+1],k=.007 if i==0 else kk,col=sk)
    k=Clay();k.bx((-.010,-.058,-.030),(.040,.046,.013),.012,col=sk);k.cap((-.020,-.095,-.034),(-.050,-.20,-.055),.031,.030,k=.03,col=sk)
    for i,(y,l) in enumerate(((-.008,.0),(-.031,.003),(-.054,.001),(-.076,-.004))):
        X=PW/2+.0085;fin(k,[(.018,y-.004,-.026),(X+.002,y,-.020),(X+.0045,y+.002,-.002),(X-.0075+l*.3,y+.004,.0085)],[.0112,.0106,.0102,.0088])
    fin(k,[(-.036,-.070,-.026),(-PW/2-.012,-.050,-.012),(-PW/2-.0105,-.022,.004),(-PW/2+.0030,-.001,.0125)],[.0155,.0135,.0118,.0100])
    q=np.random.default_rng(8)
    def grease(k,P):
        for p in P:k.el(p,(.007+.006*q.random(),.005+.007*q.random(),.007),R('z',q.random()*3),k=.004,op=2,col=gr);k.q[-1].d=.72
    k.el((-PW/2+.0012,.0002,.0205),(.0062,.0088,.0030),R('z',-.35)@R('x',-.25),k=.0006,col=nl)
    0 and grease(k,[(PW/2+.012,-.006,.004),(PW/2+.013,-.034,.002),(PW/2+.004,-.052,.014),(PW/2+.012,-.078,.004),(-PW/2-.020,-.030,.008),(-PW/2-.008,-.012,.016),(-PW/2-.018,-.055,.002)])
    for i in(0,1,2,3):pass
    g.add('肤',oil(k.mesh((-.12,-.19,-.10),(.075,.030,.035),.00115),1))
    vy=hs/2-hs*575/2200;tip=np.array([-PW/2+(PW-.004)*325/1080+.004,vy-.004,.0095]) # 指尖落在播放键上
    k=Clay();b=np.array([.078,-.085,.040]);fin(k,[b,(.052,-.036,.052),(.028,.002,.040),tuple(tip+[.0060,-.0065,.0035])],[.0140,.0112,.0103,.0086]);k.el(tuple(b+[.018,-.020,-.002]),(.034,.036,.024),k=.02,col=sk)
    for i,(dx,dy) in enumerate(((.012,-.006),(.024,-.018),(.033,-.032))):c=b+[dx+.006,dy,.006];fin(k,[c,c+[-.026,.026,.006],c+[-.034,.012,-.016],c+[-.018,-.004,-.022]],[.0140,.0125,.0118,.0105])
    fin(k,[b+[-.004,-.040,-.006],b+[-.034,-.024,-.012],b+[-.046,.000,-.012]],[.0165,.0130,.0105]);k.cap(tuple(b+[.028,-.040,-.004]),tuple(b+[.095,-.12,.02]),.031,.033,k=.03,col=sk)
    dd=nz(tip+[.006,-.0065,.0035]-np.array([.028,.002,.040]));k.el(tuple(tip+[.0062,-.0066,.0122]),(.0056,.0082,.0030),R('z',np.arctan2(-dd[0],dd[1]))@R('x',-.75),k=.0006,col=nl)
    0 and grease(k,[(.036,-.008,.052),(.050,-.030,.064),(.066,-.060,.054),(.084,-.066,.062),(.095,-.10,.060),(.044,-.022,.060),(.020,.010,.047)])
    g.add('肤',oil(k.mesh((-.05,-.23,-.02),(.21,.075,.095),.00115),5))
    # 黄工装袖口
    def sleeve(a,b,r0,r1,sd):
        a,b=np.asarray(a,float),np.asarray(b,float);n=60;P=a+(b-a)*np.linspace(0,1,n)[:,None];rr=np.linspace(r0,r1,n)+.0022*np.sin(np.linspace(0,1,n)*38+sd)+.0015*np.sin(np.linspace(0,1,n)*71);rr[:5]+=.002;m=tube(P,rr,64);m.v=m.v+m.n*(.0013*np.sin(m.v[:,[0]]*170+sd)*np.sin(m.v[:,[1]]*140+m.v[:,[2]]*120));g.add('人布',m,'#e8a51c')
    sleeve((-.034,-.128,-.042),(-.085,-.40,-.09),.043,.062,1);sleeve(b+[.050,-.066,.006],b+[.24,-.34,.09],.043,.064,3)
    # 背景：湿台阶、积水、他的膝盖和胶靴
    y=.0
    for i in range(5):s.b('水泥',3.4,.16,.36,0,.30-i*.15-.08,.12-i*.34,bv=.012,wear=1.3,c=(.42,.46,.54))
    s.add('水泥',quad((-4,-.38,-1.4),(8,0,0),(0,0,-7),1,(8,7)),(.55,.58,.62));s.add('湿',quad((-4,-.372,-1.55),(8,0,0),(0,0,-6)))
    for x,z in((-.25,-.14),(.42,-.52),(-.62,-.80),(.10,-1.16)):
        a=np.linspace(0,2*PI,50);r_=.22*(1+.25*np.sin(a*3+x*9)+.12*np.sin(a*5));yy=.302-round((.12-z)/.34)*.15;P=[[x,yy,z]]+[[x+r_[j]*1.5*np.cos(a[j]),yy,z+r_[j]*.5*np.sin(a[j])] for j in range(50)];s.add('湿',Mesh(P,[[0,1,0]]*51,np.array(P)[:,[0,2]],[[0,j+2 if j<49 else 1,j+1] for j in range(50)]),'#56606c')
    for e in(-1,1):
        k=Clay();k.cap((e*.24,.42,.42),(e*.255,.38,.02),.080,.068,col=(*hexc('#26324a'),1));k.cap((e*.255,.38,.02),(e*.22,.18,-.03),.072,.058,k=.03,col=(*hexc('#26324a'),1));m=RN.crease(k.mesh((e*.24-.14,.08,-.15),(e*.24+.14,.56,.5),.004),7+e,.004);s.add('人布',m);0
    q=np.random.default_rng(3)
    for i in range(26):n_=q.integers(0,4);zz=.12-n_*.34+q.uniform(-.1,.1);s.add('路灯影' if i%3 else '红灯影',lathe([(0,-.004),(.010,0),(0,.004)],14),None,T(q.uniform(-.62,.62),.306-n_*.15,zz)@Sc(1,1,1.8))
    s.flush();L.grime(C.c_float(.6));sky((.09,.11,.15),(.20,.27,.40),0.);sph_light((-1.3,2.2,-1.6),.10,(1.,.66,.34),330,0);sph_light((1.8,1.9,.2),.12,(.45,.62,1.),130,0);rect_light((0,.80,.18),(.03,0,0),(0,.02,.04),(.85,.92,1.),2.2) if 0 else None
    return SP_
if __name__=='__main__':
    k=sys.argv[1];W_,H_,SPP=map(int,sys.argv[2:5]);RN.BELT=0;t0=time.time();start();basemats()
    S=sceneA() if k=='A' else sceneB() if k=='B' else sceneP('voice' if k=='P' else 'back')
    L.neeall(1);print(L.build(),'三角形 %.0f秒'%(time.time()-t0),flush=True);e,t,fv,ap,fd,ex=cam(S)
    a=shoot(e,t,fv,W_,H_,SPP,ap,fd,seed=int(os.environ.get('SEED',1)))
    if 'SEED' in os.environ:np.savez(f'{HERE}/raw_{k}_{os.environ["SEED"]}.npz',*[q.astype(np.float32 if i==0 else np.float16) for i,q in enumerate(a)],ex=ex)
    else:cv2.imwrite(f'{HERE}/../zc/{k}.jpg',crisp(film(clean(a,.5,6),ex*1.02,bloom=.05,sat=1.06),.8)[...,::-1],[1,95])
