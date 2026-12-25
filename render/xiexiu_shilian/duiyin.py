import numpy as np, scipy.io.wavfile as W, scipy.fft as F, sys, json
from txt import P
sr,x=W.read('vo16.wav'); x=x/32768.; H=160; N=400
n=(len(x)-N)//H; fr=np.stack([x[i*H:i*H+N] for i in range(n)]); fr=np.diff(fr,axis=1,prepend=0)*.9+fr*.1
S=np.abs(np.fft.rfft(fr*np.hamming(N),512))**2
mel=lambda f:2595*np.log10(1+f/700); im=lambda m:700*(10**(m/2595)-1)
e=im(np.linspace(mel(80),mel(7800),28)); fq=np.arange(257)*sr/512
FB=np.array([np.clip(np.minimum((fq-e[i])/(e[i+1]-e[i]),(e[i+2]-fq)/(e[i+2]-e[i+1])),0,None) for i in range(26)])
L=np.log(S@FB.T+1e-7); C=F.dct(L,axis=1,norm='ortho')[:,:13]
d=lambda c:(np.roll(c,-2,0)-np.roll(c,2,0))*.5
X=np.hstack([C,d(C)]); X=(X-X.mean(0))/X.std(0)
INI=['zh','ch','sh','b','p','m','f','d','t','n','l','g','k','h','j','q','x','r','z','c','s','y','w']
def split(s):
    for i in INI:
        if s.startswith(i) and len(s)>len(i): 
            f=s[len(i):]
            if f=='i': f={'z':'ii','c':'ii','s':'ii','zh':'iii','ch':'iii','sh':'iii','r':'iii'}.get(i,'i')
            if i in 'jqxy' and f[0]=='u': f='v'+f[1:]
            if i=='y' and f in('an',): f='ian'
            return i,f
    return None,s
SPN=9; PEN=30.
def build(P):
    st=['sil0','sil1','sil2'];own=[-1]*3;opt=[]
    k=0
    for a,py in P:
        for s in py:
            i,f=split(s)
            if i: st+=[i+'0',i+'1'];own+=[k]*2
            g=[f+'0']*2+[f+'1']*4+[f+'2']*2; st+=g;own+=[k]*len(g); k+=1
        opt.append(len(st)); st+=['sp']*SPN; own+=[-1]*SPN
    return st,np.array(own),set(opt)
def vit(st,opt,G,var,X):
    T=len(X);S_=len(st); names=sorted(set(st)); ix=np.array([names.index(s) for s in st])
    MU=np.array([G[s] for s in names]); V=np.array([var[s] for s in names])
    B=-.5*(((X[:,None]-MU[None])**2/V[None]).sum(2)+np.log(V).sum(1)[None]); B=B[:,ix]
    D=np.full(S_,-1e18);D[0]=B[0,0];bp=np.zeros((T,S_),np.int8)
    o=np.array([i in opt for i in range(S_)]); J=SPN+1; sk=np.zeros(S_,bool); sk[SPN:]=o[:-SPN]
    for t in range(1,T):
        a=D-.1; b=np.r_[-1e18,D[:-1]]-2.; c=np.where(sk,np.r_[np.full(J,-1e18),D[:-J]]-PEN,-1e18)
        M=np.stack([a,b,c]); k=M.argmax(0); bp[t]=k; D=M[k,np.arange(S_)]+B[t]
    s=S_-1 if D[S_-1]>=D[S_-1-SPN] else S_-1-SPN; q=np.zeros(T,int); sc=D[s]
    for t in range(T-1,-1,-1): q[t]=s; s-=(0,1,SPN+1)[bp[t,s]]
    return q,sc,B
def train(P,it=25,verbose=False,lab0=None):
    st,own,opt=build(P); T=len(X)
    # 起步：按响度找停顿，字均分
    en=L[:,4:20].mean(1); en=np.convolve(en,np.ones(5)/5,'same'); 
    voiced=en>np.percentile(en,18); cum=np.cumsum(voiced)/voiced.sum(); w=np.array([0 if o<0 else 1 for o in own],float); cw=np.cumsum(w)/w.sum()
    q=np.searchsorted(cw,cum*.9999); q=np.minimum(q,len(st)-1); arr=np.array(st)
    best=None
    for k in range(it):
        lab=arr[q]
        if k==0 and lab0 is not None: lab=lab0
        elif k==0: lab=np.where(voiced,lab,'sp')
        gv=X.var(0); G={};var={}
        for s in set(st):
            m=lab==s; 
            if s in('sp','sil0','sil1','sil2'): m=np.isin(lab,['sp','sil0','sil1','sil2'])
            # 数据少的音往同类和总体靠
            base=X[np.char.startswith(lab.astype(str),s[:-1]) ] if len(s)>1 else X; n0=m.sum(); mb=base.mean(0) if len(base)>5 else X.mean(0)
            G[s]=(X[m].sum(0)+4*mb)/(n0+4); var[s]=(((X[m]-G[s])**2).sum(0)+12*gv*.6)/(n0+12)
        q,sc,B=vit(st,opt,G,var,X)
        if verbose: print(k,round(sc))
    return q,sc,st,own,B
if __name__=='__main__':
    q,sc,st,own,B=train(P,30,True)
    o=own[q]; k=0; R=[]
    fs=B[np.arange(len(q)),q]
    for a,py in P:
        t=[np.where(o==k+j)[0] for j in range(len(a))]; s0,s1=t[0][0]*.01+.01,t[-1][-1]*.01+.02
        R.append(dict(t=a,a=round(s0,2),b=round(s1,2),z=[round(u[0]*.01+.01,2) for u in t],s=float(np.mean(np.concatenate([fs[u] for u in t]))))); k+=len(a)
    json.dump(R,open('ali.json','w'),ensure_ascii=False)
    p=0
    for r in R: print(f"{r['a']:7.2f} {r['b']:7.2f} 停{r['a']-p:5.2f} 每字{(r['b']-r['a'])/len(r['t']):.3f} 分{r['s']:6.1f} {r['t']}"); p=r['b']
