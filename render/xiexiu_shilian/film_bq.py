# -*- coding: utf-8 -*-
"""《飞升考试》里的浮夸戏：崩溃脸、白眼、线稿、盖章、山睁眼、剪影……每招都接着剧情来"""
import sys,math
import film_lz as Z_
from film_lz import *
import huafeng as HF
from huafeng import xian,ana
from leng import _big,_svg,_svgn,bw,seal,row,plain,drop,gloom,crane,dim
SF='Noto Serif CJK SC'; SS='Noto Sans CJK SC'; F32=np.float32
ALL=('hanq',)+KS+('jie','dizi'); kit.SH.clear(); T=lambda i:i*3.
def seats(c,Z=ZK,eyes='closed',n=9,skip=(),mouth=None): # 坐满的考场
    for j,z in enumerate(Z[:n]):
        for i,x in enumerate(XS):
            if (i,j) in skip: continue
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes=eyes,mouth=mouth or ('none' if w in('laotou','man') else 'flat'),armR=-.4,armL=.4,size=SIZE.get(w,1.),blink=0)
def river(c,n=120,x0=-.5,y0=5.,z0=7.5,k0=1.5): # 天上的魂
    r=RS(5); L=[]
    for i in range(n):
        u=(i/n)**.8; a=u*10+.4; R=k0+9*u; x=x0+R*math.cos(a); y=y0+6.5*u+.6*math.sin(a); z=z0+R*math.sin(a)*.55+11*u
        if z>5: L.append((z,x,y,i))
    for z,x,y,i in sorted(L,reverse=True): H1(c,ALL[(i*7)%len(ALL)],('tan','kan','tan','wen')[i%4],x,y,z,.98,flip=x>0,op=.97,rot=.12*r.uniform(-1,1),h=300,warm=1.)
