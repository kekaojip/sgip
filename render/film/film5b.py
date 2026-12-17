# -*- coding: utf-8 -*-
"""第5集重剪版：长镜头。同一场戏连着拍完，回忆放进人物头边的小画面里，不跳走"""
import sys,os,json,film5
from film5 import *
OLD=SH[:]; SH=[]
def tk(b0,f0,b1,f1,st,li,cams,hud=None,fade=.0,dof=.8,every=.32): # cams: (句,比例,相机,对焦距离)
    def dec(fn): SH.append(dict(t0=T(b0,f0),t1=T(b1,f1),b=b0,set=st,li=li,cams=[(T(b,f),c,d) for b,f,c,d in cams],A=cams[0][2],fn=fn,hud=hud,fade=fade,dof=dof,every=every)); return fn
    return dec
def track(s,t):
    k=s['cams']
    if t<=k[0][0]: return k[0][1],k[0][2]
    for a,b in zip(k,k[1:]):
        if t<b[0]: u=ease((t-a[0])/(b[0]-a[0])); m=list(b[1]); m[3]=a[1][3]+(m[3]-a[1][3]+math.pi)%(2*math.pi)-math.pi; return lerp_(a[1],m,u),a[2]+(b[2]-a[2])*u
    return k[-1][1],k[-1][2]
def way(c,*p): # 走位：(句,比例,x,z[,y]) 一串点，返回 x,z,y,在不在走,往哪边
    q=[(T(a[0],a[1]),a[2],a[3],a[4] if len(a)>4 else 0.) for a in p]
    def at(t):
        if t<=q[0][0]: return q[0][1:]
        for a,b in zip(q,q[1:]):
            if t<b[0]: u=(t-a[0])/(b[0]-a[0]); u=u*u*(3-2*u)*.35+u*.65; return tuple(m+(n-m)*u for m,n in zip(a[1:],b[1:]))
        return q[-1][1:]
    x,z,y=at(c.T); X,Z,_=at(c.T+.06); return x,z,y,math.hypot(X-x,Z-z)>.012,(1 if X>x+.002 else -1 if X<x-.002 else 0)
def has(c,b,f0,f1): return T(b,f0)<=c.T<T(b,f1)
def say(c,*r,e='flat'): return 'talk' if any(has(c,*x) for x in r) else e # 说话的时候张嘴
def osc(c,w=2.,a=.1,p=0.): return a*math.sin(c.t*w+p)
# ---------- 回忆小画面 ----------
_OE=[0.]+[b['end'] for b in json.load(open(os.environ.get('OLDBEATS',os.environ.get('BEATS','../beats.json'))))['shots']] # mem/ 里小图用的是旧时间轴
def told(t): # 现在的时刻 → 旧时间轴上同一句同一处
    i=next((i for i,e in enumerate(E_) if t<e),len(E_)-1); a=E_[i-1] if i else 0.; return _OE[i]+(t-a)/(E_[i]-a)*(_OE[i+1]-_OE[i])
_SE={25:26,29:30,33:34,87:89} # 小画面连放几句的
BW,BH=664,374
def _mask():
    y,x=np.mgrid[0:BH,0:BW].astype(np.float32); cx,cy=BW/2-.5,BH/2-.5; th=np.arctan2((y-cy)/cy,(x-cx)/cx); r=(np.abs((x-cx)/cx)**4.2+np.abs((y-cy)/cy)**4.2)**(1/4.2); lim=.955+.018*np.sin(th*9)+.012*np.sin(th*14+1); d=(lim-r)*BH/2; return np.clip(d/2+.5,0,1),np.clip((7-d)/2+.5,0,1)*np.clip(d/2+.5,0,1)
MK,ED=_mask()
def bub(c,x,y,a,b,src,lab,head=None,sc=1.): # x,y 左上角；a,b 出现和收起的时刻；src 从旧片哪一秒开始放；head 头顶位置 (x,z,y)
    k=ease((c.T-a)/.35)*(1-ease((c.T-b+.3)/.3))
    if k<=0: return
    def f(V):
        bi=next(i for i,e in enumerate(E_) if src<e-1e-6); n=int(min(max(told(c.T),told(src)),_OE[_SE.get(bi,bi)+1]-.06)*25)+1; im=cv2.imread(f'mem/{n:05d}.jpg'); im=cv2.resize(im,(BW,BH)); yy=y+4*math.sin(c.T*1.3)+18*(1-k)
        if head is not None:
            px,py=proj(c.cam,head[0],head[2],head[1])
            for i,(u,R) in enumerate(((.30,9),(.55,14),(.80,20))):
                tx=min(max(px,x+90),x+BW-90); ty=yy+BH; X,Y=px+(tx-px)*u,py+(ty-py)*u
                if ty<py: q=pic(('dot',R),2*R+6,2*R+6,lambda g:g.add(f'<circle cx="{R+3}" cy="{R+3}" r="{R}" fill="#fbf3dc" stroke="#4a3a2c" stroke-width="3"/>'),1.); ov(V,q,X-R,Y-R,k)
        e=ED[...,None]; col=im*(1-e)+np.array([206,236,250],np.float32)*e; q=np.dstack([col*MK[...,None],MK*255]).clip(0,255).astype(np.uint8); sh=np.dstack([np.zeros((BH,BW,3),np.uint8),(MK*70).astype(np.uint8)]); (sh,q)=(sh,q) if sc==1 else (cv2.resize(sh,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA),cv2.resize(q,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)); ov(V,sh,x+8,yy+12,k); ov(V,q,x,yy,k)
        l=lab(c.T) if callable(lab) else lab
        if l: q=pic(('lab',l),60+34*len(l),54,lambda g:g.add(f'<rect x="3" y="3" width="{54+34*len(l)}" height="48" rx="10" fill="#fbf3dc" stroke="#4a3a2c" stroke-width="3"/><text x="{30+17*len(l)}" y="39" {SF} font-size="32" text-anchor="middle" fill="#7a2c20">{l}</text>'),1.); ov(V,q,x+34,yy-18,k)
    c.post(f)
def proj(cam,x,y,z):
    X,Y,Z,yw,pt,f=cam; dx,dy,dz=x-X,y-Y,z-Z; a=dx*math.cos(yw)-dz*math.sin(yw); q=dx*math.sin(yw)+dz*math.cos(yw); u=dy*math.cos(pt)-q*math.sin(pt); d=q*math.cos(pt)+dy*math.sin(pt); d=max(.2,d); return 960+f*a/d,540-f*u/d
def cells2(V,n,tot,fall,a):
    soften(V,a*.92,.72); base=V.out.copy(); film5.cells(V,n,tot,fall); 
    if a<1: V.out[:]=cv2.addWeighted(V.out,a,base,1-a,0)
def yard(c,k=2,z0=15.): # 远处来回走的人，院子是活的
    for i in range(k):
        p=(c.T*.62+i*7.3)%26; x=-6.5+p if p<13 else 19.5-p; c.M(['dizi','cun','dizi'][i%3],x,z0-1.1*i,flip=p>=13,walk=True,eyes='happy' if i%2 else 'open',mouth='smile')
