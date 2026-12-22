# -*- coding: utf-8 -*-
"""375 路 · 街上那段（真街景尺寸）。python3 st375.py bg 比例 | at 图 比例 秒… | 起 止 名"""
import sys,subprocess,os
from bus import *
import sea,cast375
from act import blob,glow,pj,grain
cast375.lights();FPS=25;T_=9.
class Street(BusBox):
    def __init__(s):
        super().__init__();cx,_,cz=s.box;W=s.W
        s.fix=[f for f in s.fix if abs(f[1][0,3]-cx)<.95 and abs(f[1][2,3]-cz)<.70 and f[1][1,3]>Y0+.55 and not(abs(f[1][2,3]-W(0,0,-7.75)[2])<.02)]
        r=np.random.default_rng(8);lv=[]
        for i,c in enumerate(('#b98a3c','#8f6a34','#a8763a','#6f5a38')):V,N,C,T=pebble(60+i);V=V/np.abs(V).max(0);V=V*[1,.10,.75]+np.c_[0*V[:,0],.35*V[:,0]**2,0*V[:,0]];lv.append(add((V,N,np.c_[np.tile(hx_(c),(len(V),1)),C[:,3:]],T),29))
        for i in range(620):
            x=r.uniform(-9,11);z=r.uniform(-8.6,5.2);z=z if i%3 else r.normal(-4.35,.18);y=.155 if z<-4.75 else(.13 if abs(z+4.6)<.11 or abs(z-3.8)<.11 else .005);y=y if z<3.9 else s.hh(x,z)
            if z<-7.2:y=s.hh(x,z)
            g=r.uniform(.035,.085);s.fix.append((lv[r.integers(4)],xf(W(x,y+.012,z),r.uniform(0,6),KS*g),(1,1,1)))
        s.fix_=[];s.P=[p for p in s.PL];lm=[*W(5.6,5.6,-9.4)];s.P.append([*lm,.185,.124,.064,.012,*(lambda d:d/np.linalg.norm(d))(np.array(W(0,.9,-5.6))-lm),.62])
        s.P.append([*W(-9,10,-15),.030,.046,.088,.08,0,-1,0,-2]);s.P.append([*W(-5,7,9),.030,.040,.070,.05,0,-1,0,-2])
    def light(s):a=np.array(s.P,F);lib.setpl(len(s.P),fp(a),ct.c_float(.045));s.PA=a
_mt={}
def lib_mat(i):return _mt.get(i,0)
import desert
CAMP=lambda S:lk(np.array(S.W(.15,1.05,-10.6)),S.W(.05,1.27,-5.6));FO=1560.;OS=1.05
def sky(W,Hh):
    y=np.linspace(0,1,Hh,dtype=F)[:,None,None];a,b,c_=np.array([.115,.060,.030],F),np.array([.250,.140,.080],F),np.array([.300,.225,.190],F);im=np.where(y<.32,a+(b-a)*(y/.32),b+(c_-b)*np.clip((y-.32)/.22,0,1));im=np.repeat(im,W,1).astype(F);r=np.random.default_rng(4);k=W/1920
    n=cv2.GaussianBlur(r.normal(0,1,(54,96)).astype(F),(0,0),5);n=cv2.resize((n-n.min())/np.ptp(n),(W,Hh),interpolation=cv2.INTER_CUBIC)[...,None];im=im*(1+.35*np.clip(n-.5,0,1))+np.array([.10,.075,.06],F)*np.clip(n-.55,0,1)
    for _ in range(150):x,y_=r.uniform(0,W),r.uniform(0,Hh*.45);cv2.circle(im,(int(x*8),int(y_*8)),max(4,int(r.uniform(.5,1.5)*k*8)),(np.array([.75,.70,.62])*r.uniform(.35,1)).tolist(),-1,cv2.LINE_AA,3)
    mx,my=330*k,150*k;glow(im,mx,my,210*k,(.55,.45,.36),.45);yy,xx=np.mgrid[0:Hh,0:W].astype(F);D=lambda x,y,q:np.clip(q-np.hypot(xx-x,yy-y)+.5,0,1);a_=(D(mx,my,44*k)*(1-D(mx-19*k,my-9*k,39*k)))[...,None];return im*(1-a_)+np.array([.70,.84,.90],F)*a_
