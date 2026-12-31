# 外头：街、旁边的楼、车、树、电线杆、小卖部
from lou import *
Y=-2*FH-.24
SKIPB=set()
NOPIPE=0
def car(s,x,z,ry,c,flip=0,k=0,y=Y,broken=1):
    """老三厢车/面包车：雕出来的壳，玻璃发黑，落灰"""
    Lc,Wc=(4.4,1.72) if k==0 else (3.9,1.60);cl_=Clay();b=lambda *a,**q:cl_.bx(*a,**q);wc=(1,1,1,1)
    if k==0:
        b((0,.58,0),(Lc/2,.27,Wc/2),.12);b((1.35,.72,0),(.80,.16,Wc/2-.05),.10,k=.10);b((-1.62,.76,0),(.52,.18,Wc/2-.05),.10,k=.10);b((-.15,1.10,0),(.78,.30,Wc/2-.17),.16,R('z',0),k=.22);b((-.15,1.05,0),(1.12,.12,Wc/2-.12),.10,k=.18)
        G_=(.035,.04,.045,.25);cl_.bx((-.17,1.14,0),(.60,.155,2),.05,k=.012,op=2,d=None) if 0 else None
        for q,w in((.22,.33),(-.52,.33)):cl_.add(2,T(q,1.145,0),w,.140,2,.05,k=.010,op=2,col=G_);cl_.q[-1].d=1.
        for q in(.92,-1.16):cl_.add(2,T(q,1.12,0)@R('z',(.95 if q>0 else -.95)),.05,.36,Wc/2-.24,.03,k=.012,op=2,col=G_);cl_.q[-1].d=1.
        for zz in(-.62,.62):cl_.add(0,T(2.17,.68,zz),.10,.085,.17,0,k=.01,op=2,col=(1.6,1.6,1.5,.3));cl_.q[-1].d=1.;cl_.add(2,T(-2.18,.72,zz),.08,.09,.18,.02,k=.01,op=2,col=(.9,.05,.04,.4));cl_.q[-1].d=1.
        wx_=(1.36,-1.32)
    else:
        b((0,.95,0),(Lc/2,.62,Wc/2),.16);b((Lc/2-.25,1.28,0),(.5,.5,Wc),.02,R('z',0),k=.0,op=1,col=(1,1,1,-1)) if 0 else None
        G_=(.035,.04,.045,.25);
        for q,w in((1.12,.42),(.05,.50),(-1.12,.50)):cl_.add(2,T(q,1.24,0),w,.19,2,.05,k=.010,op=2,col=G_);cl_.q[-1].d=1.
        for q in(1.95,-1.95):cl_.add(2,T(q,1.24,0),.10,.22,Wc/2-.14,.04,k=.012,op=2,col=G_);cl_.q[-1].d=1.
        for zz in(-.6,.6):cl_.add(0,T(1.95,.74,zz),.08,.10,.12,0,k=.01,op=2,col=(1.6,1.6,1.5,.3));cl_.q[-1].d=1.
        wx_=(1.25,-1.25)
    for q in wx_:
        for zz in(-1,1):cl_.add(1,T(q,.33,zz*Wc/2-.12)@R('x',PI/2),.37,.37,.24,k=.02,op=1,col=(.06,.06,.06,1.5)) if 0 else cl_.el((q,.36,zz*Wc/2),(.40,.40,.24),k=.02,op=1,col=(.05,.05,.05,1.6))
    for q in(.58,-.34,-1.02) if k==0 else (.62,-.52):cl_.add(2,T(q,.80,0),.004,.42 if k==0 else .6,2,.001,k=.006,op=2,col=(.08,.08,.08,1.4));cl_.q[-1].d=.8
    m=cl_.mesh((-Lc/2-.1,.2,-Wc/2-.1),(Lc/2+.1,1.8,Wc/2+.1),.020);v=m.v;q=np.random.default_rng(int(abs(x*7))+3);dk=m.c[:,0]<.2;C_=hexc(c);cc=np.ones((len(v),4));cc[:,:3]=np.where(dk[:,None],m.c[:,:3],m.c[:,:3]*C_);cc[:,3]=m.c[:,3]
    du=np.clip(m.n[:,1],0,1)*(.45+.35*np.sin(v[:,0]*3.1+x)*np.sin(v[:,2]*4.3)+.2*np.sin(v[:,0]*13)*np.sin(v[:,2]*17))+np.clip(.62-v[:,1],0,1)*.9;du=np.clip(du,0,.75)[:,None];cc[:,:3]=cc[:,:3]*(1-du)+hexc('#8a8272')*du;cc[:,3]=cc[:,3]*(1-du[:,0])+2.1*du[:,0];m.c=cc
    if q.random()<.8:a=np.exp(-((v[:,0]-1.7)**2/.18+(v[:,2]-.5)**2/.12));m.v=v-np.stack([a*.16,a*.13,0*a],1)
    g=s.at(x,y+(1.42 if flip else 0),z,PI if flip else 0,ry,0.06 if flip else 0);g.add('车漆',m)
    for q in wx_:
        for zz in(-1,1):g.l('黑胶',[(.20,-.09),(.30,-.095),(.325,-.07),(.33,0),(.325,.07),(.30,.095),(.20,.09)],q,.33,zz*(Wc/2-.12),rx=PI/2,seg=32);g.l('铁',[(0,-.06),(.06,-.065),(.10,-.05),(.18,-.06),(.205,-.08),(.205,.08),(.18,.06),(.10,.05),(.06,.065),(0,.06)],q,.33,zz*(Wc/2-.12),rx=PI/2,c='#8a8c8e',seg=28)
    for q in(-1,1):g.b('黑胶',.10,.14,Wc-.06,q*(Lc/2+.0),.42,0,bv=.03);g.b('塑',.02,.12,.42,q*(Lc/2+.055),.46,0,c='#2a56a0')
