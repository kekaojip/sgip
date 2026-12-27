# -*- coding: utf-8 -*-
"""《厉飞雨》整片补的三个场景：TH 逃回来的山路（身后七玄门着火）/ XG 傍晚溪边（跟 XE 同一块平石，前一天）/ CQ 喜堂；
三身衣服：lfyp 一身破烂 / lfyx 喜服 / xiux 新娘。import 在 xiuer、changlfy3 之后"""
import math,numpy as np
import real,setsyr,real3d as R3,people
from changjing import reg,decal,tx
from real3d import B,M,box,cyl,E,H,cylm,sph,tube
from xijing import luan,lun,shu,gu,ping,RN
from changlfy import yuanshan,caodi
from ink import mix
import xiuer
from jingren2 import ren,fu,dai,LK,yun
from jingren import C_,lfy_f,lfy_b,mei
SF='Noto Serif CJK SC'
# ================= 逃回来的山路 =================
FW=((-3.4,30.,3.1,1.5),(.2,33.,4.6,2.0),(3.6,30.,3.4,1.6),(6.6,34.,4.4,1.5),(-6.6,35.,3.9,1.4)) # 着火的房子：x,z,屋脚高,大小
def dian(b,x,y,z,k): # 山上的殿：台基、红柱、两层翘檐
    box(b,x-1.0*k,x+1.0*k,y-2.2,y,z-.6*k,z+.6*k,43,'#8a7a6c',.02); box(b,x-.8*k,x+.8*k,y,y+.72*k,z-.42*k,z+.42*k,42,'#5a3226',.01); [cyl(b,x+q*k,z-.46*k,.05*k,y,y+.75*k,48,'#8e2f22') for q in(-.8,-.4,0,.4,.8)]
    b.put(M('thr',lambda:R3.roofm(4,1.,.55,.2),55),(x,y+.70*k,z),.785,1.42*k,tint=H('#3a4450'),sy=1.1*k); box(b,x-.45*k,x+.45*k,y+1.10*k,y+1.42*k,z-.28*k,z+.28*k,42,'#5a3226',.01); b.put(M('thr',lambda:R3.roofm(4,1.,.55,.2),55),(x,y+1.38*k,z),.785,.86*k,tint=H('#3a4450'),sy=.9*k)
def taolu():
    b=B(); r=RN(101); R3.top_(b,'plain')
    for i in range(26): z=3.+i*.36; x=.35*math.sin(i*.45); [b.put(M(('bs',int(r.integers(4))),lambda:R3.rockm(1),41),(x+u+r.normal(0,.08),-.055,z),r.uniform(0,6),r.uniform(.20,.30),tint=np.array(H('#a8927c'))*r.uniform(.85,1.1),sy=.13) for u in(-.42,0,.42)]
    # 对面山头，七玄门的殿
    for i,(x,z,k,y) in enumerate(((0,37,11.,-2.6),(-8,39,8.,-2.),(8.4,39,8.6,-2.),(-3.6,33,4.6,-1.2),(4.6,33,5.2,-1.4))): b.put(M(('ln',(3,5,6)[i%3]),lambda i=i:luan((3,5,6)[i%3]),41),(x,y,z),i*1.3,k,tint=np.array(H('#8a7468')),sy=k*.95)
    for x,z,y,k in FW: dian(b,x,y,z,k)
    for x,z,s,k,f in((-5.2,8.8,.95,0,1),(5.4,8.4,.92,1,-1),(-7.6,12.4,1.15,2,1),(7.8,12.8,1.2,0,-1)): R3.pine(b,x,z,s,k,0.,f)
    # 路边一块界石
    box(b,2.62,3.22,0,1.42,8.10,8.32,41,'#b5a692',.04); box(b,2.50,3.34,0,.14,8.0,8.42,41,'#9a8b78',.03); decal(b,'jieshi2','<rect width="200" height="460" fill="#b5a692"/>'+''.join(tx(100,136+i*138,124,ch,'#9c1f18',900,SF) for i,ch in enumerate('七玄门')),200,460,2.92,.80,8.09,.50,1.15,57,1.,d=420)
    caodi(b,lambda x,z:abs(x-.2)>1.1 and (x/8.6)**2+((z-6.4)/6.8)**2<1,2600,102)
    for i,(x,z,k) in enumerate(((-3.2,7.2,.5),(-3.7,6.3,.28),(4.1,6.4,.4),(-5.6,7.4,.6))): b.put(M(('rk9',i%4),lambda i=i:R3.rockm(i%4),41),(x,k*.25,z),i*1.7,k,tint=np.array(H('#a08c7c')))
    yuanshan(b,((-34,66,5.8,1.1,-12),(-22,90,6.8,1.2,-14),(24,92,6.6,1.3,-14),(38,70,6.2,1.1,-12))); return b
