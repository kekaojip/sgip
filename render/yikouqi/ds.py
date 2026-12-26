# -*- coding: utf-8 -*-
"""夺舍重做：在韩立身子里打。python3 ds.py one|grid|seg（同 d2.py）
身子里＝夜里的湖，湖心一块石台，刻着六道圈（长春功第六层）。他的元神是手里一朵绿火苗。"""
from qixuan import *
from dong import *
from kit import flat
Z=[0,3.4,8.2,13.2,17.4,21.0,25.4,29.0,32.0]; SEC=Z[-1]; shijian(Z[1:],[]); lib6.TOTAL=99.; hg=hong_(); GR=(150,240,110); GRL=(215,255,215); GOLDM=(90,205,255)
# ================= 场景：身子里的湖 =================
def shui_(g):
    W_=H_=12*U*.7; g.fill(rect(W_,H_),'#1f4a5c'); q=np.random.RandomState(8)
    for _ in range(46): g.fill(El(q.uniform(0,W_),q.uniform(0,H_),q.uniform(80,240),q.uniform(8,26)),['#2b6072','#173c4d','#35707c'][q.randint(3)],.5,10)
    for _ in range(190): x,y,l=q.uniform(0,W_),q.uniform(0,H_),q.uniform(30,130); g.ln(cr([[x-l,y+q.uniform(-3,3)],[x-l*.3,y-q.uniform(2,7)],[x+l*.4,y+q.uniform(1,5)],[x+l,y]],4),q.uniform(1.2,2.8),['#5f9aa2','#86b9b8','#0f2f3e'][q.randint(3)],.75,.4,.4)
RR=[.75,1.15,1.55,1.95,2.35,2.75] # 六道圈的半径，米
def tai_(g): # 石台面：一圈圈石板，刻六道槽
    C=3.3*U; g.shp(El(C,C,3.2*U,3.2*U,90),'#8d9a92',4,'#24302f'); q=np.random.RandomState(4)
    for i,R in enumerate([.35]+RR):
        n=5+i*3; R2=(RR+[3.15])[i]
        for k in range(n):
            a=6.283*k/n+i*.37; g.ln(np.array([[C+R*U*math.cos(a),C+R*U*math.sin(a)],[C+R2*U*math.cos(a),C+R2*U*math.sin(a)]]),2.6,'#36433f',.9,.05,.05)
            b=a+3.14/n; g.fill(El(C+(R+R2)/2*U*math.cos(b),C+(R+R2)/2*U*math.sin(b),R2*U*.22,24),['#a5afa2','#7b8a85','#98a399'][q.randint(3)],.55,9)
    for R in RR: P=np.array([[C+R*U*math.cos(a),C+R*U*math.sin(a)] for a in np.linspace(0,6.283,120)]); g.ln(P,9,'#2f3c3a',1,0,0,0); g.ln(P+np.array([0,4]),2,'#c3ccbf',.7,0,0,0)
    for _ in range(26): a,R=q.uniform(0,6.28),q.uniform(.4,3.)*U; x,y=C+R*math.cos(a),C+R*math.sin(a); g.ln(cr([[x,y],[x+q.uniform(-22,22),y+16],[x+q.uniform(-30,30),y+40]],3),1.6,'#36433f',.7,.1,.4)
def quan_(i): # 一道亮起来的圈
    def d(g): C=3.3*U; P=np.array([[C+RR[i]*U*math.cos(a),C+RR[i]*U*math.sin(a)] for a in np.linspace(0,6.283,120)]); [g.ln(P,w,c,o,0,0,0) for w,c,o in ((64,'#3fae7a',.16),(38,'#5fd79a',.30),(18,'#a8ffce',.95),(8,'#f6fff4',1))]
    return d
def huo_(g): # 火苗
    g.fill(El(60,96,52,64),g.rg([(0,'#c9ffdc',.8),(.5,'#5fd79a',.4),(1,'#5fd79a',0)],60,96,60)); g.shp(cr([[60,8],[74,44],[94,74],[92,112],[62,134],[30,114],[26,80],[44,52]],5,True),g.lg([(0,'#2f9a6a'),(.5,'#6fe0a4'),(1,'#c9ffdc')],0,10,0,134),3,'#1c5a40'); g.fill(cr([[60,60],[72,84],[72,108],[60,120],[48,108],[47,86]],4,True),'#fbfff2')
