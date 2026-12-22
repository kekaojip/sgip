# -*- coding: utf-8 -*-
"""沙盘还原 · 375 路末班车。python3 bus.py 前缀 比例 机位…  A 俯看沙盒 B 上车那一下"""
import sys
from room import *
import room
def rbox(c,s,r,col,m=5): # 圆角盒
    c,s=np.array(c,float),np.array(s,float);r=min(r,s.min()*.999);a=np.tan(np.linspace(0,np.pi/4,m));VV=[];NN=[];TT=[];k=0
    ax_=[np.r_[-(s[i]-r)-r*a[::-1],(s[i]-r)+r*a] for i in range(3)]
    for ax in range(3):
        u,v=(ax+1)%3,(ax+2)%3
        for q in(-1,1):
            A,B=np.meshgrid(ax_[u],ax_[v],indexing='ij');P=np.zeros((A.size,3));P[:,ax]=q*s[ax];P[:,u]=A.ravel();P[:,v]=B.ravel();I=np.clip(P,-(s-r),s-r);N=P-I;N/=np.linalg.norm(N,axis=1,keepdims=True);VV.append(I+N*r+c);NN.append(N);nu,nv=A.shape;i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing='ij');b=(i*nv+j).ravel()+k;TT.append(np.concatenate([np.stack([b,b+nv,b+nv+1],1),np.stack([b,b+nv+1,b+1],1)]));k+=len(P)
    V=np.concatenate(VV);C=np.ones((len(V),4));C[:,:3]=hx_(col);return V,np.concatenate(NN),C,np.concatenate(TT).astype(np.int32)
def cone(p,q,a,b,col,n=8,cap=True): # 圆柱、圆锥
    p,q=np.array(p,float),np.array(q,float);d=q-p;L_=np.linalg.norm(d);d/=L_;x=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]);x/=np.linalg.norm(x);y=np.cross(d,x);t=np.linspace(0,2*np.pi,n,endpoint=False);R=np.cos(t)[:,None]*x+np.sin(t)[:,None]*y;V=[p+R*a,q+R*b];N=[R,R];i=np.arange(n);j=(i+1)%n;T=[np.stack([i,j,j+n],1),np.stack([i,j+n,i+n],1)];k=2*n
    if cap:
        for o,rr,s in((p,a,-1),(q,b,1)):V+=[o+R*rr,o[None]];N+=[np.tile(d*s,(n+1,1))];T.append(np.stack([i+k,j+k,i*0+k+n],1));k+=n+1
    V=np.concatenate(V);C=np.ones((len(V),4));C[:,:3]=hx_(col);return V,np.concatenate(N),C,np.concatenate(T).astype(np.int32)
SEG={'3':'abgcd','7':'abc','5':'afgcd'}
def digits(s,x,y,z,h,col): # 数码字，朝 -z
    O=[];w=h*.55;t=h*.075
    for ch in s:
        for g in SEG[ch]:
            c,z_={'a':((w/2,h),(w/2,t)),'g':((w/2,h/2),(w/2,t)),'d':((w/2,0),(w/2,t)),'b':((w,h*.75),(t,h/4)),'c':((w,h*.25),(t,h/4)),'f':((0,h*.75),(t,h/4)),'e':((0,h*.25),(t,h/4))}[g];O.append(gbox((x+c[0],y+c[1],z),(z_[0]+t*.4,z_[1]+t*.4,.012),1e3,hx_(col)))
        x+=w*1.55
    return O
