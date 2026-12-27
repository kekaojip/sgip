# 查案片动画。python3 film.py 起帧 止帧 名   |  python3 film.py at 图.jpg 宽 秒…  （时间全跟 beats.json 走）
import sys,json,time,math,subprocess
import ren
from ren import Actor,draw,head_px,card,cut,CUTS,hatheld,ph,money,Ink,figs
import nes as N
from nes import *
from ren import card,cut,L as LOOKS,raw,g_,HULL,NECK,BIG,neckonly
import svgr
B=json.load(open('beats.json'));T=lambda i,f=0.:B[i][0]+(B[i][1]-B[i][0])*f
END=B[-1][1]+1.5;FPS=25;SC=2.4
nx=lambda i:B[i][0]-.11 if i<len(B) else END     # 切镜头落在两句中间
CUTT=[0,nx(3),nx(6),nx(7),T(7,.36),nx(8),nx(9),nx(10),nx(11),nx(12),nx(13),nx(14),nx(15),END]
ez=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)));k_=lambda t,a,b:ez((t-a)/(b-a))
back=lambda x:0 if x<=0 else 1 if x>=1 else 1+2.4*(x-1)**3+1.4*(x-1)**2
_A={};DYN=[]
def act(n,who,keys,T0,T1,walk=None,hop=(),flip=0,rn=.62):
    """walk=[(起秒,止秒,米)…]，正数朝脸的方向；hop=[(秒,多久,多高)…]；时间都是片子里的秒"""
    if n in _A:return _A[n]
    def pos(t):
        t+=T0;x=sum(m*min(1,max(0,(t-a)/(b-a))) for a,b,m in walk or ());u=0.
        for a,d,h in hop:
            q=(t-a)/d
            if 0<q<1:u=h*4*q*(1-q)
        return x,u
    def gait(t):
        x=pos(t)[0];t+=T0;r=max([min(k_(t,a-.12,a+.06),1-k_(t,b-.06,b+.12)) for a,b,m in walk or ()] or [0]);return x/rn,r*rn
    _A[n]=(Actor(who,[(max(0,a-T0),v) for a,v in keys],T1-T0+.1,pos,gait),who,T0);return _A[n]
def P(a,t,x,z,flip=0,y=None,up=0.,size=1.,**k):
    A,who,T0=a;s=A.at(t-T0);q=draw(s,who,sc=SC,**k);DYN.append(id(q));KEEP.append(q)
    d=dict(kind='x',o={},img=q,head=head_px(s,SC),xz=(x+(-s['X'] if flip else s['X']),z),flip=flip,up=s['up']+up,size=size)
    if y is not None:d['y']=Y0+y
    return d
KEEP=[]
def I(n,x,z,y=None,up=0.,size=1.,flip=0,img=None,flat=0):
    q=card(n) if img is None else img
    if img is not None:DYN.append(id(q));KEEP.append(q)
    d=dict(kind='x',o={},img=q,head=NO,xz=(x,z),flip=flip,up=up,size=size,flat=flat)
    if y is not None:d['y']=Y0+y
    return d
def cam(t,*K):
    """K=[(秒,look(...),焦距)…]"""
    if t<=K[0][0]:c,f=K[0][1:]
    else:
        c,f=K[-1][1:]
        for a,b in zip(K,K[1:]):
            if a[0]<=t<b[0]:u=k_(t,a[0],b[0]);c=[p+(q-p)*u for p,q in zip(a[1],b[1])];f=a[2]+(b[2]-a[2])*u;break
    c=list(c);c[0]+=.010*math.sin(t*.8+1);c[1]+=.008*math.sin(t*1.1);return c,f
# ---------- 照片：先是裁过的，再往外接回去 ----------
_W=[None]
def wide():
    if _W[0] is None:
        g=Ink(5);r=np.random.default_rng(8);g.fill([[26,56],[494,56],[494,424],[26,424]],g.lg([(0,'#aeb1ad'),(1,'#737a79')],0,140,0,430));g.fill([[0,40],[520,40],[520,150],[0,150]],'#c4c6c2');g.fill([*[(x,126+7*math.sin(x/38)+4*math.sin(x/11)) for x in range(0,530,6)],(530,156),(0,156)],'#626a69')
        for i in range(520):
            x=r.uniform(20,490);y=156+268*r.uniform(0,1)**.8;l=(6+20*(y-156)/268)*r.uniform(.5,1.3);g.ln([[x,y],[x+l*.5,y-1.1],[x+l,y]],.5+.8*(y-156)/268,('#e4e6e0','#4c5453','#59615f')[i%3],.55)
        neckonly(g,250,300,.235,c='#23282a');[g.ln([[250+a*q*.5-7,312.5+q*1.3],[250+a*q*.5,311.8+q*1.3],[250+a*q*.5+7,312.5+q*1.3]],.8,'#dfe2dd',.7) for q in range(1,4) for a in (-9,9)]
        q=svgr.svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="3744" height="2944" viewBox="26 56 468 368"><defs>{"".join(g.d)}</defs>{"".join(g.o)}</svg>',3744,2944)[...,:3];_W[0]=np.ascontiguousarray(q)
    return _W[0]
