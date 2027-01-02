# 《县城丧尸》第一集镜头图：1 大黄炸毛 2 满街人愣住 3 人群炸开
import pai,sys,ren as RN
from pai import *
from jie import SKIPB,Y,car
BF=Y+5.98;BX,BZ0,BZ1=-2.4,-11.48,-9.55
def dog(M,seed=3):
    """大黄：压低身子、龇牙、背毛全竖起来。朝 +z"""
    q=np.random.default_rng(seed);k=Clay();Yl=(*hexc('#bd9560'),1);Cr=(*hexc('#e6d8bc'),1);Dk=(*hexc('#80603c'),1);k_=dict(k=.045,col=Yl)
    k.el((0,.43,.17),(.118,.142,.150),**k_);k.el((0,.44,-.02),(.100,.112,.24),**k_);k.el((0,.44,-.21),(.108,.128,.130),**k_);k.cap((0,.47,.22),(0,.535,.40),.098,.078,k=.04,col=Yl)
    for x in(-1,1):
        k.cap((x*.075,.40,.20),(x*.092,.21,.235),.052,.034,k=.03,col=Yl);k.cap((x*.092,.21,.235),(x*.10,.035,.225),.033,.026,k=.012,col=Yl);k.el((x*.10,.026,.25),(.034,.027,.048),k=.012,col=Cr)
        k.cap((x*.075,.40,-.23),(x*.098,.245,-.17),.066,.044,k=.03,col=Yl);k.cap((x*.098,.245,-.17),(x*.10,.13,-.285),.040,.027,k=.012,col=Yl);k.cap((x*.10,.13,-.285),(x*.10,.03,-.255),.026,.025,k=.010,col=Yl);k.el((x*.10,.026,-.23),(.033,.026,.046),k=.012,col=Cr)
    k.el((0,.40,.27),(.075,.10,.055),k=.03,op=2,col=Cr);k.q[-1].d=.6
    H=T(0,.555,.44)@R('x',.02)@Sc(1.22);h=lambda *p:tuple((H@[*p,1])[:3])
    k.el(h(0,.02,.0),(.083,.076,.088),k=.03,col=Yl);k.cap(h(0,.000,.055),h(0,-.008,.150),.046,.033,k=.022,col=Yl);k.cap(h(0,-.046,.045),h(0,-.098,.122),.030,.020,k=.008,col=Cr)
    for x in(-1,1):
        k.cap(h(x*.030,.050,.055),h(x*.050,.060,.030),.018,.014,k=.012,col=Dk);k.cap(h(x*.052,.062,-.015),h(x*.082,.150,-.075),.036,.007,k=.012,col=Dk);k.el(h(x*.026,-.004,.10),(.020,.018,.05),k=.012,col=Cr)
    k.cap((0,.50,-.31),(0,.63,-.40),.036,.042,k=.02,col=Yl);k.cap((0,.63,-.40),(0,.745,-.36),.042,.020,k=.02,col=Yl)
    m=k.mesh((-.2,-.02,-.50),(.2,.82,.66),.0055)
    put(m,'哑',M,(.62,.62,.62))
    # 毛
    v,n,t=m.v,m.n,m.t;A=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1);N=110000;i=q.choice(len(t),N,p=A/A.sum());b=q.dirichlet([1,1,1],N);p=(v[t[i]]*b[...,None]).sum(1);nn=nz((n[t[i]]*b[...,None]).sum(1));c=(m.c[t[i]]*b[...,None]).sum(1)[:,:3]
    head=(p[:,2]>.40)|(p[:,1]<.09);sp=np.clip(1-np.abs(p[:,0])/.085,0,1)*np.clip((nn[:,1]-.2)/.5,0,1)*(p[:,2]>-.27)*(p[:,2]<.44)*(p[:,1]>.45);tl=(p[:,2]<-.33)&(p[:,1]>.48)
    L_=np.where(head,.010,.024)*(.7+.6*q.random(N))+sp**.6*.150*(.75+.5*q.random(N))+tl*.030*q.random(N);snout=(p[:,2]>.50);L_=np.where(snout,.005,L_)
    back=np.array([0,-.10,-1.]);d=nz(nn*np.where(sp>.05,1.9,np.where(tl,1.6,.55))[:,None]+back*np.where(sp>.05,.35,1)[:,None]+q.normal(0,.16,(N,3)));w=nz(np.cross(d,q.normal(size=(N,3))))*(np.where(sp>.05,.0034,.0026))[:,None]
    tp=p+d*L_[:,None];V=np.stack([p-w,p+w,tp],1);C_=np.ones((N,3,4));g=(.62+.75*q.random((N,1)))*c;g=g*(1-.62*np.clip(sp*1.6,0,1))[:,None];C_[:,:2,:3]=g[:,None]*.62;C_[:,2,:3]=g*1.35
    put(Mesh(V.reshape(-1,3),np.repeat(nn[:,None],3,1).reshape(-1,3),np.zeros((3*N,2)),np.arange(3*N).reshape(-1,3),C_.reshape(-1,4)),'哑',M)
    # 脸
    mm=Clay();mm.cap(h(0,-.040,.055),h(0,-.052,.128),.030,.022,col=(.16,.02,.02,1));put(mm.mesh(np.array(h(0,-.03,.1))-.08,np.array(h(0,-.03,.1))+.08,.003),'哑',M)
    for x in(-1,1):
        put(lathe([(0,-.011),(.008,-.008),(.011,0),(.008,.008),(0,.011)],20),'眼',M@H@T(x*.036,.030,.070),hexc('#150c06'));put(lathe([(0,-.004),(.004,0),(0,.004)],8),'哑',M@H@T(x*.034,.036,.079),(2.5,2.5,2.5))
        for j,(z,l) in enumerate(((.148,.024),(.135,.013),(.122,.013),(.108,.013),(.095,.012))):
            for up,yy in((-1,-.020),(1,-.078)):put(lathe([(.0048,0),(.0036,l*.5),(.0,l)] ,8),'瓷',M@H@T(x*(.017+.012*j/4),yy-.45*(z-.120)*(up>0),z-.004-.024*(up>0))@Sc(1.25)@(R('x',PI) if up<0 else R('x',0)),(1.9,1.85,1.7))
    put(lathe([(0,-.014),(.013,-.010),(.018,0),(.013,.010),(0,.013)],20),'眼',M@H@T(0,.016,.176),hexc('#0c0a09'))
    a=np.linspace(0,2*PI,60);u=nz(np.array([0,.065,.18]));e=nz(np.cross(u,[1,0,0]));put(tube(np.array([0,.505,.305])+np.stack([np.cos(a)],1)*[.098,0,0]+np.sin(a)[:,None]*e*.098,.011,8),'漆木',M,hexc('#b3201c'))
