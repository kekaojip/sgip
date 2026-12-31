#!/usr/bin/env python3
"""库里耶尔矿难的声音，全用代码造。python3 sheng.py 输出目录 → sound.wav（不带旁白）、di.wav（给旁白垫底，说话时自动让开）"""
import sys,pathlib,wave,json,re,numpy as np
H=pathlib.Path(__file__).resolve().parent
for p in(H,H.parent,pathlib.Path.home()/'weisuo-juqing'):
    if(p/'yin.py').exists():sys.path.insert(0,str(p));break
from yin import R,T,bp,lp,env,norm,S,rn
from scipy.signal import fftconvolve
D=139.2;N=int(D*R);A=np.zeros((N+6*R,2));B=np.zeros((N+6*R,2));W=np.zeros((N+6*R,2));G=np.random.default_rng   # A 音乐和环境，B 动作，W 送混响
def put(x,t,v=1,p=0,bus=None,wet=0):
    b=A if bus is None else bus;i=int(t*R)
    if i<0:x=x[-i:];i=0
    x=x[:len(b)-i]*v;l,r=np.sqrt((1-p)/2)*1.3,np.sqrt((1+p)/2)*1.3
    b[i:i+len(x),0]+=x*l;b[i:i+len(x),1]+=x*r
    if wet:W[i:i+len(x),0]+=x*l*wet;W[i:i+len(x),1]+=x*r*wet
k=[0]
def cue(n,t,d=0,v=1,p=0,f=None,wet=.0,bus=None,a=.12,r=.3):
    k[0]+=1;x=S[n](d,G(k[0]*77+5))
    if d>1:x=x*env(len(x),min(a,d*.4),min(r,d*.4))
    put(lp(x,f) if f else x,t,v,p,B if bus is None else bus,wet)
hz=lambda m:440*2**((m-69)/12)
def piano(m,d=3.2,v=1):
    t=T(d);f=hz(m);g=G(int(m*13));x=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t+g.uniform(0,6))/h**1.35*np.exp(-t*(1.0+.55*h)*(.7+(m-48)*.012)) for h in range(1,9))
    n=T(.03);x[:len(n)]+=lp(rn(len(n),g),1800)*np.exp(-n*160)*.12;return lp(x,2600)*env(len(t),.004,.4)*v
def pad(ns,d,c=900,a=.35,r=.45):
    t=T(d);x=sum(np.sin(2*np.pi*hz(n)*t*(1+q)+n)*w for n in ns for q,w in((0,.5),(.0028,.4),(-.0024,.4)))+.25*sum(np.sin(4*np.pi*hz(n)*t*(1.001)) for n in ns);return norm(lp(x,c),.5)*env(len(t),d*a,d*r)
def tune(t,notes,beat,v,p=0):
    for n,l in notes:
        if n:put(piano(n),t,v,p+(n-66)*.02,None,.5)
        t+=l*beat
