# 镜头 6 动起来。python3 pian.py base a|b|c 宽 高 光线   /   python3 pian.py f 起 止 步 宽 高 光线
import sys,os,json,time
AV=sys.argv[:];sys.argv=AV[:1]
import xian
from xian import *
sys.argv=AV
FPS=24
SH={'a':(0,84,(.9,Y+1.5,-1.9),37.,.61,0.,29.5,.17,1.58),'b':(84,137,(2.3,Y+.7,1.4),20.,.50,-.12,13.5,.075,1.45),'c':(137,223,(1.7,Y+.7,1.9),22.,.50,-.30,20.,.08,1.45)}
MODE=sys.argv[1];W,H,SPP=map(int,sys.argv[-3:])
def scene_(cam):
    import guang
    guang.CL=2 if cam=='c' else 1;RN.BELT=0;jie.NOPIPE=1;SKIPB.add((1,1,2));start();s=Scn(near=0);mat('石砖','石砖',bump=1.6);mat('瓦','灰墙',ro=.9,bump=2.);mat('污',c='#1d1a17',ro=.35);mat('车漆',ro=.35,coat=.6);mat('板','铁漆',ro=.7);L.grime(C.c_float(1.))
    for n in('包子铺','小炒','面包房','文具'):mat(n,n)
    jie.outmats();guang.scene(s);balcony(s)
    stall(s,-4.9,3.3,PI/2+.08,('#5a9a30','#d8c23a','#b8402a'),'#2f6a5a',('#2f6f9a','#f0ead8'),0,2)
    if cam!='a':
        for q in ST:stall_t(s,*q[:-1],1.,1.)
    horns(s,6.7,4.7);ebike(s,-3.2,-4.4,.5,'#d8dcd8');ebike(s,2.4,-7.0,1.4,'#b8352c');ebike(s,3.3,-7.1,1.5,'#3f6f9a');ebike(s,-8.6,-1.9,.1,'#e8e4da');ebike(s,8.6,3.2,1.7,'#30343a')
    s.flush();f_=1.2;sky((.42*f_,.40*f_,.37*f_),(.74*f_,.82*f_,.96*f_),0.);D=nz([-.50,.80,-.36]);c=np.array([0,Y,0])+D*90;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(c,u*1.6,-v*1.6 if np.cross(u,v)@D>0 else v*1.6,(1.,.67,.38),11500.);L.gob(C.c_float(.62),fp(f32(D)))
    for x,z,I in((-1.2,-10.3,700),(-11.5,-4.6,260),(-11.5,2.,260),(14.3,.3,420),(14.3,-6.6,260)):sph_light((x,Y+2.6,z),.05,(1.,.62,.28),I)
    dog(T(BX-.12,BF+.463,BZ1-.44)@R('y',.5)@Sc(1.16));L.neeall(1);print(L.build(),flush=True);L.freeze()
ST=[(-4.9,.2,PI/2-.05,('#5d3f6e','#e08a20','#4a8a2a'),'#a8322a',('#c8402f','#f0ead8'),1,2.55),(4.7,-5.2,-.35,('#e0a030','#6a9a3a'),'#3a5a8a',('#3f8a5a','#f0ead8'),3,2.35)]
def stall_t(s,x,z,ry,cols,cl,um,seed,k,ks):
    """k 摊子倒了多少 0..1；ks 果子滚了多少 0..1"""
    q=np.random.default_rng(seed);g=s.at(x,Y,z,0,ry);w,d=2.1,.95;t=g.at(0,.42*k,.3*k,1.35*k)
    t.b('木',w,.05,d,0,.74,0,c='#b08a5a');[t.t('铁',[(a*w*.42,0,b*.35),(a*w*.42,.72,-b*.35)],.016) for a in(-1,1) for b in(-1,1)]
    u,v=np.meshgrid(np.linspace(-1,1,40),np.linspace(0,1,10),indexing='ij');t.add('布',sheet(np.stack([u*w/2,.77-v*.46,d/2+.012+.03*np.sin(u*17)*v],-1)),cl)
    A=T(0,.42*k,.3*k)@R('x',1.35*k)
    for i,c in enumerate(cols):
        X=-w/2+(i+.5)*w/len(cols);cw=w/len(cols)-.08;t.b('木',cw,.03,d-.14,X,.785,0,c='#c09a62');[t.b('木',cw,.13,.02,X,.84,e*(d/2-.08),c='#c8a26a') for e in(-1,1)];[t.b('木',.02,.13,d-.14,X+e*cw/2,.84,0,c='#c8a26a') for e in(-1,1)]
        n=70;P=np.stack([X+(q.random(n)-.5)*(cw-.12),.83+.10*q.random(n)+.03,(q.random(n)-.5)*(d-.28)],-1);E=np.stack([X*1.5+q.normal(0,.55,n),0*P[:,1]+.04,1.0+np.abs(q.normal(0,.95,n))],-1);dl=.25*q.random(n);sz=q.integers(1<<30)
        a=np.clip((ks-dl)/.75,0,1);e=1-(1-a)**2;P0=P@A[:3,:3].T+A[:3,3] if a.max()==0 else P@A[:3,:3].T+A[:3,3];pp=P0*(1-e[:,None])+E*e[:,None];h=np.clip(a/.45,0,1);pp[:,1]=np.maximum(.04,P0[:,1]*(1-h**2)+.10*np.abs(np.sin(np.clip((a-.45)/.55,0,1)*PI*2))*(1-a)*(a>.45))
        g.add('瓷',fruits(pp,.043,c,np.random.default_rng(sz)))
    b=np.array([w*.30,0,-.62]);e_=np.array([w*.30+.3,.62,.9]);p=b*(1-k)+e_*k;umb(g.at(*p,1.75*k,0,.4*k),1.12,2.45,*um)
    for i in range(2):carton(g,-.7+i*.9+q.random()*.2,0,-.85,q.random())
