# -*- coding: utf-8 -*-
"""《飞升考试》现代东西混进来：门口送考（坦克、屏蔽车、警灯飞剑、旗袍师父）、救护车抬人、监控墙"""
import sys,math
from film_dj import *
import film_dj as D
from film_kc import kcc,R_,RS,ground,rail,far,desk,pai,mast,vban,board,XS
from renwu import *
from riyue import _soft
from real3d import B,M,E,H,box,cyl,boxm,cylm,sph,tube,part,gridT,noise3
from changjing import decal,tx,reg
SF='Noto Serif CJK SC'; SS='Noto Sans CJK SC'; F32=np.float32
from leng import _svg
ALL=('hanq',)+KS+('jie','dizi')
kit.SH.clear()
def _jian(): return '<defs><linearGradient id="a" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".48" stop-color="#cfe0ea"/><stop offset=".5" stop-color="#8fa9b8"/><stop offset="1" stop-color="#5f7886"/></linearGradient><linearGradient id="b" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffe59a"/><stop offset=".6" stop-color="#d49a34"/><stop offset="1" stop-color="#8a5a1c"/></linearGradient><linearGradient id="d" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5fb09a"/><stop offset="1" stop-color="#1f5548"/></linearGradient></defs><path d="M10 60L96 30H700V90H96Z" fill="url(#a)"/><path d="M96 58H690" stroke="#fff" stroke-width="4" opacity=".7"/><path d="M696 8Q728 14 728 60T696 112Q712 60 696 8Z" fill="url(#b)"/><rect x="722" y="40" width="150" height="40" rx="12" fill="url(#d)"/>'+''.join(f'<path d="M{745+i*26} 40l-10 40" stroke="#123a30" stroke-width="5" opacity=".6"/>' for i in range(5))+'<circle cx="886" cy="60" r="24" fill="url(#b)"/>'
def jian(c,x,y,z,rot=0.,w=1.7,glow=0.): # 飞剑。(x,y,z) 是剑的正中，rot=0 横着，剑尖朝左；转 -90 度剑尖朝上
    h=w*120/920
    if glow>.01: c.w.bill(_soft('jgl',512,160,'<defs><radialGradient id="g"><stop offset="0" stop-color="#bff4ff" stop-opacity=".95"/><stop offset=".45" stop-color="#7fe0ff" stop-opacity=".45"/><stop offset="1" stop-color="#7fe0ff" stop-opacity="0"/></radialGradient></defs><ellipse cx="256" cy="80" rx="256" ry="80" fill="url(#g)"/>'),x,z+.03,w*1.35,w*.42,c.cam,y=y-w*.21,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,w*.21),op=glow,key=.05)
    c.w.bill(_soft('jian',920,120,_jian()),x,z,w,h,c.cam,y=y-h/2,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,h/2),key=-.05)
