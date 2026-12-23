# -*- coding: utf-8 -*-
"""第 1 集的音乐和音效，全部自己合成，外加 sounds/ 里的真录音。时间跟 ep1t.py 走。python3 yin.py 输出.wav"""
import sys,math,subprocess,wave,numpy as np
from ep1t import T0,DUR,L,TOTAL
S=48000; N=int((TOTAL+.2)*S); MU=np.zeros((N,2)); FX=np.zeros((N,2)); rng=np.random.default_rng(3)
tt=lambda d:np.arange(int(d*S))/S
def put(x,t,g=1.,pan=0.,to=None,norm=True):
    B=FX if to is None else to; i=int(t*S)
    if i<0 or i>=N: return
    x=np.asarray(x,float)[:N-i]; x=x/(np.abs(x).max()+1e-9) if norm else x; B[i:i+len(x),0]+=g*x*math.cos((pan+1)*math.pi/4)*1.2; B[i:i+len(x),1]+=g*x*math.sin((pan+1)*math.pi/4)*1.2
_c={}
def ld(n,rate=1.):
    if n not in _c: _c[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'sounds/{n}.ogg','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=_c[n]; return x if rate==1 else np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
NM=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def hz(n): # 'D4' 'F#4'
    k=NM[n[0]]+(1 if '#' in n else -1 if 'b' in n else 0); return 440*2**((k+12*(int(n[-1])+1)-69)/12)
def env(u,d,a=.004,r=.05): return np.minimum(1,u/a)*np.clip((d-u)/r,0,1)
def pluck(f,d=.9,br=.5): # 拨弦：古筝、琵琶那一类
    p=int(S/f); n=int(d*S); b=rng.uniform(-1,1,p); b=np.convolve(b,np.ones(3)/3,'same')*(1-br)+b*br; o=np.zeros(n); k=0; q=b.copy()
    while k<n: m=min(p,n-k); o[k:k+m]=q[:m]; q=.996*(.5*q+.5*np.roll(q,1)); k+=p
    u=tt(d)[:n]; return o*np.exp(-u*2.2)*np.minimum(1,(d-u)*30)
def pizz(f,d=.32): u=tt(d); return (np.sin(2*np.pi*f*u)+.5*np.sin(4*np.pi*f*u)*np.exp(-u*18)+.25*np.sin(6*np.pi*f*u)*np.exp(-u*30))*np.exp(-u*13)*np.minimum(1,u*600)
def ep(f,d=.8): u=tt(d); return np.sin(2*np.pi*f*u+1.6*np.exp(-u*5)*np.sin(2*np.pi*f*2*u))*np.exp(-u*2.6)*env(u,d)
def sq(f,d=.12,duty=.25): u=tt(d); return np.where((u*f)%1<duty,1.,-1.)*env(u,d,.002,.02)*np.exp(-u*3)
def bell(f,d=1.6): u=tt(d); return sum(a*np.sin(2*np.pi*f*r*u)*np.exp(-u*k) for r,a,k in ((1,1,2.6),(2.76,.5,4),(5.4,.25,7),(8.9,.12,12)))
def flute(f,d): u=tt(d); v=1+.006*np.sin(2*np.pi*5.2*u)*np.minimum(1,u*3); return (np.sin(2*np.pi*f*np.cumsum(v)/S)+.22*np.sin(4*np.pi*f*np.cumsum(v)/S)+.04*rng.normal(size=len(u)))*env(u,d,.05,.09)
def choir(fs,d): u=tt(d); return sum(np.sin(2*np.pi*f*k*(1+.0018*q)*u+q*1.7)*w for f in fs for k,w in ((1,1),(2,.45),(3,.22),(4,.1)) for q in (-1,0,1))*np.minimum(1,u*3)*np.minimum(1,(d-u)*7)
def taiko(g=1.): u=tt(.9); return np.sin(2*np.pi*(120*np.exp(-u*22)/22*-1+52*u))*np.exp(-u*5.5)+.25*rng.normal(size=len(u))*np.exp(-u*60)
def wood(f=900): u=tt(.09); return np.sin(2*np.pi*f*u)*np.exp(-u*55)+.5*np.sin(2*np.pi*f*1.5*u)*np.exp(-u*70)
def shak(): u=tt(.06); return rng.normal(size=len(u))*np.exp(-u*60)
def noise(d,k): x=rng.normal(size=int(d*S)); return np.convolve(x,np.ones(k)/k,'same')
def whoosh(t,d,g,k=22,pan=0.): u=tt(d); put(noise(d,k)[:len(u)]*np.sin(np.pi*u/d)**2,t,g,pan)
def slide(t,d,a,b,g,wob=0.): u=tt(d); f=a*(b/a)**(u/d); f=f*(1+wob*np.sin(2*np.pi*7*u)); put(np.sin(2*np.pi*np.cumsum(f)/S)*env(u,d,.02,.05),t,g)
def dong(t,g=.8,f=46): # 手机喇叭放不出 50Hz，带一层中频敲击才听得见
    u=tt(1.8); x=np.sin(2*np.pi*(150*np.exp(-u*18)+f)*u)*np.exp(-u*4.5); put(np.tanh(x*2.2)*.7+.5*np.sin(2*np.pi*190*u)*np.exp(-u*14)+.35*noise(1.8,5)[:len(u)]*np.exp(-u*45),t,g*.62)
def gong(t,g=.6): u=tt(3.2); put(sum(np.sin(2*np.pi*f*u*(1+.012*np.exp(-u*3))+f)*np.exp(-u*k) for f,k in ((88,1.2),(131,1.5),(197,2.),(263,2.6),(351,3.4),(520,5))),t,g)
def tick(t,g=.2,f=1500): put(np.sin(2*np.pi*f*tt(.05))*np.exp(-tt(.05)*90),t,g)
def seq(s,t0,bpm,ins,g,t1=1e9,pan=0.,hold=1.,to=MU): # '音/拍 音/拍'，- 是停
    b=60/bpm; t=t0
    for w in s.split():
        n,k=w.split('/'); k=float(k)
        if t>=t1: break
        if n!='-': [put(ins(hz(q)) if ins in (pluck,pizz) else ins(hz(q),max(.08,k*b*hold)),t,g,pan,to) for q in n.split('+')]
        t+=k*b
    return t
def loop(s,t0,t1,*a,**k):
    t=t0
    while t<t1-.05: t=seq(s,t,*a,t1=t1,**k)
def cutm(t,d=.04): i=int(t*S); n=int(d*S); MU[i-n:i]*=np.linspace(1,0,n)[:,None] # 音乐在这一刻一刀掐掉（先写好的才会被掐）
a=lambda n,u=0.: T0[n]+u
z=lambda n: T0[n]+DUR[n]
# ================= 音乐 =================
MZ='F4+A4/1 -/.5 E4+G4/.5 F4+A4/1 C5/.5 A4/.5 G4+Bb4/1 -/.5 F4/.5 E4+G4/1.5 C4/.5 D4+F4/1 -/.5 E4/.5 F4+A4/1 D5/.5 C5/.5 Bb4/.5 A4/.5 G4/.5 E4/.5 F4+A4/2'; MB='F2/1.5 C3/.5 F2/1 A2/1 Bb2/1.5 F2/.5 C3/1 C2/1 D3/1.5 A2/.5 D3/1 C3/1 Bb2/1 C3/1 F2/2'
def muzak(t0,t1,g=1.): loop(MZ,t0,t1,104,ep,.085*g,pan=-.2); loop(MB,t0,t1,104,pizz,.16*g,pan=.1); [put(shak(),q,.022*g,.4,MU) for q in np.arange(t0,t1-.1,60/104/2)] # 办事大厅的背景音乐
muzak(0,a('gou')-.02)
seq('G4+C5+E5/.5 G4+C5+E5/.25 G4+C5+E5/.25 A4+C5+F5/.5 G4+C5+E5/.5 F4+B4+D5/.5 G4+C5+E5/1.5',a('gou'),150,lambda f,d:sq(f,d,.5),.05); seq('C3/.5 G3/.5 C3/.5 G3/.5 C3/.5 G2/.5 C3/1',a('gou'),150,pizz,.2); [put(bell(f,.9),a('gou',.02+.07*i),.09,.3,MU) for i,f in enumerate((1318,1568,2093))]
seq('E4/1.5 G4/.5 E4/1.5 B4/.5 A4/3',a('xun'),110,flute,.075); seq('E2/1 B2/1 E2/1 B2/1',a('xun'),110,pizz,.2)
u=tt(DUR['lian']); put(sum(np.sin(2*np.pi*f*u) for f in (55,58.3,110))*np.minimum(1,u*2)*np.minimum(1,(DUR['lian']-u)*12),a('lian'),.16,0,MU)
muzak(a('kua'),a('diban',.62))
def epic(t0,t1,g=1.,r=0): # 摆排场的和声加大鼓
    d=t1-t0; put(choir([146.8,220,293.7,370],d),t0,.20*g,0,MU); [put(taiko(),t0+q,.34*g,0,MU) for q in np.arange(.0,d-.1,.62)]; seq('D4/.5 A4/.5 D5/.5 E5/.5 F#5/1 E5/.5 D5/.5 A5/2',t0+.3,118,flute,.07*g,t1)
epic(a('tian',.5),z('tian'))
TH='D4/.5 E4/.5 F#4/.5 A4/.5 B4/1 A4/.5 F#4/.5 E4/.5 F#4/.5 E4/.5 D4/.5 B3/1 -/1 D4/.5 E4/.5 F#4/.5 A4/.5 D5/1 B4/.5 A4/.5 F#4/.5 E4/.5 D4/.5 E4/.5 D4/1 -/1'; TB='D3/1 A3/1 G2/1 D3/1 E3/1 B2/1 A2/1 A3/1 D3/1 A3/1 G2/1 B2/1 A2/1 E3/1 D3/1 A2/1'
def duiz(t0,t1,bpm=116,g=1.,ins=pluck,tr=1.): # 排队主题：古筝加木鱼
    loop(TH,t0,t1,bpm,ins,.17*g,pan=-.15); loop(TB,t0,t1,bpm,pizz,.17*g,pan=.15); b=60/bpm; [put(wood(820 if i%4 else 1100),t0+i*b/2,.045*g*(1 if i%2 else .6),.35,MU) for i in range(int((t1-t0)/b*2))]
duiz(a('ren',.85),z('shi'))
def zl(t0,g=.16): [put(pluck(hz(n),1.3),t0+i*.035,g*(.6+.04*i),-.3+.05*i,MU) for i,n in enumerate(('D3','E3','F#3','A3','B3','D4','E4','F#4','A4','B4','D5','E5','F#5','A5'))] # 古筝刮奏
k=a('ka'); zl(k+.05,.2); KB='D4+A4/1 F4/.5 G4/.5 A4/1 D5/1 C5/.5 A4/.5 G4/.5 F4/.5 G4/1 A4/1 D4+A4/1 F4/.5 G4/.5 A4/.5 C5/.5 D5/1 F5/.5 E5/.5 D5/.5 C5/.5 D5/2'
seq(KB,k+1.2,132,pluck,.20,k+6.5); seq('D2/1 D2/.5 D3/.5 F2/1 G2/1 A2/1 A2/.5 G2/.5 F2/1 C3/1 D2/1 D2/.5 D3/.5 F2/1 G2/1 Bb2/1 C3/1 D2/2',k+1.2,132,pizz,.24,k+6.5); [put(taiko(),k+1.2+i*60/132*2,.36,0,MU) for i in range(6)]; seq('D5/2 C5/1 A4/1 G4/1.5 F4/.5 G4/2 D5/2 F5/1 E5/1 D5/3',k+1.2,132,flute,.055,k+6.5)
SN='D3/.5 -/.5 F3/.5 -/.5 D3/.5 -/.5 G#3/.5 -/.5 A3/.5 -/.5 F3/.5 -/.5 E3/.5 -/.5 C#3/.5 -/.5' # 踮着脚
loop(SN,a('huzi',.0),a('huzi',1.9),132,pizz,.30); loop(SN,a('he'),a('he',2.95),146,pizz,.30); loop('-/.5 A4/.25 G#4/.25 -/1',a('he'),a('he',2.95),146,lambda f,d:pizz(f,.2),.10,pan=.4)
RI='G4/.5 B4/.5 D5/.5 B4/.5 E5/.5 D5/.5 B4/.5 G4/.5 A4/.5 C5/.5 E5/.5 C5/.5 D5/.5 B4/.5 A4/.5 D4/.5'; loop(RI,a('ri1'),a('nian'),150,lambda f,d:bell(f,.7),.085); loop('G2/1 D3/1 C3/1 D3/1',a('ri1'),a('nian'),150,pizz,.22); loop(RI,a('nian'),z('nian'),230,lambda f,d:bell(f,.5),.10); loop('G2/1 D3/1 C3/1 D3/1',a('nian'),z('nian'),230,pizz,.22)
seq('D4/1.5 E4/.5 F#4/1 A4/3',a('sannian'),100,flute,.085); seq('D3+A3/4',a('sannian'),100,pluck,.14)
GM='E5/.25 G5/.25 C6/.25 G5/.25 E5/.25 G5/.25 C6/.25 E6/.25 D5/.25 F5/.25 B5/.25 F5/.25 D5/.25 F5/.25 B5/.25 D6/.25'; GB='C3/.5 G3/.5 C3/.5 G3/.5 G2/.5 D3/.5 G2/.5 D3/.5'
def game(t0,t1,g=1.): loop(GM,t0,t1,150,sq,.034*g); loop(GB,t0,t1,150,lambda f,d:sq(f,d,.5),.042*g)
game(a('bai'),a('bai',.70)); seq('E4/.5 Eb4/.5 D4/.5 C#4/2',a('bai',.75),130,lambda f,d:sq(f,d,.5),.06); game(a('tan'),a('tan',1.5),.6); game(a('dao'),a('dao',1.35)); seq('E4/.5 Eb4/.5 D4/.5 C#4/2',a('dao',1.38),130,lambda f,d:sq(f,d,.5),.06)
duiz(a('zaikan',2.15),a('jiao',.0),130,.9)
seq('D5/1 A4/1 F#4/1 B4/1.5 A4/.5 F#4/1 E4/1 D4/2',a('jiao',1.8),96,flute,.09,z('jiao')); seq('D3+F#3+A3/2 G2+B3+D4/2 A2+C#4+E4/2 D3+A3/2',a('jiao',1.8),96,lambda f,d:ep(f,d),.06,z('jiao'))
seq('C5/.5 E5/.5 G5/.5 E5/.5 A5/.5 G5/.5 E5/.5 C5/.5 D5/.5 F5/.5 A5/.5 F5/.5 G5/.5 F5/.5 D5/.5 B4/.5',a('yuanli',.1),136,lambda f,d:bell(f,.5),.07,a('yuanli',3.45)); loop('C3/.5 G3/.5 E3/.5 G3/.5',a('yuanli',.1),a('yuanli',3.45),136,pizz,.2)
epic(a('tai',.2),a('biao',1.05),1.15); [put(taiko(),a('biao',.0)+q,.2+.1*i,0,MU) for i,q in enumerate((0,.2,.36,.5,.62,.72,.8,.88))]
seq('A3/.5 -/.5 C4/.5 -/.5 E4/.5 -/.5 D4/.5 -/.5',a('tishen',.1),120,pizz,.26,z('tishen')); 
u=tt(1.6); put(np.sin(2*np.pi*np.cumsum(180*(3.2)**(u/1.6))/S)*(u/1.6)*env(u,1.6,.1,.02),a('rou',.35),.14,0,MU)
[seq(f'{n}/1',a('dian',.35)+i*.42,60/.40,lambda f,d:sum(np.sin(2*np.pi*f*q*tt(d*1.1)*(1-(.03*tt(d*1.1) if i==3 else 0)))/q for q in (1,2,3,4,5))*env(tt(d*1.1),d*1.1,.03,.08),.12) for i,n in enumerate(('Bb3','A3','G#3'))]; u=tt(1.5); put(sum(np.sin(2*np.pi*np.cumsum(196*(1+.03*np.sin(2*np.pi*6*u))*(1-.03*u))/S*q)/q for q in (1,2,3,4,5))*env(u,1.5,.03,.3),a('dian',1.62),.15,0,MU)
muzak(a('huan'),a('gui')); muzak(a('gui'),a('zai',1.72),.45); game(a('gui'),a('gui',3.),.55)
duiz(a('wan',.75),z('wan')-1.0,132,1.15); seq('D4+F#4+A4+D5/4',z('wan')-1.0,120,pluck,.26); [put(taiko(),a('wan',.75)+i*60/132*2,.26,0,MU) for i in range(5)]
# ================= 环境 =================
def bed(n,t0,t1,g): x=ld(n); m=int((t1-t0)*S); x=np.tile(x,m//len(x)+1)[:m]; x=x/(np.sqrt(np.mean(x**2))+1e-9)*g; e=np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/2400); put(x*e,t0,1.,0,FX,False)
for p,q in ((a('tian'),a('ka')),(z('ka'),a('ri1')),(a('sannian'),a('bai')),(a('zaikan'),a('yuanli')),(a('tai'),a('dian'))): bed('amb_outdoor_1',p,q,.012); bed('amb_birds_1',p,q,.008)
def room(t0,t1): m=int((t1-t0)*S); x=np.convolve(rng.normal(size=m),np.ones(90)/90,'same'); put(x/np.sqrt(np.mean(x**2))*.006,t0,1.,0,FX,False)
room(0,z('lian')); room(a('kua'),a('diao')); room(a('dian'),a('wan'))
# ================= 说话的声音：没有人声，按字出泡泡音，每人一个音高 =================
WHO={'jie1':'jie','xun':'jie','lian':'jie','diban':'jie','ting':'jie','ren':'ma','huzi0':'hu','tishen':'han','jian':'han','sheifang':'han','fei':'han'}
P=dict(ni=(430,.050),jie=(300,.042),ma=(560,.050),hu=(120,.085),han=(215,.040),pang=(260,.0))
def spk(n,s):
    if s.startswith(('（','叮','……')) and s not in('……您先','……您也先','……谁放的','……这也要排队？'): return None
    if n=='ka' or n in('dian','biao','ri2','ri3'): return None
    if n=='huzi': return 'hu' if '位置' in s else 'han'
    if n=='he': return 'ni' if '板凳' in s else 'han'
    if n=='zaikan': return 'ni' if '三年' in s else 'han'
    if n=='jiao': return 'jie' if '3701' in s else 'han' if '您先' in s else 'ni'
    if n=='rou': return 'ni' if '不信' in s else 'han'
    if n=='huan': return 'ni' if '换' in s else 'jie'
    if n=='gui': return 'jie'
    if n=='zai': return 'jie' if '下一位' in s else 'ni'
    return WHO.get(n,'ni')
for n,_,C in L:
    for p,q,s in C:
        w=spk(n,s)
        if not w: continue
        f,g=P[w]; m=[c for c in s if c not in '，。？！…— ']; d=min(.115,(q-p-.25)/max(1,len(m))); up='！' in s
        for i in range(len(m)): v=f*(1+.10*math.sin(i*2.3+len(s)))*(1.35+.02*i if up else 1); x=tt(.062); put((np.sin(2*np.pi*v*x)+.45*np.sin(4*np.pi*v*x)+.2*np.sin(6*np.pi*v*x))*np.sin(np.pi*x/.062)**.7,a(n,p+.03+i*d),g*(1.5 if up else 1.),{'ni':-.2,'han':.2}.get(w,0))
# ================= 音效 =================
def stamp(t,g=.8): put(ld('wood_heavy_1'),t,g); put(ld('punch_heavy_1'),t,g*.6); put(ld('paper_2'),t+.05,.25)
stamp(a('ting',1.05)); put(ld('paper_1'),a('ting',.1),.2); put(ld('paper_3'),a('jie1',.0),.18)
put(ld('paper_4'),a('xun'),.4); whoosh(a('lian')-.12,.3,.35); dong(a('lian',.02),.7); put(ld('swish_1'),a('kua',.45),.3); put(bell(2093,.6),a('kua',.55),.10)
def fall(n,q): stamp(a(n,q-.33),.7); put(ld('latch_1'),a(n,q-.05),.6); put(ld('door_open_1'),a(n,q),.55); put(ld('wood_heavy_2'),a(n,q+.04),.6); slide(a(n,q+.08),.95,1500,240,.13)
fall('diban',.62); whoosh(a('diao')-.1,2.2,.34,40); whoosh(a('diao',.4),1.6,.2,16,.4); [put(ld('swish_%d'%(1+i%6)),a('diao',.3+.33*i),.14,(-1)**i*.5) for i in range(5)]
put(ld('body_fall_1'),a('tian',.32),.8); dong(a('tian',.32),.6); [(dong(a('tian',.8+.13*i),.5,50),put(ld('punch_heavy_%d'%(1+i%3)),a('tian',.8+.13*i),.35)) for i in range(4)]
u=tt(.42); put(np.sin(2*np.pi*np.cumsum(np.interp(u,[0,.12,.2,.42],[900,2600,700,180]))/S)*.6+.5*noise(.42,6)[:len(u)]*np.sin(np.pi*u/.42),a('ren'),.32) # 唱片一刹
whoosh(a('dui',.1),1.4,.12,40); put(ld('step_stone_1'),a('shi',.33),.3); whoosh(a('shi',.30),.25,.22); put(wood(1500),a('fei',.36),.14); put(wood(1500),a('fei',.62),.14)
# 出场卡
dong(k+.02,.7); whoosh(k-.02,.55,.55,60); x=ld('rock_1',.55); put(np.tile(x,2)[:int(.55*S)],k+.04,.5); put(ld('metal_heavy_1',.7),k+.44,.85); gong(k+.46,.30)
put(ld('creak_1'),k+.55,.45); put(ld('door_open_2',.8),k+.56,.55); put(ld('wood_heavy_3'),k+.98,.4); [put(ld('latch_1',1.1),k+.90+i*.055,.16+.01*i) for i in range(9)]; put(ld('metal_heavy_2',.8),k+1.42,.6)
[put(wood(1250),k+q,.12) for q in (1.10,1.40,1.68)]; whoosh(k+1.12,.2,.35); put(ld('metal_heavy_3'),k+1.36,.95); dong(k+1.36,.8); put(ld('pot_1'),k+1.38,.35)
[(whoosh(k+q-.02,.2,.22,14,-.4),put(ld('wood_mid_%d'%(1+i%3)),k+q+.14,.6,-.3)) for i,q in enumerate((1.42,1.54,3.0,4.1,5.05))]; put(ld('metal_heavy_1',.6),k+6.56,.7); whoosh(k+6.5,.5,.6,60); put(ld('door_close_1'),k+6.45,.5)
# 冷场：蛐蛐，一滴汗
def ququ(t0,t1,g=.035):
    for q in np.arange(t0,t1-.3,.62): x=tt(.30); put(np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*34*x)>0)*np.sin(np.pi*x/.30),q,g,.5)
