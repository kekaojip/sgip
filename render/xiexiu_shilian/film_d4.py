# -*- coding: utf-8 -*-
"""《飞升考试》动画：全部满分 → 你飞升了 → 韩立 → 仙界"""
from dh import *
import film_xd, film_lz, film_bq, film_d0
from film_d0 import kegang
from film_lz import KML2,ZM,MY,MZ,KH5,KXL,OLD,XX,paper,guangzhu,shuzhu,cup,bei,khl5,KE5
kit.SH.clear(); KAS.clear()
KH7=dict(setsyr.PKN); reg('KH7',lambda:khl5(4,0),'KH7L',KE5,KH7,real.DAYL,.66) # 还没刻第五道
KH6=dict(setsyr.PKN); reg('KH6',lambda:khl5(5,1),'KH6L',KE5,KH6,real.DAYL,.66)
def juanzi(c,n,sd,box,v=.55,t0=0.,s=.80): # 满天往下飘的卷子
    r=RS(sd); L=[]; u=c.T-t0
    for k in range(n): x,z,y0,ph,w=r.uniform(*box[0]),r.uniform(*box[1]),r.uniform(0,box[2]),r.uniform(0,6.28),r.uniform(.8,1.3); y=(y0-v*w*u)%box[2]; L.append((z,x+.35*math.sin(u*1.5*w+ph),y,.5*math.sin(u*1.9*w+ph),k,abs(math.cos(u*2.3*w+ph))))
    for z,x,y,a,k,q in sorted(L,reverse=True): bl(c,paper(k%4),x,y-.4,z,s*(.35+.65*q),s*1.333,rot=a)
def bang(c,t,y,key,a=1.,z=1.,tx_=0): # 天道的榜
    n=len(t); im=_svg('bang'+key,1300,200,'<g transform="translate(650 100)"><path d="M-590 -66H590L632 0L590 66H-590L-632 0Z" fill="#7a1a14"/><path d="M-578 -54H578L616 0L578 54H-578L-616 0Z" fill="#c62f22" stroke="#ffe08a" stroke-width="6"/>'+tx(tx_,29,78,t,'#ffe9a0',900,SF)+'</g>'); q=im if abs(z-1)<.01 else cv2.resize(im,None,fx=z,fy=z); c.post(lambda V:ov(V,q,960-q.shape[1]/2,y-q.shape[0]/2,a))
# 0 全部满分
@tk(0,0,1,0,*DAY,[(0,0,R_(.0,3.0,.8,0,2.2,12,1080),12)])
def _(c):
    u=c.at(0); hu=u>.42
    for j,z in enumerate(ZB[:8]):
        for i,x in enumerate(XS):
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; h=w=='hanli'; p=i*1.9+j*2.7; J_=abs(math.sin(c.T*8+p)) if hu and not h else 0
            c.M(w,x,z+.62,y=.10+.34*J_,sit=True,contact=0,eyes='half' if h else 'happy' if hu else 'wide',mouth='none' if w in('laotou','man') else 'flat' if h or not hu else 'grin',armR=-.4 if h or not hu else -2.5+.3*math.sin(c.T*9+p),armL=.4 if h or not hu else 2.5+.3*math.sin(c.T*9+p+1),size=SIZE.get(w,1.),snap=1,blink=0)
    juanzi(c,16,4,((-6,6),(5.,12.),6.5),1.1,T(0)); e=spr(u-.10,11,7); bang(c,'本届考生　全部满分',-140+290*e,'a',1.); jolt(c,T(0)+.38,12); flash(c,cl(1-u/.12))
