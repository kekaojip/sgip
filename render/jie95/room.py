# -*- coding: utf-8 -*-
"""你家：高层的一间屋子，桌上一个沙盒，里面是海岛小城。python3 room.py 图前缀 比例 机位…"""
import sys
from pov import *
Y0=40.
def gbox(c,s,n,col): # 分成小格的盒子，好烘阴影
    c,s=np.array(c,float),np.array(s,float);VV=[];NN=[];TT=[];k=0
    for ax in range(3):
        u,v=(ax+1)%3,(ax+2)%3;nu,nv=max(1,min(70,int(2*s[u]/n))),max(1,min(70,int(2*s[v]/n)))
        for q in(-1,1):
            A,B_=np.meshgrid(np.linspace(-1,1,nu+1),np.linspace(-1,1,nv+1),indexing='ij');P=np.zeros((A.size,3));P[:,ax]=q;P[:,u]=A.ravel();P[:,v]=B_.ravel();m=np.zeros_like(P);m[:,ax]=q;VV.append(P*s+c);NN.append(m);i,j=np.meshgrid(np.arange(nu),np.arange(nv),indexing='ij');a=(i*(nv+1)+j).ravel()+k;TT.append(np.concatenate([np.stack([a,a+nv+1,a+nv+2],1),np.stack([a,a+nv+2,a+1],1)]));k+=P.shape[0]
    V=np.concatenate(VV);C=np.ones((len(V),4));C[:,:3]=col;return V,np.concatenate(NN),C,np.concatenate(TT).astype(np.int32)