RED,CRM='#a8322a','#e6dcc2'
def busmesh(roof=True): # 米，车头朝 +x，车门在 -z 这边
    P=[rbox((0,.98,0),(5.4,.56,1.24),.16,RED),rbox((0,1.34,0),(5.43,.10,1.27),.05,CRM),gbox((0,.36,0),(5.1,.10,1.1),1e3,hx_('#22252a'))]
    D=[]
    for z in(-1.19,1.19):
        for x in np.linspace(-5.25,5.25,9):P.append(rbox((x,1.98,z),(.065,.52,.045),.02,CRM))
        P.append(rbox((0,1.74 if z>0 else 1.60,z*1.0),(5.3,.022,.03),.01,'#8d8f8c'))
    for x in(-5.32,5.32):
        for z in(-1.12,0,1.12):P.append(rbox((x,1.98,z),(.05,.52,.05),.02,CRM))
    if roof:P+=[rbox((0,2.62,0),(5.42,.20,1.25),.17,CRM),rbox((-1.6,2.86,0),(1.0,.07,.6),.06,'#cfc6ae'),rbox((2.2,2.86,0),(.6,.06,.45),.05,'#cfc6ae')]
    # 路牌
    P+=[rbox((5.40,2.52,0),(.05,.19,.85),.03,'#f0ead8'),rbox((3.15,2.56,-1.26),(.62,.17,.02),.015,'#f4efe0')]+digits('375',2.72,2.45,-1.285,.23,'#a02018')
    # 车门：两扇，前门开着
    for x,op in((4.35,1),(-1.2,0)):
        P.append(gbox((x,1.32,-1.235),(.62,.98,.03),1e3,hx_('#17181c')))
        if op:P+=[rbox((x-.60,1.34,-1.42),(.03,.96,.20),.01,'#8b9094'),rbox((x+.60,1.34,-1.42),(.03,.96,.20),.01,'#8b9094'),gbox((x,.52,-1.24),(.55,.03,.06),1e3,hx_('#777a7c'))]
        else:
            for q in(-.31,.31):P+=[rbox((x+q,1.32,-1.275),(.28,.95,.02),.015,'#8b9094'),gbox((x+q,1.75,-1.298),(.19,.42,.008),1e3,hx_('#22282e'))]
    for x in(-3.55,3.0):
        for z in(-1.12,1.12):s=np.sign(z);P+=[cone((x,.50,z-s*.14),(x,.50,z+s*.13),.50,.50,'#1a1b1d',26),cone((x,.50,z+s*.10),(x,.50,z+s*.15),.27,.22,'#a5a39a',18)]
    P+=[rbox((5.45,.55,0),(.07,.13,1.18),.05,'#b9b6ab'),rbox((-5.45,.55,0),(.07,.13,1.18),.05,'#b9b6ab')]
    for x in np.linspace(-4.6,3.4,8): # 座椅
        for z in(-.72,.72):P+=[rbox((x,1.62,z),(.05,.30,.36),.04,'#6d7f6a')]
    for z in(-.45,.45):P.append(cone((-4.9,2.36,z),(4.9,2.36,z),.018,.018,'#b8b8b0',6,False))
    return join(P)
def tree(seed): # 冬天的杨树
    r=np.random.default_rng(seed);O=[];H_=r.uniform(8,10.5)
    O.append(cone((0,0,0),(.1,H_*.5,0),.17,.11,'#8e8878',8,False));O.append(cone((.1,H_*.5,0),(.05,H_,.05),.11,.015,'#8e8878',7,False))
    for i in range(34):
        y=H_*(.26+.70*i/34);a=i*2.4+r.normal(0,.3);l=(H_-y)*.30+.55;e=np.array([math.cos(a)*l*.55,l*.95,math.sin(a)*l*.55]);b=np.array([.07,y,.02]);O.append(cone(b,b+e,.045,.010,'#7d786a',5,False))
        for k in range(3):t=.35+.2*k;p=b+e*t;d=np.array([math.cos(a+r.uniform(-1.4,1.4)),1.5,math.sin(a+r.uniform(-1.4,1.4))]);O.append(cone(p,p+d*l*.20,.020,.006,'#75705f',4,False))
    return join(O)