def he_(g): [g.shp(cr([[14,40],[40,16],[92,10],[140,20],[164,42],[128,60],[78,64],[34,58]],5,True),'#3f7a62',2.6,'#1c3a34',lambda:[g.ln(cr([[88,38],[88+70*math.cos(a),38+26*math.sin(a)]],2),1.6,'#79ab88',.9,.1,.1) for a in np.linspace(0,6.28,11)])]
def zhang_(g): # 天上拍下来的巨掌：袖子一直连到天上，手指朝下摊开
    IK='#4a341a'; D=900; el=lambda x,y,a,b,t: np.array([[x+a*math.cos(u)*math.cos(t)-b*math.sin(u)*math.sin(t),y+a*math.cos(u)*math.sin(t)+b*math.sin(u)*math.cos(t)] for u in np.linspace(0,6.2,30)])
    g.shp(cr([[60,0,1],[360,0,1],[340,D+290],[332,D+330,1],[88,D+330,1],[80,D+290]],5,True),g.lg([(0,'#c79a3e'),(1,'#e0b752')],0,0,0,D+330),6,IK,lambda:[g.ln(cr([[x,0],[x+6,D*.5],[x-4,D+330]],4),4,'#9a7426',.8,.1,.1) for x in (130,190,250,300)]); g.shp(R4(74,D+300,346,D+376),'#fff0b4',6,IK)
    g.shp(el(368,D+436,32,66,-.75),'#ffe48e',6,IK)
    for x,y,a in ((92,470,.42),(158,520,.14),(232,530,-.05),(304,498,-.28)): g.shp(el(x,D+y,34,72,a),'#ffe48e',6,IK)
    g.shp(El(212,D+430,128,82,40),g.rg([(0,'#fff8cc'),(1,'#ffdc78')],200,D+410,130),6,IK)
def sh_build():
    w=World(sun=(-.4,.7,-.5),amb=.80,dif=.42); S=wuq(things_(tian7(tian(hxthings())))); sh=bake('sh_shui',12*U*.7,12*U*.7,shui_,.7)
    for i in range(-3,3):
        for j in range(-1,5): w.quad([(i*12,0,(j+1)*12),((i+1)*12,0,(j+1)*12),((i+1)*12,0,j*12),(i*12,0,j*12)],sh,(1,0,0,1) if (i+j)%2 else (0,0,1,1),fl=2)
    t=bake('sh_tai',6.6*U,6.6*U,tai_,.9); r_=t_slabs('sh_bian',10,.34,.34,['#7f8c86','#93a098'],.3,1.,(.6,1.)); w.cyl(0,6.,3.2,-.05,.22,r_,48); w.quad([(-3.3,.23,9.3),(3.3,.23,9.3),(3.3,.23,2.7),(-3.3,.23,2.7)],t,fl=2)
    b=lambda k,a,h,f,A,H,sc: S.__setitem__(k,(bake('sh_'+k,a,h,f,sc),A,H)); b('huo',120,150,huo_,.42,.525,3); b('he',178,72,he_,.95,.38,1.6); b('zhang',430,1510,zhang_,3.1,10.9,1.4)
    for i in range(6): S[f'quan{i}']=(bake(f'sh_quan{i}',6.6*U,6.6*U,quan_(i),.5),6.6,6.6)
    return w,S
def sh_prop(w,S,cam):
    o=[]; q=np.random.RandomState(6); n=0
    while n<34:
        x,z=q.uniform(-13,13),q.uniform(1,24)
        if math.hypot(x,z-6)<3.9: continue
        s=q.uniform(.7,1.5); t,a,b=S['he']; flat(w,t,x-a*s/2,x+a*s/2,z-.55*s,z+.55*s,.03,o,fl=4,L=(.80,.3)); n+=1
    for x,z,s in ((-7.5,15,2.2),(8.5,17,2.6),(-12,21,3.2),(5.8,11.5,1.1),(-6.2,4.2,1.)): put(w,S,'rock',x,z,cam,o,s,y=-.1)
    mountains(w,o); return o
lib6.SETS6['SH']=(sh_build,wind3.grab(sh_prop))
def xing_(top,low):
    f=sky(top,low,'#cfe6d8',.25,.55); q=np.random.RandomState(12); ST=[(q.uniform(-1.3,1.3),q.uniform(.12,1.0),q.uniform(.5,1.)) for _ in range(170)]
    def g(cam,W_,H_):
        s=f(cam,W_,H_)
        for a,e,b in ST:
            d=a-cam[3]
            if abs(d)<1.2:
                x=W_/2+math.tan(d)*cam[5]*W_/1920; y=H_/2-math.tan(e-cam[4])*cam[5]*W_/1920 if abs(e-cam[4])<1.2 else -9
                if 3<x<W_-3 and 3<y<H_-3: cv2.circle(s,(int(x),int(y)),2 if b>.8 else 1,(int(235*b),int(245*b),int(235*b)),-1,cv2.LINE_AA)
        return s
    return g
SHL=dict(amb=(.90,.86,.80),sun=(.46,.48,.46),lamps=(),fog=('#3f6a74',16,130,.70),sky=xing_('#122a40','#5f97a0'),sat=1.,bright=1.06)
# ================= 帮手 =================
def B(t,a,b,d=.3): return ease((t-a)/d)*(1-ease((t-b)/d))
PY=.23 # 石台面高
def hei(c,a): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,(44,26,16)),a,0)))
def bai(c,a,col=(225,255,235)): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,col),a,0)))
def huom(c,p,k,dx=.36,h=.66,sway=0.): # 火苗：p 是 fang 返回的 (x,y,z,朝向)
    if not p or k<=.01: return
    x,y,z,fl=p; t=c.T; k_=k*(1+.07*math.sin(t*19)+.05*math.sin(t*31)); X=x+dx*fl; c.P('huo',X,z-.12,k_,y=y+h,fl=36,key=-.12,rot=.10*math.sin(t*7)+sway)
    c.F(lambda F,J:F.glow(*J(X,y+h+.2*k_,z-.12)[0],J(0,1,z)[1]*(.35+.75*k_),GR,.30+.22*min(1,k_)))
