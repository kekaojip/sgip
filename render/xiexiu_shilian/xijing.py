# -*- coding: utf-8 -*-
"""精细版溪边：XC 早晨、XD 傍晚。清水看得见底、圆溪石、带土的草岸、一棵垂柳、一块长青苔的大石头。站人的地方 z 5.3 到 7.2，地面高 dg(x,z)"""
import math,numpy as np
import real,setsyr,real3d as R3
from changjing import reg
from real3d import B,M,part,gridT,tube,sph,tuftm,noise3,E,H,curve
RN=np.random.default_rng
XW=-.13
def xiz(x): return 4.15+.38*np.sin(np.asarray(x)*.55+.6)+.16*np.sin(np.asarray(x)*1.3)
def bw(x): return (.97+.12*np.sin(np.asarray(x)*.9+2))*.83 # 水面半宽
def dg(x,z):
    x,z=np.asarray(x,float),np.asarray(z,float); d=np.abs(z-xiz(x)); w=.62+.12*np.sin(x*.9+2); ch=-.42*np.clip(1-(d/(w+.35))**2,0,1)
    far=np.clip((z-10.5)/17,0,1)**1.5*3.0+np.clip((np.abs(x)-6.5)/14,0,1)**1.5*4.2; return ch+(.030*np.sin(x*1.7+z*1.1)+.020*np.sin(x*3.9-z*2.7))*np.clip(d-.9,0,1)+far
def luan(seed,sc=(1.2,.72,1.)): # 溪水磨圆的石头
    a=np.linspace(0,np.pi,40)[:,None];b=np.linspace(0,2*np.pi,56,endpoint=False)[None];V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3); r=RN(40+seed)
    for _ in range(5): n=r.normal(0,1,3);n/=np.linalg.norm(n);q=V@n-r.uniform(.62,.86);V=V-(np.where(q>0,q*.72,0))[:,None]*n
    V=V*(1+.13*noise3(V*1.1+seed*3.1,seed,3)+.02*noise3(V*5,seed+4,3))[:,None]; return part(V*np.array(sc),gridT(40,56,True),(1,1,1))
def ye_(P0,D,S,L,W,col,r,up=.35): # 一片片真叶子：叶柄、两侧、叶尖，中间对折一点
    n=len(P0); N0=np.cross(S,D); N0/=np.linalg.norm(N0,axis=1,keepdims=True)+1e-9; N0*=np.sign(N0[:,1:2]+1e-9); L=L[:,None]; W=W[:,None]
    q=[P0,P0+D*L*.38+S*W+N0*W*up,P0+D*L*.42,P0+D*L*.38-S*W+N0*W*up,P0+D*L]; V=np.stack(q,1).reshape(-1,3); i=np.arange(n)[:,None]*5; T=np.concatenate([i+[0,1,2],i+[1,4,2],i+[0,2,3],i+[2,4,3]]); C=np.ones((5*n,4)); C[:,:3]=np.repeat(col,5,0); C[2::5,:3]*=1.18; return V,np.repeat(N0,5,0),C,T.astype(np.int32)
def cong(seed,cols,n=5200,l=(.05,.085),w=.30,fl=.72): # 一团树叶
    r=RN(seed); c=r.normal(0,1,(n,3)); c/=np.linalg.norm(c,axis=1,keepdims=True); c*=(r.random((n,1))**.38)*[1,fl,1]*(1+.22*noise3(c*2.2,seed,3))[:,None]; D=c*[.7,.25,.7]+r.normal(0,.55,(n,3))+[0,-.12,0]; D/=np.linalg.norm(D,axis=1,keepdims=True); S=np.cross(D,r.normal(0,.35,(n,3))+[0,1,0]); S/=np.linalg.norm(S,axis=1,keepdims=True)
    K=np.array([H(k) for k in cols]); k=K[r.integers(0,len(K),n)]*(.62+.42*r.random((n,1))+.34*np.clip(c[:,1:2]/fl,-.7,1)); L=r.uniform(*l,n); V,N,C,T=ye_(c,D,S,L,L*w,k,r); N=N*.55+np.repeat(c/(np.linalg.norm(c,axis=1,keepdims=True)+1e-6),5,0)*.75; N/=np.linalg.norm(N,axis=1,keepdims=True); return V,N,C,T
