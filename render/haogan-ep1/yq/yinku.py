"""声音工具。yin.py 里 from yinku import *，用 fang() 摆声音，最后 chu()"""
import os,subprocess,json,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;rng=np.random.default_rng(11);_D=os.path.dirname(os.path.abspath(__file__));D=json.load(open('beats.json'))['shots'][-1]['end'];N=int(D*SR)
ren=np.zeros(N);xiao=np.zeros(N);jing=np.zeros(N) # 人声、音效、环境
def t(d): return np.arange(int(d*SR))/SR
def env(d, a=.005, r=.3): x = t(d); return np.minimum(1, x/a)*np.exp(-x/r)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'highpass', fs=SR, output='sos'), x)
def fade(x, a=.3, b=.3):
    n = len(x); e = np.ones(n); na, nb = int(a*SR), int(b*SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nb: e[-nb:] *= np.linspace(1, 0, nb)
    return x*e
def verb(x, mix=.25):
    y = x.copy()
    for dt, g in [(.031, .5), (.047, .4), (.073, .3), (.109, .22), (.151, .15), (.211, .1)]:
        n = int(dt*SR); y[n:] += x[:-n]*g*mix*2
    return y
def norm(x, peak=.9): m = np.abs(x).max() or 1; return x/m*peak

# ---------- 音色 ----------
def ding(f=1320, d=.9, bright=1.0):
    x = t(d); y = (np.sin(2*np.pi*f*x) + .45*np.sin(2*np.pi*2*f*x)*bright + .2*np.sin(2*np.pi*3.01*f*x)*bright)*env(d, .002, .28)
    return verb(y, .3)
def sparkle(d=.7, n=9, lo=2400, hi=5200):
    y = np.zeros(int(d*SR))
    for i in range(n):
        f = rng.uniform(lo, hi); s = int(rng.uniform(0, d-.15)*SR); b = np.sin(2*np.pi*f*t(.12))*env(.12, .001, .03)
        y[s:s+len(b)] += b*rng.uniform(.3, .7)
    return verb(y, .4)
def pop(f0=700, f1=280, d=.09):
    x = t(d); ph = 2*np.pi*np.cumsum(np.linspace(f0, f1, len(x)))/SR; return np.sin(ph)*env(d, .001, .03)
def whoosh(d=.6, lo=300, hi=3000, rise=.5):
    n = rng.standard_normal(int(d*SR)); x = t(d); e = np.sin(np.pi*np.clip(x/d, 0, 1))**2
    a = bp(n, lo, hi); b = bp(n, hi*.6, min(hi*2, 20000)); m = np.clip(x/(d*rise), 0, 1); return (a*(1-m) + b*m)*e
def thud(d=.35, f=62):
    x = t(d); return np.sin(2*np.pi*(f + 30*np.exp(-x*25))*x)*env(d, .002, .09) + lp(rng.standard_normal(len(x)), 220)*env(d, .001, .05)*.8
def tick(): x = t(.05); return (np.sin(2*np.pi*3200*x) + .5*np.sin(2*np.pi*5100*x))*env(.05, .0005, .008)
def scribble(d=.8, rate=7):
    n = rng.standard_normal(int(d*SR)); x = t(d); am = np.abs(np.sin(2*np.pi*rate*x + 2*np.sin(2*np.pi*3*x))); return bp(n, 1800, 5000)*am*.7*np.minimum(1, (d-x)/.05)
def dirt(d=1.6):  # 木棍在土里划
    n = rng.standard_normal(int(d*SR)); x = t(d); am = np.abs(np.sin(2*np.pi*2.2*x + 1.5*np.sin(2*np.pi*.9*x)))**1.5
    return (bp(n, 500, 2200)*.8 + bp(n, 2500, 5000)*.3)*am*np.minimum(1, (d-x)/.1)
def timestop(d=.7):
    x = t(d); ph = 2*np.pi*np.cumsum(np.geomspace(900, 90, len(x)))/SR; return verb(np.sin(ph)*np.exp(-x*2.5) + whoosh(d, 200, 1200)*.5, .5)
def zap(d=1.4):
    x = t(d); ph = 2*np.pi*np.cumsum(np.geomspace(300, 2400, len(x)))/SR
    tone = np.sin(ph)*np.sin(np.pi*np.clip(x/d, 0, 1))*.5
    sh = sum(np.sin(2*np.pi*f*x + rng.uniform(0, 6)) for f in [1760, 2217, 2637, 3520])*.15*np.exp(-((x-.5)/.35)**2)
    return verb(tone + sh + whoosh(d, 600, 6000)*.6, .5)
def drain(d=.9):  # 好感被花掉：一串向下滑落的亮音 + 吸气似的风声
    x = t(d); y = np.zeros(len(x))
    for i in range(10):
        s = int(i*d/12*SR); f = 3200*(.86**i); b = np.sin(2*np.pi*f*t(.14))*env(.14, .001, .04)
        y[s:s+len(b)] += b*(1 - i/14)
    ph = 2*np.pi*np.cumsum(np.geomspace(1400, 180, len(x)))/SR
    return verb(y*.6 + np.sin(ph)*np.exp(-x*3)*.35 + whoosh(d, 300, 2500, .2)*.4, .45)
def glowhum(d, f=440):  # 头顶条发光时的嗡鸣，跟着画面一闪一闪
    x = t(d); am = .55 + .45*np.sin(2*np.pi*(6/(2*np.pi))*x*2*np.pi/1)  # 画面 sin(T*6)
    am = .55 + .45*np.sin(6*x)
    y = (np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*f*1.5*x) + .25*np.sin(2*np.pi*f*2.01*x))*am
    return fade(y, .25, .35)
