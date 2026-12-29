import sys,os,json;sys.path.insert(0,'yq')
from yinku import *
J=json.load(open('shijian.json'));S=J['S'];L=J['L'];La=[l['a'] for l in L];Lb=[l['b'] for l in L];Lp=[l['p'] for l in L]
for f,t0,a,b in J['V']: # 旁白：从 a 秒切到 b 秒，摆在 t0
    x=du(f)[int(a*SR):int(b*SR)];x=fade(x,.008,.03);fang(ren,x*(.13/np.sqrt((x[abs(x)>.01]**2).mean())),t0)
F=lambda x,t0,g: fang(xiao,x,t0,g);K=lambda n,t0,g=.4:F(ku(n),t0,g);A=lambda x,t0,g: fang(jing,x,t0,g)
def yu(d,lo=500,hi=7500,seed=1): # 雨：一层沙沙声加细碎的雨点
    r=np.random.default_rng(seed);n=r.standard_normal(int(d*SR));y=bp(n,lo,hi)*.5+lp(n,350)*.35
    for _ in range(int(d*45)):
        i=r.integers(0,len(y)-900);y[i:i+900]+=bp(r.standard_normal(900),1500,6000)*np.exp(-np.arange(900)/110)*r.uniform(.4,1.6)
    return fade(y*(1+.12*np.sin(2*np.pi*.23*t(d)[:len(y)])),.15,.15)
def hou(d=1.7): # 虎啸
    x=t(d);r=np.random.default_rng(5);f=np.interp(x,[0,.18,.7,d],[70,128,105,58])*(1+.03*np.sin(2*np.pi*27*x));ph=2*np.pi*np.cumsum(f)/SR;s=np.tanh(3*np.sin(ph)+1.6*np.sin(2.01*ph)+.9*np.sin(3.02*ph));n=bp(r.standard_normal(len(x)),200,1800);am=.55+.45*np.sin(2*np.pi*31*x+1.5*np.sin(2*np.pi*7*x));e=np.interp(x,[0,.09,.75,d],[0,1,.75,0])
    return norm(verb(np.tanh((bp(s,60,900)*1.1+n*.9*am)*1.6)*e+lp(s,140)*e*.6,.45))
def diyin(d): x=t(d);r=np.random.default_rng(8);return fade(lp(r.standard_normal(len(x)),160)*(.5+.5*np.sin(2*np.pi*23*x))**2,.2,.2) # 喉咙里咕噜
def luozi(): # 骡子叫：吸气一声高，吐气一声低，来三下
    y=np.zeros(int(2.0*SR));r=np.random.default_rng(3)
    for k,(t0,d,f0,f1) in enumerate(((0,.26,620,760),(.30,.34,300,230),(.72,.24,600,730),(1.0,.36,290,215),(1.42,.42,270,190))):
        x=t(d);f=np.linspace(f0,f1,len(x))*(1+.05*np.sin(2*np.pi*19*x));ph=2*np.pi*np.cumsum(f)/SR;s=np.tanh(2.5*np.sin(ph)+1.2*np.sin(2*ph))+bp(r.standard_normal(len(x)),500,3000)*.5;i=int(t0*SR);y[i:i+len(x)]+=bp(s,350,3200)*np.sin(np.pi*np.clip(x/d,0,1))**.6*(1 if k%2==0 else .8)
    return norm(lp(verb(y,.4),2600))
def huoshi(d): return fade(np.tile(ku('fire_1'),int(d*SR/len(ku('fire_1')))+1)[:int(d*SR)],.3,.3)
def tap(lst,t0,dt,n,g):
    for i in range(n): K(lst[i%len(lst)],t0+dt*i,g*(.85+.15*(i%2)))
