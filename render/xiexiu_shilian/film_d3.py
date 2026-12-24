# -*- coding: utf-8 -*-
"""《飞升考试》动画：他们在等谁 → 当众放出来 → 倒过头 → 胶卷"""
from dh import *
import film_xd, film_lz, film_bq
from film_dj import DJP,ZH,kchun
from film_bq import river,jiaojuan
from film_bu import ZW,erji2
from film_lz import KHF,ZR,DX,DY,DZ,tianmu,KSL
kit.SH.clear()
MO=(-2.1,ZH[1]) # 墨大夫的位子
def kmo(): # 考场，墨大夫桌上那张卷子写满「不知道」
    b=kchun(); decal(b,'bzd','<rect width="600" height="520" fill="#fffaf0"/>'+tx(300,74,56,'飞升统一考试','#1d1a1c',900,SF)+tx(36,158,48,'姓名：墨大夫','#1d1a1c',800,SF,'start')+''.join(tx(36,250+i*78,60,f'{"一二三四"[i]}、不知道','#2a2624',900,SF,'start') for i in range(4)),600,520,MO[0]-.03,.482,MO[1]-.03,.62,.54,57,1.,d=520,flat=True); return b
KMO=dict(setsyr.PKN); reg('KMO',kmo,'KMOL',KE2,KMO,real.DAYL,.66)
# 0 从「不知道」往上摇，摇到一圈魂
@tk(0,0,1,0,'KMO',KMO,[(0,0,R_(-2.1,1.55,6.55,-2.1,.50,8.05,1300),1.6),(0,.24,R_(-2.1,1.60,6.40,-2.1,.55,8.05,1300),1.7),(0,.75,R_(-1.75,2.0,4.0,-1.75,2.05,8.6,1180),4.4),(0,1,R_(-1.75,2.0,3.9,-1.75,2.06,8.6,1180),4.5)])
def _(c):
    u=c.at(0); on=.2<u<2.6
    for j,z in enumerate(ZH[:8]):
        for i,x in enumerate(XS):
            if (z<c.cam[2]+.3 and (i,j)!=(2,1)) or (i,j)==(2,0): continue
            me=(i,j)==(2,1); w='mo' if me else ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,tilt=.03*math.sin(c.T*1.2+i+j),size=SIZE.get(w,1.),blink=0)
    L=[(-3.35,1.05,8.9,'fen',0),(-.95,1.0,8.9,'shusheng',1),(-3.6,2.15,9.4,'lv',0),(-.70,2.1,9.4,'wan2',1),(-2.75,2.75,9.8,'heshang',0),(-1.5,2.85,9.8,'yatou',1),(-4.3,1.6,10.4,'chan',0),(.2,1.65,10.4,'jie',1),(-2.1,3.4,10.8,'daozhang',0),(-3.6,3.3,11.2,'dizi',0),(-.6,3.35,11.2,'diao',1),(-5.0,2.7,11.8,'hanq',0),(.9,2.8,11.8,'zi',1)]
    for k,(x,y,z,w,f) in enumerate(sorted(L,key=lambda q:-q[2])): H1(c,w,'tan' if k%2 else 'kan',x,y+.05*math.sin(c.T*2.2+k*1.9),z,1.0,flip=bool(f),op=.95,rot=(.16 if not f else -.16)+.04*math.sin(c.T*2+k),h=460,warm=1.)
    if u>1.0: e=eo((u-1.0)/.5); c.M('ni',1.6-1.75*e,6.9,y=.0,flip=True,eyes='open',mouth='talk' if on else 'flat',open=[.3,.9,.5,.75][int(c.T*11)%4],armR=-1.4-.2*math.sin(u*13)*on,eR=-.1,armL=.4+.3*math.sin(u*9)*on,lean=.10,size=1.05,snap=1,blink=0)