def balcony(s,wet=1):
    """自己家阳台：铁栏杆，晾衣绳，花盆，狗站的旧木凳"""
    g=s.at(BX,BF,0);W,z0,z1=3.9,BZ0,BZ1;zc,d=(z0+z1)/2,z1-z0
    g.b('水泥',W+.12,.16,d+.06,0,-.08,zc+.03,bv=.012);g.b('外墙1',W+.16,.26,.10,0,-.10,z1+.06,bv=.01);rc='#4f6b5e'
    for e in np.linspace(-W/2,W/2,27):g.b('铁漆',.018,.84,.018,e,.46,z1,c=rc,bv=.003)
    for x in(-W/2,W/2):[g.b('铁漆',.018,.84,.018,x,.46,z,c=rc,bv=.003) for z in np.linspace(z0+.1,z1-.13,12)];[g.b('铁漆',.04,.04,d,x,y,zc,c=rc,bv=.006) for y in(.07,.89)]
    for y,h in((.07,.035),(.89,.055)):g.b('铁漆',W+.04,h,.055,0,y,z1,c=rc,bv=.008)
    for x in(-W/2,0,W/2):g.b('铁漆',.045,.95,.045,x,.47,z1,c=rc,bv=.006)
    # 门、棚、墙上
    g.b('漆木',.95,2.1,.07,1.42,1.05,z0+.03,c='#6d4a30');g.b('黑玻璃',.62,.9,.02,1.42,1.45,z0+.075);g.b('漆木',.62,.04,.03,1.42,1.45,z0+.085,c='#6d4a30')
    for e in(-1,1):g.t('铁',[(e*W*.47,2.62,z0+.05),(e*W*.47,2.50,z1-.12)],.016)
    g.b('铁漆',W+.35,.035,d+.35,0,2.72,zc+.05,rx=.07,c='#5f8a78',bv=.004);[g.b('铁漆',.03,.05,d+.33,x,2.735,zc+.05,rx=.07,c='#4f7a68',bv=.004) for x in np.arange(-W/2-.1,W/2+.15,.16)]
    y=2.22;zl=z1-.42;g.t('铁',np.stack([np.linspace(-W/2+.05,W/2-.05,30),y-.05*np.sin(np.linspace(0,PI,30)),0*np.linspace(0,1,30)+zl],-1),.007);[g.t('铁',[(e*(W/2-.05),y,zl),(e*(W/2-.05),2.55,zl)],.010) for e in(-1,1)]
    q=np.random.default_rng(5)
    for i,(x,w,L_,c,k) in enumerate(((1.72,.27,.78,'#4a6f92',0),(1.13,.31,.62,'#cfcabc',1),(.53,.30,.68,'#8a4a40',1))):
        u,v=np.meshgrid(np.linspace(-1,1,110),np.linspace(0,1,130),indexing='ij');hw=np.where((v<.32)&(k==1),1.45-1.0*v,.88+.08*v);p=np.stack([x+u*w*hw*.62,y-.03-v*L_-(np.abs(u)>.72)*(k==1)*.05,zl+.035*np.sin(u*6+i)*v+.02*np.sin(u*13+v*5)+.05*v],-1);import yi as Y_;Y_.texs();p,c_=Y_.liang(p,u,v,c,k==1,i);g.add('斜纹',sheet(p,c=c_));g.b('塑',.014,.07,.02,x-w*.45,y+.0,zl,c='#e0c040');g.b('塑',.014,.07,.02,x+w*.45,y+.0,zl,c='#40a0c0')
    b=g.at(-.12,0,z1-.44);b.b('漆木',1.25,.045,.50,0,.44,0,c='#a4703f',bv=.01);[b.b('漆木',.05,.43,.05,a*.50,.215,c_*.17,c='#8a5a30') for a in(-1,1) for c_ in(-1,1)];b.b('漆木',.95,.04,.03,0,.18,.17,c='#8a5a30')
    pot(s,BX+1.55,BZ1-.30,.42,3,y=BF,flower=1);pot(s,BX+1.15,BZ1-.26,.36,8,'#8a8a88',y=BF);pot(s,BX-1.72,BZ1-.28,.45,12,y=BF,flower=1)
    g.l('塑',[(0,0),(.17,0),(.23,.16),(.24,.17),(.225,.17),(.165,.02),(0,.02)],-1.02,0,z1-1.42,c='#d8506a',seg=32);[g.add('布',soft(.20,.10,.20,1.,0,i,.02),['#e0dccf','#5a7fa8','#c8a040'][i],T(-1.02+.07*(i-1),.13+.03*i,z1-1.42+.05*(i%2))) for i in range(3)]