def deng(c,n): # 石台上亮几道圈，n 可以是小数
    for i in range(6):
        a=min(1,max(0,n-i))
        if a>.02: t,A,B_=c.S[f'quan{i}']; flat(c.w,t,-3.3,3.3,2.7,9.3,.25+.004*i,c.out,fl=36,key=-.02,op=a*(.86+.14*math.sin(c.T*6-i)))
def lang(c,x,z,v,r=3.,seed=1,col=(235,245,225)): # 砸进水里：水花往上，圈往外
    if not 0<v<1: return
    def f(F,J):
        q=np.random.RandomState(seed); k=J(x,1,z)[1]
        for i in range(26):
            a=q.uniform(-1.25,1.25); h=q.uniform(.5,1.6)*r; o_=q.uniform(-.55,.55)*r*.7; X=lambda u:J(x+o_+math.sin(a)*r*.5*u,max(0,h*4*u*(1-u)*.8),z)[0]; u=v*q.uniform(.8,1.1)
            if u<1: F.rib([X(max(0,u-d)) for d in np.linspace(.13,0,8)],k*.045*r*.5,col,.85*(1-v)**.5,False,ta=.7,tb=.2); F.dot(*X(u),k*.028*r*.5,(250,252,245),.9*(1-v)**.5,False)
        for R in (1.,.62): P=[J(x+R*r*1.5*out3(v)*math.cos(b),.06,z+R*r*1.2*out3(v)*math.sin(b))[0] for b in np.linspace(0,6.283,50)]; F.rib(P,k*.05*(1-v)+1,col,.7*(1-v),False,ta=.02,tb=.02)
    c.F(f)
JIN=jin()
# ================= 1 石屋：元神扑过来 =================
@tk(0,0,0,1,'SW',SWL,[(0,0,R_(.35,1.40,.1,.0,1.0,4.8,1130),4.8),(0,.42,R_(.45,1.25,1.0,.25,1.0,4.8,1150),3.9),(0,.70,R_(.85,1.12,2.2,.95,.98,4.6,1180),2.5),(0,1,R_(1.0,1.10,3.1,1.03,1.05,4.6,1200),1.6)])
def _(c):
    s=c.T; go=1.0; hit=2.35; U=ease((s-go)/(hit-go))
    c.M('mo2',-1.75,4.75,size=TALL,sit=True,eyes='angry' if s<.7 else 'closed',mouth='smile' if s<.7 else 'o',brow=-1. if s<.7 else 0.,armR=-1.2*(1-U_(s,.95,.3))-.1,eR=-1.*(1-U_(s,.95,.3)),armL=-1.2*(1-U_(s,.95,.3))-.1,eL=-1.*(1-U_(s,.95,.3)),tilt=-.32*U_(s,1.,.5),lean=-.10*U_(s,1.,.5),hx=1.4*math.sin(s*34)*(.35<s<1.))
    c.M('hlz',1.05,4.6,size=.93,sit=True,flip=True,handR=hg,blink=1.,eyes='open' if s<.9 else 'wide' if s<2.3 else 'strain',mouth='flat' if s<.9 else 'o' if s<2.35 else 'teeth',brow=.8*(s>.9),sweat=int(s>1.2),armR=-.4-1.5*B(s,1.5,9.,.25),eR=-.5,armL=-.4-1.3*B(s,1.55,9.,.25),eL=-.5,lean=-.20*B(s,1.2,2.3)-.26*U_(s,2.35,.1),look=(3,-3))
    if s>go and s<hit+.05: x=-1.55+2.45*U; r=.55+.85*ease((s-go)/.5)-.95*ease((s-hit+.35)/.35); c.P('mohun',x,4.45,max(.10,r),y=.78+.10*U+.55*math.sin(math.pi*U),fl=36,key=-.15)
    c.P('yuhun',2.35,5.3,.9,y=1.45+.05*math.sin(s*4),fl=36,key=-.1)
    def f(F,J):
        k=J(0,1,4.5)[1]
        if go<s<hit: x=-1.55+2.45*U; F.rib([J(-1.6+(x+1.6)*u,1.2+.10*u*U+.55*math.sin(math.pi*u*U),4.6)[0] for u in np.linspace(max(0,U-.7)/max(U,.01),1,16)],k*.26,GOLDM,.75,ta=.8,tb=.05)
        burst(F,J,1.03,1.25,4.4,(s-hit)/.5,1,.9,5,GOLD)
        if hit<s<hit+.5: lines(F,1-(s-hit)/.5,int(s*12),J(1.03,1.2,4.5)[0])
    c.F(f); jolt(c,go,4); jolt(c,hit,9); bai(c,ez((s-2.85)/.5),(190,235,255))
