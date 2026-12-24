# 旁白版分段：python3 fenp.py 段数  按底图多少估时间，算出 job.json 里的 segs
import sys,math,json; K=int(sys.argv[1]); sys.argv=['x','none']
import film_ep1p as F, yunjing
from leng import kit; from ep1p import T0,DUR
S=sorted(kit.SH,key=lambda s:s['t0']); N=round(S[-1]['t1']*25); W=[0.]*N; tot=0; nb=0
FLAT={'gou','xun','lian','yuanli'}; HV={'DTY':1.7,'DTK':1.7,'GT':1.7,'KONG':.35}
for s in S:
    n=F.L[s['b']][0]; a,b=round(s['t0']*25),round(s['t1']*25); m=b-a
    if n=='ad': continue
    if 'lu' in s: C=[s['lu'](k/25) for k in range(m+1)]
    else: C=[kit.track(s,s['t0']+k/25)[0] for k in range(m+1)]
    d=[math.dist(p[:3],q[:3])+2.2*math.dist(p[3:5],q[3:5])+abs(p[5]-q[5])/900 for p,q in zip(C,C[1:])]; P=sum(d); kn=max(1,math.ceil(P/.42)); nb+=kn
    c=(33. if 'lu' in s else 53.)*HV.get(s['set'],1.)
    if n in FLAT: c=2.
    if n=='ka': c=0
    for k in range(m): W[a+k]=.35+(.35*min(8,max(1,yunjing.kuai(s,s['t0']+k/25)*s['mo']/6)) if 'lu' in s else 0)+(kn+1)*c*(d[k]/P if P>1e-6 else 1/m)
    if n=='ka': W[a:b]=[45.]*m # 出场卡每帧都是真追踪，很慢
    print(n,m,'底图',kn,'秒',round(sum(W[a:b])),file=sys.stderr)
a0=round(T0['ad']*25); b0=a0+round(DUR['ad']*25); tot=sum(W); segs=[]
for x,y in ((0,a0),(b0,N)):
    k=max(1,round(sum(W[x:y])/tot*K)); g=sum(W[x:y])/k; c=[x]; acc=0
    for i in range(x,y):
        acc+=W[i]
        if len(c)<k and acc>=g*len(c) and i+1<y: c.append(i+1)
    c.append(y); segs+=[[p,q] for p,q in zip(c,c[1:])]
print(json.dumps(segs)); print('底图',nb,'总秒',round(tot),'每段',round(tot/K),file=sys.stderr)
