# 草原布景：几万丛草、风吹树、开花的草、远山、路标、鹿。地形和颜色在 rt.cpp 的 hmeadow / gcol / meadow
import desert as D
from desert import *
from geo import net,cone,ell,hx,closed,ball,tube as gtube,strip
def tuftm(seed,n,L,w,col,spread=.20,droop=.5,seg=5,up=1.,flower=None):
    """一丛草。颜色只是梢头的偏色；第四通道存叶子高低"""
    r=np.random.default_rng(seed);ps=[]
    for i in range(n):
        a=r.uniform(0,6.283);b=spread*math.sqrt(r.uniform());l=L*r.uniform(.55,1.1)*(1-.45*b/spread);d=(math.cos(a+r.normal(0,.6)),math.sin(a+r.normal(0,.6)))
        V,N,C,T=blade((math.cos(a)*b,-.03,math.sin(a)*b),d,l,w*r.uniform(.7,1.2),droop*r.uniform(.5,1.4),(1,1,1),(1,1,1),seg,up*r.uniform(.75,1.1));s=np.repeat(np.linspace(0,1,seg),3)
        C[:,:3]=np.asarray(col)*r.uniform(.86,1.14);C[:,3]=s**.8;ps.append((V,N,C,T))
        if flower and r.random()<flower[0]: # 花穗：梢头一串小片
            tip=V.reshape(seg,3,3)[-1,1];q=np.arange(flower[2])/flower[2];c=tip+np.stack([d[0]*q*.05,-(q-.35)*flower[1],d[1]*q*.05],1)+r.normal(0,flower[3],(len(q),3));z=flower[3]*1.5*(1-.5*q)[:,None]
            x=r.normal(0,1,(len(q),3));x/=np.linalg.norm(x,axis=1,keepdims=True);y=np.cross(x,r.normal(0,1,(len(q),3)));y/=np.linalg.norm(y,axis=1,keepdims=True)
            VV=np.stack([c-x*z,c-y*z,c+x*z,c+y*z],1).reshape(-1,3);k=np.arange(len(q))*4;TT=np.concatenate([np.stack([k,k+1,k+2],1),np.stack([k,k+2,k+3],1)]).astype(np.int32);ps.append((VV,np.tile([0,1.,0],(len(VV),1)),np.c_[np.tile(np.asarray(flower[4])*r.uniform(.92,1.08),(len(VV),1)),np.full(len(VV),1.)],TT))
    return join(ps)
