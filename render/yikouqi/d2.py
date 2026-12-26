# -*- coding: utf-8 -*-
"""第 1 集后半：捡瓶、吸光、留信、催熟、救厉飞雨、喂毒、练剑、夺舍、了结、认出张铁。用法同 d1.py，时间从 0 算（接在 40 秒后面）"""
from qixuan import *
import ruan
from dong import *
D=[9.,7.5,8.8,4.,7.,9.,11.,6.,13.,7.,14.]; EE=list(np.cumsum(D)); SEC=float(EE[-1]); shijian(EE,[]); lib6.TOTAL=SEC; S0=[0.]+EE
hg=hong_(); B=lambda t,a,b,d=.3:U_(t,a,d)*(1-U_(t,b,d))
def huang(P,O,ink,G,E): pingni(P,O,ink,G,E)
def ye(c,x0,x1,z,n,s,on=1.,seed=3): # 风里的落叶
    q=np.random.RandomState(seed); t,a,b=c.S['leaf']
    for i in range(n): u=(s*q.uniform(.16,.30)+q.rand())%1; c.w.bill(t,x0+(x1-x0)*q.rand()+.5*math.sin(s*1.3+i)+u*.6,z+q.uniform(-.8,1.6),a*1.3,b*1.3,c.cam,y=2.9*(1-u)+.02,rot=s*2+i,piv=(0,b*.6),fl=0,out=c.out)
NI=dict(NIGHT,amb=(.80,.68,.58),lamps=[(1.35,1.0,6.0,.45,.55,.45,3.)])
def deng(c): m=t_wood('qx_deng',.6,.3,'#a07a50'); q=c.w.quad; o=c.out; q([(1.05,.46,6.15),(1.75,.46,6.15),(1.75,.46,5.75),(1.05,.46,5.75)],m,out=o,fl=2); q([(1.05,.46,5.75),(1.75,.46,5.75),(1.75,.38,5.75),(1.05,.38,5.75)],m,out=o,fl=2,L=(.7,.1)); [q([(x,.38,5.77),(x+.09,.38,5.77),(x+.09,0,5.77),(x,0,5.77)],m,out=o,fl=2,L=(.62,.1)) for x in (1.09,1.62)]
KP=lian(0,'le')+K(0,mo=0.,aR=-.5,aL=.3)+sum([K(t-.16,lean=-.12,aR=.5,aL=-1.)+K(t,lean=.14,aR=-1.,aL=.6,sq=1.06) for t in (.55,1.35,2.1)],[])+K(2.58,lean=-.16,aL=-1.1,aR=.6)+K(2.75,sq=.82,lean=.20,eo=0.,mo=.9,sm=-.6,br=.8,mw=1.2)+K(2.90,sq=1.12,aR=-1.3,aL=-1.2,eR=-1.,eL=-1.,lean=.34,hy=10.,bend=10.,mo=.4,ba=.8)+sum([K(3.1+i*.30,sq=.93,tilt=.12)+K(3.25+i*.30,sq=1.07,tilt=-.12) for i in range(4)],[])+zuo(4.32)+K(4.45,ba=0.,br=.8,mo=.35,eo=.6,tilt=0.)+K(4.8,eo=1.,mo=0.,sm=0.,pitch=-.5,psi=24.,br=.3)+K(5.05,hy=10.,lean=.50,bend=8.,aR=-.75,eR=-.05,aL=.2)+K(5.55,hy=0.,lean=0.,bend=0.,aR=-1.35,eR=-.75,pitch=-.2,psi=20.,sq=1.05)+K(5.8,sq=1.)+sum([K(6.0+i*.16,aL=-1.45,eL=-.9)+K(6.08+i*.16,aL=-1.15,eL=-1.1) for i in range(7)],[])+K(7.05,aL=-.3,sq=.90,es=1.32,hy=8.,br=.9,mo=.3)+K(7.2,sq=1.10,hy=-2.,mo=.7,aL=1.2)+K(7.6,sq=1.,hy=0.,aL=-.2,mo=.3)+lian(7.95,'le')+K(8.15,aR=-.95,eR=-1.75,lean=.05,sq=1.05)+K(8.4,sq=1.)
YP=Yan('hlq',0,9.2,[(0,-2.6,6.1),(2.75,-.42,5.9),(3.1,-.62,5.9),(3.4,-.40,5.9),(3.7,-.66,5.9),(4.0,-.48,5.9),(4.3,-.62,5.9),(4.95,-.60,5.9),(5.35,.0,5.75),(9.3,.0,5.75)],KP,size=KID,face=[(0,1)],hold=[(0,hg,None),(5.22,hong_(pingn2),None),(7.05,hong_(pingz),None),(8.35,hg,None)],up=[(0,0)]+[q for t in (.55,1.35,2.1) for q in ((t-.12,0),(t,.10),(t+.12,0))]+[q for i in range(4) for q in ((3.02+i*.30,0),(3.14+i*.30,.15),(3.28+i*.30,0))]+[(9,0)])
# ================= 0 落叶山路：一路踢叶子，踢到小瓶 =================
@tk(0,0,0,1,'SL',DAY,[(0,0,R_(-.9,1.15,1.6,-.7,.90,6.,1300),4.4),(0,.30,R_(-.35,.70,3.1,.05,.62,5.8,1330),2.8),(0,.55,R_(-.25,.75,3.1,.15,.66,5.8,1330),2.7),(0,1,R_(.0,.95,3.7,.10,.88,5.8,1330),2.1)],dof=.7)
def _(c):
    s=c.T-S0[0]; K_=2.75; hit=s>K_; pk=5.2 # K_ 踢到，pk 捡起
    x,z,_,w_,_=way(c,(0,0,-2.6,6.1),(0,K_/9,-.42,5.9)); hop=B(s,K_+.1,4.4,.12); x+=.10*math.sin(s*9)*hop
    if s>4.5: x,z,_,w_,_=way(c,(0,4.5/9,-.42,5.9),(0,5.0/9,.02,5.75))
    bend=B(s,4.95,5.45,.28); up=U_(s,5.55,.4); wipe=6.1<s<7.6; bag=s>8.35
    YP.fang(c)
    if s<pk+.02: c.P('niping',.42,5.62,1.35,y=-.02,rot=.50+.25*B(s,K_,K_+.25,.08),key=-.12)
    ye(c,-3,3,6.3,9,s)
    q=np.random.RandomState(3); t,a,b=c.S['leaf']
    for k0 in (.55,1.35,2.1,K_): # 每脚踢起一蓬
        v=s-k0
        if 0<v<1.3:
            X0=way(c,(0,0,-2.6,6.1),(0,K_/9,-.42,5.9))[0] if k0>s else -2.6+2.2*(k0/K_)+.35
            for i in range(9): vx,vy=q.uniform(.5,1.9),q.uniform(1.5,3.0); c.w.bill(t,X0+vx*v,5.6+.05*i,a*1.35,b*1.35,c.cam,y=max(.0,vy*v-2.6*v*v),rot=v*5+i,piv=(0,b*.6),fl=0,out=c.out)
    v=s-K_
    if 0<v<.55:
        def f(F,J):
            p,k=J(.30,.20,5.45)
            for i in range(9): g_=2.0+i*.30; e=ez(v/.2); F.rib([(p[0]+k*r*math.cos(g_),p[1]-k*r*math.sin(g_)) for r in np.linspace(.12+.18*e,.18+(.22+.07*(i%2))*e+.1,6)],k*.022,(90,215,255),1-ez((v-.3)/.25),False)
        c.F(f); 
    jolt(c,K_,6); c.F(lambda F,J:[puff(F,J,-.6,5.8,(s-4.42)/.6,d,6,.7,4+d) for d in (-1,1)])
    if 7.0<s<8.1: c.F(lambda F,J:F.glow(*J(.42,.62,5.7)[0],J(0,1,5.7)[1]*.45,(190,255,210),.45*B(s,7.0,7.9,.2)))