KS=.0571 # 沙盘比例，1 米 = 5.7 厘米
class BusBox(Room):
    def __init__(s):
        super().__init__();cx,_,cz=s.box;hw,hd=.92,.66;G=Y0+.545+.055;s.G=G
        def inb(f):M=f[1];return abs(M[0,3]-cx)<hw+.005 and abs(M[2,3]-cz)<hd+.005 and Y0+.50<M[1,3]<Y0+1.2
        keep=[]
        for i,f in enumerate(s.fix):
            if inb(f) and not(i<0):
                m=f[1];y=m[1,3]-Y0
                if (abs(y-.50)<.004 or abs(y-.60)<.004) and abs(abs(np.linalg.norm(m[:3,0]))-1)<.01:keep.append(f)
                continue
            keep.append(f)
        ms_=lambda f:f;s.fix=[f for f in keep if not(abs(f[1][0,3]+1.95)<.45 and abs(f[1][2,3]-2.76)<.012 and Y0+.8<f[1][1,3]<Y0+1.3)];r=np.random.default_rng(3);s.k=KS
        W=lambda x,y,z:(cx+x*KS,G+y*KS,cz+z*KS);s.W=W;A=lambda m,mat,p,yaw=0,k=1.,t=(1,1,1):s.fix.append((add(m,mat),xf(W(*p),yaw,KS*k),t));s.A=A
        # 地：近处土路肩，中间柏油路，远处墙根和山
        nx,nz=260,190;X,Z=np.meshgrid(np.linspace(-16.1,16.1,nx),np.linspace(-11.5,11.5,nz),indexing='ij');n1=noise3(np.stack([X*.25,Z*.25,X*0],-1).reshape(-1,3),5,5).reshape(X.shape);n2=noise3(np.stack([X*1.4,Z*1.4,X*0],-1).reshape(-1,3),7,4).reshape(X.shape);hh=np.where((Z>-7.2)&(Z<3.9),-.25,.10+.05*n2);hill=np.clip((Z-6.6)/4.5,0,1)**1.4*(2.3+1.9*np.sin(X*.23+.6)+2.6*n1);hh=hh+np.clip(hill,0,9);s.hh=lambda x,z:float(hh[np.abs(X[:,0]-x).argmin(),np.abs(Z[0]-z).argmin()])
        V=np.stack([X,hh,Z],-1).reshape(-1,3);V_,N_,C_2,T2=part(V,gridT(nx,nz,False),(1,1,1));g=np.clip(n2.ravel()*1.2+.45,0,1)[:,None];C_2[:,:3]=np.array(hx_('#8b7a5e'))*(1-g)+np.array(hx_('#6f6b4c'))*g
        if N_[:,1].mean()<0:N_=-N_
        A((V_,N_,C_2,T2),34,(0,0,0));A(gbox((0,-.10,-.4),(16.1,.10,4.15),.6,hx_('#55585c')),29,(0,0,0))
        for z in(-4.6,3.8):A(gbox((0,.02,z),(16.1,.11,.10),1.,hx_('#a9a69c')),29,(0,0,0))
        for x in np.arange(-15,16,4.):A(gbox((x,.012,-.4),(1.,.006,.07),1e3,hx_('#d8d4c4')),29,(0,0,0))
        A(gbox((0,.05,-6.0),(16.1,.10,1.25),.6,hx_('#8c8980')),29,(0,0,0)) # 人行道
        # 灰砖墙
        A(gbox((-1.,1.25,5.6),(15.,1.2,.22),.35,hx_('#8a8880')),36,(0,0,0));A(rbox((-1.,2.55,5.6),(15.,.11,.42),.09,'#5d605f'),36,(0,0,0));A(gbox((-1.,.25,5.55),(15.,.25,.28),.5,hx_('#6d6c66')),36,(0,0,0))
        ts=[tree(i) for i in range(4)];tm=[add(t,29) for t in ts]
        for x,z in((-14,4.7),(-9.4,4.6),(-3.9,4.75),(2.,4.6),(7.6,4.7),(13.2,4.65),(-12.6,-7.6),(12.4,-7.9)):s.fix.append((tm[r.integers(4)],xf(W(x,0,z),r.uniform(0,6),KS*r.uniform(.72,.86)),(1,1,1)))
        bl=[]
        for i in range(3):
            V,N,C,T=pebble(80+i);rr=np.random.default_rng(i);bl.append(add(join([(V*rr.uniform(.42,.72)+rr.normal(0,.42,3)*[1,.6,1]+[0,.2,0],N,np.c_[np.tile(hx_(('#5a6040','#6b6544','#4c5638')[i]),(len(V),1)),C[:,3:]],T) for _ in range(8)]),37))
        for i in range(260):
            x,z=r.uniform(-15.8,15.8),7+4.3*r.random()**.8;g_=r.uniform(.25,.62);s.fix.append((bl[r.integers(3)],xf(W(x,s.hh(x,z)+g_*.6,z),r.uniform(0,6),KS*g_),(1,1,1)))
        # 路灯
        s.PL=[]
        for x,z,d in((-10.5,4.25,-1),(4.6,4.25,-1),(-3.4,-5.2,1)):
            if z<0:continue
            A(join([cone((0,0,0),(0,6.2,0),.09,.055,'#8d9290',10),cone((0,6.2,0),(0,6.6,d*1.5),.05,.04,'#8d9290',8),rbox((0,6.55,d*1.8),(.16,.08,.42),.06,'#7a7f7d')]),29,(x,0,z));A(rbox((0,6.45,d*1.8),(.12,.03,.34),.02,'#ffffff'),32,(x,0,z),t=(3.2,2.0,.85));p=W(x,6.35,z+d*1.8);s.PL.append([*p,.055,.034,.014,.012,0,-1,0,.15])
        # 站牌
        A(join([cone((0,0,0),(0,2.7,0),.045,.045,'#8a8f92',8),rbox((0,2.22,0),(.50,.56,.035),.02,'#eae4d2'),rbox((0,2.66,-.02),(.50,.15,.04),.02,RED)]+digits('375',-.27,2.05,-.05,.30,'#30343a')),29,(7.9,.15,-5.9),.0)
        s.bus=[add(busmesh(),29),add(busmesh(False),29)]
    def put(s,x=0.,z=-2.7,roof=1,lamp=1.):
        W=s.W;k=KS;s.fix_=[(s.bus[0 if roof else 1],xf(W(x,0,z),0,k),(1,1,1),0)];q=lambda m,mat,t:s.fix_.append((m,xf(W(x,0,z),0,k),t,0))
        if not hasattr(s,'hl'):s.hl=add(join([cone((5.46,.95,d*.92),(5.50,.95,d*.92),.15,.15,'#ffffff',18) for d in(-1,1)]),32);s.tl=add(join([rbox((-5.43,.95,d*1.0),(.02,.12,.09),.015,'#ffffff') for d in(-1,1)]),32);s.il=add(join([rbox((u,2.405,0),(.55,.015,.05),.01,'#ffffff') for u in(-3.2,0,3.2)]),32)
        q(s.hl,32,(5,4.2,2.6));q(s.tl,32,(1.6,.10,.05));q(s.il,32,(2.6,2.2,1.5))
        P=list(s.PL)
        for u in(-3.2,0,3.2):P.append([*W(x+u,2.3,z),.0115*lamp,.0093*lamp,.0058*lamp,.006,0,-1,0,-2])
        P.append([*W(x+5.7,.95,z),.060,.050,.030,.006,.985,-.17,0,.80]);P.append([*W(x-5.7,.95,z),.0012,.0001,.0001,.004,-1,0,0,-2]);s.P=P
    def light(s,key=(.30,.40,.62),kk=1.):
        P=[[s.box[0]-.55,Y0+2.25,s.box[2]+.35,*[v*1.45*kk for v in key],.05,*(np.array([.42,-1.6,-.30])/1.68),.74]]+s.P;a=np.array(P,F);lib.setpl(len(P),fp(a),ct.c_float(.020));s.PA=a
    def draw(s,L=()):Isle.draw(s,list(L)+getattr(s,'fix_',[]))
