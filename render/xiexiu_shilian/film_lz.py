# -*- coding: utf-8 -*-
"""《飞升考试》后六场的图：上任写名字、神识作弊原理、罗盘回放、全部满分、韩立第五道、仙界"""
import sys,math
import film_xd as X_
from film_xd import *
from film_dj import tai,ribbon,dj,ye,shandian,yunb,hunimg,YE,shu
from film_kc import hall,KE
from dimian import fudiao,bagua,yunwen,luoye
import film_dj as D
from leng import _svg
from riyue import _soft
from changjing import decal,tx,reg,svgm
from real3d import B,M,E,H,box,cyl,boxm,cylm,sph,tube
SF='Noto Serif CJK SC'; SS='Noto Sans CJK SC'; F32=np.float32
ALL=('hanq',)+KS+('jie','dizi'); kit.SH.clear()
import film_kc as K0
def bi(P,O,ink,G,E): G('translate(1 42) rotate(-24)'); P('M-2 -46h4.4v52h-4.4Z','#a8742c'); P('M-3.4 6h7v7h-7Z','#d9a13a'); P('M-4 13Q-6 24 0 34Q6 24 4 13Z','#1d1a1c'); E()
CR=[float(os.environ.get('CR','58'))]
def cup(P,O,ink,G,E): G(f'translate(1 44) rotate({CR[0]})'); P('M-13 -4Q-12 14 0 15T13 -4Z','#eef4ee'); P('M4 -4Q6 8 0 15T13 -4Z','#b8d0c4',op=.6); O(0,-4,13,4,'#ffffff'); O(0,-4,10.5,2.8,'#b07a2c'); P('M-4 -14q-4 -6 1 -11q4 -5 0 -10M5 -14q-4 -6 1 -11q4 -5 0 -10',None,'#ffffff',2.,.65); E()
def bei(P,O,ink,G,E): G('translate(1 42) rotate(58)'); P('M-9 -34h18v40h-18Z','#2f8a5c'); P('M-9 -34h6v40h-6Z','#6fc898',op=.6); P('M-9 -46h18v12h-18Z','#d6dcdf'); E()
def dao(P,O,ink,G,E): G('translate(1 42) rotate(28)'); P('M-3 -4h6v24h-6Z','#6b3f1c'); P('M-3.6 20h7v3h-7Z','#d9a13a'); P('M-3 23h6L4 46Q0 54 -3 58Z','#dfe8ec'); P('M-3 23h2v32L-3 58Z','#8fa0aa'); E()
def paper(k,name=True,score=True): # 一张满分卷
    return _soft('mfj%d'%k,360,480,'<rect width="360" height="480" fill="#fffaf0"/><rect x="8" y="8" width="344" height="464" fill="none" stroke="#d8cdb4" stroke-width="3"/>'+tx(180,58,36,'飞升统一考试','#2a2c34',900,SF)+tx(28,126,38,'姓名','#2a2c34',700,SS,'start')+tx(226,136,66,'监考官','#1d1a1c',900,SF)+'<path d="M112 152H340" stroke="#2a2c34" stroke-width="4"/>'+''.join(f'<path d="M30 {204+i*42}H{320-(i*53+k*31)%130}" stroke="#4a463e" stroke-width="7" opacity=".55"/>' for i in range(6))+f'<g transform="rotate(-12 236 350)"><text x="236" y="392" font-family="{SF}" font-weight="900" font-size="128" text-anchor="middle" fill="#e0261c">100</text><path d="M130 412Q236 430 344 404M140 428Q240 444 340 420" stroke="#e0261c" stroke-width="7" fill="none"/></g>')