# ================= 2 湖心：巨人从水里站起来 =================
a0=Z[1]; GZ=16.; GX_=-4.3; GS=10.
Kh=lian(0,'xiao')+K(0,aR=-1.15,eR=-.75,aL=-1.0,eL=-.85,pitch=-.5,psi=12.,sm=.2)+K(.8,pitch=0.,psi=2.,br=.4,sm=0.)+K(1.15,pitch=.6,psi=-6.,ly=-2.,es=1.15)+K(1.5,hy=14.,sq=.90,es=1.34,mo=.3,sm=-.6,br=.9)+K(1.68,hy=-3.,sq=1.1,mo=.8)+K(2.0,hy=6.,sq=.95)+K(2.2,hy=0.,sq=1.,mo=.25,lean=-.05)+K(2.7,pitch=.8,ly=-3.,lean=-.18,psi=18.,mo=.5)+K(3.6,mo=.8,es=1.36,hy=5.)
H1=Yan('hlz',a0,5,[(0,.75,6.),(2.2,.75,6.),(3.0,1.05,6.),(3.6,1.05,6.),(4.2,1.30,6.),(9,1.30,6.)],Kh,size=.93,up=[(0,PY),(1.62,PY),(1.82,PY+.22),(2.02,PY),(9,PY)],face=[(0,-1)],hold=[(0,None,None)],dou=[(2.4,5,.7)])
Km=lian(0,'xiao')+K(0,aR=.4,aL=.5,hy=10.)+lian(1.9,'xiong')+K(1.9,mo=0.,sm=.9,lean=.16,pitch=-.6)+daxiao(3.0,6,.27)
M1=Yan('mo2',a0,5,[(0,GX_,GZ),(9,GX_,GZ)],Km,size=GS,face=[(0,1)],ran=JIN,L=(1.06,0))
def ju(c,A,rise=0.,**o): p=A.fang(c,dy_=-4.4-rise,fl=32,op=.96,key=.0,**o); c.F(lambda F,J:F.glow(*J(GX_,8,GZ)[0],J(0,1,GZ)[1]*12,GOLDM,.16*max(0,1-rise/15))); return p
@tk(1,0,1,1,'SH',SHL,[(1,0,R_(.95,1.55,2.6,.62,1.25,6.,1180),3.4),(1,.26,R_(.95,1.50,2.5,.60,1.32,6.,1160),3.4),(1,.36,R_(1.1,1.25,1.7,.3,2.0,6.,1080),4.5),(1,.62,R_(1.9,.75,1.7,.25,2.9,6.6,900),4.6),(1,1,R_(2.0,.70,1.6,.2,3.1,6.6,900),4.6)],every=.16,dof=.35)
def _(c):
    s=c.T-a0; fall=(s-.95)/.42; rise=15*(1-out3((s-1.7)/1.25))
    if s>1.65: ju(c,M1,rise)
    p=H1.fang(c); huom(c,p,.95-.25*U_(s,2.6,.6))
    if 0<fall<1: c.P('mohun',GX_+3.5*(1-fall),GZ-1,3.2,y=17*(1-fall)**1.0,fl=36,key=-.1); c.F(lambda F,J:F.rib([J(GX_+3.5*(1-u)+0,1.2+17*(1-u),GZ-1)[0] for u in np.linspace(max(0,fall-.5),fall,10)],J(0,1,GZ)[1]*2.2,GOLDM,.8,ta=.9,tb=.05))
    lang(c,GX_,GZ-1.5,(s-1.37)/1.0,7.,2); lang(c,GX_,GZ-1.6,(s-1.75)/1.6,10.,3); bai(c,1-ez(s/.45),(190,235,255)); jolt(c,a0+1.37,8); jolt(c,a0+1.95,5); jolt(c,a0+3.1,4)
