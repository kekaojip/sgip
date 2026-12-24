# 《飞升考试》整集音效。打碟的音乐他自己配，这里只留环境和动作声
import numpy as np,subprocess,wave,json,sys
S=48000; D=sys.argv[1]; OF={0:0,1:887,2:1677,3:2711,4:3748}; NF=4713; N=int(NF/25*S); out=np.zeros(N); rng=np.random.default_rng(1)
E={k:[0]+[s['end'] for s in json.load(open(f'b_d{k}.json'))['shots']] for k in range(5)}
A=lambda k,i,u=0.:OF[k]/25+E[k][i]+u # 第 k 段第 i 镜第 u 秒
_l={}
def ld(n):
    if n not in _l: _l[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+n+'.ogg','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    return _l[n]
def put(x,t,g):
    i=int(t*S); x=x[:max(0,N-i)]; out[i:i+len(x)]+=g*x/(np.abs(x).max()+1e-9)
t=lambda d:np.arange(int(d*S))/S
def note(f,t0,g,d=.16,k=14): u=t(d); put((np.sin(2*np.pi*f*u)+.35*np.sin(4*np.pi*f*u)+.15*np.sin(6*np.pi*f*u))*np.exp(-u*k)*np.minimum(1,u*400),t0,g)
def whoosh(t0,d,g,n=24): u=t(d); put(np.convolve(rng.normal(size=len(u)),np.ones(n)/n,'same')*np.sin(np.pi*u/d)**2,t0,g)
def dong(t0,g,f0=70): u=t(1.1); put(np.sin(2*np.pi*(160*np.exp(-u*18)+f0)*u)*np.exp(-u*4.5),t0,g); put(rng.normal(size=int(.05*S))*np.exp(-t(.05)*70),t0,g*.35)
def choir(t0,d,g,f=196.): u=t(d); put(sum(np.sin(2*np.pi*f*k*u*(1+.0015*q)+q)*w for k,w in((1,1),(1.5,.7),(2,.55),(2.5,.35),(3,.25)) for q in range(3))*np.minimum(1,u*5)*np.minimum(1,(d-u)*9),t0,g)
def thunder(t0,g): u=t(1.9); x=np.cumsum(rng.normal(size=len(u))); x-=np.convolve(x,np.ones(2400)/2400,'same'); put(x*np.exp(-u*2.1)*(1+.5*np.sin(u*23)),t0,g)
def sweep(t0,d,f0,f1,g): u=t(d); put(np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*u/d)/S)*np.sin(np.pi*u/d),t0,g)
def bell(t0,g,f=330): u=t(3.2); put(sum(np.sin(2*np.pi*f*r*u)*a*np.exp(-u*k) for r,a,k in ((.5,.5,.9),(1,1,1.2),(1.19,.5,1.6),(1.5,.4,2),(2,.6,2.4),(2.74,.3,3.5),(4.1,.2,6))),t0,g)
def chalk(t0,d,g): [put(ld('paper_%d'%(1+i%5))[:int(.09*S)],t0+i*.085,g) for i in range(int(d/.085))]
def scr(t0,g,d=.16): u=t(d); x=np.convolve(rng.normal(size=len(u)),np.ones(9)/9,'same'); put(x*np.sin(2*np.pi*np.cumsum(500+900*np.sin(np.pi*u/d))/S)*np.sin(np.pi*u/d),t0,g)
def card(t0,push=0): # 出场卡：滚、撞、开门、转、名牌、竹简、收
    whoosh(t0,.45,.55); [put(ld('wood_heavy_1')[:int(.1*S)],t0+.06+.09*i,.16) for i in range(4)]; dong(t0+.42,.65); put(ld('metal_heavy_1'),t0+.42,.32); put(ld('door_open_1'),t0+.46,.35); whoosh(t0+.62,.5,.20); [put(ld('metal_light_%d'%(1+i%3))[:int(.08*S)],t0+.64+.07*i,.14) for i in range(6)]; put(ld('metal_heavy_2'),t0+.98,.42)
    for i,a in enumerate((.98,1.08,1.40,1.72,2.04)): put(ld('plank_%d'%(1+i%3)),t0+a+.12,.36)
    put(ld('door_close_1'),t0+2.62,.35); push and put(ld('punch_light_1'),t0+2.62,.4); whoosh(t0+2.78,.42,.55)
