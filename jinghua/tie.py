# 贴图：全部代码算出来的
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from jin import tex
def G(s):return np.random.default_rng(s)
def nse(h,w,sy,sx,seed,wrap=False):
    """一层平滑噪声，sx sy 是一个起伏多少像素"""
    ny,nx=max(2,int(round(h/sy))),max(2,int(round(w/sx)));a=G(seed).random((ny,nx)).astype(np.float32)
    if wrap:a=np.pad(a,3,mode='wrap');ky,kx=h/ny,w/nx;b=cv2.resize(a,(int(round((nx+6)*kx)),int(round((ny+6)*ky))),interpolation=cv2.INTER_CUBIC);oy,ox=int(round(3*ky)),int(round(3*kx));return np.clip(b[oy:oy+h,ox:ox+w],0,1)
    return np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC),0,1)
def fbm(h,w,sc,seed,oc=5,an=1.,wrap=False,g=.55):
    s=0;a=1;t=0
    for i in range(oc):
        q=sc/2**i
        if q<1.2:break
        s=s+a*nse(h,w,q*an,q,seed*31+i,wrap);t+=a;a*=g
    s=s/t;return (s-s.mean())/(s.std()*5)+.5
def st(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def H(s):s=s.lstrip('#');return np.array([int(s[i:i+2],16) for i in(0,2,4)],np.float32)/255
def mx(a,b,k):return a+(b-a)*(k[...,None] if np.ndim(k)==2 else k)
def grain(h,w,seed,s=.7):g=G(seed).normal(0,1,(h,w)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),s) if s else g;return g/g.std()
FT={}
def font(sz,k='sans'):
    import subprocess
    if k not in FT:FT[k]=subprocess.run(['fc-match','-f','%{file}|%{index}',{'sans':'Noto Sans CJK SC:style=Black','mid':'Noto Sans CJK SC:style=Medium','serif':'Noto Serif CJK SC:style=Black'}[k]],capture_output=True,text=True).stdout.split('|')
    return ImageFont.truetype(FT[k][0],sz,index=int(FT[k][1]))
