# -*- coding: utf-8 -*-
"""人物出场卡：画面定住，青铜罗盘从左边滚进来，停稳、开门、人露脸，盘子转半圈卡住，左边弹出瓶子名牌、字、竹简词条。
节奏学的是武侠片那种人物介绍，盘子、纹样、词条都是自己的。换个人只要换 P 这张表。
全部是真的立体零件，每一帧重摆一次再打光；人是引擎里的小人，站在门洞里。"""
import math,subprocess,numpy as np,cv2
import real3d as R3
from real3d import B,M,box,cyl,E,part,gridT,tube,cylm,boxm,H,sph
from changjing import tx
SF='Noto Serif CJK SC'; F=np.float32
CX,CY,RO,RI=2.74,.30,2.42,1.56; FO=1900.; DZ=10. # 圆盘停的位置、外径、门洞；镜头正对着，1 米 = 190 像素
ease=lambda q:(lambda x:x*x*(3-2*x))(min(1.,max(0.,q)))
out=lambda q:1-(1-min(1.,max(0.,q)))**3
def back(q,s=1.5): q=min(1.,max(0.,q)); return 1+(s+1)*(q-1)**3+s*(q-1)**2 # 冲过头再弹回来
def ras(svg,W,HH,w): return cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','-w',str(w)],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HH}" viewBox="0 0 {W} {HH}">{svg}</svg>'.encode(),capture_output=True,check=True).stdout,np.uint8),cv2.IMREAD_UNCHANGED).astype(F)/255.
def lin(q): return q[...,2::-1]**2.2
def _nz(h,sx,sy): gy,gx=np.gradient(h); n=np.stack([-gx/sx,gy/sy,-np.ones_like(h)],-1); return n/np.linalg.norm(n,axis=-1,keepdims=True)
def patina(h,lo,hi,seed=1): # 铜：凹处发绿，凸处磨亮
    r=np.random.RandomState(seed); q=cv2.resize(r.rand(max(4,h.shape[0]//26),max(4,h.shape[1]//26)).astype(F),h.shape[::-1],interpolation=cv2.INTER_CUBIC); q2=cv2.resize(r.rand(max(4,h.shape[0]//5),max(4,h.shape[1]//5)).astype(F),h.shape[::-1],interpolation=cv2.INTER_CUBIC); k=np.clip(h*1.15-.06+.35*(q-.5)+.16*(q2-.5),0,1)[...,None]; return np.array(H(lo))*(1-k)+np.array(H(hi))*k
def plate(hs,W,HH,w,h,dep,lo,hi,d=230,bev=.05,cs=None,rough=0.): # 一块浮雕板。hs 白的地方凸；cs 给了就用它的颜色
    nx,ny=int(w*d),int(h*d); g=cv2.GaussianBlur(cv2.resize(ras('<rect width="100%" height="100%" fill="#000"/>'+hs,W,HH,nx*2)[...,0],(nx,ny),interpolation=cv2.INTER_AREA),(0,0),1.5); x=np.linspace(-w/2,w/2,nx); y=np.linspace(h/2,-h/2,ny); X,Y=np.meshgrid(x,y); e=np.minimum(w/2-abs(X),h/2-abs(Y)); b=np.clip(e/bev,0,1); b=np.sqrt(1-(1-b)**2)
    if rough: g=g+rough*cv2.GaussianBlur(np.random.RandomState(4).rand(ny,nx).astype(F),(0,0),2.2)*3
    z=g*dep+b*.10; c=patina(g,lo,hi,3) if cs is None else lin(cv2.resize(ras(cs,W,HH,nx),(nx,ny),interpolation=cv2.INTER_AREA)); C=np.ones((nx*ny,4)); C[:,:3]=c.reshape(-1,3); return np.stack([X,Y,-z],-1).reshape(-1,3),_nz(z,w/nx,h/ny).reshape(-1,3),C,gridT(ny,nx)
def disc(hs,S,r0,r1,dep,lo,hi,prof,nr=170,na=1700,cs=None): # 圆的浮雕：hs 画在 S×S 的方图上，半径 r1 顶到边
    q=2400; g=cv2.GaussianBlur(ras('<rect width="100%" height="100%" fill="#000"/>'+hs,S,S,q)[...,0],(0,0),2.4); r=np.linspace(r0,r1,nr)[:,None]; a=np.linspace(0,2*np.pi,na,endpoint=False)[None]; X,Y=r*np.sin(a),r*np.cos(a); u=((X/r1+1)*q/2).astype(F); v=((1-Y/r1)*q/2).astype(F); s=lambda im:cv2.remap(im,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); P=prof((r-r0)/(r1-r0)); gy,gx=np.gradient(g); px=q/(2*r1); hx,hy=s(gx)*px*dep,-s(gy)*px*dep; dp=np.gradient(P[:,0],(r1-r0)/(nr-1))[:,None]; hx=hx+dp*np.sin(a); hy=hy+dp*np.cos(a); n=np.stack([-hx,-hy,-np.ones_like(hx)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); G=s(g); z=P+G*dep; c=patina(np.clip(G*.8+.25*(P/P.max()),0,1),lo,hi,2) if cs is None else np.stack([s(lin(ras(cs,S,S,q))[...,i].astype(F)) for i in range(3)],-1); C=np.ones((nr*na,4)); C[:,:3]=c.reshape(-1,3); return np.stack([X,Y,-z],-1).reshape(-1,3),n.reshape(-1,3),C,gridT(nr,na,True)[:,[0,2,1]]
def swirl(x,y,s,rot=0,fl=1,w=13): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*fl:.3f} {s:.3f})" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round"><path d="M-66 30C-40 34 -8 32 6 12C18 -8 2 -28 -16 -22C-30 -16 -26 2 -12 0"/><path d="M6 12C22 30 56 28 60 4C62 -14 42 -20 34 -8"/><path d="M-60 6C-54 -18 -34 -20 -28 -8"/></g>'
def pao(x,y,s,rot): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s})" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"><circle cx="14" cy="-46" r="21" fill="#fff" stroke="none"/><circle cx="4" cy="-72" r="8" fill="#fff" stroke="none"/><path d="M8 -22L-4 12"/><path d="M8 -18L30 -2L46 -18M6 -16L-18 -14L-28 6"/><path d="M-4 12L22 26L18 52M-4 12L-22 34L-50 30"/><path d="M-62 -30h22M-74 -8h26M-66 14h18" stroke-width="8"/></g>' # 一个在跑路的小人
def _panwen(): # 盘面：一圈刻度，五个跑路小人，云纹。五颗珠子的位置空出来
    S=1000; s=''.join(f'<circle cx="500" cy="500" r="{r}" fill="none" stroke="#fff" stroke-width="{w}"/>' for r,w in ((488,14),(462,5),(362,5),(340,11)))
    for i in range(60): a=i*math.pi/30; l=(344,360) if i%5 else (342,372); s+=f'<path d="M{500+l[0]*math.sin(a):.1f} {500-l[0]*math.cos(a):.1f}L{500+l[1]*math.sin(a):.1f} {500-l[1]*math.cos(a):.1f}" stroke="#fff" stroke-width="{6 if i%5 else 11}"/>'
    P=lambda d,r:(500+r*math.sin(math.radians(d)),500-r*math.cos(math.radians(d)))
    for i in range(5):
        d=i*72; x,y=P(d,412); s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="49" fill="none" stroke="#fff" stroke-width="9"/>'; x,y=P(d+36,411); s+=pao(x,y,.66,d+36); [s:=s+swirl(*P(d+q,412),.47,d+q,f) for q,f in ((16.5,1),(55.5,-1))]
    return s
