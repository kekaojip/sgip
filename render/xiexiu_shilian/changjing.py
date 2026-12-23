# -*- coding: utf-8 -*-
"""跟着剧情搭的场景。DT 穿越大厅（室内），LIN 后山树林（夜里，长队盘山）。写法：build() 往 B 里放东西，E() 配光，最后 reg() 登记"""
import math,cv2,subprocess,numpy as np
import real3d as R3,real,setsyr
from real3d import B,M,box,cyl,plane,H,R_,E,FIRE,part,gridT,tube,cylm,rockm,tuftm,sph,boxm,noise3,curve,maple_leaf,shell_
F=np.float32
# ---------- 通用：一张 SVG 贴成有颜色的面 ----------
def svgm(svg,W,H_,w,h,d=300,flat=False): # d 每米多少格；flat 平铺在地上
    nx,ny=max(8,int(w*d)),max(8,int(h*d)); q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','-w',str(nx*2)],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H_}" viewBox="0 0 {W} {H_}">{svg}</svg>'.encode(),capture_output=True,check=True).stdout,np.uint8),1)[...,::-1]
    q=cv2.resize(q,(nx,ny),interpolation=cv2.INTER_AREA)/255.; X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(h/2,-h/2,ny)); V=np.stack([X,Y,0*X] if not flat else [X,0*X,Y],-1).reshape(-1,3); C=np.ones((len(V),4)); C[:,:3]=(q**2.2).reshape(-1,3); return V,np.tile([0,1.,0] if flat else [0,0,-1.],(len(V),1)),C,gridT(ny,nx)
def decal(b,key,svg,W,H_,x,y,z,w,h,mat=57,k=1.,yaw=0.,d=300,flat=False): b.put(M(('dc',key,mat),lambda:svgm(svg,W,H_,w,h,d,flat),mat),(x,y,z),yaw,1.,tint=(k,k,k))
def tx(x,y,s,t,f,w=900,fam='Noto Sans CJK SC',a='middle'): return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{s}" text-anchor="{a}" fill="{f}">{t}</text>'
# ================= 穿越大厅 =================
WX=(-3.3,-1.1,1.1,3.3); WZ=7.6; WN=(('1','宫斗'),('2','修仙'),('3','末世'),('4','暂停服务'))
def seat(b,x,z,yaw,n=3,col='#3d7fb0'): # 一排连椅。yaw 0 椅背朝镜头
    c,s=math.cos(yaw),math.sin(yaw); P=lambda u,v:(x+u*c+v*s,z-u*s+v*c)
    for i in range(n):
        u=(i-(n-1)/2)*.58
        for m,yy,v,ln,sz in (('sb',.72,-.24,(-.0,.16),(.50,.46,.045)),('ss',.44,.02,(0,0),(.50,.05,.48))): p=P(u,v); b.put(M(m,lambda sz=sz:boxm(*sz,.02),50),(p[0],yy,p[1]),yaw,1.,(0,0),H(col))
    for u in (-(n*.58)/2+.12,(n*.58)/2-.12): p=P(u,0); cyl(b,p[0],p[1],.025,0,.40,53,'#8a949c')
    p=P(0,.02); b.put(M(('sbar',n),lambda:boxm(n*.58,.05,.06,.01),53),(p[0],.385,p[1]),yaw,1.,(0,0),H('#8a949c'))