_G=[None];_M=[]
def samp(x,y,w,h,iw,ih): # 从大图里取一块，缩小时先用缩好的层，免得闪
    if not _M:
        q=wide()
        for _ in range(3):_M.append(q);q=np.ascontiguousarray((q[::2,::2]+q[1::2,::2]+q[::2,1::2]+q[1::2,1::2])/4)
    r=max(1.,w/iw);i=min(2,int(math.log2(r)+.35));q=_M[i];s_=2**i;gx=(x+(np.arange(iw)+.5)*w/iw)/s_-.5;gy=(y+(np.arange(ih)+.5)*h/ih)/s_-.5;mx,my=np.meshgrid(np.clip(gx,0,q.shape[1]-1.01),np.clip(gy,0,q.shape[0]-1.01));return cv2.remap(q,mx.astype(F),my.astype(F),cv2.INTER_LINEAR,borderValue=0)
def photo(p,box=0.):
    sc=2.6;W_,H_=round(520*sc),round(570*sc);o=np.zeros((H_,W_,4),F);y0=round((110+40)*sc);x0=round(10*sc);pw,ph_=round(500*sc),round(400*sc);o[y0:y0+ph_,x0:x0+pw]=[.93,.905,.83,1];iw,ih=round(468*sc),round(368*sc);b=round(16*sc)
    w=150*(468/150)**p;u=(w-150)/318;X0,Y0_=(176-26)*(1-u),(208-56)*(1-u);h=118+(368-118)*u;q=wide()[int(Y0_*8):int((Y0_+h)*8),int(X0*8):int((X0+w)*8)];q=samp(int(X0*8),int(Y0_*8),w*8,h*8,iw,ih)
    if _G[0] is None:
        r=np.random.default_rng(1);yy,xx=np.mgrid[0:ih,0:iw].astype(F);_G[0]=(1+cv2.GaussianBlur(r.normal(0,1,(ih,iw)).astype(F),(0,0),1.1)*.10)*(1-.30*np.clip((((xx/iw-.5)/.6)**2+((yy/ih-.5)/.6)**2-.35),0,1))
    q=q*_G[0][...,None]*[1.02,1.,.95]
    if box>0:
        for k in range(0,4):
            n=11;L_=[(150,152),(300,152),(300,270),(150,270),(150,152)][k:k+2]
            for i in range(n):
                a,c=(i+.2)/n,(i+.8)/n;P0=[int((L_[0][j]+(L_[1][j]-L_[0][j])*a)*sc) for j in (0,1)];P1=[int((L_[0][j]+(L_[1][j]-L_[0][j])*c)*sc) for j in (0,1)];x1,x2=sorted((P0[0],P1[0]));y1,y2=sorted((P0[1],P1[1]));s=q[y1-3:y2+3,x1-3:x2+3];s[:]=s*(1-box)+np.array([1.,.96,.84],F)*box
    o[y0+b:y0+b+ih,x0+b:x0+b+iw,:3]=np.clip(q,0,1);return o
def ghost(a,sway,s=1.):
    g=Ink(3);neckonly(g,0,0,1.95,1);b=''.join(g.o);return cut(lambda g:raw(g,f'<g opacity="{a:.2f}" transform="translate(250 440) skewX({sway:.2f}) scale({s:.3f}) translate(0 -118)">{b}</g>'),SC)
# ---------- 场景 ----------
_R={};look_=look
def room(k):
    if k not in _R:
        if k in ('lake','foot'):
            s=N.lake();_R['lake']=(s,list(s.fix));_R['foot']=(s,None)
            _R['foot']=(s,list(s.fix)+N.foots())
        else:_R[k]=(ROOMS[k](),None)
    s,fx=_R[k]
    if fx is not None:s.fix=fx;lib.setscene(3);lib.setL(ct.c_float(-.45),ct.c_float(.72),ct.c_float(-.52),0);N.ov(1.)
    else:lib.setscene(3);lib.setL(ct.c_float(-.42),ct.c_float(.62),ct.c_float(-.66),0);N.ov(OVR.get(k,.55))
    return s
