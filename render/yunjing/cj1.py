# -*- coding: utf-8 -*-
"""第 1 集的场景。照原版仙山和「御剑站」那张的感觉：真太阳、长影子、云海、天空留够、人少。
YT 云梯（刚到）  YT3 云梯（三年后）  DTY 穿越大厅（太阳从大窗照进来）  JY 机缘台  GT 柜台里面"""
import math,numpy as np
import real3d as R3,real,setsyr,soft
from real3d import B,M,box,cyl,H,E,part,gridT,tube,cylm,rockm,tuftm,sph,boxm,noise3,maple_leaf,pk
from changjing import decal,tx,reg,hall,WZ
SF='Noto Serif CJK SC'; RN=np.random.RandomState
def _scale(c,x,z,size): D=max(.8,math.hypot(x-c.cam[0],z-c.cam[2])); px=c.cam[5]*1.75*size/D/300; return 1.6 if px<1.05 else 2.2 if px<1.6 else 3.0 if px<2.3 else 3.45
real.scale=_scale # 近景的人画细一点
def wood(b,key,svg,x,y,z,w,h,W,HH,post=.0,roof=False,col='#a87a4c'): # 木牌：两根柱子、木板、可带小瓦檐。y 是板子下沿
    if post: [cyl(b,x+u,z+.05,.055,y-post,y+h+.10,48,'#7c5636') for u in (-w*.38,w*.38)]
    box(b,x-w/2-.05,x+w/2+.05,y-.05,y+h+.05,z-.03,z+.03,42,col,.014)
    decal(b,key,'<rect width="100%" height="100%" fill="#dcb27c"/><g opacity=".32" stroke="#7a5230" stroke-width="3" fill="none">'+''.join(f'<path d="M0 {30+i*58}Q{W*.25:.0f} {12+i*58} {W*.5:.0f} {34+i*58}T{W} {26+i*58}"/>' for i in range(HH//58+1))+'</g>'+svg,W,HH,x,y+h/2,z-.036,w,h,57,1.,d=460)
    if roof: [b.put(M(('mpy',s),lambda s=s:boxm(w+.42,.045,.36,.014),42),(x,y+h+.20,z+s*.13),0,1.,(s*.62,0),H('#5f4128')) for s in (-1,1)]
# ================= 云梯 =================
_K=np.array([(.75,0,8.2),(1.7,.55,9.6),(3.3,2.0,12.6),(2.9,4.0,16.6),(-.6,6.2,20.6),(-3.6,8.5,25),(-1.6,11.0,30),(3.6,13.6,35),(7.4,16.2,41),(7.0,17.4,45)],float)
def _cat(K,n=60): # 过每个点的顺滑曲线
    P=np.vstack([2*K[0]-K[1],K,2*K[-1]-K[-2]]); O=[]
    for i in range(1,len(P)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None]; a,b_,c,d=P[i-1:i+3]; O.append(.5*((2*b_)+(-a+c)*t+(2*a-5*b_+4*c-d)*t**2+(-a+3*b_-3*c+d)*t**3))
    return np.vstack(O+[K[-1:]])
_C=_cat(_K); _S=np.concatenate([[0],np.cumsum(np.hypot(np.diff(_C[:,0]),np.diff(_C[:,2])))]); YL=_S[-1]
def at(s): return np.array([np.interp(s,_S,_C[:,k]) for k in range(3)])
def nor(s): d=at(min(YL,s+.15))-at(max(0,s-.15)); d=d/math.hypot(d[0],d[2]); return np.array([d[2],0,-d[0]]),math.atan2(d[0],d[2]) # 右手边、朝向
ST=.44 # 一级台阶多深
def zhan(s,u=0.): # 台阶上第 s 米、偏右 u 米的站位 (x,y,z)
    k=int(s/ST)*ST+ST/2; p=at(k); n,_=nor(k); return float(p[0]+n[0]*u),float(at(k+ST*.5)[1]),float(p[2]+n[2]*u)
def yunti(yr):
    b=B(); R3.top_(b,'plain'); r=RN(12); g=1+.30*yr
    for i,(x,z,w,k,y) in enumerate(((-30,62,4.6,1.0,-14),(-46,84,6.4,1.15,-16),(-17,92,5.2,1.25,-16),(33,70,4.8,1.05,-14),(52,98,7.4,1.15,-16),(24,118,6.,1.2,-16),(-74,118,8.6,1.1,-16),(80,124,9.,1.,-16),(-34,140,7.,1.25,-16),(46,150,7.6,1.2,-16))): b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,y,z),i*1.9,w,sy=w*k)
    R3.isle_(b,-27,19,88,6.6,3); R3.isle_(b,30,27,104,6.8,1)
    # 山脊：顶上刚好托住台阶，两边往云里塌
    n,m=760,150; ss=np.linspace(-.6,YL+.5,n); U=np.linspace(-1,1,m); V=np.zeros((n,m,3)); q5=noise3(np.stack(np.broadcast_arrays(ss[:,None]*1.05,U[None]*1.1,0*U[None]+5.),-1).reshape(-1,3),21,4).reshape(n,m); q3=noise3(np.stack(np.broadcast_arrays(ss[:,None]*.55,U[None]*2.6,0*U[None]+3.),-1).reshape(-1,3),7,5).reshape(n,m); q4=noise3(np.stack(np.broadcast_arrays(ss[:,None]*2.1,U[None]*7.,0*U[None]+9.),-1).reshape(-1,3),11,4).reshape(n,m)
    for i,s in enumerate(ss):
        p=at(np.clip(s,0,YL)); nn,_=nor(np.clip(s,.2,YL-.2)); a=np.abs(U); f=np.clip((a-.22)/.78,0,1); led=np.round(f*7+q3[i]*1.6)/7; lat=np.sign(U)*(np.minimum(a,.22)/.22*1.28+f*2.3+f*f*3.6)+np.sign(U)*np.minimum(1,f*4)*(1.25*q5[i]+.55*q4[i]+.8*(f-led)); dn=-.10-15.5*f**.74*(1+.10*q3[i])-.55*q4[i]*np.minimum(1,f*5)-.9*np.minimum(1,f*5)*np.abs(q5[i]); V[i]=p+nn*lat[:,None]; V[i,:,1]=p[1]+dn
    b.put(M('shanji',lambda:part(V.reshape(-1,3),gridT(n,m)[:,[0,2,1]],(1,1,1)),44))
    # 山脊两侧一根根石柱挤着，黄山那种
    for i,s in enumerate(np.arange(2.6,YL,1.55)):
        for k in (-1,1):
            w=r.uniform(1.0,1.7); p=at(s); nn,_=nor(s); d=1.35+w*r.uniform(.72,.95); tp=p[1]-r.uniform(.5,2.6); b.put(M(('pk',(i+k)%5),lambda j=(i+k)%5:R3.peak(j+3),44),(p[0]+k*nn[0]*d,-15,p[2]+k*nn[2]*d),r.uniform(0,6),w,sy=(tp+15)/5.)
            if r.rand()<.45: R3.pine(b,p[0]+k*nn[0]*d,p[2]+k*nn[2]*d,r.uniform(.20,.34)*g,i,tp-.25,-k)
    # 台阶
    for i in range(int(YL/ST)):
        s=i*ST; p=at(s+ST/2); _,yw=nor(s+ST/2); y1=at(s+ST)[1]; w=1.92+r.uniform(-.05,.05); h=max(.16,y1-at(s)[1]+.10); b.put(M(('jie',i%6),lambda i=i:boxm(1.92+.05*(i%3-1),.30,ST+.05,.022),41),(p[0],y1-.15*max(1,h/.30)+.0,p[2]),yw+r.uniform(-.015,.015),1.,(0,0),np.array(H('#cdb691'))*r.uniform(.80,1.08),sy=max(1,h/.30))
        if r.rand()<.30+.45*yr: k=r.choice([-1,1]); x,y,z=zhan(s,k*r.uniform(.72,1.05)); b.put(M(('tfd',i%4),lambda i=i:tuftm(i%4,col=('#6f8040','#a9ab5c')),47),(x,y-.02,z),r.uniform(0,6),r.uniform(.45,.9)*(1+.6*yr))
    # 石柱和铁链，铁链上挂着红绳结
    for k in (-1,1):
        P=[]
        for s in np.arange(.5,YL,1.76): x,y,z=zhan(s,k*1.10); P.append(np.array([x,y,z])); _,yw=nor(s); b.put(M('zhu',lambda:boxm(.17,1.05,.17,.02),41),(x,y+.36,z),yw,1.,(0,0),H('#bfa983')); b.put(M('zhut',lambda:sph(16,22),41),(x,y+.95,z),0,.105,tint=H('#d3bd96'))
        for i,(p,q) in enumerate(zip(P,P[1:])):
            mid=(p+q)/2+[0,.42,0]; b.put(M(('lian',k,i),lambda p=p,q=q,mid=mid:tube([p+[0,.74,0],mid,q+[0,.74,0]],[.024]*3,(1,1,1),8,24),53),tint=H('#6f665c'))
            for j in range(2+(i%2)): t=r.uniform(.2,.8); c_=(1-t)**2*(p+[0,.74,0])+2*t*(1-t)*mid+t*t*(q+[0,.74,0]); b.put(M('jie_',lambda:boxm(.075,.17,.018,.006),57),(c_[0],c_[1]-.09,c_[2]),r.uniform(-.6,.6),1.,(0,r.uniform(-.2,.2)),H('#c4301f'))
    # 顶上的机缘亭
    p=at(YL); R3.pav(b,p[0],p[1]-.1,p[2]+2.2,1.9,2); R3.pine(b,p[0]-3.0,p[2]+2.5,.9,3,p[1]-1.0)
    # 石坪上：迎客松、枫树、石头
    R3.pine(b,-5.0,9.0,.80*g,0,0.,1); R3.maple(b,6.0,9.6,.46*g,1)
    for s,k,sc in ((8.,-1,.30),(14.,1,.34),(21,-1,.34),(28,1,.36)): x,y,z=zhan(s,k*2.0); R3.pine(b,x,z,sc*g,int(s),y-1.5,-k)
    if yr: # 三年，草都长到路中间了
        for i in range(420): x,z=r.uniform(-6.5,6.5),r.uniform(1.,11.5); (x/8)**2+((z-6.4)/7)**2<.9 and b.put(M(('tfd',i%4),lambda i=i:tuftm(i%4,col=('#6f8040','#a9ab5c')),47),(x,-.02,z),r.uniform(0,6),r.uniform(.7,1.7)*(.45+.55*min(1,abs(x-.6)/2.2)))
        for i in range(260): x,z=r.normal(5.0,2.2),r.normal(8.4,1.8); b.put(M('luoye',lambda:maple_leaf(9,('#c98a3c','#c98a3c','#c98a3c'),1),47),(x,.02,z),r.uniform(0,6),r.uniform(.6,.95),tint=np.array(H(('#ffb040','#e88828','#ffd060')[i%3]))*1.3)
    # 牌子
    wood(b,'yt',tx(430,150,104,'此处距机缘','#2a1a10',900,SF)+tx(430,315,146,'约 三 年','#a3180f',900,SF),-2.35,1.02,7.7,1.78,.80,860,390,1.02,True)
    # 大妈的板凳摊和价牌
    X,Z=3.45,6.7; bs='#b8854f'
    for u,v,h in ((0,0,0),(0,0,.29),(0,0,.58),(.60,.12,0),(.60,.12,.29),(-.58,.10,0))+(((.60,.12,.58),(0,0,.87),(0,0,1.16),(-.58,.10,.29)) if yr else ()): box(b,X+u-.23,X+u+.23,h+.24,h+.285,Z+v-.13,Z+v+.13,42,bs,.012); [box(b,X+u+i*.165-.022,X+u+i*.165+.022,h,h+.24,Z+v+j*.075-.022,Z+v+j*.075+.022,42,'#94643a',.005) for i in (-1,1) for j in (-1,1)]
    wood(b,'bd%d'%yr,tx(200,128,104,'板凳','#2a1a10',900,SF)+tx(200,258,112,('五文','五十文')[yr],'#c5281c',900,SF)+('<path d="M96 292H304" stroke="#c5281c" stroke-width="7"/>' if yr else ''),X-1.12,.62,Z-.1,.80,.62,400,310,.62)
    return b
def wu(c,L): # 云雾：L=[(x,y,z,宽,浓)…]，慢慢飘
    from real import cloud
    for i,(x,y,z,w,o) in enumerate(L): cloud(c,x+.35*math.sin(c.T*.25+i*2.1)+.12*c.T,y+.10*math.sin(c.T*.4+i),z,w,i,o)
YTE=E((.74,.52,-.46),(4.3,3.72,2.88),'#3a77b0','#78aed3','#c8dce3','#fff1d4','#d3e0e4',fogd=.0036,ctop=-3.4,cden=1.,expo=.95,sk=.92,gk=.4,cl=1.)
YT3E=E((-.66,.34,-.52),(4.7,3.15,1.85),'#48709f','#9fb2c4','#f0d2a8','#ffcf88','#e8d0b0',fogd=.0042,ctop=-3.4,cden=1.,expo=.98,sk=.84,gk=.9,cl=1.)
YTL=dict(setsyr.PKN); YT3L=dict(setsyr.PKN)
reg('YT',lambda:yunti(0),'YTL',YTE,YTL,real.DAYL,.66); reg('YT3',lambda:yunti(1),'YT3L',YT3E,YT3L,((.60,.62,.65),(.18,.34,.47),(.12,.22,.32),None),.62)
# ================= 穿越大厅：左墙真的开了窗，外面是云海 =================
def _kai(): # 把左墙和假窗拿掉，换成真的窗洞
    b=hall(); X=6.4; wl=R3._m.get(('box',(.2,3.95,15),43,.012,None)); wn=R3._m['win_']; pos=lambda l:np.asarray(l[1],float).reshape(-1)
    xs=lambda l:pos(l)[3] if len(pos(l))==12 else pos(l)[9]
    n0=len(b.L); b.L=[l for l in b.L if not(l[0]==wn or (l[0]==wl and xs(l)<0))]; assert n0-len(b.L)==2,(n0-len(b.L))
    W='#d3d5c8'; q=lambda y0,y1,z0,z1,c=W:box(b,-X-.2,-X,y0,y1,z0,z1,43,c); q(-.1,1.10,-5,10); q(3.05,3.95,-5,10); q(1.10,3.05,-5,1.16); q(1.10,3.05,5.84,10); q(1.10,3.05,-.0+3.42,3.58)
    box(b,-X-.02,-X+.34,1.06,1.11,1.05,5.95,50,'#eef0ea',.012)
    for i,(z,s) in enumerate(((1.7,.30),(4.9,.34),(5.5,.24))): cyl(b,-X+.17,z,.10,1.11,1.32,50,('#b5583c','#d8b04a','#5f8f8a')[i],.13); b.put(M(('fcs',i),lambda i=i:maple_leaf(60+i,('#3f7a35','#5f9a42','#2f6430'),900),47),(-X+.17,1.52,z),i,s)
    for i,(z,x,w,k) in enumerate(((4,-46,5.,1.),(-10,-60,6.,1.1),(20,-58,5.6,.95),(8,-84,8.,1.1))): b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,-15,z),i*1.9,w,sy=w*k)
    return b