def Qg(c,x,z,**o): c.M('qing',x,z,**dict(dict(armL=-.75,handL=hilt),**o))
R_=lambda *a,**k:look_at(*a,**k)
# ================= 一 · 谷口 =================
@tk(0,0,1,1,'GK',DAWN,[(0,0,R_(2.5,1.8,-1.0,-.1,2.1,11,1400),7),(0,.82,R_(2.35,1.77,-.8,-.2,1.98,11,1400),6),(1,.58,R_(-.95,1.42,1.75,-1.27,1.27,4.5),3),(1,1,R_(-1.0,1.40,2.0,-1.28,1.26,4.5),2.8)])
def _(c):
    n=c.on(0,.52,.35)-c.on(0,.74,.35); s=c.on(1,.18,.25); h=c.on(1,.55,.5); c.M('qing',-1.35,4.5,eyes='happy' if n>.1 else 'wide' if s>.5 else 'open',mouth='flat' if s>.5 else 'smile',tilt=.24*n,brow=.9*s,sweat=s>.6,armL=.12-.87*h,armR=.1+osc(c,1.6,.05),handL=hilt if h>.9 else None,look=(0,3*h) if s>.5 else (0,0)); a=1-c.on(1,.15,.3); a>0 and c.B(33,-1.35,4.5,a=a)
    k=osc(c,4.2,.16); c.M('you',.95,12.2,y=E0,flip=True,L=(.92,0),mouth='o' if n>.3 else 'flat',brow=1,armR=-.55+k*(n<.1),armL=-.6+k*(n<.1),handR=broom,look=(2,0)); c.M('shou',-2.0,12.3,y=E0,L=(.92,0),eyes='half'); gk.leaves(c.w,c.S,c.T,c.cam,c.out)
@tk(2,0,4,1,'GK',DAWN,[(2,0,R_(-.5,1.5,.6,-1.1,1.45,4.6),3.6),(2,.5,R_(1.0,2.3,-2.6,.1,1.95,9,1380),8),(3,.1,R_(1.0,2.25,-2.2,.1,1.9,9,1380),8),(3,.6,R_(.6,1.9,-.6,.0,1.75,9,1380),6),(4,1,R_(.2,1.85,-.1,-.4,1.7,9,1380),6)])
def _(c):
    gk.leaves(c.w,c.S,c.T,c.cam,c.out); J=lambda d:ease((c.at(2,.42)-d)/.3)
    for i,(w_,x,z,f) in enumerate((('dizi',2.2,7.6,1),('cun',3.3,8.4,0),('shou',-2.0,12.3,0),('you',.95,12.2,1),('dizi',-.5,17.5,0),('dizi',1.0,19.5,1),('zhishi',-1.4,20.5,0))):
        y=E0 if 10.8<z<15.2 else 0; k=J(i*.06); yw=w_=='shou' and has(c,4,.35,.95); c.M(w_,x+(osc(c,.5,.25,i) if z>16 else 0),z,y=y,flip=bool(f),L=(.92,0) if y else (1.04,0),eyes='closed' if yw else 'happy' if .1<k and c.at(2,.95)<0 else 'open',mouth='o' if yw else 'smile' if w_!='you' else 'flat',armL=-2.2 if yw else -.15,armR=-.55 if w_=='you' else .18,handR=broom if w_=='you' else None); a=1-c.on(3,.0,.4); w_!='you' and a>0 and c.B(35 if k>.5 else 34,x+(osc(c,.5,.25,i) if z>16 else 0),z,y=2.15+y,a=a*(1+.28*math.sin(math.pi*k)))
    x,z,_,w,d=way(c,(2,0,-1.35,4.6),(3,.05,-1.35,4.6),(3,.5,.1,6.4),(4,.15,.1,6.4),(4,1,-3.4,5.4)); k=J(.75); a=1-c.on(3,.0,.4); Qg(c,x,z,walk=w,flip=d<0,eyes='wide' if 0<J(.8)<1 or has(c,2,.75,1) else 'open',look=(2,-3) if has(c,3,.4,1) else (0,0),mouth='o' if has(c,2,.75,1) else 'flat',tilt=-.1 if has(c,3,.5,1) else 0); a>0 and c.B(33 if k>.5 else 32,x,z,a=a*(1+.35*math.sin(math.pi*k)))
    bub(c,1180,70,T(3,.38),T(4,.12),T(3,.46),'百药园',(x,z,1.95))
@tk(5,0,7,1,'GK',DAWN,[(5,0,R_(.75,1.95,16.0,.15,1.5,8,1420),5),(6,.9,R_(.6,1.9,15.6,.2,1.5,8,1420),4.5),(7,.45,R_(1.0,1.45,14.7,1.1,.72,12.0,1420),2.6),(7,1,R_(1.0,1.40,14.6,1.1,.70,12.0,1420),2.6)])
def _(c):
    g=has(c,5,.55,1) or has(c,6,0,.42); n=c.on(6,.46,.2)-c.on(6,.66,.2); x,z,_,w,d=way(c,(5,0,-.9,7.4),(6,.7,-.9,7.4),(7,.5,-2.6,3.2)); Qg(c,x,z,flip=False if not w else False,rear=w,walk=w,eyes='angry' if g else 'happy' if n>.1 else 'open',mouth='frown' if g else 'smile' if n>.1 else 'flat',tilt=.24*n,red=.3*g,faceExtra=None if w else people.LOOK['qing'].get('faceExtra'))
    s=c.on(7,.35,.5)-c.on(7,.7,.4); c.M('you',1.25,12.3-.30*s,y=E0,flip=False,L=(.95,0),eyes='open',brow=.8,look=(3,0),armR=-.55,armL=-.6,handR=broom,walk=0<s<1); bub(c,1170,60,T(5,.02),T(5,.98),T(5,.05),'上个月',None)
@tk(8,0,8,1,'CT',DKL,[(8,0,R_(-.2,1.5,-.4,.12,1.5,8,1330),5),(8,1,R_(-.05,1.46,.5,.12,1.45,8,1330),4.2)],hud='两天后',fade=.4)
def _(c): OLD[12]['fn'](c)
# ================= 二 · 百机堂 =================
@tk(9,0,13,1,'BJ',DAY,[(9,0,R_(1.2,1.65,9.0,4.5,1.15,12.5,1420),4.3),(9,.33,R_(1.35,1.6,9.0,4.5,1.15,12.5,1420),4.3),(10,.15,R_(1.3,1.8,3.8,1.9,1.8,12,1380),7),(11,.02,R_(.2,1.85,-.5,.3,2.1,12,1360),6),(11,.5,R_(-.2,1.6,.6,.1,1.55,6,1400),4),(12,.2,R_(-.3,1.6,.1,-.1,1.5,6,1400),4.4),(13,.2,R_(-.8,1.52,1.4,-.95,1.3,5,1430),3.4),(13,1,R_(-.9,1.5,1.7,-1.0,1.28,5,1430),2.9)],fade=.45)
def _(c):
    e=c.T<T(10,.3); k=c.at(9)/(T(9,1)-T(9))*3%1 if c.T<T(10) else 0; yard(c,2,15.6)
    c.M('zhishi',4.3 if e else 4.5,13.0,eyes='half',mouth=say(c,(9,0,.4)),armL=-1.0-.4*math.sin(math.pi*k)+osc(c,2.4,.08),handL=hold('stone') if 0<k<.5 else None); c.M('dizi',4.5,11.15,flip=True,eyes='happy',mouth='grin',armR=-1.3,handR=hold('stone',min(3,1+int(c.at(9)/(T(9,1)-T(9))*2.99)))); queue(c,1); c.B(35,4.5,11.15)
    g=c.on(11,.66,.25); X,Z,_,w,d=way(c,(10,.62,4.2,5.6),(11,.05,2.6,4.9),(11,.5,.30,4.4),(11,.85,.30,4.4),(12,.5,3.4,5.6)); s=.18*math.sin(c.t*4.4)*(c.T<T(11,.3))
    if c.T>T(10,.45) or 1: c.M('dizi',X,Z,flip=d<=0,walk=w,eyes='happy',mouth='grin',armR=-.3-1.0*c.on(11,.25,.5)*(g<.5),handR=hold('peach') if g<.5 else None); c.B(35,X,Z)
    jx=3.6-5.9*min(1,max(0,c.at(12)/(T(13,.75)-T(12)))); look=(4,0) if c.T<T(11,.7) else (max(-4,min(4,(jx+.95)*2)),0); gl=c.T>T(12,.6)
    c.M('you',-.95,4.9,flip=jx<-1.3,armR=-.55+s-.5*g*(c.T<T(12,.15)),armL=-.6+s,handR=hold('peach') if g>.5 and c.T<T(12,.15) else broom,eyes='half' if c.T<T(11,.3) else 'happy' if has(c,11,.75,1) or has(c,12,0,.55) else 'open',mouth='o' if has(c,11,.4,.75) else 'smile' if has(c,11,.75,1) or has(c,12,0,.55) else 'flat',brow=.8 if gl else 0,look=(abs(look[0]),0)if jx<-1.3 else look)
    c.M('wan',-2.9,7.2,eyes='wide',look=(5,0),mouth='o',armR=-.5+s,armL=-.55+s,handR=broom)
    if c.T>T(11,.9): c.M('jie',jx,4.0,flip=True,walk=True,eyes='half',mouth='flat',armL=-1.0,handL=vase); c.B(3,jx,4.0)