def cracks(h,w,sc,seed,wd=.012,an=1.):f=fbm(h,w,sc,seed,6,an);m=fbm(h,w,sc*1.7,seed+7,3);return np.clip(1-np.abs(f-.5)/wd,0,1)*st(.52,.68,m)
def wall(name,W,Hh,ppm,seed,line=1.2,up='#c9c3b0',low='#4c7463',ads=(),hand=(),peel=1.,base='#8f8a80',old=1.,stk=(),wrapx=0):
    """老楼道的墙：水泥底、白灰、下半截绿漆，一层压一层地掉。y 从下往上，图存成 v 向上"""
    h,w=int(Hh*ppm),int(W*ppm);yy=(np.arange(h)[:,None]/ppm).astype(np.float32);xx=(np.arange(w)[None]/ppm).astype(np.float32);u=ppm
    cem=mx(H(base)*.80,H(base)*1.12,fbm(h,w,.35*u,seed,6));cem=cem*(1+.05*grain(h,w,seed+1,.8)[...,None]);hc=.35+.18*(fbm(h,w,.06*u,seed+2,5)-.5)+.035*grain(h,w,seed+3,.9)
    lime=mx(H(up)*.86,H(up)*1.04,fbm(h,w,.8*u,seed+4,6));lime=mx(lime,H('#a48f68'),.42*old*st(.50,.80,fbm(h,w,.5*u,seed+5,5,2.2))+.12*st(.5,.7,fbm(h,w,.05*u,seed+6,4)))
    # 从上往下淌的水渍
    dr=st(.55,.80,fbm(h,w,.035*u,seed+8,4,26.))*st(.35,.75,fbm(h,w,.6*u,seed+9,3,1.5))*st(.2,Hh,yy)*old;lime=mx(lime,H('#6f5a3c'),.55*dr)
    roll=.5+.10*(nse(h,w,.006*u,.012*u,seed+10)-.5)+.05*(fbm(h,w,.02*u,seed+11,3)-.5)+.012*grain(h,w,seed+12,1.)
    f1=fbm(h,w,.55*u,seed+20,7,1.);f1b=fbm(h,w,.05*u,seed+21,5);dmp=st(.55,0.,yy)*.16+st(Hh-.35,Hh,yy)*.08;p1=f1*.78+f1b*.22+dmp*old;t1=.66-.03*(peel-1);k1=st(t1-.004,t1+.004,p1) # 掉到水泥
    cr=cracks(h,w,.9*u,seed+30,.006);k1=np.maximum(k1,cr*.9*st(.4,.6,f1b))
    c=mx(lime,cem,k1);ro=.93-.03*k1;z=roll*(1-k1)+(hc-.12)*k1
    edge=np.clip(cv2.GaussianBlur(k1,(0,0),2.2*u/800)-k1,0,1);c=c*(1-.35*cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(k1,(0,0),1.2),cv2.CV_32F)),(0,0),1.2)[...,None].clip(0,1));z=z+.10*edge*(1-k1)
    if line:
        ln=line+.004*(nse(1,w,1,.25*u,seed+40)-.5)+.0025*grain(1,w,seed+41,3.);g=st(.0015,-.0015,yy-ln)
        green=mx(H(low)*.82,H(low)*1.10,fbm(h,w,.7*u,seed+42,5));green=green*(1+.03*(nse(h,w,.35*u,.004*u,seed+43)-.5)[...,None]*2);green=mx(green,H(low)*.55+.06,.5*st(.5,.8,fbm(h,w,.25*u,seed+44,5,1.6)));green=mx(green,H('#8fa091'),.35*st(.62,.80,fbm(h,w,.012*u,seed+45,3))*st(.45,.7,fbm(h,w,.5*u,seed+46,3)))
        f2=fbm(h,w,.42*u,seed+50,7);f2b=fbm(h,w,.03*u,seed+51,4);p2=f2*.74+f2b*.26+st(.45,0.,yy)*.13*old+st(.12,0.,np.abs(yy-line+.05))*.03;t2=.635-.03*(peel-1);k2=st(t2-.003,t2+.003,p2);chip=st(.70,.715,fbm(h,w,.018*u,seed+52,3))*st(.55,.66,fbm(h,w,.3*u,seed+53,3));k2=np.maximum(k2,chip);kg=g*(1-k2)*(1-k1)
        brush=.5+.12*(nse(h,w,.30*u,.0022*u,seed+54)-.5)+.06*(fbm(h,w,.05*u,seed+55,3)-.5)+.01*grain(h,w,seed+56,1.)
        c=mx(c,green,kg);ro=ro*(1-kg)+kg*(.40+.25*st(.4,.8,fbm(h,w,.2*u,seed+57,5)));z=z*(1-kg)+(brush+.17)*kg;e2=np.clip(cv2.GaussianBlur(kg,(0,0),1.6*u/800)-.5,0,.5)*2;curl=kg*(1-e2);z=z+.22*curl;c=c*(1+.22*curl[...,None]);sh=np.clip(cv2.GaussianBlur(kg,(0,0),2.6*u/800)*(1-kg),0,1);c=c*(1-.55*sh[...,None])
    # 刻痕、蹭痕、底下的脏
    sc=np.zeros((h,w),np.float32);r=G(seed+60)
    for i in range(int(W*16)):
        x,y=r.random()*w,r.random()*1.6*u;l=(.03+r.random()**3*.35)*u;a=r.normal(0,.5);cv2.line(sc,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(.3+.7*r.random()),1,cv2.LINE_AA)
    c=mx(c,np.clip(c*1.5+.08,0,1),.35*sc);z=z-.06*sc
    d=st(.30,.0,yy+.10*(fbm(h,w,.25*u,seed+61,5)-.5))*.65+st(.10,0,yy)*.3;c=mx(c,H('#2a241c'),np.clip(d*(.5+fbm(h,w,.03*u,seed+62,4)),0,.85));c=mx(c,H('#3a3226'),.30*st(.45,.75,fbm(h,w,1.1*u,seed+63,4))*old);c=c*(1-.35*st(Hh-.5,Hh,yy+.25*(fbm(h,w,.5*u,seed+64,4)-.5)))[...,None]
    for(x,y,rx,ry,a)in hand:q=np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)*(1.4-.8*(fbm(h,w,.12*u,seed+65,5)-.2)));c=mx(c,H('#241d15'),np.clip(a*q*(.6+.8*fbm(h,w,.02*u,seed+66,3)),0,.8));ro=ro*(1-.25*a*q)
    im=lambda A,x,y,rot:_paste(c,z,ro,A,int(x*u),int(y*u),rot)
    for A,x,y,rot in ads:im(A,x,y,rot)
    for A,x,y,rot in stk:im(A,x,y,rot)
    tex(name,np.clip(c,0,1),np.clip(ro,0,1),np.clip(z,0,1),.0042,W,Hh,1 if wrapx else 0);return name
