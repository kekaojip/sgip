# -*- coding: utf-8 -*-
"""好感片子，世界扭曲四张图：0 第15天 山弯腰  1 第25天 大地卷成筒  2 第31天 天睁眼摸头  3 第32天 世界缩成球"""
import niu
from niu import XWL,JUL,QUL,W15,W25,W32,shanjian,SHAN,RJ,RQ_,ZC,D0
import film_zl as FZ, setsyr, real, real3d as R3
R_SHOP=.5
from film_zl import *
from film_zl import _svg
kit.SH[:]=[]
def on(W,x,z,e=.05): # 平地上 (x,z) 掰弯以后在哪、往哪边歪
    p,q=W(np.array([[x,0,z],[x,1.,z]],float)); return p,math.atan2(q[0]-p[0],q[1]-p[1])
def rw(c,W,who,x,z,key='a',s=1.,**o):
    p,a=on(W,x,z); ren_(c,who,p[0],p[1],p[2],key,s,rot=a*ROT,**o); return p,a
ROT=1.
LJN=dict(setsyr.PKN); niu.reg('LJN',lambda:R3.SC['LJ'](),'LJNL',R3.LITS['LJL'],LJN,((.70,.71,.76),(.30,.40,.48),(.42,.34,.40),None),R_SHOP,(-.3,.65,.7))
LIAN='<path d="M40 52Q66 18 92 52M208 52Q234 18 260 52" stroke="#2c1512" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M122 84Q150 116 178 84" stroke="#2c1512" stroke-width="11" fill="none" stroke-linecap="round"/><ellipse cx="38" cy="92" rx="26" ry="16" fill="#ff7a70" opacity=".6"/><ellipse cx="262" cy="92" rx="26" ry="16" fill="#ff7a70" opacity=".6"/>'
def shanlian(c,i,q): # 山尖上的笑脸和好感
    p=shanjian(q,1.)[0]; v=np.array(c.cam[:3])-p; w=q[2]*.60; p=p+v/np.linalg.norm(v)*q[2]*1.9; svb(c,'lian',LIAN,300,140,p[0],p[1]-w*.42,p[2],w,rot=(.22 if q[0]<0 else -.22 if q[0]>0 else 0)); i in(2,3) or hao(c,p[0],p[1]+w*1.0,p[2],fen(15),3,(46,46,40,40,38,34,34)[i])
# ---------- 第15天：山一座座弯腰看你 ----------
@tk(0,0,0,1,'XSW',XWL,[(0,0,R_(*niu.CAM15),4.6)])
def _(c):
    r=np.random.RandomState(4)
    for j in range(8,1,-1):
        for i in range(-10,11):
            x=i*(.74+.05*j)+.3*(j%2)+r.uniform(-.1,.1); w='pa%d'%((i*3+j*2)%7); a=-.16*np.tanh(x/3); ren_(c,w,x,0,7.3+.72*j,'jian',flip=x>0,h=260,rot=a,rig=dict(sR=-2.7,eR=-.1,sL=.5,eL=-.4),fR='fist',handR=jian_(4,62),eyes='open',mouth='frown',brow=-.8,lit=.92)
    Z(c,0,5.0,walk=False,eyes='strain',mouth='frown',armR=-1.52,eR=0,armL=1.52,eL=0,stR=2.05,stL=2.05,sweat=True,tilt=.12,hy=-2)
    for s,W in((-1,('wan2','pa1','pa4')),(1,('qiaoq','xiang','pa0'))):
        for i,w in enumerate(W): A(c,w,s*(1.62+.86*i),5.05+.16*i,walk=False,flip=s>0,eyes='strain' if w!='xiang' else 'happy',mouth='none' if w in('wan2','xiang') else 'frown',armR=-1.55,eR=-.05,armL=-1.2,eL=-.2,fR='fist',lean=-.46,tilt=-.10,hy=14); i==0 and H(c,s*(1.95+.86*i),5.05+.16*i,15,3,44,-.14)
    for i,q in enumerate(SHAN): p,d,a=shanjian(q,1.); shanlian(c,i,q)
    dutch(c,-3,1.05); tian(c,'15','16384')