def lum(S,p,amb=(.05,.055,.075)): # 小人站的地方有多亮
    o=np.array(amb,float)
    for q in S.PA:
        d=np.array(q[:3])-p;D=np.linalg.norm(d);a=1/(D*D+q[6]**2+.0004)
        if q[10]>-1:c=-(d/D)@np.array(q[7:10]);a*=float(np.clip((c-q[10])/.12,0,1))
        o+=np.array(q[3:6])*a*.55
    return o
def sput(S,s,who,x,y,z,yaw,flip=0,size=1.,mul=1.): # 沙盘里的小人：x z 米，y 离地米
    im=draw(s,who,sc=2.) if 0 else draw(s,who);p=np.array(S.W(x,y,z));q=relight(im,flip,1.,head_px(s));h,wd=q.shape[:2];l=lum(S,p+[0,.05,-.02])*mul;l=np.clip(film(l*np.ones(3),.74)/film(np.ones(3)*.62,.74),0,1.08);q=q.copy();q[...,:3]*=l.astype(F);g=KS*1.16*size;lib.add_card(wd,h,fp(q),fp(np.array(p-[0,.0006,0],F)),ct.c_float(figs.CW*K*g),ct.c_float(figs.CH*K*g),ct.c_float((figs.CH-figs.FY)*K*g),flip,ct.c_float(yaw))