# 1 飞升者：监考官。欢呼停在半空
@tk(1,0,2,0,*DAY,[(1,0,R_(.0,3.0,.8,0,2.2,12,1080),12)])
def _(c):
    u=c.at(1); T0_=c.T; fz=u>1.0
    for j,z in enumerate(ZB[:8]):
        for i,x in enumerate(XS):
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; h=w=='hanli'; p=i*1.9+j*2.7; t_=T(1)+min(u,1.0); J_=abs(math.sin(t_*8+p))*(0 if h else 1)
            c.M(w,x,z+.62,y=.10+.34*J_,sit=True,contact=0,eyes='half' if h else 'wide' if fz else 'happy',mouth='none' if w in('laotou','man') else 'flat' if h else 'o' if fz else 'grin',look=(0,0) if h else (0,-2) if not fz else (0,3),armR=-.4 if h else -2.5+.3*math.sin(t_*9+p),armL=.4 if h else 2.5+.3*math.sin(t_*9+p+1),size=SIZE.get(w,1.),snap=1,blink=0)
    c.T=T(1)+min(u,1.0); juanzi(c,16,4,((-6,6),(5.,12.),6.5),1.1,T(0)); c.T=T0_
    bang(c,'飞升者',150,'b',tx_=-360); [slam(brush(ch,250,(150,232,255)),c,T(1)+.55+.16*i,900+i*225,150) for i,ch in enumerate('监考官')]; [jolt(c,T(1)+.58+.16*i,9) for i in range(3)]
    if fz: k=es((u-1.0)/.12); c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-.28*k,np.full_like(V.out,60),.28*k,0)))
    zm(c,1+.22*es((u-1.05)/.6),1125,150)