def bl(c,t,x,y,z,w,h,rot=0.,op=1.,key=0.,**k): c.w.bill(t,x,z,w,h,c.cam,y=y,fl=36,L=(1.,0),out=c.out,op=op,rot=rot,piv=(0,h/2),key=key,**k)
# ================= 1 上任 =================
GH=14.
def ksr(X=1.0):
    b=B(); far(b); hall(b,GH); Y=1.5; T=Y+.76; ground(b,17,-4,6)
    banner(b,'hfs','越国飞升统一考试　黄枫谷考点',0,6.0,GH-5.5,14.6,1.10,.66,130)
    x=-3.75; decal(b,'xz',K0.xuzhi(),1000,640,x,3.92,GH-3.2,3.9,2.5,57,1.,d=230); box(b,x-2.08,x+2.08,2.56,5.28,GH-3.18,GH-3.06,42,'#8a5a34',.03); [box(b,x+k*1.6-.07,x+k*1.6+.07,1.5,2.6,GH-3.2,GH-3.06,42,'#8a5a34',.01) for k in (-1,1)]
    K0.zhong_(b,5.2,GH-3.6,1.5)
    z0,z1=7.15,8.0; box(b,-2.9,1.75,T-.07,T,z0,z1,42,'#8a5230',.02); box(b,-2.8,1.65,Y,T-.07,z0+.08,z1-.1,42,'#a03426',.02); decal(b,'jkt2','<rect width="900" height="150" fill="#a03426"/><path d="M0 10H900M0 140H900" stroke="#ffe08a" stroke-width="6"/>'+tx(450,112,104,'监　考　台','#ffe08a',900,SF),900,150,-.55,Y+.36,z0+.074,3.6,.60,57,1.,d=230)
    def bei_(cx,z,w,h,yaw,t): # 显示器背面
        cy=T+.18+h/2; c_,s_=math.cos(yaw),math.sin(yaw); Q=lambda u,v:(cx+u*c_+v*s_,z-u*s_+v*c_)
        def bx(u,y,v,sx,sy,sz,col,bev=.03): p=Q(u,v); b.put(M(('pbx',sx,sy,sz,50,bev),lambda:boxm(sx,sy,sz,bev),50),(p[0],y,p[1]),yaw,1.,(0,0),H(col))
        bx(0,cy-.03,.05,w+.09,h+.16,.07,'#2a2e36'); bx(0,cy-.02,.0,w*.55,h*.55,.08,'#363c46'); bx(0,(T+cy)/2-.05,-.03,.12,cy-T,.05,'#8a949c',.01); bx(0,T+.014,-.02,.62,.028,.34,'#2a2e34',.012); p=Q(0,-.045); decal(b,'lingxi'+t,'<rect width="400" height="110" fill="#363c46"/>'+tx(200,80,66,t,'#aab4be',900,SF),400,110,p[0],cy+.02,p[1],w*.42,w*.115,57,1.,yaw,420)
    bei_(-1.62,7.62,1.95,.80,0.,'天眼牌'); 
    cyl(b,.42,7.42,.062,T,T+.25,53,'#2f7a5a'); cyl(b,.42,7.42,.064,T+.25,T+.33,53,'#c8ced2')
    R='#7c2f20'; Z=8.75 # 太师椅靠背
    [cyl(b,X+s*.40,Z,.032,Y+.4,Y+1.18,42,R) for s in (-1,1)]; b.put(M('ybd2',lambda:tube([(-.54,-.05,0),(-.46,.02,0),(-.2,.02,0),(0,.10,0),(.2,.02,0),(.46,.02,0),(.54,-.05,0)],[.036]*7,(1,1,1),12,50),42),(X,Y+1.19,Z),tint=H(R)); return b
KSL=dict(setsyr.PKN); reg('KSR',ksr,'KSRL',KE2,KSL,real.DAYL,.66)
@tk(0,0,1,0,'KSR',KSL,[(0,0,R_(.25,2.95,3.0,.25,2.88,8,1330),6)])
def _(c):
    c.M('ni',1.0,8.35,y=1.70,snap=1,contact=0,nosh=1,eyes='happy',mouth='grin',armL=2.05,eL=-.15,armR=-.75,eR=-1.2,handR=bi,blink=0)
    q=_soft('dabj',520,560,'<rect width="520" height="560" fill="#fffaf0"/><rect x="10" y="10" width="500" height="540" fill="none" stroke="#c5281c" stroke-width="5"/>'+tx(260,92,64,'标准答案','#c5281c')+tx(34,168,40,'姓名：','#2a2c34',700,SS,'start')+tx(262,318,158,'监考官','#17151a',900,SF)+'<path d="M24 346H496" stroke="#2a2c34" stroke-width="5"/>'+''.join(f'<path d="M34 {396+i*38}H{470-(i*83)%170}" stroke="#4a463e" stroke-width="8" opacity=".55"/>' for i in range(4)))
    bl(c,q,.02,2.46,7.95,.98,1.055,rot=.05)
    c.M('xiang',2.45,7.3,y=1.5,snap=1,contact=0,eyes='half',mouth='none',look=(4,1),lean=.10,armR=-.55,eR=-.2,handR=zhou_,armL=.15,blink=0)