THL=dict(setsyr.PKN); reg('TH',taolu,'THL',E((-.70,.36,-.62),(5.0,3.1,1.75),'#4a5c94','#d88a68','#ffb878','#ffb060','#e8a080',fogd=.0050,ctop=-3.0,cden=1.,expo=1.02,sk=.92,gk=.9,cl=1.),THL,((.58,.64,.74),(.22,.31,.42),(.14,.24,.36),None),.60)
# ================= 傍晚溪边 =================
XGL=dict(setsyr.PKN); reg('XG',gu,'XGL',E((-.74,.26,-.54),(5.0,3.1,1.7),'#4a68a8','#c89cb0','#ffcf9c','#ffb878','#e8b8a4',fogd=.0070,ctop=-60.,cden=0.,expo=1.04,sk=.92,gk=.9,cl=1.),XGL,((.62,.64,.72),(.20,.30,.42),(.14,.24,.36),None),.58)
# ================= 喜堂 =================
def yuanzhuo(b,X,Z,c='#8e2a20'): # 铺红布的圆桌，桌高 .60
    b.put(M('xzhuo',lambda:lun([(.001,0),(.60,0),(.64,.10),(.69,.40),(.72,.58),(.70,.60),(.001,.60)],100,90),57),(X,0,Z),tint=H(c)); b.put(M('xzb',lambda:tube([(.715*math.cos(a),0,.715*math.sin(a)) for a in np.linspace(0,6.283,50)],[.014]*50,(1,1,1),8,120),53),(X,.575,Z),tint=H('#e2b04a'))
def deng_(b,x,y,z,k=.85): # 圆灯笼
    b.put(M('dl_',lambda:lun([(.001,-.17),(.10,-.17),(.19,-.09),(.215,0),(.19,.09),(.10,.17),(.001,.17)],60,50),57),(x,y,z),0,k,tint=np.array(H('#ff6a44'))*1.0); [b.put(M(('dlg',s),lambda s=s:cylm(.105,.105,.035,40),53),(x,y+s*.17*k-.015,z),0,k,tint=H('#e2b04a')) for s in(-1,1)]; cyl(b,x,z,.008,y+.17*k,y+.62,48,'#5a2a1a'); [b.put(M('dls',lambda:tube([(0,0,0),(0,-.26,0)],[.009,.004],(1,1,1),6,8),57),(x+u,y-.17*k,z),0,1.,tint=H('#e0402c')) for u in(-.03,0,.03)]
