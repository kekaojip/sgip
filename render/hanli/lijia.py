# -*- coding: utf-8 -*-
"""第 1 段：韩立离家，10 秒。python3 lijia.py one 图.jpg 秒 | grid 图.jpg 起 止 隔 | seg 起帧 止帧 文件"""
import sys
from fanren import *
SEC=10.; CUT=4.4
shijian([CUT,SEC],[(.15,2.15,'韩立十岁那年，三叔来村里接他'),(2.3,4.3,'爹让他老实做人，娘让他吃饱睡好'),(4.7,7.0,'他咬着嘴唇，没让眼泪掉下来'),(7.2,9.8,'马车往青牛镇去，爹娘越来越远')])
# ================= 镜头一：门口告别 =================
@tk(0,0,0,1,'JA',MORN,[(0,0,R_(1.75,1.78,-2.1,1.80,1.38,5.8,1350),7.7),(0,.44,R_(-.05,1.38,1.75,-.05,1.0,5.6,1350),3.8),(0,1,R_(.75,1.40,1.55,.95,1.02,5.7,1350),4.1)])
def _(c):
    t=c.T; go=1.72; fix=t<1.35
    che(c,3.55,6.5,math.pi/2)
    # 哥姐在篱笆门口
    c.M('hjie',-2.35,7.25,size=.92,eyes='open' if t<2.6 else 'happy',mouth='flat' if t<2.6 else 'smile',armR=-.25-2.0*U_(t,2.6,.3)-.28*math.sin(t*11)*(t>2.9),eR=-.35,armL=-.2,look=(3,0)); c.M('hge',-3.15,7.45,size=.94,eyes='open',mouth='flat',armR=-.2,armL=-.2,look=(4,0))
    # 娘：系包袱 → 摸脸 → 手伸着
    a=-1.18+.13*math.sin(t*13)*fix if t<1.45 else -1.62 if t<go+.15 else -1.35; c.M('hniang',-.80+.10*U_(t,go,.6),5.72,eyes='open' if t<1.4 else 'open',mouth='smile' if t<go else 'frown',brow=.55,armR=a,eR=-.55 if t<go else -.12,armL=-1.02-.13*math.sin(t*13+1)*fix if t<1.45 else -.55,eL=-.75,lean=.20 if t<go else .20-.10*U_(t,go,.5),hy=7 if t<go else 2,look=(3,5) if t<go else (4,2),fR='palm' if t>1.4 else 'open')
    # 爹：手搭在肩上，嘱咐两句，点头
    pat=.10*max(0,math.sin((t-.2)*9))*(t<1.3); c.M('hdie',.66,6.10,flip=t<go+.35,eyes='open',mouth='flat',brow=.35,armR=-1.05-pat if t<go else -.25,eR=-.35,armL=-.75 if t<go else -.95,eL=-1.1,handL=yangan,tilt=.10*max(0,math.sin((t-.55)*7))*(.5<t<1.5),lean=.12 if t<go else .02,look=(4,5) if t<go else (4,3))
    # 小妹：拽着袖子，跟两步，站住
    X,Z,_,w_,_=way(c,(0,.40,-1.78,5.45),(0,.72,.05,5.25)); c.M('hmei',X,Z,size=MEI,walk=w_,run=w_,eyes='open' if t<2.0 else 'wide',mouth='frown',brow=.6,armR=-1.0+.12*math.sin(t*8)*(t<go) if t<3.4 else -2.3-.3*math.sin(t*12),eR=-.2,armL=-.3 if t<3.4 else 1.9,look=(4,-4))
    # 韩立：听着，点头 → 转身走 → 回头
    x,z,_,w_,_=way(c,(0,go/CUT,-.02,5.5),(0,.74,1.32,5.62)); back=t>3.42; c.M('hli',x,z,size=KID,walk=w_,flip=t<go or back,eyes='open' if t<3.5 else 'wide',mouth='smile' if t<1.3 else 'flat' if t<3.5 else 'frown',brow=0 if t<3.4 else .6,armR=-.35 if not w_ else -.2,eR=-.5,armL=-.7 if not w_ else -.2,eL=-1.2,tilt=.16*max(0,math.sin((t-.75)*8.5))*(.75<t<1.5),look=(3,-6) if t<go else (3,0) if not back else (3,-3))
    # 三叔：招手，扶车
    k=.5+.5*math.sin(t*7.5); c.M('sanshu',2.30,5.95,flip=True,size=1.,eyes='happy' if t<3.3 else 'open',mouth='grin' if t<3.3 else 'smile',armR=(-1.25-.75*k) if t<3.3 else -1.15,eR=-.25-.55*k if t<3.3 else -.2,fR='palm',armL=.35,eL=-.9,lean=.07,hy=3*k,tilt=.05*math.sin(t*3.7))
    for i,(kk,x_,z_) in enumerate((('ji1',-3.1,4.9),('ji2',-3.7,5.7),('ji1',3.0,4.6))): p=max(0,math.sin(t*4.2+i*2.1)); c.P(kk,x_+.10*math.sin(t*.8+i),z_,1.,rot=-.75*p**3,flip=i==1)