@tk(14,0,16,1,'BJ',DAY,[(14,0,R_(-1.5,1.55,.9,-.6,1.5,5,1430),3.6),(14,.78,R_(-1.5,1.55,1.2,-.6,1.5,5,1430),3.6),(15,.72,R_(-4.6,1.55,5.2,-6.5,1.2,10.2,1420),5),(16,1,R_(-5.0,1.5,5.9,-6.5,1.18,10.1,1420),4.6)])
def _(c):
    yard(c,2,15.6); queue(c,2,False); c.M('you',-1.0,4.9,flip=c.T>T(15,.05),armR=-.55,armL=-.6,handR=broom,eyes='half' if has(c,14,.2,.5) else 'open',mouth='flat',brow=1,look=(3,-3) if c.T<T(14,.9) else (2,0)); c.M('meng',-7.1,10.0,sit=True,eyes='half',look=(2,5),mouth='flat',armR=-.7+.12*math.sin(c.t*6),armL=-.5); c.B(3,-7.1,10.0,y=1.9); [c.P('stone',-7.35+i*.13,9.55,1.2) for i in range(6)]; c.M('wan',-2.4,9.8,eyes='open',armR=-.5+osc(c,4,.15),armL=-.55+osc(c,4,.15),handR=broom)
    bub(c,1090,60,T(14,.02),T(14,.86),T(14,.06),'三天前',(-1.0,4.9,1.95)); bub(c,1130,60,T(16,.02),T(16,1)+.2,T(16,.06),'从前',(-7.1,10.,1.75))
@tk(17,0,18,1,'BJ',DAY,[(17,0,R_(-7.0,1.35,7.3,-7.02,.20,9.6,1500),2.4),(17,.9,R_(-7.0,1.15,7.7,-7.02,.16,9.6,1500),2.2),(18,.35,R_(-6.8,1.12,7.2,-7.0,.92,10.1),3),(18,1,R_(-6.9,1.08,7.75,-7.0,.97,10.1),2.6)])
def _(c):
    k=c.on(18,.36,.2); q=c.T<T(17,.95); c.M('meng',-7.0,10.12,sit=True,eyes='half' if k<.5 else 'open',look=(0,5) if k<.5 else (3,-1),mouth='flat',tilt=.12*(1-k),armR=-.75+.1*math.sin(c.t*7)*(1-k),armL=-.55)
    for i in range(9):
        x=-7.66+i*.16; h=c.on(17,.22+i*.05 if i<6 else .62+(i-6)*.07,.18)
        if i<6 and h>0: c.P('stone',x,9.35,1.25,y=.25*(1-h)**2*(h<1))
        elif i>=6 and h>0: flat(c.w,gap(),x-.07,x+.07,9.28,9.42,.012,c.out,fl=4,op=h)
    for i in range(2): x=-12.5+7.4*c.on(18,.1+.18*i,3.2); 0 and c.M('dizi',x,9.0,walk=True)
# ---------- 水缸后头 ----------
@tk(19,0,20,1,'BJ',DK,[(19,0,R_(-4.4,1.7,1.8,-5.9,1.4,7.4,1420),5),(19,.7,R_(-5.4,1.65,2.2,-6.9,1.35,7.4,1420),4.8),(20,.3,R_(-6.9,1.45,2.9,-7.02,1.28,WZ,1480),3.7),(20,1,R_(-7.0,1.4,3.4,-7.02,1.28,WZ,1500),3.2)],fade=.45)
def _(c):
    x,z,_,w,d=way(c,(19,0,-3.4,6.5),(19,.72,YX+.16,WZ)); k=c.on(20,.48,.14); tn=c.T>T(20,.06); b=.16*(not w)*(c.T<T(20)); c.M('you',x-.16*k,z,flip=not tn,walk=w,armR=-.55+b*math.sin(c.t*5) if not k>0 else -.4,armL=-.6 if not k>0 else -.2,handR=broom if k<.2 else None,eyes='open' if not tn else 'happy' if k<.5 else 'wide',mouth='flat' if not tn else 'smile' if k<.5 else 'o',brow=k,tilt=-.18*k)
    X,Z,_,W_,D=way(c,(19,.45,-8.35,8.3),(19,.62,-8.0,8.25),(19,.85,-6.9,8.0),(20,.12,NX+.45,WZ)); c.M('meng',X-.45*k,Z,flip=D<=0 and c.T>T(19,.9),walk=W_,eyes='angry',mouth='flat' if k<.5 else 'frown',armR=-.2-1.45*k,L=(.96,0)); s=c.at(20,.52); 0<s<.5 and [c.P('drop',-8.0+i*.13,7.0,1.,y=1.15+1.5*s*(1+i%3*.3)-4.5*s*s,fl=0,key=-.2) for i in range(9)]
@tk(21,0,24,1,'BJ',DK,[(21,0,R_(-7.0,1.4,3.4,-7.02,1.28,WZ,1500),3.2),(21,.4,R_(-5.8,1.6,1.5,-5.9,1.35,6.6,1450),5),(21,.78,R_(-5.8,1.6,1.6,-5.9,1.35,6.6,1450),5),(22,.42,TWO(.25,3.7,1.4),2.8),(23,.75,TWO(.2,3.9,1.4),2.7),(24,.3,TWO(.35,3.0,1.45),3.6),(24,1,TWO(.35,3.15,1.45),3.5)])
def _(c):
    a=ease(c.at(21,.12)/.4)*(1-ease((c.T-T(22)+.45)/.35)); grab(c,you=dict(tilt=-.12+osc(c,2.2,.03),look=(3,0) if c.T<T(24) else (3,-3)),meng=dict(eyes='wide' if has(c,22,.0,.9) else 'angry',armR=-1.65+osc(c,5,.04)))
    if a>0: ghost(c,'dizi',-4.55,6.5,a*.72,flip=True,armR=-2.0,eyes='angry',mouth='teeth'); c.B(35,-4.55,6.5,a=a); n_=35-int(c.at(21)); c.post(lambda V:counter(V,n_,35,'愣住',a))
    if has(c,22,0,1): u=c.at(22)/(T(22,1)-T(22)); i=min(2,int(u*3)); c.post(lambda V:bignum(V,3-i,1-.5*ease((u*3-i-.6)/.4)))
    if has(c,23,0,1): u=c.at(23)/(T(23,1)-T(23)); c.post(lambda V:cells2(V,3,35,ease((u-.2)/.58),ease(u/.10)*(1-ease((u-.9)/.1))))
    bub(c,1130,60,T(24,.05),T(24,1)+.2,T(24,.08),'三天前',(YX,WZ,1.95))