def xitang():
    b=B(); r=RN(111); X,Zb,Hh=4.4,9.4,3.9
    [box(b,x,x+1.0-.012,-.05,0,z,z+1.0-.012,41,tuple(np.array(H('#c0a688'))*r.uniform(.84,1.08)),.012) for x in np.arange(-6,6,1.) for z in np.arange(-3,10,1.)]
    box(b,-5.6,5.6,.0,.012,5.55,6.75,57,'#b3241c',.004); [box(b,-5.6,5.6,.012,.016,z,z+.05,57,'#e2b04a',.002) for z in(5.62,6.63)] # 横着铺的红毯
    box(b,-X-.3,X+.3,-.1,Hh+.3,Zb+.07,Zb+.25,42,'#4a2e20',.01); [box(b,*sorted((q*(X+.07),q*(X+.25))),-.1,Hh+.3,2.4,Zb+.2,42,'#4a2e20',.01) for q in(-1,1)]
    for x in np.arange(-X,X,.34): box(b,x,x+.332,0,Hh,Zb,Zb+.08,42,tuple(np.array(H('#a87850'))*r.uniform(.88,1.1)),.008,ax=1)
    for s in(-1,1): [box(b,*sorted((s*X,s*(X+.08))),0,Hh,z,z+.332,42,tuple(np.array(H('#a87850'))*r.uniform(.88,1.1)),.008,ax=1) for z in np.arange(2.6,Zb,.34)]
    box(b,-X-.2,X+.2,Hh,Hh+.1,2.4,Zb+.2,42,'#7a4e34',.01); box(b,-X,X,3.35,3.60,8.28,8.50,50,'#8a2c20',.02)
    for x in(-3.1,3.1): cyl(b,x,8.4,.15,.12,Hh,50,'#a8301f'); b.put(M('chu',lambda:lun([(.001,0),(.25,0),(.25,.05),(.21,.10),(.19,.14),(.001,.14)],60,40),41),(x,0,8.4),tint=H('#c8b898'))
    # 正墙大红布，囍字
    s='<rect width="900" height="760" fill="#b8221a"/><rect x="22" y="22" width="856" height="716" fill="none" stroke="#e8b84a" stroke-width="12"/><circle cx="450" cy="380" r="292" fill="none" stroke="#e8b84a" stroke-width="12"/>'+tx(450,560,470,'囍','#ffd566',900,SF); decal(b,'xi',s,900,760,0,2.08,Zb-.03,2.50,2.11,57,1.,d=520)
    for s in(-1,1): # 梁上搭的红绸，中间一朵花
        for j in range(2): x0=s*(.0+1.55*j); P=[(x0+s*1.55*u,3.42-.62*math.sin(math.pi*u),8.18) for u in np.linspace(0,1,14)]; b.put(M(('hc',s,j),lambda P=P:tube(P,[.05+.075*math.sin(math.pi*u) for u in np.linspace(0,1,14)],(1,1,1),16,60),57),tint=H('#cc2a20'))
    for x in(-1.55,0,1.55): [b.put(M('hh',lambda:sph(14,14,sc=(1,1,.7)),57),(x+.12*math.cos(a)*(a<9),3.40+.12*math.sin(a)*(a<9),8.10-.04*(a>9)),a,.095,tint=H('#d83426' if a<9 else '#f0a030')) for a in list(np.linspace(0,6.283,7)[:-1])+[9.5]]
    # 供桌、红烛
    box(b,-1.35,1.35,0,.84,8.55,9.15,42,'#7a3020',.02); box(b,-1.45,1.45,.84,.91,8.48,9.22,50,'#96382a',.02)
    for x in(-1.05,1.05): b.put(M('zt',lambda:lun([(.001,0),(.085,0),(.09,.02),(.03,.05),(.022,.14),(.05,.17),(.055,.18),(.001,.18)],40,40),53),(x,.91,8.75),0,1.2,tint=H('#d8a63c')); b.put(M('lz2',lambda:cylm(.045,.042,.40,30),57),(x,1.12,8.75),tint=H('#e03a28'))
    for x,c in((-.45,'#e8963c'),(.45,'#d8503a')): b.put(M('pan2',lambda:lun([(.001,.01),(.08,.012),(.15,.045),(.156,.052),(.09,.0),(.001,.0)],60,40),50),(x,.91,8.75),0,1.2,tint=H('#f0ece0')); [b.put(M('cai2',lambda:sph(18,26,.05,2),57),(x+.07*math.cos(i*1.57)*(i<4),.965+.075*(i==4),8.75+.07*math.sin(i*1.57)*(i<4)),i,.052,tint=np.array(H(c))*(.9+.05*i)) for i in range(5)]
    # 左边一桌：两个同门坐里头，靠红毯的凳子空着，摆好了碗筷和酒
    X1,Z1=-2.45,7.55; yuanzhuo(b,X1,Z1); yuanzhuo(b,2.55,7.75)
    for x,z in((-2.45,6.76),(-3.42,7.75),(-1.56,7.95),(1.62,7.9),(3.45,7.7)): b.put(M('deng4',lambda:lun([(.001,0),(.13,0),(.15,.03),(.12,.16),(.15,.30),(.185,.32),(.185,.345),(.001,.345)],50,40),50),(x,0,z),tint=H('#c07a4c'))
    b.put(M('dianz',lambda:lun([(.001,0),(.19,0),(.215,.03),(.19,.065),(.001,.075)],50,30),57),(-2.45,.345,6.76),tint=H('#e0402c')) # 空着的凳子上放个红垫子
    b.put(M('wan2',lambda:lun([(.04,.0),(.05,.015),(.10,.07),(.105,.075),(.045,.022),(.001,.02)],50,30),50),(X1+.02,.605,Z1-.44),0,1.,tint=H('#f4f0e4')); b.put(M('bei2',lambda:lun([(.03,0),(.035,.01),(.06,.075),(.064,.078),(.03,.02),(.001,.018)],40,24),50),(X1+.24,.605,Z1-.42),0,1.15,tint=H('#f4f0e4')); b.put(M('jiu2',lambda:cylm(.050,.050,.004,30),50),(X1+.24,.675,Z1-.42),tint=H('#d8903a')); [box(b,X1-.21+u,X1-.198+u,.606,.616,Z1-.58,Z1-.28,48,'#8a4a2a',.003) for u in(0,.03)]
    decal(b,'ming','<rect width="150" height="230" fill="#c4281e"/><rect x="8" y="8" width="134" height="214" fill="none" stroke="#f0c860" stroke-width="6"/>'+tx(75,102,86,'韩','#ffe08a',900,SF)+tx(75,196,86,'立','#ffe08a',900,SF),150,230,X1+.0,.86,Z1-.22,.30,.46,57,1.,d=700)
    for x,z in((X1-.34,Z1+.12),(X1+.30,Z1+.20),(2.3,7.6),(2.85,7.9)): b.put(M('pan2',lambda:lun([(.001,.01),(.08,.012),(.15,.045),(.156,.052),(.09,.0),(.001,.0)],60,40),50),(x,.605,z),tint=H('#f0ece0')); [b.put(M('cai2',lambda:sph(18,26,.05,2),57),(x+.06*math.cos(i*2.1),.645,z+.06*math.sin(i*2.1)),i,.038,tint=H(('#c8602c','#8fb04a','#e0a83c')[int(x*7+9)%3])) for i in range(4)]
    for x,y,z in((-2.3,3.0,7.7),(2.3,3.0,7.7),(-3.75,2.75,6.9),(3.75,2.75,6.9)): deng_(b,x,y,z)
    return b
