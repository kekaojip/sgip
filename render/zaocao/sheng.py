#!/usr/bin/env python3
"""《早操》的声音。全部用代码造：大喇叭进行曲（自己写的旋律）、喊拍子、动作音效、结尾八音盒。
python3 sheng.py 输出目录   （要能 import 同级或上级的 yin.py）"""
import sys,pathlib,wave,numpy as np
H=pathlib.Path(__file__).resolve().parent
for p in(H,H.parent,pathlib.Path.home()/'weisuo-juqing'):
    if(p/'yin.py').exists():sys.path.insert(0,str(p));break
import yin
from yin import R,T,bp,lp,env,norm,S,rn
from scipy.signal import fftconvolve,butter,sosfilt
D=81.5;N=int(D*R);M=np.zeros((N+4*R,2));G=np.random.default_rng
def put(x,t,v=1,p=0):
    i=int(t*R);
    if i<0:x=x[-i:];i=0
    x=x[:len(M)-i]*v;M[i:i+len(x),0]+=x*np.sqrt((1-p)/2)*1.3;M[i:i+len(x),1]+=x*np.sqrt((1+p)/2)*1.3
k=[0]
def cue(n,t,d=0,v=1,p=0,f=None):
    k[0]+=1;x=S[n](d,G(k[0]*77+5))
    if d>1:x=x*env(len(x),.12,.3)
    put(lp(x,f) if f else x,t,v,p)
hz=lambda m:440*2**((m-69)/12)
# ───── 进行曲。拍子按片子的绝对时间走，一拍半秒，画面动作卡在同一拍上
MEL=[[(67,.5),(67,.5),(72,1),(76,1),(74,.5),(72,.5)],[(69,1),(72,.5),(69,.5),(67,2)],[(64,.5),(67,.5),(69,1),(72,1),(74,.5),(76,.5)],[(74,3),(0,1)],
     [(76,.5),(76,.5),(79,1),(76,1),(74,.5),(72,.5)],[(74,1),(69,1),(72,2)],[(69,.5),(72,.5),(74,1),(67,1),(69,.5),(71,.5)],[(72,3),(0,1)]]
CH=[(48,52,55),(53,57,60),(48,52,55),(55,59,62),(48,52,55),(50,53,57),(53,57,55),(48,52,55)]
def brass(f,d,g):
    t=T(d);v=1+.004*np.sin(2*np.pi*5.2*t)*np.minimum(1,t*4);ph=np.cumsum(f*v)/R;x=sum(np.sin(2*np.pi*ph*h)/h**.85*np.exp(-h*.06*(1+3*np.exp(-t*18))) for h in range(1,11));return x*env(len(t),.018,.05)*(.72+.28*np.exp(-t*7))
def march(d):
    x=np.zeros(int(d*R)+2*R);b=.5
    def a(y,t,v):i=int(t*R);y=y[:max(0,len(x)-i)];x[i:i+len(y)]+=y*v
    t=0;m=0
    while t<d:
        u=t
        for n,l in MEL[m%8]:
            if n:a(brass(hz(n),l*b*.93,None),u,.5);a(brass(hz(n-12),l*b*.9,None),u,.2)
            u+=l*b
        c=CH[m%8]
        for q in range(4):
            tt=T(.24);f=hz(c[0]-12 if q%2==0 else c[2]-12);a(np.sin(2*np.pi*f*tt)*np.exp(-tt*9)+.4*np.sin(4*np.pi*f*tt)*np.exp(-tt*12),t+q*b,.75)
            for n in c:a(brass(hz(n+12),.11,None),t+q*b+.25,.12)
            tk=T(.2);a(np.sin(2*np.pi*(52*tk+3.2*(1-np.exp(-tk*28))))*np.exp(-tk*20),t+q*b,.9 if q%2==0 else .35)
            for o,w in((.0,.3 if q%2 else .08),(.25,.14),(.375,.1)):ts=T(.12);a(bp(rn(len(ts),G(m*16+q*4+int(o*8))),1200,6500)*np.exp(-ts*34),t+q*b+o,w)
        t+=4*b;m+=1
    return x[:int(d*R)]