def _dai(q): return np.where(q<.045,np.sqrt(np.clip(1-(1-q/.045)**2,0,1))*.30,np.where(q>.955,np.sqrt(np.clip(1-(1-(1-q)/.045)**2,0,1))*.30,.30))-.04*np.exp(-((q-.5)/.33)**4)
def pan(): return disc(_panwen(),1000,RI,RO,.070,'#1f4a42','#d9a650',_dai)
def zhu(ch,c,no=False): # 灵珠：半球，字嵌在里面。缺的那颗是灰的、裂了
    k='#8c8a84' if no else c; s=f'<defs><radialGradient id="g" cx=".40" cy=".34" r=".75"><stop offset="0" stop-color="{"#c2bfb6" if no else "#ffffff"}"/><stop offset=".40" stop-color="{k}"/><stop offset="1" stop-color="{"#4c4a46" if no else k}"/></radialGradient></defs><rect width="200" height="200" fill="url(#g)"/>'+tx(100,142,118,ch,'#2c2a28' if no else '#fffbe8',900,SF)+('<path d="M20 60L70 82L58 108L104 124L96 188M70 82L110 60L150 22" stroke="#26241f" stroke-width="6" fill="none"/>' if no else ''); return disc('',200,0.001,.205,0,'#000','#000',lambda q:.15*np.sqrt(np.clip(1-q**2,0,1)),40,90,s)