# ================= 1 夜里：困得点头，瓶子自己吸起光来 =================
@tk(1,0,1,1,'SG',NI,[(1,0,R_(.75,1.25,2.3,.95,.80,6.4,1300),4.),(1,.45,R_(.80,1.05,3.1,.95,.76,6.4,1330),3.1),(1,1,R_(1.05,.90,3.9,1.12,.74,6.2,1330),2.2)])
def _(c):
    s=c.T-S0[1]; w=s>2.7; nod=.10*max(0,math.sin(s*2.6))*(s<2.4); g_=U_(s,1.7,1.4); near=U_(s,4.2,.8)
    c.M('hlq',.36+.16*near,6.3,size=KID,handR=hg,eyes='half' if s<1.3 else 'closed' if not w else 'wide',mouth='flat' if not w else 'o' if s<5.6 else 'smile',armR=-.35-.8*U_(s,4.4,.5),eR=-.6,armL=-.3-.9*U_(s,2.8,.2)*(1-U_(s,4.2,.4)),eL=-.5-.7*U_(s,2.8,.2),tilt=.18*(s<2.6)+nod,lean=.05+nod-.12*B(s,2.7,3.5,.12)+.16*near,look=(3,4))
    deng(c); c.P('lvping',1.4,5.93,1.5,y=.46+.02*math.sin(s*3)*g_*0,fl=36 if g_>.05 else 0,key=-.2)
    def f(F,J):
        p,k=J(1.4,.66,5.9); q=np.random.RandomState(5); F.glow(*p,k*(.55+.35*g_+.05*math.sin(s*5)),(190,255,210),.36*g_)
        for i in range(52):
            a=q.uniform(-.9,2.3); R0=q.uniform(1.2,2.6); per=q.uniform(1.2,2.0); u=(s/per+q.rand())%1; e=(1-u)**1.4
            C=[J(1.4+R0*r_*math.cos(a+(1-r_)*1.2),.70+R0*r_*.8*math.sin(a+(1-r_)*1.2),5.9)[0] for r_ in np.linspace(min(1.2,e+.26),e,9)]; o=g_*min(1,u*6)*min(1,(1-u)*5+.2); F.rib(C,k*.018,(215,255,230),.72*o,ta=.8,tb=.05); F.dot(*C[-1],k*.017,(240,255,245),o)
    c.F(f)
