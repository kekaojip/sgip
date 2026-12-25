# -*- coding: utf-8 -*-
"""《厉飞雨的一生》其余场景：LW 练武场 / LK 木桩被削断的练武场 / HA 海边酒桌带翅膀 / HB 翅膀没了 / CT 厉家祠堂 / FS 飞升台。光名都加 L"""
import math,numpy as np
import real,setsyr,real3d as R3
from changjing import reg,decal,tx
from real3d import B,M,box,cyl,E,H,FIRE,part,gridT,tube,cylm,sph,boxm,tuftm,noise3
from xijing import luan,lun,ping,shu,jue,hua,cong,GG,RN
SF='Noto Serif CJK SC'
def yuanshan(b,L): [b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,y,z),i*1.9,w,sy=w*k) for i,(x,z,w,k,y) in enumerate(L)]
def caodi(b,ok,n,seed,X=9.,Z=(1.,13.),k=(.45,.95)):
    r=RN(seed); cc=(('#4f7a2e','#9cb84e'),('#3f6f2c','#86aa44'),('#6a8a34','#b8c460'))
    for i in range(n):
        x,z=r.uniform(-X,X),r.uniform(*Z)
        if ok(x,z): i3=int(r.integers(3)); b.put(M(('cp',i%5,i3),lambda i=i,i3=i3:tuftm(20+i%5,46,.15,cc[i3]),47),(x,-.012,z),r.uniform(0,6),r.uniform(*k))
# ================= 练武场 =================
ZH=((1.35,6.45),(2.25,6.75),(3.10,6.55)) # 三根木桩
def zhuang(b,x,z,cut): # 木人桩：桩身、铁箍、两根横臂；cut 削掉上半截
    C='#a8744a'; h=.78 if cut else 1.62; b.put(M(('zz',cut),lambda:cylm(.155,.150,h,40),48),(x,0,z),0,1.,tint=H(C)); [b.put(M('zg',lambda:cylm(.164,.164,.06,40),53),(x,y,z),0,1.,tint=H('#6a5a4c')) for y in ((.14,.60) if cut else (.14,.60,1.42))]
    b.put(M('zd',lambda:cylm(.150,.150,.012,40),42),(x,h,z),0,1.,tint=H('#e8bd84')); [b.put(M(('zn',q),lambda q=q:cylm(q,q,.004,40),42),(x,h+.012+.001*j,z),0,1.,tint=H(c)) for j,(q,c) in enumerate(((.12,'#c08c54'),(.105,'#e8bd84'),(.07,'#c08c54'),(.055,'#e8bd84')))]
    if not cut: b.put(M('zb',lambda:tube([(-.44,1.10,-.06),(.44,1.10,-.06)],[.045,.045],(1,1,1),16,10),48),(x,0,z-.08),.25,1.,tint=H('#8a5a36')); b.put(M('zb2',lambda:tube([(0,.86,0),(.02,.84,-.44)],[.045,.036],(1,1,1),16,10),48),(x,0,z),0,1.,tint=H('#8a5a36'))
    else: # 掉在地上的半截
        b.put(M('zl',lambda:(lambda q:(q[0][:,[1,0,2]]*[1,1,-1],q[1][:,[1,0,2]]*[1,1,-1],q[2],q[3]))(cylm(.150,.145,.84,40)),48),(x+.05,.15,z-.62),.5+x,1.,tint=H(C)); b.put(M('zl2',lambda:(lambda q:(q[0][:,[1,0,2]]*[1,1,-1],q[1][:,[1,0,2]]*[1,1,-1],q[2],q[3]))(cylm(.158,.158,.06,40)),53),(x+.05+.62*math.cos(.5+x),.15,z-.62-.62*math.sin(.5+x)),.5+x,1.,tint=H('#6a5a4c'))
