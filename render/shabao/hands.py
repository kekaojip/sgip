# -*- coding: utf-8 -*-
"""第一视角的两只圆手：圆球手掌加短胖手指，能握能张；跟场景同一个太阳。hand(…) 出 RGBA(预乘)，paste 贴到画面"""
import numpy as np,cv2,math
F=np.float32
GW,GH,U=600,900,150.          # 画布和一个单位多少像素；手掌半径 1 单位，掌心在 (300,330)
CX,CY=300,330
_y,_x=np.mgrid[0:GH,0:GW].astype(F);_x=(_x-CX)/U;_y=(CY-_y)/U
_r=np.random.default_rng(9);_skin=cv2.GaussianBlur(_r.normal(0,1,(GH,GW)).astype(F),(0,0),1.5)*3.6+cv2.GaussianBlur(_r.normal(0,1,(GH,GW)).astype(F),(0,0),9)*22
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def cap(ax,ay,bx,by,ra,rb):
    dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy+1e-9;t=np.clip(((_x-ax)*dx+(_y-ay)*dy)/L,0,1);return np.hypot(_x-ax-dx*t,_y-ay-dy*t)-(ra+(rb-ra)*t)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def puff(d,R):q=np.clip(-d/R,0,1);return np.sqrt(np.clip(1-(1-q)**2,0,1))*R
def shade(c,H_,rot,al,k=1.):
    H_=np.ascontiguousarray(H_,F);c=c.astype(F)
    gx=cv2.Sobel(H_,cv2.CV_32F,1,0,ksize=3)/8*U;gy=cv2.Sobel(H_,cv2.CV_32F,0,1,ksize=3)/8*U;n=np.stack([-gx,gy,np.full_like(gx,.75)],-1);n/=np.linalg.norm(n,axis=2,keepdims=True)
    a,b=.62,.52;c_,s_=math.cos(rot),math.sin(rot);L=np.array([a*c_-b*s_,a*s_+b*c_,.58],F);L/=np.linalg.norm(L);t=sm(-.05,.85,n@L)[...,None];up=((n@np.array([-s_,c_,0],F))*.5+.5)[...,None]
    li=np.array([.70,.73,.76],F)*(.78+.22*up)+np.array([.12,.09,.05],F)*(1-up)+np.array([.44,.38,.28],F)*t;return np.clip(c*li,0,1)