def liu(b,x,z,s,y=0.,flip=1): # 垂柳
    P=[(0,-.3,0),(.16*flip,.9,.03),(.05*flip,1.9,.0),(.34*flip,2.9,-.05),(.52*flip,3.7,0)]; b.put(M(('liut',flip),lambda:tube(P,[.36,.27,.23,.17,.10],(1,1,1),18,80),48),(x,y,z),0,s,tint=H('#8a6a50')); r=RN(77); TP=[]
    for i in range(13):
        a=i*2.4+.5; h0=2.3+.11*i; l=r.uniform(1.0,1.9); c=np.array([(.2+.10*i*.3)*flip,h0,0.]); t=c+[math.cos(a)*l,r.uniform(.9,1.5),math.sin(a)*l]; m=(c+t)/2+[0,.32,0]; b.put(M(('liub',i,flip),lambda:tube([c,m,t],[.10,.06,.022],(1,1,1),8,20),48),(x,y,z),0,s,tint=H('#76583f')); TP+=[c+(t-c)*u+[0,.30*math.sin(math.pi*u),0] for u in(.5,.75,1.)]
    def tiao(): # 柳条：先往外拱，再垂下来
        V=[];N=[];C=[];T=[];o=0;g=np.array([H('#5f8f34'),H('#86b04a'),H('#a9c862'),H('#4c7a30')])
        for j in range(250):
            p=np.array(TP[j%len(TP)])+r.normal(0,.10,3); a=r.uniform(0,6.28); ou=r.uniform(.25,.75); ln=r.uniform(1.2,2.7); u=np.linspace(0,1,40)[:,None]; d=np.array([math.cos(a),0,math.sin(a)]); X=p+d*ou*(1-(1-u)**2.2)+np.array([0,1.,0])*(.22*np.sin(np.pi*np.clip(u*2.6,0,1))-ln*u**1.35)+.03*np.sin(u*9+j)*[1,0,1]
            t_=tube([tuple(q) for q in X[::6]],[.008]*len(X[::6]),H('#7a8a3c'),4,24); 
            for Z,lst in zip(t_[:3],(V,N,C)): lst.append(Z)
            T.append(t_[3]+o); o+=len(t_[0]); n=62; uu=np.sort(r.random(n))*.97+.03; q=np.stack([np.interp(uu,u[:,0],X[:,i]) for i in range(3)],1); sd=np.where(np.arange(n)%2,1,-1)[:,None]; an=r.uniform(0,6.28,n); s0=np.stack([np.cos(an),0*an,np.sin(an)],1)*sd; D=s0*.55+[0,-1.,0]; D/=np.linalg.norm(D,axis=1,keepdims=True); S=np.cross(D,np.stack([np.cos(an+1.2),0*an+.2,np.sin(an+1.2)],1)); S/=np.linalg.norm(S,axis=1,keepdims=True); k=g[r.integers(0,4,n)]*(.75+.5*r.random((n,1))); L=r.uniform(.085,.14,n); v,nn,cc,tt=ye_(q,D,S,L,L*.13,k,r,.2); nn=nn*.6+np.repeat(d[None]*.5+[0,.45,0],len(nn),0); nn/=np.linalg.norm(nn,axis=1,keepdims=True); V.append(v);N.append(nn);C.append(cc);T.append(tt+o);o+=len(v)
        return np.concatenate(V),np.concatenate(N),np.concatenate(C),np.concatenate(T).astype(np.int32)
    b.put(M(('liuy',flip),tiao,47),(x,y,z),0,s)