ququ(a('sheifang',.1),z('sheifang')); slide(a('sheifang',.35),.35,900,520,.06); ququ(a('ban',.6),z('ban')); ququ(a('fei',1.9),z('fei'),.03)
[(dong(a('huzi',.05+.17*i),.45,40),put(ld('step_dirt_%d'%(1+i%6),.7),a('huzi',.05+.17*i),.5)) for i in range(3)]; dong(a('huzi',.5),.8); put(ld('leather_1'),a('huzi',.45),.4); [put(ld('step_stone_%d'%(1+i%5)),a('huzi',1.80+.16*i),.32) for i in range(4)]
u=tt(.5); x=np.sin(2*np.pi*np.cumsum(np.interp(u,[0,.12,.35,.5],[620,960,880,560]))/S)*np.sign(np.sin(2*np.pi*31*u)); put(np.convolve(x,np.ones(6)/6,'same')*np.sin(np.pi*u/.5)**.6,a('he',.12),.13,.5); put(ld('swish_4'),a('he',.02),.3); [put(ld('step_stone_%d'%(1+i%5)),a('he',.6+.16*i),.28) for i in range(3)]; [put(ld('step_stone_%d'%(1+i%5)),a('he',2.15+.16*i),.28) for i in range(3)]; put(ld('wood_mid_1'),a('he',1.75),.4); dong(a('he',2.95),.6); whoosh(a('he',2.88),.2,.3)
# 日月
def shan(t,d,g=.4): whoosh(t,d,g,9); [put(ld('paper_%d'%(1+i%5)),t+i*d/7,.16) for i in range(7)]; put(ld('wood_mid_2'),t+d,.35) # 折扇
shan(a('ri1'),.45); shan(a('ri2'),.35); shan(a('ri3'),.4); shan(a('nian'),.35); [shan(a('nian',.42+.34*i),.3,.3) for i in range(6)]; [put(bell(1046*2**(i*2/12),.8),a('nian',.42+.68*i),.18) for i in range(3)]; shan(a('sannian'),.45)
slide(a('ri1',.3),.7,300,700,.07); u=tt(1.2); put(np.sin(2*np.pi*np.cumsum(330+170*np.sin(np.pi*u/1.2))/S)*np.sin(np.pi*u/1.2)**.8,a('ri1',1.0),.13) # 打哈欠
[put(np.sin(2*np.pi*np.cumsum(240+480*(tt(.12)/.12)**2)/S)*np.sin(np.pi*tt(.12)/.12),a('ri2',.2+.3*i),.12,.3) for i in range(3)]; whoosh(a('ri2',.75),.35,.25); put(ld('wood_heavy_1'),a('ri2',1.10),.5); slide(a('ri2',1.2),.4,900,300,.08); put(ld('drink_1'),a('ri2',1.55),.25)
slide(a('ri3',.1),.8,520,260,.06,.04); put(ld('cloth_1'),a('ri3',1.0),.4); whoosh(a('ri3',1.36),.45,.45); slide(a('ri3',1.36),.5,300,1200,.13); dong(a('ri3',1.38),.5); slide(a('ri3',2.2),.5,700,180,.09)
# 手机
dong(a('hou'),.9); put(ld('punch_heavy_2'),a('hou'),.5); put(bell(1568,1.2),a('jian',.15),.13); put(bell(2349,1.2),a('jian',.27),.11); [put(ld('paper_%d'%(1+i%5)),a('bai',.08+.1*i),.2) for i in range(4)]; dong(a('bai',.70),.7); put(sq(988,.08),a('tan',.02),.08); put(sq(1318,.14),a('tan',.10),.08); put(ld('latch_1'),a('tan',1.58),.5); put(sq(1568,.1),a('tan',1.6),.08)
[put(ld('coins_%d'%(1+i%5)),a('dao',.05+.09*i),.35) for i in range(7)]; dong(a('dao',1.35),.8); dong(a('zaikan'),.7); whoosh(a('zaikan',2.10),.3,.3); [put(ld('cloth_%d'%(1+i%4)),a('zaikan',2.2+.07*i),.22,(i-3)*.2) for i in range(6)]
put(bell(783,1.4),a('jiao',.05),.28); put(bell(622,1.8),a('jiao',.40),.28); [put(ld('step_stone_%d'%(1+i%5)),a('jiao',1.85+.17*i),.3) for i in range(4)]; put(bell(2093,.9),a('jiao',3.05),.10)
[put(ld('chop_1',1.8),a('yuanli',q),.16) for q in (.35,1.25,2.15)]; [tick(a('yuanli',b+.06*i),.05,2600+90*i) for b in (.35,1.25,2.15) for i in range(9)]; dong(a('yuanli',3.5),.55); ququ(a('yuanli',3.9),z('yuanli'))
# 机缘
[put(ld('step_stone_%d'%(1+i%5),.85),a('tai',.15+.36*i),.34) for i in range(7)]; [put(bell(f,1.6),a('tai',2.5+.06*i),.08,.2) for i,f in enumerate((1046,1318,1568,2093,2637))]; whoosh(a('biao',-.05),1.0,.3,10); cutm(a('biao',1.05)); FX[int(a('biao',1.0)*S):int(a('biao',1.06)*S)]*=np.linspace(1,0,int(a('biao',1.06)*S)-int(a('biao',1.0)*S))[:,None]; put(bell(1760,1.6),a('biao',1.22),.22)
put(ld('step_stone_2'),a('tishen',.1),.3); put(ld('step_stone_3'),a('tishen',.28),.3); put(ld('bowl_1'),a('tishen',.45),.3); [put(ld('cloth_%d'%(1+i%4),1.3),a('rou',.36+.13*i),.26) for i in range(10)]
t0=a('rou',1.95); dong(t0,.9); d=z('rou')-t0; x=noise(d+.05,3); u=tt(d+.05)[:len(x)]; put(x[:len(u)]*np.minimum(1,u*20)*np.minimum(1,(d+.05-u)*20),t0,.20); slide(t0,.5,500,1500,.14,.05); u=tt(1.1); put(np.sin(2*np.pi*np.cumsum(900+160*np.sin(2*np.pi*8*u))/S)*env(u,1.1,.03,.1),t0+.1,.10)
put(ld('shatter_1',1.4),a('dian',.0),.15); stamp(a('dian',.35),1.); dong(a('dian',.35),.8)
put(ld('paper_2'),a('huan',3.4),.3); stamp(a('huan',2.6),.7); put(ld('coins_2'),a('gui',.35),.35); put(ld('coins_4'),a('gui',.5),.35); [put(sq(f,.1),a('gui',.2+.08*i),.05) for i,f in enumerate((784,988,1175,1568))]; put(ld('drink_2'),a('gui',2.95),.2); fall('zai',1.75)
whoosh(a('wan')-.1,1.3,.34,40); dong(a('wan',1.0),.7); gong(a('wan',1.0),.25); put(wood(1300),a('wan',2.0),.2); put(wood(1700),a('wan',2.12),.2)
# ================= 合 =================
A=int(a('ad')*S); Z=int(z('ad')*S); f=np.ones(N); f[A:Z]=0; f=np.convolve(f,np.ones(1200)/1200,'same'); f[A:Z]=0
def rev(x,g=.16): # 一点房间感
    o=x.copy()
    for d,k in ((.031,.5),(.047,.4),(.071,.3),(.109,.2)): i=int(d*S); o[i:]+=g*k*x[:-i,::-1]
    return o
M=rev(MU,.35)*1.9+rev(FX); M*=f[:,None]; M=np.tanh(M*1.15)/1.0; M=M/np.abs(M).max()*.92; e=np.ones(N); q=int(.5*S); e[-q:]=np.linspace(1,0,q); M*=e[:,None]
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(S); w.writeframes((M*32767).astype(np.int16).tobytes()); w.close(); print('好了',N/S)