def horn(x,lo=380,hi=3600,drive=2.6):
    """老式高音喇叭：掐掉两头，推到发破，再加操场回声"""
    y=bp(x/(np.abs(x).max()+1e-9),lo,hi,3);y=np.tanh(y*drive*2)/1.4;y=y+bp(y,900,1500)*.5;o=np.zeros(len(y)+R);o[:len(y)]=y
    for dl,g in((.085,.34),(.19,.22),(.34,.12)):q=int(dl*R);o[q:q+len(y)]+=lp(y,2200)*g
    return o
def warp(x,rate):  # 变速：关机往下掉、开机往上爬、快断时发抖
    p=np.cumsum(rate);return np.interp(p,np.arange(len(x)),x,right=0)
def seg(t0,t1,up=0,down=0,wob=0):
    off=t0%16;full=march(off+(t1-t0)+2);x=full[int(off*R):];n=int((t1-t0+down)*R);t=np.arange(n)/R;r=np.ones(n)
    if up:r*=np.clip(t/up,.05,1)**.7
    if wob:r*=1+np.clip((t-(t1-t0-wob))/wob,0,1)**1.5*.05*np.sin(2*np.pi*6.5*t)
    if down:r*=np.clip(1-(t-(t1-t0))/down,0,1)
    y=warp(x,r);return y*np.clip((n-np.arange(n))/(R*.02),0,1)
mu=lambda x,t,v:put(norm(horn(x),.8),t,v,-.12)
mu(seg(0,7.3,down=.4),0,.40)
mu(seg(27.0,43.55,up=.25,wob=1.1),27.0,.44)
# 闪回那 2.4 秒叠一层干净的，像记忆里的声音
c=seg(34.2,36.6);put(norm(lp(c,5200),.5)*env(len(c),.15,.4),34.2,.5,.1)
# ───── 喊拍子：声门脉冲过共振峰，带四声，再过大喇叭
DG={1:([(300,2300,3000)]*2,'1',None),2:([(680,1180,1700),(480,1380,1680)],'4',None),3:([(860,1300,2600),(840,1350,2600),(300,1500,2500)],'1','s'),4:([(400,1380,2650)]*2,'4','s'),
    5:([(380,720,2350),(340,680,2300)],'3',None),6:([(320,2150,2800),(520,1050,2450),(360,760,2350)],'4','l'),7:([(300,2300,3000)]*2,'1','q'),8:([(860,1250,2550)]*2,'1','b')}
TN={'1':(1.18,1.18,1.16),'4':(1.38,1.12,.78),'3':(.92,.74,.9)}
def say(n,f0,sc=1,d=.36,rough=0,seed=0):
    F,tn,on=DG[n];g=G(n*31+seed);t=T(d);u=t/d;f=f0*np.interp(u,[0,.5,1],TN[tn])*(1+.012*np.sin(2*np.pi*5.5*t))
    if rough:f=f*(1+rough*.05*lp(rn(len(t),g),60)*20)
    ph=np.cumsum(f)/R;pl=((1-(ph%1))**3-.25)+rn(len(t),g)*(.05+rough*.22)
    if rough:pl*=1+rough*.6*np.sign(np.sin(np.pi*ph))
    out=np.zeros(len(t));xs=np.linspace(0,1,len(F));B=1024;w=np.hanning(B*2)
    for i in range(0,len(t),B):  # 一小段一小段换共振峰
        a=max(0,i-B);b=min(len(t),i+B);c=min(1,i/len(t));z=np.zeros(b-a)
        for j,(bw,am) in enumerate(((90,1),(120,.75),(180,.4))):
            fr=np.interp(c,xs,[q[j] for q in F])*sc;z+=bp(pl[a:b],fr-bw,fr+bw,1)*am
        ww=w[B-(i-a):B-(i-a)+len(z)];out[a:b]+=z*ww[:len(z)]
    out=norm(out*env(len(t),.02,.09),.9)
    if on in('s','q'):q=T(.1);nz=bp(rn(len(q),g),2600,7000)*env(len(q),.03,.03)*.30;return np.concatenate([nz,out])[:int((d+.1)*R)],.1
    if on=='b':out[:int(.006*R)]+=rn(int(.006*R),g)*.5
    return out,0
