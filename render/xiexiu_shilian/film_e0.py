# -*- coding: utf-8 -*-
"""第一段：门口送考 → 上任 → 你也要考 → 开考"""
from eh import *
X4.AN[0]=1
def menkou(c,f,ni): X4.FEI[0]=f; X4.NIP[0]=ni; FN('film_x4',0)(c)
# 0 跟着飞剑从天上冲下来，一停全是人
G_=(-.12,3.75,-7.9,.0,2.22,8,1130)
@fei(0,'KMK',KML,[(0,-9.6,7.4,-2.2,-7.2,6.4,5.6,1500),(.55,-7.8,7.0,-2.4,-5.4,5.9,5.6,1480),(1.35,-1.6,4.9,-6.6,-.9,3.2,7.6,1180),(1.75,*G_),(2.92,-.12,3.72,-7.75,.0,2.20,8,1130)],10,mo=.5)
def _(c): u=c.at(0); menkou(c,-3.1+2.6*u,1.4+.25*u); jolt(c,T(0)+1.72,10)
# 1 贴着人脸横扫
@fei(1,'KMK',KML,lambda u:kit.look_at(-4.9+9.8*u/2.48,1.72,-5.6,-4.8+9.6*u/2.48,1.20,2.,1120) if hasattr(kit,'look_at') else R_(-4.9+9.8*u/2.48,1.72,-5.6,-4.8+9.6*u/2.48,1.20,2.,1120),6,mo=.35)
def _(c): menkou(c,4.6+2.4*c.at(1),2.1+.25*c.at(1))
# 2 扫过头了，退回来对着屏蔽车停死
@fei(2,'KMK',KML,[(0,4.6,2.0,-5.4,4.4,1.5,2.,1150),(.30,-4.2,3.25,-4.5,-4.75,2.25,3.2,1500),(.40,-4.7,3.3,-4.3,-5.05,2.22,3.2,1560),(1.4,-4.7,3.3,-4.3,-5.05,2.22,3.2,1560)],7,mo=.6)
def _(c): menkou(c,-9,2.7)
# 3 推到你后脑勺
@fei(3,'KMK',KML,[(0,-.1,3.3,-4.6,.03,1.9,5,1150),(2.0,.05,2.15,.55,.05,1.60,5,1250),(2.4,.05,2.10,.80,.05,1.60,5,1250)],4,mo=.3)
def _(c): menkou(c,-20,2.75+.30*c.at(3)); u=c.at(3); u>2.12 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(V.out,alpha=max(0,1-(u-2.12)/.22))))
# 4 上任：脸很正常
CN=R_(.95,2.72,5.15,1.10,2.72,8,1500)
@tk(4,0,5,0,'KSR',KSL,[(4,0,CN,6)])
def _(c): u=c.at(4); on=.2<u<1.35; ni_(c,u,mouth='talk' if on else 'flat',open=say(c),look=(5,0) if u>.1 else (0,0),lean=.05*es(u/.3)); xz(c,u); zm(c,1+.03*es(u/1.6),1000,470); u<.24 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(V.out,alpha=u/.24)))
# 5 飞升了呀，头都不抬
@tk(5,0,6,0,'KSR',KSL,[(5,0,R_(2.25,2.55,4.75,2.42,2.42,7.3,1500),6)])
def _(c): u=c.at(5); xz(c,u+1.6,.15<u<1.05,look=(-1,2))
# 6 停半拍，什么都不动
@tk(6,0,7,0,'KSR',KSL,[(6,0,R_(1.0,2.74,6.0,1.04,2.74,8,1500),6)])
def _(c): ni_(c,.1,look=(5,0),lean=.05,rot=0.)
# 7 听完才变脸
@tk(7,0,8,0,'PK',setsyr.PKN,[(7,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c): u=c.at(7); HF_.lian(c,'ni','xiang',T(7)); zm(c,1+.10*es(u/1.5),560,540); flash(c,cl(1-u/.12))
# 8 这岗位这么好？
@tk(8,0,9,0,'KSR',KSL,[(8,0,R_(1.0,2.74,5.85,1.04,2.74,8,1500),6)])
def gw(c): u=c.at(8); on=.12<u<1.15; ni_(c,u+3,eyes='happy' if u>.9 else 'open',mouth='talk' if on else 'grin',open=say(c),look=(5,0),lean=.10,y=1.70+.05*abs(math.sin(u*9)),armR=-.55,eR=-.9); shine(c,900,430,520,330,T(8)+.2); zm(c,1+.10*es(u/1.4),960,470)
@tk(9,0,10,0,'KSR',KSL,[(9,0,R_(1.0,2.74,5.85,1.04,2.74,8,1500),6)])
def _(c): gw(Sh(c,1.38))
card(KAP[2],T(9),2.8)
# 10 递卷子过来
@tk(10,0,11,0,'KSR',KSL,[(10,0,R_(2.05,2.66,4.3,2.25,2.46,7.3,1420),6)])
def _(c):
    u=c.at(10); e=eo((u-.35)/.4); xz(c,u+.3,.2<u<1.7,look=(-1,1),armL=.15+.9*e,eL=.5*e); bl(c,_soft('sj300',560,530,'<g transform="scale(.5)">'+shiti(0)+'</g>'),1.72+.50*(1-e),1.62-.9*(1-e)+.02*math.sin(u*5),6.15,.98,.93,rot=-.10+.25*(1-e))
# 11 钻进你眼睛
@tk(11,0,12,0,'KSR',KSL,[(11,0,R_(1.0,2.74,6.0,1.04,2.74,8,1500),6)])
def _(c): u=c.at(11); ni_(c,.1,eyes='wide',look=(0,3)); tongkong(c,cl((u-.06)/.40),1012,452,40.)
# 12 出来就是卷子，签名   13 一题一题往下挪
def pov(c,nm,dy,z,px,py,shake=0.,pen=True):
    for j,zz in enumerate(ZK[:5]):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,zz+.62,y=.10,sit=True,contact=0,eyes='open',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,size=SIZE.get(w,1.),blink=0)
    dim(c,.80,3.2); q=_svg('shiti%d'%nm,1120,1060,shiti(nm)); P=np.float32([[455,40],[1465,40],[1570,1100],[350,1100]]); P=(P-[960,300])*z+[960,300+dy]; q=cv2.warpPerspective(q,cv2.getPerspectiveTransform(np.float32([[0,0],[1120,0],[1120,1060],[0,1060]]),np.float32(P)),(1920,1080),flags=cv2.INTER_AREA)
    c.post(lambda V:ov(V,q,0,0)); c.post(lambda V:ov(V,_svg('shl',500,1100,shoub(0,False)),-10-90*(z-1),700+dy*.25)); c.post(lambda V:ov(V,_svg('shr2',620,1500,'<g transform="translate(70 180)">'+shoub(1,True)+'</g>'),px,py))
@tk(12,0,13,0,'KJB',KJB,[(12,0,R_(-.75,3.35,-.35,-.2,2.35,2.6,1080),4)])
def _(c):
    u=c.at(12); n=min(3,max(0,int((u-.35)/.30)+1)) if u>.35 else 0; w=.35<u<1.25; k=(u-.35)/.30; x=820+116*min(3,max(0,k)); q=es((u-1.25)/.35)
    pov(c,n,0,1.,(x-205)*(1-q)+1350*q,(-0+30*math.sin(u*46))*w*(1-q)+(470*q)+(-6)*(1-q)); kai(c,cl(u/.45))
@tk(13,0,14,0,'KJB',KJB,[(13,0,R_(-.75,3.35,-.35,-.2,2.35,2.6,1080),4)])
def _(c):
    u=c.at(13); st=[(0,0),(1.25,-300),(2.45,-640),(9,-640)]; e=es(u/.5); y=0
    for t0,d in ((1.25,-240),(2.50,-290)): y+=d*es((u-t0)/.38)
    pov(c,3,y-70*e,1+.32*e,1350+130*e,470+120*e+3*math.sin(u*30)*(u>2.9))
# 14 这谁会啊：人不变，背景往后退
@tk(14,0,15,0,'KSR',KSL,[(14,0,R_(.75,2.85,4.4,.95,2.85,8,1400),6)])
def _(c):
    u=c.at(14); xz(c,u,look=(0,2)); dim(c,.86,5); zm(c,1+1.1*(1-es(u/.8)),1000,470); speed(c,.55); tucao(c,'ni',T(14)-.02,x=1000,y=470,r=335,kind='hou',tilt=-3,left=False,rig=dict(sR=-1.9,eR=-.1,sL=1.3,eL=1.2),say=lambda q:[1.,.7,.9,.55][int(c.T*10)%4] if q<2. else .4)
    q=_svg('shiti3',1120,1060,shiti(3)); j=7*math.sin(u*37); a=cv2.warpPerspective(q,cv2.getPerspectiveTransform(np.float32([[0,0],[1120,0],[1120,1060],[0,1060]]),np.float32([[70+j,560],[560+j,470],[660-j,1010],[150-j,1100]])),(1920,1080),flags=cv2.INTER_AREA); u>.12 and c.post(lambda V:ov(V,a,0,0)); jolt(c,T(14)+.14,12)
# 15 先写自己的名字
@fei(15,'KSR',KSL,[(0,2.2,2.60,4.5,2.42,2.42,7.4,1500),(2.8,1.75,2.72,3.5,2.0,2.52,7.6,1420)],6,mo=0)
def _(c): u=c.at(15); ni_(c,u,look=(5,1)); xz(c,u,.2<u<2.55,look=(-6,0) if .15<u<2.6 else (4,1))
# 16 俯冲过所有人后脑勺
def kca2():
    b=film_kc.kca(); T_=2.46; cy=T_+.10+.30
    box(b,-1.22,-.34,cy-.26,cy+.26,27.20,27.27,50,'#2a2e36',.03); box(b,-1.0,-.56,cy-.16,cy+.14,27.14,27.20,50,'#363c46',.02); box(b,-.82,-.74,T_,cy-.2,27.2,27.26,50,'#8a949c',.01); return b
KC2=dict(setsyr.PKN); reg('KC2',kca2,'KC2L',KE2,KC2,real.DAYL,.66)
@fei(16,'KC2',KC2,[(0,-1.0,5.3,-5.6,.1,2.4,12,1080),(.35,-.9,5.1,-4.4,.1,2.35,12,1080),(1.95,.0,2.75,20.8,.0,2.66,28.6,1260),(2.6,.0,2.70,21.4,.0,2.68,28.6,1300)],9,mo=.45)
def _(c):
    u=c.at(16)
    for j,z in enumerate(ZA):
        for i,x in enumerate(XS):
            if z-.62<c.cam[2]+.5: continue
            w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z-.62,y=.10,sit=True,rear=True,contact=0,armR=-.5,armL=.5,tilt=.03*math.sin(u*1.4+i*2+j),size=SIZE.get(w,1.),blink=0)
    c.M('ni',.30,28.25,y=1.5,eyes=ey(u,'open',2.1),mouth='flat',look=(0,1),armR=-.6,armL=.6,size=1.05,snap=1,blink=0)
# 17 钟响，一起闭眼，画面也合上
@tk(17,0,17,1,'KJB',KJB,[(17,0,R_(.42,4.02,.62,.42,1.30,8,1010),9)])
def _(c):
    u=c.at(17); quanchang(c,shut=lambda i,j:u>.45+.045*j+.02*abs(i-2.5)); k=max(0,1-abs((u-1.36)/.40))**.8
    if k>0:
        def lid(V): yy,xx=np.mgrid[0:270,0:480].astype(F32); e=(1-((xx-240)/250)**2)*150*(1-k)+2; m=np.clip((abs(yy-135)-e)/5,0,1); V.out[:]=(V.out*(1-cv2.resize(m,(1920,1080)))[...,None]).astype(np.uint8)
        c.post(lid)
if __name__=='__main__': run_(sys.modules[__name__])
