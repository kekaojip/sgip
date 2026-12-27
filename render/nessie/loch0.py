import sys,time
from sea import *
from PIL import Image
def card(n):
    q=np.asarray(Image.open(f'/tmp/w/film/cd_{n}.png').convert('RGBA'),F)/255;q=q.copy();q[...,:3]*=q[...,3:];return np.ascontiguousarray(q)
def ridge(z0,h,seed,col,L=2400,D_=420):
    X,Z=np.meshgrid(np.linspace(-L*.35,L*.65,520),np.linspace(0,D_,110));u=np.stack([X.ravel()*.006,0*X.ravel(),Z.ravel()*.010],1)
    y=np.sin(np.clip(Z/D_*1.25,0,1)*np.pi/2)**.8*h*(.62+.45*noise3(u*.8,seed,3).reshape(X.shape)+.16*noise3(u*5,seed+1,5).reshape(X.shape))-3
    P=np.stack([X,y,Z+z0],-1);n=.5+.5*noise3(np.stack([X.ravel(),y.ravel(),Z.ravel()],1)*.05,seed+2,4)[:,None]
    m=part(P.reshape(-1,3),gridT(110,520),(1,1,1));m[2][:,:3]=np.array(col[0])*(1-n)+np.array(col[1])*n;return m
class Loch(Isle):
    def __init__(s):
        lib.setscene(3);lib.setL(ct.c_float(.62),ct.c_float(.50),ct.c_float(-.60),0);s.era=0;s.fix=[];R=np.random.default_rng(4);na=1300
        r=np.r_[0.,.35*np.exp(np.linspace(0,math.log(1700/.35),620))];a=np.linspace(0,2*np.pi,na,endpoint=False);X=-2+r[:,None]*np.sin(a)[None];Z=-8+r[:,None]*np.cos(a)[None];s.fix.append((add(part(np.stack([X,hgt(X,Z),Z],-1),gridT(len(r),na,True),(1,1,1)),1),xf((0,0,0)),(1,1,1)))
        q=9000.;V=np.array([[-q,0,-q],[q,0,-q],[q,0,q],[-q,0,q]],float);s.fix.append((add((V,np.tile([0,1.,0],(4,1)),np.ones((4,4)),np.array([[0,2,1],[0,3,2]],np.int32)),26),xf((0,0,0)),(1,1,1)))
        G=((.10,.13,.08),(.22,.20,.12))
        for z,h,sd in ((300,90,3),(560,190,8)):s.fix.append((add(ridge(z,h,sd,G),27),xf((0,0,0)),(1,1,1)))
        rk=[]
        for i in range(6):
            a=np.linspace(0,np.pi,30)[:,None];b=np.linspace(0,2*np.pi,44,endpoint=False)[None];V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3);rr=np.random.default_rng(70+i)
            for _ in range(13):n=rr.normal(0,1,3);n/=np.linalg.norm(n);d=V@n;V=V-np.maximum(0,d-rr.uniform(.6,.85))[:,None]*n
            rk.append(add(part(V*[1.15,.7,.9],gridT(30,44,True),(.34,.34,.33)),3))
        k=0
        while k<900:
            z=-13+R.uniform()**1.7*80;x=R.uniform(-1,1)*(z+24)*.8;h=H(x,z);g=(R.uniform(.03,.10) if k%9 else R.uniform(.15,.42))*(1+z*.02)
            if h<-.35 or (g>.12 and -12<z<-4 and x<3.4) :continue
            s.fix.append((rk[R.integers(6)],xf((x,h-.15*g,z),R.uniform(0,6),g),(1,1,1)));k+=1