ST=[f'step_stone_{i}' for i in range(1,6)];DI=[f'step_dirt_{i}' for i in range(1,7)]
# ---- 环境
A(birds(S[3],.7),0,.32);A(roomtone(S[3]),0,.2);A(birds(S[34]-S[33],1.2),S[33],.4)
A(yu(S[5]-S[3]+.05),S[3],1.0);A(lp(yu(S[24]-S[5],seed=2),2600),S[5],.55)
for a,b,g in ((S[9],S[10],.35),(S[15],S[17],.3),(S[21],S[22],.55)): A(yu(b-a,seed=4),a,g)
e=S[37];A(lp(yu(e-S[24],seed=6),2400),S[24],.42);x=lp(yu(D-e,seed=7),2200);x=x[:int((D-e)*SR)];x*=np.interp(t(len(x)/SR)[:len(x)],[0,1.6,60],[.40,.16,.12]);A(x,e,1.)
for a,b in ((S[22],S[33]),(S[34],D)): A(huoshi(b-a),a,.30);A(crackle(b-a,7),a,.16)
# ---- 面摊
tap(DI,.35,.52,4,.16);F(ku('bowl_1'),1.3,.12)
F(pop(700,330,.10),Lp[0][1]+.35,.5);F(pop(780,360,.10),Lp[0][1]+.80,.45)
for i in range(4): F(ding(880*2**([0,2,4,7][i]/12),.55,.6),Lp[0][2]+.2+.38*i,.2)
a,b=Lp[1][0]+.2,Lp[1][3]+.60
for k in range(26): F(tick(),a+(b-a)*(k/26),.09)
F(ding(1568,1.),b+.02,.34);F(sparkle(.7),b+.05,.14);K('bowl_2',S[2]+.3,.2);F(munch(2.4,5),S[2]+.8,.16);K('bowl_3',S[2]+2.2,.16)
# ---- 老虎
F(whoosh(.4,300,2500,.7),S[3]-.12,.4);tap(DI,S[3]+.1,.15,13,.34)
for i in range(4): F(norm(thud(.3,50)),S[3]+.25+.42*i,.40+.06*i)
F(norm(diyin(1.7)),S[3]+.1,.35);F(hou(),S[3]+1.72,1.15);F(norm(thud(.5,45)),S[3]+1.9,.6);F(whoosh(.35,300,2600,.4),S[4]-.1,.3)
# ---- 庙里
for t0 in (.62,1.52): F(pop(1500,520,.07),S[5]+t0,.42)
F(gulp(),S[5]+1.62,.2);F(rustle(.5),S[6]+.3,.22);F(rustle(.4),S[6]+5.0,.14)
F(rustle(.7),S[7]+.05,.4);K('cloth_1',S[7]+1.2,.3);K('cloth_2',S[7]+2.3,.24);tap(ST,S[8]+.15,.36,3,.22)
F(whoosh(.5,200,1400,.6),S[9],.14);F(low_sting(),Lp[11][2]+1.6,.30)
K('step_stone_2',S[12]+.4,.2);K('creak_1',Lp[12][1]+.25,.18);K('bowl_1',Lp[12][1]+1.5,.12);F(pop(420,200,.12),Lp[13][1]+.15,.42)
F(gulp(),Lp[14][0]+.2,.3);F(gulp(),Lp[14][0]+.62,.22);F(luozi(),Lp[14][1]+1.1,.42)
# ---- 行脚商
F(murmur(S[16]-S[15]+.4,220,1500),S[15],.26);tap(DI+ST,S[15]+.3,.17,36,.26);K('wood_mid_1',S[15]+5.,.25)
e=Lp[17][1];K('creak_2',e-1.1,.2);K('soft_drop_1',e-.62,.6);K('cloth_3',e+.2,.3);F(pop(700,330,.10),La[18]+.05,.55);F(ding(988,.6,.5),La[18]+.07,.22)
for i in range(3): F(pop(640+70*i,300+40*i,.10),La[19]+.25+.5*i,.5)
F(ding(1319,.8,.6),La[22],.28);F(sparkle(.6),La[22]+.05,.12)
F(murmur(S[20]-S[19]),S[19],.28);tap(ST,S[19]+.2,.40,11,.13);K('rustle_1',S[20]+.4,.3);K('wood_mid_2',S[20]+.9,.4);K('wood_mid_3',S[20]+1.3,.25)
for i in range(8): F(pop(900+90*(i%3),420,.06),S[21]+.3+.21*i,.2)
z=Lp[25][3];tap(ST,S[22]+.2,.42,int((z-S[22]-.3)/.42),.2);[K(f'bowl_{1+i%3}',S[22]+.6+.84*i,.12) for i in range(4)];F(rustle(.3),z+.2,.35);[K(f'bowl_{1+i%3}',z+.45+.13*i,.3) for i in range(4)];F(buzz(.18),z+.42,.1)
[K(f'bowl_{1+i%3}',S[23]+.1+.2*i,.2-.04*i) for i in range(4)]
tap(ST,S[24]+.1,.42,3,.2);K('cloth_4',Lp[27][2]+.1,.22);K('wood_mid_1',Lp[27][2]+1.2,.3);K('cloth_1',S[25]+.6,.2);F(ding(1175,.9,.5),La[29]+.35,.25)
u=Lp[30][1];K('drink_1',u+.2,.5);F(gulp(),Lp[31][0]+.6,.3);K('drink_2',La[31]+1.8,.4);F(gulp(),La[31]+2.9,.25);F(breath(.8),Lp[31][1]+1.2+.6,.4)
z=Lp[32][1];K('pot_1',z+.2,.3);K('bowl_2',z+1.45,.35);F(gulp(),z+1.5,.12);K('drink_1',Lp[33][1]+.05,.35);K('drink_2',Lp[33][1]+.9,.35);K('bowl_3',S[30]-.75,.3)
F(murmur(S[31]-S[30]),S[30],.14)
for w in (Lp[35][0]+.75,Lp[35][2]+.45,Lp[36][1]+.35): F(pop(760,380,.09),w,.4)
F(whoosh(.5,400,2600,.6),S[33]-.15,.3)
for i in range(4): F(bp(rng.standard_normal(int(.55*SR)),1800,6000)*np.sin(np.pi*np.linspace(0,1,int(.55*SR)))**2,S[33]+.3+.92*i,.12)
F(whoosh(.5,400,2600,.4),S[34]-.15,.24);F(norm(thud(.2,90)),La[41]+.5,.25);F(norm(thud(.2,95)),La[41]+.83,.25);F(ding(1319,.7,.5),La[42]+.05,.2)
# ---- 烤鞋、骰子、书生
K('cloth_2',S[36]+.4,.2);K('leather_1',Lp[43][1]+.7,.35);K('leather_2',Lp[43][1]+1.3,.3);K('wood_mid_2',Lp[43][2]-.1,.2)
def shai(t0,g):
    for i in range(6): F(clack(),t0-.55+.07*i,g*.22)
    for i,d in enumerate((0,.10,.17,.27,.36)): F(clack(),t0+d,g*(.6-.09*i))