OVR=dict(home=.8,son=.8,old=.7)
G,Bw,D,FL=N.G,N.B,N.D,N.FL;base,desk,shelf,frame,papers,rug,Room=N.base,N.desk,N.shelf,N.frame,N.papers,N.rug,N.Room
ROOMS=dict(
 mus=lambda:Room(base(G,FL,(-.9,.9,1.4,2.7))+shelf(-2.9,2.6,1,.9,kind='jar')+shelf(2.9,2.6,2,.9,kind='jar')+desk(.1,-.2,1.25)+papers(-.6,.79,-.25,5,1)+rug(0,-.6,2.4,1.5,(.25,.10,.08))+frame(-1.55,2.2)+frame(1.55,2.2,c=(.35,.30,.22))),
 laugh=lambda:Room(base(Bw,FL,(-1.,1.,1.3,2.8))+shelf(-3.4,2.6,5,.7)+shelf(3.4,2.6,6,.7)+desk(-2.7,1.5,.8)+desk(2.7,1.5,.8)+papers(-2.7,.79,1.4,14,2)+papers(2.5,.79,1.4,9,3)+frame(-1.9,2.3)+frame(1.9,2.3)),
 home=lambda:Room(base(D,(.24,.15,.10),(.8,2.2,1.3,2.8))+desk(-1.4,-.3,1.)+papers(-1.2,.79,-.3,6,4)+shelf(-3.2,2.6,7,.8)+frame(-.7,2.3)),
 son=lambda:Room(base(D,(.24,.15,.10),(-2.6,-1.2,1.3,2.8))+desk(.15,-.6,1.5)+shelf(2.6,2.6,9,.9)+papers(-.9,.79,-.7,3,5)+[((.55,.45,.25),((-.45,.80,-.75),(.10,.02,.05))),((.35,.38,.40),((1.25,.80,-.85),(.13,.012,.02)))]+frame(.6,2.3)),
 paper=lambda:Room(base(Bw,FL,(1.4,3.,1.2,2.8))+shelf(-2.9,2.6,11,1.1,kind='jar')+desk(-1.25,-.35,1.15)+papers(-1.9,.79,-.35,16,6)+papers(-.8,.79,-.3,4,7)+frame(-.4,2.3)+frame(.6,2.3)),
 old=lambda:Room(base((.42,.40,.38),(.30,.20,.14),(.9,2.5,1.2,2.8))+rug(0,-.5,2.3,1.5,(.20,.13,.14))+shelf(-2.9,2.6,13,.9)+desk(-2.45,.6,.45,.62,.3)+frame(-.9,2.3)+frame(-.1,2.2,.25,.32)),
 pay=lambda:Room(base(Bw,FL,(1.0,2.8,1.05,2.75))+shelf(-3.0,2.6,11,1.,kind='jar')+desk(-2.6,.9,.9)+papers(-2.7,.79,.9,14,6)+rug(-.2,-1.1,2.,1.1,(.22,.12,.09))+frame(-1.3,2.3)+frame(-.3,2.3)))
RC=lambda x,y,z,tx,ty,tz:N.cam_(x,y,z,tx,ty,tz)
WET=dict(sat=.80,tint=(1.03,1.,.965),con=1.12);DAY=dict(sat=.94,con=1.1);NT=dict(sat=1.,con=1.12)
LX=lambda x,z,u=0:-H(x,z)+u      # 放到水面
bl=lambda *ts:[(t+d,dict(eo=e)) for t in ts for d,e in ((0,0.),(.09,1.))]
def scene(t):
    k=next(i for i in range(13) if t<CUTT[i+1] or i==12);a,b=CUTT[k],CUTT[k+1];return globals()['s%d'%(k+1)](t,a,b)
def s1(t,a,b):
    s=room('lake');z0=look((1.35,-13.4),1.5,(1.55,-6),2.35);A=look((1.0,-15.6),1.35,(1.35,-6),1.75);A2=look((1.05,-14.7),1.35,(1.35,-6),1.85)
    j=act('1j','ji',[(0,dict(mo=.1,sm=.5,psi=20,pitch=.3)),(1.9,dict(mo=.35,sm=0.,br=.7,pitch=.75,es=1.15,aR=-.4,tilt=-.12)),(T(0,.95),dict(aR=-1.5,eR=-.2,mo=.15)),(T(1,.15),dict(psi=-6,pitch=.1,br=.2,mo=.0,sm=.8,es=1.,tilt=.08)),(T(1,.45),dict(psi=22,pitch=.6,aR=-2.1)),(T(1,.8),dict(aR=-.1,tilt=-.1)),
      (T(2,.10),dict(hy=15,sq=.90,es=1.35,br=1.,mo=.3,sm=-.6,aR=.3,aL=.3)),(T(2,.18),dict(hy=-3,sq=1.10,aR=-2.5,aL=2.3,mo=.8)),(T(2,.18)+.42,dict(hy=12,sq=.93,aR=-.7,aL=.8,lean=-.12)),(T(2,.7),dict(hy=6,sq=1.,mo=.25,lean=-.08,aR=-1.0,eR=-1.1))]+bl(2.6,T(1,.3)),a,b,walk=[(0,1.7,1.85),(T(2,.6),T(2,.9),-.25)],hop=[(T(2,.18),.4,.30)])
    g=k_(t,T(0,.55),T(0,.8));w=k_(t,T(2,.05),T(2,.3));sw=4.5*math.sin(t*2.4)*(1+.4*w)
    c=[I('',1.75,-9.6,up=-.25,size=2.05,img=photo(0),flat=1)]
    if g>.02:c.append(I('',1.78,-9.75,up=.02,size=2.05,img=ghost(g,sw,.80+.04*math.sin(t*1.7)+.05*w),flat=1))
    return s,cam(t,(0,z0,1450),(.5,z0,1450),(2.7,A,1250),(T(1,.2),A,1250),(b,A2,1290)),c+[P(j,t,-2.5,-11.6)],WET