def fuhum(d, f=330):
    x = t(d); y = (np.sin(2*np.pi*f*x) + .4*np.sin(2*np.pi*f*2.003*x) + .2*np.sin(2*np.pi*f*3.01*x))*(.75 + .25*np.sin(5*x))
    return fade(lp(y, 2500), .4, .4)
def dimdown(d=1.6):
    x = t(d); ph = 2*np.pi*np.cumsum(np.geomspace(660, 220, len(x)))/SR
    return verb((np.sin(ph) + .3*np.sin(2*ph))*np.exp(-x*1.6), .5)
def step(f=900): x = t(.18); return lp(rng.standard_normal(len(x)), f)*env(.18, .002, .04)*.8 + bp(rng.standard_normal(len(x)), 2000, 6000)*env(.18, .001, .02)*.3
def stonestep(): x = t(.16); return bp(rng.standard_normal(len(x)), 300, 2500)*env(.16, .001, .03) + np.sin(2*np.pi*140*x)*env(.16, .001, .03)*.4
def steps(buf, a, b, every=.36, gain=.5, kind=step, g1=None):
    k = 0; s = a
    while s < b:
        g = gain if g1 is None else gain + (g1-gain)*(s-a)/max(.01, b-a)
        put0(buf, kind() if kind is not step else step(rng.uniform(700, 1100)), s, g*rng.uniform(.8, 1.1)); s += every*rng.uniform(.92, 1.08); k += 1
def heartbeat():
    a = thud(.3, 55); y = np.zeros(int(.7*SR)); y[:len(a)] += a; y[int(.22*SR):int(.22*SR)+len(a)] += a*.7; return y
def drone(d, f=55):
    x = t(d); return (np.sin(2*np.pi*f*x) + .6*np.sin(2*np.pi*f*1.498*x) + .25*np.sin(2*np.pi*f*2*x*(1+.002*np.sin(x))))*np.minimum(1, x/1.2)*np.minimum(1, (d-x)/.8)
def rustle(d=.4):
    n = rng.standard_normal(int(d*SR)); x = t(d); return bp(n, 900, 5000)*np.sin(np.pi*np.clip(x/d, 0, 1))**1.5*(.6 + .4*np.abs(np.sin(2*np.pi*9*x)))
