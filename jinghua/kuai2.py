# 更快的画法：一个机位的街景只精画一次（di/ 里），每帧只重画人和影子盖到的点。机位必须不动
import os,time,kuai,oi
from kuai import *
import ren as RN
RR=8;DI=os.path.join(HERE,'di');kuai.pyoidn=1
def ai(a,q=6):return oi.denoise(a[0],a[1],a[2],q)
kuai.ai=ai
def carr(S):e,t,fv,ap,fd,_=cam(S);return f32([*e,*t,fv,ap,fd,0.])
class Ji:
    """一个机位。先 scene 搭好、L.freeze() 之后建"""
    def __init__(s,name,S,W,H,spp=24,nl=1):
        s.S,s.W,s.H,s.nl=S,W,H,nl;s.c=carr(S);os.makedirs(DI,exist_ok=True);f=f'{DI}/{name}_{W}_{spp}.npz';L.thaw()
        if os.path.exists(f):d=np.load(f);s.raw=[d[k].astype(np.float32) for k in('b','a','n','z')]
        else:
            e,t,fv,ap,fd,_=cam(S);z=shoot(e,t,fv,W,H,4,ap,fd,seed=7,mb=3);a=shoot(e,t,fv,W,H,spp-4,ap,fd,seed=3,mb=3);g=4/spp;a=[z[i]*g+a[i]*(1-g) for i in(0,1,2)];s.raw=[ai(a),z[1],z[2],z[0]];np.savez(f,b=s.raw[0],a=z[1].astype(np.float16),n=z[2].astype(np.float16),z=z[0].astype(np.float16))
        s.pos=np.empty((H,W,3),np.float32);s.dep=np.empty((H,W),np.float32);L.firsthit(fp(s.c),W,H,fp(s.pos),fp(s.dep))
    def hua(s,put_,spp=4,mb=3,fine=None,log=None,q=6):
        t=[time.time()];W,H=s.W,s.H;L.thaw();ready(s.S,W,H,fine);RN.DA=1.65/(2*s.S[3]*np.tan(np.radians(s.S[6]/2)))>.28;put_();t.append(time.time());L.build_dyn();t.append(time.time());m=np.empty((H,W),np.uint8);L.dynmask(fp(s.c),W,H,fp(s.pos),fp(s.dep),s.nl,fp(m))
        r=max(1,round(RR*H/1080));m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2));m=np.ascontiguousarray(m);t.append(time.time());X=s.raw[3].copy();A,N=s.raw[1].copy(),s.raw[2].copy()
        if m.any():
            z=np.empty((H,W),np.float32);v=z.copy();L.render_mask(fp(s.c),W,H,fp(m),spp,7,mb,*[fp(k) for k in(X,A,N,z,v)]);t.append(time.time());ys,xs=np.where(m);p=48;b=(slice(max(0,ys.min()-p),min(H,ys.max()+p)),slice(max(0,xs.min()-p),min(W,xs.max()+p)));d=ai([k[b] for k in(X,A,N)],q)
            inn=cv2.erode(m,np.ones((3,3),np.uint8));k=np.minimum(cv2.GaussianBlur(inn.astype(np.float32)/255,(0,0),r*.45)*1.,1)[b][...,None];X=s.raw[0].copy();X[b]=X[b]*(1-k)+d*k;t.append(time.time())
        elif 1:X=s.raw[0].copy();t+=[time.time()]*2
        if log is not None:log.append([(m>0).mean()]+list(np.diff(t)))
        s.m=m;return X