def s2(t,a,b):
    s=room('lake');A=look((1.0,-15.6),1.35,(1.35,-6),1.75);A2=look((.90,-15.0),1.4,(1.10,-6),1.8);tg=[T(4,.30),T(4,.62),T(4,.92)]
    p=sum(q*back((t-g)/.42) for g,q in zip(tg,(.26,.30,.44)));p=max(0,min(1.04,p));bx=k_(t,T(5,.3),T(5,.5));xl=lambda q:-.72-.42*q
    K=[(a,dict(psi=22,br=.4,sm=0.,pitch=.3)),(T(3,.45),dict(psi=24,lx=3,lean=.16,tilt=.14,pitch=.1,aR=-1.1)),(T(3,.85),dict(psi=-2,lx=0,lean=0.,tilt=-.10,br=.8,sm=.2,aR=-.2)),(T(4,.02),dict(psi=18,aR=-1.45,aL=-1.35,eR=-.1,eL=-.1,br=0.,ba=.6,lean=.10,tilt=0.))]
    for g in tg:K+=[(g-.16,dict(hy=8,lean=.10,sq=.95,mo=0.)),(g,dict(hy=13,lean=-.34,sq=1.05,mo=.25,sm=-.3,eo=.35)),(g+.30,dict(lean=-.05,hy=3,sq=1.,eo=1.))]
    K+=[(T(5,.02),dict(aR=.1,aL=0.,ba=0.,lean=0.,hy=0.,mo=.2,sm=.2,psi=20,es=1.2,br=.8)),(T(5,.45),dict(psi=-4,es=1.,aR=-1.7,eR=-1.3,mo=.0,sm=.9,br=.2,tilt=.14)),(T(5,.7),dict(eo=-1.,mo=.7,sm=1.,sq=1.04)),(T(5,.82),dict(sq=.96)),(T(5,.95),dict(sq=1.02))]
    j=act('2j','ji',K,a,b,walk=[(a,a+.7,.55)]+[(g,g+.36,-.42*q/1.) for g,q in zip(tg,(.26,.30,.44))]);x0=-.72-.55
    return s,cam(t,(a,A,1250),(T(4,.9),A,1250),(b,A2,1270)),[I('',1.88+.02*p,-9.6,up=-.25,size=2.05+.20*p,img=photo(p,bx),flat=1),P(j,t,x0+.05,-11.3,fR='fist' if T(4)<t<T(5) else 'open',fL='fist' if T(4)<t<T(5) else 'open')],WET
def s3(t,a,b):
    s=room('foot');A=look((.2,-15.6),1.5,(-.2,-6),1.05);A2=look((1.0,-15.2),1.6,(.9,-6),.8);e=T(6,.72)
    h=act('3h','hunt',[(a,dict(aR=-2.35,eR=-1.0,psi=24,pitch=-.1,sm=.2)),(T(6,.2),dict(psi=-12,lx=-1)),(T(6,.42),dict(psi=24,lx=1,tilt=.1)),(e,dict(aR=-.6,eR=-.4,es=1.35,br=1.,mo=.5,sm=.3,lean=-.12,hy=5)),(T(6,.88),dict(lean=.22,hy=10,pitch=-.6,aR=-1.2,mo=.75,sm=1.))],a,b,walk=[(a,e,2.35)])
    j=act('3j','ji',[(a,dict(aR=-2.3,eR=-1.0,psi=22)),(T(6,.28),dict(psi=0,aR=-.1,br=.5,sm=.2,tilt=.1)),(T(6,.5),dict(psi=22,tilt=0,br=0)),(e+.12,dict(lean=-.25,hy=8,sq=.93,es=1.2,mo=.3,sm=-.2)),(e+.45,dict(lean=.12,hy=0,sq=1.,psi=26,tilt=.16,mo=0))],a,b,walk=[(a,e+.10,2.45)])
    return s,cam(t,(a,A,1300),(b,A2,1330)),[P(h,t,-1.75,-9.9),P(j,t,-3.05,-10.9)],WET
def s4(t,a,b):
    s=room('foot');A=look((1.0,-15.8),1.9,(1.2,-6),.55);A2=look((1.05,-14.6),2.0,(1.1,-6),.15);d=b-a
    h=act('4h','hunt',[(a,dict(psi=20,pitch=-.5,aR=-1.35,mo=.8,sm=1.,br=.8)),(a+.35*d,dict(aL=-1.5,aR=-1.7,eo=-1.)),(a+.7*d,dict(sq=1.05,aR=-2.3,aL=2.2))],a,b,hop=[(a+.15,.32,.16),(a+.55,.32,.16),(a+1.5,.3,.12)])
    j=act('4j','ji',[(a,dict(psi=22,pitch=-.7,tilt=.12,sm=-.1)),(a+.3*d,dict(pitch=-.9,hy=7,lean=.12,br=.5)),(a+.62*d,dict(psi=-8,pitch=.0,hy=0,lean=0,br=.9,tilt=-.16,aR=-2.4,eR=-1.3,mo=.1))],a,b)
    return s,cam(t,(a,A,1250),(b,A2,1300)),[P(h,t,-.55,-9.6),P(j,t,2.15,-11.0,1)],WET
