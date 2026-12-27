# 尼斯湖写实分镜。python3 nes.py 宽 采样 序号…
import sys,time
import sea
from sea import *
import loch0 as LL
from PIL import Image
sc=3.;Y0=400.
def card(n): q=np.asarray(Image.open(f'/tmp/w/film/c2/{n}.png').convert('RGBA'),F)/255;q=q.copy();q[...,:3]*=q[...,3:];return np.ascontiguousarray(q)
hd=lambda lean=0:((260+135*1.62*math.sin(lean))*sc,(444-135*1.62*math.cos(lean))*sc,41*1.62*sc);NO=(1e5,1e5,1)
def A(n,x,z,lean=0,o=0,**k):d=dict(img=card(n),kind='x',xz=(x,z),flip=0,up=0.,size=1.,head=NO if o else hd(lean));d.update(k);return d
def ov(v):lib.setov(ct.c_float(v));sea.OVC[0]=v
class Room(Isle):
    def __init__(s,L):lib.setscene(3);lib.setL(ct.c_float(-.42),ct.c_float(.62),ct.c_float(-.66),0);s.era=0;s.fix=[(add(boxes([b],c),27),xf((0,Y0,0)),(1,1,1)) for c,b in L];s.top=None
def base(wall,floor,win=None,wd=4.6,dp=3.,h=5.):
    R=np.random.default_rng(3);L=[((.05,.035,.03),((0,-.3,-2.),(wd,.15,6.)))]
    for i in range(16):x=-wd+(i+.5)*wd/8;c=np.array(floor)*R.uniform(.82,1.15);L.append((tuple(c),((x,-.05,-2.),(wd/16-.006,.05,6.))))
    W2=tuple(np.array(wall)*.62);P=[]
    if win:
        x0,x1,y0,y1=win;P=[((-(wd-x0)/2+0*0+x0/2-0,0,0),0)][:0]
        P=[((x0-wd)/2,(x0+wd)/2,h/2,h/2),((x1+wd)/2,(wd-x1)/2,h/2,h/2),((x0+x1)/2,(x1-x0)/2,y0/2,y0/2),((x0+x1)/2,(x1-x0)/2,(y1+h)/2,(h-y1)/2)]
        fr=(.23,.15,.10);xm,ym=(x0+x1)/2,(y0+y1)/2;hw,hh=(x1-x0)/2,(y1-y0)/2
        L+=[(fr,((xm,ym,dp-.05),(.035,hh,.05))),(fr,((xm,ym,dp-.05),(hw,.03,.05))),(fr,((xm,y1+.05,dp-.1),(hw+.1,.07,.09))),(fr,((xm,y0-.05,dp-.12),(hw+.14,.05,.14))),(fr,((x0-.05,ym,dp-.1),(.06,hh+.1,.08))),(fr,((x1+.05,ym,dp-.1),(.06,hh+.1,.08)))]
    else:P=[(0,wd,h/2,h/2)]
    L+=[(wall,((a,c,dp+.1),(b,d_,.1))) for a,b,c,d_ in P]
    L+=[(wall,((-wd-.1,h/2,.5),(.1,h/2,2.6))),(wall,((wd+.1,h/2,.5),(.1,h/2,2.6)))]
    L+=[(W2,((x,.5,dp-.03),(.52*wd/4.6,.42,.02))) for x in np.linspace(-wd+.6,wd-.6,8)]+[(tuple(np.array(W2)*.8),((0,.98,dp-.05),(wd,.045,.06))),(tuple(np.array(W2)*.8),((0,.07,dp-.05),(wd,.09,.06))),(W2,((0,3.42,dp-.08),(wd,.10,.10)))]
    return L
def desk(x,z,w=1.,h=.78,d=.42,c=(.36,.21,.12)):
    D=tuple(np.array(c)*.8);return [(c,((x,h-.03,z),(w,.035,d))),(D,((x,h*.48,z+.05),(w-.07,h*.45,d-.09)))]+[(c,((x+k*(w-.1)*.62,h*.48,z-d+.12),(.24*w,h*.32,.02))) for k in (-1,0,1)]+[((.62,.50,.25),((x+k*(w-.1)*.62,h*.48,z-d+.09),(.05,.015,.015))) for k in (-1,0,1)]