# 2 全员白眼，就他动嘴
@tk(2,0,3,0,'PK',setsyr.PKN,[(2,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): u=c.at(2); plain(c); on=.3<u<2.3; row(c,(('wan2',190,1080),('shusheng',560,1160),('man',960,1260),('heshang',1330,1130)),{'man':'talk'} if on else None); crane(c,1700,1130,860,T(2)-1.); zm(c,1+.03*es(u/2.6),960,520)
# 3 一张一张翻：监考官、监考官、监考官
HAO=('05','11','17','23','28','36','42','49','54'); ZIT=('Noto Serif CJK SC','Noto Sans CJK SC')
def yizhang(k): # 每张的笔迹都不一样，名字都一样
    r=RS(k+3); a=r.uniform(-5,5); f=ZIT[k%2]; s_=(210,176,232,190,220,168,240,200,214)[k]; col=('#17151a','#22306a','#17151a','#2a2420','#1d3a5a')[k%5]
    return _svg('yz%d'%k,980,1240,'<rect x="14" y="18" width="960" height="1216" fill="#00000030"/><rect width="960" height="1216" fill="#fffaf0" stroke="#d8cdb4" stroke-width="4"/>'+tx(480,120,72,'飞升统一考试','#2a2c34',900,SF)+f'<rect x="60" y="160" width="220" height="92" fill="none" stroke="#c5281c" stroke-width="6"/>'+tx(170,230,64,HAO[k]+' 号','#c5281c')+tx(60,360,70,'姓名：','#2a2c34',700,SS,'start')+f'<g transform="translate(560 430) rotate({a:.1f}) skewX({r.uniform(-14,10):.0f})"><text font-family="{f}" font-weight="900" font-size="{s_}" text-anchor="middle" fill="{col}">监考官</text></g><path d="M250 480H900" stroke="#2a2c34" stroke-width="6"/>'+''.join(f'<path d="M60 {590+i*78}H{900-(i*83+k*47)%260}" stroke="#4a463e" stroke-width="11" opacity=".5"/>' for i in range(8))+f'<g transform="rotate(-12 700 1000)"><text x="700" y="1080" font-family="{SF}" font-weight="900" font-size="290" text-anchor="middle" fill="#e0261c">100</text><path d="M470 1120Q700 1160 930 1104" stroke="#e0261c" stroke-width="16" fill="none"/></g>')
@tk(3,0,4,0,*DAY,[(3,0,R_(.0,3.0,.8,0,2.2,12,1080),12)])
def _(c):
    u=c.at(3); dim(c,.55,8); ts_=[0,.42,.78,1.06,1.28,1.46,1.62,1.76,1.90]; k=max(i for i,t in enumerate(ts_) if u>=t)
    for i in range(max(0,k-3),k+1): 
        v=(u-ts_[i])/.16; e=eo(v); a=RS(i).uniform(-5,5)*(1 if i<k or v>=1 else e); im=yizhang(i); M_=cv2.getRotationMatrix2D((490,620),a+(1-e)*-26,.86); M_[0,2]+=960-490+(1-e)*1300; M_[1,2]+=560-620+(1-e)*-260; c.post(lambda V,im=im,M_=M_:ov(V,cv2.warpAffine(im,M_,(1920,1080),flags=cv2.INTER_AREA),0,0))
    zm(c,1.0+.22*es((u-1.95)/.45),985,430)
# 4 你的判决书
@tk(4,0,5,0,*DAY,[(4,0,R_(.0,3.0,.8,0,2.2,12,1080),12)])
def _(c): f=[s for s in kit.SH if s['b']==3][0]['fn']; T0_=c.T; g=c.at; c.at=lambda b,f_=0.:2.58 if b==3 else g(b,f_); f(c)
card(KAN,T(4),3.2)
# 5 抱着桌子往上飞
@tk(5,0,6,0,'KMF',KML2,[(5,0,R_(0,3.75,-1.2,0,3.75,8,1080),7),(5,.35,R_(0,3.0,-1.1,0,3.15,8,1080),7),(5,1,R_(0,1.1,-1.3,0,1.55,8,1080),7)])
def _(c):
    u=c.at(5); s=math.sin(u*17); on=.35<u<2.4
    for j,z in enumerate(ZM):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j+2)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='wide',mouth='o' if (i+j)%2 else 'flat',look=(-1 if x>0 else 1,-3),armR=-.4,armL=.4,tilt=.03*math.sin(c.T*2+i+j),size=SIZE.get(w,1.),blink=0)
    guangzhu(c,960,330,.22+.04*math.sin(u*6)); bl(c,shuzhu(),0,-.2,MZ+1.1,4.4,13.,key=.95); juanzi(c,16,5,((-6,6),(4.6,9.),7.),.7,T(5)-3)
    c.M('ni',.04*s,MZ+.10,y=MY-.62+.05*abs(s),snap=1,contact=0,nosh=1,eyes='wide' if int(u*3)%4 else 'strain',mouth='yell' if on else 'o',open=.5+.5*abs(math.sin(u*12)),armR=-1.25-.10*s,eR=.9,armL=1.25-.10*s,eL=-.9,size=1.08,tilt=.10*math.sin(u*9),blink=0)
    if u<.5: flash(c,.7*cl(1-u/.18))
# 6 夕阳，人都走光了
def xiyang(c,u): # 光柱、天上的你
    c.F(lambda F,J:[F.rib([J(3.3,v*30,24.)[0] for v in np.linspace(0,1,12)],w,(190,235,255),a,ta=.02,tb=.02) for w,a in ((80,.30),(30,.28))])
