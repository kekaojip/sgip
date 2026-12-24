# -*- coding: utf-8 -*-
"""《飞升考试》动画第一段：要不起 → 滑椅子 → 悟道 → 输光 → 看广告 → 再看一个 → 唰地坐回去 → 你很感动"""
import sys,math
import film_gg as G_,film_bu as U_
from film_gg import *
from film_bu import KKL
from film_gg import KG
from leng import _svg,_big,tucao,dim,shine,put_,drop
from kit import proj
kit.SH.clear(); T=kit.T
cl=lambda x:max(0.,min(1.,x)); es=lambda x:cl(x)**2*(3-2*cl(x))
spr=lambda u,w=13.,k=8.:0. if u<=0 else 1-math.exp(-k*u)*math.cos(w*u)   # 冲过头再弹回来
def zm(c,z,x=960,y=540): z>1.0005 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,np.float32([[z,0,x-z*x],[0,z,y-z*y]]),(1920,1080),flags=cv2.INTER_CUBIC)))
def bk(u,*ts): return any(0<=u-t<.12 for t in ts) # 眨眼
def sj(c,tap=0.): # 手机跟着镜头走
    x,y=proj(c.cam,2.665,2.165,7.55); x1,_=proj(c.cam,3.665,2.165,7.55); phone(c,x+3*math.sin(c.T*31)*tap,y-7*tap,.00131*(x1-x))
def tap(u): return max([math.exp(-(u-t)*16) for t in (.35,1.05,1.25,1.95) if u>=t]+[0])
def lao(c,u,y=1.64,**o): xl(c,2.62,7.55,y,**dict(dict(chair=True,zheng=14,eyes='closed' if bk(c.T,1.5,3.7) else 'open',lean=.015*math.sin(c.T*2.1),armR=-.30-.05*tap(u),armL=.30+.05*tap(u-.12)),**o))
# 0 要不起
@tk(0,0,1,0,'KSG',KG,[(0,0,R_(1.25,2.85,3.3,1.25,2.78,8,1380),6)])
def _(c):
    u=c.at(0); s=es((u-.95)/.22); jj=.05*math.exp(-(u-.55)*7)*math.sin((u-.55)*30) if u>.55 else 0
    c.M('ni',1.0,8.35,y=1.70+abs(jj)*.6,snap=1,contact=0,nosh=1,eyes='closed' if bk(u,.3,.86) else 'half' if u>.92 else 'open',mouth='flat',look=(5.5*s,0),tilt=.07*spr(u-1.35),lean=.05*spr(u-1.35),armL=.5+.10*math.sin(u*2.4),eL=-.8,armR=-.5,eR=.8,blink=0)
    lao(c,u); sj(c,tap(u)); zm(c,1+.05*es(u/2.4),1080,470)
# 1 连人带椅滑过去：每一格椅子都真的在那个位置
N1=round((T(2)-T(1))*25); X1=[1.0 if k<4 else 1.0+.62*spr((k-4)/25,9.,7.) for k in range(N1)]
KS1={}
def _cut(k0,k1):
    X=round(X1[k0],3); n='KS%d'%k0; KS1[k0]=dict(setsyr.PKN); reg(n,lambda:ksr2(X),n+'L',KE2,KS1[k0],real.DAYL,.66); f=lambda k:0. if k<=0 else 1. if k>=N1 else (k-.5)/N1
    @tk(1,f(k0),1 if k1<N1 else 2,f(k1) if k1<N1 else 0,n,KS1[k0],[(1,0,R_(2.1,2.72,4.9,2.05,2.66,8,1500),6)])
    def _(c):
        k=int(round((c.T-T(1))*25)); k=max(0,min(N1-1,k)); u=k/25; v=(X1[min(N1-1,k+1)]-X1[max(0,k-1)])*12.5; q=[.15,.85,.4,.7,.2][int(c.T*11)%5]; on=.62<u<1.55
        lao(c,c.T)
        if v>.25: c.F(lambda F,J:[F.rib([J(X-.35-s_*min(1.4,v*.45),y,7.9)[0] for s_ in np.linspace(1,0,10)],7,(255,255,255),.6*min(1,v/2),ta=.9,tb=.1) for y in (1.95,2.3,2.65,2.95)])
        c.M('ni',X+.04,8.0,y=1.64+.02*abs(math.sin(u*40))*(v>.3),snap=1,contact=0,nosh=1,chair=True,zheng=14,eyes='closed' if bk(u,1.62) else 'open',mouth='talk' if on else 'flat',open=q if on else .2,look=(5,2),lean=-.13*min(1.3,max(-1,v/1.6))+.15*es((u-.35)/.3),tilt=.05*spr(u-.55),armL=.5+.35*min(1,max(0,v)),eL=-.5,armR=-.5-.35*min(1,max(0,v)),eR=.5,size=1.04,blink=0); sj(c,tap(c.T-1.1)); zm(c,1+.03*es((u-.7)/1.1),1200,520)