def hall():
    b=B(); X,Hh=6.4,3.75; b.put(M('dtf',lambda:plane(-X,X,-5,10),58),tint=H('#b3b7b0')); W='#d3d5c8'; QG='#7fa78c'
    box(b,-X-.2,X+.2,-.1,Hh+.2,9.9,10.1,43,'#c4d2cc'); box(b,-X-.2,-X,-.1,Hh+.1,-5,10,43,W); box(b,X,X+.2,-.1,Hh+.1,-5,10,43,W); box(b,-X-.2,X+.2,Hh+.02,Hh+.2,-5,10,43,'#e6e8e4')
    [box(b,x-.012,x+.012,Hh-.012,Hh+.03,-5,10,50,'#a9b2b2',.002) for x in np.arange(-X+.6,X,1.2)]; [box(b,-X,X,Hh-.012,Hh+.03,z-.012,z+.012,50,'#a9b2b2',.002) for z in np.arange(-4.4,10,1.2)]
    for x in (-4.2,-1.4,1.4,4.2): # 日光灯盘，有一根坏的
        for z in (1.,3.4,5.8): bad=x==1.4 and z==5.8; box(b,x-.62,x+.62,Hh-.05,Hh,z-.17,z+.17,50,'#f2f4f2',.01); [b.put(M('tub',lambda:tube([(-.56,0,0),(.56,0,0)],[.022]*2,(1,1,1),10,8),51),(x,Hh-.07,z+q),tint=np.array([.90,1.,1.04])*(.055 if not bad else .010)) for q in (-.08,.08)]
    # 柜台和窗口
    x0,x1=-4.4,4.4; box(b,x0,x1,0,1.0,WZ-.05,WZ+.5,50,'#d6dcd8',.015); box(b,x0,x1,0,.14,WZ-.07,WZ,50,'#59686f',.004); box(b,x0-.06,x1+.06,1.0,1.06,WZ-.30,WZ+.55,50,'#f1efe6',.015); box(b,x0,x1,.52,.58,WZ-.065,WZ-.04,50,'#3d7fb0',.004)
    for s in (-1,1): box(b,*sorted((s*4.4,s*(X-.0))),.0,1.18,WZ+.02,WZ+.06,43,QG); box(b,*sorted((s*4.4,s*X)),1.18,1.215,WZ+.01,WZ+.06,43,'#4f7a62'); box(b,*sorted((s*(X-.02),s*(X+.02))),0,1.10 if s<0 else 1.18,-5,WZ+.05,43,QG); s>0 and box(b,X-.03,X+.03,1.18,1.215,-5,WZ+.05,43,'#4f7a62')
    box(b,x0,x1,2.28,Hh,WZ+.05,WZ+.30,43,'#d3d5c8'); box(b,x0,x1,2.24,2.30,WZ+.0,WZ+.34,53,'#9aa6ac',.008); [box(b,x-.07,x+.07,1.06,2.26,WZ+.03,WZ+.32,50,'#d3d5c8',.01) for x in (x0+.06,-2.2,0,2.2,x1-.06)]
    for s in (-1,1): box(b,*sorted((s*4.4,s*X)),0,Hh,WZ+.05,WZ+.30,43,'#d3d5c8')
    for x,(n,t) in zip(WX,WN):
        off=t=='暂停服务'; box(b,x-.98,x+.98,2.40,2.86,WZ-.03,WZ+.05,50,'#1d1a1c',.012)
        s='<rect width="100%" height="100%" fill="#1a0808"/>'+tx(40,150,130,n+' 号','#ff5a3a' if not off else '#8a8f92',900,a='start')+tx(980,150,130,t,'#ffc23a' if not off else '#8a8f92',900,a='end'); decal(b,'led'+n,s,1020,210,x,2.63,WZ-.035,1.86,.383,51,.085 if not off else .022,d=260)
        for u in (-.3,.3): box(b,x+u-.10,x+u+.10,1.06,1.075,WZ-.2,WZ-.0,57,'#fbfaf2',.002,.1)
        if off: box(b,x-.9,x+.9,1.06,2.26,WZ+.14,WZ+.17,50,'#8fa0a6',.004); [box(b,x-.9,x+.9,1.10+i*.075,1.115+i*.075,WZ+.125,WZ+.15,50,'#70828a',.002) for i in range(15)]; decal(b,'off','<rect width="100%" height="100%" fill="#fdfbf0"/>'+tx(200,95,64,'去末世了','#c03a2a')+tx(200,165,44,'明天回来','#555b60'),400,200,x,1.66,WZ+.118,.72,.36)
        else: box(b,x-.98,x-.92,1.06,2.26,WZ+.14,WZ+.16,53,'#9aa6ac',.004)
    box(b,-1.1+.52,-1.1+.74,1.06,1.12,WZ-.16,WZ+.02,50,'#7a2f28',.01); cyl(b,-1.1+.63,WZ-.07,.045,1.12,1.24,50,'#c04a3c'); b.put(M('stk',lambda:sph(14,20),50),(-1.1+.63,1.28,WZ-.07),0,.062,tint=H('#d9604e'))
    for i,x in enumerate(np.arange(-4.0,4.1,.9)): # 柜台后面的文件柜
        box(b,x,x+.86,0,2.1,9.5,9.88,50,'#a9b8b6',.012); [box(b,x+.05,x+.81,.12+j*.5,.56+j*.5,9.47,9.5,50,'#bccac6',.01) for j in range(4)]; [box(b,x+.36,x+.5,.36+j*.5,.39+j*.5,9.45,9.47,53,'#7d8a90',.004) for j in range(4)]
    decal(b,'biaoyu','<rect width="100%" height="100%" fill="#d3d5c8"/>'+''.join(tx(110+i*140,140,118,ch,'#c8372a') for i,ch in enumerate('穿越有风险　下凡需谨慎') if ch!='　'),1620,190,0,3.24,WZ+.045,5.0,.586,57,1.,d=260)
    # 锦旗
    def flag(k,t,x,sub):
        s='<rect width="100%" height="100%" fill="#d3d5c8"/><path d="M20 24H380V640L200 720L20 640Z" fill="#c4261f"/><path d="M36 40H364V630L200 702L36 630Z" fill="none" stroke="#f0c24a" stroke-width="7"/>'+''.join(tx(205,205+i*112,98,ch,'#ffd35a',900,'Noto Serif CJK SC') for i,ch in enumerate(t))+tx(200,78,30,sub,'#ffe9a8',700)+''.join(f'<path d="M{24+i*8.9} {642+min(i,40-i)*4}v26" stroke="#f0c24a" stroke-width="5"/>' for i in range(41))
        decal(b,'jq'+k,s,400,760,x,2.05,WZ+.04,.82,1.56,57,1.,d=300); b.put(M('jqg',lambda:tube([(-.47,0,0),(.47,0,0)],[.018]*2,(1,1,1),8,6),53),(x,2.80,WZ+.02),tint=H('#c9973c'))
    flag('1','一去不回',-5.15,'赠 穿越办事处'); flag('2','送走就行',5.45,'赠 二号窗口')
    # 左墙一扇大窗，外面白茫茫
    b.put(M('win_',lambda:(lambda q:(q[0],np.tile([1.,0,0],(4,1)),q[2],q[3]))(tuple(np.array([[0,0,0],[0,0,4.6],[0,1.75,4.6],[0,1.75,0]],float) if i==0 else a for i,a in enumerate(plane(0,1,0,1)))),51),(-X+.02,1.15,1.2),tint=(.060,.066,.070)); [box(b,-X+.0,-X+.09,1.10,2.95,z-.035,z+.035,50,'#f4f5f2',.01) for z in np.linspace(1.2,5.8,4)]; [box(b,-X,-X+.10,y-.04,y+.04,1.16,5.84,50,'#f4f5f2',.01) for y in (1.12,2.05,2.93)]
    # 连椅：靠左墙一排，前面两排背对镜头
    seat(b,-5.55,4.6,math.pi/2,4); seat(b,2.9,4.2,0,4); seat(b,4.9,4.2,0,2,'#3d7fb0'); seat(b,3.4,2.55,0,4)
    # 隔离带
    for x,z in ((-2.35,6.5),(-2.35,4.9),(.15,6.5),(.15,4.9)): cyl(b,x,z,.17,0,.03,53,'#8a949c'); cyl(b,x,z,.026,.03,.92,53,'#b8c2c8'); b.put(M('kno',lambda:sph(12,18),53),(x,.95,z),0,.045,tint=H('#b8c2c8'))
    for x in (-2.35,.15): b.put(M('belt',lambda:(lambda V:part(V.reshape(-1,3),np.vstack([gridT(30,2),gridT(30,2)[:,[0,2,1]]]),(1,1,1)))(np.array([[[0,.82-.16*math.sin(math.pi*u)+q,1.6*u] for q in (0,.055)] for u in np.linspace(0,1,30)])),57),(x,0,4.9),tint=H('#c4261f'))
    # 二号窗口前面地上的框
    st=''.join(f'<path d="M{i*60-60} 0h30l-60 60h-30Z" fill="#26282a"/>' for i in range(16)); s='<rect width="800" height="800" fill="#c9cdca"/><rect width="800" height="60" fill="#f2b81e"/>'+f'<svg width="800" height="60">{st}</svg><rect y="740" width="800" height="60" fill="#f2b81e"/><svg y="740" width="800" height="60">{st}</svg><g transform="rotate(90 400 400)"><rect width="800" height="60" fill="#f2b81e"/><svg width="800" height="60">{st}</svg><rect y="740" width="800" height="60" fill="#f2b81e"/><svg y="740" width="800" height="60">{st}</svg></g><path d="M64 560H736" stroke="#15181a" stroke-width="16"/>'+tx(400,360,118,'请站在框内','#15181a')
    decal(b,'kuang',s,800,800,-1.1,.004,6.35,1.35,1.35,58,1.,d=260,flat=True)
    # 饮水机、盆栽
    box(b,5.75,6.15,0,1.0,6.6,7.0,50,'#eef0ec',.03); cyl(b,5.95,6.8,.15,1.0,1.42,50,'#7fc0dc',.15); box(b,5.72,5.76,.62,.80,6.7,6.9,50,'#4a5a62',.006)
    cyl(b,-6.0,6.9,.17,0,.42,50,'#b5583c',.23); [b.put(M(('fcs',i),lambda i=i:maple_leaf(60+i,('#3f7a35','#5f9a42','#2f6430'),900),47),(-6.0+.22*math.cos(i*2.1),1.05+.24*i,6.9+.15*math.sin(i*2.1)),i,.36) for i in range(4)]; b.put(M('fct',lambda:tube([(0,.3,0),(.03,.8,0),(-.02,1.5,0)],[.035,.03,.02],(1,1,1),8,12),48),(-6.0,0,6.9),tint=H('#7a5a40'))
    return b
