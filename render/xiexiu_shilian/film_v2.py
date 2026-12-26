# -*- coding: utf-8 -*-
"""《好感每天翻倍》第二版：对着他的录音走。世界不扭曲，夸张靠人多、动作大、镜头冲。
时间在 b_v2.json。V(句, 起, 止, 画法, 场景, 光, 机位, 换算) ：起止是这一句里的秒；换算把新时间对到老镜头写的时间"""
import json
import film_hz as HZM
HS=list(HZM.kit.SH)
import film_zl as ZLM
from hgcj3 import *
import zhen
from film_zl import *
from film_zl import _svg,_pp
import hgren,xinren,renwu
ZS=list(kit.SH); kit.SH[:]=[]
import film_hz as HZM,film_zl as ZLM
_no=lambda *a,**k:None
HZM.gun_=_no; ZLM.tian=_no
def guangzhu(c,a,b=0.): # 阵上的光；开阵那一下是一束往上冲的细光
    def f(F,J):
        for i in range(10 if a else 0): u=(c.T*.35+i*.37)%1; q=i*2.4+c.T*.2; F.dot(*J(1.05+1.7*math.cos(q),.55+1.9*u,8.9+1.7*S_(q))[0],J(1,1,8.9)[1]*.028*(1-u*.6),(215,255,190),.8*(1-u)*(.4+a),False)
        if b>.02:
            k=J(1.05,.5,8.9)[1]; r=np.random.RandomState(5)
            for i in range(34):
                q=i*2.4; d=1.95*math.sqrt((i+.5)/34); x,z=1.05+d*math.cos(q),8.9+d*S_(q); h=(3.+9.*r.random_sample())*min(1.,b*1.3); y0=.48+1.6*((c.T*2.6+i*.37)%1.)*(i%3==0); F.rib([J(x,y0+h*u,z)[0] for u in np.linspace(0,1,8)],k*(.05+.13*r.random_sample())*b,(235,255,205),.55*b,True,ta=.02,tb=.75)
            F.glow(*J(1.05,.7,8.9)[0],k*2.6,(200,245,150),.6*b); F.glow(*J(1.05,2.6,8.9)[0],k*2.4,(215,250,180),.38*b)
    c.F(f)
HZM.zgx=guangzhu
HZM.PW=('jiyin','man','tianm','lh3'); _lao0=HZM.lao; HZM.lao=lambda c,x,y,z,w,i,s=.5,**o:_lao0(c,x,y,z,{'lh1':'jiyin','xg':'man','lh2':'tianm'}.get(w,w),i,s,**o)
ST=[0]+[b['end'] for b in kit.BT]
DAY={0:(1,1),1:(1,1),2:(1,4,.35,.3),3:(4,4),4:(4,4),5:(4,8,.35,.22),6:(8,8),7:(8,11,.35,.3),8:(11,11),9:(11,11),10:(11,15,.3,.2),11:(15,15),12:(15,15),13:(15,16,.3,.4),14:(16,16),15:(16,18,.4,.4),16:(18,18),17:(18,18),18:(18,21,.35,.3),19:(21,21),20:(21,21),21:(21,25,.35,.22),22:(25,25),23:(25,25),24:(25,31,.3,.16),25:(31,31),26:(31,31),27:(31,32,.4,.4),28:(32,32),29:(32,32),30:(32,32),31:(32,32),32:(32,32),33:(32,33,.75,.3)}
SEG={}
def riqi(c,i): d=DAY[i]; t=c.T-ST[i]; k=d[0]+(int(min(d[1]-d[0],max(0,(t-d[2])/d[3]))) if d[1]>d[0] else 0); tian(c,str(k),fen(k))
def V(i,a,b,fn,st,li,cams,warp=None,fade=0.,sub=None):
    t0=ST[i]+a; t1=ST[i]+b if b else ST[i+1]; W_=list(zip(*warp)) if warp else None
    def g(c):
        c.lt=c.T-ST[i]
        if W_: c.t=float(np.interp(c.lt,W_[0],W_[1]))
        if sub:
            m0=c.M; n=[0]
            def m(w,x,z,**o):
                r=sub(w,n[0],o); n[0]+=1; return m0(r or w,x,z,**o)
            c.M=m
        fn(c); riqi(c,i)
    SEG.setdefault(i,[]).append([a,t1-ST[i],warp]); k=len(cams); kit.SH.append(dict(t0=t0,t1=t1,b=i,set=st,li=li,cams=[(t0+(t1-t0)*j/max(1,k-1),R_(*q[:7]),q[7]) for j,q in enumerate(cams)],A=R_(*cams[0][:7]),fn=g,hud=None,fade=fade,dof=.8,every=.32,jie=False))
def O_(i,a,b,h,warp,cams=None,**k): # 用第一版的动作
    s=HS[h if h<2 else h+1]; q=dict(s); 
    if cams is None: V(i,a,b,s['fn'],s['set'],s['li'],[(0,0,0,0,0,1,1,1)],warp,**k); kit.SH[-1]['cams']=[(kit.SH[-1]['t0']+(kit.SH[-1]['t1']-kit.SH[-1]['t0'])*j,c,f) for j,(_,c,f) in zip((0,1),s['cams'])]; kit.SH[-1]['A']=s['cams'][0][1]
    else: V(i,a,b,s['fn'],s['set'],s['li'],cams,warp,**k)
def Z_(i,a,b,h,cams,fn=None,**k): s=ZS[h]; V(i,a,b,fn or s['fn'],s['set'],s['li'],cams,**k)
def bob(c,p,a=.10,w=7.): return a*abs(S_(c.T*w+p))
def chongji(c,t0,z=.10): # 猛地推近一下
    u=c.t-t0
    if 0<=u<.45: k=1+z*math.exp(-u*9)*math.cos(u*22); c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,cv2.getRotationMatrix2D((960,540),0,max(1.,k)),(1920,1080),borderMode=cv2.BORDER_REFLECT)))