def count(t0,t1,first,f0,sc,v,rough=0,pan=-.12,fade=None):
    x=np.zeros(int((t1-t0+1)*R));i=0
    while t0+i*.5<t1-.05:
        r,q=divmod(i+first,8);n=q+1
        if q==0:n=r%8+1                      # 一二三四五六七八，二二三四……
        y,pre=say(n,f0*(1.06 if q%4==0 else 1),sc,.34,rough,i);p=int((i*.5-pre)*R);y=y*(1.0 if q%2==0 else .86)*(fade(t0+i*.5) if fade else 1)
        if p<0:y=y[-p:];p=0
        x[p:p+len(y)]+=y[:len(x)-p];i+=1
    put(norm(horn(x,330,3800,2.2),.85),t0,v,pan)
count(48.5,52.6,0,330,1.22,.62)
count(56.5,66.6,0,148,1.0,.66)
count(67.5,81.2,4,132,1.0,.52,rough=.55,fade=lambda t:1 if t<77 else .75)
# ───── 动作音效
for b in range(0,163):  # 上百条胳膊一起甩的风声
    t=b*.5
    if t<5 or 31.4<=t<43.5 or 49.4<=t<52.4 or 58.4<=t<64.4 or t>=67:cue('whoosh',t-.02,.24,.16 if t<66 else .11,0,2600)