# ================= 3 巨掌拍下来，三下 =================
b0=Z[2]; SL=[(1.05,.10),(2.25,2.55),(3.45,-1.35)] # 几秒落、落在哪
Kc=lian(0,'pa')+K(0,aR=-1.1,eR=-.8,aL=-1.0,eL=-.85)+K(.35,pitch=.8,ly=-3.)+K(.6,pitch=0.,ly=0.,mo=.7)+K(1.08,sq=1.1,aR=-2.2,aL=1.9,mo=.9)+K(1.35,aR=-1.1,aL=-1.,hy=9.,sq=.92)+K(1.5,hy=0.,sq=1.)+sha(2.18)+lian(2.2,'pa')+K(2.45,aR=-1.1,eR=-.8,aL=-1.0,eL=-.85)+K(3.45,sq=.84,lean=-.3,eo=0.,aR=-1.8,aL=1.9,mo=.7)+K(3.65,eo=1.)+K(3.95,hy=24.,sq=.86,lean=-.26,aR=-1.0,eR=-.9,aL=.7)+K(4.2,sq=1.,hy=22.,es=1.25,mo=.35)+K(4.45,aL=-1.0,eL=-.9,lean=.04,pitch=-.4)
H2=Yan('hlz',b0,5,[(0,-.05,5.7),(.62,-.05,5.7),(1.05,1.0,5.7),(1.4,1.45,5.7),(2.18,1.62,5.7),(2.5,1.55,5.7),(3.4,-.10,5.7),(3.9,.62,5.7),(9,.62,5.7)],Kc,size=.93,up=[(0,PY),(1.05,PY),(1.22,PY+.40),(1.42,PY),(3.45,PY),(3.68,PY+.45),(3.95,PY),(9,PY)],face=[(0,1),(2.55,-1)],dou=[(4.0,5,1.)])
Km2=lian(0,'xiong')+K(0,lean=.18,pitch=-.6)+sum([K(t-.55,lean=-.08,aR=-2.6,mo=.2)+K(t-.12,lean=.30,aR=-1.1,mo=.7) for t,_ in SL],[])+K(4.1,mo=0.,sm=1.,lean=.2)
M2=Yan('mo2',b0,5,[(0,GX_+1.2,GZ),(9,GX_+1.2,GZ)],Km2,size=GS,face=[(0,1)],ran=JIN,L=(1.06,0))
@tk(2,0,2,1,'SH',SHL,[(2,0,R_(1.0,1.35,.3,.35,2.45,6.,980),5.4),(2,.21,R_(1.0,1.35,.4,.6,2.35,6.,980),5.3),(2,.45,R_(1.3,1.30,.6,1.1,1.95,6.,1040),5.2),(2,.70,R_(.6,1.30,.6,.3,1.9,6.,1040),5.2),(2,1,R_(.60,1.15,1.6,.60,1.30,6.,1060),4.2)],every=.16,dof=.3)
def _(c):
    s=c.T-b0; ju(c,M2); p=H2.fang(c); huom(c,p,.70-.18*(s>1.05)-.14*(s>2.25)-.14*(s>3.45),h=.66 if s<3.9 else .42)
    for i,(t,x) in enumerate(SL):
        v=(s-t+.24)/.24; z=6.35
        if s>t-.75: # 地上先有影子
            a=min(1,(s-t+.75)/.5)*(1-ez((s-t-(0 if i else .55))/.3)); c.F(lambda F,J,a=a,x=x:F.poly([J(x+1.4*math.cos(b),PY+.02,z-.3+.8*math.sin(b))[0] for b in np.linspace(0,6.28,30)],(40,30,18),.55*a,False))
        if v>0: up_=8*(1-min(1,v))**1.5+(i==0)*9*ez((s-t-.55)/.45); t_,A,B_=c.S['zhang']; q=.06*math.exp(-7*max(0,s-t))*math.cos(30*(s-t))*(s>t); up_<8 and c.w.bill(t_,x-.05,z+.02*i,A*(1+q),B_*(1-q),c.cam,y=PY-.30+up_,fl=36,op=1.,key=-.05,out=c.out,L=(1.05,0))
        c.F(lambda F,J,t=t,x=x,i=i:([puff(F,J,x+d*1.0,5.6,(s-t)/.8,d,12,1.6,i*2+d+3) for d in (-1,1)],ring(F,J,x,6.,(s-t)/.6,2.6,GOLD),burst(F,J,x,.5,5.5,(s-t)/.4,1,1.2,i+3,GOLD))); jolt(c,b0+t,9)