RR=5;L.lrr.argtypes=[C.c_float]
def run(SH,scene,dyn,same=lambda c:c,spp=3,jing=16,cu=2.4,nl=1,se=lambda c:None):
    """python3 片子.py di A 宽 高         先把机位 A 的街景精画一次，存进 di/（每个机位一次）
       python3 片子.py f 起 止 步 宽 高    出帧到 zhen/，已经有的跳过
       python3 片子.py fen 第几台 共几台 宽 高   云上用：帧按机位挨着分，一台少搭几次场景
    se(c) 这个机位的光色：None 原样；dict(ap=虚化倍数, ex=曝光, sty=人的比例和旧色, diao=True 压饱和、影子冷)，见 zhigan.py
    cu 远处小人捏多粗的上限；人占画面大的镜头自动捏细"""
    A=kuai._A;W,H=map(int,A[-2:]);L.lrr(1.5)
    SH=dict(SH)
    for c in SH:
        q=se(c)
        if q:v=list(SH[c]);v[7]*=q.get('ap',1);v[8]=q.get('ex',v[8]);SH[c]=tuple(v)
    def kai(c):
        global RR
        q=se(c) or {};RN.STY=q.get('sty');RR=q.get('RR',5);scene(c);return Ji(same(c),SH[c],W,H,jing,nl)
    if A[1]=='di':t=time.time();kai(A[2]);print(f'底图 {A[2]} {time.time()-t:.0f}秒',flush=True);return
    N=max(v[1] for v in SH.values())
    if A[1]=='fen':
        a,n=int(A[2]),int(A[3]);o=[f for g in sorted({same(c) for c in SH}) for c in SH if same(c)==g for f in range(*SH[c][:2])];F=o[len(o)*a//n:len(o)*(a+1)//n]
    else:F=range(*map(int,A[2:5]))
    cur=None;F=[f for f in F if not os.path.exists(f'{HERE}/zhen/{f:04d}.jpg')]
    for f in F:
        if os.path.exists(f'{HERE}/zhen/{f:04d}.jpg'):continue
        c=[k for k,v in SH.items() if v[0]<=f<v[1]][0]
        if c!=cur:
            if cur is not None:os.execv(sys.executable,[sys.executable]+A)   # 换镜头重开，内存干净
            J=kai(c);cur=c
        t0=time.time();lg=[];px=1.65*H/(2*SH[c][3]*np.tan(np.radians(SH[c][6]/2)));x=J.hua(lambda:dyn(c,f),spp,fine=float(np.clip(318/px,.6,cu if px<130 else 1.8)),log=lg,q=4 if px<130 else 5);cun(f,x,SH[c][-1],diao=(se(c) or {}).get('diao'));l=lg[0];print(f'帧 {f} 重画{l[0]*100:.0f}% 捏{l[1]:.1f} 索引{l[2]:.1f} 找点{l[3]:.1f} 光{l[4]:.1f} 去噪{l[5]:.1f} 共{time.time()-t0:.1f}秒',flush=True)
def xiao(a,s,n):
    """大号模糊：先缩小再糊再放大，又快又一样"""
    h,w=a.shape[:2];b=cv2.resize(a,(max(1,w//n),max(1,h//n)),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(b,(0,0),s/n),(w,h),interpolation=cv2.INTER_LINEAR)
def cun(f,x,ex,sat=1.06,bloom=.05,diao=None):
    h,w=x.shape[:2];k=h/1080;ex*=1.02;b=np.clip(x,0,30/ex).astype(np.float32);g=xiao(b,6*k,2)*.5+xiao(b,22*k,6)*.3+xiao(b,80*k,16)*.2;o=np.empty((h,w,3),np.float32);L.film_c(w,h,fp(f32(x)),fp(f32(g)),C.c_float(ex),C.c_float(bloom),C.c_float(.25),C.c_float(sat),fp(o))
    l=o.mean(2);a=l-cv2.GaussianBlur(l,(0,0),1.0*k);c=l-xiao(l,14*k,4);o+=(a*.60+c*.176)[...,None];os.makedirs(f'{HERE}/zhen',exist_ok=True);o=np.clip(o,0,255).astype(np.uint8)[...,::-1]
    if diao:import zhigan;o=zhigan.diao(o)
    cv2.imwrite(f'{HERE}/zhen/{f:04d}.jpg',o,[1,96])
kuai.cun=cun
