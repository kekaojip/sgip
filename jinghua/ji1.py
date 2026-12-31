# 《涨潮纪元》第1集成片。python3 ji1.py f 起 止 步 宽 高 采样 ｜ ji1.py part 第几份 共几份 宽 高 采样 ｜ ji1.py at 帧,帧 宽 高 采样
import os,sys,json,time
os.environ['DY']='1';_V=sys.argv[:];sys.argv=['x']
from ku_base import *
import ku_base as KB,ku_jie as KJ,ku_ta as KT,cheng3 as CG
import inspect
sys.argv=_V
FPS=24;SH=json.load(open(HERE+'/shots.json'));ST={};rn=lambda f:f'{f:03d}'
ss=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
props=lambda f:json.loads(str(np.load(f'{HERE}/dong/f{f:03d}.npz')['props'])) or {}
def bake(fn):t=Scn(near=0);fn(t);return {k:join(v) for k,v in t.buf.items()}
def emit(s,bk,M):
    for a,m in bk.items():s.buf.setdefault(a,[]).append(m.tf(M))
def up(m,f):return m if m.n[:,1].mean()>0 else f()
def srf(a,y,b):V=np.stack([a,y,b],-1);m=sheet(V);return m if m.n[:,1].mean()>0 else sheet(V,flip=True)
BL=pian.BL
def blob(s,P,sz,mt='沫'):
    n=len(P)
    if n:s.add(mt,Mesh((BL.v[None]*np.asarray(sz)[:,None,None]+P[:,None]).reshape(-1,3),np.repeat(BL.n[None],n,0).reshape(-1,3),np.zeros((n*len(BL.v),2)),(BL.t[None]+np.arange(n)[:,None,None]*len(BL.v)).reshape(-1,3)))