# ================= 2 原理 =================
@tk(1,0,1,1,'PK',X_.setsyr.PKN if hasattr(X_,'setsyr') else setsyr.PKN,[(1,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c):
    W='#dfeefa'; L=f'stroke="{W}" fill="none" stroke-width="3.2"'; tt=lambda x,y,s,t,col=W,w=700:f'<text x="{x}" y="{y}" font-family="{SF}" fill="{col}" font-weight="{w}" font-size="{s}" text-anchor="middle">{t}</text>'
    dk=lambda x,y,w=170:f'<path d="M{x-w/2} {y}h{w}v14h-{w}ZM{x-w/2+12} {y+14}v58M{x+w/2-12} {y+14}v58" {L}/>'
    s=f'<path d="M90 872H930" {L}/>'+dk(270,800)+dk(560,800)+f'<path d="M522 798l14 -30h60l-14 30Z" fill="#fffaf0" stroke="{W}" stroke-width="2"/>'
    s+=f'<path d="M286 640C300 560 320 500 356 452" {L} stroke-dasharray="12 11"/>'
    s+='<path d="M470 356L506 772L604 772Z" fill="#ffd84a" opacity=".26"/><path d="M470 356L506 772M470 356L604 772" stroke="#ffd84a" stroke-width="3" stroke-dasharray="10 8"/>' # 魂的视线
    s+='<path d="M808 700H640" stroke="#7fe08a" stroke-width="4" stroke-dasharray="10 8" fill="none"/><path d="M652 690L636 700L652 710" stroke="#7fe08a" stroke-width="4" fill="none"/>' # 监考的视线
    s+=tt(212,560,30,'身子（闭眼）')+tt(690,330,30,'神识（在看）','#ffd84a')+tt(716,672,28,'监考视线','#7fe08a')+f'<path d="M110 872v14M910 872v14" {L}/>'
    grid=''.join(f'<path d="M{x} 0V1080" stroke="#fff" opacity=".055" stroke-width="1.5"/>' for x in range(0,1920,60))+''.join(f'<path d="M0 {y}H1920" stroke="#fff" opacity=".055" stroke-width="1.5"/>' for y in range(0,1080,60))
    z=lambda i,t,S=58,w=500:f'<text x="1040" y="{390+118*i}" font-family="{SF}" fill="#e8f3fb" font-weight="{w}" font-size="{S}">{t}</text>'
    plain(c,(74,38,16),(112,66,30)); c.post(lambda V:ov(V,_svg('ssyl',1920,1080,grid+f'<text x="110" y="150" font-family="{SF}" fill="#e8f3fb" font-weight="900" font-size="76">神识作弊原理</text><path d="M110 182H590" {L}/>'+s+z(0,'神识 = 不用身子的眼睛')+z(1,'眼睛 = 54 双')+z(2,'监考 = 1 双')+z(3,'∴ 建议别抬头',82,900)),0,0))
    put_(c,bodyfig('mo',250,None,eyes='closed',mouth='flat'),250,186,872); put_(c,bodyfig('hanq',230,None,eyes='open',mouth='flat',look=(-2,2)),230,684,872) if 0 else None
    put_(c,bodyfig('ni',270,dict(sR=.1,sL=.2),eyes='happy',mouth='smile'),270,868,872)
    h=hunimg('mo',300,dict(sR=-1.25,eR=-.3,sL=.5,eL=-.5,lean=.2),eyes='wide',mouth='o',warm=1.); c.post(lambda V:ov(V,h,int(420-soft.FX),int(560-soft.FY)))
# ================= 3 罗盘回放 =================
DX,DY,DZ=(6.0,2.75,7.2)
def khf():
    b=B(); ground(b,17,-6,20); [rail(b,s*12.4,-2,14) for s in (-1,1)]; far(b); hall(b,26.); n=0
    for z in ZR:
        for x in XS: n+=1; desk(b,x,z,n)
    banner(b,'hfa','越国飞升统一考试　黄枫谷考点',0,6.72,20.5,14.6,1.10,.66,130)
    b.put(M(('pk',4),lambda:R3.peak(7),44),(DX,DY-.9,DZ+.5),.6,1.6,sy=-.55); b.put(M('fst',lambda:sph(40,60,.10,2,(1.25,.18,1.0)),56),(DX,DY-1.0,DZ+.5),0,1.65); tai(b,DX,DY+.35,DZ,False); box(b,DX-.5,DX+.5,DY-.85,DY-.17,DZ-.35,DZ+.35,41,'#a8a29c',.05); return b
import real3d as R3
ZR=[3.0+2.05*i for i in range(7)]
YH=E((.10,.62,.60),(.30,.62,.86),'#0a1026','#182a4c','#2c4a68','#3a7a9a','#1c2c44',fogd=.005,ctop=-3.0,cden=1.,expo=1.75,sk=.62,gk=.6,cl=1.,lamps=[(0,9.,15.,10.,20.,24.,4.),(DX,DY+1.2,DZ-.6,.6,2.2,2.6,.5),(0,3.2,-1.2,3.2,3.4,3.8,.6),(-9,4,8.,3.2,2.,1.2,.6),(9,4,4.,1.6,1.8,3.6,.6)])
KHF=dict(setsyr.PKN); reg('KHF',khf,'KHFL',YH,KHF,((.62,.62,.58),(.46,.44,.36),(.30,.34,.40),(0,3.4,3.2,(.44,.42,.38),9.)),.40,(.1,.6,-.45))
def tianmu(): # 天上铺开的答案
    def f():
        C1,C2='#eaffff','#9ff2ff'; W,HH=2000,1120
        s=f'<rect x="20" y="20" width="1960" height="1080" rx="30" fill="#0a4a66" opacity=".86"/><rect x="20" y="20" width="1960" height="1080" rx="30" fill="none" stroke="#6ff0ff" stroke-width="10"/>'+''.join(f'<path d="M30 {y}H1970" stroke="#7ff4ff" stroke-width="2" opacity=".16"/>' for y in range(40,1100,14))
        s+=tx(80,190,90,'姓名：',C2,900,SF,'start')+tx(1130,330,330,'监考官','#ffffff',900,SF)+'<path d="M80 392H1920" stroke="#bff8ff" stroke-width="7"/>'
        q=('一、渡劫时该站哪里？','二、打不过怎么办？','三、看见宝物先看什么？','四、别人问你修为？'); a=('答：别人后面','答：换个地方打不过','答：旁边有没有人','答：炼气期')
        for i,(u,v) in enumerate(zip(q,a)): y=512+i*158; s+=(f'<rect x="56" y="{y-92}" width="1888" height="138" rx="18" fill="#ffd84a" opacity=".30"/>' if i==2 else '')+tx(90,y,84,u,C1,700,SF,'start')+tx(1130,y,84,v,'#ffe27a' if i==2 else '#ffffff',900,SF,'start')
        m=_svg('tianmu',W,HH,s).astype(F32); g=cv2.GaussianBlur(m,(0,0),16)*np.array([1.,.9,.5,.5],F32); return np.ascontiguousarray((m*.96+g*.6).clip(0,255).astype(np.uint8))
    return tex('tianmu',f)
@tk(2,0,2,1,'KHF',KHF,[(2,0,R_(.15,1.62,-4.6,.15,4.95,10,1010),8)])
def _(c):
    ye(c); W=21.5; bl(c,tianmu(),-1.6,3.1,17.,W,W*.56,key=.9)
    for j,z in enumerate(ZR):
        for i,x in enumerate(XS):
            if (i,j)==(3,0): continue
            w=ALL[(i*4+j*5+i*j+1)%len(ALL)]; c.M(w,x,z-.62,y=.10,sit=True,rear=True,contact=0,armR=-.95,eR=.6,armL=.6,eL=-.2,lean=.05*((i+j)%3-1),tilt=.05*((i*3+j)%3-1),size=SIZE.get(w,1.),blink=0)
    X,Y,Z_=DX,DY,DZ
    def guang(F,J): # 罗盘射出去的光
        for s in (-1,1):
            P0=J(X+s*.98,Y+.42,Z_)[0]
            for q in (-9.,-4.,1.,6.): P1=J(-1.6+q,8.5,17.)[0]; F.rib([np.array(P0)*(1-u)+np.array(P1)*u for u in np.linspace(0,1,20)],34,(255,230,120),.10,ta=.5,tb=.5)
            F.glow(*P0,90,(255,220,110),.28)
    c.F(guang); ribbon(c,X+.30,Y+1.52,Z_+.80,1.9,1.,.4,.15,1); dj(c,X,Y-.02,Z_+.76,armR=-1.02,eR=.1,armL=1.02,eL=-.1,mouth='grin')
    c.M('yu',2.1,2.55,rear=True,armR=-2.05,eR=-.55,armL=.5,eL=.2,size=1.08,blink=0)
    c.M('ni',-1.15,.15,eyes='happy',mouth='yell' if 0 else 'grin',armR=-2.5,eR=.1,armL=.9,eL=1.2,size=1.04,blink=0)
    xie(c,905,775,'于坤','#ffd83a',50,1150,800); xie(c,1560,360,'大衍神君','#7ff0ff',44,1500,500)
# ================= 4 全部满分 =================
def kmf():
    b=B(); ground(b,17,-4,42); [rail(b,s*12.4,1,40) for s in (-1,1)]; far(b); n=0
    for z in ZM:
        for x in XS: n+=1; desk(b,x,z,n,False)
    pai(b,31.,'诚信飞升　沉着冷静',back=True)
    # 被抱着一起上天的监考台
    y,z,w=MY,MZ,.86; rx=lambda *a:box(b,*a); rx(-w,w,y-.07,y,z-.34,z+.34,42,'#8a5230',.02); rx(-w+.08,w-.08,y-.62,y-.07,z-.26,z+.26,42,'#a03426',.02); decal(b,'jkt3','<rect width="600" height="190" fill="#a03426"/><path d="M0 10H600M0 180H600" stroke="#ffe08a" stroke-width="7"/>'+tx(300,132,112,'监考台','#ffe08a',900,SF),600,190,0,y-.34,z-.266,1.45,.46,57,1.,d=330); cyl(b,-.62,z-.05,.055,y,y+.22,53,'#2f7a5a'); cyl(b,-.62,z-.05,.057,y+.22,y+.29,53,'#c8ced2'); return b
ZM=[7.4+2.0*i for i in range(9)]; MY,MZ=3.05,5.2
KML2=dict(setsyr.PKN); reg('KMF',kmf,'KMFL',KE2,KML2,real.DAYL,.66)
def guangzhu(c,x,w,a=1.): # 从天上下来的一道光
    def f(V):
        X=np.arange(480,dtype=F32)*4; m=np.exp(-((X-x)/w)**4)[None]*np.linspace(1.,.72,270,dtype=F32)[:,None]; m=m+.7*np.exp(-((X-x)/(w*1.7))**2)[None]*.6; im=m[...,None]*np.array([150,215,255],F32)*.52*a; V.out[:]=cv2.add(V.out,cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8))
    c.post(f)
def shuzhu():
    def f():
        X=np.linspace(-1,1,400,dtype=F32); a=(np.exp(-(X/.52)**4)*.80+.22*np.exp(-(X/.75)**2))*np.clip((1-abs(X))*6,0,1); a=np.repeat(a[None],1000,0)*np.linspace(1,.55,1000,dtype=F32)[:,None]; col=np.array([205,240,255],F32); return np.ascontiguousarray(np.dstack([a[...,None]*col,a*255]).clip(0,255).astype(np.uint8))
    return tex('shuzhu',f)
@tk(3,0,3,1,'KMF',KML2,[(3,0,R_(0,2.25,-.6,0,2.95,8,1080),8)])
def _(c):
    r=RS(5)
    for j,z in enumerate(ZM):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j+2)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='wide',mouth='o' if (i+j)%2 else 'flat',look=(-1 if x>0 else 1,-3),armR=-.4,armL=.4,size=SIZE.get(w,1.),blink=0)
    guangzhu(c,960,330,.22); bl(c,shuzhu(),0,-.2,MZ+1.1,4.4,11.,key=.95)
    P_=[(-3.7,3.9,6.,-.35),(3.6,4.1,6.2,.3),(-2.5,2.7,5.4,.25),(2.45,2.55,5.3,-.3),(-4.6,2.2,7,.5),(4.7,2.5,7,-.45),(-1.75,4.55,6.4,.18),(1.85,4.7,6.6,-.2),(-3.75,.62,4.3,-.2),(3.8,.58,4.3,.22),(-5.6,4.6,8,.2),(5.7,4.9,8.2,-.25),(-6.3,3.1,8.6,-.4),(6.4,3.5,8.8,.35)]
    for k,(x,y,z,a) in sorted(enumerate(P_),key=lambda q:-q[1][2]): bl(c,paper(k%4),x,y-.5,z,.80,1.066,rot=a)
    c.M('ni',.0,MZ+.10,y=MY-.62,snap=1,contact=0,nosh=1,eyes='wide',mouth='yell',open=1.,armR=-1.25,eR=.9,armL=1.25,eL=-.9,size=1.08,blink=0,tilt=.06)
    c.post(lambda V:ov(V,_svg('tdfb',1920,1080,'<g transform="translate(960 96)"><path d="M-520 -62H520L560 0L520 62H-520L-560 0Z" fill="#7a1a14"/><path d="M-508 -50H508L544 0L508 50H-508L-544 0Z" fill="#c62f22" stroke="#ffe08a" stroke-width="5"/>'+tx(0,27,74,'天道放榜　飞升者：监考官','#ffe9a0',900,SF)+'</g>'),0,0))