def shot(S,c,foc,W,ap,fo,ppl,ev=.9):
    Hh=W*9//16;c=np.array(c,F);f1=foc*W/1920;S.draw([]);lib.clear_cards();sea._rl.clear();S.light()
    for a in ppl:sput(S,*a[:5],float(c[3]),*a[5:])
    im=np.zeros((Hh,W,3),F);q=3 if W>1300 else 2;lib.gi(W//q,Hh//q,fp(c),ct.c_float(f1/q),room.SPP[0],None);lib.shoot_room(W,Hh,fp(c),ct.c_float(f1),room.SPP[1],ct.c_float(ap),ct.c_float(fo),None,fp(im));cq=np.zeros((Hh,W,4),F);lib.cardimg(W,Hh,fp(c),ct.c_float(f1),3,fp(cq));a=cq[...,3:]
    bg=film(im[...,::-1],ev);br=np.clip(im[...,::-1]*ev-.8,0,4);w4,h4=W//4,Hh//4;b=cv2.resize(br,(w4,h4),interpolation=cv2.INTER_AREA);gl=sum(cv2.GaussianBlur(b,(0,0),w4*q_)*g for q_,g in((.006,.5),(.02,.45),(.06,.35)));bg=bg*(1-a)+cq[...,[2,1,0]]*a**0*1.;gl=cv2.resize(gl,(W,Hh));o=1-(1-np.clip(bg,0,1))*(1-np.clip(gl*.55,0,1));return o
ACT=lambda **k:Actor('a1',[(0,k)],1.2,lambda t:(0.,0.)).at(1.0)
_cc=lambda col,**k:dict(cloth=col,light=col,belt=col,tie='#2a2826',mod=1,**k)
C_['gui']=_cc('#59603f',wear='coat',hs='hat',fur='#5a4330',hair='#25221f');C_['gu2']=_cc('#50573a',wear='coat',hs='hat',fur='#4c3a2b',hair='#25221f')
C_['nai']=_cc('#7d5468',wear='card',hs='perm',hair='#b9b6b0');C_['xz']=_cc('#3d6f8c',wear='jac',hs='short',hair='#2a2826');C_['sj']=_cc('#3f4b63',wear='jac',hs='short',hair='#3a3634');C_['sp']=_cc('#41629a',wear='jac',hs='bob',hair='#2b2726',badge='#c0392b')
if __name__=='__main__':
    S=BusBox();W=int(1920*float(sys.argv[2]))//2*2;k=W/1920;cx,_,cz=S.box
    if len(sys.argv)>4 and sys.argv[-1]=='快':room.SPP[:]=[48,6];sys.argv.pop()
    else:room.SPP[:]=[110,12]
    for n in sys.argv[3:]:
        t0=time.time();bx=-1.0;S.put(bx,-2.75)
        In=[(ACT(psi=30,sm=-.1),'sj',bx+4.3,.62,-2.75+.65,0,1.,.32),(ACT(psi=-10,sm=.0,eo=1),'sp',bx+2.35,.72,-2.75+.1,0,1.,.32),(ACT(psi=0,pitch=.0,br=.4,es=1.2,sm=-.4),'nai',bx+.35,.62,-2.75-.6,0,1.,.36),(ACT(psi=12,sm=.3),'xz',bx-2.35,.66,-2.75-.6,0,1.,.36)]
        G3=[(ACT(psi=-6,sm=-.2,eo=.8,aL=-.55,eL=-.5),'gui',bx+4.55,.16,-5.6),(ACT(psi=0,pitch=-.95,eo=0,sm=-.5,tilt=.22,bend=8),'gu2',bx+5.35,.50,-5.63),(ACT(psi=-3,sm=-.2,eo=.8,aR=-.55,eR=-.5),'gui',bx+6.15,.16,-5.6)]
        if n=='A':p=np.array([cx-.10,Y0+1.42,cz-1.30]);c=lk(p,[cx+.02,Y0+.58,cz-.03]);im=shot(S,c,1330.,W,.010,1.55,In+G3,1.5)
        else:p=np.array(S.W(9.2,3.5,-13.0));c=lk(p,S.W(3.0,1.35,-3.6));im=shot(S,c,1600.,W,.0035,.50,In+G3,1.35)
        if n=='A': # 手指头推着车屁股
            q=hands.hand((1,1,.95,-1.0),0.6,1.78,-1,0,1.,'#e0a43a','#c98a28');hq=np.vstack([q[:-120],cv2.resize(q[-120:],(q.shape[1],620))]);i8=(im*255).astype(np.uint8);lay=cv2.warpAffine(hq,hands.mat(330*k,640*k,165*k,1.78),(W,W*9//16),flags=cv2.INTER_AREA);a=lay[...,3:];rgb=lay[...,[2,1,0]]*np.array([.50,.56,.62],F);yy,xx=np.mgrid[0:W*9//16,0:W].astype(F);im=im*(1-a)+rgb*a
        im=np.clip(im+np.random.default_rng(1).normal(0,.006,im.shape[:2]+(1,)),0,1);cv2.imwrite(sys.argv[1]+n+'.jpg',(im*255).astype(np.uint8),[1,93]);print(n,'%.0fs'%(time.time()-t0),flush=True)
