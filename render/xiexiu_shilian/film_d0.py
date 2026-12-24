# -*- coding: utf-8 -*-
"""《飞升考试》动画开头：刻杠 → 韩立 → 门口送考 → 上任 → 开考"""
from dh import *
import film_dj, film_lz, film_xd
from film_xd import KML,jian,jingdeng,kui,paizi
from film_kc import KCAL,KCBL,ZA
from film_bu import KO,KO4,XF,ZF
kit.SH.clear()
# 0 刻杠：两刀刻完第四道。没刻到的地方拿旁边的木纹盖住
def kegang(c,u,x3,z=3.707): # x3 新杠的横坐标
    X,Y0=proj(c.cam,x3,.497,z); _,Y1=proj(c.cam,x3,.195,z); W=int(abs(proj(c.cam,x3+.1,.3,z)[0]-X)); k1,k2=es((u-.30)/.42),es((u-1.02)/.40); g=max(.42*k1,.42+.58*k2 if u>1.02 else 0); g=min(1.,g); y=Y0+(Y1-Y0)*g
    def cover(V):
        a,b=int(max(0,y)),int(min(1080,Y1+14)); w=int(W*.62); x=int(X-W*.38)
        if b-a>3: s=V.out[a:b,x+int(W*.66):x+int(W*.66)+w].copy(); m=np.clip(np.minimum(np.arange(w),w-1-np.arange(w))/7.,0,1)[None,:,None]; V.out[a:b,x:x+w]=(s*m+V.out[a:b,x:x+w]*(1-m)).astype(np.uint8)
    c.post(cover); cut=.30<u<.72 or 1.02<u<1.42
    if u<.30: ty,dx=Y0-40*(1-es(u/.3)),60*(1-es(u/.3))
    elif u<.72: ty,dx=y,0
    elif u<1.02: q=es((u-.72)/.30); ty,dx=y+(Y0+(Y1-Y0)*.42-y)*0-60*math.sin(math.pi*q)*.6,70*math.sin(math.pi*q)
    elif u<1.42: ty,dx=y,0
    else: q=eo((u-1.42)/.45); ty,dx=Y1+30*q,150*q
    j=3*math.sin(u*90) if cut else 0
    c.post(lambda V:ov(V,_svg('sd',1100,640,U_.shoudao(),1.),X-58+dx+j,ty-182+j*.6))
    r=np.random.RandomState(3) # 木屑飞出来，往下掉
    for i in range(16):
        t0=(.34+.38*r.rand()) if i<7 else (1.06+.36*r.rand()); vx,vy,rr=r.uniform(-420,60),r.uniform(-420,-120),r.uniform(-9,9); v=u-t0; yy=Y0+(Y1-Y0)*(.42*(t0-.34)/.38 if i<7 else .42+.58*(t0-1.06)/.36)
        if 0<v<1.1:
            q=_svg('mx1',60,60,'<path d="M12 40q6 -30 28 -18q14 12 -2 24" stroke="#f4d49a" stroke-width="10" fill="none" stroke-linecap="round"/>'); M_=cv2.getRotationMatrix2D((30,30),math.degrees(rr*v),1.); c.post(lambda V,q=q,M_=M_,v=v,vx=vx,vy=vy,yy=yy:ov(V,cv2.warpAffine(q,M_,(60,60)),X-30+vx*v,yy-30+vy*v+1500*v*v,min(1,(1.1-v)*4)))
@tk(0,0,1,0,'KO4',KO4,[(0,0,R_(.40,.44,2.86,.44,.36,3.72,1500),1.)])
def _(c): u=c.at(0); kegang(c,u,.585); zm(c,1+.05*es(u/2.2),1150,520)
# 1 往后拉：一张没表情的脸，拉开是张准考牌
@tk(1,0,2,0,'KO3',KO,[(1,0,R_(.03,1.30,2.75,.02,1.26,4.62,1230),2.),(1,.10,R_(.03,1.30,2.65,.02,1.26,4.62,1230),2.),(1,.52,R_(.06,1.42,.62,.04,1.06,4.4,1230),5),(1,1,R_(.06,1.42,.58,.04,1.06,4.4,1230),5)])
def _(c):
    u=c.at(1); r=RS(2)
    for j,z in enumerate(ZF):
        for i,x in enumerate(XF): w=KS[(i*5+j*7)%len(KS)]; b=r.uniform(.2,2.4); s=es((u-1.55-.05*j)/.18); c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed' if bk(u,b) else 'half',mouth='none' if w in('laotou','man') else 'flat',look=((4 if x<0 else -4)*s,-2+2*s),armR=-.4,armL=.4,tilt=.03*math.sin(c.T*1.3+b*4),size=SIZE.get(w,1.),blink=0) # 全场斜眼看他
    c.M('hanli',0,4.62,y=.22,sit=True,contact=0,eyes=ey(u,'half',.62,2.25),mouth='flat',look=(0,-1+1*es((u-1.9)/.1)),armR=-.55-.10*math.sin(u*9)*(u>.9),armL=.55,tilt=.02*math.sin(u*1.7),size=1.08,blink=0)
