# 把挑好的录音接起来，写 beats.json（每段一格）、sp.json（每段开口和闭嘴的时间）、mouth.npz（口型）、voice.wav
import json,wave,numpy as np,os
S=json.load(open('segs.json'));R=24000;PJ=json.load(open('pian.json'));D=PJ['对时间'];PICK=json.load(open('挑遍.json'));ROOT=os.environ['PIAN_DIR']+'/'
def rd(n):
    w=wave.open(os.path.join(ROOT,PICK[n]));a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;h=240;e=np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1));on=np.where(e>.010)[0];i=max(0,on[0]*h-480);j=min(len(a),on[-1]*h+1440);b=a[i:j].copy();f=240;b[:f]*=np.linspace(0,1,f);b[-960:]*=np.linspace(1,0,960)
    r=np.sqrt((e[on]**2).mean());return b,r
A=[rd(s[0]) for s in S];ref=np.median([r for _,r in A]);SEC=set(D['章节停']);GAP=D.get('停顿',{})
t=D.get('开头',.45);out=[np.zeros(int(t*R),np.float32)];sp=[]
for i,(s,(a,r)) in enumerate(zip(S,A)):
    if i:
        g=.95 if s[0] in SEC else GAP.get(s[0]) or (.34 if s[0][2]=='a' else .14 if S[i-1][1][-1]=='，' else .26);out.append(np.zeros(int(g*R),np.float32));t+=int(g*R)/R
    k=(ref/r)**.75;sp.append((round(t,3),round(t+len(a)/R,3)));out.append(a*k);t+=len(a)/R
TAIL=D.get('尾',3.2);out.append(np.zeros(int(TAIL*R),np.float32));v=np.concatenate(out);T=round(len(v)/R*25)/25;v=v/abs(v).max()*.89
w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((v*32767).astype(np.int16).tobytes());w.close()
E=[round((sp[i][1]+sp[i+1][0])/2,3) for i in range(len(sp)-1)]+[T]
json.dump(dict(shots=[dict(end=e) for e in E]),open('beats.json','w'));json.dump(dict(cues=[]),open('story.json','w'));json.dump(dict(id=[s[0] for s in S],text=[s[1] for s in S],sp=sp,T=T),open('sp.json','w'),ensure_ascii=False)
h=480;n=len(v)//h;b=v[:n*h].reshape(n,h);e=np.sqrt((b*b).mean(1));e=np.convolve(e,[.25,.5,.25],'same');zc=(np.diff(np.sign(b),axis=1)!=0).mean(1);zc=np.convolve(zc,np.ones(5)/5,'same');ref=np.percentile(e[e>.01],80);o=np.clip((e/ref)**.75*1.15-.18,0,1);np.savez_compressed('mouth.npz',o=(o*255).astype(np.uint8),w=(np.clip((zc-.05)/.2,0,1)*255).astype(np.uint8))
print(T,len(S));print([(s[0],q[0]) for s,q in zip(S,sp) if s[0][2]=='a'])