NM=('gl','sk1','jf','jf1','jf2','sk2')
# ================= 第一天 =================
OPEN=(('hl2',-1.15,6.7),('wan2',1.05,6.6),('xiang',-2.15,6.9),('lh',2.1,6.8),('mo',-3.15,7.1),('chan',3.1,7.0),('jiyin',-1.6,7.9),('man',.45,7.8),('tianm',1.65,7.9),('caih',-.55,7.7),('lfy',-2.7,8.1),('qiaoq',2.7,8.1),('leiw',-3.9,8.4),('ma',3.8,8.3),('zi',-4.4,7.4),('lihy',4.2,7.3))
def kai(c):
    t=c.t; r=np.random.RandomState(3)
    for j in range(5,-1,-1):
        for i in range(-7,8): x=i*.86+.43*(j%2)+r.uniform(-.1,.1); ren_(c,('pa%d'%((i*3+j*2)%7),'dz1','dz2','shusheng','diao','laotou')[(i*5+j)%6],x,0,9.2+.75*j,'k%d'%(i%2),flip=(i+j)%2==0,h=240,rig=dict(sR=-.5,eR=-.4,sL=.3,eL=-.4),eyes='open',mouth='flat')
    for i,(w,x,z) in enumerate(OPEN): A(c,w,x,z,flip=x>0,mouth='none' if w in('wan2','xiang','lh','mo','jiyin','man','leiw','lihy') else 'flat',look=(-4,0) if i%3 else (0,0),armR=-.3,eR=-.5,armL=.3,eL=-.4)
    k=sm_(.0,1.4,t); Z(c,-.05,5.3,look=(0,0) if t<3.6 else (-6,0) if t<4.4 else (6,0),mouth='smile' if t<3.6 else 'flat',armR=-.3-1.3*sm_(1.4,1.8,t)*(1-sm_(3.,3.4,t)),eR=-.4-.3*S_(t*9)*(1.6<t<3.),fR='palm' if 1.5<t<3.2 else 'open',armL=.25,eL=-.3)
    for i,(w,x,z) in enumerate(OPEN[:8]):
        q=3.75+.09*i; t>q and hao(c,x,2.02+.12*math.exp(-(t-q)*8),z,'1',1,46)
def lwk(): # 练武场去掉木桩和兵器架，好站人
    from changlfy import yuanshan as _y
    b=R3.SC['LW'](); b.L=[l for l in b.L if not(abs(l[1][0,3])<5.2 and 4<l[1][2,3]<10.4 and l[1][1,3]>.12 or abs(l[1][0,3])<5.2 and 5<l[1][2,3]<10.4 and abs(l[1][1,1])>.5 and abs(l[1][0,3])>1.0 and l[1][2,3]<9)]; return b
import setsyr,real,real3d as R3
from changjing import reg
LKL=dict(setsyr.PKN); reg('LWK',lwk,'LKL2',R3.LITS['LWL'],LKL,real.REL['LWL'],.64)
V(0,0,4.95,kai,'LWK',LKL,[(-.45,1.55,.3,0,1.45,7.,900,5.0),(.0,1.20,2.1,0,1.42,7.,1010,3.4)])
O_(0,4.95,None,0,[(4.95,3.15),(6.0,4.2),(7.2,5.4)],[(-.25,1.45,2.2,.45,1.25,6.6,1250,4.6),(-.1,1.42,2.8,.7,1.25,6.8,1330,4.2)])
W1=[(0,0),(3.3,1.6),(4.45,2.5),(5.0,3.4),(5.6,4.9)]
O_(1,0,5.0,1,W1,[(-.35,1.48,1.4,.25,1.15,6.6,1200,4.6),(-.05,1.42,2.7,.6,1.15,6.7,1400,3.9)]); s=HS[2]; V(1,5.0,None,s['fn'],s['set'],s['li'],[(-.05,1.42,2.7,.6,1.15,6.7,1400,3.9),(-.02,1.42,2.9,.65,1.15,6.7,1440,3.7)],[(5.0,1.6),(5.6,2.6)])
# ================= 第四天 =================
def d4(c):
    t=c.lt; k=sm_(2.2,2.7,t)*(1-sm_(4.0,4.6,t)); A(c,'ma',-2.75+.55*sm_(1.8,2.6,t),6.75,eyes='happy' if t>2.4 else 'open',mouth='none',armR=-.3-1.2*k,eR=-.4+.2*k,fR='palm',armL=.3,eL=-.5); HS[3]['fn'](c); t>2.6 and H(c,-2.2,6.75,4,1,42)
s=HS[3]; V(2,0,None,d4,s['set'],s['li'],[(-.35,1.55,.35,.0,1.22,6.3,1090,5.2),(-.25,1.45,1.35,.05,1.22,6.3,1180,4.9)],[(0,0),(5.44,5.5)],fade=.3)
O_(3,0,3.45,3,[(0,.35),(2.2,3.1),(3.45,4.42)])
def suo(c): ZS[0]['fn'](c); chongji(c,0.,.16); speed(c,.5*max(0,1-c.t/.7))
Z_(3,3.45,None,0,[(-.10,.72,3.05,.55,1.32,6.2,800,3.2),(-.05,.72,3.5,.6,1.36,6.2,880,3.)],suo)
O_(4,0,None,4,[(0,.1),(2.3,.45),(3.0,1.3),(4.1,4.1),(5.44,5.6)])
# ================= 第八天 =================
def d8(c): HS[6]['fn'](c); t=c.t; speed(c,.8*max(0,1-abs(t-3.0)/.5)); chongji(c,2.95,.12)
s=HS[6]; V(5,0,None,d8,s['set'],s['li'],[(.05,1.52,.15,.15,1.20,6.4,1060,5.4),(.10,1.20,1.55,.35,1.20,6.4,1100,4.7)],[(0,0),(3.3,1.95),(4.5,3.1),(5.6,4.4)],fade=.3)
O_(6,0,4.75,6,[(0,0),(1.7,1.4),(2.75,1.8),(3.5,3.0),(4.75,3.4)],[(.10,1.35,1.35,.20,1.12,6.2,1150,4.9),(.25,1.25,2.75,.60,1.15,6.1,1330,3.6)])
def zangwu(c): # 储物袋往你身上飞，把你埋住
    t=c.t; ZS[1]['fn'](c); r=np.random.RandomState(int(5))
    for i in range(12):
        u=((t*1.3+i*.29)%1.); x=1.6+r.uniform(-.8,.8); X=-1.15+r.uniform(-.9,.9); y=1.5+(r.uniform(.5,1.2)-1.5)*u+1.6*u*(1-u)*2; c.w.bill(tex(('t3','dai',i%4),lambda i=i:tu3('DAI3%d'%(i%4),0,.26,.72,.72,260)),x+(X-x)*u,6.45,.62,.62,c.cam,y=y,fl=36,L=(1.,0),out=c.out,rot=t*5+i,piv=(0,.3))