# ================= 4 一口气吹过来，只剩一点火星 =================
c0=Z[3]
Kd=lian(0,'pa')+K(0,kn=.8,hy=0.,lean=.10,aR=-1.0,eR=-1.0,aL=-.95,eL=-1.05,pitch=.5,ly=-2.)+K(1.0,pitch=-.2,ly=0.,lean=.30,bend=12.,eo=0.,mo=.5,sm=-.8)+K(1.4,lean=.46,bend=16.,aR=-1.25,eR=-1.35,aL=-1.15,eL=-1.4,ba=.8)+K(3.3,eo=.8,lean=.34,ba=0.,br=.9,mo=.2,pitch=-.6)
H3=Yan('hlz',c0,5,[(0,.62,5.7),(1.3,.62,5.7),(2.9,.95,5.7),(9,.95,5.7)],Kd,size=.93,up=[(0,PY),(9,PY)],face=[(0,-1)],dou=[(0,1.2,.7),(1.2,3.1,1.7),(3.1,5,.6)])
Kn=lian(0,'xiong')+K(0,lean=.16,pitch=-.5,mo=0.,sm=1.,bend=8.)+K(.45,lean=-.10,mo=.45,mw=.8,sm=0.,sq=1.08,eo=0.)+K(1.0,lean=.20,hy=6.,mo=.75,mw=.55,sm=0.,sq=.95,eo=1.)+K(3.0,mo=0.,sm=1.,mw=1.2,lean=.16)+daxiao(3.35,4,.24)
M3=Yan('mo2',c0,5,[(0,-6.6,13.),(9,-6.6,13.)],Kn,size=GS,face=[(0,1)],ran=JIN,L=(1.06,0))
@tk(3,0,3,1,'SH',SHL,[(3,0,R_(1.1,1.0,1.5,-.35,1.85,6.,960),4.3),(3,.30,R_(1.1,1.0,1.8,-.25,1.8,6.,960),4.),(3,.66,R_(1.1,1.02,2.3,.10,1.55,5.8,980),3.4),(3,1,R_(.92,1.05,3.7,.74,1.0,5.7,1120),2.)],every=.16,dof=.5)
def _(c):
    s=c.T-c0; M3.fang(c,dy_=-7.3,fl=32,op=.97); hei(c,.26*U_(s,1.6,1.2)); p=H3.fang(c); k=.24-.15*U_(s,1.1,.5); huom(c,p,k*(1+.25*math.sin(s*40)*(1<s<3)),dx=.34,h=.40,sway=-1.0*B(s,1.05,3.0,.2))
    w_=B(s,1.0,3.0,.2); mx_,my_=shou(M3,c.T,-6.6,0.,dy_=-7.3,zui=True)
    def f(F,J):
        for i in range(24):
            q=np.random.RandomState(i); u=(s*1.7+q.uniform(0,1))%1; y0=q.uniform(.4,1.9); y1=q.uniform(-.7,1.0); C=[J(mx_+(4.4-mx_)*v,my_*(1-v)**1.5+(.75+y1*1.1)*v**.7+.05*math.sin(v*14+i)*v,12.8-7.6*v)[0] for v in np.linspace(max(0,u-.24),u,16)]; F.rib(C,5+q.uniform(3,13)*u,(245,248,236),.62*w_,False,ta=.6,tb=.3)
    c.F(f); jolt(c,c0+1.05,5)
# ================= 5 六道圈一道道亮 =================
d0=Z[4]; NQ=lambda s:sum(ez((s-.95-i*.30)/.16) for i in range(6))
Ke=K(0,kn=.8,hy=0.,lean=.34,bend=14.,aR=-1.25,eR=-1.35,aL=-1.15,eL=-1.4,eo=.8,br=.9,mo=.2,sm=-.6,pitch=-.6)+K(.40,eo=0.,mo=0.,br=0.,sm=0.,pitch=-.3)+K(1.0,lean=.20,bend=6.)+K(1.9,kn=.3,lean=.08,aR=-1.15,eR=-.9,aL=-1.05,eL=-.95)+K(2.45,kn=0.,hy=-3.,sq=1.08,bend=-4.,lean=-.04,pitch=.4)+K(2.6,eo=1.,ba=1.3,br=-.2,sm=-.4,psi=16.,sq=1.)
H4=Yan('hlz',d0,5,[(0,.95,5.7),(1.6,.95,5.7),(2.4,.45,5.9),(9,.45,5.9)],Ke,size=.93,up=[(0,PY),(9,PY)],face=[(0,-1)],dou=[(0,.5,.6)])
Ko=daxiao(0,5,.26)+K(1.65,eo=1.,mo=.2,sm=0.,lean=.1,pitch=-.6,ba=0.)+lian(1.95,'pa')+K(2.3,lean=-.16,aR=-1.7,eR=-.6,aL=1.4,hy=8.,mo=.8)
M4=Yan('mo2',d0,5,[(0,GX_,GZ),(9,GX_,GZ)],Ko,size=GS,face=[(0,1)],ran=JIN,L=(1.06,0),dou=[(2.0,5,1.)])
@tk(4,0,4,1,'SH',SHL,[(4,0,R_(.92,1.05,3.75,.74,.98,5.7,1120),2.),(4,.24,R_(.90,1.08,3.6,.72,1.0,5.7,1120),2.1),(4,.62,R_(.9,2.2,1.3,.0,2.2,6.4,980),4.9),(4,1,R_(1.0,1.6,-.6,-.6,3.4,6.6,960),6.4)],every=.16,dof=.3)
def _(c):
    s=c.T-d0; n=NQ(s); ju(c,M4); hei(c,.26*(1-U_(s,.9,.8))); deng(c,n); p=H4.fang(c); huom(c,p,.09+.27*n+.5*U_(s,2.5,.3),dx=.36-.36*U_(s,2.45,.3),h=.40+.26*U_(s,1.8,.6)+1.15*U_(s,2.45,.3))
    def f(F,J):
        for i in range(6):
            v=(s-.95-i*.30)/.55
            if 0<v<1: [F.rib([J(RR[i]*math.cos(b),PY+.9*v+h,6+RR[i]*math.sin(b))[0] for h in np.linspace(0,.55*(1-v),6)],J(0,1,6)[1]*.03,GRL,.8*(1-v),ta=.3,tb=.6) for b in np.linspace(0,6.28,8+4*i)]
        n>5.5 and gather(F,J,.45,5.9,s,U_(s,2.5,.3),1.7)
    c.F(f); jolt(c,d0+.95+1.5,6); jolt(c,d0+2.45,5)