# ================= 5 韩立的第五道 =================
def khl5(nd=5,fresh=1):
    b=B(); ground(b,17,-2,42); [rail(b,s*12.4,1,40) for s in (-1,1)]; far(b); n=0; HZ=4.0
    for z in ZF:
        for x in XF: n+=1; desk(b,x,z,n+20,False)
    pai(b,30.,'诚信飞升　沉着冷静',back=True)
    for s in (-1,1): mast(b,s*8.4,24.,8.2); box(b,s*8.4-.85,s*8.4+.85,7.8,7.9,23.9,24.,42,'#9a2f22',.01); vban(b,'sf%d'%s,'严禁夺舍' if s<0 else '今年必过',s*8.4,5.5,23.86,1.35,4.5)
    c_='#b07c4a'; t=.62; w=1.02; box(b,-w,w,t-.06,t,HZ-.36,HZ+.36,42,c_,.018); [box(b,k*(w-.10)-.045,k*(w-.10)+.045,0,t-.06,HZ-.30,HZ+.30,42,'#8a5c36',.012) for k in (-1,1)]; box(b,-w+.14,w-.14,.14,t-.06,HZ-.29,HZ-.25,42,'#a8713f',.01)
    for i in range(nd): u=.24+i*.115; new=fresh and i==nd-1; k='#ffe2a8' if new else '#4a2a14'; b.put(M(('gang',bool(new)),lambda:boxm(.030,.30,.012,.005),57),(u,.345,HZ-.293),0,1.,(0,.05*math.sin(i*2.1)),H(k)); new and b.put(M('gang2',lambda:boxm(.010,.29,.014,.003),57),(u-.018,.345,HZ-.294),0,1.,(0,.05*math.sin(i*2.1)),H('#7a4a20'))
    q=RS(7); [b.put(M('mx',lambda:tube([(0,0,0),(.02,.018,0),(.045,.012,.006),(.05,-.004,.01)],[.006]*4,(1,1,1),6,10),57),(.70+q.uniform(-.16,.16),.05,HZ-.42+q.uniform(-.10,.08)),q.uniform(0,6),1.2,tint=H('#f4d49a')) for _ in range(16)]
    decal(b,'kaosp5','<rect width="700" height="330" fill="#fffdf4"/><rect x="10" y="10" width="680" height="310" fill="none" stroke="#c5281c" stroke-width="12"/>'+tx(50,140,112,'韩立','#1d1a1c',900,SF,'start')+tx(50,272,88,'第 4 次报考','#c5281c',900,SS,'start'),700,330,-.45,.345,HZ-.296,.68,.32,57,1.,d=800)
    y=t
    for i,(nm,k,x_) in enumerate((('五年筑基 三年模拟','#c5382a',0),('长春功 必刷题','#2f7a5a',.02),('渡劫错题本','#3a5f9a',-.02),('血色禁地 真题卷','#8a2a3a',.015))): shu(b,-.66+x_,y,HZ+.02,nm,k,w=.60,h=.098); y+=.099
    nd==5 and [box(b,-.66+u-.012,-.66+u+.012,t-.002,y+.006,HZ-.196,HZ+.20,57,'#e6cf9a',.003) for u in (-.283,.283)]; nd==5 and box(b,-.96,-.36,y,y+.010,HZ-.012,HZ+.012,57,'#e6cf9a',.002)
    box(b,-.27,.47,t,t+.004,HZ-.33,HZ+.22,57,'#fffaf0',.001); decal(b,'hjz5','<rect width="740" height="550" fill="#fffaf0"/>'+tx(370,72,54,'飞升统一考试','#1d1a1c',900,SF)+tx(40,176,74,'姓名　韩立','#1d1a1c',900,SF,'start')+''.join(tx(40,268+i*78,46,f'{u}、答：','#8a8478',700,SS,'start')+f'<path d="M190 {276+i*78}H690" stroke="#b8b0a0" stroke-width="4"/>' for i,u in enumerate('一二三四')),740,550,.10,t+.006,HZ-.055,.72,.535,57,1.,d=700,flat=True)
    X=.80; b.put(M('xlp',lambda:cylm(0,0,0,56,[(.001,0),(.070,.004),(.092,.03),(.105,.09),(.098,.15),(.066,.20),(.040,.225),(.036,.275),(.050,.285),(.050,.30),(.001,.302)],False),50),(X,t,HZ+.02),0,1.12,tint=H('#1f9a58')); b.put(M('xls',lambda:cylm(.034,.040,.07,28),57),(X,t+.33,HZ+.02),tint=H('#c5281c'))
    luoye(b,110,77,lambda x,z:True,5.5,(1.6,9.),.12,.05); return b