def dating():
    b=_kai() # 头顶一排吊牌、墙上的钟、墙角的行李
    for x,t,c in ((-3.2,'取号处','#2a6f9e'),(3.2,'哭诉处','#b0483a')): [cyl(b,x+u,3.0,.008,3.02,3.75,53,'#8a949c') for u in (-.6,.6)]; box(b,x-.78,x+.78,2.62,3.02,2.98,3.02,50,c,.01); decal(b,'dp'+t,f'<rect width="100%" height="100%" fill="{c}"/>'+tx(300,112,96,t,'#ffffff'),600,150,x,2.82,2.974,1.5,.375,57,1.,d=420)
    for i,(x,z,s,c) in enumerate(((-5.2,7.0,1.,'#c8503a'),(-4.72,7.12,.72,'#3f7f8a'))): box(b,x-.22*s,x+.22*s,.05,.05+.62*s,z-.13*s,z+.13*s,50,c,.04); [box(b,x-.22*s-.004,x+.22*s+.004,.05+.62*s*k,.05+.62*s*k+.014,z-.13*s-.004,z+.13*s+.004,53,'#d8d2c0',.003) for k in (.3,.7)]; [box(b,x+u*s-.012,x+u*s+.012,.05+.62*s,.05+.90*s,z-.012,z+.012,53,'#9aa3ac',.004) for u in (-.1,.1)]; box(b,x-.12*s,x+.12*s,.05+.88*s,.05+.915*s,z-.015,z+.015,50,'#2a2c30',.006)
    return b