DAY=('KCB',KCBL)
# 0 精细脸配省略脸
@tk(0,0,1,0,'PK',setsyr.PKN,[(0,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): HF.lian(c,'ni','xiang',T(0))
# 1 报名号大字
@tk(1,0,2,0,'KSR',KSL,[(1,0,R_(1.0,2.80,5.2,1.0,3.02,8,1330),6)])
def _(c):
    c.M('ni',1.0,8.35,y=1.70,snap=1,contact=0,nosh=1,eyes='happy',mouth='grin',armL=1.9,eL=.9,armR=-1.9,eR=-.9,handR=bi,blink=0); beams(c); dutch(c,-5)
    for i,(ch,x,y,s) in enumerate((('监',300,440,500),('考',960,170,300),('官',1620,440,500))): slam(brush(ch,s,(26,20,200)),c,T(1)+.2+.2*i,x,y)
# 2 感动哭了
@tk(2,0,3,0,*DAY,[(2,0,R_(-.9,2.7,1.6,-.6,1.55,12,1150),12)])
def _(c):
    seats(c,ZB); 
    for i,x,z,k in ((0,-3.9,7.4,'mo'),(1,-2.0,9.6,'yu'),(2,-5.6,9.8,'lv'),(3,1.9,8.,'yatou'),(4,.4,12.,'shusheng')): H1(c,k,('kan','tan')[i%2],x,1.55+.12*i,z,1.0,op=.95,rot=.1*(i%3-1),h=460,warm=1.)
    shine(c,620,420,420,250,T(2)); tucao(c,'ni',T(2)+.1,x=1480,y=560,r=285,kind='ku',rig=dict(sR=-2.2,eR=-1.1,sL=2.2,eL=1.1),say=lambda u:.45)
# 3 盖章
@tk(3,0,4,0,'KJH',KJL,[(3,0,R_(.0,2.3,-.9,.0,.85,5,1080),6)])
def _(c):
    for j,z in enumerate(ZJ[:8]):
        for i,x in enumerate(XS):
            if (i,j)==(2,0) or kong(x,z): continue
            w=ALL[(i*4+j*5+i*j+3)%len(ALL)]; c.M(w,x+(.35 if x>0 else -.35),z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,size=SIZE.get(w,1.),blink=0)
    c.M('shusheng',.98,3.02,y=.96,snap=1,contact=0,nosh=1,rot=1.5708,eyes='closed',mouth='o',armR=1.2,armL=-.05,size=.98,blink=0)
    c.M('yi1',-1.98,3.12,size=1.02,eyes='open',mouth='none',armR=-.80,eR=-.25,armL=.1,blink=0); c.M('yi2',1.98,3.12,size=1.,flip=True,eyes='open',mouth='none',armR=-.80,eR=-.25,armL=.1,blink=0); bw(c); seal(c,T(3)+.2,'已出窍',1240,360)
# 4 山睁眼
@tk(4,0,5,0,*DAY,[(4,0,R_(.0,2.6,.2,-.2,4.6,14,1000),14)])
def _(c):
    river(c,110,1.2,6.4,12.,2.2); seats(c,ZB,n=8)
    for x,y,s,l in ((132,545,.44,(1.2,.2)),(452,600,.34,(1.2,.2)),(1770,560,.60,(-1.2,.2))): wake(c,x,y,s,1.,look=l,mad=.1)
    tucao(c,'ni',T(4)+.1,x=960,y=800,r=215,kind='jing',tilt=0,say=lambda u:.8,calm=True)
# 5 背影很神
def tianji(): # 罗盘推演天机
    s='<g transform="translate(960 470)" fill="none" stroke="#fff4c8">'+''.join(f'<circle r="{r}" stroke-width="{w}" opacity="{o}"/>' for r,w,o in ((250,4,.9),(300,2,.6),(330,10,.35),(410,3,.7),(470,2,.4)))+''.join(f'<path transform="rotate({i*7.5})" d="M0 -{410 if i%2 else 398}V-432" stroke-width="4" opacity=".8"/>' for i in range(48))
    for i,g in enumerate(('111','110','101','100','000','001','010','011')): s+=f'<g transform="rotate({i*45+10})">'+''.join((f'<path d="M-40 {-385+j*24}H40" stroke-width="13"/>' if v=='1' else f'<path d="M-40 {-385+j*24}H-8M8 {-385+j*24}H40" stroke-width="13"/>') for j,v in enumerate(g))+'</g>'
    return s+'</g>'
@tk(5,0,6,0,'KYE',KYL,[(5,0,R_(0,2.15,.55,0,2.02,7,1300),6)])
def _(c):
    ye(c); dim(c,.34,7); halo_(c,960,470,1.); c.post(lambda V:ov(V,_svg('tianji',1920,1080,tianji()),0,0)); im=bodyfig('dayan',800,dict(sR=-1.45,eR=-.55,sL=1.45,eL=.55),rear=True,lt=((0,.7,.5),(.66,.60,.54),(.16,.15,.15),(.05,.05,.05)))
    put_(c,im,800,960,1050)
# 6 精细大脸
@tk(6,0,7,0,*DAY,[(6,0,R_(-.9,2.7,1.6,-.6,1.55,12,1150),12)])
def _(c): seats(c,ZB,n=5); bigface(c,'ni',T(6)+.9)
# 7 趴在肩上
@tk(7,0,8,0,*DAY,[(7,0,R_(.6,2.7,1.6,.6,1.7,12,1150),12)])
def _(c):
    river(c,90,.6,5.2,9.); seats(c,ZB,n=7); dim(c,.80,3)
    tucao(c,'ni',T(7)+.05,x=770,y=560,r=290,kind='wu',tilt=6,left=False,calm=True,rig=dict(sR=-1.1,eR=-.9,sL=.4,eL=-1.2))
    im=hunimg('mo',860,dict(sR=-1.5,eR=-.35,sL=1.35,eL=.45,lean=-.16),False,1.,eyes='happy',mouth='smile'); c.post(lambda V:ov(V,im,int(1290-soft.FX*860/300),int(1130-soft.FY*860/300)))
    q=_svg('juan7',560,420,'<g transform="rotate(-7 280 210)"><rect x="40" y="40" width="480" height="420" fill="#fffaf0" stroke="#d8cdb4" stroke-width="4"/>'+tx(280,118,56,'标准答案','#c5281c')+tx(280,216,84,'监考官','#17151a',900,SF)+'<path d="M80 250H480M80 300H420M80 350H450" stroke="#4a463e" stroke-width="8" opacity=".5"/></g>'); c.post(lambda V:ov(V,q,120,700))
# 8 冲镜头喊
@tk(8,0,9,0,*DAY,[(8,0,R_(.9,2.7,1.6,.6,2.1,12,1100),12)])
def _(c): river(c,120,.2,4.6,9.); seats(c,ZB,n=7); speed(c,.75); tucao(c,'ni',T(8)+.1,x=1330,y=520,r=330,kind='hou',rig=dict(sR=-1.9,eR=-.1,sL=1.3,eL=1.2),say=lambda u:1.)
# 9 倒过头了
@tk(9,0,10,0,'KHF',KHF,[(9,0,R_(.15,1.62,-4.6,.15,3.6,10,1010),8)])
def _(c):
    ye(c); W=21.5; bl(c,tianmu(),-1.6,3.1,17.,W,W*.56,key=.9); dim(c,.9,2)
    def tape(V): # 倒带的横纹
        o=V.out; r=RS(3)
        for _ in range(9): y=int(r.uniform(20,1000)); h=int(r.uniform(8,34)); d=int(r.uniform(-70,70)); o[y:y+h]=np.roll(o[y:y+h],d,1); o[y:y+3]=cv2.addWeighted(o[y:y+3],.4,np.full_like(o[y:y+3],235),.6,0)
    c.post(tape); c.post(lambda V:ov(V,_svg('dao',420,120,'<path d="M70 20L10 60L70 100ZM140 20L80 60L140 100Z" fill="#fff"/>'+tx(270,88,74,'倒带','#ffffff')),70,60))
    put_(c,ana(bodyfig('shusheng',850,dict(sR=-2.4,eR=-.3,sL=.2,eL=-.2),eyes='happy',mouth='grin'),16),850,430,1230)
    put_(c,xian('yu',1000,dict(sR=-2.5,eR=-.2,sL=.4,eL=-.3),eyes='open',mouth='talk',open=.5),1000,1000,1330); tucao(c,'ni',T(9)+.1,x=1580,y=590,r=250,kind='wu',calm=True)
# 10 笑着崩
@tk(10,0,11,0,'KHF',KHF,[(10,0,R_(.15,1.62,-4.6,.15,4.4,10,1010),8)])
def _(c):
    ye(c); W=21.5; bl(c,tianmu(),-1.6,3.1,17.,W,W*.56,key=.9)
    for j,z in enumerate(ZR):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j+1)%len(ALL)]; c.M(w,x,z-.62,y=.10,sit=True,rear=True,contact=0,armR=-.95,eR=.6,armL=.6,eL=-.2,size=SIZE.get(w,1.),blink=0)
    put_(c,bodyfig('ni',1120,dict(sR=-.75,eR=-1.7,sL=.4,eL=-.4,lean=0),eyes='happy',mouth='grin'),1120,1420,1460); gloom(c,1.,1130,1720,560); [drop(c,x,y,.9,s) for x,y,s in ((1660,500,1.1),(1120,560,.8))]
