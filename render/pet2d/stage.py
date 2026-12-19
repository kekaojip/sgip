# -*- coding: utf-8 -*-
"""立体场景 + 毛笔勾线 + 淡彩，小人和灵宠是立在场景里的平面线画（不描边）。
单张：python3 stage.py 全近 1 图.jpg        （全 近 是机位，1 是 1920 宽，0.5 快看）"""
import sys,math,time,os,cv2,numpy as np,ctypes as ct
import figs
from geo import lib,fp,HERE
import desert as ds;from desert import H,hgt,inst,banner
F=np.float32;K=1.62/300
# 出场的一个角色：谁、动作参数、站哪(x,z)、flip=1 朝左、up 离地米数、rot 转身子(弧度，顺时针)、size 再放大
def who(kind,o,xz,flip=0,up=0.,rot=0.,size=1.,yaw=None):return dict(kind=kind,o=o,xz=xz,flip=flip,up=up,rot=rot,size=size,yaw=yaw)
def put(w,yaw):
    """一个角色一块立牌：脚踩在自己那块地上，影子各落各的"""
    q=figs.image(w['kind'],dict(w['o'],air=w['up']>.015 or abs(w['rot'])>.2));h,wd=q.shape[:2];sz=figs.SIZE.get(w['kind'],1.)*w['size'];yaw=yaw if w['yaw'] is None else w['yaw']
    cw,ch,ft_=figs.CW,figs.CH,figs.CH-figs.FY
    if w['rot']: # 转身子：先把画布四周加宽，转起来不会被裁掉
        p=150;sc=wd/figs.CW;P_=round(p*sc);q=cv2.copyMakeBorder(q,P_,P_,P_,P_,cv2.BORDER_CONSTANT,value=(0,0,0,0));cy=figs.FY-(95 if w['kind'] in figs.DRAW else 120);q=np.ascontiguousarray(cv2.warpAffine(q,cv2.getRotationMatrix2D(((figs.FX+p)*sc,(cy+p)*sc),-math.degrees(w['rot']),1),q.shape[1::-1],flags=cv2.INTER_LINEAR));h,wd=q.shape[:2];cw+=2*p;ch+=2*p;ft_+=p
    x,z=w['xz'];mo=np.array([x,H(x,z)-.012+w['up'],z],F);lib.add_card(wd,h,fp(q),fp(mo),ct.c_float(cw*K*sz),ct.c_float(ch*K*sz),ct.c_float(ft_*K*sz),w['flip'],ct.c_float(yaw))