# ================= 镜头二：车走远 =================
ZC=lambda s:4.0+.42*s+.165*s*s
CZ=[(0,1.55),(.5,1.72),(1.45,2.42),(2.2,1.0),(3.1,-2.2),(4.2,-3.7),(5.6,-4.05)]; CY=[(0,1.36),(1.45,1.40),(3.1,1.70),(5.6,1.86)]; LY=[(0,1.30),(1.45,1.34),(3.1,1.22),(5.6,1.28)]
_cz,_cy,_ly=P2(*CZ),P2(*CY),P2(*LY); _S=np.linspace(0,5.6,29)
@tk(1,0,1,1,'LU',MORN,[(1,s/5.6,R_(.12*(1-s/5.6),float(_cy(s)),float(_cz(s)),.0,float(_ly(s)),float(ZC(s)),1350),max(1.6,float(ZC(s)-.75-_cz(s)) if s<2 else 4.6)) for s in _S],dof=.7,every=.16)
def _(c):
    s=c.T-CUT; z=ZC(s); P=che(c,0,z,0.,roll=z-4.,horse=False); j=.012*math.sin(c.T*11); X,_,Z=P(-.74,.02,0); wv=U_(s,3.0,.35); wipe=U_(s,1.15,.2)*(1-U_(s,1.95,.25))
    c.M('sanshu',*P(1.55,.03,0)[[0,2]],y=.30+j,sit=True,rear=True,faceExtra=maobei,front=None,armR=-.9,eR=-.7,armL=-.9,eL=-.7,L=(.92,.0))
    c.M('hli',X,Z,y=.60+j,sit=True,size=KID,eyes='open' if wipe<.5 else 'closed',mouth='none',faceExtra=yao if wipe<.5 else cayan,brow=0,armR=-.62-1.75*wipe-1.30*wv-.32*math.sin(s*10)*(wv>.9),eR=-.95-.75*wipe+.72*wv,armL=-.62,eL=-.95,tilt=.03*math.sin(s*2.2)+.07*wipe,hy=1.2*math.sin(c.T*11),lean=0.)
    # 爹娘背影：镜头从两人中间退出来
    c.M('hniang',1.12,.25,rear=True,faceExtra=niangbei,front=None,beltItems=weibei,armR=-.3-1.75*U_(s,2.5,.4)-.24*math.sin(s*7)*(s>2.9),eR=-.35,armL=-.5-1.4*U_(s,4.3,.4),eL=-.8-.9*U_(s,4.3,.4),tilt=.05*U_(s,4.3,.5)); c.M('hdie',-1.18,.35,rear=True,faceExtra=diebei,armR=-.2,armL=-.35,eL=-.7,handL=yangan,tilt=.02)
    x_,z_,_,w_,_=way(c,(1,1.7/5.6,.52,.9),(1,3.9/5.6,.86,5.1)); c.M('hmei',x_,z_,size=MEI,rear=True,walk=w_,run=w_,armR=-2.4-.3*math.sin(s*12),eR=-.2,armL=2.2+.3*math.sin(s*12+1),eL=.2)
    c.F(lambda F,J:[puff(F,J,s_*.74,z-.7-.55*u*2,u,s_,4,.42,k+(3 if s_>0 else 0)) for s_ in (-1,1) for k in range(3) for u in [((s*1.15+k/3)%1)] if s>.4 and u>.04])
if __name__=='__main__': chu(sys.argv,SEC)
