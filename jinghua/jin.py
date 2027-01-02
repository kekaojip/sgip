# 近景：场景零件、贴图、出图
import numpy as np, ctypes as C, os, cv2, time
HERE=os.path.dirname(os.path.abspath(__file__));
if not os.path.exists(HERE+'/libpt.so'):
    import subprocess;subprocess.run(['g++','-O3','-march=x86-64-v3','-ffast-math','-fno-finite-math-only','-fopenmp','-shared','-fPIC','-std=c++17',HERE+'/pt.cpp','-o',HERE+'/libpt.so'],check=True)
L=C.CDLL(HERE+'/libpt.so')
f32=lambda a:np.ascontiguousarray(a,np.float32);fp=lambda a:a.ctypes.data_as(C.c_void_p)
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def hexc(s):s=s.lstrip('#');c=np.array([int(s[i:i+2],16) for i in(0,2,4)])/255.;return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
TEXN={};MATN={}
def tex(name,rgb,rough,height,hs,wm,hm=None,wrap=1):
    """rgb 0..1 显示值；rough 0..1；height 0..1；hs 起伏米数；wm 一张图多少米宽"""
    h,w=rgb.shape[:2];hm=hm or wm*h/w;i=TEXN.setdefault(name,len(TEXN));c=np.empty((h,w,4),np.uint8);c[...,:3]=np.clip(rgb*255+.5,0,255);c[...,3]=np.clip(rough*255+.5,0,255);g=np.clip(height*65535,0,65535).astype(np.uint16);g=np.ascontiguousarray(np.broadcast_to(g,(h,w)))
    L.tex(i,w,h,fp(c),fp(g),C.c_float(hs),C.c_float(wm),C.c_float(hm),wrap);return name
def mat(name,tex=None,c='#ffffff',ro=1.,me=0.,f0=.04,bump=1.,sheen=0.,sss=0.,coat=0.,e=(0,0,0),fl=0):
    i=MATN.setdefault(name,len(MATN));c=hexc(c) if isinstance(c,str) else np.asarray(c);a=f32([*c,ro,me,f0,bump,sheen,sss,coat,*e]);L.mat(i,TEXN[tex] if tex else -1,fp(a),fl);return name
# ---------- 变换
def T(x=0,y=0,z=0):m=np.eye(4);m[:3,3]=x,y,z;return m
def R(ax,a):
    c,s=np.cos(a),np.sin(a);m=np.eye(4);i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax];m[i,i]=c;m[j,j]=c;m[i,j]=-s;m[j,i]=s;return m
def Sc(x,y=None,z=None):return np.diag([x,y if y is not None else x,z if z is not None else x,1.])
class Mesh:
    def __getattr__(s,k):
        if k!='uv' or '_u' not in s.__dict__:raise AttributeError(k)
        v,ax=s.v,np.argmax(np.abs(s.n),1);s.uv=np.where((ax==0)[:,None],v[:,[2,1]],np.where((ax==1)[:,None],v[:,[0,2]],v[:,[0,1]]))*s._u;return s.uv
    def __init__(s,v,n,uv,t,c=None):s.v=np.asarray(v,float);s.n=np.asarray(n,float);s.uv=np.asarray(uv,float);s.t=np.asarray(t,np.int32);s.c=c
    def tf(s,m):
        k=np.linalg.inv(m[:3,:3]).T;return Mesh(s.v@m[:3,:3].T+m[:3,3],nz(s.n@k.T),s.uv,s.t if np.linalg.det(m[:3,:3])>0 else s.t[:,::-1],s.c)
    def col(s,c):s.c=np.broadcast_to(np.asarray(c,float),(len(s.v),4)).copy();return s
def join(ms):
    o=0;t=[]
    for m in ms:t.append(m.t+o);o+=len(m.v)
    return Mesh(np.concatenate([m.v for m in ms]),np.concatenate([m.n for m in ms]),np.concatenate([m.uv for m in ms]),np.concatenate(t),np.concatenate([m.c if m.c is not None else np.ones((len(m.v),4)) for m in ms]))
