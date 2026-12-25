# -*- coding: utf-8 -*-
"""《第一次御剑，为什么会掉下来》样片。时间跑 yjt.py。人物说话时张嘴"""
import sys
from leng import *
import kit
from chuanyue import *
kit.SH[:]=[]
from xiuli import *
import xiuli
from film_kt import _jian
from riyue import _soft
from cj1 import wu
from yjt import T0,DUR,I,L
kit.SH[:]=[]
sm_=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1.,max(0.,(t-a)/(b-a))))
def J_(n,st,li,ks,fade=0.,every=.16): i=I[n]; return tk(i,0,i,1,st,li,[(i,u,cam,f) for u,cam,f in ks],fade=fade,every=every)
def sp(c,who): return any(a<=c.T<b and w==who for a,b,w in SAY) # 这会儿是不是他在说
SAY=[(T0[n]+a,T0[n]+b,w) for n,_,C in L for a,b,w,s in C]
def XD(c,x,z,**o): c.M('xd',x,z,**dict(dict(eyes='open',mouth='talk' if sp(c,'弟') else 'flat'),**o))
def SJ(c,x,z,**o): c.M('sj',x,z,**dict(dict(eyes='half',mouth='talk' if sp(c,'姐') else 'flat'),**o))
def jian(c,x,y,z,rot=0.,w=1.7,glow=0.): # 飞剑，剑尖朝右
    h=w*120/920
    if glow>.01: c.w.bill(_soft('jgl2',512,160,'<defs><radialGradient id="g"><stop offset="0" stop-color="#bff4ff" stop-opacity=".95"/><stop offset=".45" stop-color="#7fe0ff" stop-opacity=".45"/><stop offset="1" stop-color="#7fe0ff" stop-opacity="0"/></radialGradient></defs><ellipse cx="256" cy="80" rx="256" ry="80" fill="url(#g)"/>'),x,z+.03,w*1.35,w*.42,c.cam,y=y-w*.21,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,w*.21),op=glow,key=.05)
    c.w.bill(_soft('jian',920,120,_jian()),x,z,w,h,c.cam,y=y-h/2,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,h/2),key=-.05,flip=True)
WU=[(-7,-.9,15,9,.7),(2,-1.1,16,11,.75),(9,-.9,15,9,.7)]
HX,HZ=.30,6.35 # 他飞起来的位置
def shan(c,x,y,z,s=1.): # 站上去时脚底的亮光
    c.F(lambda F,J:F.glow(*J(x,y,z)[0],J(x,y,z)[1]*.55*s,(190,240,255),.35))
# 1 踩上去，摆姿势
@J_('zhan','YJ',YJL,[(0,R_(-.35,1.05,1.55,.18,1.12,6.3,1120),5),(1,R_(-.20,1.02,2.15,.24,1.20,6.3,1230),4.6)])
def _(c):
    t=c.t; wu(c,WU); u=sm_(.25,.75,t); up=sm_(.8,1.7,t); y=.47+.17*up+.03*math.sin(t*3.2); hop=.42*math.sin(math.pi*min(1,max(0,(t-.25)/.5)))
    jian(c,HX,y-.02,HZ+.02,.02*math.sin(t*4),w=1.75,glow=.5*sm_(.7,1.2,t)); p=sm_(1.9,2.3,t)
    XD(c,HX-1.35*(1-u),HZ-.05,y=(y+.07)*u+hop,snap=1,contact=0 if u>.1 else 1,eyes='open' if t<1.9 else 'closed' if t>2.5 else 'half',mouth='flat' if t<1.0 else 'smile',look=(4,2) if t<.7 else (2,-3),tilt=-.10*p,lean=-.03*p,armR=-.3-1.25*p,eR=-.1,armL=.35+.35*p,eL=-1.6*p,fR='palm' if p>.5 else 'open')