def facade_(s,x,z,w,h,mt,d=9,seed=0,shop=0,lit=()):
    """一栋居民楼：窗、防盗网、空调外机、阳台、晾的衣服、落水管"""
    q=np.random.default_rng(seed+100);g=s.at(x,Y,z);zf=d/2;H_=h;g.add(mt,quad((-w/2,0,zf),(w,0,0),(0,H_,0),1,(w,H_),(q.random()*2,0)));g.add(mt,quad((w/2,0,zf),(0,0,-d),(0,H_,0),1,(d,H_),(3,0)));g.add(mt,quad((-w/2,0,-zf),(0,0,d),(0,H_,0),1,(d,H_),(6,0)));g.add('水泥',quad((-w/2,H_-.5,zf),(w,0,0),(0,0,-d),1,(w,d)));g.b('水泥',w+.3,.18,.3,0,H_,zf);g.b('水泥',.3,.18,d,w/2,H_,0);g.b('水泥',.3,.18,d,-w/2,H_,0);g.add('水泥',quad((w/2,0,-zf),(-w,0,0),(0,H_,0),1,(w,H_)))
    cols=int(w/3.0);n=int(H_/3.0)
    for i in range(cols):
        X=-w/2+w*(i+.5)/cols;bal=(i%3==1)
        for j in range(1 if shop else 0,n):
            yb=j*3.0+.95
            if yb+1.5>H_:break
            li=(i,j) in lit;W=1.55 if not bal else 2.0
            if bal and j>0 and (seed,i,j) not in SKIPB:
                g.b('水泥',2.5,.12,1.1,X,yb-1.0,zf+.55,bv=.01);g.b(mt,2.5,.95,.08,X,yb-.48,zf+1.06,bv=.01);[g.b(mt,.08,.95,1.1,X+e*1.21,yb-.48,zf+.55,bv=.01) for e in(-1,1)];
                if q.random()<.6: # 封了的阳台
                    [g.b('铁漆',.05,1.45,.05,X+e*.6,yb+.72,zf+1.06,c='#8f9a94',bv=.004) for e in(-2,-1,0,1,2)];[g.b('铁漆',2.5,.05,.05,X,yb+e,zf+1.06,c='#8f9a94',bv=.004) for e in(.02,.95,1.42)];g.b('水泥',2.6,.07,1.25,X,yb+1.50,zf+.60,bv=.01)
                    [g.b('黑玻璃',.55,.9,.01,X+e*.6,yb+.48,zf+1.05) for e in(-1.5,-.5,.5,1.5) if q.random()<.72]
                else:
                    g.t('铁',[(X-1.1,yb+1.25,zf+.9),(X+1.1,yb+1.25,zf+.9)],.012)
                    for e in range(4):
                        if q.random()<.75:u,v=np.meshgrid(np.linspace(-1,1,14),np.linspace(0,1,14),indexing='ij');ww=.18+.1*q.random();g.add('布',sheet(np.stack([X-.8+e*.5+u*ww,yb+1.24-v*(.5+.35*q.random()),zf+.9+.04*np.sin(u*4+v*3+e)],-1)),['#a8433a','#d8d2c2','#3f5f86','#7a8a5a','#c79a3a'][q.integers(5)])
            g.b('黑玻璃',W,1.42,.02,X,yb+.71,zf+.03) if not li else g.b('窗亮',W,1.42,.02,X,yb+.71,zf+.03)
            for e in(-W/2,0,W/2):g.b('铁漆',.06,1.48,.09,X+e,yb+.71,zf+.05,c='#5f6d66',bv=.004)
            for e in(0,.98,1.42):g.b('铁漆',W+.06,.06,.09,X,yb+e,zf+.05,c='#5f6d66',bv=.004)
            g.b('水泥',W+.3,.08,.28,X,yb-.06,zf+.12,bv=.008);g.b('水泥',W+.3,.10,.42,X,yb+1.62,zf+.20,bv=.008)
            if li:u,v=np.meshgrid(np.linspace(0,1,20),np.linspace(0,1,8),indexing='ij');g.add('花布',sheet(np.stack([X-W/2+u*W*.42,yb+1.4-v*1.35,zf+.045+.012*np.sin(u*30)],-1)))
            if q.random()<.25 and not li:g.b('木',W*1.1,.18,.03,X,yb+.5,zf+.12,rz=.12,c='#b0906a');g.b('木',W*1.1,.18,.03,X,yb+.95,zf+.12,rz=-.08,c='#a08060')
            if not bal and q.random()<.62: # 防盗网
                cx=W+.25;[g.b('旧铁',.018,1.6,.018,X-cx/2+cx*e/12,yb+.75,zf+.48,bv=.002,c='#d0c0b0') for e in range(13)];[g.b('旧铁',cx,.022,.022,X,yb+e,zf+.48,bv=.002) for e in(-.05,.5,1.0,1.55)];[g.b('旧铁',.018,.018,.45,X+a*cx/2,yb+e,zf+.25,bv=.002) for a in(-1,1) for e in(-.05,.5,1.0,1.55)]
                for e in range(3):
                    if q.random()<.5:g.l('瓷',[(0,0),(.08,0),(.11,.16),(.10,.16),(0,.14)],X-.5+e*.45,yb-.04,zf+.33,c='#8a4a34',seg=16);[g.t('叶',[(X-.5+e*.45,yb+.10,zf+.33),(X-.5+e*.45+q.normal(0,.12),yb+.35+q.random()*.2,zf+.33+q.normal(0,.08))],.008,seg=4) for _ in range(7)]
            if q.random()<.55 and (seed,i,j) not in SKIPB: # 空调外机
                ax,ay=X+W/2+.55,yb-.35
                if ax<w/2-.4:g.b('塑',.80,.56,.30,ax,ay,zf+.24,c='#c9c7ba',bv=.02);g.c('黑胶',.21,.01,ax-.12,ay,zf+.392,rx=PI/2);[g.t('铁',[(ax-.12+.05*e*np.cos(a),ay+.05*e*np.sin(a),zf+.40) for a in np.linspace(0,2*PI,20)],.003,seg=4) for e in(1,2,3,4)];[g.b('旧铁',.03,.03,.5,ax+e,ay-.30,zf+.22) for e in(-.3,.3)];NOPIPE or g.t('塑',[(ax+.38,ay,zf+.2),(ax+.5,ay+.1,zf+.06),(ax+.45,ay+.8,zf+.03),(ax+.1,ay+1.2,zf+.02)],.022,c='#d0ccba',n=12);g.pic('锈',.14,.5+q.random()*.8,ax,ay-.75,zf+.004,c=(.5,.42,.36,1)) if 0 else None
        if i%2==0:X2=X+w/cols/2-.12;g.t('铁漆',[(X2,0,zf+.09),(X2,H_-.3,zf+.09)],.055,c='#8a8c82',seg=10)
    if shop:
        g.b('水泥',w,.25,1.5,0,3.0,zf+.75);g.pic('小卖部',5.6,1.12,-w/2+3.6,3.60,zf+.30,wav=.004,n=8);g.b('铁漆',5.7,1.2,.2,-w/2+3.6,3.60,zf+.18,c='#6a2a22')
        for i in range(int(w/3.1)):
            X=-w/2+1.75+i*3.05;up=.9 if i==0 else 0.;[g.b('铁漆',2.7,.085,.02,X,.05+up+e*.092,zf+.10+.012*(e%2),c=['#8f9a9a','#7f8c86','#9a8f7a'][i%3],bv=.004) for e in range(int((2.6-up)/.092))];[g.b('水泥',.3,2.9,.35,X+a*1.5,1.45,zf+.1) for a in(-1,1)]
    g.b('水泥',w+1.2,.22,1.2,0,.11,zf+.6)
    if h<21.5:g.l('铁漆',[(0,0),(.9,0),(.92,.6),(.9,1.6),(0,1.8)],2,H_+.1,-1,c='#8d9894')
