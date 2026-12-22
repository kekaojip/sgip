# -*- coding: utf-8 -*-
"""海岛场景 + 圆头小人。python3 sea.py 图名前缀 比例 镜头…（1 荒岛 2 神殿全景 3 近景）"""
import sys,time,math,cv2,numpy as np,ctypes as ct
import isle as I_
from isle import *
import figs,cast
from cast import body,conch
from geo import lib,fp
REAL=1;F=np.float32;K=1.62/300;MD=np.array([.12,.196,1.]);MD/=np.linalg.norm(MD)
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def who(kind,o,xz,flip=0,up=0.,size=1.):return dict(kind=kind,o=o,xz=xz,flip=flip,up=up,size=size)
_rl={}
AMB,SUN,RIM,NK=(.63,.67,.72),(.54,.46,.33),None,1.
def relight(q,flip,k=1.,head=None):
    """给平面小人打光：剪影鼓起来当体积，太阳在画面右前上方，背光面吃天光，脚边吃沙子的反光。k 是写实的程度"""
    key=(id(q),flip,k)
    if key in _rl:return _rl[key][1]
    h,w=q.shape[:2];al=q[...,3];c=q[...,:3]/np.maximum(al,1e-3)[...,None];u=w/520.
    def bump(m,R):d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/u;d=np.minimum(d/R,1);return cv2.GaussianBlur(np.sqrt(1-(1-d)**2)*R,(0,0),2.2*u)
    lab=cv2.cvtColor(c.astype(F),cv2.COLOR_RGB2LAB);white=((np.hypot(lab[...,1],lab[...,2])<14)&(lab[...,0]>80)&(al>.5)).astype(F)   # 脸和手单独鼓，跟壳帽分开
    white=cv2.resize(cv2.morphologyEx(cv2.resize(white,(w//4,h//4),interpolation=cv2.INTER_AREA),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(31*u/4),)*2)),(w,h),interpolation=cv2.INTER_LINEAR)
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
    amb=np.array(AMB,F)*(.80+.20*up)+np.array([.10,.08,.05],F)*(1-up)*NK;sun=np.array(SUN,F);li=amb+sun*t;c=c*(1-k+li*k)
    if RIM is not None:e_=np.clip(1-n[...,2:3],0,1)**2.2*np.clip(-n[...,0:1]*(-1 if flip else 1)*.8+n[...,1:2]*.45,0,1);c=c+np.array(RIM,F)*e_*(.35+.65*c)
    y=np.arange(h,dtype=F)[:,None,None]/h;c=c*(1-.13*k*sm(.72,.97,y))   # 越靠地越暗一点
    o=np.ascontiguousarray(np.dstack([np.clip(c,0,1)*al[...,None],al]).astype(F))
    if len(_rl)>40:_rl.clear()
    _rl[key]=(q,o);return o
def put(w,yaw):
    q=w['img'] if 'img' in w else figs.image(w['kind'],dict(w['o'],air=w['up']>.015));q=relight(q,w['flip'],1.,w.get('head')) if REAL else q;h,wd=q.shape[:2];ys,xs=np.where(q[...,3]>.02);u_=figs.CW/wd;a_,b_=xs.min()*u_-figs.CW/2,xs.max()*u_-figs.CW/2;w['px']=[v*figs.SIZE.get(w['kind'],1.) for v in ((-b_,-a_) if w['flip'] else (a_,b_))+(figs.FY-ys.max()*u_,figs.FY-ys.min()*u_)];sz=figs.SIZE.get(w['kind'],1.)*w['size'];x,z=w['xz'];mo=np.array([x,H(x,z)-.012+w['up'],z],F);lib.add_card(wd,h,fp(q),fp(mo),ct.c_float(figs.CW*K*sz),ct.c_float(figs.CH*K*sz),ct.c_float((figs.CH-figs.FY)*K*sz),w['flip'],ct.c_float(yaw))
LV=lambda:np.array([.80,.52,-.36])/np.linalg.norm([.80,.52,-.36])
def _pj(P,c,f1,W,Hh):
    ya,pi=c[3],c[4];fw=np.array([math.sin(ya)*math.cos(pi),math.sin(pi),math.cos(ya)*math.cos(pi)]);rt=np.array([math.cos(ya),0,-math.sin(ya)]);up=np.cross(fw,rt);q=np.asarray(P)-np.asarray(c[:3]);d=np.maximum(q@fw,.3);return np.stack([W/2+q@rt/d*f1,Hh/2-q@up/d*f1],-1)
def zone(cast_,c,f1,W,Hh): # 小人和他的影子盖到的地方
    m=np.zeros((Hh,W),np.uint8);X=np.array([math.cos(c[3]),0,-math.sin(c[3])]);l=LV()
    for w in cast_:
        x,z=w['xz'];y=H(x,z)+w['up'];q=w['px'];k=K*w['size'];P=[np.array([x,y,z])+X*a*k+np.array([0,b*k,0]) for a in (q[0],q[1]) for b in (q[2],q[3])];G=[]
        for p in P:
            r=p.copy()
            for _ in range(5):r=p-l*max(0,(p[1]-H(r[0],r[2]))/l[1])
            G+=[r,r+[0,.25,0],r-[0,.25,0]]
        cv2.fillConvexPoly(m,cv2.convexHull(_pj(P+G,c,f1,W,Hh).astype(np.int32)),1)
    return cv2.dilate(m,np.ones((9,9),np.uint8))
_bg={}
def real(isl,t,c,foc,cast_,W=1920,ex=12,still=None,sea_every=2):
    """写实背景：真实光影，只校色；小人最后原样放上去。
    still='镜头名'：机位不动时用，背景只算一次，之后每帧只重画小人、影子和海水，快好几倍"""
    Hh=W*9//16;c=np.array(c,F);f1=foc*W/1920;z=np.zeros((1,4),F);mp=np.array([99,0,99],F);isl.draw([]);lib.clear_cards()
    def go(im,m,tt,e,md=0):
        if m is not None:m=np.ascontiguousarray(m.astype(np.uint8));lib.setmask(m.ctypes.data_as(ct.c_void_p),md)
        else:lib.setmask(None,0)
        lib.render(W,Hh,fp(c),ct.c_float(f1),ct.c_float(tt),0,fp(z),fp(mp),e,ct.c_float(.04),fp(im));lib.setmask(None,0);return im
    if still is not None:
        key=(still,W,ex)
        if key not in _bg:_bg.clear();mt=np.zeros((Hh,W),F);lib.matmap(W,Hh,fp(c),ct.c_float(f1),fp(mt));_bg[key]=dict(im=go(np.zeros((Hh,W,3),F),None,t,ex),sea=mt==26,ts=None)
        B_=_bg[key];ts=math.floor(t*25/sea_every+1e-6)*sea_every/25
        if B_['ts']!=ts:B_['im']=go(B_['im'].copy(),B_['sea'],ts,4,1);B_['ts']=ts
    for w in cast_:put(w,float(c[3]))
    if still is not None:m=zone(cast_,c,f1,W,Hh);im=go(B_['im'].copy(),m,ts,ex,2)
    else:im=go(np.zeros((Hh,W,3),F),None,t,ex)
    card=np.zeros((Hh,W),F);lib.cardmask(W,Hh,fp(c),ct.c_float(f1),3,fp(card));card=card[...,None];base=np.clip(im[...,::-1],0,1).copy();bg=I_.D.post(im).astype(F)/255
    lu=bg.mean(2,keepdims=True);bg=lu+(bg-lu)*1.03;bg=np.clip(bg,0,1)**.96;bg=bg+(bg*bg*(3-2*bg)-bg)*.22;lb=cv2.cvtColor(np.clip(bg,0,1).astype(F),cv2.COLOR_BGR2LAB);lb[...,2]=np.where(lb[...,2]<0,lb[...,2]*.92,lb[...,2]);bg=cv2.cvtColor(lb,cv2.COLOR_LAB2BGR)
    yy,xv=np.mgrid[0:Hh,0:W].astype(F);vg=1-.12*np.clip(((xv/W-.5)/.62)**2+((yy/Hh-.47)/.72)**2-.30,0,1);a=bg*(1-card)+base*card;return (np.clip(a*vg[...,None],0,1)*255+.5).astype(np.uint8)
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
        t0=time.time();cv2.imwrite(f'{sys.argv[1]}{k}.jpg',real(S,3.,c,f,A,W,14 if W>1300 else 5),[1,94]);print(k,'%.1fs'%(time.time()-t0),flush=True)