from guang import pot
def fruits(P,r0,c,q):
    m=lathe([(0,-1),(.6,-.8),(.95,-.3),(.95,.3),(.6,.8),(.12,.95),(0,.9)],10);n=len(P);v=(m.v[None]*(r0*(.85+.3*q.random((n,1,1))))+np.asarray(P)[:,None]);nn=np.repeat(m.n[None],n,0);cc=np.ones((n,len(m.v),4));cc[...,:3]=(hexc(c)*(.7+.6*q.random((n,1))))[:,None];t=(m.t[None]+np.arange(n)[:,None,None]*len(m.v)).reshape(-1,3);return Mesh(v.reshape(-1,3),nn.reshape(-1,3),np.zeros((n*len(m.v),2)),t,cc.reshape(-1,4))
def umb(g,R_,h,c1,c2,n=8):
    a,b=np.meshgrid(np.linspace(0,2*PI,n*8+1),np.linspace(0,1,14),indexing='ij');sc=1-.06*(1-np.cos(a*n))/2*b*2;p=np.stack([np.cos(a)*R_*b*sc,h-.55*b**1.6*R_*.55+0*a,np.sin(a)*R_*b*sc],-1);cc=np.ones(a.shape+(4,));k=(np.floor(a/(2*PI)*n+1e-6).astype(int)%2)[...,None];cc[...,:3]=np.where(k,hexc(c1),hexc(c2));m=sheet(p,c=cc);m=m if m.n[:,1].mean()>0 else sheet(p,c=cc,flip=True);g.add('布',m);g.c('铁',.022,h,0,h/2,0);g.c('水泥',.24,.10,0,.05,0)