# 2 出场卡，最后他自己伸手把卡推走
@tk(2,0,3,0,'KO3',KO,[(2,0,R_(.06,1.42,.58,.04,1.06,4.4,1230),5)])
def _(c): _1=[s for s in kit.SH if s['b']==1][0]['fn']; _1(c)
card(KAP[0],T(2),3.2,('#1f5f7c','#58b0cc','#cfe0e2'))
# 3 门口：贴着地横着扫，速度不变
XA,XB=-4.9,4.75
@tk(3,0,4,0,'KMK',KML,[(3,0,R_(XA,1.45,-4.9,XA+.10,1.95,4,1080),8),(3,1,R_(XB,1.45,-4.9,XB-.05,1.95,4,1080),8)])
def _(c):
    u=c.at(3); w=lambda f,p=0:math.sin(u*f+p)
    c.M('dizi',2.62,6.05,eyes=ey(u,'open',1.4,3.9),mouth='flat',armR=-.35,eR=-.2,look=(4*w(1.2),0),blink=0); c.M('shou',4.92,9.1,eyes='wide',mouth='o',armR=-2.7+.12*w(7),armL=2.7-.12*w(7,1),eR=0,eL=0,blink=0)
    c.M('ni',.12+.10*u,3.5+.35*u,rear=True,walk=True,armR=.3+.35*w(8),armL=-.3+.35*w(8),blink=0)
    c.M('man',4.60,1.95,y=1.62+.05*abs(w(9)),size=1.02,snap=1,contact=0,nosh=1,eyes=ey(u,'open',2.8,4.4),mouth='none',look=(-3,1),armR=-2.35+.22*w(6),eR=-.2,armL=.5,eL=.3,handR=paizi('准考'),blink=0)
    c.M('sf1',-2.05,1.7,y=.10*abs(w(9)),size=1.02,eyes='happy',mouth='none',armR=-2.45+.25*w(9),eR=-.15,armL=.3,handR=kui,snap=1,blink=0); c.M('sf2',-3.15,2.0,y=.10*abs(w(9,1.2)),size=1.06,eyes='happy',mouth='none',armR=.2,armL=2.5-.22*w(9,.8),eL=.1,handL=paizi('必过'),snap=1,blink=0)
    X=-7.2+2.15*u; Y=.07*w(5); jian(c,X,3.55+Y,4.6,.10,2.1,.6); c.M('shou',X-.05,4.58,y=3.63+Y,size=.92,snap=1,contact=0,nosh=1,flip=True,eyes='open',mouth='talk',open=.4+.4*abs(w(10)),armR=-1.7,eR=0,armL=.8,eL=.3,lean=.08,blink=0); jingdeng(c,X+.78,3.52+Y,4.55)
    X=-9.9+2.35*u; Y=.08*w(6,1); jian(c,X,4.0+Y,5.2,.08,2.0,.6); c.M('shusheng',X,5.18,y=4.08+Y,size=.92,snap=1,contact=0,nosh=1,flip=True,eyes='wide',mouth='teeth',armR=-2.3+.2*w(11),eR=-.7,armL=2.3+.2*w(11,2),eL=.7,blink=0)
    mingzi(c,'师父','#ff7ad0',-2.6,2.55,1.8,58); mingzi(c,'你','#8ff6ff',.12+.10*u,2.25,3.9,58); mingzi(c,'蛮胡子','#ffd83a',4.60,4.05,1.95,60)
    saozhou(c,(u-4.72)/.68)