def put(m,mt,M=None,c=None):
    if M is not None:m=m.tf(M)
    cc=None
    k=m.c
    if c is not None:k=(k if k is not None else np.ones((len(m.v),4)))*np.asarray(list(c)+[1]*(4-len(c)))
    if k is not None:k=k.copy();k[:,:3]=np.sqrt(np.clip(k[:,:3],0,3.9));cc=np.ascontiguousarray(np.clip(k*128,0,255).astype(np.uint8))
    v,n,u,t=f32(m.v),f32(m.n),f32(m.uv),np.ascontiguousarray(m.t,np.int32);L.mesh(len(v),fp(v),fp(n),fp(u),fp(cc) if cc is not None else None,len(t),fp(t),MATN[mt])
RND=np.random.default_rng(5)
def grid_t(nu,nv,cu=False,cv=False):
    i,j=np.meshgrid(np.arange(nu if cu else nu-1),np.arange(nv if cv else nv-1),indexing='ij');a=i*nv+j;b=((i+1)%nu)*nv+j;c=((i+1)%nu)*nv+(j+1)%nv;d=i*nv+(j+1)%nv;return np.concatenate([np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)])
def surf_n(p,cu=False,cv=False):
    def d(a,ax,cy):
        if cy:return np.roll(a,-1,ax)-np.roll(a,1,ax)
        return np.gradient(a,axis=ax)
    return nz(np.cross(d(p,0,cu),d(p,1,cv)))
def sheet(p,uv=None,cu=False,cv=False,flip=False,c=None):
    """p[nu,nv,3] 曲面"""
    nu,nv=p.shape[:2];n=surf_n(p,cu,cv);t=grid_t(nu,nv,cu,cv)
    if uv is None:
        a=np.concatenate([np.zeros((1,nv)),np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=2),0)]);b=np.concatenate([np.zeros((nu,1)),np.cumsum(np.linalg.norm(np.diff(p,axis=1),axis=2),1)],1);uv=np.stack([np.broadcast_to(a.mean(1)[:,None],(nu,nv)),np.broadcast_to(b.mean(0)[None],(nu,nv))],-1)
    if cu: # 接缝处另起一排顶点，贴图不拉花
        p=np.concatenate([p,p[:1]]);n=np.concatenate([n,n[:1]]);du=uv[-1]-uv[-2];uv=np.concatenate([uv,uv[-1:]+du]);c=np.concatenate([c,c[:1]]) if c is not None else None;nu+=1;t=grid_t(nu,nv,False,cv)
    if flip:n=-n;t=t[:,::-1]
    return Mesh(p.reshape(-1,3),n.reshape(-1,3),uv.reshape(-1,2),t,c.reshape(-1,4) if c is not None else None)
def quad(p,ex,ey,n=1,uv=(1,1),off=(0,0)):
    p,ex,ey=map(lambda q:np.asarray(q,float),(p,ex,ey));a=np.linspace(0,1,n+1);g=p+ex*a[:,None,None]+ey*a[None,:,None];u=np.stack(np.meshgrid(a*uv[0]+off[0],a*uv[1]+off[1],indexing='ij'),-1);nn=np.broadcast_to(nz(np.cross(ex,ey)),g.shape);return Mesh(g.reshape(-1,3),nn.reshape(-1,3),u.reshape(-1,2),grid_t(n+1,n+1))