def lianwu(cut=False):
    b=B(); r=RN(31); R3.top_(b,'plain')
    for x,z in ZH: zhuang(b,x,z,cut)
    # 兵器架：两根柱、两道横木，插着枪和刀
    X,Z=-2.55,8.1; [cyl(b,X+s*.95,Z,.055,0,1.45,48,'#6a4028') for s in(-1,1)]; [box(b,X+s*.95-.09,X+s*.95+.09,0,.08,Z-.30,Z+.30,42,'#5a3520',.02) for s in(-1,1)]; [box(b,X-1.08,X+1.08,y,y+.075,Z-.05,Z+.05,42,'#7a4a2c',.018) for y in(.42,1.12)]
    for i,u in enumerate((-.72,-.40,-.08,.26,.62)):
        b.put(M(('qg',i%2),lambda i=i:tube([(0,.0,0),(.02,2.05 if i%2==0 else 1.55,.04)],[.022,.020],(1,1,1),12,10),48),(X+u,.05,Z-.12),0,1.,(0,.05),H('#a86a3c' if i%2 else '#8a3a2c'))
        if i%2==0: b.put(M('qt',lambda:sph(16,4,sc=(.055,.18,.018)),53),(X+u+.13,2.22,Z-.05),0,1.,(0,.05),H('#c8d4dc')); b.put(M('qy',lambda:sph(12,18,sc=(.06,.07,.06)),57),(X+u+.12,2.03,Z-.06),tint=H('#c5281c'))
        else: b.put(M('dt',lambda:boxm(.10,.72,.014,.006),53),(X+u+.08,1.86,Z-.07),0,1.,(0,.06),H('#c8d4dc')); b.put(M('dg_',lambda:boxm(.18,.035,.06,.01),53),(X+u+.07,1.49,Z-.07),tint=H('#d8a848'))
    # 木栅栏、树、远山
    for x in np.arange(-8.4,8.5,1.2):
        if abs(x)<.7: continue
        z=11.0-.045*x*x; cyl(b,x,z,.06,0,1.0,48,'#7a5638')
    for s in(-1,1):
        for y in(.42,.80): P=[(s*(.9+1.2*i),y,11.0-.045*(.9+1.2*i)**2) for i in range(7)]; b.put(M(('zl_',s,y),lambda P=P:tube(P,[.036]*7,(1,1,1),10,60),48),(0,0,0),tint=H('#8a6442'))
    for i,(x,z,s) in enumerate(((-6.6,12.6,.95),(6.4,12.2,.90),(9.4,15.,1.1),(-10.4,15.5,1.1))): shu(b,x,z,s,i,-.2)
    R3.pine(b,-4.6,10.2,.78,0,0.,1); R3.pine(b,4.5,11.6,.85,2,0.,-1)
    caodi(b,lambda x,z:((x/6.2)**2+((z-6.2)/4.4)**2>1 or (abs(x)>4.2)) and (x/8.6)**2+((z-6)/6.6)**2<1 or r.random()<.02,2600,32)
    for i in range(70):
        x,z=r.uniform(-7,7),r.uniform(8.6,11.6); j=int(r.integers(3)); b.put(M(('hu2',j),hua(*((('#f7f3ea','#f0bc3c'),('#f4c542','#c4782a'),('#e98fae','#f6dc7a'))[j])),47),(x,-.01,z),r.uniform(0,6),r.uniform(.13,.22))
    for i,(x,z,k) in enumerate(((-4.6,6.2,.42),(-5.0,5.4,.24),(4.9,5.6,.36),(5.3,8.2,.52))): b.put(M(('ln',3 if k>.4 else 5),lambda:luan(3),41),(x,k*.32,z),i*1.3,k,tint=np.array(H('#a89f8c')))
    yuanshan(b,((-30,62,5.6,1.,-12),(-14,84,6.6,1.15,-14),(9,92,6.2,1.3,-14),(30,70,6.,1.,-12),(52,98,8.,1.1,-14),(-58,96,8.4,1.05,-14))); return b