Z_(6,4.75,None,1,[(-.45,.86,1.75,-.05,1.22,6.2,840,4.4),(-.30,.72,2.55,-.05,1.24,6.2,900,3.8)],zangwu)
# ================= 第十一天 =================
def d11(c):
    t=c.lt
    for w,x,z,q in(('leiw',2.95,6.75,1.6),('lihy',3.85,7.1,1.9)): k=sm_(q,q+.7,t); A(c,w,x+2.6*(1-k),z,flip=True,eyes='happy',mouth='none',armR=-.3-1.1*sm_(2.6,3.1,t),eR=-.4,fR='palm',armL=.4,eL=.5); t>2.6 and w=='lihy' and H(c,x,z,11,2,38)
    HS[8]['fn'](c)
s=HS[8]; V(7,0,None,d11,s['set'],s['li'],[(-.45,1.50,.60,.0,1.32,7.4,1130,5.8),(-.10,1.46,1.35,.25,1.32,7.4,1200,5.6)],[(0,0),(1.6,.9),(4.2,3.4),(5.88,6.1)],fade=.3)
O_(8,0,2.3,8,[(0,.25),(1.1,1.15),(2.3,2.3)],[(-.55,1.45,1.95,.10,1.32,7.4,1370,5.),(-.50,1.43,2.5,.10,1.34,7.6,1440,5.)])
def laozu(c): # 摇着一大串钥匙
    t=c.t; b=.5+.5*S_(t*9)
    Z(c,-.04,8.45,y=.16,blink=9,eyes='wide',mouth='flat',look=(3,2),armR=-1.05+.12*S_(t*17),eR=-1.35,armL=1.05-.12*S_(t*17),eL=1.35,fR='fist',fL='fist')
    A(c,'lh',1.38,5.35,flip=True,eyes='happy',mouth='none',armR=-1.55-.35*b,eR=-.55,fR='fist',handR=n_(ZLM.yaochuan,'yaochuan'),armL=.6,eL=1.4,lean=-.05,tilt=-.06+.05*S_(t*4.5)); H(c,1.30,5.35,11,2,60,up=.10)
Z_(8,2.3,None,2,[(-.95,1.05,2.9,.10,1.50,7.6,900,4.),(-.70,.95,3.65,.12,1.52,7.6,1000,3.3)],laozu)
def banjia(c): # 整个家背在背上，弓着腰跑
    t=c.t; x=-1.9+1.05*t; j=.05*abs(S_(t*9.5)); l=1.35<t<2.05
    c.w.bill(tex(('t3','jia'),lambda:tu3('JIA3',0,1.03,1.5,2.2,620,(.55,.66,.88))),x-.71,6.05,1.62,1.62*2.2/1.5,c.cam,y=.62+j,fl=36,L=(1.,0),out=c.out,rot=.12+.05*S_(t*9.5+1),piv=(0,0))
    A(c,'hl2',x,5.7,eyes='wide',look=(-8,0) if l else (5,1),brow=.4,sweat=True,mouth='frown',armR=-2.2,eR=-1.1,fR='fist',armL=1.9,eL=1.3,fL='fist',lean=.26,hy=10)
    c.F(lambda F,J:[puff(F,J,x-.45-.5*i,5.6,((t*1.6+i*.25)%1.),-1,8,.9,3+i) for i in range(4)]); dutch(c,3,1.06)
Z_(9,0,None,3,[(-1.0,.72,1.2,-.85,1.55,6.0,800,4.8),(.55,.62,1.9,.55,1.55,6.0,830,4.2)],banjia,fade=.25)
# ================= 第十五天 =================
def zamen(c): # 外头砸门，锁直蹦，灰往下掉
    t=c.t; H_=(1.95,2.55,3.05); k=max([math.exp(-(t-h)*7)*(t>=h) for h in H_]); w=t>1.9
    Z(c,-.04,8.45,y=.16+.10*k,blink=9,eyes='wide' if w else 'half',mouth='flat' if w else 'frown',look=(3,2),armR=-1.05,eR=-1.35,armL=1.05,eL=1.35,fR='fist',fL='fist')
    A(c,'lh',1.45+.25*sm_(2.,2.4,t),5.6,flip=t<2.05,eyes='wide' if w else 'happy',mouth='none',armR=-.5-.9*w,eR=-.9,fR='palm' if w else 'fist',handR=None if w else n_(yaoshi,'yaoshi'),armL=.5+.9*w,eL=.9,fL='palm',hy=4+16*k,sweat=w)
    [jolt(c,c.T-c.t+h,16) for h in H_]
    def f(F,J):
        for h in H_:
            u=t-h
            if 0<u<.9:
                r=np.random.RandomState(int(h*10))
                for q in range(26): x,y,z=r.uniform(-2.2,2.2),r.uniform(2.2,3.4)-1.9*u*u*r.uniform(.8,1.6),r.uniform(5.6,7.8); F.dot(*J(x,y,z)[0],J(x,y,z)[1]*r.uniform(.012,.045),(140,165,180),1-u/.9,False)
    c.F(f)
