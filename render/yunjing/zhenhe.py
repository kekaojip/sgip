# -*- coding: utf-8 -*-
"""真鹤：一根根羽毛画出来的写实丹顶鹤头，给「画风三级跳」用。make() 返回 1920x1080 预乘 BGRA"""
import math,cv2,numpy as np
F=np.float32
def _cur(P,n=900):
    P=np.array(P,float); k=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]); from scipy.interpolate import CubicSpline
    t=np.linspace(0,k[-1],n); return CubicSpline(k,P)(t),t/k[-1]
def make(open_=0.,crumb=True,seed=2):
    S=1; W,H=1920,1080; r=np.random.RandomState(seed)
    C,tt=_cur([(742,476,50),(806,432,120),(925,410,178),(1050,470,176),(1140,600,150),(1180,780,138),(1190,960,146),(1180,1180,170)])
    from scipy.spatial import cKDTree
    yy,xx=np.mgrid[0:H:2,0:W:2].astype(F); q=np.stack([xx,yy],-1).reshape(-1,2); d,i=cKDTree(C[:,:2]).query(q); T=np.gradient(C[:,:2],axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([T[:,1],-T[:,0]],1) # N 朝头顶、朝脖子后侧
    s=((q-C[i,:2])*N[i]).sum(1)/C[i,2]; dn=d/C[i,2]; t=tt[i]; sh=yy.shape; rs=lambda a:a.reshape(sh)
    s,dn,t=rs(s),rs(dn),rs(t); Ti=T[i].reshape(*sh,2); Ni=N[i].reshape(*sh,2)
    nz=np.sqrt(np.clip(1-np.minimum(dn,1)**2,0,1)); nx=Ni[...,0]*s; ny=Ni[...,1]*s; L=np.array([-.50,-.62,.60]); L/=np.linalg.norm(L); lam=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1); rim=np.clip(nx*.75+ny*-.2,0,1)**2*(1-nz)
    lig=.30+.86*lam; ao=1-.35*np.clip((dn-.72)/.28,0,1); lig*=ao
    # 花色：头顶红、脸和喉到脖子前面黑、眼后到脖子后面白
    wob=.05*np.sin(t*46)+.03*np.sin(t*91+1); red=np.clip((s-(.47+wob+np.clip((t-.30)*3.2,0,2)))*14,0,1)*np.clip((.36-t)*30,0,1)*np.clip((t-.035)*40,0,1)
    edge=np.interp(t,[0,.07,.16,.24,.34,.5,1],[.40,.30,.05,-.30,-.42,-.10,.10])+wob; blk=np.clip((edge-s)*13,0,1); col=np.zeros((*sh,3),F); col[:]=(226,234,238); col=col*(1-blk[...,None])+np.array((44,40,42),F)*blk[...,None]; col=col*(1-red[...,None])+np.array((38,40,176),F)*red[...,None]
    big=lambda a:cv2.resize(a.astype(F),(W,H),interpolation=cv2.INTER_LINEAR); L_,C_,Tx,Ty,D_,Rd,Bk=big(lig),big(col),big(Ti[...,0]),big(Ti[...,1]),big(dn),big(red),big(blk); Rm=big(rim)
    al=np.clip((1.0-D_)*C[:,2].mean()/2.2,0,1); al=np.where(D_<1,al,0); im=C_*(L_*.86)[...,None]+np.array((120,96,70),F)*Rm[...,None]*.5; A=(np.clip(al,0,1)*255).astype(np.uint8); im=im.clip(0,255).astype(np.uint8)
    # 一根根羽毛：先长后短，顺着流向往后倒
    ii=np.argwhere(D_<1.0)
    for n,ln,wd,jit in ((26000,30,3,.30),(42000,19,2,.34),(52000,11,1,.42)):
        for y,x in ii[r.randint(0,len(ii),n)]:
            if Rd[y,x]>.5 and ln>12: continue
            f=.45 if Rd[y,x]>.5 else 1.35 if Bk[y,x]<.3 and y>760 else 1.; a=math.atan2(Ty[y,x],Tx[y,x])+r.normal(0,jit*.6)+.18*math.sin(x*.02+y*.013); l=ln*f*r.uniform(.6,1.25); x2,y2=int((x+l*math.cos(a))*8),int((y+l*math.sin(a))*8); b=L_[y,x]*r.normal(1.,.12); c=np.clip(C_[y,x]*b*(1.05 if Bk[y,x]<.5 else r.choice([.7,1.,1.7]))+(Rm[y,x]*70),0,255)
            cv2.line(im,(int(x)*8,int(y)*8),(x2,y2),[float(v) for v in c],wd,cv2.LINE_AA,3); D_[y,x]>.93 and r.rand()<.55 and cv2.line(A,(int(x)*8,int(y)*8),(x2,y2),255,wd,cv2.LINE_AA,3)
    for y,x in np.argwhere((Rd>.45)&(D_<1))[r.randint(0,((Rd>.45)&(D_<1)).sum(),7000)]: v=L_[y,x]*r.uniform(.55,1.5); cv2.circle(im,(int(x)*8,int(y)*8),int(8*r.uniform(1.2,3.2)),[float(k) for k in np.clip(np.array((40,42,168))*(.75+.25*v)*L_[y,x]*1.15,0,255)],-1,cv2.LINE_AA,3); r.rand()<.12 and cv2.circle(im,(int(x)*8-8,int(y)*8-10),6,(96,104,214),-1,cv2.LINE_AA,3) # 红顶是疙疙瘩瘩的皮
    # 喙
    def beak(up):
        n=420; u=np.linspace(0,1,n); x=735-560*u; e_=np.clip((u-.80)/.20,0,1)**1.8; mid=483+30*u+2*np.sin(u*9); top=(438+44*u**1.4-10*np.sin(u*3.1)); top=top+(mid-top)*e_*.92; bot=(530-10*u+4*np.sin(u*4)); bot=bot+(mid+4-bot)*e_*.9; dy=open_*70*u; return (np.stack([x,top],1),np.stack([x,mid],1)) if up else (np.stack([x,mid+3+dy*.6],1),np.stack([x,bot+dy],1))
    for up in (0,1):
        a_,b_=beak(up); n=len(a_)
        for k in range(n-1):
            u=k/n; m=40
            for j in range(m):
                v=(j+.5)/m; p=a_[k]*(1-v)+b_[k]*v; p2=a_[k]*(1-(j+1)/m)+b_[k]*((j+1)/m); sh_=(.50+.75*math.exp(-((v-.26)/.20)**2)+.12*(1-v)) if up else (.42+.28*math.exp(-((v-.35)/.3)**2)); base=np.array((92,122,132))*(1-u)+np.array((118,164,182))*u; c=np.clip(base*sh_*(1+.05*math.sin(k*.33+j)+r.normal(0,.03)),0,255); cv2.line(im,(int(p[0]*8),int(p[1]*8)),(int((p[0]-1.6)*8),int(p2[1]*8)),[float(q) for q in c],3,cv2.LINE_AA,3); cv2.line(A,(int(p[0]*8),int(p[1]*8)),(int((p[0]-1.6)*8),int(p2[1]*8)),255,3,cv2.LINE_AA,3)
    a_,b_=beak(1); cv2.polylines(im,[np.int32(b_*8)],False,(30,34,38),4,cv2.LINE_AA,3); cv2.ellipse(im,(628,462),(34,6),-3,0,360,(26,30,34),-1,cv2.LINE_AA); cv2.ellipse(im,(626,458),(36,5),-3,180,360,(170,196,204),1,cv2.LINE_AA)
    for k in range(46): x=730-r.uniform(0,520); y0=446+(735-x)*.075; cv2.line(im,(int(x),int(y0+r.uniform(2,24))),(int(x-r.uniform(14,60)),int(y0+r.uniform(3,26))),(74,100,112),1,cv2.LINE_AA)
    # 喙根的短羽压住接缝
    for _ in range(2600): y=r.uniform(432,536); x=r.normal(742,13); a=r.normal(.0,.35); l=r.uniform(12,30); dark=y>452; c=np.array((38,34,36))*r.uniform(.6,1.5); cv2.line(im,(int(x),int(y)),(int(x+l*math.cos(a)),int(y+l*math.sin(a))),[float(v) for v in c],1,cv2.LINE_AA); cv2.circle(A,(int(x),int(y)),2,255,-1)
    # 眼睛
    ex,ey=846,420; cv2.ellipse(im,(ex,ey),(43,35),-6,0,360,(34,32,36),-1,cv2.LINE_AA)
    for k in range(60): q=r.uniform(0,6.28); R=r.uniform(34,46); cv2.circle(im,(int(ex+R*math.cos(q)),int(ey+R*.82*math.sin(q))),r.randint(2,4),[float(v) for v in np.array((62,58,66))*r.uniform(.5,1.4)],-1,cv2.LINE_AA)
    e=np.zeros((80,80,3),F); Y,X=np.mgrid[-40:40,-40:40].astype(F); R=np.hypot(X,Y); th=np.arctan2(Y,X); ir=np.clip(1-R/31,0,1); base=np.array((26,58,104),F); g=(.55+.9*np.clip((Y+10)/40,0,1))[...,None]*(1+.22*np.sin(th*38)*np.clip((R-13)/14,0,1))[...,None]; e=base*g*1.25; e[R<14.5]=(8,7,8); e*=np.clip((31-R)/3,0,1)[...,None]*.9+.1; hl=np.exp(-(((X+10)/7)**2+((Y+12)/6)**2)**2)[...,None]; e=e*(1-hl)+255*hl; e+=np.array((90,70,50),F)*np.exp(-(((X-8)/12)**2+((Y-16)/5)**2))[...,None]; m=np.clip(31.5-R,0,1)[...,None]; pt=im[ey-40:ey+40,ex-40:ex+40]; pt[:]=(pt*(1-m)+np.clip(e,0,255)*m).astype(np.uint8)
    cv2.ellipse(im,(ex,ey-6),(39,30),-6,196,344,(22,20,24),7,cv2.LINE_AA); cv2.ellipse(im,(ex,ey-15),(46,34),-6,200,335,(84,80,92),2,cv2.LINE_AA)
    if crumb: # 嘴边的包子渣
        for _ in range(34):
            u=r.uniform(.30,.99)**.8; x=735-560*u; y=483+30*u+r.normal(2,8); R=r.uniform(4,15)*(1.2-u*.4); P=[(x+R*r.uniform(.7,1.15)*math.cos(q),y+R*r.uniform(.6,1.)*math.sin(q)) for q in np.linspace(0,6.28,9)[:-1]]; P=np.array(P)
            for tgt,cl in ((im,(178,206,222)),(A,255)): cv2.fillPoly(tgt,[np.int32(P*8)],cl,cv2.LINE_AA,3)
            cv2.fillPoly(im,[np.int32((P*.72+np.array([x,y])*.28+(-1.5,-2.5))*8)],(236,246,252),cv2.LINE_AA,3)
    al=A.astype(F)/255; al=cv2.GaussianBlur(al,(0,0),.8); far=cv2.GaussianBlur(im,(0,0),5); k=np.clip((np.arange(H)-820)/240,0,1)[:,None,None]; o=im*(1-k)+far*k; return np.dstack([o*al[...,None],al*255]).astype(F)
if __name__=='__main__':
    import sys,time; t=time.time(); q=make(); bg=np.zeros((1080,1920,3),F); bg[:]=np.linspace(150,70,1080)[:,None,None]*np.array((1.1,1.,.8)); a=q[...,3:]/255; cv2.imwrite(sys.argv[1],(bg*(1-a)+q[...,:3]).clip(0,255).astype(np.uint8),[1,90]); print(time.time()-t)
