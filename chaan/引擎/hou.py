# 后期：配乐、音效、字幕、角标、来源落款。在工作目录里跑：python3 hou.py 画面.mp4|- 成片.mp4。每条片子自己的声音写在 shengyin.py
import sys,json,re,glob,subprocess,wave,numpy as np
SR=48000;D='yinxiao/';D2='sounds/'
Q=json.load(open('sp.json'));IDS=Q['id'];SP=Q['sp'];TX=Q['text'];END=Q['T'];n_=IDS.index
E=[0]+[s['end'] for s in json.load(open('beats.json'))['shots']]
def t_(k,f=0.):a,b=SP[n_(k)];return a+(b-a)*f
def c_(k):return E[n_(k)] # 这一段的切镜头时刻
N=int(END*SR);M=np.zeros(N);rng=np.random.default_rng(2);u=np.arange(N)/SR
def ld(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
_c={}
def snd(n):
    if n not in _c:g=glob.glob(D+f'*_{n}.ogg') or [D2+n+'.ogg'];_c[n]=ld(g[0])
    return _c[n]
def put(x,t,pk,sp=1.,hit=0.,cut=None):
    if isinstance(x,str):x=snd(x)
    if cut:x=x[:int(cut*SR)].copy();k=min(len(x),int(.12*SR));x[-k:]*=np.linspace(1,0,k)
    if sp!=1:x=np.interp(np.arange(0,len(x),sp),np.arange(len(x)),x)
    x=x/max(abs(x).max(),1e-6)*pk;i=int((t-hit/sp)*SR);j=max(0,-i);i=max(0,i);e=min(N,i+len(x)-j)
    if e>i:M[i:e]+=x[j:j+e-i]
def bp(x,lo,hi):X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);return np.fft.irfft(X,len(x))
def env(a,b,i=.5,o=.5):return np.clip(np.minimum((u-a)/i,(b-u)/o),0,1)
def steps(a,b,k='step_dirt',g=.36,pk=.13,sp=1.):[put(f'{k}_{i%5+1}',t,pk*(1 if i%2 else .8),sp) for i,t in enumerate(np.arange(a,b,g))]
def bed(n,a,b,g,sp=1.):
    x=snd('床_'+n);x=np.interp(np.arange(0,len(x),sp),np.arange(len(x)),x) if sp!=1 else x;x=x/abs(x).max();L=len(x);k=int(1.2*SR);o=np.zeros(N+2*L);w=np.ones(L);w[:k]=np.linspace(0,1,k)**.5;w[-k:]=np.linspace(1,0,k)**.5;i=int(a*SR)
    while i<b*SR:o[i:i+L]+=x*w;i+=L-k
    M[:]+=o[:N]*env(a,b,.8,.9)*g
def boom(t,g=1.):put('低音炮',t,.42*g);put('body_fall_2',t,.30*g,.6);n=int(1.6*SR);put(bp(rng.normal(size=n),40,420)*np.exp(-np.arange(n)/SR*3),t,.42*g)
def hum(a,b,f0,g): # 法阵、寒洞的低鸣
    x=sum(np.sin(2*np.pi*f0*k*u+.6*np.sin(2*np.pi*.23*k*u))/k for k in (1,2,3));M[:]+=x/2*env(a,b,.35,.45)*g
def ting(t,f=1760,g=.12,d=1.2):n=int(d*SR);q=np.arange(n)/SR;put(sum(np.sin(2*np.pi*f*k*q)*w for k,w in ((1,1),(2.76,.45),(5.4,.2)))*np.exp(-q*4.5),t,g)
wind=bp(rng.normal(size=N),120,900);wind/=abs(wind).max();gust=(.5+.5*np.sin(2*np.pi*u/5.3)*np.sin(2*np.pi*u/3.1))
W=lambda a,b,g:M.__iadd__(wind*gust*env(a,b,.15,.15)*g)
exec(compile(open('shengyin.py').read(),'shengyin.py','exec'))
# ---------- 混 ----------
v=ld('voice.wav')[:N];V=np.zeros(N);V[:len(v)]=v/abs(v).max()*.8;d=np.abs(V)[::480];d=np.convolve(d,np.ones(40)/40,'same');d=np.repeat(np.clip(d/.05,0,1),480);d=np.pad(d,(0,max(0,N-len(d))))[:N]
M*=1.25*(1-.38*d);rm=lambda x:20*np.log10(np.sqrt((x[d>.6]**2).mean())+1e-9);print('人声 %.1f dB，底子 %.1f dB'%(rm(V),rm(M)))
X=(M+V*1.3)*np.minimum(1,(END-u)/.6);X=np.tanh(X*1.05)/1.05;q=wave.open('mix.wav','wb');q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(X,-1,1)*32000).astype(np.int16).tobytes());q.close()
# ---------- 字 ----------
ts=lambda t:'%d:%02d:%05.2f'%(t//3600,t%3600//60,t%60);O=[]
def split(l): # 按标点断，一条不超过 16 个字
    l=l.replace('。」','」');P=[p for p in re.split(r'(?<=[，。？！])',l) if p.strip()];o=[]
    for p in P:
        if o and o[-1][-1] not in '。？！' and len(o[-1])+len(p)<=16:o[-1]+=p
        else:o.append(p)
    r=[]
    for p in o:
        if len(p)>19:
            m=min((i for i in range(5,len(p)-4)),key=lambda i:abs(i-len(p)/2)-(3 if p[i-1] in '，的了' else 0));r+=[p[:m],p[m:]]
        else:r.append(p)
    return [re.sub(r'[，。]+$|(?<=」)。$','',p) for p in r]
# 每条字幕的起点按录音里的停顿对：先按字数估，再贴到最近的停顿
h=480;e_=np.sqrt((V[:N//h*h].reshape(-1,h)**2).mean(1));quiet=np.convolve(e_,np.ones(5)/5,'same')
for (a,b),l in zip(SP,TX):
    P=split(l);n=[len(p)+.8 for p in P];C=[a]
    for k in range(1,len(P)):
        g=a+(b-a)*sum(n[:k])/sum(n);i0,i1=int((g-.55)*100),int((g+.55)*100);w=quiet[i0:i1]+np.abs(np.arange(i0,i1)/100-g)*.02;C.append((i0+int(np.argmin(w)))/100+.04)
    C.append(b+.12)
    for p,x,y in zip(P,C,C[1:]):O.append(f'Dialogue: 0,{ts(max(0,x-.04))},{ts(y-.04)},S,,0,0,0,,{p.replace("，"," ").replace("。"," ")}')
tag=lambda a,b,s,st='T':O.append(f'Dialogue: 1,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\fad(180,180)}}{s}')
for a_,b_,s_ in JIAOBIAO:tag(a_,b_,s_)
tag(LUOKUAN[0],END,LUOKUAN[1],'E')
H='''[Script Info]
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: S,WenQuanYi Zen Hei,68,&H00FFFFFF,&H00201A18,&H80000000,1,1,5,1,2,60,60,50
Style: T,WenQuanYi Zen Hei,38,&H00E8F4FA,&H00302824,&H80000000,0,1,3,0,9,48,48,40
Style: E,WenQuanYi Zen Hei,32,&H00E8F4FA,&H00302824,&H80000000,0,1,3,0,7,48,48,40
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
'''
open('sub.ass','w').write(H+'\n'.join(O)+'\n');print('\n'.join(o[12:23]+' '+o.split(',,')[-1] for o in O))
if sys.argv[1]!='-':subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-i','mix.wav','-vf','ass=sub.ass','-c:v','libx264','-preset','medium','-crf','23','-pix_fmt','yuv420p','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