# ================= 6 一个长，一个缩 =================
e0=Z[5]; BU=[.45,.95,1.45]; HX5,HZ5=-4.3,8.2 # 三下
zz=lambda s,a,b:a+(b-a)*sum(min(1.12,1-math.exp(-9*max(0,s-t))*math.cos(15*max(0,s-t))) for t in BU)/3
Kf=lian(0,'hen')+K(0,aR=-.4,aL=.3,hy=0.,eR=-.8,eL=-.8)+sum([K(t-.10,hy=10.,sq=.92)+K(t+.04,hy=-3.,sq=1.10)+K(t+.25,hy=0.,sq=1.) for t in BU],[])+K(1.9,pitch=-.8,lean=.10,sm=.3,ba=.6,ly=2.,aR=-.2,eR=-.3)+K(2.75,aR=-1.9,eR=-.4,lean=0.)+K(2.98,lean=.24,aR=-1.22,eR=-.02,bend=3.,hy=3.)+K(3.45,lean=.06,bend=0.,hy=0.,aR=-1.95,eR=-.45,pitch=-.1,psi=20.,sm=.8)
H5=Yan('hlz',e0,6,[(0,HX5,HZ5),(9,HX5,HZ5)],Kf,size=6.,face=[(0,1)],L=(1.05,0))
Kg=lian(0,'pa')+K(0,aR=-1.2,aL=1.2,hy=5.)+sum([K(t,sq=.86,hy=14.,mo=.8)+K(t+.2,sq=1.05,hy=3.) for t in BU],[])+jing(1.85)+K(2.6,mo=.8,aR=-1.,aL=.8)+sum([K(3.30+i*.2,aR=-2.3,aL=.6,tilt=.1)+K(3.40+i*.2,aR=-.5,aL=2.3,tilt=-.1) for i in range(6)],[])
M5=Yan('mo2',e0,6,[(0,1.4,8.0),(2.35,1.4,8.0),(3.1,-.35,7.9),(9,-.35,7.9)],Kg,size=.72,up=[(0,PY),(1.98,PY),(2.12,PY+.25),(2.28,PY),(9,PY)],face=[(0,-1),(2.36,1),(2.42,-1)],ti=[(3.22,9)],ran=JIN,L=(1.08,0))
@tk(5,0,5,1,'SH',SHL,[(5,0,R_(.0,2.2,-2.6,-.4,3.4,8.,930),10.6),(5,.40,R_(-.4,2.1,-3.0,-1.0,3.7,8.,930),11.),(5,.54,R_(.0,1.7,-1.6,-.9,2.7,8.,980),9.6),(5,.72,R_(.0,1.6,-1.2,-1.0,2.5,8.,980),9.2),(5,1,R_(-.6,2.2,-2.4,-1.6,4.4,8.,1000),10.4)],every=.16,dof=.3)
def _(c):
    s=c.T-e0; g=zz(s,.17,1.); m=zz(s,8.2,1.); deng(c,6); dy=-.2-1.7*max(0,g-.17); H5.fang(c,big=g,dy_=dy); u_=min(1,max(0,(m-1)/7.2))
    if s<3.17: M5.fang(c,big=m,dx=2.2*u_,z_=(8.+4.*u_) if s<2.3 else float(np.interp(s,M5.g,M5.Z)),dy_=-3.0*u_,fl=32)
    else: hx,hy=shou(H5,c.T,HX5,0.,g,0.,dy); w=min(1,(s-3.17)/.08); mx=float(np.interp(s,M5.g,M5.X)); M5.fang(c,dx=(hx+.10-mx)*w,dy_=max(0.,hy-1.42-PY)*w,z_=HZ5-.15,fl=32)
    c.F(lambda F,J:F.glow(*J(HX5,1+3.4*g,HZ5+1)[0],J(0,1,HZ5)[1]*(1+5.5*g),GR,.10))
    for t in BU: c.F(lambda F,J,t=t:ring(F,J,HX5,HZ5,(s-t)/.7,5.5,QI)); lang(c,HX5,HZ5-1.2,(s-t)/.8,2.+1.5*(t>.5),int(t*10)); jolt(c,e0+t,6)
    c.F(lambda F,J:[puff(F,J,1.4-.6*i,7.9,(s-2.40-i*.2)/.5,1,5,.6,i) for i in range(3)]); jolt(c,e0+3.17,6)
