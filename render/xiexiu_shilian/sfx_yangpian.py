import numpy as np,subprocess,sys
S=48000; N=int(27.0*S); out=np.zeros(N); rng=np.random.default_rng(1)
def ld(n,ss=0): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'sounds/{n}.ogg','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def put(x,t,g):
    i=int(t*S); x=x[:max(0,N-i)]; out[i:i+len(x)]+=g*x/(np.abs(x).max()+1e-9)
t=lambda d:np.arange(int(d*S))/S
bed=ld('amb_outdoor_1'); bed=np.tile(bed,N//len(bed)+1)[:N].copy(); bed*=np.sqrt(.04**2/(np.mean(bed**2)+1e-12))
bird=ld('amb_birds_1'); bird=np.tile(bird,N//len(bird)+1)[:N]; bird=bird*(.03/np.sqrt(np.mean(bird**2)+1e-12)); bed+=bird

e=np.ones(N); T=np.arange(N)/S; e[(T<10.0)]=.35; e[(T>15)&(T<16.2)]=.05; e[(T>19.6)&(T<23.8)]=.12; e=np.convolve(e,np.ones(2400)/2400,'same'); out+=bed*e
def dong(t0,g=.8,f0=46): u=t(1.7); put(np.sin(2*np.pi*(150*np.exp(-u*18)+f0)*u)*np.exp(-u*3.2),t0,g)
def choir(t0,d,g,f=196.): # 排场的和声
    u=t(d); x=sum(np.sin(2*np.pi*f*k*u*(1+.0015*q)+q)*w for k,w in((1,1),(1.5,.7),(2,.55),(2.5,.35),(3,.25)) for q in range(3)); put(x*np.minimum(1,u*5)*np.minimum(1,(d-u)*9),t0,g)
def whoosh(t0,d,g): u=t(d); x=rng.normal(size=len(u)); x=np.convolve(x,np.ones(24)/24,'same'); put(x*np.sin(np.pi*u/d)**2,t0,g)
choir(0,3.7,.22); choir(6.2,2.7,.22); choir(9.0,1.0,.22)
for a in (0.02,6.2,9.0): whoosh(a,.4,.3)
for a in (1.6,7.4): dong(a,.75); put(ld('bell_1'),a,.3)
for i,a in enumerate((3.9,4.06,4.22,4.38)): put(ld('punch_heavy_%d'%(i%3+1)),a,.6); dong(a,.35,60)
u=t(.5); put(rng.normal(size=len(u))*np.exp(-u*9)*np.sin(u*900),10.0,.25) # 排场被掐断
dong(14.8,.85); put(ld('punch_heavy_1'),14.8,.5)
u=t(.4); put(np.sin(2*np.pi*(90+60*u/.4)*u)*np.sin(np.pi*u/.4),16.3,.3) # 下蹲
whoosh(16.72,.7,.75)
u=t(1.35); f=1500*np.exp(-u*1.05); put(np.sin(2*np.pi*np.cumsum(f)/S)*np.minimum(1,u*4)*.9,17.62,.16) # 掉下来的哨音
dong(19.0,.95); put(ld('body_fall_1'),19.0,.9); put(ld('punch_heavy_2'),19.0,.6)
put(ld('wood_heavy_1'),19.76,.9); dong(19.76,.5,80)
u=t(.12); [put(np.sin(2*np.pi*3900*u)*np.sin(np.pi*u/.12)*np.sign(np.sin(2*np.pi*38*u)),x,.05) for x in (21.3,21.5,22.0,23.65)] # 虫叫
put(ld('cloth_1'),24.4,.25); whoosh(25.0,1.9,.12)
import wave; out=np.tanh(out*1.1); wv=wave.open('snd.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(S); wv.writeframes((out*30000).astype('<i2').tobytes()); wv.close(); print(np.abs(out).max(),[round(20*np.log10(np.sqrt(np.mean(out[int(a*S):int((a+1)*S)]**2))+1e-9),1) for a in range(27)])