def stall(s,x,z,ry,cols,cl,um=None,tip=0,seed=0):
    q=np.random.default_rng(seed);g=s.at(x,Y,z,0,ry);w,d=2.1,.95
    t=g.at(0,.42,.3,1.35) if tip else g;yo=0
    t.b('木',w,.05,d,0,.74,0,c='#b08a5a');[t.t('铁',[(a*w*.42,0,b*.35),(a*w*.42,.72,-b*.35)],.016) for a in(-1,1) for b in(-1,1)]
    u,v=np.meshgrid(np.linspace(-1,1,40),np.linspace(0,1,10),indexing='ij');t.add('布',sheet(np.stack([u*w/2,.77-v*.46,d/2+.012+.03*np.sin(u*17)*v],-1)),cl)
    for i,c in enumerate(cols):
        X=-w/2+(i+.5)*w/len(cols);cw=w/len(cols)-.08;t.b('木',cw,.03,d-.14,X,.785,0,c='#c09a62');[t.b('木',cw,.13,.02,X,.84,e*(d/2-.08),c='#c8a26a') for e in(-1,1)];[t.b('木',.02,.13,d-.14,X+e*cw/2,.84,0,c='#c8a26a') for e in(-1,1)]
        n=70;P=np.stack([X+(q.random(n)-.5)*(cw-.12),.83+.10*q.random(n)+.03,(q.random(n)-.5)*(d-.28)],-1)
        if not tip:g.add('瓷' if i%2 else '哑',fruits(P,.043,c,q))
        else:P=np.stack([X*1.5+q.normal(0,.55,n*1),0*P[:,1]+.04,1.0+np.abs(q.normal(0,.95,n))],-1);g.add('瓷',fruits(P,.043,c,q))
    if um:
        if tip:umb(s.at(x-1.6*np.cos(ry)+.4,Y+.62,z+1.9,1.75,0,.4),1.15,2.0,*um)
        else:umb(g.at(w*.30,0,-.62),1.12,2.45,*um)
    for i in range(2):carton(g,-.7+i*.9+q.random()*.2,0 if not tip else 0,-.85,q.random())
def horns(s,x,z):
    """电线杆和大喇叭"""
    g=s.at(x,Y,z);g.l('水泥',[(.15,0),(.10,7.2),(0,7.25)],seg=20)
    for a,h in((.6,5.7),(2.6,5.7),(4.6,5.55)):
        k=g.at(0,h,0,0,a,0,1.7);k.b('旧铁',.05,.05,.35,0,0,.2);k.l('铁漆',[(.0,-.10),(.07,-.10),(.075,.02),(.09,.10),(.15,.24),(.245,.36),(.26,.365),(.235,.355),(.13,.22),(.06,.08),(0,.06)],0,.0,.38,rx=PI/2,c='#b9bcb4',seg=36)
    [g.b('旧铁',1.5,.06,.06,0,e,0) for e in(6.9,6.4)]
    for o,yy in((-.6,6.95),(-.2,6.95),(.3,6.95),(.65,6.95),(-.5,6.45),(.5,6.45)):
        for ex,ez,ey in((-10.3,1.2,7.6),(12.9,-1.5,8.2)):
            u=np.linspace(0,1,36);g.t('黑胶',np.stack([o+(ex-x)*u,yy+(ey-yy)*u-2.2*u*(1-u),(ez-z)*u+o*.2],-1),.011,seg=5)