# ================= 7 一口吞 =================
f0=Z[6]
Ki=lian(0,'hen')+K(0,pitch=.1,psi=18.,ba=.4,sm=.5,aR=-1.75,eR=-.45)+K(.50,mo=1.35,mw=1.7,sm=.2,pitch=.45,sq=1.06,ba=0.,br=.5,lean=-.05,aR=-2.1,eR=-1.0)+K(.80,aR=-2.05,eR=-1.75)+K(1.10,mo=0.,mw=1.1,sm=.2,sq=.90,hy=5.,eo=0.,pitch=0.)+K(1.22,aR=-.4,eR=-.6)+K(1.34,sq=1.04)+K(1.46,sq=.96)+K(1.60,sq=1.03)+K(1.75,sq=.93,hy=6.,pitch=-.3)+K(1.95,sq=1.09,hy=-2.,pitch=.3)+K(2.15,sq=1.,hy=0.,eo=1.)+K(2.45,mo=.42,mw=.6,sm=0.,sq=1.08,pitch=.3)+K(2.75,mo=0.,sq=1.,sm=1.,eo=-1.,mw=1.2,tilt=.10,aR=-.35,eR=-1.55)
H6=Yan('hlz',f0,5,[(0,0,6.),(9,0,6.)],Ki,size=.93,face=[(0,1)],hold=[(0,None,None)],up=[(0,PY),(9,PY)])
Kj=lian(0,'pa')+K(0,mo=.9)+sum([K(i*.2,aR=-2.4,aL=.5,tilt=.12)+K(.1+i*.2,aR=-.4,aL=2.4,tilt=-.12) for i in range(6)],[])
M6=Yan('mo2',f0,2,[(0,0,5.75),(9,0,5.75)],Kj,size=.21,face=[(0,-1)],ti=[(0,9)],ran=JIN,L=(1.08,0))
@tk(6,0,6,1,'SH',SHL,[(6,0,R_(.42,1.45,3.9,.30,1.42,6.,1150),2.1),(6,.28,R_(.32,1.45,4.1,.20,1.42,6.,1150),1.9),(6,.55,R_(.25,1.38,4.0,.12,1.30,6.,1150),2.),(6,1,R_(.25,1.30,3.5,.08,1.12,6.,1150),2.5)],every=.16,dof=.8)
def _(c):
    s=c.T-f0; deng(c,6); H6.fang(c); v=ez((s-.82)/.22)
    if s<1.05: hx,hy=shou(H6,c.T,0.,PY); zx,zy=shou(H6,c.T,0.,PY,zui=True); w=1-v; M6.fang(c,big=1-.45*v,dx=(hx+.02)*w+zx*v,dy_=(hy-.40)*w+(zy-.13)*v,key=-.2,fl=32)
    def f(F,J):
        k=J(0,1,6)[1]; v=(s-1.75)/1.0; 0<v<1 and F.glow(*J(.02,1.10-.40*ez(v*2),5.9)[0],k*(.18+.30*v),GOLDM if v<.45 else GR,.95*(1-ez((v-.6)/.4)))
        b=(s-2.45)/.75
        if 0<b<1:
            q=np.random.RandomState(9)
            for _ in range(9): F.dot(*J(.22+.5*out3(b)*q.uniform(.4,1.2),1.33+.30*b*q.uniform(.2,1.3),5.7)[0],k*.055*q.uniform(.6,1.4)*(.5+b),(150,225,250),.6*(1-b),False)
    c.F(f); jolt(c,f0+1.08,5); jolt(c,f0+2.45,3); bai(c,ez((s-3.25)/.33))
# ================= 8 石屋：睁眼 =================
g0=Z[7]
@tk(7,0,7,1,'SW',SWL,[(7,0,R_(1.0,1.10,3.0,1.03,1.05,4.6,1200),1.7),(7,.27,R_(.95,1.12,2.7,1.0,1.02,4.6,1200),2.),(7,.46,R_(.0,1.38,.2,-.30,.95,4.8,1130),4.6),(7,1,R_(.0,1.36,.4,-.30,.92,4.8,1130),4.4)])
def _(c):
    s=c.T-g0; op=s>.75; fall=ez((s-1.45)/.45)**2
    c.M('hlz',1.05,4.6,size=.93,sit=True,flip=True,handR=hg,blink=1.,eyes='closed' if not op else 'open',mouth='flat',brow=-.4*op,armR=-.5,eR=-.8,armL=-.5,eL=-.8,lean=.05*math.sin(s*5),hy=1.5*math.sin(s*5),look=(3,0) if s>1.2 else (0,0),tilt=.0)
    c.M('mo2',-1.75-.1*fall,4.75,size=TALL,sit=True,eyes='closed',mouth='flat',armR=-.1,eR=-.1,armL=-.1,eL=-.1,tilt=-.32,lean=-.10,rot=1.25*fall)
    v=ez((s-1.6)/.9); c.P('yuhun',2.35+.04*math.sin(s*44)*(s>.9)+1.2*v,5.3+.4*v,.9-.1*(s>1.6),y=1.45+.05*math.sin(s*4)+.1*v,fl=36,key=-.1)
    def f(F,J):
        k=J(0,1,4.5)[1]; F.glow(*J(1.05,1.0,4.5)[0],k*.9,GR,.28*(1-ez((s-.75)/1.2))); v=(s-.75)/.9; ring(F,J,1.05,4.6,v,2.4)
        [puff(F,J,-2.4,4.6,(s-1.88)/.6,d,6,.9,5+d) for d in (-1,1)]
    c.F(f); bai(c,1-ez(s/.45)); jolt(c,g0+1.88,5)
if __name__=='__main__': chu(sys.argv,SEC)