def tree(s,x,z,h=7.5,seed=0,leafn=9000,dead=0,y=Y):
    q=np.random.default_rng(seed);tips=[]
    def br(p,d,L,r_,lv):
        n=6;P=[p];dd=d
        for i in range(n):dd=nz(dd+q.normal(0,.13+.03*lv,3)+np.array([0,.05*(lv>0),0]));P.append(P[-1]+dd*L/n)
        s.t('树皮',P,np.linspace(r_,r_*.62,n+1),seg=10 if lv<2 else 5,n=0)
        if lv>=4:tips.append(P[-1]);tips.append(P[3]);return
        for _ in range(3 if lv<3 else 2):a=nz(dd+q.normal(0,.62,3)+np.array([0,.12,0]));br(P[-1] if q.random()<.6 else P[4],a,L*(.68+.14*q.random()),r_*.60,lv+1)
    br(np.array([x,y,z],float),np.array([0,1.,0]),h*.36,.17,0);tips=np.array(tips)
    if leafn:
        k=q.integers(len(tips),size=leafn);c=tips[k]+q.normal(0,.36,(leafn,3));e1=nz(q.normal(0,1,(leafn,3)));e2=nz(np.cross(e1,q.normal(0,1,(leafn,3))+[0,1.5,0]));sz=(.045+.05*q.random(leafn))[:,None];v=np.stack([c-e1*sz-e2*sz*.55,c+e1*sz-e2*sz*.55,c+e1*sz+e2*sz*.55,c-e1*sz+e2*sz*.55],1);nn=np.repeat(np.cross(e1,e2)[:,None],4,1);uv=np.tile(np.array([[0,0],[.1,0],[.1,.1],[0,.1]])[None],(leafn,1,1));t_=(np.arange(leafn)[:,None]*4+np.array([0,1,2,0,2,3])).reshape(-1,3);cc=np.ones((leafn,4,4));cc[...,:3]=(np.array([[1,1,.8]])*(.5+.9*q.random((leafn,1))))[:,None];s.add('叶',Mesh(v.reshape(-1,3),nn.reshape(-1,3),uv.reshape(-1,2),t_,cc.reshape(-1,4)))
