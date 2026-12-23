import numpy as np,subprocess,sys
S=48000; N=int(28.2*S); out=np.zeros(N); rng=np.random.default_rng(1)
def ld(n,ss=0): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'sounds/{n}.ogg','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def put(x,t,g):
    i=int(t*S); x=x[:max(0,N-i)]; out[i:i+len(x)]+=g*x/(np.abs(x).max()+1e-9)
t=lambda d:np.arange(int(d*S))/S
bed=ld('amb_outdoor_1'); bed=np.tile(bed,N//len(bed)+1)[:N].copy(); bed*=np.sqrt(.04**2/(np.mean(bed**2)+1e-12))
bird=ld('amb_birds_1'); bird=np.tile(bird,N//len(bird)+1)[:N]; bird=bird*(.03/np.sqrt(np.mean(bird**2)+1e-12)); bed+=bird


e=np.ones(N); T=np.arange(N)/S; e[(T>2.8)&(T<9.8)]=.12; e[(T>9.8)&(T<12.6)]=.45; e[(T>15.4)&(T<17.9)]=.2; e[(T>17.9)&(T<19.9)]=.6; e[(T>19.9)&(T<21.4)]=.0; e=np.convolve(e,np.ones(2400)/2400,'same'); out+=bed*e
def dong(t0,g=.8,f0=46): u=t(1.7); put(np.sin(2*np.pi*(150*np.exp(-u*18)+f0)*u)*np.exp(-u*3.2),t0,g)
def choir(t0,d,g,f=196.): # 排场的和声
    u=t(d); x=sum(np.sin(2*np.pi*f*k*u*(1+.0015*q)+q)*w for k,w in((1,1),(1.5,.7),(2,.55),(2.5,.35),(3,.25)) for q in range(3)); put(x*np.minimum(1,u*5)*np.minimum(1,(d-u)*9),t0,g)
def whoosh(t0,d,g): u=t(d); x=rng.normal(size=len(u)); x=np.convolve(x,np.ones(24)/24,'same'); put(x*np.sin(np.pi*u/d)**2,t0,g)

def thunder(t0,g): u=t(1.9); x=rng.normal(size=len(u)); x=np.cumsum(x-x.mean()); x-=np.convolve(x,np.ones(2400)/2400,'same'); put(x*np.exp(-u*2.1)*(1+.5*np.sin(u*23)),t0,g)
def tick(t0,g=.2,f=1500): u=t(.05); put(np.sin(2*np.pi*f*u)*np.exp(-u*90),t0,g)
# ---- 仙鹤破案：每破一步，鼓点重一层，弦往上爬半格 ----
def heart(t0,g): [put(np.sin(2*np.pi*(58-10*(t(.22)/.22))*t(.22))*np.exp(-t(.22)*14),t0+d,g*q) for d,q in ((0,1),(.24,.7))]
def pad(t0,d,f,g): u=t(d); x=sum(np.sin(2*np.pi*f*r*u*(1+.002*q)+q)/(r) for r in (1,2,3) for q in range(2)); put(x*(1+.25*np.sin(2*np.pi*6*u))*np.minimum(1,u*4)*np.minimum(1,(d-u)*30),t0,g)
put(ld('bowl_1'),.15,.25); tick(1.3,.1,900)
for i,(a,f,gg) in enumerate(((2.8,110,.45),(5.0,116.5,.6),(7.2,123.5,.8))): dong(a,gg,48-3*i); whoosh(max(0,a-.25),.4,.12+.08*i); pad(a,2.2 if i<2 else 2.55,f,.10+.05*i); [heart(a+.55+.62*q,.18+.10*i) for q in range(3)]
u=t(.55); x=np.sin(2*np.pi*np.cumsum(np.interp(u,[0,.12,.4,.55],[640,980,900,560]))/S)*np.sign(np.sin(2*np.pi*31*u)); put(np.convolve(x,np.ones(6)/6,'same')*np.sin(np.pi*u/.55)**.6,7.3,.13) # 真鹤叫一声
tick(10.3,.10,1200); tick(12.2,.08,700)
# ---- 飞粥 ----
choir(15.4,2.45,.30); u=t(2.4); put(np.sin(2*np.pi*(180+190*(u/2.4)**2)*u)*(u/2.4)**1.5,15.45,.12); whoosh(17.0,1.0,.35)
dong(18.08,.8); put(ld('bowl_2'),18.1,.6); put(ld('pot_1'),18.12,.35)
def blub(t0,g): u=t(.13); put(np.sin(2*np.pi*np.cumsum(220+500*(u/.13)**2)/S)*np.sin(np.pi*u/.13),t0,g)
[blub(18.7+q,.08) for q in (0,.33,.8)]; tick(20.4,.10,900)
blub(21.45,.3); blub(21.6,.2); [blub(23.7+.41*q+.1*(q%3),.09) for q in range(10)]
u=t(4.6); x=rng.normal(size=len(u)); put(np.convolve(x,np.ones(40)/40,'same')*np.minimum(1,u*3)*np.minimum(1,(4.6-u)*3)*(1+.3*np.sin(u*2.6)),23.6,.12)
[whoosh(23.75+1.14*q,.55,.10) for q in range(4)] # 筷子划两下
import wave; out=np.tanh(out*1.1); wv=wave.open('snd_he.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(S); wv.writeframes((out*30000).astype('<i2').tobytes()); wv.close(); print(np.abs(out).max(),[round(20*np.log10(np.sqrt(np.mean(out[int(a*S):int((a+1)*S)]**2))+1e-9),1) for a in range(28)])