# 11 交卷 = 胶卷
def jiaojuan(): # 一卷胶片，每一格都是「监考官」
    W,HH=1500,700; s=''; P=[(330,330),(620,560),(900,470),(1180,350),(1500,420)]
    X=np.linspace(0,1,60); pt=lambda u:(330+1250*u,392+150*math.sin(u*5.4+.5)*(1-.2*u)); 
    for k in range(9):
        u=.10+k*.105; x,y=pt(u); x2,y2=pt(u+.01); a=math.degrees(math.atan2(y2-y,x2-x)); s+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.1f})"><rect x="-68" y="-84" width="138" height="168" fill="#1c1a20"/>'+''.join(f'<rect x="{-58+i*24}" y="{q}" width="13" height="15" rx="3" fill="#f3ecdc"/>' for i in range(5) for q in (-78,63))+f'<rect x="-58" y="-54" width="116" height="108" fill="#fffaf0"/>'+tx(0,-22,22,'标准答案','#c5281c')+tx(0,14,32,'监考官','#17151a',900,SF)+'<path d="M-40 30H40M-40 42H24" stroke="#5a564e" stroke-width="5"/></g>'
    s+='<circle cx="250" cy="330" r="212" fill="#2a2830"/><circle cx="250" cy="330" r="196" fill="#8f99a4"/><circle cx="250" cy="330" r="184" fill="#c4ccd4"/>'+''.join(f'<circle cx="{250+112*math.cos(i*1.257-1.57):.0f}" cy="{330+112*math.sin(i*1.257-1.57):.0f}" r="44" fill="#2a2830"/>' for i in range(5))+'<circle cx="250" cy="330" r="34" fill="#59646e"/><circle cx="250" cy="330" r="13" fill="#1c1a20"/><path d="M96 236A182 182 0 0 1 330 168" stroke="#fff" stroke-width="13" fill="none" opacity=".7" stroke-linecap="round"/>'; return s
@tk(11,0,12,0,*DAY,[(11,0,R_(.6,2.6,1.6,.6,1.7,12,1150),12)])
def _(c):
    seats(c,ZB,'happy',n=8,mouth='grin'); put_(c,bodyfig('yu',900,dict(sR=-1.35,eR=-.35,sL=1.1,eL=.8),eyes='happy',mouth='grin'),900,400,1270); c.post(lambda V:ov(V,_svg('jj',1500,700,jiaojuan()),520,400)); tucao(c,'ni',T(11)+.1,x=1600,y=520,r=270,kind='wu',calm=True)
# 12 全员白眼
@tk(12,0,13,0,'PK',setsyr.PKN,[(12,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): plain(c); row(c,(('wan2',190,1080),('shusheng',560,1160),('man',960,1260),('heshang',1330,1130)),{'man':'talk'}); crane(c,1700,1130,860,T(12)-1.)
# 13 剪影
@tk(13,0,13,1,'KXJ',KXL,[(13,0,R_(.05,2.0,.15,.05,1.78,8,1180),7)])
def _(c):
    dim(c,.20,12); halo_(c,960,430,1.)
    for (n,*_),x,h in sorted(zip(OLD,(200,500,800,1120,1420,1720),(900,1010,900,960,1000,900)),key=lambda q:q[2]):
        im=bodyfig(n,h,dict(sR=.5,eR=-1.9,sL=-.5,eL=1.9),eyes='none',mouth='none').astype(F32).copy(); rim=np.clip(im[...,3]-cv2.erode(im[...,3],np.ones((9,9))),0,255)[...,None]/255; im[...,:3]=np.array([20,14,16],F32)*(im[...,3:]/255)+rim*np.array([90,190,255],F32)*.8; k=h/300; cx,cy=soft.FX*k,(soft.FY-219)*k
        for s in (-1,1): cv2.ellipse(im,(int(cx+s*24*k),int(cy)),(int(13*k),int(4.6*k)),s*9,0,360,(235,250,255,255),-1,cv2.LINE_AA)
        put_(c,im,h,x,1230)
if __name__=='__main__': run(sys.modules[__name__])
