# -*- coding: utf-8 -*-
"""《飞升考试》场景：考点大门 KCC、考场全景 KCA、监考台往下看 KCB。高考考点的东西一样不少，全换成修仙的"""
import sys,math
from leng import *
from chuanyue import *
import real,setsyr,real3d as R3
from real3d import B,M,E,H,box,cyl,boxm,cylm,sph,tube,pine,maple,tuftm,rockm,peaks,isle_,tiles
from changjing import decal,tx,reg
SF='Noto Serif CJK SC'; SS='Noto Sans CJK SC'; RED='#c62f22'; YEL='#ffe08a'; RD='#9a2f22'; TE='#2f6f68'
RS=np.random.RandomState
# ================= 零件 =================
def ground(b,X=17,z0=-6,z1=50,s=1.5): # 青石板广场，一块块有深浅
    r=RS(3); nx=int(2*X/s); nz=int((z1-z0)/s)
    for j in range(nz):
        for i in range(nx+1):
            x=-X+i*s+(.5*s if j%2 else 0)-s/2; k=r.uniform(.86,1.10); box(b,round(x+.008,3),round(x+s-.008,3),-.30,0,round(z0+j*s+.008,3),round(z0+(j+1)*s-.008,3),41,np.array(H('#d2c4a4'))*k,.014)
    b.put(M('kdi',lambda:R3.plane(-X-1,X+1,z0,z1),41),(0,-.05,0),tint=H('#8d8168'))
def rail(b,x,z0,z1): # 汉白玉栏杆
    for z in np.arange(z0,z1,2.): box(b,x-.13,x+.13,0,1.05,z-.13,z+.13,41,'#e9e2d0',.03); b.put(M('rk0',lambda:sph(14,20),41),(x,1.16,z),0,.14,tint=H('#e9e2d0')); box(b,x-.06,x+.06,.18,.72,z+.14,z+1.86,41,'#ddd5c0',.02); box(b,x-.08,x+.08,.80,.92,z+.12,z+1.88,41,'#e9e2d0',.02)
def far(b): peaks(b); isle_(b,-34,20,96,8.,3); isle_(b,33,17,88,6.5,1); isle_(b,8,34,140,11.,2,2)
def banner(b,key,t,x,y,z,w,h,size=.62,d=170,sub=None): # 红底黄字横幅，两头扎绳
    W=int(200*w/h); n=len(t); s=f'<rect width="{W}" height="200" fill="{RED}"/><path d="M0 9H{W}M0 191H{W}" stroke="#f2c14e" stroke-width="7"/>'+''.join(tx(W*(i+.5)/n*.94+W*.03,200*(.5+size*.36),200*size,c,YEL,900,SS) for i,c in enumerate(t) if c!='　')
    decal(b,key,s,W,200,x,y,z,w,h,57,1.,d=d)
def vban(b,key,t,x,y,z,w,h,d=150): # 竖条幅，y 是正中
    HH=int(200*h/w); n=len(t); s=f'<rect width="200" height="{HH}" fill="{RED}"/><rect x="9" y="9" width="182" height="{HH-18}" fill="none" stroke="#f2c14e" stroke-width="6"/>'+''.join(tx(100,HH*(i+.5)/n*.94+HH*.03+50,140,c,YEL,900,SS) for i,c in enumerate(t)); decal(b,key,s,200,HH,x,y,z,w,h,57,1.,d=d)