from film_dj import XF,ZF
KE5=E((-.66,.36,-.52),(4.9,3.3,1.95),'#4a6f9c','#a8b4c4','#f4d2a4','#ffcc84','#ead2b0',fogd=.0036,ctop=-3.4,cden=1.,expo=.96,sk=.84,gk=.9,cl=1.)
KH5=dict(setsyr.PKN); reg('KH5',khl5,'KH5L',KE5,KH5,real.DAYL,.66)
@tk(4,0,4,1,'KH5',KH5,[(4,0,R_(.06,1.42,.62,.04,1.06,4.4,1230),5)])
def _(c):
    c.F(lambda F,J:[F.rib([J(3.3,u*24,24.)[0] for u in np.linspace(0,1,12)],w,(190,235,255),a,ta=.02,tb=.02) for w,a in ((80,.30),(30,.28))])
    c.M('ni',3.3,23.9,y=4.9,snap=1,contact=0,nosh=1,eyes='wide',mouth='yell',armR=-2.6,armL=2.6,size=2.1,blink=0)
    r=RS(3); [bl(c,paper(k%4),x,y,z,.62,.83,rot=a) for k,(x,y,z,a) in enumerate(((-3.6,1.9,9.,.5),(2.5,2.3,9.5,-.4),(-1.9,2.6,12.,.2),(4.6,1.4,8.4,.7)))]
    c.M('hanli',0,4.62,y=.22,sit=True,contact=0,eyes='open',mouth='flat',look=(4,-4),tilt=.06,armR=-1.95,eR=-.35,armL=.55,handR=dao,size=1.08,blink=0)
