"""第5集音效和环境声，全部按句号定位 T(第几句, 句内比例)，配音回来后只要改 beats.json 的结束秒重跑"""
import os
import json, re, sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
rng = np.random.default_rng(11)
E_=[b['end'] for b in json.load(open(os.environ.get('BEATS','beats.json')))['shots']]; TOTAL=E_[-1]
def T(b,f=0.): a=E_[b-1] if b else 0.; return a+(E_[b]-a)*f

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
def bubbles(d):
    y = np.zeros(int(d*SR)); s = 0
    while s < d - .1:
        f = rng.uniform(180, 420); b = np.sin(2*np.pi*np.cumsum(np.linspace(f, f*1.8, int(.06*SR)))/SR)*env(.06, .003, .02)
        i0 = int(s*SR); y[i0:i0+len(b)] += b*rng.uniform(.3, .8); s += rng.exponential(.12)
    return fade(lp(y, 1200) + lp(rng.standard_normal(len(y)), 300)*.3, .3, .3)
def plop(): return mix(pop(260, 120, .12)*1.2, lp(rng.standard_normal(int(.12*SR)), 700)*env(.12, .002, .03)*.6)
def clink(f=2600): return ding(f, .35, .6)*.7
def seal_break(): return verb(mix(sparkle(.8, 14, 2000, 5000), thud(.35, 80)*.6, whoosh(.5, 800, 6000, .2)*.5), .4)
def broom(d, rate=2.2):
    x = t(d); n = rng.standard_normal(len(x)); am = np.abs(np.sin(np.pi*rate*x))**2; return fade(bp(n, 1800, 7000)*am*.6, .1, .2)
def beads(): y = np.zeros(int(.3*SR)); [y.__setitem__(slice(int(i*.05*SR), int(i*.05*SR)+int(.04*SR)), tick()[:int(.04*SR)]*.5) for i in range(4)]; return lp(y, 4000)
def day_card():
    y = np.zeros(int(1.2*SR)); w = whoosh(.6, 400, 4000)*.5; y[:len(w)] += w; d = ding(1568, .9, .6); y[int(.25*SR):int(.25*SR)+len(d)] += d[:len(y)-int(.25*SR)]; return y


def slide(d=.5): # 刀一寸寸往外走
    x=t(d); n=rng.standard_normal(len(x)); return bp(n,2600,8200)*np.sin(np.pi*np.clip(x/d,0,1))**.6*(.5+.5*np.abs(np.sin(2*np.pi*21*x)))*.35+np.sin(2*np.pi*3100*x)*.05*np.sin(np.pi*np.clip(x/d,0,1))
def shing(): # 出鞘
    x=t(1.3); n=rng.standard_normal(len(x)); return verb(bp(n,3000,9500)*env(1.3,.02,.10)*.8+sum(np.sin(2*np.pi*f*x)*a for f,a in ((2730,.35),(4110,.25),(5870,.16),(7600,.1)))*env(1.3,.03,.35),.4)
def grip(d=.5): return creak(d,90,130)*.6
def slap(): return mix(thud(.3,110),bp(rng.standard_normal(int(.08*SR)),500,4000)*env(.08,.001,.02))
N=int(TOTAL*SR)+SR; sfx=np.zeros(N); amb=np.zeros(N)
def put0(buf,s,at,g=1.): a=max(0,int(at*SR)); e=min(N,a+len(s)); e>a and buf.__setitem__(slice(a,e),buf[a:e]+s[:e-a]*g)
def put(s,at,g=1.,buf=None):
    buf=sfx if buf is None else buf; a=max(0,int(at*SR)); e=min(N,a+len(s))
    if e>a: buf[a:e]+=s[:e-a]*g