def box(w,h,d,b=.004,seg=3,uv=None,wear=1.):
    """圆角盒子；纹理顺着最长的边走；棱角发白由 wear 控制"""
    s=np.array([w,h,d])/2;b=min(b,s.min()*.95);a=np.linspace(0,1,seg+1);e=1-np.cos(a*np.pi/2);out=[];lg=int(np.argmax(s))
    for ax in range(3):
        for sg in(-1,1):
            u,v=[(1,2),(2,0),(0,1)][ax];cu=np.concatenate([-s[u]+b*np.tan(a*np.pi/4)[:-1]*1.0,[-s[u]+b,s[u]-b],(s[u]-b*np.tan(a*np.pi/4)[:-1])[::-1]]);cv=np.concatenate([-s[v]+b*np.tan(a*np.pi/4)[:-1],[-s[v]+b,s[v]-b],(s[v]-b*np.tan(a*np.pi/4)[:-1])[::-1]])
            g=np.zeros((len(cu),len(cv),3));g[...,u]=cu[:,None];g[...,v]=cv[None];g[...,ax]=sg*s[ax];q=np.clip(g,-(s-b),s-b);n=nz(g-q);p=q+n*b;o=RND.random(2)*3
            U=np.stack([g[...,u]+o[0],g[...,v]+o[1]],-1)
            if v==lg:U=U[...,::-1]
            if uv:U=U*uv
            t=grid_t(len(cu),len(cv))
            if sg<0:t=t[:,::-1]
            ed=1-np.abs(n[...,ax]);c=np.ones((*ed.shape,4));c[...,:3]*=1+(wear-1)*np.clip(ed*4,0,1)[...,None];out.append(Mesh(p.reshape(-1,3),n.reshape(-1,3),U.reshape(-1,2),t,c.reshape(-1,4)))
    return join(out)
def lathe(pr,seg=48,uvs=1.,a0=0,a1=2*np.pi):
    """pr [(r,y)…] 从下往上，外面朝外"""
    pr=np.asarray(pr,float);full=abs(a1-a0-2*np.pi)<1e-6;a=np.linspace(a0,a1,seg+1);p=np.stack([np.cos(a)[:,None]*pr[None,:,0],np.broadcast_to(pr[None,:,1],(seg+1,len(pr))),np.sin(a)[:,None]*pr[None,:,0]],-1);d=np.gradient(pr,axis=0);nr=np.stack([d[:,1],-d[:,0]],-1);nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-12;n=np.stack([np.cos(a)[:,None]*nr[None,:,0],np.broadcast_to(nr[None,:,1],(seg+1,len(pr))),np.sin(a)[:,None]*nr[None,:,0]],-1);l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]);uv=np.stack([np.broadcast_to((a*max(pr[:,0].max(),.01))[:,None],(seg+1,len(pr))),np.broadcast_to(l[None],(seg+1,len(pr)))],-1)*uvs;return Mesh(p.reshape(-1,3),n.reshape(-1,3),uv.reshape(-1,2),grid_t(seg+1,len(pr))[:,::-1])
def cyl(r,h,seg=32,b=.003,r2=None):
    r2=r if r2 is None else r2;b=min(b,r*.5,h*.4);return lathe([(0,-h/2),(r-b,-h/2),(r-b*.3,-h/2+b*.3),(r,-h/2+b),(r2,h/2-b),(r2-b*.3,h/2-b*.3),(r2-b,h/2),(0,h/2)],seg)
def frames(P):
    P=np.asarray(P,float);t=nz(np.gradient(P,axis=0));u=np.array([0,1,0.]) if abs(t[0][1])<.9 else np.array([1.,0,0]);n=np.zeros_like(P);k=nz(np.cross(u,t[0]));
    for i in range(len(P)):k=nz(k-t[i]*k.dot(t[i]));n[i]=k
    return t,n,np.cross(t,n)
def tube(P,r,seg=12,cap=True):
    P=np.asarray(P,float);r=np.broadcast_to(np.asarray(r,float),(len(P),));t,n,b=frames(P);a=np.linspace(0,2*np.pi,seg,endpoint=False);p=P[None]+(np.cos(a)[:,None,None]*n[None]+np.sin(a)[:,None,None]*b[None])*r[None,:,None];m=sheet(p,cu=True)
    k=(m.v.reshape(seg+1,-1,3)-P[None]);m.n=nz(k).reshape(-1,3)
    f=np.cross(m.v[m.t[0,1]]-m.v[m.t[0,0]],m.v[m.t[0,2]]-m.v[m.t[0,0]]).dot(m.n[m.t[0,0]])
    if f<0:m.t=m.t[:,::-1]
    return m
def spline(P,n):
    from scipy.interpolate import CubicSpline
    P=np.asarray(P,float);d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.5)]);return CubicSpline(d,P)(np.linspace(0,d[-1],n))