# ================= 后山树林 =================
LQ=.62 # 坡陡不陡
def gh(x,z): z_=np.maximum(0,np.asarray(z,float)-6.2); return .20*z_**1.12*LQ*1.25+.0*np.asarray(x)
def pth(z): return np.where(np.asarray(z)<4.5,.75,0)+np.where(np.asarray(z)>=4.5,.75+2.75*np.sin((np.asarray(z,float)-4.5)*.40)*np.minimum(1,(np.asarray(z,float)-4.5)/3),0)
def along(step=.72,z0=4.6,z1=30.): # 沿山路每隔 step 米一个站位：(x,y,z)
    Z=np.linspace(z0,z1,3000); X=pth(Z); s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(X),np.diff(Z)))]); q=np.arange(0,s[-1],step); z=np.interp(q,s,Z); x=pth(z); return np.stack([x,gh(x,z),z],1)
def bigtree(b,x,z,s,seed):
    r=R_(700+seed); y=float(gh(x,z))-.1; P=[(0,-.4,0),(.10,1.6,.05),(-.08,3.4,0),(.12,5.2,.1),(0,6.8,0)]; b.put(M(('bt',seed%3),lambda:tube([np.array(p)*[1+.4*(seed%3-1),1,1] for p in P],[.36,.26,.22,.16,.08],(1,1,1),18,60),48),(x,y,z),r.uniform(0,6),s,tint=H('#5b4a3c'))
    [b.put(M(('bta',i),lambda i=i:tube([(0,.35,0),(.35*math.cos(i*1.6),.08,.35*math.sin(i*1.6)),(.85*math.cos(i*1.6),-.1,.85*math.sin(i*1.6))],[.14,.09,.03],(1,1,1),8,14),48),(x,y+.35*s,z),r.uniform(0,.5),s,tint=H('#5b4a3c')) for i in range(4)]
    for i in range(9): a=i*2.4+seed; h=4.6+.36*i; l=1.9*math.sqrt(max(.08,1-((h-6.)/2.4)**2)); p=np.array([math.cos(a)*l,h,math.sin(a)*l]); b.put(M(('btb',i,seed%2),lambda p=p:tube([(0,3.4+.2*i,0),(p+[0,3.8,0])/2,p],[.09,.05,.02],(1,1,1),8,14),48),(x,y,z),0,s,tint=H('#5b4a3c')); b.put(M(('btl',i%4),lambda i=i:maple_leaf(80+i%4,('#3d6a32','#5c8a3c','#2c5230'),3000),47),(x+p[0]*s,y+p[1]*s,z+p[2]*s),r.uniform(0,6),1.5*s)