def tree(seed,H_=7.,lean=.55,nb=5,crown=1.,leaf=(.235,.30,.135),dens=1.):
    """风吹歪的树：主干往 +x 斜，枝子分两三级，梢头是一片片压扁的叶团"""
    r=np.random.default_rng(seed);wood=[];pads=[];BR=(.34,.265,.215)
    def limb(p,d,L,R,lv):
        n=7;s=np.linspace(0,1,n)[:,None];b=np.cross(d,r.normal(0,1,3));b/=np.linalg.norm(b)+1e-9;up=np.array([0,1.,0])
        e=p+d*L*s+b*(L*.10*np.sin(s*np.pi*r.uniform(.8,1.7)))+up*(L*.16*s**2*(1 if lv else .4));wood.append(tube(gcurve(e,20),np.interp(np.linspace(0,1,20),[0,1],[R,R*.55]),12 if lv<2 else 7,BR))
        if lv>=2:
            for k in(4,6):pads.append((e[k]+r.normal(0,.25,3)*[1,.6,1],r.uniform(.42,.86)))
            return
        for i in range(nb if lv==0 else 3+(r.random()<.5)):
            k=n-1 if i==0 else r.integers(3 if lv==0 else 2,n);a=r.uniform(0,6.283) if lv else i*6.283/nb+r.uniform(-.4,.4)
            v=np.array([math.cos(a)+lean*1.0,r.uniform(.08,.75),math.sin(a)*.95]);v/=np.linalg.norm(v);v=v*.8+d*.2;v/=np.linalg.norm(v);limb(e[k],v,L*r.uniform(.58,.92)*(1.08 if lv==0 else .95),R*(.55 if i==0 else .42),lv+1)
    from geo import curve as gcurve
    d0=np.array([lean*.75,1.,.05]);d0/=np.linalg.norm(d0);limb(np.array([0,-.3,0.]),d0,H_*.46,H_*.050,0)
    wood.append(tube(gcurve(np.array([0,-.3,0.])+d0*np.array([-.05,.10,.22,.36,.55])[:,None]*H_/7,24),np.interp(np.linspace(0,1,24),[0,.2,.45,.75,1],[.80,.56,.44,.37,.12])*H_/7,16,BR))
    c=np.array([p[0] for p in pads]);cen=c.mean(0);ey=(c[:,1]-c[:,1].min())/(np.ptp(c[:,1])+1e-6);L_=[]
    for (p,R),h in zip(pads,ey):
        R=R*crown*H_/7;n=int(360*dens);u=r.normal(0,1,(n,3));u/=np.linalg.norm(u,axis=1,keepdims=True);q=p+u*R*[1.25,.44,1.25]*r.uniform(.55,1.06,(n,1))*(1+.28*np.sin(u[:,:1]*5+seed)*np.cos(u[:,2:]*6))
        N=u*[.8,1.1,.8]+(q-cen)/(np.abs(q-cen).max()+1e-6)*.45+[0,.15,0];N/=np.linalg.norm(N,axis=1,keepdims=True)
        x=r.normal(0,1,(n,3))*[1,.55,1];x/=np.linalg.norm(x,axis=1,keepdims=True);y=np.cross(x,N+r.normal(0,.5,(n,3)));y/=np.linalg.norm(y,axis=1,keepdims=True)+1e-9;z=.074*r.uniform(.6,1.35,(n,1))*(H_/7)**.6
        V=np.stack([q-x*z,q-y*z*.55,q+x*z,q+y*z*.55],1).reshape(-1,3);k=np.arange(n)*4;T=np.concatenate([np.stack([k,k+1,k+2],1),np.stack([k,k+2,k+3],1)]).astype(np.int32)
        col=np.asarray(leaf)*r.uniform(.86,1.16,(n,1))*(1+.10*h);L_.append((V,np.repeat(N,4,0),np.c_[np.repeat(col,4,0),np.repeat(np.clip(.52+.30*u[:,1]+.35*h,.25,1),4)],T))
    return join(wood),join(L_)
def poplar(seed,col): # 远处一根一根的红叶树
    r=np.random.default_rng(seed);n=2600;y=r.uniform(0,1,n);a=r.uniform(0,6.283,n);R=1.15*np.sin(np.pi*np.clip(y*.9+.07,0,1))**.75*r.uniform(.6,1.1,n)*(1+.25*np.sin(a*3+y*14));q=np.stack([np.cos(a)*R,1.1+y*7.5,np.sin(a)*R],1);N=np.stack([np.cos(a),.35+0*a,np.sin(a)],1);N/=np.linalg.norm(N,axis=1,keepdims=True)
    x=r.normal(0,1,(n,3));x/=np.linalg.norm(x,axis=1,keepdims=True);v=np.cross(x,N);v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-9;V=np.stack([q-x*.16,q-v*.10,q+x*.16,q+v*.10],1).reshape(-1,3);k=np.arange(n)*4;T=np.concatenate([np.stack([k,k+1,k+2],1),np.stack([k,k+2,k+3],1)]).astype(np.int32)
    return tube([[0,-.2,0],[0,1.5,0],[0,5,0]],[.13,.11,.05],8,(.35,.26,.22)),(V,np.repeat(N,4,0),np.c_[np.repeat(np.asarray(col)*r.uniform(.85,1.15,(n,1)),4,0),np.repeat(.6+.4*y,4)],T)