def st(a,b,ev=.36,g=.4,kind=stonestep,g1=None): steps(sfx,a,b,ev,g,kind=kind,g1=g1)
# 一 谷口
put(broom(T(0,.5)-T(0)),T(0,.05),.22); put(pop(520,820,.1),T(0,.54),.28); put(ding(880,.8,.3),T(0,.56),.14)
put(pop(320,160,.12),T(1,.18),.3); put(grip(.5),T(1,.55),.45)
put(whoosh(.9,250,2200),T(2)-.1,.25); [put(ding(rng.uniform(1500,2700),.5,.4),T(2,.42)+i*.04+rng.uniform(0,.04),.09) for i in range(22)]; put(sparkle(1.1,16),T(2,.42),.3)
put(dig(T(3,1)-T(3,.45),2.2),T(3,.45),.28); st(T(3,.05),T(3,.5),.4,.3,step); st(T(4,.15),T(4,1),.4,.28,step); put(breath(.8),T(4,.68),.4)
put(memory_in(.8),T(5)-.4,.28); put(swish(.3),T(5,.1),.35); put(grip(.4),T(5,.62),.4); put(low_sting(),T(5,.6),.22); put(pop(300,180,.1),T(6,.04),.2); put(pop(520,820,.1),T(6,.47),.28); st(T(6,.68),T(6,1)+.2,.26,.3,step,.1)
put(heartbeat(),T(7,.2),.45); put(heartbeat(),T(7,.2)+.95,.38); put(whoosh(.6,250,2200),T(8)-.2,.3); put(clack(),T(8,.2),.2)
# 二 百机堂
[put(clink(2300+200*(i%3)),T(9,.12+i*.3)+j*.09,.28) for i in range(3) for j in range(3)]; put(broom(T(10,1)-T(10)),T(10),.45); st(T(11,.42),T(11,.42)+.45,.22,.3); put(plop(),T(11,.7),.35); st(T(12),T(13,1),.42,.3)
put(memory_in(.8),T(14)-.4,.28); [put(drain(.6),T(14,.16+i*.145),.34) for i in range(5)]
[put(clink(2100+i*80),T(15,.2+i*.11),.2) for i in range(6)]; [(put(clink(2500+i*200),T(16,i/3+.1),.35),put(pop(),T(16,i/3+.02),.15)) for i in range(3)]
put(rustle(.5),T(17,.08),.4); [put(clink(1900+i*110),T(17,.24+i*.05),.34) for i in range(6)]; [put(pop(300,150,.12),T(17,.62+i*.07),.26) for i in range(3)]
put(low_sting(),T(18,.4),.4); put(drone(T(18,1)-T(18,.35),55)*.2,T(18,.35))
st(T(19),T(19,.52),.4,.35); st(T(19,.56),T(19,.8),.2,.3); put(low_sting(),T(19,.6),.35); put(rustle(.35),T(20,.47),.7); put(thud(.4,70),T(20,.52),.6); put(bubbles(.5),T(20,.55),.35)
put(timestop(.7),T(21)-.05,.42); [put(tick(),T(21,.2)+i*.8,.35) for i in range(4)]; [(put(tick(),T(22,i/3)+.02,.6),put(thud(.25,75),T(22,i/3)+.02,.4)) for i in range(3)]
put(whoosh(.5,400,4000),T(23)-.15,.28); [put(pop(700-i*13,260,.07),T(23,.24)+i*.055,.16) for i in range(32)]; put(drain(1.4),T(23,.24),.4); put(ding(523,1.1,.2),T(23,.86),.22)
put(memory_in(.8),T(24)-.4,.26); put(rustle(.35),T(24,.45),.4); put(rustle(.3),T(25,.06),.3); put(memory_in(.7),T(25,.5)-.3,.24); put(clink(),T(26,.6),.35); put(rustle(.35),T(27,.45),.45); put(heartbeat(),T(27,.68),.35)
put(swish(.25),T(28,.34),.4); [put(pop(520+i*90,330,.08),T(28,.36)+i*.12,.22) for i in range(3)]; put(whoosh(1.4,200,1500,.6),T(29),.25); put(rustle(.3),T(30,.1),.25); put(rustle(.6),T(31,.1),.4); put(rustle(.4),T(31,.5),.35)
put(memory_in(.8),T(33)-.4,.26); put(scribble(.6,8),T(33,.40),.5); put(drone(T(34,1)-T(34),49)*.25,T(34)); put(low_sting(),T(34,.55),.45)
put(clack(),T(35,.06),.15); put(dimdown(1.),T(35,.75),.22); put(glowhum(T(36,1)-T(36),440),T(36),.12); put(sparkle(.6,7),T(36,.05),.2); put(whoosh(.5,300,2500),T(37)-.1,.22); st(T(37,.52),T(37,1),.2,.4,step,.15); st(T(38,.42),T(38,1),.36,.32,stonestep,.08); put(rustle(.5),T(38,.62),.45); put(thud(.3,70),T(38,.70),.3)
# 三 通铺
st(T(39),T(40),.3,.25,step); st(T(44),T(44,.35),.3,.22,step); put(memory_in(.7),T(39,.5)-.3,.22); put(swish(.35),T(40,.3),.35); [put(pop(520+i*90,330,.08),T(41,.2)+i*.11,.2) for i in range(3)]; put(rustle(.5),T(42,.12),.6); put(heartbeat(),T(42,.5),.3)
[put(thud(.25,70),T(43,.30+i*.12),.35) for i in range(4)]; put(low_sting(),T(43,.66),.22); put(shing(),T(44,.5),.4); st(T(44,.62),T(44,.85),.2,.3,step); put(thud(.35,62),T(45,.57),.5); put(creak(.3,160,120),T(45,.58),.25)
# 四 第36天
put(day_card(),T(46),.42); st(T(46,.1),T(46,.92),.42,.3,step); put(rustle(.3),T(47,.25),.3); put(step(),T(47,.25)+.95,.6); put(heartbeat(),T(47,.7),.35)
put(grip(.6),T(48,.05),.6); put(timestop(.6),T(48)-.02,.35); [put(tick(),T(48)+i*.62,.4) for i in range(int((T(49,1)-T(48))/.62))]; put(grip(.8),T(48,.5),.45); put(pop(520,820,.1),T(49,.4),.25)
[put(tick(),T(50)+i*.16,.34) for i in range(15)]; put(slide(.4),T(50,.70),.8); put(shing(),T(50,.76),.5); put(swish(.22),T(51,.08),.45); put(step(),T(51,.16),.5); put(clack(),T(51,.45),.3); st(T(51,.5),T(51,1),.34,.3,step)
st(T(51,.75),T(52,1),.4,.28,step); put(ding(1320,.8),T(52,.5),.22); st(T(53),T(53,1),.4,.26,step,.05)
[(st(T(54,i/3),T(54,i/3)+.35,.17,.3),put(pop(520,700,.09),T(54,i/3+.14),.2)) for i in range(3)]; st(T(55),T(55,1),.3,.28); [put(rustle(.25),T(56,.52)+i*.04,.35) for i in range(5)]; put(thud(.3,80),T(56,.56),.3); put(ding(392,1.5,.2),T(57,.2),.2)
put(munch(T(58,.5)-T(58)),T(58),.4); put(slap(),T(58,.6),.35)
# 五 第37天
put(day_card(),T(60),.42); st(T(60,.12),T(60,1),.4,.3); put(memory_in(.8),T(61)-.4,.24); put(drain(.8),T(61,.45),.45); st(T(62,.2),T(62,.32),.22,.25); st(T(62,.42),T(62,1),.36,.32)
st(T(64),T(64,.4),.33,.35,step); put(slap(),T(64,.42),.6); put(clink(1500),T(64,.44),.4); put(creak(.3,160,120),T(64,.62),.25); put(grip(.5),T(65,.08),.55); put(timestop(.6),T(65)-.02,.35)
CD=T(65); [put(tick(),CD+i,.34+.012*i) for i in range(36)]; [put(heartbeat(),CD+20+i*1.6,.12+.03*i) for i in range(9)]
for b,f in ((66,.5),(68,.75),(69,.9),(71,.5),(73,.2),(74,.45)): put(slide(.35),T(b,f),.55)
put(rustle(.3),T(67,.1),.3); put(plop(),T(67,.62),.3); put(pop(320,160,.1),T(68,.1),.22); put(ding(660,.9,.3),T(69,.4),.18); put(swish(.25),T(71,.15),.3); a=T(72,.45); b=T(75,.12); [put(mix(clink(2200+i*70),clack()*.3),a+i*(b-a)/6,.55) for i in range(7)]; [put(grip(.5),T(73,.1+i*.4),.5) for i in range(2)]
put(shing(),CD+35.02,.95); put(thud(.4,60),CD+35.02,.3); put(swish(.18),T(77,.33),.6); put(mix(slap(),clack()*.6),T(77,.37),.7); put(rustle(.3),T(77,.62),.25); put(pop(),T(76,.28),.15); put(pop(),T(76,.55),.15)
put(low_sting(),T(79,.1),.3); put(creak(.5,180,240),T(79,.3),.25); put(clink(),T(80,.12),.3); put(plank(),T(81,.2),.45); put(mix(creak(.5,150,220)*.5,plank()*.5),T(81,.6),.4); put(swish(.22),T(82,.10),.5); st(T(82,.22),T(82,.48),.24,.32,step); st(T(79,.9),T(80,.25),.34,.3,step); put(slap(),T(82,.5),.75); [put(clink(1900+i*120),T(82,.5)+.02+i*.035,.3) for i in range(9)]; put(rustle(.4),T(82,.72),.35); put(sparkle(.9,9),T(83,.08),.35); [put(clink(2200+i*160),T(83,.06)+i*.07,.25) for i in range(4)]
st(T(84),T(84,.9),.24,.25,step); [put(rustle(.3),T(84,.1+i*.2),.4) for i in range(4)]; put(clink(2600),T(85,.36),.4); put(sparkle(.7,7),T(85,.4),.25)
# 六 青石岭
st(T(86),T(86,1),.46,.34,step); put(drone(T(87,1)-T(87)+.3,55)*.25,T(87)); st(T(87),T(89,.95),.46,.3,step); put(memory_in(.6),T(87)-.3,.2); put(low_sting(),T(89,.4),.4); put(clink(1500),T(89,.1),.2)
st(T(90),T(90,.45),.36,.3); put(fuhum(T(91,.2)-T(90,.2),330),T(90,.2),.16); put(seal_break(),T(91,.16),.6); put(sparkle(1.4,18,1800,4600),T(91,.25),.35); put(whoosh(1.2,300,2600,.6),T(91,.1),.2)
put(ding(1047,1.2,.4),T(92,.1),.18); put(drone(T(93,1)-T(93)+.2,49)*.11,T(93)); put(fuhum(T(93,1)-T(93,.15),392),T(93,.15),.11); put(heartbeat(),T(93,.35),.4); put(heartbeat(),T(93,.35)+1.1,.4); put(heartbeat(),T(93,.35)+2.2,.3)
# 环境声
def am(a,b,f,g=1.): d=b-a; d>.2 and put(fade(f(d),.25,.25),a,g,amb)
morn=lambda d:wind(d)*.7+birds(d,1.2)*.6; yard=lambda d:murmur(d,220,1200)*.7+wind(d)*.4+birds(d,.5)*.3; dusk=lambda d:wind(d)*.8+birds(d,.3,1800,3000)*.25; room=lambda d:roomtone(d)+crackle(d,6)*.12+crickets(d)*.25; tea=lambda d:wind(d)*.9+murmur(d,200,800)*.25+birds(d,.25,1800,3000)*.2; night=lambda d:crickets(d)+wind(d)*.5; mem_=lambda d:wind(d)*.5
for a,b,f in ((0,8,morn),(8,9,tea),(9,19,yard),(19,39,dusk),(39,46,room),(46,54,morn),(54,57,yard),(57,58,night),(58,60,room),(60,63,dusk),(63,79,tea),(79,94,night)): am(T(a)-.1,(T(b) if b<94 else TOTAL)+.1,f)
def save(n,x,p): x=norm(x[:int(TOTAL*SR)],p); x=np.stack([x,x],1); w=wave.open(n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
save('sfx.wav',np.tanh(sfx*1.1),.9); save('amb.wav',amb,.9); print('ok',TOTAL)
