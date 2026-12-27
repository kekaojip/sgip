# -*- coding: utf-8 -*-
"""动作库：按名字叫，每样都是全身的。先 import guge，再 dongzuo.走(a,t,...)。
a 是 guge.Ren。t 是开始的秒。每个动作返回做完的秒，好接下一个。朝向：0 朝镜头，90 朝右，180 背对，-90 朝左。
手的位置（右手，左手把第一个数反过来）：(横, 前, 高)，以脖子为原点，单位是身高的 1/185：垂着 (23,5,-51)，叉腰高度 -40，胸口 -20，肩 0，头顶 +75。
写新动作记三条：先往反方向收一点再去；身子先动、手后到；做完有个停不住的余劲（弹簧会自己给）。"""
import math,numpy as np
def V3(k,p):return ((p[0] if k=='R' else -p[0]),p[1],p[2])
other=lambda k:'L' if k=='R' else 'R'
def shou(a,t,k,p,ramp=.16):a.k(t,ramp,**{k:V3(k,p)});return a
def _go(a,t): # 现在朝哪
    r=a.turn[0][1]
    for q,g,d in sorted(a.turn[1:]):
        if q<=t:r=g
    return r
def 近手(a,t):return 'L' if math.sin(math.radians(_go(a,t)))>.12 else 'R' # 离镜头近的那只，做动作看得见
def dir_(dx,dz=0.):return math.degrees(math.atan2(dx,-dz))
# ---- 走 ----
def 走(a,t,dx,dz=0.,v=1.05,end=None):
    d=max(.5,math.hypot(dx,dz)/v);r=dir_(dx,dz);a.rumo(t-.10,r,.26);a.move(t,d,dx,dz,min(.3,.28/d),min(.3,.30/d));a.k(t,.2,fr=2);a.k(t+d-.1,.3,fr=0)
    if end is not None:a.rumo(t+d-.12,end,.3)
    return t+d
def 快走(a,t,dx,dz=0.,v=2.1,end=None):
    d=max(.45,math.hypot(dx,dz)/v);r=dir_(dx,dz);a.rumo(t-.08,r,.2);a.k(t-.14,.1,fr=-5,ag=.12);a.k(t+.02,.18,fr=9,ag=.05);a.move(t,d,dx,dz,min(.38,.32/d),min(.3,.24/d));a.k(t+d-.12,.25,fr=0,ag=0)
    if end is not None:a.rumo(t+d-.1,end,.3)
    return t+d
def 急停(a,t,dx,dz=0.,v=2.4): # 冲过去，一脚刹住，身子往前栽一下，手甩开找平衡
    d=max(.5,math.hypot(dx,dz)/v);r=dir_(dx,dz);a.rumo(t-.08,r,.2);a.k(t,.15,fr=11);a.move(t,d,dx,dz,min(.42,.34/d),.14);e=t+d;a.k(e-.30,.05,lead=18);a.k(e+.12,.05,lead=0);a.k(e-.14,.10,fr=-13,ag=.26,wide=3);shou(a,e-.10,'R',(38,14,-22),.10);shou(a,e-.08,'L',(36,16,-14),.10);a.k(e+.16,.18,fr=10,ag=.25);a.k(e+.42,.25,fr=0,ag=.05,wide=0);a.rest(e+.48,.3,'R','L');return e+.6
def 转身就走(a,t,dx,dz=0.,v=1.5): # 头先甩过去，肩跟上，最后脚才动
    r=dir_(dx,dz);a.k(t-.12,.1,to=-14,ag=.14);a.k(t+.06,.16,to=16,ag=.05);a.k(t+.40,.25,to=0,ag=0);a.rumo(t,r,.34);d=max(.6,math.hypot(dx,dz)/v);a.move(t+.24,d,dx,dz,min(.35,.25/d),min(.3,.25/d));return t+.24+d
def 后退(a,t,dx,dz=0.,d=.42): # 后退半步：脸还对着那边，重心往后，手挡在身前
    a.k(t-.08,.08,fr=6,ag=.10);a.k(t+.02,.12,fr=-9,ag=.20);shou(a,t+.03,'R',(20,24,-14),.12);shou(a,t+.06,'L',(20,20,-22),.12);a.shou(t+.02,'R','zhang').shou(t+.05,'L','zhang');a.move(t,d,dx,dz,.12,.3,back=True);a.k(t+d+.15,.3,fr=-3,ag=.05);return t+d