LWL=dict(setsyr.PKN); LKL=dict(setsyr.PKN); _lw=lambda:E((-.62,.56,-.50),(4.5,3.75,2.75),'#2f7cc0','#7cbce0','#d4e8ea','#fff2d2','#dce8e6',fogd=.0042,ctop=-3.4,cden=1.,expo=.95,sk=.96,gk=.4,cl=1.)
reg('LW',lianwu,'LWL',_lw(),LWL,real.DAYL,.62); reg('LK',lambda:lianwu(True),'LKL',_lw(),LKL,real.DAYL,.62)
# ================= 海边酒桌 =================
def haibian(chi=True):
    import film_lfy_yi as Y0
    b=B(); r=RN(41); R3.top_(b,'plain'); b.put(M('sea',lambda:R3.plane(-900,900,-900,900),54),(0,-2.6,0)); yuanshan(b,((-44,96,6.,.62,-9),(-60,130,8.,.7,-9),(34,88,5.4,.6,-9),(58,120,8.4,.8,-9),(86,150,10,.66,-9),(-110,170,12.,.6,-9),(14,160,7.,.5,-9)))
    X,Z=-.10,5.15; b.put(M('zhuo2',lambda:lun([(.001,0),(.40,0),(.40,.05),(.26,.12),(.20,.26),(.22,.36),(.44,.42),(.84,.43),(.90,.46),(.90,.51),(.86,.545),(.001,.545)],80,90),41),(X,0,Z),0,1.,tint=H('#cdb894')); yT=.545
    def tan(x,z,k,c,y=0.): b.put(M('tan2',lambda:lun([(.001,0),(.10,0),(.15,.05),(.185,.15),(.175,.24),(.125,.315),(.085,.345),(.082,.365),(.105,.385),(.001,.386)],72,70),50),(x,y,z),0,k,tint=H(c)); b.put(M('tank2',lambda:lun([(.001,.0),(.118,-.012),(.122,.02),(.10,.058),(.05,.08),(.001,.084)],60,40),57),(x,y+.372*k,z),0,k,tint=H('#c4301f')); b.put(M('tans',lambda:tube([(.112*math.cos(a),0,.112*math.sin(a)) for a in np.linspace(0,6.283,20)],[.008]*20,(1,1,1),8,60),57),(x,y+.358*k,z),0,k,tint=H('#e2b04a'))
    tan(X+.56,Z-.06,.72,'#6b4028',yT); tan(1.95,6.15,1.5,'#7a4a2c'); tan(2.50,6.55,1.3,'#5f3a26'); tan(2.36,5.72,.95,'#8a5634')
    decal(b,'jiu',f'<rect width="300" height="300" fill="#c4301f"/><rect x="12" y="12" width="276" height="276" fill="none" stroke="#ffe9b0" stroke-width="8"/>'+tx(150,214,186,'酒','#ffe9b0',900,SF),300,300,1.95,.27,5.868,.26,.26,57,1.,d=700)
    for x,z,c in ((X-.46,Z-.04,'#e8963c'),(X+.10,Z-.30,'#8fb04a')): b.put(M('pan2',lambda:lun([(.001,.01),(.08,.012),(.15,.045),(.156,.052),(.09,.0),(.001,.0)],60,40),50),(x,yT,z),0,1.,tint=H('#e4ecee')); [(b.put(M('cai2',lambda:sph(18,26,.05,2),57),(x+.055*math.cos(i*1.9)*(i>0),yT+.045+.026*(i==0),z+.055*math.sin(i*1.9)),i,.036,tint=np.array(H(c))*(.85+.08*i)),b.put(M('cye',lambda:sph(8,6,sc=(.012,.004,.02)),47),(x+.055*math.cos(i*1.9)*(i>0),yT+.082+.026*(i==0),z+.055*math.sin(i*1.9)),i,1.,tint=H('#4f8a34'))) for i in range(5)]
    WX,WZ=-1.95,8.35
    for s in(-1,1): cyl(b,WX+s*1.05,WZ+.12,.06,0,1.0,48,'#5d3a2a'); box(b,WX+s*1.05-.16,WX+s*1.05+.16,0,.07,WZ-.12,WZ+.36,42,'#5d3a2a',.02)
    box(b,WX-1.25,WX+1.25,.96,1.05,WZ+.07,WZ+.17,42,'#7a4a32',.02); box(b,WX-.30,WX+.30,1.05,1.12,WZ+.02,WZ+.22,42,'#8a5638',.02)
    if chi: Y0.yumao(b,-1,'#ffffff','#7fd4ea'); Y0.yumao(b,1,'#ffffff','#b9a6ee')
    for i,(x,z,s,f) in enumerate(((-5.6,8.8,.82,1),(5.6,9.0,.9,-1))): R3.pine(b,x,z,s,i,0.,f)
    caodi(b,lambda x,z:((x/5.6)**2+((z-6)/3.6)**2>1) and (x/8.4)**2+((z-6)/6.4)**2<1,1500,42,k=(.5,1.1))
    for i,(x,z,k) in enumerate(((-4.4,6.4,.40),(-4.9,5.7,.22),(4.3,7.4,.46),(4.9,6.6,.25))): b.put(M(('ln',3),lambda:luan(3),41),(x,k*.32,z),i*1.3,k,tint=np.array(H('#a89f8c')))
    for x,z,k in ((-3.9,7.1,.34),(3.7,7.9,.36)): b.put(M(('jue',1),lambda:jue(1),47),(x,-.02,z),x,k*.72,sy=k*1.25)
    return b
