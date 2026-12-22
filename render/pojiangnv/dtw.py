import numpy as np,json,subprocess,re
src=open('kws.py').read().split("T=np.load")[0]
def feat(f):
    g={}; exec(src.replace('vo.mp3',f),g); return g['X']
Xn,Xo=feat('vo.mp3'),feat('vo_old.mp3')
# 旧版字时间：用旧对齐重算
import shutil,os
os.makedirs('t',exist_ok=True)
for f in('align6.py','破羊女_全篇旁白.txt'): shutil.copy(f,'t/'+f)
shutil.copy('vo_old.mp3','t/vo.mp3')
subprocess.run(['python3','align6.py','9','母羊停住','村长带着'],cwd='t',capture_output=True)
To=np.load('t/chT.npy');Tn=np.load('chT.npy');K=json.load(open('kind.json'));ch=open('chars.txt').read()
A,B=Xo[:5105],Xn[:4400]
n,m=len(A),len(B); from math import inf
D=np.empty((n,m),np.float32)
for i in range(n): D[i]=np.sqrt(((A[i]-B)**2).mean(1))
C=np.full((n+1,m+1),1e9,np.float32);C[0,0]=0; bt=np.zeros((n+1,m+1),np.uint8); band=500
for i in range(1,n+1):
    c=i*m//n
    p=C[i-1];r=C[i]
    lo,hi=max(1,c-band),min(m,c+band); prev=float(r[lo-1]); d=D[i-1]
    for j in range(lo,hi+1):
        x,y,z=p[j-1],p[j]+.12,prev+.12
        if x<=y and x<=z: v=x;b=0
        elif y<=z: v=y;b=1
        else: v=z;b=2
        prev=float(v+d[j-1]); r[j]=prev; bt[i,j]=b
i,j=n,m;M=np.zeros(n+1)
while i>0 and j>0:
    M[i]=j; b=bt[i,j]
    if b==0:i-=1;j-=1
    elif b==1:i-=1
    else:j-=1
hit=ch.index('母羊停住'); s=[]
for i in range(hit-1):
    if K[i]==0: continue
    c=(To[i,1]+To[i+1,0])/2; s.append((i,round(M[int(c*100)]/100,2),round((Tn[i,1]+Tn[i+1,0])/2,2)))
for i,x,y in s: print(ch[max(0,i-3):i+1]+'|'+ch[i+1:i+4],K[i],'互对',x,'字数对',y,'<<<' if abs(x-y)>.15 else '')
json.dump({str(i):x for i,x,y in s},open('dtw.json','w'))