# 2 他脑子里：云上面飞
@J_('meng','YS',YSL,[(0,R_(-.3,2.2,1.6,.05,2.25,6.2,1250),4.6),(1,R_(-.15,2.15,1.95,.05,2.28,6.2,1290),4.3)],every=.10)
def _(c):
    t=c.t; X=-.15+.35*math.sin(t*1.1); Y=1.62+.16*math.sin(t*2.1); wu(c,[(-6+ -2.2*t+q*4.5,.2+.3*(q%2),9+3*(q%3),7,.85) for q in range(5)])
    c.F(lambda F,J:[F.rib([J(X-.75-l*u,Y+dy,6.3)[0] for u in np.linspace(0,1,14)],5,(255,255,255),.55,True,ta=.2,tb=.7) for i,(dy,l) in enumerate(((.15,1.7),(.55,1.2),(.95,1.6),(1.35,1.1))) for l in (l*(.8+.3*math.sin(t*9+i*2)),)])
    jian(c,X,Y-.02,6.25,.05*math.sin(t*2.1),w=1.8,glow=.8); c.M('xd',X,6.2,y=Y+.07,snap=1,contact=0,nosh=1,eyes='happy',mouth='grin',lean=.12,tilt=-.05,armR=-1.5,eR=-.1,armL=.9,eL=-.3)
    c.post(xiang)
def xiang(V): # 想象的画面：四边化成白云一样的软边
    if _x[0] is None:
        yy,xx=np.mgrid[0:270,0:480].astype(np.float32); d=np.maximum(np.abs(xx-240)/240,np.abs(yy-135)/135); w=.05*np.sin(np.arctan2(yy-135,xx-240)*11)+.03*np.sin(np.arctan2(yy-135,xx-240)*23+1); _x[0]=cv2.resize(cv2.GaussianBlur(np.clip((d+w-.80)/.17,0,1),(0,0),3),(1920,1080))[...,None]
    V.out[:]=(V.out*(1-_x[0])+np.array([255,252,248],np.float32)*_x[0]).astype(np.uint8)
_x=[None]
# 3 剑走了，人没走
@J_('zou','YJ',YJL,[(0,R_(-.75,1.12,1.45,-.42,1.12,6.4,1150),5),(1,R_(-.70,1.08,1.6,-.42,1.02,6.4,1170),5)])
def _(c):
    t=c.t; wu(c,WU); G=1.05; v=t-G; y=.64+.03*math.sin(t*3.2)*(v<0)
    SJ(c,-1.55,6.45,armR=-.3-1.5*sm_(.25,.5,t)+1.2*sm_(1.3,1.7,t),eR=-.1,fR='palm',look=(5,0) if t<2.2 else (5,3),eyes='half')
    s=max(0,v); jian(c,HX+9.5*s*s*1.6+1.0*s if v>0 else HX,y-.02+.9*s,HZ+.02 if v<=0 else HZ-.35,.10*min(1,s*6),w=1.75,glow=.6)
    if v>0 and v<.5: c.F(lambda F,J:F.rib([J(HX+u*7*min(1,v*3.2),y+.05+.3*u*v,HZ)[0] for u in np.linspace(0,1,16)],26,(235,250,255),.7*(1-v/.5),True,ta=.1,tb=.5))
    f=max(0,v-1.05); yy=y+.07-6.5*f*f; g=.31; hit=1.05+math.sqrt((y+.07-g)/6.5); land=v>hit
    if not land: XD(c,HX,HZ,y=yy,snap=1,contact=0,eyes='closed' if v<.35 else 'wide',look=(0,0) if v<.6 else (0,6) if v<.95 else (0,0),mouth='smile' if v<.35 else 'flat' if v<.95 else 'o',armR=-1.55 if f<=0 else -2.5,eR=-.1,armL=.7 if f<=0 else 2.5,eL=-1.6 if f<=0 else 0,fR='palm')
    else: k=v-hit; b=.10*math.exp(-k*6)*abs(math.sin(k*14)); XD(c,HX,HZ+.05,y=g-.13+b,sit=True,contact=0,eyes='strain' if k<.35 else 'wide',mouth='flat',armR=.5,eR=-.2,armL=-.5,eL=-.2,snap=1,tilt=.06)
    jolt(c,c.T-c.t+G+hit,7)
    if land and v-hit<.9: k=v-hit; c.F(lambda F,J:[F.dot(*J(HX+(q%7-3)*.28*(1+k),.42+.7*k*(1+.25*(q%3))-1.6*k*k,HZ-.3)[0],J(0,0,HZ)[1]*(.018+.008*(q%3)),(90,190,232),max(0,.9-k),False) for q in range(21)])