class Stage:
    def __init__(s,arena=None):
        """arena=(x,z,半径)：对战场，把这一圈压平并且不摆花草石头"""
        if arena:x,z,r=arena;lib.arena(ct.c_float(x),ct.c_float(z),ct.c_float(r),ct.c_float(r*2.1));ds.CLEAR=(x,z,r*1.35)
        s.S=ds.build();s.ring=None;s.cloud=cv2.imread(os.path.join(HERE,'cloud.png'),-1).astype(F)/255
    def world(s,t):
        S=s.S;L=[];g=.75+.35*math.sin(t*.8+.6)
        for m,M,tn,sw in S.st:
            if sw:x,z=M[0,3],M[2,3];w=sw*(.16*g+.10*math.sin(t*2.6-x*.5-z*.2)*g);M=M.copy();M[0,1]+=w*M[1,1];M[2,1]+=.3*w*M[1,1]
            L.append((m,M,tn,0))
        ds.add(banner(t),2,S.ban);L.append((S.ban,S.swM,(1,1,1),0));return L
    def frame(s,t,c,foc,cast,W=1920,Hh=1080,ex=12):
        """t 秒；c=[x,y,z,yaw,pitch]；foc 按 1920 宽算；cast 是 who() 的列表。返回 uint8 BGR"""
        inst(None,s.world(t));c=np.array(c,F);lib.setL(ct.c_float(-.80),ct.c_float(.50),ct.c_float(-.16),1);lib.clear_cards() # 只要光影，雾和天自己上
        for w in cast:put(w,float(c[3]))
        im=np.zeros((Hh,W,3),F);z=np.zeros((1,4),F);mp=np.array([99,0,99],F);lib.render(W,Hh,fp(c),ct.c_float(foc*W/1920),ct.c_float(t),0,fp(z),fp(mp),ex,ct.c_float(.04),fp(im));G=np.zeros((Hh*2,W*2,6),F);lib.gbuf(W*2,Hh*2,fp(c),ct.c_float(foc*W/960),fp(G));return s.paint(im[...,::-1].copy(),G,c,foc,W,Hh,t)
    def paint(s,im,G,c,foc,W,Hh,t):
        B=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],F)/255
        sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1));half=lambda a:cv2.resize(a,(W,Hh),interpolation=cv2.INTER_AREA);z,N,mt,ca=G[...,0],G[...,1:4],G[...,4],G[...,5];sky_=half((mt<0).astype(F))[...,None];card=half(ca.copy())[...,None];zz=cv2.resize(z,(W,Hh),interpolation=cv2.INTER_NEAREST);base=im.copy()
        # 淡彩：抹平细颗粒，留住大的明暗面
        u=(np.clip(im,0,1)*255).astype(np.uint8);a=u
        for _ in range(3):a=cv2.bilateralFilter(a,9,26,5)
        a=a.astype(F)/255;lum=a.mean(2,keepdims=True);wm=sm(60,220,zz)[...,None];a=a*(1+wm*np.array([-.06,-.005,.07],F));a=lum+(a-lum)*(1.10+.25*wm);a=a**.86*1.02;a=a*np.array([.985,1.0,1.0],F);wash=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(Hh//24+2,W//24+2)).astype(F),(0,0),1.2);wash=cv2.resize(wash,(W,Hh),interpolation=cv2.INTER_CUBIC);a=a*(1+.016*wash[...,None])
        # 勾线：轮廓（前后断开）和折面（法线转弯）
        iz=1/z;k=1/(foc*W/960);e=np.zeros(z.shape,F);n_=np.zeros(z.shape,F)
        for dx,dy in((1,0),(0,1)):
            p=np.roll(iz,-1,1 if dx else 0);m=np.roll(iz,1,1 if dx else 0);e=np.maximum(e,np.abs(p+m-2*iz)*z);n2=np.roll(N,(-1,-1) if 0 else -1,1 if dx else 0);n_=np.maximum(n_,1-(N*n2).sum(2))
        mat=np.where(mt<0,-1,mt%100);fol=mat==2;rock_=(mat==3);e1=sm(.02,.06,e);e2=sm(.035,.16,n_)*(rock_*1.+(mat==0)*.55+(mat==4)*1.)*(z<900);ln=np.maximum(e1*np.where(fol,.35,1.),e2*.85);ln[mat<0]=np.where(e1[mat<0]>.5,1,0)
        ln[:2]=ln[-2:]=0;ln[:,:2]=ln[:,-2:]=0;near=cv2.dilate(ln,np.ones((3,3),np.uint8));wt=sm(60,12,z);ln=np.maximum(ln,near*wt*(~fol));ln=cv2.GaussianBlur(ln.astype(F),(0,0),.8);g=np.random.default_rng(5);br=cv2.resize(cv2.GaussianBlur(g.normal(0,1,(Hh//9,W//9)).astype(F),(0,0),1.1),(W,Hh),interpolation=cv2.INTER_CUBIC);ln=half(ln)*np.clip(.86+.42*br,.12,1)
        # 沙面的毛笔沙纹：按世界坐标画，镜头动了也贴在沙上
        ya,pi=c[3],c[4];f1=foc*W/1920;yy,xv=np.mgrid[0:Hh,0:W].astype(F);sx=(xv+.5-W/2)/f1;sy=(Hh/2-yy-.5)/f1;Xw=c[0]+zz*(math.sin(ya)*math.cos(pi)+sx*math.cos(ya)-sy*math.sin(ya)*math.sin(pi));Zw=c[2]+zz*(math.cos(ya)*math.cos(pi)-sx*math.sin(ya)-sy*math.cos(ya)*math.sin(pi))
        nz=np.random.default_rng(11).random((256,256)).astype(F);nz=cv2.GaussianBlur(np.tile(nz,(3,3)),(0,0),1.)[256:512,256:512];nz=(nz-nz.min())/(nz.max()-nz.min());ns=lambda x,z:cv2.remap(nz,np.mod(x,254).astype(F),np.mod(z,254).astype(F),cv2.INTER_LINEAR)
        sand=(cv2.resize(mt,(W,Hh),interpolation=cv2.INTER_NEAREST)%100==1)&(zz<70);ph=(Xw*.34+Zw*.94+1.5*ns(Xw*.55+9,Zw*.55+4)+.35*ns(Xw*1.9,Zw*1.9))/.62;fr=np.abs(ph-np.round(ph));gz=np.maximum(np.abs(np.gradient(ph,axis=0)),np.abs(np.gradient(ph,axis=1)))+1e-6;row=np.round(ph);brk=sm(.56,.66,ns(Xw*1.7+row*37.3,Zw*.5+row*11.7+3));w_=(.75+1.5*brk)*(W/1920);rip=np.clip(w_-fr/gz,0,1)*brk*sand*np.clip(1.3-gz*3.2,0,1)*(1-sm(22,60,zz))*.55;ln=np.maximum(ln,rip)
        far=sm(90,900,zz);ln=(ln*(.95-.38*far))[...,None]*(1-card);ink=a*np.array([.30,.34,.42],F)+np.array([.07,.07,.09],F)*.6;a=a*(1-ln)+ink*ln
        # 地上的阵法：按世界坐标画在沙上，人和宠物的影子照样压在上面
        if s.ring is not None:
            rx_,rz_,r0,col,op=s.ring;X_,Z_=Xw-rx_,Zw-rz_;r_=np.sqrt(X_*X_+Z_*Z_);px=np.maximum(zz/f1,1e-4);gy=np.maximum(np.maximum(np.abs(np.gradient(r_,axis=0)),np.abs(np.gradient(r_,axis=1))),px);an=np.arctan2(Z_,X_)/(2*math.pi)*24;tk=np.abs(an-np.round(an))/24*2*math.pi*r_
            bd=lambda q,w:np.clip((w-np.abs(r_-q))/gy+.5,0,1);m=np.maximum(np.maximum(bd(r0,.035),bd(r0*.925,.012)),bd(.62,.018));m=np.maximum(m,(np.clip((.05-tk)/gy+.5,0,1))*(r_>r0*.94)*(r_<r0*.985));gnd=((cv2.resize(mt,(W,Hh),interpolation=cv2.INTER_NEAREST)%100==1)&(zz<60)).astype(F);m=(m*gnd*op)[...,None]*(1-card);lu=np.clip(a.mean(2,keepdims=True)*1.25,.45,1.1);a=a*(1-m)+np.array(col[::-1],F)*lu*m
        # 远处化进青白的雾里
        fg=(1-np.exp(-(zz/760)**1.25))[...,None]*.80;st=half(((mt%100==4)|((mt%100==2)&(z>250))).astype(F))[...,None];fg=fg*(1-.72*st);hy=(np.arange(Hh,dtype=F)/Hh)[:,None,None];fc=B('#bccfc6')*(1-sm(.25,.60,hy))+B('#f3dfc0')*sm(.25,.60,hy);a=a*(1-fg*(1-sky_))+fc*fg*(1-sky_)
        # 天：跟线画那套一样的渐变，加勾线的云
        hz=.5+math.tan(c[4])*foc/1080;tt=np.clip(hy/max(.05,hz),0,1);xx=(np.arange(W,dtype=F)/W)[None,:,None];S_=B('#86bcc6')*(1-tt)+B('#f5ecd2')*tt;gl=np.exp(-(((xx-.10)/.42)**2+((hy-hz*.72)/.30)**2))*.6;S_=S_*(1-gl)+B('#fff3cf')*gl;S_=np.broadcast_to(S_,(Hh,W,3)).copy();cl=s.cloud
        for az,el,wd,fl,op in((-.62,.17,.34,0,.95),(-.28,.235,.24,1,.8),(.02,.12,.30,0,.9),(.30,.30,.30,1,.85),(.58,.16,.34,0,.95)):
            d=az-t*.0012;x=W/2+math.tan(d)*foc*W/1920;y=Hh*hz-math.tan(el)*foc*W/1920;w=int(wd*foc*W/1920);h=int(w*.24);q=cv2.resize(cl[:,::-1] if fl else cl,(w,h),interpolation=cv2.INTER_AREA);x0,y0=int(x-w/2),int(y-h/2);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(Hh,y0+h)
            if X1>X0 and Y1>Y0:r=q[Y0-y0:Y1-y0,X0-x0:X1-x0];al=r[...,3:]*op;S_[Y0:Y1,X0:X1]=S_[Y0:Y1,X0:X1]*(1-al)+r[...,:3]*al
        a=a*(1-sky_*(1-card))+(S_*(1-np.clip(ln,0,1)*0))*sky_*(1-card)
        # 人：不抹、不勾，原样放上去
        a=a*(1-card)+np.clip(base,0,1)*card if 1 else a
        yy,xv=np.mgrid[0:Hh,0:W].astype(F);vg=1-.16*np.clip(((xv/W-.5)/.62)**2+((yy/Hh-.47)/.72)**2-.30,0,1);gr=np.random.default_rng(7).normal(0,1,(Hh,W)).astype(F);gr=cv2.GaussianBlur(gr,(0,0),.8)*.010+cv2.GaussianBlur(gr,(0,0),3)*.05;a=a*(vg+gr)[...,None]
        return (np.clip(a,0,1)*255+.5).astype(np.uint8)
def aim(p,h,q,hq):
    """镜头站在 p 上方 h 米，看向 q 上方 hq 米"""
    y0=H(*p)+h;y1=H(*q)+hq;d=np.array(q,float)-p;return [p[0],y0,p[1],math.atan2(*d),math.atan2(y1-y0,np.linalg.norm(d))]
CY=-.36;FW=np.array([math.sin(CY),math.cos(CY)]);RT=np.array([math.cos(CY),-math.sin(CY)])   # 定稿机位的朝向，正对巨剑
def look(P,dist,side,hgt_,foc,cy):c=np.array(P)-FW*dist-RT*side;return [c[0],H(*P)+hgt_,c[1],CY,math.atan2(-hgt_,dist)-math.atan((.5-cy)*1080/foc)]
if __name__=='__main__':
    M=Stage();sc=float(sys.argv[2]);W=int(1920*sc);P=(.3,5.6);P2=tuple(np.array(P)+RT*1.42-FW*.18);I=[]
    A=[who('yu',figs.body(.5,eyes='open',mouth='smile',armR=.14,armL=-.2,tilt=.04),P),who('ferret',figs.trot(.5,eyes='happy',tilt=-.12),P2,1)]
    for k in sys.argv[1]:
        t0=time.time();c,f=(look(P,6.4,.35,.95,1500,.885),1500) if k=='全' else (look(P,3.3,-.62,.95,1600,1.10),1600);I.append(M.frame(6.4,c,f,A,W,W*9//16,14 if sc>.7 else 5));print(k,'%.1fs'%(time.time()-t0),flush=True)
    cv2.imwrite(sys.argv[3],np.vstack(I),[1,94])
