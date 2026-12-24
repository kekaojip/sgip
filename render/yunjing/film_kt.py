# -*- coding: utf-8 -*-
"""《修仙公开课》第一讲：御剑飞行。悬崖边上课，长老跟高中老师一样，韩立负责上来示范"""
import sys
from leng import *
from leng import _svgn,_svg
import chuanyue
from chuanyue import *
import cj1,real,setsyr,real3d as R3
from cj1 import wood,box,cyl,H,decal,tx,reg,JYL
from real3d import M,E,pk,boxm,tuftm
from riyue import _soft
from ktt import T0,DUR,I,L
SFC='Noto Serif CJK SC'; RN=np.random.RandomState
E_=lambda a:ease(min(1.,max(0.,a)))
def J(n,st,li,c0,c1=None,foc=7):
    i=I[n]; K=[(i,0,c0,foc)]+([(i,1,c1,foc)] if c1 else []); last=i==len(L)-1; return tk(i,0,i if last else i+1,1 if last else 0,st,li,K)
# ================= 场景 =================
W_='#e8f3fb'; ln=lambda d,w=5,o=1.,dash='':f'<path d="{d}" stroke="{W_}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" stroke-dasharray="{dash}"/>'
def hei(): # 黑板：就是蓝底原理页。右下角的小字第一镜就在
    g=''.join(f'<path d="M{x} 0V950" stroke="#fff" opacity=".07" stroke-width="2"/>' for x in range(0,1800,75))+''.join(f'<path d="M0 {y}H1800" stroke="#fff" opacity=".07" stroke-width="2"/>' for y in range(0,950,75))
    s='<defs><linearGradient id="g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#123258"/><stop offset="1" stop-color="#1d4a7a"/></linearGradient></defs><rect width="1800" height="950" fill="url(#g)"/>'+g
    s+=tx(80,140,96,'御剑飞行原理',W_,900,SFC,'start')+ln('M80 172H700',5)
    s+=ln('M150 820V270M150 820H850',6)+ln('M150 270l-12 26M150 270l12 26M850 820l-26 -12M850 820l-26 12',6)+tx(120,262,44,'高度',W_,700,SFC)+tx(850,880,44,'时间',W_,700,SFC)+ln('M155 800C330 770 390 390 520 372S720 540 815 806',5,1,'18 14')
    s+=f'<g transform="translate(505 352) rotate(-6)"><path d="M-130 -8L120 -10L160 0L120 10L-130 8Z" fill="{W_}"/>'+ln('M-130 -24V24M-130 0H-172',9)+ln('M0 -12V-78M0 -60L-52 -78M0 -60L52 -78M0 -12L-16 -12M0 -12L16 -12',7)+f'<circle cx="0" cy="-112" r="34" fill="none" stroke="{W_}" stroke-width="7"/><path d="M-12 -116v4M12 -116v4M-9 -98h18" stroke="{W_}" stroke-width="6" stroke-linecap="round"/></g>'
    for i,t in enumerate(('F = 剑 × 灵力²','v = √(F ÷ 体重)','h = v × 胆子')): s+=tx(1000,340+140*i,88,t,W_,600,SFC,'start')
    s+=tx(1000,800,54,'值日：韩立','#ffe9a8',700,SFC,'start')+tx(1720,880,46,'下节：降落','#ffe9a8',700,SFC,'end'); return s
BX,BZ=-.55,9.0 # 黑板中心
def di(): # 底子：石坪、仙山，草和石头多一点
    return pk('plain')
def dian(b,x,z,i=0): # 蒲团
    cyl(b,x,z,.34,0,.10,57,('#b0483a','#3f7a6c','#b98a3a')[i%3])
def an(b,x,z,i=0,book=True): # 矮书案：案面、两块腿板，摊开的书、砚台、笔筒
    c='#9a6a3e'; box(b,x-.52,x+.52,.40,.46,z-.24,z+.24,42,c,.016); [box(b,x+k*.44-.03,x+k*.44+.03,0,.41,z-.20,z+.20,42,'#7d5430',.01) for k in (-1,1)]; box(b,x-.42,x+.42,.27,.33,z-.03,z+.02,42,'#7d5430',.008)
    if book: decal(b,'shu','<rect width="400" height="260" fill="#f7f0dc"/><path d="M200 0V260" stroke="#c9b98e" stroke-width="5"/>'+''.join(f'<path d="M{x0} {30+k*24}H{x0+150}" stroke="#6a6152" stroke-width="6" opacity=".55"/>' for x0 in (26,226) for k in range(9)),400,260,x-.10,.466,z,.42,.27,57,1.,d=300,flat=True); cyl(b,x+.36,z+.06,.05,.46,.60,57,'#4f7f8f'); [cyl(b,x+.36+k*.018,z+.06+k*.01,.006,.58,.76,42,'#c9a060') for k in (-1,0,1)]
