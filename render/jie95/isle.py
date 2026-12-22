# 远古荒岛：海、岩岸、叠层石、金字塔神殿。同一座岛分年代：era 0 荒岛，1 神殿和小城
import desert as D
from desert import *
from trilo import bug
import geo
def boxes(L,col): # [(中心,半尺寸)]
    Q=[]
    for c,s in L:
        u=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*np.array(s,float)+np.array(c,float);f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];VV=np.concatenate([u[list(q)] for q in f]);TT=np.concatenate([np.array([[0,1,2],[0,2,3]])+4*i for i in range(6)]).astype(np.int32);V,N,C,T=part(VV,TT,col)
        g=VV-np.repeat(np.array(c,float)[None],24,0);N=np.where((N*g).sum(1,keepdims=True)<0,-N,N);Q.append((V,N,C,T))
    return join(Q)
def pyramid():
    """九层台，正面(-z)一道大台阶，顶上敞着门的大殿"""
    L=[((0,-14,0),(50,14.2,50)),((0,-14,-30),(13,14.2,32))];n=9;B=46.;st=4.4
    for i in range(n):w=B-i*4.2;L+=[((0,i*st+st/2,0),(w,st/2,w)),((0,i*st+st-.35,0),(w+.45,.35,w+.45))]
    H0=n*st;w=B-(n-1)*4.2
    for i in range(72):y=H0*(i+1)/72;z=-(B+9)+(B+9-w)*(i+1)/72;L.append(((0,y/2,z+ (0-z)/2),(6.2,y/2,abs(z)/2)))
    for q in(-1,1):
        for i in range(24):y=H0*(i+1)/24+1.1;z=-(B+9)+(B+9-w)*(i+.6)/24;L.append(((q*7.2,y/2,z/2),(1.05,y/2,abs(z)/2)))
        L+=[((q*9.,3.2,-(B+8)),(2.0,3.2,2.0)),((q*9.,7.0,-(B+8)),(2.5,.6,2.5))]
    T=[((0,H0+.6,0),(10.6,.6,10.6)),((0,H0+13.2,0),(11.2,1.1,11.2)),((0,H0+15.1,0),(8.8,.9,8.8)),((0,H0+16.7,0),(6.0,.8,6.0)),((0,H0+6.6,7.4),(9.0,5.6,1.2)),((-8.4,H0+6.6,1.5),(1.1,5.6,6.5)),((8.4,H0+6.6,1.5),(1.1,5.6,6.5))]
    T+=[((x,H0+6.6,z),(.95,5.6,.95)) for x in(-9.2,-3.9,3.9,9.2) for z in(-9.0,)]+[((q*9.2,H0+6.6,-4.6),(.95,5.6,.95)) for q in(-1,1)]
    return boxes(L+T,(.60,.535,.44))