def pole(s,x,z,tr=0):
    g=s.at(x,Y,z);g.l('水泥',[(.17,0),(.11,9.2),(0,9.25)],seg=20);[g.b('旧铁',1.9,.07,.07,0,e,0) for e in(8.8,8.1)];[g.l('瓷',[(.02,0),(.045,.02),(.03,.05),(.05,.07),(.03,.10),(0,.12)],e,8.84,0,c='#7a4a34',seg=12) for e in(-.85,-.3,.3,.85)]
    if tr:g.b('铁漆',1.0,1.1,.7,0,6.4,.45,c='#7d8a84',bv=.03);[g.b('铁漆',.9,.9,.03,0,6.4,.82+.05*e,c='#76827c') for e in range(4)];g.b('旧铁',1.4,.08,1.1,0,5.8,.4)
def wires(s,a,b,n=4,sag=.9):
    for i in range(n):o=(-.85,-.3,.3,.85)[i%4];h=8.95-(i//4)*.7;u=np.linspace(0,1,40);P=np.stack([a[0]+o+(b[0]-a[0])*u,Y+h-4*sag*u*(1-u)*(1+.12*i),a[1]+(b[1]-a[1])*u],-1);s.t('黑胶',P,.013,seg=5)
def street(s):
    s.add('街',quad((-32,Y,20),(64,0,0),(0,0,-34),1,(64,34)));s.add('水泥',quad((-140,Y-.03,60),(280,0,0),(0,0,-200),1,(280,200)),(.32,.32,.33))
    # 人行道、路沿、台阶
    s.add('铺路砖',quad((-32,Y+.15,3.6),(64,0,0),(0,0,-3.6),1,(64,3.6)));
    for i in range(64):s.b('水泥',.985,.17,.16,-31.5+i,Y+.08,3.66,bv=.02,wear=1.4,c=(.9+.3*r.random(),)*3,ry=(r.random()-.5)*.01)
    s.b('水泥',3.4,.14,1.0,-4.6,Y+.22,.5,bv=.01)
    q=np.random.default_rng(8)
    rubble(s,-8.5,8.6,.1,2.9,Y+.15,520,.10);rubble(s,-9,9,.0,3.4,Y+.15,900,.035,('断面','砖','灰墙'));rubble(s,-30,30,4,17,Y,420,.05,('断面','砖','木'))
    for i in range(9):x=-7+q.random()*14;b=box(.9+q.random(),.20,.5+q.random()*.5,.02,1);b.v=b.v+q.normal(0,.012,b.v.shape);s.add('断面',b,None,T(x,Y+.30,.6+q.random()*1.4)@R('z',q.normal(0,.35))@R('x',q.normal(0,.4))@R('y',q.random()*3));[s.t('旧铁',[(x,Y+.35,1.2),(x+.3*q.normal(),Y+.6+.3*q.random(),1.4+.2*q.normal()),(x+.5*q.normal(),Y+.8+.4*q.random(),1.5+.3*q.normal())],.008,n=8,seg=5) for _ in range(3)]
    ashpile(s,[(16,9),(6,6.5),(-2,3.5),(-5,1.9)],.75,.085,Y,2,n=3.);ashpile(s,[(-4.9,2.2),(-4.7,.6)],.5,.05,Y+.20,4,n=1.5)
    paperbits(s,-22,22,3,17,Y,190,('报纸','启事'));paperbits(s,-22,22,.6,3.4,Y+.15,60,('报纸','启事'))
    # 车
    car(s,9.5,6.2,.3,'#7d2f2a');car(s,14.5,8.5,-.6,'#3f5468',k=1);car(s,-13.5,4.9,1.3,'#a8a69c',flip=1);car(s,-20.5,9.8,.15,'#c9c4b4',k=1);car(s,21,12.2,2.8,'#26332f');car(s,7.4,12.6,PI+.25,'#6d6f66')
    # 树、花坛
    for i,(x,z,h,l,sd) in enumerate(((-13.2,1.9,8.0,8000,3),(13.4,1.8,7.6,9500,8),(19.5,2.4,7.5,8000,15),(-24,1.8,9,9000,21),(28,2.,8,8000,30))):
        tree(s,x,z,h,sd,l);[s.b('水泥',1.5 if a%2 else .14,.24,.14 if a%2 else 1.5,x+(0,.0,0,0)[a]+(.68 if a==0 else -.68 if a==2 else 0),Y+.27,z+(.68 if a==1 else -.68 if a==3 else 0),bv=.02) for a in range(4)]
    for i in range(1500):
        x=q.random()*60-30;z=q.random()*14+.6;s_=.05+.05*q.random();
        if i<900 or abs(x)>9:s.add('叶',quad((-s_,0,-s_*.6),(0,0,s_*1.2),(2*s_,0,0),1,(.1,.1)),(1.5+q.random(),1.1+.5*q.random(),.5),T(x,Y+(.165 if z<3.6 else .012),z)@R('y',q.random()*6)@R('x',q.normal(0,.2)))
    # 电线杆、路灯
    for x,z,t_ in((-15.5,3.0,1),(15.8,3.0,0),(46,3.,0),(-46,3,0)):pole(s,x,z,t_)
    for a,b in(((-46,3),(-15.5,3)),((15.8,3),(46,3)),((-15.5,3),(-34,40)),((15.8,3),(38,44))):wires(s,a,b,6)
    for i in range(4):s.t('黑胶',np.stack([np.linspace(-15.5,-8.2,20),Y+7.6+.2*i-1.2*np.sin(np.linspace(0,PI,20))*(1+.2*i)+np.linspace(0,2.5,20),np.linspace(3,-.6,20)],-1),.011,seg=5)
    for x,z,f in((-16,8.4,1),(17.5,17,-1),(26,4.2,1)):
        g=s.at(x,Y,z);g.l('铁漆',[(.12,0),(.12,.5),(.08,.55),(.05,6),(0,6)],c='#4d5a56',seg=16);g.t('铁漆',[(0,5.9,0),(.15*f,6.3,0),(.7*f,6.45,0),(1.3*f,6.40,0)],.032,c='#4d5a56',n=16);g.l('铁漆',[(.05,.16),(.12,.10),(.24,-.03),(.235,-.04),(0,.03)],1.35*f,6.32,0,c='#5d6a66',seg=24)
    # 垃圾桶、垃圾袋、路障、牌子、自行车
    for x,z,a,c in((10.2,2.6,.1,'#2f5a44'),(11.0,2.75,-.2,'#2f5a44'),(-9.6,2.9,.4,'#35506a')):
        g=s.at(x,Y+.15,z,0,a);k=Clay();k.bx((0,.52,0),(.27,.44,.29),.04);k.bx((0,.98,.0),(.30,.035,.33),.02,k=.01);g.add('塑',k.mesh((-.36,0,-.4),(.36,1.1,.4),.018),c);[g.c('黑胶',.10,.06,e*.26,.10,-.25,rz=PI/2) for e in(-1,1)]
    for i in range(14):x,z=(9.2+q.random()*3.2,2.0+q.random()*1.6) if i<9 else (-10.5+q.random()*1.8,2.2+q.random()*1.3);m=soft(.6,.45,.55,1.2,0,i,.03);m.v=m.v+m.n*(.02*np.sin(m.v[:,[0]]*31+i)*np.sin(m.v[:,[2]]*27));s.add('塑',m,['#15171a','#1b1c20','#3a4a3a'][i%3],T(x,Y+.34,z)@R('y',i))
    for i in range(4):
        g=s.at(-6.5+i*2.15+.2*q.normal(),Y,17.0+.3*q.normal(),0,q.normal(0,.15),(PI/2-.1 if i==2 else 0));[g.b('木',1.9,.18,.03,0,e,.0,c=c,bv=.004) for e,c in((.95,'#d8d2c0'),(.62,'#a8281e'))];[g.b('木',.07,1.2,.05,a*.8,.55,b*.22,rx=b*.35,c='#b08a5a') for a in(-1,1) for b in(-1,1)]
    s2=s.at(0,Y+.15,0);bike(s2,12.9,0,2.9,.3,.02,'#3a2a20');g=s.at(-18.2,Y+.06,6.8,PI/2,0,.7);bike(g,0,0,0,0,0,'#2a3a4a')
    # 楼
    facade_(s,-24,-14,13,17,'外墙1',seed=1,lit=((3,2),));facade_(s,22,-12,12.4,21,'外墙2',seed=2,shop=1,lit=());facade_(s,-9,-30,16,25,'外墙3',seed=3);facade_(s,13,-34,18,20,'外墙1',seed=4);facade_(s,-38,-26,16,24,'外墙2',seed=5);facade_(s,40,-24,16,26,'外墙3',seed=6)
    s.pic('标语',11.,1.1,-24,Y+5.75,-9.40,wav=.05,n=40);s.pic('楼号',1.2,1.2,-29.2,Y+11.5,-9.45,n=4)
def outmats():mat('树皮','断面',c='#6a5442');mat('窗亮',c='#e8b060',ro=.6,e=tuple(np.array([1.,.55,.2])*1.6))
