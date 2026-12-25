# -*- coding: utf-8 -*-
"""《好感每天翻倍》的场景：JS 坊市 / DF 上了锁的洞府 / WS 半夜的卧房"""
import math,numpy as np
import real,setsyr,real3d as R3
from changjing import reg,decal,tx
from real3d import B,M,box,cyl,E,H,FIRE,part,gridT,tube,cylm,sph,boxm,tuftm,rockm,plane,lattice,tiles,shell_
from xijing import luan,lun,ping,shu,RN
from changlfy import yuanshan
SF='Noto Serif CJK SC'
def deng(b,x,y,z,top): b.put(M('lan',lambda:cylm(0,0,0,64,[(.085+.175*math.sin(math.pi*u)**.62+.0035*math.cos(u*88),.44*u) for u in np.linspace(0,1,60)]),51),(x,y,z),tint=np.array([1.,.30,.07])*.034); cyl(b,x,z,.11,y-.05,y+.01,50,'#b8863a'); cyl(b,x,z,.11,y+.43,y+.49,50,'#b8863a'); cyl(b,x,z,.006,y+.48,top,50,'#2a1c16')
def peng(b,x,z,w,c1,c2,cl): # 一个摊：桌、布、四根杆、条纹篷
    box(b,x-w,x+w,.74,.80,z-.36,z+.36,42,'#8a5a38',.015); box(b,x-w-.02,x+w+.02,.16,.80,z-.385,z-.365,57,cl,.004); box(b,x-w-.03,x+w+.03,.16,.23,z-.395,z-.36,57,'#f0d8a0',.004)
    for s in(-1,1):
        box(b,x+s*(w-.05)-.03,x+s*(w-.05)+.03,0,.74,z+.28,z+.34,42,'#6a4028',.008); cyl(b,x+s*(w+.05),z-.42,.032,0,2.02,48,'#7a5030'); cyl(b,x+s*(w+.05),z+.50,.032,0,2.36,48,'#7a5030')
    n=9; ww=(2*w+.4)/n
    for i in range(n): b.put(M(('pj',round(ww,3)),lambda:boxm(ww+.002,.028,1.22,.008),57),(x-w-.2+ww*(i+.5),2.20,z-.02),0,1.,(-.32,0),H(c1 if i%2 else c2)); b.put(M(('pjz',round(ww,3)),lambda:part(np.array([[-ww/2,0,0],[ww/2,0,0],[ww/2,-.14,0],[0,-.22,0],[-ww/2,-.14,0]],float),np.array([[0,1,2],[0,2,3],[0,3,4],[2,1,0],[3,2,0],[4,3,0]]),(1,1,1)),57),(x-w-.2+ww*(i+.5),2.02,z-.60),0,1.,tint=H(c1 if i%2 else c2))