def ying(c,u): # 纸窗上走过去的影子：前头一个披斗篷的，后头一个拖着长头发的
    if not 0<u<1: return
    def d(g):
        for x,k,h in ((-90+420*u,1.,1),(-190+420*u,.80,0)):
            H=205*k; Y=212
            P=[[x-46*k,Y,1],[x-40*k,Y-H*.45],[x-34*k,Y-H*.80],[x,Y-H],[x+34*k,Y-H*.80],[x+40*k,Y-H*.45],[x+46*k,Y,1]] if h else [[x-34*k,Y,1],[x-40*k,Y-H*.5],[x-34*k,Y-H*.82],[x-10*k,Y-H*.97],[x,Y-H*1.08],[x+10*k,Y-H*.97],[x+34*k,Y-H*.82],[x+40*k,Y-H*.5],[x+34*k,Y,1]]
            g.fill(cr(P,5,True),'#2a2420',.85,2)
    from world import svgimg
    t=live(('ying',round(u*60)),lambda:svgimg(304,200,d,2.)); c.w.quad([(-.95,2.2,5.52),(.65,2.2,5.52),(.65,1.15,5.52),(-.95,1.15,5.52)],t,fl=36,L=(1.,0),key=-.08,out=c.out)
# ================= 2 两张床，一张空了 =================
@tk(2,0,2,1,'WU',WUL,[(2,0,R_(-.1,1.45,-.6,.1,.95,4.6,1050),5.),(2,.38,R_(.25,1.30,.5,.65,.86,4.5,1050),3.9),(2,.64,R_(.05,1.18,1.3,.30,1.05,4.3,1080),2.8),(2,1,R_(.05,1.32,.5,.12,1.18,4.8,1050),3.7)])
def _(c):
    s=c.T-S0[2]; x,z,_,w_,d_=way(c,(2,0,-1.5,3.0),(2,.18,.60,3.85)); rd=s>3.0; dn=U_(s,5.9,.5); 
    c.M('hlq',x,z,size=.82,walk=w_,handR=hg if s<2.55 else hong_(xinz),eyes='happy' if s<1.3 else 'open' if s<3.2 else 'wide' if s<5.9 else 'half',mouth='smile' if s<1.3 else 'flat' if s<3.2 else 'o' if s<4.4 else 'frown',brow=.75*U_(s,4.2,.3),armR=-.3-.85*U_(s,2.1,.35)-.0*rd+.55*dn-.7*B(s,.5,1.3,.25),eR=-.3-.45*U_(s,2.9,.3)+.3*dn,armL=-.2-.7*U_(s,2.9,.3)*(1-dn),eL=-.4-.4*U_(s,2.9,.3),flip=s>8.0,lean=.25*B(s,2.1,2.6,.25)+.10*dn*(s<7.9),tilt=.14*dn*(s<7.9),look=(5,-4) if s>8.0 else (3,2) if s<2.9 else (2,6) if s<5.9 else (3,7))
    ying(c,(s-5.5)/2.7)
    if s<2.55: c.P('xin',1.28,3.55,1.3,y=.62,fl=0,key=-.2,rot=.1)
# ================= 3 夜里，一滴绿液 =================
@tk(3,0,3,1,'SG',dict(NIGHT,amb=(.86,.78,.70),lamps=[(-3.1,.8,4.6,.30,.42,.30,2.4)]),[(3,0,R_(-1.9,1.20,1.5,-2.80,.78,5.0,1300),3.3),(3,1,R_(-2.35,.95,2.15,-2.98,.62,4.9,1330),2.6)])
def _(c):
    s=c.T-S0[3]; tp=U_(s,.5,.5); c.P('miao',-3.10,4.50,1.7,y=.18,fl=0,key=-.1); c.M('hlq',-2.30,4.30,flip=True,size=.84,handR=hong_(pingz if s<.75 else pingd),eyes='open' if s<2. else 'wide',mouth='flat',armR=-.7-1.35*tp,eR=-.5+.45*tp,armL=-.4,eL=-.7,lean=.08+.12*tp,look=(4,6))
    def f(F,J):
        v=(s-1.35)/.42
        if 0<v<1: p,k=J(-3.08,.60-.34*v*v,4.4); F.glow(*p,k*.16,(150,255,170),.9); F.dot(*p,k*.034,(110,225,110),1,False); F.dot(p[0]-k*.010,p[1]-k*.012,k*.012,(230,255,230),1,False)
        u=(s-1.75)/1.7
        if 0<u<1: F.glow(*J(-3.12,.32,4.5)[0],J(0,0,4.5)[1]*(.30+.5*u),(150,255,180),.95*(1-u))
    c.F(f)