class Isle:
    def __init__(s,era=0,seed=4):
        t0=time.time();lib.setscene(3);lib.setL(ct.c_float(.80),ct.c_float(.52),ct.c_float(-.36),0);s.era=era;s.fix=[];R=np.random.default_rng(seed)
        na=1700;r=np.r_[0.,.35*np.exp(np.linspace(0,math.log(1700/.35),760))];a=np.linspace(0,2*np.pi,na,endpoint=False);X=-2+r[:,None]*np.sin(a)[None];Z=-8+r[:,None]*np.cos(a)[None];s.fix.append((add(part(np.stack([X,hgt(X,Z),Z],-1),gridT(len(r),na,True),(1,1,1)),1),xf((0,0,0)),(1,1,1)))
        q=9000.;V=np.array([[-q,0,-q],[q,0,-q],[q,0,q],[-q,0,q]],float);s.fix.append((add((V,np.tile([0,1.,0],(4,1)),np.ones((4,4)),np.array([[0,2,1],[0,3,2]],np.int32)),26),xf((0,0,0)),(1,1,1)))
        put=lambda m,x,z,yaw=0,k=1.,dy=0,tint=(1,1,1),y=None:s.fix.append((m,xf((x,(H(x,z) if y is None else y)+dy,z),yaw,k),tint))
        # 海里的石柱、远岛
        BA=(.62,.56,.58)
        for i,(x,z,rr,h) in enumerate(((60,150,7,30),(78,168,5,20),(50,176,4,13),(120,330,16,58),(150,350,10,34),(210,520,22,44),(330,900,60,95),(430,960,80,70),(120,1250,70,60),(-420,820,120,190),(-300,1000,130,150),(-560,700,130,260),(33,74,2.2,6.5),(37,79,1.5,3.6),(27,60,1.1,2.2))):put(add(mesa(90+i,rr,h,200,120,.42,.22),3),x,z,R.uniform(0,6),1.,-h*.05,BA,y=min(0,H(x,z)) if x>0 else None)
        rk=[]
        for i in range(6):
            a=np.linspace(0,np.pi,40)[:,None];b=np.linspace(0,2*np.pi,56,endpoint=False)[None];V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3);rr=np.random.default_rng(70+i)
            for _ in range(15):n=rr.normal(0,1,3);n/=np.linalg.norm(n);d=V@n;V=V-np.maximum(0,d-rr.uniform(.55,.82))[:,None]*n   # 削出一个个平面，才像石头
            V=V*(1+.05*noise3(V*3,i,3))[:,None]*[1.15,.78,.9];s.rock=part(V,gridT(40,56,True),(.52,.47,.47));rk.append(add(s.rock,3))
        k=0
        while k<260: # 岸上的礁石
            z=-14+R.uniform()**1.8*190;x=R.uniform(-1,.95)*(z+34)*.8;h=H(x,z);g=R.uniform(.12,.55)*(1+z*.012)*(2.2 if R.random()<.12 else 1)
            if h<-.8 or (abs(x+.5)<3.4 and z<8) or (z<0 and g>.5):continue
            put(rk[R.integers(6)],x,z,R.uniform(0,6),g,-.12*g);k+=1
        # 叠层石：浅水里一墩一墩的
        dm=[]
        for i in range(4):V,N,C,T=pebble(60+i);V=V*[1,1.25,1];V=V*(1+.10*noise3(V*4,i,4))[:,None];C[:,:3]=(.38,.35,.32);dm.append(add((V,N,C,T),28))
        k=0
        while k<150:
            z=R.uniform(-6,70);x=R.uniform(-10,34);h=H(x,z)
            if not -.55<h<.12:continue
            put(dm[R.integers(4)],x,z,R.uniform(0,6),R.uniform(.22,.62)*(1+z*.008),.10);k+=1
        for i in range(520): # 沙上的碎石
            z=-13+R.uniform()**1.6*60;x=R.uniform(-1,1)*(z+22)*.7;h=H(x,z)
            if h>.1 and not(abs(x-.7)<.9 and -12<z<-9):put(rk[R.integers(6)],x,z,R.uniform(0,6),R.uniform(.02,.085)*(1+z*.03+.4),.0)
        s.top=None
        if era>=1:
            px,pz=-62.,262.;y0=H(px,pz)-1.5;s.fix.append((add(pyramid(),27),xf((px,y0,pz),-.30,.80),(1,1,1)));s.top=(px,y0+9*4.4*.80,pz)
            hs=[add(boxes([((0,.9,0),(1.5,1.5,1.2)),((0,2.5,0),(1.65,.14,1.35)),((-.5,.8,-1.21),(.35,.9,.03))],c),27) for c in((.60,.53,.43),(.52,.455,.375))]
            for i in range(230): # 山脚下的石头房子，沿着坡挤在一起
                an=R.uniform(2.0,5.6);q=R.uniform(58,135);x,z=px+math.sin(an)*q*.95,pz+math.cos(an)*q;h=H(x,z)
                if h<2.2:continue
                put(hs[R.integers(2)],x,z,-.2+R.normal(0,.12)+R.integers(2)*1.57,R.uniform(1.1,1.9),-.3)
        print('搭岛 %.0fs'%(time.time()-t0),flush=True)
    def draw(s,L=()):
        A=s.fix+[(i,M,t) for i,M,t,_ in L];m=np.array([l[0] for l in A],np.int32);M=np.ascontiguousarray(np.array([l[1] for l in A],F).reshape(-1));t=np.ascontiguousarray(np.array([l[2] for l in A],F));lib.set_inst(len(A),ip(m),fp(M),fp(t))
def shoot(c,foc,t,W,Hh,extra=10):
    im=np.zeros((Hh,W,3),F);z=np.array([[99,99,0,1]],F);mp=np.array([99,0,99],F);c=np.array(c,F);lib.render(W,Hh,fp(c),ct.c_float(foc*W/1920),ct.c_float(t),1,fp(z),fp(mp),extra,ct.c_float(.045),fp(im));return D.post(im)
def cam1():return [1.2,H(-1.,-14.)+2.25,-15.,-.075,-.095],1330.
if __name__=='__main__':
    sc=float(sys.argv[1]);W=int(1920*sc)//2*2;Hh=int(1080*sc)//2*2
    for era in map(int,sys.argv[3:]):
        S=Isle(era);L=[]
        if era==0:b=add(bug(0,.10),28);x,z=.55,-9.5;y=H(x,z);L=[(b,xf((x,y+.34,z),math.pi+.34,1.10,(-.46,.06)),(1,1,1),0),(add(part(*(lambda m:(m[0],m[3]))(S.rock),(.40,.37,.38)),3),xf((x+.05,y-.02,z+.12),.6,1.15,(-.40,0),sy=.62),(1,1,1),0)]
        S.draw(L);c,f=cam1();t0=time.time();cv2.imwrite(sys.argv[2]+f'{era}.jpg',shoot(c,f,3.,W,Hh),[1,94]);print('%.1fs'%(time.time()-t0))