# ================= 6 仙界 =================
OLD=(('lt1','#7a8fb8','#a8bcdc','guan'),('lt2','#b8903a','#dcb868','fang'),('lt3','#6f9a72','#9cc49a','guang'),('lt4','#a8607a','#d490a8','guan'),('lt5','#7a6aa8','#a898d0','douli'),('lt6','#b8624a','#dc9478','fang'))
for i,(n,c1,c2,h) in enumerate(OLD):
    f=people._n(xzl.beardw,'bw_%d'%i) if i%2==0 else hu_shan(('#efeae0','#e6e2da','#f2efe8')[i%3]); f.hu=1; mk(n,c1,c2,h,hair='#ece6da',face=f,trim='#fff2d0',sash=mix(c1,'#1a1018',.5)); ga(n,handL=zhang)
def kxj():
    b=B(); W_='#ece6d8'
    for s in (0,): box(b,-7.4,7.4,-.5,0,2.4,11.,41,W_,.05); box(b,-7.8,7.8,-.8,-.28,2.1,11.3,41,'#d8cdb4',.05)
    for i in range(6): b.put(M(('fd','yw'),lambda:fudiao(yunwen(),2.26,2.26),41),(-6.+i*2.4,.004,3.7),0,1.,tint=H('#d9cba8'))
    far(b); isle_(b,-15,5,42,4.2,3); isle_(b,17,6.5,48,4.6,1); isle_(b,3,13,80,8.,2,2); [pine(b,s*6.7,9.6,.9,i,flip=s) for i,s in enumerate((-1,1))]
    # 牌楼：两根玉柱一块匾
    for s in (-1,1): cyl(b,s*4.3,10.2,.26,0,4.7,50,'#a8321f'); box(b,s*4.3-.5,s*4.3+.5,0,.5,9.7,10.7,41,W_,.05); cyl(b,s*4.3,10.2,.40,4.5,4.7,50,'#3f8f78')
    box(b,-4.9,4.9,4.6,4.95,9.95,10.45,42,'#2f7a6a',.03); 
    for s in (-1,1): R3.tiles(b,-5.3,5.3,lambda u:5.05+.75*u**1.4,10.2+s*1.0,10.2,'#c8923a')
    decal(b,'lijie','<rect width="1500" height="250" fill="#14302c"/><rect x="12" y="12" width="1476" height="226" fill="none" stroke="#e0b04a" stroke-width="11"/>'+tx(750,172,128,'历届监考官　休息处','#ffd873',900,SF),1500,250,0,4.0,9.98,5.7,.95,57,1.,d=230); box(b,-2.95,2.95,3.48,4.52,10.0,10.2,42,'#6d3a26',.02)
    # 长案、茶、瓜子
    t=.66; box(b,-5.0,5.0,t-.09,t,5.0,5.75,41,'#8fb09a',.03); [box(b,x-.16,x+.16,0,t-.09,5.1,5.65,41,'#7f9f8a',.03) for x in (-4.6,-1.55,1.55,4.6)]; decal(b,'jbwen','<rect width="2000" height="70" fill="#5f8f74"/>'+''.join(f'<circle cx="{30+i*58}" cy="35" r="17" fill="none" stroke="#e8f4e4" stroke-width="6"/>' for i in range(34)),2000,70,0,t-.045,4.994,9.8,.075,57,1.,d=160)
    q=RS(4)
    for i,x in enumerate(XX):
        if i%2==0: cyl(b,x+.45,5.3,.15,t,t+.025,50,'#ffffff',.18); [b.put(M('gz',lambda:sph(6,8,sc=(.5,.35,1)),57),(x+.45+q.uniform(-.10,.10),t+.04+q.uniform(0,.03),5.3+q.uniform(-.10,.10)),q.uniform(0,6),.034,tint=H('#2a2624' if k%3 else '#e6dcc8')) for k in range(40)]
        cyl(b,x-.28,5.32,.075,t,t+.09,50,'#ffffff',.095); cyl(b,x-.28,5.32,.085,t+.088,t+.092,50,'#a8702a')
    b.put(M('chahu',lambda:sph(30,40,sc=(1,.82,1)),50),(.0,t+.17,5.42),0,.20,tint=H('#8a3f2a')); cyl(b,0,5.42,.07,t+.32,t+.36,50,'#6b2c1c'); b.put(M('chazui',lambda:tube([(.15,.0,0),(.28,.03,0),(.34,.16,0)],[.045,.034,.022],(1,1,1),12,20),50),(0,t+.17,5.42),tint=H('#8a3f2a')); return b