Z_(10,0,3.4,2,[(-.65,1.15,2.3,.15,1.45,7.4,960,4.2),(-.40,1.10,2.75,.15,1.45,7.4,1000,4.)],zamen,fade=.3)
def chongjin(c): HS[11]['fn'](c); speed(c,.8*max(0,1-c.t/.6)); chongji(c,.02,.14)
s=HS[11]; V(10,3.4,None,chongjin,s['set'],s['li'],[(-.10,1.45,1.0,.0,1.30,7.4,1040,5.6),(.05,1.30,1.7,.05,1.25,7.2,1060,4.6)],[(3.4,0),(4.4,1.9),(5.88,4.0)])
O_(11,0,1.75,11,[(0,.3),(1.75,2.05)],[(0,1.75,-.4,0,1.35,6.8,980,5.8),(0,1.55,.5,0,1.25,6.6,1060,5.4)])
def bahe(c): # 七派拔河，望不到头
    t=c.t; r=np.random.RandomState(4); q=.16*S_(t*5.2); L=1.25+.85*sm_(.0,1.2,t)
    for j in range(8,1,-1):
        for i in range(-9,10): x=i*(.74+.05*j)+.3*(j%2)+r.uniform(-.1,.1); w='pa%d'%((i*3+j*2)%7); ren_(c,w,x,bob(c,i*1.7+j,.12,8),7.3+.72*j,'jian',flip=x>0,h=260,rig=dict(sR=-2.7,eR=-.1,sL=.5,eL=-.4),fR='fist',handR=jian_(4,62),eyes='open',mouth='frown',brow=-.8,lit=.96)
    Z(c,q,5.45,walk=False,eyes='strain',mouth='frown',armR=-1.52,eR=0,armL=1.52,eL=0,stR=L,stL=L,sweat=True,tilt=.12*S_(t*5.2),hy=-2)
    for s_,W in((-1,('wan2','pa1','pa4')),(1,('qiaoq','xiang','pa0'))):
        for i,w in enumerate(W): x=q+s_*(.70+.62*L+.86*i-.62); A(c,w,x+s_*.25,5.5+.16*i,walk=False,flip=s_>0,eyes='happy' if w=='xiang' else 'strain',mouth='none' if w in('wan2','xiang') else 'frown',armR=-1.55,eR=-.05,armL=-1.2,eL=-.2,fR='fist',lean=-.36+s_*q*.5-.06*S_(t*10+i),tilt=-.10,hy=12); i==0 and H(c,x+s_*.55,5.5,15,3,44,-.14)
    speed(c,.45); dutch(c,-4*math.cos(t*1.3),1.08)
Z_(11,1.75,None,4,[(0,.80,1.35,0,1.38,6.4,800,4.4),(0,.62,2.05,0,1.40,6.4,820,3.7)],bahe)
# ================= 万小山 =================
def deng(c): # 院门口那几个瞪着他的
    for i,(w,x,z) in enumerate((('pa2',2.35,9.4),('chan',3.1,9.6),('pa1',3.85,9.3),('lh2',-2.6,9.6),('pa3',-3.4,9.4))): A(c,w,x,z,flip=x>1.2,eyes='open',mouth='none' if w=='lh2' else 'frown',brow=-1.,look=(0,0),armR=-.9,eR=-1.5,armL=.9,eL=1.5,fR='fist',fL='fist')
def lai(c):
    t=c.t; u=sm_(1.3,3.3,t); zuo(c,'zj',-.98,False,mouth='frown' if t<1.8 else 'smile',eyes='half' if t<1.6 else 'open',look=(5,0) if t>1.6 else (0,5),armR=-.3,eR=-.8,armL=.3,eL=-.8)
    A(c,'ws',3.9-2.55*u,6.35,flip=True,eyes='happy',mouth='smile',armR=-.75,eR=-1.0,handR=n_(wan2_,'fan'),armL=.75,eL=1.0,handL=n_(wan2_,'fan'),tilt=.05*S_(t*4)*(u<1),lean=.03)
from film_hz import zuo
s=HS[13]; V(12,0,3.5,lai,s['set'],s['li'],[(-.05,1.50,1.10,.15,1.08,6.7,1180,5.),(.05,1.44,1.7,.20,1.08,6.7,1240,4.8)],fade=.4)
O_(12,3.5,None,12,[(3.5,2.7),(4.96,4.2)],[(-.05,1.42,2.2,.08,1.12,6.7,1330,4.6),(.0,1.40,2.6,.08,1.12,6.7,1370,4.3)])
def bubu(c): deng(c); HS[14]['fn'](c)
s=HS[14]; V(13,0,None,bubu,s['set'],s['li'],[(.05,1.45,1.35,.25,1.12,6.6,1200,4.8),(.45,1.40,2.25,.85,1.25,6.8,1300,4.4)],[(0,0),(1.9,2.2),(3.4,3.2),(5.72,5.4)],fade=.25)
O_(14,0,None,14,[(0,0),(1.7,1.9),(3.3,2.8),(5.0,3.7),(6.4,6.9)],fade=.2)
# ================= 第十八天 =================
def cg(w,n,o): # 头一个换成鬼灵门少主王蝉
    if w=='gl' and n==1: o.update(faceExtra=n_(hgren.lei(),'leich'),eyes='none',mouth='frown'); return 'chan'