CQL=dict(setsyr.PKN); reg('CQ',xitang,'CQL',E((-.20,.25,-.95),(3.6,2.9,2.05),'#7a9ab8','#c8c4b8','#f0dcb8','#ffe2b0','#e0c8a0',fogd=0.,ctop=-60.,cden=0.,expo=1.22,sk=.66,gk=.3,cl=0.,lamps=[(-1.05,1.75,8.55,.60,.38,.20,.05),(1.05,1.75,8.55,.60,.38,.20,.05),(0,3.0,5.0,.95,.80,.60,.3)]),CQL,((.60,.65,.72),(.18,.31,.42),(.10,.20,.30),(0,1.7,8.6,(.20,.42,.66),.7)),.52)
# ================= 衣服 =================
C_['lfyp']=dict(C_['lfy']); C_['lfyx']=dict(C_['lfy'],cloth='#c4241c',light='#ee6a4c',belt='#7a1a16',tie='#f0c860',ku='#7a1e1c',xue='#2a2028',xb='#e0b050'); C_['lfyx']['jing']='wen'
def pof(P,O,ink,G,E): # 衣服划破、沾了灰
    lfy_f(P,O,ink,G,E); P('M-19 -90L-11 -84L-14 -80L-6 -76L-17 -78L-20 -83Z','#3a1418'); P('M12 -84L19 -80L15 -77L20 -72L11 -75Z','#3a1418'); P('M-20 -52L-12 -56L-14 -48L-7 -46L-16 -42Z','#3a1418'); P('M8 -50L15 -54L13 -47L19 -43L10 -43Z','#3a1418'); [O(x,y,q,q*.7,'#4a2a26',op=.40) for x,y,q in((-12,-92,6),(15,-90,5),(-4,-50,7),(20,-48,5))]
    P('M-26 -41L-20 -33L-15 -40L-9 -32L-3 -39L4 -31L10 -39L17 -33L24 -41Z','#2a1014',op=.85)