def za(zuo=1): # 朝黑板看。zuo=0 不摆前排桌子
    b=di(); w,h=3.6,1.9; y0=.92
    box(b,BX-w/2-.10,BX+w/2+.10,y0-.10,y0+h+.10,BZ-.04,BZ+.05,42,'#8a5a34',.02); decal(b,'hei',hei(),1800,950,BX,y0+h/2,BZ-.046,w,h,57,1.,d=430); [box(b,BX+k*1.45-.06,BX+k*1.45+.06,0,y0-.05,BZ-.05,BZ+.05,42,'#7c5230',.01) for k in (-1,1)]
    box(b,BX-w/2,BX+w/2,y0-.17,y0-.12,BZ-.17,BZ-.02,42,'#8a5a34',.01); [box(b,BX+q,BX+q+.10,y0-.12,y0-.095,BZ-.12,BZ-.09,57,k,.004) for q,k in ((-.9,'#ffffff'),(-.74,'#ffe08a'),(.6,'#ffffff'))]
    for k in (-1,1): cyl(b,BX+k*2.25,BZ+.1,.07,0,3.75,48,'#7c5636')
    decal(b,'hengfu','<rect width="1800" height="170" fill="#c62f22"/><path d="M0 8H1800M0 162H1800" stroke="#f2c14e" stroke-width="7"/>'+tx(470,120,100,'只要摔不死','#ffe9a8',900,SFC)+tx(1330,120,100,'就往死里飞','#ffe9a8',900,SFC),1800,170,BX,3.42,BZ+.02,4.42,.42,57,1.,d=380)
    for i,x in enumerate((-2.45,-.75,.95) if zuo else ()): dian(b,x,5.0,i); an(b,x,5.62,i)
    return b
def zb(): # 朝学生看
    b=di(); wood(b,'daoji',tx(700,170,120,'离飞升还有','#3a2416',900,SFC)+tx(585,375,190,'36500','#c5281c',900)+tx(985,370,120,'天','#3a2416',900,SFC),0.,2.22,10.2,3.3,1.05,1400,440,post=2.22,roof=True)
    for i,(x,z) in enumerate(XB): dian(b,x,z,i); an(b,x,z-.62,i)
    return b
XB=[(0,6.3),(-1.55,6.3),(1.55,6.3),(-2.35,8.0),(-.78,8.0),(.78,8.0),(2.35,8.0)]; WB=('hanli','jie','dizi','shou','meng','han','dizi')
def zc(): # 崖边演示的地方
    b=di(); wood(b,'yanshi',tx(300,140,120,'演示区','#c5281c',900,SFC)+tx(300,250,60,'后果自负','#3a2416',700,SFC),-1.35,1.05,12.1,1.05,.52,600,300,post=1.05)
    [cyl(b,x,12.5,.035,0,.78,53,'#d8b45c') for x in (-.45,2.35)]; return b
KE=E((.72,.60,-.44),(4.5,3.9,2.9),'#3a77b0','#78aed3','#cfe0e4','#fff1d4','#d8e2e0',fogd=.0026,ctop=-3.4,cden=1.,expo=.95,sk=.92,gk=.6,cl=1.)
for k,f in (('KA',za),('KD',lambda:za(0)),('KB',zb),('KC',zc)): globals()[k+'L']=dict(setsyr.PKN); reg(k,f,k+'L',KE,globals()[k+'L'],real.DAYL,.66)
# ================= 东西 =================
def _jian(): return '<defs><linearGradient id="a" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".48" stop-color="#cfe0ea"/><stop offset=".5" stop-color="#8fa9b8"/><stop offset="1" stop-color="#5f7886"/></linearGradient><linearGradient id="b" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffe59a"/><stop offset=".6" stop-color="#d49a34"/><stop offset="1" stop-color="#8a5a1c"/></linearGradient><linearGradient id="d" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5fb09a"/><stop offset="1" stop-color="#1f5548"/></linearGradient></defs><path d="M10 60L96 30H700V90H96Z" fill="url(#a)"/><path d="M96 58H690" stroke="#fff" stroke-width="4" opacity=".7"/><path d="M696 8Q728 14 728 60T696 112Q712 60 696 8Z" fill="url(#b)"/><rect x="722" y="40" width="150" height="40" rx="12" fill="url(#d)"/>'+''.join(f'<path d="M{745+i*26} 40l-10 40" stroke="#123a30" stroke-width="5" opacity=".6"/>' for i in range(5))+'<circle cx="886" cy="60" r="24" fill="url(#b)"/>'
def jian(c,x,y,z,rot=0.,w=1.7,glow=0.): # 飞剑。(x,y,z) 是剑的正中，rot=0 横着，剑尖朝左；转 -90 度剑尖朝上
    h=w*120/920
    if glow>.01: c.w.bill(_soft('jgl',512,160,'<defs><radialGradient id="g"><stop offset="0" stop-color="#bff4ff" stop-opacity=".95"/><stop offset=".45" stop-color="#7fe0ff" stop-opacity=".45"/><stop offset="1" stop-color="#7fe0ff" stop-opacity="0"/></radialGradient></defs><ellipse cx="256" cy="80" rx="256" ry="80" fill="url(#g)"/>'),x,z+.03,w*1.35,w*.42,c.cam,y=y-w*.21,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,w*.21),op=glow,key=.05)
    c.w.bill(_soft('jian',920,120,_jian()),x,z,w,h,c.cam,y=y-h/2,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,h/2),key=-.05)
