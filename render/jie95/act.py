# -*- coding: utf-8 -*-
"""第一章试片 20 秒。python3 act.py bg（先算屋里两张底图）| at 图 比例 秒… | 起 止 名.mp4"""
import sys,os
from room import *
FPS=25;T_=20.
SH=[('A',0,6.9),('B',6.9,12.3),('C',12.3,15.7),('D',15.7,17.7),('E',17.7,20.)]
cx,cz=.75,.75;OS=1.05
CA=lk(np.array([cx-.05,Y0+1.42,cz-1.18]),[cx+.04,Y0+.56,cz+.10]);FA=1180.
PC=np.array([-1.35,Y0+1.55,-2.35]);CC=lk(PC,[.62,Y0+.86,1.2]);FC_=1010.
def grade(im,ev=.74): # 屋里的底图：线性→成片色
    im=im*np.array([.95,1.0,1.13],F);bg=film(im[...,::-1],ev);H_,W_=im.shape[:2];w4,h4=W_//4,H_//4;gl=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(im[...,::-1]*ev-1.1,0,3),(w4,h4),interpolation=cv2.INTER_AREA),(0,0),w4/40),(W_,H_));return np.clip(1-(1-bg)*(1-np.clip(gl*.10,0,1)),0,1)
def bake():
    R_=Room();W,Hh=1920,1080
    for n,c,f in[q for q in(('A',CA,FA/OS),('C',CC,FC_/OS)) if len(sys.argv)<3 or q[0] in sys.argv[2]]:
        t0=time.time();c=np.array(c,F);R_.draw([]);lib.clear_cards();lib.setmask(None,0);im=np.zeros((Hh,W,3),F);lib.gi(W//3,Hh//3,fp(c),ct.c_float(f/3),SPP[0],None);lib.shoot_room(W,Hh,fp(c),ct.c_float(f),SPP[1],ct.c_float(.012 if n=='A' else .014),ct.c_float(1.35 if n=='A' else 2.7),None,fp(im));cv2.imwrite(f'bg_{n}.png',(grade(im)*65535).astype(np.uint16));print(n,'%.0fs'%(time.time()-t0),flush=True)
_b={}
def bg(n,W):
    if (n,W) not in _b:q=cv2.imread(f'bg_{n}.png',-1).astype(F)/65535;_b[n,W]=q if W==1920 else cv2.resize(q,(W,W*9//16),interpolation=cv2.INTER_AREA)
    return _b[n,W]
def sway(im,dx,dy,ro,s=OS):
    h,w=im.shape[:2];k=w/1920;M=cv2.getRotationMatrix2D((w/2,h/2),ro,s);M[:,2]+=[dx*k,dy*k];return cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
grain=lambda im,i,a=.007:np.clip(im+np.random.default_rng(i).normal(0,a,im.shape[:2]+(1,)).astype(F),0,1)
# ---------- 烟、火、土粒 ----------
def _puffs():
    O=[];r=np.random.default_rng(5);y,x=np.mgrid[-1:1:96j,-1:1:96j].astype(F);rr=np.sqrt(x*x+y*y)
    for i in range(8):
        n=noise3(np.stack([x*2.6+i*9,y*2.6,x*0],-1).reshape(-1,3),40+i,4).reshape(96,96).astype(F);a=np.clip((1-rr-.10)*1.8+n*1.1*(rr<.95),0,1)*np.clip((1-rr)*5,0,1);h_=cv2.GaussianBlur(a+.35*n,(0,0),2.);sh=np.clip(.55+(cv2.Sobel(h_,5,1,0,ksize=3)*-.9+cv2.Sobel(h_,5,0,1,ksize=3)*1.0)*1.4,.15,1.);O.append((a.astype(F),sh.astype(F)))
    return O
PF=_puffs()
def blob(im,x,y,r,i,col,al,rot=0.,add=0): # 一团烟或火，im 是 float BGR
    h,w=im.shape[:2]
    if r<1 or x<-r or y<-r or x>w+r or y>h+r or al<.004:return
    a,s=PF[i%8];k=r/48.;c_,s_=math.cos(rot)*k,math.sin(rot)*k;x0,y0,x1,y1=int(max(0,x-r*1.45)),int(max(0,y-r*1.45)),int(min(w,x+r*1.45+1)),int(min(h,y+r*1.45+1))
    if x1<=x0 or y1<=y0:return
    M=np.float32([[c_,-s_,x-x0-48*c_+48*s_],[s_,c_,y-y0-48*s_-48*c_]]);A=cv2.warpAffine(a,M,(x1-x0,y1-y0))[...,None]*al;S=cv2.warpAffine(s,M,(x1-x0,y1-y0),borderValue=.5)[...,None];d=im[y0:y1,x0:x1];c=np.array(col,F)
    d[:]=d+A*c*(1-np.clip(d,0,1)*.5) if add else d*(1-A)+A*c*(.45+.85*S)
def glow(im,x,y,r,col,al):
    h,w=im.shape[:2];x0,y0,x1,y1=int(max(0,x-r)),int(max(0,y-r)),int(min(w,x+r+1)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(F);q=np.clip(1-np.sqrt((xx-x)**2+(yy-y)**2)/r,0,1)**2.4*al;d=im[y0:y1,x0:x1];d[:]=1-(1-np.clip(d,0,1))*(1-np.clip(q[...,None]*np.array(col,F),0,1))
# ---------- A 第一视角：抓土、撒土、钻进去 ----------
HR=tr([(0,(1500,915,190,.16)),(1.5,(930,925,186,-.16)),(2.35,(900,890,182,-.20)),(3.0,(1180,400,215,-1.0)),(4.0,(1090,330,218,-1.12)),(4.5,(1130,350,218,-1.02)),(4.85,(1060,318,218,-1.16)),(5.2,(1110,345,218,-1.04)),(5.55,(1050,320,218,-1.14))],1.7,.66,-.25)
HL=tr([(0,(430,915,190,-.16)),(1.6,(400,935,190,-.20)),(3.0,(330,990,190,-.24)),(5.6,(350,960,190,-.2))],1.4,.7,-.2)
CU=tr([(0,(.35,)),(1.35,(-.05,)),(1.95,(.95,)),(4.05,(.62,)),(4.3,(.82,)),(4.5,(.60,)),(4.72,(.82,)),(4.95,(.6,)),(5.2,(.8,)),(5.45,(.55,))],3.2,.55,-.2)
_g=np.random.default_rng(12);GR=[(_g.uniform(4.12,5.95),_g.uniform(-60,75),_g.uniform(-45,40),_g.uniform(-170,150),_g.uniform(150,400),_g.uniform(2.,7.5),_g.uniform(0,6),_g.uniform(.75,1.2),_g.integers(3)) for _ in range(430)]
def grains(im,t,hx0,hy0,k,front):
    for i,(t0,ox,oy,dx,dy,r,ro,c,q) in enumerate(GR):
        u=(t-t0)/.46
        if u<0:continue
        sx,sy=HR(t0)[0]-215+ox,HR(t0)[1]-20+oy;X1,Y1=sx+dx,sy+dy+30
        if u<1:
            if not front:continue
            e=u*u;s=1-.42*e;x=sx+(X1-sx)*u;y=sy+(Y1-sy)*e-26*u*(1-u)*4;L_=min(14,2+30*u)*k
            P=np.array([[math.cos(ro+a+u*4)*r*w_,math.sin(ro+a+u*4)*r*w_] for a,w_ in((0,1),(1.3,.8),(2.5,1.05),(3.9,.75),(5.1,.95))])*s*k+[x*k,y*k];col=np.array([.15,.25,.37])*c*1.2;cv2.fillPoly(im,[np.round(P*8).astype(np.int32)],col.tolist(),cv2.LINE_AA,3);cv2.fillPoly(im,[np.round((P*.45+np.array([x*k,y*k])*.55+[r*.18*k,-r*.2*k])*8).astype(np.int32)],(col*1.9).tolist(),cv2.LINE_AA,3)
        elif not front:
            v=(t-t0-.46)
            if r>3.2 and v<.9:blob(im,X1*k,(Y1-14*min(1,v*3))*k,(9+34*(1-math.exp(-v*4)))*(r/5)*k,i,(.52,.66,.76),.62*(1-v/.9)**1.5,ro)
            cv2.circle(im,(int(X1*k*8),int(Y1*k*8)),max(4,int(r*.62*k*8)),(.13,.21,.31),-1,cv2.LINE_AA,3)
def shotA(t,W):
    k=W/1920;B_=bg('A',W).copy();grains(B_,t,0,0,k,0);r,l=HR(t),HL(t);cu=max(-.1,min(1.,CU(t)[0]));q=[cu,cu*.96,cu*.98,cu]
    im8=(np.clip(B_,0,1)*255).astype(np.uint8)
    im8=hands.paste(im8,hands.hand((.35,.3,.3,.35),.35,l[3],1,0,1.,'#e0a43a','#c98a28'),l[0]*k,l[1]*k,l[2]*k,l[3],(-40*k,26*k,14*k,.45))
    hi=ez((t-2.3)/.5);im=im8.astype(F)/255;grains(im,t,0,0,k,1);
    if 2.1<t<3.4: # 抬手时漏下来几粒
        for j in range(16):
            u=(t-2.1-j*.06)/.4
            if 0<u<1:cv2.circle(im,(int((HR(2.1+j*.06)[0]-40+j*7%50)*k),int((HR(2.1+j*.06)[1]-60+260*u*u)*k)),max(1,int((2+j%3)*k)),(.12,.19,.29),-1,cv2.LINE_AA)
    im8=(np.clip(im,0,1)*255).astype(np.uint8);hq=hands.hand(q,min(1,max(0,cu*1.05)),r[3],-1,0,1.,'#e0a43a','#c98a28');hq=np.vstack([hq[:-120],cv2.resize(hq[-120:],(hq.shape[1],620),interpolation=cv2.INTER_LINEAR)]);im8=hands.paste(im8,hq,r[0]*k,r[1]*k,r[2]*k,r[3],((-40-110*hi)*k,(26+120*hi)*k,(14+30*hi)*k,.45-.12*hi))
    im=sway(im8.astype(F)/255,5*math.sin(t*1.1)+3*math.sin(t*2.3),4*math.sin(t*1.7+1),.12*math.sin(t*.9))
    z=(t-6.25)/.65
    if z>0: # 一头扎进沙盒
        e=z**2.6;s=1+13*e;x,y=700*k,400*k;h_,w_=im.shape[:2];ac=np.zeros_like(im);n=7
        for j in range(n):sj=s*(1+.10*e*j/n*3);ac+=cv2.warpAffine(im,np.float32([[sj,0,(x+(w_/2-x)*0)-sj*x+(w_/2-x)*e],[0,sj,y-sj*y+(h_*.55-y)*e]]),(w_,h_),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)/n
        im=ac;wv=ez((z-.55)/.45);im=im*(1-wv)+np.array([.93,.88,.80],F)*wv
    return im
# ---------- B 小人视角：天上的手、火流星 ----------
_c={}
def isl(e):
    if e not in _c:_c.clear();lib.setscene(3);_c[e]=Isle(1)
    lib.setscene(3);lib.setL(ct.c_float(.80),ct.c_float(.52),ct.c_float(-.36),0);return _c[e]
lib.setscene(3)
PB=[.9,H(.9,-15.)+1.30,-15.];CB=lk(np.array(PB),[-9.,PB[1]+7.6,20.]);FB=1000.
WHO=[('a4',-3.0,-8.9),('a1',-1.75,-9.9),('a2',.10,-10.4),('a3',1.45,-9.3),('a5',-.75,-8.1)]
def actB(i):
    d=.12*i;s=[1,-1,-1,1,-1][i];K_=[(0,dict(psi=(14,20,-8,-16,10)[i],sm=.7,aR=.1)),(.35+d*.5,dict(psi=0,pitch=.9,br=.5,ly=-2,sm=.2,mo=.15,mw=.7)),(1.45+d*.4,dict(es=1.3,mo=.6,mw=.8,sm=-.3,br=.9,aR=-.7,eR=-.8,aL=.4))]
    go=(2.75+.22*i) if i!=2 else 9;K_+=[(2.20+d*.3,dict(hy=15,sq=.92)),(2.36+d*.3,dict(hy=-3,sq=1.09,aR=-2.3,aL=2.1,mo=.9)),(2.66+d*.3,dict(hy=8,sq=.95)),(2.8+d*.3,dict(hy=0,sq=1.))]
    if i==2:K_+=[(3.3,dict(hy=14,aR=-1.9,aL=-1.7,eR=-1.5,eL=-1.5,pitch=.3,eo=-.0,mo=.25,sm=-1,lean=.12,bend=8))]+[(3.4+.09*q,dict(hx=1.6*(-1)**q)) for q in range(20)]
    else:K_+=[(go,dict(psi=26,pitch=.1,aR=-1.2,aL=.2,lean=.10,mo=.9,es=1.25))]
    V=2.9;j0=2.36+d*.3+.02;ps=lambda t:(V*max(0,t-go-.1),.34*4*((t-j0)/.36)*(1-(t-j0)/.36) if 0<t-j0<.36 else 0.);return Actor(WHO[i][0],K_,5.6,ps,lambda t:(V*max(0,t-go-.1),ez((t-go)/.18))),(1 if s>0 else -1)
AB=None
ME=[(1.35,(-150,205,560),(-64,24,215),2.05,1.),(1.75,(60,260,700),(38,2,240),2.6,1.1),(2.2,(-40,150,300),(-19,2.2,64),2.75,.8),(2.5,(-330,300,700),(-125,10,250),3.3,1.2),(2.95,(150,240,480),(60,1,150),3.55,1.1),(3.2,(-110,130,240),(-24,2.4,44),3.95,.8),(3.5,(20,260,620),(-60,38,250),4.15,1.5),(3.8,(-420,300,640),(-170,12,280),4.6,1.2),(3.9,(210,260,560),(95,1,210),4.75,1.2)]
_m=np.random.default_rng(31);ME+=[(1.1+.13*i,(_m.uniform(-600,500),_m.uniform(260,430),_m.uniform(700,1200)),(_m.uniform(-420,330),4.,_m.uniform(420,900)),1.1+.13*i+_m.uniform(.8,1.3),_m.uniform(.6,1.)) for i in range(26)]
def pj(P,c,f1,W,Hh):
    ya,pi=c[3],c[4];fw=np.array([math.sin(ya)*math.cos(pi),math.sin(pi),math.cos(ya)*math.cos(pi)]);rt=np.array([math.cos(ya),0,-math.sin(ya)]);up=np.cross(fw,rt);q=np.array(P,float)-np.array(c[:3],float);d=max(q@fw,.2);return W/2+q@rt/d*f1,Hh/2-q@up/d*f1,f1/d
def fire(im,t,c,f1,W,Hh): # 火流星：烟尾、火头、落地炸开；远的先画
    for n,(t0,a,b,t1,sz) in sorted(enumerate(ME),key=lambda q:-q[1][2][2]):
        a,b=np.array(a),np.array(b);far=np.clip(b[2]/900,0,1)
        if t<t0:continue
        xa,ya,sa=pj(a,c,f1,W,Hh);xb,yb,sb=pj(b,c,f1,W,Hh);nj=int(np.clip(math.hypot(xb-xa,yb-ya)/max(1.,1.5*sz*(sa+sb)/2*1.25),30,190))
        for j in range(nj): # 烟尾
            u=j/nj;tj=t0+(t1-t0)*u;age=t-tj
            if age<0:break
            p=a+(b-a)*u;x,y,s=pj(p,c,f1,W,Hh);r=max(1.2,(1.5+8.5*(1-math.exp(-age*1.5)))*sz*s*1.25);hot=math.exp(-age*7.);al=.34*math.exp(-age*.55)*(1-.45*far)*(1-.0*hot);col=np.array([.30,.32,.36])*(1-hot)+np.array([.10,.42,.95])*hot;blob(im,x,y-age*6*s*.3,r,n*5+j,col*(1-far*.2)+far*.14,al,n+j*1.7)
            if hot>.12:blob(im,x,y,r*.9,n*3+j,(.10,.45,1.0),hot*.9,j*2.1,1)
        if t<t1:x,y,s=pj(a+(b-a)*(t-t0)/(t1-t0),c,f1,W,Hh);r=3.4*sz*s*1.3;glow(im,x,y,r*9,(.18,.45,.95),.75);glow(im,x,y,r*2.6,(.65,.9,1.),1.);blob(im,x,y,r*1.1,n,(.55,.88,1.05),1.,t*9)
        else:
            v=t-t1;x,y,s=pj(b,c,f1,W,Hh);R=sz*s*15
            if v<.5:glow(im,x,y,R*7*(1-.4*v),(.45,.75,1.),(1-v/.5)**1.4)
            for j in range(26):
                q=np.random.default_rng(n*50+j);an=q.uniform(-.15,3.29);sp=q.uniform(.4,1.)*R*(1-math.exp(-v*3.2))*1.5;px=x+math.cos(an)*sp*.95;py=y-abs(math.sin(an))*sp*1.0-(6*v*s*q.uniform(.3,2.0));hot=math.exp(-v*q.uniform(1.8,3.4));col=np.array([.22,.23,.27])*(1-hot)+np.array([.12,.48,1.05])*hot;blob(im,px,py,R*(.35+.75*(1-math.exp(-v*1.8)))*q.uniform(.6,1.1),n+j,col*(1-far*.2)+far*.12,.80*min(1,v*14)*math.exp(-v*.35),an*3)
                if hot>.25:blob(im,px,py,R*.5*q.uniform(.5,1.),j,(.14,.52,1.),hot*.8,an,1)
            for j in range(16): # 溅起来的碎块
                q=np.random.default_rng(n*70+j);an=q.uniform(.35,2.8);sp=q.uniform(12,34)*s*sz;X=x+math.cos(an)*sp*v;Y=y-math.sin(an)*sp*v+16*s*v*v
                if .25<v<1.6 and Y<y+R*.6:cv2.circle(im,(int(X*8),int(Y*8)),max(4,int(q.uniform(.18,.6)*s*sz*8)),(.10,.11,.13),-1,cv2.LINE_AA,3)
def shotB(t,W):
    global AB
    S=isl('B')
    if AB is None:AB=[actB(i) for i in range(5)]
    Hh=W*9//16;k=W/1920;c=CB;f1=FB*k;L=[]
    for i,(w,x,z) in enumerate(WHO):
        A_,d=AB[i];s=A_.at(t);X=x+d*s['X']
        if abs(X-.0)>7.5:continue
        L.append(dict(kind='x',o={},xz=(X,z),flip=0 if d>0 or s['X']<.02 else 1,up=s['up'],size=1.,img=draw(s,w,sc=2.),head=head_px(s,2.)))
    sea._rl.clear();im=real(S,t,c,FB,L,W,12 if W>1300 else 5,'B').astype(F)/255;ca=np.array(c,F)
    if 'sky' not in _c:mt=np.zeros((Hh,W),F);lib.matmap(W,Hh,fp(ca),ct.c_float(f1),fp(mt));_c['sky']=cv2.GaussianBlur((mt<0).astype(F),(0,0),.8)[...,None];mz=np.zeros((Hh*1,W,6),F);lib.gbuf(W,Hh,fp(ca),ct.c_float(f1),fp(mz));_c['z']=mz[...,0].copy()
    sk=_c['sky'];m=np.zeros((Hh,W),F);lib.cardmask(W,Hh,fp(ca),ct.c_float(f1),2,fp(m));m=m[...,None];o0=im.copy()
    # 天上那只手：罩着一层天色，搓两下，往上收
    yh=95-330*ez((t-2.6)/1.6)-160*(1-ez((t+.25)/.8));cu=.62+.22*math.sin(t*9)*(t<2.2);q=hands.hand((cu,cu*.95,cu*.98,cu),.8,3.14-.12,-1,0,1.,'#e0a43a','#c98a28');lay=cv2.warpAffine(q,hands.mat(880*k,yh*k,275*k,3.14-.12+.03*math.sin(t*9)*(t<2.2)),(W,Hh),flags=cv2.INTER_AREA);a=lay[...,3:];gy=(np.arange(Hh,dtype=F)/Hh)[:,None,None];fg=.34+.10*gy;rgb=lay[...,[2,1,0]]*(1-fg)+np.array([.86,.80,.70],F)*fg*a;al=a*sk;im=im*(1-al)+(rgb/np.maximum(a,1e-3))*al
    dk=ez((t-1.9)/2.4);gh=np.clip(1-(np.arange(Hh,dtype=F)/Hh)*1.0,0,1)[:,None,None];im=im*(1-sk*(1-al*.75)*.62*dk)+sk*(1-al*.75)*.62*dk*(np.array([.34,.42,.54],F)*gh+np.array([.36,.56,.80],F)*(1-gh));fx=im.copy();fire(fx,t,c,f1,W,Hh)
    # 近处的地面和小人挡在远处火光前面
    near=np.clip((_c['z']<34).astype(F),0,1)[...,None]*0;im=fx
    g_=im*(1-.30*dk)*np.array([1-.40*dk,1-.17*dk,1.+.04*dk],F);lum=g_.mean(2,keepdims=True);g_=g_+(lum-g_)*.12*dk;im=g_
    hit=sum(math.exp(-max(0,t-q[3])*7.)*(t>=q[3])*q[4]*(1.0 if q[2][2]<330 else .15) for q in ME);im=im+hit*.16*np.array([.35,.62,1.],F)*(1-np.clip(im,0,1))
    pe=o0*m;pc=pe*(1-.24*dk)*np.array([1-.32*dk,1-.12*dk,1+.02*dk],F)+hit*.10*m*np.array([.3,.6,1.],F);im=im*(1-m)+pc
    r=np.random.default_rng(int(t*25));sh=min(1.4,hit)*13;im=sway(im,r.uniform(-1,1)*sh,r.uniform(-1,1)*sh,r.uniform(-1,1)*sh*.02,1.03)
    w=1-ez(t/.35);return im*(1-w)+np.array([.93,.88,.80],F)*w
# ---------- C 第三人称：拍手、打哈欠、回床上 ----------
RM=None;AC_=None
def shotC(t,W):
    global RM,AC_
    if RM is None:RM=Room();s_=[]
    lib.setscene(3);lib.setL(*[ct.c_float(v) for v in RM.L],0);RM.draw([])
    if AC_ is None:
        cl=[(0,dict(psi=14,pitch=-.5,sm=.8,lean=.08,aR=-1.15,eR=-.55,aL=-1.05,eL=-.55))]
        for q in range(3):cl+=[(.12+.26*q,dict(aR=-1.45,aL=-.75)),(.25+.26*q,dict(aR=-1.12,aL=-1.08,sq=.985)),(.30+.26*q,dict(sq=1.))]
        cl+=[(1.0,dict(aR=.1,aL=-.05,eR=-.3,eL=-.3,lean=0,pitch=.1,psi=4)),(1.15,dict(pitch=.7,bend=-9,aL=2.35,eL=.5,aR=-.4,eR=-1.7,mo=1.,mw=.95,sm=-.1,eo=0.,sq=1.06,br=.4)),(1.95,dict(mo=.1,sm=.5,eo=.45,pitch=0,bend=3,aL=.05,eL=-.3,aR=.1,eR=-.3,sq=.97,br=0,psi=0)),(2.08,dict(sq=1.,psi=20,bend=5,eo=.6))]
        V=.95;AC_=Actor('ni',cl,3.8,lambda t:(V*max(0,t-2.12),0.),lambda t:(V*max(0,t-2.12),.62*ez((t-2.05)/.25)))
    k=W/1920;Hh=W*9//16;c=np.array(CC,F);f1=FC_/OS*k;s=AC_.at(t);fl=1 if t>=2.02 else 0;yaw=float(c[3]);X=np.array([math.cos(yaw),0,-math.sin(yaw)]);p=np.array([-.55,0.,.75])+np.array([-.62,0,-.785])*s['X'];lib.clear_cards();sea._rl.clear();rput(dict(img=draw(s,'ni'),head=head_px(s),p=tuple(p),flip=fl),yaw)
    B_=bg('C',W).copy();sm_=np.zeros((Hh,W),F);lib.shmask(W,Hh,fp(c),ct.c_float(f1),fp(sm_));sm_=cv2.GaussianBlur(sm_,(0,0),1.2*k)[...,None];B_=B_*(1-sm_*np.array([.40,.47,.52],F))
    x,y,sc=pj([p[0],Y0,p[2]],c,f1,W,Hh);yy,xx=np.mgrid[0:Hh,0:W].astype(F);B_=B_*(1-.55*np.exp(-(((xx-x)/(sc*.20))**2+((yy-y)/(sc*.055))**2)*1.3))[...,None]
    cq=np.zeros((Hh,W,4),F);lib.cardimg(W,Hh,fp(c),ct.c_float(f1),3,fp(cq));a=cq[...,3:];im=B_*(1-a)+cq[...,[2,1,0]]*np.array([.90,.95,1.0],F)*.97
    for q,(ox,oz,sz) in enumerate(((-.30,.10,1.),(-.12,-.12,.8),(.02,.16,.7),(-.42,-.10,.6))): # 沙盒里还在冒烟
        x,y,sc_=pj([cx+ox,Y0+.93,cz+oz],c,f1,W,Hh)
        for j in range(16):h_=(j/16+t*.16+q*.3)%1;blob(im,x+math.sin(j*1.9+t*.8+h_*4)*.05*h_*sc_,y-h_*.42*sc_*sz,(.018+.075*h_)*sc_*sz,q*3+j,(.33,.36,.40),.50*(1-h_)**1.1*min(1,h_*8),j+t*.3)
        glow(im,x,y,.05*sc_*sz,(.10,.40,.95),.7+.15*math.sin(t*9+q))
    for q in range(3): # 拍掉的土
        v=t-.27-.26*q
        if 0<v<.9:
            hx,hy,_=pj([p[0]+X[0]*.36,Y0+.80,p[2]+X[2]*.36],c,f1,W,Hh)
            for j in range(9):r=np.random.default_rng(q*20+j);an=r.uniform(0,6.28);d=(1-math.exp(-v*4))*sc*.17*r.uniform(.4,1);blob(im,hx+math.cos(an)*d,hy+math.sin(an)*d*.8+sc*.12*v*v,sc*(.03+.06*v),j,(.55,.66,.74),.34*(1-v/.9)**1.4,an)
    return sway(im,3*math.sin(t*.9),2*math.sin(t*1.3),0.,OS+.012*t/3.4)
# ---------- D/E 小人视角：刻石头 ----------
def slab(): # 一块立着的石板，上面刻着大手、火雨、小人
    n,m=300,380;W_,H_=1.5,1.95;u,v=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,m),indexing='ij');px=np.zeros((760,600),F)
    q=hands.hand((-.55,-.75,-.70,-.45),-.3,0,-1,0)[...,3];q=(q>.5)*1.;yy=np.mgrid[0:900,0:600][0];q=np.where(yy>560,0,q).astype(np.uint8);q=cv2.warpAffine(q,cv2.getRotationMatrix2D((300,330),180,.80),(600,760));q=np.roll(q,-118,0);ed=cv2.morphologyEx(q,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8));px=np.maximum(px,cv2.GaussianBlur(cv2.dilate(ed,np.ones((9,9),np.uint8)).astype(F),(0,0),1.6))
    r=np.random.default_rng(6);D_=np.zeros((760,600),np.uint8)
    for i in range(17):
        x,y=int(r.uniform(90,510)),int(r.uniform(415,560));cv2.circle(D_,(x,y),int(r.uniform(6,11)),1,-1);cv2.line(D_,(x+4,y-14),(x+11,y-42),1,5);cv2.line(D_,(x-5,y-13),(x-3,y-32),1,4)
    for x,h_ in((130,0),(215,8),(300,-4),(390,6),(470,0)):
        y=632+h_;cv2.circle(D_,(x,y),15,1,5);cv2.line(D_,(x,y+15),(x,y+48),1,6);cv2.line(D_,(x,y+48),(x-13,y+76),1,6);cv2.line(D_,(x,y+48),(x+13,y+76),1,6);cv2.line(D_,(x,y+24),(x-20,y+2),1,6);cv2.line(D_,(x,y+24),(x+20,y+2),1,6)
    px=np.maximum(px,cv2.GaussianBlur(D_.astype(F),(0,0),1.5));nn=noise3(np.stack([u*4,v*6,u*0],-1).reshape(-1,3),3,3).reshape(u.shape);n1=noise3(np.stack([u*14,v*18,u*0],-1).reshape(-1,3),4,1).reshape(u.shape)
    e=np.minimum(1-np.abs(u),np.minimum(v+.15,1-v-.10*np.abs(u)**2+.05*nn));dep=cv2.remap(px,((u*.5+.5)*599).astype(F),((1-v)*759).astype(F),cv2.INTER_LINEAR);z=-(.16*np.clip(e/.14,0,1)**.5)-.022*nn-.004*n1+.040*dep;wx=W_/2*(1-.10*v**2)*(1+.05*nn*(np.abs(u)>.9));V=np.stack([u*wx,v*H_*(1-.04*u*u),z],-1).reshape(-1,3)
    a=part(V,gridT(n,m,False),(.50,.47,.43));N=a[1]*np.sign(-a[1][:,2:3]+1e-9) if (a[1][:,2]>0).mean()>.5 else a[1];C=a[2].copy();C[:,:3]*=(1-.50*np.clip(dep,0,1)).reshape(-1,1);f=(a[0],N,C,a[3]);b=boxes([((0,H_*.44,.10),(W_*.44,H_*.47,.16))],(.45,.42,.39));return join([f,b])
CHI=None;SL=None
SX,SZ=1.35,-8.6
def tool(P,O,ink,G,E):P('M-3 26H5V62H-3Z','#8a6238');P('M-14 58H16V74H-14Z','#8f8a84');P('M-14 58H16V62H-14Z','#b5b0a8')
def sceneD(t,W,n):
    global CHI,SL
    S=isl('D')
    if CHI is None:
        K_=[(0,dict(psi=26,pitch=0.,lean=.10,aL=-1.30,eL=-.25,aR=-2.3,eR=-.7,ba=.6,sm=-.2,es=.95))]
        for q in range(8):b=.10+.42*q;K_+=[(b,dict(aR=-2.75,eR=-1.0,bend=-4)),(b+.20,dict(aR=-1.25,eR=-.25,bend=6,sq=.97)),(b+.26,dict(sq=1.,aR=-1.35))]
        K_+=[(2.85,dict(psi=0,aR=-.3,eR=-.5,aL=0.,pitch=.8,lean=0,bend=0,ba=0,br=.7,ly=-2,es=1.12,sm=-.3,tilt=.06)),(3.5,dict(psi=-8,tilt=-.05)),(3.75,dict(eo=0)),(3.83,dict(eo=1.))]
        CHI=Actor('a2',K_,4.6,lambda t:(0.,0.));SL=(add(slab(),24),xf((SX,H(SX,SZ)-.10,SZ),-.10,1.),(1.05,1.0,.95));S.fix=[f for f in S.fix if not(f[0]>=2 and math.hypot(f[1][0,3]-.8,f[1][2,3]+8.9)<1.7)]+[SL]
    k=W/1920;Hh=W*9//16;gx=.32;gz=-9.0;s=CHI.at(t)
    if n=='D':p=np.array([-.35,H(.3,-11.5)+.72,-11.9]);c=lk(p,[.62,p[1]+.42,-8.8]);f=1500.
    else:u=ez((t-2.0)/2.2);p=np.array([1.02+.10*u,H(1.,-11.8)+1.15+.08*u,-12.7+.75*u]);c=lk(p,[1.02+.10*u,p[1]+.02+.06*u,-8.8]);f=1330.
    sea._rl.clear();im=real(S,t+20,c,f,[dict(kind='x',o={},xz=(gx,gz),flip=0,up=0.,size=1.,img=draw(s,'a2',holdR=tool if t<2.85 else None,fR='fist',fL='fist'),head=head_px(s))],W,12 if W>1300 else 5,'D' if n=='D' else None).astype(F)/255
    f1=f*k;ca=np.array(c,F);mt=np.zeros((Hh,W),F);lib.matmap(W,Hh,fp(ca),ct.c_float(f1),fp(mt));sk=cv2.GaussianBlur((mt<0).astype(F),(0,0),.8)[...,None];m=np.zeros((Hh,W),F);lib.cardmask(W,Hh,fp(ca),ct.c_float(f1),2,fp(m));m=m[...,None];z_=np.zeros((Hh,W,6),F);lib.gbuf(W,Hh,fp(ca),ct.c_float(f1),fp(z_));fr=cv2.GaussianBlur((z_[...,0]>40).astype(F),(0,0),1.)[...,None]*(1-m)
    sm2=im.copy();T0=t+20
    for q,(bx,bz,sz) in enumerate(((-64,215,1.3),(-20,150,.8),(-125,250,1.4),(-60,250,1.7),(40,240,1.),(-170,280,1.3),(95,330,1.3))): # 远处还在冒的烟
        x,y,s_=pj([bx,8,bz],c,f1,W,Hh)
        for j in range(22):h_=((j/22+T0*.035)%1);blob(sm2,x+(h_*26+math.sin(j*2.1+T0*.3)*4*h_)*s_*sz,y-h_*78*s_*sz,(4+17*h_)*s_*sz,q*3+j,(.30,.33,.38),.55*(1-h_)**.8*min(1,h_*9),j*1.3+T0*.1)
        glow(sm2,x,y,22*s_*sz,(.10,.35,.85),.55+.1*math.sin(T0*7+q))
    im=im*(1-fr)+sm2*fr;hz=np.array([.40,.52,.66],F);sk_=sk*(1-m);im=im*(1-sk_*.50)+np.array([.36,.47,.60],F)*sk_*.50;im=im*(1-fr*.30)+hz*fr*.30;g_=im*np.array([.74,.86,.98],F)*.90;l_=g_.mean(2,keepdims=True);im=l_+(g_-l_)*.80
    if n=='D': # 凿子落下的火星和石粉
        x,y,s_=pj([gx+.62,H(gx,gz)+.93,gz-.02],c,f1,W,Hh)
        for q in range(8):
            v=t-(.10+.42*q+.27)
            if 0<v<.6:
                if v<.10:glow(im,x,y,s_*.16,(.55,.85,1.),.8*(1-v/.10))
                for j in range(10):r=np.random.default_rng(q*30+j);an=r.uniform(1.6,4.4);d=r.uniform(.25,1.)*s_*.75*v;X_,Y_=x+math.cos(an)*d,y-abs(math.sin(an))*d*.8+s_*1.3*v*v;cv2.circle(im,(int(X_*8),int(Y_*8)),max(5,int(r.uniform(.004,.011)*s_*8)),(.45,.50,.55),-1,cv2.LINE_AA,3)
                for j in range(3):blob(im,x-j*8*k,y+j*5*k,s_*(.03+.13*v),q+j,(.60,.66,.70),.35*(1-v/.6),j)
    r=np.random.default_rng(77) # 飘着的灰
    for j in range(60):x=(r.uniform(0,1)+.02*math.sin(T0+j)+T0*.015*r.uniform(.5,1.5))%1;y=(r.uniform(0,1)+T0*.03*r.uniform(.4,1.4))%1;cv2.circle(im,(int(x*W*8),int(y*Hh*8)),max(5,int(r.uniform(.8,2.6)*k*8)),(.62,.66,.70),-1,cv2.LINE_AA,3)
    return im
def frame(i,W=1920):
    T=i/FPS;n,a,b=next((q for q in SH if q[1]<=T+1e-6<q[2]),SH[-1]);t=T-a;im=shotA(t,W) if n=='A' else shotB(t,W) if n=='B' else shotC(t,W) if n=='C' else sceneD(t if n=='D' else t+2.0,W,n)
    im=grain(im.astype(F),i);return (im*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='bg':bake()
    elif sys.argv[1]=='at':
        W=int(1920*float(sys.argv[3]))//2*2;I=[]
        for t in sys.argv[4:]:t0=time.time();I.append(frame(round(float(t)*25),W).copy());cv2.putText(I[-1],t,(8,22),0,.6,(255,255,255),2);print(t,'%.1fs'%(time.time()-t0),flush=True)
        w=3;I+=[I[0]*0]*(-len(I)%w);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[j:j+w]) for j in range(0,len(I),w)]),[1,92])
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close();assert p.wait()==0