s=HS[16]; O_(15,0,5.05,15,[(0,0),(2.5,1.6),(5.05,5.2)],[(.10,1.62,1.30,.12,1.05,6.2,1190,4.7),(-.05,1.50,2.05,-.15,1.08,6.2,1260,4.2)],fade=.4,sub=cg)
def ou(P,O,ink,G,E): # 照着你做的小傀儡，吊在十字架上
    G('translate(2 46)'); P('M-17 -4H19V2H-17Z','#8a5a2a'); P('M-2 -14H4V12H-2Z','#a8703a'); [P(f'M{a} 1L{b} {d}',None,'#e8dcc0',1.1) for a,b,d in((-15,-13,58),(1,1,30),(17,15,58))]
    P('M-9 50H11L15 74H-13Z','#e0622a'); P('M-9 58H12V62H-10Z','#1f5a56'); P('M-10 52L-17 62L-13 65L-7 58ZM12 52L19 62L15 65L9 58Z','#c8501e'); P('M-7 74H-1V84H-8ZM3 74H9V84H3Z','#33282a'); O(1,40,13,12.5,'#d8c8ac'); O(1,39.4,12.4,12,'#fffdf4'); P('M-12 38C-13 24 -4 24 1 25C9 23 15 28 13.6 38C9 32 -5 32 -12 38Z','#33262a'); O(-3,41,1.4,2.2,'#33282b'); O(6,41,1.4,2.2,'#33282b'); O(-7,45,2,1.3,'#f2a58f',op=.7); O(10,45,2,1.3,'#f2a58f',op=.7); E()
OU='<path d="M20 34H280V56H20Z" fill="#6b4220"/><path d="M20 34H280V42H20Z" fill="#b8854c"/><path d="M138 6H162V84H138Z" fill="#8a5a2a"/><path d="M40 50L70 330M260 50L230 330M150 80V170" stroke="#f0e6cc" stroke-width="4"/><path d="M102 300H198L222 430H78Z" fill="#d8582a"/><path d="M102 300H150V430H78Z" fill="#b84418"/><path d="M96 350H204L208 378H90Z" fill="#1f5a56"/><path d="M106 304L58 336L68 366L112 344ZM194 304L242 336L232 366L188 344Z" fill="#e0622a"/><circle cx="62" cy="352" r="15" fill="#fffdf4"/><circle cx="238" cy="352" r="15" fill="#fffdf4"/><path d="M104 430H138V500H98ZM162 430H196L202 500H162Z" fill="#3a2c30"/><circle cx="150" cy="222" r="86" fill="#e2d3b8"/><circle cx="144" cy="216" r="80" fill="#fffdf4"/><path d="M64 214C58 120 112 124 152 124C216 122 244 160 236 214C222 190 206 178 196 176L188 204C176 184 150 178 128 180L116 208C102 194 76 196 64 214Z" fill="#33262a"/><path d="M90 170Q112 142 152 140" stroke="#7a5a50" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="122" cy="236" rx="8" ry="13" fill="#33282b"/><ellipse cx="180" cy="236" rx="8" ry="13" fill="#33282b"/><path d="M138 268H164" stroke="#33282b" stroke-width="5" stroke-linecap="round"/><ellipse cx="96" cy="258" rx="13" ry="8" fill="#f2a58f" opacity=".8"/><ellipse cx="206" cy="258" rx="13" ry="8" fill="#f2a58f" opacity=".8"/>'
def kuilei(c):
    t=c.t; k=sm_(.1,.8,t); s_=S_(t*3.2); a=sm_(2.7,3.3,t)
    chuang(c,eyes='wide',mouth='frown',blink=9,look=(-6,-1),armR=-1.0,eR=-1.7,armL=1.0,eL=1.7,sweat=True,hy=20,lean=.05*k,tilt=.05)
    c.M('chan',-1.15+.12*a,4.95,eyes='none',mouth='frown',faceExtra=n_(hgren.lei(),'leich'),armR=-.4-1.30*k-.05*s_,eR=-.05,fR='fist',armL=.4+.9*a,eL=.5,lean=.12+.05*a,tilt=.06*s_,blink=9)
    k>.3 and c.w.bill(tex('kuilei',lambda:np.ascontiguousarray((np.array(_svg('kuilei',300,560,OU)).astype(np.float32)*[.72,.77,.80,1.]).astype(np.uint8)).copy()),-.40+.12*a,4.99,.46,.46*560/300,c.cam,y=.12+.5*(k-1)*.3+.05*s_,fl=36,L=(1.,0),out=c.out,rot=.10*S_(t*3.2-.6),piv=(0,.88))
    for i,(x,z) in enumerate(((-2.15,6.5),(-2.95,7.0),(-1.7,7.6))): c.M('gl',x,z,eyes='none',mouth='frown',armR=-.8-.2*S_(t*4+i),eR=-1.2,fR='fist',armL=.8,eL=1.2,lean=.10,tilt=.05*S_(t*5+i),blink=9)
    H(c,-1.10,4.95,18,3,42,.06)
from film_hz import chuang
Z_(15,5.05,None,5,[(-.45,1.50,1.05,-.35,1.12,6.1,1160,4.),(-.48,1.40,1.95,-.38,1.22,6.0,1260,3.2)],kuilei)
O_(16,0,3.4,16,[(0,0),(1.0,1.0),(2.3,2.6),(3.4,4.4)])
def simian(c): # 四面八方的刀一齐往中间逼
    t=c.t; k=sm_(.0,1.0,t); s_=.04*S_(t*14)
    chuang(c,eyes='wide',mouth='frown',blink=9,look=(5*S_(t*3.6),-2),armR=-1.0,eR=-1.7,armL=1.0,eL=1.7,sweat=True,hy=20+2*S_(t*20))
    for x,z,w,f in((-1.45,6.1,'chan',0),(-2.2,7.0,'gl',0),(-1.15,8.0,'sk1',0),(.15,8.25,'sk1',0),(1.5,8.0,'sk1',1),(1.95,6.1,'sk2',1),(2.75,7.0,'sk2',1)):
        c.M(w,x-(.35 if f else -.35)*(k-1)*-1,z,flip=bool(f),eyes='none',mouth='none' if w=='sk1' else 'frown',**(dict(faceExtra=n_(hgren.lei(),'leich')) if w=='chan' else {}),armR=-1.3-.85*k+s_*2,eR=-.15,fR='fist',handR=jian_(4) if w!='sk2' else dao_(4),armL=.4,eL=-.6,lean=.10+.08*k,blink=9)
    m=(1-k)*420; w=9*S_(t*13); ZLM.daojian(c,((800-m,590+w,128,.95,0),(1130+m,590-w,-128,.95,1),(815-m,330-m*.5-w,62,.80,1),(1120+m,330-m*.5+w,-62,.80,0))); H(c,-1.45,6.1,18,3,40,.10); H(c,1.95,6.1,18,3,40,.26); jolt(c,c.T-c.t+1.9,12); chongji(c,1.9,.10)