_DE=lambda **k:E((-.80,.50,-.30),(7.6,6.3,4.5),'#3a77b0','#78aed3','#c8dce3','#fff1d4','#d3e0e4',fogd=0.,ctop=-3.2,cden=1.,cl=1.,gk=.4,**k)
_LA=[(x,3.35,z,1.05,1.12,1.06,.35) for x in (-1.4,1.4,4.2) for z in (1.,5.)]+[(-1.1,3.2,8.8,1.5,1.6,1.55,.3),(2.2,3.2,8.8,1.3,1.4,1.4,.3)]
DTR=((.58,.60,.62),(.30,.40,.47),(.13,.17,.20),None)
DTYL=dict(setsyr.CJL); reg('DTY',dating,'DTYL',_DE(expo=.90,sk=.80,lamps=_LA),DTYL,DTR,.50,(-.72,.58,.42))
# ================= 机缘台 =================
def ping(b,x,y,z,k=1.): # 小绿瓶：现在还看不出是什么
    b.put(M('pz1',lambda:cylm(0,0,0,72,[(.001,0),(.105,0),(.150,.02),(.175,.08),(.178,.16),(.150,.25),(.085,.32),(.058,.36),(.055,.44),(.075,.455),(.075,.475),(.001,.475)]),50),(x,y,z),0,k,tint=H('#1f9a58')); b.put(M('pz2',lambda:cylm(0,0,0,48,[(.001,.47),(.050,.47),(.058,.53),(.040,.575),(.001,.585)]),50),(x,y,z),0,k,tint=H('#c8402c')); b.put(M('pz3',lambda:cylm(0,0,0,72,[(.150,.245),(.158,.25),(.150,.262)],False),53),(x,y,z),0,k,tint=H('#e0b04a'))
