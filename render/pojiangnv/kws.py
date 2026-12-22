import numpy as np,subprocess
SR=16000
a=np.frombuffer(subprocess.run('ffmpeg -v error -i vo.mp3 -ac 1 -ar 16000 -f s16le -'.split(),capture_output=True).stdout,np.int16)/32768.
a=np.append(a[0],a[1:]-.97*a[:-1]); H=160;W=400;F=512
n=(len(a)-W)//H; fr=np.stack([a[i*H:i*H+W] for i in range(n)])*np.hamming(W); P=np.abs(np.fft.rfft(fr,F))**2
mel=lambda f:2595*np.log10(1+f/700); im=lambda m:700*(10**(m/2595)-1)
e=im(np.linspace(mel(80),mel(7600),42)); fq=np.arange(F//2+1)*SR/F
fb=np.stack([np.clip(np.minimum((fq-e[i])/(e[i+1]-e[i]),(e[i+2]-fq)/(e[i+2]-e[i+1])),0,None) for i in range(40)])
E=np.log(P@fb.T+1e-8); k=np.arange(40); C=np.stack([np.cos(np.pi*q*(k+.5)/40) for q in range(1,15)]); M=E@C.T*(1+7*np.sin(np.pi*np.arange(1,15)/22))
M=(M-M.mean(0))/M.std(0); d=np.zeros_like(M); d[2:-2]=(2*(M[4:]-M[:-4])+(M[3:-1]-M[1:-3]))/10; X=np.hstack([M,2.5*d])
T=np.load('chT.npy'); ch=open('chars.txt').read()
def sub(q,Y):
    D=np.sqrt(((q[:,None]-Y[None])**2).mean(2)); m,n=D.shape; A=np.full((m,n),1e9);S=np.zeros((m,n),int);A[0]=D[0];S[0]=np.arange(n)
    for i in range(1,m):
        for j in range(2,n):
            c=((A[i-1,j-1],S[i-1,j-1]),(A[i-1,j-2]+.1,S[i-1,j-2]),((A[i-2,j-1]+D[i-1,j]) if i>1 else 1e9,S[i-2,j-1] if i>1 else 0))
            b=min(c); A[i,j]=b[0]+D[i,j];S[i,j]=b[1]
    return A[-1]/m,S[-1]
import re,sys
A0,A1=43.,77.
for w in sys.argv[1:]:
    occ=[m.start() for m in re.finditer(w,ch) if not np.isnan(T[m.start(),0]) and not np.isnan(T[m.start()+len(w)-1,1]) and (T[m.start(),0]>84 or T[m.start(),0]<43)]
    occ=occ[:7]
    if not occ: print(w,'无样本'); continue
    qs=[X[int(T[o,0]*100)+1:int(T[o+len(w)-1,1]*100)] for o in occ]
    # 标定：样本之间互相找得到的分数
    cal=[]
    for i,o in enumerate(occ):
        t=T[o,0]; Y=X[max(0,int(t*100)-25):int(T[o+len(w)-1,1]*100)+25]
        s=[sub(q,Y)[0].min() for j,q in enumerate(qs) if j!=i]
        if s: cal.append(np.median(s))
    Y=X[int(A0*100):int(A1*100)]; Z=[sub(q,Y) for q in qs]
    sc=np.median([z[0] for z in Z],0) if len(Z)>2 else np.min([z[0] for z in Z],0); st=Z[0][1]
    r=[];s2=sc.copy()
    for _ in range(5):
        j=int(s2.argmin()); r.append(f'{A0+st[j]/100:.1f}s:{s2[j]:.2f}'); s2[max(0,j-30):j+30]=9
    print(w,len(occ),'个样本 真词分',np.round(np.sort(cal),2),'→',' '.join(r))