def shelf(x,z,seed,w=.7,h=2.3,kind='book'):
    R=np.random.default_rng(seed);c=(.30,.18,.11);L=[(c,((x,h/2,z+.2),(w,h/2,.02))),(c,((x-w,h/2,z),(.03,h/2,.2))),(c,((x+w,h/2,z),(.03,h/2,.2)))]
    for j in range(5):
        y=.05+j*(h-.08)/4;L.append((c,((x,y,z),(w,.025,.2))))
        if j==4:break
        u=x-w+.07
        while u<x+w-.09:
            b=R.uniform(.022,.045) if kind=='book' else R.uniform(.06,.11);hh=R.uniform(.13,.21);col=[(.42,.14,.10),(.16,.24,.33),(.42,.36,.20),(.20,.28,.19),(.55,.47,.33)][R.integers(5)] if kind=='book' else [(.72,.66,.52),(.50,.44,.36),(.62,.58,.50)][R.integers(3)]
            if R.random()<.88:L.append((col,((u+b,y+.025+hh,z-.03),(b,hh,.13))))
            u+=2*b+.008+(0 if kind=='book' else .06)
    return L
def frame(x,y,w=.35,h=.26,c=(.30,.36,.36),z=2.96):return [((.40,.28,.13),((x,y,z),(w,h,.03))),((.80,.76,.64),((x,y,z-.02),(w-.05,h-.05,.025))),(c,((x,y,z-.03),(w-.11,h-.11,.025)))]
def papers(x,y,z,n,s):
    R=np.random.default_rng(s);return [((.80,.76,.64),((x+R.uniform(-.1,.1),y+.006+i*.012,z+R.uniform(-.05,.05)),(.13,.005,.17))) for i in range(n)]
rug=lambda x,z,w,d,c:[(c,((x,.012,z),(w,.012,d))),(tuple(np.array(c)*1.5),((x,.016,z),(w-.12,.012,d-.12))),(c,((x,.02,z),(w-.18,.012,d-.18)))]
G=(.36,.40,.33);B=(.50,.40,.28);D=(.29,.25,.24);FL=(.34,.21,.13)
RA=lambda n,x,z,lean=0,o=0,y=0.,**k:A(n,x,z,lean,o,y=Y0+y,**k)
cam_=lambda x,y,z,tx,ty,tz:[x,Y0+y,z,math.atan2(tx-x,tz-z),math.atan2(ty-y,math.hypot(tx-x,tz-z))]
def grade(im,sat=.92,tint=(1,1,1),con=1.06,glow=()):
    a=im.astype(F)/255;h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(F)
    if glow:
        k=np.zeros((h,w),F)
        for gx,gy,r,s in glow:k+=s*np.exp(-(((xx/w-gx)*16/9)**2+(yy/h-gy)**2)/(r*r))
        k=np.clip(k,0,1.5)[...,None];a=a*(np.array([.95,.74,.66],F)*(1-np.clip(k,0,1))+np.array([.92,1.32,1.62],F)*k)
    l=a.mean(2,keepdims=True);a=(l+(a-l)*sat)*np.array(tint,F);a=(a-.5)*con+.5;return (np.clip(a,0,1)*255).astype(np.uint8)
_L=[None]
def lake():
    if _L[0] is None:_L[0]=LL.Loch()
    lib.setL(ct.c_float(-.45),ct.c_float(.72),ct.c_float(-.52),0);return _L[0]