# 4 师姐问
@J_('wen','YJ',YJL,[(0,R_(-.42,1.08,2.05,-.50,.84,6.4,1290),4.5),(1,R_(-.40,1.05,2.35,-.48,.83,6.4,1340),4.2)])
def _(c):
    t=c.t; wu(c,WU); a=sm_(.1,.4,t)
    SJ(c,-1.45,6.35,armR=-.35-.95*a+.06*math.sin(t*8)*(sp(c,'姐')),eR=-.35,fR='palm',look=(5,4),tilt=.04)
    XD(c,HX,HZ+.05,y=.18,sit=True,contact=0,flip=True,look=(4,-4) if t<2.7 else (4,-3),eyes='wide' if t<2.4 else 'open',armR=.35 if t<2.7 else -.75,eR=-.2 if t<2.7 else -1.1,armL=-.35 if t<2.7 else .75,eL=-.2 if t<2.7 else 1.1,fR='palm',fL='palm',tilt=-.05,snap=0)
# 5 钻进肚子
@J_('zuan','YJ',YJL,[(0,R_(.10,.95,2.4,.30,.86,6.4,1350),4.5),(.45,R_(.18,.86,3.2,.30,.74,6.4,1500),3.6),(1,R_(.29,.62,5.45,.30,.60,6.4,1900),1.4)],every=.08)
def _(c):
    t=c.t; d=DUR['zuan']; XD(c,HX,HZ+.05,y=.18,sit=True,contact=0,eyes='open' if t<1.1 else 'wide',look=(0,6),mouth='flat',armR=.30,armL=-.30,eR=-.2,eL=-.2,snap=1,tilt=0,rot=0)
    a=sm_(.9,d-.1,t); c.F(lambda F,J:F.glow(*J(HX,.60,HZ-.1)[0],J(HX,.6,HZ)[1]*(.35+.5*a),(150,235,255),.55*a)); flash(c,sm_(d-.32,d-.02,t),(214,238,255))
# ---- 肚子里的一群灵力 ----
PZ=[(-1.05,5.75,.30,0,.10),(-.32,5.55,.34,1,-.12),(.46,5.60,.31,2,.10),(1.18,5.85,.29,0,-.10),(-1.35,6.55,.28,2,.05),(-.66,6.45,.32,0,0.),(.08,6.50,.36,2,.08),(.86,6.55,.31,1,-.06),(1.52,6.7,.27,0,.1),(-.2,7.3,.29,1,0),(.6,7.35,.28,0,.05),(-1.0,7.3,.27,2,0)]
GY=.21
def dui_(c,t,k,amp=0.,wake=None):
    for i,(x,z,r,h,rt) in enumerate(PZ):
        w=0. if wake is None else sm_(wake+.03*i,wake+.12+.03*i,t); br=1+.045*math.sin(t*2.4+i*1.3); j=0.
        if w>0: q=max(0,t-wake-.03*i); j=.38*abs(math.sin(q*7.5))*math.exp(-q*1.2)
        ling(c,x,GY+r*(.80 if w<.5 else .98)+j,z,r,'shui' if w<.5 else k,h,rot=rt*2.2*(1-w)+amp*math.sin(t*50+i),sq=(.90*br if w<.5 else 1.+.10*math.sin(max(0,t-(wake or 0))*15)*math.exp(-max(0,t-(wake or 0))*2)),glow=.42,sh=GY)
# 6 都在睡觉
@J_('shui','NEI',xiuli._LN,[(0,R_(-.25,1.95,.75,0,.95,6.6,1120),5.8),(1,R_(.10,1.62,1.45,.0,.84,6.4,1240),5.2)])
def _(c):
    t=c.t; dui_(c,t,'kai'); flash(c,1-sm_(0,.35,t),(214,238,255))
    for i,(x,z) in enumerate(((-.32,5.55),(1.18,5.85),(-1.35,6.5))):
        for j in range(3):
            q=((t*.42+i*.31+j/3)%1); s=.13+.19*q; c.w.bill(_soft('zz',128,128,T2(64,104,120,'Z','#ffffff',ex='stroke="#3f9c98" stroke-width="18" paint-order="stroke" stroke-linejoin="round"')),x+.25+.30*q+.05*math.sin(q*7),z-.1,s,s,c.cam,y=GY+.55+.85*q,fl=36,L=(1.,0),out=c.out,op=math.sin(math.pi*q),key=-.3)
