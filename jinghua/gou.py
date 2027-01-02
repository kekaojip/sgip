# 会动的大黄：模型只捏一次，之后每帧按 毛竖起多少 / 嘴张多少 / 头 / 尾巴 / 发抖 变形
import inspect,xian
from xian import *
FUR={};PARTS=[];BD={}
def init():
    src=inspect.getsource(xian.dog).replace("    back=np.array","    FUR.update(p=p,nn=nn,c=c,sp=sp,tl=tl,head=head,snout=snout)\n    back=np.array",1);ns=dict(vars(xian));ns['FUR']=FUR;P=[]
    def rec(m,mt,M=None,c=None):P.append((m.tf(M) if M is not None else m,mt,c))
    ns['put']=rec;exec(src,ns);ns['dog'](np.eye(4));n=len(FUR['p']);PARTS[:]=[q for q in P if len(q[0].v)!=3*n]
    q=np.random.default_rng(3);F=FUR;F['L0']=np.where(F['snout'],.005,np.where(F['head'],.010,.024)*(.7+.6*q.random(n))+F['tl']*.030*q.random(n));F['S']=F['sp']**.6*.150*(.75+.5*q.random(n));F['e']=q.normal(0,.16,(n,3));F['r']=q.normal(size=(n,3));g=(.62+.75*q.random((n,1)))*F['c'];F['g']=g*(1-.62*np.clip(F['sp']*1.6,0,1))[:,None]
ssm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def rot(v,w,piv,A):return v+w[:,None]*((v-piv)@A.T-(v-piv))
def dog_(M,b=0.,jaw=1.,hx=0.,hy=0.,hz=0.,tail=0.,low=0.,hop=0.,sh=0.):
    """b 毛 0..1  jaw 0 闭嘴 1 龇牙全开  hx 低头+ hy 左右 low 压低身子 hop 前身一窜 sh 发抖"""
    if not PARTS:init()
    H=T(0,.555,.44)@R('x',.02)@Sc(1.22);Hi=np.linalg.inv(H);hg=(H@[0,-.030,.035,1])[:3]
    def df(v):
        l=v@Hi[:3,:3].T+Hi[:3,3];wj=ssm((-.034-l[:,1])/.022)*ssm((l[:,2]-.030)/.035);v=rot(v,wj,hg,R('x',-.42*(1-jaw))[:3,:3])
        wh=ssm((v[:,2]-.33)/.13)*(v[:,1]>.36);v=rot(v,wh,np.array([0,.49,.34]),(R('y',hy)@R('x',hx)@R('z',hz))[:3,:3])
        wt=ssm((-.30-v[:,2])/.08)*ssm((v[:,1]-.47)/.06);v=rot(v,wt,np.array([0,.50,-.31]),(R('z',tail)@R('x',-.55*(1-b)))[:3,:3])
        u=ssm((v[:,1]-.05)/.35);v=v.copy();v[:,1]-=low*u*(.045+.04*ssm((v[:,2]+.1)/.4));f=ssm((v[:,2]+.15)/.35);v[:,1]+=hop*.05*f*u;v[:,2]+=hop*.02*f*u-low*.03*u;v[:,0]+=sh*u;return v
    for m,mt,c in PARTS:
        v0=m.v
        if mt=='瓷':o_=v0.mean(0);v0=o_+(v0-o_)*np.clip((jaw-.10)/.28,.02,1)
        put(Mesh(df(v0),m.n,m.uv,m.t,m.c),mt,M,c)
    F=FUR;up=F['sp']>.05;p,nn=F['p'],F['nn'];k=np.where(up|F['tl'],b,0)[:,None];st=np.where(up,1.9,np.where(F['tl'],1.6,.55))[:,None]*k+.55*(1-k);bk=np.where(up,.35,1.)[:,None]*k+(1-k);d=nz(nn*st+np.array([0,-.10,-1.])*bk+F['e']);L_=F['L0']+F['S']*(.10+.90*b)
    w=nz(np.cross(d,F['r']))*np.where(up,.0034,.0026)[:,None];V=df(np.stack([p-w,p+w,p+d*L_[:,None]],1).reshape(-1,3));n=len(p);C_=np.ones((n,3,4));C_[:,:2,:3]=F['g'][:,None]*.62;C_[:,2,:3]=F['g']*1.35
    put(Mesh(V,np.repeat(nn[:,None],3,1).reshape(-1,3),np.zeros((3*n,2)),np.arange(3*n).reshape(-1,3),C_.reshape(-1,4)),'哑',M)
def ks(t,*K):
    if t<=K[0][0]:return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b:q=(t-a)/(b-a);return x+(y-x)*q*q*(3-2*q)
    return K[-1][1]
def act(t):
    """镜头 1：叫三声，突然停，炸毛，低吼"""
    bk=0
    for t0 in(.04,.84,1.54):
        u=(t-t0)/.26
        if 0<=u<1:bk=np.sin(min(1,u*1.35)*PI) if u<.74 else 0
    b=ks(t,(0,0),(3.30,0),(4.10,1.08),(4.35,1.));g=ks(t,(3.0,0),(3.6,1));quiet=ks(t,(1.8,0),(2.05,1),(3.0,1),(3.5,0))
    return dict(b=b,jaw=max(.12*(1-quiet),bk*1.25,.62*g*(1+.12*np.sin(t*31))),hx=-.20*bk-.10*quiet+.16*g,hy=ks(t,(0,-.12),(1.9,-.12),(2.1,.10),(3.2,.10),(3.6,0),(4.9,0),(5.3,-.10)),hz=.0,tail=.55*np.sin(t*15)*ks(t,(0,1),(1.7,1),(1.95,0)),low=.95*g,hop=bk,sh=.0028*g*np.sin(t*2*PI*9.3)+.0015*g*np.sin(t*2*PI*5.1))