def men(sd): # 一扇朱门：门钉、门环，外圆边。原点在门轴
    W=int(RI*1.03*300); ding=''.join(f'<circle cx="{(x if sd<0 else W-x)}" cy="{y}" r="17" fill="#fff"/>' for x in range(70,W-90,92) for y in range(120,2*W-60,112)); hx=W-62 if sd<0 else 62; hs=ding+f'<circle cx="{hx}" cy="{W}" r="40" fill="#fff"/><circle cx="{hx}" cy="{W+44}" r="46" fill="none" stroke="#fff" stroke-width="15"/>'
    cs=f'<rect width="{W}" height="{2*W}" fill="#a3241a"/><rect x="{0 if sd>0 else W-12}" width="12" height="{2*W}" fill="#5a120c"/>'+ding.replace('#fff','#f0bd48')+f'<circle cx="{hx}" cy="{W}" r="42" fill="#e0a53a"/><circle cx="{hx}" cy="{W+44}" r="46" fill="none" stroke="#f6cf6a" stroke-width="17"/>'
    V,N,C,T=plate(hs,W,2*W,W/300,2*W/300,.075,'#000','#fff',250,.02,cs); V=V.copy(); V[:,0]+=W/600*(1 if sd<0 else -1); return V,N,C,T
def pingm(name,col): # 名牌：小绿瓶压扁，名字刻在瓶肚子上
    pr=[(.001,-1.12),(.40,-1.12),(.50,-1.08),(.565,-.95),(.58,-.6),(.58,.28),(.54,.52),(.36,.74),(.235,.84),(.225,1.0),(.29,1.02),(.29,1.10),(.225,1.12),(.20,1.13),(.20,1.30),(.16,1.36),(.001,1.37)]; p=np.array(pr); t=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]); q=np.linspace(0,t[-1],420); r,y=np.interp(q,t,p[:,0]),np.interp(q,t,p[:,1]); a=np.linspace(0,2*np.pi,520,endpoint=False); X=r[:,None]*np.sin(a); Z=-r[:,None]*np.cos(a)*.42; Y=np.repeat(y[:,None],520,1); V=np.stack([X,Y,Z],-1)
    dr,dy=np.gradient(r),np.gradient(y); n=np.stack([dy[:,None]*np.sin(a),np.repeat(-dr[:,None],520,1),-dy[:,None]*np.cos(a)/.42],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    s=f'<rect width="600" height="1300" fill="{col}"/><rect y="0" width="600" height="142" fill="#c8402c"/><rect y="128" width="600" height="56" fill="#e0b04a"/><rect x="118" y="470" width="364" height="700" rx="46" fill="#0b3b26"/><rect x="130" y="482" width="340" height="676" rx="38" fill="none" stroke="#e0b04a" stroke-width="9"/>'+''.join(tx(300,(760,1070)[i] if len(name)==2 else (712+i*196 if len(name)==3 else 655+i*158),268 if len(name)==2 else 190 if len(name)==3 else 152,c,'#ffe9a0',900,SF) for i,c in enumerate(name)); im=lin(ras(s,600,1300,1200)); u=((X/.62+1)*600).astype(F); v=((1.38-Y)/2.55*2600).astype(F); c=np.stack([cv2.remap(im[...,i].astype(F),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for i in range(3)],-1); bk=(np.cos(a)<0)[None,:,None]; c=np.where(bk,np.array(H(col)),c); C=np.ones((V.shape[0]*520,4)); C[:,:3]=c.reshape(-1,3); return V.reshape(-1,3),n.reshape(-1,3),C,gridT(420,520,True)[:,[0,2,1]]
def jian(w,h,txt): # 竹简：一片竹子，两道麻绳。txt 是写在上面的 svg，坐标 1 米 = 300
    W,HH=int(w*300),int(h*300); r=np.random.RandomState(W+HH+len(txt)); g=''.join(f'<path d="M0 {y:.0f}C{W*.3:.0f} {y+r.uniform(-4,4):.0f} {W*.6:.0f} {y+r.uniform(-4,4):.0f} {W} {y+r.uniform(-3,3):.0f}" stroke="#9c7a3e" stroke-width="{r.uniform(1,2.4):.1f}" opacity="{r.uniform(.18,.5):.2f}" fill="none"/>' for y in np.linspace(5,HH-5,max(4,HH//10))); sh=''.join(f'<rect x="{x}" width="15" height="{HH}" fill="#8f2a1e"/>' for x in (int(W*.11),W-190)); jie=int(W*.52)
    cs=f'<defs><linearGradient id="z" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ecd9a0"/><stop offset=".5" stop-color="#dcc285"/><stop offset="1" stop-color="#b8975a"/></linearGradient></defs><rect width="{W}" height="{HH}" fill="url(#z)"/>{g}<rect x="{jie}" width="5" height="{HH}" fill="#a08146" opacity=".7"/>{sh}{txt}'; hs=f'<rect x="{jie-3}" width="11" height="{HH}" fill="#555"/>'+''.join(f'<rect x="{x}" width="15" height="{HH}" fill="#fff"/>' for x in (int(W*.11),W-190)); return plate(hs,W,HH,w,h,.028,'#000','#fff',270,.07,cs)
def lianjie(): # 连着圆盘的那条铜板
    W,HH=1620,500; s=f'<rect x="14" y="14" width="{W-28}" height="{HH-28}" rx="16" fill="none" stroke="#fff" stroke-width="10"/><rect x="34" y="34" width="{W-68}" height="{HH-68}" rx="10" fill="none" stroke="#fff" stroke-width="4"/>'+''.join(swirl(x,y,.62,0,f) for x,y,f in ((610,110,1),(610,390,1),(1180,110,-1),(1180,390,-1),(1370,130,1),(1370,370,1),(1500,250,-1)))+'<rect x="66" y="42" width="416" height="416" fill="#444"/><rect x="66" y="42" width="416" height="416" fill="none" stroke="#fff" stroke-width="10"/>'+''.join(swirl(x,y,.42,q,1) for x,y,q in ((112,92,0),(436,92,90),(436,410,180),(112,410,270))); return plate(s,W,HH,5.4,1.667,.060,'#1f4a42','#cf9c48',210,.06)
def yin(ch): # 方块里那个圆印：凹下去的铜碗，字是红漆
    s='<defs><radialGradient id="g" cx=".42" cy=".36" r=".8"><stop offset="0" stop-color="#e8cf96"/><stop offset=".6" stop-color="#a98546"/><stop offset="1" stop-color="#5a4322"/></radialGradient></defs><rect width="400" height="400" fill="url(#g)"/>'+tx(200,296,264,ch,'#a3180f',900,SF); return disc(tx(200,296,264,ch,'#fff',900,SF),400,.001,.60,.045,'#000','#000',lambda q:np.where(q>.90,.11*np.sqrt(np.clip(1-((q-.95)/.05)**2,0,1)),.035*q**2),110,420,s)
def qiang(): # 背后的石墙：暗青，刻着云
    r=np.random.RandomState(8); s=''.join(swirl(r.uniform(0,2400),r.uniform(0,1300),r.uniform(1.1,2.2),r.uniform(-12,12),r.choice([-1,1]),7) for _ in range(40)); V,N,C,T=plate(s,2400,1300,13.2,7.2,.030,'#1b2930','#2b3d43',110,.05,rough=.10); m=np.hypot(V[:,0]-CX,V[:,1]-CY)>RI+.22; return V,N,C,T[m[T].any(1)] # 圆盘后面开个洞，门往里开
LIT=E((-.52,.62,-.60),(2.9,2.55,2.05),'#51707e','#6c8894','#8c9a98','#fff1d4','#000000',fogd=0.,cl=0,gk=0,expo=1.0,sk=.62,lamps=[(-2.6,2.8,-3.2,6.6,5.6,3.9,.5),(4.6,-1.6,-3.0,2.2,3.2,3.6,.5)])
CAM=(0.,0.,-DZ,0.,0.,FO)
class Ka:
    """P：name 名字，zi 方块里的字，tou 大字，xiao 小字，zhi 三条词条 [(名,值)…]，zhu 五颗珠 [(字,色,缺不缺)…]，who 是谁
    T：gun 滚进来，men 开门，zhuan 盘子转，ban 名牌撞上，jian 四片竹简，tui 收走，各是秒"""
    def __init__(s,P,T,spp=28): s.P,s.T,s.spp=P,T,spp; R3.LITS['KAL']=LIT; s.mem={}
    def pos(s,t): # 圆盘的横坐标和角度
        T=s.T; q=back((t-T['gun'])/.52,.9); x=-8.2+(CX+8.2)*q
        if t>T['tui']: x=CX-(CX+8.2)*min(1.,max(0.,(t-T['tui'])/.42))**2
        a=-(x-CX)/RO; z=(t-T['zhuan'])/.62; return x,a+2*math.pi*(2/5)*2*(back(z,.7) if z>0 else 0)
    def hit(s,t): # 撞上那一下整套东西跟着震
        return sum(g*math.exp(-(t-a)*16)*math.sin((t-a)*70) if t-a<.24 else 0 for a,g in ((s.T['gun']+.40,.035),(s.T['ban']+.16,.055),(s.T['zhuan']+.50,.03)) if t>a)
    def scene(s,t):
        T,P=s.T,s.P; b=B(); x,a=s.pos(t); dx=s.hit(t); cy=CY+.4*dx; b.put(M('kaq',qiang,43),(x-CX,0,.75)); X=x+dx
        b.L[-1:]=[]; wall=M('kaq',qiang,43); b.L.append((wall,R3.xf((x-CX,0,.75),0.,1.,(0,0),None),(1,1,1)))
        roll=lambda p,th:R3.xf(p,0.,1.,(0,th),None); b.L.append((M('kapan',pan,53),roll((X,cy,0),a),(1,1,1)))
        for i,(ch,c,no) in enumerate(P['zhu']): d=i*2*math.pi/5+a*s.sg; r=RO*.824; b.put(M(('kaz',ch,no),lambda ch=ch,c=c,no=no:zhu(ch,c,no),50),(X+r*math.sin(d),cy+r*math.cos(d),-.27))
        o=out((t-T['men'])/.42)*1.62 if t<T['tui']-.30 else 1.62*(1-ease((t-T['tui']+.30)/.26)); o+=(.05*math.sin((t-T['men']-.42)*24)*math.exp(-(t-T['men']-.42)*7) if T['men']+.42<t<min(T['men']+.90,T['tui']-.3) else 0)
        for sd in (-1,1): b.put(M(('kam',sd),lambda sd=sd:men(sd),50),(X+sd*RI*1.03,cy,.10),sd*o)
        q=(t-T['ban'])/.24; k=x-CX # 收的时候跟着盘子一起走
        if q>0: L=-6.6*(1-out(q)**1.0); b.put(M('kalj',lianjie,53),(-2.20+L+k+dx,cy,.12)); b.put(M(('kay',P['zi']),lambda:yin(P['zi']),50),(-3.99+L+k+dx,cy,-.02)); b.put(M(('kan',P['name']),lambda:pingm(P['name'],P.get('col','#1b7a48')),50),(-1.36+L+k+dx,cy-.09,-.10),0,.79)
        for i,(t0,y,w,h,sv) in enumerate(s.slips()):
            q=(t-t0)/.26
            if q>0: b.put(M(('kaj',P['name'],i),lambda w=w,h=h,sv=sv:jian(w,h,sv),57),(-5.35+w/2-6.4*(1-back(q,.8))+k,y,.26+.02*i))
        return b
    def slips(s):
        P,T=s.P,s.T; J=T['jian']; I='#2e1c10'; e=lambda w,y,z,t,c=I:tx(int(w*300)-215,y,z,t,c,900,SF,'end'); L=[(J[0],2.13,5.75,.60,e(5.75,128,112,P['tou'],'#8f130c')),(J[0]+.10,1.55,5.55,.44,e(5.55,92,70,P['xiao']))]
        return L+[(J[i+1],-.98-.43*i,5.15+.22*i,.39,e(5.15+.22*i,87,80,f'{n}：{v}')) for i,(n,v) in enumerate(P['zhi'])]
    sg=-1
    def solid(s,t): # 这一刻的整套零件，1920x1080，和每个点的远近
        b=s.scene(t); k=(s.spp,)+tuple((l[0],)+tuple(np.round(np.asarray(l[1],float).reshape(-1),4)) for l in b.L)
        if k not in s.mem: # 零件没动就用上一次算好的
            if len(s.mem)>5: s.mem.pop(next(iter(s.mem)))
            R3._sc['KA']=b; R3.cur[0]=None; s.mem[k]=R3.render('KA','KAL',CAM,1920,1080,0.,s.spp)
        return s.mem[k]
    def back_(s): # 门洞里的背景：仙山，虚一点
        if not hasattr(s,'bg'): im,_=(R3.cur.__setitem__(0,None),R3.render('PK','PK',(.0,1.6,-1.,0.,.10,1500.),960,540,0.,24))[1]; im=cv2.GaussianBlur(cv2.resize(im,(1280,720),interpolation=cv2.INTER_CUBIC),(0,0),5); s.bg=cv2.convertScaleAbs(im[20:700,300:980],alpha=1.02,beta=4)
        return s.bg
    def face(s,t): # 680x680，门洞里那块：先是空的，他从边上探头，左右看看，才肯站出来
        from leng import bodyfig
        import soft
        V=s.back_().astype(F).copy(); u=t-s.T['men']; k=dict(brow=0)
        if u<.50: X=None
        elif u<1.55: q=back((u-.50)/.26,1.2); X=-265+150*q; k=dict(look=(6,0) if u<1.0 else (-4,1) if u<1.28 else (6,1)); tl=.20
        else: q=ease((u-1.55)/.30); X=-115+115*q; tl=.20*(1-q); k=dict(look=(3*(1-q),0))
        ty=t-s.T['tui']+.62
        if ty>0 and X is not None: k=dict(look=(0,5)); D=460*ease(ty/.24)**2
        else: D=0
        if X is None: return V
        ey='closed' if (u%2.3)>2.18 and u>1.9 else 'open'; h=900; im=bodyfig(s.P['who'],h,dict(tilt=round(tl*20)/20,sR=-.1,sL=.2),sc=3.4,psi=6.,lt=((-.55,.62,.55),(.58,.60,.62),(.34,.42,.48),(.18,.26,.32)),eyes=ey,mouth='flat',**k).astype(F); f=h/300; hx,hy=soft.FX*f,(soft.FY-219/300*300)*f
        M_=np.float32([[1,0,340+X-hx],[0,1,352+D+3*math.sin(t*2.2)-hy]]); q=cv2.warpAffine(im,M_,(680,680)); a=q[...,3:]/255; return V*(1-a)+q[...,:3]
    def draw(s,t,under): return np.clip(s._one(t,under),0,255).astype(np.uint8) # under 是定住的那一帧
    def _one(s,t,under):
        x,_=s.pos(t); dx=s.hit(t); im,z=s.solid(t); im=im.astype(F); x2,a2=s.pos(t+.01); x1,a1=s.pos(t-.01); vx,va=(x2-x1)/.02,(a2-a1)/.02; px=960+(x+dx)*190; py=540-(CY+.4*dx)*190
        if not hasattr(s,'yx'): s.yx=np.mgrid[0:1080,0:1920].astype(F)
        yy,xx=s.yx; d=np.hypot(xx-px,yy-py); hole=np.clip((RI*192.5-d)+.5,0,1)*(z<1/(DZ+3.)); 
        if hole.max()>0 and -400<px<2300: f=cv2.warpAffine(s.face(t).astype(F),np.float32([[1,0,px-340],[0,1,py-340]]),(1920,1080),borderMode=cv2.BORDER_REPLICATE); sh=1-.55*np.exp(-np.clip(RI*190-np.hypot(xx-px+16,yy-py+20),0,999)/26); a=cv2.GaussianBlur(hole.astype(F),(0,0),.7)[...,None]; im=im*(1-a)+f*sh[...,None]*a
        w=va-(-vx/RO) # 原地转：盘面顺着圈糊；滚过来：整片横着糊
        if abs(w)>.6:
            th=np.degrees(w)/25*.55; A=sum(cv2.warpAffine(im,cv2.getRotationMatrix2D((px,py),float(th*q),1.),(1920,1080),borderMode=cv2.BORDER_REPLICATE) for q in np.linspace(-.5,.5,11))/11; k=(np.clip(d-RI*193,0,1)*np.clip(RO*192-d,0,1))[...,None]; im=im*(1-k)+A*k
        e=px+760*ease((t-s.T['gun']-.16)/.30)-(760*ease((t-s.T['tui'])/.10) if t>s.T['tui'] else 0); m=np.maximum(np.clip(e-xx+.5,0,1),np.clip(RO*193-d+.5,0,1)); sd=np.exp(-np.clip(np.minimum(xx-e,d-RO*193),0,999)/46)*.6*(1-m); L=int(abs(vx)*190/25*.5)
        if L>3: im=cv2.blur(im,(L,1)); m=cv2.blur(m.astype(F),(L,1))
        return im*m[...,None]+under*(1-m)[...,None]*(1-sd[...,None])