def 吓退(a,t,dx,dz=0.,d=.55,face='teeth'): # 先往前一缩，再整个人弹开，两只手炸开，连退两步才站稳
    a.k(t-.10,.09,ag=.26,fr=9,nod=.1);shou(a,t-.08,'R',(10,16,-24),.09);shou(a,t-.08,'L',(10,16,-24),.09);a.k(t+.02,.10,fr=-20,ag=.10,nod=-.16,wide=5);shou(a,t+.02,'R',(36,30,-2),.10);shou(a,t+.04,'L',(34,32,-10),.10);a.shou(t,'R','zhang').shou(t,'L','zhang');a.k(t,.05,alt=6);a.k(t+.10,.10,alt=0);a.move(t+.02,d,dx,dz,.10,.45,back=True);a.biao(t+.02,eyes='wide',mouth=face,brow=1.);a.k(t+.34,.16,ag=.36,fr=-8);a.k(t+.62,.3,ag=.16,fr=-7,wide=2);shou(a,t+.50,'R',(24,24,-10),.26);shou(a,t+.54,'L',(22,22,-24),.26);return t+d+.3
# ---- 手上的 ----
def 指(a,t,k=None,up=0.,hold=.9):
    k=k or 近手(a,t)
    # 指人：先往后抽，再一把戳出去，肩膀送出去，后脚蹬
    s=1 if k=='R' else -1;shou(a,t-.16,k,(22,-6,-14),.12);a.k(t-.16,.12,to=16*s,fr=-5);a.shou(t-.04,k,'point');shou(a,t,k,(8,50,-2+up),.08);a.k(t,.08,to=-20*s,fr=11);shou(a,t,other(k),(27,-12,-42),.14);a.k(t,.10,wide=4);a.k(t+hold,.3,to=0,fr=0,wide=0);a.rest(t+hold,.28,'R','L');a.shou(t+hold+.1,k,'open');return t+hold+.35
def 拍桌(a,t,p,k=None,both=False):
    k=k or 近手(a,t)
    # p 桌面上那一点（世界坐标）。手抡过头顶再砸，身子压下去，震一下
    s=1 if k=='R' else -1;ks='RL' if both else k
    for q in ks:shou(a,t-.50,q,(46,-12,48),.24);a.shou(t-.05,q,'palm')
    a.k(t-.50,.26,fr=-14,ag=-.05,to=12*s*(not both));q0=p
    for i,q in enumerate(ks):a.an(t-.07,q,(p[0]+(.16 if q=='R' else -.16)*both,p[1],p[2]),1,.07)
    a.k(t-.07,.08,fr=20,ag=.22,to=-8*s*(not both));a.dou(t,t+.16,1.3);a.k(t+.18,.2,fr=14,ag=.12);return t+.3
def 松手(a,t,k='R',ramp=.22):
    for q in k:a.k(t,ramp,**{'w'+q:0});a.rest(t,ramp,q);a.shou(t+.05,q,'open')
    a.k(t,.3,fr=0,ag=0,to=0);return t+ramp
def 甩袖(a,t,k=None):
    k=k or other(近手(a,t))
    # 手先兜到另一边，再横着甩出去，身子跟着拧
    s=1 if k=='R' else -1;shou(a,t-.24,k,(-16,20,-20),.16);a.k(t-.24,.16,to=26*s,fr=4,ag=.12);shou(a,t,k,(48,2,-16),.10);a.k(t,.10,to=-24*s,fr=-7,ag=0,cab=8*s);shou(a,t+.02,other(k),(20,-10,-44),.12);a.k(t+.34,.25,to=0,fr=0,cab=0);a.rest(t+.42,.3,'R','L');return t+.7
def 接(a,t,k,p,shape='grab'): # 接东西：眼睛先看见，手伸出去等，碰到以后手和膝盖往下一沉
    a.kan(t-.45,p);a.k(t-.30,.18,ag=.10,fr=5);a.an(t-.26,k,p,1,.22);a.shou(t-.30,k,'zhang');a.shou(t,k,shape);a.k(t,.08,ag=.34,fr=9);a.k(t,.10,**{'w'+k:0});shou(a,t,k,(20,30,-34),.10);shou(a,t+.16,k,(17,30,-16),.18);a.k(t+.18,.2,ag=.02,fr=0);a.kan(t+.7,None);return t+.4