def hua(col,mid,n=5): # 小野花：细杆、花瓣、花心
    def f():
        a=np.arange(n)*2*np.pi/n; D=np.stack([np.cos(a),0*a+.28,np.sin(a)],1); S=np.stack([-np.sin(a),0*a,np.cos(a)],1); P0=np.tile([0,1.,0],(n,1)); q=ye_(P0,D,S,np.full(n,.21),np.full(n,.075),np.tile(H(col),(n,1)),None,.25); st=tube([(0,0,0),(.05,.5,.02),(0,1.,0)],[.012,.010,.008],H('#5f8a34'),5,10); h=sph(8,10,sc=(.055,.035,.055)); h=(h[0]+[0,1.02,0],h[1],np.concatenate([np.tile(H(mid),(len(h[0]),1)),np.ones((len(h[0]),1))],1),h[3]); lv=ye_(np.array([[.03,.25,.01],[.04,.4,.02]]),np.array([[.8,.5,.2],[-.8,.5,-.2]]),np.array([[-.2,0,.9],[.2,0,.9]]),np.array([.30,.26]),np.array([.05,.045]),np.tile(H('#6a9a3a'),(2,1)),None)
        L=[q,st,h,lv]; o=np.cumsum([0]+[len(k[0]) for k in L]); return tuple(np.concatenate([k[i] for k in L]) for i in range(3))+(np.concatenate([k[3]+o[i] for i,k in enumerate(L)]).astype(np.int32),)
    return f
def jue(seed): # 蕨叶一丛
    r=RN(seed); Q=[]
    for i in range(11):
        a=i*2*math.pi/11+r.uniform(-.2,.2); l=r.uniform(.7,1.); u=np.linspace(.08,1,22); d=np.array([math.cos(a),0,math.sin(a)]); p=d*(u*l*.85)[:,None]+np.array([0,1,0])*(l*.95*np.sin(u*2.25))[:,None]*.80; D=np.gradient(p,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); S=np.cross(D,[0,1.,0]); S/=np.linalg.norm(S,axis=1,keepdims=True)
        for s in(-1,1): L=.22*np.sin(np.pi*np.clip(u*.86+.12,0,1))+.02; dd=S*s*.92+D*.42; dd/=np.linalg.norm(dd,axis=1,keepdims=True); Q.append(ye_(p,dd,D,L,L*.18,np.tile(H('#6f9f3e'),(22,1))*(.7+.5*u[:,None]),r,.1))
    o=np.cumsum([0]+[len(k[0]) for k in Q]); return tuple(np.concatenate([k[i] for k in Q]) for i in range(3))+(np.concatenate([k[3]+o[i] for i,k in enumerate(Q)]).astype(np.int32),)
GG=(('#3f6f2c','#6f9a3c','#2f5a28','#87ab48'),('#5a8a34','#8fae48','#3f6a2a','#a8bf5c'))
def shu(b,x,z,s,sd,y): # 阔叶树：枝上一团团细叶：枝上一团团细叶
    P=[(0,-.3,0),(.12,1.2,0),(-.08,2.5,.08),(.10,3.6,0)]; b.put(M('kt',lambda:tube(P,[.25,.19,.15,.09],(1,1,1),14,50),48),(x,y,z),sd,s,tint=H('#7a5c48')); q=RN(sd+5)
    for i in range(13): a=i*2.4+sd; h=2.9+.22*i; l=1.6*math.sqrt(max(.08,1-((h-4.1)/1.9)**2)); p=np.array([math.cos(a)*l,h,math.sin(a)*l]); b.put(M(('kb',i%5),lambda:tube([(0,2.,0),(p+[0,2.2,0])/2,p],[.07,.045,.018],(1,1,1),8,14),48),(x,y,z),0,s,tint=H('#6b5040')); G1,G2=GG; b.put(M(('ky',i%4),lambda i=i:cong(190+i%4,(G1,G2)[i%2],5200,(.055,.09)),47),(x+p[0]*s,y+p[1]*s,z+p[2]*s),q.uniform(0,6),1.02*s)
def yanse(): return H('#8e8a7c'),H('#a39a86'),H('#7c7f78'),H('#b0a08a')
def ping(b,x,y,z,k=1.,c='#e8efe8',s='#c4301f'): # 小瓷药瓶，红布塞
    b.put(M('pin1',lambda:lun([(.001,0),(.052,0),(.074,.03),(.080,.075),(.066,.12),(.034,.15),(.026,.175),(.034,.195),(.001,.196)]),50),(x,y,z),0,k,tint=H(c)); b.put(M('pin2',lambda:sph(14,20,sc=(1,.7,1)),57),(x,y+.208*k,z),0,.034*k,tint=H(s))
