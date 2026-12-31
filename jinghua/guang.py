# 《回家》的街：照《临江事变》那种俯看沙盘
from jie import *
q0=np.random.default_rng(4)
def pot(s,x,z,h=.55,seed=0,c='#9a5236',y=Y,flower=0):
    q=np.random.default_rng(seed+9);r_=.16+.08*q.random();s.l('哑',[(0,0),(r_*.7,0),(r_,r_*1.5),(r_*1.12,r_*1.5),(r_*1.12,r_*1.75),(r_*.95,r_*1.75),(0,r_*1.6)],x,y,z,c=c,seg=24);n=260;d=nz(q.normal(size=(n,3))*[1,.8,1]+[0,.7,0]);p=np.array([x,y+r_*1.7,z])+d*(h*(.35+.65*q.random((n,1)))*[.8,1.,.8]);leaves(s,p,.06,q,(1.3,1.5,.8));[s.t('叶',[(x,y+r_*1.6,z),tuple(p[i])],.006,seg=4) for i in range(18)]
    if flower:
        for i in range(24):s.add('哑',box(.05,.05,.05,.02,1),['#d8608a','#e8a0b0','#e2c040'][seed%3],T(*(p[i]+[0,.05,0])))
def leaves(s,c,sz,q,col=(1.3,1.45,.7)):
    n=len(c);e1=nz(q.normal(size=(n,3)));e2=nz(np.cross(e1,q.normal(size=(n,3))+[0,1.5,0]));z=(sz*(.6+.8*q.random(n)))[:,None];v=np.stack([c-e1*z,c-e2*z*.5,c+e1*z,c+e2*z*.5],1);cc=np.ones((n,4,4));cc[...,:3]=(np.array([col])*(.45+1.1*q.random((n,1))))[:,None];s.add('叶',Mesh(v.reshape(-1,3),np.repeat(np.cross(e1,e2)[:,None],4,1).reshape(-1,3),np.tile([[0,.05],[.05,0],[.1,.05],[.05,.1]],(n,1)),(np.arange(n)[:,None]*4+np.array([0,1,2,0,2,3])).reshape(-1,3),cc.reshape(-1,4)))
def tree2(s,x,z,h,R_,seed,n=15000):
    q=np.random.default_rng(seed);tree(s,x,z,h,seed,0);k=9;C_=np.array([x,Y+h*.86,z])+q.normal(size=(k,3))*[R_*.42,R_*.26,R_*.42];d=nz(q.normal(size=(n,3)));i=q.integers(k,size=n);leaves(s,C_[i]+d*R_*.52*(.55+.5*q.random((n,1)))*[1,.75,1],.085,q,(1.9,2.0,.75))
def awning(g,w,y,z,d,c1,c2='#efe6d2',ns_=9):
    n=ns_*8;a,b=np.meshgrid(np.linspace(0,1,n*2),np.linspace(0,1,16),indexing='ij');yy=y-b*.55-.04*np.sin(b*PI)-(b>.93)*.16;zz=z+np.minimum(b/.93,1)*d;cc=np.ones(a.shape+(4,));k=(np.floor(a*ns_*2).astype(int)%2)[...,None];cc[...,:3]=np.where(k,hexc(c1),hexc(c2));p=np.stack([(a-.5)*w,yy+.02*np.abs(np.sin(a*ns_*PI))*(b>.93),zz],-1);m=sheet(p,c=cc);g.add('布',m if m.n[n*16+3][1]>0 else sheet(p,flip=True,c=cc));[g.t('铁',[(e*w/2,y-.55,z+d*.95),(e*w/2,y-1.0,z+.02)],.018) for e in(-1,1)]