hx_=lambda h:tuple((int(h[i:i+2],16)/255)**1.35 for i in(1,3,5))
class Room:
    def __init__(s):
        lib.setscene(3);s.L=(.80,.41,-.10);lib.setL(*[ct.c_float(v) for v in s.L],0);s.fix=[];s.bk=[]
        def B(c,h,sz,mat=29,n=.12,bake=True,yaw=0,at=None): # c 中心(屋内坐标，y 从地板起)
            c=np.array(c,float);m=add(gbox((0,0,0),sz,n,hx_(h)),mat);s.fix.append((m,xf((c[0],Y0+c[1],c[2]),yaw),(1,1,1)));bake and s.bk.append(len(s.fix)-1)
        r=np.random.default_rng(4)
        x=-3.
        while x<3.: # 地板：一条条木板
            z=-3.
            while z<3.:l=r.uniform(.9,1.6);l=min(l,3.-z);h=mix('#c9a477','#b48a5c',r.random());B((x+.075,-.02,z+l/2),h,(.0735,.02,l/2-.0015),30,.15);z+=l
            x+=.15
        W_='#ece4d6';B((-3.05,1.35,0),W_,(.05,1.35,3.),n=.2);B((0,1.35,3.05),'#dfe5e1',(3.,1.35,.05),n=.2);B((0,1.35,-3.05),W_,(3.,1.35,.05),n=.3);B((0,2.75,0),'#f4f0e8',(3.,.05,3.),n=.25)
        # 右墙：一扇大窗
        B((3.05,.36,0),W_,(.05,.36,3.),n=.15);B((3.05,2.58,0),W_,(.05,.12,3.),n=.15);B((3.05,1.59,-2.3),W_,(.05,.87,.7),n=.15);B((3.05,1.59,2.65),W_,(.05,.87,.35),n=.15)
        for z in(-1.6,-.31,.98,2.27):B((3.04,1.59,z),'#f7f5f0',(.045,.87,.035),n=.2)
        for y in(.74,2.44):B((3.03,y,.35),'#f7f5f0',(.07,.03,1.97),n=.2)
        B((2.88,.70,.35),'#f7f5f0',(.16,.02,2.0),n=.12);B((0,.05,2.985),'#f7f5f0',(3.,.05,.015),n=.2);B((-2.985,.05,0),'#f7f5f0',(.015,.05,3.),n=.2)
        for z0,w in((-1.62,.34),(2.32,.30)): # 窗帘
            nz,ny=60,20;zz,yy=np.meshgrid(np.linspace(-w,w,nz),np.linspace(.12,2.62,ny),indexing='ij');V=np.stack([2.83+.045*np.sin(zz*46)+.0*yy,Y0+yy,z0+zz],-1).reshape(-1,3);V_,N_,C_,T2=part(V,gridT(nz,ny,False),hx_('#a9b4ad'));s.fix.append((add((V_,N_,C_,T2),35),xf((0,0,0)),(1,1,1)))
        # 沙盒台子
        cx,cz=.75,.75;s.box=(cx,.62,cz);hw,hd=.92,.66;B((cx,.50,cz),'#e9dcc4',(hw+.10,.025,hd+.10),30,.06)
        for a in(-1,1):
            for b in(-1,1):B((cx+a*hw,.24,cz+b*hd),'#caa574',(.03,.24,.03),30,.08)
        for a in(-1,1):B((cx+a*(hw+.02),.60,cz),'#b98450',(.022,.095,hd+.042),30,.05);B((cx,.60,cz+a*(hd+.02)),'#c08b56',(hw+.0,.095,.022),30,.05)
        # 沙盒里的小世界
        nx,nz=230,165;X,Z=np.meshgrid(np.linspace(-hw,hw,nx),np.linspace(-hd,hd,nz),indexing='ij');nn=noise3(np.stack([X*3.2,Z*3.2,X*0],-1).reshape(-1,3),5,5).reshape(X.shape);n2=noise3(np.stack([X*13,Z*13,X*0],-1).reshape(-1,3),7,4).reshape(X.shape)
        cst=.18+.20*np.sin(Z*4.2+.8)+.16*nn;d=cst-X;hgt_=np.where(d>0,.055*(1-np.exp(-d/.10))+.0,d*.16)+.016*nn*(d>0)+.004*n2;hill=.10*np.exp(-(((X+.42)/.30)**2+((Z-.18)/.26)**2));q=hill*30;hgt_+=hill;hgt_=np.clip(hgt_,-.05,.4);e=np.minimum(hw-np.abs(X),hd-np.abs(Z));s.hg=(X,Z,hgt_)
        V=np.stack([X,hgt_,Z],-1).reshape(-1,3);V_,N_,C_,T2=part(V,gridT(nx,nz,False),(1,1,1));sd=np.array(hx_('#d2bc93'));gr=np.array(hx_('#7f9455'));wt=np.array(hx_('#a68d68'));k1=np.clip((n2.ravel()*.9+.5+nn.ravel()*.8)*np.clip((V[:,1]-.045)/.03,0,1),0,1)[:,None];C_[:,:3]=sd*(1-k1)+gr*k1;k2=np.clip(1-(V[:,1]+.004)/.022,0,1)[:,None];C_[:,:3]=C_[:,:3]*(1-k2)+wt*k2
        if N_[:,1].mean()<0:N_=-N_
        s.fix.append((add((V_,N_,C_,T2),34),xf((cx,Y0+.545,cz)),(1,1,1)));s.bk.append(len(s.fix)-1)
        s.fix.append((add((np.array([[-hw,0,-hd],[hw,0,-hd],[hw,0,hd],[-hw,0,hd]],float),np.tile([0,1.,0],(4,1)),np.concatenate([np.tile(hx_('#3f97a0'),(4,1)),np.ones((4,1))],1),np.array([[0,2,1],[0,3,2]],np.int32)),31),xf((cx,Y0+.545+.004,cz)),(1,1,1)))
        hq=lambda x,z:float(hgt_[np.abs(X[:,0]-x).argmin(),np.abs(Z[0]-z).argmin()]);s.hq=hq
        V,N,C,T=pyramid();C=C.copy();s.fix.append((add((V,N,C,T),36),xf((cx-.42,Y0+.545+hq(-.42,.18)-.012,cz+.18),-.25,.0030),(.92,.90,.86)))
        def gable(wc,rc): # 小房子：墙加两坡屋顶，有门窗
            W1=boxes([((0,.9,0),(1.5,1.3,1.2)),((-.4,.6,-1.21),(.28,.62,.02)),((.65,1.15,-1.21),(.26,.26,.02)),((-1.51,1.2,0),(.02,.28,.28)),((1.51,1.2,0),(.02,.28,.28))],wc);W1[2][24:,:3]=(.10,.08,.07);e=1.75;z=1.5;y0,y1=2.12,3.15;P=np.array([[-e,y0,-z],[e,y0,-z],[e,y1,0],[-e,y1,0],[-e,y0,z],[e,y0,z],[-1.5,2.2,-1.2],[-1.5,2.2,1.2],[-1.5,3.05,0],[1.5,2.2,-1.2],[1.5,2.2,1.2],[1.5,3.05,0]],float);T=np.array([[0,2,1],[0,3,2],[4,5,2],[4,2,3]]);V=P[T].reshape(-1,3);n=np.cross(P[T][:,1]-P[T][:,0],P[T][:,2]-P[T][:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True);n*=np.sign(n[:,1:2]);C=np.ones((12,4));C[:,:3]=rc;R1=(V,np.repeat(n,3,0),C,np.arange(12).reshape(-1,3).astype(np.int32));T=np.array([[6,7,8],[9,11,10]]);V=P[T].reshape(-1,3);C=np.ones((6,4));C[:,:3]=wc;R2=(V,np.repeat(np.array([[-1.,0,0],[1.,0,0]]),3,0),C,np.arange(6).reshape(-1,3).astype(np.int32));return join([W1,R1,R2])
        hs=[add(gable(hx_(a),hx_(b)),36) for a,b in(('#ddd0b8','#9c5a41'),('#cbbd a2'.replace(' ',''),'#7d4a37'),('#e4d9c5','#b0704c'))]
        for i in range(230):
            a=r.uniform(0,6.28);q=r.uniform(.17,.46)**1.;x,z=-.42+math.cos(a)*q*1.1,.10+math.sin(a)*q*1.05
            if abs(x)>hw-.05 or abs(z)>hd-.05 or hq(x,z)<.03 or(abs(x+.42)<.17 and z>.02 and z<.36):continue
            s.fix.append((hs[r.integers(3)],xf((cx+x,Y0+.545+hq(x,z)-.002,cz+z),r.integers(4)*1.57+r.normal(0,.15),r.uniform(.0060,.0095)),(1,1,1)))
        tr=[]
        for i in range(3):
            V,N,C,T=pebble(80+i);Q_=[];rr=np.random.default_rng(i)
            for q in range(9):o_=rr.normal(0,.42,3)*[1,.8,1]+[0,.25,0];Q_.append((V*rr.uniform(.42,.72)+o_,N,C,T))
            V,N,C,T=join(Q_);C=C.copy();C[:,:3]=hx_(('#5d7a3c','#70883f','#4a6a38')[i]);tr.append(add((V,N,C,T),37))
        for i in range(420):
            x,z=r.uniform(-hw+.04,.3),r.uniform(-hd+.04,hd-.04)
            if hq(x,z)<.042 or math.hypot(x+.42,z-.18)<.2:continue
            g=r.uniform(.006,.015);s.fix.append((tr[r.integers(3)],xf((cx+x,Y0+.545+hq(x,z)+g*.7,cz+z),r.uniform(0,6),g),(1,1,1)))
        rk=[add(mesa(90+i,1.,2.6,90,50,.42,.22),29) for i in range(2)]
        for x,z,g in((.58,.30,.042),(.67,.22,.026),(.52,.42,.020)):s.fix.append((rk[0],xf((cx+x,Y0+.52,cz+z),r.uniform(0,6),g),(.62,.50,.42)))
        # 书桌、电脑、架子、床
        B((-1.9,.72,2.62),'#d9b98a',(.95,.022,.34),30,.07);[B((x,.35,z),'#4a4f55',(.02,.35,.02)) for x in(-2.8,-1.0) for z in(2.34,2.9)]
        B((-1.95,1.08,2.78),'#26292e',(.40,.24,.018),n=.08);B((-1.95,1.08,2.761),'#6fb3d9',(.38,.22,.002),32);B((-1.95,.79,2.80),'#33373d',(.03,.06,.03));B((-1.95,.748,2.78),'#33373d',(.13,.006,.09));B((-1.95,.752,2.48),'#eceae4',(.21,.009,.065));B((-1.62,.752,2.48),'#eceae4',(.028,.012,.042))
        for i,(h) in enumerate(('#6fb3d9','#8fd0a0','#f0c96a','#e98a72')):B((-2.18+.15*i,1.02+.03*(i%2),2.7585),h,(.055,.07+.02*(i%3),.0008),32)
        for y in(1.72,2.12):
            B((-.35,y,2.88),'#d9b98a',(.62,.014,.12),30,.07);x=-.92
            while x<.15 if y<2 else x<-.3:w=r.uniform(.012,.026);hh=r.uniform(.10,.15);B((x+w,y+.014+hh,2.88),('#c9563c','#e2b24c','#4f8a8b','#38506b','#e9dcc4','#7c5a86')[r.integers(6)],(w*.94,hh,r.uniform(.07,.095)),n=.08,bake=False);x+=2*w+.002
        B((.12,2.20,2.88),'#e98a72',(.05,.07,.05),n=.05)
        B((-2.1,.22,-.2),'#e5d6bd',(.85,.16,1.15),n=.09);B((-2.1,.42,-.15),'#8d9a97',(.86,.07,1.0),35,.07);B((-2.1,.47,.82),'#e9e4da',(.42,.075,.20),35,.05);B((-2.1,.55,1.02),'#d9b98a',(.88,.40,.03),30,.08)
        B((-2.35,1.62,2.99),'#f3ead8',(.24,.32,.006),n=.1);B((-2.35,1.60,2.982),'#e2734f',(.12,.12,.002),n=.1);B((-2.35,1.45,2.98),'#4f8a8b',(.20,.07,.002),n=.1)
        # 生活气：皱被子、外卖盒、可乐罐、拖鞋、数据线、纸箱
        def M_(m,mt,p,yaw=0,k=1.,tint=(1,1,1),rot=(0,0),sy=None):s.fix.append((add(m,mt),xf((p[0],Y0+p[1],p[2]),yaw,k,rot,**({} if sy is None else dict(sy=sy))),tint))
        nx,nz=150,170;X,Z=np.meshgrid(np.linspace(-.93,.93,nx),np.linspace(-1.0,.60,nz),indexing='ij');q=np.stack([X*2.6+.8*Z,Z*2.1,X*0],-1).reshape(-1,3);w=noise3(q,21,2).reshape(X.shape);w2=np.abs(noise3(np.stack([X*5+Z*3.5,Z*2.4-X*2,X*0],-1).reshape(-1,3),22,4).reshape(X.shape));ed=np.clip(np.minimum(.93-np.abs(X),np.minimum(Z+1.0,.60-Z))/.10,0,1);yq=.012+.075*ed**.6*(1+.9*w)+.030*np.sin(X*9+6*w+Z*5)*ed*np.clip(w*2+.6,0,1)+.004*w2-.22*(np.clip((np.abs(X)-.84)/.09,0,1)**2);V=np.stack([X,yq,Z],-1).reshape(-1,3);m=part(V,gridT(nx,nz,False),hx_('#c3cfd6'))
        if m[1][:,1].mean()<0:m=(m[0],-m[1],m[2],m[3])
        M_(m,35,(-2.1,.49,-.25))
        def lathe_(pr,n=40):a=np.linspace(0,2*np.pi,n,endpoint=False);pr=np.array(pr,float);V=np.stack([pr[:,0:1]*np.cos(a)[None],np.repeat(pr[:,1:2],n,1),pr[:,0:1]*np.sin(a)[None]],-1);return V.reshape(-1,3),gridT(len(pr),n,True)
        V,T=lathe_([(.0,0),(.026,0),(.031,.006),(.031,.108),(.026,.118),(.0,.118)]);M_(part(V,T,hx_('#c23b33')),29,(-1.25,.742,2.50));M_(part(V,T,hx_('#c23b33')),29,(-.95,.031,1.9),.6,1.,rot=(1.57,0))
        V,T=lathe_([(.0,0),(.062,0),(.082,.075),(.085,.077),(.080,.078),(.066,.03),(.0,.028)]);M_(part(V,T,hx_('#efe7d8')),29,(-2.62,.742,2.45))
        for a in(.4,.52):B((-2.60,.835,2.45),'#c9a06a',(.13,.0028,.0028),30,yaw=a)
        B((-1.42,.75,2.36),'#25282c',(.037,.004,.076),n=.05,yaw=.5)
        for x,z,yw in((-1.02,-.35,.5),(-.86,-.62,1.15)): # 拖鞋
            V,N,C,T=pebble(61);V=V/np.abs(V).max(0);M_((V*[.048,.014,.13],N,np.c_[np.tile(hx_('#5b6b78'),(len(V),1)),C[:,3:]],T),35,(x,.014,z),yw);u=V.copy();M_((u*[.052,.034,.055]+[0,.022,.045],N,np.c_[np.tile(hx_('#6f8290'),(len(V),1)),C[:,3:]],T),35,(x,.014,z),yw)
        B((-.55,.17,2.62),'#b58d5e',(.24,.17,.17),n=.08,yaw=.18);B((-.55,.343,2.62),'#cdb48c',(.025,.002,.171),n=.05,yaw=.18)
        u=np.linspace(0,1,90);P=np.stack([-1.5+1.0*u+.10*np.sin(u*11),.008+0*u,2.2-.55*u+.16*np.sin(u*8+1)],1)
        for i in range(89):
            d=P[i+1]-P[i];l=np.linalg.norm(d);B(tuple((P[i]+P[i+1])/2),'#e8e4da',(.0045,.0045,l/2+.001),n=1,yaw=math.atan2(d[0],d[2]))
        # 绿植
        B((2.35,.16,2.45),'#e9dcc4',(.15,.16,.15),n=.05)
        for i in range(16):
            a=i*2.4;L=.55+.35*r.random();u=np.linspace(0,1,14);dx=np.sin(u*1.3)*L*.55;dy=.32+u*L*1.05-.35*u*u*L;w=.055*np.sin(np.pi*np.clip(u*.96+.03,0,1))**.7;P1=np.stack([dx*math.cos(a)-w*math.sin(a),dy,dx*math.sin(a)+w*math.cos(a)],1);P2=np.stack([dx*math.cos(a)+w*math.sin(a),dy,dx*math.sin(a)-w*math.cos(a)],1);V=np.stack([P1,(P1+P2)/2-[0,.012,0],P2],1).reshape(-1,3);V_,N_,C_,T2=part(V,gridT(14,3,False),hx_(('#4f8a52','#6ba35a','#3f7a4c')[i%3]));s.fix.append((add((V_,N_,C_,T2),29),xf((2.35,Y0,2.45)),(1,1,1)))
        # 窗外的城
        s.out=[]
        for i in range(190):
            x=r.uniform(14,420)**1.;z=r.uniform(-1.1,1.1)*(x+60);h=r.uniform(12,52)+(x>80)*r.uniform(0,45)*(r.random()<.35);w,dp=r.uniform(6,13),r.uniform(6,13)
            if x<34:h=min(h,30)
            s.out.append(((x+w,h/2,z),(w,h/2,dp)))
        cs=('#cfc4b4','#d8c3ae','#c9d2d6','#b9c4c9','#e3cdb7','#bfae9f','#cfd8d2')
        for i,(c,sz) in enumerate(s.out):s.fix.append((add(gbox((0,0,0),sz,1e3,hx_(cs[i%7])),33),xf(c),(1,1,1)))
        s.fix.append((add(gbox((0,0,0),(900,1.,900),1e4,hx_('#8f9a94')),33),xf((900,-1.2,0)),(1,1,1)))
        s.draw([]);t0=time.time()
        for i in s.bk:0 and lib.bake(i,40,ct.c_float(1.1),ct.c_float(0),ct.c_float(0),ct.c_float(0))
        print('屋子烘好 %.0fs'%(time.time()-t0),flush=True)
    def draw(s,L=()):Isle.draw(s,L)
def rput(w,yaw): # 屋里的小人：脚踩在 y 上
    q=relight(w['img'],w['flip'],1.,w.get('head'));h,wd=q.shape[:2];x,y,z=w['p'];mo=np.array([x,Y0+y-.012,z],F);lib.add_card(wd,h,fp(q),fp(mo),ct.c_float(figs.CW*K),ct.c_float(figs.CH*K),ct.c_float((figs.CH-figs.FY)*K),w['flip'],ct.c_float(yaw))
SPP=[150,16]
def film(x,ev): # 胶片式的亮暗曲线
    x=np.maximum(x*ev,0);y=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return np.clip(y,0,1)**(1/2.2)
def hands_bg():pass
def rframe(R_,t,c,foc,cast_,W=1920,ex=12,ap=0.,fo=2.,ev=.74):
    Hh=W*9//16;c=np.array(c,F);f1=foc*W/1920;z=np.zeros((1,4),F);mp=np.array([99,0,99],F);R_.draw([]);lib.clear_cards();sea._rl.clear()
    for w in cast_:rput(w,float(c[3]))
    im=np.zeros((Hh,W,3),F);q=3 if W>1300 else 2;gc=c.copy();lib.gi(W//q,Hh//q,fp(gc),ct.c_float(f1/q),SPP[0],None)
    lib.shoot_room(W,Hh,fp(c),ct.c_float(f1),SPP[1],ct.c_float(ap),ct.c_float(fo),None,fp(im));cq=np.zeros((Hh,W,4),F);lib.cardimg(W,Hh,fp(c),ct.c_float(f1),3,fp(cq));card=cq[...,3:];im=im*np.array([.95,1.0,1.13],F);bg=film(im[...,::-1],ev);h4,w4=Hh//4,W//4;gl=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(im[...,::-1]*ev-1.1,0,3),(w4,h4),interpolation=cv2.INTER_AREA),(0,0),w4/40),(W,Hh));bg=1-(1-bg)*(1-np.clip(gl*.10,0,1));gr=np.random.default_rng(1).normal(0,1,(Hh,W,1)).astype(F);bg=bg+gr*.007;a=bg*(1-card)+cq[...,[2,1,0]]*np.array([.90,.95,1.0],F)*.97;return (np.clip(a,0,1)*255+.5).astype(np.uint8)
C_['ni']=dict(cloth='#e0a43a',light='#e0a43a',belt='#e0a43a',hair='#2f2a2c',tie='#2f2a2c',mod=1)
if __name__=='__main__':
    R_=Room();W=int(1920*float(sys.argv[2]))//2*2;k=W/1920;cx,_,cz=R_.box
    for n in sys.argv[3:]:
        t0=time.time()
        if n=='1': # 第三人称：你站在沙盒边上
            s=Actor('ni',[(0,dict(psi=20,pitch=-.6,sm=.8,lean=.12,aR=-.9,eR=-.7,aL=-.5,eL=-.8,bend=5))],1.2,lambda t:(0.,0.)).at(1.1);p=[-1.35,Y0+1.55,-2.35];im=rframe(R_,3.,lk(np.array(p),[.75,Y0+.88,1.2]),1010.,[dict(img=draw(s,'ni'),head=head_px(s),p=(-.55,0.,.75),flip=0)],W,ap=.016,fo=2.6)
        elif n=='3': # 从小人那边看：天上伸下来一只手
            sys.modules['desert'];lib.setscene(3);lib.setL(ct.c_float(.80),ct.c_float(.52),ct.c_float(-.36),0);S=Isle(1);p=[.9,H(.9,-15.)+1.35,-15.];c=lk(np.array(p),[-9.,p[1]+6.2,20.]);f=1020.
            G5=[('a4',-2.7,-9.3,.9),('a1',-1.5,-10.0,.4),('a2',.15,-10.2,.1),('a3',1.3,-9.2,.6),('a5',-.75,-8.3,.7)];L=[]
            for i,(nm,x,z,_) in enumerate(G5):s=Actor(nm,[(0,dict(psi=(20,8,-6,-18,0)[i],pitch=.8,es=1.3,mo=(.8,.5,.7,.3,.9)[i],mw=.8,sm=-.2,br=.8,aR=(-2.3,-.6,-1.4,-2.2,.1)[i],eR=-.6,aL=(2.1,.5,-1.2,.3,2.)[i],hy=(0,6,0,9,0)[i]))],1.2,lambda t:(0.,0.)).at(1.1);L.append(dict(kind='x',o={},xz=(x,z),flip=0,up=0.,size=1.,img=draw(s,nm),head=head_px(s)))
            sea._rl.clear();im=real(S,3.,c,f,L,W,14 if W>1300 else 5);q=hands.hand((.10,.0,.05,.12),.05,3.14-.35,1,1,1.15,'#e0a43a','#c98a28');Hh=im.shape[0];lay=cv2.warpAffine(q,hands.mat(1010*k,330*k,250*k,3.14-.35),(W,Hh),flags=cv2.INTER_AREA);a=lay[...,3:]
            fog=np.clip((np.mgrid[0:Hh,0:W][0]/Hh)*1.9,0,1)[...,None].astype(F)*.10+.24;al=a*(1-0);rgb=lay[...,[2,1,0]]*(1-fog)+np.array([.86,.80,.70],F)*fog*a  # 离得远，罩一层天色
            m=np.zeros((Hh,W),F);z_=np.zeros((Hh,W),F);lib.cardmask(W,Hh,fp(np.array(c,F)),ct.c_float(f*k),2,fp(m));g_=im.astype(F)/255;keep=m[...,None];mt=np.zeros((Hh,W),F);lib.matmap(W,Hh,fp(np.array(c,F)),ct.c_float(f*k),fp(mt));sky_=cv2.GaussianBlur((mt<0).astype(F),(0,0),.7)[...,None]
            im=(np.clip((g_*(1-al)+rgb)*sky_*(1-keep)+g_*(1-sky_*(1-keep)),0,1)*255).astype(np.uint8)
        else: # 第一视角：低头看沙盒，两只手搭在边上
            p=[cx-.05,Y0+1.42,cz-1.18];im=rframe(R_,3.,lk(np.array(p),[cx+.04,Y0+.56,cz+.10]),1180.,[],W,ap=.012,fo=1.35)
            for sd,x in((-1,430),(1,1490)):im=hands.paste(im,hands.hand((.35,.3,.3,.35),.35,.18*-sd,-sd,0,1.,'#e0a43a','#c98a28'),x*k,905*k,190*k,-.18*sd*-1,(-40*k,26*k,14*k,.45))
        cv2.imwrite(f'{sys.argv[1]}{n}.jpg',im,[1,93]);print(n,'%.0fs'%(time.time()-t0),flush=True)