def mengtalk(c): return dict(armR=-1.65+osc(c,6,.10),armL=-.1+osc(c,2.1,.12))
@tk(25,0,28,1,'BJ',DK,[(25,0,R_(-6.55,1.45,3.2,-6.75,1.35,WZ),3.4),(26,1,R_(-6.6,1.43,3.45,-6.78,1.33,WZ),3.2),(27,.5,R_(-6.1,1.38,3.9,-6.72,1.2,WZ),2.8),(28,.25,TWO(0,3.6,1.4),3),(28,1,TWO(0,3.9,1.38),2.8)])
def _(c):
    k=c.on(27,.45,.4)*(1-c.on(28,0,.2)); f=c.on(28,.35,.25); m=dict(mouth=say(c,(25,0,.95),(26,.1,.9),(27,0,.75),(28,.1,.8)),eyes='angry' if c.T>T(28) else 'wide' if k>.5 else 'half',brow=.6*(1-f),look=(-3,5) if k>.5 else (0,0),**mengtalk(c))
    if k>0: m.update(armL=-.1-1.35*k,handL=hold('stone') if .1<k<.95 else None)
    if f>0: m.update(armR=-1.65-.35*f,handR=fing(3) if f>.5 else None)
    grab(c,you=dict(tilt=-.10+osc(c,1.9,.03),look=(3,0)),meng=m); bub(c,1170,60,T(25,.42),T(26,1),T(25,.56),'十天前',(NX,WZ,1.95))
@tk(29,0,32,1,'BJ',DK,[(29,0,R_(-6.75,1.55,2.4,-6.5,1.6,WZ),4),(30,1,R_(-6.8,1.5,2.75,-6.55,1.55,WZ),3.8),(31,.4,R_(-7.45,1.35,3.8,-7.25,1.2,WZ),2.8),(31,.85,R_(-7.45,1.33,4.0,-7.22,1.2,WZ),2.7),(32,.62,R_(-6.2,1.48,2.8,-6.75,1.33,WZ),3.8),(32,1,R_(-6.2,1.48,3.0,-6.75,1.33,WZ),3.7)])
def _(c):
    p=c.on(32,.4,.3); s=c.T>T(31); grab(c,you=dict(tilt=-.08*(not s),look=(4,-2) if p>.5 else (3,-3) if not s else (2,0)),meng=dict(eyes='open' if p>.5 else 'happy' if has(c,31,.35,.9) else 'half',look=(-5,-3) if p>.5 else (0,0),tilt=-.24*p,mouth=say(c,(29,0,.95),(30,0,.95),(31,0,.85),(32,0,.85)),**mengtalk(c)))
    bub(c,1170,60,T(29,.05),T(30,1),T(29,.02),'镇口',(NX,WZ,1.95))
@tk(33,0,36,1,'BJ',DK,[(33,0,R_(-6.9,1.6,2.7,-6.6,1.62,WZ),3.9),(34,1,R_(-6.95,1.55,3.0,-6.65,1.58,WZ),3.6),(35,.7,R_(-7.0,1.45,3.4,-7.05,1.3,WZ),3.2),(36,.4,R_(-6.85,1.85,3.7,-6.85,1.7,WZ,1500),2.9),(36,1,R_(-6.8,1.88,3.85,-6.8,1.73,WZ,1500),2.8)])
def _(c):
    b=c.on(36,0,.3); grab(c,you=dict(look=(4,-5) if b>.5 else (0,5) if c.T>T(35) else (3,-4),tilt=-.12,armL=-.3+osc(c,1.7,.06)),meng=dict(eyes='half',look=(-2,0),armR=-1.65+osc(c,2.2,.05)))
    b>0 and c.B(3,NX,WZ,y=2.12,a=b*(1.15+.18*math.sin(c.t*5))); lab=lambda t:'前天' if t<T(34) else '要是他俩碰了头'
    bub(c,1170,60,T(33,.02),T(34,1),T(33,.04),lab,(YX,WZ,1.95)); u=c.at(35)/(T(35,1)-T(35)); 0<u<.92 and c.post(lambda V:palm(V,3,True,ease(u/.12)*(1-ease((u-.8)/.12)),60*(1-ease(u/.2))+8*math.sin(c.t*2.2)))
@tk(37,0,38,1,'BJ',DK,[(37,0,R_(-6.9,1.6,2.6,-6.6,1.6,WZ),3.9),(37,.9,R_(-6.85,1.58,2.4,-6.6,1.55,WZ),4),(38,.6,R_(-6.4,1.55,1.9,-6.75,1.2,WZ),4.6),(38,1,R_(-6.5,1.5,2.2,-6.9,1.1,WZ),4.4)])
def _(c):
    bub(c,1170,60,T(37,.02),T(37,.97),T(37,.04),'要是花了',(YX,WZ,1.95)); g=c.on(38,.42,1.3); s=c.on(38,.62,.35); c.M('meng',NX+3.4*g,WZ,flip=g<.02,walk=.02<g<1,eyes='half',armR=-1.65*(g<.02),armL=.1)
    if s<.5: c.M('you',YX,WZ+.1,eyes='open',mouth=say(c,(38,0,.3)),look=(3,-3) if c.T<T(38) else (2,0),sweat=1,brow=1,dy=-.05*s)
    else: c.M('you',YX,WZ+.1,sit=True,eyes='closed',mouth='o',sweat=1,brow=1,armL=.1,armR=.1,dy=.12*(1-s)*2)
# ================= 三 · 通铺 =================
@tk(39,0,41,1,'TP',NT_TP,[(39,0,R_(.2,1.5,-2.2,.05,1.2,3,1330),4.6),(39,1,R_(.2,1.5,-1.7,.1,1.25,3,1330),4.2),(40,.6,R_(.35,1.43,-.95,.2,1.15,2.8,1430),3.4),(41,1,R_(.70,1.40,-.45,.72,1.18,2.2,1450),2.7)],fade=.45)
def _(c):
    k=c.on(40,.3,.3)*(1-c.on(41,.05,.3)); f=c.on(41,.2,.25); sit_you(c,look=(3,0),tilt=osc(c,1.3,.03)); go=c.T<T(40,.0); p=c.t*1.75
    x=.85+.8*math.sin(p) if go else .85; x=x+(.85-x)*c.on(40,-.25,.4) if 0 else x; c.M('wan',x,2.0,flip=(math.cos(p)<0) if go else True,walk=go,eyes='wide' if go else 'happy',mouth=say(c,(39,0,.9),(40,0,.9),(41,0,.8),e='o' if go else 'grin'),brow=go,sweat=go,armL=-.6 if go else 1.5*k-.1,armR=-.6 if go else -1.7*f-.3 if f>0 else -1.5*k,handR=fing(3) if f>.6 else None,**WN); bub(c,24,118,T(39,.45),T(40,.15),T(39,.54),'三天前',None,.66)
@tk(42,0,45,1,'TP',NT_TP,[(42,0,R_(-.75,1.42,1.0,-.95,1.25,3.5),2.6),(42,.68,R_(-.83,1.30,1.65,-.95,1.17,3.5),2.2),(43,.52,R_(.15,1.55,-1.9,.25,1.3,4,1400),5),(43,1,R_(.2,1.55,-1.7,.3,1.3,4,1400),5),(44,.4,R_(.3,1.5,-1.5,.35,1.3,3,1420),4.2),(45,.2,R_(.1,1.5,-1.2,.2,1.2,3,1430),4),(45,1,R_(.08,1.46,-.85,.15,1.13,3,1430),3.8)])
def _(c):
    k=c.on(42,.15,.3); sh_=1-c.on(44,.0,.4); sit_you(c,mk=k>.5,armL=-.3+.1*k+(-.9*c.on(43,.1,.3)+.9*c.on(43,.8,.3)),armR=.2,tilt=-.30*k*(1-c.on(43,0,.3)),look=(4,0),mouth=say(c,(43,0,.6),(45,0,.5))); q=1.75/300*.92
    for i in range(4): a=c.on(43,.30+i*.12,.25)*sh_; a>0 and c.w.bill(sil('dizi',dict(armR=-1.5)),-.10+i*.74,4.78,420*q,340*q,c.cam,y=.42,fl=4,L=(1,0),flip=True,out=c.out,op=a*.9,key=-.2)
    s=c.on(45,.55,.22); x,z,_,w,d=way(c,(42,0,2.35,1.9),(44,.0,2.35,1.9),(44,.35,1.35,2.2),(45,.2,1.35,2.2),(45,.5,1.15,2.6)); c.M('wan',x,z if s<.5 else 3.5,flip=True,walk=w,y=0 if s<.5 else .45,sit=s>=.5,eyes='happy' if c.T<T(43,.5) else 'wide' if c.T<T(44) or c.T>T(45,.3) else 'open',mouth=say(c,(44,0,.85),e='grin' if c.T<T(43,.5) else 'o' if c.T<T(44) or c.T>T(45,.3) else 'flat'),armR=-1.0+osc(c,6,.25) if has(c,44,.05,.85) else -.1,armL=-.1,**WN)
    bub(c,24,118,T(44,.38),T(45,.02),T(44,.42),'上个月',None,.66)