def wheel_(g,x,y,z,R_,w,sp,rot=0,seg=48,tw=.018):
    g.l('黑胶',[(R_-.05,-w/2),(R_-.01,-w/2*.9),(R_,0),(R_-.01,w/2*.9),(R_-.05,w/2)],x,y,z,rz=PI/2,seg=seg);a=np.linspace(0,2*PI,37);g.t('铁',np.stack([0*a+x,y+np.cos(a)*(R_-.055),z+np.sin(a)*(R_-.055)],-1),.010);g.c('铁',.03,w+.05,x,y,z,rz=PI/2)
    for i in range(sp):q=rot+i*2*PI/sp;g.t('铁',[(x+tw*(1 if i%2 else -1),y,z),(x,y+np.cos(q)*(R_-.05),z+np.sin(q)*(R_-.05))],.0045,seg=5)
def chair_(s,x,z,yaw,dist):
    """轮椅"""
    g=s.at(x,Y,z,0,yaw);r_=dist/.29
    for e in(-1,1):
        wheel_(g,e*.30,.29,-.10,.29,.035,16,r_);a=np.linspace(0,2*PI,33);g.t('铁',np.stack([0*a+e*.34,.29+np.cos(a)*.235,-.10+np.sin(a)*.235],-1),.008);wheel_(g,e*.24,.09,.38,.09,.03,5,r_*3,24)
        g.t('铁',[(e*.24,.50,-.22),(e*.24,.98,-.27),(e*.24,1.0,-.36)],.013,n=12);g.t('铁',[(e*.24,.50,-.24),(e*.24,.49,.24),(e*.24,.20,.36),(e*.22,.10,.50)],.013,n=16);g.t('铁',[(e*.25,.50,-.22),(e*.27,.72,-.20),(e*.27,.72,.14),(e*.25,.50,.18)],.011);g.b('黑胶',.05,.035,.30,e*.27,.735,-.03,bv=.01);g.b('黑胶',.15,.015,.16,e*.12,.10,.52,rx=-.25);g.t('黑胶',[(e*.24,1.0,-.30),(e*.24,1.0,-.42)],.018)
    g.t('铁',[(-.24,.2,.05),(.24,.48,.05)],.010);g.t('铁',[(.24,.2,.05),(-.24,.48,.05)],.010)
    u,v=np.meshgrid(np.linspace(-1,1,20),np.linspace(0,1,16),indexing='ij');g.add('布',sheet(np.stack([u*.24,.50+v*.46,-.235-.035*(1-u*u)-v*.04],-1)),'#24406e');g.add('布',sheet(np.stack([u*.24,.50-v*.46,-.245-.035*(1-u*u)-(1-v)*.0],-1))) if 0 else None;g.b('布',.47,.05,.44,0,.505,0,c='#24406e',bv=.02);g.add('布',sheet(np.stack([u*.24,.96-v*.46,-.28-.035*(1-u*u)+v*.04],-1)),'#24406e')