def 捡(a,t,k,p,d=.42): # 蹲下去，手按到地上那一点，捏住，再起来。起来以后手里还捏着
    a.kan(t-.12,p);a.k(t-.10,.12,fr=-3);a.k(t,.24,ag=.84,fr=12,wide=5);shou(a,t+.04,other(k),(21,22,-40),.22);a.shou(t+.10,k,'zhang');a.an(t+.10,k,p,1,.24);a.shou(t+d,k,'grab');u=t+d+.10;a.k(u,.10,ag=1.);a.k(u+.06,.24,ag=0,fr=0,wide=0);a.k(u,.22,**{'w'+k:0});shou(a,u,k,(15,30,-16),.24);a.rest(u+.05,.3,other(k));a.kan(u+.12,None);return u+.38
def 挥剑(a,t,k=None,up=True):
    k=k or 近手(a,t)
    # 剑从肩后抡过头顶，斜着劈到另一边，弓步压下去。手里先挂好剑（item）
    s=1 if k=='R' else -1;a.item=[(q0,k0,f,(lambda T,g=g:(g+30*(T<t)-34*(T>=t+.04)) if t-.4<T<t+.75 else g) if k0==k and not callable(g) and f else g) for q0,k0,f,g in a.item];a.shou(t-.4,k,'grab');shou(a,t-.42,k,(26,-14,44) if up else (-20,16,-30),.24);a.k(t-.42,.24,to=30*s if up else -34*s,fr=-13,ag=.10);shou(a,t-.40,other(k),(18,30,-6),.2);shou(a,t,k,(6,44,14),.07);a.k(t-.02,.09,to=-10*s,fr=8,wide=7);shou(a,t+.07,k,(-8,42,-40) if up else (44,8,26),.08);a.k(t+.06,.10,to=-34*s if up else 28*s,fr=20,ag=.34);shou(a,t+.04,other(k),(34,-12,-20),.12);a.k(t+.62,.3,to=0,fr=2,ag=.06,wide=2);shou(a,t+.62,k,(26,18,-34),.3);a.rest(t+.66,.3,other(k));return t+1.
def 掐诀(a,t,k=None):
    k=k or 近手(a,t)
    s=1 if k=='R' else -1;shou(a,t-.18,k,(22,2,-34),.14);a.k(t-.18,.14,to=12*s,ag=.10);a.shou(t,k,'jue');shou(a,t,k,(9,33,4),.10);a.k(t,.12,to=-9*s,fr=3,ag=0);shou(a,t+.02,other(k),(17,-8,-36),.2);return t+.3
# ---- 身子的大动作 ----
def 跪(a,t,bow=True): # 膝盖一软，先下去一条腿，手撑住
    a.k(t-.12,.12,ag=.16,fr=8);a.k(t,.20,kn=1.,ag=0,fr=10);a.dou(t+.24,t+.34,1.);shou(a,t+.02,'R',(18,20,-34),.2);shou(a,t+.04,'L',(18,18,-38),.2)
    if bow:shou(a,t+.38,'R',(5,26,-20),.18);shou(a,t+.38,'L',(5,27,-20),.18);a.k(t+.40,.22,fr=26,nod=.30);a.shou(t+.4,'R','fist')
    return t+.7
def 起身(a,t):a.k(t-.10,.1,fr=20);a.k(t,.34,kn=0,sit=0,ag=0,fr=0,nod=0,wide=0);a.k(t+.02,.08,ag=.2);a.k(t+.2,.25,ag=0);a.rest(t+.10,.3,'R','L');a.shou(t+.1,'R','open').shou(t+.1,'L','open');return t+.5
def 跌坐(a,t,dx=0.,dz=0.): # 两手往后找地，屁股着地弹一下
    a.k(t-.06,.08,fr=-14,ag=.2);shou(a,t,'R',(34,6,8),.10);shou(a,t+.02,'L',(34,2,2),.10);a.shou(t,'R','zhang').shou(t,'L','zhang');a.move(t,.34,dx,dz,.1,.3,back=True);a.k(t+.08,.18,sit=1.,ag=0,fr=-12);shou(a,t+.20,'R',(27,-22,-46),.12);shou(a,t+.22,'L',(27,-22,-46),.12);a.dou(t+.30,t+.42,1.6);a.k(t+.34,.12,sit=.90,nod=.22);a.k(t+.48,.14,sit=1.,nod=0);a.biao(t+.02,eyes='wide',mouth='o',brow=1.);return t+.7
