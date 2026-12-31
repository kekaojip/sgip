#!/usr/bin/env python3
"""音效。全部用代码造，没有版权问题。
用法：DIR 里写 sound.json：{"duration":17,"cues":[["amb_market",0,5.5,0.5], ["thud",3.05], ...]}
每条 [名字, 开始秒, 时长(可省), 音量(可省,1为正常), 左右-1~1(可省)]。然后 yin.py DIR 生成 sound.wav。
yin.py --list 看有哪些声音。
"""
import sys,json,pathlib,wave,numpy as np
from scipy.signal import butter,sosfilt
R=44100
def T(d):return np.arange(int(d*R))/R
def bp(x,lo,hi,o=2):
    s=butter(o,[max(lo,15)/(R/2),min(hi,R/2*.95)/(R/2)],'band',output='sos');return sosfilt(s,x)
def lp(x,f,o=2):return sosfilt(butter(o,f/(R/2),output='sos'),x)
def env(n,a,r):
    e=np.ones(n);A=min(n//2,max(1,int(a*R)));B=min(n//2,max(1,int(r*R)));e[:A]=np.linspace(0,1,A)**1.5;e[-B:]*=np.linspace(1,0,B)**1.5;return e
def norm(x,p=.8):return x*p/(np.abs(x).max()+1e-9)
def rn(n,g):return g.standard_normal(n)
def step(g,hard=1):
    d=.13;t=T(d);return bp(rn(len(t),g),180,2600)*np.exp(-t*55)*.6*hard+np.sin(2*np.pi*(95-200*t)*t)*np.exp(-t*45)
def scatter(d,rate,f,g):
    x=np.zeros(int(d*R)+R)
    for s in np.cumsum(g.exponential(1/rate,int(d*rate*1.6)+5)):
        if s>=d:break
        y=f(g);i=int(s*R);x[i:i+len(y)]+=y[:len(x)-i]*g.uniform(.3,1)
    return x[:int(d*R)]
def vowel(g,d,f0,shout=0):
    """一声含混的人声：声带脉冲过三个共振峰，听不出字"""
    t=T(d);f=f0*(1+.05*np.sin(2*np.pi*g.uniform(3,6)*t)+(.35*np.sin(np.pi*t/d) if shout else -.12*t/d));ph=np.cumsum(f)/R
    s=2*(ph%1)-1+rn(len(t),g)*.12;V=[(700,1200,2500),(450,900,2400),(350,2000,2700),(600,1700,2500)][g.integers(4)]
    return sum(bp(s,v*.88,v*1.12)*w for v,w in zip(V,(1,.6,.3)))*env(len(t),.03,d*.4)
S={}
def snd(fn):S[fn.__name__]=fn;return fn
@snd
def amb_market(d,g):  # 早市人声底子
    x=scatter(d,34,lambda g:vowel(g,g.uniform(.12,.45),g.choice([g.uniform(95,150),g.uniform(170,260)])),g);return norm(lp(x,2600),.42)+bp(rn(int(d*R),g),90,500)*.012
@snd
def amb_wind(d,g):t=T(d);return norm(bp(rn(len(t),g),120,700)*(.55+.45*np.sin(2*np.pi*.17*t+1)),.3)
@snd
def amb_tunnel(d,g):  # 井下、地窖
    t=T(d);x=lp(rn(len(t),g),140)*2+np.sin(2*np.pi*48*t)*.12;x+=scatter(d,.9,lambda g:np.sin(2*np.pi*g.uniform(900,1700)*T(.25))*np.exp(-T(.25)*26)*.25,g);return norm(x,.4)
@snd
def panic(d,g):  # 人群炸开
    t=T(d);x=scatter(d,22,lambda g:vowel(g,g.uniform(.25,.8),g.uniform(230,520),1),g);return norm(x,.6)
@snd
def crowd_run(d,g):return norm(lp(scatter(d,75,lambda g:step(g,.7),g),1900),.55)
@snd
def steps_run(d,g):
    x=np.zeros(int(d*R)+R)
    for s in np.arange(0,d,.19):y=step(g);i=int((s+g.uniform(0,.015))*R);x[i:i+len(y)]+=y*g.uniform(.7,1)
    return norm(x[:int(d*R)],.6)
@snd
def steps_walk(d,g):
    x=np.zeros(int(d*R)+R)
    for s in np.arange(0,d,.53):y=step(g);i=int(s*R);x[i:i+len(y)]+=y
    return norm(x[:int(d*R)],.5)
@snd
def thud(d,g):t=T(.7);return norm(np.sin(2*np.pi*(38*t+4.5*(1-np.exp(-t*14))))*np.exp(-t*8)+lp(rn(len(t),g),500)*np.exp(-t*24)*1.6,.95)
@snd
def boom(d,g):t=T(2.4);return norm(np.sin(2*np.pi*(30*t+7*(1-np.exp(-t*7))))*np.exp(-t*2)+lp(rn(len(t),g),240)*np.exp(-t*3.5)*2,.98)
@snd
def crash(d,g):  # 翻桌、砸箱子
    x=scatter(.7,38,lambda g:bp(rn(int(.12*R),g),g.uniform(300,900),g.uniform(1500,5000))*np.exp(-T(.12)*g.uniform(30,70)),g);x=x*np.exp(-T(.7)*3.5);b=thud(0,g)[:len(x)];return norm(x*1.2+b*.7,.85)
@snd
def metal(d,g):t=T(1.4);f=g.uniform(240,330);return norm(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(3+k))/k**.6 for k in(1,2.32,3.9,5.7,8.1)),.6)
@snd
def crack(d,g):t=T(.16);return norm(bp(rn(len(t),g),900,6000)*np.exp(-t*60),.5)   # 骨头、木头一声响
@snd
def whoosh(d,g):
    d=d or .5;t=T(d);x=rn(len(t),g);return norm(bp(x,300,900)*np.sin(np.pi*t/d)**2+bp(x,1200,3500)*np.sin(np.pi*t/d)**5*.6,.5)
