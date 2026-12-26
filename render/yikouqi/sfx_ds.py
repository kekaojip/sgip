import numpy as np
src=open('sfx_d2.py').read().split("z=Z[0]")[0].replace("D=[9.,7.5,8.,4.,7.,9.,11.,6.,13.,7.,14.]","D=[32.]"); exec(src)
def feng(t,d,g,f0=.02,f1=.10): # 一口气：沙沙的风，越来越亮再收
    n=int(d*SR); q=np.random.RandomState(3).normal(0,1,n); u=np.linspace(0,1,n); y=np.zeros(n); a=f0+(f1-f0)*np.sin(np.pi*u); v=0.
    for i in range(n): v+=a[i]*(q[i]-v); y[i]=v
    p(y/np.abs(y).max()*np.sin(np.pi*u)**.7,t,g)
def shui(t,g,d=1.0,f=.25): # 砸进水里
    n=int(d*SR); q=np.random.RandomState(5).normal(0,1,n); u=np.arange(n)/SR; y=np.zeros(n); v=0.
    for i in range(n): v+=f*np.exp(-u[i]*2.2)*(q[i]-v); y[i]=v
    p(y/np.abs(y).max()*np.exp(-u*4.5)*np.minimum(1,u*200),t,g)
p('布料',.3,.2); zhen(1.0,.35); hum(1.0,1.35,.16,180,520); p('挥动',1.5,.45,.7); p('拳打中_重',2.35,.6,.9); zhen(2.35,.6); hum(2.8,.7,.10,400,900)
a=3.4; ding(a+.35,.14,1100,1.4); p('挥动',a+.95,.35,.5); shui(a+1.35,.6); zhen(a+1.37,.55); shui(a+1.75,.75,1.7,.18); zhen(a+1.95,.7); p('衣服摩擦',a+1.6,.3); zhen(a+3.1,.4)
b=8.2
for t in (1.05,2.25,3.45): p('挥动',b+t-.35,.55,.45); zhen(b+t,.95); p('石头砸',b+t,.75,.75); p('身体倒地',b+t,.5,.7)
[p('脚步_石板',b+.68+i*.12,.42) for i in range(3)]; p('布料',b+1.1,.3); p('脚步_石板',b+1.42,.5); p('衣服摩擦',b+2.18,.4); [p('脚步_石板',b+2.62+i*.12,.42) for i in range(6)]; p('身体倒地',b+3.95,.6)
c=13.2; feng(c+.4,.6,.18); feng(c+1.0,2.1,.6); [p('布料',c+1.2+i*.28,.16,1.4) for i in range(6)]; 
d=17.4
for i in range(6): ding(d+.95+i*.30,.26,523.25*2**([0,2,4,7,9,12][i]/12),1.6)
hum(d+2.2,1.3,.14,200,600); zhen(d+2.45,.6); p('衣服摩擦',d+1.9,.25)
e=21.0
for i,t in enumerate((.45,.95,1.45)): zhen(e+t,.6+.12*i); shui(e+t,.35+.12*i); ding(e+t,.18,392*2**(i*4/12),1.2); p('布料',e+t,.3,.6)
[p('脚步_石板',e+2.38+i*.10,.30,1.5) for i in range(7)]; p('挥动',e+2.95,.6,.5); p('拳打中_轻',e+3.17,.45); p('布料',e+3.3,.35,.8); [p('布料',e+3.4+i*.2,.18,1.8) for i in range(5)]
f=25.4; [p('布料',f+.05+i*.2,.18,1.8) for i in range(4)]; p('挥动',f+.80,.4,1.2); p('木头_重',f+1.08,.4,1.3); p('喝水',f+1.65,.6); hum(f+1.8,.8,.10,300,150)
n=np.arange(int(.38*SR))/SR; p(np.sign(np.sin(2*np.pi*(92*n-55*n*n)))*np.sin(np.pi*n/.38)**.6*(.7+.3*np.sin(2*np.pi*31*n)),f+2.45,.16) # 打嗝
p('碎裂',f+1.20,.30,1.2); hum(f+3.1,.6,.10,400,900); g=29.0; ding(g+.75,.18,660,1.4); p('布料',g+1.5,.35); p('身体倒地',g+1.88,.8); S.save('sfx_ds.wav')
