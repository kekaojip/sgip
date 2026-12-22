"""怪谈配乐与音效 2：立体声、带空间混响、有旋律。全部代码合成，没有外部素材。"""
import numpy as np, subprocess, wave
SR=44100; _r=np.random.default_rng(9)
def t_(d): return np.arange(int(d*SR))/SR
def nz(n): return _r.normal(0,1,n)
def band(x,lo=0,hi=20000,o=4):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)+1e-9; H=1/(1+(f/hi)**o)
    if lo: H=H/(1+(lo/f)**o)
    return np.fft.irfft(X*H,len(x))
def norm(x): return x/(np.abs(x).max()+1e-9)
def conv(x,h):
    n=len(x)+len(h)-1; N=1<<int(np.ceil(np.log2(n))); return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)[:n]
_IR={}
def space(x,secs=2.6,wet=.35,pan=0.,dark=3200):
    """单声道 -> 立体声 + 空间。secs 越长地方越空：屋里 .7，院子 1.6，梦里 3.5"""
    k=(secs,dark)
    if k not in _IR:
        t=t_(secs); e=np.exp(-t*6.9/secs); e[:int(.012*SR)]=0; h=[band(nz(len(t))*e,90,dark,2) for _ in(0,1)]; _IR[k]=[v/np.sqrt((v**2).sum()) for v in h]
    out=[]
    for i,h in enumerate(_IR[k]):
        w=conv(x,h); g=np.sqrt(.5*(1+(pan if i else -pan))); d=np.zeros(len(w)); d[:len(x)]=x*g*1.2; out.append(d*(1-wet*.5)+w*wet)
    return np.array(out)
def env(n,a,r): t=np.arange(n)/SR; d=n/SR; return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
# —— 乐器
def pluck(f,d=5.,slide=0.):      # 低音拨弦，近似古琴；slide=起音时从偏几个半音滑进来
    n=int(d*SR); p=int(SR/f); b=band(nz(p*4),0,1900)[:p]; y=np.zeros(n); y[:p]=b*np.hanning(p)**.2
    buf=y[:p].copy(); k=.9965**(110/f)
    for i in range(p,n-p,p): nb=k*(.5*buf+.25*np.roll(buf,1)+.25*np.roll(buf,-1)); y[i:i+p]=nb; buf=nb
    if slide:
        t=np.arange(n)/SR; r=2**(slide*np.exp(-t*9)/12); idx=np.cumsum(r); y=np.interp(np.clip(idx,0,n-1),np.arange(n),y)
    body=band(y,120,420,2)*.8; return norm((y+body)*env(n,.002,.6))
def bow(f,d,rough=.25):          # 低弦长音
    t=t_(d); v=1+.004*np.sin(2*np.pi*4.7*t+_r.uniform(0,6))*np.clip(t/1.2,0,1); ph=2*np.pi*np.cumsum(f*v)/SR
    x=sum(np.sin(k*ph+_r.uniform(0,6))/k**1.25 for k in range(1,16)); x+=rough*band(nz(len(t)),300,2400,2)*(1+.6*np.sin(ph)); return norm(band(x,40,1700,2)*env(len(t),min(1.4,d/3),min(1.6,d/3)))
def box(f,d=2.6):                # 走音的八音盒
    t=t_(d); det=1+_r.normal(0,.004); return norm(sum(a*np.sin(2*np.pi*f*det*m*t)*np.exp(-t*q) for m,a,q in((1,1,1.9),(2.76,.32,4),(5.4,.14,8),(8.9,.05,13)))*np.clip(t/.002,0,1))
def pad(fs,d): return norm(sum(bow(f*(1+_r.normal(0,.0025)),d,.12) for f in fs for _ in(0,1)))
# —— 音效
def modal(fs,d,noise=.3,hi=2500,at=.004):
    t=t_(d); x=sum(a*np.sin(2*np.pi*f*t+_r.uniform(0,6))*np.exp(-t*q) for f,a,q in fs); return norm(x*np.clip(t/at,0,1)+noise*band(nz(len(t)),0,hi)*np.exp(-t*60))
def wood(big=1.): return modal([(82/big,1,11),(141/big,.8,14),(233/big,.5,20),(377/big,.35,28),(610/big,.2,40)],.7,.9,1800)
def rattle(d=.6):                # 铁丝哗啦
    x=np.zeros(int(d*SR)+SR)
    for _ in range(11): i=int(abs(_r.normal(0,.16))*SR); m=modal([(f*_r.uniform(.95,1.05),a,q) for f,a,q in((1850,1,18),(2930,.7,24),(4270,.5,30),(6100,.3,40))],.35,.2,7000); x[i:i+len(m)]+=m*_r.uniform(.2,1)
    return norm(x[:int((d+.4)*SR)])
def boom(d=3.4):
    t=t_(d); f=34+46*np.exp(-t*7); return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.5)+.7*band(nz(len(t)),0,420)*np.exp(-t*7)+.35*band(nz(len(t)),500,4200)*np.exp(-t*26))