def jiyuan():
    b=pk('plain'); r=RN(4); Z=7.4
    for i,(R,h) in enumerate(((2.35,.20),(1.75,.42),(1.18,.66))): b.put(M(('tai',i),lambda R=R:cylm(R,R-.03,.24,64),41),(0,h-.22,Z),i*.2,1.,tint=np.array(H(('#c4ad84','#d0ba90','#dcc79e')[i])))
    b.put(M('tzhu',lambda:cylm(0,0,0,48,[(.34,0),(.34,.06),(.26,.10),(.22,.30),(.24,.48),(.36,.56),(.36,.66),(.001,.66)]),41),(0,.68,Z),0,1.,tint=H('#e0cda6')); b.put(M('dian',lambda:sph(24,40,sc=(1,.34,1)),57),(0,1.38,Z),0,.27,tint=H('#b8322a')); ping(b,0,1.44,Z,1.05)
    for x in (-2.9,2.9): # 两根华表，挂红绸
        cyl(b,x,Z+.6,.21,0,3.5,41,'#d8c49a',.17); cyl(b,x,Z+.6,.34,0,.26,41,'#c4ad84'); box(b,x-.30,x+.30,3.5,3.66,Z+.30,Z+.90,41,'#c4ad84',.02); b.put(M('hbt',lambda:sph(20,28),53),(x,3.86,Z+.6),0,.20,tint=H('#e0a83c')); s=-1 if x<0 else 1
        b.put(M(('yunb',s),lambda s=s:boxm(.95,.24,.10,.05),41),(x-s*.16,2.85,Z+.6),0,1.,(0,s*.10),H('#e8d8b4'))
    b.put(M('hongchou',lambda:(lambda V:part(V.reshape(-1,3),np.vstack([gridT(60,3),gridT(60,3)[:,[0,2,1]]]),(1,1,1)))(np.array([[[-2.75+5.5*u,3.42-.42*math.sin(math.pi*u)+q+.03*math.sin(u*40),.02*math.sin(u*30)] for q in (0,.13,.26)] for u in np.linspace(0,1,60)])),57),(0,0,Z+.44),tint=H('#c4281e'))
    b.put(M('huaq',lambda:sph(20,30,.12,3),57),(0,3.20,Z+.40),0,.25,tint=H('#d8382a')); [b.put(M(('hds',s),lambda s=s:boxm(.12,.62,.02,.006),57),(s*.12,2.80,Z+.40),0,1.,(0,s*.12),H('#c4281e')) for s in (-1,1)]
    # 栏杆、闸机、告示：机缘也是要排队领的
    for x,z in ((-1.15,5.0),(-1.15,3.6),(1.75,5.0),(1.75,3.6)): cyl(b,x,z,.17,0,.035,53,'#c9a24a'); cyl(b,x,z,.030,.03,.95,53,'#d8b45c'); b.put(M('kno',lambda:sph(12,18),53),(x,.99,z),0,.055,tint=H('#e8c76a'))
    for x in (-1.15,1.75): b.put(M('rong',lambda:tube([(0,.88,0),(0,.52,.7),(0,.88,1.4)],[.040]*3,(1,1,1),14,30),57),(x,0,3.6),tint=H('#a8221c'))
    wood(b,'jy',tx(430,120,92,'机缘领取处','#2a1a10',900,SF)+tx(430,232,78,'每人限领一瓶','#a3180f',900,SF)+tx(430,322,58,'当面点清 离柜不认','#5a4632',900,SF),-2.75,.92,5.7,1.66,.76,860,366,.92,True)
    for i,(x,z,s) in enumerate(((-6.0,9.2,.95),(6.1,9.0,.9))): R3.pine(b,x,z,s,i,0.,1 if x<0 else -1)
    return b