shai(S[38]+1.05,.8);shai(S[38]+2.95,.8);shai(S[36]+2.95,.25);F(murmur(S[40]-S[38],300,1600),S[38],.3)
F(timestop(.5),Lp[46][1]+.1,.14);A(wind(S[42]-S[40]+1,150,700),S[40],.55);F(low_sting(),S[41]+.05,.22);tap(ST,S[43]+.05,.5,2,.18)
K('cloth_3',Lp[52][1]-.6,.4);F(swish(.4),Lp[52][1]-.62,.35);K('wood_mid_3',Lp[52][1]-.1,.25)
F(heartbeat(),Lp[53][1]+.1,.6);F(heartbeat(),Lp[53][1]+1.15,.65);F(pop(700,330,.10),La[54]+.05,.5);F(low_sting(),La[56]+.03,.95);F(norm(thud(.6,48)),La[56]+.03,.5)
for i in range(3): F(heartbeat(),S[46]+.15+.75*i,.5)
F(whoosh(.9,150,900,.6),S[47]+.1,.16);F(pop(380,240,.10),La[59]+.05,.35);F(low_sting(),La[61]+.55,.28)
K('cloth_4',S[49]+.5,.3);K('soft_drop_2',S[49]+1.2,.2);F(pop(520,640,.12),La[63]+.05,.25)
K('rustle_2',S[50]+1.1,.3);K('leather_2',S[51]+.02,.4);F(norm(thud(.18,95)),S[51]+.28,.3);F(ding(660,.9,.2),S[51]+1.35,.14)
chu()