# 4 上任：提笔写名字
DB='<rect width="520" height="560" fill="#fffaf0"/><rect x="10" y="10" width="500" height="540" fill="none" stroke="#c5281c" stroke-width="5"/>'+tx(260,92,64,'标准答案','#c5281c')+tx(34,168,40,'姓名：','#2a2c34',700,SS,'start')+'<path d="M24 346H496" stroke="#2a2c34" stroke-width="5"/>'
def dajuan(n,x=0): # 写了几个字
    return _soft('dabj%d%d'%(n,x),520,560,DB+''.join(tx(262+(i-1)*158,318,158,'监考官'[i],'#17151a',900,SF) for i in range(n))+(''.join(f'<path d="M34 {396+i*38}H{470-(i*83)%170}" stroke="#4a463e" stroke-width="8" opacity=".55"/>' for i in range(4)) if x else ''))
def ts(c,u,n=3,lao=None,ni=None,juan=(0,0,0)): # 台上两个人
    c.M('ni',1.0,8.35,**dict(dict(y=1.70+.02*abs(math.sin(u*5)),snap=1,contact=0,nosh=1,eyes='happy',mouth='grin',armL=2.05+.05*math.sin(u*3),eL=-.15,armR=-.75,eR=-1.2,handR=bi,blink=0),**(ni or {}))); bl(c,dajuan(n,n==3),.02+juan[0],2.46+juan[1],7.95,.98,1.055,rot=.05+juan[2]+.02*math.sin(u*3))
    c.M('xiang',2.45,7.3,**dict(dict(y=1.5,snap=1,contact=0,eyes=ey(u,'half',1.1),mouth='none',look=(4,1),lean=.10+.03*math.sin(u*2.6),armR=-.55+.10*math.sin(u*2.6),eR=-.2,handR=zhou_,armL=.15,blink=0),**(lao or {})))
@tk(4,0,5,0,'KSR',KSL,[(4,0,R_(.25,2.95,3.0,.25,2.88,8,1330),6)])
def _(c):
    u=c.at(4); n=min(3,int((u-.55)/.42)+1) if u>.55 else 0; w=.55<u<1.81; q=(u-.55)%.42/.42; k=n-1
    ts(c,u,n,ni=dict(eyes='open' if w else 'happy',mouth='flat' if w else 'grin',look=(-5,1) if w else (0,0),armR=-1.15-.18*math.sin(q*14) if w else -.75-.9*spr(u-1.85),eR=-.65 if w else -1.2,lean=-.10 if w else .02)); beams(c,es((u-1.7)/.5)); zm(c,1+.07*es(u/2.6),1060,480)
    if u<.35: c.post(lambda V:ov(V,cv2.resize(_svg('dabjx',1040,1120,f'<g transform="scale(2)">{DB}</g>'),None,fx=1.9,fy=1.9),-60+2400*es((u-.08)/.27),-560,1.)) # 上一场扫过来的灰落下，一张卷子掀开