def niT(c,y,u,on): c.M('ni',3.3+.12*math.sin(u*2),23.9,y=y,snap=1,contact=0,nosh=1,eyes='wide',mouth='yell' if on else 'flat',open=.4+.6*abs(math.sin(u*11)),armR=-2.6+.3*math.sin(u*10),armL=2.6+.3*math.sin(u*10+1),size=2.1,tilt=.08*math.sin(u*3),blink=0)
def zhuozi(c,u,**o): c.M('hanli',0,4.62,**dict(dict(y=.22,sit=True,contact=0,eyes='open',mouth='flat',look=(0,-1),armR=-.55,armL=.55,size=1.08,blink=0),**o))
@tk(6,0,7,0,'KH7',KH7,[(6,0,R_(.06,1.42,.62,.04,1.06,4.4,1230),5)])
def _(c): u=c.at(6); on=.8<u<2.2; xiyang(c,u); niT(c,3.2+.75*u,u,on); juanzi(c,7,3,((-5,5),(7.,13.),4.2),.28,0.,.62); zhuozi(c,u,eyes=ey(u,'half',.9,2.3),armR=-.75-.12*math.sin(u*4),armL=.75-.12*math.sin(u*4+1),lean=.03*math.sin(u*2),look=(-3,1))
# 7 他收拾书，头都没抬
@tk(7,0,8,0,'KH7',KH7,[(7,0,R_(.05,1.40,1.95,.02,1.18,4.5,1230),2.6)])
def _(c): u=c.at(7); on=.3<u<2.15; juanzi(c,5,3,((-5,5),(7.,13.),4.2),.28,0.,.62); zhuozi(c,u,eyes=ey(u,'half',.55,1.8),mouth='talk' if on else 'flat',open=[.2,.6,.35,.5][int(c.T*9)%4],look=(-4,2),tilt=-.05,armR=-1.05-.16*math.sin(u*5),eR=-.6,armL=.95-.16*math.sin(u*5+1.4),eL=.5,lean=-.05); zm(c,1+.03*es(u/2.4),960,430)
# 8 他抬头，镜头跟着往上，看见小小的你
@tk(8,0,9,0,'KH7',KH7,[(8,0,R_(.05,1.40,1.95,.02,1.18,4.5,1230),2.6),(8,.16,R_(.05,1.40,1.95,.02,1.18,4.5,1230),2.6),(8,.62,R_(.25,1.75,1.7,1.75,5.7,14.,1250),20),(8,1,R_(.25,1.80,1.7,1.85,6.4,14.,1280),20)])
def _(c): u=c.at(8); on=.5<u<2.2; xiyang(c,u); niT(c,6.6+.9*u,u,False); juanzi(c,8,3,((-5,.2),(7.,13.),6.),.28,0.,.62); zhuozi(c,u,mouth='talk' if on else 'flat',open=[.2,.6,.35,.5][int(c.T*9)%4],look=(0,-1) if u<.2 else (5,-4),tilt=.09*es((u-.15)/.3),armR=-.6,armL=.6)
# 9 跟开头同一个角度：第五道杠
@tk(9,0,10,0,'KH6',KH6,[(9,0,R_(.40,.44,2.86,.44,.36,3.72,1500),1.)])
def _(c): u=c.at(9); kegang(c,u-.25 if u>.25 else 0,.70); zm(c,1+.06*es(u/3.4),1200,520)
# 10 仙界：剪影
@tk(10,0,11,0,'KXJ',KXL,[(10,0,R_(.05,2.0,.15,.05,1.78,8,1180),7)])
def _(c):
    u=c.at(10); dim(c,.20,12); halo_(c,960,430,.7+.3*es(u/.8)+.06*math.sin(u*5)); b=bk(u,1.55)
    for k,((n,*_),x,h) in enumerate(sorted(zip(OLD,(200,500,800,1120,1420,1720),(900,1010,900,960,1000,900)),key=lambda q:q[2])):
        kk=('jy',n,h)
        if kk not in _big: im=bodyfig(n,h,dict(sR=.5,eR=-1.9,sL=-.5,eL=1.9),eyes='none',mouth='none').astype(F32).copy(); rim=np.clip(im[...,3]-cv2.erode(im[...,3],np.ones((9,9))),0,255)[...,None]/255; im[...,:3]=np.array([20,14,16],F32)*(im[...,3:]/255)+rim*np.array([90,190,255],F32)*.8; _big[kk]=im
        im=_big[kk]; o=es((u-.35-.07*k)/.12)*(0 if b else 1); q=h/300; cx,cy=soft.FX*q,(soft.FY-219)*q
        if o>.05:
            im=im.copy()
            for s in (-1,1): cv2.ellipse(im,(int(cx+s*24*q),int(cy)),(int(13*q),max(1,int(4.6*q*o))),s*9,0,360,(235,250,255,255),-1,cv2.LINE_AA)
        put_(c,im,h,x,1230)
    zm(c,1.06-.06*es(u/2.4),960,540); flash(c,cl(1-u/.12))
