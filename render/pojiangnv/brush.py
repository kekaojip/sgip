"""怪诞画笔库：黑白灰手绘线 + 唯一的红。坐标一律按 1600x900 写，内部 2 倍超采样。
常用：fill 填形 / loose 松散断线（主力描边）/ ink 单笔 / limbs 写实四肢 / woolc 毛边 / brush 干笔触
      ridge 山脊 / leafs 草木线团 / grass 草 / paint+mask 做阴影 / text 字 / light 压暗四周"""
import numpy as np, cv2, os, glob
from PIL import Image, ImageDraw, ImageFont
W,H,S=1600,900,2
rng=np.random.default_rng(7)
def new(c): 
    a=np.zeros((H*S,W*S,3),np.uint8); a[:]=c; return a
def g(v): return (v,v,v)
def spl(p,closed=False,n=14):
    p=np.array(p,float)
    q=np.vstack([p[-1],p,p[0],p[1]]) if closed else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]])
    out=[];t=np.linspace(0,1,n,endpoint=False)[:,None]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(p[-1:])
    return np.vstack(out)
def lin(p,closed=False):
    p=np.array(p,float); 
    return np.vstack([p,p[:1]]) if closed else p
def resamp(p,step=4):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    n=max(int(d[-1]/step),2); u=np.linspace(0,d[-1],n)
    return np.c_[np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])]
def sn(n,k):
    m=max(int(n/k),2)+2
    return np.interp(np.linspace(0,m-1,n),np.arange(m),rng.normal(0,1,m))
def _poly(im,p,c):
    cv2.fillPoly(im,[np.round(p*S*16).astype(np.int32)],c,cv2.LINE_AA,4)
def fill(im,p,c,smooth=True):
    _poly(im,spl(p,True) if smooth else np.array(p,float),c)
def mask(p,smooth=True):
    m=np.zeros((H*S,W*S),np.uint8); _poly(m,spl(p,True) if smooth else np.array(p,float),255); return m
def paint(im,m,c,a=1.):
    ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]
    if len(ys)==0: return
    s=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; k=(m[s]/255.*a)[...,None]
    im[s]=(im[s]*(1-k)+np.array(c)*k).astype(np.uint8)
def ink(im,p,w=4,c=(12,12,12),wob=.7,taper=.35,smooth=True,closed=False,k=9):
    q=resamp(spl(p,closed) if smooth else lin(p,closed),3); n=len(q)
    q=q+np.c_[sn(n,k),sn(n,k)]*wob
    d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]+1e-6; nn=np.c_[-d[:,1],d[:,0]]
    u=np.linspace(0,1,n); e=np.ones(n) if closed else np.clip(np.minimum(u,1-u)/max(taper*.5,1e-3),0,1)**.6
    ww=w*.5*(e*.9+.1)*(1+.2*sn(n,14))
    ww=np.maximum(ww,.25)[:,None]
    _poly(im,np.vstack([q+nn*ww,(q-nn*ww)[::-1]]),c)
def hatch(im,x,y,w,h,ang=.9,gap=7,c=(12,12,12),t=1.6):
    for i in np.arange(0,w,gap):
        j=rng.normal(0,2,4); ink(im,[(x+i+j[0],y+j[1]),(x+i-h*np.cos(ang)+j[2],y+h*np.sin(ang)+j[3])],t,c,.4,.8)
def _font(name):
    if os.path.isabs(name) and os.path.exists(name): return name
    for pat in (name, 'NotoSansCJK-B*', 'NotoSansCJK*', 'wqy-*', '*CJK*'):
        for root in ('/usr/share/fonts','/usr/local/share/fonts',os.path.expanduser('~/.fonts'),os.path.expanduser('~/.local/share/fonts')):
            r=glob.glob(f'{root}/**/{pat}',recursive=True)
            if r: return sorted(r)[0]
    raise SystemExit('找不到中文字体：装 fonts-noto-cjk，或给 text() 传字体绝对路径')
def reseed(s):
    """同一个种子画出来的线完全一样，引擎靠它保证每个图层可重复"""
    rng.bit_generator.state=np.random.default_rng(s).bit_generator.state
def text(im,s,x,y,size,c,font='NotoSansCJK-Black.ttc',stroke=0,sc=(0,0,0),anchor='mm',rot=0,wob=0,alpha=1.):
    p=_font(font); f=ImageFont.truetype(p,int(size*S),index=2 if 'CJK' in p else 0)
    L=Image.new('L',(W*S,H*S),0);O=Image.new('L',(W*S,H*S),0)
    ImageDraw.Draw(L).text((x*S,y*S),s,255,f,anchor=anchor)
    ImageDraw.Draw(O).text((x*S,y*S),s,255,f,anchor=anchor,stroke_width=int(stroke*S))
    A,B=np.array(O),np.array(L)
    if rot:
        M=cv2.getRotationMatrix2D((x*S,y*S),rot,1);A=cv2.warpAffine(A,M,(W*S,H*S));B=cv2.warpAffine(B,M,(W*S,H*S))
    if wob:
        n1=cv2.resize(rng.normal(0,1,(90,160)).astype(np.float32),(W*S,H*S),interpolation=cv2.INTER_CUBIC)*wob
        n2=cv2.resize(rng.normal(0,1,(90,160)).astype(np.float32),(W*S,H*S),interpolation=cv2.INTER_CUBIC)*wob
        X,Y=np.meshgrid(np.arange(W*S,dtype=np.float32),np.arange(H*S,dtype=np.float32))
        A=cv2.remap(A,X+n1,Y+n2,1);B=cv2.remap(B,X+n1,Y+n2,1)
    if stroke: paint(im,A,sc,alpha)
    paint(im,B,c,alpha)