def deer():
    B=(.56,.355,.215);p=[ell((0,.86,-.02),(.15,.17,.36)),cone((0,.92,.24),(0,1.28,.44),.105,.060,.05),cone((0,1.33,.46),(0,1.27,.66),.066,.030,.03)]
    for q in(-1,1):
        p+=[cone((q*.045,1.38,.42),(q*.17,1.50,.36),.032,.010,.02,((0,0,1),.5))]
        for z,k in((.22,.02),(-.26,-.04)):p+=[cone((q*.075,.78,z),(q*.075,.42,z+k),.062,.030,.03),cone((q*.075,.42,z+k),(q*.075,.02,z),.027,.021,.01)]
    V,N,C,T=net(p,.016,B);w=np.clip((.80-V[:,1])/.10,0,1)*(V[:,1]>.6)*(np.abs(V[:,2])<.3);C[:,:3]+=w[:,None]*[.22,.22,.20];C[(V[:,1]<.09)]=(.15,.12,.12,1);C[(V[:,2]>.63)&(V[:,1]>1)]=(.12,.10,.10,1)
    r=np.random.default_rng(2)
    for i in range(26):
        c=np.array([r.choice([-1,1])*.13,r.uniform(.88,1.0),r.uniform(-.32,.2)]);C[np.linalg.norm(V-c,axis=1)<.026,:3]=(.93,.86,.72)
    return V,N,C,T
def beacon(t):
    """路标：黑铁座、铜环、发亮的珠子，飘一条红绸"""
    I=(.22,.23,.27);G=(.56,.44,.27);a=np.linspace(0,2*np.pi,49);ps=[lathe(np.array([-.1,.10,.18,.30,.75,1.02,1.12,1.18]),[.30,.29,.19,.13,.095,.12,.17,.05],[.30,.29,.19,.13,.095,.12,.17,.05],16,I)]
    ps.append(tube(np.stack([.26*np.cos(a),1.50+.26*np.sin(a),0*a],1),np.full(49,.036),10,G));[ps.append(tube([[.26*math.cos(q),1.5+.26*math.sin(q),0],[.37*math.cos(q),1.5+.37*math.sin(q),0]],[.035,.004],6,G)) for q in np.arange(8)*np.pi/4]
    s=np.linspace(0,1,40)[:,None];v=np.linspace(-1,1,5)[None];rb=[]
    for k,(L,h) in enumerate(((1.55,1.15),(1.1,1.10))):
        X=.10+L*s*(1-.08*s);Y=h+.10*np.sin(s*7-t*4.2+k*2)*s**.6+.22*s*(1 if k==0 else -.6)+v*.055*(1-.55*s);Z=.12*np.sin(s*6-t*3.5+k)*s;rb.append(part(np.stack([X*np.ones_like(v),Y,Z+0*v],-1),gridT(40,5),(.66,.15,.12)))
    return join(ps),join(rb),part(*(lambda m:(m[0],m[3]))(ball((0,1.5,0),(.135,.135,.135),(1,1,1),None,16,20)),(1,1,1))
