import sys,glob,numpy as np
from voice import rd,env,SR
def ana(x):
    h=int(.01*SR); w=int(.04*SR); f=[]; e=[]
    for i in range(0,len(x)-w,h):
        s=x[i:i+w]*np.hanning(w); r=np.sqrt((s**2).mean()); S=np.fft.irfft(np.abs(np.fft.rfft(s,2*w))**2); lo,hi=int(SR/600),int(SR/65); k=lo+np.argmax(S[lo:hi]); e.append(r); f.append(SR/k if S[k]>.45*S[0] else 0)
    f=np.array(f);e=np.array(e);v=(f>0)&(e>e.max()*.08); q=f[v]; P=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(len(x),1/SR); t=10*np.log10(P[(fr>1000)&(fr<4000)].sum()/P[(fr>60)&(fr<1000)].sum())
    return f'音高中位{np.median(q):4.0f} 低{np.percentile(q,10):4.0f} 高{np.percentile(q,90):4.0f} 起伏{12*np.log2(np.percentile(q,90)/np.percentile(q,10)):4.1f}半音 亮度{t:5.1f}dB 时长{len(x)/SR:.1f}'
if __name__=='__main__':
    F=sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Speko-blob-*.wav'),key=lambda f:int(f.split('blob-')[1].split('-')[0]))
    for n,f in zip(['openai echo','inworld Yichen[tag]','qwen UncleFu','xai leo<shout>','qwen Dylan','minimax'],F[-6:]): print(n,ana(rd(f)))
    print('对照 旧片 始皇吼17',ana(rd('raw/17.wav'))); print('对照 始皇平静01',ana(rd('raw/01.wav')));print('对照 李信平22',ana(rd('raw/22.wav')))
