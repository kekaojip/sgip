import re,subprocess,numpy as np,json
SR=16000
a=np.frombuffer(subprocess.run('ffmpeg -v error -i vo.mp3 -ac 1 -ar 16000 -f s16le -'.split(),capture_output=True).stdout,np.int16)/32768.
e=np.sqrt(np.convolve(a**2,np.ones(320)/320,'same')[::160]+1e-12); db=20*np.log10(e); sp=db>-41
g=[];i=0
while i<len(sp):
    j=i
    if not sp[i]:
        while j<len(sp) and not sp[j]: j+=1
        if j-i>=9: g.append((i/100,j/100))
        i=j
    else: i+=1
st=g[0][1] if g[0][0]<.05 else 0.; en=len(a)/SR if g[-1][1]<len(a)/SR-.06 else g[-1][0]
g=[x for x in g if x[0]>st and x[1]<en]
G=np.array([b-a for a,b in g]); print('停顿数',len(g),np.histogram(G,[.09,.12,.18,.25,.35,.45,.55,.7,.9,1.5,5]))
kind=[];ch='';C=[]
for l in open('破羊女_全篇旁白.txt').read().split('\n'):
    if not l.strip():
        kind[-1]=3; continue
    for x in l.strip():
        if x in '，。？！、': kind[-1]=1
        else: ch+=x; kind.append(0)
    kind[-1]=2
N=len(ch); B=[(st,st)]+g+[(en,en)]; m=len(B); bad=np.array([ {0:0,1:.8,2:3.,3:6.}[k] for k in kind]); cb=np.r_[0,np.cumsum(bad)]
rate=float(sum(B[j][0]-B[j-1][1] for j in range(1,m)))/N
print('字',N,'每字',round(rate,3))
def run(rate):
    D=np.full((m,N+1),1e18);K=np.zeros((m,N+1),int);D[0,0]=0
    for j in range(1,m):
        d=B[j][0]-B[j-1][1]; gl=B[j][1]-B[j][0]
        for n in range(1,int(d/rate*2)+4):
            r=np.log((d+.03)/(n*rate+.05)); c=14*r*r*min(1.2,(n/5)**.5+.2)
            # 段 [c0,c0+n)
            c0=np.arange(0,N-n+1); inner=cb[c0+n-1]-cb[c0]
            kd=np.array(kind)[c0+n-1]
            pp=np.where(kd==0,(1.2+14*max(0,gl-.1)),np.where(kd==1,4*max(0,gl-.55),6*max(0,.3-gl)))
            if j==m-1: pp=np.where(c0+n==N,0,1e17)
            v=D[j-1,c0]+c+inner+pp; t=D[j,c0+n]; w=v<t
            D[j,c0+n]=np.where(w,v,t);K[j,c0+n]=np.where(w,n,K[j,c0+n])
    c=N;R=[]
    for j in range(m-1,0,-1): n=K[j,c];R.append((c-n,c,B[j-1][1],B[j][0]));c-=n
    return D[m-1,N],R[::-1]

kd_=np.array(kind); starts=[0]+[i+1 for i in range(N) if kind[i]>0]
rate=.146; SK=float(__import__('sys').argv[1])
D=np.full((m,N+1),1e18);K=np.zeros((m,N+1),int);S=np.zeros((m,N+1),int)-1;D[0,0]=0
def skip(j):
    base=[(D[j,x],x) for x in starts if x in(SA,SB)]; best=(1e18,0)
    for v,x in sorted(base,key=lambda q:q[1]):
        if best[0]+SK+.02*(x-best[1])<D[j,x]: D[j,x]=best[0]+SK+.02*(x-best[1]); S[j,x]=best[1]
        if v-.02*x<best[0]-.02*best[1]: best=(v,x)
import sys
SA=ch.index(sys.argv[2]); SB=ch.index(sys.argv[3])
skip(0)
for j in range(1,m):
    d=B[j][0]-B[j-1][1]; gl=B[j][1]-B[j][0]
    for n in range(1,int(d/rate*1.7)+4):
        r=np.log((d+.03)/(n*rate+.05)); c=30*r*r*min(1.2,(n/5)**.5+.2)
        c0=np.arange(0,N-n+1); inner=cb[c0+n-1]-cb[c0]; kd=kd_[c0+n-1]
        pp=np.where(kd==0,(1.5+14*max(0,gl-.1)),np.where(kd==1,4*max(0,gl-.55),6*max(0,.3-gl)))
        v=D[j-1,c0]+c+inner+pp; t=D[j,c0+n]; w=v<t
        D[j,c0+n]=np.where(w,v,t);K[j,c0+n]=np.where(w,n,K[j,c0+n]);S[j,c0+n]=np.where(w,-1,S[j,c0+n])
    skip(j)
c=N;j=m-1;o=[]
while j>0 or c>0:
    if S[j,c]>=0: o.append('   ✗✗ 没念: '+ch[S[j,c]:c]); c=S[j,c]; continue
    n=K[j,c]; f=B[j][0]; b=B[j-1][1]; o.append(f'{b:6.1f} {ch[c-n:c]} [{(f-b)/n/rate:.2f}|{B[j][1]-f:.2f}]'); c-=n;j-=1
o=o[::-1]; print('代价',round(D[m-1,N],1)); print('\n'.join(x for x in o if '✗' in x or 1))

import json
# 导出每个字的时间
T=np.full((N,2),np.nan); c=N;j=m-1
while j>0 or c>0:
    if S[j,c]>=0: c=S[j,c]; continue
    n=K[j,c]; b=B[j-1][1]; f=B[j][0]
    for k in range(n): T[c-n+k]=(b+(f-b)*k/n,b+(f-b)*(k+1)/n)
    c-=n; j-=1
np.save('chT.npy',T); open('chars.txt','w').write(ch); json.dump(kind,open('kind.json','w'))