KG=K(0,eo=.45,mo=0.,sm=0.,lean=.06)+K(.45,mo=.85,mw=.9,sm=0.,eo=0.,pitch=.5,aL=-2.3,eL=-.6,sq=1.06)+K(1.15,mo=0.,eo=.5,pitch=0.,aL=-.2,eL=-.4,sq=1.)+K(1.7,eo=1.,psi=22.,br=.4)+jing(1.95)+K(2.55,lean=-.35,aR=.8,aL=.9,mo=.8)+zuo(2.85)+tai(3.05)+K(3.05,mo=.4)+K(3.65,aR=-1.35,eR=-.7,pitch=-.2,psi=20.,ly=0.,mo=.2,sm=.2)+K(4.35,pitch=.6,aR=-1.2)+K(4.6,hy=0.,lean=0.,aL=.3)+lian(4.7,'le')+sum([K(4.75+i*.42,hy=12.,sq=.90,aR=-.6,aL=.8)+K(4.90+i*.42,hy=-3.,sq=1.12,aR=-2.6,eR=-.1,aL=2.3,eL=.2,tilt=.14*(-1)**i) for i in range(5)],[])
YG=Yan('hlq',S0[4],7.2,[(0,.9,5.0),(1.9,-1.55,4.25),(2.45,-1.55,4.25),(2.85,-1.02,4.35),(4.45,-1.02,4.35),(4.75,-1.25,4.3),(7.3,-1.25,4.3)],KG,size=.84,face=[(0,-1)],hold=[(0,hg,None),(3.5,hong_(pingz),None)],up=[(0,0),(2.09,0),(2.3,.26),(2.5,0),(2.62,0),(2.74,.10),(2.86,0)]+[q for i in range(5) for q in ((4.86+i*.42,0),(5.00+i*.42,.24),(5.15+i*.42,0))]+[(7.2,0)])
# ================= 4 天一亮，长得比人高 =================
@tk(4,0,4,1,'SG',MORN,[(4,0,R_(-.6,1.45,-.2,-1.9,1.05,5.8,1230),5.4),(4,.40,R_(-1.4,1.40,.5,-2.6,1.12,5.8,1230),4.4),(4,1,R_(-1.75,1.30,1.3,-2.45,1.10,5.6,1250),3.6)])
def _(c):
    s=c.T-S0[4]; x,z,_,w_,_=way(c,(4,0,.9,5.0),(4,.27,-1.55,4.25)); g_=1+.05*math.exp(-s*1.2)*math.sin(s*9); c.P('dacao',-3.15,5.0,1.08*g_,y=.16,key=-.1); st=U_(s,1.95,.15); joy=s>5.0
    YG.fang(c); c.F(lambda F,J:[puff(F,J,-1.0,4.35,(s-2.92)/.6,d,6,.7,4+d) for d in (-1,1)])
    c.F(lambda F,J:[(F.glow(*J(-3.15+a+.05*math.sin(s*2+i),b,4.9)[0],16,(200,255,215),.8*h),F.dot(*J(-3.15+a+.05*math.sin(s*2+i),b,4.9)[0],3.4,(235,255,240),h)) for i,(a,b) in enumerate(((-.7,1.2),(.62,1.55),(-.35,2.1),(.35,.7),(.75,2.0),(-.6,.6))) for h in [.5+.5*math.sin(s*3+i*1.7)]])
# ================= 5 路边救了厉飞雨 =================
@tk(5,0,5,1,'SL',DAY,[(5,0,R_(.8,1.35,.9,.7,.95,6.,1300),5.2),(5,.35,R_(.35,1.05,2.2,.25,.74,6.,1330),4.),(5,.68,R_(.25,1.05,2.6,.12,.80,6.,1330),3.5),(5,1,R_(.2,1.25,1.9,.10,.98,6.,1330),4.1)],dof=.7)
def _(c):
    s=c.T-S0[5]; x,z,_,w_,_=way(c,(5,0,2.6,6.3),(5,.17,.80,6.1)); dn=s>1.75; up=s>6.2; tr=1-U_(s,5.0,.5)
    o=dict(size=.96,flip=True,eyes='strain' if s<5.0 else 'open' if s<6.2 else 'happy',mouth='teeth' if s<5.0 else 'flat' if s<5.6 else 'smile',sweat=int(s<5.2))
    if dn and not up: tk_=U_(s,4.2,.3); c.M('lfy',.72,6.1,sit=True,armR=-1.15*(1-tk_)-1.0*tk_*(1-U_(s,4.7,.2))-2.1*U_(s,4.7,.2)*(1-U_(s,5.2,.3))-.3,eR=-1.3*(1-tk_)-.2*tk_-.9*U_(s,4.7,.2)*(1-U_(s,5.2,.3)),armL=-.4,lean=.16*tr,tilt=.10*tr+.02*math.sin(s*30)*tr,**o)
    elif not dn: c.M('lfy',x,z,walk=w_,lean=.22+.10*math.sin(s*5),armR=-1.2,eR=-1.4,armL=.3,handL=None,**o)
    else: c.M('lfy',.72,6.1,lean=0.,armR=-1.35*U_(s,6.7,.2)-.2,eR=-.12,armL=-.2,**o)
    if s>1.1: v=min(1,(s-1.1)/.5); c.P('dao',1.75,5.75,1.,y=.05+.7*(1-v)*(1-v),rot=.1+2.5*(1-v))
    X,Z,_,m_,_=way(c,(5,.21,-3.0,5.8),(5,.40,-.55,5.95)); c.M('hlq',X,Z,size=.90,walk=m_,run=m_,handR=hong_(yao1) if 3.7<s<4.45 else hg,eyes='open' if s<6.3 else 'happy',mouth='flat' if s<6.3 else 'smile',brow=.35*(s<5.5),armR=-.3-1.05*U_(s,3.65,.3)*(1-U_(s,4.6,.3))-1.15*U_(s,6.7,.2),eR=-.4+.35*U_(s,3.65,.3),armL=-.4,eL=-.5,lean=.18*B(s,3.6,4.7),look=(4,4) if s<6.2 else (3,-2))
    ye(c,-3,3.5,6.6,8,s,seed=7)
    if 0<s-6.92<.45: c.F(lambda F,J:burst(F,J,.10,1.0,5.9,(s-6.92)/.45,1,.35,4,GOLD))
