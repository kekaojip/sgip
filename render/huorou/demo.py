# 9 秒：跑进来、刹住、看见你、吓得一蹦、挥手、跪下献海螺、歪头等
import sys
from pup import *
ez=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)))
T=9.;V=3.3;T0=1.30
def pos(t):
    x=-4.6+V*min(t,T0)+(V*.17*(1-math.exp(-max(0,t-T0)/.17)));up=0.
    for a,d,h in((2.52,.46,.42),(3.42,.30,.13),(3.74,.30,.12),(4.06,.28,.09)):
        q=(t-a)/d
        if 0<q<1:up=h*4*q*(1-q)
    return x,up
def gait(t):return V*min(t,T0),1-ez((t-T0+.04)/.10)
K=[(0,dict(mo=.35,sm=1.,mw=1.1,lean=.06,psi=22.)),
 (1.30,dict(lean=-.34,hy=9.,hx=-13.,aR=-.9,aL=.9,eR=-.5,eL=-.4,sq=.90,mo=.45,sm=-.2,es=1.1,bend=-16.)),
 (1.72,dict(lean=.10,hy=0.,hx=0.,aR=.1,aL=-.05,eR=-.3,eL=-.3,sq=1.,mo=0.,sm=.2,bend=5.,es=1.)),
 (1.95,dict(lean=0.,bend=0.,psi=30.,lx=2.,br=.3)),(2.18,dict(psi=0.,pitch=.55,lx=0.,ly=-2.,tilt=-.10,br=.4)),
 (2.34,dict(hy=16.,sq=.90,aR=.35,aL=.35,es=1.32,mo=.25,sm=-.6,mw=.6,br=.9,bend=0.,cw=-.5)),(2.50,dict(hy=-3.,sq=1.11,aR=-2.5,aL=2.3,eR=-.2,eL=.3,mo=.85,mw=.85)),(2.97,dict(hy=15.,sq=.92,aR=-.6,aL=1.5,eL=.3)),
 (3.14,dict(hy=0.,sq=1.,es=1.,mo=.75,sm=1.,mw=1.25,eo=-1.,br=0.,cw=0.,aR=-.3,eR=-1.2,aL=2.1,eL=.6,psi=-4.,tilt=.10,pitch=.4)),
 (3.36,dict(aL=2.42,tilt=-.10,sq=.96)),(3.42,dict(sq=1.05)),(3.58,dict(aL=1.85,tilt=.12)),(3.70,dict(sq=.94)),(3.76,dict(sq=1.05)),(3.84,dict(aL=2.42,tilt=-.10)),(4.02,dict(sq=.95)),(4.08,dict(sq=1.03,aL=1.85,tilt=.08)),(4.36,dict(sq=1.)),
 (4.42,dict(eo=1.,mo=.2,sm=0.,mw=.7,es=1.1,br=.5,aL=.1,eL=-.3,tilt=0.,pitch=0.)),
 (4.70,dict(kn=1.,lean=.10,bend=9.,sq=.92,mo=0.,sm=.5,mw=.9,es=1.,br=0.,aR=.1,eR=-1.1,aL=.0,eL=-1.1,pitch=-.8,psi=12.)),(4.95,dict(sq=1.)),
 (5.35,dict(aR=-2.05,eR=-.35,aL=-1.75,eL=-.45,eo=0.,lean=-.03,bend=-5.,pitch=-.5,tilt=.06,psi=10.,sm=.8)),
 (6.15,dict(eo=.75,ly=-3.,pitch=.25,psi=4.,cw=.35)),(6.65,dict(psi=-13.,tilt=-.20,lx=-1.,br=.45,sm=.1,mw=.6)),(6.98,dict(eo=0.)),(7.06,dict(eo=1.)),
 (7.45,dict(psi=14.,tilt=.18,lx=1.)),(7.95,dict(psi=2.,tilt=-.05,pitch=.55,lx=0.,es=1.12,br=.7,cw=-.3)),(8.16,dict(eo=-1.,es=1.,mo=.8,sm=1.,mw=1.3,br=0.,sq=1.06,aR=-2.3,aL=-1.72,tilt=.08)),(8.45,dict(sq=.95,tilt=-.10)),(8.66,dict(sq=1.03,tilt=.08)),(8.85,dict(sq=1.,tilt=0.))]
A=Actor('lai',K,T+.2,pos,gait)
def img(t,sc=3.2):
    s=A.at(t);return draw(s,'lai',holdR=CS.conch,fR='fist',fL='open',sc=sc),s
if __name__=='__main__':
    a,b,n=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);I=[]
    for t in np.linspace(a,b,n):
        q,s=img(t,.62);bg=np.array([.80,.88,.90],F);im=np.zeros((440,322,3),F)+[.66,.80,.86];oy=round(s['up']/figs.MPU*300/185*.62);h=q.shape[0];im[-3:]=.4;r=im[440-h-oy:440-oy];r[:]=r*(1-q[...,3:])+q[...,[2,1,0]];u=(np.clip(im,0,1)*255).astype(np.uint8).copy();cv2.putText(u,f'{t:.2f}',(6,22),0,.6,(0,0,0),1);I.append(u)
    w=8;I+=[I[0]*0]*(-len(I)%w);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+w]) for i in range(0,len(I),w)]))