def s5(t,a,b):
    s=room('mus');A=RC(.1,1.45,-5.3,.1,1.15,0);A2=RC(.15,1.45,-4.5,.2,1.10,0);w=[a+(b-a)*q for q in (.42,.60,.78)]
    up=0.;sq=0.
    for g in w:
        q=(t-g+.42)/.42
        if 0<q<1:up=.36*(ez(q/.55) if q<.55 else 1-((q-.55)/.45)**2)
        if 0<t-g<.16:sq=.05*(1-(t-g)/.16)
    m=act('5m','mus',[(a,dict(psi=20,pitch=-.4,lean=.18,sm=-.2,br=-.3,aR=-.9)),(a+.28*(b-a),dict(pitch=0.,lean=0.,br=.8,es=1.1)),(w[0]-.3,dict(aR=-1.75,eR=-.1)),(w[0],dict(aR=-1.15,sq=.96)),(w[1]-.3,dict(aR=-1.75,sq=1.02)),(w[1],dict(aR=-1.15,sq=.96)),(w[2]-.3,dict(aR=-1.75,sq=1.02)),(w[2],dict(aR=-1.15,sq=.97)),(w[2]+.25,dict(psi=24,br=-.2,ba=.5,sq=1.,lx=2))]+bl(a+.5),a,b)
    h=act('5h','hunt',[(a,dict(psi=16,mo=.5,sm=1.,aR=-1.1)),(a+.3*(b-a),dict(mo=.0,sm=-.3,aR=0.,es=1.2,br=.8)),(w[0],dict(lean=-.12,hy=5,es=1.35)),(w[1],dict(lean=-.20,hy=9,psi=2)),(w[2],dict(psi=-16,lx=-2,hy=12,tilt=.1,es=1.05,sm=-.8))],a,b)
    return s,cam(t,(a,A,1330),(b,A2,1350)),[P(m,t,-1.3,.35,y=.14),P(h,t,1.6,.35,1,y=.14,ex=dict(sweat=1 if t>w[0] else 0)),I('hippo',.25,-.25,y=.78+up,size=.34)],dict(sat=.92,con=1.1)
def laugh(n,who,a,b,ph_,arm):
    K=[(a,dict(eo=-1.,mo=.8,sm=1.,mw=1.2,aR=arm,psi=14))];x=a+ph_;i=0
    while x<b:K+=[(x,dict(sq=.95 if i%2 else 1.05,hy=4 if i%2 else -1,tilt=(.10 if i%4<2 else -.12),pitch=.45 if i%4<2 else .1,aR=arm+(.18 if i%2 else -.12)))];x+=.15;i+=1
    return act(n,who,K,a,b)
def s6(t,a,b):
    s=room('laugh');A=RC(0,1.35,-5.6,0,1.2,0);A2=RC(0,1.25,-4.5,0,1.05,0)
    h=act('6h','hunt',[(a,dict(psi=14,sm=-.7,br=.5)),(a+.5,dict(psi=-14,hy=3)),(a+1.0,dict(psi=6,pitch=-.7,hy=9,tilt=.14,eo=.7,sm=-1.,bend=8,sq=.97)),(a+1.9,dict(ba=.9,tilt=0.,pitch=-.4))],a,b)
    return s,cam(t,(a,A,1400),(b,A2,1420)),[P(laugh('6a','ed',a,b,0,-1.4),t,-1.85,-.2,y=0),P(laugh('6b','ed2',a,b,.06,-.7),t,-1.02,.6,y=0),P(laugh('6c','son',a,b,.10,-1.0),t,1.02,.6,1,y=0),P(laugh('6d','mus',a,b,.03,-1.45),t,1.85,-.2,1,y=0),P(h,t,0,-1.2,y=0,ex=dict(red=.7*k_(t,a+.6,b)))],DAY
def lamp(k,c,f,t,x,y,z,r=.60,s=1.08):
    q=sea._pj([[x,Y0+y,z]],np.array(c,float),f*1280/1920,1280,720)[0];return dict(NT,glow=((q[0]/1280,q[1]/720,r,s*(1+.03*math.sin(t*9)+.02*math.sin(t*23))),))