def 扑(a,t,dx,dz=0.,p=None,k='RL',h=22.): # 蹲→蹬地飞出去→落地一沉。p 要抓住的点
    d=max(.42,math.hypot(dx,dz)/3.4);a.rumo(t-.4,dir_(dx,dz),.25);a.k(t-.36,.24,ag=.70,fr=20)
    for q in 'RL':shou(a,t-.34,q,(24,-22,-34),.22);a.shou(t-.05,q,'zhang')
    a.k(t-.02,.10,ag=0,fr=30);a.k(t,d*.45,alt=h);a.k(t+d*.5,d*.5,alt=0);a.move(t-.02,d,dx,dz,.12,.12,back=True)
    for q in k:
        if p is not None:a.an(t+.02,q,p,1,.16)
        else:shou(a,t,q,(13,48,8),.12)
    a.k(t+d-.02,.09,ag=.62,fr=14);a.k(t+d+.24,.3,ag=.10,fr=4);return t+d+.4
def 跳(a,t,h=26.,d=.5):a.k(t-.20,.16,ag=.55,fr=12);shou(a,t-.2,'R',(24,-18,-40),.16);shou(a,t-.2,'L',(24,-18,-40),.16);a.k(t,.08,ag=0,fr=0);shou(a,t,'R',(33,6,44),.12);shou(a,t,'L',(33,6,44),.12);a.k(t,d*.45,alt=h);a.k(t+d*.5,d*.5,alt=0);a.k(t+d-.02,.08,ag=.45);a.k(t+d+.16,.22,ag=0);a.rest(t+d,.3,'R','L');return t+d+.35
def 偷看(a,t,k=None,side=1):
    k=k or 近手(a,t)
    # 从东西后头探出半个身子，手扶着边，看一眼又缩回去一点
    a.k(t-.1,.14,ag=.14,to=-8*side,sway=-5*side);a.k(t+.08,.26,sway=17*side,inc=15*side,ag=.24,cab=9*side,wide=6);shou(a,t+.05,k,(15,24,-4),.2);a.shou(t,k,'palm');a.k(t+.70,.10,sway=9*side,inc=8*side);a.k(t+.86,.2,sway=17*side,inc=15*side);return t+1.1
def 凑近说(a,t,k=None,side=1):
    k=k or other(近手(a,t))
    # 交头接耳：身子歪过去，一只手挡着嘴
    a.k(t-.1,.12,inc=-4*side);a.k(t,.28,inc=16*side,fr=7,sway=8*side,cab=7*side);shou(a,t+.05,k,(11,27,26),.22);a.shou(t,k,'palm');a.biao(t+.3,mouth='talk',eyes='half');return t+.5
def 听(a,t,side=1):a.k(t,.24,cab=9*side,fr=5,nod=.05,to=6*side);a.k(t+.5,.1,nod=.24);a.k(t+.64,.14,nod=.04);a.k(t+.86,.1,nod=.20);a.k(t+1.,.2,nod=0);return t+1.2 # 听的人歪头、点两下
def 一惊(a,t):a.k(t-.05,.06,ag=.14);a.k(t+.02,.07,alt=5,fr=-7,nod=-.12);a.k(t+.10,.09,alt=0);shou(a,t,'R',(23,17,-22),.09);shou(a,t+.02,'L',(23,17,-22),.09);a.biao(t,eyes='wide',mouth='o',brow=1.);a.k(t+.3,.3,fr=-3,ag=.06);return t+.4
# ================= 小鸡排自己的 =================
# 用法：JI(c,'2j',T0=…,T1=…,x=…,z=…,**排(鸡_蹦(t1),鸡_指(t2),鸡_吓(t3)))。每样返回 (keys, 跳, 掉渣)
def 排(*A,start=()):
    k=list(start);h=[];c=[]
    for a in A:k+=a[0];h+=a[1];c+=a[2]
    return dict(keys=sorted(k,key=lambda q:q[0]),hop=sorted(h),crumbs=sorted(c))