def huim(k): # 脸上两道灰
    def f(P,O,ink,G,E): mei(k)(P,O,ink,G,E); P('M-25 13C-20 9 -12 10 -9 14C-13 19 -22 19 -25 13Z','#5a4640',op=.55); P('M24 16C28 12 33 12 35 15C32 20 26 21 24 16Z','#5a4640',op=.45); P('M-14 -20l9 4M-13 -16l6 3',None,'#5a4640',2.2,.45)
    return people._n(f,'hui'+k)
LK['lfyp']=dict(front=pof,beltItems=lfy_b,faceExtra=huim('ping'))
def honghua(P,O,G,E): # 胸前大红花，绸带斜挎
    P('M-20 -96C-8 -90 8 -82 21 -70L18 -63C6 -76 -10 -84 -22 -88Z','#e8402e'); P('M-20 -95C-8 -89 8 -81 20.4 -69.6',None,'#ffb090',1.1,.8); P('M0 -78C-5 -68 -7 -60 -6 -50L0 -53L3 -48C3 -58 4 -68 5 -76Z','#c42a1e')
    for i in range(7): a=i*.898; O(2+8.6*math.cos(a),-84+8.2*math.sin(a),6.,5.6,'#b81e16'); O(1.4+8.4*math.cos(a),-84.8+8.*math.sin(a),5.,4.6,'#f0503a')
    O(2,-84,5.4,5.2,'#ffcf5a'); O(1.2,-85,3.,2.8,'#fff0b8')
LK['lfyx']=dict(front=fu('lfyx','#c4241c','#f07a5a','#6a0e14','#e2b04a','#fff0b8','#fff4e4','#7a1614','#9a221c','#f0c860',yun('#f0c860',((-15,-74,.8),))),beltItems=dai('lfyx','#7a1a16','#b8402e','#3a0a0c','#f0c860',False,honghua),faceExtra=mei('ping'))
ren('xiux','#cc2a22','#f47a5c','#8a1814','#2a2226','#ffe08a','bian2','wen','#d8c0b0','#8a1814','#f0c860')
def guan_(P,O,ink,G,E): # 新娘：弯眉，额前金花冠，两边垂珠
    xiuer.lianx(P,O,ink,G,E); P('M-34 -30C-20 -46 24 -48 40 -28L37 -22C22 -38 -18 -36 -31 -23Z','#a86a14'); P('M-33 -30.6C-20 -46 24 -48 39 -28.6L37.4 -25.6C22 -41 -18 -39 -31.6 -27Z','#ffd768')
    for x,y,q in((3,-42,7.2),(-14,-39,5.2),(20,-39,5.2)): [O(x+q*.75*math.cos(a),y+q*.75*math.sin(a),q*.55,q*.55,'#e23a2a') for a in np.linspace(0,6.283,6)[:-1]]; O(x,y,q*.46,q*.46,'#fff0b0')
    for s,x in((-1,-33),(1,39)): [O(x+s*.8*i,-20+i*5.4,2.1,2.1,'#ffd768' if i%2 else '#fff6dc') for i in range(6)]; O(x+s*5,-20+6*5.4+1,2.8,3.2,'#e23a2a')
LK['xiux']=dict(front=fu('xiux','#cc2a22','#ff8a68','#74100e','#e2b04a','#fff0b8','#fff4e4','#8a1814','#a82a20','#ffe08a',yun('#ffd768',((14,-79,1.),(-15,-76,.9)))),beltItems=(lambda q:(lambda P,O,ink,G,E:q(P,O,G,E)))(xiuer.qun('xiux','#cc2a22','#ff8a68','#74100e','#ffd768')),faceExtra=people._n(guan_,'guanx'))
import changjing; THL,XGL,CQL=[changjing.NEW[k] for k in('THL','XGL','CQL')]
