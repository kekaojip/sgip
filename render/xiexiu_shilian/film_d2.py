# -*- coding: utf-8 -*-
"""《飞升考试》动画：作弊零 → 已出窍 → 还没抄完 → 满天神魂 → 作弊原理 → 打碟"""
from dh import *
import film_xd, film_lz, film_bq
from film_xd import KKL,KJL,ZK,ZJ,kong,NX,NZ
from film_bq import tianji
kit.SH.clear()
def zuoman(c,Z,n=9,dx=0.,skip=lambda i,j,x,z:False,k=5,**o): # 坐满，闭着眼，身子轻轻晃
    for j,z in enumerate(Z[:n]):
        for i,x in enumerate(XS):
            if skip(i,j,x,z): continue
            w=ALL[(i*4+j*k+i*j+dx_[0])%len(ALL)]; c.M(w,x+(dx if x>0 else -dx),z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,tilt=.035*math.sin(c.T*1.2+i*2+j*1.3),size=SIZE.get(w,1.),blink=0,**o)
dx_=[0]
def hunhe(c,n,x0,y0,z0,k0,a0,dR=9.,up=6.5,back=11.,ok=lambda x,y,z:True,sway=.10,h=300,dy=0.): # 魂的长河，慢慢往前流
    r=RS(5); L=[]; fl=c.T*.10
    for i in range(n):
        u=((i+fl*3%1)/n)**.8; a=u*a0+.4+fl*.25; R=k0+dR*u; x=x0+R*math.cos(a); y=y0+up*u+.6*math.sin(a)+sway*math.sin(c.T*1.9+i*1.7)+dy; z=z0+R*math.sin(a)*.55+back*u
        if ok(x,y,z): L.append((z,x,y,i))
    for z,x,y,i in sorted(L,reverse=True): H1(c,ALL[(i*7)%len(ALL)],('tan','kan','tan','wen')[i%4],x,y,z,.98,flip=x>x0,op=.97,rot=.12*math.sin(i*2.3)+.06*math.sin(c.T*1.6+i),h=h,warm=1.)
