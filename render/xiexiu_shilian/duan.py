# 按活儿多少给云上分段：python3 duan.py film_x 段数
import sys,math,json,importlib; n=int(sys.argv[2]); m=sys.argv[1]; sys.argv=['x','none']; importlib.import_module(m); from leng import kit; import yunjing
import math as _m
S=sorted(kit.SH,key=lambda s:s['t0']); N=round(S[-1]['t1']*25); W=[]
for k in range(N):
    t=k/25; s=next((s for s in S if t<s['t1']-1e-6),S[-1]); d=lambda a,b:math.dist(a[:3],b[:3])+2.2*math.dist(a[3:5],b[3:5])+abs(a[5]-b[5])/900
    u=t-s['t0']; W.append(24*d(s['lu'](u),s['lu'](u+.04))/.42+.8*min(12,max(1,kuai/6*s['mo'])) if (kuai:=yunjing.kuai(s,t))>=0 else 1)
C=[0]
for w in W: C.append(C[-1]+w)
cut=[0]
for i in range(1,n): cut.append(max(cut[-1]+1,next(k for k,c in enumerate(C) if c>=C[-1]*i/n)))
cut.append(N); print(json.dumps([[a,b] for a,b in zip(cut,cut[1:])])); print('总秒数',round(C[-1]),file=sys.stderr)