HAL=dict(setsyr.PKN); HBL=dict(setsyr.PKN); _ha=lambda:E((.74,.52,-.44),(4.4,3.75,2.85),'#2c7cc4','#6fb6de','#cfe5ea','#fff1d4','#d5e6ec',fogd=.0022,ctop=-60.,cden=0.,expo=.95,sk=.97,gk=.4,cl=1.)
reg('HA',haibian,'HAL',_ha(),HAL,real.DAYL,.64); reg('HB',lambda:haibian(False),'HBL',_ha(),HBL,real.DAYL,.64)
# ================= 厉家祠堂 =================
def pai(b,x,y,z,k,t=''): # 牌位：黑漆金边，莲座
    box(b,x-.17*k,x+.17*k,y,y+.07*k,z-.09*k,z+.09*k,50,'#5a2418',.014); box(b,x-.13*k,x+.13*k,y+.07*k,y+.62*k,z-.025*k,z+.025*k,50,'#1c1214',.012); b.put(M('pta',lambda:cylm(.13,.13,.05,40),50),(x,y+.62*k,z+.025*k),0,k,(math.pi/2,0),H('#1c1214'))
    s='<rect width="260" height="600" fill="#1c1214"/><rect x="16" y="16" width="228" height="568" fill="none" stroke="#e2b04a" stroke-width="9"/>'+(''.join(tx(130,150+i*112,96,ch,'#f4cc62',900,SF) for i,ch in enumerate(t)) if t else '<path d="M130 90V510" stroke="#b88a34" stroke-width="16" stroke-dasharray="52 26"/>')
    decal(b,'pw'+t,s,260,600,x,y+.345*k,z-.028*k,.235*k,.53*k,57,1.,d=900 if t else 300)
