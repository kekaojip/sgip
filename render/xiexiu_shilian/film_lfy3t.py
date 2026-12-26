# -*- coding: utf-8 -*-
"""《厉飞雨》补剧情：比武、树下、签死契三张样图"""
import film_lfy2 as F0
from film_lfy2 import *
from leng import _svg
import xiuer,zhen0
from changlfy3 import *
kit.SH[:]=[]
def svb(c,key,svg,W,Hh,x,y,z,w,rot=0.): c.w.bill(tex(('svb',key),lambda:np.ascontiguousarray(np.array(_svg(key,W,Hh,svg)).astype(np.uint8)).copy()),x,z,w,w*Hh/W,c.cam,y=y,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,0))
JIAN='<path d="M150 20L560 34L590 40L560 46L150 60Z" fill="#8fa2ae"/><path d="M150 20L560 34L590 40H150Z" fill="#eef5f8"/><rect x="138" y="4" width="14" height="72" rx="5" fill="#d8a83a"/><rect x="30" y="28" width="110" height="24" rx="8" fill="#2c4a6a"/><circle cx="24" cy="40" r="14" fill="#d8a83a"/><path d="M14 44Q-4 70 12 84" stroke="#c5362c" stroke-width="7" fill="none"/>'
def bi(P,O,ink,G,E): G('translate(2 47) rotate(8) scale(.82)'); P('M-2.6 -26h5.2v36h-5.2Z','#8a5a34'); P('M-2.6 -26h1.8v36h-1.8Z','#c89a64'); P('M-3.6 10h7.2v4h-7.2Z','#d8a83a'); P('M-4 14C-5.6 20 -3 26 0 31C3 26 5.6 20 4 14Z','#1a1216'); E()
def yaoda(P,O,ink,G,E): G('translate(16 46) rotate(84) scale(1.75) translate(0 -46)'); yao(P,O,ink,G,E); E() # 举起来给人看的大药瓶
XI=dict(eyes='happy',mouth='smile')
@tk(0,0,0,1,'BW',BWL,[(0,0,R_(-.30,.86,2.05,.42,1.42,6.5,1020),4),(0,1,R_(-.30,.86,2.05,.42,1.42,6.5,1020),4)])
def _(c): # 一刀震飞对手的剑
    r=np.random.RandomState(3); K=('dz1','dz2','dz1')
    for i in range(13):
        x=-3.6+i*.64
        if abs(x+2.35)<.42: continue
        z=9.75-.10*(x-.2)**2*.5+(i%2)*.55; u=i%3; c.M(K[(i*2)%3],x,z,flip=x>.6,armR=-2.5 if u==0 else -1.9 if u==1 else -.3,eR=-.4,armL=2.4 if u==0 else .2,eL=.4 if u==0 else -.4,fR='fist',fL='fist' if u==0 else 'open',y=.10*(u==0),**XI)
    c.M('dz1',2.25,6.35,flip=True,eyes='wide',mouth='frown',armR=-2.2,eR=-.5,armL=1.5,eL=.5,fR='palm',fL='palm',lean=-.30,tilt=-.08,look=(-2,-6),blink=0)
    svb(c,'jian',JIAN,600,90,1.42,2.30,6.0,1.05,rot=.80)
    LF(c,-.42,6.05,blink=0,faceExtra=mei('nu'),look=(4,-1),mouth='smile',armR=-1.95,eR=-.12,armL=.95,eL=.5,fR='fist',handR=dao_(-6),lean=.20,hy=5)
    c.F(lambda F,J:(F.rib([J(.30+1.02*math.sin(a)*1.05,1.18-.98*math.cos(a),6.0)[0] for a in np.linspace(.35,2.75,26)],J(1,1,6)[1]*.16,(255,252,240),.85,True,ta=.75,tb=.12),F.glow(*J(1.18,1.62,6.1)[0],J(1,1,6)[1]*.20,(255,236,180),.5),[F.rib([J(1.18+.6*q*math.cos(a),1.62+.6*q*math.sin(a),6.1)[0] for q in(.10,.26,.26+.22*(i%3))],J(1,1,6)[1]*.022,(255,240,190),1.,True) for i,a in enumerate(np.linspace(0,6.2,11))]))
