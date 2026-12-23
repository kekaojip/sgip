"""按每一镜的底图张数和帧数，把整集切成 N 台机器差不多一样久的段。python3 fenji.py N [跳过起-止]"""
import re,sys,math
from ep1t import *
def R_(*a): dx,dy,dz=[a[3+i]-a[i] for i in range(3)]; return (*a[:3],math.atan2(dx,dz),math.atan2(dy,math.hypot(dx,dz)),a[6])
SPK=dict(DTY=190,DTK=190,GT=190,YT=150,YTB=130,YT3=150,JY=140,JYC=140,PK=25,KONG=20) # 一张底图几秒（SPP 32，4 核）
C=[] # 每帧的代价；底图记在要用到的那一帧
S={}
for m in re.finditer(r"^@J\('(\w+)','(\w+)',\w+,(.*)\)$",open('film_ep1.py').read(),re.M):
    q=re.findall(r'R_\([^)]*\)',m[3]); c=[eval(x) for x in q]; p=(math.dist(c[0][:3],c[1][:3])+2.2*math.dist(c[0][3:5],c[1][3:5])+abs(c[0][5]-c[1][5])/900) if len(c)>1 else 0; S[m[1]]=(m[2],math.ceil(p/.42) if p>1e-4 else 0)
def cost(a,b,pf=1.7):
    t=60+(b-a)*pf
    for n in S:
        x,y=T0[n]*F,(T0[n]+DUR[n])*F; u,v=max(a,x),min(b,y)
        if u>=v: continue
        st,k=S[n]; t+=SPK[st]*(1 if k==0 else 2+int((v-1e-3-x)/(y-x)*k)-int((u-x)/(y-x)*k))
    return t
F=25
def cut(lim,R):
    o=[]
    for a,b in R:
        while a<b:
            e=b
            if cost(a,e)>lim: # 二分找最远能到哪
                l,h=a+1,b
                while h-l>1:
                    q=(l+h)//2; l,h=(q,h) if cost(a,q)<=lim else (l,q)
                e=l
            if e<b: # 尽量切在换镜头的地方
                g=[round(T0[n]*F) for n in S if e-40<=round(T0[n]*F)<=e and round(T0[n]*F)>a]; e=max(g) if g and cost(a,max(g))>lim*.8 else e
            o.append((a,e)); a=e
    return o
if __name__=='__main__':
    n=int(sys.argv[1]); N=int(__import__('os').environ.get('END',round(TOTAL*F))); sk=[tuple(map(int,x.split('-'))) for x in sys.argv[2:]]; R=[]; a=0
    for x,y in sk: R.append((a,x)); a=y
    R.append((a,N)); lim=200
    while len(cut(lim,R))>n: lim+=10
    o=cut(lim,R); import json; print(json.dumps(o)); print(lim,S,file=sys.stderr)