def _paste(c,z,ro,A,cx,cy,rot):
    """A: dict(img RGB 0..1, a 透明, h 厚) 图像坐标上方是顶；c 的 v 向上，所以要翻过来"""
    img,a,hh,rr=A;n=int(np.hypot(*img.shape[:2]))+8
    def big(q,b):o=np.full((n,n)+q.shape[2:],b,np.float32);y0,x0=(n-q.shape[0])//2,(n-q.shape[1])//2;o[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q;return cv2.warpAffine(o,cv2.getRotationMatrix2D((n/2,n/2),rot,1),(n,n),flags=cv2.INTER_LINEAR,borderValue=(b,)*3)[::-1]
    I_,A_,H_=big(img.astype(np.float32),0.),big(a.astype(np.float32),0.),big(hh.astype(np.float32),0.);x0,y0=cx-n//2,cy-n//2;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(c.shape[1],x0+n),min(c.shape[0],y0+n)
    if X1<=X0 or Y1<=Y0:return
    s=(slice(Y0,Y1),slice(X0,X1));q=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));k=A_[q];c[s]=mx(c[s],I_[q],k);z[s]=z[s]+H_[q]*k;ro[s]=ro[s]*(1-k)+rr*k
def stamp(txt,sz,col,seed,al=.7,fr=False,kind='sans'):
    """盖上去的印章小广告：印油不匀"""
    L=txt.split('\n');f=font(sz,kind);W=int(max(f.getlength(t) for t in L))+sz;Hh=int(len(L)*sz*1.25)+sz;im=Image.new('L',(W,Hh),0);d=ImageDraw.Draw(im)
    for i,t in enumerate(L):d.text((W/2,sz*.5+sz*.62+i*sz*1.25),t,255,font=f,anchor='mm')
    if fr:d.rectangle((3,3,W-4,Hh-4),outline=255,width=max(2,sz//12))
    a=np.asarray(im,np.float32)/255;q=fbm(Hh,W,sz*1.2,seed,5);a=cv2.GaussianBlur(a,(0,0),.8)*np.clip(.25+1.5*st(.25,.6,q),0,1)*(.75+.25*grain(Hh,W,seed+1,.8)).clip(.2,1)*al;return np.broadcast_to(H(col),(Hh,W,3)).astype(np.float32),a,np.zeros((Hh,W),np.float32),.8
def sticker(lines,w,h,bg,fg,seed,torn=.0,fr=None):
    """贴纸：lines [(字,字号,颜色)]，边角翘、撕掉一块"""
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);y=0
    if fr:d.rectangle((4,4,w-5,h-5),outline=fr,width=max(2,h//40))
    tot=sum(s*1.22 for _,s,_ in lines);y=(h-tot)/2
    for t,s,c in lines:d.text((w/2,y+s*.61),t,c or fg,font=font(s),anchor='mm');y+=s*1.22
    c=np.asarray(im,np.float32)/255;f=fbm(h,w,min(w,h)*.5,seed,5);c=c*(.80+.24*f)[...,None];c=mx(c,H('#8a7448'),.35*st(.5,.8,fbm(h,w,h*.4,seed+3,4)));xx,yy=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h));e=np.minimum(np.minimum(xx,1-xx)*w,np.minimum(yy,1-yy)*h)/max(1,min(w,h));k=np.ones((h,w),np.float32)
    if torn:r=G(seed+9);cx,cy=r.integers(0,2),r.integers(0,2);q=np.hypot(xx-cx,yy-cy)+.35*(fbm(h,w,h*.3,seed+4,6)-.5);k=st(torn-.004,torn+.004,q);wh=st(torn+.05,torn,q)*k;c=mx(c,H('#e8e2d2'),wh*.9)
    wr=cracks(h,w,h*.5,seed+5,.02);c=c*(1-.18*wr)[...,None];z=.10+.10*st(.10,.0,e)*f+.05*wr;return c,k*st(0,.006,e+.004),z.astype(np.float32),.7
def tile(name,sz,wm,fn,hs):c,r,z=fn(sz,sz);tex(name,np.clip(c,0,1),np.clip(r,0,1),np.clip(z,0,1),hs,wm);return name
# ---------- 可平铺的料子
def cement(h,w,s=100):
    c=mx(H('#5d5a55'),H('#89847b'),fbm(h,w,w*.3,s,8,wrap=True));c=mx(c,H('#3a3631'),.6*st(.55,.8,fbm(h,w,w*.18,s+1,6,wrap=True)));c=mx(c,H('#a19a8c'),.3*st(.6,.8,fbm(h,w,w*.02,s+2,4,wrap=True)));g=grain(h,w,s+3,.7);k=np.clip(1-np.abs(fbm(h,w,w*.5,s+4,7,wrap=True)-.5)/.006,0,1)*st(.5,.6,fbm(h,w,w*.6,s+5,2,wrap=True));c=c*(1+.05*g[...,None])*(1-.6*k[...,None]);pit=st(.70,.78,fbm(h,w,w*.006,s+6,2,wrap=True));return c*(1-.35*pit)[...,None],.62+.30*fbm(h,w,w*.12,s+7,5,wrap=True),.6+.22*(fbm(h,w,w*.05,s+8,6,wrap=True)-.5)+.02*g-.35*k-.12*pit
def wood(h,w,s=200):
    v=np.linspace(0,1,h,endpoint=False)[:,None];wa=.10*(fbm(h,w,w*.9,s,3,.5,wrap=True)-.5)+.02*(fbm(h,w,w*.2,s+1,3,.4,wrap=True)-.5);q=(v+wa)*9;ring=.5+.5*np.sin(2*np.pi*q+3*np.sin(2*np.pi*(v+wa)*2));fib=nse(h,w,2.2,w*.10,s+2,True)*.6+nse(h,w,1.3,w*.05,s+3,True)*.4;pore=st(.72,.86,nse(h,w,1.8,w*.025,s+4,True));c=mx(H('#c9a883'),H('#8d6646'),.65*ring**1.5+.35*fib);c=c*(.86+.28*fbm(h,w,w*.5,s+5,4,.4,wrap=True))[...,None]*(1-.45*pore)[...,None];return c,.62+.2*fib,.6+.10*(fib-.5)-.25*pore-.04*ring
def rust(h,w,s=300):f=fbm(h,w,w*.25,s,7,wrap=True);g=grain(h,w,s+1,.9);c=mx(H('#3a2015'),H('#8a4a22'),st(.35,.65,f));c=mx(c,H('#b06a30'),.5*st(.6,.8,fbm(h,w,w*.05,s+2,5,wrap=True)));return c*(1+.08*g[...,None]),np.full((h,w),.92),.5+.3*(f-.5)+.05*g
def ironp(h,w,s=320):
    f=fbm(h,w,w*.22,s,7,wrap=True);b=fbm(h,w,w*.03,s+1,4,wrap=True);p=f*.7+b*.3;k=st(.635,.645,p);c=mx(H('#d8d8d8')*np.array([.95,.97,1.]),H('#c8c8c8'),fbm(h,w,w*.4,s+2,4,wrap=True));ru,_,zr=rust(h,w,s+3);e=np.clip(cv2.GaussianBlur(k,(0,0),5)-k,0,1);c=mx(c,H('#7a5232'),e*.9);return mx(c,ru*1.0,k),.42*(1-k)+.92*k+.1*b,(.62+.04*b)*(1-k)+(.35+.2*zr)*k
def weave(h,w,s=400,n=64,c0='#ffffff',irr=.5):
    """平纹布：一上一下"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32);ju=n/w;wx=.35*irr*(nse(h,w,h*.12,w*.02,s,True)-.5)*w/n;wy=.35*irr*(nse(h,w,h*.02,w*.12,s+1,True)-.5)*h/n;X=(x+wx)*n/w;Y=(y+wy)*n/h;ix,iy=np.floor(X).astype(int),np.floor(Y).astype(int);a=np.sin(np.pi*(X-ix))**.6;b=np.sin(np.pi*(Y-iy))**.6;ch=((ix+iy)&1).astype(np.float32);up=np.sin(np.pi*(Y-iy))*.5+.5;vp=np.sin(np.pi*(X-ix))*.5+.5;z=np.where(ch>0,a*up,b*vp);z2=np.where(ch>0,b*(1-up)*.5,a*(1-vp)*.5);z=np.maximum(z,z2);r=G(s+2);tx=r.random(n+1)[ix%n];ty=r.random(n+1)[iy%n];tn=np.where(ch>0,tx,ty);sl=nse(h,w,1.5,w*.02,s+3,True);c=H(c0)*np.ones((h,w,1),np.float32)*(.72+.26*z+.10*(tn-.5)*irr*2+.05*(sl-.5))[...,None];return c,.86+.1*z,z*.9+.1*sl
def knit(h,w,s=430,n=22,m=30,c0='#ffffff'):
    """平针毛衣：一列一列的 V 字"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32);X=x*n/w;Y=y*m/h+.10*(nse(h,w,h*.1,w*.1,s,True)-.5);fx=X-np.floor(X);sd=np.abs(fx-.5)*2;fy=(Y+sd*.75)%1;l=np.sin(np.pi*np.clip(fy*1.0,0,1))**.7;st_=np.sin(np.pi*np.clip(sd*.92+.04,0,1))**.6;z=l*st_;ply=.5+.5*np.sin(2*np.pi*(fy*2.2+sd*1.6));z=z*(.85+.15*ply);fz=grain(h,w,s+1,.6);id_=nse(h,w,h/m,w/n*3,s+2,True);c=H(c0)*np.ones((h,w,1),np.float32)*(.42+.58*z+.10*(id_-.5)+.035*fz)[...,None];return c,.95*np.ones((h,w)),z*.92+.02*fz
def skin(h,w,s=460):
    r=G(s);q=nse(h,w,w/90,w/90,s,True);q2=nse(h,w,w/180,w/180,s+1,True);po=st(.68,.85,q);ln=np.clip(1-np.abs(fbm(h,w,w/40,s+2,3,wrap=True)-.5)/.05,0,1);m=fbm(h,w,w*.3,s+3,4,wrap=True);c=np.ones((h,w,3),np.float32)*(.97+.05*(m-.5))[...,None];c=c*np.stack([np.ones((h,w)),1-.05*(m-.5)*2,1-.05*(m-.5)*2],-1);c=c*(1-.07*po)[...,None];return c,.9+.18*(q2-.5)-.05*po,.6-.30*po-.10*ln+.10*q2
def cardb(h,w,s=480):f=fbm(h,w,w*.4,s,6,wrap=True);l=nse(h,w,h*.4,w/120,s+1,True);c=mx(H('#a57c4e'),H('#c29a68'),f)*(.94+.08*l)[...,None];return c*(1+.03*grain(h,w,s+2,.8))[...,None],np.full((h,w),.9),.5+.10*(l-.5)+.12*(f-.5)
def plaster(h,w,s=500):f=fbm(h,w,w*.3,s,7,wrap=True);g=grain(h,w,s+1,1.);c=mx(H('#e9e2d0')*.93,H('#e9e2d0'),f);c=mx(c,H('#b39c70'),.25*st(.55,.8,fbm(h,w,w*.5,s+2,5,wrap=True)));return c*(1+.015*g)[...,None],.9*np.ones((h,w)),.5+.12*(fbm(h,w,w*.02,s+3,4,wrap=True)-.5)+.012*g
def common():
    tile('水泥',2048,2.4,cement,.006);tile('木',2048,1.3,wood,.0010);tile('锈',1024,.6,rust,.002);tile('铁漆',2048,1.1,ironp,.0011);tile('布',1024,.045,lambda h,w:weave(h,w,400,72),.00042);tile('毛衣',1024,.105,knit,.0022);tile('皮肤',1024,.045,skin,.00018);tile('纸板',1024,.8,cardb,.0008);tile('灰墙',2048,2.2,plaster,.003)
# ---------- 单张的东西
def door(name='门漆',w_=1.06,h_=2.04,ppm=1900):
    h,w=int(h_*ppm),int(w_*ppm);u=ppm;s=700;yy=np.arange(h)[:,None]/u;xx=np.arange(w)[None]/u;col=H('#5b2a1f')
    c=mx(col*.78,col*1.15,fbm(h,w,.5*u,s,6))*(1+.05*(nse(h,w,.4*u,.0025*u,s+1)-.5))[...,None];f=fbm(h,w,.30*u,s+2,7);b=fbm(h,w,.014*u,s+3,4);ed=np.minimum(np.minimum(xx,w_-xx),np.minimum(yy,h_-yy));p=f*.62+b*.38+st(.02,0,ed)*.17+st(.25,0,yy)*.10+.22*np.exp(-((xx-.95)**2/.004+(yy-1.03)**2/.03));k=st(.655,.665,p);und=mx(H('#6d6f6c'),H('#7a3d1e'),st(.45,.6,fbm(h,w,.05*u,s+4,5)));kg=st(.625,.635,p)*(1-k);c=mx(c,H('#8f8d84')*.8,kg);c=mx(c,und,k)
    sc=np.zeros((h,w),np.float32);r=G(s+5)
    for i in range(150):
        if i<70:x,y=(.88+r.normal(0,.05))*u,(1.02+r.normal(0,.10))*u;l=(.005+r.random()*.04)*u;a=r.normal(1.2,.8)
        else:x,y=r.random()*w,r.random()**1.4*h;l=(.01+r.random()**3*.35)*u;a=r.normal(0,.9)
        cv2.line(sc,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(.3+.7*r.random()),1+(r.random()<.2),cv2.LINE_AA)
    # 四道爪痕：有东西来过
    for i in range(4):
        P_=np.array([[.30+i*.045+.012*np.sin(q*5+i),1.62-q*.62-.02*i] for q in np.linspace(0,1,40)]);P_[:,0]+=np.linspace(0,.10,40)
        for q in range(39):cv2.line(sc,tuple((P_[q]*u).astype(int).tolist()),tuple((P_[q+1]*u).astype(int).tolist()),1.,int(2+5*np.sin(np.pi*q/39)),cv2.LINE_AA)
    c=mx(c,H('#9a968c')*.9,.8*sc);c=mx(c,H('#1c130d'),.55*st(.35,0,yy+.12*(fbm(h,w,.2*u,s+6,5)-.5))+.0);g=np.exp(-((xx-.93)**2/.006+(yy-1.05)**2/.05)*(1.5-fbm(h,w,.06*u,s+7,4)));c=mx(c,H('#120c08'),.45*g);dr=st(.6,.85,fbm(h,w,.02*u,s+8,4,24.));c=mx(c,H('#2a160e'),.4*dr)
    ro=.38+.22*fbm(h,w,.2*u,s+9,6)+.35*k+.1*g;z=.55+.02*(b-.5)-.18*k-.08*kg-.14*np.clip(sc,0,1)+.004*grain(h,w,s+10,1.);tex(name,np.clip(c,0,1),np.clip(ro,0,1),np.clip(z,0,1),.0028,w_,h_,0)
def paper(name,draw,w,h,wm,seed,bg='#efe8d6',ro=.85,age=.3,hs=.0016,ppi=1):
    im=Image.new('RGB',(w,h),bg);draw(ImageDraw.Draw(im),im);c=np.asarray(im,np.float32)/255;f=fbm(h,w,w*.5,seed,6);c=c*(1-.14*age+.28*age*(f-.5))[...,None];xx,yy=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h));e=np.minimum(np.minimum(xx,1-xx),np.minimum(yy,1-yy)*h/w);c=mx(c,H('#a07a42'),age*.55*np.clip(st(.09,0,e+.05*(f-.5))+.5*st(.55,.8,fbm(h,w,w*.4,seed+1,5)),0,1));wr=cracks(h,w,w*.45,seed+2,.018)+.5*cracks(h,w,w*.2,seed+5,.015);c=c*(1-.12*wr)[...,None];z=.5+.35*(fbm(h,w,w*.5,seed+3,4)-.5)-.10*wr;tex(name,np.clip(c[::-1],0,1),np.full((h,w),ro),np.clip(z[::-1],0,1),hs,wm,wm*h/w,0)