@snd
def growl(d,g):
    d=d or .9;t=T(d);ph=np.cumsum(62+16*np.sin(2*np.pi*2.3*t)+rn(len(t),g)*9)/R;s=(2*(ph%1)-1)*(1+.7*np.sign(np.sin(2*np.pi*27*t)));return norm((bp(s,240,520)+bp(s,900,1300)*.5+bp(rn(len(t),g),400,1500)*.12)*env(len(t),.1,.35),.6)
@snd
def chain(d,g):  # 蹬车链条
    x=np.zeros(int(d*R)+R)
    for s in np.arange(0,d,.052):t=T(.02);y=bp(rn(len(t),g),2200,7000)*np.exp(-t*260);i=int(s*R);x[i:i+len(y)]+=y*(1+.6*np.sin(2*np.pi*s*1.7))
    return norm(x[:int(d*R)],.3)
@snd
def bell(d,g):
    x=np.zeros(int(1.3*R))
    for k in range(6):t=T(.6);y=sum(np.sin(2*np.pi*f*t)*w for f,w in((2350,1),(3720,.6),(5150,.3)))*np.exp(-t*9);i=int(k*.075*R);x[i:i+len(y)]+=y
    return norm(x,.4)
@snd
def siren(d,g):t=T(d);f=620+220*np.sin(2*np.pi*.33*t-1.5);return norm(lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*1.,1500)*env(len(t),.8,.8),.35)
@snd
def drone(d,g):  # 不安的低音，越来越近
    t=T(d);x=sum(np.sin(2*np.pi*f*t+p)*w for f,w,p in((41,1,0),(41.6,.9,1),(61.8,.45,2),(82.9,.3,0)));return norm(x*(.35+.65*(t/d)**1.6)*env(len(t),.6,.25),.5)
@snd
def heart(d,g):
    x=np.zeros(int(d*R)+R)
    for s in np.arange(0,d,.82):
        for o,w in((0,1),(.2,.65)):t=T(.24);y=np.sin(2*np.pi*(46*t+1.1*(1-np.exp(-t*30))))*np.exp(-t*16)*w;i=int((s+o)*R);x[i:i+len(y)]+=y
    return norm(x[:int(d*R)],.75)