# 11 灯一亮，一排老头在喝茶。跟开头门口同一个扫法
SZ=(1.,1.08,.98,1.04,1.,1.06)
def laotou_(c,u,k5=0.,talk=False,ni=None):
    ey_=('half','happy','closed','half','happy','open')
    for i,(x,(n,*_)) in enumerate(zip(XX,OLD)):
        p=(u*.42+i*.37)%1; s=math.sin(math.pi*cl(p/.45)) if p<.45 else 0; k=i==5 and k5>0
        c.M(n,x+(.22*k5 if i==5 else 0),6.25,y=.28,sit=True,contact=0,eyes='closed' if s>.7 else ey_[i],mouth='talk' if talk and i==5 else 'none',open=[.2,.7,.4,.55][int(c.T*10)%4],look=(4,0) if k else (0,0),lean=.16*k5 if i==5 else 0,tilt=.05*((i%3)-1)-.10*s*(not k),armR=-1.0-.55*s*(not k),eR=-1.0-.35*s*(not k),handR=cup,armL=.45,size=SZ[i],snap=1,blink=0)
    c.M('ni',XX[6],6.25,**dict(dict(y=.28,sit=True,contact=0,eyes='wide',mouth='flat',look=(-2,0),armR=-.9,eR=-1.0,handR=bei,armL=.4,size=1.,snap=1,blink=0),**(ni or {})))
def yunh(c): [yunb(c,x+.25*math.sin(c.T*.5+i),y,z,w,i,o,(1.,1.,1.)) for i,(x,y,z,w,o) in enumerate(((-6.6,-.75,1.7,5.2,.95),(6.4,-.8,1.6,5.4,.95),(-2.6,-1.0,1.4,4.6,.85),(2.4,-1.05,1.3,4.8,.85),(-8.5,.2,8,6,.9),(8.6,.1,8,6,.9)))]
@tk(11,0,12,0,'KXJ',KXL,[(11,0,R_(-4.3,1.62,2.35,-4.15,1.34,6.3,1250),4),(11,.10,R_(-4.2,1.62,2.35,-4.05,1.34,6.3,1250),4),(11,.88,R_(3.55,1.62,2.35,3.55,1.34,6.3,1250),4),(11,1,R_(3.62,1.62,2.35,3.62,1.34,6.3,1250),4)])
def _(c): u=c.at(11); laotou_(c,u,ni=dict(eyes='closed' if bk(u,2.9) else 'wide')); flash(c,cl(1-u/.16),(200,240,255))
# 12 旁边的老头歪过头来
@tk(12,0,13,0,'KXJ',KXL,[(12,0,R_(3.62,1.62,2.75,3.58,1.38,6.3,1350),3.6)])
def _(c): u=c.at(12); on=.4<u<1.65; laotou_(c,0,es((u-.10)/.25),on,ni=dict(eyes=ey(u,'wide',1.75),look=(-5,0) if u>.55 else (0,1),tilt=-.05*es((u-.55)/.2))); zm(c,1+.03*es(u/2.2),960,430)
# 13 全景，没人救场。你低头喝一口茶
@tk(13,0,13,1,'KXJ',KXL,[(13,0,R_(.05,2.0,.15,.05,1.78,8,1180),7)])
def _(c):
    u=c.at(13); s=es((u-1.35)/.45)*(1-es((u-2.5)/.35)); laotou_(c,u*.8,1-es((u-.2)/.4),ni=dict(eyes=ey(u,'open',.75) if s<.6 else 'closed',look=(0,0) if u<.5 else (0,2),armR=-.9-.60*s,eR=-1.0-.35*s,tilt=-.08*s)); yunh(c)
if __name__=='__main__': run_(sys.modules[__name__])