# ================= 6 墨大夫屋里：翻脸喂毒 =================
@tk(6,0,6,1,'MW',MWL,[(6,0,R_(.9,1.45,-.6,.15,1.10,4.6,1100),4.9),(6,.34,R_(.45,1.30,.5,-.10,1.08,4.3,1130),3.8),(6,.46,R_(.70,1.25,.8,.15,1.10,4.4,1130),3.5),(6,.74,R_(.55,1.20,1.45,.12,1.0,4.2,1130),2.8),(6,1,R_(.75,1.15,1.75,.62,.98,4.2,1130),2.5)])
def _(c):
    s=c.T-S0[6]; bad=s>3.3; X,Z,_,m_,_=way(c,(6,.34,3.2,6.0),(6,.47,1.95,5.5)); s>3.7 and c.M('tienu',X,Z,size=JU,flip=True,walk=m_,mouth='none',armR=-.1,armL=.1,eyes='none')
    fd=U_(s,6.0,.35); x,z,_,w_,_=way(c,(6,0,2.4,4.1),(6,.16,.70,4.05)); sw=s>6.5; bk=.16*B(s,4.1,6.0,.3)
    c.M('mo2',-1.05+.30*U_(s,5.6,.4),4.1,size=TALL,eyes='half' if s<1.6 else 'open' if not bad else 'angry',mouth='flat' if s<1.6 else 'smile' if not bad else 'teeth',brow=0. if not bad else -1.,handR=wanzi if 4.9<s<6.45 else None,armR=-.3-.9*B(s,1.7,3.1)-1.0*U_(s,5.0,.35)*(1-U_(s,6.7,.4))-.25*fd*(1-U_(s,6.7,.4)),eR=-.8*(1-U_(s,5.0,.35))-.05,armL=-.6,eL=-.9,lean=.03+.17*U_(s,3.3,.2)*(1-U_(s,7.0,.5)),look=(3,3))
    c.M('hlq',x+bk,z,size=.90,flip=True,walk=w_,blink=1.,handR=hg,eyes='open' if s<3.4 else 'wide' if s<6.3 else 'strain' if s<7.4 else 'half' if s<9.2 else 'angry',mouth='smile' if s<3.4 else 'frown' if s<6.2 else 'o' if s<6.55 else 'flat' if s<7. else 'teeth' if s<8. else 'frown' if s<9.2 else 'flat',brow=0. if s<3.4 else .8 if s<9.2 else -1.,sweat=int(s>3.9),armR=-.3-.6*B(s,3.6,6.6)-1.7*B(s,7.0,8.6,.25),eR=-.5-.6*B(s,3.6,6.6)-.9*B(s,7.0,8.6,.25),armL=-.3-.3*U_(s,3.6,.3),eL=-.8,lean=-.14*B(s,3.5,6.4)+.22*B(s,7.0,8.8,.3),look=(1,-3) if s<4.0 or s>5.0 else (-6,-6))
    s>3.3 and jolt(c,S0[6]+3.3-c.t*0,5)