# 5 笑着问
CN=R_(.95,2.72,5.15,1.10,2.72,8,1500)
@tk(5,0,6,0,'KSR',KSL,[(5,0,CN,6)])
def _(c): u=c.at(5); on=.2<u<1.25; ts(c,u,3,ni=dict(eyes=ey(u,'open',.7),mouth='talk' if on else 'smile',open=[.2,.8,.4,.65][int(c.T*11)%4],look=(5,0),lean=.08,armR=-.55,eR=-.9),lao=dict(eyes='half')); zm(c,1+.04*es(u/1.6),1000,470)
# 6 飞升了呀：你青筋都画出来了，他就三笔
@tk(6,0,7,0,'PK',setsyr.PKN,[(6,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): u=c.at(6); HF.lian(c,'ni','xiang',T(6)); zm(c,1+.05*es((u-.9)/1.2),1420,540); flash(c,cl(1-u/.12))
import huafeng as HF
@tk(7,0,8,0,'PK',setsyr.PKN,[(7,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): HF.lian(c,'ni','xiang',T(6))
card(KAP[2],T(7),3.2)
# 8 这岗位这么好？
@tk(8,0,9,0,'KSR',KSL,[(8,0,R_(1.0,2.74,5.85,1.08,2.74,8,1500),6)])
def _(c): u=c.at(8); on=.12<u<1.1; ts(c,u,3,ni=dict(eyes='happy' if u>.95 else 'open',mouth='talk' if on else 'grin',open=[.3,.9,.5,.75][int(c.T*11)%4],look=(5,0),lean=.10,y=1.70+.05*abs(math.sin(u*9)),armR=-.55,eR=-.9)); shine(c,900,430,520,330,T(8)+.2)
# 9 机位钉死，先冷场一秒
@tk(9,0,10,0,'KSR',KSL,[(9,0,R_(1.55,2.86,3.7,1.72,2.74,7.8,1500),6)])
def _(c):
    u=c.at(9); on=1.05<u<2.95
    ts(c,u,3,ni=dict(eyes=ey(u,'open',.42,1.9),mouth='smile',look=(5,0),y=1.70,armR=-.6,eR=-1.0,lean=.05),lao=dict(eyes=ey(u,'half',.62,2.4),look=(-1,1) if u<.95 else (-5,0),lean=.10-.14*es((u-.95)/.3),tilt=-.04*es((u-.95)/.3)+.02*math.sin(u*11)*on,armR=-.55+(.10*math.sin(u*2.6) if u<.8 else 0),y=1.5+.012*abs(math.sin(u*13))*on))
# 10 报名号
@tk(10,0,11,0,'KSR',KSL,[(10,0,R_(1.0,2.80,5.2,1.0,3.02,8,1330),6)])
def _(c):
    u=c.at(10); p=spr(u-.72,16,9)
    c.M('ni',1.0,8.35,y=1.70+.10*abs(math.sin(cl(u/.7)*math.pi*3))*(u<.72),snap=1,contact=0,nosh=1,eyes='happy',mouth='grin',armL=.6+1.3*p,eL=.9*p,armR=-.6-1.3*p,eR=-.9*p,handR=bi,tilt=.05*math.sin(u*5),blink=0); beams(c); dutch(c,-5)
    for i,(ch,x,y,s) in enumerate((('监',300,440,500),('考',960,170,300),('官',1620,440,500))): slam(brush(ch,s,(26,20,200)),c,T(10)+.2+.24*i,x,y); jolt(c,T(10)+.24+.24*i,12)
# 11 从高处俯冲下来，掠过所有人头顶
@tk(11,0,12,0,'KCA',KCAL,[(11,0,R_(-1.0,5.3,-5.6,.1,2.4,12,1080),12),(11,.14,R_(-.9,5.1,-4.6,.1,2.35,12,1080),12),(11,.72,R_(.0,2.75,20.6,.0,2.62,28.6,1250),8),(11,1,R_(.0,2.70,21.4,.0,2.66,28.6,1300),7)])
def _(c):
    u=c.at(11); on=.4<u<2.95
    for j,z in enumerate(ZA):
        for i,x in enumerate(XS):
            if z-.62<c.cam[2]+.5: continue
            w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z-.62,y=.10,sit=True,rear=True,contact=0,armR=-.5-.10*math.sin(u*8+i+j*2),armL=.5,tilt=.03*math.sin(u*1.4+i*2+j),size=SIZE.get(w,1.),blink=0)
    c.M('ni',0,28.25,y=1.5,eyes=ey(u,'open',1.2,2.6),mouth='talk' if on else 'flat',open=[.3,.9,.5,.75][int(c.T*11)%4],armR=-1.7-.35*math.sin(u*6)*on,eR=-.5,armL=.5,size=1.05,snap=1,blink=0)
    if c.cam[2]>2: speed(c,.25*cl((21-c.cam[2])/6),n=60)
# 12 钟响，全场闭眼，画面也跟着合上眼
@tk(12,0,12,1,'KCB',KCBL,[(12,0,R_(.0,3.30,-.35,0,1.55,12,1120),9)])
def _(c):
    u=c.at(12)
    for j,z in enumerate(ZB[:8]):
        for i,x in enumerate(XS):
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; t0=.50+.045*j+.02*abs(i-2.5); h=w=='hanli'; s=h or u<t0
            c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes=('half' if u<t0+.02 else 'open' if u<1.7 else 'closed') if h else 'open' if s else 'closed',mouth='none' if w in('laotou','man') else 'flat',look=(0,-1) if u<.2 or h else (0,2),armR=-.4,armL=.4,tilt=0 if s else .04*osc_(u-t0,14,5),size=SIZE.get(w,1.),blink=0) # 就韩立一个人慢半拍
    k=max(0,1-abs((u-1.32)/.42))**.8
    if k>0:
        def lid(V):
            yy,xx=np.mgrid[0:270,0:480].astype(F32); e=(1-((xx-240)/250)**2)*150*(1-k)+2; m=np.clip((abs(yy-135)-e)/5,0,1); V.out[:]=(V.out*(1-cv2.resize(m,(1920,1080)))[...,None]).astype(np.uint8)
        c.post(lid)
    zm(c,1+.05*es((u-1.4)/.8),960,430)
if __name__=='__main__': run_(sys.modules[__name__])