# 1 唰地全指着你
@tk(1,0,2,0,*DAY,[(1,0,R_(0,3.4,1.6,0,3.0,12,1100),12)])
def _(c):
    u=c.at(1); dim(c,.74,4); zh=u>.38
    def one(w,x,y,h,up,i,**o):
        L=x<960; e=spr(u-.38-.012*(i%4),22,13) if zh else 0; im=hunimg(w,h,dict(sR=-1.57+up,eR=0,sL=.15,eL=-.2,iR=-1.5) if zh else dict(sR=-.12,eR=-.3,sL=.2,eL=-.2),not L,1.,**dict(dict(eyes='open',mouth='flat'),**(dict(fR='jue') if zh else {}))); k=h/300; fx=soft.FX*k if L else im.shape[1]-soft.FX*k; dx=(1 if L else -1)*26*(e-1 if zh and u<.8 else 0); c.post(lambda V:ov(V,im,int(x-fx+dx),int(y-(soft.FY-219)*k+4*math.sin(c.T*2+i))))
    for i,q in enumerate(ZW[:-4]): one(*q,i)
    m=spr(u-1.0,10,7); im=hunimg('mo',700,dict(sR=.2,sL=-.2),False,1.,eyes='happy',mouth='smile'); k=700/300; u>1.0 and c.post(lambda V:ov(V,im,int(930+200*m-soft.FX*k),int(640-(soft.FY-219)*k)))
    tucao(c,'ni',T(1)-.5,x=930,y=600-22*osc_(u-.42,16,7),r=205,kind='sheng' if u<.42 else 'jing',tilt=0,calm=True,say=lambda q:.3 if u<.42 else .7)
    for i,q in enumerate(ZW[-4:]): one(*q,i+10)
    jolt(c,T(1)+.40,14); zm(c,1+.06*es((u-.45)/.2),960,560)
# 2 画风突变：精细大脸，慢慢转眼
@tk(2,0,3,0,*DAY,[(2,0,R_(-.9,2.7,1.6,-.6,1.55,12,1150),12)])
def _(c): seats(c,ZB,n=5); bigface(c,'ni',T(2)+.02); flash(c,cl(1-c.at(2)/.1))
# 3 他趴在你肩上
@tk(3,0,4,0,*DAY,[(3,0,R_(.6,2.7,1.6,.6,1.7,12,1150),12)])
def _(c):
    u=c.at(3); river(c,90,.6,5.2,9.); seats(c,ZB,n=7); dim(c,.80,3); on=.4<u<2.2; b=5*math.sin(u*2.2)
    tucao(c,'ni',T(3)-1,x=770,y=560+b*.5,r=290,kind='wu',tilt=6,left=False,calm=True,rig=dict(sR=-1.1,eR=-.9,sL=.4,eL=-1.2))
    dian_=int(u*4)%2 if on else 0; im=hunimg('mo',860,dict(sR=(-1.5,-1.34)[dian_],eR=(-.35,-.55)[dian_],sL=1.35,eL=.45,lean=-.16),False,1.,eyes='happy',mouth='talk' if on and int(u*9)%2 else 'smile'); c.post(lambda V:ov(V,im,int(1290-soft.FX*860/300),int(1130+b+3*math.sin(u*13)*on-soft.FY*860/300)))
    q=_svg('juan7',560,420,'<g transform="rotate(-7 280 210)"><rect x="40" y="40" width="480" height="420" fill="#fffaf0" stroke="#d8cdb4" stroke-width="4"/>'+tx(280,118,56,'标准答案','#c5281c')+tx(280,216,84,'监考官','#17151a',900,SF)+'<path d="M80 250H480M80 300H420M80 350H450" stroke="#4a463e" stroke-width="8" opacity=".5"/></g>'); c.post(lambda V:ov(V,q,120,700+b))
@tk(4,0,5,0,*DAY,[(4,0,R_(.6,2.7,1.6,.6,1.7,12,1150),12)])
def _(c): [s for s in kit.SH if s['b']==3][0]['fn'](c)
card(KAP[1],T(4),3.2)
# 5 冲到镜头前喊
@tk(5,0,6,0,*DAY,[(5,0,R_(.9,2.7,1.6,.6,2.1,12,1100),12)])
def _(c): u=c.at(5); river(c,120,.2,4.6,9.); seats(c,ZB,n=7); speed(c,.75); tucao(c,'ni',T(5)+.02,x=1330,y=520,r=330+26*es(u/2.2),kind='hou',rig=dict(sR=-1.9,eR=-.1,sL=1.3,eL=1.2),say=lambda q:[1.,.55,.85,.4][int(c.T*10)%4] if q<2.2 else .3); zm(c,1+.05*es(u/2.4),1200,520)
# 6 掀耳机：放！然后整个画面跟着罗盘转过去
def qun(c,sd,ok): # 后面跳的
    r=RS(sd); L=[]
    for i in range(30): z=r.uniform(10.5,16); x=r.uniform(-10,11)*(z/12); y=r.uniform(-.3,1.)+(z-10)*.3; ok(x) and L.append((z,x,y,i))
    for z,x,y,i in sorted(L,reverse=True): zq(c,ALL[(i*7+2)%len(ALL)],x,y,z,.95,sd=i,op=.9)
