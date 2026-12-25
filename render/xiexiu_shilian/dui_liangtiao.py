import numpy as np,json,ctypes,scipy.io.wavfile as W,scipy.fft as F
def feat(fn):
    x=W.read(fn)[1]/32768.;H=160;N=400;n=(len(x)-N)//H;fr=np.stack([x[i*H:i*H+N] for i in range(n)]);fr=np.diff(fr,axis=1,prepend=0)*.9+fr*.1
    S=np.abs(np.fft.rfft(fr*np.hamming(N),512))**2;mel=lambda f:2595*np.log10(1+f/700);im=lambda m:700*(10**(m/2595)-1);e=im(np.linspace(mel(80),mel(7800),28));fq=np.arange(257)*31.25
    FB=np.array([np.clip(np.minimum((fq-e[i])/(e[i+1]-e[i]),(e[i+2]-fq)/(e[i+2]-e[i+1])),0,None) for i in range(26)]);L=np.log(S@FB.T+1e-7)
    fl=np.percentile(L,8,0);L=np.maximum(L,fl+1.5);C=F.dct(L,axis=1,norm='ortho')[:,:13];d=lambda c:(np.roll(c,-2,0)-np.roll(c,2,0))*.5
    X=np.hstack([C,d(C)]);en=L[:,4:20].mean(1);v=en>np.percentile(en,25);X=(X-X[v].mean(0))/X[v].std(0);X[:,13:]*=.7;return X.astype(np.float32),en
A,ea=feat('old16.wav');B,eb=feat('vo16.wav');l=ctypes.CDLL('./dtw.so');P=ctypes.c_void_p
def run(A,B,pen):
    A=np.ascontiguousarray(A,np.float32);B=np.ascontiguousarray(B,np.float32);pi=np.zeros(len(A)+len(B),np.int32);pj=pi.copy();sc=ctypes.c_double()
    L=l.dtw(A.ctypes.data_as(P),len(A),B.ctypes.data_as(P),len(B),A.shape[1],ctypes.c_float(pen),1100,pi.ctypes.data_as(P),pj.ctypes.data_as(P),ctypes.byref(sc));return pi[:L][::-1],pj[:L][::-1],sc.value/L
O=json.load(open('/tmp/v/ali.json'));A0=A;res=[]
for it in range(5):
    i,j,s=run(A,B,1.);print(it,round(s,3))
    M=np.hstack([A0[i],np.ones((len(i),1))]);w=np.linalg.lstsq(M.T@M+50*np.eye(M.shape[1]),M.T@B[j],rcond=None)[0];A=(np.hstack([A0,np.ones((len(A0),1))])@w).astype(np.float32);A=(A-A.mean(0))/A.std(0)*B.std(0)+B.mean(0)
i,j,s=run(A,B,1.);d=np.linalg.norm(A[i]-B[j],axis=1)
mp=lambda t:float(np.interp(t*100,*zip(*[(k,j[i==k].mean()) for k in range(max(0,int(t*100)-2),min(len(A),int(t*100)+4))])))/100
R=[]
for r in O:
    m=(i>=r['a']*100)&(i<=r['b']*100);R.append(dict(t=r['t'],a=round(mp(r['a']),2),b=round(mp(r['b']),2),z=[round(mp(z),2) for z in r['z']],d=float(d[m].mean())))
json.dump(R,open('ali_dtw.json','w'),ensure_ascii=False)
H=json.load(open('ali_h.json'))
for o,r,h in zip(O,R,H):print(f"{o['a']:6.2f}-{o['b']:6.2f} 新{r['a']:6.2f}-{r['b']:6.2f} 速{(r['b']-r['a'])/(o['b']-o['a']):.2f} 距{r['d']:.2f} 字法差{h['a']-r['a']:+.2f} {r['t']}")
