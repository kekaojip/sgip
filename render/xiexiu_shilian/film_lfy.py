# -*- coding: utf-8 -*-
"""人物志《厉飞雨》。样图三张：0 妖王问姓（海边崖上酒桌 HY）  1 溪边发病（XB）  2 刀架脖子（XB）"""
import sys
from film_ep1 import *
import kit
from real3d import B,M,part,gridT,tube,cylm,rockm,tuftm,sph,boxm,noise3,E,maple_leaf
kit.SH[:]=[]
# ================= 人物 =================
C_=people.CAST
C_['lfy']=dict(cloth='#a8322c',light='#cf5344',belt='#231d24',hair='#1f1b22',tie='#e2b04a',cut='gao',tan=.16)
C_['lfyt']=dict(C_['lfy'],tang=1)
C_['fx']=dict(cloth='#5b3f8c',light='#8463b8',belt='#d9a93c',hair='#dfe7ee',tie='#d9a93c',cut='feng')
C_['hanli']['gu']=1
_b0=soft.bun
def _bun2(P,O,c,ink,k,st):
    cut=c.get('cut'); x=3.5*k; h=c['hair']
    if cut=='gao': # 高马尾，黑红发带，两缕鬓发
        if st==0 and c.get('tang'): P('M6 -42C8 -66 -4 -86 -30 -94C-46 -98 -56 -92 -62 -84C-50 -84 -44 -76 -40 -66C-36 -54 -30 -42 -18 -34Z',h); P('M-2 -46C-2 -64 -12 -80 -32 -87C-42 -90 -49 -89 -54 -86C-42 -84 -35 -74 -30 -62C-26 -52 -20 -44 -12 -40Z','#4a3f4c',op=.85); return # 躺着：马尾散在头顶那边
        if st==0:
            P('M-2 -48C-22 -82 -66 -80 -84 -46C-94 -22 -86 8 -66 30C-70 6 -62 -12 -44 -22C-32 -28 -20 -34 -10 -40Z',h); P('M-10 -52C-32 -74 -62 -68 -74 -40C-80 -22 -78 -4 -72 8C-72 -14 -62 -28 -46 -36C-34 -42 -22 -46 -10 -52Z','#4a3f4c',op=.85); P('M-14 -56C-34 -70 -54 -64 -66 -44',None,'#8d7f8c',2.2,.7)
            P('M-8 -46C-26 -48 -40 -40 -52 -20L-44 -20C-34 -34 -22 -40 -8 -40Z','#c5362c'); return
        P(f'M-41 6C-48 -46 -18 -52 2 -51C34 -50 47 -24 40 6C38 -6 34 -16 27 -22C{17+x} -21 {9+x} -15 {5+x} -5C{2+x} -14 {-3+x} -20 {-9+x} -23C-24 -20 -35 -10 -41 6Z',h)
        P(f'M27 -22C{17+x} -21 {9+x} -15 {5+x} -5C{6+x} -20 {12+x} -32 22 -40C30 -36 33 -29 27 -22Z','#4a3f4c',op=.9); P(f'M{-9+x} -23C-24 -20 -35 -10 -40 3C-38 -16 -30 -34 -14 -42C-8 -36 -7 -29 {-9+x} -23Z','#4a3f4c',op=.8); P('M-29 -31C-22 -42 -12 -47 0 -47C-10 -42 -18 -36 -23 -28Z','#8d7f8c',op=.6)
        P('M-41 2C-47 16 -44 30 -36 40C-37 26 -35 14 -33 4Z',h); P('M40 2C45 14 43 26 37 34C37 22 36 12 34 4Z',h); O(-8,-49,11,7,'#c5362c'); O(-9,-51,7,3,'#e8705c'); return
    if cut=='feng': # 妖王：银白鬃毛往后炸，一对小短角
        if st==0: P('M-18 -46L-40 -72L-42 -50L-70 -58L-58 -34L-86 -28L-62 -12L-84 8L-56 12L-66 36L-38 30L38 30L62 34L54 12L78 6L58 -12L78 -30L54 -36L62 -60L36 -50L30 -74L12 -52L-4 -78Z',h); P('M-18 -46L-40 -72L-42 -50L-70 -58L-58 -34L-86 -28L-62 -12L-84 8L-56 12L-66 36L-38 30C-46 0 -40 -30 -18 -46Z','#8fa3bd',op=.55); P('M30 -74L12 -52L36 -50L62 -60L54 -36L78 -30C60 -40 40 -46 12 -48Z','#ffffff',op=.8); return
        P(f'M-41 4C-48 -46 -18 -53 2 -52C34 -51 47 -24 40 4C37 -10 30 -22 {16+x} -26L{4+x} -15L{-8+x} -26C-24 -23 -36 -10 -41 4Z',h); P(f'M{-8+x} -26C-24 -23 -36 -10 -41 4C-43 -24 -32 -42 -12 -47C-12 -38 -11 -31 {-8+x} -26Z','#8fa3bd',op=.6); P('M6 -47C20 -46 31 -38 35 -25C28 -33 18 -38 4 -39Z','#ffffff',op=.9)
        for s in (-1,1): P(f'M{s*20} -46C{s*22} -60 {s*32} -70 {s*46} -72C{s*42} -62 {s*40} -50 {s*33} -40Z','#2f3f5e'); P(f'M{s*36} -69C{s*39} -71 {s*43} -72 {s*46} -72C{s*43} -65 {s*41} -58 {s*39} -52Z','#e8c25a'); P(f'M{s*24} -50L{s*36} -47M{s*28} -58L{s*39} -55',None,'#8398bd',1.6,.8)
        return
    return _b0(P,O,c,ink,k,st)
