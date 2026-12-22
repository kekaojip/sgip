# -*- coding: utf-8 -*-
"""海岛场景 + 圆头小人。python3 sea.py 图名前缀 比例 镜头…（1 荒岛 2 神殿全景 3 近景）"""
import sys,time,math,cv2,numpy as np,ctypes as ct
import isle as I_
from isle import *
import figs,cast
from cast import body,conch
from geo import lib,fp
REAL=1;F=np.float32;K=1.62/300;MD=np.array([.12,.196,1.]);MD/=np.linalg.norm(MD)
def who(kind,o,xz,flip=0,up=0.,size=1.):return dict(kind=kind,o=o,xz=xz,flip=flip,up=up,size=size)
_rl={}
def relight(q,flip,k=1.,head=None):
    """给平面小人打光：剪影鼓起来当体积，太阳在画面右前上方，背光面吃天光，脚边吃沙子的反光。k 是写实的程度"""
    key=(id(q),flip,k)
    if key in _rl:return _rl[key][1]
    h,w=q.shape[:2];al=q[...,3];c=q[...,:3]/np.maximum(al,1e-3)[...,None];u=w/520.
    def bump(m,R):d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/u;d=np.minimum(d/R,1);return cv2.GaussianBlur(np.sqrt(1-(1-d)**2)*R,(0,0),2.2*u)
    lab=cv2.cvtColor(c.astype(F),cv2.COLOR_RGB2LAB);white=((np.hypot(lab[...,1],lab[...,2])<14)&(lab[...,0]>80)&(al>.5)).astype(F)   # 脸和手单独鼓，跟壳帽分开
    white=cv2.morphologyEx(white,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(31*u),)*2))
    H_=bump(al,46)*.75+bump(np.clip(al-white,0,1),13)*.75;gx=cv2.Sobel(H_,cv2.CV_32F,1,0,ksize=3)/8*u;gy=cv2.Sobel(H_,cv2.CV_32F,0,1,ksize=3)/8*u;n=np.stack([-gx,gy,np.ones_like(gx)*.85],-1);n/=np.linalg.norm(n,axis=2,keepdims=True)
    yy,xx=np.mgrid[0:h,0:w].astype(F)   # 脸和手按圆球算，不起棱
    if head is not None:
        cx,cy,R=head;a_,b_=(xx-cx)/(R*1.03),(cy-yy)/(R*1.03);m=cv2.GaussianBlur((sm(1.06,.98,np.sqrt(a_*a_+b_*b_))*white).astype(F),(0,0),1.2*u)[...,None];n=n*(1-m)+np.stack([a_,b_,np.sqrt(np.clip(1-a_*a_-b_*b_,.02,1))],-1)*m
    for cn in () if head is not None else cv2.findContours((white>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(cn)<60*u*u:continue
        (cx,cy),R=cv2.minEnclosingCircle(cn);R*=1.04;a_,b_=(xx-cx)/R,(cy-yy)/R;m=np.zeros((h,w),np.uint8);cv2.drawContours(m,[cn],-1,1,-1);m=cv2.GaussianBlur(m.astype(F),(0,0),1.2*u)[...,None];n=n*(1-m)+np.stack([a_,b_,np.sqrt(np.clip(1-a_*a_-b_*b_,.02,1))],-1)*m
    n/=np.linalg.norm(n,axis=2,keepdims=True)
    L_=np.array([-.62 if flip else .62,.52,.58],F);L_/=np.linalg.norm(L_);t=sm(-.05,.85,n@L_)[...,None];up=(n[...,1]*.5+.5)[...,None]
    g=(c*np.array([.3,.59,.11],F)).sum(2,keepdims=True);c=g+(c-g)*(1-.08*k);c=c*(1-.02*k)
    r=np.random.default_rng(3);gr=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(F),(0,0),.9*u)*1.6*u+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(h//8,w//8)).astype(F),(0,0),1.6),(w,h),interpolation=cv2.INTER_CUBIC)*2.2;c=c*(1+gr[...,None]*.030*k*(1-.75*cv2.GaussianBlur(white,(0,0),2*u)[...,None]))
    amb=np.array([.63,.67,.72],F)*(.80+.20*up)+np.array([.10,.08,.05],F)*(1-up);sun=np.array([.54,.46,.33],F);li=amb+sun*t;c=c*(1-k+li*k)
    y=np.arange(h,dtype=F)[:,None,None]/h;c=c*(1-.13*k*sm(.72,.97,y))   # 越靠地越暗一点
    o=np.ascontiguousarray(np.dstack([np.clip(c,0,1)*al[...,None],al]).astype(F))
    if len(_rl)>40:_rl.clear()
    _rl[key]=(q,o);return o
def put(w,yaw):
    q=w['img'] if 'img' in w else figs.image(w['kind'],dict(w['o'],air=w['up']>.015));q=relight(q,w['flip'],1.,w.get('head')) if REAL else q;h,wd=q.shape[:2];sz=figs.SIZE.get(w['kind'],1.)*w['size'];x,z=w['xz'];mo=np.array([x,H(x,z)-.012+w['up'],z],F);lib.add_card(wd,h,fp(q),fp(mo),ct.c_float(figs.CW*K*sz),ct.c_float(figs.CH*K*sz),ct.c_float((figs.CH-figs.FY)*K*sz),w['flip'],ct.c_float(yaw))
B=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],F)/255
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
_cl=cv2.imread('cloud.png',-1).astype(F)/255
_n=np.random.default_rng(11).random((256,256)).astype(F);_n=cv2.GaussianBlur(np.tile(_n,(3,3)),(0,0),1.)[256:512,256:512];_n=(_n-_n.min())/(_n.max()-_n.min())
ns=lambda x,z:cv2.remap(_n,np.mod(x,254).astype(F),np.mod(z,254).astype(F),cv2.INTER_LINEAR)
def moon(S,c,f1,W,Hh): # 又大又近的月亮：淡彩圆盘，几圈环形山
    ya,pi=c[3],c[4];fw=np.array([math.sin(ya)*math.cos(pi),math.sin(pi),math.cos(ya)*math.cos(pi)]);rt=np.array([math.cos(ya),0,-math.sin(ya)]);up=np.cross(fw,rt);d=MD@fw
    if d<.2:return S
    x=W/2+MD@rt/d*f1;y=Hh/2-MD@up/d*f1;R=.098*f1;m=4;s_=int(R*2.2);T=np.zeros((s_*m//2,s_*m//2,4),F);k=m/2*R;o=(s_*m//4,)*2;Y,X=np.mgrid[0:T.shape[0],0:T.shape[1]].astype(F);u=(X-o[0])/k;v=(Y-o[1])/k;r=np.sqrt(u*u+v*v);al=sm(1.0,.99,r);b=sm(-.95,.55,u*.8-v*.25+.25*ns(u*3+20,v*3+9));col=B('#a9c6cf')*(1-b[...,None])+B('#fbf3dc')*b[...,None]
    for i,(a,e,q) in enumerate(((-.42,.35,.17),(-.05,.62,.12),(.30,-.55,.10),(.50,-.30,.13),(-.55,-.30,.09),(.12,.05,.075),(.62,.42,.08),(-.18,-.62,.07))):
        rr=np.sqrt((u-a)**2+(v-e)**2)/q*(1+.10*(ns(u*9+i*30,v*9)-.5));col=col*(1-.10*sm(1.,.9,rr))[...,None];ln=sm(.10,.03,np.abs(rr-1))*sm(-.9,.5,(v-e)/q+(a-u)/q*.4)*.55;col=col*(1-ln[...,None])+B('#7d99a3')*ln[...,None]
    e=sm(.018,.006,np.abs(r-.985))*.5;col=col*(1-e[...,None])+B('#8fb0b8')*e[...,None];al=al*(.35+.65*b);T=cv2.resize(np.dstack([col,al]),(s_,s_),interpolation=cv2.INTER_AREA);M=np.float32([[1,0,x-s_/2],[0,1,y-s_/2]]);T[...,:3]*=T[...,3:];Q=cv2.warpAffine(T,M,(W,Hh));return S*(1-Q[...,3:])+Q[...,:3]
def frame(isl,t,c,foc,cast_,W=1920,ex=12):
    Hh=W*9//16;c=np.array(c,F);isl.draw([]);lib.clear_cards()
    for w in cast_:put(w,float(c[3]))
    im=np.zeros((Hh,W,3),F);z=np.zeros((1,4),F);mp=np.array([99,0,99],F);lib.render(W,Hh,fp(c),ct.c_float(foc*W/1920),ct.c_float(t),0,fp(z),fp(mp),ex,ct.c_float(.04),fp(im));G=np.zeros((Hh*2,W*2,6),F);lib.gbuf(W*2,Hh*2,fp(c),ct.c_float(foc*W/960),fp(G));return paint(im[...,::-1].copy(),G,c,foc,W,Hh,t)
def real(isl,t,c,foc,cast_,W=1920,ex=12,sky=1):
    """写实背景：真实光影原样留着，只校色；小人最后原样放上去"""
    Hh=W*9//16;c=np.array(c,F);isl.draw([]);lib.clear_cards()
    for w in cast_:put(w,float(c[3]))
    im=np.zeros((Hh,W,3),F);z=np.zeros((1,4),F);mp=np.array([99,0,99],F);lib.render(W,Hh,fp(c),ct.c_float(foc*W/1920),ct.c_float(t),0,fp(z),fp(mp),ex,ct.c_float(.04),fp(im));base=np.clip(im[...,::-1],0,1).copy();G=np.zeros((Hh*2,W*2,6),F);lib.gbuf(W*2,Hh*2,fp(c),ct.c_float(foc*W/960),fp(G));card=cv2.resize(G[...,5].copy(),(W,Hh),interpolation=cv2.INTER_AREA)[...,None]
    bg=I_.D.post(im).astype(F)/255
    lu=bg.mean(2,keepdims=True);bg=lu+(bg-lu)*1.03;bg=np.clip(bg,0,1)**.96;bg=bg+(bg*bg*(3-2*bg)-bg)*.22;lb=cv2.cvtColor(np.clip(bg,0,1).astype(F),cv2.COLOR_BGR2LAB);lb[...,2]=np.where(lb[...,2]<0,lb[...,2]*.92+0,lb[...,2]);bg=cv2.cvtColor(lb,cv2.COLOR_LAB2BGR);yy,xv=np.mgrid[0:Hh,0:W].astype(F);vg=1-.12*np.clip(((xv/W-.5)/.62)**2+((yy/Hh-.47)/.72)**2-.30,0,1)
    a=bg*(1-card)+(bg*0+base)*card;return (np.clip(a*vg[...,None],0,1)*255+.5).astype(np.uint8)
def paint(im,G,c,foc,W,Hh,t):
    half=lambda a:cv2.resize(a,(W,Hh),interpolation=cv2.INTER_AREA);near_=lambda a:cv2.resize(a,(W,Hh),interpolation=cv2.INTER_NEAREST);z,N,mt,ca=G[...,0],G[...,1:4],G[...,4],G[...,5];f1=foc*W/1920;sky_=half((mt<0).astype(F))[...,None];card=half(ca.copy())[...,None];zz=near_(z);mat=np.where(mt<0,-1,mt%100);m1=near_(mat);sea=half((mat==26).astype(F))[...,None];base=im.copy()
    a=(np.clip(im,0,1)*255).astype(np.uint8)
    for _ in range(4):a=cv2.bilateralFilter(a,9,34,6)
    a=a.astype(F)/255;lum=a.mean(2,keepdims=True);a=lum+(a-lum)*1.06;a=a**.80*1.04;a=a*np.array([1.03,1.0,.985],F)
    ya,pi=c[3],c[4];yy,xv=np.mgrid[0:Hh,0:W].astype(F);sx=(xv+.5-W/2)/f1;sy=(Hh/2-yy-.5)/f1;Xw=c[0]+zz*(math.sin(ya)*math.cos(pi)+sx*math.cos(ya)-sy*math.sin(ya)*math.sin(pi));Zw=c[2]+zz*(math.cos(ya)*math.cos(pi)-sx*math.sin(ya)-sy*math.cos(ya)*math.sin(pi))
    # 海：青绿的淡彩，近岸浅、外海深，倒影只留一点
    dep=-hgt(np.clip(Xw,-3000,3000),np.clip(Zw,-3000,3000)).astype(F).reshape(Hh,W);q=sm(.0,1.2,dep)[...,None];q2=sm(1.,8.,dep)[...,None];sc=B('#a9d6c4')*(1-q)+B('#7fc3bd')*q;sc=sc*(1-q2)+B('#4f9fae')*q2;lr=np.clip(lum/.55,.72,1.3);sc=sc*(.55+.45*lr);a=a*(1-sea*.78)+sc*sea*.78
    wash=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(Hh//24+2,W//24+2)).astype(F),(0,0),1.2);wash=cv2.resize(wash,(W,Hh),interpolation=cv2.INTER_CUBIC);a=a*(1+.018*wash[...,None])
    # 勾线
    iz=1/z;e=np.zeros(z.shape,F);n_=np.zeros(z.shape,F)
    for dx,dy in((1,0),(0,1)):
        ax=1 if dx else 0;p=np.roll(iz,-1,ax);m=np.roll(iz,1,ax);e=np.maximum(e,np.abs(p+m-2*iz)*z);n_=np.maximum(n_,1-(N*np.roll(N,-1,ax)).sum(2))
    e1=sm(.02,.06,e);e2=sm(.05,.20,n_)*((mat==3)*.9+(mat==28)*.6+(mat==27)*1.)*(z<900);ln=np.maximum(e1*np.where(mat==1,.55,1.),e2*.85);ln[mat<0]=(e1[mat<0]>.5);ln[mat==26]=(e1[mat==26]>.6)*.8;ln[:2]=ln[-2:]=0;ln[:,:2]=ln[:,-2:]=0
    near=cv2.dilate(ln,np.ones((3,3),np.uint8));wt=sm(60,12,z);ln=np.maximum(ln,near*wt);ln=cv2.GaussianBlur(ln.astype(F),(0,0),.8);br=cv2.resize(cv2.GaussianBlur(np.random.default_rng(5).normal(0,1,(Hh//9,W//9)).astype(F),(0,0),1.1),(W,Hh),interpolation=cv2.INTER_CUBIC);ln=half(ln)*np.clip(.86+.42*br,.12,1)
    gr=lambda q:np.maximum(np.maximum(np.abs(np.gradient(q,axis=0)),np.abs(np.gradient(q,axis=1))),1e-6)
    # 沙纹
    ph=(Xw*.34+Zw*.94+1.5*ns(Xw*.55+9,Zw*.55+4)+.35*ns(Xw*1.9,Zw*1.9))/.78;fr=np.abs(ph-np.round(ph));gz=gr(ph);row=np.round(ph);brk=sm(.60,.70,ns(Xw*1.5+row*37.3,Zw*.5+row*11.7+3));rip=np.clip((.75+1.5*brk)*(W/1920)-fr/gz,0,1)*brk*((m1==1)&(zz<70))*np.clip(1.3-gz*3.2,0,1)*(1-sm(22,60,zz))*.45;ln=np.maximum(ln,rip)
    # 水纹：白的和深青的两种短笔，越远越密
    lam=1.1*np.maximum(1.,2.**np.floor(np.log2(np.maximum(zz/16,1))));ph=(Zw*.97+Xw*.22+1.3*ns(Xw*.30+t*.25,Zw*.30)+.10*t)/lam;fr=np.abs(ph-np.round(ph));gz=gr(ph);row=np.round(ph);nb=ns(Xw/lam*.55+row*31.7+t*.12,row*7.3+5);ok=(m1==26)*np.clip(1.4-gz*2.6,0,1);w_=W/1920
    wh=np.clip((1.+2.2*sm(.60,.75,nb))*w_-fr/gz,0,1)*sm(.58,.66,nb)*ok*.85;dk=np.clip(1.3*w_-fr/gz,0,1)*sm(.40,.33,nb)*ok*.45
    # 岸边两道浪花
    fo=np.zeros((Hh,W),F)
    for q0,wd,s_ in((.025,.012,.95),(.13+.03*math.sin(t*.9),.010,.75),(.30+.05*math.sin(t*.7+2),.011,.5)):d_=np.abs(dep-q0-.09*(ns(Xw*.8+3,Zw*.8+t*.15)-.5));fo=np.maximum(fo,sm(1.,.55,d_/np.maximum(wd*(.5+ns(Xw*2.1,Zw*2.1)),gr(dep)*1.2*w_))*s_)
    fo*=(m1==26)*(zz<260)
    far=sm(90,900,zz);ln=(ln*(.92-.40*far))[...,None]*(1-card);ink=a*np.array([.34,.34,.40],F)+np.array([.05,.04,.05],F);a=a*(1-ln)+ink*ln
    k=(np.maximum(wh,fo))[...,None]*(1-card);a=a*(1-k)+B('#fffbee')*k;k=dk[...,None]*(1-card);a=a*(1-k)+B('#2f7f8c')*k
    hy=(np.arange(Hh,dtype=F)/Hh)[:,None,None];hz=.5+math.tan(c[4])*foc/1080
    fg=(1-np.exp(-(zz/620)**1.2))[...,None]*.80;fc=B('#c4d8d2')*(1-sm(hz-.3,hz,hy))+B('#f1e3c8')*sm(hz-.3,hz,hy);a=a*(1-fg*(1-sky_))+fc*fg*(1-sky_)
    tt=np.clip(hy/max(.05,hz),0,1);xx=(np.arange(W,dtype=F)/W)[None,:,None];S_=B('#7db7c6')*(1-tt)+B('#f6ecd0')*tt;gl=np.exp(-(((xx-.95)/.42)**2+((hy-hz*.80)/.30)**2))*.55;S_=np.broadcast_to(S_*(1-gl)+B('#ffeec2')*gl,(Hh,W,3)).copy();S_=moon(S_,c,f1,W,Hh)
    for az,el,wd,fl,op in((-.80,.21,.34,0,.95),(-.42,.27,.26,1,.85),(-.02,.075,.30,0,.95),(.30,.115,.32,1,.9),(.62,.20,.34,0,.95),(1.05,.12,.34,1,.95),(1.5,.18,.30,0,.9),(-1.3,.14,.32,0,.9)):
        d=az-c[3]+t*.0012
        if abs(d)>1.2:continue
        x=W/2+math.tan(d)*f1;y=Hh*hz-math.tan(el)*f1;w=int(wd*f1);h=int(w*.24);q=cv2.resize(_cl[:,::-1] if fl else _cl,(w,h),interpolation=cv2.INTER_AREA);x0,y0=int(x-w/2),int(y-h/2);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(Hh,y0+h)
        if X1>X0 and Y1>Y0:r=q[Y0-y0:Y1-y0,X0-x0:X1-x0];al=r[...,3:]*op;S_[Y0:Y1,X0:X1]=S_[Y0:Y1,X0:X1]*(1-al)+r[...,:3]*al
    a=a*(1-sky_*(1-card))+S_*sky_*(1-card);a=a*(1-card)+np.clip(base,0,1)*card
    vg=1-.14*np.clip(((xv/W-.5)/.62)**2+((yy/Hh-.47)/.72)**2-.30,0,1);g=np.random.default_rng(7).normal(0,1,(Hh,W)).astype(F);g=cv2.GaussianBlur(g,(0,0),.8)*.010+cv2.GaussianBlur(g,(0,0),3)*.05;return (np.clip(a*(vg+g)[...,None],0,1)*255+.5).astype(np.uint8)
def look(p,h,q,hq):y0=H(*p)+h;d=np.array(q,float)-p;return [p[0],y0,p[1],math.atan2(*d),math.atan2(H(*q)+hq-y0,np.linalg.norm(d))]
def shot(k):
    if k=='1':return 0,look((.75,-13.6),.95,(.05,-9.6),.42),1300,[who('bug',dict(up=.16,a=3),(-.15,-9.9),0,.0,1.)]
    if k=='2':return 1,look((1.3,-15.8),1.75,(-1.0,2),2.35),1330,[who('lai',body(.7,kneel=1,armR=-1.35,armL=-1.2,handR=conch,eyes='happy',mouth='smile',tilt=-.16),(.55,-9.9)),who('en',body(.4,mouth='smile',armR=.1),(-2.15,-7.4)),who('ye',body(.9,mouth='grin',eyes='happy',armR=-2.6,armL=-2.4,fR='palm',fL='palm'),(-3.5,-7.0)),who('bu',body(.6,mouth='o',tilt=.08),(-.95,-6.9))]
    return 1,look((1.1,-13.4),1.15,(-.55,-6),1.42),1450,[who('lai',body(1.2,kneel=1,armR=-1.35,armL=-1.2,handR=conch,eyes='open',look=(0,-3),mouth='smile',tilt=-.20),(1.0,-9.9),1)]
lib.setscene(3)
if __name__=='__main__':
    W=int(1920*float(sys.argv[2]))//2*2;e=None
    for k in sys.argv[3:]:
        E_,c,f,A=shot(k)
        if E_!=e:S=Isle(E_);e=E_
        t0=time.time();r_=real if sys.argv[1][0]=='r' else frame;cv2.imwrite(f'{sys.argv[1]}{k}.jpg',r_(S,3.,c,f,A,W,14 if W>1300 else 5),[1,94]);print(k,'%.1fs'%(time.time()-t0),flush=True)