_c0=[0]+[k for k in range(4,N1) if k<=4+int(.62*25)]+[N1]
for a_,b_ in zip(_c0,_c0[1:]): _cut(a_,b_)
KF=dict(setsyr.PKN); reg('KSF',lambda:ksr2(1.62),'KSFL',KE2,KF,real.DAYL,.66)
# 2 悟道：凑近，眼皮都不抬
@tk(2,0,3,0,'KSF',KF,[(2,0,R_(2.36,2.74,5.45,2.52,2.60,7.55,1500),5)])
def _(c):
    u=c.at(2); on=.28<u<.85
    c.M('ni',1.66,8.0,y=1.64,snap=1,contact=0,nosh=1,chair=True,zheng=14,eyes='closed' if bk(u,.95) else 'open',mouth='flat',look=(5,2),lean=.16+.03*spr(u-.9),armL=.5,eL=-.5,armR=-.5,eR=.5,size=1.04,blink=0)
    lao(c,u+.2,tilt=.02*math.sin(u*3),y=1.64+(.012*abs(math.sin(u*16)) if on else 0),eyes='closed' if bk(u,.55) else 'open'); sj(c,tap(u+.2)); zm(c,1+.10*es(u/1.4),1130,430)
# 3 惨败   4 弹窗、点下去
@tk(3,0,4,0,'KSF',KF,[(3,0,R_(2.36,2.74,5.45,2.52,2.60,7.55,1500),5)])
def _(c): u=c.at(3); ping(c,'bai',u); zm(c,1+.05*es((u-.7)/1.2),960,560); jolt(c,T(3)+.72,16)
@tk(4,0,5,0,'KSF',KF,[(4,0,R_(2.36,2.74,5.45,2.52,2.60,7.55,1500),5)])
def _(c): u=c.at(4); ping(c,'tan',u); jolt(c,T(4)+1.6,6); zm(c,1+.9*es((u-2.15)/.45)**2,960,650); flash(c,cl((u-2.35)/.25))
# 5 广告：一个接一个跑过来
IN={}
def kan(c,w,x,y,r,k): h=r/SJ.HR_; f=xiao(w,int(h),k); put_(c,f if y>560 else SJ._ban(f,(w,int(h),False,k),int(h)),int(h),x,y+4*math.sin(c.T*1.3+x)+h*SJ.HY_) # 站着看，不眨眼
def pao(c,w,x,y,r,k,u,t0,big=0): # 从旁边一蹦一蹦跑进来，刹不住，晃一下站稳
    d=u-t0
    if d<0: return
    q=cl(d/.62); e=1-(1-q)**2.2; sd=-1 if x<1000 else 1; hop=abs(math.sin(d*15))*(1-q)*58; ov_=0 if d<.62 else -sd*22*math.exp(-(d-.62)*7)*math.cos((d-.62)*15)
    h=r/SJ.HR_; f=xiao(w,int(h),k); X=x+sd*(1-e)*(1250 if y>300 else 1050)+ov_; yy=y-hop+3*math.sin(c.T*1.3+x)
    if y<270: X=x+sd*(1-e)*120; yy=y+(1-spr(d,10.,7.))*430+3*math.sin(c.T*1.3+x) # 后排：从人堆后面冒出来
    m=0. if y>560 else 1. if y<270 else es((d-.55)/.35); g=f if m<=0 else SJ._ban(f,(w,int(h),False,k),int(h)) if m>=1 else f*(1-m)+SJ._ban(f,(w,int(h),False,k),int(h))*m; put_(c,g,int(h),X,yy+h*SJ.HY_)
@tk(5,0,6,0,*DAY,[(5,0,R_(.8,3.0,1.6,.5,1.9,12,1050),12)])
def _(c):
    u=c.at(5); dim(c,.72,4)
    for w,x,y,r,t0 in WHO: pao(c,w,x,y,r,'kan',u,t0)
    s=es((u-1.0)/.45); kan(c,'xiang',1010,615,185,'kan'); kan(c,'ni',1385+120*(1-s),590-10*math.sin(math.pi*s),205,'wu' if u<1.15 else 'kan')
    c.post(lambda V:V.out.__setitem__(slice(None),np.clip(V.out*np.array((1.03,1.02,.98))+np.array((58,54,26))*(.18+.05*math.sin(c.T*7)),0,255).astype(np.uint8)))
    flash(c,cl(1-u/.2))
# 6 再看一个：全场点头，你也点了，点到一半想起自己是监考
W6_=[(w,x-60*(x<700),y+20,r) for w,x,y,r,_ in WHO]+[('dizi',330,300,120),('jie',430,520,140),('laotou',190,480,140)]
@tk(6,0,7,0,*DAY,[(6,0,R_(.8,3.0,1.6,.5,1.9,12,1050),12)])
def _(c):
    dim(c,.72,4); u=c.at(6); nd=lambda t0,a:a*abs(math.sin(cl((u-t0)/.62)*2*math.pi)); st=cl((u-1.75)/.12)
    for w,x,y,r in W6_: kan(c,w,x,(y if y<560 else max(y,561))+nd(1.18+.00004*abs(x-1000),r*.26)*(1 if y>520 or y<450 else .8),r,'kan')
    kan(c,'xiang',850+10*math.sin(u*14)*(.2<u<.95),640+nd(1.15,40),205,'kan')
    kan(c,'ni',1290,620+(nd(1.22,46) if u<1.70 else -26*math.exp(-(u-1.7)*9)*math.cos((u-1.7)*20)),220,'wu' if u>1.70 else 'kan')
    zm(c,1+.10*es((u-1.70)/.35),1290,600)