def desk(b,x,z,no=1,front=True,cush=1): # 单人考桌：矮案、卷子、笔、桌角号码、蒲团。front 学生背对镜头坐
    f=1 if front else -1; c='#b07c4a'; box(b,x-.50,x+.50,.42,.47,z-.27,z+.27,42,c,.016); [box(b,x+k*.43-.03,x+k*.43+.03,0,.42,z-.22,z+.22,42,'#8a5c36',.01) for k in (-1,1)]; box(b,x-.41,x+.41,.27,.36,z+f*.20-.015,z+f*.20+.015,42,'#8a5c36',.008)
    box(b,x-.22,x+.18,.471,.476,z-.20,z+.14,57,'#fbf6e6',.001); box(b,x-.17,x+.13,.4765,.478,z-.10,z-.08,57,'#8a8274',.0005); box(b,x-.17,x+.13,.4765,.478,z-.03,z-.01,57,'#8a8274',.0005)
    cyl(b,x+.34,z+.08,.05,.47,.59,50,'#4f7f8f'); [cyl(b,x+.34+k*.018,z+.08,.007,.55,.76,42,'#c9a060') for k in (-1,1)]
    decal(b,'zh%d'%no,'<rect width="160" height="110" fill="#ffffff"/>'+tx(80,85,84,'%02d'%no,'#c5281c'),160,110,x-.34,.345,z-.275,.20,.14,57,1.,d=230) if not front else None
    if cush: cyl(b,x,z-f*.62,.33,0,.10,57,('#b0483a','#3f7a6c','#b98a3a')[no%3])
def mast(b,x,z,h): cyl(b,x,z,.20,0,.28,41,'#d9cfb8'); cyl(b,x,z,.065,.2,h,50,RD); b.put(M('rk0',lambda:sph(14,20),41),(x,h+.08,z),0,.13,tint=H('#e0a83c'))
def board(b,key,svg,x,y,z,w,h,W,HH,frame='#8a5a34'): # 木框大牌，两条腿
    box(b,x-w/2-.08,x+w/2+.08,y-.08,y+h+.08,z-.03,z+.05,42,frame,.018); decal(b,key,svg,W,HH,x,y+h/2,z-.036,w,h,57,1.,d=300); [box(b,x+k*w*.40-.05,x+k*w*.40+.05,0 if y<3 else y-1,y-.06,z-.03,z+.05,42,frame,.01) for k in (-1,1)]
def cone(b,x,z): box(b,x-.17,x+.17,0,.03,z-.17,z+.17,50,'#e2551f',.01); b.put(M('lz',lambda:cylm(.12,.03,.52,28),50),(x,.03,z),tint=H('#e8602a')); b.put(M('lz2',lambda:cylm(.092,.066,.13,28),50),(x,.21,z),tint=H('#f6f2ea'))
def tape(b,P): # 黄黑警戒线
    for x,z in P: cyl(b,x,z,.16,0,.05,53,'#8a949c'); cyl(b,x,z,.028,.05,.98,50,'#d8402e')
    for (xa,za),(xb,zb) in zip(P,P[1:]): decal(b,('jjx',round(xb-xa,2)),'<rect width="900" height="60" fill="#f6c21c"/>'+''.join(f'<path d="M{i*60} 0h30l-34 60h-30Z" fill="#22201c"/>' for i in range(17)),900,60,(xa+xb)/2,.84,za-.03,xb-xa,.11,57,1.,d=230)
def sword(b,x,y,z,k=1.,col='#3a7d6c',lean=0.): # 竖插的飞剑
    b.put(M('fjr',lambda:boxm(.075,.95,.018,.008),53),(x,y+.55*k,z),0,k,(0,lean),H('#a9bcc8')); b.put(M('fjg',lambda:boxm(.26,.05,.06,.015),53),(x,y+1.04*k,z),0,k,(0,lean),H('#e0a83c')); b.put(M('fjh',lambda:cylm(.028,.028,.26,16),50),(x,y+1.06*k,z),0,k,(0,lean),H(col)); b.put(M('fjq',lambda:sph(12,16),53),(x,y+1.35*k,z),0,.045*k,tint=H('#e0a83c'))