# ================= 7 夜里练剑 =================
@tk(7,0,7,1,'LN',dict(NIGHT,amb=(.86,.78,.72)),[(7,0,R_(.6,1.30,1.7,.5,1.0,6.2,1330),4.5),(7,1,R_(.25,1.15,2.5,.25,.98,6.2,1330),3.7)])
def _(c):
    s=c.T-S0[7]; H=(1.2,2.9,4.4); a=-.35; ln=0.; act=None
    for h in H:
        v=s-h
        if -.6<v<.8: r=ez((v+.6)/.45) if v<-.1 else 1-ez((v+.10)/.16); a=-.35-2.3*r-(1.15*(1-r) if v>-.1 else 0)*1.; ln=-.14*r+.24*(v>-.1)*(1-ez((v-.4)/.4)); act=v
    x=-.75+.55*sum(ez((s-h+.12)/.22) for h in H)*.62; c.M('hlz',x,6.1,size=.93,handR=hong_(duanjian),eyes='angry',mouth='flat',sweat=int(s>3),armR=a,eR=-.08,armL=.35,eL=-.6,lean=ln,stR=1.1 if act and act>-.1 else 1.,snap=0)
    c.M('lfy',2.05,7.0,flip=True,eyes='open' if s<4.7 else 'happy',mouth='smile',armR=-1.0-.4*(s>4.7)*abs(math.sin(s*9)),eR=-1.4,armL=-1.0,eL=-1.4,tilt=.08*max(0,math.sin(s*6))*(s>4.6))
    for i,h in enumerate(H):
        v=s-h+.06
        if 0<v<.42: u=ez(v/.13); c.F(lambda F,J,u=u,v=v,x=x:trail(F,[J(x+.05+1.10*math.cos(q),.92+1.05*math.sin(q),6.0)[0] for q in np.linspace(2.2,2.2-2.35*u,18)],J(0,1,6)[1],(255,240,205),.85*(1-ez((v-.18)/.24)),.22)) if u>.1 else None
# ================= 8 石屋：夺舍 =================
@tk(8,0,8,1,'SW',SWL,[(8,0,R_(.5,1.45,-.6,.1,1.0,4.8,1100),5.2),(8,.36,R_(.40,1.25,.7,.2,1.0,4.8,1150),3.9),(8,.62,R_(.55,1.12,1.6,.42,.95,4.6,1150),3.),(8,.80,R_(.75,1.08,2.1,.72,.94,4.6,1180),2.5),(8,1,R_(.60,1.12,1.5,.50,.98,4.6,1150),3.1)])
def _(c):
    s=c.T-S0[8]; lv=s>3.0 # 元神离体
    c.M('mo2',-1.75,4.75,size=TALL,sit=True,eyes='angry' if s<1.6 else 'closed',mouth='smile' if s<1.6 else 'flat' if s<2.6 else 'o',brow=-1. if s<1.6 else 0.,armR=-.8*(1-U_(s,2.8,.4))-.1,eR=-1.0*(1-U_(s,2.8,.4)),armL=-.8*(1-U_(s,2.8,.4))-.1,eL=-1.0*(1-U_(s,2.8,.4)),tilt=-.28*U_(s,2.9,.6),lean=-.08*U_(s,2.9,.6),hx=.8*math.sin(s*30)*(1.8<s<2.9))
    U=ease((s-3.0)/2.4); ins=s>5.5; win=s>8.6; sh=(5.5<s<9.2); pw=U_(s,8.4,.8)
    c.M('hlz',1.05,4.6,size=.93,sit=True,flip=True,handR=hg,blink=1.,eyes='open' if s<2.8 else 'wide' if s<5.4 else 'strain' if s<8.4 else 'angry' if s<11. else 'closed' if s<11.7 else 'open',mouth='flat' if s<2.8 else 'o' if s<5.4 else 'teeth' if s<10.6 else 'flat',brow=.6*(s<5.4),sweat=int(s>3.4),armR=-.9-1.3*U_(s,5.5,.2)*(1-pw),eR=-.9-.7*U_(s,5.5,.2)*(1-pw),armL=-.9-1.3*U_(s,5.5,.2)*(1-pw),eL=-.9-.7*U_(s,5.5,.2)*(1-pw),lean=-.10*B(s,3.6,5.4)+.12*B(s,5.6,8.6),hx=1.6*math.sin(s*36)*sh*(1-pw),look=(3,-3))
    if lv and not ins: r=.55+.65*ease((s-3.0)/.7)-.75*ease((s-5.15)/.35); c.P('mohun',-1.45+2.25*U,4.45,max(.08,r),y=.75-.18*U+.30*math.sin(math.pi*U)+.03*math.sin(s*9),fl=36,key=-.15)
    if ins and s<11.2: # 他身子里，两团光在顶：黄的先大，后来被蓝白的压没
        k_=1-ease((s-8.4)/2.2); c.P('mohun',1.02+.05*math.sin(s*31)*k_,4.40,.18+.62*k_*(1+.05*math.sin(s*17)),y=1.38+.10*(1-k_),fl=36,key=-.2)
    gy=2.35+.03*math.sin(s*40)*(s>9); c.P('yuhun',gy,5.3,min(1.,.3+.7*U_(s,2.2,.4))*(1-.0),y=1.45+.05*math.sin(s*3),fl=36,key=-.1) if s>2.2 else None
    def f(F,J):
        k=J(0,1,4.5)[1]
        if lv and not ins: # 尾巴和扑过来的劲
            x=-1.45+2.25*U; F.rib([J(-1.55+(x+1.55)*u,1.15+.32*math.sin(math.pi*u*U),4.6)[0] for u in np.linspace(0,1,14)],k*.10,(90,200,255),.6,ta=.6,tb=.1)
        if ins:
            o=J(1.05,1.05,4.5)[0]; P_=ease((s-8.4)/1.6); F.glow(*o,k*(.75+.06*math.sin(s*23)),(110,205,255),.42*(1-P_)); F.glow(*o,k*(.55+.6*P_),(255,235,190),.50*P_*(1-ez((s-11.)/1.2)))
            q=np.random.RandomState(int(s*8))
            if s<10.4: [F.rib([o+k*np.array([math.cos(a),-.8*math.sin(a)])*r for r in np.linspace(.55,.55+q.uniform(.15,.4),6)],k*.03,(110,215,255) if s<8.6 else (255,240,200),.8,ta=.2,tb=.6) for a in q.uniform(0,6.28,11)]
            v=(s-10.55)/.6
            if 0<v<1: burst(F,J,1.05,1.05,4.45,v,1,.9,5); ring(F,J,1.05,4.6,v,1.5)
    c.F(f); jolt(c,S0[8]+5.5,7); jolt(c,S0[8]+10.55,8)