MIN=[(62,1),(65,1),(69,2),(67,1),(65,1),(64,2)];MIN2=[(62,1),(65,1),(70,2),(69,1),(64,1),(62,3)]
MAJ=[(65,1),(69,1),(72,2),(70,1),(69,1),(67,2)];MAJ2=[(65,1),(69,1),(74,2),(72,1),(67,1),(65,3)]
g=G(3)
# 0 医务室：两个音，很轻
put(pad((38,45),7.2,500),-.4,.5);tune(1.0,[(62,1.6),(57,1.8),(61,2)],1.05,.20);cue('rustle',2.0,.3,.25);cue('rustle',4.05,.25,.2)
# 1 爆炸
cue('amb_wind',6.75,3.6,.4);cue('steps_walk',6.8,1.7,.25,0,1200);cue('chain',7.0,1.4,.25,-.4,1500)
cue('boom',8.6,0,1.25,-.1,None,.5);cue('crack',8.6,0,.8);cue('thud',8.62,0,1.0);cue('crash',8.72,0,.5,-.4);cue('metal',8.8,0,.3,-.4,None,.5)
x=lp(rn(int(3.4*R),g),180)*env(int(3.4*R),.02,2.6);put(norm(x,.9),8.62,.75,0,B,.2)
for i in range(9):cue('crash',9.0+g.uniform(0,1.1),0,.16,g.uniform(-.8,.8),1800)
# 2 矿门口
cue('amb_wind',10.2,5.0,.75);cue('steps_walk',10.4,2.6,.4,0,None);put(pad((38,45,53),5.2,700),10.2,.42);tune(12.9,[(65,1),(64,1),(62,2)],.62,.16)
for i in range(7):cue('panic',13.9+i*.13,.9,.035,g.uniform(-.8,.8),700)
# 3 马房
cue('amb_tunnel',15.0,12.6,.35);cue('chain',15.3,.8,.2,.5);cue('rustle',15.6,.4,.35,.2);cue('rustle',16.5,.4,.3,.2);cue('growl',16.2,.5,.10,.7,600)
def creak(d,f0,f1,s):
    t=T(d);f=np.linspace(f0,f1,len(t))*(1+.12*np.sin(2*np.pi*3.1*t+s));ph=np.cumsum(f)/R;x=np.sign(np.sin(2*np.pi*ph))*np.exp(-((ph%1)*7));return norm(bp(x,260,2600),.6)*env(len(t),.06,.12)*(.55+.45*np.sin(2*np.pi*2.3*t+s)**2)