def clock(b,x,y,z,r): # 教室那种圆钟，数字是十二时辰
    s='<circle cx="300" cy="300" r="298" fill="#b7382a"/><circle cx="300" cy="300" r="262" fill="#fffdf4"/>'+''.join(tx(300+212*math.sin(i*math.pi/6),300-212*math.cos(i*math.pi/6)+22,60,c,'#2a2c34',900,SF) for i,c in enumerate('子丑寅卯辰巳午未申酉戌亥'))+'<path d="M300 300L300 140" stroke="#2a2c34" stroke-width="13" stroke-linecap="round"/><path d="M300 300L205 245" stroke="#2a2c34" stroke-width="18" stroke-linecap="round"/><circle cx="300" cy="300" r="17" fill="#c5281c"/>'
    V=M('zhong',lambda:_disc(s,600,r),57); b.put(V,(x,y,z)); b.put(M(('zk',r),lambda:cylm(r*1.02,r*1.02,.12,60),50),(x,y,z+.13),0,1.,(-math.pi/2,0),H('#8f2a1f'))
def _disc(s,W,r):
    from changjing import svgm
    V,N,C,T=svgm(s,W,W,2*r,2*r,220); k=np.hypot(V[:,0],V[:,1])<=r*.995; return V,N,C,T[k[T].all(1)]
# ================= 大殿 =================
def hall(b,G=33.,Y=1.5): # 考场正殿：台基、红柱、两层瓦顶
    for i in range(5): box(b,-12.6-.35*(4-i),12.6+.35*(4-i),.30*i-.02,.30*i+.30,G-7.4-.42*(4-i),G+6,41,'#e2d8c0',.02)
    box(b,-11,11,Y,Y+6.,G+1.6,G+2.,43,'#b8402e')
    for i in range(9): # 格子门
        x=-9.6+i*2.4; box(b,x-.92,x+.92,Y+.05,Y+3.9,G+1.50,G+1.62,42,'#7c2b20',.02); box(b,x-.80,x+.80,Y+1.3,Y+3.75,G+1.46,G+1.52,57,'#f2dfae',.004); [box(b,x+u-.022,x+u+.022,Y+1.3,Y+3.75,G+1.42,G+1.47,42,'#7c2b20',.004) for u in np.linspace(-.8,.8,6)]; [box(b,x-.80,x+.80,v-.022,v+.022,G+1.42,G+1.47,42,'#7c2b20',.004) for v in np.linspace(Y+1.3,Y+3.75,8)]; box(b,x-.72,x+.72,Y+.25,Y+1.1,G+1.46,G+1.51,42,'#96382a',.02)
    for x in (-10.8,-7.4,-4.2,4.2,7.4,10.8): cyl(b,x,G-2.2,.30,Y,Y+5.4,50,'#a8321f'); cyl(b,x,G-2.2,.46,Y,Y+.25,41,'#e2d8c0',.38)
    box(b,-11.6,11.6,Y+4.75,Y+5.35,G-2.38,G-2.02,42,TE); box(b,-11.8,11.8,Y+5.35,Y+5.6,G-2.5,G-1.9,42,RD)
    [box(b,x-.17,x+.17,Y+5.6,Y+5.95,G-2.9,G-1.8,42,TE if i%2 else RD) for i,x in enumerate(np.linspace(-11.4,11.4,31))]
    y0=Y+5.95; f=lambda u:y0+1.9*u**1.45; tiles(b,-13.6,13.6,f,G-5.2,G+.2,'#4f7f7c'); box(b,-13.4,13.4,y0-.14,y0-.03,G-5.0,G+2,42,'#7a4a34')
    box(b,-8.8,8.8,y0+1.5,y0+3.3,G+.1,G+3,43,'#b8402e'); [cyl(b,x,G-.1,.20,y0+1.7,y0+3.3,50,'#a8321f') for x in np.linspace(-8.4,8.4,7)]; box(b,-9.2,9.2,y0+2.95,y0+3.4,G-.25,G+.1,42,TE)
    y1=y0+3.4; g=lambda u:y1+2.7*u**1.5; tiles(b,-10.8,10.8,g,G-2.9,G+1.9,'#4f7f7c'); box(b,-10.6,10.6,y1-.12,y1-.02,G-2.7,G+3,42,'#7a4a34')
    b.put(M('ridge2',lambda:tube([(-11.4,3.3,0),(-10.2,2.85,0),(0,2.75,0),(10.2,2.85,0),(11.4,3.3,0)],[.24,.21,.20,.21,.24],(1,1,1),14,80),55),(0,y1,G+1.9),tint=H('#3f6a68')); [b.put(M(('hip2',s),lambda s=s:tube([(s*10.6,2.8,0),(s*10.9,1.2,-2.4),(s*11.2,.10,-4.4),(s*11.7,.42,-5.3)],[.18,.17,.15,.08],(1,1,1),12,50),55),(0,y1,G+1.9),tint=H('#3f6a68')) for s in (-1,1)]; [b.put(M(('hip3',s),lambda s=s:tube([(s*13.3,2.0,0),(s*13.6,.9,-2.6),(s*14.0,.08,-5.0),(s*14.6,.45,-6.0)],[.18,.17,.15,.08],(1,1,1),12,50),55),(0,y0,G+.2),tint=H('#3f6a68')) for s in (-1,1)]
    decal(b,'bian','<rect width="900" height="300" fill="#14302c"/><rect x="16" y="16" width="868" height="268" fill="none" stroke="#c9973c" stroke-width="16"/>'+''.join(tx(150+i*200,212,170,c,'#f0c65a',900,SF) for i,c in enumerate('飞升考场')),900,300,0,y0+2.45,G-.62,4.8,1.6,57,1.,d=170); box(b,-2.5,2.5,y0+1.6,y0+3.3,G-.60,G-.40,42,'#6d3a26',.02)
