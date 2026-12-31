# 快画法：底图画一次，每帧只重画动过的地方。新片 import 它，最后调 run(机位表, 搭景, 会动的)
import sys,os,glob,time
_A=sys.argv[:];sys.argv=_A[:1]
from jin import *
import ren as RN
# argv 先收着，别的文件一导入就会去读它
def cam(S):
    _,_,t,D,pt,yw,fv,ap,ex=S;t=np.array(t,float);return t+D*np.array([np.sin(yw)*np.cos(pt),np.sin(pt),np.cos(yw)*np.cos(pt)]),t,fv,ap,D,ex
def mianshu(S,H):
    """小人捏多细：按他在画面里有多高来定。越大越粗。再粗过 1.8 裤子会破"""
    return float(np.clip(318/(1.65*H/(2*S[3]*np.tan(np.radians(S[6]/2)))),.6,1.8))
def ready(S,W,H,fine=None):
    """放小人之前调：定粗细，镜头外的人不捏"""
    e,t,fv,*_=cam(S);F=nz(t-e);Rr=nz(np.cross(F,[0,1,0]));U=np.cross(Rr,F);ty=np.tan(np.radians(fv/2));tx=ty*W/H
    def keep(o):
        v=np.asarray(o)-e;z=v@F;return z>0 and abs(v@Rr)<z*tx+1.6 and -z*ty-1.8<v@U<z*ty+2.2
    RN.KEEP=keep;RN.FINE=fine or mianshu(S,H)
half=lambda a,W,H:[np.ascontiguousarray(cv2.resize(q,(W//2,H//2),interpolation=cv2.INTER_AREA)) for q in a]
def frame(S,put_,base,B,W,H,spp=8,mb=3,TS=24):
    """put_() 把这一帧会动的放进场景。base 底图原始数据，B 去过噪的底图。返回画面和重画比例"""
    L.thaw();ready(S,W,H);put_();L.build_dyn();e,t,fv,ap,fd,_=cam(S);a=shoot(e,t,fv,W//2,H//2,2,ap,fd,seed=3);b=half(base,W,H);l=lambda x:np.minimum(x,4).mean(2);g=lambda x:cv2.GaussianBlur(l(x),(0,0),5*H/1080);bl=lambda x:cv2.blur(x,(3,3))
    m=(np.abs(bl(a[2])-bl(b[2])).mean(2)+np.abs(bl(a[1])-bl(b[1])).mean(2)>.17)|(np.abs(g(a[0])-g(b[0]))>.30*g(b[0])+.02)|((np.abs(a[3]-b[3])>.05)&(b[3]<200))
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)));m=cv2.resize(cv2.dilate(m,np.ones((7,7))),(W,H),interpolation=cv2.INTER_NEAREST)
    if not m.any():return B,0.
    o=[q.copy() for q in base];n=0
    for y in range(0,H,TS):
        x=0
        while x<W:
            if not m[y:y+TS,x:x+TS].any():x+=TS;continue
            x1=x
            while x1<W and m[y:y+TS,x1:x1+TS].any():x1+=TS
            c=(x,y,min(x1,W),min(y+TS,H));r=shoot(e,t,fv,W,H,spp,ap,fd,seed=7,crop=c,mb=mb);n+=(c[2]-x)*(c[3]-y)
            for p,q in zip(o,r):p[c[1]:c[3],c[0]:c[2]]=q
            x=x1
    ys,xs=np.where(m);s=(slice(max(0,ys.min()-24),ys.max()+24),slice(max(0,xs.min()-24),xs.max()+24));q=clean([np.ascontiguousarray(p[s]) for p in o],.6,5);k=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))).astype(np.float32),(0,0),4)[s][...,None];X=B.copy();X[s]=X[s]*(1-k)+q*k;return X,n/(H*W)
def loadb(c):
    F=sorted(glob.glob(f'{HERE}/raw_B{c}_*.npz'));assert F,f'先画底图 base {c}';T_=None
    for f in F:d=np.load(f);a=[d[f'arr_{i}'].astype(np.float32) for i in range(5)];T_=a if T_ is None else [p+q for p,q in zip(T_,a)]
    a=[np.ascontiguousarray(q/len(F)) for q in T_];a[4]=a[4]/len(F);return a
def run(SH,scene,dyn,same=lambda c:c):
    """SH 名字:(起帧,止帧,看哪儿,距离,俯角,偏角,视角,光圈,曝光)；same 说哪几个镜头共用一张底图"""
    A=_A;W,H,spp=map(int,A[-3:])
    if A[1]=='base':
        c=A[2];scene(c);e,t,fv,ap,fd,_=cam(SH[c]);a=shoot(e,t,fv,W,H,spp,ap,fd,seed=int(os.environ.get('SEED',1)));np.savez(f"{HERE}/raw_B{c}_{os.environ.get('SEED',1)}.npz",*[q.astype(np.float32 if i==0 else np.float16) for i,q in enumerate(a)]);return
    f0,f1,st=map(int,A[2:5]);cur=None;os.makedirs(f'{HERE}/zhen',exist_ok=True)
    for f in range(f0,f1,st):
        c=[k for k,v in SH.items() if v[0]<=f<v[1]][0]
        if c!=cur:
            if cur is not None:os.execv(sys.executable,[sys.executable,A[0],'f',str(f),*A[3:]])   # 换镜头重开，内存干净
            scene(c);cur=c;base=loadb(same(c));B=clean(base,.32,5)
        t0=time.time();x,r=frame(SH[c],lambda:dyn(c,f),base,B,W,H,spp);cv2.imwrite(f'{HERE}/zhen/{f:04d}.jpg',crisp(film(x,SH[c][-1]*1.02,bloom=.03,sat=1.06))[...,::-1],[1,97]);print(f'帧 {f} 重画{r*100:.0f}% {time.time()-t0:.0f}秒',flush=True)