def gan(P,O,ink,G,E): P('M1 44L7 158','#c9a060','#7a5226',5); P('M1 40L2.5 66',None,'#5f3d1c',7) # 教鞭
# ================= 圆鼓鼓的壳 =================
def ovo(sx,sy,sz,e=.45,n=70,m=110,col=None,cut=None): # 圆角的方块，像玩具。e 越小越方
    a=np.linspace(-np.pi/2,np.pi/2,n)[:,None]; b=np.linspace(0,2*np.pi,m,endpoint=False)[None]; p=lambda v,k:np.sign(v)*np.abs(v)**k
    V=np.stack([sx/2*p(np.cos(a),e)*p(np.cos(b),e),sy/2*p(np.sin(a),e)*np.ones_like(b),sz/2*p(np.cos(a),e)*p(np.sin(b),e)],-1).reshape(-1,3)
    if cut is not None: V[:,1]=np.maximum(V[:,1],cut)
    T=gridT(n,m,True); T=T[:,[0,2,1]] if np.cross(V[T[n*m//2,1]]-V[T[n*m//2,0]],V[T[n*m//2,2]]-V[T[n*m//2,0]])@V[T[n*m//2,0]]<0 else T
    return part(V,T,(1,1,1) if col is None else col(V))
def camo(V): # 迷彩
    q=noise3(V*2.3+7,3,3); k=noise3(V*2.1-3,8,3); c=np.tile(H('#66803a'),(len(V),1)); c[q>.10]=H('#3a5629'); c[k>.16]=H('#a8924e'); return c
def lun(b,x,y,z,r,w=.16,col='#2a2d30',hub='#8a9298'): # 车轮，轮面朝镜头
    b.put(M(('lun',r,w),lambda:cylm(0,0,0,48,[(.001,0),(r*.92,0),(r,.03),(r,w-.03),(r*.92,w),(.001,w)],False),57),(x,y,z),0,1.,(-math.pi/2,0),H(col)); b.put(M(('hub',r),lambda:cylm(0,0,0,36,[(.001,0),(r*.52,0),(r*.56,.02),(r*.30,.045),(.001,.05)],False),53),(x,y,z-w+.005),0,1.,(-math.pi/2,0),H(hub)); b.put(M(('hub',r),lambda:0,53),(x,y,z-.045),0,1.,(-math.pi/2,0),H(hub))
def hong(b,x,y,z,r): # 大红花
    for i in range(10): a=i*.628; b.put(M(('hb',r),lambda:sph(16,22,sc=(1,1,.45)),57),(x+r*.62*math.cos(a),y+r*.62*math.sin(a),z+.01*(i%2)),0,r*.42,tint=H('#e23a30' if i%2 else '#c8261f'))
    b.put(M(('hb',r),lambda:sph(16,22,sc=(1,1,.45)),57),(x,y,z-.05),0,r*.5,tint=H('#ff5a48')); [box(b,x+s*r*.35-.06,x+s*r*.35+.06,y-r*2.0,y-r*.6,z+.0,z+.02,57,'#d8302a',.004) for s in (-1,1)]
# ================= 坦克：炮口朝左，炮管穿棉套 =================
def tank(b,x,z):
    for dz in (-.86,.86): # 履带
        b.put(M('ldt',lambda:ovo(3.5,.86,.56,.55),57),(x,.46,z+dz),tint=H('#2c2e2c')); 
        for i in range(15): u=-1.45+i*.207; box(b,x+u-.07,x+u+.07,.855,.915,z+dz-.29,z+dz+.29,57,'#4a4d48',.01)
    for i in range(5): lun(b,x-1.16+i*.58,.42,z-1.14,.27,.10,'#5a7038','#c0a860')
    b.put(M('tks',lambda:ovo(3.45,.80,2.1,.36,col=camo),50),(x,1.02,z)); b.put(M('tkp',lambda:ovo(3.7,.16,2.42,.30,col=camo),50),(x,.98,z))
    b.put(M('tkt',lambda:ovo(1.9,.86,1.55,.62,90,140,col=lambda V:camo(V*1.1+2)),50),(x+.22,1.72,z)); cyl(b,x+.45,z,.42,2.02,2.16,53,'#5a7038'); cyl(b,x+.45,z,.33,2.13,2.18,50,'#1d2018')
    b.put(M('tkg',lambda:cylm(.36,.36,.05,40),50),(x+1.22,2.30,z+.10),0,1.,(-.25,-1.25),H('#5a7038')) # 掀开的舱盖
    # 炮管和棉套：一节一节鼓起来，绳子勒着
    pr=[(0,.10)]+[(u,.205+.045*abs(math.sin(u*7.2))) for u in np.linspace(.02,2.05,60)]+[(2.07,.20),(2.10,.001)]
    b.put(M('mt',lambda:(lambda P:(lambda V,N,C,T:(V,N,C,T))(*cylm(0,0,0,48,[(r,u) for u,r in P],False)))(pr),57),(x-.62,1.76,z),0,1.,(0,math.pi/2-.06),H('#e8607a'))
    for i in range(4): u=.44*(i+1)+.0; b.put(M('ms',lambda:tube([(.222*math.cos(a),.222*math.sin(a),0) for a in np.linspace(0,2*math.pi,40)],[.022]*40,(1,1,1),8,40),57),(x-.62-u*math.cos(.06),1.76+u*math.sin(.06),z),math.pi/2,1.,(0,0),H('#fff2d8'))
    [b.put(M('mdd',lambda:sph(12,16,sc=(1,1,.3)),57),(x-.62-u,1.76+u*.06+q,z-.235+abs(q)*.35),0,.05,tint=H('#fff2d8')) for u in (.22,.66,1.1,1.54,1.92) for q in (-.08,.08)]
    decal(b,'jing_','<rect width="400" height="400" fill="none"/><circle cx="200" cy="200" r="196" fill="#ffffff"/><circle cx="200" cy="200" r="180" fill="none" stroke="#1f6fb0" stroke-width="22"/>'+tx(200,290,250,'静','#1f6fb0'),400,400,x-1.72,1.40,z-.30,.52,.52,57,1.,d=420) if 0 else None
    box(b,x-2.56,x-1.94,1.04,1.48,z-.31,z-.29,50,'#1f6fb0',.02); decal(b,'jing_','<rect width="420" height="300" fill="#ffffff"/><rect x="10" y="10" width="400" height="280" fill="none" stroke="#1f6fb0" stroke-width="16"/>'+tx(210,242,240,'静','#1f6fb0'),420,300,x-2.25,1.26,z-.318,.58,.40,57,1.,d=600); [box(b,x-2.25+s*.2-.008,x-2.25+s*.2+.008,1.46,1.66,z-.31,z-.30,57,'#fff2d8',.002) for s in (-1,1)]
    decal(b,'skzy','<rect width="1000" height="260" fill="#c62f22"/><path d="M0 12H1000M0 248H1000" stroke="#ffe08a" stroke-width="9"/>'+tx(500,185,158,'送考专用　不开炮','#ffe08a'),1000,260,x+.18,1.10,z-1.215,2.35,.40 if 0 else .61,57,1.,d=330) if 0 else decal(b,'skzy','<rect width="1000" height="200" fill="#c62f22"/><path d="M0 9H1000M0 191H1000" stroke="#ffe08a" stroke-width="8"/>'+tx(500,140,100,'送考专用　绝不开炮','#ffe08a'),1000,200,x+.10,1.10,z-1.222,2.5,.42,57,1.,d=330)
    hong(b,x+.25,1.74,z-.86,.27)
# ================= 信号屏蔽车 =================
def che(b,x,z,fc=1): # 侧面，车头朝右
    b.put(M('csh',lambda:ovo(3.3,1.75,1.7,.22),50),(x-.35,1.42,z),tint=H('#f2f4f2')); b.put(M('cst',lambda:ovo(1.5,1.35,1.62,.34),50),(x+1.42,1.15,z),tint=H('#f2f4f2')); b.put(M('csd',lambda:ovo(4.3,.42,1.72,.25),50),(x+.10,.56,z),tint=H('#2b3540'))
    box(b,x-1.95,x+2.05,.80,.96,z-.862,z-.85,50,'#1f6fb0',.004); box(b,x+1.10,x+1.92,1.22,1.70,z-.83,z-.80,50,'#26343f',.03)
    for u in (-1.15,1.40): lun(b,x+u,.42,z-.88,.42,.24)
    decal(b,'pbc','<rect width="1000" height="420" fill="#f2f4f2"/>'+tx(500,170,150,'信号屏蔽车','#1f5f96')+tx(500,330,96,'只屏蔽传音符','#c5281c',700),1000,420,x-.42,1.58,z-.872,2.35,.987,57,1.,d=330)
    cyl(b,x-.7,z,.09,2.25,2.70,53,'#8a949c'); b.put(M('guo',lambda:cylm(0,0,0,64,[(.001,.0),(.25,.03),(.50,.13),(.72,.30),(.76,.30),(.52,.10),(.25,-.02),(.001,-.04)],False),50),(x-.7,2.78,z),0,1.,(-.95,-.45),H('#66757e')); cyl(b,x-.7,z,.02,2.8,3.2,53,'#8a949c')
    for u,k in ((1.1,'#e8322a'),(1.45,'#2a62e8')): b.put(M('jd',lambda:ovo(.30,.18,.24,.6,20,30),51),(x+u,1.92,z),tint=np.array(H(k))*.075)
    for i,(t) in enumerate(('传','音')): pass
def ditaw(b,x,z): pass
# ================= 门口 =================
def kmk():
    b=kcc(); tank(b,4.15,1.9); che(b,-5.3,3.2)
    return b
KE2=E((.70,.62,-.46),(4.5,3.9,2.9),'#3a77b0','#78aed3','#cfe0e4','#fff1d4','#d8e2e0',fogd=.0024,ctop=-3.4,cden=1.,expo=.95,sk=.94,gk=.6,cl=1.)
KML=dict(setsyr.PKN); reg('KMK',kmk,'KMKL',KE2,KML,real.DAYL,.66)
# 旗袍师父
def qipao(P,O):
    for x,y in ((-14,-84),(12,-78),(-8,-46),(14,-36),(-18,-22),(4,-18)): [O(x+4.4*math.cos(k*1.257),y+4.4*math.sin(k*1.257),3.1,3.1,'#ffd35a',op=.95) for k in range(5)]; O(x,y,2.2,2.2,'#fff6d0')
def mkq(n,cl,li_,hair,face,hat): cd(n,cl,li_,hair=hair,hat=hat); wear(n,long=True,trim='#ffd35a',sash=cl,pat=qipao,extra=dict(faceExtra=face)); o0=people.LOOK[n]['beltItems']; ga(n,beltItems=both(o0,cha))
def cha(P,O,ink,G,E): P('M14 -44L25 -4L10 -1Z','#f6e6cf'); P('M14 -44L25 -4L21 -3Z','#c9a888'); P('M14 -44L10 -1',None,'#ffd35a',2.4) # 开衩
bw=people._n(xzl.beardw,'bwq'); bw.hu=1; mkq('sf1','#d8262a','#f04a44','#ece6da',bw,'guan'); mkq('sf2','#c81f4a','#ea4a70','#4a443e',hu_da('#4a3a30'),'fang')
def kui(P,O,ink,G,E): # 向日葵
    G('translate(1 40)'); P('M-2.5 -10C-4 20 4 40 0 74',None,'#3f8a3a',6); P('M0 34q22 -14 30 4q-16 12 -30 -4Z','#5fae4a'); G('translate(0 86)'); [P(f'M0 0L{34*math.cos(a-.17):.1f} {34*math.sin(a-.17):.1f}L{41*math.cos(a):.1f} {41*math.sin(a):.1f}L{34*math.cos(a+.17):.1f} {34*math.sin(a+.17):.1f}Z','#ffc62a' if i%2 else '#ffde5a') for i,a in enumerate(np.linspace(0,6.283,20,endpoint=False))]; O(0,0,21,21,'#6b3f1c'); O(-2,-2,16,16,'#8a5426'); [O(9*math.cos(a),9*math.sin(a),2,2,'#4a2a12') for a in np.linspace(0,6.28,8)]; E(); E()
def paizi(t,c='#c5281c'):
    def f(P,O,ink,G,E): G('translate(1 42) scale(1 -1)' if 0 else 'translate(1 42)'); P('M-2.6 -14h5.2v60h-5.2Z','#a87a4c'); P('M-46 42h92v50h-92Z','#8a5a34'); P('M-43 45h86v44h-86Z','#fffdf4'); G(f'">'+f'<text x="0" y="-55" transform="rotate(180)" font-family="{SS}" font-weight="900" font-size="25" text-anchor="middle" fill="{c}">{t}</text>'+'<g transform="'); E(); E(); E()
    return people._n(f,'pz'+t)
def jingdeng(c,x,y,z,k=1.): # 红蓝警灯，贴在剑柄后面
    c.w.bill(_soft('jdg',240,80,'<rect x="6" y="22" width="110" height="44" rx="18" fill="#ff3a30"/><rect x="124" y="22" width="110" height="44" rx="18" fill="#2f6bff"/><rect x="16" y="28" width="80" height="12" rx="6" fill="#ffd0c8"/><rect x="134" y="28" width="80" height="12" rx="6" fill="#cfe0ff"/><rect y="62" width="240" height="14" rx="6" fill="#2a2f3a"/>'),x,z,.60*k,.20*k,c.cam,y=y,fl=36,L=(1.,0),out=c.out,key=-.1); c.F(lambda F,J:[F.glow(*J(x+s*.14*k,y+.12*k,z)[0],J(x,y,z)[1]*.55*k,col,.8) for s,col in ((-1,(60,60,255)),(1,(255,110,50)))])
def xie(c,x,y,t,col,s=46,ax=0,ay=0): # 手写名字加箭头
    r=np.random.RandomState(len(t)+int(x)); g=''.join(f'<g transform="translate({x+i*s*.98:.0f} {y+r.uniform(-7,7):.0f}) rotate({r.uniform(-11,11):.0f})"><text font-family="{SS}" font-weight="900" font-size="{s}" text-anchor="middle" fill="{col}" stroke="#1d1a24" stroke-width="{s*.2:.0f}" paint-order="stroke" stroke-linejoin="round">{ch}</text></g>' for i,ch in enumerate(t))
    x0,y0=x+(len(t)-1)*s*.5,y+s*.30; mx,my=(x0+ax)/2+22,(y0+ay)/2-4; a=math.atan2(ay-my,ax-mx); h=lambda q:f'{ax-24*math.cos(a+q):.0f} {ay-24*math.sin(a+q):.0f}'
    d=f'M{x0:.0f} {y0:.0f}Q{mx:.0f} {my:.0f} {ax} {ay}M{h(.6)}L{ax} {ay}L{h(-.6)}'; g+=f'<path d="{d}" fill="none" stroke="#1d1a24" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'; k='xie%s%d'%(t,x); c.post(lambda V:ov(V,_svg(k,1920,1080,g),0,0))
@tk(0,0,1,0,'KMK',KML,[(0,0,R_(-.1,2.25,-6.2,-.05,2.62,11,1130),8)])
def _(c):
    c.M('dizi',2.62,6.05,eyes='open',mouth='flat',armR=-.35,eR=-.2,blink=0); c.M('shou',4.92,9.1,eyes='wide',mouth='o',armR=-2.7,armL=2.7,eR=0,eL=0,blink=0)
    c.M('ni',.12,3.9,rear=True,armR=.3,armL=-.3) 
    c.M('man',4.60,1.95,y=1.62,size=1.02,snap=1,contact=0,nosh=1,eyes='open',mouth='none',look=(-3,1),armR=-2.35,eR=-.2,armL=.5,eL=.3,handR=paizi('准考'),blink=0)
    c.M('sf1',-2.05,1.7,size=1.02,eyes='happy',mouth='none',armR=-2.45,eR=-.15,armL=.3,handR=kui,blink=0); c.M('sf2',-3.15,2.0,size=1.06,eyes='happy',mouth='none',armR=.2,armL=2.5,eL=.1,handL=paizi('必过'),blink=0)
    # 警灯飞剑开道，后面一把剑上站着考生
    jian(c,-3.2,3.95,4.6,.10,2.1,.6); c.M('shou',-3.25,4.58,y=4.03,size=.92,snap=1,contact=0,nosh=1,flip=True,eyes='open',mouth='talk',open=.8,armR=-1.7,eR=0,armL=.8,eL=.3,lean=.08,blink=0); jingdeng(c,-2.42,3.92,4.55)
    jian(c,-6.1,4.45,5.2,.08,2.0,.6); c.M('shusheng',-6.1,5.18,y=4.53,size=.92,snap=1,contact=0,nosh=1,flip=True,eyes='wide',mouth='teeth',armR=-2.3,eR=-.7,armL=2.3,eL=.7,blink=0)
    xie(c,1560,190,'蛮胡子','#ffd83a',58,1592,372); xie(c,560,470,'师父','#ff7ad0',50,655,560)
# ================= 救护车 =================
def jiuhu(b,x,z): # 车头朝镜头
    b.put(M('jhs',lambda:ovo(1.9,2.0,3.2,.20),50),(x,1.52,z+1.6),tint=H('#f6f8f6')); b.put(M('jht',lambda:ovo(1.84,1.0,1.3,.32),50),(x,.92,z+.1),tint=H('#f6f8f6')); box(b,x-.96,x+.96,.30,.50,z-.60,z-.40,50,'#3a444c',.04)
    b.put(M('jhf',lambda:ovo(1.62,.74,.2,.28),50),(x,1.78,z+.02),0,1.,(-.12,0),H('#22323c')); [b.put(M('jhd',lambda:sph(18,26,sc=(1,.8,.4)),51),(x+s*.68,.86,z-.55),0,.17,tint=np.array([1.,.95,.8])*.05) for s in (-1,1)]; box(b,x-.96,x+.96,1.22,1.32,z-.52,z-.50,50,'#c5281c',.004) if 0 else None
    decal(b,'jhz','<rect width="700" height="230" fill="#f6f8f6"/><g>'+tx(350,180,176,'救护车','#c5281c')+'</g>',700,230,x,1.06,z-.565,1.0,.33,57,1.,d=420); box(b,x-.36,x+.36,.56,.76,z-.60,z-.585,50,'#1f6fb0',.01); decal(b,'jhp','<rect width="400" height="110" fill="#1f6fb0"/>'+tx(200,82,74,'黄 0120','#fff'),400,110,x,.66,z-.606,.68,.187,57,1.,d=420)
    for s in (-1,1): lun(b,x+s*.80,.36,z-.36,.36,.3) if 0 else box(b,x+s*.82-.14,x+s*.82+.14,0,.66,z-.35,z+.35,57,'#26282a',.10); box(b,*sorted((x+s*.94,x+s*1.22)),1.42,1.72,z+.0,z+.10,50,'#3a444c',.04)
    for u,k in ((-.42,'#2a62e8'),(.42,'#2a62e8')): b.put(M('jdd',lambda:ovo(.62,.24,.34,.55,24,36),51),(x+u,2.60,z+.45),tint=np.array(H(k))*.10)
    decal(b,'jhy','<rect width="900" height="190" fill="#2f7a5a"/>'+tx(450,140,120,'黄枫谷医务室','#fff'),900,190,x,2.30,z+.0-.005,1.55,.327,57,1.,d=330)
def danjia(b,y,z): # 担架，横着
    [b.put(M('djg',lambda:tube([(-1.62,0,0),(1.62,0,0)],[.032]*2,(1,1,1),12,8),48),(0,y,z+q),tint=H('#a87a4c')) for q in (-.30,.30)]; box(b,-1.18,1.18,y-.02,y+.025,z-.30,z+.30,57,'#f4f0e4',.01); box(b,-1.16,-.72,y+.02,y+.12,z-.22,z+.22,57,'#ffffff',.05); [box(b,u-.05,u+.05,y+.0,y+.035,z-.31,z+.31,57,'#c5281c',.005) for u in (-.1,.7)]
def kjh():
    b=B(); ground(b,17,-2,42); [rail(b,s*12.4,1,40) for s in (-1,1)]; far(b); n=0
    for z in ZJ:
        for x in XS:
            n+=1
            if not kong(x,z): desk(b,x+(.35 if x>0 else -.35),z,n,False)
    pai(b,31.,'诚信飞升　沉着冷静',back=True)
    for s in (-1,1): mast(b,s*9.3,25.,7.4); box(b,s*9.3-.85,s*9.3+.85,7.0,7.1,24.9,25.,42,'#9a2f22',.01); vban(b,'sj%d'%s,'严禁夺舍' if s<0 else '禁止代考',s*9.3,4.6,24.86,1.3,4.7)
    jiuhu(b,3.75,4.9); danjia(b,.70,3.1); return b
kong=lambda x,z:1.6<x<6 and z<9.6
ZJ=[5.4+2.05*i for i in range(9)]
KJL=dict(setsyr.PKN); reg('KJH',kjh,'KJHL',KE2,KJL,real.DAYL,.66)
cd('yi1','#e8efe8','#ffffff',hair='#2b2a30',hat='fang'); wear('yi1',trim='#3fae7a',sash='#2f7a5a'); cd('yi2','#e8efe8','#ffffff',hair='#5a3a2c',hat='shuang',tie='#3fae7a'); wear('yi2',trim='#3fae7a',sash='#2f7a5a')
def kouzhao(P,O,ink,G,E): P('M-20 12Q13 6 46 11L44 32Q13 46 -14 33Z','#dff2ec'); P('M-16 20Q13 15 43 19M-14 27Q13 24 42 26',None,'#8fc8b4',1.6); P('M-20 13L-32 6M46 12L53 6',None,'#dff2ec',2.2)
[ga(w,faceExtra=kouzhao) for w in ('yi1','yi2')]
@tk(1,0,2,0,'KJH',KJL,[(1,0,R_(.0,2.0,-2.3,.0,2.02,8,1080),5.5)])
def _(c):
    r=RS(5); sk=(2,0) # 这个位子空着，人在担架上
    for j,z in enumerate(ZJ):
        for i,x in enumerate(XS):
            if (i,j)==sk or kong(x,z): continue
            w=ALL[(i*4+j*5+i*j+3)%len(ALL)]; c.M(w,x+(.35 if x>0 else -.35),z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,tilt=.10*r.uniform(-1,1),size=SIZE.get(w,1.),blink=0)
    L_=[]
    for i in range(120):
        u=(i/120)**.8; a=u*9+2.2; R=1.4+9*u; x=1.2+R*math.cos(a); y=4.2+6.5*u+.5*math.sin(a); z=10+R*math.sin(a)*.6+10*u
        if y<3.3+.16*z or (abs(x)<2.2 and z<13): continue
        L_.append((z,x,y,i))
    for z,x,y,i in sorted(L_,reverse=True): H1(c,ALL[(i*7)%len(ALL)],('tan','kan','tan','wen')[i%4],x,y,z,.98,flip=x>0,op=.96,rot=.12*r.uniform(-1,1),h=300,warm=1.)
    c.M('yi1',-1.98,3.12,size=1.02,eyes='open',mouth='none',look=(4,1),armR=-.80,eR=-.25,armL=.1,blink=0); c.M('yi2',1.98,3.12,size=1.0,flip=True,eyes='open',mouth='none',look=(4,1),armR=-.80,eR=-.25,armL=.1,blink=0)
    c.M('shusheng',.98,3.02,y=.96,snap=1,contact=0,nosh=1,rot=1.5708,eyes='closed',mouth='flat',armR=.05,armL=-.05,size=.98,blink=0)
    q=dict(rig=dict(sR=-1.55,eR=.1,sL=2.5,eL=-.3,lean=.20),eyes='wide',mouth='grin',warm=1.); hun(c,'shusheng',-.55,2.30,3.0,1.16,'ji',False,.97,h=700,rot=.10,**q)
    def xian(F,J): # 魂和身子之间一缕光
        P_=[J(-.55+1.0*u*0-.25*u,2.45-1.25*u+.10*math.sin(u*6),3.0)[0] for u in np.linspace(0,1,24)]; F.rib(P_,16,(255,236,170),.8,ta=.2,tb=.2); F.rib(P_,6,(255,255,245),.9,ta=.2,tb=.2)
    c.F(xian); c.F(lambda F,J:[F.glow(*J(3.75+s*.42,2.6,5.3)[0],170,(255,120,40),.75) for s in (-1,1)])
# ================= 监控墙 =================
def imgm(f,w,h,d=300):
    q=cv2.imread(f)[...,::-1]; nx,ny=int(w*d),int(h*d); q=cv2.resize(q,(nx,ny),interpolation=cv2.INTER_AREA)/255.; X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(h/2,-h/2,ny)); V=np.stack([X,Y,0*X],-1).reshape(-1,3); C_=np.ones((len(V),4)); C_[:,:3]=(q**2.2).reshape(-1,3); return V,np.tile([0,0,-1.],(len(V),1)),C_,gridT(ny,nx)
NX,NZ=-1.12,.55
def yizi(b,x,z,Y): # 太师椅，底下装办公椅的五个轮子。椅背朝镜头
    R='#7c2f20'; box(b,x-.36,x+.36,Y+.36,Y+.42,z-.30,z+.32,42,R,.02); box(b,x-.31,x+.31,Y+.42,Y+.475,z-.25,z+.30,57,'#d8a23a',.025)
    for s in (-1,1):
        cyl(b,x+s*.33,z-.27,.028,Y+.40,Y+.93,42,R); cyl(b,x+s*.35,z+.24,.022,Y+.40,Y+.66,42,R); b.put(M('yfs',lambda:tube([(0,0,-.27),(0,.03,-.05),(0,0,.24),(0,-.03,.30)],[.026]*4,(1,1,1),12,20),42),(x+s*.35,Y+.67,z),tint=H(R))
    b.put(M('ybd',lambda:tube([(-.44,-.05,0),(-.38,.02,0),(-.18,.02,0),(0,.09,0),(.18,.02,0),(.38,.02,0),(.44,-.05,0)],[.030]*7,(1,1,1),12,50),42),(x,Y+.94,z-.27),tint=H(R)); box(b,x-.13,x+.13,Y+.42,Y+.98,z-.285,z-.262,42,'#94402c',.008); b.put(M('yyh',lambda:cylm(.075,.075,.012,30),53),(x,Y+.80,z-.287),0,1.,(-math.pi/2,0),H('#e0b040'))
    cyl(b,x,z,.045,Y+.12,Y+.37,53,'#9aa4aa'); cyl(b,x,z,.075,Y+.09,Y+.17,50,'#2a2e34')
    for i in range(5): a=i*1.2566+.3; c_,s_=math.cos(a),math.sin(a); b.put(M('yjj',lambda:tube([(0,.13,0),(.20,.12,0),(.38,.085,0)],[.032,.028,.022],(1,1,1),10,12),50),(x,Y,z),-a,tint=H('#2a2e34')); b.put(M('ylz',lambda:sph(14,18,sc=(1,1,.7)),50),(x+.38*c_,Y+.045,z+.38*s_),a,.045,tint=H('#1c1f24'))
import soft as _so
_lg=_so.legs
def _legs(P,O,ink,R,o): # 从背后看坐着的人，腿在椅子前面，看不见
    if not o.get('noleg'): _lg(P,O,ink,R,o)
_so.legs=_legs
def kjk():
    b=B(); ground(b,17,3.6,42); [rail(b,s*12.4,5,40) for s in (-1,1)]; far(b); n=0
    box(b,-14,14,.0,1.5,-6,3.2,41,'#e2d8c0',.02); [box(b,-14,14,0,1.5-.3*(i+1),3.2+.40*i,3.6+.40*i,41,'#e2d8c0',.02) for i in range(4)]
    for z in ZK:
        for x in XS: n+=1; desk(b,x,z,n,False)
    pai(b,31.,'诚信飞升　沉着冷静',back=True); Y=1.5; T=Y+.76
    for s in (-1,1): mast(b,s*9.3,25.,7.4); box(b,s*9.3-.85,s*9.3+.85,7.0,7.1,24.9,25.,42,'#9a2f22',.01); vban(b,'sk%d'%s,'严禁夺舍' if s<0 else '禁止代考',s*9.3,4.6,24.86,1.3,4.7)
    # 台面铺红毡
    box(b,-3.1,3.1,Y-.02,Y+.018,-1.2,2.9,57,'#6e2823',.006); [box(b,*sorted((s*3.1,s*2.98)),Y+.0,Y+.022,-1.2,2.9,57,'#a8843a',.004) for s in (-1,1)]; box(b,-3.1,3.1,Y,Y+.022,2.78,2.9,57,'#a8843a',.004)
    # 书案
    box(b,-2.25,2.75,T-.07,T,1.30,2.30,42,'#8a5230',.02); [box(b,x-.06,x+.06,Y,T-.07,z-.06,z+.06,42,'#6d3a26',.012) for x in (-2.12,2.62) for z in (1.42,2.18)]; box(b,-2.15,2.65,T-.17,T-.07,1.36,1.40,42,'#7a4428',.01); box(b,1.75,2.55,Y+.12,T-.08,1.40,2.2,42,'#7a4428',.02); [box(b,2.05,2.25,Y+q,Y+q+.03,1.37,1.40,53,'#d8b060',.006) for q in (.30,.52)]
    def ping(cx,cy,z,w,h,yaw,key,cells): # 一台显示器：黑边、下巴、支架、底座
        c_,s_=math.cos(yaw),math.sin(yaw); Q=lambda u,v:(cx+u*c_+v*s_,z-u*s_+v*c_)
        def bx(u,y,v,sx,sy,sz,mat,col,bev=.015): p=Q(u,v); b.put(M(('pbx',sx,sy,sz,mat,bev),lambda:boxm(sx,sy,sz,bev),mat),(p[0],y,p[1]),yaw,1.,(0,0),H(col))
        bx(0,cy-.035,.05,w+.09,h+.16,.07,50,'#1c1f24',.03); bx(0,cy-h/2-.075,.012,.16,.022,.006,51 if 0 else 50,'#c8ced2',.004); bx(0,(T+cy)/2-.05,.12,.10,cy-T+.0,.05,53,'#7c868c'); bx(0,T+.014,.10,.62,.028,.34,50,'#2a2e34',.012)
        cells(Q,yaw)
    def ge(Q,yaw):
        w,h=.70,.394
        for k in range(6):
            i,j=k%3,1-k//3; u=(i-1)*(w+.012); y=T+.18+h/2+j*(h+.012); p=Q(u,.0); b.put(M(('jk',k),lambda k=k:imgm(f'jk{k}.jpg',w,h,430),51),(p[0],y,p[1]),yaw,tint=(.030,)*3)
            p=Q(u,-.004); decal(b,'jkt%d'%k,'<rect width="700" height="76" fill="#0c1a12"/>'+tx(18,55,48,f'{k+1:02d} 号机位','#d8ffe0',700,a='start')+tx(682,55,48,'● 正常','#5aff8a',900,a='end'),700,76,p[0],y-h/2+.038,p[1],w,.076,51,.040,yaw,560)
    ping(.42,T+.18+.40,1.95,2.124,.80,.0,'da',ge)
    def tong(Q,yaw): p=Q(0,0); decal(b,'tongji','<rect width="760" height="600" fill="#0d2438"/><rect width="760" height="92" fill="#1f6fb0"/>'+tx(380,66,56,'考场情况','#fff')+tx(60,196,54,'应到','#a8d4f4',700,a='start')+tx(700,196,64,'五十四','#fff',a='end')+tx(60,300,54,'实到','#a8d4f4',700,a='start')+tx(700,300,64,'五十四','#fff',a='end')+'<path d="M40 344H720" stroke="#2f6f9c" stroke-width="4"/>'+tx(60,440,54,'作弊','#a8d4f4',700,a='start')+tx(700,448,92,'零','#5aff8a',a='end')+tx(380,558,46,'考风良好','#5aff8a',700),760,600,p[0],T+.17+.33,p[1],.83,.655,51,.034,yaw,480)
    ping(2.08,T+.17+.33,1.72,.83,.655,.38,'xiao',tong)
    # 桌上：保温杯、瓜子、标准答案、鼠标
    cyl(b,-.16,1.50,.062,T,T+.25,53,'#2f7a5a'); cyl(b,-.16,1.50,.064,T+.25,T+.33,53,'#c8ced2'); cyl(b,.28,1.52,.17,T,T+.03,50,'#f2f0e8',.20); q=RS(4); [b.put(M('gz',lambda:sph(6,8,sc=(.5,.35,1)),57),(.28+q.uniform(-.11,.11),T+.045+q.uniform(0,.03),1.52+q.uniform(-.11,.11)),q.uniform(0,6),.034,tint=H('#2a2624' if i%3 else '#e6dcc8')) for i in range(60)]; [b.put(M('gz',lambda:0,57),(.62+q.uniform(-.2,.2),T+.008,1.50+q.uniform(-.14,.14)),q.uniform(0,6),.030,tint=H('#e6dcc8')) for i in range(16)]
    decal(b,'dak','<rect width="420" height="560" fill="#fffaf0"/>'+tx(210,82,56,'标准答案','#c5281c')+''.join(f'<path d="M34 {150+i*40}H{386-(i*53)%120}" stroke="#4a463e" stroke-width="8" opacity=".7"/>' for i in range(10)),420,560,1.16,T+.004,1.52,.30,.40,57,1.,d=420,flat=True)
    yizi(b,NX,NZ,Y)
    return b
ZK=[7.2+2.0*i for i in range(9)]
KKL=dict(setsyr.PKN); reg('KJK',kjk,'KJKL',KE2,KKL,real.DAYL,.66)
@tk(2,0,2,1,'KJK',KKL,[(2,0,R_(.42,3.10,-2.95,.42,2.62,8,1190),6)])
def _(c):
    r=RS(5)
    for j,z in enumerate(ZK):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,size=SIZE.get(w,1.),blink=0)
    L_=[]
    for i in range(150):
        u=(i/150)**.8; a=u*10+.4; R=1.5+9*u; x=-.5+R*math.cos(a); y=5.0+6.5*u+.6*math.sin(a); z=7.5+R*math.sin(a)*.55+11*u
        if z<5: continue
        L_.append((z,x,y,i))
    for z,x,y,i in sorted(L_,reverse=True): H1(c,ALL[(i*7)%len(ALL)],('tan','kan','tan','wen')[i%4],x,y,z,.98,flip=x>0,op=.97,rot=.12*r.uniform(-1,1),h=300,warm=1.)
    H1(c,'mo','kan',-.35,2.85,3.1,.95,op=.97,rot=-.12,h=520,warm=1.); H1(c,'yatou','kan',1.45,2.80,3.1,1.05,flip=True,op=.97,rot=.12,h=520,warm=1.) # 从屏幕后面探头看他
    c.M('ni',NX,NZ+.02,y=1.5+.27,snap=1,contact=0,chair=True,noleg=1,rear=True,armR=-1.45,eR=-.15,armL=.20,eL=0); 
from film_kc import ZA,ZB,KCAL,KCBL
@tk(3,0,3,1,'KCA',KCAL,[(3,0,R_(-1.2,5.6,-5.2,.2,2.2,12,1080),9)])
def _(c): # 考场全景，朝正殿
    for j,z in enumerate(ZA):
        for i,x in enumerate(XS):
            if (i*5+j*3)%7==2: continue
            w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z-.62,y=.10,sit=True,rear=True,contact=0,armR=-.5,armL=.5,size=SIZE.get(w,1.),blink=0)
@tk(4,0,4,1,'KJK',KKL,[(4,0,R_(.42,4.02,.62,.42,1.30,8,1010),9)])
def _(c): kcbren(c,ZK,1)
def kcbren(c,ZB=ZK,shut=0):
    sp={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}
    for j,z in enumerate(ZB[:8]):
        for i,x in enumerate(XS):
            if (i*5+j*3)%7==2 and (i,j) not in sp: continue
            w=sp.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed' if w=='mo' or shut else ('open','open','half')[(i+j)%3],mouth='talk' if w=='yu' else 'none' if w in('laotou','man') else 'flat',look=(0,-1),armR=-.5,armL=.5,size=SIZE.get(w,1.),blink=0)
@tk(5,0,5,1,'KCB',KCBL,[(5,0,R_(.0,4.3,1.2,0,.2,12,1000),30)])
def _(c): kcbren(c,ZB,1) # 监控画面的底片：全场闭眼
if __name__=='__main__': run(sys.modules[__name__])