def trike_(s,x,z,yaw,dist,steer,pd):
    """人力三轮车：平板车斗"""
    g=s.at(x,Y,z,0,yaw);c='#2f6aa8';r_=dist/.33
    for e in(-1,1):wheel_(g,e*.50,.33,0,.33,.045,20,r_);g.t('板',[(e*.50+0*a,.33+.40*np.cos(a),.40*np.sin(a)) for a in np.linspace(-1.2,1.2,14)],.022,c=c)
    g.t('铁',[(-.5,.33,0),(.5,.33,0)],.018)
    g.b('木',1.02,.035,1.50,0,.575,0,c='#a87c4c');[g.b('板',.045,.07,1.52,e*.52,.56,0,c=c) for e in(-1,1)];[g.b('板',1.08,.07,.045,0,.56,e*.76,c=c) for e in(-1,1)];[g.b('板',.035,.03,1.5,e*.52,.80,0,c=c) for e in(-1,1)];[g.b('板',.03,.24,.03,e*.52,.69,q,c=c) for e in(-1,1) for q in(-.72,-.24,.24,.72)];g.b('板',1.05,.03,.035,0,.80,.74,c=c);[g.b('木',.10,.012,1.46,-.44+i*.11,.598,0,c='#b98c58') for i in range(9)]
    g.t('板',[(0,.55,.70),(0,.30,1.12),(0,.40,1.36),(0,.82,1.46)],.026,c=c,n=20);g.t('板',[(0,.30,1.12),(0,.80,.88)],.022,c=c);g.t('板',[(0,.76,.90),(0,.80,1.44)],.022,c=c);k=Clay();k.cap((0,0,.10),(0,.02,-.10),.035,.085);g.add('黑胶',k.mesh((-.12,-.12,-.22),(.12,.12,.16),.010),None,T(0,.84,.86))
    [g.t('铁',[(0,.30,1.12),(e*.05,.30+.15*np.cos(pd+(0 if e>0 else PI)),1.12+.15*np.sin(pd+(0 if e>0 else PI)))],.009) for e in(-1,1)];[g.b('黑胶',.09,.02,.07,e*.11,.30+.15*np.cos(pd+(0 if e>0 else PI)),1.12+.15*np.sin(pd+(0 if e>0 else PI))) for e in(-1,1)];g.c('铁',.09,.008,.03,.30,1.12,rz=PI/2)
    f=g.at(0,0,1.46,0,steer);wheel_(f,0,.33,.27,.33,.04,20,r_);[f.t('铁',[(e*.045,.33,.27),(e*.045,.72,.06),(0,.80,.0)],.012,n=10) for e in(-1,1)];f.t('铁',[(0,.80,0),(0,1.02,-.04)],.016);f.t('铁',[(-.27,1.02,-.12),(-.12,1.05,-.02),(.12,1.05,-.02),(.27,1.02,-.12)],.012,n=16);[f.t('黑胶',[(e*.20,1.035,-.07),(e*.28,1.02,-.13)],.018) for e in(-1,1)];f.t('板',[(0,.33+.38*np.cos(a),.27+.38*np.sin(a)) for a in np.linspace(-1.3,1.0,14)],.020,c=c)
BM={}
def bags_(d,keep):
    H_=d['hand.m'];n=len(H_)//2
    for i in range(2,n-41):
        if i%3!=1:continue
        M=H_[2*i+(i%2)];p=M[:3,3]
        if p[1]<Y+.12 or not keep(p):continue
        q=np.random.default_rng(i);c=['#d8d4cc','#c23a30','#d8d4cc','#3f7a4a','#2a2a30'][q.integers(5)]
        if i not in BM:h_=.30;k=Clay();k.el((0,-h_*.72,0),(.11,.135,.075),k=.02);k.cap((0,-h_*.45,0),(0,-.03,0),.06,.012,k=.05);m=k.mesh((-.15,-h_-.12,-.12),(.15,.02,.12),.013);v=m.v;m.v=v+m.n*(.008*np.sin(v[:,[0]]*70+i)*np.sin(v[:,[1]]*50+v[:,[2]]*60));BM[i]=m
        dn=nz(np.array([0,-1.,0])*1.0-M[:3,1]*.55);x=nz(np.cross(dn,[0,0,1.]));A=np.eye(4);A[:3,0]=x;A[:3,1]=-dn;A[:3,2]=np.cross(x,-dn);A[:3,3]=p;put(BM[i],'塑',A@R('y',i),hexc(c))
def cam(c):
    _,_,t,Di,pt,yw,fv,ap,ex=SH[c];t=np.array(t);E_=t+Di*np.array([np.sin(yw)*np.cos(pt),np.sin(pt),np.cos(yw)*np.cos(pt)]);return E_,t,fv,ap,Di,ex