# ================= 四 · 第36天谷口 =================
@tk(46,0,48,1,'GK',DAWN,[(46,0,R_(3.3,1.85,2.4,-.2,1.7,11),7),(46,.35,R_(2.3,1.75,2.9,-.75,1.6,11),6.5),(47,.5,R_(1.35,1.3,7.6,.3,1.05,11.8,1500),4.3),(47,.72,R_(1.3,1.28,7.8,.3,1.0,11.8,1500),4.2),(48,.78,R_(-.3,1.5,3.9,-1.2,1.28,7.6),3.8),(48,1,R_(-.6,1.45,4.5,-1.25,1.22,7.6),3.2)])
def _(c):
    x,z,_,w,d=way(c,(46,0,-4.0,7.6),(46,.95,-1.4,7.6)); k=c.on(47,.25,1.0); c.M('shou',1.9,12.2,y=E0,flip=True,L=(.92,0),eyes='half',mouth='o' if has(c,46,.3,.7) else 'flat',armL=-2.2 if has(c,46,.3,.7) else -.1)
    if c.T<T(47,.8): c.M('qing',x,z,walk=w,armL=.55,armR=.55,eyes='open',look=(3,0))
    else: c.M('qing',-1.4,7.6,**strainq(c))
    c.B(34,x,z,a=1-c.on(47,0,.3)) if c.T<T(47,.15) else None; c.M('you',.2,12.2-.75*k,y=E0+.10*math.sin(math.pi*k),flip=True,L=(.94,0),legs=13+14*k,armR=-.55,armL=-.6,handR=broom,eyes='open',brow=.7); c.T>T(48) and c.post(lambda V:counter(V,1+c.at(48)*1.6,34,'他愣着')); gk.leaves(c.w,c.S,c.T,c.cam,c.out)
@tk(49,0,50,.66,'GK',DAWN,[(49,0,R_(2.1,1.65,3.2,.1,1.5,11),6.2),(49,.6,R_(1.8,1.65,4.0,.2,1.5,11),6),(50,.5,R_(.5,1.82,8.0,.2,1.70,12),3.7),(50,.66,R_(.4,1.80,8.4,.2,1.70,12),3.3)])
def _(c): k=c.on(49,.35,.25)*(1-c.on(49,.95,.3)); c.M('qing',-1.4,7.6,**strainq(c,armR=-.9)); c.M('shou',1.5,11.9,y=E0,flip=True,L=(.95,0),eyes='happy' if c.T>T(49,.35) else 'half',mouth=say(c,(49,.35,.95),e='smile' if c.T>T(49,.35) else 'flat'),armL=.2+1.4*k); c.M('you',.15,11.45,y=E0,flip=True,L=(.97,0),legs=27,armR=-.3,eyes='open',brow=.6,sweat=1,look=(2,0),mouth=say(c,(50,0,.6))); c.post(lambda V:counter(V,6+c.at(49)*3.2 if c.T<T(50) else 14+19*c.at(50)/(T(50,.66)-T(50)),34,'他愣着'))
@tk(50,.66,53,1,'GK',DAWN,[(50,.66,R_(.3,1.85,14.6,-.35,1.35,8,1480),6.5),(51,.6,R_(.35,1.88,15.0,-.2,1.4,8,1460),6),(53,1,R_(.5,1.95,15.9,.0,1.5,8,1420),4.5)])
def _(c):
    k=c.on(50,.74,.2)*(1-c.on(51,.35,.4)); bk=c.on(51,.1,.25); x,z,_,w,d=way(c,(50,0,-.95,7.6),(51,.75,-.95,7.6),(53,1,-.8,1.6)); r=c.T>T(51,.72)
    if r: c.M('qing',x,z,rear=True,walk=True,faceExtra=None,armL=.2)
    else: c.M('qing',x,z,**strainq(c,round(.1+.4*k,1),**(dict(eyes='wide' if k>.4 else 'strain') if c.T<T(51,.4) else dict(red=.3,rot=0.,mouth='frown',eyes='half'))))
    a=c.on(52,.5,.4); a>0 and c.B(34,x,z,a=a); c.M('you',1.15,11.45+.85*bk,y=E0+.08*math.sin(math.pi*bk),legs=27-14*bk,L=(.95,0),eyes='happy' if c.T>T(52,.3) else 'open',mouth='smile' if c.T>T(52,.3) else 'flat',look=(3,0),armR=-.55,armL=-.6,handR=broom); v=1-c.on(51,.2,.4); v>0 and c.post(lambda V:(counter(V,34,34,'他愣着',v),glint(V,k*(1-c.on(50,.95,.3)),*[q for q in proj(c.cam,-.95-.1,.75,7.6)])))
# ---------- 借灵石 ----------
@tk(54,0,56,1,'BJ',DAY,[(54,0,R_(-2.9,1.6,.2,-2.4,1.4,6),4.8),(54,.95,R_(.2,1.6,.0,.5,1.4,6),4.8),(55,.9,R_(1.0,1.62,-.6,.9,1.42,6),5),(56,.45,R_(.1,1.65,-1.1,0,1.42,6,1420),6),(56,1,R_(.0,1.62,-.7,0,1.40,6,1420),5.8)],fade=.45)
def _(c):
    yard(c,2,15.6); X=(-3.5,-1.75,0.,1.75,3.5); x,z,_,w,d=way(c,(54,0,-4.9,4.8),(54,.16,-2.65,4.8),(54,.34,-2.65,4.8),(54,.46,-.9,4.8),(54,.64,-.9,4.8),(54,.76,.85,4.8),(55,.75,.85,4.8),(56,.1,2.6,4.8)); cl=lambda j:c.on(56,.52+.03*j,.16)
    for j,xx in enumerate(X): k=cl(j); g=abs(x+.9-xx)<.3 and not w; c.M(['dizi','cun','zhishi','dizi','dizi'][j],xx,5.6+.25*(j%2),flip=xx>x,eyes='happy' if k<.5 else 'wide',mouth=('talk' if 0 else 'grin' if g else 'smile') if k<.5 else 'flat',armL=-.2-.75*k,armR=.18-1.0*k+(osc(c,5,.2) if g and k<.1 else 0)); c.B(36,xx,5.6+.25*(j%2))
    ask=not w; c.M('you',x,z,walk=w,flip=d<0,eyes='happy' if c.T<T(55) else 'open',mouth='talk' if ask and c.T<T(55) else 'o' if has(c,55,0,.6) else 'flat',brow=c.T>T(55),sweat=1,look=(2,0),armR=-1.0+.12*math.sin(c.t*12)*ask,armL=-.9-.12*math.sin(c.t*12)*ask)
    if has(c,55,-.15,1) or has(c,56,0,.4):
        for j,(k,zz) in enumerate((('jie',3.9),('huo',4.15),('meng',3.75))): xx=4.6+j*1.5-9.*c.at(55,-.15)/(T(56,.4)-T(55,-.15)); c.M(k,xx,zz,flip=True,walk=True,eyes='half',mouth='flat',armL=-1. if k=='jie' else -.1,handL=vase if k=='jie' else None); c.B(4,xx,zz)