def lanm(b,x,y,z,k=1.): b.put(M('lan',lambda:cylm(0,0,0,64,[(.085+.175*math.sin(math.pi*u)**.62+.0035*math.cos(u*88),.44*u) for u in np.linspace(0,1,60)]),51),(x,y,z),0,k,tint=np.array([1.,.30,.07])*.034); cyl(b,x,z,.10*k,y-.03,y+.02,50,'#6d3a26'); cyl(b,x,z,.10*k,y+.42*k,y+.47*k,50,'#6d3a26'); cyl(b,x,z,.007,y+.46*k,y+.62*k,50,'#2a1c16')
LANS=[] # 灯笼的位置，灯光也用它
def _lans():
    out=[]
    for i,z in enumerate((5.4,8.6,11.6,14.8,18.,21.6,25.6)): s=-1 if i%2 else 1; x=float(pth(z))+s*(1.35 if i else 1.65); out.append((x,float(gh(x,z)),z,s))
    return out
LANS=_lans()
def forest():
    b=B(); r=R_(31); nx,nz=220,260; X,Z=np.meshgrid(np.linspace(-26,26,nx),np.linspace(-4,62,nz)); Y=gh(X,Z)+.06*noise3(np.stack([X*.5,0*X,Z*.5],-1).reshape(-1,3),3,4).reshape(X.shape)*np.clip((np.abs(X-pth(Z))-1.1)/1.5,0,1)+np.clip(np.abs(X)-7,0,30)*.10
    b.put(M('ling',lambda:part(np.stack([X,Y,Z],-1).reshape(-1,3),gridT(nz,nx)[:,[0,2,1]],(1,1,1)),56),(0,-.01,0))
    zz=np.linspace(-4,34,700); x=pth(zz); d=np.gradient(x,zz); n=np.stack([1/np.sqrt(1+d*d),-d/np.sqrt(1+d*d)],1); K=9; V=np.array([[(x[i]+n[i,0]*u*(1.02+.10*math.sin(zz[i]*2.3+u*3)),gh(0,zz[i]+n[i,1]*u)+.012-.02*abs(u)**4,zz[i]+n[i,1]*u) for u in np.linspace(-1,1,K)] for i in range(700)],float)
    b.put(M('lup',lambda:part(V.reshape(-1,3),gridT(700,K)[:,[0,2,1]],(1,1,1)),40),tint=(.40,.36,.31))
    for x_,y,z,s in LANS: # 灯杆
        cyl(b,x_,z,.035,y-.1,y+2.35,48,'#5a4030'); box(b,min(x_,x_-s*.42)-.02,max(x_,x_-s*.42)+.02,y+2.24,y+2.29,z-.02,z+.02,42,'#5a4030',.006); lanm(b,x_-s*.40,y+1.62,z)
    # 围绳：路两边一根根木桩，拉着红绳
    zs=np.arange(4.4,30,1.15); 
    for s in (-1,1):
        P=[]
        for z in zs: j=np.interp(z,zz,np.arange(700)).astype(int); px=float(x[j]+n[j,0]*s*1.18); pz=float(z+n[j,1]*s*1.18); py=float(gh(px,pz)); P.append((px,py,pz)); cyl(b,px,pz,.032,py-.1,py+.74,48,'#6b4c36',.028)
        for i,(p,q) in enumerate(zip(P,P[1:])): p,q=np.array(p),np.array(q); m=(p+q)/2+[0,.50,0]; b.put(M(('sheng',s,i),lambda p=p,q=q,m=m:tube([p+[0,.66,0],m,q+[0,.66,0]],[.013]*3,(1,1,1),6,16),57),tint=H('#c23a2a'))
    ok=lambda x_,z,m:abs(x_-float(pth(z)))>m
    T=[(-5.2,6.9,1.),(5.6,8.2,1.1),(-6.8,10.5,1.15),(-4.6,14.2,1.),(6.4,13.4,1.2),(-7.6,17,1.2),(5.4,18.6,1.05),(-5.6,21.5,1.15),(7.2,23.,1.2),(-8.6,26,1.3),(4.9,28.4,1.2),(-3.6,31.,1.2),(1.2,33,1.25),(-10.5,12.,1.3),(10.4,16.5,1.3),(-11.5,20.5,1.3),(11.5,27.,1.4),(8.2,33,1.3),(-9.,34.,1.3),(-13.,29,1.4),(14.,36.,1.4),(-4.8,3.0,1.05),(8.6,5.2,1.15)]
    [bigtree(b,x_,z,s,i) for i,(x_,z,s) in enumerate(T)]
    for i in range(120): z=r.uniform(16,60); x_=r.uniform(-1,1)*(z*.75+6); ok(x_,min(z,34),4. if z<34 else 2.) and bigtree(b,x_,z,r.uniform(1.1,1.6),i)
    for i in range(2600): z=r.uniform(-1,30); x_=r.uniform(-11,11); ok(x_,z,1.25) and b.put(M(('tf',i%4,2),lambda i=i:tuftm(i%4,col=('#4d6a34','#7f9048')),47),(x_,float(gh(x_,z))-.01,z),r.uniform(0,6),r.uniform(.6,1.5))
    for i in range(300): z=r.uniform(0,24); x_=float(pth(z))+r.normal(0,1.8); b.put(M('luoye',lambda:maple_leaf(9,('#c98a3c','#c98a3c','#c98a3c'),1),47),(x_,float(gh(x_,z))+.03,z),r.uniform(0,6),r.uniform(.55,.85),tint=np.array(H(('#ffd9a0','#e8a860','#ffe9b8')[i%3]))*1.2)
    for i in range(34): z=r.uniform(3,26); x_=float(pth(z))+r.choice([-1,1])*r.uniform(1.5,5); s=r.uniform(.12,.42); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x_,float(gh(x_,z))+s*.2,z),i,s,tint=H('#7d7f74'))
    # 木牌
    px,pz=-1.72,6.7; py=float(gh(px,pz)); [cyl(b,px+u,pz+.05,.04,py-.1,py+1.55,48,'#5a4030') for u in (-.62,.62)]; box(b,px-.86,px+.86,py+.82,py+1.62,pz-.02,pz+.03,42,'#8a6240',.012)
    decal(b,'pai','<rect width="100%" height="100%" fill="#c79a66"/><g opacity=".35" stroke="#5a3c22" stroke-width="3" fill="none">'+''.join(f'<path d="M0 {40+i*62}Q200 {20+i*62} 400 {44+i*62}T860 {36+i*62}"/>' for i in range(6))+'</g>'+tx(430,170,104,'此处距机缘','#2a1a10',900,'Noto Serif CJK SC')+tx(430,315,132,'约 三 年','#8f130c',900,'Noto Serif CJK SC'),860,400,px,py+1.22,pz-.026,1.62,.754,57,1.)
    # 大妈的摊：一块布，一摞板凳，价牌
    qx,qz=3.75,5.45; [(box(b,qx+u-.21,qx+u+.21,y0+.24,y0+.28,qz+v-.12,qz+v+.12,42,'#a8784a',.01),[box(b,qx+u+i*.15-.02,qx+u+i*.15+.02,y0,y0+.24,qz+v+j*.07-.02,qz+v+j*.07+.02,42,'#8a5c38',.005) for i in (-1,1) for j in (-1,1)]) for u,v,y0 in ((0,0,0),(0,0,.28),(0,0,.56),(.55,.1,0),(.55,.1,.28),(-.52,.12,0))]
    cyl(b,qx+.95,qz+.1,.03,0,1.2,48,'#5a4030'); decal(b,'jia','<rect width="100%" height="100%" fill="#f0e2bc"/><rect x="10" y="10" width="280" height="380" fill="none" stroke="#a8442c" stroke-width="8"/>'+tx(150,150,100,'板凳','#2a1a10',900,'Noto Serif CJK SC')+tx(150,310,112,'五文','#b5281c',900,'Noto Serif CJK SC'),300,400,qx+.95,1.0,qz+.05,.50,.67)
    return b