soft.bun=_bun2
def mei(k): # 厉飞雨的两道剑眉：nu 凶  tong 疼  ping 平
    a={'nu':'M-23 -15L-7 -7M36 -15L20 -7','tong':'M-24 -5L-9 -13M37 -5L22 -13','ping':'M-24 -12L-8 -10M36 -12L20 -10'}[k]
    def f(P,O,ink,G,E): P(a,None,'#1f1b22',5.2); P('M27 13l10 -5M29 8l5 8',None,'#c9705c',1.8,.9)
    return people._n(f,'mei'+k)
def zhen_(P,O,ink,G,E): # 头上扎着三根银针
    mei('tong')(P,O,ink,G,E)
    for x,y,a in ((-20,-24,-24),(6,-30,2),(27,-25,22)): G(f'translate({x} {y}) rotate({a})'); P('M0 0V-30',None,'#7f8c96',3.4); P('M-.5 0V-30',None,'#f4f9fc',1.9); O(0,-31,3.2,3.2,'#e6b84c'); O(-.8,-32,1.2,1.2,'#fff3c8'); E()
def lfyi(P,O,ink,G,E): # 黑护肩、护腰、斜背带
    P('M-23 -88C-22 -100 -10 -104 -2 -103L17 -98C23 -95 24 -88 23 -82C14 -90 -10 -92 -23 -82Z','#2a232b'); P('M-20 -92C-12 -99 4 -101 16 -95',None,'#6a5a68',2.,.8); P('M-20 -90L18 -66L18 -60L-22 -84Z','#3a2c26'); P('M-19 -88.5L17 -65.5',None,'#a07a54',1.3,.9); P('M-6 -80h8v8h-8Z','#d9ae54'); P('M-22 -72h45v11h-45Z','#2a232b'); P('M-21 -69.5h43',None,'#6a5a68',1.4,.8); P('M-6 -73h12v13h-12Z','#d9ae54'); P('M-3 -70h6v7h-6Z','#7a5420')
