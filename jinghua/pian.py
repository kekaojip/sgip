# 《涨潮纪元》前15秒。python3 pian.py f 起 止 步 宽 高 采样
import sys,os,time,json
_B=sys.argv[:]
import zc
from zc import *
import kuai
from scipy.interpolate import PchipInterpolator as PC
sys.argv=_B
FPS=24;CUT=89;B0=5.0;B2=12.2;RN.BELT=0
# ---------- 现代车：沿车长一片片放样
KIND={0:(4.7,.91,.86,[(-2.35,.66),(-2.28,.93),(-1.75,1.03),(-.95,1.37),(-.15,1.46),(.40,1.42),(1.25,1.00),(2.05,.84),(2.35,.60)],(-1.45,1.05),(-.22,)),
 2:(4.65,.95,.96,[(-2.32,.80),(-2.27,1.12),(-1.95,1.52),(-1.4,1.68),(0,1.72),(.55,1.66),(1.30,1.12),(2.05,.98),(2.33,.68)],(-2.0,1.05),(-1.15,-.12)),
 1:(4.9,.95,.98,[(-2.45,.80),(-2.40,1.20),(-2.22,1.72),(-1.7,1.85),(.6,1.84),(1.05,1.70),(1.85,1.12),(2.25,.96),(2.46,.66)],(-2.2,1.5),(-1.25,.10))}