@snd
def rustle(d,g):t=T(d or .35);return norm(bp(rn(len(t),g),1400,6500)*(np.abs(lp(rn(len(t),g),28))*30)*env(len(t),.03,.12),.4)
@snd
def ring(d,g):t=T(d or 2);return norm(np.sin(2*np.pi*4200*t)*env(len(t),.02,1.2),.12)  # 耳鸣，配「突然全静」
@snd
def scrape(d,g):  # 铁盖、铁柜在地上拖
    d=d or .7;t=T(d);x=rn(len(t),g)*(.4+.6*np.abs(lp(rn(len(t),g),45))*18);return norm((bp(x,280,900)+bp(x,1700,3600)*.5+np.sin(2*np.pi*410*t+3*np.sin(2*np.pi*31*t))*.08)*env(len(t),.05,.15),.6)
@snd
def tin(d,g):t=T(.3);return norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((1350,22),(2790,30),(4210,40)))+bp(rn(len(t),g),2000,6000)*np.exp(-t*90)*.6,.4)   # 罐头碰一下
@snd
def meow(d,g):
    d=d or .6;t=T(d);k=t/d;f=560+330*np.sin(np.pi*k**.7)-120*k;ph=np.cumsum(f)/R;s=2*(ph%1)-1;c=np.sin(np.pi*k);return norm((bp(s,600,1400)*(1-c*.4)+bp(s,1500,2900)*c)*env(len(t),.06,.22),.45)
@snd
def shot(d,g):t=T(.9);return norm(rn(len(t),g)*np.exp(-t*42)*1.3+lp(rn(len(t),g),700)*np.exp(-t*9)*2,.95)   # 枪
@snd
def fire(d,g):x=lp(rn(int(d*R),g),420)*.8+scatter(d,14,lambda g:bp(rn(int(.02*R),g),1500,7000)*np.exp(-T(.02)*200)*.7,g);return norm(x,.4)   # 炉火
@snd
def rain(d,g):return norm(bp(rn(int(d*R),g),900,7500)+scatter(d,60,lambda g:np.sin(2*np.pi*g.uniform(700,2200)*T(.03))*np.exp(-T(.03)*130)*.5,g),.3)
if __name__=='__main__':
    if '--list' in sys.argv:print(' '.join(S));sys.exit()
    D=pathlib.Path(sys.argv[1]);J=json.loads((D/'sound.json').read_text());n=int(J['duration']*R);M=np.zeros((n+R*3,2))
    for k,c in enumerate(J['cues']):
        name,t0=c[0],c[1];d=c[2] if len(c)>2 and c[2] else 0;v=c[3] if len(c)>3 else 1;p=c[4] if len(c)>4 else 0
        if name not in S:sys.exit(f'没有这个声音：{name}。有：{" ".join(S)}')
        x=S[name](d,np.random.default_rng(k*77+5))*v
        if d>1:x=x*env(len(x),.12,.3)
        i=int(t0*R);x=x[:max(0,len(M)-i)];M[i:i+len(x),0]+=x*np.sqrt((1-p)/2)*1.2;M[i:i+len(x),1]+=x*np.sqrt((1+p)/2)*1.2
    # 小房间混响把各个声音粘到一起
    ir=np.random.default_rng(1).standard_normal((int(.45*R),2))*np.exp(-np.arange(int(.45*R))/R*11)[:,None];from scipy.signal import fftconvolve
    for q in(0,1):M[:,q]+=lp(fftconvolve(M[:,q],ir[:,q])[:len(M)],3200)*.018
    M=np.tanh(M*1.15)*.89;M=M[:n];M[-int(.25*R):]*=np.linspace(1,0,int(.25*R))[:,None]
    with wave.open(str(D/'sound.wav'),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((M*32767).astype('<i2').tobytes())
    rms=[20*np.log10(np.sqrt((M[i:i+R]**2).mean())+1e-6) for i in range(0,n,R)];print('每秒响度dB:',' '.join(f'{x:.0f}' for x in rms),'峰值',round(float(np.abs(M).max()),2))