@tk(6,0,7,0,'KYE',KYL,[(6,0,R_(.0,2.3,2.4,.15,2.02,7,1330),6)])
def _(c):
    u=c.at(6); ye2(c); qun(c,4,lambda x:x<1.0 or x>6); p=u>.42
    if p: c.M('dayan2',-.45,7.0,y=.70,size=1.24,snap=1,contact=0,nosh=1,eyes='none',look=(0,3),lean=.03-.05*osc_(u-.42,14,6),armR=-1.02,eR=.1,armL=1.02,eL=-.1,stR=1.32,stL=1.32,mouth='o',tilt=-.06-.10*osc_(u-.42,14,5))
    else: dja(c,-.45,.70,7.0,1.24)
    pandeng(c,0,1.30,6.3); dengzhu(c,.7); e=eo(u/.30); tucao(c,'ni',T(6)-1,x=1500+500*(1-e),y=560,r=235,kind='hou' if p else 'wu',tilt=-4,calm=not p,rig=dict(sR=-1.95,eR=-.05,sL=1.5,eL=1.5),say=lambda q:.95 if .5<u<1.25 else .3); jolt(c,T(6)+.44,12)
    k=es((u-1.22)/.58)**1.5
    if k>0: M_=cv2.getRotationMatrix2D((960,540),-360*k,1+1.1*math.sin(math.pi*min(1,k))*.5+.15*k); c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,M_,(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)))
# 7 答案铺满天，一行一行亮
def tmu(n): # 写出来几行。0 只有框，1 姓名，2~5 四道题
    base=tianmu()
    def f():
        C1,C2='#eaffff','#9ff2ff'; W,HH=2000,1120
        s=f'<rect x="20" y="20" width="1960" height="1080" rx="30" fill="#0a4a66" opacity=".86"/><rect x="20" y="20" width="1960" height="1080" rx="30" fill="none" stroke="#6ff0ff" stroke-width="10"/>'+''.join(f'<path d="M30 {y}H1970" stroke="#7ff4ff" stroke-width="2" opacity=".16"/>' for y in range(40,1100,14))+tx(80,190,90,'姓名：',C2,900,SF,'start')+'<path d="M80 392H1920" stroke="#bff8ff" stroke-width="7"/>'
        if n>=1: s+=tx(1130,330,330,'监考官','#ffffff',900,SF)
        q=('一、渡劫时该站哪里？','二、打不过怎么办？','三、看见宝物先看什么？','四、别人问你修为？'); a=('答：别人后面','答：换个地方打不过','答：旁边有没有人','答：炼气期')
        for i in range(max(0,min(4,n-1))): y=512+i*158; s+=(f'<rect x="56" y="{y-92}" width="1888" height="138" rx="18" fill="#ffd84a" opacity=".30"/>' if i==2 else '')+tx(90,y,84,q[i],C1,700,SF,'start')+tx(1130,y,84,a[i],'#ffe27a' if i==2 else '#ffffff',900,SF,'start')
        m=_svg('tianmu_%d'%n,W,HH,s).astype(F32); g=cv2.GaussianBlur(m,(0,0),16)*np.array([1.,.9,.5,.5],F32); return np.ascontiguousarray((m*.96+g*.6).clip(0,255).astype(np.uint8))
    return tex(('tmu',n),f)