def lun(P,n=48,m=60): # 顺滑的旋转体
    from scipy.interpolate import PchipInterpolator
    P=np.array(P,float); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]); u=np.linspace(0,s[-1],m); return R3.cylm(0,0,0,n,[(float(a),float(b)) for a,b in zip(PchipInterpolator(s,P[:,0])(u),PchipInterpolator(s,P[:,1])(u))],False)
PS=(2.86,6.16) # 平石中心，石面高 PH
PH=.335
def gu(yao=False):
    b=B(); r=RN(8)
    n,m=560,620; q=np.linspace(0,1,n); zz=-4+70*q**2.3; u=np.linspace(-1,1,m); xx=np.sign(u)*np.abs(u)**1.8*62; X,Z=np.meshgrid(xx,zz); nz=noise3(np.stack([X*.10,Z*.10,0*X+3],-1).reshape(-1,3),5,4).reshape(X.shape); Y=dg(X,Z)+nz*np.clip((Z-10)/14,0,1)*2.0
    V=np.stack([X,Y,Z],-1); T=gridT(n,m); a,b_,c=V.reshape(-1,3)[T[0]]; T=T if np.cross(b_-a,c-a)[1]>0 else T[:,[0,2,1]]; gx=np.gradient(Y,axis=1)/np.gradient(X,axis=1); gz=np.gradient(Y,axis=0)/np.gradient(Z,axis=0); N=np.stack([-gx,np.ones_like(gx),-gz],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    ed=np.abs(Z-xiz(X))-bw(X); ms=np.clip(1-(ed-.02)/.62,0,1)*np.clip((9-np.abs(X))/3,.0,1)**.3; g=part(V.reshape(-1,3),T,(1,1,1),N=N.reshape(-1,3)); g[2][:,3]=ms.reshape(-1); b.put(M('gudi2',lambda:g,62))
    def shui_():
        s=np.linspace(-26,26,520); t=np.linspace(-1.05,1.05,30); Q=np.stack([np.repeat(s[:,None],30,1),np.zeros((520,30)),xiz(s)[:,None]+t[None]],-1).reshape(-1,3); TT=gridT(520,30); a,b1,c=Q[TT[0]]; TT=TT if np.cross(b1-a,c-a)[1]>0 else TT[:,[0,2,1]]; CC=np.ones((len(Q),4)); CC[:,3]=.45; return Q,np.tile([0,1.,0],(len(Q),1)),CC,TT.astype(np.int32)
    b.put(M('xishui2',shui_,61),(0,XW,0)); K=yanse()
    def shi(x,z,k,dy=.18,i=None,t=None): b.put(M(('ln',(i if i is not None else int(r.integers(8)))),(lambda j:lambda:luan(j))(i if i is not None else 0),41),(x,float(dg(x,z))+k*dy,z),r.uniform(0,6),k,tint=np.array(K[r.integers(4)] if t is None else t)*r.uniform(.85,1.2))
    for j in range(8): M(('ln',j),lambda j=j:luan(j),41)
    zhan=lambda x,z:abs(x)<1.9 and 5.15<z<7.0 # 站人的地方别挡
    for i in range(1500): # 岸边碎石子
        x=r.uniform(-7.5,7.5)**1; s=r.choice([-1,1]); z=float(xiz(x))+s*(float(bw(x))+r.normal(.06,.13)); k=r.uniform(.012,.040); shi(x,z,k,.35)
    for i in range(190): # 大一点的溪石
        x=r.uniform(-8,8); s=r.choice([-1,1]); z=float(xiz(x))+s*(float(bw(x))+r.normal(.0,.14)); k=r.uniform(.05,.13)
        if s<0 and abs(x)<2.2 and k>.09: continue
        if s>0 and -.4<x<2.2 and k>.055: continue # 躺着的人影子落在这儿
        shi(x,z,k)
    for x,dz,k in ((-1.75,-.10,.17),(-1.42,.12,.11),(1.95,.05,.19),(2.32,-.18,.13),(.62,-.32,.085),(-3.1,.2,.22),(3.6,.0,.24)): shi(x,float(xiz(x))+dz,k,1.5 if k<.12 else 1.15) # 水里露头的石头
    for x,z,k,yw in ((2.75,6.75,.62,.4),(2.18,6.98,.24,3.),(-3.75,6.5,.34,.8),(-3.3,6.15,.17,2.2),(4.6,7.9,.8,.2)): b.put(M(('ln',3 if k>.5 else 5),lambda:luan(3),41),(x,float(dg(x,z))+k*.34,z),yw,k,tint=np.array(H('#a89f8c'))) # 大石头
    b.put(M('pshi',lambda:luan(6,(1.,.30,.52)),41),(PS[0],float(dg(*PS))+.10,PS[1]),.05,.98,tint=np.array(H('#b2a893')))
    if yao: # 平石上留的药瓶和纸条
        for u,v,c in ((-.30,.02,'#e8efe8'),(-.12,-.06,'#a9cfc4'),(.05,.03,'#e8efe8')): ping(b,PS[0]+u+(.42 if yao==2 else 0),PH+.02,PS[1]+v,1.25,c)
        yao==1 and R3.box(b,PS[0]+.20,PS[0]+.48,PH+.012,PH+.02,PS[1]-.14,PS[1]+.06,57,'#fbf4e0',.002,.25)
    cc=(('#4f7a2e','#9cb84e'),('#3f6f2c','#86aa44'),('#6a8a34','#b8c460'))
    for i in range(5200): # 细草皮，铺满
        x,z=r.uniform(-7,7),r.uniform(4.6,11.5); ed=abs(z-float(xiz(x)))-float(bw(x))
        if ed<.16+.25*r.rand() if hasattr(r,'rand') else ed<.16+.25*r.random(): continue
        if zhan(x,z) and r.random()<.35: continue
        i3=int(r.integers(3)); b.put(M(('cp',i%5,i3),lambda i=i,i3=i3:tuftm(20+i%5,46,.15,cc[i3]),47),(x,float(dg(x,z))-.012,z),r.uniform(0,6),r.uniform(.45,.95)*(.62 if zhan(x,z) else 1.))
    for i in range(1500): # 高一点的草
        x,z=r.uniform(-9,9),r.uniform(1.2,14); ed=abs(z-float(xiz(x)))-float(bw(x))
        if ed<.10 or (abs(x)<2.2 and 4.9<z<7.4) or (z<3.4 and abs(x)<2.4): continue
        i3=int(r.integers(3)); b.put(M(('tfg2',i%4,i3),lambda i=i,i3=i3:tuftm(i%4,80,.24,cc[i3]),47),(x,float(dg(x,z))-.02,z),r.uniform(0,6),r.uniform(.5,1.25))
    for i in range(60): # 芦苇
        x=r.uniform(-8,8); s=r.choice([-1,1]); z=float(xiz(x))+s*(float(bw(x))+r.uniform(-.02,.16))
        if abs(x)<2.7 or (s>0 and x>0 and x<4.6): continue
        b.put(M(('luw',i%4),lambda i=i:tuftm(10+i%4,60,.24,('#5f8a34','#c2b45c')),47),(x,float(dg(x,z))-.02,z),r.uniform(0,6),r.uniform(1.6,2.6),sy=r.uniform(2.4,4.0))
    HU=(('#f7f3ea','#f0bc3c'),('#f4c542','#c4782a'),('#e98fae','#f6dc7a'),('#8f9fe0','#f6e27a'))
    for i in range(150):
        cx=(-2.9,-2.2,2.3,3.1,1.2,-.9,4.4,-4.6)[i%8]; cz=(5.6,7.4,5.5,7.9,8.2,8.0,6.4,7.6)[i%8]; x,z=cx+r.normal(0,.42),cz+r.normal(0,.36)
        if zhan(x,z) or abs(z-float(xiz(x)))<float(bw(x))+.15: continue
        j=(i%8)%4 if r.random()<.8 else int(r.integers(4)); b.put(M(('hu2',j),hua(*HU[j]),47),(x,float(dg(x,z))-.01,z),r.uniform(0,6),r.uniform(.13,.24),(r.normal(0,.12),r.normal(0,.12)))
    for x,z,k in ((-2.75,6.9,.44),(3.05,7.35,.46),(2.15,7.5,.32),(-3.5,7.3,.5),(-4.3,6.2,.4),(4.1,6.6,.42),(2.5,5.75,.24),(-2.6,5.45,.25)): b.put(M(('jue',int(k*100)%3),lambda k=k:jue(int(k*100)%3),47),(x,float(dg(x,z))-.02,z),r.uniform(0,6),k*.72,(0,0),(1,1,1),k*1.25)
    G1,G2=('#3f6f2c','#6f9a3c','#2f5a28','#87ab48'),('#5a8a34','#8fae48','#3f6a2a','#a8bf5c')
    for i in range(100): # 灌木
        x,z=r.uniform(-17,17),r.uniform(9.4,27)
        if z<10.5 and abs(x)<1.6: continue
        b.put(M(('gm2',i%4),lambda i=i:cong(170+i%4,(G1,G2)[i%2],3600,(.10,.16)),47),(x,float(dg(x,z))+.20,z),r.uniform(0,6),r.uniform(.40,.95))
    for i in range(700):
        x,z=r.uniform(-18,18),r.uniform(11,26); i3=int(r.integers(3)); b.put(M(('tfg2',i%4,i3),lambda i=i,i3=i3:tuftm(i%4,80,.24,cc[i3]),47),(x,float(dg(x,z))+.05,z),r.uniform(0,6),r.uniform(1.,2.2))
    liu(b,-3.35,8.35,1.0,float(dg(-3.35,8.35)))
    kuo=lambda x,z,s,sd:shu(b,x,z,s,sd,float(dg(x,z)))
    for i,(x,z,s) in enumerate(((5.3,10.4,.95),(-8.3,12.8,1.1),(9.3,14.,1.15),(3.6,17.5,1.1),(-4.6,19,1.15),(-13,18,1.2),(13.5,20,1.25))): kuo(x,z,s,i)
    for i,(x,z,s) in enumerate(((-6.4,15.5,1.1),(7.2,19,1.15),(-1.8,24,1.2),(1.6,27,1.2),(-17,25,1.3),(17,27,1.3))): R3.pine(b,x,z,s,i,float(dg(x,z))+.1,1 if x<0 else -1)
    for i,(x,z,w,k,y) in enumerate(((-40,74,7.,1.0,-6),(-18,92,8.,1.05,-6),(10,84,7.,1.25,-6),(34,78,7.6,.95,-6),(58,96,9.,1.05,-6),(-66,100,10.,1.,-6),(-4,120,9.,1.3,-6))): b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,y,z),i*1.9,w,sy=w*k)
    return b