def shop(s,x,z,ry,w,sign,c1,c2='#efe6d2',kind=0,seed=0):
    g=s.at(x,Y,z,0,ry);d=2.4;H_=3.0;q=np.random.default_rng(seed);wc='#5a3f2c' if kind else '#2f4640'
    g.b('水泥',w,.12,d,0,.06,-d/2);g.b('木',w,.1,d,0,H_,-d/2,c='#b89a78');g.add('灰墙',quad((-w/2,0,-d),(w,0,0),(0,H_,0),1,(w,H_)),(.95,.80,.60));[g.b('水泥',.32,H_+.5,.4,e*(w/2),(H_+.5)/2,-.05,c='#b8ac98') for e in(-1,1)];g.b('水泥',w+.3,.14,.6,0,H_+.5,-.1,c='#b8ac98');g.b('灰墙',.1,H_,d,-w/2,H_/2,-d/2);g.b('灰墙',.1,H_,d,w/2,H_/2,-d/2)
    g.b('漆木',w-.3,.62,.12,0,H_+.12,.05,c=wc);g.pic(sign,3.0,.65,0,H_+.12,.115,n=6);awning(g,w-.2,H_-.12,.1,1.25,c1,c2,int(w*1.6))
    for i in range(int(w/1.15)):shelf(g,-w/2+.75+i*1.12,-d+.25,0,1.0,2.0,.35,y=.12)
    n=int(w/.95);op=n//2
    for i in range(n+1):
        X=-w/2+.2+(w-.4)*i/n;g.b('漆木',.07,2.4,.08,X,1.3,0,c=wc)
        if i<n and i!=op:
            g.b('漆木',(w-.4)/n,.55,.06,X+(w-.4)/n/2,.35,0,c=wc);[g.b('漆木',(w-.4)/n,.05,.06,X+(w-.4)/n/2,e,0,c=wc) for e in(1.35,1.9,2.45)];g.b('漆木',.035,1.8,.05,X+(w-.4)/n/2,1.55,0,c=wc);
            if q.random()<.7:g.pic('启事',.24,.336,X+(w-.4)/n/2+.1,1.25,.05,rz=q.normal(0,.08),curl=.01,n=8)
    g.b('漆木',w*.42,.95,.55,-w*.22,.55,.62,c='#9a7048');[g.l('木',[(0,0),(.17,0),(.19,.05),(.19,.15),(.17,.17),(0,.19)],-w*.38+i*.42,1.03+.17*j,.62,c='#d8b480',seg=24) for i in range(4) for j in range(2-(i%2))];[g.add('哑',soft(.16,.10,.16,1.,0,i,.02),'#e0b070',T(-w*.05+.16*(i%4),1.08+.08*(i//4),.55)) for i in range(8)]
def tipped(s,x,z,a,c):g=s.at(x,Y+.02,z,PI/2-.1,0,a);chair(g,0,0,0,c=c)
def wall_b(s,x,z,ry,w,h,mt,seed):facade_(s.at(x,0,z,0,ry),0,-4.5,w,h,mt,seed=seed)
def roof(s,x,y,z,w,d,h,ry=0,seed=0,two=1):
    """小青瓦/红瓦屋面：一垄一垄，一片压一片"""
    q=np.random.default_rng(seed);g=s.at(x,y,z,0,ry);L_=np.hypot(d,h);nu,nv=int(w/.045),int(L_/.045);a,b=np.meshgrid(np.linspace(0,w,nu),np.linspace(0,L_,nv),indexing='ij');cw,ch=.20,.24;i,j=np.floor(a/cw).astype(int),np.floor(b/ch).astype(int);f=(a/cw)%1;up=.055*np.abs(np.sin(np.pi*f))**.8+.030*(1-((b/ch)%1))+.012*q.random((i.max()+1,j.max()+1))[i,j];tn=q.random((i.max()+1,j.max()+1))[i,j]
    c=np.ones(a.shape+(4,));c[...,:3]=hexc('#744637')*(.38+.95*tn)[...,None]*(.35+.65*np.abs(np.sin(np.pi*f))**.5)[...,None]
    for sg in((1,-1) if two else (1,)):
        t=b/L_;p=np.stack([a-w/2,h*(1-t)+up,sg*(t*d+up*.4)],-1);m=sheet(p,np.stack([a,b],-1),c=c);m=m if m.n[:,1].mean()>0 else sheet(p,np.stack([a,b],-1),c=c,flip=True);g.add('瓦',m)
    g.b('水泥',w+.1,.16,.22,0,h+.06,0,c='#8a8478')
    if two:[g.add('灰墙',Mesh([[e*w/2,0,-d],[e*w/2,h,0],[e*w/2,0,d]],[[e,0,0]]*3,[[0,0],[d,h],[2*d,0]],[[0,1,2]] if e<0 else [[0,2,1]]),(.6,.56,.5)) for e in(-1,1)]
def tank(s,x,y,z):s.l('铁',[(0,0),(.55,0),(.57,.05),(.57,.35),(.59,.37),(.57,.39),(.57,.75),(.59,.77),(.57,.79),(.57,1.15),(.45,1.3),(.12,1.38),(0,1.38)],x,y+.35,z,c='#a8acac',seg=48);[s.b('旧铁',.05,.4,.05,x+a*.4,y+.2,z+b*.4) for a in(-1,1) for b in(-1,1)]
def vine(s,x,y,z,w,h,seed,ax='x'):
    q=np.random.default_rng(seed);n=int(900*w);u=q.random(n)*w-w/2;dr=h*(.25+.75*np.abs(np.sin(u*2.3+seed))*q.random(n));o=.05+.16*q.random(n);P=np.stack([x+u,y-dr*q.random(n),z+o],-1) if ax=='x' else np.stack([x+o*(1 if x<0 else -1),y-dr*q.random(n),z+u],-1);leaves(s,P,.075,q,(1.35,1.5,.6))
def extra(s):
    roof(s,-1.2,Y+3.62,-10.4,6.7,1.5,.75,0,1);
    for x,z,l in((-11.6,-4.6,5.8),(-11.6,2.,5.8),(14.4,.3,6.),(14.4,-6.6,5.8)):roof(s,x,Y+3.62,z,l,1.5,.7,PI/2,int(abs(z*7))+3)
    vine(s,-1.2,Y+3.6,-9.0,6.4,.9,1);vine(s,-10.2,Y+3.7,-7.6,2.6,2.4,2,'z');vine(s,-10.2,Y+3.7,-1.2,1.6,2.8,3,'z');vine(s,13.0,Y+3.7,-3.2,1.6,2.6,4,'z');vine(s,-6.2,Y+7.5,-11.2,2.2,3.6,5)
    # 近处：压在画面下边的屋顶、树冠、水塔
    for x,z,w,d,h,sd in((-12.5,14.4,9,2.6,1.5,21),(-3.2,15.0,8.4,2.6,1.4,22),(6.2,14.6,8.8,2.6,1.6,23),(15.5,14.9,8.6,2.6,1.4,24)):s.b('外墙3',w-.4,4.2,2*d-.5,x,Y+2.1,z,bv=.01);roof(s,x,Y+4.1,z,w,d,h,0,sd)
    tank(s,10.9,Y+4.4,13.4);tank(s,-7.9,Y+4.4,13.6);CL!=2 and (s.b('水泥',.7,1.3,.6,1.2,Y+5.2,14.0),s.b('水泥',.9,.12,.8,1.2,Y+5.9,14.0))
    for x,z,R_,sd in((-7.6,11.9,1.5,41),(1.9,12.1,1.3,42),(11.7,11.8,1.6,43),(-16.5,11.6,1.7,44)):
        if CL==2 and x==1.9:continue
        q=np.random.default_rng(sd);n=8000;d=nz(q.normal(size=(n,3)));C_=np.array([x,Y+3.7,z])+q.normal(size=(8,3))*[R_*.5,R_*.25,R_*.35];leaves(s,C_[q.integers(8,size=n)]+d*R_*.5*(.55+.5*q.random((n,1)))*[1,.75,1],.085,q,(1.9,2.0,.7));s.c('木',.12,3.4,x,Y+1.7,z,c='#6a5a4a')
    for x0,x1,z,y in((-10.2,-7.6,-9.6,6.4),(-4.2,.4,-9.7,6.6))[:1 if CL else 2]:
        s.t('铁',[(x0,Y+y,z),(x1,Y+y,z)],.015);
        for i in range(5):u,v=np.meshgrid(np.linspace(-1,1,16),np.linspace(0,1,16),indexing='ij');s.add('布',sheet(np.stack([x0+.4+i*(x1-x0-.7)/4+u*.24,Y+y-v*(.6+.2*(i%2)),z+.05*np.sin(u*4+v*3+i)],-1)),['#d8d2c2','#a8433a','#5f7f9a','#e2dccb','#c79a3a'][i])
    q=np.random.default_rng(12)
    rubble(s,-7,7,-8.5,5.4,Y,420,.022,('断面','砖','灰墙'));paperbits(s,-12,16,5.9,10.8,Y-.11,40)
    for i in range(16):x,z=q.random()*24-11,q.random()*13-8;k=.3+.9*q.random();n=60;a=np.linspace(0,2*PI,n);r_=k*(1+.25*np.sin(a*3+i)+.15*np.sin(a*7+2*i));P=[[x,Y+.012,z]]+[[x+r_[j]*np.cos(a[j]),Y+.012,z+.6*r_[j]*np.sin(a[j])] for j in range(n)];s.add('污',Mesh(P,[[0,1,0]]*(n+1),np.array(P)[:,[0,2]],[[0,j+2 if j+2<=n else 1,j+1] for j in range(n)])) if i%4==0 else None
CL=0
def scene(s):
    extra(s)
    s.add('水泥',quad((-60,Y-.12,40),(120,0,0),(0,0,-110),1,(120,110)),(.36,.36,.40));s.add('石砖',quad((-7,Y,5.6),(14.2,0,0),(0,0,-14.6),1,(14.2,14.6)));s.add('石砖',quad((-14,Y+.02,5.6),(6.85,0,0),(0,0,-14.6),1,(6.85,14.6),(.4,.9)),(.80,.80,.84));s.add('石砖',quad((10.2,Y+.02,5.6),(9,0,0),(0,0,-30),1,(9,30),(.4,.9)),(.82,.8,.8));s.add('水泥',quad((7.4,Y-.07,5.6),(2.8,0,0),(0,0,-45),1,(2.8,45)),(.50,.50,.54))
    for i in range(40):s.b('水泥',.97,.20,.24,-19.5+i,Y-.06,5.72,bv=.025,wear=1.4,c=(.95+.2*q0.random(),)*3)
    for x in(-7.05,7.3,10.15):[s.b('水泥',.16,.16,.97,x,Y-.02,5.1-i,bv=.02,wear=1.4,c=(.95+.2*q0.random(),)*3) for i in range(15 if x<0 else 30)]
    for i in range(7):s.add('灰墙',quad((-9.8,Y-.112,7.1+i*.95),(4.2,0,0),(0,0,-.5),1,(4.2,.5),(i*.3,i*.7)),(1.05,1.05,1.0))
    for x,z in((-5.6,4.3),(-4.6,4.3),(5.6,4.2),(6.3,4.2)):s.b('铁漆',.62,.03,.42,x,Y+.006,z,c='#4a4540');[s.b('黑胶',.03,.034,.34,x-.24+.08*j,Y+.008,z) for j in range(7)]
    wall_b(s,-2.4,-9.2-2.4+.1,0,10,10,'外墙1',1);wall_b(s,-10.4-2.3,-3,PI/2,17,10,'外墙3',2);wall_b(s,13.2+2.3,-4,-PI/2,20,15,'外墙2',3);wall_b(s,8,-42,0,24,20,'外墙1',8);wall_b(s,3.3,-20,PI/2,15,15,'外墙1',5)
    shop(s,-1.2,-9.2,0,6.2,'包子铺','#d0703a',kind=1,seed=1);shop(s,-10.3,-4.6,PI/2,5.4,'小炒','#8a3a30','#8a3a30',0,2);shop(s,-10.3,2.0,PI/2,5.4,'文具','#c98a4a',seed=3);shop(s,13.1,.3,-PI/2+0,5.6,'面包房','#9a2f38','#9a2f38',1,4);shop(s,13.1,-6.6,-PI/2,5.4,'小炒','#3a6a58',seed=5)
    tree2(s,-6.9,-3.6,7.6,2.9,3,17000);tree2(s,9.9,3.4,3.6,1.5,8,9000);tree2(s,-10.2,4.7,3.3,1.4,15,8000);tree2(s,13.0,5.0,3.2,1.4,21,8000);tree2(s,5.6,-9.8,6.8,2.2,30,12000)
    for x,z in((-6.9,-3.6),(9.9,3.4)):s.c('哑',.62,.05,x,Y+.03,z,c='#3a2d22',seg=40);s.t('水泥',[(x+.7*np.cos(a),Y+.05,z+.7*np.sin(a)) for a in np.linspace(0,2*PI,40)],.07)
    for i,(x,z,h) in enumerate(((-6.6,-2.4,.6),(-6.9,-1.7,.45),(-7.9,-7.7,.7),(-8.0,-2.0,.6),(2.6,-8.0,.7),(3.2,-7.7,.55),(3.8,-8.0,.8),(3.3,-8.6,.6),(-4.9,-8.3,.7),(10.9,-2.4,.7),(11.2,-3.2,.6),(11.3,3.6,.6),(-8.2,-.6,.6),(-7.9,4.4,.5))):pot(s,x,z,h,i,['#9a5236','#8a8a88','#b06a44'][i%3],flower=i%3==0)
    for x,z,a in((-4.9,-6.6,.1),(-3.0,-7.2,-.2)):
        table(s,x,z,.8,.8,.72,a,c='#d09a5a',y=Y);[chair(s,x+.85*np.cos(b),z+.85*np.sin(b),b+2,c='#c88a4a',y=Y) for b in(.5,2.6)]
    if not CL:tipped(s,-2.6,2.9,.6,'#c0502a');tipped(s,-1.7,3.3,2.2,'#3a7a72');tipped(s,-1.3,2.4,4.,'#c0502a');g=s.at(-4.4,Y+.36,1.0,0,.7,PI/2-.15);table(g,0,-.0,.9,.7,.72,c='#b07a44')
    bike(s,8.3,Y-.05,4.4,.9,.08,'#e0a818') if 0 else None;bike(s,10.6,Y+.02,4.8,1.15,.08,'#e8b020');bike(s,11.4,Y+.02,4.9,1.0,.08,'#e8b020');bike(s,-8.9,Y+.02,-7.0,.1,.06,'#3a6a8a')
    car(s,8.7,-13,PI/2,'#2f4a78');car(s,8.9,-24,PI/2,'#a03a2f',k=1);car(s,6.5,10.8,.05,'#c9c4b4')
    for i in range(700):
        x,z=q0.random()*26-12.5,q0.random()*20-9;a=.05+.05*q0.random();s.add('叶',quad((-a,0,-a*.5),(0,0,a),(2*a,0,0),1,(.1,.1)),(2.4+q0.random(),1.7*q0.random()+.9,.4),T(x,Y+(.012 if z<5.5 else -.10)+.02,z)@R('y',q0.random()*6))
    paperbits(s,-6.5,7,-7,5.2,Y+.01,46,('启事','报纸'))
    if CL:return
    ashpile(s,[(-1.6,-6.8),(-.9,-4.),(-.1,-1.6)],.55,.05,Y,2,n=2.)
    for i in range(16):a=i*2*PI/16+.2;R_=2.5+.8*q0.random();x,z=.3+R_*np.cos(a),-.2+R_*np.sin(a)*.9;ashpile(s,[(x,z),(x+.12*np.cos(a),z+.1)],.27,.10,Y,40+i,n=.6)