put(creak(.85,34,58,1),17.2,.42,-.4,B,.5);put(pad((41,44),3.4,420),17.2,.5);cue('heart',17.9,1.5,.5)
cue('metal',19.62,0,.42,0,None,.4);cue('thud',19.62,0,.35);cue('metal',19.95,0,.16,0,None,.3)
cue('steps_run',21.35,2.4,.6,-.3,None,.3);put(creak(.4,50,70,2),21.4,.25,-.4,B,.3)
put(pad((41,48,57),7.6,1000),21.4,.55);tune(24.0,[(65,1),(69,1),(72,2)],.62,.22);cue('rustle',24.4,.5,.3);cue('rustle',26,.5,.3)
# 4 剖面，两处
put(pad((38,44),4.2,420),29.0,.62);put(piano(45,3),29.6,.4,-.6,None,.5);put(piano(52,3),30.2,.36,.6,None,.5)
# 5 跑、毒气、滚坡
cue('amb_tunnel',32.7,9.2,.55);cue('steps_run',32.75,5.7,.95,0,None,.35);cue('panic',32.8,5.4,.14,0,1500,.4);cue('heart',32.8,5.9,.55);cue('drone',33,8.4,.55)
for t in np.arange(33,38.4,.7):cue('crash',t+g.uniform(0,.3),0,.12,g.uniform(-.8,.8),1500)
x=bp(rn(int(6.2*R),g),500,3800)*env(int(6.2*R),2.4,2.4);put(norm(x,.5),36.6,.36)
for i in range(26):cue('thud',38.6+i*.105+g.uniform(-.04,.04),0,.5*np.exp(-i*.03),g.uniform(-.6,.6),900)
cue('crowd_run',38.6,2.6,.35,0,900,.3);cue('crash',40.9,0,.3,.3,1600)
# 6 黑：啃树皮、摸额头
cue('amb_tunnel',42,9.4,.4);put(pad((33,40),9.6,300),41.9,.62);cue('rustle',42.3,.6,.4);cue('rustle',42.9,.6,.35);cue('metal',43.6,0,.05)
for t in(44.7,45.25,45.75,46.5,46.95):cue('crack',t,0,.17,.1,1500,.25);cue('rustle',t+.03,.14,.4,.1)
tune(47.9,[(62,1.5),(65,1.5),(64,2)],.8,.17);cue('heart',48.3,2.6,.45)
# 7 爹：挖
cue('amb_tunnel',51.2,12,.4);cue('steps_walk',51.3,1.7,.4,-.2,None,.3);cue('rustle',52.8,.6,.35,.4)
for i,t in enumerate(np.arange(54.32,57.0,2*np.pi/13)):cue('metal',t,0,.22,.35,3000,.4);cue('thud',t,0,.5,.3);cue('rustle',t+.05,.25,.4,.2);cue('crash',t+.08,0,.07,.2,1800)
cue('steps_walk',54.3,2.7,.25);put(pad((38,45,50),3.0,700),54.2,.4)
cue('boom',57.16,0,1.05,.1,None,.4);cue('crash',57.2,0,.8,.1);cue('crack',57.3,0,.6)
for i in range(24):cue('thud',57.25+i*.045+g.uniform(0,.04),0,.42*np.exp(-i*.06),g.uniform(-.4,.5));cue('crash',57.3+i*.06,0,.16*np.exp(-i*.1),g.uniform(-.5,.5),2200)
cue('metal',58.75,0,.10,-.1,2000,.4);put(pad((33,40),4.6,320),58.3,.6)
cue('growl',60.1,.55,.13,-.4,700,.3);cue('rustle',60.4,.3,.25,-.3);tune(60.7,[(57,1.3),(53,2)],.8,.2)
# 8 黑里碰上：几乎没声，只有脚步和回声
cue('amb_tunnel',62.7,13.6,.42)
for t in np.arange(63.4,65.3,.56):cue('thud',t,0,.16,-.6,1300,.9);cue('thud',t+.27,0,.14,.65,1300,.9);cue('rustle',t,.14,.16,-.6,None,.6);cue('rustle',t+.27,.14,.15,.65,None,.6)
cue('heart',66.4,5.4,.62);
for t in(71.95,72.3,72.62,72.9,73.12):cue('thud',t,0,.4,-.2,1500,.7);cue('rustle',t+.05,.12,.25,.2,None,.5)
cue('rustle',73.3,.5,.75,0,None,.4)
for t,c,d in((73.2,(41,48,57,60),4.6),(76.6,(38,45,53,57),4.4)):put(pad(c,d,1100,.25),t,.72)
tune(73.9,MAJ[:3],.62,.30);tune(76.6,[(62,1),(65,1)],.66,.2)
cue('steps_walk',77.95,1.5,.45,-.2,None,.6);cue('chain',78.2,1.6,.12,0,None,.6);cue('whoosh',77.95,.4,.35)
# 9 三号井、旧道
put(pad((36,43),4.2,380),80.3,.6);put(creak(1.1,22,30,5),81.2,.34,-.3,B,.7);cue('rustle',82,.9,.3);put(creak(.8,26,20,7),82.8,.26,-.2,B,.7)
for i in range(46):put(piano([65,69,72,77][i%4]+(12 if i%8>3 else 0),1.2),84.1+i*.05,.035+.0012*i,-.6+i*.026,None,.6)
put(pad((41,48,55),3.4,900),84.0,.45)
cue('amb_tunnel',87,9.2,.45)
for i,t in enumerate(np.arange(87.1,92.6,.165)):
    if not 90.95<t<92.4:cue('thud',t+g.uniform(-.04,.04),0,.10,g.uniform(-.8,.8),1000,.5);cue('rustle',t+g.uniform(-.04,.04),.1,.10,g.uniform(-.8,.8),None,.3)