def gan(P,O,ink,G,E): P('M1 44L7 158','#c9a060','#7a5226',5); P('M1 40L2.5 66',None,'#5f3d1c',7) # 教鞭
def biyan(): pass
def zl(c,x,z,say_=False,**o): c.M('xzl2',x,z,**dict(dict(size=1.06,eyes='half',mouth='talk' if say_ else 'none',brow=-.15,look=(0,0),handR=gan),**o))
def said(c): return any(a<=c.T<b for a,b,_ in CUES)
def ban_(c,down=0.,seat=True,look=(0,0),eyes='open',skip=(),**k): # 一班学生。down 0 坐直，1 只露头顶
    for i,((x,z),w) in enumerate(zip(XB,WB)):
        if i==0 and not seat: continue
        d=E_((down-.07*((i*3)%5))/(1-.28)) if 0<down<1 else down
        o=dict(sit=True,contact=0,eyes=eyes,mouth='flat',look=look,armR=.15,armL=-.15,y=.10-.76*d,snap=1)
        if d>.4: o.update(eyes='closed',look=(0,4))
        o.update(k.get('s%d'%i,{})); c.M(w,x,z,**o)
def tui(c,a): dutch(c,0,1+a*c.t/DUR[L[c.i][0]] if hasattr(c,'i') else 1+a*c.t/4.)
# ================= 镜头 =================
@J('kai','KA',KAL,R_(.85,1.97,-.8,-.35,1.72,8.6,1190))
def _(c):
    u=c.t; tui(c,.05); zl(c,2.3,8.1,said(c),flip=True,armR=-1.75-.12*math.sin(max(0,u-.5)*14)*(u<.9),eR=-.05,look=(3,0))
    for i,(x,w) in enumerate(zip((-2.45,-.75,.95),('dizi','hanli','jie'))): c.M(w,x,5.0,y=.10,sit=True,contact=0,rear=True,faceExtra=NF,armR=.15,armL=-.15)
    a=E_((u-.05)/.3)*(1-E_((u-3.9)/.35)); a>0 and c.post(lambda V:ov(V,_svg('pm',1920,1080,T2(110,150,84,'修仙公开课','#ffffff',a='start',fam=SFC,ex='stroke="#17395e" stroke-width="14" paint-order="stroke" stroke-linejoin="round"')+T2(114,226,46,'第一讲　御剑飞行','#ffe9a8',a='start',fam=SFC,ex='stroke="#17395e" stroke-width="10" paint-order="stroke" stroke-linejoin="round"')),0,0,min(1.,a)))
@J('ban','KA',KAL,R_(.28,1.95,4.2,0,1.85,9.,1570))
def _(c): u=c.t; tui(c,.05); k=int(min(2,max(0,(u-.5)/.7))); tap=.05*abs(math.sin(u*9)); zl(c,2.05,8.35,said(c),flip=True,armR=-1.95+.17*k+tap,eR=-.02,look=(4,-1))
@J('jiao','KB',KBL,R_(.08,1.44,1.9,0,1.08,6.3,1350),foc=5)
def _(c): # 点到韩立，左右两个松了口气
    u=c.t; tui(c,.07); h=u>.55; r=E_((u-1.0)/.4)
    ban_(c,look=(0,0),s0=dict(eyes='wide' if h else 'open',mouth='o' if h and u<2.6 else 'flat',look=(0,-2)),s1=dict(eyes='happy' if r>.5 else 'open',mouth='smile' if r>.5 else 'flat',tilt=.06*r),s2=dict(eyes='happy' if r>.5 else 'open',mouth='smile' if r>.5 else 'flat',tilt=-.06*r))