# ---------- 光和登记 ----------
NEW={}
def reg(k,build,lk,lit,li,rel,shop,dir_=None): R3.SC[k]=build; R3.LITS[lk]=lit; real.NAME[id(li)]=lk; real.REL[lk]=rel; real.SETLIT[k]=lk; real.SHOPX[lk]=shop; real.TINT[lk]=(1,1,1); NEW[lk]=li; dir_ and real.DIR.__setitem__(lk,dir_)
DTL=dict(setsyr.CJL); LINL=dict(setsyr.CJN)
reg('DT',hall,'DTL',E((0,1,0),(0,0,0),'#c4d4d4','#c4d4d4','#ccd6d2','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=.86,sk=.42,lamps=[(x,3.35,z,2.35,2.62,2.55,.35) for x in (-4.2,-1.4,1.4,4.2) for z in (1.,5.)]+[(-1.1,3.2,8.8,1.6,1.7,1.65,.3),(2.,3.2,8.8,1.4,1.5,1.5,.3)]),DTL,((.70,.70,.68),(.34,.34,.32),(.20,.22,.20),None),.30,(-.25,.8,-.45))
reg('LIN',forest,'LINL',E((-.45,.62,.40),(.20,.27,.40),'#15233f','#2b4266','#56708c','#a9bfd6','#3c526a',fogd=.010,star=1.,expo=1.95,sk=.62,cl=.5,lamps=[FIRE(x-s*.40,y+1.78,z,3.0,.2) for x,y,z,s in LANS]+[FIRE(-1.5,2.5,4.6,1.5,.3),FIRE(3.6,2.3,4.2,1.2,.3)]),LINL,((.62,.62,.66),(.26,.36,.44),(.14,.24,.34),None),.34,(.45,.6,-.35))

# ================= 半空：往下掉的时候 =================
def kong():
    b=B(); b.put(M(('pk',1),lambda:R3.peak(4),44),(-60,-40,150),0.,9.); b.put(M(('pk',3),lambda:R3.peak(6),44),(70,-46,190),2.,12.); return b
KGL=dict(setsyr.PKN)
reg('KONG',kong,'KGL',E((.80,.50,-.40),(4.2,3.65,2.85),'#2f72b4','#6fb0dc','#cfe4ea','#fff1d4','#dfe9ea',fogd=.002,ctop=-9.,cden=1.,expo=.98,sk=.95,gk=.4,cl=1.),KGL,((.66,.655,.655),(.26,.37,.43),(.10,.16,.20),None),.5)