cue('amb_wind',0,9.6,.5);cue('thud',5.62,0,.9);cue('amb_market',5.7,4,.45);cue('panic',5.62,.9,.16)
cue('crack',7.27,0,.8,.2)
cue('drone',7.6,2.1,.9)
for t in(8.95,9.3,9.42):cue('crack',t,0,1);cue('rustle',t,.2,.5)
cue('growl',9.62,.9,1);cue('whoosh',9.68,.4,.8);cue('boom',10.52,0,.85);cue('thud',10.8,0,.9);cue('growl',10.35,.7,.9);cue('panic',10.45,7.3,.72);cue('crowd_run',10.5,8.9,.85)
for t,p in((11.3,.4),(12.1,-.5),(12.9,.2),(13.7,.6),(14.9,-.3)):cue('crash',t,0,.42,p)
gr=G(9)
for t in np.concatenate([np.arange(11.2,18.6,.42),np.arange(18.6,28,.24)]):cue('growl',t+gr.uniform(-.1,.1),gr.uniform(.6,1.2),(.3 if t<18.6 else .62)*(.45 if 25<=t<27.5 else 1),gr.uniform(-.8,.8),1100 if 25<=t<27.5 else None)
cue('steps_run',15.3,2.4,.8);cue('heart',15.2,3.3,.6);cue('drone',16.6,2.2,.5);cue('whoosh',18.6,.5,.5)
cue('steps_run',18.8,2,.9);cue('metal',19.85,0,.7,.5);cue('crash',19.88,0,.5,.5);cue('chain',20.1,.9,.6,.5)
cue('thud',21.02,0,.9);cue('metal',21.03,0,.25);cue('growl',21.25,.8,1);cue('crack',21.36,0,.9);cue('rustle',21.4,.5,1.2);cue('whoosh',21.98,.35,.7);cue('thud',22.34,0,.8);cue('metal',22.35,0,.2)
for t in np.arange(22.5,27.9,.17):cue('thud',t+gr.uniform(-.05,.05),0,(.13)*(.5 if 25<=t<27.5 else 1),gr.uniform(-.6,.6),700 if 25<=t<27.5 else None)
cue('drone',22,3,.5)
for t in np.arange(22.6,27.9,.31):cue('crash',t+gr.uniform(-.08,.08),0,.13*(.4 if 25<=t<27.5 else 1),gr.uniform(-.6,.6));cue('metal',t+gr.uniform(-.1,.1),0,.05*(.4 if 25<=t<27.5 else 1),gr.uniform(-.6,.6))
cue('heart',25,1.9,.8);cue('crack',26.88,0,.9)
cue('steps_walk',29.4,4,.5,-.4);cue('steps_walk',29.65,4,.5,.4);cue('crowd_run',29.5,3.2,.16)
cue('amb_wind',27.9,6,.35)
cue('steps_walk',36.8,2.4,.4);cue('heart',37.35,1.6,.9);cue('whoosh',37.5,.35,.6)
cue('steps_walk',39.5,3.2,.35);cue('drone',41,2.6,.7)
cue('crack',43.58,0,1.1)
for i in range(16):cue('rustle',43.7+i*.075*(1+i*.035),.05,.75*np.exp(-i*.12))
cue('ring',43.9,4.2,.45);cue('amb_wind',44.4,4,.2)
for i in range(16):cue('crack',45.5+gr.uniform(0,.6),0,.32,gr.uniform(-.8,.8));
cue('rustle',45.5,.7,.9);cue('heart',44.7,3.7,.4);cue('drone',46,2.4,.7)
for t in np.arange(46.5,48.5,.2):cue('growl',t,.9,.05+.09*(t-46.5),gr.uniform(-.7,.7))
cue('steps_run',47.45,.5,.5);cue('steps_run',50.9,1.7,.9);cue('metal',52.0,0,.14,.4);cue('thud',52.5,0,.5,.5);cue('steps_run',52.55,.7,.6)
cue('rustle',53.3,.4,.8);cue('amb_wind',53,5,.25)
for i in range(9):cue('crack',54.55+gr.uniform(0,.5),0,.14,gr.uniform(-.8,.8),1800)
for t in np.arange(54.8,56.6,.3):cue('growl',t,.9,.13,gr.uniform(-.6,.6),900)
cue('rustle',55.2,.35,.6);cue('steps_walk',57.3,1.2,.5,-.3)
cue('steps_walk',58.4,6,.42);cue('amb_wind',58.4,8.4,.5)
cue('steps_run',64.4,.6,.4);cue('metal',65.05,0,.3);cue('chain',65.05,.9,.7);cue('metal',65.5,0,.2);cue('steps_run',65.9,.6,.4)
cue('amb_wind',66.8,14.7,.95);cue('steps_walk',67.0,.9,.3,.4)
# ───── 暖的那层：抱住时一段长音，最后八音盒把进行曲放慢了再来一遍
def pad(ns,d):t=T(d);return sum(np.sin(2*np.pi*hz(n)*t*(1+q))*.5 for n in ns for q in(0,.0025))*env(len(t),d*.35,d*.45)
for t,n in((52.9,(48,55,64)),(55.4,(45,52,60)),(58.2,(53,60,69)),(61.2,(48,55,64)),(64,(55,59,62))):put(norm(lp(pad(n,4.2),900),.5),t,.30)
def box(m,d=2.2):t=T(d);f=hz(m);return(np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*7)+.12*np.sin(2*np.pi*f*6.2*t)*np.exp(-t*16))*env(len(t),.003,.3)
t=70.0
for m in MEL[:4]:
    for n,l in m:
        if n and t<80.6:put(box(n+12),t,.17,.15)
        t+=l*.72
for q,n in enumerate(((48,55,64),(53,57,65),(48,55,64),(55,59,67))):put(norm(lp(pad(n,3.6),800),.5),69.9+q*2.9,.24)
# ───── 混响、压一下、收尾
ir=G(1).standard_normal((int(.5*R),2))*np.exp(-np.arange(int(.5*R))/R*10)[:,None]
for q in(0,1):M[:,q]+=lp(fftconvolve(M[:,q],ir[:,q])[:len(M)],3200)*.016
M=np.tanh(M*1.1)*.9;M=M[:N];f=int(1.1*R);M[-f:]*=np.linspace(1,0,f)[:,None]
o=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else H)/'sound.wav'
with wave.open(str(o),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((M*32767).astype('<i2').tobytes())
r=[20*np.log10(np.sqrt((M[i:i+R]**2).mean())+1e-6) for i in range(0,N,R)];print('每秒响度dB:',' '.join(f'{x:.0f}' for x in r),'峰值',round(float(np.abs(M).max()),2))