def xuzhi(): # 黑板：考生须知
    s='<rect width="1000" height="640" fill="#1f4a3c"/>'+tx(500,110,84,'考生须知','#fff7dc',900,SS)+'<path d="M120 140H880" stroke="#fff7dc" stroke-width="5" opacity=".7"/>'
    for i,(a,c) in enumerate((('科目：飞升','#fff'),('时间：三百年','#fff'),('先写自己的名字','#ffd95a'),('写错后果自负','#ff9a7a'))): s+=tx(110,240+i*112,78,f'{i+1}. '+a,c,700,SS,'start')
    return s
# ================= A 全景：从最后一排看向大殿 =================
XS=(-6.3,-4.2,-2.1,2.1,4.2,6.3); ZA=[3.2+2.05*i for i in range(10)]
def kca():
    b=B(); ground(b); [rail(b,s*12.4,-2,25) for s in (-1,1)]; far(b); hall(b); n=0
    for j,z in enumerate(ZA):
        for x in XS: n+=1; desk(b,x,z,n)
    banner(b,'hfa','越国飞升统一考试　黄枫谷考点',0,6.72,27.5,14.6,1.10,.66,130)
    for s,t in ((-1,'多修一年'),(1,'干掉千人')): mast(b,s*9.6,24.2,8.4); box(b,s*9.6-.95,s*9.6+.95,8.0,8.1,24.1,24.2,42,RD,.01); vban(b,'sb%d'%s,t,s*9.6,5.2,24.05,1.45,5.5)
    clock(b,0,5.32,27.5,.74); [cyl(b,k*.4,27.6,.02,5.9,6.3,53,'#8a6a34') for k in (-1,1)]
    # 台上：监考台、黑板、铜钟
    box(b,-1.5,1.5,2.36,2.46,27.0,27.9,42,'#8a5230',.02); box(b,-1.35,1.35,1.5,2.36,27.1,27.8,42,'#a03426',.02); decal(b,'jkt','<rect width="500" height="150" fill="#a03426"/>'+tx(250,112,104,'监考台','#ffe08a',900,SF),500,150,0,1.95,27.08,1.9,.57,57,1.,d=200)
    x=-6.3; decal(b,'xz',xuzhi(),1000,640,x,3.55,28.2,4.2,2.69,57,1.,d=230); box(b,x-2.25,x+2.25,2.06,5.04,28.22,28.34,42,'#8a5a34',.03); [box(b,x+k*1.7-.07,x+k*1.7+.07,1.5,2.1,28.2,28.34,42,'#8a5a34',.01) for k in (-1,1)]
    zhong_(b,6.3,28.2,1.5)
    [pine(b,s*14.6,z,1.05,i,flip=s) for i,(s,z) in enumerate(((-1,12.),(1,16.),(-1,22.),(1,8.)))]
    return b