def ebike(s,x,z,ry,c,down=0):
    """小电驴"""
    g=s.at(x,Y+.02,z,0,ry) if not down else s.at(x,Y+.22,z,0,ry).at(0,0,0,PI/2-.12)
    for X in(-.50,.55):g.l('黑胶',[(.12,-.045),(.19,-.05),(.215,-.02),(.215,.02),(.19,.05),(.12,.045)],X,.22,0,rx=PI/2,seg=28);g.l('铁',[(0,-.03),(.12,-.03),(.12,.03),(0,.03)],X,.22,0,rx=PI/2,seg=20)
    k=Clay();k.bx((-.36,.46,0),(.28,.15,.13),.06);k.bx((.06,.27,0),(.28,.035,.13),.03,k=.05);k.cap((.36,.30,0),(.30,.86,0),.085,.07,k=.05);k.bx((.36,.58,0),(.035,.22,.17),.03,R('z',.12),k=.03);k.bx((.30,.92,0),(.07,.06,.11),.04,k=.03);k.cap((.52,.36,0),(.38,.42,0),.07,.06,k=.03);g.add('车漆',k.mesh((-.7,.1,-.25),(.7,1.1,.25),.013),c)
    k=Clay();k.bx((-.34,.66,0),(.29,.045,.115),.04);g.add('黑胶',k.mesh((-.7,.55,-.2),(0,.78,.2),.012));g.t('铁',[(.55,.22,0),(.34,.84,0)],.02);g.t('黑胶',[(.24,1.02,-.30),(.31,1.0,0),(.24,1.02,.30)],.015,n=12);[g.t('铁',[(.30,1.0,e*.22),(.30,1.18,e*.27)],.005) for e in(-1,1)];[g.c('黑胶',.045,.02,.30,1.2,e*.28,rz=PI/2) for e in(-1,1)];g.b('旧铁',.30,.24,.28,-.78,.76,0,c='#9a9a94')
def bags(t):
    d=np.load(f'{HERE}/ren_{t:g}.npz');H=d['hand.m'];n=len(H)//2;q=np.random.default_rng(9);bad=t==3
    ms=[]
    for i in range(1,n):
        if i%3!=1 or (bad and i>57):continue
        p=H[2*i+(i%2)][:3,3]
        if p[1]<Y+.35:continue
        c=['#d8d4cc','#c23a30','#d8d4cc','#3f7a4a','#2a2a30'][q.integers(5)];h_=.30;k=Clay();k.el((0,-h_*.72,0),(.11,.135,.075),k=.02);k.cap((0,-h_*.45,0),(0,-.03,0),.06,.012,k=.05);m=k.mesh((-.15,-h_-.12,-.12),(.15,.02,.12),.013);v=m.v;m.v=v+m.n*(.008*np.sin(v[:,[0]]*70+i)*np.sin(v[:,[1]]*50+v[:,[2]]*60));put(m,'塑',T(*p)@R('y',q.random()*6)@(R('x',.9) if bad else R('x',0)),hexc(c))
CAMS={ # 看哪儿 距离 俯角 偏角 视角 光圈 虚化对焦 曝光
 1:((-2.72,BF+1.08,BZ1-.5),13.5,.33,.30,13.2,.045,None,1.12),9:((BX-.02,BF+.95,BZ1-.4),13.5,.33,.30,5.,.02,None,1.12),
 2:((.7,Y+1.6,-2.0),39.,.62,0,29.5,.17,None,1.42),
 3:((.9,Y+1.5,-1.9),37.,.61,.0,29.5,.17,None,1.58)}
