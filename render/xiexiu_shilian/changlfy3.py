# -*- coding: utf-8 -*-
"""《厉飞雨》补的三场：BW 弟子比武的山崖场子 / SX 金黄大银杏树下，坡下是袖儿住的小院 / SQ 落日峰，签死契。光名都加 L"""
import math,numpy as np
import real,setsyr,real3d as R3
from changjing import reg,decal,tx
from real3d import B,M,box,cyl,E,H,part,gridT,tube,cylm,sph,boxm,tuftm,noise3
from xijing import luan,lun,shu,jue,hua,RN
from changlfy import yuanshan,caodi
SF='Noto Serif CJK SC'
def yuanpan(r,seed): # 一块铺石圆场：一圈圈弧形石板，砖缝压暗，高低不平
    n,m=150,420; q=np.linspace(0,1,n)[:,None]*r; a=np.linspace(0,2*np.pi,m,endpoint=False)[None]; X,Z=q*np.sin(a),q*np.cos(a); w=.62; k=np.floor(q/w); cn=np.maximum(1,np.round((k+.5)*w*6.283/1.0)); u=(a/6.283*cn+.37*k)%1; e=np.minimum(np.minimum(u,1-u)/cn*6.283*np.maximum(q,.1),np.minimum((q/w)%1,1-(q/w)%1)*w); id_=np.floor(a/6.283*cn+.37*k)+k*97
    h=np.sin(id_*12.9898)*43758.5453; h=h-np.floor(h); s=np.clip(e/.035,0,1); Y=.03+.012*h*s-.028*(1-s)+.006*noise3(np.stack([X*3,Z*3,0*X],-1).reshape(-1,3),seed,3).reshape(X.shape); C=(.80+.26*h)*(.42+.58*s); g=part(np.stack([X,Y,Z],-1).reshape(-1,3),gridT(n,m,True),(1,1,1)); g[2][:,:3]=C.reshape(-1,1); 
    f=g[3]; V=g[0]; a_,b_,c_=V[f[len(f)//2]]; 
    return g if np.cross(b_-a_,c_-a_)[1]>0 else (g[0],np.abs(g[1])*[1,1,1],g[2],f[:,[0,2,1]])
def qi(b,x,z,h,c,t,flip=1,rot=0.): # 一面长幡：木杆、横担、带字的布
    cyl(b,x,z,.045,0,h,48,'#7a5236'); b.put(M('qiq',lambda:lun([(.001,0),(.06,.02),(.045,.09),(.02,.17),(.001,.24)],24,30),53),(x,h,z),tint=H('#d8a848')); box(b,*sorted((x-.05*flip,x+.72*flip)),h-.14,h-.09,z-.025,z+.025,42,'#7a5236',.01)
    s=f'<path d="M0 0H200V640L100 600L0 640Z" fill="{c[0]}"/><path d="M12 12H188V618L100 583L12 618Z" fill="none" stroke="{c[1]}" stroke-width="8"/>'+''.join(tx(100,190+i*150,130,ch,c[2],900,SF) for i,ch in enumerate(t)); decal(b,'qi'+t+c[0],s,200,640,x+.38*flip,h-.12-.90,z-.03,.56,1.80,57,1.,d=420)
def luoye(b,n,seed,ok,cols,X=7.,Z=(1.5,12.)):
    r=RN(seed)
    for i in range(n):
        x,z=r.uniform(-X,X),r.uniform(*Z)
        if ok(x,z): b.put(M(('yx',i%4),lambda i=i:yinye(i%4),47),(x,.015+.02*r.random(),z),r.uniform(0,6),r.uniform(.8,1.5),(r.normal(0,.35),r.normal(0,.35)),np.array(H(cols[i%len(cols)]))*r.uniform(.85,1.1))
def yinye(k): # 银杏叶：小扇子
    t=np.linspace(-1.05,1.05,9); V=[[0,0,-.030]]+[[.042*math.sin(a),.006*math.cos(3*a+k),-.030+.055*math.cos(a)*(.86 if i==4 else 1)] for i,a in enumerate(t)]; T=[[0,i+1,i+2] for i in range(8)]; T=np.array(T+[q[::-1] for q in T],np.int32); return part(np.array(V,float),T,(1,1,1))
# ================= 比武场 =================
def biwu():
    b=B(); r=RN(71); R3.top_(b,'plain'); b.put(M('bwy',lambda:yuanpan(3.5,3),41),(.25,0,6.5),tint=H('#c9b391'))
    for i in range(34): a=i/34*6.283; q=3.62; x,z=.25+q*math.sin(a),6.5+q*math.cos(a); b.put(M(('bs',i%4),lambda i=i:R3.rockm(i%4),41),(x,.05,z),i*1.7,.20+.05*math.sin(i*3),tint=np.array(H('#a89c88'))*r.uniform(.85,1.1))
    # 大鼓：木架、红漆鼓身、皮面、一圈铜钉
    X,Z=-2.55,10.75; [cyl(b,X+s*.62,Z,.07,0,1.95,48,'#6a3e28') for s in(-1,1)]; box(b,X-.80,X+.80,1.88,1.99,Z-.06,Z+.06,42,'#7a4a30',.02); [box(b,X+s*.62-.10,X+s*.62+.10,0,.10,Z-.34,Z+.34,42,'#5a3520',.02) for s in(-1,1)]
    b.put(M('gu3',lambda:lun([(.001,0),(.50,0),(.52,.02),(.58,.16),(.60,.30),(.58,.44),(.52,.58),(.50,.60),(.001,.60)],80,80),50),(X,1.02,Z+.30),0,1.,(-math.pi/2,0),H('#b8301f')); b.put(M('gm3',lambda:cylm(.485,.485,.012,70),57),(X,1.02,Z-.302),0,1.,(-math.pi/2,0),H('#f0dcb4')); b.put(M('gm4',lambda:cylm(.19,.19,.004,50),57),(X,1.02,Z-.318),0,1.,(-math.pi/2,0),H('#c8542e')); [b.put(M('gd3',lambda:sph(8,10,sc=(1,1,.6)),53),(X+.525*math.cos(a),1.02+.525*math.sin(a),Z-.285),0,.028,tint=H('#f0c860')) for a in np.linspace(0,6.283,26,endpoint=False)]
    for x,f in((-4.25,1),(4.55,-1)): qi(b,x,10.6,4.3,('#27507e','#e8c878','#fff2cc'),'七玄',f)
    for x,z,s,k,f in((-6.2,9.4,.95,0,1),(6.3,9.2,.92,1,-1),(-8.4,12.,1.15,2,1),(8.2,12.4,1.2,0,-1),(-1.0,13.6,.95,1,1),(2.6,13.9,.88,2,-1)): R3.pine(b,x,z,s,k,-.2 if z>11 else 0.,f)
    caodi(b,lambda x,z:(x-.25)**2+(z-6.5)**2>15.2 and (x/8.6)**2+((z-6.4)/6.8)**2<1,2600,72); 
    for i,(x,z,k) in enumerate(((-5.0,7.4,.60),(5.3,6.8,.52),(5.9,7.9,.34),(-5.7,8.5,.40))): b.put(M(('ln',3),lambda:luan(3),41),(x,k*.32,z),i*1.3,k,tint=np.array(H('#a89f8c')))
    yuanshan(b,((-32,64,5.8,1.2,-12),(-15,86,6.8,1.35,-14),(6,90,6.4,1.5,-14),(27,70,6.2,1.2,-12),(50,98,8.,1.2,-14),(-58,96,8.4,1.2,-14))); return b
# ================= 银杏树下 =================
YX=('#f0b52c','#e39a1e','#f7cf4e')
def yinxing(b,x,z,s,sd,low=False,y=0.): # 老银杏：粗树干分三叉，一团团金叶
    P=[(0,-.3,0),(.05,.9,0),(-.05,2.0,.05),(.10,3.2,0),(.0,4.6,.1)]; W=[.50,.36,.31,.24,.10]; b.put(M('yxg',lambda:tube(P,W,(1,1,1),40,120),48),(x,y,z),sd,s,tint=H('#8a7462'))
    for i in range(6): a=i*1.047+.3; b.put(M(('yxr',i),lambda a=a:tube([(.22*math.cos(a),.42,.22*math.sin(a)),(.52*math.cos(a),.10,.52*math.sin(a)),(1.0*math.cos(a+.15),-.03,1.0*math.sin(a+.15))],[.17,.12,.03],(1,1,1),14,24),48),(x,y,z),sd,s,tint=H('#8a7462')) # 树根
    r=RN(sd+3); N=20
    for i in range(N):
        a=i*2.4+sd; h=3.0+2.9*(i/N)+.3*r.random(); l=2.35*math.sqrt(max(.06,1-((h-4.0)/2.4)**2)); p=np.array([math.cos(a)*l,h,math.sin(a)*l]); b.put(M(('yxb',i,sd),lambda p=p:tube([(0,2.0+.08*i,0),(p+[0,2.3,0])/2,p],[.12,.07,.02],(1,1,1),10,18),48),(x,y,z),0,s,tint=H('#7a6454')); b.put(M(('yxy',i%4),lambda i=i:R3.maple_leaf(210+i%4,YX,2600),47),(x+p[0]*s,y+p[1]*s,z+p[2]*s),r.uniform(0,6),(1.18+.25*r.random())*s,sy=.86*s)
def shuxia():
    b=B(); r=RN(81); R3.top_(b,'plain'); yinxing(b,-2.05,8.75,1.12,1)
    caodi(b,lambda x,z:(x+2.05)**2+(z-8.75)**2>.6 and (x/8.8)**2+((z-6.4)/7.)**2<1 and not(abs(x-2.2-.30*(z-6))<.45),4600,82,k=(.45,1.0)); luoye(b,5200,83,lambda x,z:((x+1.6)/5.2)**2+((z-7)/4.6)**2<r.random()**.5*1.3,YX+('#c8801c',))
    b.put(M('zuo2',lambda:lun([(.001,0),(1.02,0),(1.10,.06),(1.08,.24),(.98,.325),(.001,.335)],90,60),41),(-1.04,0,6.80),0,1.36,tint=H('#b8ad97'),sy=1.) # 坐的石台
    # 坡下小院：竹篱、木屋、晾草药的架子
    X,Z=3.5,12.4; box(b,X-1.5,X+1.5,0,1.75,Z,Z+1.9,42,'#f0c896',.01); [cyl(b,X+s*1.5,Z-.02,.075,0,1.85,48,'#6f4a32') for s in(-1,0,1)]; box(b,X-.98,X-.36,0,1.42,Z-.05,Z+.02,42,'#6a4028',.012); R3.lattice(b,X+.35,X+1.15,.70,1.36,Z-.03,'#5a3a26','#ffe9c0',.8)
    for s in(-1,1): # 茅草顶：一层压一层
        for j in range(7): b.put(M('mc',lambda:maocao(),47),(X,2.62-.135*j,Z+.95+s*(.16+.215*j)),0,1.,(-s*.56,0),np.array(H('#ffe2a0'))*(1.25-.03*j))
    for i,x in enumerate(np.arange(.75,6.3,.17)):
        if 1.55<x<2.35: continue
        cyl(b,round(x,2),10.55+.05*math.sin(i*2),.026,0,.74+.07*math.sin(i*1.7),48,('#a8a050','#c0b060')[i%2])
    for x0,x1 in((.70,1.55),(2.35,6.2)): [box(b,x0,x1,y,y+.03,10.50,10.53,48,'#8a8242',.01) for y in(.26,.54)]
    for s in(-1,1): cyl(b,3.35+s*.62,11.35,.035,0,1.05,48,'#7a5236')
    for y in(.45,.92): box(b,2.68,4.02,y,y+.035,11.32,11.38,48,'#8a6242',.01); [b.put(M(('bo',i%2),lambda i=i:lun([(.001,.02),(.19,.03),(.23,.06),(.235,.08),(.19,.045),(.001,.035)],44,30),57),(2.98+i*.37,y+.03,11.33),0,.82,(-.30,0),H('#c8a060')) for i in range(3)]; [[b.put(M('yaoc',lambda:sph(8,8,sc=(1,.4,1)),57),(2.98+i*.37+.07*math.cos(k*2.4),y+.085+.01*(k%3),11.31+.06*math.sin(k*2.4)),k,.030,tint=H(('#7a9a4a','#b8582e','#e0b84a')[i])) for k in range(9)] for i in range(3)]
    for i,(x,z,k) in enumerate(((.55,7.9,.34),(4.9,8.3,.46),(-4.5,6.2,.40))): b.put(M(('ln',3 if i else 5),lambda:luan(3),41),(x,k*.3,z),i*1.3,k,tint=np.array(H('#a89f8c')))
    yinxing(b,7.6,14.8,.80,4,y=-.2); yinxing(b,-7.4,13.6,.86,7,y=-.2); shu(b,.2,16.5,1.05,2,-.3); shu(b,-3.6,15.6,1.0,3,-.3)
    for i in range(60): x,z=r.uniform(-7,7),r.uniform(5.2,10.2); j=int(r.integers(2)); b.put(M(('hu2',j),hua(*((('#f7f3ea','#f0bc3c'),('#f4c542','#c4782a'))[j])),47),(x,-.01,z),r.uniform(0,6),r.uniform(.12,.2))
    yuanshan(b,((-30,66,5.8,1.,-10),(-12,88,6.8,1.1,-12),(12,84,6.4,1.25,-12),(34,72,6.2,1.,-10),(56,100,8.4,1.05,-12))); return b
def maocao(): # 一排茅草，边上参差
    r=np.random.default_rng(9); n=420; x=r.uniform(-1.78,1.78,n); l=r.uniform(.30,.46,n); w=.022; y=r.uniform(-.012,.030,n); d=r.normal(0,.03,n); V=np.stack([np.stack([x-w,y,0*x-.10],1),np.stack([x+w,y,0*x-.10],1),np.stack([x+d+w*.4,y-.015,l-.10],1),np.stack([x+d-w*.4,y-.015,l-.10],1)],1); V[...,2]-=.12; V=V.reshape(-1,3); i=np.arange(n)[:,None]*4; T=np.concatenate([i+[0,1,2],i+[0,2,3],i+[2,1,0],i+[3,2,0]]); return part(V,T.astype(np.int32),(1,1,1),N=np.tile([0,1.,0],(n*4,1)))
# ================= 落日峰：签死契 =================
def qi_wen(n=3): # 死契上的字：n 写到第几个名字
    s='<rect width="560" height="640" fill="#b01c18"/><rect x="14" y="14" width="532" height="612" fill="none" stroke="#e8b84a" stroke-width="9"/><rect x="30" y="30" width="500" height="580" fill="none" stroke="#e8b84a" stroke-width="3"/>'
    s+=''.join(tx(462,210+i*230,170,ch,'#ffdc7a',900,SF) for i,ch in enumerate('死契')); s+=''.join(f'<path d="M{x} 60V580" stroke="#7a100e" stroke-width="4"/>' for x in(370,255,140))
    return s+''.join(tx(312-q*115,170+i*150,104,ch,'#140c0e',900,SF) for q,w in enumerate(('张袖儿','厉飞雨','韩立')[:n]) for i,ch in enumerate(w))
def sqf(n):
    b=B(); r=RN(91); R3.top_(b,'plain'); b.put(M('sqy',lambda:yuanpan(5.2,8),41),(0,0,6.8),tint=H('#c0a68c'))
    # 立着的死契：木架子，红纸
    X,Z=.98,6.9; [cyl(b,X+s*.80,Z+.07,.055,0,1.98,48,'#5a3626') for s in(-1,1)]; [box(b,X+s*.80-.09,X+s*.80+.09,0,.08,Z-.22,Z+.36,42,'#4a2a1c',.02) for s in(-1,1)]; box(b,X-.98,X+.98,1.88,1.97,Z+.03,Z+.11,42,'#5a3626',.02); box(b,X-.80,X+.80,.36,.43,Z+.04,Z+.10,42,'#5a3626',.015)
    decal(b,'sq%d'%n,qi_wen(n),560,640,X,1.165,Z+.035,1.225,1.40,57,1.,d=700)
    # 两边的旗：自己人蓝，野狼帮黑底狼头
    for x,z in((-3.7,10.0),(-5.6,9.2)): qi(b,x,z,3.9,('#27507e','#e8c878','#fff2cc'),'七玄',1)
    for x,z in((4.0,10.0),(5.9,9.2)): qi(b,x,z,3.9,('#33241f','#b8863a','#f0c078'),'野狼',-1)
    for x,z,s,k,f in((-7.0,10.8,.9,0,1),(7.2,11.2,.95,1,-1)): R3.pine(b,x,z,s,k,-.1,f)
    for i,(x,z,k) in enumerate(((-7.2,8.4,.55),(5.1,6.2,.60),(-6.6,9.6,.42),(6.0,7.6,.40),(-2.2,12.2,.7),(2.5,12.4,.62))): b.put(M(('rk9',i%4),lambda i=i:R3.rockm(i%4),41),(x,k*.25,z),i*1.7,k,tint=np.array(H('#a08c7c')))
    caodi(b,lambda x,z:x*x+(z-6.8)**2>28 and (x/8.6)**2+((z-6.4)/6.8)**2<1,900,92)
    yuanshan(b,((-34,66,5.8,1.1,-12),(-17,90,6.8,1.2,-14),(16,92,6.6,1.3,-14),(33,70,6.2,1.1,-12),(56,100,8.4,1.1,-14),(-60,98,8.4,1.1,-14))); return b
BWL=dict(setsyr.PKN); SXL=dict(setsyr.PKN); SQL=dict(setsyr.PKN)
reg('BW',biwu,'BWL',E((-.60,.60,-.52),(4.4,3.8,2.95),'#2c78bc','#78b8dc','#d4e8ec','#fff2d6','#dce8e8',fogd=.0042,ctop=-3.4,cden=1.,expo=.95,sk=.96,gk=.4,cl=1.),BWL,real.DAYL,.62)
reg('SX',shuxia,'SXL',E((-.66,.50,-.56),(4.6,3.75,2.6),'#3a86c4','#8cc0dc','#e4eadc','#ffecc0','#e8e6d4',fogd=.0050,ctop=-3.4,cden=1.,expo=.96,sk=.95,gk=.5,cl=1.),SXL,real.DAYL,.60)
_sq=lambda:E((-.74,.34,-.58),(5.0,3.35,1.95),'#4f86c0','#f0b67c','#ffd892','#ffc468','#f6c896',fogd=.0062,ctop=-2.6,cden=1.,expo=1.02,sk=.95,gk=.9,cl=1.)
for n in(1,2,3): reg('SQ%d'%n,lambda n=n:sqf(n),'SQL%d'%n,_sq(),dict(SQL),((.60,.68,.76),(.24,.32,.42),(.16,.24,.34),None),.60)
import changjing; SQ1L,SQ2L,SQ3L=[changjing.NEW['SQL%d'%n] for n in(1,2,3)]