def foots():
    # 河马脚印：宽掌、四个短粗脚趾连着掌、前端圆钝；浅坑加一圈挤起来的湿泥
    q=[];t=np.linspace(0,2*np.pi,28,endpoint=False);P0=[(-.62,.10,.17),(-.24,.42,.17),(.24,.42,.17),(.62,.10,.17)]
    def blob(X,Z,cx,cz,ra,rb,rot,k,col,h):
        u=ra*k*np.cos(t);v=rb*k*np.sin(t);x=cx+u*np.cos(rot)+v*np.sin(rot);z=cz-u*np.sin(rot)+v*np.cos(rot);x=np.r_[cx,x]+X;z=np.r_[cz,z]+Z
        P=np.stack([x,hgt(x,z)+h,z],-1);T=np.array([[0,1+(i+1)%28,1+i] for i in range(28)],np.int32);q.append((add((P,np.tile([0,1.,0],(29,1)),np.concatenate([np.tile(col,(29,1)),np.ones((29,1))],1),T),3),xf((0,0,0)),(1,1,1)))
    for i,(X,Z) in enumerate(((.45,-11.9),(1.15,-11.0),(.65,-10.0),(1.35,-9.0),(.95,-7.9),(1.6,-6.8))):
        for k,col,h in ((1.22,(.42,.38,.33),.008),(1.,(.21,.175,.14),.016)):
            blob(X,Z,0,-.04,.27,.36,0,k,col,h)
            for a0 in (-.92,-.31,.31,.92):blob(X,Z,.27*math.sin(a0),.40*math.cos(a0),.072,.11,a0*.6,1+(k-1)*1.8,col,h+.002)
    return q