def go3(k):
    import guang
    guang.CL=1;RN.BELT=0;SKIPB.add((1,1,2));start();s=Scn(near=1 if k==1 else 0);mat('石砖','石砖',bump=1.6);mat('瓦','灰墙',ro=.9,bump=2.);mat('污',c='#1d1a17',ro=.35);mat('车漆',ro=.35,coat=.6);L.grime(C.c_float(1.))
    for n in('包子铺','小炒','面包房','文具'):mat(n,n)
    jie.outmats();guang.scene(s);balcony(s);bad=k==3
    stall(s,-4.9,.2,PI/2-.05,('#5d3f6e','#e08a20','#4a8a2a'),'#a8322a',('#c8402f','#f0ead8'),bad,1);stall(s,-4.9,3.3,PI/2+.08,('#5a9a30','#d8c23a','#b8402a'),'#2f6a5a',('#2f6f9a','#f0ead8'),0,2);stall(s,4.7,-5.2,-.35,('#e0a030','#6a9a3a'),'#3a5a8a',('#3f8a5a','#f0ead8'),bad,3)
    horns(s,6.7,4.7);ebike(s,-3.2,-4.4,.5,'#d8dcd8',bad);ebike(s,2.4,-7.0,1.4,'#b8352c',0);ebike(s,3.3,-7.1,1.5,'#3f6f9a',bad);ebike(s,-8.6,-1.9,.1,'#e8e4da');ebike(s,3.5,1.9,2.4,'#30343a',1) if bad else ebike(s,8.6,3.2,1.7,'#30343a')
    if bad:
        car(s,3.4,7.2,.42,'#7d231c');paperbits(s,-7,8,-7,8,Y+.01,80,('启事','报纸'));q=np.random.default_rng(4);P=np.stack([q.random(160)*13-6,0*q.random(160)+Y+.04,q.random(160)*12-6.5],-1);[s.add('瓷',fruits(P[i::3],.045,c,q)) for i,c in enumerate(('#d8b040','#e08a20','#4a8a2a'))]
        for i in range(12):g=s.at(q.random()*12-6,Y+.05,q.random()*12-7,0,q.random()*6);g.add('黑胶' if i%2 else '布',soft(.12,.09,.27,1.,0,i,.015),['#d8d4cc','#20242a','#8a3a30'][i%3])
    s.flush();f_=1.3 if bad else 1.;sky((.42*f_,.40*f_,.37*f_),(.74*f_,.82*f_,.96*f_),0.)
    D=nz([-.50,.80,-.36]) if k!=1 else nz([-.46,.62,.62]);c=np.array([0,Y,0])+D*90;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(c,u*1.6,-v*1.6 if np.cross(u,v)@D>0 else v*1.6,(1.,.70,.42) if k==1 else (1.,.66,.36),11500.*(.8 if k==1 else 1));L.gob(C.c_float({1:.35,2:.88,3:.66}[k]),fp(f32(D)))
    for x,z,I in((-1.2,-10.3,700),(-11.5,-4.6,260),(-11.5,2.,260),(14.3,.3,420),(14.3,-6.6,260)):sph_light((x,Y+2.6,z),.05,(1.,.62,.28),I)
    ren(k,near=0,cars=[(3.4,7.2)] if bad else ());bags(k)
    dg=T(BX-.12,BF+.463,BZ1-.44)@R('y',.98) if k==1 else T(BX-.12,BF+.463,BZ1-.44)@R('y',.5 if k==2 else 2.6);dog(dg@Sc(1.16))
    L.neeall(1);print(L.build(),flush=True);t,Di,pt,yw,fv,ap,fd,ex=CAMS[int(os.environ.get('CAM',k))];t=np.array(t);E_=t+Di*np.array([np.sin(yw)*np.cos(pt),np.sin(pt),np.cos(yw)*np.cos(pt)]);a=shoot(E_,t,fv,W_,H_,SP,ap,fd or Di,seed=SEED);out(f'X{k}',a,ex)
if __name__=='__main__':go3(int(sys.argv[1]))