Z_(16,3.4,None,5,[(.10,2.25,1.75,.16,1.10,6.3,840,4.6),(.10,1.85,2.65,.16,1.14,6.3,920,3.9)],simian)
def qunou(c):
    t=c.t; h=lambda p:S_(t*8+p)
    for i,(w,x,z,f) in enumerate((('chan',-.35,7.55,0),('sk1',.75,7.6,1),('gl',-2.45,7.0,0),('sk2',-1.5,7.1,1))): c.M(w,x+.12*h(i),z,walk=False,flip=bool(f),eyes='none',mouth='none' if w=='sk1' else 'frown',**(dict(faceExtra=n_(hgren.lei(),'leich')) if w=='chan' else {}),armR=-1.8+.7*h(i*1.3),eR=-.2,fR='fist',handR=dao_(4) if w=='sk2' else jian_(4),armL=.6,eL=-.8,lean=.16*h(i),hy=5+5*abs(h(i)),blink=9)
    HS[18]['fn'](c); dutch(c,2.5*S_(t*2.2),1.05)
s=HS[18]; V(17,0,3.3,qunou,s['set'],s['li'],[(.05,1.55,1.25,.05,1.12,6.4,1080,4.9),(.0,1.40,2.05,.0,1.10,6.4,1130,4.3)],[(0,.2),(3.3,1.65)])
V(17,3.3,None,qunou,s['set'],s['li'],[(-.45,1.10,1.7,-.45,.95,6.2,1010,4.0),(-1.15,.85,2.2,-1.25,.85,6.0,1050,3.6)],[(3.3,1.7),(5.6,5.0)])
# ================= 第二十一天：乱星海上，几百号修士踩着剑追你 =================
def lxh():
    b=B(); b.put(M('sea',lambda:R3.plane(-900,900,-900,900),54),(0,-2.6,0)); yuanshan_(b,((-30,52,5.4,.75,-6),(26,46,4.6,.7,-6),(-58,96,9.,.8,-9),(52,88,7.4,.85,-9),(9,120,7.,.9,-9),(-14,150,9.,.7,-9),(95,150,12,.8,-9),(-120,170,14.,.7,-9),(-9,60,2.0,.6,-4),(15,68,2.4,.6,-4))); return b
from changlfy import yuanshan as yuanshan_,_ha
from changjing import reg
import setsyr,real,real3d as R3
from real3d import B,M
LXL=dict(setsyr.PKN); reg('LXH',lxh,'LXL',_ha(),LXL,real.DAYL,.64)
JF_='<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4fbff"/><stop offset=".5" stop-color="#b8d4e4"/><stop offset="1" stop-color="#5a7c94"/></linearGradient></defs><path d="M150 34H640L748 50L640 66H150Z" fill="url(#g)"/><path d="M150 50H748" stroke="#fff" stroke-width="3"/><path d="M128 14H152V86H128Z" fill="#c89a3c"/><path d="M128 14H138V86H128Z" fill="#ffe39a"/><path d="M40 38H128V62H40Z" fill="#7a3428"/><path d="M58 38V62M80 38V62M102 38V62" stroke="#d8a050" stroke-width="5"/><circle cx="34" cy="50" r="14" fill="#e0b04a"/>'
def feijian(c,x,y,z,w,rot=0.,flip=False): c.w.bill(tex(('fj',flip),lambda:(lambda im:im[:,::-1].copy() if flip else im)(np.ascontiguousarray(np.array(_svg('feijian',760,100,JF_)).astype(np.uint8)).copy())),x,z+.01,w,w*100/760,c.cam,y=y-w*.10,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,w*.06))
RF=('pa0','pa1','pa2','pa3','pa4','pa5','pa6','lh1','lh2','lh3','leiw','lihy','zi','chan','jiyin','tianm')
def zhui(c):
    t=c.t; r=np.random.RandomState(12); L=[]
    for i in range(170): z=9.5+30*r.random_sample()**1.3; L.append((z,r.uniform(-1,1)*(3.2+z*.52),-1.2+r.uniform(0,1)*(1.6+z*.20),RF[r.randint(16)],r.uniform(0,6),r.randint(2)))
    for z,x,y,w,p,q in sorted(L,reverse=True):
        zz=z-1.1*t*(z>12); yy=y+.12*S_(t*3+p); feijian(c,x,yy,zz,1.55,-.05*S_(t*2+p),x>0); ren_(c,w,x,yy,zz,'f%d'%q,flip=x>0,h=200 if z>16 else 280,rig=(dict(sR=-1.6,eR=-.1,sL=-1.3,eL=0,lean=.2),dict(sR=-2.5,eR=-.2,sL=2.4,eL=.2,lean=.16))[q],eyes='happy',mouth='none')
    y=.55+.14*S_(t*2.6); x=-.1+.30*S_(t*1.4); feijian(c,x,y,4.6,1.9,.06*S_(t*2.6+1))
    Z(c,x,4.6,y=y,contact=0,snap=1,walk=False,eyes='wide',mouth='frown',look=(-7,0) if (t%2.4)<1.3 else (3,2),sweat=True,armR=-1.35-.2*S_(t*8),eR=-.3,fR='palm',armL=1.35+.2*S_(t*8+1),eL=.3,fL='palm',lean=.14,tilt=.06*S_(t*5))
    speed(c,.55); dutch(c,4*S_(t*.9),1.08)
    for x_,z_ in((-2.6,9.5),(2.7,9.6)): hao(c,x_,2.6,z_,fen(21) if t>1.6 else fen(18),3,44)