def bake(W,q=(110,16)):
    S=Street();Hh=W*9//16;c=np.array(CAMP(S),F);f=FO/OS*W/1920;S.draw([]);lib.clear_cards();S.light();im=np.zeros((Hh,W,3),F);t0=time.time();lib.gi(W//3,Hh//3,fp(c),ct.c_float(f/3),q[0],None);lib.shoot_room(W,Hh,fp(c),ct.c_float(f),q[1],ct.c_float(.0010),ct.c_float(.30),None,fp(im));mt=np.zeros((Hh,W),F);lib.matmap(W,Hh,fp(c),ct.c_float(f),fp(mt));m=cv2.GaussianBlur((mt<0).astype(F),(0,0),.7)[...,None]
    np.savez_compressed('st_bg.npz',im=im.astype(np.float16),m=m.astype(np.float16));print('底图 %.0fs'%(time.time()-t0),flush=True);return S
def bgimg(W):
    d=np.load('st_bg.npz');im,m=d['im'].astype(F),d['m'].astype(F).reshape(d['im'].shape[:2]+(1,));Hh=im.shape[0];ev=1.35;b=im[...,::-1]*ev;fl=film(im[...,::-1],ev);br=np.clip(b-.9,0,5);h4,w4=Hh//4,im.shape[1]//4;q=cv2.resize(br*(1-m),(w4,h4),interpolation=cv2.INTER_AREA);gl=sum(cv2.GaussianBlur(q,(0,0),w4*s_)*g for s_,g in((.005,.5),(.02,.5),(.07,.4)));o=fl*(1-m)+sky(im.shape[1],Hh)*m;o=1-(1-np.clip(o,0,1))*(1-np.clip(cv2.resize(gl,(im.shape[1],Hh))*.6,0,1));return o.astype(F) if im.shape[1]==W else cv2.resize(o.astype(F),(W,W*9//16),interpolation=cv2.INTER_AREA)
# ---------- 戏 ----------
V=2.7;T0=1.15
run=lambda x0,x1,d:(lambda t:(x0+(x1-x0)*min(1.,max(0.,(t-d)/T0))+0.,0.))
def hop(px,J):
    def f(t):
        x,_=px(t);u=0.
        for a,d,h in J:
            q=(t-a)/d
            if 0<q<1:u=max(u,h*4*q*(1-q))
        return x,u
    return f
KN=[(0,dict(psi=24,lean=.16,mo=.25,sm=-.2,aR=-.7,eR=-.7,aL=1.25,eL=.1,br=.3)),
 (1.12,dict(lean=-.22,sq=.93,hy=6,bend=-10)),(1.42,dict(lean=.02,sq=1.,hy=0,bend=0,mo=0,aL=.2,aR=-.3,eR=-.5,psi=6)),(1.62,dict(psi=0,eo=0)),(1.74,dict(eo=1,psi=14,pitch=.1,sm=-.2)),
 (2.95,dict(psi=16,br=-.2,ba=.4,mo=0)),(3.15,dict(aR=-1.5,eR=-2.0,mo=.3,mw=.55,sm=.1,lean=.12,bend=6)),(3.75,dict(mo=0,aR=-1.1,eR=-1.9)),
 (3.95,dict(psi=-20,lx=-2,br=.4,ba=0,lean=.0)),(4.55,dict(psi=20,lx=1,lean=.20,bend=12,aR=-1.35,eR=-1.2,pitch=.1)),
 (4.8,dict(mo=.45,mw=.8)),(4.98,dict(mo=.12)),(5.14,dict(mo=.5)),(5.32,dict(mo=.15)),(5.5,dict(mo=.42)),(5.7,dict(mo=.1)),(5.85,dict(mo=.4,aR=-.6,eR=-.6,pitch=-.6)),(6.1,dict(mo=.1)),(6.3,dict(mo=0,es=1.12,br=.6,pitch=0)),(7.6,dict(psi=-16,lean=0,bend=0,aR=-.2,sm=-.5,lx=-2,es=1.2,br=.8))]