@tk(57,0,57,1,'BJ',BJN,[(57,0,R_(-.6,1.8,-2.4,0,1.7,9,1380),6.5),(57,1,R_(-.4,1.72,-1.4,0,1.6,9,1380),5.6)],fade=.5)
def _(c): x,z,_,w,d=way(c,(57,0,-1.0,5.4),(57,.8,0,4.2)); c.M('you',x,z,walk=w,eyes='half',mouth='frown',brow=1,armL=-1.0,armR=-.9,L=(1.15,0)); c.P('basket',x+.16,z-.1,.78,y=.30,key=-.1,fl=0,L=(1.15,0))
@tk(58,0,59,1,'TP',NT_TP,[(58,0,R_(.1,1.45,-.5,.05,1.1,3.4),3.7),(58,1,R_(.05,1.42,-.1,.0,1.1,3.4),3.5),(59,1,R_(-.3,1.36,.5,-.42,1.02,3.4),3)],fade=.45)
def _(c): k=c.on(58,.55,.18); l=c.T>T(59); sit_you(c,eyes='half' if l else 'open',armR=-.55-.65*k,mouth=say(c,(59,0,.7)),brow=-.6*k,look=(2,2)); basketK(c,0.02,3.3); m=.5+.5*math.sin(c.t*9); c.M('wan',1.0,3.5,y=.45,sit=True,flip=True,eyes='happy' if k<.5 else 'wide',mouth=('grin' if m>.5 else 'smile') if k<.5 else 'o',armL=-2.1+1.0*c.on(59,.3,.4),handL=hold('peach'),armR=-.3-.95*c.on(58,.4,.25)+.95*c.on(58,.7,.3),**WN)
# ================= 五 · 第37天 =================
@tk(60,0,62,1,'GK',LATE,[(60,0,R_(-2.6,1.95,2.2,.2,1.8,12),8),(61,.1,R_(-1.2,1.95,6.9,-.3,1.85,12),5),(62,.0,R_(-1.1,1.95,7.1,-.3,1.82,12),5),(62,1,R_(-.5,1.9,5.6,-.1,1.6,12),5)])
def _(c):
    x,z,_,w,d=way(c,(60,0,.45,17.5),(60,.95,.35,12.5),(62,.40,.35,12.5),(62,1,.3,9.6)); y=E0 if 10.8<z<15.2 else max(0.,E0-(10.8-z)*.5) if z<=10.8 else .1; k=c.on(62,.18,.5); hp=c.T>T(62,.05)
    c.M('you',x,z,y=y,walk=w,flip=True,armR=-.7,armL=-.5,eyes='open',mouth='smile' if has(c,62,.5,1) else 'flat',brow=.6*(c.T<T(62,.3)),L=(.96,0)); carry(c,x,z,y,-1); c.M('shou',-.95-.75*k,12.05,y=E0,L=(.97,0),eyes='happy' if hp else 'half',mouth=say(c,(62,.45,.95),e='smile' if hp else 'flat'),armR=-.2-.9*k*(1-c.on(62,.85,.3))); c.B(34,-.95-.75*k,12.05,y=E0+2.12); bub(c,1180,60,T(61,.02),T(61,1),T(61,.05),'上个月',(x,z,y+1.95))
@tk(63,0,64,1,'CT',DKL,[(63,0,R_(-1.1,1.8,-3.8,.2,1.65,8,1380),8),(64,.1,R_(-.8,1.7,-2.2,.15,1.55,8,1350),6),(64,.75,both(-.1,-.3),4.9),(64,1,both(0,-.15),4.8)],fade=.45)
def _(c):
    x,z,_,w,d=way(c,(63,.45,-5.6,CZ),(64,.42,YS-.06,CZ)); s=c.on(64,.62,.18); lk=c.T>T(63,.6); Q(c,eyes='open' if lk else 'half',look=(3,0) if lk else (0,3),mouth='flat',armR=-1.1 if not lk else -.7,armL=-.55 if s>.5 else -.2,handL=hilt if s>.5 else None); c.M('huo',-3.6,11.6,eyes='wide',mouth='flat',sweat=1)
    if s<.5: c.M('you',x,z,walk=w,eyes='open',brow=1,armR=-.8,armL=-.4); c.T<T(64,.42) and carry(c,x,z)
    else: Y(c,sweat=1)
    if c.T>=T(64,.42): c.P('basket',-.46,TZ,.8,y=TH+.05*max(0,1-c.at(64,.42)/.12),key=-.12)
    c.P('bowl',.52,TZ+.16,y=TH+.05*math.exp(-max(0,c.at(64,.44))*9)*(c.at(64,.44)>0),key=-.12); a=c.on(64,.7,.3); a>0 and c.B(35,QSX,CZ,y=1.97,a=a)
@tk(65,0,67,1,'CT',DKL,[(65,0,R_(.55,1.48,.2,.75,1.38,CZ),3.7),(65,1,R_(.6,1.48,.5,.8,1.36,CZ),3.6),(66,.35,both(0,.1),4.4),(66,.75,both(-.05,.3),4.2),(67,.38,CY(1.15),3.1),(67,1,CY(1.3),3)])
def _(c):
    k=c.on(67,.5,.3); q=dict(armL=-.55-.15*c.on(65,.1,.2),mouth=say(c,(66,0,.9),e='teeth'),red=.2,armR=-.6 if c.T<T(66) else -1.1+osc(c,4,.3)); Q(c,drawn(c)*.5,**q); Y(c,sweat=1,eyes='open',brow=.7 if c.T<T(67) else 0,mouth=say(c,(67,.05,.85)),**(dict(armR=-1.65-.06*k,handR=hold('peach') if k<.8 else None) if c.T>T(66,.9) else {})); tabl(c,pe=-.1+.5*k if k>=.8 else None); a=1-c.on(66,0,.3); a>0 and c.B(35,QSX,CZ,y=1.97,a=a); cnt(c)
@tk(68,0,70,1,'CT',DKL,[(68,0,both(.1,.2),4.2),(68,.8,both(.15,.5),4),(69,.4,CQ(1.15),3.1),(69,1,CQ(1.25),3),(70,.4,R_(.5,1.25,.95,.95,1.45,CZ),3.3),(70,1,R_(.5,1.22,1.15,.95,1.45,CZ),3.1)])
def _(c):
    n=c.on(69,.35,.25)-c.on(69,.7,.25); k=c.on(70,.25,.25); b=c.T
    ey='wide' if b<T(68,.6) else 'half' if b<T(69,.35) else 'open'; Q(c,drawn(c)*.5,eyes=ey,look=(-3,-4) if k>.5 else (0,3) if has(c,69,0,.35) else (0,0),tilt=.24*n-.24*k,mouth=say(c,(70,0,.85),e='o' if b<T(68,.5) else 'smile' if has(c,69,.4,1) else 'flat'),red=.25,armR=-.7+osc(c,2,.06)-1.1*k); Y(c,brow=0,eyes='open',armR=-.5+osc(c,1.6,.05)); tabl(c,pe=.4); cnt(c)
@tk(71,0,73,1,'CT',DKL,[(71,0,CY(1.1),3),(71,.65,CY(1.25),2.9),(72,.5,both(.2,.3),4.1),(72,.9,both(.3,.5),4),(73,.4,R_(.72,1.22,1.3,.98,.88,CZ),2.9),(73,1,R_(.76,1.18,1.55,1.0,.84,CZ),2.7)])
def _(c):
    k=c.on(71,.15,.2)*(1-c.on(72,.05,.25)); s=stones(c); st_=c.T>T(73); Y(c,mouth=say(c,(71,0,.85),e='smile' if c.T<T(72) else 'flat'),eyes='open',brow=0,look=(0,0) if c.T<T(72) else (1,3),armL=-.6-1.6*k,armR=-.5-1.15*k,handL=fing(5) if k>.5 else None,handR=fing(5) if k>.5 else None); Q(c,drawn(c)*.5,mouth=say(c,(72,0,.5),e='teeth'),eyes='strain' if st_ else 'open',red=.4+.15*st_,sweat=st_,armR=-1.3-.25*math.sin(c.t*7)*(s>0),armL=-.6-.1*math.sin(c.t*30)*st_,rot=.012*math.sin(c.t*40)*st_); tabl(c,s,pe=.4); cnt(c)
