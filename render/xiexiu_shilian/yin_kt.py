# -*- coding: utf-8 -*-
"""修仙公开课样片的音乐和音效，全部自己合成，外加 sounds/ 里的真录音。时间跟 ktt.py 走。python3 yin_kt.py 输出.wav"""
import sys,math,subprocess,wave,numpy as np
from ktt import T0,DUR,L,TOTAL
S=48000; N=int((TOTAL+.2)*S); MU=np.zeros((N,2)); FX=np.zeros((N,2)); rng=np.random.default_rng(3)
tt=lambda d:np.arange(int(d*S))/S
def put(x,t,g=1.,pan=0.,to=None,norm=True):
    B=FX if to is None else to; i=int(t*S)
    if i<0 or i>=N: return
    x=np.asarray(x,float)[:N-i]; x=x/(np.abs(x).max()+1e-9) if norm else x; B[i:i+len(x),0]+=g*x*math.cos((pan+1)*math.pi/4)*1.2; B[i:i+len(x),1]+=g*x*math.sin((pan+1)*math.pi/4)*1.2
_c={}
def ld(n,rate=1.):
    if n not in _c: _c[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'sounds/{n}.ogg','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=_c[n]; return x if rate==1 else np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
NM=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def hz(n): # 'D4' 'F#4'
    k=NM[n[0]]+(1 if '#' in n else -1 if 'b' in n else 0); return 440*2**((k+12*(int(n[-1])+1)-69)/12)
def env(u,d,a=.004,r=.05): return np.minimum(1,u/a)*np.clip((d-u)/r,0,1)
def pluck(f,d=.9,br=.5): # 拨弦：古筝、琵琶那一类
    p=int(S/f); n=int(d*S); b=rng.uniform(-1,1,p); b=np.convolve(b,np.ones(3)/3,'same')*(1-br)+b*br; o=np.zeros(n); k=0; q=b.copy()
    while k<n: m=min(p,n-k); o[k:k+m]=q[:m]; q=.996*(.5*q+.5*np.roll(q,1)); k+=p
    u=tt(d)[:n]; return o*np.exp(-u*2.2)*np.minimum(1,(d-u)*30)
def pizz(f,d=.32): u=tt(d); return (np.sin(2*np.pi*f*u)+.5*np.sin(4*np.pi*f*u)*np.exp(-u*18)+.25*np.sin(6*np.pi*f*u)*np.exp(-u*30))*np.exp(-u*13)*np.minimum(1,u*600)
def ep(f,d=.8): u=tt(d); return np.sin(2*np.pi*f*u+1.6*np.exp(-u*5)*np.sin(2*np.pi*f*2*u))*np.exp(-u*2.6)*env(u,d)
def sq(f,d=.12,duty=.25): u=tt(d); return np.where((u*f)%1<duty,1.,-1.)*env(u,d,.002,.02)*np.exp(-u*3)
def bell(f,d=1.6): u=tt(d); return sum(a*np.sin(2*np.pi*f*r*u)*np.exp(-u*k) for r,a,k in ((1,1,2.6),(2.76,.5,4),(5.4,.25,7),(8.9,.12,12)))
def flute(f,d): u=tt(d); v=1+.006*np.sin(2*np.pi*5.2*u)*np.minimum(1,u*3); return (np.sin(2*np.pi*f*np.cumsum(v)/S)+.22*np.sin(4*np.pi*f*np.cumsum(v)/S)+.04*rng.normal(size=len(u)))*env(u,d,.05,.09)
def choir(fs,d): u=tt(d); return sum(np.sin(2*np.pi*f*k*(1+.0018*q)*u+q*1.7)*w for f in fs for k,w in ((1,1),(2,.45),(3,.22),(4,.1)) for q in (-1,0,1))*np.minimum(1,u*3)*np.minimum(1,(d-u)*7)
def taiko(g=1.): u=tt(.9); return np.sin(2*np.pi*(120*np.exp(-u*22)/22*-1+52*u))*np.exp(-u*5.5)+.25*rng.normal(size=len(u))*np.exp(-u*60)
def wood(f=900): u=tt(.09); return np.sin(2*np.pi*f*u)*np.exp(-u*55)+.5*np.sin(2*np.pi*f*1.5*u)*np.exp(-u*70)
def shak(): u=tt(.06); return rng.normal(size=len(u))*np.exp(-u*60)
def noise(d,k): x=rng.normal(size=int(d*S)); return np.convolve(x,np.ones(k)/k,'same')
def whoosh(t,d,g,k=22,pan=0.): u=tt(d); put(noise(d,k)[:len(u)]*np.sin(np.pi*u/d)**2,t,g,pan)
def slide(t,d,a,b,g,wob=0.): u=tt(d); f=a*(b/a)**(u/d); f=f*(1+wob*np.sin(2*np.pi*7*u)); put(np.sin(2*np.pi*np.cumsum(f)/S)*env(u,d,.02,.05),t,g)
def dong(t,g=.8,f=46): # 手机喇叭放不出 50Hz，带一层中频敲击才听得见
    u=tt(1.8); x=np.sin(2*np.pi*(150*np.exp(-u*18)+f)*u)*np.exp(-u*4.5); put(np.tanh(x*2.2)*.7+.5*np.sin(2*np.pi*190*u)*np.exp(-u*14)+.35*noise(1.8,5)[:len(u)]*np.exp(-u*45),t,g*.62)
def gong(t,g=.6): u=tt(3.2); put(sum(np.sin(2*np.pi*f*u*(1+.012*np.exp(-u*3))+f)*np.exp(-u*k) for f,k in ((88,1.2),(131,1.5),(197,2.),(263,2.6),(351,3.4),(520,5))),t,g)
def tick(t,g=.2,f=1500): put(np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*90),t,g)
def seq(s,t0,bpm,ins,g,t1=1e9,pan=0.,hold=1.,to=MU): # '音/拍 音/拍'，- 是停
    b=60/bpm; t=t0
    for w in s.split():
        n,k=w.split('/'); k=float(k)
        if t>=t1: break
        if n!='-': [put(ins(hz(q)) if ins in (pluck,pizz) else ins(hz(q),max(.08,k*b*hold)),t,g,pan,to) for q in n.split('+')]
        t+=k*b
    return t