KX=[(0,dict(psi=16,lean=-.16,mo=.5,sm=-.4,aR=-1.5,eR=-.05,aL=1.3,eL=.5,es=1.1,br=.5,bend=-8)),
 (1.20,dict(lean=.30,sq=.92,hy=7)),(1.50,dict(lean=-.05,sq=1.02,hy=0,aR=-.2,aL=.2,eR=-.3,mo=0,bend=0,es=1.)),
 (1.72,dict(ba=.8,br=-.2,psi=18)),(1.86,dict(aR=-1.25,eR=-.9,aL=1.0,eL=.8,mo=.7,mw=1.1,sm=-.5,sq=.95,bend=-7)),(2.0,dict(sq=1.05,mo=.3)),(2.14,dict(mo=.75,aR=-1.55,aL=1.35,sq=.96)),(2.32,dict(mo=.3,sq=1.03)),(2.46,dict(mo=.7,aR=-1.1,aL=.9,tilt=.08)),(2.66,dict(mo=.25)),(2.8,dict(mo=.6,tilt=-.06)),(3.0,dict(mo=0,sq=1.,tilt=0)),
 (3.3,dict(aR=-.2,eR=-.4,aL=.1,eL=-.3,ba=0,br=.3,mo=0,sm=-.2,bend=0)),(4.2,dict(tilt=-.12,psi=22)),(4.75,dict(lean=.12,bend=6,tilt=.08,pitch=.0)),
 (5.9,dict(pitch=-.9,ly=2,tilt=0)),(6.35,dict(pitch=0,ly=0,es=1.0,eo=0)),(6.45,dict(eo=1)),
 (6.62,dict(hy=14,sq=.90,lean=0,bend=0)),(6.80,dict(hy=-3,sq=1.13,es=1.38,br=1.,mo=.85,mw=.75,sm=-.8,aR=-2.4,aL=2.3,eR=-.3,eL=.3,bend=-6)),(7.18,dict(hy=14,sq=.90)),(7.38,dict(hy=2,sq=1.,aR=-1.3,eR=-2.0,aL=1.1,eL=1.9,mo=.35,mw=.6,es=1.3)),(7.7,dict(psi=-18,lx=-2))]+[(7.75+.07*i,dict(hx=1.5*(-1)**i)) for i in range(16)]
