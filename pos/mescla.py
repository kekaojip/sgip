import subprocess,numpy as np,json
from scipy.ndimage import uniform_filter1d,minimum_filter1d
SR=48000
def le(f,c):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(c),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x.reshape(-1,c).copy()
F=le('mix/fundo.flac',2); leg=json.load(open('x/hsr/som/leg.json'))
for L in('zh','en'):
    v=le('x/hsr/som/voz_%s.wav'%L,1)[:,0];n=min(len(v),len(F));v=v[:n];f=F[:n]
    e=np.sqrt(uniform_filter1d(v**2,int(.05*SR)));m=(e>.012).astype(np.float32);m=uniform_filter1d(np.maximum(m,0),int(.25*SR));m=np.clip(uniform_filter1d((m>.02).astype(np.float32),int(.18*SR)),0,1)
    vr=np.sqrt((v[e>.012]**2).mean()); v=v*(.135/vr)
    # 底：平时 -8.5dB；有人声时再压 8dB
    g=10**((-8.5-10.5*m)/20); b=f*g[:,None]
    y=b+v[:,None]
    pk=np.abs(y).max(1); a=np.minimum(1,.84/np.maximum(pk,1e-6)); a=minimum_filter1d(a,int(.006*SR)); a=uniform_filter1d(a,int(.006*SR)); y=np.clip(y*a[:,None],-.89,.89)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14.5:TP=-1.5:LRA=14:linear=true','-ar',str(SR),'mix/final_%s.wav'%L],input=y.astype(np.float32).tobytes())
    db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9); r=[round(db(v[int(p*SR):int(q*SR)])-db(b[int(p*SR):int(q*SR)])) for p,q,i,s in leg]
    print(L,'人声高出底 dB: 最小',min(r),'中位',sorted(r)[len(r)//2],[ (l[2],x) for l,x in zip(leg,r) if x<9])