XCL=dict(setsyr.PKN); reg('XC',gu,'XCL',E((.66,.52,-.50),(4.5,3.75,2.75),'#2f7cc0','#7cc0e2','#d9ece8','#fff2d2','#dcebe6',fogd=.0066,ctop=-60.,cden=0.,expo=.98,sk=.98,gk=.5,cl=1.),XCL,real.DAYL,.60)
XDL=dict(setsyr.PKN); reg('XD',gu,'XDL',E((-.70,.38,-.50),(5.0,3.35,1.95),'#4a80b8','#a8c4cc','#f4dcae','#ffd490','#eedcb8',fogd=.0066,ctop=-60.,cden=0.,expo=1.0,sk=.90,gk=.9,cl=1.),XDL,((.60,.62,.65),(.18,.34,.47),(.12,.22,.32),None),.60)
XEL=dict(setsyr.PKN); reg('XE',lambda:gu(True),'XEL',E((.72,.30,-.52),(4.7,3.5,2.35),'#5a8cc0','#b4cede','#f2e4cc','#ffe2b0','#e8e4d8',fogd=.012,ctop=-60.,cden=0.,expo=.98,sk=.92,gk=.8,cl=1.),XEL,((.60,.64,.68),(.20,.34,.44),(.14,.24,.32),None),.58) # 清早有雾，平石上留着药瓶
XFL=dict(setsyr.PKN); reg('XF',lambda:gu(2),'XFL',R3.LITS['XEL'],XFL,((.60,.64,.68),(.20,.34,.44),(.14,.24,.32),None),.58) # 纸条已经拿在他手里