# ================= 9 墨大夫倒下，绿光团也没逃掉 =================
@tk(9,0,9,1,'SW',SWL,[(9,0,R_(.4,1.30,.4,.05,.95,4.8,1130),4.3),(9,.45,R_(.15,1.25,.7,-.10,.92,4.8,1130),4.1),(9,1,R_(.10,1.18,1.1,-.30,.80,4.8,1140),3.6)])
def _(c):
    s=c.T-S0[9]; fl=ease((s-.7)/.55); fl=fl*fl
    if s<.7: c.M('mo2',-1.35,4.7,size=TALL,sit=True,eyes='closed',mouth='flat',tilt=-.28,armR=-.1,armL=-.1)
    else: c.M('mo2',-1.95+.20*fl,4.72,size=TALL,sit=True,rot=1.5*fl,y=.27*fl,snap=1,eyes='closed',mouth='flat')
    hit=2.75; x,z,_,w_,_=way(c,(9,.12,1.05,4.6),(9,.20,1.15,4.6)); c.M('hlz',1.10,4.5,size=.93,flip=s<1.7 or s>3.5,handR=hong_(duanjian) if 1.7<s<3.6 else hg,eyes='wide' if s<1.6 else 'angry' if s<3.4 else 'wide' if s<4.6 else 'half',mouth='flat' if s<4.4 else 'frown',brow=0. if s<3.5 else .7,sweat=1,armR=-.3-2.2*B(s,2.1,2.62,.25)-1.2*B(s,2.68,3.3,.1),eR=-.15,armL=-.3,eL=-.4,lean=.10*B(s,2.65,3.3,.12)+.10*U_(s,4.4,.5),tilt=.10*U_(s,4.4,.5),look=(2,7) if s<1.6 or s>3.5 else (5,-3))
    if s<hit: u=ease((s-1.2)/1.5); c.P('yuhun',2.95-.95*u+.10*math.sin(s*14)*(s>1.2),5.0-.4*u,.85,y=1.45-.25*u,fl=36,key=-.1)
    def f(F,J):
        v=s-hit+.06
        if 0<v<.45: u=ez(v/.13); trail(F,[J(1.15+1.05*math.cos(q),.95+1.05*math.sin(q),4.4)[0] for q in np.linspace(2.0,2.0-2.1*u,16)],J(0,1,4.4)[1],(255,240,205),.85*(1-ez((v-.2)/.24)),.2)
        v=(s-hit)/.55
        if 0<v<1: burst(F,J,2.0,1.45,4.5,v,1,.7,6)
    c.F(f); jolt(c,S0[9]+1.2,7)