# 7 叫醒
@J_('xing','NEI',xiuli._LN,[(0,R_(0,1.45,1.55,.0,.80,6.4,1240),5),(1,R_(0,1.40,1.85,.0,.80,6.4,1270),4.8)])
def _(c):
    t=c.t; dui_(c,t,'jing' if t<1.75 else 'pao',wake=.55); jolt(c,c.T-c.t+.5,13)
# 8 顺着腿往下跑
@J_('pao','TUI',xiuli._LT,[(0,R_(.75,1.25,4.2,.95,.72,9.5,1000),4.6),(1,R_(.10,1.15,.6,.40,.72,6.0,1000),4.6)],every=.10)
def _(c):
    t=c.t; D=DUR['pao']; cz=4.2-3.6*(t/D)
    for i in range(9):
        z=cz+3.0+[0,.35,.75,1.5,1.7,2.1,3.0,3.3,4.2][i]-.25*t; x=.9*math.sin(z*.16)+[-.05,-.78,.72,-.38,.42,-1.0,.05,.95,-.5][i]; r=[.34,.29,.30,.31,.28,.29,.33,.28,.3][i]; ph=t*9+i*1.9; ling(c,x,r+.05+.26*abs(math.sin(ph)),z,r,'pao',i%3,rot=.16*math.sin(ph),sq=1+.10*math.cos(2*ph),glow=.42,sh=.02)
# 9 脚底，抱住剑
FY=.92
BO=[(-.42,.074,0),(-.285,.080,1),(-.145,.076,2),(.0,.082,0),(.145,.077,1),(.285,.080,2),(.42,.073,0)]
LIFT=.095 # 小球垫在鞋底和剑中间
def jiaodi(c,t,k,dy=0.,op=1.,off=0.):
    for i,(x,r,h) in enumerate(BO): d=.05*i; a=sm_(d,d+.28,t) if off==0 else 1.; ling(c,HX+x,FY+.068+dy+(1-a)*.5+(.03*math.sin(t*26+i*2) if k=='jin' else 0)*.35+(off*(1.6+.2*i) if off else 0),HZ-.16,r,k,h,glow=.35,op=op*min(1,a*3),key=-.12,rot=(.05 if k=='jin' else 0)*math.sin(t*30+i))
JC=((-.02,1.02,3.55,.30,1.02,6.3,2300),(.05,1.02,3.75,.30,1.03,6.3,2400))
@J_('bao','YJ',YJL,[(0,R_(*JC[0]),2.8),(1,R_(*JC[1]),2.6)])
def _(c):
    t=c.t; jian(c,HX,FY-.02,HZ+.02,0,w=1.75,glow=.4+.4*sm_(.5,1.,t)); XD(c,HX,HZ,y=FY+.05+LIFT*sm_(.05,.45,t),snap=1,contact=0,nosh=1); jiaodi(c,t,'pao' if t<.75 else 'jin')
# 10 真飞起来了；别往下看
@J_('fei','YJ',YJL,[(0,R_(-.75,1.15,1.1,-.40,1.18,6.4,1100),5.5),(.45,R_(-.70,1.35,1.15,-.38,1.48,6.4,1100),5.5),(1,R_(-.65,1.38,1.3,-.36,1.50,6.4,1130),5.5)])
def _(c):
    t=c.t; wu(c,WU); u=sm_(.1,1.5,t); y=.62+.92*u+.05*math.sin(t*3); see=t>DUR['fei']-.85
    SJ(c,-1.60,6.45,look=(5,-6),eyes='open',armR=-.4-1.3*sm_(1.9,2.2,t),eR=-.2,fR='palm')
    jian(c,HX,y-.02,HZ+.02,.03*math.sin(t*3.4),w=1.75,glow=.8); XD(c,HX,HZ,y=y+.05+LIFT,snap=1,contact=0,eyes='happy' if t<1.9 else 'open' if not see else 'wide',look=(0,0) if t<1.9 else (-5,2) if not see else (0,7),mouth='talk' if sp(c,'弟') else 'smile' if t<2.4 else 'flat',armR=-1.45+.12*math.sin(t*7),armL=1.45-.12*math.sin(t*7+1),eR=-.1,eL=.1)
    for i,(x,r,h) in enumerate(BO): ling(c,HX+x,y+.066,HZ-.12,r,'jin',h,glow=.4,key=-.1)
