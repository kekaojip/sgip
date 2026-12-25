# 按底图多少估时间分机器：python3 fenl.py 段数 → segs
import sys,math,json; K=int(sys.argv[1]); sys.argv=['x','none']
import os,importlib; F=importlib.import_module(os.environ.get('PIAN','film_lfy2'))
from leng import kit
S=sorted(kit.SH,key=lambda s:s['t0']); N=round(S[-1]['t1']*25); W=[0.]*N; nb=0; CT=dict(XC=105,XD=105,XE=105,CT=80)
for s in S:
    a,b=round(s['t0']*25),round(s['t1']*25); m=b-a; C=[kit.track(s,s['t0']+k/25)[0] for k in range(m+1)]; d=[math.dist(p[:3],q[:3])+2.2*math.dist(p[3:5],q[3:5])+abs(p[5]-q[5])/900 for p,q in zip(C,C[1:])]; P=sum(d); kn=max(1,math.ceil(P/(.42*s['every']/.32))); nb+=kn
    for k in range(m): W[a+k]=4.+(kn+1)*CT.get(s['set'],60)*(d[k]/P if P>1e-6 else 1/m)
g=sum(W)/K; segs=[]; x=0; acc=0
for i in range(N):
    acc+=W[i]
    if acc>=g*(len(segs)+1)-1e-6 and len(segs)<K-1: segs.append([x,i+1]); x=i+1
segs.append([x,N]); print(json.dumps(segs)); print('底图',nb,'每段秒',round(g),'帧',N,file=sys.stderr)