people.LOOK['lfy']=dict(beltItems=lfyi,faceExtra=mei('ping')); people.LOOK['lfyt']=people.LOOK['lfy']
def fxl(P,O,ink,G,E): # 妖王：白剑眉、额头一道风纹
    for s in (-1,1): P(f'M{6+s*9} -9L{6+s*30} -19L{6+s*33} -14L{6+s*11} -5Z','#aebfd4')
    P('M6 -21c5 -1 7 4 3 6c-4 1 -6 -2 -4 -4',None,'#35b6d6',2.4)
def fxyi(P,O,ink,G,E): # 毛领、金襟边
    P('M-3 -92L4 -40L-8 -40L-11 -90Z','#e0b24a',op=.95); P('M-6 -90L-2 -41',None,'#fff0b8',1.2,.8)
    for i in range(11): t=i/10*math.pi; O(-1.5-27*math.cos(t),-99+14*math.sin(t),8.6,8.2,'#c9d3e2')
    for i in range(11): t=i/10*math.pi; O(-1.5-26*math.cos(t),-101.5+13*math.sin(t),7.4,6.8,'#fbfdff')
people.LOOK['fx']=dict(beltItems=fxyi,faceExtra=people._n(fxl,'fxl'))
def cup(P,O,ink,G,E): P('M-9 40h20q-1 13 -10 13t-10 -13Z','#e9e0cc'); P('M4 40h7q-1 13 -10 13q5 -3 3 -13Z','#b9a988',op=.8); O(1,40,10,3.4,'#8f4a2a'); O(1,39.6,8.4,2.4,'#c97a3c')
def wan_(P,O,ink,G,E): # 抽髓丸：粉嘟嘟一颗
    O(2,56,11,11,'#ee7fa0'); O(5,59,7.5,7,'#c9527a',op=.55); O(-2,51.5,3.8,3,'#ffe3ec'); O(-3.5,45.,4.4,5.,'#fbf6ea'); O(6.5,45.,4.4,5.,'#fbf6ea')
def tong_(P,O,ink,G,E): # 袖口里露出来的铁筒
    G('translate(1 40) rotate(-62)'); P('M-8 -6H8V40H-8Z','#4b545e'); P('M-8 -6H-3V40H-8Z','#8b98a4'); P('M4 -6H8V40H4Z','#262c34'); [P(f'M-9 {y}H9V{y+4.4}H-9Z','#c39a48') for y in (0,16,33)]; O(0,40,8,3.4,'#14181d'); O(0,40,4.6,1.9,'#d5dde2',op=.6); E()
def dao_(ang,L=112): # 雁翎刀
    def f(P,O,ink,G,E): G(f'translate(1 43) rotate({ang})'); P('M-4 -22h9v24h-9Z','#2a2024'); [P(f'M-4 {-19+i*6}l9 4',None,'#c5362c',2.2) for i in range(4)]; O(.5,-24,5.6,4.4,'#e2b04a'); P('M-11 0h23v6h-23Z','#e2b04a'); P('M-11 0h23v2.2h-23Z','#fff0b4'); P(f'M-6 6H7C10 {L*.5:.0f} 9 {L*.8:.0f} -2 {L}C-6 {L*.8:.0f} -7 {L*.4:.0f} -6 6Z','#dfe9ee'); P(f'M-6 6H-1C0 {L*.5:.0f} 0 {L*.8:.0f} -2 {L}C-6 {L*.8:.0f} -7 {L*.4:.0f} -6 6Z','#8fa4b2'); P(f'M4.6 9C7.4 {L*.5:.0f} 6.6 {L*.72:.0f} 1 {L*.92:.0f}',None,'#ffffff',1.8); E()
    return people._n(f,f'dao{ang}_{L}')