def s7(t,a,b):
    s=room('home');A=RC(-.1,1.35,-4.9,-.1,1.15,0);A2=RC(.35,1.35,-3.9,.45,1.20,0);hit=T(9,.50);v=T(9,.62)
    h=act('7h','huntb',[(a,dict(psi=16,pitch=-.6,ba=.8,sm=-.8,hy=4,aR=-.9,eR=-.6,tilt=.05)),(T(9,.2),dict(psi=-8,tilt=-.08)),(hit-.38,dict(aR=-2.6,eR=-.2,hy=-3,sq=1.05,lean=-.10)),(hit,dict(aR=-1.15,eR=-.1,hy=8,sq=.93,lean=.16)),(v,dict(psi=0.,pitch=.15,hy=0.,sq=1.,lean=.04,br=0.,ba=1.1)),(v+.35,dict(aR=-2.35,eR=-.5,tilt=.06)),(T(9,.85),dict(tilt=-.06,sq=1.03)),(T(9,.95),dict(sq=1.))],a,b)
    o=act('7s','son',[(a,dict(psi=16,sm=0.,br=.3,aR=.0)),(T(9,.25),dict(tilt=.12)),(hit,dict(hy=12,sq=.92,es=1.35,br=1.,mo=.4,sm=-.3,aR=-.8,aL=.7)),(hit+.14,dict(hy=0,sq=1.07)),(hit+.45,dict(sq=1.,aR=-.2,aL=0.,mo=.15)),(T(9,.88),dict(tilt=-.1,mo=0.,sm=.5,es=1.1))]+bl(T(9,.15)),a,b,hop=[(hit+.10,.26,.10)])
    j=.05*math.exp(-9*(t-hit))*abs(math.sin(30*(t-hit))) if t>hit else 0
    c,f=cam(t,(a,A,1400),(hit,A,1400),(b,A2,1420));c[1]+=j*.5
    return s,(c,f),[I('lamp',-1.95,-.25,y=.78+j,size=.62),I('pith',-1.35,-.35,y=.79+j*.7,size=.26),P(h,t,.0,-.9,1,y=0,ex=dict(teeth=1 if t>v-.1 else 0,red=.55*k_(t,a,v))),P(o,t,1.75,1.0,1,y=0)],lamp('home',c,f,t,-1.95,1.25,-.25)
def neckheld(P,O,ink,G,E):G(f'rotate({-ren.pup.EXT["aR"]*.5*57.3:.1f} 1 43) translate(2 78)');P('M-6 -30Q-2 -62 -12 -84Q-16 -98 0 -104Q18 -106 28 -94Q26 -86 10 -87Q8 -60 12 -30Z','#8a7a55');O(6,-96,2.4,2.4,'#33282b');E()
def s8(t,a,b):
    s=room('son');A=RC(.2,1.35,-4.6,.2,1.05,0);A2=RC(.35,1.35,-3.5,.42,1.18,0);d=T(10,.72);u=k_(t,d-.75,d)
    o=act('8s','son',[(a,dict(psi=20,pitch=-.7,aR=-1.3,aL=-1.2,eR=-.3,eL=-.4,sm=0.,ba=.3)),(T(10,.12),dict(aR=-1.1,tilt=.10)),(T(10,.24),dict(aR=-1.45,tilt=-.05)),(T(10,.36),dict(aR=-1.1,tilt=.10,psi=6,pitch=-.2)),(d-.95,dict(psi=22,pitch=.2,aR=-2.0,eR=-.25,tilt=0.)),(d-.75,dict(aR=-1.95)),(d-.05,dict(aR=-1.35,pitch=-.4,sq=.96)),(d+.12,dict(sq=1.04,br=.6)),(d+.35,dict(psi=0.,pitch=.1,sq=1.,aR=-.9,eR=-.9,ba=0.,sm=1.,eo=.55)),(d+.8,dict(mo=.35,tilt=.12))]+bl(T(10,.3)),a,b)
    w=.03*math.exp(-7*(t-d))*math.sin(26*(t-d)) if t>d else .006*math.sin(t*7)*(t<d-.9)
    c,f=cam(t,(a,A,1500),(b,A2,1500))
    C_=[P(o,t,-.30,-.05,y=.16,holdR=neckheld if d-.95<t<d-.12 else None,fR='fist' if t>d-.95 else 'open'),I('hull',.42,-.8,y=.80+abs(w),size=.80),I('lamp',1.55,-.45,y=.78,size=.62)]
    if t>=d-.12:C_.append(I('neck',.42-.10*(1-k_(t,d-.12,d)),-.80,y=.80+.354+.13*(1-k_(t,d-.12,d)),size=.80))
    return s,(c,f),C_,lamp('son',c,f,t,1.55,1.25,-.45)
def s9(t,a,b):
    s=room('lake');A=look((1.9,-15.6),1.5,(2.2,-6),1.35);A2=look((2.05,-15.1),1.45,(2.4,-6),1.28);d=T(11,.62);fl=T(11,.90)
    h=act('9h','hunt',[(a,dict(psi=18,eo=.6,aR=-1.2,eR=-.4)),(T(11,.4),dict(aR=-1.6,psi=24)),(d,dict(lean=.22,hy=9,aR=-1.35,aL=-1.2,pitch=-.1,ba=.4)),(fl-.05,dict(sq=.95)),(fl+.1,dict(sq=1.05,eo=-1.,ba=0.,mo=.7,sm=1.,lean=0.,hy=0.)),(fl+.35,dict(sq=1.))],a,b)
    o=act('9s','son',[(a,dict(psi=20,aR=-1.35,aL=-1.2,pitch=-.3)),(d-.5,dict(lean=.30,hy=14,aR=-1.0,aL=-.9)),(d,dict(lean=.34,hy=16,pitch=-.6)),(d+.25,dict(lean=-.10,hy=2,aR=-.3,aL=.2,sm=1.,br=.5)),(fl,dict(aR=-1.9,aL=1.9,eo=-1.,mo=.6))],a,b,walk=[(a,a+.9,.7),(d+.35,d+.7,-.3)])
    u=k_(t,a+.75,d);ox=2.35-.7+.7*min(1,(t-a)/.9);sx=ox+.72+(4.15-ox-.72)*u;yw=.62;ys=yw*(1-u)+(-.10+.035*math.sin(t*3.1)*(t>d))*u;sz=.72
    c,f=cam(t,(a,A,1300),(b,A2,1330));G_=dict(WET)
    if t>=fl:G_['flash']=math.exp(-(t-fl)*9)
    return s,(c,f),[P(h,t,-.05,-11.3),I('cam',.95,-11.0,size=.72,flip=1),P(o,t,1.65,-9.7),I('sub',sx,-10.2,up=LX(sx,-10.2,ys)+(H(ox,-9.7)-0)*(1-u)*.8,size=.86)],G_
