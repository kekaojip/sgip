# mix.py zh|en ：混音 -> som/mix-xx.wav，字幕 -> som/leg-xx.ass
import sys,re,json,wave,subprocess,os
import numpy as np
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
l=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));SR=48000;rng=np.random.default_rng(7)
T=open(f'{H}/tempo_{l}.hpp').read();NQ=int(re.search(r'NQ = (\d+)',T)[1]);LS,LE=[[float(x) for x in re.search(k+r'\[71\] = \{([^}]*)',T)[1].split(',')] for k in('LS','LE')]
_=json.load(open(f'{H}/som/voz-{l}.json'));V=_['v'];C=_['c']
def L(k,f=0): return LS[k]+(LE[k]-LS[k])*f if f<=1 else LE[k]+(f-1)*30
N=int((NQ/30+.1)*SR);mix=np.zeros((N,2));voz=np.zeros(N);mus=np.zeros((N,2))
t_=lambda d:np.arange(int(d*SR))/SR
no=lambda d:rng.standard_normal(int(d*SR))
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,min(b,23000)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
nm=lambda x:x/(np.abs(x).max()+1e-9)
def put(x,q,db,pan=0,bus=None):
    b=mix if bus is None else bus;i=int(q/30*SR);x=x*10**(db/20)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*np.sqrt((1-pan)/2)*1.2;b[i:i+len(x),1]+=x*np.sqrt((1+pan)/2)*1.2
