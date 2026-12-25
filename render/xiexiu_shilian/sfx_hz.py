"""好感片子的音效：每场一个环境声打底，动作响一下。时间跟着 b_hz.json 走"""
import numpy as np,subprocess,json,wave,sys,os
S=48000; B=[0]+[x['end'] for x in json.load(open('b_hz.json'))['shots']]; N=int(B[-1]*S); out=np.zeros(N); rng=np.random.default_rng(3); _c={}
def ld(n):
    if n not in _c: _c[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'sounds/{n}.ogg','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    return _c[n]
u_=lambda d:np.arange(int(d*S))/S
def put(x,i,t,g):
    k=int((B[i]+t)*S); x=np.asarray(x,float)[:max(0,N-k)]; out[k:k+len(x)]+=g*x/(np.abs(x).max()+1e-9)
def s(n,i,t,g=.3): put(ld(n),i,t,g)
def steps(i,a,b,k='dirt',g=.13,dt=.30): [s(f'step_{k}_{1+q%3}',i,a+q*dt,g*(1 if q%2 else .8)) for q in range(int((b-a)/dt))]
def noise(d,w): x=rng.normal(size=int(d*S)); c=np.cumsum(np.concatenate([[0],x])); y=(c[w:]-c[:-w])/w; return y
def whoosh(i,t,d=.4,g=.15,w=30): y=noise(d,w); put(y*np.sin(np.pi*np.arange(len(y))/len(y))**2,i,t,g)
def dong(i,t,g=.4,f0=70): u=u_(1.2); put((np.sin(2*np.pi*(120*np.exp(-u*16)+f0)*u)+.5*np.sin(2*np.pi*(260*np.exp(-u*9)+2.6*f0)*u))*np.exp(-u*4),i,t,g)
def tick(i,t,f=900,g=.10): u=u_(.09); put(np.sin(2*np.pi*f*u)*np.exp(-u*45),i,t,g)
def gun(i,d0,d1,per=.24,hold=.45): [tick(i,hold+per*(k+1),620*2**(k/9),.13) for k in range(d1-d0)] # 天数每翻一天，音高一格
def ding(i,t,f=1180,g=.12): u=u_(1.1); put((np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*f*2.01*u))*np.exp(-u*5),i,t,g)
def thunder(i,t,g=.6,d=2.6): u=u_(d); x=np.cumsum(rng.normal(size=len(u))); c=np.convolve(x,np.ones(1500)/1500,'same'); y=(x-c)*np.exp(-u*1.9)*(1+.5*np.sin(u*21)); y[:2400]*=np.linspace(0,1,2400); put(y,i,t,g); put(noise(.30,6)*np.exp(-np.arange(int(.30*S)-5)/S*16),i,t,g*.5)
def clang(i,t,g=.22,k=0): s(f'metal_light_{1+k%3}',i,t,g)
def shh(i,t,g=.10): whoosh(i,t,.5,g,60)
# ---- 环境声 ----
def bed(a,b,x,rms):
    A,Z=int(B[a]*S),int(B[b]*S); y=np.tile(x,(Z-A)//len(x)+1)[:Z-A].copy(); y*=rms/np.sqrt(np.mean(y**2)+1e-12); n=min(9600,len(y)//2); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); out[A:Z]+=y
def wind(d,w=260,rate=.25): y=noise(d,w); t=np.arange(len(y))/S; return y*(.6+.4*np.sin(2*np.pi*rate*t))
OD,BI=ld('amb_outdoor_1'),ld('amb_birds_1')
bed(0,2,OD,.016); bed(0,2,wind(8,60),.004); bed(2,5,BI,.013); bed(2,5,OD,.010); bed(5,7,wind(8),.020); bed(7,9,BI,.009); bed(7,9,OD,.010)
def cric(d): t=np.arange(int(d*S))/S; return np.sin(2*np.pi*4200*t)*(np.sin(2*np.pi*28*t)>.2)*np.clip(np.sin(2*np.pi*.9*t)*3,0,1)
bed(9,10,cric(4),.005); bed(9,10,wind(8),.008); bed(10,12,wind(8),.018); bed(12,15,OD,.012); bed(12,15,wind(8),.007); bed(15,18,cric(4),.0035); bed(18,21,wind(9,420,.12),.022); bed(21,24,OD,.013); bed(21,24,BI,.007); bed(24,27,wind(9,200,.3),.034); bed(27,34,wind(9,420,.1),.018)
def drip(i,t): u=u_(.10); put(np.sin(2*np.pi*(900+1500*u/.1)*u)*np.exp(-u*38),i,t,.05)
[drip(i,t) for i,t in((27,1.2),(27,4.9),(28,5.6),(29,3.9),(30,1.5),(31,3.4),(33,2.6),(33,4.6))]
# ---- 动作 ----
steps(0,.2,3.0,'stone' if os.path.exists('sounds/step_stone_1.ogg') else 'dirt'); s('cloth_1',0,3.4,.10); ding(0,3.7)
s('paper_1',1,3.2,.2); s('plank_1',1,3.42,.14); s('coins_2',1,5.4,.25)
gun(2,1,4,.55,.5); steps(2,.2,3.2); ding(2,3.95); s('cloth_2',2,3.7,.08)
s('cloth_2',3,.8,.12); shh(3,2.9,.05); whoosh(3,4.45,.3,.22); s('cloth_3',3,4.5,.2)
s('cloth_1',4,.6,.12)
gun(5,4,8,.40,.5); steps(5,0,2.2); [steps(5,2.0+.15*q,3.1+.15*q,'dirt',.12,.22) for q in range(3)]; s('draw_knife_1',5,2.6,.3); s('draw_knife_2',5,2.9,.22); dong(5,2.95,.28)
s('metal_heavy_1',6,2.35,.35); s('metal_light_2',6,2.75,.2); s('coins_3',6,4.0,.3); s('coins_4',6,4.7,.25); s('coins_1',6,6.2,.25); [ding(6,q,1180-90*n,.08) for n,q in enumerate((1.8,2.65,2.95))]
gun(7,8,11,.5,.5); steps(7,0,2.2); steps(7,3.6,6.2); ding(7,2.05)
s('door_close_1',8,.10,.4); s('metal_heavy_2',8,.45,.35); s('latch_1',8,1.35,.4); [s('metal_light_%d'%(1+q%3),8,1.5+.25*q,.14) for q in range(5)]
steps(9,.2,2.3,'dirt',.09,.26); steps(9,3.5,5.6,'dirt',.12,.20); s('rustle_1',9,2.5,.08)
s('rock_1',10,.03,.5); s('rock_2',10,.18,.4); dong(10,.03,.4); gun(10,11,15,.42,.5); steps(10,.2,1.4,'dirt',.15,.18); s('cloth_4',10,2.3,.2); steps(10,2.2,3.6,'dirt',.12,.22)
[clang(11,.5+.55*n,.17,n) for n in range(12)]; [s('cloth_%d'%(1+q%4),11,.6+1.2*q,.14) for q in range(5)]; s('leather_1',11,2.2,.18)
s('bowl_1',12,.6,.15); s('bowl_2',12,3.1,.13); s('bowl_3',12,4.9,.12); s('drink_1',12,2.1,.06)
gun(13,15,16,.4,.5); steps(13,.1,2.3); s('rustle_2',13,3.1,.07)
s('bowl_1',14,.12,.2); steps(14,3.4,6.6,'dirt',.12,.36)
gun(15,16,18,.45,.5); s('creak_1',15,1.4,.22); s('step_wood_1' if os.path.exists('sounds/step_wood_1.ogg') else 'plank_1',15,2.4,.12); s('plank_2',15,3.6,.12); s('draw_knife_1',15,5.1,.32)
s('door_open_1',16,.1,.3); s('draw_knife_2',16,.9,.25); s('creak_2',16,1.5,.2); s('draw_knife_3',16,2.2,.25); dong(16,4.7,.25)
[clang(17,.30+.436*n,.24 if n<9 else .15,n) for n in range(17)]; [clang(17,.5+.436*n,.12,n+1) for n in range(1,17,2)]; s('soft_drop_1',17,1.7,.2); steps(17,1.9,5.6,'dirt',.09,.24)
gun(18,18,21,.42,.5); steps(18,0,2.4,'stone' if os.path.exists('sounds/step_stone_1.ogg') else 'dirt',.12); [whoosh(18,3.2+.35*i,1.1,.10,90) for i in range(4)]
[ding(19,1.0+.35*i,980+70*i,.06) for i in range(4)]
whoosh(20,.4,1.3,.20,90); dong(20,1.6,.2,90); whoosh(20,2.7,.45,.32,40); s('cloth_4',20,2.7,.2)
gun(21,21,25,.42,.5); [steps(21,.3+.07*q,8.6,'dirt',.05,.31+.013*q) for q in range(5)]
for a,b in((.55,2.6),(4.25,6.2)): steps(22,a,b,'dirt',.12,.30); [steps(22,a+.2+.06*q,b+.2,'dirt',.05,.29+.015*q) for q in range(5)]
gun(24,25,31,.36,.5); steps(24,.2,3.0,'dirt',.10); thunder(24,5.9,.22)
thunder(25,3.0,.75); thunder(25,4.85,.42); whoosh(25,3.2,.7,.25,30)
dong(26,5.1,.5,58); thunder(26,1.4,.12)
gun(27,31,32,.5,.5); steps(27,6.6,9.2,'dirt',.14,.36)
steps(28,0,2.6,'dirt',.15,.36); s('cloth_1',28,3.3,.12); tick(28,3.0,420,.08)
s('cloth_2',30,.5,.12); ding(30,2.6,740,.12)
ding(31,4.2,1180,.18); whoosh(31,4.3,.3,.15)
steps(32,.25,1.6,'dirt',.2,.15); u=u_(1.9); put(np.sin(2*np.pi*(180*u+260*u*u))*np.minimum(1,u*2)*np.minimum(1,(1.9-u)*3)+.5*np.sin(2*np.pi*(270*u+390*u*u))*np.minimum(1,u*2)*np.minimum(1,(1.9-u)*3),32,.7,.16); dong(32,2.05,.5); whoosh(32,2.0,1.2,.25,40)
gun(33,32,33,.3,3.4)
# 开头结尾收一下
out[:2400]*=np.linspace(0,1,2400); out[-24000:]*=np.linspace(1,0,24000); out=np.tanh(out*1.2)
w=wave.open(sys.argv[1] if len(sys.argv)>1 else 'snd_hz.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((out*30000).astype('<i2').tobytes()); w.close()
print(round(N/S,2),'秒 峰',round(float(np.abs(out).max()),2),'每镜响度',[round(20*np.log10(np.sqrt(np.mean(out[int(B[i]*S):int(B[i+1]*S)]**2))+1e-9)) for i in range(34)])