def s10(t,a,b):
    s=room('paper');A=RC(0,1.4,-5.2,0,1.15,0);A2=RC(-.1,1.4,-4.5,-.1,1.15,0);w=a+1.15
    d=act('10d','doc',[(a,dict(psi=18,sm=0.,aR=-.4)),(w,dict(aR=-1.35,eR=-.1,pitch=-.05,sq=.98)),(w+.3,dict(sq=1.,tilt=.08)),(T(12,.72),dict(psi=0.,br=.6,lx=-1,sm=.3)),(T(12,.92),dict(psi=18,tilt=-.05))]+bl(a+.6,T(12,.8)),a,b,walk=[(a,w,1.35)])
    e=act('10e','ed',[(a,dict(psi=-6,pitch=-.6,aR=-.8,sm=0.)),(w-.1,dict(psi=20,pitch=0.,br=.6)),(w+.2,dict(hy=8,sq=.93,es=1.3)),(w+.36,dict(hy=-4,sq=1.08,aR=-1.7,aL=-1.6,eR=-.1,eL=-.1,mo=.8,sm=1.,lean=.14)),(w+.9,dict(sq=1.,es=1.1)),(T(12,.8),dict(aR=-1.5,eo=-1.)),(T(12,.92),dict(aR=-1.75))],a,b,hop=[(w+.32,.34,.14)])
    h=act('10h','hunt',[(a,dict(psi=16,eo=.5,sm=.6)),(T(12,.45),dict(tilt=.12,br=.4)),(T(12,.72),dict(psi=0.,eo=1.,mo=.0,sm=1.)),(T(12,.80),dict(eo=.0)),(T(12,.88),dict(eo=.6))],a,b,walk=[(a,w+.25,1.1)])
    return s,cam(t,(a,A,1380),(b,A2,1400)),[P(e,t,-1.35,.3,y=.12),P(d,t,2.05,-.6,1,y=0,holdR=ph,fR='fist'),P(h,t,3.35,.75,1,y=0)],DAY
def s11(t,a,b):
    s=room('old');A=RC(0,1.25,-4.9,0,1.0,0);A2=RC(-.35,1.2,-4.0,-.40,1.0,0);K=[(a,dict(psi=16,eo=0.,sm=-.2,aR=-.5,eR=-.5,aL=-.3,eL=-.5,pitch=-.3))]
    x=T(13,.35);i=0
    while x<T(13,.97):K.append((x,dict(mo=(.40,.08,.28,.12)[i%4],pitch=(-.1,-.2,0.,-.15)[i%4],tilt=(.05,-.04)[i%2])));x+=.17;i+=1
    K+=[(T(13,.40),dict(eo=.6,aR=-1.0)),(T(13,.7),dict(aR=-.7,eo=.5)),(T(13,.97),dict(mo=0.,eo=0.,pitch=-.6))]
    o=act('11o','old',K,a,b);j=act('11j','jib',[(a,dict(psi=16,sm=-.2,aR=-.75,eR=-.4,aL=-.55,eL=-.7)),(T(13,.3),dict(pitch=-.2,br=.5,tilt=.08)),(T(13,.6),dict(lean=.08,tilt=-.04)),(T(13,.9),dict(pitch=-.7,eo=.0,br=.3,hy=4))]+bl(T(13,.2),T(13,.55)),a,b)
    return s,cam(t,(a,A,1420),(b,A2,1440)),[P(o,t,-1.05,-.35,y=.06),I('arms',-1.05,0,y=0,size=.86),I('chair',-1.05,.4,y=0,size=.95),I('lamp',-2.45,.6,y=.62,size=.55),P(j,t,1.05,-.5,1,y=0,holdR=hatheld,fR='fist',ex=dict(bun=1))],dict(sat=.74,con=1.08)