BN=(300,150)
def body(k,c):
    Lc,hw,belt,pts,(g0,g1),pil=KIND[k];f=PC([p[0] for p in pts],[p[1] for p in pts]);n,m=BN;xs=np.linspace(-Lc/2,Lc/2,n);top=f(xs);sl=np.gradient(top,xs)
    w=hw*(1-.16*np.abs(xs/(Lc/2))**7);s=np.linspace(-1,1,m);P=np.zeros((n,m,3));C_=np.ones((n,m,4));pc=hexc(c);yb=.26
    for i,x in enumerate(xs):
        t=top[i];b=min(belt,t-.05);gh=t-b;ww=w[i];tw=ww-.30*np.clip(gh/.6,0,1)*.62-.03;q=np.array([[yb,ww-.07],[yb+.07,ww-.01],[b*.62,ww],[b-.03,ww-.025],[b,ww-.045],[t-.07*np.clip(gh/.2,.2,1),tw],[t-.015,tw-.07],[t,tw-.22],[t+.012,0]]);d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]);u=(1-np.abs(s))*d[-1];y=np.interp(u,d,q[:,0]);z=np.interp(u,d,q[:,1])*np.sign(s);P[i]=np.stack([np.full(m,x),y,z],-1)
        az=np.abs(z);side=(y>b+.035)&(y<t-.075)&(az>tw-.05);win=side&(gh>.24)&(x>g0)&(x<g1)&all(abs(x-e)>.045 for e in pil);ws=(np.abs(sl[i])>.38)&(gh>.10)&(az<tw-.10)&(y>b)&(abs(x)<Lc/2-.10);gl=win|ws
        C_[i,:,:3]=np.where(gl[:,None],[.018,.022,.028],pc);C_[i,:,3]=np.where(gl,.28,1.)
        if any(abs(x-e)<.009 for e in(*pil,g0+.30,g1-.12)):k_=(y<b)&(y>.36);C_[i,k_,:3]*=.18
        low=y<.40;C_[i,low,:3]=[.03,.03,.032];C_[i,low,3]=2.
        for wx in(-Lc/2+.92,Lc/2-.86):r_=np.hypot(x-wx,y-.34);a=(r_<.41)&(az>.5);C_[i,a,:3]=[.012,.012,.013];C_[i,a,3]=2.4
    a=sheet(P,c=C_);a=a if a.n[(n//2)*m+m//2][1]>0 else sheet(P,flip=True,c=C_);out=[a]
    for e,i in((-1,0),(1,n-1)):
        r=P[i];cc=np.array([r[0,0],.5,0]);V=np.concatenate([[cc],r]);N_=np.tile([[e,0,0.]],(m+1,1));T_=[[0,j+1,j+2] if e<0 else [0,j+2,j+1] for j in range(m-1)];col=np.ones((m+1,4));col[:,:3]=np.where(V[:,1:2]<.42,.03,pc);out.append(Mesh(V,N_,V[:,[2,1]],np.array(T_),col))
    return join(out)
def che(s,x,z,ry,c,k=0,tall=1.,y=0,tail=1,door=0,load=0,seed=0):
    if k==0 and tall>1.05:k=2
    Lc,hw,belt,pts,_,_=KIND[k];key=(c,k);q=np.random.default_rng(seed)
    if key not in CC:
        t=Scn(near=0);t.add('新漆',body(k,c))
        for wx in(-Lc/2+.92,Lc/2-.86):
            for e in(-1,1):t.l('黑胶',[(.22,-.10),(.30,-.105),(.335,-.08),(.34,0),(.335,.08),(.30,.105),(.22,.10)],wx,.34,e*(hw-.11),rx=PI/2,seg=32);t.l('铁',[(0,-.07),(.05,-.075),(.09,-.05),(.21,-.07),(.225,-.09),(.225,.09),(.21,.07),(.09,.05),(.05,.075),(0,.07)],wx,.34,e*(hw-.11),rx=PI/2,c='#b9bcc0',seg=26);[t.b('铁',.17,.045,.012,wx+.12*np.cos(j*PI*.4),.34+.12*np.sin(j*PI*.4),e*(hw-.012),rz=j*PI*.4,c='#c9ccd0') for j in range(5)]
        for e in(-1,1):t.b('新漆',.17,.11,.13,.80 if k==0 else .95,belt+.10,e*(hw+.05),c=c,bv=.03);t.b('铁',.14,.025,.02,-.55,belt-.10,e*(hw-.005));t.b('铁',.14,.025,.02,.45,belt-.10,e*(hw-.005))
        CC[key]={a:join(b) for a,b in t.buf.items()}
    g=s.at(x,y,z,0,ry);[g.add(a,m) for a,m in CC[key].items()];ty=.80 if k==0 else .95
    for e in(-1,1):g.b('尾灯',.05,.10,.42,-Lc/2-.005,ty,e*(hw-.30),bv=.015);g.b('白塑',.06,.10,.34,Lc/2-.03,.66,e*(hw-.27),bv=.015)
    g.b('塑',.03,.03,hw*1.2,-Lc/2-.008,ty+.01,0,c='#c02018');g.b('黑胶',.05,.16,hw*1.9,-Lc/2-.005,.38,0,bv=.02);g.b('黑胶',.05,.16,hw*1.5,Lc/2-.01,.44,0,bv=.02);g.pic('车牌%d'%(seed%3),.44,.14,-Lc/2-.035,.58,0,ry=-PI/2,n=3)
    top=max(p[1] for p in pts);x0=-.45 if k else -.3
    if load:
        for a in(-.5,.5):g.b('铁',.04,.04,1.15,x0+a,top+.03,0)
        for i in range(load):w,d,hh=.55+.3*q.random(),.42+.2*q.random(),.24+.16*q.random();g.at(x0-.35+(i%2)*.68,top+.06+hh/2+(i//2)*.30,(-.27 if i%4<2 else .27),0,q.normal(0,.15)).b(['纸板','哑','布','漆木'][q.integers(4)],w,hh,d,0,0,0,c=[None,'#3a6ea8','#b8433a','#c08a4a','#d8c8a0'][q.integers(5)],bv=.03)
        [g.t('黑胶',[(x0+a,top-.05,-.6),(x0+a,top+.45,-.35),(x0+a,top+.45,.35),(x0+a,top-.05,.6)],.012,n=14) for a in(-.4,.3)]
zc.che=che;zc.CJ[:]=['#eceae4','#1e2024','#9aa1a6','#2d62a8','#f0eee8','#b4babd','#9c2422','#e6e3da','#3c5550','#2a2c31','#d8a83a']
def jam(s):
    q=np.random.default_rng(12);n=0
    for ln,x in enumerate((2.92,6.62)):
        z=21.5-ln*2.4
        while z>-74:
            k=[0,2,0,1,2,0,0,2][q.integers(8)]
            for sz in ((-6.1,) if ln==0 else (3.2,-14.4)):
                if abs(z-sz)<2.6:k=0
            Lc=KIND[k][0];z-=Lc/2;roof=any(abs(z-sz)<2.6 for sz in ((-6.1,) if ln==0 else (3.2,-14.4)));che(s,x+q.normal(0,.05),z,PI/2+q.normal(0,.012),zc.CJ[n%11],k,load=0 if roof else (q.integers(2,6) if z>-34 and q.random()<.42 else 0),seed=n);z-=Lc/2+q.uniform(.7,1.4);n+=1
A_=(0,CUT,*SA[2:]);STATE={}
def mats2():
    mat('新漆',ro=.26,coat=.6,fl=16);mat('白塑',c='#e8ecee',ro=.12,coat=.5,fl=16);mat('车漆',ro=.30,coat=.7,fl=16);mat('水面',c='#86aaa2',f0=.10,fl=1)
def sceneA():
    im=Image.new('RGB',(1500,480),'#12633f');d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,1485,465),30,outline='#eef4ee',width=9);d.text((480,170),'西山 出城',"#f4f8f4",font=F(170),anchor='mm');d.text((480,345),'XISHAN  ·  OUT OF CITY','#f4f8f4',font=F(62),anchor='mm')
    for x in(1040,1300):d.polygon([(x,90),(x-75,205),(x-28,205),(x-28,390),(x+28,390),(x+28,205),(x+75,205)],fill='#f4f8f4')
    sign_('路牌',im,7.5);plates();s=Scn(near=0);road(s);low(s);jam(s);paperbits(s,-9,-1,-26,18,.012,26,('报纸',));paperbits(s,1.,9,-22,16,.012,60,('启事','报纸'))
    s.flush();L.grime(C.c_float(.8));f_=1.15;sky((.42*f_,.42*f_,.42*f_),(.66*f_,.78*f_,.98*f_),0.);D=sun([-.62,.62,.30],(1.,.68,.38),13800.);L.gob(C.c_float(.42),fp(f32(D)));[sph_light((x,G0+2.6,z),.05,(1.,.62,.28),420) for x,z in((-15,3.5),(-15,10.5),(15.4,4),(15.4,10.8))]
def dynA(f):
    d=RN.LOAD(f'{f:03d}');P_=json.loads(str(np.load(f'{HERE}/dong/f{f:03d}.npz')['props']));s=Scn(near=0);truck(s,-4.75,P_['tz']);pl,hd=d['pelvis.m'],d['hand.m'];n=len(pl);t=f/FPS
    for i in range(1,n-3):
        p=hd[2*i+1][:3,3]
        if RN.KEEP and not RN.KEEP(pl[i][:3,3]):continue
        o=pl[i][:3,3];yw=np.arctan2(pl[i][0,2],pl[i][2,2])
        if i%5 in(0,2):q=np.array([o[0]-.30,.78,o[2]+.12]);suitcase(s,q+[0,.02*np.sin(t*20+i),0],PI,['#b8433a','#2f6a8a','#d8a83a','#4a4a52','#cf7f92','#3f7a5a'][i*7%6])
        elif i%5==1:s.add('布',soft(.42,.34,.24,1.4,0,i,.02),['#c0402f','#e8d8b0','#3a5a8a','#6a7a3a'][i%4],T(p[0],p[1]-.24,p[2])@R('y',i))
    s.flush();sph_light((-4.45,2.12,P_['tz']+1.25),.04,(1.,.86,.66),900,0);ren(f'{f:03d}',near=0)
# ================= 泵房
XR,ZR,HR=8.4,5.4,4.2
lev=lambda t:.035+.50*np.clip((t-B0-.15)/9.6,0,1)**.8
def stream(s,t,b,p0,v0,n,seed,sp,sz,lv,T1=1.0,grow=.25):
    """连续喷的水：每一滴有自己的出生时间，任何一刻都能单独算"""
    if t<=b:return
    q=np.random.default_rng(seed);u=q.random(n)*T1;e=t-b+u;cy=np.floor(e/T1).astype(int);a=e-cy*T1;ok=(a<t-b);j=(np.arange(n)+cy*7919)%n;R1=q.normal(size=(n,7))[j]
    v=np.asarray(v0)[None]*(1+R1[:,:1]*.07)+R1[:,1:4]*sp*np.linalg.norm(v0);pw=min(1,(t-b)/grow);v=v*(.55+.45*pw);p=np.asarray(p0)[None]+R1[:,4:7]*.05+v*a[:,None]+np.array([0,-4.9,0])*a[:,None]**2;ok&=(p[:,1]>lv)&(p[:,0]>-XR);p,v,a=p[ok],v[ok],a[ok]
    if not len(p):return
    d=nz(v+np.array([0,-9.8,0])*a[:,None]);q2=np.random.default_rng(seed+1);l=(.05+.15*np.abs(R1[ok,1]%1))[:,None]*np.exp(-a*.5)[:,None];w=sz*(.35+np.abs(R1[ok,2]%1))[:,None];h=nz(np.cross(d,np.array([.3,.8,.5])));g=np.cross(d,h);V=np.stack([p-d*l,p+h*w,p+g*w,p-h*w,p-g*w,p+d*l*.7],1);m=len(p);N_=np.stack([-d,h,g,-h,-g,d],1);tt=np.array([[0,2,1],[0,3,2],[0,4,3],[0,1,4],[5,1,2],[5,2,3],[5,3,4],[5,4,1]]);s.add('沫',Mesh(V.reshape(-1,3),N_.reshape(-1,3),np.zeros((6*m,2)),(np.arange(m)[:,None,None]*6+tt).reshape(-1,3)))
BL=lathe([(0,-.5),(.9,0),(0,.6)],6)
def blobs(s,P,sz):
    n=len(P)
    if n:s.add('沫',Mesh((BL.v[None]*sz[:,None,None]+P[:,None]).reshape(-1,3),np.repeat(BL.n[None],n,0).reshape(-1,3),np.zeros((n*len(BL.v),2)),(BL.t[None]+np.arange(n)[:,None,None]*len(BL.v)).reshape(-1,3)))
def ringf(s,t,b,x,z,R0,n,seed,lv,T1=1.6):
    """落水点往外散的泡沫"""
    if t<=b:return
    q=np.random.default_rng(seed);e=t-b+q.random(n)*T1;cy=np.floor(e/T1);a=e-cy*T1;ok=a<t-b;th=q.random(n)*2*PI+cy*2.4;r_=R0*(.12+(a/T1)**.7*(.4+.9*q.random(n)));sz=(.012+.030*q.random(n)**2)*np.sin(np.clip(a/T1,0,1)*PI)**.6;P=np.stack([x+r_*np.cos(th),0*r_+lv+.004,z+r_*np.sin(th)*.85],-1);ok&=(np.abs(P[:,0])<XR)&(np.abs(P[:,2])<ZR);blobs(s,P[ok],sz[ok])
def carr(s,x,z,ry,lv,h=.12):pass
def room(s):
    """不动的：照样图的泵房，去掉水和漂的东西"""
    import inspect
    src=inspect.getsource(zc.sceneB)
    a=src.index('    spray(s,c0,(6.4');b=src.index('    # 灯');src=src[:a]+src[b:]
    a=src.index('    s.flush();L.grime');src=src[:a]+'    return s\n'
    # 总阀手轮单独画，它要转
    i=src.index('a=np.linspace(0,2*PI,48);s.t(');j=src.index('\n',i);src=src[:i]+src[j:]
    i=src.index("    s.c('干漆',.16,.10,-X+.14,3.75");j=src.index('\n',i);src=src[:i]+src[j+1:]
    src=src.replace("s.b('干漆',.95,2.05,.08,7.75,4.9,-Z+.06,c='#3f6a55')","s.b('黑玻璃',.95,2.05,.05,7.75,4.9,-Z+.03);s.b('干漆',.06,2.05,.9,8.27,4.9,-Z+.45,c='#3f6a55')").replace(".60))*.0","").replace("(80,0,0),(0,0,-60),1,(80,60)),(.16,.13,.12))","(80,0,0),(0,0,-60),1,(80,60)),(.40,.32,.27))")
    # 裂缝和破洞等水喷了才有
    i=src.index("    c0=np.array([-X,2.55,-.55]);");src=src[:i]+'    return s\n';G=dict(zc.__dict__);exec(src,G);s=G['sceneB']()
    # 灯和右边、后面补亮要用的标牌在 zc 里
    X,Z=XR,ZR;s.b('干漆',.95,2.05,.03,7.75,4.9,-Z+.03,c='#0c0f12') if 0 else None;s.pic('字泵房',.01,.01,0,-3,0)
    s.c('干漆',.16,.10,-X+.14,3.75,2.9,rz=PI/2,c='#26262a');s.flush()
def crackg(s,t):
    X=XR;q=np.random.default_rng(6);g=np.clip((t-(B0-1.1))/1.1,0,1)
    if t<B0:
        for i in range(5): # 水先渗出来
            a=i*1.3;s.t('水迹',[(-X+.012,2.6+.2*np.sin(a),-.55+.25*np.cos(a)),(-X+.012,2.3-1.4*min(1,.3+g),-.55+.27*np.cos(a)+.05*np.sin(i))],.035*(.5+.5*g))
    else:
        [s.b('断面',.16+.2*q.random(),.10+.16*q.random(),.12+.2*q.random(),-X+.03,2.55+.55*np.sin(a)*(.8+.4*q.random()),-.55+.48*np.cos(a)*(.8+.4*q.random()),rx=q.random()*3,ry=q.random()*3,c=(.8,.8,.8)) for a in np.linspace(0,2*PI,22)];s.add('黑玻璃',lathe([(0,-.01),(.5,0),(0,.02)],24),None,T(-X+.015,2.55,-.55)@R('z',PI/2))
        for i in range(8): # 砖块飞出来
            u=t-B0;v=np.array([3.5+3*q.random(),1.5*q.random(),q.normal(0,1.2)]);p=np.array([-X,2.55,-.55])+v*u+np.array([0,-4.9*u*u,0]);z_=q.random(3)*6
            if p[1]<.06:
                uu=(v[1]+np.sqrt(v[1]**2+4*4.9*2.5))/9.8;p=np.array([-X,2.55,-.55])+v*uu;p[1]=.06;u=uu
            s.b('砖',.22,.09,.12,*p,rx=z_[0]+u*7,ry=z_[1]+u*5,bv=.006)
    q=np.random.default_rng(16);gr=np.clip((t-(B0-1.2))/1.2,0,1)*(1+.5*np.clip((t-B0)/7,0,1))
    for i in range(9):
        a=i*.7;P=[np.array([-X+.012,2.55+.3*np.sin(a),-.55+.28*np.cos(a)])]
        for j in range(7):a+=q.normal(0,.35);P.append(P[-1]+np.array([0,np.sin(a),np.cos(a)])*(.16+.2*q.random())*gr)
        s.t('黑胶',P,np.linspace(.022,.003,8),seg=5)
    if t>B2-.5:
        g2=np.clip((t-B2+.5)/.5,0,1)
        for i in range(7):
            a=i*.9;P=[np.array([-X+.012,2.2+.12*np.sin(a),3.55+.12*np.cos(a)])]
            for j in range(5):a+=q.normal(0,.35);P.append(P[-1]+np.array([0,np.sin(a),np.cos(a)])*(.12+.16*q.random())*g2)
            s.t('黑胶',P,np.linspace(.018,.003,6),seg=5)
        if t>B2:s.add('黑玻璃',lathe([(0,-.01),(.30,0),(0,.02)],24),None,T(-X+.016,2.2,3.55)@R('z',PI/2))
def dynB(f,t=None):
    t=f/FPS if t is None else t;s=Scn(near=0);X,Z=XR,ZR;lv=lev(t);P_=json.loads(str(np.load(f'{HERE}/dong/f{f:03d}.npz')['props']));th=P_.get('th',0.)
    a=np.linspace(0,2*PI,48);s.t('干漆',np.stack([-3.8+.42*np.cos(a),0*a+1.14,1.55+.42*np.sin(a)],-1),.030,c='#e03a2c');[s.t('干漆',[(-3.8,1.14,1.55),(-3.8+.41*np.cos(e-th),1.14,1.55+.41*np.sin(e-th))],.022,c='#e03a2c') for e in np.arange(5)*2*PI/5+.3]
    # 压力表指针抖着冲过红线
    k=np.clip((t-CUT/FPS)/1.2,0,1);an=np.radians(150-128*k**.7+3*np.sin(t*41)+2*np.sin(t*67)-8*np.clip((t-B0)*3,0,1));g=s.at(-1.5,3.62,-Z+.14);g.t('黑胶',[(-.06*np.cos(an),-.06*np.sin(an),0),(.36*np.cos(an),.36*np.sin(an),0)],.016)
    crackg(s,t);c0=(-X+.05,2.55,-.55);jx=-X+6.4*.80
    stream(s,t,B0,c0,(6.4,1.0,.35),46000,1,.05,.019,lv);stream(s,t,B0,c0,(5.6,.9,.3),16000,2,.15,.012,lv);stream(s,t,B0+.62,(jx,lv,-.25),(.6,3.0,.1),10000,6,.55,.012,lv,.62);ringf(s,t,B0+.62,jx,-.25,2.1,16000,4,lv);ringf(s,t,B0+.9,jx,-.25,4.6,7000,5,lv,3.6)
    stream(s,t,B2,(-X+.05,2.2,3.55),(4.4,.8,-.1),20000,20,.07,.014,lv,.95,.18);ringf(s,t,B2+.55,-X+3.0,3.45,1.4,6000,30,lv)
    for i,(b,yy,zz) in enumerate(((B0+2.2,1.5,-3.9),(B0+4.,3.0,4.6))):stream(s,t,b,(-X+.03,yy,zz),(2.1,.3,0),2600,40+i,.07,.009,lv,.8);ringf(s,t,b+.5,-X+1.1,zz,.55,900,50+i,lv)
    d=RN.LOAD(f'{f:03d}');fo=[(m[0,3],m[1,3],m[2,3]) for m in d['pelvis.m']];ys=lv
    if t>B0+.6: # 脚边溅水
        for i,(x,y,z) in enumerate(fo):
            if y<1.5 and not(z<-3.9 and x>1.7):stream(s,t,B0+.6,(x,lv,z),(0.05,1.5,.05),500 if i else 1100,60+i,.75,.009,lv,.32);ringf(s,t,B0+.6,x,z,.42,700,70+i,lv,.6)
    q=np.random.default_rng(78);N0=130000;px,pz=q.uniform(-X,X,N0),q.uniform(-Z,Z,N0);w=t-B0;wv=np.sin(px*1.1-w*.5+pz*.9+2*np.sin(pz*.8+1+w*.23))+.7*np.sin(px*-1.7+pz*2.3+w*.4+1.5*np.sin(px*1.3-w*.3));am=np.clip((t-B0-1)/2.5,0,1);ln=np.exp(-(wv/.055)**2)*np.exp(-np.hypot(px-jx,pz+.25)*.20)*am;ed=np.exp(-np.minimum(np.minimum(px+X,X-px),np.minimum(pz+Z,Z-pz))/.05)*.8*am;kp=q.random(N0)<np.maximum(ln,ed);blobs(s,np.stack([px,0*px+lv+.010,pz],-1)[kp],(.008+.016*q.random(N0)**2)[kp])
    nu,nv=420,270;a,b=np.meshgrid(np.linspace(-X,X,nu),np.linspace(-Z,Z,nv),indexing='ij');r1=np.hypot(a-jx,b+.25);r2=np.hypot(a+3.,b-.8);A1=np.clip((t-B0-.6)/.8,0,1);fr=np.clip((t-B0-.6)*2.6-r1,0,1);y=lv+.045*A1*fr*np.sin(r1*7.5-w*13)*np.exp(-r1*.33)+.014*A1*np.sin(r2*15-w*15)*np.exp(-r2)+(.003+.020*A1)*np.sin(a*3.1+b*2.2-w*2.1+np.sin(b*1.7+w)*2)+(.002+.014*A1)*np.sin(a*-2.3+b*4.7+w*2.6)+(.001+.006*A1)*np.sin(a*9+b*7-w*4+2*np.sin(a*2));y=np.maximum(y,.012);s.add('水面',sheet(np.stack([a,y,b],-1)))
    # 漂的
    bo=lambda i,o=0:o+lv+.018*A1b*np.sin(t*2.2+i*1.7);A1b=np.clip((t-B0-1)/2,0,1);dr=np.clip(t-B0-1.5,0,20)
    for i,(x,z,c) in enumerate(((2.4,3.3,'#c89a20'),(6.2,2.9,'#2458a0'))):drum(s,x+.05*dr,max(-.0,lv-.24)+.02*A1b*np.sin(t*1.9+i),z+.03*dr,c,1)
    g=s.at(-.2+.09*dr,max(0,bo(1,-.10)),3.7+.02*dr,.30*A1b*np.sin(t*1.7),.6+t*.1,.22*A1b);g.l('塑',[(0,0),(.15,0),(.19,.30),(.20,.31),(.18,.31),(.14,.02),(0,.02)],c='#d04a30',seg=30);carton(s,4.4+.06*dr,max(0,bo(2,-.12)),4.2,.5+.05*dr);carton(s,-5.4+.12*dr,max(0,bo(3,-.13)),3.5-.05*dr,1.2+.1*dr);qq=np.random.default_rng(9)
    for i in range(16):x,z=qq.uniform(-6,7),qq.uniform(1.9,5.);s.at(x+.07*dr*(1-(x/8)**2),bo(i,.016),min(5.2,z+.02*dr),0,qq.random()*6+.06*dr).pic(['启事','报纸'][i%2],.21,.30,0,0,0,rx=-PI/2,n=4,wav=.004)
    for i,(xx,zz,r_) in enumerate(((1.2,2.6,.4),(-1.0,4.6,-.3),(5.4,3.9,1.1))):s.at(xx+.08*dr,max(.03,bo(i+5)),zz,.03*A1b*np.sin(t*2+i),r_+.05*dr).b('木',1.4,.05,.16,0,0,0,c='#b08a5a')
    # 灯：出事前白灯，出事后红灯转，白灯闪几下压暗
    on=t>=B0+.12;ph=(t-B0)*2*PI*.95;r1_=(.30+.70*max(0,np.sin(ph))**1.5) if on else 0;r2_=(.30+.70*max(0,np.sin(ph+2.2))**1.5) if on else 0
    cap=[(0,0),(.10,0),(.10,.12),(.06,.2),(0,.22)];s.l('红灯' if on else '塑',cap,-X+.2,3.75,2.9,rz=-PI/2,seg=24,c=None if on else '#7a1a14');s.l('红灯' if on else '塑',cap,1.0,3.25,-Z+.12,rx=PI/2,seg=24,c=None if on else '#7a1a14')
    fl=1.35 if not on else (.25 if 0<(t-B0-.12)<.10 or .22<(t-B0-.12)<.30 or 0<t-B2<.12 or .2<t-B2<.27 else 1.);s.flush()
    rect_light((-4.6,4.7,1.6),(1.1,0,0),(0,0,.09),(.80,.95,1.),115.*fl);rect_light((.4,4.7,1.6),(1.1,0,0),(0,0,.09),(.80,.95,1.),100.*fl);rect_light((5.2,4.7,.8),(1.1,0,0),(0,0,.09),(1.,.86,.62),105.*fl);rect_light((6,14,16),(4,0,0),(0,2.4,-2.4),(.50,.64,.95),3.2);sph_light((7.6,5.7,-4.6),.06,(1.,.80,.50),900,0)
    if on:sph_light((-X+.75,3.9,2.9),.07,(1.,.10,.05),2300*r1_,0);sph_light((1.0,3.35,-Z+.75),.07,(1.,.10,.05),1500*r2_,0)
    ren(f'{f:03d}',near=0)
def SBt(f):
    k=np.clip((f/FPS-CUT/FPS)/11.5,0,1);k=k*k*(3-2*k);return (0,0,(-.35-.75*k,1.30-.1*k,-.35+.25*k),23.4-3.0*k,.60,.12,27.5,.05,1.75)
def go(f,W,H,spp):
    t0=time.time();sh='A' if f<CUT else 'B'
    if STATE.get('s')!=sh:
        if STATE:os.execv(sys.executable,[sys.executable,_B[0],'f',str(f),*_B[3:]])
        start();basemats();mats2();mat('水迹',c='#2a2622',ro=.08)
        if sh=='A':sceneA()
        else:room(Scn(near=0));L.grime(C.c_float(1.));sky((.09,.11,.14),(.20,.27,.38),0.)
        L.neeall(1);print(L.build(),'场景 %.0f秒'%(time.time()-t0),flush=True);L.freeze();STATE['s']=sh
        if sh=='A':
            fn=f'{HERE}/base_A_{W}.npz'
            if not os.path.exists(fn):e,t,fv,ap,fd,_=cam(A_);np.savez(fn,*shoot(e,t,fv,W,H,int(os.environ.get('BSPP',64)),ap,fd,seed=1))
            d=np.load(fn);STATE['base']=[np.ascontiguousarray(d[f'arr_{i}']) for i in range(5)];STATE['B']=clean(STATE['base'],.32,5)
    t1=time.time()
    if sh=='A':x,r=kuai.frame(A_,lambda:dynA(f),STATE['base'],STATE['B'],W,H,max(8,spp//2));ex=A_[-1];st=1.06
    else:
        S=SBt(f);L.thaw();ready(S,W,H,.62);RN.KEEP=None;dynB(f);L.build_dyn();e,t,fv,ap,fd,ex=cam(S);x=clean(shoot(e,t,fv,W,H,spp,ap,fd,seed=7,mb=6),.55,6);r=1;st=1.06
    cv2.imwrite(f'{HERE}/zhen/{f:04d}.jpg',crisp(film(x,ex*1.02,bloom=.05,sat=st),.8)[...,::-1],[1,96]);print(f'帧 {f} 重画{r*100:.0f}% {time.time()-t1:.0f}秒',flush=True)
if __name__=='__main__':
    os.makedirs(HERE+'/zhen',exist_ok=True);a,b,st,W,H,spp=map(int,_B[2:8])
    for f in range(a,b,st):go(f,W,H,spp)