def modes(d,M): t=t_(d);return sum(a*np.sin(2*np.pi*f*t+f)*np.exp(-t/k) for f,a,k in M)
def env(x,a,r): n=len(x);e=np.ones(n);A=int(a*SR);R=int(r*SR);A=min(A,n//2);R=min(R,n//2);e[:A]=np.linspace(0,1,A);e[n-R:]=np.linspace(1,0,R);return x*e
def porta(s=0,f=1): # 铁门闷响
    t=t_(1.1);b=np.sin(2*np.pi*(46*t+ (34/22)*(1-np.exp(-22*t))))*np.exp(-t/.16)*1.5;m=modes(1.1,[(98+s*3,.7,.28),(161,.45,.33),(247+s*5,.30,.26),(391,.17,.2),(618,.10,.15),(1012,.05,.1)]);r=bp(no(1.1),900,5200)*np.exp(-t/.05)*.35;c=np.zeros_like(t)
    for k in range(5): i=int((.05+.045*k)*SR);u=t[:len(t)-i];c[i:]+=np.sin(2*np.pi*(2100+300*k)*u)*np.exp(-u/.018)*.10*(1-k*.16)
    return nm(b+m+r+c)*f
def osso(): # 猴爪蜷指头
    d=.9;x=np.zeros(int(d*SR))
    for i,p in enumerate([0,.10,.17,.27,.33,.42,.55]): j=int(p*SR);u=t_(.05);y=(bp(no(.05),700,3800)*np.exp(-u/.006)+.6*np.sin(2*np.pi*(420+40*i)*u)*np.exp(-u/.010));x[j:j+len(y)]+=y*(.6+.4*rng.random())
    t=t_(d);cr=bp(np.sign(np.sin(2*np.pi*(38+26*t)*t))*(.5+.5*rng.random(len(t))),500,2400)*np.sin(np.pi*np.clip(t/.62,0,1))*.25
    return nm(x+cr)
def trovao(d=4.5): t=t_(d);c=hp(no(d),900)*np.exp(-t/.07)*.9+bp(no(d),200,2500)*np.exp(-t/.25);r=lp(no(d),130,3)*9*np.exp(-t/1.5)*(1+.5*np.sin(2*np.pi*3.1*t)*np.exp(-t));return nm(c+r)
def chuva(d,dentro): x=np.stack([no(d),no(d)],1);y=np.stack([(lp(hp(x[:,c],180),1300) if dentro else bp(x[:,c],500,9500)*.8+lp(x[:,c],400)*.8) for c in(0,1)],1);return y/ (np.abs(y).max()+1e-9)
def bed(fn,a,b,db,fa=.5):
    d=(b-a)/30+.6
    if d<=.7:return
    x=fn(d)
    if x.ndim==1:x=np.stack([x,x],1)
    n=len(x);k=min(int(fa*SR),n//2);e=np.ones(n);e[:k]=np.linspace(0,1,k);e[-k:]=np.linspace(1,0,k);i=max(0,int((a/30-.3)*SR));x=(x*e[:,None])[:N-i]*10**(db/20);mix[i:i+len(x)]+=x
def fogo(d): x=lp(no(d),350)*.35;y=np.zeros_like(x)
    # 噼啪
def fogo(d):
    x=lp(no(d),320)*.5;n=int(d*7)
    for _ in range(n): i=rng.integers(0,len(x)-3000);u=t_(.03);x[i:i+len(u)]+=bp(no(.03),1500,9000)*np.exp(-u/.004)*rng.random()*2.2
    return nm(x)*.8
def passaro(d):
    x=np.zeros(int(d*SR));q=.4
    while q<d-.6:
        for k in range(rng.integers(2,5)):
            u=t_(.09);f=rng.uniform(3200,4600);i=int((q+k*.13)*SR)
            if i+len(u)<len(x):x[i:i+len(u)]+=np.sin(2*np.pi*(f*u+rng.uniform(-6000,6000)*u*u))*np.sin(np.pi*u/.09)*.5
        q+=rng.uniform(1.2,3)
    return x+lp(no(d),500)*.05
def passo(s=0): u=t_(.12);return nm(lp(no(.12),700)*np.exp(-u/.018)+.5*np.sin(2*np.pi*90*u)*np.exp(-u/.03))
def madeira(f=300,d=.25): u=t_(d);return nm(modes(d,[(f,1,.035),(f*1.7,.6,.025),(f*2.9,.3,.015)])+bp(no(d),400,3000)*np.exp(-u/.008)*.6)
def gaveta(d=.45): u=t_(d);x=bp(no(d),250,1800)*np.sin(np.pi*np.clip(u/(d*.8),0,1))*.5;i=int(d*.78*SR);y=madeira(190,.2);x=np.concatenate([x,np.zeros(8000)]);x[i:i+len(y)]+=y;return nm(x)
def ferro(f=900,d=.5): u=t_(d);return nm(modes(d,[(f,1,.10),(f*1.52,.7,.08),(f*2.33,.5,.05),(f*3.4,.3,.03)])+hp(no(d),2500)*np.exp(-u/.006)*.8)
def whoosh(d=.45): u=t_(d);return nm(bp(no(d),300,2600)*np.sin(np.pi*u/d)**2)
def sub(d=2.4): u=t_(d);return nm(np.sin(2*np.pi*(30*u+ 26*(1-np.exp(-1.6*u))/1.6))*np.exp(-u/.9))
def corac(): u=t_(.5);x=np.sin(2*np.pi*48*u)*np.exp(-u/.05);i=int(.17*SR);y=x.copy();y[i:]+=.7*x[:-i];return nm(lp(y,140))
def molhado(d=.7): u=t_(d);return nm(bp(no(d),120,1100)*(.4+.6*np.abs(np.sin(2*np.pi*4.3*u)))*np.sin(np.pi*u/d)+.25*bp(no(d),1500,4000)*np.sin(np.pi*u/d)**3)
rev=(no(1.6)*np.exp(-t_(1.6)/.32));rev=lp(rev,3200);rev/=np.sqrt((rev**2).sum())
wet=lambda x,k=.35:nm(np.concatenate([x,np.zeros(int(.9*SR))])+k*fftconvolve(x,rev)[:len(x)+int(.9*SR)])
# 撞门时刻，和 base2.hpp 一致
Hh=[11,C['zhuang'],C['men'],C['shuo']+13,C['burang'],LS[44]+3,LS[48]+3,LS[48]+20];q=LS[50]+4;g=34
while q<LS[60]-6:
    if q<LS[52]-8 or q>LE[52]+6:Hh.append(q)
    if q>LS[53]:g=max(11.,g-1.2)
    q+=g
for i,h in enumerate(Hh): put(wet(porta(i%4),.25),h,-4 if h in(LS[44]+3,) else (1.5 if h==11 else -1.5) if h<LS[5] else -8.5 if h<LS[53] else -6.5)
put(sub(),LS[44]+3,-6)
# 环境
rain=lambda d:chuva(d,True);rout=lambda d:chuva(d,False)
bed(rain,9,C['mai']+3,-19);bed(rain,LS[34]-10,LS[63]+4,-17);bed(rout,L(63,.15),NQ-15,-13);bed(fogo,L(5,.20),LS[19]-8,-25);bed(passaro,LS[19]-8,LS[20]-6,-27);bed(passaro,LS[20]-6,LS[22],-31);bed(lambda d:lp(no(d),400)/4,LS[31],LS[33]-8,-20);bed(fogo,LS[33]-8,LS[34]-12,-26)
def zumb(d): u=t_(d);return np.sin(2*np.pi*100*u)*.5+np.sin(2*np.pi*200*u)*.25
bed(zumb,LS[30]-8,LS[31],-35)
# 事件
put(molhado(.8),20,-17,.1);put(madeira(240),LS[2]+4,-19,.2);put(ferro(1700,.2),C['gou']+7,-20,.1);put(ferro(1500,.2),C['gou']+16,-20,.1);put(whoosh(.25),C['zhuai']-3,-15);put(madeira(170,.3),C['zhuai']+2,-13)
d=(C['guan']-C['shi'])/30;u=t_(d);tam=nm(bp(no(d),90,900)*(.5+.5*np.abs(np.sin(2*np.pi*(9+14*u/d)*u)))+.5*lp(no(d),180,2))*(.25+.75*(u/d));put(tam,C['shi'],-10,-.2);put(nm(lp(no(.5),260,2)*np.exp(-t_(.5)/.07)+1.2*np.sin(2*np.pi*52*t_(.5))*np.exp(-t_(.5)/.12)),C['guan'],-1.5);put(sub(1.4),C['guan'],-8)
t0=L(5,.72);put(whoosh(.35),t0-2,-20,.2);put(nm(bp(no(.9),900,8000)*np.exp(-t_(.9)/.2)),t0+13,-15);put(ferro(1300,.3),L(6,.42),-20);put(nm(bp(no(.7),900,8000)*np.exp(-t_(.7)/.16)),L(6,.44),-19)
put(nm(bp(no(.08),300,2500)*np.exp(-t_(.08)/.012)),L(7,.24),-17)
for i in range(9): put(passo(i),LS[11]+14+i*13,-21,-.3+i*.1)
for i in range(6): put(passo(i),L(12,.8)+i*9,-22,.5-i*.08)
put(wet(osso(),.3),L(16,.30),-9);put(sub(1.6),L(16,.3),-13)
put(whoosh(),LS[17]+6,-13);put(madeira(210),LS[17]+30,-14,.3)
put(madeira(260),L(18,.66)+13,-15);put(gaveta(),L(18,.66)+24,-13)
for i in range(16): put(passo(i),LS[19]+4+i*12,-24,-.1-.02*i) if LS[19]+4+i*12<L(19,.36) or LS[19]+4+i*12>L(19,1.45) else None
for i in range(12): put(passo(i),L(19,1.45)+i*12,-23-i*1.3,.2+.04*i) if L(19,1.45)+i*12<LS[20]-14 else None
d=(LS[21]-LS[20])/30+.4;u=t_(d);mot=lp(np.sign(np.sin(2*np.pi*np.cumsum(62-26*np.clip(u/d,0,1))/SR))+.6*no(d),300)*np.clip(u/.6,0,1)*np.clip((d-u)/.5,0,1);put(nm(mot),LS[20]-6,-17,-.4);put(nm(lp(no(.25),900)*np.exp(-t_(.25)/.03)),LS[21]-4,-16,-.4)
a,b=LS[21],L(21,.74)
for i in range(int((b-a)/13)): put(passo(i),a+6+i*13,-20,.2*np.sin(i*.6))
for k in(14,22,30): put(wet(ferro(520,.4)*.6+porta(1)[:int(.4*SR)]*.5,.2),b+k,-17)
put(ferro(2300,.3),L(22,.35),-26);put(nm(bp(no(.6),1800,7000)*np.sin(np.pi*t_(.6)/.6)),L(26,.24),-22);put(sub(2.6),L(28,.62),-7);put(whoosh(.7),L(29,.22),-22)
put(whoosh(.3),L(33,.34),-17);put(gaveta(.5),L(33,.76),-11)
for i in range(7): put(passo(i),L(33,.38)+i*8,-22)
for q0,db in((LS[34]-2,-13),(L(34,.62)-2,-9),(L(39,.45),-15)): put(trovao(),q0+5,db)
u=t_(.4);put(nm(bp(no(.4),200,1600)*np.sin(np.pi*u/.4)),L(34,.60),-19)
for i,p in enumerate((16,24,30,35,39)): put(madeira(330+i*40,.15),LS[40]+p,-13-i*2.4,-.1*i)
for k in range(7):
    q0=LS[42]+k*30
    if q0<LS[44]-30: put(nm(bp(no(.03),2500,6000)*np.exp(-t_(.03)/.004)),q0,-27,.3)
put(madeira(180),LS[47]+3,-15)
for i in range(6): put(passo(i),LS[50]+i*7,-18)
put(madeira(150,.4),L(50,.99),-11);put(nm(lp(no(.2),500)*np.exp(-t_(.2)/.03)),L(51,.72),-8);put(madeira(120,.4),L(51,.72)+12,-13,-.4)
for f in(.02,.30,.55,.80,1.0): put(molhado(.75),L(52,f),-11,.1)
for f in(.1,.6): put(molhado(.7),L(46,f),-14,.1)
q=LS[53];g=26
while q<LS[60]-4: put(corac(),q,-9);q+=g;g=max(12,g-.7)
for i in range(int((LS[55]-LS[53])/12)): put(nm(bp(no(.16),300,2400)*np.sin(np.pi*t_(.16)/.16)),LS[53]+6+i*12,-22,(-1)**i*.3)
for k in range(5): put(ferro(1500+90*k,.18),L(55,.2+.16*k),-21,.2)
put(wet(osso(),.3),L(57,.05),-17);put(wet(ferro(700,.7),.4),LS[58]+11,-6);put(trovao(6),L(60,.12)-1,-1.5);put(wet(osso(),.5),L(61,.35),-10)
put(nm(np.sin(2*np.pi*(180+120*np.sin(2*np.pi*.8*t_(1.1)))*t_(1.1))*np.exp(-t_(1.1)/.5)*.3+porta(2)),L(63,.14),-13);put(nm(lp(no(.4),700)*np.exp(-t_(.4)/.07)),L(65,.60),-9)
for i in range(4): put(passo(i),L(63,.68)+i*12,-17)
put(sub(3),L(67,.35),-12);put(sub(3.5),L(69,.35),-8)
# 配乐：很低的长音，暖段一点点拨弦
def pad(d,ns,cut=420): u=t_(d);x=sum((2*((f*u*(1+dt)+k*.37)%1)-1) for k,f in enumerate(ns) for dt in(-.0025,.0025));return lp(x,cut,3)
def musica(a,b,ns,db,cut=420,fa=2.0):
    d=(b-a)/30
    if d<1:return
    for c,s in((0,1.),(1,1.003)):
        x=nm(pad(d,[f*s for f in ns],cut));k=min(int(fa*SR),len(x)//2);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);i=int(a/30*SR);x=x[:N-i];mus[i:i+len(x),c]+=x*10**(db/20)
mi=lambda m:440*2**((m-69)/12)
musica(C['shuo'],C['mai']+4,[mi(33),mi(40),mi(41)],-20);musica(LS[9]-10,LS[11]+30,[mi(33),mi(40),mi(48)],-24,300);musica(LS[15]-8,LS[17],[mi(32),mi(39),mi(40)],-19,500,.8)
musica(LS[23],LS[28],[mi(33),mi(45),mi(48)],-25,300);musica(L(28,.6),LS[30]-10,[mi(29),mi(36),mi(41),mi(42)],-19,460,1.0);musica(LS[30]-8,LS[33]-10,[mi(38),mi(45),mi(50),mi(53)],-22,620)
musica(LS[35],LS[41],[mi(33),mi(40),mi(41)],-22,380);musica(LS[46],LS[53],[mi(31),mi(32),mi(43)],-20,420);musica(LS[53],L(60,.1),[mi(32),mi(33),mi(44),mi(45)],-15,760,1.0)
def dedilha(ns,a,p,db):
    for i,m in enumerate(ns):
        if m: f=mi(m);u=t_(1.6);put(nm(sum(np.sin(2*np.pi*f*h*u)*np.exp(-u*(1.8+h*1.1))/h**1.4 for h in range(1,7))),a+i*p,db,.25*np.sin(i),mus)
dedilha([57,64,60,0,59,64,57,0,55,62,59,0,57,0],LS[12],17,-25);dedilha([57,64,69,64,60,67,64,0,57,64,69,0],LS[19]+4,16,-24);dedilha([64,0,62,0,60,0,57],L(19,1.5),20,-23)
# 「埋」：环境声和配乐一起断
g0,g1=int((C['mai']+3)/30*SR),int(C['shi']/30*SR)
for z in(mix,mus): z[g0:g0+300]*=np.linspace(1,0,300)[:,None];z[g0+300:g1]=0
g2=int((C['guan']+12)/30*SR);g3=int(L(5,.20)/30*SR)
for z in(mix,mus): z[g2:g2+4000]*=np.linspace(1,0,4000)[:,None];z[g2+4000:g3]=0
# 人声
for f,s,d,x in V:
    w=wave.open(f'{H}/som/{f}');y=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;y=resample_poly(y,2,1);y=hp(y,70);r=np.sqrt((y[np.abs(y)>.02]**2).mean());y=np.clip(y*(.125/r),-.95,.95);i=int(s*SR);y=env(y,.008,.03)[:N-i];voz[i:i+len(y)]+=y
e=np.abs(voz);k=int(.12*SR);e=np.convolve(e,np.ones(k)/k,'same');du=1-.38*np.clip(e/.05,0,1)[:,None];dm=1-.45*np.clip(e/.05,0,1)[:,None]
o=mix*du*.9+mus*dm+np.stack([voz,voz],1)*1.15;pk=np.abs(o).max();o=np.tanh(o*1.0)*.98
wf=f'{H}/som/pre-{l}.wav';w=wave.open(wf,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o.clip(-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',wf,'-af','loudnorm=I=-15:TP=-1.3:LRA=11','-ar','48000',f'{H}/som/mix-{l}.wav'],check=True);os.remove(wf);print('peak',pk,N/SR)
# 字幕
G=json.load(open(f'{H}/som/ting.json'));ev=[]
for f,s,d,x in V:
    b=f[:-4];W=G.get(b,{}).get('w',[])
    if l=='zh':
        us=[c for c in x if '\u4e00'<=c<='\u9fff'];ts=[]
        for wd,a,z in W:
            n=[c for c in wd if '\u4e00'<=c<='\u9fff' or c.isalnum()]
            for j in range(len(n)): ts.append(a+(z-a)*j/len(n))
        n=len(us);at=(lambda j:np.interp(j/n,np.arange(len(ts)+1)/len(ts),ts+[W[-1][2]])) if len(ts)>1 else (lambda j:d*j/n)
        ps=[p for p in re.split(r'[，。？！、]',x) if p];out=[]
        CT={'第二天小宇照常去厂里上班':['第二天','小宇照常去厂里上班'],'咱盖这楼不还欠着二十万吗':['咱盖这楼','不还欠着二十万吗'],'那根干得跟树枝似的指头':['那根干得跟树枝似的','指头'],'第二天小宇照常去厂里上班':['第二天','小宇照常去厂里上班']}
        for p in ps:
            if p in CT: out+=CT[p]
            elif len(p)<=11: out.append(p)
            else: m=len(p)//2;m=min((j for j in range(4,len(p)-3)),key=lambda j:abs(j-m)+(0 if p[j-1] in '的了着在你他她把让都就' and p[j-2:j] not in('你的',) else 2.2));out+=[p[:m],p[m:]]
        c=0
        for i,p in enumerate(out): k=len([q for q in p if '\u4e00'<=q<='\u9fff']);ev.append([s+at(c),s+(at(c+k) if i+1<len(out) else d),p]);c+=k
    else:
        ws=x.split();ts=[a for _,a,_ in W];n=len(ws);at=(lambda j:np.interp(j/n,np.arange(len(ts)+1)/len(ts),ts+[W[-1][2]])) if len(ts)>1 else (lambda j:d*j/n);i=0;gs=[]
        cur=[]
        for w_ in ws:
            cur.append(w_)
            if (len(' '.join(cur))>=15 and not re.fullmatch(r'(a|an|the|to|of|in|on|your|his|her|he|she|you|my|and|for|that|this|is|than|with|from)',w_,re.I)) or re.search(r'[.,?!]"?$',w_): gs.append(cur);cur=[]
        if cur: gs.append(cur)
        j=0
        while j<len(gs)-1:
            if len(gs[j+1])==1 and len(' '.join(gs[j]+gs[j+1]))<=23 and not re.search(r'[.?!]"?$',gs[j][-1]): gs[j]+=gs.pop(j+1)
            elif len(gs[j])==1 and len(' '.join(gs[j]+gs[j+1]))<=20 and not re.search(r'[.?!]"?$',gs[j][-1]): gs[j]+=gs.pop(j+1)
            else: j+=1
        for j,g_ in enumerate(gs): ev.append([s+at(i),s+(at(i+len(g_)) if j+1<len(gs) else d),' '.join(g_)]);i+=len(g_)
for i in range(len(ev)-1):
    if 0<ev[i+1][0]-ev[i][1]<.35: ev[i][1]=ev[i+1][0]
    ev[i][1]=min(ev[i][1],ev[i+1][0])
tc=lambda t:f'{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}'
F,S=('Noto Sans CJK SC Black',84) if l=='zh' else ('Archivo Black',82)
open(f'{H}/som/leg-{l}.ass','w').write(f'''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,{F},{S},&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,7,2,2,60,60,520,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''+''.join(f'Dialogue: 0,{tc(a)},{tc(max(b,a+.2))},L,,0,0,0,,{{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{p.strip(chr(34))}\n' for a,b,p in ev));print(len(ev),max(len(p) for _,_,p in ev))
# 嘴型：每帧人声的响度
b=[];q=SR//30
for i in range(NQ): b.append(float(np.sqrt((voz[i*q:(i+1)*q]**2).mean())) if (i+1)*q<=N else 0)
b=np.array(b);b=np.clip((b-.012)/.11,0,1)**.7;b=np.clip(b*(.72+.28*np.sin(np.arange(NQ)*1.9)),0,1);json.dump(dict(falas=[],palavras=[],boca=[round(float(x),3) for x in b]),open(f'{H}/som/tempo-{l}.json','w'))
