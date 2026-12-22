"""配音 -> 每镜时间表：修音量、补停顿、逐句锚点。输出 vo_fix.wav / timing.json"""
import numpy as np,subprocess,json,wave,re
import os; os.environ['NOVO']='1'
import full
P=full.P; SR=48000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
T=np.load('chT.npy'); ch=open('chars.txt').read(); K=json.load(open('kind.json')); N=len(ch)
w=int(.012*SR); hop=SR//200
e=20*np.log10(np.sqrt(np.convolve(a**2,np.ones(w*2)/(w*2),'same')[::hop])+1e-7)
JOIN=75.42
# 每个标点处的切点：预测位置附近最安静的地方
cut={}; DT={int(k):v for k,v in json.load(open('dtw.json')).items()}
for i in range(N-1):
    if K[i]==0: continue
    lo,hi=T[i,1],T[i+1,0]; g=hi-lo
    if g>.07 and abs(DT.get(i,(lo+hi)/2)-(lo+hi)/2)<.12: cut[i]=(lo,hi,-60); continue
    c=DT.get(i,(lo+hi)/2); q=.15 if i in DT else .3; i0,i1=int((c-q)*200),int((c+q)*200); z=e[i0:i1]+np.abs(np.arange(i1-i0)-q*200)/60*8
    j=i0+int(z.argmin()); th=max(e[j]+6,-42); l=r=j
    while l>i0-20 and e[l-1]<th: l-=1
    while r<i1+20 and e[r+1]<th: r+=1
    cut[i]=(l/200,(r+1)/200,e[j])
# 镜头每句对应的字
pos=0; L=[]
for s in P:
    q=[]
    for a0,b0,t in s.subs:
        t=t.replace(' ','')
        if not t: q.append(None); continue
        assert ch[pos:pos+len(t)]==t,(s.name,t,ch[pos:pos+len(t)]); q.append((pos,pos+len(t)-1)); pos+=len(t)
    L.append(q)
assert pos==N
F=1.36  # 原镜头留白换成实际秒数时除以它
want={}  # 标点 -> 目标停顿
for i,(l,h,lv) in cut.items():
    g=h-l; front=h<JOIN+.2
    want[i]=max(g,{1:.26,2:.40,3:.62}[K[i]]) if front else g
mute=0
for n,s in enumerate(P[:-1]):
    r=[x for x in L[n] if x]
    if not r: continue
    i=r[-1][1]; last=s.subs[-1][1] if L[n][-1] else s.subs[0][0]
    tail=s.dur-last-.12; nx=P[n+1]; m=n+1; ex=0
    while not any(L[m]): ex+=P[m].dur/1.15; m+=1
    want[i]=max(want.get(i,0),(tail+P[m].subs[0][0])/F+ex if (tail>.3 or P[m].subs[0][0]>.2 or ex) else 0)
    if s.fade[1] or P[m].fade[0]: want[i]=max(want[i],.75)
# 切点落在字里（没停顿）的不强插
print('第一段后半切点:',' '.join(f'{ch[i-1:i+1]}|{ch[i+1:i+3]}@{cut[i][0]:.2f}-{cut[i][1]:.2f}' for i in cut if 43.5<cut[i][0]<76)); skip=[ch[i-3:i+1]+'|'+ch[i+1:i+4]+f' {cut[i][2]:.0f}dB' for i in cut if cut[i][2]>-27 and want[i]-(cut[i][1]-cut[i][0])>.02]
print('连读不插的:',skip)
HEAD=.75
out=[np.zeros(int(HEAD*SR))]; prev=0.; S=np.zeros(N);E=np.zeros(N); sh=HEAD; m_=[(0.,HEAD)]
def fade(x,f=int(.006*SR)):
    x=x.copy(); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); return x
for i in sorted(cut):
    l,h,lv=cut[i]; add=want[i]-(h-l)
    if lv>-27 or add<.02: continue
    c=(l+h)/2; out+= [fade(a[int(prev*SR):int(c*SR)]),np.zeros(int(add*SR))]; prev=c; sh+=int(add*SR)/SR; m_.append((c,sh))
out.append(fade(a[int(prev*SR):])); 
def mp(t): return t+[x for c,x in m_ if c<=t+1e-9][-1]
end=mp(len(a)/SR)
# 每字起止：标点处用切点
beg=T[:,0].copy(); fin=T[:,1].copy()
for i,(l,h,_) in cut.items(): fin[i]=l; beg[i+1]=h
x=np.concatenate(out); jt=mp(JOIN); g=np.ones(len(x)); j=int(jt*SR); g[:j]=10**(-4.9/20); x=x*g
total=end+2.3
x=np.append(x,np.zeros(int(total*SR)-len(x)+10))[:int(total*SR)]
with wave.open('vo_raw.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','vo_raw.wav','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=160:makeup=1.5,alimiter=limit=0.8:level=0','-ac','1','vo_fix.wav'],check=True)
# 每镜真实起点：下一镜第一句前 0.12 秒
st=[0.]*len(P)
for n,s in enumerate(P):
    if n==0: continue
    if any(L[n]):
        b=mp(beg[L[n][0][0]]); prv=mp(fin[L[n][0][0]-1]); st[n]=max(b-max(.12,s.subs[0][0]/F),prv+.05 if b-prv>.12 else (b+prv)/2)
for n,s in enumerate(P):
    if n and not any(L[n]): st[n]=st[n+1]-s.dur/1.15
st.append(total); R=[]
for n,s in enumerate(P):
    A=[(0.,0.)]; end_=st[n+1]-st[n]; last=None
    for (a0,b0,t),q in zip(s.subs,L[n]):
        if not q: continue
        r0=mp(beg[q[0]])-.03-st[n]
        if r0>A[-1][0]+.04: A.append((r0,a0))
        last=(mp(fin[q[1]])+.12-st[n],b0)
    if last and end_-last[0]>.3 and s.dur-last[1]>.2: A.append(last)
    A.append((st[n+1]-st[n],s.dur)); assert all(p[0]<q[0] for p,q in zip(A,A[1:])),(s.name,A)
    R.append([s.name,round(st[n],4),[[round(u,4),round(v,4)] for u,v in A]])
json.dump(dict(total=total,shots=R),open('timing.json','w'),ensure_ascii=False)
d=np.diff(st); print('总长',round(total,1),'补停顿',round(sh-HEAD,1),'秒；镜头最短',[(P[i].name,round(d[i],2)) for i in d.argsort()[:8]],'最长',[(P[i].name,round(d[i],2)) for i in d.argsort()[-5:]])
v=[(round(max((q[1]-p[1])/(q[0]-p[0]) for p,q in zip(r[2],r[2][1:])),2),r[0]) for r in R]; print('局部最快',sorted(v)[-14:])