def zhong_(b,x,z,y): # 交卷钟
    [cyl(b,x+k*1.15,z,.11,y,y+3.2,50,RD) for k in (-1,1)]; box(b,x-1.5,x+1.5,y+3.1,y+3.32,z-.12,z+.12,42,RD,.02); b.put(M('tz',lambda:cylm(0,0,0,56,[(.74,0),(.70,.10),(.62,.35),(.57,.9),(.50,1.25),(.30,1.46),(.001,1.52)],False),53),(x,y+1.05,z),tint=H('#c08a3c')); cyl(b,x,z,.05,y+2.5,y+3.2,53,'#8a6a34')
    decal(b,'jjz','<rect width="300" height="110" fill="#fff7dc"/>'+tx(150,82,76,'交卷钟','#c5281c'),300,110,x,y+2.9+.05,z-.14,1.0,.367,57,1.,d=200) if 0 else None
# ================= B 监考台往下看 =================
ZB=[7.2+2.0*i for i in range(9)]; YT=1.5
def kcb():
    b=B(); ground(b,17,3.6,42); [rail(b,s*12.4,5,40) for s in (-1,1)]; far(b); n=0
    box(b,-14,14,.0,1.5,-4,3.2,41,'#e2d8c0',.02); [box(b,-14,14,0,1.5-.3*(i+1),3.2+.40*i,3.6+.40*i,41,'#e2d8c0',.02) for i in range(4)]
    for z in ZB:
        for x in XS: n+=1; desk(b,x,z,n,False)
    # 远处的考点大门，背面
    pai(b,31.,'诚信飞升　沉着冷静',back=True)
    for s in (-1,1): mast(b,s*9.3,25.,7.4); box(b,s*9.3-.85,s*9.3+.85,7.0,7.1,24.9,25.,42,RD,.01); vban(b,'sc%d'%s,'严禁夺舍' if s<0 else '禁止代考',s*9.3,4.6,24.86,1.3,4.7)
    # 桌面：茶、标准答案、绝密袋、惊堂木
    t=YT+.92; box(b,-1.45,1.45,t-.09,t,1.15,2.15,42,'#8a5230',.02); box(b,-1.3,1.3,YT,t-.09,1.25,2.05,42,'#a03426',.02)
    b.put(M('cjb',lambda:cylm(0,0,0,48,[(.05,0),(.055,.012),(.095,.06),(.105,.125),(.098,.125),(.088,.10),(.001,.10)],False),50),(.86,t,1.55),tint=H('#eef2ec')); cyl(b,.86,1.55,.09,t+.099,t+.105,50,'#9a6a24'); cyl(b,.86,1.55,.17,t,t+.014,50,'#eef2ec')
    decal(b,'da','<rect width="420" height="560" fill="#fffaf0"/>'+tx(210,78,52,'标准答案','#c5281c')+tx(34,150,34,'姓名','#2a2c34',700,SS,'start')+'<path d="M112 156H386" stroke="#2a2c34" stroke-width="3"/>'+tx(250,146,40,'监考官','#1d1a1c',900,SF)+''.join(f'<path d="M34 {200+i*36}H{386-(i*53)%120}" stroke="#4a463e" stroke-width="7" opacity=".7"/>' for i in range(9)),420,560,-.12,t+.004,1.66,.50,.66,57,1.,d=520,flat=True)
    decal(b,'jm','<rect width="420" height="300" fill="#c79a5c"/><rect x="0" y="0" width="420" height="58" fill="#b28448"/>'+tx(210,170,96,'绝密','#c5281c',900,SF)+tx(210,248,40,'启用前','#5a3c22',700),420,300,-.86,t+.035,1.62,.62,.44,57,1.,d=460,flat=True); box(b,-1.17,-.55,t,t+.034,1.40,1.84,57,'#c79a5c',.006)
    return b