TAI='<defs><radialGradient id="g"><stop offset=".45" stop-color="#ffe08a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd070" stop-opacity="0"/></radialGradient><radialGradient id="s" cx=".36" cy=".30" r=".85"><stop offset="0" stop-color="#fffbe0"/><stop offset=".45" stop-color="#ffdc5a"/><stop offset="1" stop-color="#f08a24"/></radialGradient></defs><circle cx="450" cy="450" r="448" fill="url(#g)"/>'+''.join(f'<path transform="rotate({i*22.5} 450 450)" d="M424 214L450 {122+22*(i%2)}L476 214Z" fill="{("#ffb431","#ff962a")[i%2]}"/>' for i in range(16))+'<circle cx="450" cy="450" r="232" fill="url(#s)"/><path d="M352 452Q384 408 416 452M500 452Q532 408 564 452" stroke="#4a2414" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M408 520Q458 562 508 520" stroke="#4a2414" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="330" cy="506" rx="38" ry="24" fill="#ff7a4a" opacity=".6"/><ellipse cx="586" cy="506" rx="38" ry="24" fill="#ff7a4a" opacity=".6"/>'
# ---------- 第25天：大地卷起来，城倒挂在头顶 ----------
@tk(1,0,1,1,'JUAN',JUL,[(1,0,R_(.25,1.05,.35,0,3.6,8.,600),4.2)])
def _(c):
    r=np.random.RandomState(7); L=[]
    for j in range(16):
        z=6.4+j*.95
        for i in range(-34,35):
            x=i*.78+.39*(j%2)+r.uniform(-.14,.14)
            if abs(x)>RJ*2.95: continue
            if abs(x)>6.5 and r.random_sample()<.30+.02*abs(x)/2: continue
            L.append((z+r.uniform(-.25,.25),x,r.randint(3),r.randint(12)))
    for z,x,q,w in sorted(L,reverse=True): rw(c,W25,RS7[w],x,z,'p%d'%q,flip=x>0,h=300 if z<8 else 220,rig=(dict(sR=-1.6,eR=-.1,sL=-1.3,eL=0,lean=.14),dict(sR=-2.6,eR=-.2,sL=2.5,eL=.2,lean=.08),dict(sR=-1.9,eR=-.5,sL=.6,eL=-.6,lean=.18))[q],**HAPPY)
    svb(c,'tai',TAI,900,900,0,RJ-2.2,12.5,5.6)
    for w,x,z,f in(('mo',-1.55,4.9,0),('caih',1.5,4.9,1),('lfy',3.0,5.2,1),('jiyin',-3.1,5.3,0)): p,a=on(W25,x,z); ren_(c,w,p[0],p[1],p[2],'qian',rot=a*ROT,flip=bool(f),h=620,rig=dict(sR=-1.7,eR=-.1,sL=-1.35,eL=-.05,lean=.16),eyes='happy',mouth='none' if w in('mo','jiyin') else 'smile'); w in('mo','lfy') and hao(c,p[0]+.2*S_(a)-(.35 if w=='mo' else 0),2.16+p[1],p[2],'1677万',3,44)
    Z(c,-.05,3.6,y=.07,eyes='wide',mouth='frown',look=(-6,0),sweat=True,armR=-2.0,eR=-1.2,fR='fist',armL=1.7,eL=1.3,fL='fist',lean=.22,walk=True,hy=4)
    dutch(c,3,1.05); tian(c,'25','1677万')
