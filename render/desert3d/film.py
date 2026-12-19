exec(open('scene.py').read().split("if __name__")[0])
import os
U=1.75/185
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.
CL,LT,BE,HA,TI,WH,INK=map(hx,('#8a7f6c','#b3a78f','#5a4a3c','#2e3136','#9c8f78','#f6efe2','#33282b'))
_c={}
def sph(n,m):
    if (n,m) not in _c:
        a=np.linspace(0,np.pi,n)[:,None]; b=np.linspace(0,2*np.pi,m,endpoint=False)[None]; _c[n,m]=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3),gridT(n,m,True)
    return _c[n,m]
def ball(c,r3,col,n=24,m=32,R=None):
    D,T=sph(n,m); V=D*np.array(r3); V=V if R is None else V@np.array(R).T; return part(V+np.array(c),T,col)
def unit(v): v=np.array(v,float); return v/np.linalg.norm(v)
def dirv(az,el): return np.array([math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)])
def rot(y,p,r_): # 左右转、抬低头、歪头
    a,b,c=math.cos,math.sin,None; Y=np.array([[a(y),0,b(y)],[0,1,0],[-b(y),0,a(y)]]); P=np.array([[1,0,0],[0,a(p),b(p)],[0,-b(p),a(p)]]); Z=np.array([[a(r_),-b(r_),0],[b(r_),a(r_),0],[0,0,1]]); return Y@P@Z
def orient(ps):
    o=[]
    for V,N,C,T_ in ps: # 法线一律朝外，烘焙遮蔽要用
        q=V-V.mean(0); vol=np.einsum('ij,ij->i',q[T_[:,0]],np.cross(q[T_[:,1]],q[T_[:,2]])).sum(); sg=1 if (N*normals(V,T_)).sum()>0 else -1; o.append((V,N if vol*sg>=0 else -N,C,T_))
    return join(o)