bed=np.zeros(N); T=np.arange(N)/S
for n,a in (('amb_outdoor_1',.035),('amb_birds_1',.028)): x=ld(n); x=np.tile(x,N//len(x)+1)[:N]; bed+=x*a/np.sqrt(np.mean(x**2)+1e-12)
e=np.ones(N); mute=lambda a,b,v=0.:e.__setitem__((T>=a)&(T<b),v)
mute(A(0,2),A(0,3),.1); mute(A(0,6),A(0,8),.05); mute(A(0,12,.5),A(0,13),.25); mute(A(1,3),A(1,6)); mute(A(2,2,.42),A(2,3),0.); mute(A(2,5),A(2,5,2.2),0.); mute(A(2,7),A(2,8),.0); mute(A(2,9),A(2,14),.0); mute(A(3,2),A(3,3),0.); mute(A(3,4),A(3,5),.1); mute(A(3,6),A(3,17),0.); mute(A(4,1,1.0),A(4,3),0.); mute(A(4,4),A(4,5),.1); mute(A(4,10),A(4,11),0.); e=np.convolve(e,np.ones(1200)/1200,'same'); out+=bed*e
# ---- 开头 ----
for a in (.30,1.02): [put(ld('wood_mid_%d'%(1+i%3))[:int(.07*S)],A(0,0,a+i*.055),.30) for i in range(8)]; put(ld('slice_1'),A(0,0,a),.30)
put(ld('chop_1'),A(0,0,1.44),.4); whoosh(A(0,1),.9,.30); note(196,A(0,1,1.0),.12,.6,5); [note(f,A(0,1,1.95+i*.09),.07,.2) for i,f in enumerate((392,330))]
card(A(0,2),1)
u=t(5.2); eng=np.convolve(rng.normal(size=len(u)),np.ones(160)/160,'same')*(1+.8*np.sin(2*np.pi*23*u)); put(eng*np.clip((u-1.8)/1.6,0,1),A(0,3),.30)
[note(f,A(0,3,.15+i*.42),.055,.38,4) for i,f in enumerate((880,660)*4)]; whoosh(A(0,3,1.6),1.2,.12); [put(ld('swish_%d'%(1+i%6)),A(0,3,.5+i*.6),.09) for i in range(7)]; whoosh(A(0,3,4.65),.75,.75,10); put(ld('rustle_1'),A(0,3,4.8),.4)
put(ld('paper_1'),A(0,4,.08),.4); [chalk(A(0,4,.55+.42*i),.34,.26) for i in range(3)]; [note(f,A(0,4,1.85+i*.10),.09,.4,7) for i,f in enumerate((523,659,784))]
dong(A(0,6),.55); u=t(2.2); put(np.sin(2*np.pi*62*u)*(1+.6*np.sin(2*np.pi*7*u))*np.minimum(1,u*8)*np.minimum(1,(2.2-u)*6),A(0,6,.05),.18); note(1319,A(0,6,.95),.10,.5,8)
card(A(0,7)); [note(f,A(0,8,.9+i*.07),.06,.4,8) for i,f in enumerate((1568,2093,2637))]
[put(ld('rustle_%d'%(1+i%4)),A(0,9,.1+i*.85),.18) for i in range(3)]
[ (dong(A(0,10,.24+.24*i),.70,60+8*i),put(ld('punch_heavy_%d'%(1+i)),A(0,10,.24+.24*i),.4)) for i in range(3)]; choir(A(0,10,.3),1.8,.20)
whoosh(A(0,11,.15),2.0,.50,40); note(262,A(0,11,2.5),.06,.5,5); bell(A(0,12,.18),.40,392); [put(ld('soft_drop_%d'%(1+i%4)),A(0,12,.52+.05*i),.12) for i in range(7)]; whoosh(A(0,12,1.0),.5,.10)
# ---- 第一段（要不起到感动）：之前那条现成的 ----
src=open('sfx_d1.py').read(); ns={}; src=src.split('out=np.tanh')[0].replace("bed=np.zeros(N)\n","bed=np.zeros(N)\n",1).replace('out+=bed*e','pass'); exec(src,ns); q=ns['out']; i0=int(OF[1]/25*S); out[i0:i0+len(q)]+=q
# ---- 出窍 ----
note(1760,A(2,1,.12),.06,.12); note(2093,A(2,1,.24),.06,.2); dong(A(2,1,1.0),.75,52); put(ld('body_fall_1'),A(2,1,1.02),.5)
[put(ld('step_stone_%d'%(1+i%5)),A(2,2,.05+i*.17),.3) for i in range(3)]; put(ld('punch_heavy_1'),A(2,2,.50),.55); dong(A(2,2,.52),.6)
[note(f,A(2,3,.05+i*.36),.07,.34,3) for i,f in enumerate((932,698)*4)]; sweep(A(2,3,.35),.7,300,900,.12); [put(ld('step_stone_%d'%(1+i%5)),A(2,3,.1+i*.35),.16) for i in range(9)]
sweep(A(2,4,.42),.3,260,620,.12); sweep(A(2,4,.78),.3,330,760,.12); put(ld('leather_1'),A(2,4,1.18),.30); put(ld('creak_1')[:int(.4*S)],A(2,4,1.35),.2)
whoosh(A(2,5),.35,.7,10); u=t(.8); put(np.sin(2*np.pi*3100*u)*np.minimum(1,u*3)*np.minimum(1,(.8-u)*4),A(2,5,1.3),.012); choir(A(2,5,2.0),1.0,.10,147)
[ (put(ld('rock_%d'%(1+i)),A(2,6,a),.35),note(150-20*i,A(2,6,a),.10,.4,6)) for i,a in enumerate((.32,.72,1.07))]
note(523,A(2,7,.02),.09,.8,4); [chalk(A(2,7,a),d,.22) for a,d in ((.05,.40),(1.0,.5),(2.0,.5),(2.95,.5))]; sweep(A(2,7,.95),.45,300,800,.10); note(784,A(2,7,1.5),.05,.2); note(1047,A(2,7,2.8),.05,.2); put(ld('book_1'),A(2,7,4.56),.35); note(196,A(2,7,4.7),.14,.7,5); note(147,A(2,7,4.92),.14,.9,4)
[thunder(A(2,8,a),g) for a,g in ((.9,.14),(2.4,.24))]; whoosh(A(2,8),3.2,.10,60)
choir(A(2,9),2.55,.30,147); choir(A(2,9,.2),2.3,.14,294); [put(ld('metal_light_%d'%(1+i%3)),A(2,9,.3+i*.3),.08) for i in range(7)]
B=60/128
def zhuan(k,i0,i1,g=1.): # 打碟时的动作声：落地、搓盘、远雷。音乐他来配
    a,b=E[k][i0],E[k][i1]; n=int(np.ceil(a/B))
    while n*B<b:
        x=OF[k]/25+n*B; put(ld('soft_drop_%d'%(1+n%4)),x,.13*g); n%4==2 and scr(x+B*.5,.07*g); n%8==5 and [scr(x+B*.25*q,.06*g,.09) for q in range(4)]; n%16==0 and thunder(x,.10*g); n+=1
dong(A(2,10),.5); zhuan(2,10,11); card(A(2,11)); zhuan(2,12,14)
# ---- 放答案 ----
whoosh(A(3,0,.7),1.1,.18); [put(ld('step_stone_%d'%(1+i)),A(3,0,1.0+i*.14),.22) for i in range(4)]; whoosh(A(3,1,.32),.22,.6,8); dong(A(3,1,.42),.5); sweep(A(3,1,1.0),.35,240,520,.10)
dong(A(3,2),.6); u=t(1.5); put(np.sin(2*np.pi*55*u)*np.minimum(1,u*4)*np.minimum(1,(1.5-u)*8),A(3,2,.05),.18); [put(ld('leather_%d'%(1+i%2)),A(3,3,.5+i*.5),.14) for i in range(4)]; card(A(3,4))
whoosh(A(3,5),.3,.4); zhuan(3,6,7,.8); put(ld('leather_2'),A(3,6,.42),.45); note(110,A(3,6,.45),.18,.3,8); whoosh(A(3,6,1.15),.65,.7,14); sweep(A(3,6,1.2),.6,200,1400,.10)
dong(A(3,7,.02),.5); zhuan(3,7,10,.7); [ (note(f,A(3,7,a),.10,.35,7),) for a,f in ((.25,659),(.72,784),(1.14,880),(1.56,988),(1.98,1175))]; whoosh(A(3,9,.55),.65,.45); dong(A(3,9,1.22),.55)
sweep(A(3,10,.05),.25,300,700,.14); card(A(3,11)); zhuan(3,12,13,.6); [put(ld('cloth_%d'%(1+i%4)),A(3,12,.2+i*.35),.18) for i in range(5)]
u=t(1.95); put(np.sin(2*np.pi*np.cumsum(700+500*np.sin(2*np.pi*5*u))/S)*np.sign(np.sin(2*np.pi*47*u))*np.minimum(1,u*20)*np.minimum(1,(1.95-u)*20),A(3,13),.10); [scr(A(3,13,.06+i*.17),.16,.15) for i in range(11)]
[scr(A(3,14,.05+i*.12),.14,.1) for i in range(3)]; u=t(.35); put(rng.normal(size=len(u))*np.exp(-u*9)*np.sin(u*900),A(3,14,.42),.22); note(147,A(3,14,.5),.14,.8,4); put(ld('paper_3'),A(3,14,.5),.25)
[note(f,A(3,15,.40+i*.16),.10,.5,5) for i,f in enumerate((440,415,392,370))]; u=t(.12); [put(np.sin(2*np.pi*np.cumsum(500+900*(u/.12)**2)/S)*np.sin(np.pi*u/.12),A(3,15,a),.12) for a in (.72,1.12)]
put(ld('leather_1'),A(3,16,.42),.5); dong(A(3,16,.44),.6); dong(A(3,16,.9),.6); dong(A(3,16,1.36),.6); zhuan(3,16,17,1.2)
whoosh(A(3,17),.24,.35); bell(A(3,17,.22),.62,262); put(ld('metal_heavy_3'),A(3,17,.22),.3)
sweep(A(3,18,.1),.3,300,640,.10); put(ld('wood_heavy_2'),A(3,18,.32),.3); [put(ld('latch_1')[:int(.05*S)],A(3,18,.5+i*.05),.20) for i in range(11)]; note(196,A(3,18,1.0),.10,.6,5)
# ---- 放榜 ----
[note(f,A(4,0,.02+i*.11),.16,.5,5) for i,f in enumerate((523,659,784,1047))]; dong(A(4,0,.36),.55); [put(ld('paper_%d'%(1+i%5)),A(4,0,.2+i*.21),.14) for i in range(18)]
r=np.random.RandomState(2); u=t(3.0); cr=np.convolve(rng.normal(size=len(u)),np.ones(5)/5,'same')*(1+.5*np.sin(2*np.pi*3.1*u))*np.minimum(1,u*4); put(cr*np.where(u<2.98,1,0),A(4,0,.42),.13); [put(ld('punch_light_%d'%(1+i%3))[:int(.05*S)],A(4,0,.5+r.rand()*2.85),.12) for i in range(60)] # 欢呼拍手，到「官」字一刀切
[dong(A(4,1,.58+.16*i),.55,64) for i in range(3)]; note(98,A(4,1,1.08),.16,.8,4)
u=t(2.2); put(np.convolve(rng.normal(size=len(u)),np.ones(80)/80,'same')*np.sin(np.pi*u/2.2),A(4,2,.1),.10); u=t(.35); put(np.sin(2*np.pi*np.cumsum(np.interp(u,[0,.1,.25,.35],[640,900,820,500]))/S)*np.sign(np.sin(2*np.pi*31*u))*np.sin(np.pi*u/.35),A(4,2,2.35),.09)
[ (put(ld('paper_%d'%(1+i%5)),A(4,3,a),.42),whoosh(A(4,3,a),.14,.16)) for i,a in enumerate((0,.42,.78,1.06,1.28,1.46,1.62,1.76,1.90))]; dong(A(4,3,2.05),.45); card(A(4,4))
choir(A(4,5),2.75,.26,262); choir(A(4,5,.1),2.6,.12,392); sweep(A(4,5),2.7,160,560,.08); [put(ld('wood_mid_%d'%(1+i%3)),A(4,5,.2+i*.3),.14) for i in range(8)]
u=t(8.0); w_=np.convolve(rng.normal(size=len(u)),np.ones(90)/90,'same')*(1+.4*np.sin(u*1.3)); put(w_*np.minimum(1,u)*np.minimum(1,(8.-u)),A(4,6),.10); [put(ld('paper_%d'%(1+i%5)),A(4,6,.4+i*1.1),.07) for i in range(6)]; [put(ld('book_%d'%(1+i)),A(4,7,.2+i*.8),.22) for i in range(3)]
[note(f,A(4,8,1.0+i*.62),.07,1.4,2.2) for i,f in enumerate((440,392,330))]
for a in (.55,1.27): [put(ld('wood_mid_%d'%(1+i%3))[:int(.07*S)],A(4,9,a+i*.055),.28) for i in range(8)]; put(ld('slice_1'),A(4,9,a),.26)
put(ld('chop_1'),A(4,9,1.69),.35); [note(f,A(4,9,2.0+i*.45),.06,1.4,2.2) for i,f in enumerate((294,262))]
choir(A(4,10),2.3,.30,147); choir(A(4,10,.3),2.0,.16,220); [note(1175,A(4,10,.38+.07*i),.03,.1) for i in range(6)]; u=t(.3); put(rng.normal(size=len(u))*np.exp(-u*12)*np.sin(u*700),A(4,11),.12); put(ld('latch_1'),A(4,11),.4)
[put(ld('bowl_%d'%(1+i%3)),A(4,11,.35+i*.75),.16) for i in range(5)]; [put(ld('drink_%d'%(1+i%2)),A(4,11,.8+i*1.3),.12) for i in range(3)]; put(ld('leather_1'),A(4,12,.12),.15); put(ld('drink_1'),A(4,13,1.75),.40); put(ld('bowl_1'),A(4,13,2.75),.30); note(523,A(4,13,3.0),.06,.6,6)
a0,b0=A(1,5),A(1,5)+13.88; out[int(a0*S):int(b0*S)]=0 # 广告只留广告自己的声音
x=np.tanh(out*1.15); w=wave.open('/tmp/snd_all.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((x*30000).astype('<i2').tobytes()); w.close(); print(N/S,a0,[round(20*np.log10(np.sqrt(np.mean(x[int(a*S):int((a+2)*S)]**2))+1e-9)) for a in range(0,188,2)])