def rain(im,T,n=5200,ang=.16,a=.30,seed=1):
    """会落的雨：每一滴自己掉，掉出画面从上面再来"""
    H,W=im.shape[:2];q=Q(seed);k=H/1080;o=im.astype(np.float32)
    for lay,(m,l,w,al,v) in enumerate(((n,30,1,a*.55,1500),(n//3,66,1,a*.8,2600),(n//14,150,2,a,4200))):
        g=np.zeros((H,W),np.uint8);x0=q.uniform(-60,W+240*k,m);y0=q.uniform(0,H+200*k,m);j=q.uniform(.7,1.4,m);d=(y0+v*k*j*T);c=np.floor(d/(H+200*k));y=d-c*(H+200*k)-160*k;x=(x0+c*137.7*k)%(W+240*k)-(y+160*k)*ang
        for X_,Y_,J in zip(x,y,j):cv2.line(g,(int(X_),int(Y_)),(int(X_-l*J*k*ang),int(Y_+l*J*k)),255,max(1,int(w*k+.5)),cv2.LINE_AA)
        g=cv2.GaussianBlur(g,(0,0),.6+.5*lay)[...,None]/255.;o=o*(1-g*al)+np.array([205,212,222])*g*al
    return np.clip(o,0,255).astype(np.uint8)
def lit(gob=0.):L.gob(C.c_float(gob),fp(f32([0,1,0])))
# =============== 高架、泵房
def s_gao():pian.sceneA()
def d_gao(f,u,n):pian.STATE['s']='A';pian.dynA(f)
def c_gao(u,n,D):k=u/D;return (0,0,(-.1-.5*k,.8,-5.2+2.2*k),42.5-2.5*k,.425,-.36+.03*k,30.5,.12,1.42)
def s_beng():
    mat('水迹',c='#2a2622',ro=.08);pian.room(Scn(near=0));L.grime(C.c_float(1.));sky((.09,.11,.14),(.20,.27,.38),0.);lit()
def d_beng(f,u,n):pian.dynB(f,props(f)['pt'])
def c_beng(u,n,D):
    k=ss(0,1,u/D)
    if n=='beng1':j=.05*np.exp(-u*2.2)*np.sin(u*60);return (0,0,(-2.0+j,1.45+j,-.45),18.6-1.6*k,.50,.20,27.5,.045,1.75)
    if n=='beng2':return (0,0,(-3.9-.5*k,1.45,-.2),17.2-2.2*k,.46,.24,27.5,.04,1.75)
    j=.05*(u>1.6)*np.exp(-max(0,u-1.6)*2.4)*np.sin(u*60);return (0,0,(-.6-.7*k+j,1.30+j,-.35+.2*k),23.-2.6*k,.60,.12,27.5,.05,1.75)
# =============== 手机
def s_yin(back=0):
    src=inspect.getsource(zc.ui).replace("if i<17 else '#b9c0c6'","if i<0 else '#b9c0c6'");exec(src,zc.__dict__);zc.sceneP('back' if back else 'voice');lit()
def d_yin(f,u,n):
    if ST['key']=='yinB':return
    w=.0800-.004;hs=w*2200/1080;g=Scn(T(0,.62,0)@R('x',-1.02),1);r=np.random.default_rng(4);p=np.clip((u-.35)/2.6,0,1)*25 if n=='yin' else 25
    for i in range(25):
        h=14+62*abs(np.sin(i*.9)*np.sin(i*.37+.6))+r.random()*14
        if i<p:g.add('绿条',quad(((415+i*17-5)/1080*w-w/2,hs/2-(575+h)/2200*hs,.0014),(10/1080*w,0,0),(0,2*h/2200*hs,0)))
    g.flush()
def c_yin(u,n,D):k=ss(0,1,(u if n=='yin' else u+61/24)/(111/24));return (0,0,(.014-.006*k,.634+.008*k,.018),.50-.09*k,1.02,.08-.03*k,22.6,.0062,1.25)
# =============== 城市
def s_cheng(mode):
    CG.MODE=mode;CG.scene_ban();ST['fl']=[{k:join(v) for k,v in t.buf.items()} for t in CG.FL];dk=mode[:2]=='26';f=.38 if dk else .8
    sky((.30*f,.31*f,.33*f),(.52*f,.62*f,.76*f),0.);D=nz([-.55,.62,.42]);cc=D*2200;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(cc,u*34,-v*34 if np.cross(u,v)@D>0 else v*34,(1.,.76,.52) if not dk else (.6,.72,1.),10500. if not dk else 1500.);lit();L.murk(C.c_float(.05),fp(f32([.050,.105,.105] if not dk else [.012,.026,.030])));L.grime(C.c_float(.5))
    q=Q(5);X0,X1,Z0,Z1=CG.X0,CG.X1,CG.Z0,CG.Z1;n=2600000;pz=Z1-(Z1-Z0)*q.random(n)**1.5;px=q.uniform(-1,1,n)*np.minimum(X1,150+.62*(Z1+90-pz));md=np.full(n,99.,np.float32)
    for x,z,w,d,ry in CG.BLD:
        k=(np.abs(px-x)<w/2+14)&(np.abs(pz-z)<d/2+14);v=np.hypot(np.maximum(np.abs(px[k]-x)-w/2,0),np.maximum(np.abs(pz[k]-z)-d/2,0));md[k]=np.minimum(md[k],np.where(v==0,99,v))
    hh=CG.hill(px,pz)-(400 if dk else 0);ST['w']=(px,pz,md,hh,q.random(n),.08+.23*q.random(n)**2.5,q.random(n)*6.28);ST['g']=np.meshgrid(np.linspace(X0,X1,1050),np.linspace(Z0,Z1,900),indexing='ij')
def lev(n,u):return -4.5+4.5*ss(.2,2.9,u) if n=='cheng' else -8.5+12.*ss(0,3.3,u) if n=='lou' else 0.
def d_cheng(f,u,n):
    T_=f/FPS;lv=lev(n,u);wv=lambda x,z:CG.wv(x,z,T_*1.15);a,b=ST['g'];s=Scn(near=0);s.add('海面',srf(a,wv(a,b)+lv,b));X0,X1,Z0,Z1=CG.X0,CG.X1,CG.Z0,CG.Z1
    for x0,z0,w_,d_ in((-3500,Z0,7000,3200),(-3500,Z1,3500+X0,Z1-Z0),(X1,Z1,3500-X1,Z1-Z0)):s.add('远海',quad((x0,-.5+lv,z0),(w_,0,0),(0,0,-d_)))
    for i,bk in enumerate(ST['fl']):emit(s,bk,T(.4*np.sin(T_*.5+i),lv+.45*np.sin(T_*1.5+i*1.1),.4*np.cos(T_*.4+i)))
    px,pz,md,hh,rd,sz,an=ST['w'];yy=wv(px,pz);sn=lambda x,z,f_,sd:np.sin(x*f_+sd+1.7*np.sin(z*f_*.7+sd*2))*np.sin(z*f_*1.1-sd+1.5*np.sin(x*f_*.6+sd));qx,qz=px+1.6*T_,pz-1.1*T_;web=1-np.abs(sn(qx,qz,.30,1)+.6*sn(qx,qz,.7,2)+.35*sn(qx,qz,1.6,3));cr=np.clip((yy-2.1)/1.5,0,1);dd=np.minimum(md,np.where((px<CG.HX-20)&(hh<yy+lv),np.abs(hh-yy-lv)*1.3,99));pr=cr**1.3*(.05+.95*np.clip((web-.68)*12,0,1))*.9+np.exp(-dd/.7)*.8+np.exp(-dd/4.)*.5*(web>.82)+.55*np.clip((web-.965)*60,0,1);k=(rd<pr*.68)&(hh<yy+lv)
    x,z,y=px[k],pz[k],yy[k]+lv+.08;e=.3;gx=(wv(x+e,z)-yy[k])/e;gz=(wv(x,z+e)-yy[k])/e;q_=sz[k]*1.32;ca,sa=np.cos(an[k])*q_,np.sin(an[k])*q_
    V=np.stack([np.stack([x+i*ca-j*sa,y+gx*(i*ca-j*sa)+gz*(i*sa+j*ca),z+i*sa+j*ca],-1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],1);m=len(x);s.add('白沫',Mesh(V.reshape(-1,3),np.tile([[0,1,0.]],(4*m,1)),np.zeros((4*m,2)),(np.arange(m)[:,None]*4+np.array([0,2,1,0,3,2])).reshape(-1,3)));s.flush()
def c_cheng(u,n,D):
    k=ss(-.15,1.15,u/D)
    if n=='cheng':return (0,0,(6.,26.,-30.),445.-45*k,.235+.01*k,.10+.05*k,33.,1.5,1.5)
    if n=='lou':return (0,0,(-24.+4*k,3.+4*k,26.),162.-16*k,.32,-.34+.07*k,33.,.7,1.75)
    return (0,0,(12.,42.+4*k,-16.),285.+135*k,.12+.05*k,.16-.08*k,33.,1.2,2.4)
# =============== 西山
import ku_xishan as XS
def low_cars():pian.CC.clear();zc.CC.clear();pian.BN=(100,64)
def s_shan(kind):
    low_cars();sl=kind=='ta';wet=kind in('yu','ta');s=Scn(near=0);q=Q(8);RP,RH,RD,KD=XS.RP,XS.RH,XS.RD,XS.KD
    a,b=np.meshgrid(np.linspace(-125,125,900),np.linspace(-120,70,640),indexing='ij');rw=XS.raw(a,b);d,i=KD.query(np.stack([a.ravel(),b.ravel()],-1));d=d.reshape(a.shape);rh=RH[i].reshape(a.shape);k=np.clip((9.5-d)/5.,0,1);k=k*k*(3-2*k);y0=rw*(1-k)+rh*k;m0=srf(a,y0,b);X,Z=a.ravel(),b.ravel();stp=m0.n[:,1];dr=d.ravel()
    g=np.clip((stp-.52)/.22,0,1)*np.clip((dr-5)/3,0,1)*(.85+.25*np.sin(X*.31+2*np.sin(Z*.2)));nz_=(.78+.28*np.sin(X*1.3+3*np.sin(Z*.7))*np.sin(Z*1.7)+.12*np.sin(X*4.1)*np.sin(Z*3.7))[:,None];c=hexc('#94795a')*(1-g[:,None])+hexc('#64803a')*g[:,None]
    gu=np.clip(1-np.abs(np.sin(X*.33+1.6*np.sin(Z*.13)+.6*np.sin(Z*.31)))*5.,0,1)*np.clip((dr-4.5)/2,0,1)
    if wet:c=(c*(1-.8*gu[:,None])+hexc('#5a3a20')*.8*gu[:,None])*.72
    ST.update(a=a,b=b,y0=y0,rw=rw,col=c*nz_,gu=gu,kind=kind,ms=XS.slide(a,b))
    if not wet:m0.c=np.ones((len(m0.v),4));m0.c[:,:3]=c*nz_;s.add('山',m0)
    tg=nz(np.gradient(RP,axis=0));nr=np.stack([-tg[:,1],tg[:,0]],-1);sr=XS.slide(RP[:,0],RP[:,1]) if sl else np.zeros(len(RP));ST['road']=(tg,nr,sr)
    def strip(S_,w0,w1,u_,mt,col,ok,yy):
        pr=np.stack([np.stack([RP[:,0]+nr[:,0]*w,yy+u_,RP[:,1]+nr[:,1]*w],-1) for w in(w0,w1)],1);m=sheet(pr);m=m if m.n[:,1].mean()>0 else sheet(pr,flip=True);t=m.t.reshape(2,-1,3);m.t=t[:,ok[:t.shape[1]]].reshape(-1,3);S_.add(mt,m,col)
    ST['strip']=strip;kp=(sr[:-1]<=0)&(sr[1:]<=0);ST['kp']=kp;dash=np.arange(len(RP)-1)//6%2==0
    def road(S_,ok,yy):
        strip(S_,-4.3,4.3,.10,'沥青',(1.15,1.15,1.2) if not wet else (.7,.72,.78),ok,yy);strip(S_,-.08,.08,.13,'线',None,ok&dash,yy);strip(S_,-3.9,-3.75,.13,'线',None,ok,yy);strip(S_,3.75,3.9,.13,'线',None,ok,yy)
    ST['rf']=road;road(s,kp,RH);ST['post']=[];ST['rail']=[]
    for i in range(0,len(RP)-3,4):
        for e in(-1,1):
            p=RP[i]+nr[i]*e*4.5;fn=lambda S_,x=p[0],y=RH[i]+.4,z=p[1],i=i:S_.b('水泥',.28,.75,.28,x,y,z,c=(1.5,1.45,1.4) if i%8 else (1.5,.5,.4))
            if sr[i]<=0:fn(s)
            else:ST['post'].append((p[0],p[1],bake(fn)))
    for e in(-1,1):
        P=np.stack([RP[:,0]+nr[:,0]*4.5*e,RH+.62,RP[:,1]+nr[:,1]*4.5*e],-1)
        for j in range(0,len(P)-9,8):
            if (sr[j:j+9]<=0).all():s.t('铁',P[j:j+9],.10,c='#d8dcde',seg=6)
            else:ST['rail'].append((P[j+4,0],P[j+4,2],bake(lambda S_:S_.t('铁',P[j:j+9],.10,c='#d8dcde',seg=6))))
    ST['cars']=[];n=0
    for e in(-1.85,1.85):
        di=6.+(e>0)*2
        while di<RD[-1]-6:
            k_=[0,2,2,1,0][q.integers(5)];ST['cars'].append((e,di,bake(lambda t:che(t,0,0,0,zc.CJ[n%11],k_,load=(q.integers(2,6) if q.random()<.4 else 0),seed=n)),q.uniform(4,26),q.normal(0,4),q.normal(size=3),q.random(),n));di+=q.uniform(5.9,7.4);n+=1
    N0=2100;x,z=q.uniform(-122,122,N0),q.uniform(-100,60,N0);d,_=KD.query(np.stack([x,z],-1));ok=(d>7)&~((np.abs(x-4)<40)&(z<-58));sv=XS.slide(x,z);ST['tree']=[]
    for X_,Z_,v in zip(x[ok],z[ok],sv[ok]):
        h=q.uniform(3.2,6.4);nl=110;P=nz(q.normal(size=(nl,3)))*[h*.27,h*.33,h*.27]*(.55+.5*q.random((nl,1)))+[0,h*.66,0];ry=q.random()*6
        def tr(t):t.c('木',.16,h*.5,0,h*.25,0,c='#5a4634',seg=6);guang.leaves(t,P,.42,q,(1.25,1.5,.55) if not wet else (.75,.95,.40))
        y=float(XS.ht(np.array(X_),np.array(Z_),0))
        if v>.03 and sl:ST['tree'].append((X_,y,Z_,v,bake(tr),q.random(),q.uniform(6,34),q.uniform(.7,1.5),ry))
        else:t=Scn(T(X_,y-.2,Z_)@R('y',ry),0);t.buf=s.buf;tr(t)
    for j in range(46):
        x_,z_=q.uniform(-32,42),q.uniform(-92,-63);y=float(XS.ht(np.array(x_),np.array(z_),0));g=s.at(x_,y,z_,0,q.random()*6);w=q.uniform(1.5,2.2);cc=['#e8622a','#3a7ab8','#e0c040','#d8d8d0','#4a9a6a','#c8402f'][j%6];V=np.array([[-w,0,w*1.2],[w,0,w*1.2],[0,w*1.25,w*1.2],[-w,0,-w*1.2],[w,0,-w*1.2],[0,w*1.25,-w*1.2]]);f_=np.array([V[t] for t in([0,1,2],[4,3,5],[0,2,5],[0,5,3],[1,4,5],[1,5,2])]);n_=nz(np.cross(f_[:,1]-f_[:,0],f_[:,2]-f_[:,0]));g.add('布',Mesh(f_.reshape(-1,3),np.repeat(n_,3,0),np.zeros((18,2)),np.arange(18).reshape(-1,3)),cc)
    ST['rock']=[]
    for j in range(520):
        x_,z_=q.uniform(-45,40),q.uniform(-54,40);k_=q.random()**3*2.8+.25
        if XS.slide(x_,z_)>.25:ST['rock'].append((x_,z_,k_,bake(lambda t:t.add('土',soft(k_,k_*.7,k_*.9,1.2,0,j%30,.14 if k_>.8 else .08),(1.4,1.25,1.1))),q.uniform(5,40),q.normal(0,3),q.random()))
    s.add('沥青',quad((-400,-1.6,320),(800,0,0),(0,0,-600),1,(800,600)),(.7,.72,.7));s.flush()
    if kind=='qing':light([-.55,.62,.55],(1.,.72,.44),13800.,(.42,.42,.40),(.70,.82,1.),900,15.5,.0)
    elif kind=='yun':light([-.75,.34,.45],(1.,.52,.26),9000.,(.22,.22,.24),(.26,.30,.38),900,15.5,.62)
    else:light([-.3,.8,.5],(.75,.85,1.),2300.,(.20,.22,.25),(.42,.48,.56),900,15.5,0.)
F0,F1=-60.,64.
def d_shan(f,u,n):
    s=Scn(near=0);RP,RH,RD=XS.RP,XS.RH,XS.RD;tg,nr,sr=ST['road'];a,b=ST['a'],ST['b'];T_=f/FPS;wet=ST['kind'] in('yu','ta');sl=ST['kind']=='ta'
    tau=(u-.25 if n=='ta2' else u+1.15) if sl else -1.;V_=46.;zf=F0+V_*max(0,tau) if tau>0 else F0-30 # 泥石流的前沿
    lp=lambda z:np.clip((zf-z)/15.,0,1);ht=lambda z:np.maximum(tau-(np.asarray(z)-F0)/V_,0) # 到这儿多久了
    def gy(x,z): # 任意一点此刻的地面
        y=XS.ht(np.asarray(x,float),np.asarray(z,float),0)
        if not sl:return y
        m=XS.slide(x,z);m=m*m*(3-2*m)*lp(z);return y*(1-m)+mud(np.asarray(x),np.asarray(z),XS.raw(np.asarray(x),np.asarray(z)))*m
    fl=34*max(0,tau)**.8 if tau>0 else 0
    def mud(x,z,rw):
        uu=np.clip((z+58)/100,0,1);zz=z-fl;return np.maximum(rw-7.5*np.sin(np.clip(uu*2.1,0,1)*PI)+8.5*np.clip((uu-.42)*2.2,0,1)+4.2*np.exp(-((z-zf+7)/6.)**2)+1.3*np.sin(x*.8+zz*.5)*np.sin(zz*.9-x*.3)+.9*np.sin(x*1.7-zz*1.3),-1.)
    if wet:
        y=ST['y0'].copy();c=ST['col'].copy();X,Z=a.ravel(),b.ravel();fw=np.clip(np.sin((Z-13*T_)*1.1+3*np.sin(X*.9))*np.sin((Z-13*T_)*.37+X)*2,0,1)*ST['gu'];c=c*(1-.55*fw[:,None])+np.array([.30,.25,.20])*.55*fw[:,None]
        if sl:
            m=ST['ms'];m=m*m*(3-2*m)*lp(b);y=y*(1-m)+mud(a,b,ST['rw'])*m;k=np.clip(m.ravel()*1.6,0,1)[:,None];zz=Z-fl;c=c*(1-k)+hexc('#7a5230')*(.62+.5*np.clip(np.sin(X*.9+zz*.35),0,1)+.25*np.sin(X*3.1+zz*1.3)*np.sin(zz*2.3))[:,None]*k
        me=srf(a,y,b);me.c=np.ones((len(me.v),4));me.c[:,:3]=np.clip(c,.01,2);s.add('山',me)
    hit=lambda x,z:float(XS.slide(np.array(x),np.array(z))*lp(z))
    if sl:
        ok=~ST['kp']&(np.maximum(sr[:-1],sr[1:])*lp(RP[:-1,1])<.12);ST['rf'](s,ok,RH)
        for L_ in(ST['post'],ST['rail']):
            for x,z,bk in L_:
                if hit(x,z)<.12:emit(s,bk,np.eye(4))
    creep=(1.6*np.clip(np.sin(T_*1.1),0,1)) if ST['kind']=='yun' else 0
    for e,di,bk,U,ux,rr,rd,j in ST['cars']:
        d0=di+(0 if wet else .55*(T_%30)*(.6+.4*np.sin(j*.7))*.35)
        if d0>RD[-1]-4:continue
        i=min(np.searchsorted(RD,d0),len(RP)-7);x,z=RP[i]+nr[i]*e;pit=np.arctan2(RH[min(i+6,len(RH)-1)]-RH[max(0,i-6)],RD[min(i+6,len(RD)-1)]-RD[max(0,i-6)]);yaw=np.arctan2(tg[i][0],tg[i][1])-PI/2;M=T(x,RH[i]+.12,z)@R('y',yaw)@R('z',pit)
        if sl and XS.slide(np.array(x),np.array(z))>.14:
            tt=float(ht(z));k=1-np.exp(-1.25*max(0,tt-.05))
            if k>0:
                zz=z+U*k;xx=x+ux*k;sink=-3.6*k if rd<.36 else .25*rr[0]*k;hop=1.3*np.sin(min(1,tt*1.5)*PI);M=T(xx,float(gy(xx,zz))+.35*k+sink+hop,zz)@R('y',yaw+rr[1]*1.6*k)@R('z',pit+rr[2]*1.0*k)@R('x',(rr[0]*.9+(PI if rd>.86 else 0))*k)
        emit(s,bk,M)
    if sl:
        for x,y,z,v,bk,rd,U,an,ry in ST['tree']:
            tt=float(ht(z)) if v>.2 else 0;k=1-np.exp(-1.2*max(0,tt-.05))
            if k>0:zz=z+U*k;emit(s,bk,T(x,float(gy(x,zz))-.2-(5.*k if rd<.5 else .4*k),zz)@R('x',an*k)@R('y',ry))
            else:emit(s,bk,T(x,y-.2,z)@R('y',ry))
        for x,z,k_,bk,U,ux,rd in ST['rock']:
            tt=float(ht(z))
            if tt<=0:continue
            k=1-np.exp(-1.1*tt);zz=z+U*k;xx=x+ux*k;emit(s,bk,T(xx,float(gy(xx,zz))+k_*.15+.8*rd*np.sin(min(1,tt*1.6)*PI),zz)@R('x',(U*k)/max(.4,k_*.5)+rd*6)@R('y',rd*9))
        if tau>0: # 前沿溅起来的泥点和水雾
            q=Q(33);N_=26000;life=.75;ph=q.random(N_)*life;age=(tau+ph)%life;cy=np.floor((tau+ph)/life);zb=F0+V_*np.maximum(tau-age,0)-2;x=-6+.18*(zb+20)+q.uniform(-1,1,N_)*(19+.2*(zb+60));x=x+((cy*3.7)%2-1);vy=q.uniform(1,8.5,N_)*q.random(N_);vz=q.uniform(4,20,N_);z=zb+vz*age;y0=gy(x,zb);y=y0+2.+vy*age-4.9*age**2;ok=(tau-age>0)&(zb<58)&(XS.slide(x,zb)>.2)&(y>gy(x,z)-.2);blob(s,np.stack([x,y,z],-1)[ok],(.05+.26*q.random(N_)**3)[ok],'泥沫')
    s.flush()
def c_shan(u,n,D):
    k=u/D
    if n=='pan':return (0,0,(-6+8*k,24+4*k,-10-6*k),138.-8*k,.36,.13-.05*k,31.,.42,1.45)
    if n=='si':return (0,0,(2,28,-16),130.+8*ss(0,1,k),.36,.08+.03*k,31.,.42,1.45)
    if n=='yu':return (0,0,(8-3*k,30-3*k,-20+3*k),120.-14*k,.34,.34-.05*k,31.,.36,1.9)
    j=.35*np.sin(u*47)*np.sin(u*31)*(.4 if n=='ta1' else ss(.2,.8,u)*.7)
    if n=='ta1':return (0,0,(-6+j,21+j*.6,-2+8*k),108.-12*k,.42,-.22+.05*k,31.,.34,1.75)
    return (0,0,(-4+j,27-3*k+j*.6,-12+5*k),146.-14*k,.38,.03-.04*k,31.,.40,1.8)
def p_shan(im,u,n,f):
    h,w=im.shape[:2]
    if n=='si':
        yy=np.linspace(0,1,h)[:,None]
        if 'cloud' not in ST:ST['cloud']=tie.fbm(h,int(w*1.3),int(h*.6),5,5)
        o_=int(u*w*.03);fb=ST['cloud'][:,o_:o_+w];k=np.clip((-.35+1.05*ss(1.7,3.9,u)+.55*(fb-.5)-yy)*4.0,0,1)[...,None];im=(im.astype(np.float32)*(1-k)+(im.astype(np.float32)*np.array([.30,.37,.50])+np.array([10,13,20]))*k).astype(np.uint8);o=im.copy();a=np.linspace(-.35,2*PI+.25,140);r_=1+.018*np.sin(a*3)+.0003*np.arange(140);P=np.stack([w*(.5+.37*r_*np.cos(a)),h*(.50+.41*r_*np.sin(a))],-1).astype(np.int32);m=int(139*ss(.25,1.15,u))
        for i in range(m):cv2.line(o,tuple(map(int,P[i])),tuple(map(int,P[i+1])),(214,24,18),max(2,int(h*(.013+.005*np.sin(i*.06)))),cv2.LINE_AA)
        return cv2.addWeighted(im,.10,o,.90,0)
    if n in('yu','ta1','ta2'):return rain(grade(im,(.94,.98,1.04),1.03,.95),f/FPS,6500)
    return im
# =============== 街口、海滨、港口
def s_shi():KJ.chaoshi()
def s_zhuang():KJ.zhuangche()
def d_ren(f,u,n):RN.KEEP=RN.KEEP;ren(rn(f),near=0)
def d_zhuang(f,u,n):
    P_=props(f);s=Scn(near=0);b=KJ.base(s);x=P_['drum'];g=b.at(x,.29,-3.1,PI/2,0,0).at(0,0,0,0,x/.29,0);bk=ST.setdefault('dr',bake(lambda t:drum(t,0,-.44,0,'#2458a0')));emit(s,bk,g.M)
    x=P_['reel'];g=b.at(x,.44,-4.9,0,0,-x/.42);[g.c('木',.42,.04,0,0,e*.2,rx=PI/2,c='#c79a62',seg=36) for e in(-1,1)];[g.c('铁',.27,.05,0,0,-.18+.08*i,rx=PI/2,c='#8f9498',seg=36) for i in range(5)];[g.b('旧铁',.5,.05,.02,0,0,e*.225,c='#4a4644') for e in(-1,1)]
    x=P_['box'];carton(s,x+.46,Yg+.86,-.7,PI/2);s.flush();ren(rn(f),near=0)
def c_jie(u,n,D):
    k=u/D
    if n=='shi':return (0,0,(-.2,Yg+1.1,-3.6-.8*k),27.5-2.5*k,.56,.12-.04*k,30.5,.10,1.5)
    return (0,0,(-.3+.8*k,Yg+1.6,-2.0),22.-1.4*k,.49,-.18+.05*k,30.5,.10,1.5)
def s_hai():KJ.haibin()
def sea_t(s,z1,lv,x,T_,amp=1.,mt='海面'):
    for a0,a1,n,nx in((z1-42,z1,420,620),(-900,z1-42,300,420)):
        X=x if n==420 else 700;a,b=np.meshgrid(np.linspace(-X,X,nx),a1-(a1-a0)*np.linspace(0,1,n)**(1. if n==420 else 1.8),indexing='ij');d=np.clip((z1-b)/14,0,1);y=lv+amp*(.05+.30*d)*(np.sin(a*.35+b*.9-T_*1.9+1.2*np.sin(a*.17))+.6*np.sin(a*-.8+b*1.7-T_*2.6+1.)+.35*np.sin(a*2.1+b*2.6-T_*3.3))*.5+amp*.02*np.sin(a*5.1+b*4.3-T_*5+2*np.sin(a*1.7));s.add(mt,srf(a,y,b))
def d_hai(f,u,n):
    T_=f/FPS;s=Scn(near=0);q=Q(4);lv=Yg+.015+.30*ss(.1,3.3,u);sea_t(s,-6.3,Yg-.16+.20*ss(0,3,u),60,T_);a,b=np.meshgrid(np.linspace(-30,30,760),np.linspace(-6.4,16,340),indexing='ij');s.add('水面',srf(a,lv+(.4+.6*ss(.8,2,u))*(.030*np.sin(b*2.1-T_*3.2+a*.5+1.5*np.sin(a*.6))+.018*np.sin(a*3.1-b*2.7+T_*2.8)+.009*np.sin(a*8+b*7-T_*5)),b))
    for i in range(6): # 一道道往里涌的浪花
        zc_=-7.5+((i*3.6+T_*2.3)%21.6);fd=np.clip((zc_+7.5)/1.5,0,1)*np.clip((14-zc_)/4,0,1);r=Q(40+i);N_=int(15000*fd);x=r.uniform(-28,28,N_);x=x[np.sin(x*1.9+2*np.sin(x*.7+i))+.6*np.sin(x*4.3+i)>-.2-.05*i];w=.7*np.sin(x*.45+i*2)+.35*np.sin(x*1.3+i);blob(s,np.stack([x,lv+.03+.02*r.random(len(x)),zc_+w-np.abs(r.normal(0,.26,len(x)))],-1),.008+.022*r.random(len(x))**2)
    for i in range(34):
        x,z=q.uniform(-15,15),q.uniform(-3,7.5);an,ry,rz=q.normal(0,.5),q.random()*6,q.normal(0,.4)
        if min(np.hypot(x-a_,z-b_) for a_,b_ in((-9,1.2),(-3,2.2),(4,1.4),(10,2.4)))<1.5:continue
        k=ss(.9+.02*i,1.7+.02*i,u);fl_=lv+.03*np.sin(T_*3+i);dz=.55*max(0,u-1.2)*k;g=s.at(x+.1*np.sin(T_+i)*k,max(Yg+.0,(fl_-.02)*k+Yg*(1-k)),z+dz,(an if i%3 else PI/2)*k,ry+.3*k*np.sin(T_*.7+i),rz*k);c=['#d8302a','#2f68b8','#e8b82a'][i%3];g.b('塑',.32,.03,.32,0,.40,0,c=c,bv=.012);[g.t('塑',[(a_*.17,0,b_*.17),(a_*.13,.40,b_*.13)],.018,c=c) for a_ in(-1,1) for b_ in(-1,1)]
    s.flush();ren(rn(f),near=0)
def c_hai(u,n,D):k=ss(0,1,u/D);return (0,0,(0,Yg+.9,-1.9+.8*k),32.5-3.*k,.45+.03*k,.10-.05*k,30.5,.10,2.6)
def s_gang():KJ.gangkou()
def d_gang(f,u,n):
    T_=f/FPS;s=Scn(near=0);k=ss(.35,2.4,u);jo=.03*np.sin(u*50)*np.sin(u*33)*ss(.2,.5,u)*(1-ss(2,2.7,u));M=T(.10+1.0*k,Yg-1.15*k+jo,0)@R('z',-.075*k)@R('x',.02*k);emit(s,KJ.STATE['B'],M);q=Q(91);lw=Yg-1.75+.50*k
    a,b=np.meshgrid(np.linspace(-.6,60,560),np.linspace(-33,20,420),indexing='ij');s.add('海面',srf(a,lw+.10*np.sin(a*.9+b*.6-T_*2.4+1.3*np.sin(b*.5))+.06*np.sin(a*-1.7+b*2.1+T_*2.7)+.03*np.sin(a*4+b*3.6-T_*4),b));sea_t(s,-32.5,lw+.05,200,T_,2.)
    zz,cx=KJ.STATE['cx'];n_=60000;z=q.uniform(-32,14,n_);x=np.interp(z,zz,cx)+.15+.75*k+np.abs(q.normal(0,.35,n_))*(.3+.7*k)+.06*np.sin(T_*4+z*2);rd=q.random(n_);o=rd<k;blob(s,np.stack([x,lw+.05+.09*q.random(n_),z],-1)[o],(.015+.05*q.random(n_)**2)[o])
    x=q.uniform(2,30,90000);z=q.uniform(-30,13,90000);xs=x-T_*.8;g_=np.abs(np.sin(xs*.7+z*.5+1.6*np.sin(z*.6)+np.sin(xs*.4)))<.05;yB=(M@np.stack([x-M[0,3],0*x,z,1+0*x]))[1];o=g_&(yB<lw+.1);blob(s,np.stack([x[o],lw+.10+.05*q.random(o.sum()),z[o]],-1),.02+.04*q.random(o.sum()))
    if u>.3: # 裂缝里喷起来的土
        N_=9000;lf=.8;ph=q.random(N_)*lf;tt=u-.3;age=(tt+ph)%lf;ok=(tt-age>0)&(tt-age<2.0);z=q.uniform(-26,12,N_);x=np.interp(z,zz,cx)+q.normal(0,.12,N_)+q.normal(0,1.1,N_)*age;y=Yg+q.uniform(.5,5.2,N_)*q.random(N_)*age-4.9*age**2;ok&=y>Yg-.6;blob(s,np.stack([x,y,z],-1)[ok],(.012+.07*q.random(N_)**3)[ok],'泥沫')
    s.flush();ren(rn(f),near=0)
def c_gang(u,n,D):k=u/D;j=.10*np.sin(u*53)*np.sin(u*29)*ss(.2,.5,u)*(1-ss(1.6,2.6,u));return (0,0,(.4+.5*k+j,Yg+.2+j,-4.2),42.-3.*k,.60,.16-.05*k,30.5,.10,1.35)
# =============== 大厦、楼梯口、机房
def tamats():mat('手机壳_',c='#15171b',ro=.4);mat('屏亮',c='#ffffff',e=(3.,3.4,4.));mat('远海_',c='#2a4a50',ro=.28,f0=.06,fl=16)
def s_ti():tamats();KT.poumian(0)
def s_deng():tamats();KT.poumian(1)
def tubes(s,f,hot,k):
    y=f*4.
    for x_ in((-9.,-3.5) if not hot else (-9.5,-5.5,-1.2)):
        if k>.02:s.b('绿光' if hot else '管灯',1.6,.05,.16,x_,y+3.48,-2.6);rect_light((x_,y+3.40,-2.6),(.8,0,0),(0,0,.10),(1.,.86,.66) if not hot else (.62,1.,.80),(62. if not hot else 105.)*k)
        else:s.b('塑',1.6,.05,.16,x_,y+3.48,-2.6,c='#8a9094')
def d_ti(f,u,n):
    ly=props(f)['ly'];s=Scn(near=0);emit(s,KT.STATE['L'],T(7.15,ly,-2.4));[tubes(s,j,j==2,1.) for j in range(-5,5)];s.flush();sph_light((7.15,ly+2.9,-1.),.06,(1.,.85,.6),260,0);ren(rn(f),near=0)
def c_ti(u,n,D):k=ss(.05,1.0,u/D);return (0,0,(-.6-.6*k,-7.+11.5*k,-2.),43.+9*k,.14+.03*k,.26-.05*k,30.5,.12,1.6)
def sparks(s,ax,t,n,seed,v=2.6,sz=.0045,lf=.5):
    q=Q(seed);ph=q.random(n)*lf;age=(t+ph)%lf;cy=np.floor((t+ph)/lf).astype(int);j=(np.arange(n)+cy*37)%n;D_=np.stack([q.normal(0,.7,n),q.normal(.25,.6,n),np.abs(q.normal(0,.7,n))],-1)[j]*v;g=np.array([0,-4.9,0]);p=lambda a:ax+D_*a[:,None]+g*a[:,None]**2;A,B_=p(age),p(np.maximum(0,age-.045));[s.t('火星',[x,y],sz*(1-a/lf*.6),seg=4) for x,y,a in zip(A,B_,age) if np.linalg.norm(x-y)>1e-4]
def d_deng(f,u,n):
    T_=f/FPS;s=Scn(near=0);emit(s,KT.STATE['L'],T(7.15,8.,-2.4));od=[4,3,1,0,-1,-2,-3,-4,-5]
    for j in range(-5,5):
        if j==2:tubes(s,j,True,1.)
        else:t0=.18+.085*od.index(j);tubes(s,j,False,1. if u<t0 else (.6 if .05<u-t0<.09 else 0.))
    q=Q(6);lv=-19.+12.7*ss(.1,2.5,u);a,b_=np.meshgrid(np.linspace(-90,90,760),np.linspace(-90,34,520),indexing='ij');wy=lambda a,b_:lv+.35*np.sin(a*.23+b_*.31-T_*1.7+1.2*np.sin(b_*.2))+.2*np.sin(a*-.6+b_*.8+T_*2.2)+.08*np.sin(a*1.7+b_*1.3-T_*3)+.04*np.sin(a*3.1-b_*2.7+T_*4);s.add('海面',srf(a,wy(a,b_),b_));s.add('断面',quad((-90,-34,34),(180,0,0),(0,0,-124)),(.3,.3,.3))
    N_=26000;x=q.uniform(-13,10.4,N_);z=np.abs(q.normal(0,.9,N_))+.15;xs=x+.8*T_;o=np.sin(xs*2.1+np.sin(xs*.8)*2)*np.sin(xs*.7+z*2)>-.15;blob(s,np.stack([x,wy(x,z)+.05+.08*q.random(N_),z],-1)[o],(.02+.055*q.random(N_)**2)[o],'白沫')
    w=ss(.9,1.2,u)
    if w>0:fk=.45+.55*abs(np.sin(f*2.7)*np.sin(f*1.3));sparks(s,np.array([3.6,8.9,.5]),u,110,9,3.6,.018,.6);sph_light((3.6,8.9,.5),.10,(.75,.88,1.),5200*fk*w,1)
    s.flush()
def c_deng(u,n,D):k=ss(0,1,u/D);return (0,0,(-1.2,2.2+2.8*k,-2.),53.-2*k,.16+.01*k,.24-.03*k,30.5,.12,3.0)
def s_han():tamats();KT.louti();lit()
def d_han(f,u,n):
    T_=f/FPS;s=Scn(near=0);ax=np.array([.62,.98-.09*u,.62]);q=Q(8);fk=.40+.60*abs(np.sin(f*2.3)*np.sin(f*1.1+.5));sparks(s,ax,u+1,240,3);lv=-2.35+1.25*ss(-.2,2.8,u);a,b=np.meshgrid(np.linspace(-2.6,14,420),np.linspace(0,9,240),indexing='ij');s.add('海面',srf(a,lv+.035*np.sin(a*3+b*2-T_*3)+.025*np.sin(a*-2+b*4.4+T_*3.4)+.012*np.sin(a*8+b*7-T_*6),b));xe=2.15+(-.1-lv)/.19*.30;N_=9000;x=xe+np.abs(q.normal(0,.35,N_));z=q.uniform(0,3.35,N_);blob(s,np.stack([x,lv+.03+.03*q.random(N_),z],-1),.006+.02*q.random(N_)**2)
    [carton(s,xe+x_+.1*np.sin(T_+z_),lv-.12+.03*np.sin(T_*2.4+z_),z_,a_+.2*np.sin(T_*.6)) for x_,z_,a_ in((.9,1.2,.4),(1.7,2.5,1.2))];s.flush();sph_light(tuple(ax+[0,.02,.03]),.035,(.72,.86,1.),900*fk+60,1);ren(rn(f),near=0)
def c_han(u,n,D):k=ss(0,1,u/D);return (0,0,(1.35-.35*k,.35+.1*k,1.3),14.8-1.6*k,.50,.34-.07*k,27.5,.04,2.0)
def chars():
    for c in '0123456789:天 ':
        im=Image.new('RGB',(260 if c!='天' else 420,360),'#120606');ImageDraw.Draw(im).text((im.width/2,172),c,'#ff3a28',font=F(265),anchor='mm');sign_('码'+c,im,im.width/360*1.10,ro=1.,e=(3.4,)*3)
def s_ji(st,nob=0):
    KT.NOB=nob;tamats();chars();KT.jifang(st)
    if st>1:ST['K']=1
def board(s,txt,on=1):
    g=s.at(-2.9,2.95,-3.545);w=[(420 if c=='天' else 105 if c in ': ' else 172)/360*1.10 for c in txt];x=-sum(w)/2;g.b('码 ',4.6,1.10,.004,0,0,-.012)
    for c,k in zip(txt,w):
        if c!=' ' and not(c==':' and not on):hw=(420 if c=='天' else 260)/360*1.10;g.at(x+k/2,0,.0004*(1+'0123456789:天'.index(c)*.2)).pic('码'+c,hw if c=='天' else k*.98,1.08,0,0,0,n=2) if c=='天' else tile(g,c,x+k/2,k)
        x+=k
def tile(g,c,x,k): # 只取字中间那一条，免得互相压住
    W_=260/360*1.10;m=quad((x-k/2,-.54,.001),(k,0,0),(0,1.08,0),1,(k/W_*W_,1.10),((W_-k)/2,0));g.add('码'+c,m)
def alarm(s,u,k):
    s.l('红灯',[(0,0),(.12,0),(.12,.14),(.07,.24),(0,.26)],3.2,3.65,-4.3,rx=PI/2,seg=24)
    b=.25+.75*max(0,np.sin(u*2*PI*1.05))**1.4;sph_light((3.2,3.3,-3.6),.08,(1.,.08,.04),2600*b*k,0);sph_light((-2.9,1.75,-2.7),.10,(1.,.12,.06),1500*k,0)
def d_ji(f,u,n):
    T_=f/FPS;s=Scn(near=0);P_=props(f)
    if n=='xiang':
        h=P_['h'];pu=P_['pu'];x,z=pu*.48,1.95+pu*.88;s.b('木',.86,.52,.64,x,.27+h,z,ry=.5,c='#b8905a',bv=.02);[s.b('木',.90,.07,.68,x,y+h,z,ry=.5,c='#8a6438') for y in(.10,.44)]
        if 1.1<u<1.9:q=Q(3);a=u-1.1;an=q.random(900)*6.28;r=.45+(.2+1.1*q.random(900))*a**.6;blob(s,np.stack([x+r*np.cos(an),.02+.25*q.random(900)*a,z+r*np.sin(an)*.8],-1),(.004+.010*q.random(900))*(1-a/.8),'沫')
        s.flush()
    elif n=='hao':
        d=RN.LOAD(rn(f));M=d['hand.m'][1];X_=M[:3,:3]/np.linalg.norm(M[:3,:3],axis=0);k=ss(.05,.6,u)*(1-ss(1.85,2.7,u));p=M[:3,3]+X_@np.array([0,-.06,.03]);A=np.eye(4);A[:3,:3]=X_;A[:3,3]=p;ya=.35
        if k>.5:A=T(M[0,3]+.02,M[1,3]+.05,M[2,3]+.05)@R('y',ya)@R('x',-.35)
        g=Scn(A,0);g.b('手机壳_',.085,.17,.012,0,.02,0,bv=.005);g.b('屏亮',.075,.155,.004,0,.02,.008);g.flush();s.flush()
    else:
        yu=n=='yun';sh=ss(0,4.4,u) if yu else 1.;s.add('窗外天',quad((-450-20*sh,-95+52*(1-sh),-420),(900,0,0),(0,240,0),1,(900,240)))
        if yu:
            board(s,'15 天');a=ss(3.7,3.85,u)
            if a>0:alarm(s,u-3.7,a)
            else:s.l('塑',[(0,0),(.12,0),(.12,.14),(.07,.24),(0,.26)],3.2,3.65,-4.3,rx=PI/2,seg=24,c='#7a1a14');sph_light((-2.9,1.75,-2.7),.10,(1.,.12,.06),260,0)
        else:
            alarm(s,u+1.4,1.)
            if u<.55:board(s,'15 天' if int(u*12)%2 or u<.3 else ' ')
            else:
                k=np.clip((u-.55)/2.0,0,1);sec=int(round(360*3600-(288*3600)*(k*k*(3-2*k))**.9)) if k<1 else 72*3600;t_=f'{sec//3600}:{sec//60%60:02d}:{sec%60:02d}';board(s,t_,1 if k<1 or int((u-2.55)*2)%2==0 else 0)
        s.flush()
    ren(rn(f),near=0)
def c_ji(u,n,D):
    k=ss(0,1,u/D)
    if n=='xiang':j=.04*np.exp(-max(0,u-1.1)*7)*np.sin(u*70)*(u>1.1);return (0,0,(-.1,.95+j,-.1+.3*k),18.2-2.6*k,.36,.13-.05*k,27.5,.045,1.6)
    if n=='hao':return (0,0,(.6+.4*k,1.30,.2),13.0-2.6*k,.26,.20-.05*k,27.5,.035,1.6)
    if n=='yun':return (0,0,(-.2+.1*k,1.45+.15*k,-1.6+.3*k),17.2-3.2*k,.19,.07-.06*k,27.5,.05,1.9)
    q=ss(2.4,6.5,u);return (0,0,(-.7-.45*q,1.62+.32*q,-.4-.5*q),13.8-2.9*q,.22-.03*q,-.06,27.5,.035,2.0)
# =============== 总表：镜头 → 场景钥匙、搭、动、机位、后期、雾
CI=dict(beng1='beng',beng2='beng',beng3='beng',gao1='gao',gao2='gao',ta1='ta',ta2='ta',yin='yin',che='yin',xiang='jiR',hao='jiS',yun='jiH',shu='jiH')
B_={'gao':s_gao,'beng':s_beng,'yin':s_yin,'yinB':lambda:s_yin(1),'cheng':lambda:s_cheng('02全城'),'lou':lambda:s_cheng('10楼淹没'),'dao':lambda:s_cheng('26孤岛'),'pan':lambda:s_shan('qing'),'si':lambda:s_shan('yun'),'yu':lambda:s_shan('yu'),'ta':lambda:s_shan('ta'),'shi':s_shi,'zhuang':s_zhuang,'hai':s_hai,'gang':s_gang,'ti':s_ti,'deng':s_deng,'han':s_han,'jiR':lambda:s_ji(0),'jiS':lambda:s_ji(0,1),'jiH':lambda:s_ji(2)}
D_={'gao':(d_gao,c_gao),'beng':(d_beng,c_beng),'yin':(d_yin,c_yin),'yinB':(d_yin,c_yin),'cheng':(d_cheng,c_cheng),'lou':(d_cheng,c_cheng),'dao':(d_cheng,c_cheng),'pan':(d_shan,c_shan),'si':(d_shan,c_shan),'yu':(d_shan,c_shan),'ta':(d_shan,c_shan),'shi':(d_ren,c_jie),'zhuang':(d_zhuang,c_jie),'hai':(d_hai,c_hai),'gang':(d_gang,c_gang),'ti':(d_ti,c_ti),'deng':(d_deng,c_deng),'han':(d_han,c_han),'jiR':(d_ji,c_ji),'jiS':(d_ji,c_ji),'jiH':(d_ji,c_ji)}
HZ={'pan':(150,900,(.50,.50,.52),.6),'si':(150,500,(.20,.19,.21),.7),'yu':(120,260,(.30,.33,.37),.8),'ta':(120,260,(.30,.33,.37),.8),'hai':(45,300,(.13,.17,.25),.8),'gang':(60,300,(.50,.52,.54),.6),'ti':(62,160,(.52,.55,.60),.7),'deng':(70,260,(.07,.09,.13),.8),'jiR':(60,320,(.50,.54,.58),.6,400),'jiS':(60,320,(.50,.54,.58),.6,400),'jiH':(40,240,(.055,.066,.082),.75,400),'cheng':(330,1500,(.34,.35,.36),.9,3560),'lou':(330,1500,(.34,.35,.36),.9,3560),'dao':(330,900,(.07,.08,.10),.9,3400)}
def shot(f):s=[s for s in SH if round(s['t0']*24)<=f<round(s['t1']*24)][0];return s,(f/24-s['t0'])
def key(f):
    s,u=shot(f);n=s['n'];return 'yinB' if n=='che' and u>1.16 else CI.get(n,n)
def post(im,f,u,n):
    if n in('ta1','ta2','si','yu','pan'):im=p_shan(im,u,n,f)
    elif n=='gao2':im=rain(grade(im,(.62,.72,.92),1.25,.72),f/FPS,6500,.14,.30)
    elif n=='cheng':im=rain(im,f/FPS,3000,.16,.16)
    elif n=='dao':
        im=rain(im,f/FPS,5200,.16,.24);a=max(0,1-abs(u-.55)*9)+.6*max(0,1-abs(u-.78)*7)
        if a>0:im=np.clip(im.astype(np.float32)*(1+.55*a)+10*a,0,255).astype(np.uint8)
    elif n=='deng':im=rain(im,f/FPS,2600,.14,.22)
    if f>=1992:im=(im*(1-ss(1992,2003,f))).astype(np.uint8)
    return im
def go(f,W,H,spp):
    s,u=shot(f);n=s['n'];k=key(f)
    if ST.get('key')!=k:
        if 'key' in ST:return False
        t0=time.time();start_();ST['key']=k
        if k!='beng':0
        B_[k]();L.neeall(1);print(k,L.build(),'三角形 %.0f秒'%(time.time()-t0),flush=True);L.freeze()
    t0=time.time();d,c=D_[k];S=c(u,n,s['t1']-s['t0']);L.thaw();KB.kuai.ready(S,W,H,.62 if k=='beng' else None)
    if k=='beng':RN.KEEP=None
    d(f,u,n);t1=time.time();L.build_dyn();e,t,fv,ap,fd,ex=cam(S);a=shoot(e,t,fv,W,H,spp,ap,fd,seed=7+f%5,mb=6 if k in('beng','jiR','jiS','jiH','han') else 5);x=kuai.ai(a)
    if k in HZ:x=haze(x,a,*HZ[k])
    im=post(crisp(film(x,ex*1.02,bloom=.055,sat=1.06),.8),f,u,n);os.makedirs(HERE+'/zhen',exist_ok=True);cv2.imwrite(f'{HERE}/zhen/{f:04d}.jpg',im[...,::-1],[1,96]);print(f'帧 {f} {n} 摆{t1-t0:.0f} 共{time.time()-t0:.0f}秒',flush=True);return True
W8=dict(gao=36,hai=38,shi=36,gang=26,cheng=21,lou=21,dao=18,ta=24,pan=20,si=20,yu=20,beng=20,zhuang=15,ti=16,deng=14,han=12,jiR=11,jiS=11,jiH=11,yin=8,yinB=8)   # 每帧大概几秒，分活用
if __name__=='__main__':
    m=sys.argv[1]
    if m=='part':
        k,n=int(sys.argv[2]),int(sys.argv[3]);w=[W8.get(key(f),20) for f in range(2004)]
        for f in range(1,2004):w[f]+=(key(f)!=key(f-1))*45
        c=np.cumsum(w)/sum(w)*n;F_=[f for f in range(2004) if min(n-1,int(c[f]-1e-9))==k];W,H,spp=map(int,sys.argv[4:7])
    elif m=='at':F_=[int(x) for x in sys.argv[2].split(',') if x];W,H,spp=map(int,sys.argv[3:6])
    else:a,b,st=map(int,sys.argv[2:5]);F_=list(range(a,b,st));W,H,spp=map(int,sys.argv[5:8])
    F_=[f for f in F_ if not(os.path.exists(f'{HERE}/zhen/{f:04d}.jpg') and 'CHONG' not in os.environ)]
    for i,f in enumerate(F_):
        if not go(f,W,H,spp):os.execv(sys.executable,[sys.executable,_V[0],'at',','.join(map(str,F_[i:])),str(W),str(H),str(spp)])