V(18,0,3.85,zhui,'LXH',LXL,[(.55,1.55,-.2,.1,1.45,7.,820,4.6),(-.35,1.15,.9,.0,1.75,7.,840,3.8)],fade=.35)
O_(18,3.85,None,18,[(3.85,1.5),(5.1,3.5),(6.3,4.7),(8.0,6.9)],fade=.25)
O_(19,0,3.15,19,[(0,.4),(1.8,1.9),(3.15,3.6)])
def paidui(c): # 元婴老怪排队，绕了大殿好几圈，还往前挪
    t=c.t; N=46; P=[]
    for i in range(N): u=(i-t*.9)/N; a=-1.15+u*15.; q=3.1-.5*u; P.append((q*math.sin(a)+.25,1.55+4.6*u+.05*S_(t*3+i),10.4-q*math.cos(a),i))
    W=('jiyin','man','tianm','lh3','lh1','xg')
    for x,y,z,i in sorted(P,key=lambda p:-p[2]): i>0 and hun(c,W[i%6],x,y,z,.46,'q%d'%(i%6),x>0,.95,h=420,eyes=('open','happy')[i%2],mouth='none',rig=dict(sR=-.5,eR=-.4,sL=.3,eL=-.4))
    Z(c,-1.05,5.2,eyes='wide',mouth='frown',look=(5,-6),armR=-1.0-.8*sm_(.3,.8,t),eR=-1.2,armL=1.0+.8*sm_(.3,.8,t),eL=1.2,lean=-.16,sweat=True,hy=6)
Z_(19,3.15,None,6,[(-.60,.80,1.6,.10,2.0,8.0,740,4.6),(-.55,.60,2.35,.15,2.5,8.0,720,4.)],paidui)
def xiu(c): HS[21]['fn'](c); t=c.t; speed(c,.8*max(0,1-abs(t-2.95)/.4)); jolt(c,c.T-c.t+2.75,14); chongji(c,2.75,.12)
s=HS[21]; V(20,0,None,xiu,s['set'],s['li'],[(.0,1.50,1.6,.05,1.58,6.4,1180,4.6),(.05,1.45,2.5,.10,1.55,6.4,1300,3.8)],[(0,.3),(1.9,2.2),(3.1,2.7),(4.68,4.4)])
# ================= 第二十五天 =================
O_(21,0,2.85,21,[(0,1.0),(2.85,3.9)],fade=.35)
def renhai(c): # 满城的人漫过来
    t=c.t; r=np.random.RandomState(7)
    for i in range(-22,23): i%2 or ren_(c,RS7[i%12],i*.72,5.55+bob(c,i,.12,8),23.3,'ju%d'%(i%2),h=200,rig=dict(sR=-2.6,eR=-.2,sL=2.6,eL=.2),**HAPPY)
    G_=(dict(sR=-1.6,eR=-.1,sL=-1.3,eL=0,lean=.14),dict(sR=-2.6,eR=-.2,sL=2.5,eL=.2,lean=.08),dict(sR=-1.9,eR=-.5,sL=.6,eL=-.6,lean=.18)); adv=1.5*sm_(0,3.6,t)
    for j in range(19,-1,-1):
        z=7.4+j*.80-adv; W=int(5+j*1.5)
        for i in range(-W,W+1): x=i*(.66+.012*j)+.33*(j%2)+r.uniform(-.12,.12); q=r.randint(3); w=RS7[r.randint(12)]; ren_(c,w,x,bob(c,i*2.1+j,.12,9),z+r.uniform(-.2,.2),'p%d'%q,flip=x>0,rot=.04*S_(t*7+i),h=300 if j<4 else 220,rig=G_[q],**HAPPY)
    for w,x,z,f in(('mo',-1.55,6.7,0),('caih',1.4,6.6,1),('lfy',2.55,6.8,1),('tz',-2.7,6.9,0)): A(c,w,x,z-adv,flip=bool(f),walk=True,eyes='happy',mouth='none' if w in('mo','tz') else 'smile',armR=-1.55-.12*S_(t*8+x),eR=-.1,fR='palm',armL=-1.2,eL=-.1,fL='palm',lean=.12); w in('mo','caih') and H(c,x,z-adv,25,3,44)
    Z(c,-.05+.15*S_(t*3),4.35,eyes='wide',mouth='frown',look=(-6,0),sweat=True,armR=-1.4-.7*S_(t*11),eR=-1.2,fR='fist',armL=1.4-.7*S_(t*11),eL=1.3,fL='fist',lean=.20,walk=True,hy=4)
    c.F(lambda F,J:[puff(F,J,-.5-.3*i+(.9 if i%2 else 0),4.4+.2*i,((t*1.7+i*.25)%1.),-1,8,.9,5+i) for i in range(4)]); jolt(c,c.T-c.t+.0,8)