# 7 唰地坐回去：半空里一个个掉回蒲团上，落地就闭眼
_rs=np.random.RandomState(8); TL={(i,j):.10+.034*j+.14*_rs.rand() for i in range(6) for j in range(9)}
@tk(7,0,8,0,'KJK',KKL,[(7,0,R_(.42,4.02,.62,.42,1.30,8,1010),9)])
def _(c):
    u=c.at(7); D_=ZK[0]-ZB[0]
    def zuo(w,x,z,tl,sz):
        h=1.5*(1-(u/tl)**2) if u<tl else .11*math.exp(-(u-tl)*9)*abs(math.sin((u-tl)*17)); air=u<tl+.10; m='none' if w in('laotou','man') else 'o' if air else 'flat'
        c.M(w,x,z,y=.10+h,sit=True,contact=0,eyes='wide' if air else 'closed',mouth=m,armR=-1.5 if u<tl else -.4,armL=1.5 if u<tl else .4,tilt=.10*math.exp(-(u-tl)*6)*math.sin((u-tl)*20) if u>tl else 0,size=sz,blink=0)
    for j,z in enumerate(ZK[:8]):
        for i,x in enumerate(XS):
            if (i,j) in ((3,0),(1,1)): continue
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; zuo(w,x,z+.62,TL[i,j],SIZE.get(w,1.))
    zuo('fen',-4.55,ZK[1]+.66,.30,.84); zuo('heshang',-3.85,ZK[1]+.62,.24,1.0)
    q=cl(u/.62); g=q<1; p=-3.4+4.12*(1-(1-q)**1.3); w_=math.sin(u*24)
    pk_=1.18<u<1.62 # 偷偷睁一下眼
    c.M('man',p,8.75+D_,eyes='wide' if g else 'open' if pk_ else 'closed',mouth='flat',look=(-4 if u<1.4 else 4,0) if pk_ else (0,0),walk=True,armR=-1.35*w_ if g else -1.35,eR=-1.2,armL=1.0*w_ if g else 1.0,eL=1.4,lean=.22,legs=30*w_ if g else 26,size=1.12,y=.10*abs(w_) if g else 0,rot=0 if g else .012*math.sin(u*9),blink=0)
    a=cl(u/.12)*(1-.80*es((u-.75)/1.2))
    for i,(x,z,w) in enumerate(((-6.5,8.3,2.),(-2.7,8.1,2.1),(4.4,8.2,2.2),(6.8,9.9,2.),(-.6,10.6,2.),(2.7,12.2,2.))): c.w.bill(tex(('chen',i%4),lambda i=i:(real._cloud(i%4).astype(F32)*np.array([.92,.98,1.,1.],F32)).clip(0,255).astype(np.uint8)),x,z+D_,w*(1.2+.9*es(u/1.4)),w*.36*(1.2+.7*es(u/1.4)),c.cam,y=-.10+.10*u,fl=36,L=(1,0),out=c.out,op=.92*a,key=.35)
    if u<.30: speed(c,.55*(1-u/.30))
    jolt(c,T(7)+.24,10); flash(c,.8*cl(1-u/.12))
# 8 你很感动
HN=((-3.9,7.4,'mo',.55),(-2.0,9.6,'yu',.95),(-5.6,9.8,'lv',1.25),(1.9,8.,'yatou',.80),(.4,12.,'shusheng',1.5))
@tk(8,0,8,1,*DAY,[(8,0,R_(-.9,2.7,1.6,-.6,1.55,12,1150),12)])
def _(c):
    u=c.at(8); seats(c,ZB)
    for i,(x,z,k,t0) in enumerate(HN):
        d=u-t0
        if d>0: e=1-math.exp(-d*2.4); H1(c,k,('kan','tan')[i%2],x+.06*math.sin(u*2+i),.55+(1.0+.12*i)*e+.05*math.sin(u*2.6+i),z,1.0,op=.95*cl(d/.4),rot=.1*(i%3-1)+.05*math.sin(u*2.2+i),h=460,warm=1.)
    a=u-.12
    if a>.3: shine(c,620,420,420,250,T(8)+.4)
    tucao(c,'ni',T(8)+.12,x=1480,y=560+8*math.sin(u*9)*cl(a*2),r=285,kind='ku',rig=dict(sR=-2.2,eR=-1.1,sL=2.2,eL=1.1),say=lambda q:.45+.28*math.sin(q*9)); zm(c,1+.04*es(u/3),1300,560)
if __name__=='__main__': run(sys.modules[__name__])