def citang():
    b=B(); X,Zb,Hh=3.9,8.5,3.7
    r=RN(51); [box(b,x,x+1.0-.012,-.05,0,z,z+1.0-.012,41,tuple(np.array(H('#b09a7e'))*r.uniform(.82,1.1)),.012) for x in np.arange(-5,5,1.) for z in np.arange(-3,9,1.)]
    box(b,-X-.3,X+.3,-.1,Hh+.3,Zb+.07,Zb+.25,42,'#3a2418',.01); [box(b,*sorted((q*(X+.07),q*(X+.25))),-.1,Hh+.3,2.4,Zb+.2,42,'#3a2418',.01) for q in(-1,1)]
    for i,x in enumerate(np.arange(-X,X,.30)): box(b,x,x+.292,0,Hh,Zb,Zb+.08,42,tuple(np.array(H('#7d5a42'))*r.uniform(.84,1.12)),.008,ax=1)
    for s in(-1,1): [box(b,*sorted((s*X,s*(X+.08))),0,Hh,z,z+.292,42,tuple(np.array(H('#7d5a42'))*r.uniform(.84,1.12)),.008,ax=1) for z in np.arange(2.6,Zb,.30)]
    box(b,-X-.2,X+.2,Hh,Hh+.1,2.4,Zb+.2,42,'#6a4028',.01); [box(b,x-.07,x+.07,Hh-.16,Hh,2.4,Zb,42,'#5a3420',.015) for x in np.arange(-3.6,3.7,1.2)]
    for x in(-2.75,2.75): cyl(b,x,7.15,.15,.12,Hh,50,'#9a2e22'); b.put(M('chu',lambda:lun([(.001,0),(.25,0),(.25,.05),(.21,.10),(.19,.14),(.001,.14)],60,40),41),(x,0,7.15),tint=H('#c8b898'))
    box(b,-X,X,3.05,3.36,7.03,7.27,50,'#7a2a1e',.02); [b.put(M('yh',lambda:tube([(-.42,0,0),(-.2,.10,0),(0,.0,0),(.2,.10,0),(.42,0,0)],[.02]*5,(1,1,1),10,40),53),(x,3.17,7.01),tint=H('#e2b04a')) for x in np.arange(-3,3.1,1.)]
    # 匾
    box(b,-1.05,1.05,2.52,3.02,7.08,7.16,50,'#1c1416',.02); decal(b,'bian','<rect width="840" height="200" fill="#1c1416"/><rect x="10" y="10" width="820" height="180" fill="none" stroke="#e2b04a" stroke-width="8"/>'+''.join(tx(180+i*160,146,126,ch,'#f4cc62',900,SF) for i,ch in enumerate('厉氏宗祠')),840,200,0,2.77,7.075,2.0,.476,57,1.,d=420)
    # 供桌两层，红布
    box(b,-1.75,1.75,0,.86,7.35,8.05,42,'#6a3a24',.02); box(b,-1.85,1.85,.86,.93,7.28,8.10,50,'#7a4228',.02); box(b,-1.62,1.62,.93,1.26,7.78,8.10,42,'#6a3a24',.015); box(b,-1.66,1.66,1.26,1.30,7.72,8.12,50,'#7a4228',.012)
    s='<rect width="1000" height="420" fill="#b3261c"/><rect y="372" width="1000" height="48" fill="#e2b04a"/><rect y="352" width="1000" height="8" fill="#f4d27a"/>'+''.join(f'<path d="M{100+i*200} 190m-52 0a52 52 0 1 0 104 0a52 52 0 1 0 -104 0" fill="none" stroke="#e2b04a" stroke-width="10"/><path d="M{100+i*200} 158l28 32l-28 32l-28 -32Z" fill="#e2b04a"/>' for i in range(5)); decal(b,'hongbu',s,1000,420,0,.60,7.262,2.5,.60,57,.52,d=320); box(b,-1.25,1.25,.93,.938,7.26,7.66,57,'#84201a',.002)
    pai(b,0,1.30,7.90,1.18,'厉飞雨'); [pai(b,x,1.30,7.92,.86) for x in(-.62,.62,-1.18,1.18)]
    for u,c in ((-.36,'#e8efe8'),(-.12,'#a9cfc4'),(.12,'#e8efe8'),(.36,'#c8d8e8')): ping(b,u,.94,7.46,1.3,c)
    b.put(M('lu_',lambda:lun([(.001,0),(.05,0),(.055,.03),(.12,.06),(.15,.13),(.14,.19),(.155,.215),(.135,.215),(.12,.18),(.001,.17)],60,60),53),(1.02,.94,7.52),tint=H('#a8803c')); [b.put(M('xi',lambda:tube([(0,0,0),(0,.30,0)],[.006,.005],(1,1,1),8,4),57),(1.02+u,1.11,7.52),0,1.,(0,u*2),H('#8a3a2a')) for u in(-.04,0,.04)]
    for x in(-1.48,1.48): b.put(M('zt',lambda:lun([(.001,0),(.085,0),(.09,.02),(.03,.05),(.022,.14),(.05,.17),(.055,.18),(.001,.18)],40,40),53),(x,.94,7.46),tint=H('#c8963c')); b.put(M('lz',lambda:cylm(.035,.033,.24,30),57),(x,1.12,7.46),tint=H('#d83a28'))
    # 门窗边的光格子在镜头外；地上一个蒲团
    b.put(M('pt_',lambda:lun([(.001,0),(.36,.0),(.40,.05),(.38,.11),(.30,.14),(.001,.13)],60,50),57),(-.0,0,6.35),tint=H('#c89a4c')); [b.put(M(('ptq',i),lambda i=i:tube([((.12+.09*i)*math.cos(a),0,(.12+.09*i)*math.sin(a)) for a in np.linspace(0,6.283,24)],[.012]*24,(1,1,1),8,70),57),(0,.135-.004*i*i,6.35),tint=H('#a87a34')) for i in range(3)]
    for s in(-1,1): # 两边挂着长幡
        decal(b,'fan%d'%s,'<rect width="200" height="900" fill="#7a2018"/><rect x="14" y="14" width="172" height="872" fill="none" stroke="#e2b04a" stroke-width="8"/>'+''.join(f'<path d="M100 {110+i*170}m-44 0a44 44 0 1 0 88 0a44 44 0 1 0 -88 0" fill="none" stroke="#e2b04a" stroke-width="8"/>' for i in range(5)),200,900,s*2.1,2.0,7.6,.44,1.98,57,.75,d=300)
    return b