def swish(d=.35): return whoosh(d, 1500, 7000, .3)*.9 + rustle(d)*.4
def clack(): x = t(.25); return verb(np.sin(2*np.pi*(420 + 300*np.exp(-x*60))*x)*env(.25, .0005, .03) + bp(rng.standard_normal(len(x)), 1200, 4000)*env(.25, .0003, .012), .25)
def plank(): x = t(.4); return verb(np.sin(2*np.pi*(180 + 80*np.exp(-x*40))*x)*env(.4, .001, .07) + bp(rng.standard_normal(len(x)), 600, 2500)*env(.4, .0005, .02)*.8, .3)
def chime_ok():  # 打勾
    a = ding(1047, .5, .5); b = ding(1568, .9, .6); y = np.zeros(len(b) + int(.1*SR)); y[:len(a)] += a; y[int(.1*SR):] += b; return y
def low_sting(): x = t(1.4); return verb(np.sin(2*np.pi*73*x)*env(1.4, .01, .5) + np.sin(2*np.pi*110*x)*env(1.4, .01, .35)*.5 + lp(rng.standard_normal(len(x)), 300)*env(1.4, .001, .1)*.6, .5)
def breath(d=.9):
    n = rng.standard_normal(int(d*SR)); x = t(d); return bp(n, 400, 2400)*np.sin(np.pi*np.clip(x/d, 0, 1))**2*.5
def memory_in(d=1.0):  # 进回忆：倒卷的亮片
    s = sparkle(d, 12, 1800, 4200)[::-1]; return s + whoosh(d, 400, 3000, .8)*.5

# ---------- 环境声 ----------
def crickets(d):
    x = t(d); y = np.zeros(len(x))
    for f, rate, ph in [(4300, 3.1, 0), (4700, 2.6, 1.3), (5200, 3.7, 2.2)]:
        gate = (np.sin(2*np.pi*rate*x + ph) > .55).astype(float); chirp = (np.sin(2*np.pi*42*x) > 0).astype(float)
        y += np.sin(2*np.pi*f*x)*gate*chirp*.3
    wind = lp(rng.standard_normal(len(x)), 500)*(.5 + .5*np.sin(2*np.pi*.07*x))
    return fade(lp(y, 7000) + wind*.6, .6, .6)
def murmur(d, lo=250, hi=1400):
    n = rng.standard_normal(int(d*SR)); y = bp(n, lo, hi); x = t(d); am = .6 + .4*np.sin(2*np.pi*.4*x)*np.sin(2*np.pi*.13*x + 1)
    return fade(y*am, .5, .5)
def birds(d, density=1.2, lo=2600, hi=4600):
    y = np.zeros(int(d*SR)); s = rng.uniform(0, .8)
    while s < d - .5:
        n = rng.integers(2, 5); f0 = rng.uniform(lo, hi)
        for j in range(n):
            dd = rng.uniform(.05, .11); x = t(dd); f = f0*(1 + .25*np.sin(np.pi*x/dd))*rng.uniform(.95, 1.05)
            ph = 2*np.pi*np.cumsum(f)/SR; b = np.sin(ph)*np.sin(np.pi*x/dd)
            i0 = int((s + j*rng.uniform(.09, .15))*SR); y[i0:i0+len(b)] += b[:max(0, len(y)-i0)]*rng.uniform(.3, .7)
        s += rng.exponential(1/density) + .3
    return fade(verb(y, .5), .4, .4)
def wind(d, lo=120, hi=900):
    x = t(d); n = rng.standard_normal(len(x)); return fade(bp(n, lo, hi)*(.45 + .35*np.sin(2*np.pi*.11*x) + .2*np.sin(2*np.pi*.29*x + 1)), .8, .8)
def roomtone(d): return fade(lp(rng.standard_normal(int(d*SR)), 260)*.6, .4, .4)