class PrS(C.Structure):_fields_=[('ty',C.c_int),('op',C.c_int),('k',C.c_float),('M',C.c_float*12),('a',C.c_float),('b',C.c_float),('c',C.c_float),('d',C.c_float),('col',C.c_float*4),('f',C.c_float*4)]
PROF={}
def prof(name,pts):
    if name not in PROF:PROF[name]=len(PROF);a=f32(pts);L.prof(PROF[name],len(pts),fp(a))
    return PROF[name]
class Clay:
    """雕形体：el 椭球 cap 圆锥胶囊 bx 圆角盒 tor 圆环；op 0 融 1 挖 2 只上色"""
    def __init__(s):s.q=[]
    def add(s,ty,M,a,b,c,d=0,k=.01,op=0,col=(1,1,1,1),f=(0,0,0,0)):
        i=np.linalg.inv(M);p=PrS();p.ty=ty;p.op=op;p.k=k;p.M[:]=i[:3].ravel().tolist();p.a,p.b,p.c,p.d=a,b,c,d;p.col[:]=list(col)+[1]*(4-len(col));p.f[:]=list(f);s.q.append(p);return s
    def el(s,at,r,rot=np.eye(4),**k):r=(r,)*3 if np.isscalar(r) else r;return s.add(0,T(*at)@rot,*r,**k)
    def cap(s,p,q,r0,r1,**k):
        p,q=np.asarray(p,float),np.asarray(q,float);d=q-p;l=np.linalg.norm(d);y=d/l;x=nz(np.cross(y,[0,0,1.]) if abs(y[2])<.9 else np.cross(y,[1.,0,0]));M=np.eye(4);M[:3,0]=x;M[:3,1]=y;M[:3,2]=np.cross(x,y);M[:3,3]=p;return s.add(1,M,r0,r1,l,**k)
    def bx(s,at,hs,r=.005,rot=np.eye(4),**k):return s.add(2,T(*at)@rot,*hs,r,**k)
    def lat(s,M,pr,sx=1,sz=1,**k):return s.add(4,M,prof(*pr),sx,sz,**k)
    def tor(s,at,R_,r,rot=np.eye(4),**k):return s.add(3,T(*at)@rot,R_,r,0,**k)
    def mesh(s,lo,hi,h,uvs=1.):
        a=(PrS*len(s.q))(*s.q);nt=C.c_int();n=L.sculpt(len(s.q),a,fp(f32(lo)),fp(f32(hi)),C.c_float(h),C.byref(nt));v=np.empty((n,3),np.float32);nn=v.copy();c=np.empty((n,4),np.float32);t=np.empty((nt.value,3),np.int32);L.sculpt_get(fp(v),fp(nn),fp(c),fp(t));f=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);
        if (f*nn[t[:,0]]).sum(1).mean()<0:t=t[:,::-1]
        # 三向贴图太费，按主方向给 uv
        m=Mesh.__new__(Mesh);m.v,m.n,m.t,m.c=v,nn,t,c;m._u=uvs;return m
# ---------- 灯
def sph_light(p,r,c,I,vis=1):a=f32(np.asarray(c)*I);z=f32([0,0,0]);L.light(0,fp(f32(p)),fp(z),fp(z),C.c_float(r),fp(a),vis,0)
def rect_light(p,a,b,c,I,vis=0,two=0):q=f32(np.asarray(c)*I);L.light(1,fp(f32(p)),fp(f32(a)),fp(f32(b)),C.c_float(0),fp(q),vis,two)
def sky(a,b,fog=0.,fc=(1,1,1)):L.sky(fp(f32(a)),fp(f32(b)),C.c_float(fog),fp(f32(fc)))
def kelvin(K):
    t=K/100;r=1 if t<=66 else 1.292936*(t-60)**-.1332;g=.39008*np.log(t)-.63184 if t<=66 else 1.12989*(t-60)**-.0755;b=0 if t<=19 else (1 if t>=66 else .54320*np.log(t-10)-1.19625);c=np.clip([r,g,b],0,1)**2.2;return c/c.max()