W_=21.5
def huifang(c,n,ops=None,yu=None,ni=None,back=1.,dj_=True): # 雷夜考场，天上放答案
    ye2(c); bl(c,tmu(n),-1.6,3.1,17.,W_,W_*.56,key=.9,op=.93+.07*math.sin(c.T*21))
    r=RS(4)
    for j,z in enumerate(ZR):
        for i,x in enumerate(XS):
            if (i,j)==(3,0) or z-.62<c.cam[2]+.6: continue
            w=ALL[(i*4+j*5+i*j+1)%len(ALL)]; hi=(i*3+j*5)%7==0; c.M(w,x,z-.62,y=.10+(.10*abs(math.sin(c.T/BEAT*math.pi)) if hi else 0),sit=True,rear=True,contact=0,armR=-2.6+.2*math.sin(c.T*9+i) if hi else -.95-.12*math.sin(c.T*(11+i%3)*back+i*2+j),eR=.0 if hi else .6,armL=2.6 if hi else .6,eL=-.2,lean=.05*((i+j)%3-1),tilt=.05*math.sin(c.T*2.2+i*3+j),size=SIZE.get(w,1.),blink=0)
    X,Y,Z_=DX,DY,DZ
    def guang(F,J):
        for s in (-1,1):
            P0=J(X+s*.98,Y+.42,Z_)[0]
            for k,q in enumerate((-9.,-4.,1.,6.)): P1=J(-1.6+q+1.2*math.sin(c.T*1.7+k*1.5),8.5,17.)[0]; F.rib([np.array(P0)*(1-u)+np.array(P1)*u for u in np.linspace(0,1,20)],34,(255,230,120),.10+.05*math.sin(c.T*9+k),ta=.5,tb=.5)
            F.glow(*P0,90,(255,220,110),.28)
    c.F(guang)
    if dj_: ribbon(c,X+.30,Y+1.52,Z_+.80,1.9,1.,round(.4+c.T,2),.15,1); pandeng(c,X,Y+.35,Z_); dja(c,X,Y-.02,Z_+.76,1.08)
    c.M('yu',2.1,2.55,**dict(dict(rear=True,armR=-.8-.12*math.sin(c.T*12),eR=.5,armL=.5,eL=.2,size=1.08,snap=1,blink=0),**(yu or {})))
    c.M('ni',-1.15,.15,**dict(dict(eyes=ey(c.t_,'happy'),mouth='grin',armR=-2.5+.12*math.sin(c.T*5),eR=.1,armL=.9,eL=1.2,y=.06*abs(math.sin(c.T/BEAT*math.pi)),size=1.04,snap=1,blink=0),**(ni or {})))
KHC=R_(.15,1.62,-4.6,.15,4.95,10,1010)
@tk(7,0,8,0,'KHF',KHF,[(7,0,KHC,8)])
def _(c): u=c.t_=c.at(7); n=0 if u<.25 else 1 if u<.72 else min(5,2+int((u-.72)/.42)); huifang(c,n); flash(c,.6*cl(1-u/.12),(255,240,190)); zm(c,1+.035*math.exp(-max(0,(u-.72)%.42)*9)*(u>.72 and u<2.4),960,400)
# 8 后排：看不清
@tk(8,0,9,0,'KHF',KHF,[(8,0,R_(-3.9,1.62,8.6,-4.2,1.75,13.,1300),4)])
def _(c):
    u=c.at(8); ye2(c); bl(c,tmu(5),-1.6,3.1,17.,W_,W_*.56,key=.9)
    for j,z in enumerate(ZR):
        for i,x in enumerate(XS):
            if z-.62<9.4: continue
            w=ALL[(i*4+j*5+i*j+1)%len(ALL)]; k=(i+j)%3; c.M(w,x,z-.62,y=.10+.16*es(math.sin(u*5+i*2+j))*(k==0),sit=True,rear=True,contact=0,armR=-2.5 if k==1 else -.6,eR=-.7 if k==1 else 0,armL=.6,eL=-.2,lean=.13*math.sin(u*4+i*1.7+j),tilt=.12*math.sin(u*4.6+i+j*2),size=SIZE.get(w,1.),blink=0,snap=1)
# 9 放大！镜头听话，推到最大那三个字
@tk(9,0,10,0,'KHF',KHF,[(9,0,KHC,8),(9,.30,KHC,8),(9,.62,R_(.15,1.62,-4.6,-.1,12.35,17,2350),20),(9,1,R_(.15,1.62,-4.6,-.1,12.40,17,2450),20)])
def _(c): u=c.t_=c.at(9); huifang(c,5,ni=dict(mouth='yell' if u<.55 else 'grin',open=1.,armR=-2.6,armL=2.4,eL=0)); jolt(c,T(9)+1.22,16)
# 10 于坤蹦起来，卡片盖上；12 他点播
YC=R_(1.15,1.75,-.55,2.0,1.75,3.0,1350)
def dianbo(c,u,on): 
    ye2(c); bl(c,tmu(5),-1.6,3.1,17.,W_,W_*.56,key=.9)
    for j,z in enumerate(ZR):
        for i,x in enumerate(XS):
            if (i,j)==(3,0) or z-.62<c.cam[2]+.7: continue
            w=ALL[(i*4+j*5+i*j+1)%len(ALL)]; c.M(w,x,z-.62,y=.10,sit=True,rear=True,contact=0,armR=-.95-.1*math.sin(c.T*11+i),eR=.6,armL=.6,eL=-.2,size=SIZE.get(w,1.),blink=0)
    X,Y,Z_=DX,DY,DZ; ribbon(c,X+.30,Y+1.52,Z_+.80,1.9,1.,round(.4+c.T,2),.15,1); pandeng(c,X,Y+.35,Z_); dja(c,X,Y-.02,Z_+.76,1.08)
    e=spr(u-.05,11,7); c.M('yu',2.1,2.55,y=-.9+.9*e+.05*abs(math.sin(u*9))*on,eyes='happy' if int(u*2.2)%3==2 else 'open',mouth='talk' if on else 'grin',open=[.3,.95,.5,.8][int(c.T*11)%4],armR=-2.5-.25*math.sin(u*14)*(1 if on else .4),eR=-.2,armL=1.1+.2*math.sin(u*7)*on,eL=1.1,tilt=.06*math.sin(u*6)*on,size=1.12,snap=1,blink=0)