# 0 从你背后慢慢推向显示器
BEI=R_(.42,3.10,-2.95,.42,2.62,8,1190)
def beihou(c,u,**o): c.M('ni',NX,NZ+.02,**dict(dict(y=1.5+.27,snap=1,contact=0,chair=True,noleg=1,rear=True,armR=-1.45-.05*math.sin(u*5),eR=-.15,armL=.20,eL=0,tilt=.03*math.sin(u*2),blink=0),**o))
@tk(0,0,1,0,'KJK',KKL,[(0,0,BEI,6)])
def _(c): u=c.at(0); zuoman(c,ZK); beihou(c,u,tilt=.12*es((u-.5)/.5)); zm(c,1+.16*es(u/1.6),1060,560)
# 1 作弊：零
@tk(1,0,2,0,'KJK',KKL,[(1,0,R_(1.60,2.86,-.55,2.07,2.76,1.72,1750),2),(1,1,R_(1.72,2.84,.10,2.08,2.74,1.72,1800),2)])
def _(c): u=c.at(1); jolt(c,T(1)+1.02,26); u>1.02 and c.post(lambda V:V.out.__setitem__(slice(0,1080,3),V.out[0:1080:3]//2))
# 2 咚：黑白、盖章
@tk(2,0,3,0,'KJH',KJL,[(2,0,R_(.0,2.3,-.9,.0,.85,5,1080),6)])
def _(c):
    u=c.at(2); fr=u>.42; v=min(u,.42); s=math.sin(v*16); dx_[0]=3; zuoman(c,ZJ,8,.35,lambda i,j,x,z:(i,j)==(2,0) or kong(x,z)); dx_[0]=0
    c.M('shusheng',.98,3.02,y=.96+.02*abs(s),snap=1,contact=0,nosh=1,rot=1.5708,eyes='closed',mouth='o',armR=1.2,armL=-.05,size=.98,blink=0)
    for w,x,f in (('yi1',-1.98,False),('yi2',1.98,True)): c.M(w,x,3.12,y=.03*abs(s),size=1.01,flip=f,eyes='open',mouth='none',armR=-.80+.04*s,eR=-.25,armL=.1,snap=1,blink=0)
    if fr: bw(c); seal(c,T(2)+.52,'已出窍',1240,360)
    flash(c,.9*cl(1-abs(u-.44)/.06)); zm(c,1+.05*es((u-.6)/1.3),1100,470)
# 3 魂在天上急
@tk(3,0,4,0,'KJH',KJL,[(3,0,R_(.55,1.75,-1.7,.55,1.02,3.1,1180),5),(3,.12,R_(.55,1.75,-1.7,.55,1.02,3.1,1180),5),(3,.52,R_(-.05,2.05,-1.7,-.30,2.75,3.1,1080),5),(3,1,R_(-.10,2.05,-1.75,-.35,2.80,3.1,1080),5)])
def _(c):
    u=c.at(3); s=math.sin(u*9); dx_[0]=3; zuoman(c,ZJ,8,.35,lambda i,j,x,z:(i,j)==(2,0) or kong(x,z)); dx_[0]=0; hunhe(c,90,1.2,4.6,10.,1.6,9,ok=lambda x,y,z:y>3.3+.16*z and not(abs(x)<2.2 and z<13))
    for w,x,f in (('yi1',-1.98,False),('yi2',1.98,True)): c.M(w,x,3.12,y=.03*abs(s),size=1.01,flip=f,eyes=ey(u,'open',1.0,2.7),mouth='none',look=(4,1 if u<1.4 else 4),armR=-.80+.04*s,eR=-.25,armL=.1,snap=1,blink=0)
    c.M('shusheng',.98,3.02,y=.96+.02*abs(s),snap=1,contact=0,nosh=1,rot=1.5708,eyes='closed',mouth='flat',armR=.05,armL=-.05,size=.98,blink=0)
    e=eo((u-.35)/1.1); on=.95<u<3.1; k=int(u*8)%2 if on else 0; X=-.55+.06*math.sin(u*5); Y=1.05+1.25*e+.07*math.sin(u*3.4)
    q=dict(rig=dict(sR=(-1.55,-1.15)[k],eR=.1,sL=(2.5,2.05)[k],eL=-.3,lean=.20),eyes='wide',mouth='grin' if k else 'talk',warm=1.); u>.35 and hun(c,'shusheng',X,Y,3.0,1.16,'ji%d'%k,False,.97*cl((u-.35)/.3),h=700,rot=.10+.05*math.sin(u*8),**q)
    def xian_(F,J): P_=[J(X-.25*v,Y+.15-1.25*v*e+.10*math.sin(v*6+u*6),3.0)[0] for v in np.linspace(0,1,24)]; F.rib(P_,16,(255,236,170),.8,ta=.2,tb=.2); F.rib(P_,6,(255,255,245),.9,ta=.2,tb=.2)
    u>.5 and c.F(xian_); b=int(u*5)%2; c.F(lambda F,J:[F.glow(*J(3.75+s_*.42,2.6,5.3)[0],190,(255,120,40),.95 if (s_>0)==bool(b) else .25) for s_ in (-1,1)])
# 4 屏幕后面冒出两张脸
@tk(4,0,5,0,'KJK',KKL,[(4,0,BEI,6)])
def _(c):
    u=c.at(4); zuoman(c,ZK); a,b=spr(u-.45,9,6),spr(u-.80,9,6); hunhe(c,int(130*es((u-1.1)/1.2)),-.5,5.0,7.5,1.5,10,ok=lambda x,y,z:z>5)
    H1(c,'yatou','kan',1.45,1.25+1.55*b+.04*math.sin(u*3+1),3.1,1.05,flip=True,op=.97,rot=.12+.05*math.sin(u*2.4),h=520,warm=1.); H1(c,'mo','kan',-.35+.10*osc_(u-1.15,18,5),1.25+1.60*a+.04*math.sin(u*3)-.10*math.exp(-abs(u-1.2)*9),3.1,.95,op=.97,rot=-.12+.05*math.sin(u*2.6),h=520,warm=1.)
    beihou(c,u,armR=-1.45 if u<1.3 else -1.45+1.2*es((u-1.3)/.3),tilt=-.10*es((u-1.35)/.4),y=1.77+.03*osc_(u-1.3,16,6)); zm(c,1.16-.16*es(u/.9),1060,560)
# 5 猛地拉开，满天都是，全场没声
from film_dj import DJP,ZH
def mantian(c,sp=1.): 
    T_=(-1.9,ZH[1]); r=RS(11)
    for j,z in enumerate(ZH[:8]):
        for i,x in enumerate(XS):
            if z+.62<c.cam[2]+.4: continue
            me=(i,j)==(2,1); w='mo' if me else ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,tilt=0 if me else .06*math.sin(i*3+j+c.T*1.1),size=SIZE.get(w,1.),blink=0)
    L_=[]; f=c.T*.05*sp
    for i in range(230):
        u=(i/230)**.75; a=u*10.5+.8+f; R=.9+9.5*u; x=T_[0]+R*math.cos(a)*1.05-.8*u; y=2.75+9.6*u*(.66+.34*math.sin(a*1.1+.6))+r.uniform(-.35,.35)+.09*math.sin(c.T*2+i*1.7); z=T_[1]+1.2+R*math.sin(a)*.55+11*u+r.uniform(-.4,.4)
        if z<4.6 or y>2.9+.74*z or (x>DJP[0]-2.9-.12*max(0,z-9) and y>1.2 and x<13 and z<30 and y<11): continue
        L_.append((z,x,y,i))
    for z,x,y,i in sorted(L_,reverse=True): z>c.cam[2]+1 and H1(c,ALL[(i*7)%len(ALL)],('tan','kan','tan','wen')[i%4],x,y,z,.98,flip=x>T_[0],op=.97,rot=(.18 if x<T_[0] else -.18)*(.4+.6*abs(math.sin(i*1.9)))+.05*math.sin(c.T*1.8+i),h=300,warm=1.)
    X,Y,Z_=DJP
    for i,(a,b_,w,o) in enumerate(((-2.0,1.95,4.2,.95),(0,2.35,5.0,1.),(1.9,1.9,4.2,.95),(-.6,2.0,4.6,.9),(1.0,2.05,4.4,.9))): yunb(c,X+a+.1*math.sin(c.T+i),Y+b_,Z_+1.2-.1*i,w,i,o,(.42,.30,.34))
    b=c.T/BEAT/2; (b%1)<.45 and shandian(c,X-1.15,Y+.55,Z_+1.0,1.25,1.95,'a',3); .4<(b%1)<.85 and shandian(c,X+1.65,Y+.35,Z_+1.0,1.25,2.1,'b',8)
    ribbon(c,X+.30,Y+1.52,Z_+.80,1.9,1.,round(.4+c.T,2),.15,1); ribbon(c,X+.30,Y+1.50,Z_+.81,1.6,3.,round(.7+c.T,2),.15,1); pandeng(c,X,Y+.35,Z_); dja(c,X,Y-.02,Z_+.76,1.08)
    for k,(x,y,z,w) in enumerate(((X-2.15,Y-.75,Z_+.3,'yatou'),(X+2.2,Y-.55,Z_+.4,'heshang'),(X-1.5,Y-1.9,Z_-.5,'fen'),(X+1.3,Y-2.0,Z_-.5,'man'))): zq(c,w,x,y,z,.92,sd=k+1)
    zpz(c,X-3.35,Y-.55,Z_-.3,1.0)
TIAN=R_(-.3,3.2,-2.9,.45,4.55,11,1060)
@tk(5,0,6,0,'KHU',KHL,[(5,0,TIAN,11)])
def _(c): u=c.at(5); mantian(c); zm(c,1+2.0*(1-eo(u/.42)),720,420); flash(c,.8*cl(1-u/.10))
# 6 三座山先后睁眼
@tk(6,0,7,0,*DAY,[(6,0,R_(.0,2.6,.2,-.2,4.6,14,1000),14)])
def _(c):
    u=c.at(6); hunhe(c,110,1.2,6.4,12.,2.2,10); zuoman(c,ZB,8)
    for x,y,s,l,t0 in ((132,545,.44,(1.2,.2),.30),(452,600,.34,(1.2,.2),.70),(1770,560,.60,(-1.2,.2),1.05)): wake(c,x,y,s,es((u-t0)/.25),look=(l[0]*es((u-t0-.35)/.12),l[1]),mad=.1)
    tucao(c,'ni',T(6)-.5,x=960,y=800+6*math.sin(u*14)*(u>1.2),r=215,kind='jing',tilt=0,say=lambda q:.35 if u<1.1 else .8,calm=True)
# 7 神识作弊原理：一行一行写出来
def yuanli(c,u):
    W='#dfeefa'; L=f'stroke="{W}" fill="none" stroke-width="3.2"'; tt=lambda x,y,s,t,col=W,w=700:f'<text x="{x}" y="{y}" font-family="{SF}" fill="{col}" font-weight="{w}" font-size="{s}" text-anchor="middle">{t}</text>'; dk=lambda x,y,w=170:f'<path d="M{x-w/2} {y}h{w}v14h-{w}ZM{x-w/2+12} {y+14}v58M{x+w/2-12} {y+14}v58" {L}/>'
    grid=''.join(f'<path d="M{x} 0V1080" stroke="#fff" opacity=".055" stroke-width="1.5"/>' for x in range(0,1920,60))+''.join(f'<path d="M0 {y}H1920" stroke="#fff" opacity=".055" stroke-width="1.5"/>' for y in range(0,1080,60))
    plain(c,(74,38,16),(112,66,30)); la=lambda k,b,a=1.,x=0,y=0,w=1.:a>0 and c.post(lambda V:ov(V,_svg('yl_'+k,1920,1080,b)[:,:max(2,int(1920*w))],x,y,a))
    la('di',grid); la('ti',f'<text x="110" y="150" font-family="{SF}" fill="#e8f3fb" font-weight="900" font-size="76">神识作弊原理</text><path d="M110 182H590" {L}/>',1,0,0,.05+.35*es(u/.45))
    la('zhuo',f'<path d="M90 872H930" {L}/>'+dk(270,800)+dk(560,800)+f'<path d="M522 798l14 -30h60l-14 30Z" fill="#fffaf0" stroke="{W}" stroke-width="2"/>'+f'<path d="M110 872v14M910 872v14" {L}/>'+tt(212,560,30,'身子（闭眼）'),es((u-.35)/.2))
    put_(c,bodyfig('mo',250,None,eyes='closed',mouth='flat'),250,186,872) if u>.35 else None
    e=eo((u-.95)/.6); f=1+.0*u
    if u>.95:
        la('xu',f'<path d="M286 640C300 560 320 500 356 452" {L} stroke-dasharray="12 11"/>',es((u-1.0)/.3)); h=hunimg('mo',300,dict(sR=-1.25,eR=-.3,sL=.5,eL=-.5,lean=.2),eyes='wide',mouth='o',warm=1.); x,y=186+234*e,790-230*e+5*math.sin(u*3); c.post(lambda V:ov(V,h,int(x-soft.FX),int(y-soft.FY),cl((u-.95)/.2))); la('shen',tt(690,330,30,'神识（在看）','#ffd84a'),es((u-1.4)/.2))
    la('shi','<path d="M470 356L506 772L604 772Z" fill="#ffd84a" opacity=".26"/><path d="M470 356L506 772M470 356L604 772" stroke="#ffd84a" stroke-width="3" stroke-dasharray="10 8"/>',es((u-1.55)/.15)*(.8+.2*math.sin(u*8)))
    if u>2.75: put_(c,bodyfig('ni',270,dict(sR=.1,sL=.2),eyes='closed' if bk(u,3.6) else 'happy',mouth='smile'),270,868,872); la('jk','<path d="M808 700H640" stroke="#7fe08a" stroke-width="4" stroke-dasharray="10 8" fill="none"/><path d="M652 690L636 700L652 710" stroke="#7fe08a" stroke-width="4" fill="none"/>'+tt(716,672,28,'监考视线','#7fe08a'),es((u-3.0)/.2))
    for i,(t0,t,S,w) in enumerate(((1.0,'神识 = 不用身子的眼睛',58,500),(2.0,'眼睛 = 54 双',58,500),(2.95,'监考 = 1 双',58,500),(4.55,'∴ 建议别抬头',82,900))):
        v=(u-t0)/(.55 if i<3 else .30)
        if v>0: q=_svg('ylz%d'%i,900,150,f'<text x="10" y="100" font-family="{SF}" fill="{"#ffe27a" if i==3 else "#e8f3fb"}" font-weight="{w}" font-size="{S}">{t}</text>'); c.post(lambda V,q=q,i=i,v=v:ov(V,q[:,:max(2,int(900*min(1,v)))],1030,290+118*i))
@tk(7,0,8,0,'PK',setsyr.PKN,[(7,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): u=c.at(7); yuanli(c,u); zm(c,1+.05*es((u-4.9)/1.0),960,560)
# 8 顺着魂的长河，飘到一小块打雷的乌云前
@tk(8,0,9,0,'KHU',KHL,[(8,0,R_(-3.6,4.0,-1.2,-3.6,5.2,10,1060),10),(8,.45,R_(-1.4,4.5,.0,.4,5.2,10,1060),9),(8,1,R_(3.1,5.05,3.1,4.25,5.15,9.4,1060),6.5)])
def _(c): mantian(c,3.)
# 9 背影很神
@tk(9,0,10,0,'KYE',KYL,[(9,0,R_(0,2.15,.55,0,2.02,7,1300),6)])
def _(c):
    u=c.at(9); ye2(c); dim(c,.34,7); halo_(c,960,470,.75+.25*es(u/.8)); q=_svg('tianji',1920,1080,tianji()); M_=cv2.getRotationMatrix2D((960,470),-u*24,.86+.14*spr(u,6,4)); c.post(lambda V:ov(V,cv2.warpAffine(q,M_,(1920,1080)),0,0,cl(u*3)))
    a=round(eo((u-.15)/1.1)*20)/20; im=bodyfig('dayan',800,dict(sR=-.35-1.1*a,eR=-.55,sL=.35+1.1*a,eL=.55,tilt=0),rear=True,lt=((0,.7,.5),(.66,.60,.54),(.16,.15,.15),(.05,.05,.05))); put_(c,im,800,960,1050,sw=3); zm(c,1.10-.10*es(u/2.4),960,520)
# 10 同一个机位，正面：在打碟
def tiaoqun(c,sd,n,rx,ry,sk=lambda x:False): # 后面一群魂，全在原地转圈跳
    r=RS(sd); L=[]
    for i in range(n): z=r.uniform(10.5,16.5); x=r.uniform(*rx)*(z*.075); y=r.uniform(-.3,.8)+(z-10)*ry; sk(x) or L.append((z,x,y,i))
    for z,x,y,i in sorted(L,reverse=True): zq(c,ALL[(i*7+sd)%len(ALL)],x,y,z,.95,sd=i,op=.92)
@tk(10,0,11,0,'KYE',KYL,[(10,0,R_(0,2.15,.55,0,2.02,7,1300),6)])
def _(c):
    u=c.at(10); ye2(c); tiaoqun(c,6,30,(-8.2,8.2),.34,lambda x:abs(x)<1.2); taizi(c,-.42,2.34,7.02,3.0); dja(c,0,.70,7.0,1.24); pandeng(c,0,1.30,6.3)
    zq(c,'yu',-2.25,.75,7.7,1.05,sd=4,h=560); zq(c,'yatou',2.35,.95,7.9,1.05,sd=2,h=560); zpz(c,2.02,.12,5.35,.98,gd=.03); dengzhu(c); zm(c,1.0+.035*math.exp(-((c.T/BEAT)%1)*5),960,520); flash(c,cl(1-u/.10))
@tk(11,0,12,0,'KYE',KYL,[(11,0,R_(0,2.15,.55,0,2.02,7,1300),6)])
def _(c): kit.SH[[s['b'] for s in kit.SH].index(10)]['fn'](c)
card(KAP[3],T(11),3.2)
# 12 绕着打碟机转半圈
@tk(12,0,13,0,'KYE',KYL,[(12,0,R_(-3.1,2.35,2.3,.45,1.86,7.1,1300),6),(12,.55,R_(.2,2.75,1.0,.0,1.80,7.1,1300),6.5),(12,1,R_(3.0,2.30,2.2,-.45,1.86,7.1,1300),6)])
def _(c):
    ye2(c,1); tiaoqun(c,9,40,(-11,11),.30,lambda x:abs(x)<1.0); taizi(c,-.42,2.34,7.02,2.7); dja(c,0,.70,7.0,1.24); pandeng(c,0,1.30,6.3); zq(c,'yu',2.55,.75,7.9,1.18,sd=4,h=640); zq(c,'man',-2.7,.80,8.0,1.10,sd=3,h=560); q_=es((c.at(12)-1.1)/1.5); zpz(c,2.45-4.9*q_,.10,5.35+3.3*math.sin(math.pi*q_),1.0,gd=.03); dengzhu(c,.85)
# 13 你怎么不抄？他头一点一点，根本没听见
@tk(13,0,13,1,'KYE',KYL,[(13,0,R_(.1,2.15,.9,-.25,1.72,7,1330),6)])
def _(c):
    u=c.at(13); on=.35<u<1.35; ye2(c); tiaoqun(c,9,30,(-10,11),.30,lambda x:abs(x)<1.0); ribbon(c,.42,2.36,7.02,2.7,.6,round(.35+c.T,2),.24,1); dja(c,0,.70,7.0,1.24); pandeng(c,0,1.30,6.3)
    e=es(u/.35); c.M('ni',-2.6+.88*e,5.35,y=.02+.05*abs(math.sin(u*18))*(e<1),eyes=ey(u,'open',1.6) if u<2.0 else 'half',mouth='talk' if on else 'flat',open=[.2,.8,.4,.65][int(c.T*11)%4],look=(6,1) if u<2.1 else (0,0),lean=.12*(u<1.9),armR=-1.35-.15*math.sin(u*11)*on if u<1.8 else -.3,eR=-.1,armL=.25,size=1.22,blink=0); zpz(c,2.05-.9*es((u-1.4)/1.2),.10,5.6,1.02,gd=.03); dengzhu(c,.8)
if __name__=='__main__': run_(sys.modules[__name__])
