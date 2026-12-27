# -*- coding: utf-8 -*-
"""查案片镜头的起手：现成的光、时间换算、常用小道具。场景在 mlsets.py，人物道具在 mlcast.py，小鸡排在 pai.py。每条片子自己的镜头写在 fenjing.py"""
from mlcast import *
import mlcast
import guge as G,dongzuo as D;from dongzuo import 排,鸡_蹦,鸡_吓,鸡_指,鸡_探头,鸡_掏书,鸡_抖,鸡_摊手,鸡_瘫 # 新骨架和动作库：人物默认都用它，写法见 README「新动作」
REN=G.REN;qian=G.qian
def 人(who,x,z,r,a,b,**o):return G.Ren(who,x,z,r,a,b,**{**K.get(who,{}),**o}) # 谁、站哪、朝哪、从几秒到几秒
_t=mlcast._t
R_=look_at;DAYL=dict(DAY,fog=('#e8ecea',40,400,.3));INL=dict(CJL,lamps=(),fog=('#8a8a8a',90,900,.1));NGT=dict(NIGHT,fog=('#33455f',40,400,.4))
LI={}
def li(k):
    if k not in LI:
        b=dict(NGT if k in('YUE','YUEY','BNG','BAO') else INL if k in('DIA','SHL','MIS','MAP','MAR') else DAYL);LI[k]=b;real.NAME[id(b)]=k
    return LI[k]
D_=real.DAYL
real.REL.update(ZHE=((.60,.50,.54),(.22,.24,.32),(.24,.14,.24),None),KEN=((.58,.58,.60),(.24,.30,.36),(.12,.16,.20),None),XUE=((.34,.32,.52),(.08,.10,.40),(.10,.10,.46),None),XIY=((.54,.56,.66),(.16,.32,.50),(.10,.20,.34),None),MAP=((.46,.50,.56),(.20,.26,.32),(.10,.20,.34),(0,1.,6.6,(.06,.20,.34),2.2)),MAR=((.28,.26,.52),(.10,.12,.38),(.08,.08,.40),None),YUNL=D_,DAY=D_,BIL=D_,
 DIA=((.48,.54,.60),(.24,.34,.44),(.12,.20,.30),None),XUR=((.40,.36,.56),(.10,.14,.46),(.10,.10,.40),None),YUE=((.56,.58,.60),(.20,.28,.36),(.24,.20,.14),None),YUEY=((.56,.57,.58),(.24,.27,.32),(.24,.20,.14),None),BAO=((.52,.46,.44),(.22,.18,.18),(.26,.20,.22),None),BNG=((.62,.50,.38),(.36,.28,.16),(.40,.30,.14),(0,3.,9.,(.52,.40,.18),7.)),MIS=((.46,.50,.44),(.16,.26,.22),(.16,.24,.14),(0,.8,5.8,(.14,.34,.42),2.6)),SHL=((.62,.66,.68),(.33,.38,.40),(.24,.28,.26),None))
real.DIR.update(SHL=(-.3,.6,-.2),DIA=(-.3,.7,.4),MAP=(-.2,.8,.4),MAR=(0,.8,.3),MIS=(0,-.1,.8),BNG=(.1,.5,-.2),XUE=(-.4,.4,-.5))
one=(1,1,1);real.TINT.update(YUNL=one,DAY=one,BIL=one,BAO=(.34,.30,.30),XUR=(.40,.36,.62),YUEY=(.74,.74,.76),YUE=(.78,.80,.84),ZHE=(.6,.5,.55),KEN=(.8,.8,.82),XUE=(.3,.3,.6),XIY=(.8,.84,1),MAP=one,MAR=one,DIA=one,BNG=one,MIS=one,SHL=one)
kit.SH.clear()
def sh(a,f0,b,f1,st,lt,cams,**k):return tk(n_(a),f0,n_(b),f1,st,li(lt),[(n_(q[0]),q[1],q[2],q[3]) for q in cams],**k)
def on(c,k,f=0.,d=.3):return ease((c.T-t_(k,f))/d)
def in_(c,a,f0,b,f1,d=.25):return on(c,a,f0,d)*(1-on(c,b,f1,d))
def h_(c,a,f0,f1):return t_(a,f0)<=c.T<t_(a,f1)
def F_(k,f):return T(n_(k),f)
def seg(k):return T(n_(k),0),T(n_(k),1)
def go(c,a,b,x0,x1): # 匀匀地从 x0 走到 x1，返回 x 和在不在走
    u=min(1,max(0,(c.T-a)/(b-a)));return x0+(x1-x0)*u,0<u<1