# ================= 场景一：海边崖上的酒桌，后面架着宝贝翅膀 =================
WX,WY_,WZ_=-1.95,1.02,8.35
def yumao(b,s,c1,c2): # 一扇翅膀：三层羽毛，从肩头往外扇开
    o=np.array([WX+s*.10,WY_+.42,WZ_])
    for lay,(n,l0,l1,wd,dz) in enumerate(((11,1.05,1.95,.135,.0),(9,.70,1.15,.125,-.05),(7,.42,.66,.115,-.10))):
        for i in range(n):
            u=i/(n-1); a=math.radians(172-118*u); l=l0+(l1-l0)*math.sin(math.pi*(.18+.62*u)); p=o+[s*(.10+.62*u**.8),.10+.42*math.sin(u*2.0),dz-.004*i]; k=np.array(H(c1))*(1-u*.8)+np.array(H(c2))*u*.8
            b.put(M('yum',lambda:sph(22,20,sc=(.5,1,.10)),50),(p[0]+s*math.sin(a)*l/2,p[1]-math.cos(a)*-l/2*1.,p[2]),0,wd,(0,-s*a),k*(1.-.10*lay),sy=l/2)
    b.put(M(('gu_',s),lambda:tube([(s*.05,-.46,0),(s*.12,.35,0),(s*.52,.62,0),(s*.86,.52,0)],[.05,.07,.06,.03],(1,1,1),12,40),53),(WX,WY_+.35,WZ_-.16),tint=H('#e6c46a'))
def hybj():
    b=B(); R3.top_(b,'plain'); b.put(M('sea',lambda:R3.plane(-900,900,-900,900),54),(0,-2.6,0))
    for i,(x,z,w,k) in enumerate(((-44,96,6.,.62),(-60,130,8.,.7),(34,88,5.4,.6),(58,120,8.4,.8),(86,150,10,.66),(-110,170,12.,.6),(14,160,7.,.5))): b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,-9,z),i*1.7,w,sy=w*k)
    # 石桌、酒坛、小菜
    X,Z=-.18,5.15; b.put(M('zhuo',lambda:cylm(.92,.92,.09,72),41),(X,.52,Z),0,1.,tint=H('#d6c09a')); b.put(M('zhut_',lambda:cylm(0,0,0,48,[(.46,0),(.44,.08),(.26,.18),(.24,.38),(.40,.52)],False),41),(X,0,Z),0,1.,tint=H('#b8a27a'))
    def tan(x,z,k,c,y=.61): b.put(M('tan',lambda:cylm(0,0,0,64,[(.001,0),(.11,0),(.165,.07),(.185,.17),(.165,.27),(.10,.335),(.085,.36),(.10,.385),(.001,.385)]),50),(x,y,z),0,k,tint=H(c)); b.put(M('tank',lambda:sph(16,28,sc=(1,.55,1)),57),(x,y+.385*k,z),0,.115*k,tint=H('#c4301f'))
    tan(X+.62,Z-.16,.74,'#6b4028'); tan(1.62,6.0,1.5,'#7a4a2c',0); tan(2.10,6.5,1.35,'#5f3a26',0); tan(1.98,5.55,1.0,'#8a5634',0)
    decal(b,'jiu',f'<rect width="300" height="300" fill="#c4301f"/><rect x="12" y="12" width="276" height="276" fill="none" stroke="#ffe9b0" stroke-width="8"/>'+tx(150,214,186,'酒','#ffe9b0',900,SFC),300,300,1.62,.26,5.715,.26,.26,57,1.,d=700)
    for x,z,c in ((X-.42,Z-.10,'#e8963c'),(X+.12,Z-.34,'#8fb04a')): b.put(M('pan',lambda:cylm(0,0,0,48,[(.001,.01),(.09,.012),(.15,.045),(.155,.05),(.09,.0),(.001,.0)]),50),(x,.61,z),0,1.,tint=H('#e4ecee')); [b.put(M('cai',lambda:sph(12,16,.15,2),57),(x+.055*math.cos(i*1.9)*(i>0),.65+.022*(i==0),z+.055*math.sin(i*1.9)),i,.034,tint=np.array(H(c))*(.8+.08*i)) for i in range(5)]
    b.put(M('zhk',lambda:cylm(.045,.055,.07,28),50),(X-.05,.61,Z-.12),0,1.,tint=H('#e9e0cc'))
    # 架子、翅膀
    for s in (-1,1): cyl(b,WX+s*1.05,WZ_+.12,.06,0,1.0,48,'#5d3a2a'); box(b,WX+s*1.05-.16,WX+s*1.05+.16,0,.07,WZ_-.12,WZ_+.36,42,'#5d3a2a',.02)
    box(b,WX-1.25,WX+1.25,.96,1.05,WZ_+.07,WZ_+.17,42,'#7a4a32',.02); yumao(b,-1,'#ffffff','#7fd4ea'); yumao(b,1,'#ffffff','#b9a6ee')
    wood(b,'zz',tx(300,128,108,'传家宝','#2a1a10',900,SFC)+tx(300,262,92,'不许摸','#c5281c',900,SFC),WX+.0,.22,7.55,.98,.50,600,310,.22)
    for i,(x,z,s,f) in enumerate(((-5.6,8.8,.82,1),(5.6,9.0,.9,-1))): R3.pine(b,x,z,s,i,0.,f)
    return b
