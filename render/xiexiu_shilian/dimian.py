# -*- coding: utf-8 -*-
"""黄枫谷考场的地面：中间雕花御路，石子镶边，两边灰砖席纹，每个考位一块石台，落枫叶。照故宫的御路、灰砖海墁、御花园石子路来的"""
import math,cv2,subprocess,numpy as np
import real3d as R3
from real3d import B,M,H,box,cyl,part,gridT,sph
RS=np.random.RandomState
def fudiao(svg,w,h,W=600,dep=.035,d=80): # 浮雕：SVG 越白越高，凹处颜色压深
    nx,ny=int(w*d),int(h*d); HH=int(W*h/w)
    q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','-w',str(nx*3)],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HH}" viewBox="0 0 {W} {HH}"><rect width="{W}" height="{HH}" fill="#000"/>{svg}</svg>'.encode(),capture_output=True,check=True).stdout,np.uint8),0).astype(np.float32)/255
    q=cv2.GaussianBlur(cv2.resize(q,(nx,ny),interpolation=cv2.INTER_AREA),(0,0),.9); wide=cv2.GaussianBlur(q,(0,0),5)
    X,Z=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(h/2,-h/2,ny)); V=np.stack([X,q*dep,Z],-1); gz,gx=np.gradient(V[...,1]); N=np.stack([-gx*d,np.ones_like(gx),gz*d],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    k=np.clip(0.30+.74*q-.30*(wide-q).clip(0,1),.2,1.05); C=np.ones((ny*nx,4)); C[:,:3]=k.reshape(-1,1); return V.reshape(-1,3),N.reshape(-1,3),C,gridT(ny,nx)
def yun(x,y,s=1.,f=1): # 一朵卷云
    return f'<g transform="translate({x} {y}) scale({s*f} {s})" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"><path d="M0 0C-34 6 -52 -30 -24 -46C2 -60 24 -34 6 -20"/><path d="M0 0C30 14 66 -4 58 -36C50 -62 14 -58 20 -34"/><path d="M-6 4C-50 34 -92 22 -118 6"/><path d="M8 6C50 34 84 30 104 8"/></g>'
def lian(cx,cy,r,n=12): return ''.join(f'<path transform="rotate({i*360/n} {cx} {cy})" d="M{cx} {cy-r*.52}C{cx-r*.26} {cy-r*.70} {cx-r*.16} {cy-r*.94} {cx} {cy-r}C{cx+r*.16} {cy-r*.94} {cx+r*.26} {cy-r*.70} {cx} {cy-r*.52}Z" fill="#fff"/>' for i in range(n))
def bagua(): # 太极八卦
    s='<circle cx="300" cy="300" r="272" fill="none" stroke="#fff" stroke-width="16"/><circle cx="300" cy="300" r="150" fill="none" stroke="#fff" stroke-width="10"/>'
    for i,g in enumerate(('111','110','101','100','000','001','010','011')):
        for j,c in enumerate(g): y=300-240+j*27; s+=f'<g transform="rotate({i*45} 300 300)">'+(f'<rect x="252" y="{y-8}" width="96" height="16" fill="#fff"/>' if c=='1' else f'<rect x="252" y="{y-8}" width="40" height="16" fill="#fff"/><rect x="308" y="{y-8}" width="40" height="16" fill="#fff"/>')+'</g>'
    s+='<path d="M300 172A128 128 0 0 1 300 428A64 64 0 0 1 300 300A64 64 0 0 0 300 172Z" fill="#fff"/><circle cx="300" cy="236" r="20" fill="#fff"/><circle cx="300" cy="364" r="20" fill="#000"/>'
    return s+''.join(yun(x,y,.36,f) for x,y,f in ((62,72,1),(538,72,-1),(62,560,1),(538,560,-1)))
def yunwen(): return '<rect x="18" y="18" width="564" height="564" fill="none" stroke="#fff" stroke-width="14"/>'+lian(300,300,118)+'<circle cx="300" cy="300" r="42" fill="#fff"/>'+''.join(yun(x,y,.92,f) for x,y,f in ((170,150,1),(430,150,-1),(170,508,1),(430,508,-1)))
def ye(k): # 一片枫叶，边上翘
    a=[(0,-1.),(.10,-.42),(.52,-.52),(.40,-.30),(.98,-.12),(.62,.04),(.78,.40),(.40,.30),(.30,.62),(.10,.36),(0,.5),(-.10,.36),(-.30,.62),(-.40,.30),(-.78,.40),(-.62,.04),(-.98,-.12),(-.40,-.30),(-.52,-.52),(-.10,-.42)]
    V=np.array([(0,0,0)]+[(x,.16*(x*x+z*z)+.10*math.sin(3*x+k),z) for x,z in a]); n=len(a); T=np.array([[0,1+(i+1)%n,1+i] for i in range(n)],np.int32); return part(V,T,(1,1,1),N=np.tile([0,1.,0],(n+1,1)))
YE=('#d8501e','#e8872a','#f0b43a','#b8341c','#e06a24')
def luoye(b,n,seed,ok,x,z,s=.10,y=.03):
    r=RS(seed); c=0
    while c<n:
        X,Z=r.uniform(-x,x),r.uniform(*z); c+=1
        if ok(X,Z): i=r.randint(4); b.put(M(('fye',i),lambda i=i:ye(i),57),(X,y,Z),r.uniform(0,6),s*r.uniform(.7,1.35),(r.uniform(-.12,.12),r.uniform(-.12,.12)),H(YE[r.randint(5)]))
HX=1.15
def ground(b,X=17,z0=-6,z1=50,s=None):
    r=RS(3); P=2.4; b.put(M('kdi2',lambda:R3.plane(-X-1,X+1,z0,z1),41),(0,-.03,0),tint=H('#39433f'))
    n0=int(math.floor(z0/P)); 
    for j in range(n0,int(z1/P)+1): # 御路：八卦、云纹一块隔一块
        z=(j+.5)*P
        if z-P/2<z0-.01 or z+P/2>z1+.01: continue
        t='bg' if j%2==0 else 'yw'; q=.94+.10*r.rand(); b.put(M(('fd',t),lambda t=t:fudiao(bagua() if t=='bg' else yunwen(),2*HX-.04,2*HX-.04),41),(0,.0,z),0,1.,tint=np.array(H('#b9ab8a'))*q)
        box(b,-HX+.01,HX-.01,-.1,.034,round(z-P/2+.005,3),round(z-P/2+.075,3),41,np.array(H('#59686a')),.01)
    for s_ in (-1,1): # 石条、石子花边、石条
        for j in range(int((z1-z0)/1.2)):
            za=z0+j*1.2
            for a,e,c in ((HX,HX+.20,'#8f8a78'),(HX+.52,HX+.70,'#8f8a78')): box(b,*sorted((round(s_*a,3),round(s_*(e-.008),3))),-.1,.036,round(za+.006,3),round(za+1.194,3),41,np.array(H(c))*r.uniform(.86,1.1),.014)
        zz=np.arange(z0,min(z1,z0+34),.105)
        for z in zz:
            for i in range(3):
                wave=abs(((z/1.2)%1)-.5)*4-1; c='#c9492c' if abs(i-1-wave)<.55 else ('#e6dcc2' if r.rand()<.3 else '#45524f'); b.put(M('lss',lambda:sph(7,10,sc=(1,.55,1)),41),(s_*(HX+.255+i*.105+r.uniform(-.01,.01)),.012,z+(i%2)*.05),0,.056*r.uniform(.85,1.1),tint=H(c))
    # 灰砖，横两块竖两块，席纹
    A=HX+.71; U=.66; nx=int(math.ceil((X-A)/U)); nz=int((z1-z0)/U)
    for s_ in (-1,1):
        for i in range(nx):
            for j in range(nz):
                xa=A+i*U; za=z0+j*U; q0=np.array(H('#70828a'))*(.94+.12*math.sin(xa*.7+za*.45)*math.cos(za*.31))
                for k in range(2):
                    c=q0*r.uniform(.80,1.16)*(np.array([1.12,1.02,.90]) if r.rand()<.12 else 1.); u0,u1,v0,v1=(0,U,k*U/2,(k+1)*U/2) if (i+j)%2 else (k*U/2,(k+1)*U/2,0,U); xs=sorted((s_*(xa+u0+.007),s_*(xa+u1-.007)))
                    b.put(M(('zk_',(i+j)%2),lambda w=u1-u0-.014,h=v1-v0-.014:R3.boxm(round(w,3),.12,round(h,3),.012),41),((xs[0]+xs[1])/2,-.060+r.uniform(-.004,.004),za+(v0+v1)/2),0,1.,(0,0),c)
    R3.tufts(b,int(26*(z1-z0)/10),21,lambda x,z:abs(abs(x)-A)<.05 or abs(abs(x)-12.1)<.18 or (abs(x)>A and abs(((abs(x)-A)/U)%1)<.04 and x*7.3%1<.35),x=12.6,z=(z0,z1),k=.42)
    luoye(b,int(26*(z1-z0)),31,lambda x,z:abs(x)>HX and (math.sin(x*.9+z*.5)+math.cos(z*.8-x*.3)>.35 or abs(x)>10.6),12.3,(z0,z1))
def kaowei(b,x,z,f): # 一个考位的石台：浅石心、深石边。f 学生坐的那一头
    zc=z-f*.32; a,h=.86,.92; box(b,x-a,x+a,-.05,.040,zc-h,zc+h,41,'#4c5a5e',.012); box(b,x-a+.09,x+a-.09,-.05,.052,zc-h+.09,zc+h-.09,41,'#a99e84',.012)
