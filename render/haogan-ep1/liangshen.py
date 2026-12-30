# 每个角色头的位置来回漂多少（占头宽 %）：去掉剧情里真走动的慢变化。python3 liangshen.py 姿势.txt
import sys,numpy as np,collections
D=collections.defaultdict(list)
for l in open(sys.argv[1]): w=l.split();D[w[0]].append(list(map(float,w[1:])))
def g(x,s): n=int(3*s)+1;k=np.exp(-.5*(np.arange(-n,n+1)/s)**2);k/=k.sum();return np.convolve(np.pad(x,n,mode='edge'),k,'valid')
R=[]
for n,v in D.items():
    a=np.array(v);px,side,lean,pel,tl=a[:,7],a[:,8],a[:,9],a[:,10],a[:,12];x=px+tl*np.radians(side);y=tl*np.radians(lean);W=.5
    if len(x)<20: continue
    hx,hy=x-g(x,45),y-g(y,45);d=np.diff(g(x,1.2));r=sum(1 for p,q in zip(d,d[1:]) if p*q<0)/(len(x)/25);R.append((np.percentile(abs(hx),95)*200/W,np.percentile(abs(hy),95)*200/W,r,np.abs(np.diff(x)).mean()*25/W*100,n))
R.sort(reverse=True);print('左右摆幅%头宽 前后% 每秒变向 速度%/秒');[print('%5.1f %5.1f %4.1f %5.1f %s'%r) for r in R[:14]];A=np.array([r[:4] for r in R]);print('全部平均',A.mean(0).round(1))