HYL=dict(setsyr.PKN); reg('HY',hybj,'HYL',E((.74,.52,-.44),(4.4,3.75,2.85),'#2f78bc','#6fb2da','#cfe3e6','#fff1d4','#d5e4e8',fogd=.0022,ctop=-60.,cden=0.,expo=.95,sk=.95,gk=.4,cl=1.),HYL,real.DAYL,.64)
# ================= 场景二：山谷里的小溪 =================
XW=-.13 # 水面高
def xiz(x): return 4.15+.38*np.sin(x*.55+.6)+.16*np.sin(x*1.3) # 溪水中线
def hgt(x,z):
    d=np.abs(z-xiz(x)); w=.62+.12*np.sin(x*.9+2); ch=-.42*np.clip(1-(d/(w+.35))**2,0,1); far=np.clip((z-9.5)/16,0,1)**1.4*3.2+np.clip((np.abs(x)-6.5)/14,0,1)**1.5*4.2
    return ch+.035*np.sin(x*1.7+z*1.1)*np.clip(d-.9,0,1)+far
def gu():
    b=B(); r=RN(8)
    n,m=360,420; q=np.linspace(0,1,n); zz=-4+70*q**2.0; u=np.linspace(-1,1,m); xx=np.sign(u)*np.abs(u)**1.7*62; X,Z=np.meshgrid(xx,zz); nz=noise3(np.stack([X*.10,Z*.10,0*X+3],-1).reshape(-1,3),5,4).reshape(X.shape); Y=hgt(X,Z)+nz*np.clip((Z-9)/14,0,1)*2.2
    V=np.stack([X,Y,Z],-1); T=gridT(n,m); a,b_,c=V.reshape(-1,3)[T[0]]; T=T if np.cross(b_-a,c-a)[1]>0 else T[:,[0,2,1]]
    gx=np.gradient(Y,axis=1)/np.gradient(X,axis=1); gz=np.gradient(Y,axis=0)/np.gradient(Z,axis=0); N=np.stack([-gx,np.ones_like(gx),-gz],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    b.put(M('gudi',lambda:part(V.reshape(-1,3),T,(1,1,1),N=N.reshape(-1,3)),56))
    def shui_():
        s=np.linspace(-26,26,420); t=np.linspace(-1.05,1.05,26); Q=np.stack([np.repeat(s[:,None],26,1),np.zeros((420,26)),xiz(s)[:,None]+t[None]*1.0],-1).reshape(-1,3); TT=gridT(420,26); a,b1,c=Q[TT[0]]; TT=TT if np.cross(b1-a,c-a)[1]>0 else TT[:,[0,2,1]]; CC=np.ones((len(Q),4)); CC[:,3]=.55; return Q,np.tile([0,1.,0],(len(Q),1)),CC,TT.astype(np.int32)
    b.put(M('xishui',shui_,61),(0,XW,0))
    # 溪边石头
    for i in range(150):
        x=r.uniform(-9,9); s=r.choice([-1,1]); d=r.uniform(.55,1.15); z=float(xiz(x))+s*d; k=r.uniform(.04,.17)*(2.0 if r.rand()<.10 else 1.)
        if s<0 and -2.<x<2. and k>.12: continue
        b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,float(hgt(x,z))+k*.25,z),r.uniform(0,6),k,tint=np.array(H('#b5ab98'))*r.uniform(.8,1.12))
    # 草：岸边密，近处矮
    for i in range(1500):
        x,z=r.uniform(-9,9),r.uniform(1.2,14); d=abs(z-float(xiz(x)))
        if d<.72 or (abs(x)<1.7 and 5.0<z<6.9 and r.rand()<.72): continue
        b.put(M(('tfg',i%4),lambda i=i:tuftm(i%4,col=('#4f7a2e','#9cb84e')),47),(x,float(hgt(x,z))-.02,z),r.uniform(0,6),r.uniform(.5,1.25))
    for i in range(46): # 芦苇、高草
        x=r.uniform(-8,8); s=r.choice([-1,1]); z=float(xiz(x))+s*r.uniform(.70,.95)
        if s<0 and abs(x)<2.6 or s>0 and abs(x)<1.9: continue
        b.put(M(('luw',i%4),lambda i=i:tuftm(10+i%4,60,.24,('#5f8a34','#c2b45c')),47),(x,float(hgt(x,z))-.02,z),r.uniform(0,6),r.uniform(1.6,2.7),sy=r.uniform(2.6,4.4))
    for i in range(70): # 小花
        x,z=r.uniform(-6,6),r.uniform(5.2,11)
        if abs(x)<1.6 and z<7: continue
        y=float(hgt(x,z)); b.put(M('hua_',lambda:sph(10,12,sc=(1,.5,1)),57),(x,y+.13,z),0,r.uniform(.018,.032),tint=np.array(H(('#fff6e0','#f2b84a','#e88aa4')[i%3]))*1.2)
    for i in range(90): # 灌木
        x,z=r.uniform(-16,16),r.uniform(9.5,27)
        b.put(M(('gmu',i%4),lambda i=i:maple_leaf(70+i%4,(('#3f6f2c','#6f9a3c','#2f5a28'),('#5a8a34','#8fae48','#3f6a2a'))[i%2],1500),47),(x,float(hgt(x,z))+.18,z),r.uniform(0,6),r.uniform(.35,.85))
    for i in range(700):
        x,z=r.uniform(-18,18),r.uniform(12,26); b.put(M(('tfg',i%4),lambda i=i:tuftm(i%4,col=('#4f7a2e','#9cb84e')),47),(x,float(hgt(x,z))+.05,z),r.uniform(0,6),r.uniform(1.,2.2))
    # 树、远山
    for i,(x,z,s) in enumerate(((-4.6,8.6,.72),(-7.2,11.5,.95),(5.4,9.8,.80),(8.4,12.5,1.0),(-11,17,1.1),(12.5,19,1.15),(2.2,20,1.0),(-4.0,22,1.05),(7.0,26,1.1),(-16,27,1.2))): R3.pine(b,x,z,s,i,float(hgt(x,z))+(0 if z<9 else .2),1 if x<0 else -1)
    R3.maple(b,-3.0,12.2,.60,1,float(hgt(-3.0,12.2)))
    for i,(x,z,w,k,y) in enumerate(((-40,74,7.,1.0,-6),(-18,92,8.,1.05,-6),(10,84,7.,1.25,-6),(34,78,7.6,.95,-6),(58,96,9.,1.05,-6),(-66,100,10.,1.,-6),(-4,120,9.,1.3,-6))): b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,y,z),i*1.9,w,sy=w*k)
    return b