# ---------- 第3集加的音色：门吱呀、嚼饭、火盆、挖土、指尖火、封印破开、扫地、换天卡片 ----------
# 不同长度的声音相加一律用 mix() 补齐，直接用 + 会报 broadcast 错
def mix(*xs):
    y = np.zeros(max(len(x) for x in xs))
    for x in xs: y[:len(x)] += x
    return y
def creak(d=.7, f0=180, f1=320):
    x = t(d); ph = 2*np.pi*np.cumsum(f0 + (f1-f0)*np.clip(x/d, 0, 1) + 25*np.sin(2*np.pi*13*x))/SR
    saw = 2*((ph/(2*np.pi)) % 1) - 1; am = np.abs(np.sin(2*np.pi*9*x))**.5*np.sin(np.pi*np.clip(x/d, 0, 1))
    return verb(bp(saw*am, 300, 2400)*.8, .3)
def munch(d=1.2, rate=7):
    y = np.zeros(int(d*SR)); s = 0
    while s < d - .1:
        n = rng.standard_normal(int(.07*SR)); b = bp(n, 600, 3200)*env(.07, .002, .02)
        i0 = int(s*SR); y[i0:i0+len(b)] += b*rng.uniform(.5, 1); s += 1/rate*rng.uniform(.8, 1.2)
    return y
def crackle(d, dens=18):
    y = np.zeros(int(d*SR))
    for _ in range(int(d*dens)):
        i0 = rng.integers(0, max(1, len(y)-400)); n = rng.standard_normal(300)*np.exp(-np.arange(300)/40)
        y[i0:i0+300] += hp(n, 1500)*rng.uniform(.2, 1)
    return fade(y + lp(rng.standard_normal(len(y)), 400)*.25, .3, .3)
def buzz(d=.45):
    x = t(d); sq = np.sign(np.sin(2*np.pi*140*x)) + .5*np.sign(np.sin(2*np.pi*147*x)); return lp(sq, 1800)*env(d, .005, .25)*.5
def gulp(): x = t(.22); ph = 2*np.pi*np.cumsum(np.geomspace(500, 160, len(x)))/SR; return np.sin(ph)*env(.22, .004, .07)
def dig(d=1.0, rate=3):
    y = np.zeros(int(d*SR)); s = .05
    while s < d - .2:
        b = mix(dirt(.22)*.8, thud(.2, 90)*.3); i0 = int(s*SR); y[i0:i0+len(b)] += b[:len(y)-i0]; s += 1/rate
    return y
def fireburst(d=1.2):
    x = t(d); n = rng.standard_normal(len(x)); body = lp(n, 900)*np.exp(-x*2.2)*np.minimum(1, x/.03)
    return verb(mix(body*.9, crackle(d, 30)*.4, whoosh(d, 200, 1500, .2)*.5), .35)
def du(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def ku(n): return norm(du(f'{_D}/sounds/{n}.ogg')) # 自带的真录音，名字见 sounds/SOURCES.md
def fang(b,x,t0,g=1.): # 把声音 x 摆到第 t0 秒
    s=int(t0*SR);a=max(0,s);x=x[a-s:];m=min(len(x),N-a)
    if m>0: b[a:a+m]+=x[:m]*g
def pangbai(f,t0,jie=None): # 旁白一句，各句音量拉齐。jie：只取前几秒，切掉尾巴的空白
    x=du(f);x=x[:int(jie*SR)] if jie else x;x=fade(x,.004,.03);fang(ren,x*(.13/np.sqrt((x[abs(x)>.01]**2).mean())),t0)
def chu(o='yin.wav',yx=.42,hj=.14): # 混音：人说话时音效和环境自动让一让，总响度 -15
    import wave
    e=np.convolve(np.abs(ren),np.ones(int(.12*SR))/int(.12*SR),'same');k=1-.45*np.clip(e/.05,0,1);m=ren+xiao*yx*k+jing*hj*k;m=np.tanh(m*1.05)/1.05;m[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
    w=wave.open(o+'.t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.t.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000',o],check=True);os.remove(o+'.t.wav');print(o,f'{D:.2f} 秒')