g_=lambda t:(V*min(t,T0),1-ez((t-T0+.02)/.12))
AN=Actor('nai',KN,T_,run(-3.3,.62,0.),g_);AX=Actor('xz',KX,T_,hop(run(-4.55,-.62,.05),[(6.80,.38,.16)]),g_)
CUE=[] if os.environ.get('NOSUB') else []
_S=[None,None]
def frame(i,W=1920):
    t=i/FPS
    if _S[0] is None:_S[0]=Street();_S[0].light();_S[1]={}
    S=_S[0];Hh=W*9//16;k=W/1920
    if W not in _S[1]:_S[1][W]=bgimg(W)
    c=np.array(CAMP(S),F);f=FO/OS*k;S.draw([]);S.light();lib.clear_cards();sea._rl.clear();yw=float(c[3]);ft=[]
    for a,w,z,fl,H_ in((AX,'xz',-5.55,0,None),(AN,'nai',-5.75,1 if t>1.60 else 0,cast375.cai)):
        s=a.at(t);x=s['X'];im=draw(s,w,holdL=H_,fL='fist' if H_ else 'open',sc=3.2 if W>1200 else 1.7);q=relight(im,fl,1.,head_px(s,3.2 if W>1200 else 1.7));h,wd=q.shape[:2];g=KS*1.16;p=np.array(S.W(x,.15+s['up'],z));lib.add_card(wd,h,fp(q),fp(np.array(p-[0,.0006,0],F)),ct.c_float(figs.CW*K*g),ct.c_float(figs.CH*K*g),ct.c_float((figs.CH-figs.FY)*K*g),fl,ct.c_float(yw));ft.append((x,z,s['up']))
    B=_S[1][W].copy();sh=np.ones((Hh,W,3),F);lib.shpl(W,Hh,fp(c),ct.c_float(f),ct.c_float(.10),fp(sh));sh=cv2.GaussianBlur(sh,(0,0),1.6*k)[...,::-1];B=B*(.12+.88*np.clip(sh,0,1)**.92)
    for x,z,u in ft:
        X,Y,sc=pj(S.W(x,.155,z),c,f,W,Hh);sc*=KS;yy,xx=np.ogrid[0:Hh,0:W];m=np.exp(-(((xx-X)/(sc*.30))**2+((yy-Y)/(sc*.055))**2)*1.2)*.6*max(0,1-u*4);B*=(1-m[...,None]).astype(F)
    cq=np.zeros((Hh,W,4),F);lib.cardimg(W,Hh,fp(c),ct.c_float(f),3,fp(cq));a=cq[...,3:];im=B*(1-a)+cq[...,[2,1,0]]*1.04
    for x,d in((-.62,0),(.62,.9)): # 哈气
        for n in range(6):
            t0=1.9+d+n*.92;v=(t-t0)/1.0
            if 0<v<1 and t>1.8:
                X,Y,sc=pj(S.W(x+(.42 if d==0 else -.42),1.02,-5.9),c,f,W,Hh);sc*=KS;s_=1 if d==0 else -1
                for j in range(4):blob(im,X+s_*sc*(.10+.38*v+.05*j),Y-sc*(.16*v+.03*j),sc*(.05+.13*v),n+j,(.95,.88,.82),.13*(1-v)*min(1,v*6),j+v)
    z_=1+.05*ez((t-2.6)/3.2);M=cv2.getRotationMatrix2D((W/2,Hh*.56),.10*math.sin(t*.8),OS*z_);M[:,2]+=[3*k*math.sin(t*1.1),2*k*math.sin(t*1.6)];j=(max(0,math.exp(-max(0,t-7.18)*9))*(t>7.18))*5*k;M[1,2]+=j*math.sin(t*70);im=cv2.warpAffine(im,M,(W,Hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    yy,xx=np.mgrid[-1:1:Hh*1j,-1:1:W*1j].astype(F);im=im*(1-.22*np.clip(xx*xx*.7+yy*yy*.6-.25,0,1))[...,None];im=grain(im,i,.006);u=(im*255+.5).astype(np.uint8);pov.CUE=CUE;return u if os.environ.get('NOSUB') else pov.cue(u,t)
import pov
if __name__=='__main__':
    for n in dir(desert):pass
    if sys.argv[1]=='bg':W=int(1920*float(sys.argv[2]))//2*2;bake(W,(40,6) if W<1200 else (120,26))
    elif sys.argv[1]=='at':
        W=int(1920*float(sys.argv[3]))//2*2;I=[]
        for t in sys.argv[4:]:t0=time.time();I.append(frame(round(float(t)*25),W).copy());print(t,'%.1fs'%(time.time()-t0),flush=True)
        w=3 if len(I)>1 else 1;I+=[I[0]*0]*(-len(I)%w);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[j:j+w]) for j in range(0,len(I),w)]),[1,92])
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close();assert p.wait()==0
