"""代码合成的怪谈音效，不用外部素材。每个函数返回单声道数组；mix() 按秒数摆上时间轴。"""
import numpy as np, wave, subprocess
SR=44100
_r=np.random.default_rng(3)
def _t(d): return np.arange(int(d*SR))/SR
def _lp(x,f):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/f)**4),len(x))
def _hp(x,f): return x-_lp(x,f)
def _n(x): return x/(np.abs(x).max()+1e-9)
def drone(d,f=46):       # 底噪嗡鸣，铺全片
    t=_t(d); x=sum(np.sin(2*np.pi*f*k*t*(1+.0008*i)+i)/k for i,k in enumerate((1,1.5,2,2.98,4.03))); e=np.clip(np.minimum(t,d-t)/min(1.5,d/3),0,1)
    return _n(x*(.75+.25*np.sin(2*np.pi*.11*t)))*e
def wind(d):
    t=_t(d); x=_hp(_lp(_r.normal(0,1,len(t)),520),120); e=np.clip(np.minimum(t,d-t)/min(1.,d/3),0,1); return _n(x)*(.55+.45*np.sin(2*np.pi*.17*t+1))*e
def hit(d=2.2):          # 反转、露脸时的重击
    t=_t(d); return _n(np.sin(2*np.pi*(38*t+22*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.4)+.5*_lp(_r.normal(0,1,len(t)),900)*np.exp(-t*14))
def heart(d,bpm=66):
    x=np.zeros(int(d*SR)); t=_t(.28); b=np.sin(2*np.pi*52*t)*np.exp(-t*17)
    for i in np.arange(0,d-.6,60/bpm):
        for o,a in((0,1),(.24,.65)): k=int((i+o)*SR); x[k:k+len(b)]+=b*a
    return _n(x)
def knock(n=3,gap=.42):
    t=_t(.2); b=(np.sin(2*np.pi*165*t)+.6*np.sin(2*np.pi*271*t)+.4*_lp(_r.normal(0,1,len(t)),1800))*np.exp(-t*34); x=np.zeros(int((n*gap+.3)*SR))
    for i in range(n): k=int(i*gap*SR); x[k:k+len(b)]+=b*(1-.1*(i%2))
    return _n(x)
def grind(d=1.):         # 磨刀一下
    t=_t(d); return _n(_hp(_r.normal(0,1,len(t)),2600)*np.sin(np.pi*t/d)**2+.25*np.sin(2*np.pi*(3100+500*t/d)*t)*np.sin(np.pi*t/d)**3)
def step(): t=_t(.22); return _n(_lp(_r.normal(0,1,len(t)),650)*np.exp(-t*26))
def creak(d=1.3):        # 门轴
    t=_t(d); f=190+90*np.sin(2*np.pi*.7*t)+12*np.sin(2*np.pi*23*t); p=2*np.pi*np.cumsum(f)/SR; return _n((np.sign(np.sin(p))*.4+np.sin(p*2.01))*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*31*t)))
def riser(d=2.5):        # 反转前往上提，结尾骤停
    t=_t(d); f=90*(6**(t/d)); return _n((np.sin(2*np.pi*np.cumsum(f)/SR)+.6*_hp(_r.normal(0,1,len(t)),900))*(t/d)**2.2)
def mix(total,events,out,voice=None,voice_gain=1.):
    """events=[(秒,数组,音量)]；voice=旁白文件。旁白在场时音效自动压低。"""
    x=np.zeros(int(total*SR)+SR)
    for s,a,v in events: k=int(s*SR); a=a[:max(0,len(x)-k)]; x[k:k+len(a)]+=a*v
    if voice:
        raw=subprocess.run(['ffmpeg','-v','error','-i',voice,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
        w=np.frombuffer(raw,np.float32)[:len(x)].astype(float); env=_lp(np.abs(np.pad(w,(0,len(x)-len(w)))),4); x*=1-.6*np.clip(env/(env.max()*.35+1e-9),0,1); x[:len(w)]+=_n(w)*.8*voice_gain
    x=np.tanh(x[:int(total*SR)]*1.1)*.9
    with wave.open(out,'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x*32767).astype('<i2').tobytes())
    return out