XX=(-4.2,-2.8,-1.4,0.,1.4,2.8,4.2)
KEX=E((-.45,.62,-.56),(4.5,3.7,2.7),'#5a7fc8','#a8b8e6','#ffe0d0','#ffe2a8','#f4e2dc',fogd=.0055,ctop=-1.1,cden=1.,expo=.96,sk=.94,gk=.9,cl=1.)
KXL=dict(setsyr.PKN); reg('KXJ',kxj,'KXJL',KEX,KXL,real.DAYL,.66)
@tk(5,0,5,1,'KXJ',KXL,[(5,0,R_(.05,2.0,.15,.05,1.78,8,1180),7)])
def _(c):
    ey=('half','happy','closed','half','happy','open')
    for i,(x,(n,*_)) in enumerate(zip(XX,OLD)):
        k=i==5; c.M(n,x+(.22 if k else 0),6.25,y=.28,sit=True,contact=0,eyes=ey[i],mouth='talk' if k else 'none',look=(4,0) if k else (0,0),lean=.16 if k else 0,tilt=.05*((i%3)-1),armR=-1.0,eR=-1.0,handR=cup,armL=.45,size=(1.,1.08,.98,1.04,1.,1.06)[i],blink=0)
    c.M('ni',XX[6],6.25,y=.28,sit=True,contact=0,eyes='wide',mouth='flat',look=(-2,0),armR=-.9,eR=-1.0,handR=bei,armL=.4,size=1.,blink=0)
    for i,(x,y,z,w,o) in enumerate(((-6.6,-.75,1.7,5.2,.95),(6.4,-.8,1.6,5.4,.95),(-2.6,-1.0,1.4,4.6,.85),(2.4,-1.05,1.3,4.8,.85),(-8.5,.2,8,6,.9),(8.6,.1,8,6,.9))): yunb(c,x,y,z,w,i,o,(1.,1.,1.))
# ================= 你的出场卡 =================
import ka
KAN=dict(who='ni',name='监考官',zi='监',col='#b8281c',tou='恭喜飞升　即刻动身',xiao='一道题没考，名字写得最大',zhi=[('姓名','监考官'),('成绩','满分，五十四份'),('意愿','没问')],zhu=[('木','#2f9a4a',1),('火','#d8402a',1),('土','#c8902a',1),('金','#d8b04a',1),('水','#2f7fc8',1)])
if __name__=='__main__' and sys.argv[1]=='one' and float(sys.argv[3])>=100: K_=ka.Ka(KAN,dict(gun=0.,men=.5,zhuan=.8,ban=1.2,jian=(1.5,2.,2.5,3.),tui=99.),int(os.environ.get('SPP','28'))); cv2.imwrite(sys.argv[2],K_.draw(6.,np.zeros((1080,1920,3),np.float32)),[1,93]); sys.exit()
if __name__=='__main__': run(sys.modules[__name__])