# ================= 牌坊 =================
def pai(b,G,t,back=False,sub=None): # 三间牌坊
    for x,h,r in ((-6.6,4.7,.26),(-2.9,6.0,.32),(2.9,6.0,.32),(6.6,4.7,.26)): cyl(b,x,G,r,0,h,50,'#a8321f'); box(b,x-.55,x+.55,0,.62,G-.75,G+.75,41,'#e2d8c0',.05); cyl(b,x,G,r*1.35,.6,.85,41,'#e2d8c0',r*1.1)
    box(b,-3.2,3.2,5.35,5.85,G-.2,G+.2,42,TE); box(b,-3.2,3.2,4.15,4.45,G-.16,G+.16,42,TE); [box(b,*sorted((s*2.9,s*6.9)),4.1,4.5,G-.18,G+.18,42,TE) for s in (-1,1)]; [box(b,*sorted((s*2.9,s*6.6)),3.25,3.5,G-.12,G+.12,42,TE) for s in (-1,1)]; [box(b,*sorted((s*3.2,s*6.35)),3.5,4.1,G-.07,G+.07,42,RD) for s in (-1,1)]
    def cap(x0,x1,y,dp,h): 
        [box(b,x-.11,x+.11,y-.28,y,G-.5,G+.5,42,TE if i%2 else RD) for i,x in enumerate(np.linspace(x0+.4,x1-.4,int((x1-x0)/.55)))]
        for s in (-1,1): tiles(b,x0,x1,lambda u:y+h*u**1.4,G+s*dp,G,'#4f7f7c')
        w=x1-x0; b.put(M(('rdg',round(w,2)),lambda:tube([(-w/2-.35,.32,0),(-w/2+.2,.04,0),(0,0,0),(w/2-.2,.04,0),(w/2+.35,.32,0)],[.14,.12,.12,.12,.14],(1,1,1),12,60),55),((x0+x1)/2,y+h+.04,G),tint=H('#3f6a68'))
    cap(-3.9,3.9,6.13,1.15,.85); cap(-7.7,-3.3,4.78,.95,.65); cap(3.3,7.7,4.78,.95,.65)
    if not back: decal(b,'pbx','<rect width="1000" height="200" fill="#14302c"/><rect x="10" y="10" width="980" height="180" fill="none" stroke="#c9973c" stroke-width="10"/>'+''.join(tx(150+i*175,150,134,c,'#f0c65a',900,SF) for i,c in enumerate('黄枫谷考点')),1000,200,0,4.90,G-.20,4.3,.86,57,1.,d=230); box(b,-2.2,2.2,4.45,5.35,G-.17,G+.1,42,'#6d3a26',.01)
    banner(b,'pb'+t,t,0,3.68,G-.42,5.7,.74,.66,190)