def loop(s,t0,t1,*a,**k):
    t=t0
    while t<t1-.05: t=seq(s,t,*a,t1=t1,**k)
def cutm(t,d=.04): i=int(t*S); n=int(d*S); MU[i-n:i]*=np.linspace(1,0,n)[:,None] # 音乐在这一刻一刀掐掉（先写好的才会被掐）
def bed(n,t0,t1,g): x=ld(n); m=int((t1-t0)*S); x=np.tile(x,m//len(x)+1)[:m]; x=x/(np.sqrt(np.mean(x**2))+1e-9)*g; e=np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/2400); put(x*e,t0,1.,0,FX,False)

a=lambda n,q=0.:T0[n]+q
z=lambda n,q=0.:T0[n]+DUR[n]+q
# ================= 长老说话：闷长号，按普通话四声走调 =================
SD={'看黑板':'413','御剑飞行，送分题':'4412 412','这三条，年年考':'412 223','韩立':'24','你上来，给大家演示一下':'342 3413424','好，坐下':'3 44','他错在哪儿了？':'14435','没人说？':'221','那我点名了':'43325','你们看看人家':'354521','下课':'44','下节课，讲降落':'424 344'}
def wa(tone,d,f0): # 一个字
    u=tt(d); q=u/d; c={'1':1.12+0*q,'2':.84+.34*q,'3':.86-.20*np.sin(np.pi*np.minimum(1,q*1.15)),'4':1.24-.48*q,'5':.86-.06*q}[tone]; f=f0*c*(1+.012*np.sin(2*np.pi*5.5*u)); ph=2*np.pi*np.cumsum(f)/S
    F1=360+520*np.sin(np.pi*np.minimum(1,q*1.05))**1.3; F2=F1*2.3+260; x=0
    for k in range(1,26): h=k*f; x=x+np.sin(k*ph+k*.7)/k**.45*(np.exp(-((h-F1)/170)**2)+.55*np.exp(-((h-F2)/260)**2)+.06)*(h<9000)
    return (x+.03*rng.normal(size=len(u))*np.abs(np.sin(ph/2)))*env(u,d,.022,.06)
def shuo(n,g=.27,f0=150):
    for A,B,t in [c for m,_,C in L if m==n for c in C]:
        s=SD[t]; k=len(s.replace(' ',''))+.8*s.count(' '); st=(B-A-.30)/k; st=min(st,.27); p=T0[n]+A
        for i,ch in enumerate(s):
            if ch==' ': p+=st*.8; continue
            w=st*(1.45 if i==len(s)-1 else .98); put(wa(ch,w,f0*(1.03-.02*(i%3))),p,g*(1. if ch!='5' else .75),.12); p+=st
        assert p<T0[n]+B+.15,(t,p-T0[n],B)
for n in ('kai','ban','jiao','zuo','wen','dian','shou','xia'): shuo(n)
# ================= 环境 =================
bed('amb_outdoor_1',0,TOTAL,.022); bed('amb_birds_1',0,TOTAL,.020)
def feng(t0,t1,g): m=int((t1-t0)*S); x=np.convolve(rng.normal(size=m),np.ones(70)/70,'same'); x=x/np.sqrt(np.mean(x**2)); u=np.arange(m)/S; put(x*(.6+.4*np.sin(2*np.pi*.27*u+1)*np.sin(2*np.pi*.11*u))*np.clip(np.minimum(u,(t1-t0)-u)/.6,0,1)*g,t0,1.,0,FX,False)
feng(a('fei',-.2),a('wen',.5),.034); feng(0,TOTAL,.008)
# ================= 音乐：上课的小调子，人一掉就断 =================
seq('D4/1 F#4/.5 A4/.5 B4/1 A4/1 F#4/1 E4/.5 F#4/.5 D4/2 E4/1 F#4/.5 A4/.5 B4/1 D5/1 B4/1 A4/.5 F#4/.5 E4/2 D4/1 F#4/.5 A4/.5 B4/1 A4/1 D5/1 B4/.5 A4/.5 F#4/2',.15,104,pluck,.105,a('fei',2.25),-.25)
seq('D3/1 A3/1 F#3/1 A3/1 G3/1 B3/1 D3/1 A3/1 A3/1 E3/1 B3/1 F#3/1 G3/1 B3/1 A3/1 E3/1 D3/1 A3/1 G3/1 B3/1 D3/1 A3/1',.15,104,pizz,.085,a('fei',2.25),.2)
cutm(a('fei',2.32),.05)
# ================= 动静 =================
for t,g in ((.52,.34),(.74,.40)): put(ld('wood_mid_2',1.25),a('kai',t),g,.25)
for i in range(3): put(ld('wood_mid_1',1.35+.05*i),a('ban',.55+.7*i),.30,.25); put(ld('paper_1',1.6),a('ban',.62+.7*i),.05,.25)
put(pizz(hz('B5')),a('jiao',.56),.20); put(pizz(hz('F5')),a('jiao',.68),.16); [whoosh(a('jiao',1.02+.08*i),.42,.10,7,p) for i,p in enumerate((-.5,.5))]; put(bell(1568,.7),a('jiao',1.18),.05)
def jm(t0,t1,g,f=440,up=0.): u=tt(t1-t0); w=f*(1+.012*np.sin(2*np.pi*3.1*u)); w=w*(1+up*np.clip((u-.0)/.5,0,1)); ph=2*np.pi*np.cumsum(w)/S; put((np.sin(ph)+.4*np.sin(2.01*ph)+.22*np.sin(3.98*ph))*(.75+.25*np.sin(2*np.pi*7*u))*np.clip(np.minimum(u,(t1-t0)-u)/.18,0,1),t0,g,.1)
F0=a('fei',2.3+.42)
whoosh(a('fei',-.05),.9,.22,12,.1); put(ld('draw_knife_1'),a('fei',.0),.16); jm(a('fei',.1),z('fei'),.045)
tick(a('fei',2.32),.16,1900); tick(a('fei',2.44),.12,1500)
u=tt(1.5); put(np.sin(2*np.pi*np.cumsum(1500*(210/1500)**(u/1.5))/S)*np.minimum(1,u*40)*(1-u/1.5)**1.2,F0,.20); whoosh(F0,.5,.16,6)
u=tt(.9); put(np.sin(2*np.pi*(230+60*np.exp(-u*3)*np.sin(2*np.pi*22/6.28*u))*u)*np.exp(-u*4.5),F0+.02,.13); put(ld('metal_light_2'),F0+.02,.08)
x=ld('soft_drop_2',.8); put(np.convolve(x,np.ones(60)/60,'same'),F0+2.0,.20); put(np.convolve(noise(.7,40),np.ones(20)/20,'same')*np.exp(-tt(.7)*6),F0+2.02,.12) # 很远的一声噗
put(np.sin(2*np.pi*np.cumsum(420+170*np.minimum(1,tt(.4)/.35))/S)*env(tt(.4),.4,.05,.12),F0+1.5,.06,.1) # 剑往下看，嗯？
for i,(q,p) in enumerate(zip((0,.06,.10,.17,.22,.30),(-.5,.5,-.7,-.2,.2,.7))): put(pizz(hz(('A4','G4','F#4','E4','D4','B3')[i])),a('wen',1.78+q),.17,p); put(ld('cloth_%d'%(1+i%4),1.2),a('wen',1.76+q),.10,p)
for i,(q,p) in enumerate(zip((0,.05,.09,.13,.20,.33),(-.5,.5,-.7,-.2,.2,.7))): put(ld('wood_mid_%d'%(1+i%3),1.1+.06*i),a('dian',2.22+q),.24,p); put(ld('cloth_%d'%(1+i%4),1.1),a('dian',2.02+q),.10,p)
whoosh(a('shou',.0),.8,.22,9,.4); jm(a('shou',.05),z('shou'),.045,494); put(ld('metal_light_1'),a('shou',.98),.13); put(bell(1976,1.2),a('shou',1.0),.10); [put(ld('metal_light_3',1.3),a('shou',1.16+.13*i),.05) for i in range(4)]; [put(pizz(hz(n)),a('shou',1.28+.04*i),.09,p) for i,(n,p) in enumerate(zip(('D5','E5','F#5','A5','B5','D6'),(-.5,.5,-.7,-.2,.2,.7)))]
def ling(t,d,g): # 老式电铃
    u=tt(d); m=(np.sin(2*np.pi*13*u)>-.2).astype(float); m=np.convolve(m,np.ones(240)/240,'same'); put(sum(k*np.sin(2*np.pi*f*u) for f,k in ((1870,1),(2510,.6),(3760,.45),(5210,.2)))*m*np.clip(np.minimum(u*30,(d-u)*7),0,1),t,g,-.35)
ling(z('shou',-.12),.62,.085); ling(a('xia',1.08),.60,.050)
put(ld('rock_1',1.2),a('xia',.95),.16,.5); put(ld('rock_2',1.3),a('xia',1.3),.14,.5); put(ld('step_dirt_2'),a('xia',1.55),.14,.5)
put(pizz(hz('F5')),a('xia',2.55),.13,.5); tick(a('xia',2.95),.09,1700)
u=tt(1.0); put(np.sin(2*np.pi*np.cumsum(620*(230/620)**(u/1.))/S)*env(u,1.,.08,.2),a('xia',3.55),.10,.5); put(ld('rock_3',1.4),a('xia',4.5),.10,.5); put(np.convolve(ld('soft_drop_1',.8),np.ones(60)/60,'same'),a('xia',4.95),.13,.4)
# ================= 合 =================
def rev(x,g=.16): # 山谷里的一点回声
    o=x.copy()
    for d,k in ((.047,.5),(.093,.35),(.171,.28),(.29,.2)): i=int(d*S); o[i:]+=g*k*x[:-i,::-1]
    return o
M=rev(MU,.3)*2.1+rev(FX,.2); M=np.tanh(M*1.1); M=M/np.abs(M).max()*.92; e=np.ones(N); q=int(.35*S); e[-q:]=np.linspace(1,0,q); M*=e[:,None]
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(S); w.writeframes((M*32767).astype(np.int16).tobytes()); w.close(); print('好了',N/S)
