# 新录音一句句摆到原画面的时间上 → O.wav（片子时间）、ali_film.json
import json,re,subprocess,sys,numpy as np,scipy.io.wavfile as W
sys.path.insert(0,'/home/claude/sgip/render/xiexiu_shilian'); from ep1p import film,TOTAL
O=json.load(open('/tmp/v/ali.json'));H=json.load(open('ali_h.json'));D=json.load(open('ali_dtw.json'));S,x=W.read('vo.wav');x=x/32768.
q=subprocess.run('ffmpeg -hide_banner -nostats -i vo.wav -af silencedetect=n=-42dB:d=0.12 -f null -',shell=True,capture_output=True,text=True).stderr
se=[(float(a)-float(b),float(a)) for a,b in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',q)]
st=[]
for h,d in zip(H,D):
    c=[(abs(e-d['a']),s,e) for s,e in se if abs(e-d['a'])<.22 or abs(e-h['a'])<.12]; b=min(c) if c else None
    st.append((b[1],b[2]) if b else (None,h['a']))
st[0]=(0.,.0)
i=[r['t'] for r in O].index('你乐得嘴都合不上'); st[i]=(81.27,81.50) # 「你」后面有个小气口
G=[] # 停顿之间连着念的算一块
for k,(s,e) in enumerate(st):
    if s is None: G[-1]['L'].append(k)
    else: G.append(dict(L=[k],a=e))
for g,n in zip(G,G[1:]+[None]): g['b']=st[n['L'][0]][0] if n else 114.80
off=[];end=-1
for g in G:
    want=film(O[g['L'][0]]['a']+1e-6); t=max(want,end+.16); g['t']=t; end=t+g['b']-g['a']; g['lag']=t-want; g['end']=end
F=np.zeros(int(TOTAL*S)); R=[]
for g in G:
    a=max(0,g['a']-.05); b=min(len(x)/S,g['b']+.07); y=x[int(a*S):int(b*S)].copy(); m=int(.02*S); n=int(.05*S); y[:m]*=np.linspace(0,1,m); y[-n:]*=np.linspace(1,0,n); i=int((g['t']-(g['a']-a))*S); i=max(0,i); F[i:i+len(y)]+=y[:len(F)-i]
    for j,k in enumerate(g['L']):
        nx=g['L'][j+1] if j+1<len(g['L']) else None; A=st[k][1]; B=st[nx][1]-.02 if nx is not None else g['b']; R.append(dict(t=O[k]['t'],a=round(A-g['a']+g['t'],2),b=round(B-g['a']+g['t'],2)))
    print(f"{g['a']:6.2f}-{g['b']:6.2f} → {g['t']:6.2f}-{g['end']:6.2f} 晚{g['lag']:.2f}",'／'.join(O[k]['t'] for k in g['L']))
W.write('O.wav',S,(np.clip(F,-1,1)*32767).astype(np.int16)); json.dump(R,open('ali_film.json','w'),ensure_ascii=False)