FX_,FZ_=.95,14.7; FT=2.3 # 演示的位置；掉下去的那一刻
@J('fei','KC',KCL,R_(-.55,1.62,7.6,.50,1.12,13.5,1230),foc=8)
def _(c): # 飞起来了，稳住，点头，人掉了，剑没掉
    u=c.t; up=E_(u/.9); y=.35+.40*up+.05*math.sin(u*3.4); v=u-FT
    if v<0: jian(c,FX_,y,FZ_,.02*math.sin(u*5),glow=.55*up); nod=.05*math.sin(max(0,u-1.45)*11)*(1.45<u<2.2); c.M('hanli',FX_,FZ_-.05,y=y+.08,snap=1,contact=0,nosh=1,eyes='open' if u<1.4 else 'happy',mouth='flat' if u<1.4 else 'smile',look=(0,0),armR=-1.35+.06*math.sin(u*7),armL=1.35-.06*math.sin(u*7+1),eR=0,eL=0,lean=nod)
    else: # 先愣住，再掉
        w=max(0.,v-.42); a=E_((w-1.5)/.5); jian(c,FX_,.75+.05*math.sin(u*3.4)+.10*math.exp(-w*5)*math.sin(w*22),FZ_,(.02*math.sin(u*5)+.42*a)*(1-E_((w-2.8)/.4)),glow=.55)
        yy=.83+.05*math.sin(u*3.4)*(w<=0)-8.5*w*w; q=min(1,w*5); yy>-7 and c.M('hanli',FX_,FZ_-.05,y=yy,snap=1,contact=0,nosh=1,eyes='wide',mouth='flat',look=(0,3),armR=-1.35-1.4*q,armL=1.35+1.4*q,eR=0,eL=0)
@J('zuo','KA',KAL,R_(1.0,1.62,4.3,1.60,1.40,8.1,1900),foc=6)
def _(c): tui(c,.05); zl(c,1.85,8.1,said(c),flip=True,armR=-.35,eR=-.1,look=(0,1),blink=1.2)
@J('wen','KB',KBL,R_(.10,1.45,1.9,0,1.10,6.6,1230),foc=5)
def _(c): u=c.t; d=(u-1.75)/.55; ban_(c,down=.42*min(1,max(0,d)) if d>0 else 0,seat=False,eyes='open')
@J('dian','KB',KBL,R_(.10,1.45,1.9,0,1.10,6.6,1230),foc=5)
def _(c): u=c.t; ban_(c,down=.42+.58*E_((u-2.0)/.35),seat=False)
@J('shou','KB',KBL,R_(.10,1.45,1.9,0,1.10,6.6,1230),foc=5)
def _(c): # 剑自己飞回来，举手
    u=c.t; k=E_(u/.85); x=4.6*(1-k); y=1.06+.7*(1-k)+.4*math.sin(k*math.pi); r=-math.pi/2*E_((u-.55)/.45); w=.10*math.sin((u-1.1)*13)*(1.1<u<1.75); jian(c,x,y,6.2,r+w,w=1.25,glow=.5)
    q=E_((u-1.15)/.35); ban_(c,down=1-.52*q,seat=False,**{f's{i}':dict(eyes='half',look=((4 if XB[i][0]<0 else -4),-2)) for i in range(1,7)} if q>.3 else {})
@J('xia','KD',KDL,R_(1.15,1.75,3.1,2.05,1.42,9.,1330),foc=7)
def _(c): # 下课。韩立刚爬上来，听见下节课讲降落，又自己下去了
    u=c.t; zl(c,1.95,8.35,said(c),flip=True,armR=-1.5 if 1.9<u<3.6 else -.4,eR=-.05,look=(2,0))
    k=E_((u-.9)/.8)-E_((u-3.55)/1.0); k>0 and c.M('hanli',5.5,12.25,y=-1.9+1.12*k,snap=1,contact=0,eyes='half' if u<2.5 else 'open',mouth='flat',look=(-3,-1) if u>2.2 else (0,0),armR=-1.85,armL=1.85,eR=0,eL=0)
if __name__=='__main__': run(sys.modules[__name__])
