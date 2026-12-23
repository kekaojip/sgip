import numpy as np,subprocess,sys
S=48000; N=int(34.0*S); out=np.zeros(N); rng=np.random.default_rng(1)
def ld(n,ss=0): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'sounds/{n}.ogg','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def put(x,t,g):
    i=int(t*S); x=x[:max(0,N-i)]; out[i:i+len(x)]+=g*x/(np.abs(x).max()+1e-9)
t=lambda d:np.arange(int(d*S))/S
bed=ld('amb_outdoor_1'); bed=np.tile(bed,N//len(bed)+1)[:N].copy(); bed*=np.sqrt(.04**2/(np.mean(bed**2)+1e-12))
bird=ld('amb_birds_1'); bird=np.tile(bird,N//len(bird)+1)[:N]; bird=bird*(.03/np.sqrt(np.mean(bird**2)+1e-12)); bed+=bird


e=np.ones(N); T=np.arange(N)/S; e[(T<7.6)]=.25; e[(T>5.2)&(T<7.6)]=.0; e[(T>9.0)&(T<11.4)]=.12; e[(T>15.4)&(T<16.4)]=.1; e[(T>31.3)&(T<31.9)]=0; e=np.convolve(e,np.ones(2400)/2400,'same'); out+=bed*e
def dong(t0,g=.8,f0=46): u=t(1.7); put(np.sin(2*np.pi*(150*np.exp(-u*18)+f0)*u)*np.exp(-u*3.2),t0,g)
def choir(t0,d,g,f=196.): # 排场的和声
    u=t(d); x=sum(np.sin(2*np.pi*f*k*u*(1+.0015*q)+q)*w for k,w in((1,1),(1.5,.7),(2,.55),(2.5,.35),(3,.25)) for q in range(3)); put(x*np.minimum(1,u*5)*np.minimum(1,(d-u)*9),t0,g)
def whoosh(t0,d,g): u=t(d); x=rng.normal(size=len(u)); x=np.convolve(x,np.ones(24)/24,'same'); put(x*np.sin(np.pi*u/d)**2,t0,g)

def thunder(t0,g): u=t(1.9); x=rng.normal(size=len(u)); x=np.cumsum(x-x.mean()); x-=np.convolve(x,np.ones(2400)/2400,'same'); put(x*np.exp(-u*2.1)*(1+.5*np.sin(u*23)),t0,g)
def tick(t0,g=.2,f=1500): u=t(.05); put(np.sin(2*np.pi*f*u)*np.exp(-u*90),t0,g)
u=t(5.2); put((np.sin(2*np.pi*55*u)+.6*np.sin(2*np.pi*82.6*u)+.4*np.sin(2*np.pi*58.3*u))*np.minimum(1,u*2)*np.minimum(1,(5.2-u)*4),0,.22)
for a,g in ((.15,.8),(1.5,.6),(4.0,.6)): thunder(a,g)
dong(5.2,.85); u=t(1.75); put(np.sin(2*np.pi*(220+140*(u/1.75)**2)*u)*(u/1.75)**1.5,5.75,.2) # 越来越紧，7.5 秒突然没了
for x in (9.3,9.5): u=t(.12); put(np.sin(2*np.pi*3900*u)*np.sin(np.pi*u/.12)*np.sign(np.sin(2*np.pi*38*u)),x,.05)
put(ld('cloth_1'),9.8,.25); tick(10.25,.12,900)
put(ld('leather_1'),11.6,.35); choir(13.6,1.8,.22); dong(13.6,.6); whoosh(13.6,.4,.3)
choir(15.4,.95,.26,262.); put(ld('cloth_2'),16.3,.6)
u=t(.5); put(np.sin(2*np.pi*np.cumsum(392-150*(u/.5))/S)*np.exp(-u*4),16.75,.28) # 泄气
[put(ld('paper_%d'%(i%5+1)),18.3+.55*i,.22) for i in range(3)]
[put(ld('creak_%d'%(i%2+1)),20.1+.9*i,.28) for i in range(3)]; whoosh(20.0,2.6,.1)
u=t(1.6); put(sum(np.sin(2*np.pi*f*u) for f in (523,659,784))*np.minimum(1,u*3)*np.exp(-u*1.2),22.8,.12) # 符文发光
u=t(1.); x=rng.normal(size=len(u)); put(np.convolve(x,np.ones(8)/8,'same')*np.sin(np.pi*u)**.6*(1+.4*np.sin(u*40)),23.35,.3); dong(24.35,.7); put(ld('wood_heavy_1'),24.35,.4)
u=t(.9); put(np.sin(2*np.pi*(1100+500*np.sin(u*9))*u)*np.exp(-u*5),26.4,.05)
put(ld('metal_heavy_1'),31.35,.35); u=t(1.2); put(np.sin(2*np.pi*(62-14*u)*u*1.0)*np.sin(np.pi*u/1.2)*(1+.6*np.sin(2*np.pi*17*u)),31.3,.75) # 石头磨着睁眼
dong(31.95,.5,40)
import wave; out=np.tanh(out*1.1); wv=wave.open('snd_geng.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(S); wv.writeframes((out*30000).astype('<i2').tobytes()); wv.close(); print(np.abs(out).max(),[round(20*np.log10(np.sqrt(np.mean(out[int(a*S):int((a+1)*S)]**2))+1e-9),1) for a in range(34)])