Z_(21,2.85,None,7,[(.35,1.15,.55,.0,1.85,7.,780,4.2),(.20,.70,1.25,.0,1.70,7.,760,3.4)],renhai)
def genzhe(c): # 后面黑压压跟着一大片
    t=c.t; k=HZM.bu(t); go=.75<t<2.8 or 4.45<t<6.4; z=7.4-1.25*k; r=np.random.RandomState(9)
    for j in range(11,-1,-1):
        for i in range(-9-j//2,10+j//2): x=i*.80+.4*(j%2)+r.uniform(-.1,.1); q=r.randint(2); ren_(c,RS7[r.randint(12)],x,bob(c,i+j,.09,9)*go,z+6.0+.75*j,'g%d'%q,flip=x>0,h=220,rig=(dict(sR=-1.4,eR=-.2,sL=.4,eL=-.4),dict(sR=-.5,eR=-.4,sL=.3,eL=-.4))[q],**HAPPY)
    HS[23]['fn'](c)
s=HS[23]; V(22,0,None,genzhe,s['set'],s['li'],[(.0,1.75,.10,.0,1.45,7.,1120,5.8),(.0,1.62,.45,.0,1.42,6.6,1140,5.6)],[(0,.1),(1.2,.6),(3.55,2.6),(5.44,4.1)])
O_(23,0,None,23,[(0,0),(1.5,1.0),(3.28,3.0)])
# ================= 第三十一天 =================
O_(24,0,None,24,[(0,.0),(2.2,.6),(4.9,3.2),(6.2,4.3),(7.6,6.4)],fade=.4)
O_(25,0,2.75,25,[(0,1.2),(1.3,2.5),(2.75,3.25)],[(0,.85,.5,0,2.55,7.,900,6.),(0,.75,1.2,0,2.75,7.,930,5.3)])
def leisan(c): # 雷像伞一样绕着你散开，一直在跳
    t=c.t; sd=int(c.T*12.5)
    storm(c,(),.30); Z(c,-.10,6.0,eyes='wide',mouth='frown',look=(0,-8),armR=-2.35+.08*S_(t*13),eR=-.25,fR='palm',armL=2.35-.08*S_(t*13),eL=.25,fL='palm',lean=-.06)
    def f(F,J):
        r=np.random.RandomState(12+sd//2)
        for b,(a,sp) in enumerate(((-1.35,4.8),(1.30,4.9),(-.85,4.2),(.80,4.0),(-1.9,5.2),(1.85,5.2),(-.35,3.2),(.30,3.0))):
            if r.random_sample()<.22: continue
            P=[]; sg=1 if a>0 else -1
            for q in np.linspace(0,1,14): P.append((-.1+a*1.9*(1-q)**1.5+a*.42*q+r.uniform(-.11,.11),7.6-(4.35+.10*abs(a))*q,6.2))
            for q in np.linspace(.06,1,18): P.append((-.1+a*.42+sg*sp*.72*q**.9,3.20-.20*abs(a)+.10*S_(q*3.14)-(2.6-.7*abs(a))*q*q+r.uniform(-.09,.09),6.2-.3*q))
            Q=[J(*p)[0] for p in P]; k=J(0,1,6.2)[1]; m=(.62 if b<2 else .42)*(1.-.25*(b>5))
            for w,col,al in((.46,(255,170,140),.30),(.21,(255,215,175),.62),(.085,(255,250,238),1.)): F.rib(Q,k*w*m,col,al,True,ta=.02,tb=.30)
            for i0 in(6,11,20,26):
                p=np.array(P[i0]); B_=[p]
                for _ in range(6): p=p+[sg*r.uniform(.05,.24),r.uniform(-.22,.08),0]; B_.append(p)
                F.rib([J(*q)[0] for q in B_],k*.034,(255,240,220),.9,True,ta=.05,tb=.6)
        F.glow(*J(-.1,3.2,6.2)[0],J(0,1,6.2)[1]*1.7,(255,215,175),.45)
    c.F(f); dutch(c,5-2*t,1.10); [jolt(c,c.T-c.t+h,13) for h in(.02,.75,1.4)]; flash(c,.35*max(0,1-t/.14)); flash(c,.25*max(0,1-abs(t-.8)/.10))
Z_(25,2.75,None,8,[(.35,.50,2.45,-.05,2.45,6.6,700,3.9),(.25,.38,3.0,-.05,2.55,6.6,690,3.6)],leisan)
O_(26,0,None,26,[(0,0),(1.7,1.4),(4.3,2.0),(6.6,5.2),(7.4,6.0)])
# ================= 第三十二天 =================
O_(27,0,None,27,[(0,0),(2.6,1.8),(5.3,4.0),(5.8,6.4),(7.0,8.8)],fade=.4)
O_(28,0,None,28,[(0,.2),(.9,1.0),(1.9,2.7),(2.9,3.2),(3.7,3.9),(4.56,5.6)])
def ling(c): # 你往他头顶上瞧：一个零
    t=c.t; zgx_(c,.2); A(c,'hl2',.95,5.95,flip=True,walk=False,eyes='half',look=(-1,0),armR=-.2,eR=-.3,armL=.2,eL=-.3); u=max(0,t-1.4); hao(c,.95,HD+.05+.25*math.exp(-u*7)*(t>1.4),5.95,'0',0,int(60+16*sm_(1.3,1.5,t))//2*2)
zgx_=guangzhu
s=HS[29]; V(29,0,2.4,ling,s['set'],s['li'],[(-.25,1.30,2.9,.80,1.20,5.95,1250,3.3),(-.05,1.45,3.35,.90,1.72,5.95,1250,2.9)])
O_(29,2.4,None,29,[(2.4,.6),(4.2,2.7),(5.8,5.2)])
O_(30,0,None,30,[(0,.2),(2.6,1.5),(3.5,2.5),(4.0,3.05),(4.56,4.5)])
O_(31,0,None,31,[(0,.6),(.8,1.7),(2.3,2.6),(3.2,4.2),(4.24,5.3)])
s=HS[33]; ST_=ST[32]
def sateng(c): HS[33]['fn'](c); speed(c,.6)
V(32,0,None,sateng,s['set'],s['li'],[(-.30,1.35,.9,.40,1.22,7.0,980,5.2),(-.10,1.30,1.35,.60,1.22,7.4,1000,5.4)],[(0,.2),(1.28,1.95)])
def zou(c): c.t<1.5 and HS[33]['fn'](c); c.t>=1.5 or None
V(33,0,.75,s['fn'],s['set'],s['li'],[(-.10,1.30,1.35,.60,1.22,7.4,1000,5.4),(-.08,1.30,1.45,.62,1.22,7.4,1000,5.4)],[(0,1.95),(.75,2.95)])
O_(33,.75,None,33,[(.75,.6),(2.6,2.4),(5.0,5.4)])
if sys.argv[1:2]==['shijian']: json.dump({'seg':SEG,'day':DAY},open('seg_v2.json','w'))
import leng
leng.TOTAL=kit.TOTAL=kit.SH[-1]['t1']
if __name__=='__main__': run(sys.modules[__name__])