XBL=dict(setsyr.PKN); reg('XB',gu,'XBL',E((.66,.50,-.52),(4.6,3.75,2.65),'#3a7ab2','#7ab2d4','#d6e4dc','#fff0cc','#dbe6dc',fogd=.0058,ctop=-60.,cden=0.,expo=.95,sk=.92,gk=.5,cl=1.),XBL,real.DAYL,.60)
XBML=dict(setsyr.PKN); reg('XBM',gu,'XBML',E((-.74,.36,-.48),(4.9,3.25,1.85),'#4a78a8','#9ab8c8','#f0d8a8','#ffd08a','#ead8b4',fogd=.0062,ctop=-60.,cden=0.,expo=.98,sk=.86,gk=.9,cl=1.),XBML,((.60,.62,.65),(.18,.34,.47),(.12,.22,.32),None),.60)
def shan(F,J,x,y,z,s,seed,col=(255,240,190)): # 翅膀上的小电弧
    r=np.random.RandomState(seed)
    for _ in range(3):
        e=1 if _%2 else -1; p=np.array([x+e*r.uniform(.25,.45)*s,y+r.uniform(.25,.42)*s,z-.25]); q=p+[e*r.uniform(.35,.6)*s,-r.uniform(.15,.45)*s,0]; C=[J(*(p+(q-p)*u+[r.normal(0,.035),r.normal(0,.035),0]))[0] for u in np.linspace(0,1,8)]; k=J(*p)[1]; F.rib(C,k*.030,col,.35,True); F.rib(C,k*.010,(255,255,255),.95,False)