def _fu(d,im):
    w,h=im.size;d.rectangle((0,0,w,h),fill='#b5231b');d.rectangle((w*.05,h*.05,w*.95,h*.95),outline='#d9a63c',width=w//60);d.rectangle((w*.075,h*.075,w*.925,h*.925),outline='#d9a63c',width=w//180);t=Image.new('L',(w,h),0);ImageDraw.Draw(t).text((w/2,h*.48),'福',255,font=font(int(w*.66),'serif'),anchor='mm');t=t.rotate(-45,resample=Image.BICUBIC);im.paste(Image.new('RGB',(w,h),'#d9a63c'),(0,0),t)
def _lian(txt):
    def f(d,im):
        w,h=im.size;d.rectangle((0,0,w,h),fill='#a8241b');n=len(txt);q=h/(n+.35)
        for i,t in enumerate(txt):d.text((w/2,q*(i+.68)),t,'#1b110c',font=font(int(min(w*.80,q*.92)),'serif'),anchor='mm')
    return f
def _flyer(d,im):
    w,h=im.size;d.text((w/2,h*.10),'寻人启事','#b01d16',font=font(int(w*.17)),anchor='mm');x0,y0,x1,y1=w*.30,h*.19,w*.70,h*.53;d.rectangle((x0,y0,x1,y1),fill='#9fb3bf');cx=w/2;d.ellipse((cx-w*.105,y0+h*.05,cx+w*.105,y0+h*.225),fill='#d7a985');d.pieslice((cx-w*.115,y0+h*.03,cx+w*.115,y0+h*.20),180,360,fill='#1a1512');d.pieslice((cx-w*.19,y1-h*.10,cx+w*.19,y1+h*.08),180,360,fill='#33465e');d.rectangle((x0,y1,x1,y1+h*.06),fill='#efe8d6')
    for a in(-1,1):d.ellipse((cx+a*w*.045-w*.012,y0+h*.13,cx+a*w*.045+w*.012,y0+h*.147),fill='#1a1512')
    f=font(int(w*.062),'mid')
    for i,t in enumerate(['我儿子，二十四岁，失踪七天','左胳膊有块胎记','谁见到他，跟他说','妈在家等他','三单元三楼']):d.text((w/2,h*(.585+i*.078)),t,'#26211c' if i<3 else '#b01d16',font=f if i<3 else font(int(w*.075)),anchor='mm')
def single():
    door();paper('福',_fu,900,900,.36,900,'#b5231b',.6,.5);paper('联左',_lian('平安即是福'),420,2200,.17,910,'#a8241b',.7,.75);paper('联右',_lian('人在家就在'),420,2200,.17,911,'#a8241b',.7,.75);paper('启事',_flyer,1000,1400,.24,920,'#f2ecdc',.85,.18)