def light(im,cx,cy,rx,ry,lo,hi):
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    d=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2); m=lo+(hi-lo)*np.exp(-d**2*1.1)
    m=cv2.resize(m,(W*S,H*S))[...,None]
    return np.clip(im*m,0,255).astype(np.uint8)
def grain(im,a=5,blot=.07):
    n=rng.normal(0,a,(H*S//2,W*S//2)).astype(np.float32); n=cv2.resize(n,(W*S,H*S))
    b=sum(cv2.resize(rng.normal(0,1,(9*q,16*q)).astype(np.float32),(W*S,H*S),interpolation=cv2.INTER_CUBIC) for q in(1,3,8))*blot/2
    return np.clip(im*(1+b[...,None])+n[...,None],0,255).astype(np.uint8)
def save(im,f): cv2.imwrite(f,cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA))

K=(8,8,8)            # 墨
RED=(30,22,186)      # 全片唯一的颜色（BGR）
def loose(im,p,w=4,c=K,wob=1.2,smooth=True,gap=.12,dbl=.35,closed=False):
    """松散断线：分段下笔，偶尔重描一笔"""
    q=resamp(spl(p,closed) if smooth else lin(p,closed),4); n=len(q); i=0
    while i<n-3:
        L=int(rng.uniform(22,75)); a=q[i:min(i+L,n)]
        if len(a)>3:
            ink(im,a[::3] if len(a)>9 else a,w*rng.uniform(.65,1.35),c,wob,.55)
            if rng.random()<dbl: ink(im,(a+rng.normal(0,1.6,2))[::3] if len(a)>9 else a,w*.4,c,wob,.9)
        i+=L-3 if rng.random()>gap else L+int(rng.uniform(1,5))
def limbs(im,Ls,v,lw=5):
    def poly(p,w,e):
        q=resamp(spl(p),4); u=np.linspace(0,1,len(q)); ww=np.interp(u,np.linspace(0,1,len(w)),w)/2+e
        d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]+1e-6; nn=np.c_[-d[:,1],d[:,0]]*(ww+sn(len(q),12)*.5)[:,None]
        P=np.vstack([q+nn,(q-nn)[::-1]]); _poly(im,P,cc)
        for j in(0,-1): cv2.circle(im,tuple(int(z*S) for z in q[j]),int(ww[j]*S),cc,-1,cv2.LINE_AA)
    cc=K
    for p,w in Ls: poly(p,w,lw*.62)
    cc=g(v)
    for p,w in Ls: poly(p,w,0)
def brush(im,x0,x1,y0,y1,n,lo,hi,a=.35,L=(60,260),w=(6,26)):
    B=np.zeros_like(im)
    for i in range(n):
        x,y=rng.uniform(x0,x1),rng.uniform(y0,y1); l=rng.uniform(*L); ww=rng.uniform(*w); p=[(x,y),(x+l*.5,y+rng.normal(0,5)),(x+l,y+rng.normal(0,6))]
        ink(B,p,ww,g(int(rng.uniform(lo,hi))),2,.8)
    k=(B[...,0]>0); im[k]=(im[k]*(1-a)+B[k]*a).astype(np.uint8)
def ridge(im,pts,v,amp=16,wl=52,hl=None,w=4):
    q=resamp(spl(pts),4); s=np.arange(len(q))*4+sn(len(q),16)*16
    y=q[:,1]-np.abs(np.sin(s*np.pi/wl))*amp*(1+.5*sn(len(q),30))+sn(len(q),4)*1.6
    e=np.c_[q[:,0],y]; fill(im,np.vstack([e,[(1640,900),(-40,900)]]),g(v),False)
    if hl: 
        o=np.vstack([e,np.c_[e[:,0]-14,e[:,1]+18+22*np.clip(sn(len(e),14),0,2)][::-1]]); fill(im,o,g(hl),False)
    loose(im,e[::4],w,K,.8,False,.2); return e
def leafs(im,x0,x1,y0,y1,n,c=K,w=3):
    for i in range(n):
        x,y=rng.uniform(x0,x1),rng.uniform(y0,y1); m=int(rng.integers(3,7)); r=rng.uniform(9,20); p=[]
        for j in range(m*4): a=np.pi*(j%4)/3; p.append((x+(j//4)*r*1.5-r*.7*np.cos(a),y-(j//4)*rng.uniform(-3,9)-r*.8*np.sin(a)))
        ink(im,p,w,c,1,.8)
def grass(im,x,y,n=6,h=26,c=K,w=3.2):
    for i in range(n): d=rng.normal(0,10); ink(im,[(x+i*6-n*3,y),(x+i*6-n*3+d*.4,y-h*.6),(x+i*6-n*3+d,y-h*rng.uniform(.6,1.2))],w,c,.4,.9)
def rot(p,o,a,k=1.):
    c,s=np.cos(a),np.sin(a); return [(o[0]+k*(x*c-y*s),o[1]+k*(x*s+y*c)) for x,y in p]
def woolc(p,amp=7,wl=22):
    q=resamp(spl(p,True),3); d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]+1e-6; n=np.c_[d[:,1],-d[:,0]]
    n*=np.sign(np.sum(n*(q-q.mean(0)),1).mean()); s=np.arange(len(q))*3+sn(len(q),12)*9
    return q+n*(np.abs(np.sin(s*np.pi/wl))*amp*(1+.45*sn(len(q),16)))[:,None]
