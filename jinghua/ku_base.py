# 公用：雨、黑云、大字、出图
import sys,os,time
_K=sys.argv[:];sys.argv=['x']
import zc;from zc import *
import pian,kuai,tie,cheng
from pian import che,mats2,stream,ringf,blobs
from cheng import wa,bus,cont,fl_
sys.argv=_K
Q=np.random.default_rng;Yg=jie.Y;DY=bool(os.environ.get('DY'))  # DY=1：只搭不动的，会动的交给 ji1.py
def start_():
    start();basemats();mats2();plates();mat('海面',c='#ffffff',f0=.05,fl=33);mat('白沫',c='#f2f6f4',ro=.8,fl=16);mat('山',c='#ffffff',ro=.95,fl=16);mat('泥',c='#ffffff',ro=.42,coat=.25,fl=16);mat('泥沫',c='#6e4c30',ro=1.,fl=16);mat('绿条',c='#1f8f6a',ro=.3,e=(.02,.34,.18));mat('暖灯',c='#ffd090',e=(5.,3.2,1.5));mat('绿光',c='#60ffb0',e=(.7,5.2,2.6));mat('焊光',c='#ffffff',e=(60.,70.,90.));mat('火星',c='#ffb050',e=(16.,7.,1.6));mat('土','断面',c='#7a5c42',ro=1.)
def light(D,c,I,sk0,sk1,dist=110,r_=1.9,gob=0.):
    sky(sk0,sk1,0.);D=nz(D);cc=D*dist;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(cc,u*r_,-v*r_ if np.cross(u,v)@D>0 else v*r_,c,I);L.gob(C.c_float(gob),fp(f32(D)))
def rain(im,seed=1,n=5200,ang=.16,a=.30):
    """后期加雨丝：远的细密，近的粗长"""
    H,W=im.shape[:2];q=Q(seed);k=H/1080;o=im.astype(np.float32)
    for lay,(m,l,w,al) in enumerate(((n,26,1,a*.55),(n//3,58,1,a*.8),(n//14,130,2,a))):
        g=np.zeros((H,W),np.uint8)
        for x,y,j in zip(q.uniform(-60,W+60,m),q.uniform(-60,H,m),q.uniform(.6,1.4,m)):cv2.line(g,(int(x),int(y)),(int(x-l*j*k*ang),int(y+l*j*k)),255,max(1,int(w*k+.5)),cv2.LINE_AA)
        g=cv2.GaussianBlur(g,(0,0),.6+.5*lay)[...,None]/255.;o=o*(1-g*al)+np.array([205,212,222])*g*al
    return np.clip(o,0,255).astype(np.uint8)
def haze(x,a,z0,L_,c,mx=.85,zf=1e9):z_=a[3];k=((1-np.exp(-np.maximum(z_-z0,0)/L_))*mx*(z_<zf)).astype(np.float32);k=cv2.GaussianBlur(k,(0,0),.8*z_.shape[0]/1080)[...,None];return x*(1-k)+np.array(c)*k
def grade(im,t=(1,1,1),k=1.,s=1.):v=im.astype(np.float32)/255;l=v.mean(2,keepdims=True);return (np.clip((l+(v-l)*s)*np.array(t),0,1)**k*255).astype(np.uint8)
def text(im,txt,xy,sz,fill,kind='sans',glow=None):
    p=Image.fromarray(im);W,H=p.size
    if glow:
        g=Image.new('RGB',(W,H));ImageDraw.Draw(g).text((W*xy[0],H*xy[1]),txt,glow,font=F(sz*H,kind),anchor='mm');p=Image.fromarray(np.clip(np.asarray(p,np.float32)+cv2.GaussianBlur(np.asarray(g,np.float32),(0,0),H*.018)*1.3,0,255).astype(np.uint8))
    ImageDraw.Draw(p).text((W*xy[0],H*xy[1]),txt,fill,font=F(sz*H,kind),anchor='mm');return np.asarray(p)
def pics(name,S,W,H,spp,post=None,hz=None,sat=1.06,mb=5):
    L.neeall(1);n=L.build();e,t,fv,ap,fd,ex=cam(S);a=shoot(e,t,fv,W,H,spp,ap,fd,seed=3,mb=mb);x=kuai.ai(a)
    if hz:x=haze(x,a,*hz)
    im=crisp(film(x,ex*1.02,bloom=.06,sat=sat),.8)
    if post:im=post(im)
    os.makedirs(HERE+'/../tu',exist_ok=True);cv2.imwrite(f'{HERE}/../tu/{name}.jpg',im[...,::-1],[1,94]);print(name,n,'三角形',flush=True)