def s12(t,a,b):
    s=room('lake');A=look((1.6,-15.6),1.4,(2.6,-6),1.25);A2=look((1.75,-15.0),1.35,(2.65,-6),1.2);tp=T(14,.66);q=t-tp
    an=7*math.sin(t*2.3)+4*math.sin(t*3.7);an=an*(1+1.2*k_(t,T(14,.4),tp));yy=.03*math.sin(t*2.9);al=1.
    if q>0:an=an*(1-ez(q/.5))+(-104*back(q/.8));yy-=.16*ez(q/.8);al=1-.35*ez((q-.6)/.8)
    j=act('12j','ji',[(a,dict(psi=22,sm=0.,aR=.0)),(T(14,.25),dict(psi=0.,br=.6,tilt=.12,aR=-.9,aL=.9,eR=-1.3,eL=1.2)),(T(14,.45),dict(psi=22,aR=.1,aL=-.05,eR=-.3,eL=-.3,tilt=0.,br=.2)),(tp+.1,dict(es=1.3,br=1.,mo=.4,lean=-.12,hy=6)),(tp+.6,dict(es=1.,mo=0.,lean=0.,hy=0.,aR=-2.4,eR=-1.35,tilt=.16,br=.5,psi=14)),(tp+1.1,dict(tilt=.06)),(tp+1.35,dict(tilt=.17))]+bl(T(14,.35)),a,b)
    im=cut(lambda g:(g.o.append(f'<g opacity="{al:.2f}" transform="rotate({an:.2f} 260 360) translate(0 -45)">'),ren.subline(g),g.o.append('</g>')),SC)
    return s,cam(t,(a,A,1300),(b,A2,1320)),[P(j,t,.75,-11.7),I('',4.05,-10.2,up=LX(4.05,-10.2,-.47+yy),size=1.45,img=im,flat=1)],WET
def s13(t,a,b):
    s=room('pay');A=RC(.1,1.4,-5.2,.1,1.15,0);A2=RC(.15,1.4,-4.4,.25,1.2,0);A3=RC(1.1,1.45,-3.6,1.55,1.40,0);p=T(15,.35);m=T(16,.30);g=T(16,.62)
    h=act('13h','hunt',[(a,dict(eo=-1.,sm=1.,mo=.4,psi=10)),(p+.5,dict(mo=.8))]+[(p+.6+.16*i,dict(sq=.95 if i%2 else 1.05,tilt=.09 if i%4<2 else -.09)) for i in range(int((b-p)/.16))],a,b)
    e=act('13e','ed',[(a,dict(psi=18,mo=.3,sm=1.,aR=-.3)),(T(15,.5),dict(aL=-1.4,eL=-.2,eo=-1.)),(m-.25,dict(aR=.5,eo=1.)),(m,dict(aR=-1.35,eR=-.1,eo=-1.,mo=.75,sq=1.04)),(m+.3,dict(sq=1.)),(g+.4,dict(aR=-1.45,tilt=.1))],a,b)
    d=act('13d','doc',[(a,dict(psi=16,sm=0.,aR=-1.2)),(T(15,.6),dict(psi=2.,lx=-1,br=.4)),(m,dict(psi=18,lx=0.,es=1.2,br=.8)),(g,dict(aR=-1.5,sm=.8,es=1.))]+bl(T(15,.3)),a,b)
    j=act('13j','ji',[(a,dict(psi=18,sm=.2)),(p+.4,dict(psi=-10,pitch=.1,br=.5)),(m,dict(psi=18,eo=.55,sm=.8,aR=-1.2)),(g+.2,dict(psi=0.,aR=-.9,aL=.9,eR=-1.3,eL=1.2,tilt=.10,br=.6,eo=.6,sm=1.)),(g+.9,dict(tilt=-.06)),(b-.8,dict(eo=0.)),(b-.70,dict(eo=.6))],a,b)
    pop=.42*back((t-p)/.45)-.42
    return s,cam(t,(a,A,1380),(T(16,.1),A2,1380),(T(16,.75),A2,1380),(b,A2,1400)),[P(e,t,-1.80,-1.1,y=0,holdR=money if t>m-.12 else None,fR='fist'),P(d,t,.06,-1.1,1,y=0,holdR=ph,fR='fist'),P(j,t,2.35,-.5,1,y=0),P(h,t,1.92,3.9,1,y=.38+pop*1.8)],DAY
def shot(t,W,ex=None):
    s,(c,f),A,g=scene(t);A=[x for x in A if x];im=real(s,t,c,f,A,W,ex or (9 if W>1300 else 5));fl=g.pop('flash',0) if 'flash' in g else 0;im=grade(im,**g)
    if fl>.02:im=np.clip(im.astype(F)+255*fl,0,255).astype(np.uint8)
    for k in [k for k in sea._rl if k[0] in DYN]:del sea._rl[k]
    DYN.clear();KEEP.clear();return im
grade=N.grade
if __name__=='__main__':
    if sys.argv[1]=='at':
        W=int(sys.argv[3])
        for t in sys.argv[4:]:
            t0=time.time();cv2.imwrite(f'{sys.argv[2]}_{float(t):06.2f}.png',shot(min(float(t),END-.05),W));print(t,'%.1f'%(time.time()-t0),end=' | ',flush=True)
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p {sys.argv[3]}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(shot(i/FPS,1920).tobytes())
        p.stdin.close();assert p.wait()==0