def slap(): t=t_(.5); return norm(band(nz(len(t)),500,5200)*np.exp(-t*70)+.8*np.sin(2*np.pi*96*t)*np.exp(-t*22))
def blade(d=1.6):                # 刀出声：先刮后响
    t=t_(d); s=band(nz(len(t)),2600,9000)*np.exp(-((t-.13)/.075)**2); r=sum(a*np.sin(2*np.pi*f*t)*np.exp(-np.clip(t-.17,0,9)*q)*(t>.17) for f,a,q in((2210,.5,3.4),(3475,.4,4.4),(5230,.28,6),(7110,.16,8))); return norm(s+.42*r)
def snip(): a=blade(.5)*.6; m=modal([(3100,1,40),(4700,.7,50)],.5,.8,8000); a[:len(m)]+=m; return norm(a)
def step():                      # 踩土
    x=np.zeros(int(.42*SR)); 
    for a,v in((0,1),(.11,.55)):
        t=t_(.16); g=band(nz(len(t)),70,1500)*np.exp(-t*34)+.5*band(nz(len(t)),1500,5200)*np.exp(-t*55)*(_r.random(len(t))>.55); i=int(a*SR); x[i:i+len(t)]+=g*v
    return norm(x)
def creak(d=1.6):                # 木头受力：一串越来越密的小裂声
    x=np.zeros(int((d+.3)*SR)); p=0.
    while p<d:
        f=330+260*(p/d)+_r.normal(0,16); m=modal([(f,1,60),(f*2.1,.6,80),(f*3.3,.35,100)],.09,.35,3000); i=int(p*SR); x[i:i+len(m)]+=m*np.sin(np.pi*p/d)**.7*_r.uniform(.5,1); p+=.009+.028*abs(np.sin(p*4.1))
    return norm(x)
def wind(d):
    n=int(d*SR); a=band(nz(n),110,640,3); s=np.interp(np.arange(n),np.linspace(0,n,max(4,int(d*1.1))),_r.uniform(.25,1,max(4,int(d*1.1)))); w=band(nz(n),560,760,8)*s**3*1.4; return norm((a*s+w)*env(n,min(1.2,d/3),min(1.2,d/3)))
def crickets(d):
    t=t_(d); return norm(sum(np.sin(2*np.pi*f*t)*np.clip(np.sin(2*np.pi*r*t+p),0,1)**3*(np.sin(2*np.pi*q*t+p)>.1) for f,r,q,p in((4150,31,.83,0),(4620,27,.61,2),(3890,34,.47,4)))*env(len(t),.6,.6))
def crowd(d):                    # 隔墙的人声嗡嗡
    n=int(d*SR); x=np.zeros(n)
    for f in(110,128,147,171,196):
        s=np.interp(np.arange(n),np.arange(0,n+SR,int(SR*.13)),np.clip(_r.normal(.4,.5,len(np.arange(0,n+SR,int(SR*.13)))),0,1.4)); ph=2*np.pi*np.cumsum(f*(1+.06*(s-.5)))/SR; x+=band(sum(np.sin(k*ph)/k for k in range(1,9)),250,760,3)*s
    return norm(x*env(n,.5,.5))
def heart(d,b0=54,b1=84):        # 越跳越快
    x=np.zeros(int(d*SR)+SR); p=0.
    while p<d-.3:
        for o,v in((0,1),(.21,.6)): t=t_(.3); h=np.sin(2*np.pi*(46+20*np.exp(-t*30))*t)*np.exp(-t*15)+.25*band(nz(len(t)),0,240)*np.exp(-t*30); i=int((p+o)*SR); x[i:i+len(h)]+=h*v
        p+=60/(b0+(b1-b0)*p/d)
    return norm(x[:int(d*SR)])