# ---------- 第31天：天睁开眼，伸手摸摸你的头 ----------
YAN='''<defs><radialGradient id="w" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#fffdf6"/><stop offset=".7" stop-color="#fff0d8"/><stop offset="1" stop-color="#e8b890"/></radialGradient><radialGradient id="i" cx=".5" cy=".62" r=".62"><stop offset="0" stop-color="#fff2a8"/><stop offset=".45" stop-color="#ffc23c"/><stop offset=".85" stop-color="#e0801c"/><stop offset="1" stop-color="#a04c10"/></radialGradient><clipPath id="k"><path d="M60 330C240 90 960 90 1140 330C960 500 240 500 60 330Z"/></clipPath><filter id="b"><feGaussianBlur stdDeviation="16"/></filter></defs>
<path d="M60 330C240 90 960 90 1140 330C960 500 240 500 60 330Z" fill="#fff0c8" opacity=".9" filter="url(#b)"/><g clip-path="url(#k)"><rect width="1200" height="600" fill="url(#w)"/><circle cx="600" cy="318" r="178" fill="url(#i)"/>'''+''.join(f'<path d="M600 318L{600+170*math.cos(a):.0f} {318+170*math.sin(a):.0f}" stroke="#fff0a0" stroke-width="3" opacity=".45"/>' for a in np.linspace(0,6.28,48))+'''<path d="M600 418C500 344 496 262 552 254C580 250 594 270 600 288C606 270 620 250 648 254C704 262 700 344 600 418Z" fill="#4a1c10"/><circle cx="540" cy="240" r="34" fill="#fff"/><circle cx="668" cy="392" r="18" fill="#fff" opacity=".9"/><path d="M40 330C240 70 960 70 1160 330L1160 380C960 150 240 150 40 380Z" fill="#7a3c20" opacity=".35"/></g>
<path d="M60 330C240 90 960 90 1140 330" fill="none" stroke="#5a2c1c" stroke-width="20" stroke-linecap="round"/><path d="M120 262Q90 220 84 176M236 184Q216 140 218 98M964 184Q984 140 982 98M1080 262Q1110 220 1116 176" stroke="#5a2c1c" stroke-width="16" fill="none" stroke-linecap="round"/>'''
@tk(2,0,2,1,'LJN',LJN,[(2,0,R_(.35,.38,2.75,.0,2.95,6.6,640),3.6)])
def _(c):
    storm(c,(),.12)
    c.w.bill(tex('tianyan',lambda:np.ascontiguousarray(np.array(_svg('tianyan',1200,600,YAN)).astype(np.uint8)).copy()),-1.5,22,40,27,c.cam,y=20.5,fl=36,L=(1.,0),out=c.out,op=.97)
    for i in range(14): a=i/14*6.283; yunb(c,-1.5+22*math.cos(a)+.6*S_(i*3),29+13.5*S_(a),21-i%3,19+3*(i%3),i,.85,(.62,.46,.50))
    Z(c,-.55,6.0,eyes='wide',brow=.4,sweat=True,mouth='flat',look=(2,-4),blink=9,armR=-.5,eR=-.9,armL=.5,eL=.9,fR='palm',fL='palm',hy=16)
    c.w.bill(tex(('t3','ys'),lambda:niu.yunshou()),2.22,5.9,8.17,8.17*15/26,c.cam,y=.54,fl=36,L=(1.,0),out=c.out)
    def f(F,J):
        r=np.random.RandomState(12)
        for b,(x0,sg,z) in enumerate(((-11.5,-1,9.),(-16.5,-1,13.),(9.8,1,9.),(13.5,1,12.),(19.,1,15.))):
            P=[]
            for q in np.linspace(0,1,34): P.append((x0*(.78+.22*S_(q*1.57))+r.uniform(-.28,.28),24-25*q,z+r.uniform(-.1,.1)))
            Q=[J(*p)[0] for p in P]; k=J(0,1,z)[1]
            for w,col,al in((.62,(255,170,140),.30),(.27,(255,215,175),.62),(.11,(255,250,238),1.)): F.rib(Q,k*w,col,al,True,ta=.02,tb=.3)
            for i0 in(16,21,26):
                p=np.array(P[i0]); B_=[p]
                for _ in range(6): p=p+[sg*r.uniform(.1,.5),r.uniform(-.45,.1),0]; B_.append(p)
                F.rib([J(*q)[0] for q in B_],k*.045,(255,240,220),.9,True,ta=.05,tb=.6)
    c.F(f); tian(c,'31','10.7亿')
# ---------- 第32天：世界缩成一个球裹住你，只有韩立站得笔直 ----------
@tk(3,0,3,1,'QIU',QUL,[(3,0,R_(-.15,1.35,.95,.15,3.7,8.4,560),5.4)])
def _(c):
    r=np.random.RandomState(9); L=[]; W0=RS7+('mo','lfy','caih','qiaoq','wan2','xiang','zi','jiyin','tianm','lh1','lh2','ma','pa0','pa2','pa4','pa6','ws')
    for d in(4.6,6.0,7.4,8.8,10.2,11.6,13.,14.4,15.8,17.2,18.6,20.):
        R=D0+RQ_*S_((d-D0)/RQ_) ; n=int(6.28*R/1.05)
        for i in range(n):
            a=i/n*6.283+d*1.3+r.uniform(-.05,.05); x,z=d*S_(a),ZC+d*math.cos(a); p=W32(np.array([[x,0,z]],float))[0]
            if p[2]<3.2 or (p[0]<-3.3 and p[1]<1.6 and p[2]<7.5) or (p[0]>6 and p[1]<5 and p[2]<8) or (p[2]<5.6 and p[1]<3): continue
            L.append((p[2],x,z,W0[r.randint(len(W0))],r.randint(3)))
    for _,x,z,w,q in sorted(L,reverse=True): p,a=on(W32,x,z); ren_(c,w,p[0],p[1],p[2],'q%d'%q,rot=a*ROT,flip=p[0]>0,h=240,rig=(dict(sR=-2.6,eR=-.2,sL=2.5,eL=.2),dict(sR=-1.7,eR=-.1,sL=-1.3,eL=0,lean=.14),dict(sR=-2.2,eR=-.3,sL=2.2,eL=.3))[q],eyes='none' if w in('gl','jf1') else 'happy',mouth='none')
    A(c,'hl2',1.05,5.75,y=.466,eyes='open',mouth='flat',brow=.1,flip=True,look=(-2,0),armR=-.10,eR=-.05,armL=.10,eL=.05); hao(c,1.05,2.52,5.75,'0',0,72)
    Z(c,-1.0,4.4,eyes='wide',mouth='frown',look=(5,-3),sweat=True,armR=-1.75,eR=-.1,fR='palm',armL=1.2,eL=.9,lean=.16)
    tian(c,'32','21亿')
import leng
leng.TOTAL=kit.TOTAL=kit.SH[-1]['t1']
if __name__=='__main__': run(sys.modules[__name__])