@tk(0,0,1,0,'HY',HYL,[(0,0,R_(-.62,1.14,1.75,-.12,1.33,6.2,1450),5)])
def _(c):
    c.F(lambda F,J:shan(F,J,WX,WY_+.4,WZ_,1.25,4))
    c.M('hanli',-.34,6.02,y=.0,snap=1,blink=9,eyes='wide',look=(-7,2),mouth='flat',brow=.5,sweat=True,tilt=-.10,lean=-.10,armR=-.12,eR=-.1,armL=.80,eL=1.45,handL=people._n(cup,'cup'))
    c.M('fx',.74,5.95,size=1.40,flip=True,snap=1,blink=9,eyes='happy',mouth='grin',lean=.13,tilt=.13,armR=-1.28,eR=.10,armL=.75,eL=1.5,handL=people._n(cup,'cup'))
@tk(1,0,2,0,'XB',XBL,[(1,0,R_(.66,.92,2.15,.52,.60,6.2,1620),5)])
def _(c):
    c.M('lfyt',2.22,6.05,y=.245,rot=1.42,snap=1,contact=0,blink=9,eyes='wide',look=(7,-8),mouth='teeth',brow=0,sweat=True,armR=-1.9,eR=-1.7,armL=-.35,eL=-1.5,hy=9,faceExtra=people._n(zhen_,'zhen_'))
    c.M('hanli',-.40,5.85,y=-.02,chair=True,snap=1,blink=9,eyes='open',look=(6,3),mouth='o',brow=.45,lean=.16,tilt=.10,armR=-2.02,eR=-.06,handR=people._n(wan_,'wan_'),fR='open',armL=.35,eL=.5)
@tk(2,0,2,1,'XBM',XBML,[(2,0,R_(-.20,.64,2.9,.20,.92,6.0,1500),5)])
def _(c):
    c.M('hanli',-.42,6.10,snap=1,blink=9,eyes='happy',mouth='smile',look=(5,-1),lean=-.06,tilt=-.12,armR=-.45,eR=-1.25,handR=people._n(tong_,'tong_'),armL=.55,eL=.9)
    c.M('lfy',.80,5.72,flip=True,snap=1,blink=9,eyes='half',mouth='frown',faceExtra=mei('nu'),lean=.08,armR=-1.86,eR=-.02,handR=dao_(9,80),armL=.35,eL=.6)
if __name__=='__main__': run(sys.modules[__name__])
