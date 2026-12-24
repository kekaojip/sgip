import numpy as np,subprocess,wave
S=48000; N=int(31.6*S); out=np.zeros(N); rng=np.random.default_rng(1)
D='/home/claude/lengxiaohuagen-/lengxiaohua-3d/engine/sounds/'
def ld(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+n+'.ogg','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def put(x,t,g):
    i=int(t*S); x=x[:max(0,N-i)]; out[i:i+len(x)]+=g*x/(np.abs(x).max()+1e-9)
t=lambda d:np.arange(int(d*S))/S
def note(f,t0,g,d=.16,k=14): u=t(d); put((np.sin(2*np.pi*f*u)+.35*np.sin(4*np.pi*f*u)+.15*np.sin(6*np.pi*f*u))*np.exp(-u*k)*np.minimum(1,u*400),t0,g)
def whoosh(t0,d,g,n=24): u=t(d); x=np.convolve(rng.normal(size=len(u)),np.ones(n)/n,'same'); put(x*np.sin(np.pi*u/d)**2,t0,g)
def dong(t0,g,f0=70): u=t(.9); put(np.sin(2*np.pi*(160*np.exp(-u*18)+f0)*u)*np.exp(-u*5),t0,g)
bed=np.zeros(N)
for n,a in (('amb_outdoor_1',.035),('amb_birds_1',.028)): x=ld(n); x=np.tile(x,N//len(x)+1)[:N]; bed+=x*a/np.sqrt(np.mean(x**2)+1e-12)
T=np.arange(N)/S; e=np.ones(N); e[(T>5.6)&(T<24.1)]=0; e[(T>26.45)&(T<26.6)]=.2; e=np.convolve(e,np.ones(2400)/2400,'same'); out+=bed*e
# 斗掌门的背景小曲：自己写的，五声音阶
P=[392,440,523,587,659,587,523,440]; [note(P[i%8]*(1 if i%16<8 else .75),i*.18,.045 if q<5.5 else .10,.15) for i in range(35) for q in [i*.18] if q<6.2]
put(ld('paper_2'),.42,.35); [note(f,.5+i*.09,.16,.14) for i,f in enumerate((523,466,392))] # 要不起
[put(ld('paper_%d'%(1+i%5)),a,.10) for i,a in enumerate((1.05,1.95,3.45,4.6))]
u=t(.16); put(np.sin(2*np.pi*np.cumsum(420+260*u/.16)/S)*np.sin(np.pi*u/.16),1.0,.10) # 眼睛斜过去
u=t(.5); x=rng.normal(size=len(u)); x=np.convolve(x,np.ones(60)/60,'same'); put(x*(1+.9*np.sign(np.sin(2*np.pi*(34-30*u)*u)))*np.exp(-u*4),2.56,.40); whoosh(2.54,.34,.30); put(ld('creak_1')[:int(.5*S)],2.86,.22) # 滚轮
note(196,5.15,.12,.5,6)
# 惨败
dong(6.3,.75); put(ld('punch_heavy_1'),6.3,.35); [note(f,6.42+i*.20,.17,.32,6) for i,f in enumerate((392,370,349,294))]; [put(ld('coins_%d'%(i+1)),6.9+i*.12,.16) for i in range(3)]
note(880,7.62,.18); note(1175,7.72,.16); whoosh(8.45,.5,.10); put(ld('wood_mid_1'),9.18,.45); note(1319,9.2,.20,.2); note(1760,9.27,.16,.3); whoosh(9.7,.5,.35)
out[int(10.18*S):int(24.08*S)]=0
# 再看一个：全场点头，衣服窸窣；想起来了
[put(ld('cloth_%d'%(1+i%4)),25.26+i*.31,.32) for i in range(2)]; [note(330,25.3+i*.31,.10,.12) for i in range(2)]; note(988,25.80,.16,.5,7); u=t(.25); put(np.sin(2*np.pi*np.cumsum(1500-1000*u/.25)/S)*np.sin(np.pi*u/.25),25.95,.06)
# 唰，落座
whoosh(26.46,.4,.8,10); r=np.random.RandomState(8); 
for j in range(9):
    for i in range(3): put(ld('soft_drop_%d'%(1+(i+j)%4)),26.62+.034*j+.14*r.rand(),.26)
[put(ld('step_stone_%d'%(1+i%5)),26.55+i*.10,.35) for i in range(6)]; dong(26.76,.35); put(ld('step_stone_3'),27.12,.45)
[note(1600,a,.05,.05,60) for a in (27.70,28.13)] # 偷偷睁眼
# 感动：小提琴似的一句，自己写的
def vio(f,t0,d,g): u=t(d); ph=2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*5.6*u)*np.minimum(1,u*3)))/S; put(sum(np.sin(k*ph)/k**1.3 for k in range(1,8))*np.minimum(1,u*9)*np.minimum(1,(d-u)*8),t0,g)
[vio(f,a,d,.15) for f,a,d in ((440,28.68,.62),(523,29.22,.62),(494,29.76,.5),(440,30.18,.42),(392,30.52,1.05))]; [vio(f,28.68,2.9,.045) for f in (220,262,330)]
whoosh(28.68,.25,.28); [note(f,29.1+i*.13,.05,.5,7) for i,f in enumerate((1568,2093,2637))]
for x in (29.15,29.40,29.55,29.85,30.1): u=t(.4); put(np.sin(2*np.pi*np.cumsum(500+500*u/.4)/S)*np.sin(np.pi*u/.4)**2,x,.05) # 魂飘起来
out=np.tanh(out*1.1); w=wave.open('/tmp/snd_d1.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((out*30000).astype('<i2').tobytes()); w.close(); print([round(20*np.log10(np.sqrt(np.mean(out[int(a*S):int((a+1)*S)]**2))+1e-9)) for a in range(31)])