@tk(74,0,76,1,'CT',DKL,[(74,0,both(.1,.5),3.9),(74,1,both(.12,1.3),3.5),(75,.3,both(.08,.7),3.9),(76,.1,both(.1,.6),3.9),(76,1,both(.18,1.05),3.7)])
def _(c):
    k=c.on(75,(CD0+35.04-T(75))/(T(75,1)-T(75)),.18); g=c.T-(CD0+35.04)
    if c.T<T(76): Y(c,brow=1,sweat=1,eyes='wide',look=(1,2) if k<.1 else (2,-2),tilt=-.12*k,mouth='o' if k>.5 else 'flat'); Q(c,drawn(c)*.5 if k<.3 else 0,**dict(mouth='teeth' if k<.5 else 'o',eyes='strain' if k<.5 else 'open',red=.7*(1-k),sweat=1,armR=-1.35-.2*math.sin(c.t*6)*(k<.1),rot=.014*math.sin(c.t*44)*(k<.1),**(dict(armL=-2.2,handL=blade(1.,18)) if k>=.3 else {})))
    else: u=c.at(76)/(T(76,1)-T(76)); Y(c,brow=1,sweat=1,eyes='open',tilt=-.12*(1-ease(u*3))); Qk(c,look=(-4,-4) if u<.28 else (4,0) if u<.55 else (3,5) if u<.75 else (-3,-5),brow=.5,mouth='flat' if u<.75 else 'o',tilt=.06*math.sin(c.t*2))
    tabl(c,stones(c),pe=.4); a=1-c.on(76,0,.4); c.post(lambda V:(counter(V,max(0,35-int(c.T-CD0)),35,'刀出鞘前',a),glint(V,ease(g/.12)*(1-ease((g-.2)/.5)) if g>0 else 0,1180,300)))
@tk(77,0,78,1,'CT',DKL,[(77,0,R_(.05,1.5,1.2,.1,.95,TZ,1430),3.2),(77,.85,R_(.02,1.46,1.6,.1,.82,TZ,1450),2.8),(78,.25,both(.1,.6),3.8),(78,1,both(.12,1.05),3.4)])
def _(c):
    u=c.at(77)/(T(77,1)-T(77)); k=c.on(77,.36,.14); h=c.on(77,.60,.35); e=c.T>T(78); m=c.on(78,.62,.25); q=c.on(78,0,.3); Y(c,brow=1 if not e else 0,eyes='closed' if .3<u<.5 else 'open',mouth='flat')
    if not e: Qk(c,-2.2+1.0*k,18+30*k if k<1 else 48,eyes='open',look=(3,4),armR=-.9-.4*h)
    else: Q(c,0,eyes='half' if m<.5 else 'open',look=(0,0) if m<.5 else (-4,-5),mouth=say(c,(78,0,.85),e='smile'),lean=.06*q,armR=-1.3-.1*q-.5*m,armL=-.3,handL=None)
    tabl(c,7,half=0 if k<.9 else .25+.75*h); k<.9 and c.P('peach',-.22,TZ-.24,y=TH,key=-.13); c.post(lambda V:glint(V,ease((u-.36)/.04)*(1-ease((u-.42)/.1)),930,640))