def dyn(c,f):
    s=Scn(near=0);t=f/FPS;d=RN.LOAD(f'{f:03d}');pr=json.loads(str(np.load(f'{HERE}/dong/f{f:03d}.npz')['props']));e,tg,fv,_,_,_=cam(c)
    F=nz(tg-e);Rr=nz(np.cross(F,[0,1,0]));U=np.cross(Rr,F);ty=np.tan(np.radians(fv/2));tx=ty*W/H
    def keep(o):
        v=np.asarray(o)-e;z=v@F;return z>0 and abs(v@Rr)<z*tx+2.0 and -z*ty-1.8<v@U<z*ty+2.6
    RN.KEEP=keep;RN.FINE={'a':1.7,'b':1.,'c':1.25}[c];ren(f'{f:03d}',near=0);bags_(d,keep);trike_(s,*pr['trike']);chair_(s,*pr['wheel'])
    if c=='a':
        for q in ST:
            k=np.clip((t-q[-1])/.42,0,1);k=k*k*(1+.0) if k<1 else 1+.0;b=np.clip((t-q[-1]-.42)/.3,0,1);k=k-.07*np.sin(b*PI)*(b>0);stall_t(s,*q[:-1],float(k),float(np.clip((t-q[-1]-.16)/1.0,0,1)))
    s.flush()
def shot(c,spp,seed,crop=None):e,t,fv,ap,fd,_=cam(c);return shoot(e,t,fv,W,H,spp,ap,fd,seed=seed,crop=crop)
def frame(c,f,base,B):
    L.thaw();dyn(c,f);L.build_dyn();a=shot(c,2,3);h,w=a[3].shape;l=lambda x:x.mean(2)
    d=np.abs(cv2.blur(a[2],(5,5))-cv2.blur(base[2],(5,5))).mean(2)+np.abs(cv2.blur(a[1],(5,5))-cv2.blur(base[1],(5,5))).mean(2);A=cv2.GaussianBlur(l(np.minimum(a[0],4)),(0,0),6*h/1080);C_=cv2.GaussianBlur(l(np.minimum(base[0],4)),(0,0),6*h/1080);m=(d>.17)|(np.abs(A-C_)>.30*C_+.02);m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)));m=cv2.dilate(m,np.ones((17,17)));TS=40
    out=[q.copy() for q in base];n=0
    for y in range(0,h,TS):
        x=0
        while x<w:
            if not m[y:y+TS,x:x+TS].any():x+=TS;continue
            x1=x
            while x1<w and m[y:y+TS,x1:x1+TS].any():x1+=TS
            c_=(x,y,min(x1,w),min(y+TS,h));r_=shot(c,SPP,7,c_);n+=(c_[2]-x)*(c_[3]-y)
            for o,q in zip(out,r_):o[c_[1]:c_[3],c_[0]:c_[2]]=q
            x=x1
    ys,xs=np.where(m);y0,y1,x0,x1=max(0,ys.min()-24),min(h,ys.max()+24),max(0,xs.min()-24),min(w,xs.max()+24);S_=(slice(y0,y1),slice(x0,x1));q=clean([np.ascontiguousarray(o[S_]) for o in out],.6,5);k=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))).astype(np.float32),(0,0),4)[S_][...,None];X=B.copy();X[S_]=X[S_]*(1-k)+q*k;return X,n/(h*w)
def loadb(c):
    F=sorted(__import__('glob').glob(f'{HERE}/raw_B{c}_*.npz'));S=None
    for f in F:d=np.load(f);a=[d[f'arr_{i}'].astype(np.float32) for i in range(5)];S=a if S is None else [p+q for p,q in zip(S,a)]
    a=[np.ascontiguousarray(q/len(F)) for q in S];a[4]=a[4]/len(F);return a
if MODE=='base':
    c=sys.argv[2];scene_(c);a=shot(c,SPP,SEED);np.savez(f'{HERE}/raw_B{c}_{SEED}.npz',*[q.astype(np.float32 if i==0 else np.float16) for i,q in enumerate(a)])
else:
    f0,f1,st_=map(int,sys.argv[2:5]);cur=None;os.makedirs(f'{HERE}/zhen',exist_ok=True);import builtins
    for f in range(f0,f1,st_):
        c=[k for k,v in SH.items() if v[0]<=f<v[1]][0]
        if c!=cur:
            if cur is not None:os.execv(sys.executable,[sys.executable,*sys.argv[:2],str(f),*sys.argv[3:]])
            scene_(c);cur=c;base=loadb(c);B=clean(base,.32,5)
        t0=time.time();_p=builtins.print;xian.print=None
        x,r_=frame(c,f,base,B);im=crisp(film(x,SH[c][-1]*1.02,bloom=.03,sat=1.06));cv2.imwrite(f'{HERE}/zhen/{f:04d}.jpg',im[...,::-1],[1,97]);print('帧',f,'重画%.0f%%'%(r_*100),'%.0f秒'%(time.time()-t0),flush=True)