def jie(jiu=False):
    b=B(); r=RN(61); b.put(M('jsg',lambda:plane(-60,60,-10,40),40),(0,-.03,0),tint=(.40,.36,.31))
    for j,z in enumerate(np.arange(1.2,8.9,.72)):
        x=-10+(.5 if j%2 else 0)
        while x<10: w=float(r.uniform(.8,1.35)); box(b,round(x+.012,2),round(x+w-.012,2),-.05,round(float(r.uniform(-.004,.010)),3),z+.012,z+.708,41,np.array(H('#c2ae8c'))*r.uniform(.80,1.10),.018); x+=w
    W=('#a8623e','#8e4a34','#b0764a','#94583a')
    for i in range(4): # 一排铺子
        x0=-8.8+i*4.4; x1=x0+4.4; box(b,x0,x1,0,2.95,9.7,9.95,42,W[i],.01)
        for x in(x0+.12,x1-.12): cyl(b,x,9.45,.13,0,2.95,50,'#8e3324'); cyl(b,x,9.45,.20,0,.16,41,'#b7ae98',.17)
        box(b,x0,x1,2.62,2.92,9.38,9.52,42,'#7a2f22',.02); box(b,x0,x1,0,.14,9.0,9.95,41,'#b7ae98',.02)
        for a,c in((x0+.45,x0+1.55),(x1-1.55,x1-.45)): lattice(b,a,c,.95,2.30,9.68,'#5a3422','#ffd9a0',.55); box(b,a-.08,c+.08,.80,.95,9.60,9.72,42,'#5a3422',.01)
        box(b,x0+1.72,x1-1.72,.14,2.35,9.66,9.71,42,'#4a2a1c',.01); box(b,x0+1.72,x0+2.18,.14,2.35,9.60,9.66,42,'#8a4a30',.01); box(b,x1-2.18,x1-1.72,.14,2.35,9.60,9.66,42,'#8a4a30',.01)
        ch='丹符器药'[i]; xm=(x0+x1)/2; box(b,xm-.46,xm+.46,2.34,3.06,9.26,9.32,50,'#1c3a38',.02); decal(b,'zp'+ch,'<rect width="300" height="240" fill="#1c3a38"/><rect x="10" y="10" width="280" height="220" fill="none" stroke="#e2b04a" stroke-width="9"/>'+tx(150,184,180,ch,'#ffe08a',900,SF),300,240,xm,2.70,9.255,.88,.70,57,1.,d=420); [deng(b,xm+s*1.35,2.02,9.16,2.7) for s in(-1,1)]
        yo=.18*(i%2); tiles(b,x0-.12,x1+.12,lambda u,yo=yo:2.98+yo+1.45*u**1.25,8.75,10.7,('#5f7371','#6a6f78')[i%2]); b.put(M('jsr',lambda:tube([(-2.35,.12,0),(-2.,0,0),(2.,0,0),(2.35,.12,0)],[.13,.11,.11,.13],(1,1,1),12,40),55),(xm,4.50+yo,10.7),tint=H('#4c5c5c'))
    peng(b,.95,6.55,.98,'#d8432f','#fbf0d8','#2c6a78'); peng(b,-4.3,7.6,.95,'#2f7fa8','#fbf0d8','#a8482c'); peng(b,5.2,7.5,.95,'#e0a030','#fbf0d8','#4a6a3a')
    r2=RN(5)
    for k,(x,z) in enumerate(((.95,6.55),(-4.3,7.6),(5.2,7.5))):
        for i in range(7): c=('#e8efe8','#a9cfc4','#e8b0a0','#c8d8e8','#e8d090')[int(r2.integers(5))]; ping(b,x-.80+i*.19+(.5 if i>3 else 0)*0,.80,z-.02+.16*(i%2),1.55,c)
        for i in range(4): b.put(M('hulu',lambda:lun([(.001,0),(.07,.0),(.115,.07),(.10,.15),(.045,.20),(.066,.26),(.05,.31),(.018,.34),(.016,.40),(.001,.40)],50,60),50),(x+.62+.18*(i%2)-.0,.80,z+.06+.14*(i//2)),0,.8,tint=H(('#d88a34','#c8702a')[i%2]))
    # 价牌：100 划掉，写 99
    decal(b,'jp%d'%jiu,'<rect width="360" height="300" rx="14" fill="#7a4a2a"/><rect x="14" y="14" width="332" height="272" rx="8" fill="#fbf2d8"/>'+(tx(180,206,150,'100','#3a2a22') if jiu else tx(180,130,112,'100','#8a7c6c')+'<path d="M62 118L300 70" stroke="#d8321f" stroke-width="16" stroke-linecap="round"/>'+tx(180,262,136,'99','#d8321f')),360,300,.42,1.03,6.13,.52,.433,57,1.,d=700); box(b,.40,.44,.80,.86,6.14,6.20,42,'#7a4a2a',.004)
    for x,z,k in((-2.2,8.5,.5),(3.0,8.6,.44)): b.put(M('gang',lambda:lun([(.001,0),(.34,0),(.52,.2),(.55,.45),(.46,.72),(.50,.80),(.40,.80),(.36,.7),(.001,.66)],60,60),50),(x,0,z),0,k*1.5,tint=H('#6a4a38'))
    for i,(x,z,s) in enumerate(((-10.5,12.5,1.1),(10.2,12.,1.1),(-3.2,14.5,1.2),(5.5,15,1.25))): shu(b,x,z,s,i,-.2)
    yuanshan(b,((-30,72,6.4,1.1,-8),(-10,92,7.4,1.2,-8),(16,86,7.,1.35,-8),(38,80,6.6,1.,-8),(60,110,9.,1.1,-8),(-62,104,9.,1.1,-8))); return b
JSL=dict(setsyr.PKN); JS0=dict(setsyr.PKN); _js=lambda:E((-.60,.62,-.52),(4.5,3.75,2.75),'#2f7cc0','#7cbce0','#d4e8ea','#fff2d2','#dce8e6',fogd=.0045,ctop=-60.,cden=0.,expo=.98,sk=.98,gk=.4,cl=1.); reg('JS',jie,'JSL',_js(),JSL,real.DAYL,.60); reg('JS0',lambda:jie(True),'JS0',_js(),JS0,real.DAYL,.60)
# ================= 洞府：外头上了锁 =================
def lian(b,A,Bp,n=16,sag=.10): # 铁链
    A,Bp=np.array(A,float),np.array(Bp,float); d=Bp-A; L=np.linalg.norm(d); n=int(L/.115); roll=-math.atan2(d[0],d[1])
    for i in range(n+1): u=i/n; p=A+d*u-[0,sag*4*u*(1-u),0]; b.put(M(('huan',i%2),lambda i=i:tube([((.045 if i%2==0 else .0)*math.cos(a),.085*math.sin(a),(.0 if i%2==0 else .045)*math.cos(a)) for a in np.linspace(0,6.283,20)],[.017]*20,(1,1,1),8,40),53),tuple(p),0,1.,(0,roll),H('#8a94a0'))
def suoshang(b,Z): # 铁栅、链子、大铜锁
    for x in(-.82,-.30,.30,.82): b.put(M('shan',lambda:cylm(.034,.034,2.62,20),53),(x,0,Z+.12),tint=H('#5c6570'))
    for y in(.34,2.28): box(b,-1.16,1.16,y,y+.075,Z+.07,Z+.17,53,'#4a525c',.01)
    for A,Bp in(((-1.22,1.30,Z-.13),(1.22,.35,Z-.13)),((1.22,1.30,Z-.15),(-1.22,.35,Z-.15)),((-1.25,2.25,Z-.16),(1.25,2.25,Z-.16))): lian(b,A,Bp,sag=.05)
    # 大铜锁
    lx,ly=0.,.74; box(b,lx-.22,lx+.22,ly-.24,ly+.16,Z-.34,Z-.18,53,'#e2a83a',.04); b.put(M('suo',lambda:tube([(-.13,0,0),(-.13,.15,0),(-.09,.25,0),(0,.29,0),(.09,.25,0),(.13,.15,0),(.13,0,0)],[.032]*7,(1,1,1),12,60),53),(lx,ly+.12,Z-.26),tint=H('#a8b2bc')); cyl(b,lx,Z-.352,.0,0,.001,50,'#1a1210'); decal(b,'kong','<circle cx="50" cy="38" r="20" fill="#2a1a10"/><path d="M42 50H58L64 88H36Z" fill="#2a1a10"/>',100,100,lx,ly-.03,Z-.345,.17,.17,57,1.,d=600) if 0 else None
    b.put(M('ky',lambda:sph(14,20,sc=(1,1,.2)),50),(lx,ly,Z-.345),0,.045,tint=H('#1a1210')); box(b,lx-.014,lx+.014,ly-.12,ly,Z-.352,Z-.335,50,'#1a1210',.002)
def dongfu(suo=True):
    b=B(); r=RN(71); R3.top_(b,'plain'); Z=7.9
    # 山壁：一块块大石头堆出来，中间留门洞
    for i in range(150):
        x,y=r.uniform(-9,9),r.uniform(-.2,6.4); k=r.uniform(.8,1.5)
        if abs(x)<1.25+k*.62 and y<2.75+k*.5: continue
        b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,y,Z+.75+r.uniform(-.1,.35)),r.uniform(0,6),k,tint=np.array(H('#a39a86'))*r.uniform(.78,1.08))
    box(b,-9,-1.3,-.2,6.5,Z+.5,Z+.9,41,'#6f695c',.02); box(b,1.3,9,-.2,6.5,Z+.5,Z+.9,41,'#6f695c',.02); box(b,-1.4,1.4,2.8,6.5,Z+.5,Z+.9,41,'#6f695c',.02)
    # 里头一间小屋，亮着灯
    box(b,-1.5,1.5,-.1,.02,Z,Z+2.6,42,'#7a5238',.01); box(b,-1.6,1.6,-.1,3.,Z+2.5,Z+2.6,43,'#c8a070',.01); box(b,-1.6,-1.4,-.1,3.,Z+.4,Z+2.6,43,'#b89060',.01); box(b,1.4,1.6,-.1,3.,Z+.4,Z+2.6,43,'#b89060',.01); box(b,-1.6,1.6,2.8,3.,Z+.4,Z+2.6,43,'#8a6a48',.01)
    # 石门框、匾、铁栅
    for s in(-1,1): box(b,s*1.36-.20,s*1.36+.20,0,2.70,Z-.10,Z+.42,41,'#cdbf9e',.03); box(b,s*1.36-.27,s*1.36+.27,0,.24,Z-.17,Z+.46,41,'#b8a988',.03)
    box(b,-1.80,1.80,2.62,3.02,Z-.16,Z+.46,41,'#cdbf9e',.04); box(b,-.72,.72,3.06,3.60,Z-.06,Z+.10,50,'#16332f',.03); decal(b,'dfz','<rect width="560" height="200" fill="#16332f"/><rect x="10" y="10" width="540" height="180" fill="none" stroke="#e2b04a" stroke-width="9"/>'+tx(280,146,130,'洞 府','#ffe08a',900,SF),560,200,0,3.33,Z-.066,1.36,.486,57,1.,d=420)
    if suo: suoshang(b,Z)
    for s in(-1,1): # 门口石灯、松树
        X=s*2.35; b.put(M('sdz',lambda:lun([(.001,0),(.26,0),(.26,.10),(.12,.16),(.10,.86),(.24,.94),(.24,1.0),(.001,1.0)],40,60),41),(X,0,7.0),tint=H('#c2b594')); b.put(M('sdh',lambda:sph(14,20),51),(X,1.16,7.0),0,.12,tint=np.array([1.,.55,.16])*.05); b.put(M('sdd',lambda:lun([(.001,.30),(.05,.30),(.12,.16),(.36,.04),(.36,.0),(.001,0)],4,40),41),(X,1.32,7.0),math.pi/4,1.,tint=H('#c2b594')); [box(b,X+u-.02,X+u+.02,1.0,1.34,7.0+v-.02,7.0+v+.02,41,'#a89a7c',.004) for u in(-.17,.17) for v in(-.17,.17)]
    R3.pine(b,-4.7,7.2,.86,0,0.,1); R3.pine(b,4.9,7.0,.90,2,0.,-1)
    for i in range(420):
        x,z=r.uniform(-7,7),r.uniform(6.2,8.3)
        if abs(x)<1.7 or r.random()<.35: continue
        b.put(M(('cp',i%5,0),lambda i=i:tuftm(20+i%5,46,.15,('#4f7a2e','#9cb84e')),47),(x,-.012,z),r.uniform(0,6),r.uniform(.6,1.4))
    return b
DFL=dict(setsyr.PKN); _df=lambda:E((-.58,.60,-.62),(4.4,3.7,2.75),'#2f7cc0','#7cbce0','#d4e8ea','#fff2d2','#dce8e6',fogd=.003,ctop=-3.4,cden=1.,expo=.98,sk=.98,gk=.4,cl=1.,lamps=[(0,2.45,9.3,3.2,2.3,1.3,.2),FIRE(-2.35,1.18,6.8,.5,.1),FIRE(2.35,1.18,6.8,.5,.1)]); DF0=dict(setsyr.PKN); reg('DF',dongfu,'DFL',_df(),DFL,real.DAYL,.60); reg('DF0',lambda:dongfu(False),'DF0',_df(),DF0,real.DAYL,.60)
# ================= 半夜的卧房 =================
def wofang():
    b=B(); X,Hh,Z=4.6,3.5,8.2; shell_(b,X,-3,Z,Hh,'#8a5a3c','#c8a47c')
    [box(b,x-.09,x+.09,0,Hh,Z-.12,Z+.02,42,'#6a3a26',.015) for x in(-3.0,-.9,1.9,3.9)]; box(b,-X,X,Hh-.34,Hh-.06,Z-.16,Z+.02,42,'#5d3222',.02); box(b,-X,X,0,.16,Z-.06,Z,42,'#5d3222',.01)
    lattice(b,2.15,3.65,1.05,2.55,Z-.04,'#4f3022','#9cc0ff',1.9); [box(b,2.0,3.8,*y,Z-.16,Z,42,'#5d3222') for y in((2.55,2.70),(.90,1.05))]
    lattice(b,-2.75,-1.15,1.05,2.55,Z-.04,'#4f3022','#9cc0ff',1.9); [box(b,-2.9,-1.0,*y,Z-.16,Z,42,'#5d3222') for y in((2.55,2.70),(.90,1.05))]
    # 床：头朝里，脚朝镜头
    x0,x1,z0,z1=-.95,1.35,5.35,7.7; box(b,x0,x1,.22,.44,z0,z1,42,'#7a3a26',.025); [box(b,x-.06,x+.06,0,.5 if z<6 else 2.55,z-.06,z+.06,42,'#6a2f20',.015) for x in(x0+.06,x1-.06) for z in(z0+.06,z1-.06)]; box(b,x0,x1,.44,1.25,z1-.08,z1,42,'#8a4630',.03); box(b,x0+.05,x1-.05,.42,.58,z0+.03,z1-.08,57,'#efe4cc',.05)
    # 被子：鼓起来的一床
    u,v=np.meshgrid(np.linspace(-1,1,70),np.linspace(0,1,70)); xx=u*1.13; hh=.17+.17*np.exp(-(u/.42)**2)*(1-.35*v)+.018*np.sin(u*9+v*5)+.014*np.sin(v*17+u*3); hh=np.where(np.abs(u)>.90,hh-.55*(np.abs(u)-.90)/.10*.7,hh); V=np.stack([xx+.20,.50+hh,5.32+v*1.42],-1).reshape(-1,3); s=np.clip(np.sin((xx*2.2)+(v*4.2))*np.sin((xx*2.2)-(v*4.2))*4-1.2,0,1).reshape(-1,1); C=np.ones((len(V),4)); C[:,:3]=np.array(H('#2f6f8a'))*(1-s)+np.array(H('#7ab8c4'))*s; e=(v.reshape(-1)>.86); C[e,:3]=H('#fbf4e2')
    q=part(V,gridT(70,70)[:,[0,2,1]],(1,1,1)); b.put(M('bei',lambda:(q[0],q[1] if q[1][:,1].mean()>0 else -q[1],C,q[3]),57),(0,0,0))
    box(b,.0-.05,.95-.5+.5,.58,.74,7.05,7.45,57,'#fbf4e2',.07)
    # 小几、油灯
    box(b,-2.35,-1.55,.52,.58,6.4,7.1,42,'#8a4e30',.015); [box(b,x-.03,x+.03,0,.52,z-.03,z+.03,42,'#6a3a24',.006) for x in(-2.28,-1.62) for z in(6.47,7.03)]; b.put(M('zt',lambda:lun([(.001,0),(.085,0),(.09,.02),(.03,.05),(.022,.14),(.05,.17),(.055,.18),(.001,.18)],40,40),53),(-1.95,.58,6.75),0,1.3,tint=H('#c8963c')); b.put(M('lz2',lambda:cylm(.036,.034,.20,30),57),(-1.95,.81,6.75),tint=H('#f4e2b8'))
    box(b,3.0,4.5,0,1.9,Z-.62,Z-.05,42,'#7a4029',.02); [box(b,3.06+i*.72,3.72+i*.72,.12,1.80,Z-.64,Z-.61,42,'#93522f',.02) for i in range(2)]; [cyl(b,3.66+i*.18,Z-.66,.03,.95,.97,53,'#e2b04a') for i in range(2)]
    return b
WSL=dict(setsyr.CJN); reg('WS',wofang,'WSL',E((0,1,0),(0,0,0),'#5a6a88','#5a6a88','#66789a','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.22,sk=.62,lamps=[FIRE(-1.95,1.16,6.55,2.4,.12),(-1.9,2.0,7.6,1.0,1.5,2.6,.4),(2.9,2.0,7.6,1.0,1.5,2.6,.4),(.2,3.0,1.2,4.2,4.0,4.2,.7)]),WSL,((.60,.60,.64),(.26,.32,.44),(.14,.22,.34),(-1.95,1.2,6.7,(.20,.42,.66),.6)),.40,(-.35,.7,-.5))