def blob(ps,col,h=.02):return net(ps,h,col)
class Meadow:
    def __init__(s,view=(0,-23.),seed=5):
        """view 是镜头大概的位置 (x,z)，草按离它多远疏密不同"""
        t0=time.time();lib.setscene(1);lib.setL(ct.c_float(-.40),ct.c_float(.80),ct.c_float(.44),0);s.fix=[];A=lambda m,mat:add(m,mat)
        na=1300;r=np.r_[0.,.5*np.exp(np.linspace(0,math.log(2600/.5),620))];a=np.linspace(0,2*np.pi,na,endpoint=False);X=r[:,None]*np.sin(a)[None];Z=r[:,None]*np.cos(a)[None];s.fix.append((A(part(np.stack([X,hgt(X,Z),Z],-1),gridT(len(r),na,True),(1,1,1)),1),xf((0,0,0)),(1,1,1),0))
        put=lambda m,x,z,yaw=0,k=1.,sway=0,dy=0,tint=(1,1,1):s.fix.append((m,xf((x,H(x,z)+dy,z),yaw,k),tint,sway))
        # 树：左边两棵大的，中间一棵小的
        for sd,h,ln,x,z,cr in((31,8.6,.42,-15.8,6.,1.12),(12,7.2,.80,-7.6,12.5,1.15),(7,3.5,.35,-1.5,16.5,1.2)):
            w,l=tree(sd,h,ln,crown=cr);put(A(w,24),x,z);put(A(l,23),x,z,sway=.10)
        w,l=tree(44,4.,.3,nb=4,crown=1.35,leaf=(.23,.30,.18),dens=.55);w,l=A(w,24),A(l,23);R=np.random.default_rng(seed)
        for x,z,k in((-40,62,1.2),(-34,70,.9),(14,88,1.3),(19,95,1.),(8,92,.8),(30,150,1.6),(62,140,1.2),(88,190,1.8),(-70,170,1.6),(-95,160,1.3),(45,210,1.7),(130,260,2.2),(-20,260,1.9)):yw=R.uniform(-.4,.4);put(w,x,z,yw,k);put(l,x,z,yw,k)
        w,l=[A(m,q) for m,q in zip(poplar(3,(.70,.30,.165)),(24,23))]
        for x,z,k in((37,118,1.),(43,124,.72),(28,122,.42)):put(w,x,z,0,k);put(l,x,z,0,k)
        # 灌木、石头
        def bush(sd,col):
            r=np.random.default_rng(sd);L=[]
            for i in range(15):
                p=np.array([r.normal(0,.42),r.uniform(.15,.5),r.normal(0,.34)]);n=190;u=r.normal(0,1,(n,3));u/=np.linalg.norm(u,axis=1,keepdims=True);u[:,1]=np.abs(u[:,1]);q=p+u*.32*r.uniform(.7,1.05,(n,1));x=r.normal(0,1,(n,3));x/=np.linalg.norm(x,axis=1,keepdims=True);y=np.cross(x,u);y/=np.linalg.norm(y,axis=1,keepdims=True)+1e-9;V=np.stack([q-x*.055,q-y*.034,q+x*.055,q+y*.034],1).reshape(-1,3);k=np.arange(n)*4;L.append((V,np.repeat(u,4,0),np.c_[np.repeat(np.array(col)*r.uniform(.85,1.15,(n,1)),4,0),np.repeat(np.clip(.4+q[:,1]*.8,0,1),4)],np.concatenate([np.stack([k,k+1,k+2],1),np.stack([k,k+2,k+3],1)]).astype(np.int32)))
            return A(join(L),23)
        bu=[bush(1,(.20,.265,.17)),bush(2,(.28,.33,.18))]
        for x,z,k in((-13.,8.5,1.5),(-11.6,9.6,1.1),(-14.4,10,1.2),(-20,26,2.2),(-17.6,27,1.6),(13.5,30,1.1),(15,31,.8),(24,38,1.4),(-3.2,18.4,1.),(.4,17.6,.8)):put(bu[R.integers(2)],x,z,R.uniform(0,6),k)
        rk=[]
        for i in range(4):
            V,N,C,T=pebble(i+20);C[:,:3]=(.30,.29,.30);rk.append(A((V,N,C,T),24))
        for x,z,k in((-9.9,11,.75),(-8.9,10.5,.5),(-4.4,16.5,.8),(-13,14,.7),(11,6,.32),(11.6,6.5,.2),(-6,2,.25),(5,26,.5)):put(rk[R.integers(4)],x,z,R.uniform(0,6),k,dy=k*.25)
        s.bx=(10.6,2.8);s.b=[-1]*3;s.deer=A(deer(),24);s.dp=(2.6,11.)
        # 草
        gr=[A(tuftm(i,64,.40,.0105,(.66,.68,.36),.24,.62),22) for i in range(4)]+[A(tuftm(i+10,44,.62,.0095,(.80,.73,.45),.20,.55),22) for i in range(3)]
        lo=[A(tuftm(i+20,46,.21,.012,(.54,.60,.31),.24,.8,4),22) for i in range(4)]
        fl=[A(tuftm(i+30,30,.60,.007,(.62,.66,.42),.22,.28,5,1.15,(.6,.13,12,.0145,(.97,.94,.86))),22) for i in range(4)]
        pl=[A(tuftm(i+40,46,1.05,.009,(.70,.58,.42),.22,.62,6,1.1,(.8,.34,22,.021,(.86,.72,.58))),22) for i in range(3)]
        dk=[A(tuftm(i+60,64,.40,.012,(.40,.46,.24),.26,.6),22) for i in range(2)]
        mo=[A(join([(lambda q,a,b:(q[0]+[math.cos(a)*b,(.10-b*.3),math.sin(a)*b],*q[1:]))(tuftm(700+i*20+j,34,.30,.012,(.62,.66,.42),.16,.75),j*.9,.07*j**.6) for j in range(7)]),22) for i in range(3)]
        far=[]
        for i in range(4): # 远处用一大片合起来的草
            r=np.random.default_rng(80+i);far.append(A(join([(lambda m,dx,dz:(m[0]+[dx,0,dz],*m[1:]))(tuftm(900+i*50+j,14,.42,.020,(.70,.68,.42),.28,.6,4,1.,(.35,.16,4,.034,(.93,.89,.80)) if i<2 else None),*r.uniform(-1.5,1.5,2)) for j in range(16)]),22))
        P=[];vx,vz=view;Rn=np.random.default_rng(seed+1)
        def nz(x,z,f,o):return np.sin(x*f+o+1.7*np.sin(z*f*.7+o))*np.cos(z*f*1.3-o+1.1*np.sin(x*f*.9))*.5+.5
        def scat(n,z0,z1,wd,ms,s0,s1,mask,sw):
            q=Rn.uniform(0,1,n);z=np.sqrt(z0**2+q*(z1**2-z0**2));x=Rn.uniform(-1,1,n)*z*wd;x=x+vx;z=z+vz;k=mask(x,z)>Rn.uniform(0,1,n);x,z=x[k],z[k];m=len(x);P.append((np.array(ms)[Rn.integers(0,len(ms),m)],x,z,Rn.uniform(0,6.283,m),Rn.uniform(s0,s1,m),np.full(m,sw)))
        base=lambda x,z:.25+.75*nz(x,z,.33,2.)
        shade_=lambda x,z:np.exp(-((x+7.)/5.5)**2-((z-7.5)/4.)**2)
        scat(20000,6,34,.95,lo,.7,1.45,lambda x,z:.35+.65*nz(x,z,.5,1.),.5);scat(11000,6,38,.95,gr[:4],.7,1.35,lambda x,z:base(x,z)**1.5,1.);scat(3200,8,46,.95,gr[4:],.7,1.2,lambda x,z:nz(x,z,.21,5.)**3,1.2)
        scat(3400,7,48,.95,fl,.75,1.25,lambda x,z:np.clip(nz(x,z,.19,9.)*nz(x,z,.55,3.)*2.6-.95,0,1)+.45*np.exp(-((z-13)/3.5)**2)*(x>-1)*nz(x,z,.5,4.),1.1)
        scat(1500,6,40,.95,mo,.75,1.7,lambda x,z:.2+.8*nz(x,z,.27,4.)**1.5,.7);scat(2600,18,46,.8,pl,.7,1.1,lambda x,z:np.exp(-((x+6)/7)**2-((z-9.8)/2.2)**2)*1.2+.05*nz(x,z,.15,7.)**4,1.1);scat(3000,18,42,.8,dk,.8,1.4,lambda x,z:shade_(x,z)*1.1,.8)
        scat(15000,34,150,.80,far,.8,1.3,lambda x,z:.25+.75*nz(x,z,.08,1.)*nz(x,z,.21,6.)*1.6,.8);scat(9000,150,420,.75,far,1.3,2.4,lambda x,z:nz(x,z,.03,1.)**1.3,.4)
        m,x,z,yw,k,sw=[np.concatenate([p[i] for p in P]) for i in range(6)];y=hgt(x,z);c,n=np.cos(yw)*k,np.sin(yw)*k;O=0*x
        # 秃土块上少长草，路过的地方不长高草
        s.gm=m.astype(np.int32);s.gx,s.gz,s.gs,s.gk=x,z,sw,k;s.gt=(Rn.uniform(.72,1.22,(len(m),1))*np.array([[1,1,.98]])).astype(F);s.G=np.stack([c,O,n,x,O,k,O,y,-n,O,c,z],1).astype(F);print('草',len(m),'搭景 %.0fs'%(time.time()-t0),flush=True)
    def draw(s,L,t,gust=1.):
        """L 是人和动物的实例；草整批算风，一阵一阵从左往右推"""
        x,z=s.gx,s.gz;w=s.gs*gust*(.20+.16*np.sin(x*.16-t*1.9+z*.05)+.10*np.sin(x*.43-t*3.4+z*.31)+.035*np.sin(t*6.7+x*2.3+z*3.1));G=s.G.copy();G[:,1]=w*s.gk;G[:,9]=.22*w*s.gk;fx=[]
        for m,M,tn,sw in s.fix:
            if sw:M=M.copy();u=sw*(.18*math.sin(t*1.1+M[0,3])+.08*math.sin(t*2.7+M[2,3]));M[0,1]+=u*M[1,1]
            fx.append((m,M,tn))
        bx,bz=s.bx;Mb=xf((bx,H(bx,bz),bz),0,1.15);B=beacon(t);s.b=[add(q,k,i) for q,k,i in zip(B,(24,2,25),s.b)];fx+=[(i,Mb,(1,1,1)) for i in s.b];dx,dz=s.dp;fx.append((s.deer,xf((dx,H(dx,dz),dz),-2.25+.0*t,1.),(1,1,1)));fx+=[(i,M,t_) for i,M,t_,_ in L]
        m=np.r_[np.array([f[0] for f in fx],np.int32),s.gm].astype(np.int32);M=np.concatenate([np.array([f[1] for f in fx],F).reshape(-1,12),G]);T=np.ones((len(m),3),F);T[:len(fx)]=[f[2] for f in fx];T[len(fx):]=s.gt;M=np.ascontiguousarray(M);lib.set_inst(len(m),ip(m),fp(M),fp(T))
def grade(o):
    """草原的后期：柔光、笔触、压一点饱和、四角暗"""
    h,w=o.shape[:2];im=(np.clip(o[...,::-1],0,1)*255+.5).astype(np.uint8);b=cv2.bilateralFilter(im,5,20,2.4);im=cv2.addWeighted(im,.40,b,.60,0);q=cv2.GaussianBlur(cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),w/120);im=cv2.addWeighted(im,.86,cv2.resize(q,(w,h)),.18,-3)
    hs=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);im=cv2.addWeighted(im,.86,cv2.merge([hs,hs,hs]),.14,3);im=cv2.LUT(im,LUT);return cv2.multiply(im,vig(h,w),scale=1/255.)
_v={}
def vig(h,w):
    if (h,w) not in _v:y,x=np.mgrid[0:h,0:w].astype(F);d=((x/w-.5)*1.05)**2+((y/h-.48)*.95)**2;_v[h,w]=cv2.merge([(255*(1-.50*np.clip(d-.08,0,1))).astype(np.uint8)]*3)
    return _v[h,w]