@tk(1,0,1,1,'SX',SXL,[(1,0,R_(.25,1.10,2.05,.42,1.24,7.2,1130),4),(1,1,R_(.25,1.10,2.05,.42,1.24,7.2,1130),4)])
def _(c): # 树下：他看着坡下的袖儿，韩立晃了晃药瓶
    c.M('xiu',2.62,10.95,flip=True,eyes='happy',mouth='smile',armR=-1.15,eR=-.5,armL=.2,eL=-.4,size=1.02)
    LF(c,-.36,5.30,y=.095,chair=True,blink=0,eyes='open',mouth='flat',faceExtra=mei('tong'),look=(-6,3),armR=-.35,eR=-.9,armL=.3,eL=-.7,lean=-.05,tilt=-.06)
    HL(c,-1.70,5.22,y=.095,chair=True,blink=0,eyes='open',look=(6,1),armR=-1.62,eR=-.55,handR=n_(yaoda,'yaoda'),armL=.3,eL=-.8,tilt=.04)
    c.F(lambda F,J:[F.rib([J(-1.06+s*.20+.04*s*math.cos(a),1.34+.12*math.sin(a),5.15)[0] for a in np.linspace(-1.0,1.0,8)],J(1,1,5.7)[1]*.020,(70,52,46),.85,False,ta=.3,tb=.3) for s in(-1,1)])
    def ye(F,J): # 银杏叶一片片打着旋落，人脸前面不落
        ren=[(J(a,b,z_)[0],J(a,b,z_)[1]*q) for a,b,z_,q in((-.36,1.15,5.3,.72),(-1.70,1.15,5.22,.72),(-1.0,1.45,5.2,.45),(2.62,1.05,10.95,.80))]
        for i in range(60):
            x,y,z=-3.6+(i*1.37)%7.4,.3+((i*.83)-c.t*.35)%3.1,6.3+(i*.61)%3.4; (X,Y),k=J(x,y,z)
            if any(math.hypot(X-p[0],Y-p[1])<r for p,r in ren): continue
            q=k*(.045+.012*(i%3)); a=i*1.9+c.t*1.3; w=.35+.65*abs(math.cos(i*2.3+c.t*2.)); R=lambda u,v:(X+q*(u*w*math.cos(a)-v*math.sin(a)),Y+q*(u*w*math.sin(a)+v*math.cos(a)))
            F.poly([R(0,1.1)]+[R(math.sin(e)*1.1,.1-math.cos(e)*(.82 if abs(e)<.1 else 1.)) for e in np.linspace(-1.15,1.15,9)],((52,190,244),(34,158,230),(90,212,250))[i%3],.97,False)
    c.F(ye)
@tk(2,0,2,1,'SQ2',SQ2L,[(2,0,R_(-.45,1.04,1.72,.02,1.28,6.8,1050),4),(2,1,R_(-.45,1.04,1.72,.02,1.28,6.8,1050),4)])
def _(c): # 签死契：他签完站到袖儿身前，韩立拿起了笔
    for i,(x,z) in enumerate(((-4.3,9.0),(-3.6,8.7),(-2.9,9.1),(-4.9,8.4),(-2.2,8.9))): c.M(('dz1','dz2')[i%2],x,z,eyes='open',mouth='frown',look=(5,0),brow=.4)
    for i,(x,z) in enumerate(((2.75,9.0),(3.45,8.6),(4.15,9.1),(4.85,8.5),(5.4,9.0))): c.M(('lang','lang2')[i%2],x,z,flip=True,eyes='half',mouth='smile' if i%2 else 'flat',armR=-.5,eR=-1.5,armL=.5,eL=1.4)
    c.M('jtl',3.10,7.55,flip=True,eyes='half',mouth='smile',armR=-.4,eR=-1.6,armL=.4,eL=1.6); c.M('jgs',2.42,7.05,flip=True,size=.66,eyes='half',mouth='smile',armR=-.4,eR=-1.6,armL=.4,eL=1.6)
    c.M('xiub',-2.62,6.55,eyes='open',mouth='frown',look=(5,-1),blink=0,armR=-.95,eR=-1.35,armL=.5,eL=-1.1,brow=.7)
    LF(c,-1.62,6.15,flip=True,blink=0,eyes='open',mouth='smile',faceExtra=mei('ping'),look=(3,1),armR=-.95,eR=-.55,fR='open',armL=.3,eL=-.4,tilt=.05)
    HL(c,-.50,6.30,blink=0,eyes='open',mouth='flat',look=(5,-2),armR=-1.75,eR=-.10,handR=n_(bi,'bi'),armL=.25,eL=-.5)
if __name__=='__main__': run(sys.modules[__name__])