def bob(c,p=0.,a=.06,w=2.1):return a*math.sin(c.T*w+p)
def chuan(c,x,y,z,a=1.,s=1.): # 御风的一团小云
    if isinstance(c,Dry):return
    real.cloud(c,x,y-.10,z+.06,1.7*s,int(abs(x)*3)%4,.85*a)
# ---------- 常用小道具 ----------
def ash(c,n=16,a=.7): # 炸过以后飘着的灰
    c.F(lambda F,J:[F.dot(*J(-6+12*((i*.618+c.T*.03)%1),4.2*((c.T*.07+i*.37)%1),4.5+(i%5))[0],J(0,1,5)[1]*.016,(120,120,130),a*(1-((c.T*.07+i*.37)%1)),False) for i in range(n)])
def STAND(c,x,z): # 书架台
    IM(c,'std',260,150,lambda g:g.add('<path d="M20 10H240V34H20Z" fill="#7a4a30"/><path d="M36 34H60L44 146H20ZM200 34H224L240 146H216Z" fill="#5d3826"/><path d="M50 80H210V94H50Z" fill="#6a412b"/>'),x,.33,z,1.25,1.,2.,key=.0)
def wind(F,J,t,z=8.,n=16,d=1,a=.6): # 掠过去的风
    for i in range(n):u=(t*.9+i*.618)%1;y=.6+4.2*((i*.377)%1);X=(7-14*u)*d;zz=z+(i%4);F.rib([J(X+q*d,y,zz)[0] for q in np.linspace(0,1.8,8)],J(X,y,zz)[1]*.03,(255,255,255),a*math.sin(math.pi*u),False,ta=.4,tb=.4)
def IMG_M(c,who,x,y,z,h,a): # 空中浮出来的一个小人像
    if isinstance(c,Dry) or a<=.01:return
    k='pm'+who
    if k not in _t:
        Rg=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=.1,eR=-.3,sL=.1,eL=-.3,iR=.0,iL=.0,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0);_t[k]=world.reg(k,soft.image(who,dict(K.get(who,{}),rig=Rg,eyes='open',mouth='flat'),8.,0,1.,0,((.4,.5,.6),(.62,.60,.60),(.24,.24,.26),(.3,.2,.2)),2.4))
    W=h*soft.CW/soft.CH*1.35;H_=h*1.35;c.w.bill(_t[k],x,z,W,H_,c.cam,y=y-H_/2,fl=36,L=(1,0),op=.93*a,key=-.1,out=c.out);c.F(lambda F,J:F.rib([J(x+.52*h*math.cos(v),y+.02+.58*h*math.sin(v),z)[0] for v in np.linspace(0,6.3,40)],J(x,y,z)[1]*.02,(255,230,190),.8*a,False,ta=.01,tb=.01))
def LAMP(c,x,y,z):IM(c,'deng',60,100,lambda g:g.add('<path d="M30 4V24" stroke="#5a4030" stroke-width="4"/><path d="M10 26H50L54 84H6Z" fill="#ffd988"/><path d="M10 26H50V32H10ZM6 78H54V86H6Z" fill="#8a5a2a"/><ellipse cx="30" cy="56" rx="11" ry="15" fill="#fffbe0"/>'),x,y,z,.24,1.,4.);c.F(lambda F,J:F.glow(*J(x,y,z)[0],J(x,y,z)[1]*.6,(70,170,255),.6))
def ovl(d,im,x,y):
    h,w=im.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(d.shape[1],x+w),min(d.shape[0],y+h)
    if X1<=X0 or Y1<=Y0:return
    q=im[Y0-y:Y1-y,X0-x:X1-x];al=q[...,3:].astype(np.float32)/255;d[Y0:Y1,X0:X1]=(d[Y0:Y1,X0:X1]*(1-al)+q[...,:3]).clip(0,255).astype(np.uint8)