JYL=dict(setsyr.PKN); reg('JY',jiyuan,'JYL',E((.72,.56,-.44),(4.5,3.8,2.8),'#3a77b0','#78aed3','#cfe0e4','#fff1d4','#d8e2e0',fogd=.0026,ctop=-3.4,cden=1.,expo=.95,sk=.92,gk=.6,cl=1.),JYL,real.DAYL,.66)
# ================= 柜台里面 =================
def guitai():
    import shouji as S; from chuanyue import T2
    b=_kai(); box(b,-6.6,-1.7,-.1,3.95,-5.2,-5.,43,'#d3d5c8'); box(b,1.7,6.6,-.1,3.95,-5.2,-5.,43,'#d3d5c8'); box(b,-1.7,1.7,2.6,3.95,-5.2,-5.,43,'#d3d5c8'); [box(b,x-.05,x+.05,0,2.6,-5.12,-5.02,50,'#f0f2ee',.01) for x in (-1.65,-.02,1.65)]
    y=1.06; X=-1.1 # 台面里侧：手机靠着保温杯
    ex=lambda c,w:S._e(1,c,w); s=S._ui('99999').replace('盖章很累','韩跑跑').replace('>章<','>韩<')+'<rect x="170" y="70" width="1580" height="900" fill="#0a1a1a" opacity=".35"/>'+T2(960,560,300,'大胜','#ffe07a',fam=SF,ex=ex('#a04a10',44))+T2(960,700,90,'盖章很累 +3000','#ffffff',ex=ex('#a04a10',18)); w,h=.72,.41; px,pz=-1.66,WZ+.26; yw=math.pi+.34
    b.put(M('sjs',lambda:boxm(w+.05,h+.04,.03,.014),50),(px,y+h/2+.03,pz),yw,1.,(0,0),H('#23272f')); o=.0165; decal(b,'sjp','<rect width="1580" height="900" fill="#1f6f66"/><g transform="translate(-170 -70)">'+s+'</g>',1580,900,px-o*math.sin(yw),y+h/2+.03,pz-o*math.cos(yw),w,h,51,.13,yaw=yw,d=1500)
    cyl(b,px-.16,pz-.15,.075,y,y+.40,50,'#b8483a'); cyl(b,px-.16,pz-.15,.080,y+.40,y+.52,53,'#c8ccd0',.066)
    x=X+.62; [box(b,x-.13+.004*(i%3),x+.13+.004*(i%2),y+i*.012,y+i*.012+.010,WZ+.16,WZ+.36,57,('#fdfbf2','#f0ece0')[i%2],.001) for i in range(26)] # 一摞号纸
    box(b,x+.26,x+.50,y,y+.04,WZ+.18,WZ+.36,50,'#7a2f28',.01); cyl(b,x+.38,WZ+.27,.05,y+.04,y+.16,50,'#c04a3c'); b.put(M('stk',lambda:sph(14,20),50),(x+.38,y+.20,WZ+.27),0,.065,tint=H('#d9604e'))
    cyl(b,x-.40,WZ+.30,.10,y,y+.13,50,'#e8dcc0',.135); b.put(M('mian',lambda:cylm(.125,.125,.01,40),50),(x-.40,y+.125,WZ+.30),0,1.,tint=H('#d8923a')); [b.put(M(('kz',i),lambda i=i:tube([(-.16,.0,.02*i),(.18,.05,.02*i)],[.006]*2,(1,1,1),8,6),42),(x-.40,y+.145,WZ+.30),.5,1.,tint=H('#a8693a')) for i in (-1,1)]
    decal(b,'bqt','<rect width="100%" height="100%" fill="#ffe680"/>'+tx(150,110,58,'三条告诫','#7a3a1a')+tx(150,180,40,'一 别抢瓶','#4a3a2a',700)+tx(150,232,40,'二 别追他','#4a3a2a',700)+tx(150,284,40,'三 别揉眼','#c0301e',800),300,320,-2.2,1.80,WZ+.335,.30,.32,57,1.,yaw=math.pi,d=600)
    return b
GTL=dict(setsyr.CJL); reg('GT',guitai,'GTL',_DE(expo=.98,sk=.95,lamps=_LA+[(-1.0,3.2,9.6,3.0,2.8,2.5,.3),(1.8,3.0,9.4,2.0,1.9,1.7,.3)]),GTL,DTR,.42,(-.60,.62,.55))