_f2=people.LOOK['ztie2']['faceExtra']
def tb2(P,O,ink,G,E): _f2(P,O,ink,G,E); P('M29 -15L32 11M26 -4l9 -2.5M27 4l9 -2.5',None,'#a8584e',2.6) # 野狼帮那场留的疤
people.CAST['ztie2b']=people.CAST['ztie2']; people.LOOK['ztie2b']=dict(people.LOOK['ztie2'],faceExtra=tb2)
KZ=K(0,eo=1.,sm=0.,aR=-.2)+sum([K(1.75+i*.24,aR=-2.05,eR=-.15,tilt=.06)+K(1.87+i*.24,aR=-1.55,eR=-.15,tilt=-.04) for i in range(6)],[])+K(3.25,aR=-.2,eR=-.4,tilt=.14,psi=22.,pitch=.3)+K(3.55,tilt=0.,ba=.5,br=0.)+K(4.35,lean=.20,aR=-1.85,eR=-.05,aL=-1.6,eL=-.1,pitch=.4)+K(4.85,lean=-.06,hy=8.,sq=.93)+K(5.12,lean=-.40,bend=-14.,aR=-1.3,eR=-.3,aL=-1.1,hy=4.,sq=1.10,ba=0.,mo=.4)+zuo(5.62)+K(5.62,aR=-.4)+tai(5.8)+lian(5.8,'pa')+K(6.3,mo=.12,es=1.36)+K(8.7,hy=0.,lean=.05,sq=1.,aR=-.35,aL=-.2,eR=-.4,eL=-.3,mo=.1,es=1.15,bend=0.)+K(10.2,lean=.16,bend=9.,pitch=-.6,ly=0.,eo=0.,es=1.,mo=0.,sm=-.8,br=.8,tilt=.08)+K(11.2,aL=-1.05,eL=-.15)
YZ=Yan('hlz',S0[10],14.2,[(0,-3.4,6.4),(2.24,-1.55,6.3),(3.6,-1.55,6.3),(4.3,-.52,6.35),(5.1,-.52,6.35),(5.62,-1.35,6.3),(8.9,-1.35,6.3),(10.1,-.05,6.45),(14.3,-.05,6.45)],KZ,size=.93,face=[(0,1)],hold=[(0,hg,None),(5.32,hong_(doupn),None),(8.75,hg,None)],up=[(0,0),(5.2,0),(5.42,.14),(5.62,0),(14,0)],dou=[(6.0,8.6,.45),(10.6,14,.35)])
# ================= 10 石屋外：扯下斗篷，是张铁 =================
@tk(10,0,10,.42,'SM',MORN,[(10,0,R_(-.6,1.50,.4,.0,1.22,7.,1280),6.2),(10,.42,R_(-.35,1.35,2.0,.15,1.24,7.,1330),4.7)])
def _(c): zhang(c)
@tk(10,.42,10,1,'SM',MORN,[(10,.42,R_(.15,1.40,3.3,.45,1.50,6.9,1330),3.6),(10,.58,R_(.15,1.40,3.55,.42,1.50,6.9,1330),3.4),(10,.62,R_(-.55,1.05,3.2,-.25,1.25,7.,1230),3.4),(10,.74,R_(-.15,1.25,2.9,.10,1.22,7.,1300),3.7),(10,1,R_(.0,1.50,.6,.25,1.28,7.,1300),6.)],jie=True)
def _(c): zhang(c)
def zhang(c):
    s=c.T-S0[10]; pull=5.2; X,Z,_,w_,_=way(c,(10,0,-3.4,6.4),(10,.16,-1.55,6.3)); 
    if s>3.6: X,Z,_,w_,_=way(c,(10,3.6/14,-1.55,6.3),(10,4.3/14,-.62,6.35))
    if s>6.0: X,Z,_,w_,_=way(c,(10,6.0/14,-.62,6.35),(10,6.5/14,-1.0,6.3))
    if s<pull+.12: c.M('tienu',.85,6.9,size=JU,flip=True,mouth='none',eyes='none',armR=0,armL=0)
    else: c.M('ztie2b',.85,6.9,size=JU,flip=True,snap=1,eyes='half',mouth='flat',blush=0,armR=0,armL=0)
    wv=1.7<s<3.3; rh=U_(s,4.35,.35); aft=s>pull+.12; low=U_(s,10.2,1.0)
    YZ.fang(c); c.F(lambda F,J:[puff(F,J,-1.35,6.2,(s-5.66)/.6,d,6,.8,4+d) for d in (-1,1)])
    if s>8.72: v=min(1,(s-8.72)/.35); t,a,b=c.S['dplou']; c.w.bill(t,-1.25,6.2,a,b,c.cam,y=.45*(1-v*v),fl=0,out=c.out)
    def f(F,J):
        v=(s-pull)/.5
        if 0<v<1: F.rib([J(.75-1.5*u,1.75-.7*u+.35*math.sin(u*3),6.6)[0] for u in np.linspace(max(0,v-.5),min(1,v+.35),14)],J(0,1,6.6)[1]*.55*(1-v*.5),(88,80,74),.9*(1-ez((v-.6)/.4)),False,ta=.3,tb=.3)
    c.F(f)
    if 6.9<s<10.3: # 想起来：扎着橙头带笑的张铁
        a_=B(s,7.0,9.7,.35); im=np.asarray(MEM_()); c.post(lambda V:ov(V,im,96,140,a_))
_M=[]
def MEM_(): # 前面演过的那一下，缩小贴在角上
    if not _M:
        q=cv2.imread('jiyi.png')[270:900,470:1590]; q=cv2.resize(q,(620,349),interpolation=cv2.INTER_AREA); h,w=q.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(w//2,h//2),(w//2-14,h//2-12),0,0,360,255,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),7); g=np.float32(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY))[...,None]; q=q*.55+g*np.array([.40,.44,.48])+6; al=m[...,None]/255.; _M.append(np.dstack([(q*al).clip(0,255),m]).astype(np.uint8))
    return _M[0]
from kit import ov
if __name__=='__main__': chu(sys.argv,SEC)