CT2=lambda u:CTN
@tk(79,0,83,1,'CT',CTN,[(79,0,R_(-.6,1.6,7.4,.5,1.45,13.4),5.5),(79,.85,R_(.0,1.5,9.6,.5,1.35,13.4),3.9),(80,.35,SHOP(8.4),3.9),(81,1,SHOP(8.7),3.6),(82,.15,SHOP(8.6,.1),3.7),(82,.78,R_(1.45,1.75,11.6,1.6,1.1,15.0,1450),2.9),(83,.0,R_(1.5,1.7,11.9,1.62,1.05,15.0,1450),2.7),(83,1,R_(1.3,1.6,11.4,1.4,1.2,15.0,1450),3)])
def _(c):
    yx,yz,_,yw,yd=way(c,(79,.85,-3.2,11.6),(80,.25,SY,SZ)); g=c.on(82,.10,.22); x,z,_,w,d=way(c,(79,0,.30,FZ+.40),(80,.02,.30,FZ+.40),(80,.15,.75,12.75),(80,.3,SM,SZ),(82,.20,SM,SZ),(82,.34,1.35,13.0),(82,.48,1.10,14.12)); r=c.T>T(82,.22); s=c.on(82,.5,.1); h=c.on(82,.72,.4)
    c.M('you',yx,yz,walk=yw,eyes='open',armR=-1.35 if c.T>T(80,.28) else -.3,handR=hold('stone',3) if c.T>T(80,.28) and g<.6 else None,mouth=say(c,(81,0,.7),e='o' if has(c,82,.15,.5) else 'flat'))
    if not r: c.M('meng',x-.22*g,z,flip=c.T>T(80,.2),walk=w,eyes='wide' if c.T<T(80,.6) or c.T>T(81,.4) else 'open',brow=1,sweat=c.T>T(80,.3),mouth=say(c,(80,.45,.95),e='o' if c.T<T(80,.4) else 'teeth' if g>0 else 'flat'),armR=-.2 if c.T<T(80,.35) else -.75-.6*g,handR=hold('stone',3) if g>=.6 else None,L=(.98,0))
    else: c.M('meng',x,z,rear=True,walk=w,armR=-.3-1.2*(c.T>T(82,.44))*(1-c.on(82,.6,.3)),L=(.98,0),faceExtra=None)
    px,pz,_,pw,pd=way(c,(79,.9,1.9,FZ+2.3),(80,.25,2.78,FZ+2.2),(80,.6,2.78,13.75),(80,.8,2.35,13.6),(82,.35,2.35,13.6),(82,.6,2.45,13.9)); c.M('pu',px,pz,flip=True,walk=pw,eyes='wide' if s>.5 else 'half',L=(.97,0),armR=-1.2 if has(c,81,0,1) else -.1,mouth='o' if s>.5 else 'flat')
    if s>0: [c.P('stone',1.62+.10*(i%5)+.05*(i//5),14.62+.13*(i//5),1.05,y=.825+.12*(1-s),fl=0,key=-.14) for i in range(9)]
    h>0 and flat(c.w,talis(),1.22,1.46,14.52,14.98,.826,c.out,fl=36,op=h); u=c.at(83)/(T(83,1)-T(83)); u>0 and c.post(lambda V:palm(V,4,False,ease(u/.1),50*(1-ease(u/.16))+9*math.sin(c.t*2.2)))
@tk(84,0,85,1,'GK',NGK,[(84,0,R_(.7,1.65,3.4,.1,1.45,9),4.8),(84,.9,R_(.5,1.56,4.4,.1,1.38,9),4),(85,.4,R_(.35,1.45,5.0,.1,1.2,8.1),3.1),(85,1,R_(.35,1.4,5.3,.12,1.15,8.1),2.9)],fade=.5)
def _(c):
    k=c.on(85,.28,.3); x,z,_,w,d=way(c,(84,0,2.6,9.0),(84,.16,.75,8.0),(84,.34,-.3,9.0),(84,.5,-1.15,8.0),(84,.64,-1.15,8.0),(84,.95,.85,7.5),(85,.1,.85,8.1)); s=c.T>T(84,.95); c.M('you',-.2 if c.T>0 else 0,8.15,eyes='happy' if s and c.T>T(85) else 'half' if has(c,84,.5,1) else 'open',mouth='smile' if c.T>T(85) else 'flat',tilt=.12*has(c,84,.5,.95),armL=-.9 if has(c,84,.45,.95) else -.1,armR=(.9 if has(c,84,.45,.95) else .18) if not s else -.3-1.0*k*(1-c.on(85,.6,.3)),handR=hold('stone') if s and k<.95 else None)
    c.M('wan',x,z,flip=x>-.2 if not w else d<0,walk=w,eyes='wide' if c.T<T(85,.6) else 'happy',mouth='o' if c.T<T(85,.6) else 'grin',brow=1,sweat=c.T<T(85),armR=-1.35-.3*math.sin(c.t*12) if not s else -1.25*c.on(85,.1,.3)-.1,armL=-.9+.3*math.sin(c.t*12) if not s else -1.25*c.on(85,.1,.3)-.1,look=(1,4) if k>.9 else (0,0),handR=hold('stone') if k>=.95 else None); c.P('lantern',1.75,7.9,.75,fl=0,L=(1.05,0))
# ================= 六 · 青石岭 =================
def zq(T_): u=(T_-T(86))/(T(89,1)-T(86)); return -3.0+8.8*u
def QL2(u): z=zq(T(86)+u*(T(89,1)-T(86))); return dict(NT_QS,lamps=NT_QS['lamps']+[(path_x(z)+.5,.7,z-.1,.24,.56,.98,4.6)])
def QC(b,f,dx,dy,dz): z=zq(T(b,f)); x=path_x(z); return (b,f,R_(x+dx,dy,z+dz,x+.9,1.75,z+4.5,1400),abs(dz)+.4)
@tk(86,0,89,1,'QS',QL2,[(86,0,R_(-5.2,2.6,-7.2,.6,2.0,8,1380),7),QC(87,0,-2.4,2.0,-4.6),QC(88,0,-2.0,1.85,-4.4),QC(89,0,-1.8,1.8,-4.3),QC(89,1,-1.6,1.8,-4.2)],fade=.5)
def _(c):
    z=zq(c.T); x=path_x(z); c.M('you',x,z,walk=True,eyes='half' if has(c,88,.5,1) or has(c,89,.3,.8) else 'open',brow=.8,armR=-.8,look=(2,0) if c.T<T(88) else (0,3),L=(1.0,0)); c.P('lantern',x+.42,z-.05,.62,y=.14,fl=0,L=(1.05,0)); barrier(c,0); lab=lambda t:'第2天' if t<T(87,.67) else '第15天' if t<T(88) else '要是不带'
    bub(c,1170,60,T(87,.02),T(89,1)-.1,T(87,.03),lab,(x,z,1.95))
def seq(c,k): return [(T(86),None)]
@tk(90,0,92,1,'QS',lambda u:QV if u<(T(91,.15)-T(90))/(T(92,1)-T(90)) else QW,[(90,0,R_(-2.6,2.1,1.6,.1,2.2,10,1380),7),(90,.7,R_(-1.5,2.1,4.0,.1,2.1,10,1390),5.4),(91,.3,R_(-.4,2.1,5.8,.05,2.0,10,1420),3.9),(92,.2,R_(-.25,2.1,6.2,.05,2.08,10,1420),4.2),(92,1,R_(-.1,2.1,6.7,.05,2.12,10,1420),3.9)])
def _(c):
    k=min(1,c.at(90)/(T(90,.5)-T(90))); h=c.on(90,.62,.3); o=c.on(91,.18,1.5); z=6.0+3.0*k; y=0 if z<6.6 else min(QE,(z-6.5)*.47); x=-.35-.65*c.on(91,.1,.5); c.M('you',x,z-.1*c.on(91,.1,.5),y=y,walk=k<1 or 0<c.on(91,.1,.5)<1,eyes='open' if c.T<T(91,.1) or c.T>T(92,.3) else 'wide',mouth='o' if has(c,91,.1,1) else 'flat',brow=1,sweat=c.T>T(92),armR=-.2-1.1*h*(1-c.on(92,0,.4)),armL=-.6); c.P('lantern',x-.40,z-.05,.6,y=y+.12,fl=0,L=(1.05,0)); barrier(c,.5*o)
    if o>.2: c.M('han',.04,10.55+.9*(1-c.on(91,.5,.8)),y=QE,walk=c.on(91,.5,.8)<1,eyes='happy' if has(c,92,0,.35) else 'open',mouth=say(c,(92,.25,.9),e='smile'),armL=.5,armR=.55,tilt=.14*(c.on(92,.2,.3)-c.on(92,.5,.3)),L=(1.12,0)); a=c.on(92,.0,.3); a>0 and c.B(37,.04,10.55,y=QE+2.12,a=a)
    if 0<o<1: [c.P('spark',.55*math.sin(i*2.4)*o,9.8,1.,y=QE+.3+((i*.37+c.t*.5)%1)*2.1,fl=36,key=-.1) for i in range(14)]
@tk(93,0,93,1,'QS',QW,[(93,0,OLD[-1]['A'],3.4),(93,1,OLD[-1]['B'],2.1)])
def _(c): OLD[-1]['fn'](c)
SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,bad
ST2={}; PV=[None]
def raw(i,t): # 第 i 个镜头在 t 时刻的画面，不带字
    V=film5.V=film5.V or View(); s=SH[i]; w,S=world(s['set']); V.clean=True; sec=s['t1']-s['t0']; u=(t-s['t0'])/sec
    if ST2.get('i')!=i: ST2.clear(); gc.collect(); ST2['i']=i; m=track(s,(s['t0']+s['t1'])/2)[0]; ST2['p']=pack(w.T+SETS[s['set']][1](w,S,m)); V.lilive=callable(s['li']); V.last=None
    camf=lambda q:track(s,s['t0']+min(sec,max(0,q)))[0]; c=C(); c.w,c.S=w,S; c.cam=camf(t-s['t0']); c.out=[]; c.fx=[]; c.t=t-s['t0']; c.u=u; c.d=sec; c.T=t; s['fn'](c); li=s['li'](u) if callable(s['li']) else s['li']
    V.shot(w,ST2['p'],camf,t-s['t0'],sec,c.out,li,every=s['every'],foc=track(s,t)[1],dof=s['dof'],mem=0,tag=('b',i))
    for f,a in c.fx: f(V,*a)
    return V
def frame(t):
    i=next(i for i,s in enumerate(SH) if t<s['t1']-1e-6 or i==len(SH)-1); s=SH[i]; f=s['fade']; q=(t-s['t0'])/f if f else 1
    if f and q<1 and (PV[0] is None or PV[0][0]!=i): PV[0]=(i,raw(i-1,s['t0']-.02).out.copy())
    V=raw(i,t)
    if f and q<1: V.out[:]=cv2.addWeighted(V.out,ease(q),PV[0][1],1-ease(q),0)
    k=1.
    for b in (46,60): k=min(k,ease(abs(t-T(b))/.4))
    if k<1: V.out[:]=cv2.convertScaleAbs(V.out,alpha=k)
    if t>TOTAL-.6: V.out[:]=cv2.convertScaleAbs(V.out,alpha=ease((TOTAL-t)/.6))
    if film5.TWIN is not None: film5.TWIN.stdin.write(V.out.tobytes())
    h=s['hud'] or hudof(t); V.put(*V.text('hud',h)); q=next((x[2] for x in CUES if x[0]<=t<x[1]),'')
    if q: V.put(*V.text('cue',q))
    return V.out
if __name__=='__main__':
    a=sys.argv[1]
    if a=='n': print(len(SH),TOTAL/len(SH),[round(s['t1']-s['t0'],1) for s in SH])
    if a=='grid': # grid 文件 起秒 止秒 隔几秒
        I=[]; t=float(sys.argv[3])
        while t<float(sys.argv[4]): q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{t:.1f}",(540,350),0,.7,(0,0,255),2); I.append(q); t+=float(sys.argv[5])
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,88])
    if a=='seg': n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; film5.TWIN=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}_clean.mp4'.split(),stdin=subprocess.PIPE); film(o+'.mp4',lambda i:frame((n0+i)/25),n1-n0); film5.TWIN.stdin.close(); film5.TWIN.wait()