Rh=.388; SQ=np.array([1,.975,.97])
def head(o):
    hd=[]; n,m=96,140; a=np.linspace(0,np.pi,n)[:,None]; b=np.linspace(0,2*np.pi,m,endpoint=False)[None]
    D=np.stack([np.sin(a)*np.sin(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.cos(b)],-1); T=gridT(n,m,True); col=np.ones((n,m,3))*WH
    for s in(-1,1): q=((D-dirv(s*.66,-.27))*[1,1.35,1]); w=np.exp(-(q**2).sum(-1)/.016)[...,None]*.5; col=col*(1-w)+np.array([.95,.60,.52])*w
    hd.append(part(D*Rh*SQ,T,col.reshape(-1,3)))
    az=np.arctan2(D[...,0],D[...,2]); aa=np.abs(az); hl=np.interp(aa,[0,.35,.8,1.25,1.5,1.75,2.2,3.15],[.66,.63,.50,.28,.02,-.30,-.50,-.56])+.10*np.exp(-((az+.28)/.16)**2)
    k=np.clip((D[...,1]-hl)/.10+.5,0,1); k=k*k*(3-2*k); gr=.006*np.sin(az*26+2.2*np.sin(D[...,1]*3))*k
    hd.append(part(D*(Rh*(.95+.115*k)+gr*Rh)[...,None]*[1.0,.985,1.0],T,HA*1.12)); hd.append(ball([-.02,Rh+.085,-.06],[.155,.135,.15],HA*1.12,30,40))
    an=np.linspace(0,2*np.pi,32); hd.append(tube(np.stack([-.02+.118*np.cos(an),Rh+.005+0*an,-.06+.118*np.sin(an)],1),np.full(32,.026),10,TI))
    for s in(-1,1): hd.append(ball(dirv(s*1.62,-.10)*Rh*1.02,[.035,.068,.055],WH*.985,16,20))
    def on(az,el): z=dirv(az,el); x=unit(np.cross([0,1,0],z)); y=np.cross(z,x); return z*Rh*SQ,np.stack([x,y,z],1)
    w=o.get('wide',0.); eo=max(.10,o.get('eo',1.)); lx,ly=o.get('look',(0,0))
    for s in(-1,1):
        if w<.5: p,R=on(s*.36+lx*.02,-.06+ly*.02); hd.append(ball(p,[.033+.008*(1-eo),.063*eo,.016],INK*.8,18,22,R)); eo>.6 and hd.append(ball(p+R@np.array([-.010,.024*eo,.0145]),[.008,.011,.005],(1,1,1),10,12,R))
        else: p,R=on(s*.36,-.06); z=o.get('big',1.); hd.append(ball(p,[.060*z,.085*z*eo,.014],INK,22,28,R)); hd.append(ball(p+R[:,2]*.004,[.050*z,.074*z*eo,.015],(1,1,1),22,28,R)); hd.append(ball(p+R@np.array([lx*.004,ly*.005*eo,.0155]),[.023,.031*eo,.006],INK,14,18,R))
        bw=o.get('brow',0.)
        if bw>.08: hd.append(tube([on(s*(.25+.22*u),.23+.03*bw+bw*.07*(1-2*u))[0]*1.012 for u in np.linspace(0,1,7)],[.005,.011,.012,.012,.012,.011,.005],8,INK))
    mo=o.get('open',0.)
    if mo<.12: hd.append(tube([on(u,-.40)[0]*1.004 for u in np.linspace(-.095,.095,7)],[.004,.0095,.010,.010,.010,.0095,.004],8,INK))
    else: p,R=on(0,-.43); hd.append(ball(p,[.020+.018*mo,.046*mo,.012],INK,18,22,R))
    return hd
YK=np.array([101,98,92,82,72,66,56,46,39,37.5]); RK=np.array([9,15,19,20.5,20,20.5,24,28,30.5,29]); _g=np.linspace(0,1,10); YY=np.interp(np.linspace(0,1,56),_g,YK); RR=np.interp(np.linspace(0,1,56),_g,RK); RR=np.convolve(np.pad(RR,3,mode='edge'),np.ones(7)/7,'valid')
def toy(o):
    """立体小人，身子朝 +z，单位米。o：bob 起伏 lean 前倾 hy/hp/hr 头的转/抬/歪 feet 两脚(z,y,俯) armR/armL(前摆,肘) dirL 指的方向 kick 袍摆前后 wind 风(x,z) 和表情"""
    ps=[]; t=o.get('t',0); g=o.get('gust',.6); wx,wz=o.get('wind',(0,0)); bob=o.get('bob',0.); ln=o.get('lean',0.)
    surf_=lambda az,y,l=1.03:(lambda q:np.array([math.sin(az)*q*l,y*U,math.cos(az)*q*.80*l]))(np.interp(-y,-YY,RR)*U)
    def fold(s,a): q=np.clip((s-.52)/.48,0,1)**1.3; return 1+q*(.055*np.sin(a*8+.5*np.sin(t*3))+.03*np.sin(a*5+1-t*2.2))
    f=o.get('feet',((0,0,0),(0,0,0)))
    def off(s,a): q=np.clip((s-.5)/.5,0,1)**1.5; leg=np.where(np.sin(a)<0,f[0][0],f[1][0])*np.abs(np.sin(a))**.6; fl=.6+.4*np.sin(t*7+a*2); return np.stack([q*(wx*.05*fl),q*.010*np.sin(a*3+t*6)*g,q*(leg*.40+wz*.05*fl+o.get('kick',0.))],-1)
    up=[]; up.append(lathe(YY*U,RR*U,RR*U*.80,84,LT,fold,off)); ps_in=lathe(YY[32:]*U+.004,RR[32:]*U*.80,RR[32:]*U*.62,48,CL*.45); up.append(ps_in)
    for (a0,a1),e in(((.95,.02),24),((-.95,.45),26)): up.append(tube([surf_(a0+(a1-a0)*u**.9,98-e*u,1.06) for u in np.linspace(0,1,16)],np.r_[.015,np.full(14,.020),.015],10,TI*1.18))
    q=np.array([20.2,21.6,22.2,22.2,21]); up.append(lathe(np.array([71,70,66,62,61])*U,q*U,q*U*.82,56,BE))
    for az0,y0,w,h in((-.34,54,.24,5.5),(.42,50,.20,4.2)):
        u,v=np.meshgrid(np.linspace(-1,1,9),np.linspace(-1,1,9)); zz=f[0][0] if az0<0 else f[1][0]; sh=lambda y:np.array([0,0,(np.clip((66-y)/28,0,1)**1.5)*(zz*.40*abs(math.sin(az0))**.6+o.get('kick',0.))])
        P=np.array([[surf_(az0+w*uu,y0-h*vv,1.085)+sh(y0-h*vv) for uu,vv in zip(a,b)] for a,b in zip(u,v)]); up.append(part(P,gridT(9,9),hx('#855348')))
        for sg in(-1,1) if az0<0 else (): up.append(tube([surf_(az0+w*.55*k,y0-h*.6*k*sg,1.10)+sh(y0-h*.6*k*sg) for k in(-1,0,1)],[.006]*3,6,hx('#e7c9a0')))
    for j,(az0,L) in enumerate(((-2.3,27),(-2.0,23))):
        k=np.linspace(0,1,16)[:,None]; v=np.linspace(-1,1,3)[None]; b=surf_(az0,66,1.14); X=b[0]+v*.026-.02*k+wx*.17*k**1.3+.025*np.sin(k*6-t*7+j)*k*g; Yy=b[1]-L*U*k*(1-.22*min(1,abs(wx)+abs(wz))*k); Z=b[2]-.04*k+wz*.15*k**1.3+o.get('kick',0)*k+.02*np.sin(k*7-t*6+j)*k; up.append(part(np.stack([X,Yy*np.ones_like(v),Z*np.ones_like(v)],-1),gridT(16,3),BE*(1.1-.15*j)))
    for s,nm in((1,'armR'),(-1,'armL')):
        a1,e1=o.get(nm,(.12,.3)); sh=np.array([s*17*U,92*U,0]); d1=unit([s*.30,-math.cos(a1),math.sin(a1)]); d2=unit([s*.06,-math.cos(a1+e1),math.sin(a1+e1)]); pk=o.get('point',0.) if s<0 else 0.; st=1.
        if pk>.001: pd_=unit(o['dirL']); d1=unit(d1*(1-pk)+pd_*pk); d2=unit(d2*(1-pk)+pd_*pk); st=1+.18*max(0,pk)
        el=sh+d1*25*U*st; wr=el+d2*23*U*st; k=np.linspace(0,1,26)[:,None]; P=sh*(1-k)**2+2*el*k*(1-k)+wr*k*k; P=P*.6+np.where(k<.5,sh+(el-sh)*k*2,el+(wr-el)*(k*2-1))*.4
        up.append(tube(P,(7.2+1.4*k[:,0]+3.2*np.clip((k[:,0]-.5)/.5,0,1)**1.4)*U,26,LT*1.03)); up.append(tube(P[-4:]+d2*.004,np.full(4,12.2*U),26,TI*1.2)); up.append(ball(wr-d2*8.6*U,[11.6*U]*3,LT*.55,18,24)); hc=wr+d2*6*U; up.append(ball(hc,[8.0*U]*3,WH*.99,20,26))
        sd=unit(np.cross(d2,[0,0,1]) if abs(d2[2])<.8 else [1,0,0]); 
        if pk>.4: up.append(tube([hc+d2*2*U,hc+d2*9*U,hc+d2*14*U,hc+d2*16.5*U],[3.4*U,3.3*U,3.1*U,.8*U],12,WH*.99)); up.append(ball(hc+np.array([0,6.5*U,0])+d2*2*U,[3.2*U,4.4*U,3.2*U],WH*.99,12,16))
        else: up.append(ball(hc+np.array([-s*5.5*U,0,3*U]),[3.2*U,4.6*U,3.2*U],WH*.99,12,16))
    R=rot(o.get('hy',0),o.get('hp',0),o.get('hr',0)); sq=o.get('sq',0.); C0=np.array([0,135*U+.02*sq,0])
    for V,N,C,T_ in head(o): V=V*[1-.5*sq,1+sq,1-.5*sq]; up.append(((V-[0,-.2,0])@R.T+[0,-.2,0]+C0,N@R.T,C,T_))
    # 上半身绕腰前倾
    c,s_=math.cos(ln),math.sin(ln); Rl=np.array([[1,0,0],[0,c,-s_],[0,s_,c]]); pv=np.array([0,60*U,0])
    for V,N,C,T_ in up: ps.append(((V-pv)@Rl.T+pv+[0,bob,0],N@Rl.T,C,T_))
    for s,(z,y,pt) in((-1,f[0]),(1,f[1])):
        hp=np.array([s*9*U,58*U+bob,0]); ft=np.array([s*9.5*U,4*U+y,z]); d=ft+[0,5*U,0]-hp; kn=(hp+ft+[0,5*U,0])/2+np.array([0,0,.015+.9*max(0,.47-np.linalg.norm(d))]); k=np.linspace(0,1,12)[:,None]; P=hp*(1-k)**2+2*kn*k*(1-k)+(ft+[0,5*U,0])*k*k+ (kn-(hp+ft+[0,5*U,0])/2)*0
        ps.append(tube(P,np.linspace(5.2,4.5,12)*U,14,INK)); Rf=rot(0,-pt,0); ps.append(ball(ft+Rf@np.array([0,.8*U,3.5*U]),[6.4*U,5*U,11*U],INK,18,24,Rf)); ps.append(ball(ft+Rf@np.array([0,-2.6*U,3.5*U]),[6.7*U,1.6*U,11.4*U],hx('#e4d9c0'),12,24,Rf))
    return orient(ps)
# ---------- 这一条的表演 ----------
STEP=.37; STOP=4.35; V1=.88; Z0=2.0
def dist(t):
    a,b=STOP-.6,STOP
    if t<a: return V1*t
    q=min(t,b)-a; return V1*a+V1*(q-q*q/(2*(b-a)))
def path(d): return .22*math.sin(d*.8),Z0+d
def spr(t,a,d,ov=5.2): u=(t-a)/d; return 0. if u<=0 else 1-math.exp(-5.2*u)*math.cos(ov*u)
TURN=6.05; PT=7.35
def steps(t):
    o=[]; D=dist(t)
    for i in range(-16,40):
        d=(i+.25)*STEP
        if d>D-.02: break
        x,z=path(d); s=1 if i%2 else -1; x2,z2=path(d+.05); a=math.atan2(x2-x,z2-z); o.append((x+s*.09*math.cos(a)+.033*math.sin(a),z-s*.09*math.sin(a)+.033*math.cos(a),math.sin(a),math.cos(a)))
    return np.array(o,F).reshape(-1,4)
def pose(t):
    d=dist(t); v=max(0,(dist(t+.02)-dist(t-.02))/.04); wk=min(1.,v/.6); p=math.pi*d/STEP; am=STEP/2*wk; lk=spr(t,4.75,.5); tn=ez((t-TURN)/.42); ht=ez((t-TURN+.10)/.34); sh=spr(t,TURN+.28,.42); pk=spr(t,PT,.36); g=.65+.35*math.sin(t*.9+.4)
    x,z=path(d); x2,z2=path(d+.1); y0=math.atan2(x2-x,z2-z)*wk; yaw=y0+math.radians(146)*tn; hop=.075*math.sin(math.pi*min(1,max(0,(t-TURN)/.36)))
    def foot(b):
        u=((p+math.pi*b)%(2*math.pi))/(2*math.pi)
        if u<.5: return am*(1-4*u),0.,0.
        h=(u-.5)*2; return -am*math.cos(math.pi*h),.085*math.sin(math.pi*h)*wk,(-.55*math.cos(math.pi*h*.9))*wk*math.sin(math.pi*min(1,h*1.1))
    c1=math.cos(p); rec=.10*pulse(t,[(TURN+.36,1.)])
    w=np.array([.95*g,0,.12*g]); cy,sy=math.cos(yaw),math.sin(yaw); toL=lambda q:(q[0]*cy-q[2]*sy,q[2]*cy+q[0]*sy)   # 世界→身子
    sw=unit([-82,118,460]); lx,lz=toL(sw); bl=[1.1,2.9,STOP+.1,TURN+.05,PT+.55,9.2]; eo=1.
    for b in bl: q=abs(t-b); eo=min(eo,0. if q<.035 else (q-.035)/.075 if q<.11 else 1.)
    ga=math.sin(t*9)*.035*(1 if t>PT+.3 else 0)
    return dict(t=t,gust=g,wind=toL(w),bob=(.028*abs(math.sin(p))-.012)*wk+.005*math.sin(t*2.2)*(1-wk)+hop,lean=.07*wk-.10*lk*(1-tn)-.07*sh*(t>TURN),kick=-.03*wk,
        feet=(foot(0),foot(1)),armR=(.08+.55*c1*wk+.15*lk+.75*sh,.42+.25*wk+.35*sh),armL=(.08-.55*c1*wk+.15*lk+.75*sh*(1-min(1,pk)),.42+.25*wk+.35*sh),
        point=pk,dirL=(lambda q:(q[0],.62+ga,q[1]))(toL(unit([.80,0,.62]))),hy=math.radians(15)*ht+math.radians(30)*ht*(1-tn)-.30*max(0,math.sin(math.pi*min(1,max(0,(t-8.35)/.9))))+.05*math.sin(p)*wk,hp=.40*lk*(1-ht)+.06*sh*ht+.02*math.sin(2*p)*wk,hr=.05*math.sin(p+.6)*wk-.10*sh,
        sq=.6*pulse(t,[(TURN+.30,.12),(PT+.05,.06)]),wide=1. if t>4.95 else 0.,big=.86+.14*sh if t>TURN else .84,eo=eo,brow=min(1.,max(0,lk*.5+.6*sh)),open=max(.0,.35*lk*(t>5.0),sh*(.95 if t<PT else .55+.45*abs(math.sin(t*11)) if t<8.7 else .6)),look=(0,0)),(x,z,yaw)
def cam(t):
    x,z=path(dist(t)); k=ez((t-.7)/4.6); u=t/DUR; th=math.radians(24+134*k+-.9*max(0,t-5)); r=3.35+2.95*k-.13*max(0,t-6); cx=x+r*math.sin(th); cz=z+r*math.cos(th); gy=H(x,z); cy=max(H(cx,cz)+.55,gy+1.18-.02*k); yaw=th+math.pi+math.radians(8.5)*ez((t-2.9)/2.4)-math.radians(5)*(1-k); return np.array([cx,cy,cz,yaw,-.06+.14*ez((t-2.6)/2.8)],F)
MAN=[-1]
def frame(S,t,W=1920,Hh=1080,extra=14,thr=.04):
    L=[]; g=.75+.35*math.sin(t*.8+.6)
    for m,M,tn,sw in S.st:
        if sw: x,z=M[0,3],M[2,3]; w=sw*(.16*g+.10*math.sin(t*2.6-x*.5-z*.2)*g+.04*math.sin(t*6.1-x*2.1+z)); M=M.copy(); M[0,1]+=w*M[1,1]; M[2,1]+=.3*w*M[1,1]
        L.append((m,M,tn,0))
    add(banner(t),2,S.ban); L.append((S.ban,S.swM,(1,1,1),0))
    for i,b in enumerate(S.birds): a=t*.16+i*.55+.3*math.sin(i*5); rr=46+9*(i%3); add(bird(t,i*1.7),0,b); L.append((b,xf((-70+math.cos(a)*rr,118+9*math.sin(i*2.4)+3*math.sin(t*.6+i),455+math.sin(a)*rr),-a,1.5),(1,1,1),0))
    o,(x,z,yaw)=pose(t); MAN[0]=add(toy(o),5,MAN[0]); L.append((MAN[0],xf((x,H(x,z)-.012,z),yaw),(1,1,1),0)); inst(S,L); lib.bake(len(L)-1,48,ct.c_float(.34),ct.c_float(0),ct.c_float(0),ct.c_float(0))
    st=steps(t); c=cam(t); im=np.zeros((Hh,W,3),F); mp=np.array([x,0,z],F); lib.render(W,Hh,fp(c),ct.c_float(1500*W/1920),ct.c_float(t),len(st),fp(st),fp(mp),extra,ct.c_float(thr),fp(im)); return im
if __name__=='__main__':
    if not os.path.exists('rt.so'): pass
    S=build(); ts=[float(a) for a in sys.argv[2:]]; sc=float(sys.argv[1]); W=int(1920*sc)//2*2; Hh=int(1080*sc)//2*2; I=[]
    for t in ts: t0=time.time(); I.append(post(frame(S,t,W,Hh,14 if sc>.6 else 5))); print(t,'%.1fs'%(time.time()-t0),flush=True)
    if sc>.6: [cv2.imwrite(f'f_{t}.jpg',i,[1,94]) for t,i in zip(ts,I)]
    else: n=4; I+= [I[-1]*0]*(-len(I)%n); cv2.imwrite('s.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,92])