def S(k):
    """→ 场景, 机位, 焦距, 演员, 调色"""
    wet=dict(sat=.80,tint=(1.03,1.,.965),con=1.12)
    if k in (1,2,3,8,11):
        s=lake();ov(1.);s.fix=s.fix[:s.n0] if hasattr(s,'n0') else s.fix;s.n0=len(s.fix);W=lambda x,z,u=0:-H(x,z)+u
        if k==1:return s,look((1.0,-15.6),1.35,(1.35,-6),1.75),1250,[A('ph1',1.75,-9.6,o=1,size=2.05,up=-.25,flat=1),A('ghost',1.75,-9.85,o=1,size=1.5,up=.50,flat=1),A('ji_walk',-.65,-11.6)],wet
        if k==2:return s,look((1.0,-15.6),1.35,(1.35,-6),1.75),1250,[A('ph2',1.95,-9.6,o=1,size=2.05,up=-.25,flat=1),A('ji_pull',-.55,-11.3,-.16)],wet
        if k==3:s.fix+=foots();return s,look((1.0,-15.8),1.9,(1.2,-6),.55),1250,[A('hu_find',-.55,-9.6,.12),A('ji_foot',2.05,-11.0,flip=1)],wet
        if k==8:return s,look((1.9,-15.6),1.5,(2.2,-6),1.35),1300,[A('hu_shoot',-.05,-11.3),A('cam',.95,-11.0,o=1,size=.72,flip=1),A('so_put',2.35,-9.7,.2),A('sub',4.55,-10.2,o=1,size=.85,up=W(4.55,-10.2,-.02))],wet
        return s,look((1.6,-15.6),1.4,(2.6,-6),1.25),1300,[A('ji_think',.35,-11.7),A('subline',3.6,-11.1,o=1,flat=1,size=1.25,up=W(3.6,-11.1,-.05))],wet
    lib.setL(ct.c_float(-.42),ct.c_float(.62),ct.c_float(-.66),0);nt=dict(sat=.95,con=1.08)
    if k==4:ov(.55);return Room(base(G,FL,(-.9,.9,1.4,2.7))+shelf(-2.9,2.6,1,.9,kind='jar')+shelf(2.9,2.6,2,.9,kind='jar')+desk(.1,-.2,1.25)+papers(-.6,.79,-.25,5,1)+rug(0,-.6,2.4,1.5,(.25,.10,.08))+frame(-1.55,2.2)+frame(1.55,2.2,c=(.35,.30,.22))),cam_(.1,1.45,-5.3,.1,1.15,0),1330,[RA('mus',-1.3,.35,y=.14),RA('hu_sweat',1.6,.35,y=.14,flip=1),RA('hippo',.25,-.25,o=1,y=.78,size=.34)],dict(sat=.92,con=1.1)
    if k==5:ov(.55);return Room(base(B,FL,(-1.,1.,1.3,2.8))+shelf(-3.4,2.6,5,.7)+shelf(3.4,2.6,6,.7)+desk(-2.5,1.3,.8)+desk(2.5,1.3,.8)+papers(-2.5,.79,1.2,14,2)+papers(2.3,.79,1.2,9,3)+frame(-1.9,2.3)+frame(1.9,2.3)),cam_(0,1.35,-5.6,0,1.2,0),1400,[RA('l1',-1.95,-.2,.1),RA('l2',-1.1,.6),RA('l4',1.1,.6,flip=1),RA('l3',1.95,-.2,.1,flip=1),RA('hu_sad',0,-1.2)],dict(sat=.94,con=1.1)
    if k==6:ov(.8);return Room(base(D,(.24,.15,.10),(.8,2.2,1.3,2.8))+desk(-1.4,-.3,1.)+papers(-1.2,.79,-.3,6,4)+shelf(-3.2,2.6,7,.8)+frame(-.7,2.3)),cam_(-.1,1.35,-4.9,-.1,1.15,0),1400,[RA('lamp',-1.95,-.25,o=1,y=.78,size=.62),RA('pith',-.95,-.35,o=1,y=.79,size=.26),RA('hu_vow',.35,-.7,.06,flip=1),RA('so_look',1.85,1.2,flip=1)],dict(sat=1.,con=1.12,glow=((.26,.42,.42,1.05),))
    if k==7:ov(.8);return Room(base(D,(.24,.15,.10),(-2.6,-1.2,1.3,2.8))+desk(.15,-.6,1.5)+shelf(2.6,2.6,9,.9)+papers(-.9,.79,-.7,3,5)+[((.55,.45,.25),((-.45,.80,-.75),(.10,.02,.05))),((.35,.38,.40),((1.0,.80,-.8),(.13,.012,.02)))]+frame(.6,2.3)),cam_(.2,1.35,-4.6,.2,1.05,0),1500,[RA('so_make',-.65,0,y=.16),RA('sub',.45,-.8,o=1,y=.80,size=.80),RA('lamp',1.4,-.45,o=1,y=.78,size=.62)],dict(sat=1.,con=1.12,glow=((.68,.42,.44,1.05),))
    if k==9:ov(.55);return Room(base(B,FL,(1.4,3.,1.2,2.8))+shelf(-2.9,2.6,11,1.1,kind='jar')+desk(-1.25,-.35,1.15)+papers(-1.9,.79,-.35,16,6)+papers(-.8,.79,-.3,4,7)+frame(-.4,2.3)+frame(.6,2.3)),cam_(0,1.4,-5.2,0,1.15,0),1380,[RA('ed_want',-1.35,.3,y=.12),RA('doc',.95,-.6,flip=1),RA('hu_smug',2.35,1.3,flip=1)],dict(sat=.94,con=1.1)
    if k==10:ov(.7);return Room(base((.42,.40,.38),(.30,.20,.14),(.9,2.5,1.2,2.8))+rug(0,-.5,2.3,1.5,(.20,.13,.14))+shelf(-2.9,2.6,13,.9)+desk(-2.45,.6,.45,.62,.3)+frame(-.9,2.3)+frame(-.1,2.2,.25,.32)),cam_(0,1.25,-4.9,0,1.0,0),1420,[RA('old',-1.05,-.35,y=.10),RA('arms',-1.05,0,o=1,size=.86),RA('chair',-1.05,.4,o=1,size=.95),RA('lamp',-2.45,.6,o=1,y=.62,size=.55),RA('ji_hat',1.05,-.5,flip=1)],dict(sat=.74,con=1.08)
    ov(.55);return Room(base(B,FL,(1.0,2.8,1.05,2.75))+shelf(-3.0,2.6,11,1.,kind='jar')+desk(-2.6,.9,.9)+papers(-2.7,.79,.9,14,6)+rug(-.2,-1.1,2.,1.1,(.22,.12,.09))+frame(-1.3,2.3)+frame(-.3,2.3)),cam_(.1,1.4,-5.2,.1,1.15,0),1380,[RA('ed_pay',-1.45,-1.1),RA('doc',.35,-1.1,flip=1),RA('ji_meh',2.35,-.5,flip=1),RA('hu_happy',1.75,3.9,y=.38,flip=1)],dict(sat=.94,con=1.1)
if __name__=='__main__':
    W=int(sys.argv[1]);e=int(sys.argv[2])
    for k in map(int,sys.argv[3:]):
        t0=time.time();s,c,f,a,g=S(k);im=real(s,3.,c,f,a,W,e);cv2.imwrite(f'n{k:02d}.png',grade(im,**g));print(k,'%.0fs'%(time.time()-t0),flush=True)