# ================= C 考点大门 =================
def kcc():
    b=B(); ground(b,17,-6,46); [rail(b,s*12.4,13,40) for s in (-1,1)]; far(b); hall(b,40.,1.5); G=11.; pai(b,G,'诚信飞升　沉着冷静')
    for s in (-1,1): # 门两边的院墙
        x0,x1=sorted((s*7.0,s*17)); box(b,x0,x1,0,2.5,G-.18,G+.18,43,'#e9dcc0',.02); box(b,x0,x1,0,.45,G-.22,G+.22,41,'#a39c8b',.02); [tiles(b,x0,x1,lambda u:2.55+.36*u,G+q*.5,G,'#4f7f7c') for q in (-1,1)]
        box(b,(-9.5 if s<0 else 9.7)-1.45,(-9.5 if s<0 else 9.7)+1.45,1.0,2.10,G-.21,G-.18,42,'#8a5a34',.01)
    decal(b,'wql','<rect width="1000" height="370" fill="#f7f1df"/><rect width="1000" height="370" fill="none" stroke="#c5281c" stroke-width="22"/>'+tx(500,165,122,'考场重地','#c5281c')+tx(500,300,104,'禁止御剑','#2a2c34'),1000,370,-9.5,1.55,G-.225,2.8,1.036,57,1.,d=260)
    decal(b,'wqr','<rect width="1000" height="370" fill="#1f6fb0"/>'+tx(500,165,118,'考试期间','#fff')+tx(500,300,104,'请勿渡劫','#ffe08a'),1000,370,9.7,1.55,G-.225,2.8,1.036,57,1.,d=260)
    # 飞剑停放处
    X=-4.75; Z=8.1; box(b,X-1.55,X+1.55,.30,.40,Z-.09,Z+.09,42,'#8a5a34',.01); box(b,X-1.55,X+1.55,.92,1.0,Z+.02,Z+.10,42,'#8a5a34',.01); [box(b,X+k*1.5-.05,X+k*1.5+.05,0,1.02,Z-.1,Z+.12,42,'#7c5230',.01) for k in (-1,1)]; r=RS(4)
    for i in range(9): sword(b,X-1.28+i*.32,.02,Z-.03+.02*(i%2),.98+.10*r.rand(),('#3a7d6c','#a8402e','#3f5f9a','#c9973c','#5a3f7a')[i%5],r.uniform(-.05,.05))
    board(b,'fjt','<rect width="700" height="400" fill="#1f6fb0"/><rect x="14" y="14" width="672" height="372" fill="none" stroke="#fff" stroke-width="10"/>'+tx(350,170,112,'飞剑停放处','#fff')+tx(350,312,76,'丢失概不负责','#ffe08a'),X-.05,1.75,Z+.35,1.9,1.086,700,400,'#5f6b74')
    # 安检：照妖镜
    x=4.35; z=8.3; [box(b,x+k*.86-.14,x+k*.86+.14,0,2.42,z-.22,z+.22,42,'#6d3a26',.03) for k in (-1,1)]; box(b,x-1.12,x+1.12,2.42,2.86,z-.24,z+.24,42,'#6d3a26',.03)
    decal(b,'ajm','<rect width="800" height="150" fill="#15181a"/>'+tx(400,112,100,'照妖安检','#ff6a3a'),800,150,x,2.64,z-.25,2.0,.375,51,.075,d=280); b.put(M('zyj',lambda:cylm(.34,.34,.05,48),53),(x,3.22,z+.03),0,1.,(-math.pi/2,0),H('#e0a83c')); b.put(M('zyj2',lambda:cylm(.28,.28,.02,48),53),(x,3.22,z-.015),0,1.,(-math.pi/2,0),H('#dff2f6'))
    box(b,x+1.35,x+2.75,.62,.70,z-.35,z+.35,42,'#b07c4a',.015); [box(b,x+2.05+k*.6-.04,x+2.05+k*.6+.04,0,.62,z-.3,z+.3,42,'#8a5c36',.01) for k in (-1,1)]; box(b,x+1.55,x+2.55,.70,.92,z-.24,z+.22,50,'#5f8fb0',.03); decal(b,'cyf','<rect width="600" height="280" fill="#fff7dc"/>'+tx(300,120,86,'传音符','#c5281c')+tx(300,225,78,'请放筐里','#2a2c34'),600,280,x+2.05,.36,z-.36,1.05,.49,57,1.,d=300)
    r=RS(8); [b.put(M('fuz_',lambda:boxm(.10,.26,.006,.002),57),(x+1.68+i*.085,.98+.03*r.rand(),z-.05+.12*r.rand()),r.uniform(-.4,.4),1.,(r.uniform(-.2,.2),r.uniform(-.3,.3)),H('#f0d060')) for i in range(9)]
    tape(b,[(-2.7,6.6),(-1.35,6.6)]); tape(b,[(1.35,6.6),(2.7,6.6)]); [cone(b,x_,z_) for x_,z_ in ((-1.35,5.5),(1.35,5.5),(-1.35,4.2),(1.35,4.2))]
    for x_,k_,t1,t2 in ((-2.02,'szb','师父止步','请在山下等'),(2.02,'zkz','准考玉牌','拿在手上')): decal(b,k_,'<rect width="500" height="250" fill="#fff7dc"/><rect x="8" y="8" width="484" height="234" fill="none" stroke="#c5281c" stroke-width="12"/>'+tx(250,120,92,t1,'#c5281c')+tx(250,205,60,t2,'#2a2c34'),500,250,x_,.70,6.53,.92,.46,57,1.,d=330); box(b,x_-.47,x_+.47,.46,.94,6.535,6.55,42,'#8a5a34',.004)
    [pine(b,s*13.6,G+4+2*i,1.1,i,flip=s) for i,s in enumerate((-1,1))]; [maple(b,s*10.4,G+3.2,.72,i) for i,s in enumerate((-1,1))]
    q=RS(12)
    for i in range(240):
        s=(-1,1)[i%2]; x_=s*q.uniform(7,16); b.put(M(('tf',i%4,0),lambda i=i:tuftm(i%4),47),(x_,-.01,G-.35-q.uniform(0,.35)),q.uniform(0,6),q.uniform(.5,1.1))
    return b