# ---------- 出图
def shoot(eye,to,fov,W,H,spp,ap=0.,fd=None,roll=0.,seed=1,mb=7,crop=None,dn=.55,R_=6):
    eye,to=np.asarray(eye,float),np.asarray(to,float);fd=fd or np.linalg.norm(to-eye);cam=f32([*eye,*to,fov,ap,fd,roll]);x0,y0,x1,y1=crop or(0,0,W,H);w,h=x1-x0,y1-y0;a=[np.empty((h,w,k),np.float32) for k in(3,3,3)]+[np.empty((h,w),np.float32) for _ in(0,1)];t=time.time()
    L.render(fp(cam),W,H,x0,y0,x1,y1,spp,seed,mb,*[fp(q) for q in a]);(crop is None and print('画了 %.0f 秒'%(time.time()-t),flush=True));return a
def clean(a,dn=.75,R_=8):
    """先压掉孤零零的亮点，再两遍去噪"""
    rgb,alb,nor,dep,var=[q.copy() for q in a];h,w=dep.shape;al=alb.mean(2)+.03
    for k in(3,5,5):
        l=(rgb.mean(2)/al).astype(np.float32);md=cv2.medianBlur(l,k);sd=np.sqrt(np.maximum(cv2.blur(var,(3,3)),0))/al;bad=(l>md*1.35+.004)&(sd>.10*l);f=np.where(bad,md/np.maximum(l,1e-6),1).astype(np.float32);rgb*=f[...,None];var*=f*f
    o=np.empty((h,w,3),np.float32);L.denoise(w,h,*[fp(np.ascontiguousarray(q)) for q in(rgb,alb,nor,dep,var)],C.c_float(dn),R_,fp(o));v2=(var*.10).astype(np.float32);p=np.empty((h,w,3),np.float32);L.denoise(w,h,fp(o),*[fp(np.ascontiguousarray(q)) for q in(alb,nor,dep)],fp(v2),C.c_float(dn),3,fp(p));return p
def crisp(v,k=1.):
    """提清晰：小半径锐化加一点局部反差"""
    f=v.astype(np.float32);l=f.mean(2);h=len(f)/1080;a=l-cv2.GaussianBlur(l,(0,0),1.0*h);b=l-cv2.GaussianBlur(l,(0,0),14*h);return np.clip(f+(a*.75*k+b*.22*k)[...,None],0,255).astype(np.uint8)
def film(x,ex=1.,grain=.0,vig=.25,bloom=.05,sat=1.,seed=0):
    x=np.maximum(x,0)*ex;h,w=x.shape[:2];k=h/1080
    if bloom:
        b=np.minimum(x,30);g=sum(cv2.GaussianBlur(b,(0,0),s*k)*q for s,q in((6,.5),(22,.3),(80,.2)));x=x*(1-bloom)+g*bloom
    yy,xx=np.mgrid[0:h,0:w];r=((xx-w/2)**2+(yy-h/2)**2)/((w/2)**2+(h/2)**2);x=x*(1-vig*r)[...,None]
    m=np.array([[.842479,.0784336,.0792237],[.0423283,.878469,.0791661],[.0423757,.0784336,.879142]]);v=x@m.T;v=np.clip((np.log2(np.maximum(v,1e-10))+12.47393)/(4.026069+12.47393),0,1);v2=v*v;v4=v2*v2;v=15.5*v4*v2-40.14*v4*v+31.96*v4-6.868*v2*v+.4298*v2+.1191*v-.00232 # AgX 胶片曲线
    l=(v*[.2126,.7152,.0722]).sum(-1,keepdims=True);v=np.maximum(v,0)**1.12;l=(v*[.2126,.7152,.0722]).sum(-1,keepdims=True);v=l+(v-l)*1.28*sat
    mi=np.array([[1.19687900512017,-.0980208811401368,-.0990297440797205],[-.0528968517574562,1.15190312990417,-.0989611768448433],[-.0529716355144438,-.0980434501171241,1.15107367264116]]);v=np.clip(v@mi.T,0,1)
    g=np.random.default_rng(seed).normal(0,1,(h,w,1));g=cv2.GaussianBlur(g,(0,0),.7*max(k,.6))[...,None]*1.8;v=v+g*grain*(.35+1.3*np.sqrt(np.clip(l,0,1))*(1-np.clip(l,0,1)));return (np.clip(v,0,1)*255+.5).astype(np.uint8)