# 11 它们也往下看，然后全跑了
@J_('pa','YJ',YJL,[(0,R_(*JC[0]),2.8),(1,R_(*JC[1]),2.6)])
def _(c):
    t=c.t; G=1.35; w=max(0,t-G); k='jin' if t<.25 else 'pa' if t<1.1 else 'jing'; dy=.02*math.sin(t*3)
    jian(c,HX,FY-.02+dy-.05*sm_(0,.3,w),HZ+.02,.05*math.sin(t*5)+.18*sm_(.1,.6,w),w=1.75,glow=.7*(1-sm_(0,.3,w))); XD(c,HX,HZ,y=FY+.05+LIFT+dy,snap=1,contact=0,nosh=1)
    for i,(x,r,h) in enumerate(BO):
        q=max(0,w-.05*((i*3)%7)); s=.012*math.sin(t*46+i*2)*(t>.6); u=min(1,q/.55); ling(c,HX+x*(1-.55*u)+s,FY+.068+dy+1.25*u*u+.10*math.sin(math.pi*min(1,u*1.6))*(u<.6),HZ-.16,r,k if u<=0 else 'jing',h,glow=.35*(1-u),key=-.12,rot=.2*u*(-1)**i)
# 12 停一下，掉
@J_('diao','YJ',YJL,[(0,R_(-.70,1.40,1.1,-.36,1.44,6.4,1090),5.5),(1,R_(-.68,1.36,1.2,-.36,1.36,6.4,1095),5.5)])
def _(c):
    t=c.t; wu(c,WU); y=1.54; G=1.25; f=max(0,t-G); yy=y+.05+LIFT-7*f*f; hit=math.sqrt((y+.05+LIFT-.18)/7); land=f>hit
    SJ(c,-1.60,6.45,look=(5,-6) if t<G else (5,3) if f>hit else (5,0),eyes='open' if t<G+hit+.5 else 'closed',armR=-.3,eR=-.2,tilt=0 if f<hit+.5 else -.06)
    jian(c,HX+.10*sm_(0,1.,t),y-.06+.04*math.sin(t*3),HZ+.06,.20*sm_(0,.4,t)*(1-sm_(G+.4,G+.9,t))+(-.30)*sm_(G+hit+.3,G+hit+.7,t),w=1.75,glow=.3)
    if not land: XD(c,HX-.05,HZ,y=yy,snap=1,contact=0,eyes='wide',look=(0,7) if t<.55 else (0,0),mouth='flat' if t<G else 'o',armR=-1.45 if f<=0 else -2.6,armL=1.45 if f<=0 else 2.6,eR=0,eL=0)
    else: k=f-hit; b=.14*math.exp(-k*6)*abs(math.sin(k*14)); XD(c,HX-.05,HZ+.05,y=.18+b,sit=True,contact=0,eyes='strain' if k<.4 else 'half',mouth='flat',armR=.5,armL=-.5,eR=-.2,eL=-.2,snap=1,tilt=.10)
    jolt(c,c.T-c.t+G+hit,10)
    if land and f-hit<.9: k=f-hit; c.F(lambda F,J:[F.dot(*J(HX+(q%9-4)*.25*(1+k),.42+.95*k*(1+.25*(q%3))-1.8*k*k,HZ-.3)[0],J(0,0,HZ)[1]*(.018+.008*(q%3)),(90,190,232),max(0,.9-k),False) for q in range(27)])
if __name__=='__main__': run(sys.modules[__name__])