def swell(d): t=t_(d); return norm((band(nz(len(t)),200,3800,2)*.7+bow(98,d,.5)+bow(103.8,d,.5))*(t/d)**2.6)
def mixdown(total,ev,out,voice=None,duck=.55,cuts=()):
    """ev=[(秒,立体声数组,音量)]；cuts=[(起,止)] 这几段除旁白外全静音，用在重击之前。"""
    n=int(total*SR); x=np.zeros((2,n+SR*6))
    for s,a,v in ev:
        if a.ndim==1: a=np.array([a,a])*.7
        k=int(s*SR); a=a[:,:x.shape[1]-k]; x[:,k:k+a.shape[1]]+=a*v
    x=x[:,:n]; g=np.ones(n)
    for a,b in cuts: i,j=int(a*SR),int(b*SR); f=int(.05*SR); g[i:j]=0; g[max(0,i-f*4):i]=np.linspace(1,0,min(i,f*4))
    x=x*g
    if voice:
        raw=subprocess.run(['ffmpeg','-v','error','-i',voice,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout; w=np.zeros(n); q=np.frombuffer(raw,np.float32)[:n]; w[:len(q)]=q
        e=np.abs(w); m=int(.25*SR); e=np.convolve(e,np.ones(m)/m,'same') if n<SR*20 else band(e,0,3); x=x*(1-duck*np.clip(e/(np.percentile(e,95)*.5+1e-9),0,1))+norm(w)*.8
    x=np.tanh(x*1.05)*.92
    with wave.open(out,'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x.T*32767).astype('<i2').tobytes())
# —— 第二批
def bleat(d=1.1,f=300):          # 羊叫（合成的，建议换真录音）
    t=t_(d); q=f*(1+.05*np.sin(np.pi*t/d)-.12*t/d)*(1+.045*np.sin(2*np.pi*8.5*t)); ph=2*np.pi*np.cumsum(q)/SR; x=sum(np.sin(k*ph)/k**.7 for k in range(1,14)); y=band(x,520,900,4)+.7*band(x,1300,1900,4)+.35*band(x,2500,3300,4)
    return norm(y*(.55+.45*np.sin(2*np.pi*8.5*t+1))*env(len(t),.07,.3))
def growl(d=2.):                 # 狗低吼（合成的，建议换真录音）
    t=t_(d); p=2*np.pi*np.cumsum(29+3*np.sin(2*np.pi*.9*t))/SR; return norm(band(nz(len(t)),110,620,3)*np.clip(np.sin(p),0,1)**2*env(len(t),.5,.6))
def rustle(d=.7,tear=False):
    n=int(d*SR); s=np.interp(np.arange(n),np.linspace(0,n,int(d*(70 if tear else 34))),_r.random(int(d*(70 if tear else 34)))**2); return norm(band(nz(n),1500 if not tear else 900,8000)*s*env(n,.02,.12))
def scratch(d=1.6): n=int(d*SR); s=np.abs(np.sin(2*np.pi*3.1*np.arange(n)/SR))**.6*np.interp(np.arange(n),np.linspace(0,n,12),_r.uniform(.3,1,12)); return norm(band(nz(n),1200,4200)*s*env(n,.05,.1))
def fire(d):
    n=int(d*SR); x=band(nz(n),60,420)*.5
    for _ in range(int(d*15)): i=_r.integers(0,max(1,n-900)); x[i:i+800]+=band(nz(800),900,7000)*np.exp(-np.arange(800)/90)*_r.uniform(.4,2.2)
    return norm(x*env(n,.3,.3))
def pourw(d=1.8): n=int(d*SR); t=np.arange(n)/SR; x=band(nz(n),300,1700)*(.6+.4*np.interp(t,np.arange(0,d+.1,.05),_r.random(len(np.arange(0,d+.1,.05))))); return norm((x+.5*np.sin(2*np.pi*np.cumsum(420+300*t/d+90*np.sin(2*np.pi*17*t))/SR)*band(nz(n),0,30))*env(n,.1,.3))
def drag(d=2.):                  # 铁链拖地
    x=np.zeros(int((d+.6)*SR)); p=0.
    while p<d: m=modal([(f*_r.uniform(.9,1.1),a,q) for f,a,q in((980,1,30),(1720,.7,38),(2650,.45,50))],.16,.5,4200); i=int(p*SR); x[i:i+len(m)]+=m*_r.uniform(.25,1); p+=_r.uniform(.03,.13)
    return norm(x)
def whet(d=.9): t=t_(d); return norm((band(nz(len(t)),2100,7600)+.12*np.sin(2*np.pi*(2700+260*t/d)*t))*np.sin(np.pi*t/d)**1.4)
def latch(): x=np.zeros(int(1.*SR)); a=wood(1.4); x[:len(a)]+=a; m=modal([(640,1,16),(1480,.6,24)],.4,.4,4000); x[int(.09*SR):int(.09*SR)+len(m)]+=m*.6; return norm(x)
def birds(d):
    x=np.zeros(int(d*SR)+SR)
    for _ in range(int(d*1.4)):
        t=t_(.09); f0=_r.uniform(2900,4600); i=int(_r.uniform(0,d)*SR)
        for j in range(_r.integers(2,5)): c=np.sin(2*np.pi*np.cumsum(f0*(1+.25*np.sin(np.pi*t/.09)))/SR)*np.sin(np.pi*t/.09); k=i+int(j*.12*SR); x[k:k+len(c)]+=c*_r.uniform(.3,1)
    return norm(x[:int(d*SR)])
def dig_(): t=t_(.5); return norm(band(nz(len(t)),180,2600)*np.exp(-((t-.12)/.09)**2)+.5*band(nz(len(t)),80,900)*np.exp(-((t-.3)/.06)**2))
def hoofs(d,n=2.4):
    x=np.zeros(int(d*SR)+SR); p=0.
    while p<d: m=modal([(210,1,40),(520,.6,60)],.16,.7,1800); i=int(p*SR); x[i:i+len(m)]+=m*_r.uniform(.3,1); p+=_r.uniform(.6,1.4)/n
    return norm(x[:int(d*SR)])
def engine_(d): t=t_(d); return norm(band(sum(np.sin(2*np.pi*31*k*t+k)/k for k in range(1,9))+.4*nz(len(t)),30,240)*env(len(t),.4,.6))