CTL=dict(setsyr.PKN); reg('CT',citang,'CTL',E((-.48,.40,-.78),(3.9,3.0,2.0),'#7a9ab8','#b8c4c4','#e8d8b8','#ffe2b0','#d8c8a8',fogd=0.,ctop=-60.,cden=0.,expo=1.12,sk=.60,gk=.3,cl=0.,lamps=[(-1.48,1.52,7.30,.55,.36,.20,.05),(1.48,1.52,7.30,.55,.36,.20,.05),(0,3.0,5.0,.85,.72,.55,.3)]),CTL,((.56,.60,.66),(.18,.32,.44),(.10,.20,.30),(0,1.5,7.3,(.20,.42,.66),.8)),.52)
# ================= 飞升台 =================
def feisheng():
    b=R3.pk('plain'); BY='#b9bfb4'
    for i,(q,h) in enumerate(((3.9,.10),(3.45,.20),(3.0,.30))): b.put(M(('tai',i),lambda q=q:lun([(.001,0),(q,0),(q+.02,.03),(q+.02,.075),(q-.03,.10),(.001,.10)],140,60),50),(0,h-.10,6.6),0,1.,tint=np.array(H(BY))*(.92+.04*i))
    s='<rect width="1000" height="1000" fill="#b9bfb4"/>'+''.join(f'<circle cx="500" cy="500" r="{q}" fill="none" stroke="{c}" stroke-width="{w}"/>' for q,c,w in((478,'#c8a24a',14),(440,'#c8a24a',5),(250,'#c8a24a',10),(120,'#8fc0c0',8)))+''.join(f'<g transform="rotate({a} 500 500) translate(500 158)"><path d="M-58 20C-80 -14 -36 -44 -6 -20C10 -60 74 -40 56 6C90 14 82 58 40 46C10 66 -46 62 -58 20ZM-28 10C-20 -16 18 -16 18 10" fill="none" stroke="#8fc0c0" stroke-width="9"/></g>' for a in range(0,360,45))+'<path d="M500 392l34 74l74 34l-74 34l-34 74l-34 -74l-74 -34l74 -34Z" fill="#c8a24a"/>'
    b.put(M('taim',lambda:(lambda q:(lambda V,N,C,T:(V,N,C,T[np.all(np.hypot(V[T][:,:,0],V[T][:,:,2])<2.9,axis=1)]))(*q))(__import__('changjing').svgm(s,1000,1000,5.9,5.9,130,True)),50),(0,.304,6.6),0,1.)
    for i in range(15): # 栏杆望柱
        a=math.radians(-60+i*300/14+90+30-90); x,z=3.55*math.sin(a+math.pi*0),6.6+3.55*math.cos(a)
        if z<5.2: continue
        b.put(M('wz',lambda:lun([(.001,0),(.10,0),(.10,.62),(.07,.64),(.07,.68),(.11,.74),(.10,.84),(.04,.92),(.001,.93)],40,70),50),(x,.10,z),tint=H(BY))
        a2=a+math.radians(300/14); x2,z2=3.55*math.sin(a2),6.6+3.55*math.cos(a2)
        if i<14 and z2>5.2: [b.put(M(('lg',i,y),lambda x=x,z=z,x2=x2,z2=z2,y=y:tube([(x,y,z),(x2,y,z2)],[.045,.045],(1,1,1),14,6),50),tint=H(BY)) for y in(.34,.62)]
    # 牌楼
    Z=11.4
    for x in(-2.5,2.5): b.put(M('mz',lambda:lun([(.001,0),(.42,0),(.42,.14),(.32,.22),(.27,.30),(.25,4.3),(.30,4.4),(.001,4.4)],60,90),50),(x,-.1,Z),tint=H('#c9c2b0')); [b.put(M('mzh',lambda:lun([(.262,0),(.275,.02),(.275,.12),(.262,.14)],60,20),53),(x,y,Z),tint=H('#e2b04a')) for y in(.7,3.6)]
    box(b,-3.1,3.1,3.72,4.12,Z-.16,Z+.16,50,'#c9c2b0',.03); box(b,-3.12,3.12,3.80,3.84,Z-.18,Z+.18,53,'#e2b04a',.01); box(b,-3.12,3.12,4.02,4.06,Z-.18,Z+.18,53,'#e2b04a',.01); box(b,-1.1,1.1,3.0,3.66,Z-.10,Z+.02,50,'#2a6a74',.03)
    decal(b,'fst','<rect width="840" height="250" fill="#2a6a74"/><rect x="12" y="12" width="816" height="226" fill="none" stroke="#f0cc6a" stroke-width="10"/>'+''.join(tx(200+i*220,182,160,ch,'#ffe9a8',900,SF) for i,ch in enumerate('飞升台')),840,250,0,3.33,Z-.106,2.1,.625,57,1.,d=420)
    for y,w,h in((4.14,3.7,.62),(4.86,2.3,.5)): b.put(M(('dg',w),lambda w=w,h=h:R3.roofm(4,w,h,.24),55),(0,y,Z),0,1.,tint=H('#3f8f94'),sy=1.) if 0 else [b.put(M(('wp',w,s),lambda w=w,s=s:(lambda q:q)(boxm(w*2,.07,.95,.03)),55),(0,y+.22,Z+s*.36),0,1.,(-s*.55,0),H('#3f8f94')) for s in(-1,1)]; box(b,-w-.05,w+.05,y+.42,y+.54,Z-.07,Z+.07,53,'#e2b04a',.03); [b.put(M(('qj',w),lambda:tube([(0,0,0),(.22,.05,0),(.36,.24,0)],[.07,.05,.015],(1,1,1),12,20),53),(s*(w-.05),y+.44,Z),0 if s>0 else math.pi,1.,tint=H('#e2b04a')) for s in(-1,1)]
    return b
FSL=dict(setsyr.PKN); reg('FS',feisheng,'FSL',E((.70,.40,-.52),(4.7,3.7,2.6),'#4a86c4','#a8cce0','#f4e6cc','#ffe0a8','#eee4d4',fogd=.0036,ctop=-2.2,cden=1.,expo=.94,sk=.94,gk=.7,cl=1.),FSL,((.62,.66,.68),(.20,.34,.44),(.14,.24,.32),None),.60)