def 鸡_蹦(t,n=2,h=.20): # 高兴，原地蹦
    k=[];H=[]
    for i in range(n):a=t+i*.44;k+=[(a-.12,dict(sq=.88,hy=6,ry=22,qy=22)),(a,dict(sq=1.16,hy=-2,rx=30,ry=-42,qx=-28,qy=-42,rot=7*(-1)**i,eo=-1,sm=1.2,mo=.5)),(a+.32,dict(sq=.87,hy=5))];H.append((a,.32,h))
    return k+[(t+n*.44,dict(sq=1.,hy=0,rot=0,eo=1,mo=0,rx=26,ry=27,qx=-23,qy=27))],H,[t+.33]
def 鸡_吓(t): # 先缩成一团，再弹起来，渣掉一地
    return [(t-.10,dict(sq=.86,hy=7,eo=0,rx=8,ry=4,qx=-8,qy=4)),(t,dict(sq=1.24,hy=-3,eo=1,es=1.34,br=1.,sm=-.4,mo=.6,rot=-12,rx=40,ry=-32,qx=-38,qy=-30)),(t+.34,dict(sq=.88,hy=5,mo=.2)),(t+.50,dict(sq=1.,hy=2,rot=-7,rx=16,ry=2,qx=-14,qy=2)),(t+1.1,dict(es=1.,br=.4,rot=0,hy=0,rx=26,ry=27,qx=-23,qy=27))],[(t,.32,.22)],[t+.02,t+.34]
def 鸡_指(t,up=0.,hold=.8):return [(t-.18,dict(rot=-9,sq=.93,rx=8,ry=12,turn=.2)),(t,dict(rot=11,sq=1.07,rx=50,ry=-10-up,turn=.95,qx=-30,qy=16)),(t+.14,dict(sq=1.)),(t+hold,dict(rot=0,rx=26,ry=27,qx=-23,qy=27))],[],[]
def 鸡_探头(t,side=1):return [(t-.14,dict(rot=-7*side,hy=4)),(t,dict(rot=21*side,turn=.9*side,es=1.18,lx=4*side,hy=0,rx=14,ry=-6,qx=-14,qy=6)),(t+.62,dict(rot=12*side)),(t+.80,dict(rot=23*side,br=.7)),(t+1.3,dict(rot=0,es=1.,lx=0,br=0,rx=26,ry=27,qx=-23,qy=27))],[],[]
def 鸡_掏书(t):return [(t-.20,dict(rot=7,hy=5,rx=10,ry=30,ly=4,turn=.1)),(t,dict(pg=1.,rot=-5,hy=-2,sq=1.07,ly=0,turn=.3)),(t+.18,dict(sq=1.,rot=0,hy=0,sm=1.))],[],[t-.02]
def 鸡_抖(t): # 抖掉一身渣，像小狗甩水
    return [(t+i*.11,dict(rot=24*(-1)**i,sq=1.04 if i%2 else .95,eo=0,rx=34,ry=8,qx=-32,qy=8)) for i in range(6)]+[(t+.66,dict(rot=0,sq=1.,eo=1,rx=26,ry=27,qx=-23,qy=27))],[],[t+.05,t+.22,t+.38]
def 鸡_摊手(t,hold=.7):return [(t-.12,dict(hy=5,sq=.92,rx=14,ry=16,qx=-14,qy=16)),(t,dict(hy=-2,sq=1.05,rx=44,ry=-2,qx=-42,qy=-2,rot=6,br=.9,sm=-.2)),(t+hold,dict(hy=0,sq=1.,rot=0,rx=26,ry=27,qx=-23,qy=27,br=0,sm=.9))],[],[]
def 鸡_瘫(t):return [(t-.1,dict(sq=1.1,rot=4)),(t,dict(sq=.80,hy=13,rot=-10,eo=.35,sm=-.5,rx=36,ry=22,qx=-34,qy=22)),(t+.2,dict(sq=.88)),(t+.34,dict(sq=.83))],[],[t+.04]
