"""光影：把像素原图（颜色+高度）打上真实的光、影子、遮挡、光柱、移轴虚化。"""
import ctypes as C,numpy as np,cv2,os,subprocess
H_=os.path.dirname(os.path.abspath(__file__));SO=H_+'/libg.so'
if not os.path.exists(SO) or os.path.getmtime(SO)<os.path.getmtime(H_+'/guang.cpp'):subprocess.run(['g++','-O3','-march=x86-64-v3','-ffast-math','-fopenmp','-shared','-fPIC',H_+'/guang.cpp','-o',SO],check=True)
G=C.CDLL(SO);fp=lambda a:a.ctypes.data_as(C.c_void_p);f32=lambda a:np.ascontiguousarray(a,np.float32)
def suan(d,sun,soft,leaf,wa,win,li,spp):
    H,W=d['z'].shape;z=f32(d['z']);o=[np.empty((H,W),np.float32),np.empty((H,W,3),np.float32)]+[np.empty((H,W),np.float32) for _ in range(3)]
    win=f32(win).reshape(-1,4);li=f32(li).reshape(-1,8);G.guang(W,H,C.c_float(d['L']),C.c_float(d['T']),fp(z),fp(f32(sun)),C.c_float(soft),C.c_float(leaf),C.c_float(wa),len(win),fp(win),len(li),fp(li),spp,*[fp(q) for q in o]);return o
OFF=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(2,1),(-2,-1),(1,2),(-1,-2),(2,-1),(-2,1),(3,0),(-3,0),(0,3),(0,-3)]
def mo(x,z,n):
    """抹掉光里的麻点，但不越过物体的边"""
    o=np.zeros_like(x);ws=np.zeros(z.shape,np.float32);sz=(z.shape[1],z.shape[0]);n=f32(n)
    for dx,dy in OFF:
        M=np.float32([[1,0,dx],[0,1,dy]]);f=lambda q:cv2.warpAffine(q,M,sz,flags=0,borderMode=cv2.BORDER_REPLICATE);w=np.exp(-np.abs(f(z)-z)/5)*(f(n)==n);ws+=w;o+=f(x)*(w[...,None] if x.ndim==3 else w)
    return o/(ws[...,None] if x.ndim==3 else ws)
def da(d,S,sun=(-.5,.66,.56),sunc=(2.,1.4,.8),sky=(.34,.40,.58),soft=.03,leaf=0.,wa=0,win=(),beam=0.,li=(),ex=1.,focus=(.4,.22),blur=5.,vig=.35,sat=.92,em=1.,emz=(),shi=(-1e9,1e9,-1e9,1e9,1e9),spp=8,tint=(1.,1.,1.)):
    """S 放大几倍。sun 太阳从哪来 (a,b,高)；leaf 树叶光斑 0~1；win 左墙窗洞 [b0,b1,z0,z1]，太阳只从窗里进，shi 是屋子范围 (a0,a1,b0,b1,墙高)，屋外照常晒；
    li 点灯 [a,b,z,r,g,b,照多远,灯多大]；focus (清楚的那条在画面多高 0~1, 半宽)；emz 单独改某盏灯自己多亮 [(a,b,z,半径,倍数)]"""
    G.shi(fp(f32(shi)));H,W=d['z'].shape;s,l,ao,v,n=suan(d,sun,soft,leaf,wa,win,li,spp);z=f32(d['z']);q=mo(mo(np.dstack([s,ao,l]),z,n)[...,:],z,n);s,ao,l=q[...,0],q[...,1],q[...,2:]
    sz=(W*S,H*S);up=lambda q:cv2.resize(q,sz,interpolation=cv2.INTER_LINEAR);nn=lambda q:cv2.resize(f32(q),sz,interpolation=cv2.INTER_NEAREST)
    al=(d['c'].astype(np.float32)/255)**2.2;m=d['m']&7;e=((m>0)&(m<4)&(al.mean(2)>.35)).astype(np.float32)*em
    if len(emz):
        yy,xx=np.mgrid[0:H,0:W]
        for a,b,zz,r,k in emz:e=np.where(np.hypot(xx-(a-b-d['L']),yy-((a+b)/2-zz-d['T']))<r,e*k,e)
    I=up(f32(s[...,None]*np.array(sunc)+(ao**1.5)[...,None]*np.array(sky)+l));x=nn(al)*I+nn(al*e[...,None])*1.5
    if beam:x+=up(cv2.GaussianBlur(v,(0,0),2.2))[...,None]*np.array([1.,.8,.5],np.float32)*beam
    x*=ex;h=cv2.resize(np.clip(x-.8,0,4),(W,H),interpolation=cv2.INTER_AREA);x+=up(sum(cv2.GaussianBlur(h,(0,0),g)*w for g,w in((2,.25),(7,.20),(20,.14))))
    Y=np.linspace(0,1,H*S,dtype=np.float32);c=np.clip((np.abs(Y-focus[0])-focus[1])/(1-focus[1])*1.4,0,1)**1.2*2.999
    hf=cv2.resize(x,(sz[0]//2,sz[1]//2),interpolation=cv2.INTER_AREA);lv=[x]+[cv2.resize(cv2.GaussianBlur(hf,(0,0),blur*g/2),sz,interpolation=cv2.INTER_LINEAR) for g in(.3,.6,1.)];i=c.astype(int);f=c-i;o=np.zeros_like(x)
    for k in range(4):w=(np.where(i==k,1-f,0)+np.where(i==k-1,f,0))[:,None,None].astype(np.float32);o+=lv[k]*w
    u,w=np.meshgrid(np.linspace(-1,1,sz[0],dtype=np.float32),np.linspace(-1,1,sz[1],dtype=np.float32));x=o*(1-vig*np.clip(u*u*.7+w*w*.5,0,1)**1.3)[...,None]*np.array(tint,np.float32)
    x=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14);x=np.sqrt(np.clip(x,0,1))*.9+np.clip(x,0,1)*.1;g=x.mean(2,keepdims=True);x=g+(x-g)*sat;x+=(1-g)**3*np.array([.010,.006,.030],np.float32);return (np.clip(x,0,1)*255).astype(np.uint8)