KE=E((.70,.62,-.46),(4.5,3.9,2.9),'#3a77b0','#78aed3','#cfe0e4','#fff1d4','#d8e2e0',fogd=.0024,ctop=-3.4,cden=1.,expo=.95,sk=.94,gk=.6,cl=1.)
for k,f in (('KCA',kca),('KCB',kcb),('KCC',kcc)): globals()[k+'L']=dict(setsyr.PKN); reg(k,f,k+'L',KE,globals()[k+'L'],real.DAYL,.66)
W6=('hanq','jie','xzl2','dizi','hanli','xzlg')
@tk(0,0,1,0,'KCC',KCCL,[(0,0,R_(-.75,1.75,-1.6,.10,2.35,11,1050),9)])
def _(c):
    c.M('ni',-.15,4.6,rear=True,armR=.35,armL=-.35); c.M('dizi',3.15,6.0,flip=True,eyes='open',mouth='flat',armR=-1.3,eR=-.3); c.M('shou',4.78,9.1,eyes='wide',mouth='o',armR=-2.7,armL=2.7,eR=0,eL=0)
@tk(1,0,2,0,'KCA',KCAL,[(1,0,R_(1.15,3.0,-2.3,-.10,3.75,27,1130),14)])
def _(c):
    for j,z in enumerate(ZA[:8]):
        for i,x in enumerate(XS):
            if (i*7+j*5)%4!=1: c.M(W6[(i*2+j*3+i*j)%6],x,z-.62,y=.10,sit=True,contact=0,rear=True,armR=.2,armL=-.2)
    c.M('ni',0,28.6,y=1.5,eyes='open',mouth='flat')
@tk(2,0,2,1,'KCB',KCBL,[(2,0,R_(.0,3.30,-.35,0,1.55,12,1120),9)])
def _(c):
    for j,z in enumerate(ZB[:8]):
        for i,x in enumerate(XS):
            if (i*5+j*3)%7!=2: c.M(W6[(i*2+j*3+i*j)%6],x,z+.62,y=.10,sit=True,contact=0,eyes='open',mouth='flat',look=(0,-1),armR=-.5,armL=.5)
if __name__=='__main__': run(sys.modules[__name__])
