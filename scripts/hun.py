"""混音合片。放在 Eleven 的 sandbox 里跑（本机没有它的网络）：python3 hun.py yin.json 画面.mp4 成片.mp4
yin.json：{"chang":20,"di":[[文件,起,止,音量]…底噪，自动循环、淡入淡出],"dian":[[文件,秒,音量,左右-1~1]…一下一下的],
 "pang":[[文件,秒]…旁白],"jing":[[起,止,压到几成]…要安静的地方]}   文件都在 /workspace/in/ 里"""
import sys,json,subprocess,numpy as np,librosa,soundfile as sf,pyloudnorm as pn
R=48000;J=json.load(open(sys.argv[1]));N=int(J['chang']*R);IN=J.get('in','/workspace/in/')
def du(f):x,_=librosa.load(IN+f,sr=R,mono=False);x=np.atleast_2d(x);return np.vstack([x,x]) if len(x)==1 else x[:2]
def ping(x):return x/(np.sqrt((x**2).mean())+1e-9)*.06           # 底噪先拉到一样响，音量才好写
def jian(x):
    """掐掉前后的空白，声音才能卡准那一帧"""
    a=np.abs(x).max(0);k=np.where(a>a.max()*.02)[0];return x[:,max(0,k[0]-96):k[-1]+1]/(a.max()+1e-9)*.5
di=np.zeros((2,N));dian=di.copy();pang=di.copy()
for f,a,b,v in J.get('di',[]):
    x=ping(du(f));n=int((b-a)*R);y=np.tile(x,(1,n//x.shape[1]+2))[:,:n];k=int(min(.35,(b-a)/4)*R);e=np.ones(n);e[:k]=np.linspace(0,1,k);e[-k:]=np.linspace(1,0,k);i=int(a*R);n=min(n,N-i);di[:,i:i+n]+=(y*e*v)[:,:n]
t=np.arange(N)/R
for a,b,v in J.get('jing',[]):di*=1-(1-v)*np.clip(np.minimum((t-a)/.15,(b-t)/.25),0,1)
for f,s,v,*p in J.get('dian',[]):
    x=jian(du(f));p=p[0] if p else 0;i=int(s*R);n=min(x.shape[1],N-i);dian[:,i:i+n]+=x[:,:n]*v*np.array([[min(1,1-p)],[min(1,1+p)]])
HC={}
for f,s,*c in J.get('pang',[]):                 # [文件,放在第几秒,从录音第几秒,到第几秒]，不写后两个就是整条
    if f not in HC:x=du(f);HC[f]=x/(np.abs(x).max()+1e-9)*.8
    x=HC[f];x=x[:,int(c[0]*R):int(c[1]*R)].copy() if c else x.copy();k=480;x[:,:k]*=np.linspace(0,1,k);x[:,-k:]*=np.linspace(1,0,k);i=int(s*R);n=min(x.shape[1],N-i);pang[:,i:i+n]+=x[:,:n]
if J.get('shuo'):                               # 只出音效条：人声先空着，但在他说话的地方照样压低
    g=np.zeros(N)
    for a,b in J['shuo']:g[int(a*R):int(b*R)]=1
    k=int(.3*R);g=np.clip(np.convolve(g,np.ones(k)/k,'same')*1.5,0,1);di*=1-.6*g;dian*=1-.3*g
if pang.any():   # 有人说话时，底噪压到四成、音效压到七成
    k=int(.05*R);g=np.sqrt(np.convolve((pang**2).mean(0),np.ones(k)/k,'same'));g=(g>.01).astype(float);k=int(.3*R);g=np.clip(np.convolve(g,np.ones(k)/k,'same')*1.5,0,1);di*=1-.6*g;dian*=1-.3*g
x=(di+dian+pang).T;l=pn.Meter(R).integrated_loudness(x);x*=10**((J.get('xiang',-16)-l)/20);x=np.tanh(x/.89)*.89;sf.write('/tmp/yin.wav',x,R)
print('响度',round(l,1),'→',round(pn.Meter(R).integrated_loudness(x),1),'最高',round(float(np.abs(x).max()),2))
if sys.argv[2]=='-':subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/yin.wav','-b:a','256k',sys.argv[3]],check=True);sys.exit()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[2],'-i','/tmp/yin.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[3]],check=True)