@tk(10,0,11,0,'KHF',KHF,[(10,0,YC,3.6)])
def _(c): dianbo(c,c.at(10),0)
@tk(11,0,12,0,'KHF',KHF,[(11,0,YC,3.6)])
def _(c): dianbo(c,c.at(10),0)
card(KY_,T(11),3.2)
@tk(12,0,13,0,'KHF',KHF,[(12,0,YC,3.6)])
def _(c): u=c.at(12); dianbo(c,u+3.8,1 if .15<u<1.8 else 0); zm(c,1+.05*es(u/2),1300,480)
# 13 盘往回一搓，整个画面倒着放
def tape(V,k,sd):
    o=V.out; r=RS(sd)
    for _ in range(9): y=int(r.uniform(20,1000)); h=int(r.uniform(8,34)); d=int(r.uniform(-90,90)*k); o[y:y+h]=np.roll(o[y:y+h],d,1); o[y:y+3]=cv2.addWeighted(o[y:y+3],.4,np.full_like(o[y:y+3],235),.6,0)
DAO='<path d="M70 20L10 60L70 100ZM140 20L80 60L140 100Z" fill="#fff"/>'+tx(270,88,74,'倒带','#ffffff')
@tk(13,0,14,0,'KHF',KHF,[(13,0,KHC,8)])
def _(c):
    u=c.at(13); T0_=c.T; c.T=T(7)+2.5-1.5*u; c.t_=1.; huifang(c,max(1,5-int(u/.40))); c.T=T0_; c.post(lambda V:tape(V,1.,int(c.T*12.5))); int(u*4)%2==0 and c.post(lambda V:ov(V,_svg('dao',420,120,DAO),70,60)); jolt(c,T(13)+.02,18)
# 14 倒过头了：一个变重影，于坤变回线稿
@tk(14,0,15,0,'KHF',KHF,[(14,0,R_(.15,1.62,-4.6,.15,3.6,10,1010),8)])
def _(c):
    u=c.at(14); g=u>.42; on=.7<u<2.6; ye2(c); bl(c,tmu(0),-1.6,3.1,17.,W_,W_*.56,key=.9); dim(c,.9,2); c.post(lambda V:tape(V,.25+.9*max(0,1-u/.5),int(c.T*12.5))); u<1.2 and c.post(lambda V:ov(V,_svg('dao',420,120,DAO),70,60))
    b=int(u*9)%2 if on else 0; f1=bodyfig('shusheng',850,dict(sR=-2.4,eR=-.3,sL=.2,eL=-.2),eyes='happy',mouth='grin'); put_(c,ana(f1,16) if g else f1,850,430,1230+4*math.sin(u*3),sw=0)
    rg=dict(sR=-2.5+.2*b,eR=-.2,sL=.4,eL=-.3); o=dict(eyes='open',mouth='talk',open=.3+.4*b); put_(c,xian('yu',1000,rg,**o) if g else bodyfig('yu',1000,rg,**o),1000,1000,1330+3*b)
    tucao(c,'ni',T(14)-1,x=1580,y=590,r=250,kind='sheng' if not g else 'wu',calm=True); flash(c,.7*cl(1-abs(u-.44)/.07)); jolt(c,T(14)+.44,12)