x=bp(rn(int(3.2*R),g),260,1500)*env(int(3.2*R),1.0,1.5)*(1+.35*np.sin(2*np.pi*.9*T(3.2)));put(norm(x,.6),90.4,.55,.2)
put(pad((41,48,53,60),7.0,1000,.6,.15),90.6,.62);tune(92.9,[(65,1),(67,1),(69,1),(72,1.4)],.6,.22)
cue('steps_walk',92.6,3.2,.35,0,None,.4);put(creak(.6,36,60,3),95.7,.4,.3,B,.5);put(pad((41,53,60,65),2.4,1500,.1,.6),95.8,.62)
# 10 名单
cue('amb_wind',97,5.6,.55);cue('amb_market',97,5.5,.22,0,1500);cue('crowd_run',97,3,.10,0,900);put(pad((38,45,53),5.6,700),97,.46);tune(100.4,[(65,1),(64,1),(62,2)],.7,.2)
# 11 病房
put(pad((38,45,50),6.2,600),102.4,.46);tune(102.9,MIN,.72,.24);cue('steps_walk',103.0,1.1,.3,0,None,.2)
put(pad((34,41,50),5.0,560),108.2,.46);x=bp(rn(int(1.4*R),g),120,900)*env(int(1.4*R),.15,.2)*(.6+.4*np.sign(np.sin(2*np.pi*23*T(1.4))));put(norm(x,.6),108.85,.34,.2,B,.2);cue('thud',110.2,0,.4);cue('metal',110.21,0,.08)
tune(109.2,MIN2,.62,.24)
for t,c in((112.9,(38,45,53)),(115.0,(43,50,58)),(117.2,(41,48,57)),(119.0,(36,48,55))):put(pad(c,3.3,900),t,.42)
tune(115.2,MAJ,.66,.24);cue('rustle',113.6,.6,.25)
# 12 妈来了、自行车
cue('steps_run',120.3,1.05,.5,-.4,None,.2);cue('rustle',121.3,.5,.6);cue('thud',121.85,0,.45,-.2);put(pad((41,48,57),6.8,1000),120.2,.42)
for t,n in((123.9,77),(124.12,81),(124.34,84),(124.7,81),(124.92,84),(125.14,89),(125.6,84)):put(piano(n,1.6),t,.13,.1,None,.5)
put(piano(65,3),123.9,.18,0,None,.4);put(piano(60,3),125.0,.16,0,None,.4)
# 13 墓地：钟
cue('amb_wind',126.5,4,.7);cue('bell',126.75,0,.34,-.1,1800,.5);cue('bell',128.7,0,.26,-.1,1500,.5);put(pad((38,45,50,57),4.4,620),126.5,.5)
# 14 几十年后
cue('amb_wind',130,9.2,.45);cue('steps_walk',130.1,8.2,.45,-.3);cue('crowd_run',130.1,7.6,.05,-.4,900);cue('chain',130.4,1.2,.12)
for t,c in((130.1,(41,48,57)),(133.0,(38,45,53)),(135.8,(34,46,53))):put(pad(c,3.9,900),t,.44)
tune(130.4,MAJ,.68,.24);tune(134.2,[(65,1),(69,1),(74,1.6),(72,2.4)],.72,.26)
# 最后一声车铃
def ding(t0,v):
    t=T(1.6);x=sum(np.sin(2*np.pi*f*t)*np.exp(-t*q)*a for f,q,a in((2350,5,1),(2376,5.4,.8),(4810,9,.4),(7100,14,.2)));put(x*env(len(t),.002,.3),t0,v,.25,B,.7)
ding(137.35,.075);ding(137.52,.085)
# 混响：一段坑道一样的尾巴
n=int(2.2*R);ir=np.stack([lp(rn(n,G(s)),3200)*np.exp(-np.arange(n)/R*2.9) for s in(1,2)],1);ir/=np.sqrt((ir**2).sum(0))
rv=np.stack([fftconvolve(W[:,c],ir[:,c])[:len(W)] for c in(0,1)],1)*.55
seg=json.loads(re.search(r'\[.*\]',(H/'seg.js').read_text(),re.S)[0])
t=np.arange(len(A))/R;duck=np.ones(len(A))
for a,b,_ in seg:duck=np.minimum(duck,1-.52*np.clip(np.minimum((t-a+.18)/.18,(b+.3-t)/.3),0,1))
fade=np.clip((D-t)/1.6,0,1)
def save(x,f,pk=.89):
    x=x[:N]*fade[:N,None];x=np.tanh(x/np.abs(x).max()*1.5)/np.tanh(1.5)*pk;w=wave.open(str(f),'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes());w.close();return x
O=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.')
save(A+B+rv,O/'sound.wav');d=duck[:,None];hit=1-(1-d)*.55;x=save(A*d+B*hit+rv*d,O/'di.wav',.7)
print(R,'声音段数',k[0]);print('每 5 秒响度 dB',[round(20*np.log10(np.sqrt((x[i*5*R:(i+1)*5*R]**2).mean())+1e-6)) for i in range(28)])
