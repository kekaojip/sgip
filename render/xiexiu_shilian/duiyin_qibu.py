import numpy as np, ali, json, sys
from ali import *
from sil import e,runs
from scipy.ndimage import percentile_filter
hi=percentile_filter(e,70,300); lo=percentile_filter(e,4,300); r=(e-lo)/(hi-lo+1e-6); T=len(X)
# 停顿候选
m=r<.5; c=[];s=None
for i,v in enumerate(np.r_[m,False]):
    if v and s is None:s=i
    if not v and s is not None:
        if i-s>=5: c.append((s,i,float((.5-r[s:i]).clip(0).sum()/8)))
        s=None
c=[(0,1,3)]+[u for u in c if u[0]>5 and u[1]<T-5]+[(T-2,T,3)]
n=[len(a) for a,_ in P]; K=len(P); M=len(c); D=np.full((K+1,M),-1e9);bk=np.zeros((K+1,M),int); D[0,0]=0
for k in range(K):
    for j in range(1,M):
        for i in range(max(0,j-22),j):
            if D[k,i]<-1e8: continue
            d=(c[j][0]-c[i][1])*.01; x=n[k]*.172+.03
            if d<=0: continue
            v=D[k,i]-.5*(np.log(d/x)/.15)**2+min(c[j][2],2.2)*1.6
            if v>D[k+1,j]: D[k+1,j]=v;bk[k+1,j]=i
j=M-1;B=[j]
for k in range(K,0,-1): j=bk[k,j];B.append(j)
B=B[::-1]; print('总分',D[K,M-1],'候选',M)
st,own,opt=build(P); lab=np.array(['sp']*T,dtype=object); k=0
for p,(a,py) in enumerate(P):
    s0,s1=c[B[p]][1],c[B[p+1]][0]; ix=[i for i in range(len(st)) if k<=own[i]<k+len(py)]; k+=len(py)
    for t in range(s0,s1): lab[t]=st[ix[int((t-s0)/(s1-s0)*len(ix))]]
lab=lab.astype(str)
ali.PEN=60.
q,sc,st,own,BB=train(P,30,False,lab); print('分',sc)
o=own[q];k=0;R=[];pp=0;fs=BB[np.arange(T),q]
for p,(a,py) in enumerate(P):
    t=[np.where(o==k+j)[0] for j in range(len(a))]; s0,s1=t[0][0]*.01+.01,t[-1][-1]*.01+.02
    R.append(dict(t=a,a=round(s0,2),b=round(s1,2),z=[round(u[0]*.01+.01,2) for u in t])); k+=len(a)
    print(f"{s0:7.2f} {s1:7.2f} 停{s0-pp:5.2f} 每字{(s1-s0)/len(a):.3f} 分{np.mean(np.concatenate([fs[u] for u in t])):6.1f} 起步{c[B[p]][1]*.01:6.2f} {a}"); pp=s1
json.dump(R,open('ali.json','w'),ensure_ascii=False)