# 15 你还笑着，黑线先下来
@tk(15,0,16,0,'KHF',KHF,[(15,0,R_(.15,1.62,-4.6,.15,4.4,10,1010),8)])
def _(c):
    u=c.at(15); ye2(c); bl(c,tmu(5),-1.6,3.1,17.,W_,W_*.56,key=.9); on=1.0<u<2.3
    for j,z in enumerate(ZR):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j+1)%len(ALL)]; c.M(w,x,z-.62,y=.10,sit=True,rear=True,contact=0,armR=-.95-.12*math.sin(c.T*12+i),eR=.6,armL=.6,eL=-.2,size=SIZE.get(w,1.),blink=0)
    m=('grin' if not on else ['grin','yell'][int(u*8)%2]); put_(c,bodyfig('ni',1120,dict(sR=-.75,eR=-1.7,sL=.4,eL=-.4,lean=0),eyes='happy',mouth=m),1120,1420+(4*math.sin(u*40) if on else 0),1460); gloom(c,cl((u-.35)/.55),1130,1720,560); [drop(c,x,y,(u-t0)*.8,s) for x,y,s,t0 in ((1660,500,1.1,.7),(1120,560,.8,1.1))]; zm(c,1+.07*es(u/2.6),1420,520)
# 16 他把耳机戴回去，音量推到顶
@tk(16,0,17,0,'KYE',KYL,[(16,0,R_(0,2.25,2.7,0,2.05,7,1400),5)])
def _(c):
    u=c.at(16); ye2(c); qun(c,4,lambda x:abs(x)>1.0); q=u<.42
    if q: c.M('dayan2',0,7.0,y=.70,size=1.24,snap=1,contact=0,nosh=1,eyes='none',look=(0,3),armR=-1.02,eR=.1,armL=1.02+1.5*es((u-.15)/.25),eL=-.1-.9*es((u-.15)/.25),stR=1.32,stL=1.32,mouth='o' if u<.2 else 'smile',tilt=-.06)
    else: taizi(c,-.42,2.34,7.02,2.7); dja(c,0,.70,7.0,1.24,mouth='grin')
    pandeng(c,0,1.30,6.3); dengzhu(c,.6 if q else 1.5); zm(c,1+(.05*math.exp(-((c.T/BEAT)%1)*5)+.10*es((u-.5)/1.2) if not q else 0),960,480); jolt(c,T(16)+.44,14)
    if not q: jolt(c,T(16)+.9,10); jolt(c,T(16)+1.36,10)
# 17 交卷钟：天一下子晴了
@tk(17,0,18,0,'KSR',KSL,[(17,0,R_(4.35,3.35,5.0,5.0,3.15,10.4,1500),5.3)])
def _(c):
    u=c.at(17); k=u-.22; sw=es(u/.22) if u<.22 else 1-.35*es(k/.4)
    c.M('xiang',4.0,9.7,y=1.5,snap=1,contact=0,eyes=ey(u,'half',.8),mouth='none',look=(4,1),lean=.18*sw,armR=-2.5+1.25*sw,eR=-.2,handR=zhou_,armL=.3,size=1.05,blink=0)
    if k>0: c.F(lambda F,J:[F.rib([J(5.2+R_1*math.cos(a),3.35+R_1*math.sin(a),9.7)[0] for a in np.linspace(0,2*math.pi,48)],10*(1-v),(255,250,220),.9*(1-v),ta=.01,tb=.01) for v in ((k*1.3-.22*i) for i in range(4)) if 0<v<1 for R_1 in (.5+2.6*v,)]); jolt(c,T(17)+.22,14)
    flash(c,cl(1-u/.12))
# 18 交卷 = 胶卷
@tk(18,0,18,1,*DAY,[(18,0,R_(.6,2.6,1.6,.6,1.7,12,1150),12)])
def _(c):
    u=c.at(18); on=1.1<u<2.2; seats(c,ZB,'happy',n=8,mouth='grin'); e=spr(u-.10,9,6); b=5*abs(math.sin(u*9))*on; X=-900*(1-e)
    put_(c,bodyfig('yu',900,dict(sR=-1.35,eR=-.35,sL=1.1,eL=.8),eyes='happy',mouth='talk' if on and int(u*9)%2 else 'grin'),900,400+X,1270-b); w=es((u-.5)/.55); c.post(lambda V:ov(V,_svg('jj',1500,700,jiaojuan())[:,:int(470+1030*w)],520+X,400-b)); tucao(c,'ni',T(18)-1,x=1600,y=520+10*osc_(u-.95,14,6),r=270,kind='hou' if u<.35 else 'sheng' if u<.95 else 'wu',calm=True,say=lambda q:.8 if u<.35 else .3)
if __name__=='__main__': run_(sys.modules[__name__])