def hand(curl=(0,0,0,0),thumb=0.,rot=0.,side=1,palm=1,spread=1.,cloth='#3c7a82',trim='#e6bf62'):
    """curl 四根手指 0 张开~1 握住；thumb 同理；side=1 拇指在右；palm=1 看见手心；rot 弧度，只影响打光"""
    hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],F)/255
    pl=np.hypot(_x,_y*1.04)-.98;d=pl;fs=[]
    for i,cu in enumerate(curl):
        a=math.radians((-36,-12,12,36)[i]*(.55+.45*spread))*side*-1*-1;bx,by=.70*math.sin(a)*1.12,.70*math.cos(a);L=(.44,.56,.54,.38)[i if side>0 else 3-i]*(1-cu)+.08;f=cap(bx,by,bx+L*math.sin(a*1.05),by+L*math.cos(a*1.05),.315,.29);fs.append(f);d=smin(d,f,.09)
    ta=math.radians(62-22*thumb)*side;L=.46*(1-thumb)+.14;tf=cap(.62*side,-.22,.62*side+L*math.sin(ta),-.22+L*math.cos(ta),.33,.30);d=smin(d,tf,.14)
    wr=cap(0,-.5,0,-1.5,.46,.44);d=smin(d,wr,.22);al=sm(.012,-.012,d)
    mx=lambda p,q,k:-smin(-p,-q,k)
    H_=mx(puff(pl,.98)*.72,puff(wr,.44)*.8,.10)
    for f in fs:H_=mx(H_,puff(f,.33)*1.12,.08)
    H_=mx(H_,puff(tf,.34)*1.12,.10)*al
    H_=cv2.GaussianBlur(H_,(0,0),4.5)+_skin*.00016*np.clip(-d*8,0,1);c=np.empty((GH,GW,3),F);c[:]=hx('#f8eedd');c=c*(1+_skin[...,None]*np.array([.006,.010,.012],F))
    pk=np.zeros((GH,GW),F)
    if palm:
        for q in fs+[tf]:pk=np.maximum(pk,sm(-.02,-.24,q)*.35)
        pk=np.maximum(pk*sm(.55,1.0,np.hypot(_x,_y)),.30*np.exp(-((_x/.6)**2+((_y+.15)/.55)**2)))
        for (x0,y0,x1,y1,x2,y2) in ((-.62,.30,-.05,.12,.55,.42),(-.60,.02,0.,-.12,.28,-.55)):
            t=np.linspace(0,1,40)[:,None];P=np.array([[x0*side,y0]])*(1-t)**2+2*np.array([[x1*side,y1]])*t*(1-t)+np.array([[x2*side,y2]])*t*t;ln=np.zeros((GH,GW),np.uint8);cv2.polylines(ln,[np.round(np.stack([CX+P[:,0]*U,CY-P[:,1]*U],1)*16).astype(np.int32)],False,255,4,cv2.LINE_AA,4);c=c*(1-.20*(cv2.GaussianBlur(ln,(0,0),1.6).astype(F)/255)[...,None])
    else:
        for i,f in enumerate(fs):pass
    c=c*(1-pk[...,None])+c*np.array([1.0,.86,.80],F)*pk[...,None]
    gap=np.zeros((GH,GW),F) # 手指之间的暗缝
    S=np.sort(np.stack(fs+[pl*1.]),0);gap=np.exp(-((S[1]-S[0])/.05)**2)*sm(.02,-.05,S[0])*sm(.80,1.05,np.hypot(_x,_y));c=c*(1-.28*gap[...,None])
    o=shade(c,H_,rot,al);o=np.dstack([o*al[...,None],al])
    dep=-1.10-.16*(1-(_x/.8)**2)-_y;hw=.74+.13*np.maximum(0,dep);sa=sm(.012,-.012,np.maximum(np.abs(_x)-hw,-dep))   # 袖口：前沿一道弧，越往后越宽
    w=.05*np.sin(_x*8+_y*2.2)*sm(.5,1.2,dep)+.04*np.sin(_x*4-_y*5)*sm(.4,1.3,dep);Hs=cv2.GaussianBlur(np.sqrt(np.clip(1-(_x/hw)**2,0,1))*.62+w+.07*sm(.36,.30,dep),(0,0),3.);cs=np.empty((GH,GW,3),F);cs[:]=hx(cloth);tr=sm(.34,.32,dep);cs=cs*(1-tr[...,None])+hx(trim)*tr[...,None];r=np.random.default_rng(3);cs=cs*(1+.08*cv2.GaussianBlur(r.normal(0,1,(GH,GW)).astype(F),(0,0),1.)[...,None])
    dk=0;s_=shade(cs,Hs,rot,sa);o[...,:3]*=(1-.22*sm(-.85,-1.15,_y))[...,None];o=o*(1-sa[...,None])+np.dstack([s_*sa[...,None],sa]);return o
def mat(x,y,s,rot):c,n=math.cos(rot)*s/U,math.sin(rot)*s/U;return np.float32([[c,-n,x-c*CX+n*CY],[n,c,y-n*CX-c*CY]])   # rot 顺时针为正；s 手掌半径像素
def paste(im,q,x,y,s,rot,shadow=None):
    """im uint8 BGR；shadow=(dx,dy,模糊,深浅) 手投在地上的影子"""
    H,W=im.shape[:2];r=cv2.warpAffine(q,mat(x,y,s,rot),(W,H),flags=cv2.INTER_AREA if s<U else cv2.INTER_LINEAR);a=im.astype(F)/255
    if shadow:dx,dy,b,o=shadow;m=cv2.warpAffine(r[...,3],np.float32([[1,0,dx],[0,1,dy]]),(W,H));m=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),max(.6,b/4)),(W,H))[...,None]*o;a=a*(1-m*np.array([.62,.70,.76],F))
    a=a*(1-r[...,3:])+r[...,[2,1,0]];return (np.clip(a,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    bg=np.full((760,1920,3),(200,180,150),np.uint8);bg[:]=(196,190,170)
    for i,(cu,th,sd,pm) in enumerate((((0,)*4,0,1,1),((.5,)*4,.5,1,1),((1,)*4,1,1,1),((0,)*4,0,-1,0),((1,.1,1,1),1,-1,0))):bg=paste(bg,hand(cu,th,0,sd,pm),200+i*380,300,140,0)
    cv2.imwrite('hands.jpg',bg)
