# -*- coding: utf-8 -*-
"""第 1 集前 40 秒：离家、爬炼骨崖、被点名、练功。没有旁白和字幕，靠画面讲。
python3 d1.py one 图.jpg 秒 | grid 图.jpg 起 止 隔 | seg 起帧 止帧 文件"""
from qixuan import *
import ruan
from dong import *
E1,E2,E3,E4,E5=9.,14.,24.,32.,41.; SEC=E5
shijian([E1,E2,E3,E4,E5],[])
hg=hong_(); B=lambda t,a,b,d=.3:U_(t,a,d)*(1-U_(t,b,d)) # a 起 b 收
KM=lian(0,'xiao')+K(0,aR=-.2,aL=-.2)+K(2.95,aR=-1.7,eR=-.1,aL=-1.6,eL=-.15,pitch=-.2)+sum([K(3.1+i*.22,aR=-1.55,aL=-1.75,tilt=.05)+K(3.21+i*.22,aR=-1.8,aL=-1.5,tilt=-.05) for i in range(7)],[])+lian(4.75,'le')+K(4.75,hy=8.,sq=.94,aR=-.4,aL=-.3)+K(4.9,hy=-3.,sq=1.08,aR=-1.8,aL=1.7)+K(5.3,hy=0.,sq=1.,aR=-.3,aL=-.2)+lian(6.0,'pa')+K(6.0,mo=0.,es=1.1)+K(6.7,lean=.2,mo=.5)+K(7.38,lean=.75,bend=12.,hy=22.,aR=-2.3,aL=-2.1,eR=-.1,eL=-.1,eo=0.,sq=.90)+K(7.62,hy=30.,lean=.55,sq=.86)+K(8.05,hy=4.,lean=.10,bend=0.,sq=1.05,eo=1.,mo=.75,sm=-.9,br=.9,es=1.2)+sum([K(8.15+i*.24,aR=-2.2,aL=-.4,sq=1.)+K(8.27+i*.24,aR=-1.7,aL=-.6) for i in range(4)],[])
YM=Yan('hmei',0,9.2,[(0,-1.35,5.3),(2.16,-1.35,5.3),(2.95,-.42,5.25),(6.75,-.42,5.25),(7.42,.05,5.15),(7.7,.30,5.1),(8.1,.30,5.1),(8.5,.45,5.1),(9.3,.50,5.1)],KM,size=MEI,face=[(0,1)],up=[(0,0),(4.82,0),(4.95,.12),(5.1,0),(7.38,0),(7.46,.10),(7.6,0)])
# ================= 1 门口：娘挂皮袋，小妹系红绳，上车 =================
@tk(0,0,0,1,'JA',MORN,[(0,0,R_(.95,1.35,1.9,.62,.95,5.6,1350),3.8),(0,.30,R_(.55,1.25,2.6,.50,.95,5.6,1380),3.),(0,.60,R_(.20,1.22,2.7,.20,.92,5.6,1400),2.9),(0,.76,R_(.9,1.5,1.0,1.2,1.02,5.8,1350),4.7),(0,1,R_(1.5,1.55,.7,1.75,1.05,5.9,1350),5.)])
def _(c):
    t=c.T; bag=t>1.55; tie=t>4.7; go=6.0
    che(c,4.3,6.6,math.pi/2)
    x,z,_,w_,_=way(c,(0,go/E1,.42,5.45),(0,.82,1.6,5.15),(0,.97,2.75,5.5)); lf=t<go
    c.M('hlj',x,z,size=KID,flip=lf,walk=w_,front=lijiaf if bag else baodai,eyes='happy' if 5.0<t<5.8 else 'open',mouth='smile' if t<go else 'frown',brow=0. if t<go else .5,armR=-.25-1.0*B(t,2.6,5.6,.45)-.1*(not lf),eR=-.05 if 2.6<t<5.6 else -.4,armL=-.2-.95*B(t,1.7,2.5),eL=-.4-1.0*B(t,1.7,2.5),handR=hg if tie else None,tilt=.12*B(t,1.7,2.5),look=(-2,6) if 1.6<t<2.5 else (3,3) if t<go else (3,0))
    YM.fang(c)
    c.F(lambda F,J:[puff(F,J,.3,5.05,(t-7.6)/.6,d,6,.7,4+d) for d in (-1,1)])
    if 2.9<t<4.7: # 手里正绕着的红绳
        def f(F,J): p,q=J(.03,.62,5.2); a=t*9; F.rib([p+q*np.array([.12*math.cos(a+u*4)*(1-u*.4),.05*math.sin(a+u*4)+.03*u]) for u in np.linspace(0,1,14)],q*.030,(44,53,216),1,False,ta=.1,tb=.1)
        c.F(f)
    h=B(t,.25,2.0,.4); c.M('hniang',1.22,5.75,flip=True,eyes='open' if t<7.1 else 'closed',mouth='smile' if t<2.2 else 'flat' if t<go else 'frown',brow=.55,armR=-.30-.85*h-1.75*B(t,6.9,9.5,.4),eR=-.15-.4*(1-h)-1.1*B(t,6.9,9.5,.4),armL=-.30-.75*h,eL=-.3-.5*(1-h),lean=.18*h,look=(3,6) if t<go else (-3,3))
    c.M('hdie',-1.35,6.45,eyes='open',mouth='flat',brow=.4,armR=-.3-1.2*U_(t,7.4,.4),eR=-.2,armL=-.8,eL=-1.1,handL=yangan,tilt=.10*max(0,math.sin((t-5.2)*7))*(5.2<t<6.1),look=(4,3))
    s=.5+.5*math.sin(t*7); X,Z,_,m_,_=way(c,(0,.68,2.75,6.75),(0,.82,3.75,6.05)); c.M('sanshu',X,Z,flip=not(6.02<t<7.42),walk=m_,eyes='happy',mouth='smile',armR=-.4-1.4*U_(t,5.2,.35)-.5*s*(5.5<t<8.4),eR=-.6,fR='palm',lean=.05)
    for i,(kk_,x_,z_) in enumerate((('ji1',-2.6,4.9),('ji2',-3.2,5.7))): p=max(0,math.sin(t*4.2+i*2.1)); c.P(kk_,x_+.1*math.sin(t*.8+i),z_,1.,rot=-.75*p**3,flip=i==1)
# ================= 2 车上：看着红绳忍住泪，爹娘变小 =================
ZC=lambda s:4.6+.62*s+.19*s*s
@tk(1,0,1,1,'LU',MORN,[(1,u/5,R_(.10*(1-u/5),1.50+.05*u,ZC(u)-2.55-.42*u-.10*u*u,0,1.30,ZC(u),1350),2.+.4*u) for u in np.linspace(0,5,21)],dof=.7,every=.16)
def _(c):
    s=c.T-E1; z=ZC(s); P=che(c,0,z,0.,roll=z-4.,horse=False); j=.012*math.sin(c.T*11); X,_,Z=P(-.74,.02,0); wp=B(s,2.3,3.2,.2); wv=U_(s,3.7,.35)
    c.M('sanshu',*P(1.55,.03,0)[[0,2]],y=.30+j,sit=True,rear=True,faceExtra=maobei,front=None,armR=-.9,eR=-.7,armL=-.9,eL=-.7,L=(.92,.0))
    c.M('hlj',X,Z,y=.60+j,sit=True,size=KID,eyes='closed' if wp>.5 else 'open',mouth='none',faceExtra=cayan if wp>.5 else yao,handR=hg,armR=-.95-1.45*wp-1.15*wv-.32*math.sin(s*10)*(wv>.9),eR=-1.05-.6*wp+.75*wv,armL=-.62,eL=-.95,tilt=.10*(1-U_(s,1.8,.4))+.05*wp,look=(3,6) if s<1.9 else (0,0),hy=1.2*math.sin(c.T*11))
    c.F(lambda F,J:[puff(F,J,s_*.74,z-.7-1.1*u,u,s_,4,.42,k+(3 if s_>0 else 0)) for s_ in (-1,1) for k in range(3) for u in [((s*1.15+k/3)%1)] if s>.4 and u>.04])
# ================= 3 炼骨崖：一把一把往上爬，日头到顶也没够着 =================
def ri(g): g.fill(El(200,200,196,196,40),g.rg([(0,'#fffdf0',1),(.24,'#fff6cf',1),(.30,'#ffeaa0',.62),(.6,'#ffe9a8',.22),(1,'#fff0c0',0)],200,200,196))
def pa(t,ph,on=1.): # 两手倒着抓绳
    a=math.sin(t*4.2+ph); return dict(armR=-2.05-.42*a*on,eR=-.45+.2*a*on,armL=-1.75+.42*a*on,eL=-.35-.2*a*on,contact=0,ying=0,lean=.06)
@tk(2,0,2,1,'LG',DAY,[(2,0,R_(1.7,18.2,5.2,.1,19.0,12.,1000),6.8),(2,.42,R_(1.6,19.4,7.0,.2,21.3,12.,1000),5.),(2,.72,R_(1.4,20.0,7.4,.25,22.2,12.,1000),4.6),(2,1,R_(.35,21.0,8.6,-.1,21.65,12.,1150),3.2)])
def _(c):
    s=c.T-E2; slip=B(s,5.6,6.6,.18); y=18.2+3.0*min(1,s/5.6)-.55*U_(s,5.6,.22)+.10*U_(s,7.2,1.5); x=.05; z=LGZ(x,y+.5)-.18; tired=s>5.5
    q=pa(s*(1 if not tired else .6),0,1. if s<5.6 else .25); c.M('hlq',x-.36+.05*math.sin(s*20)*slip,z,y=y,size=KID,handR=hg,eyes='wide' if slip>.4 else 'strain' if s<7.6 else 'half',mouth='o' if slip>.4 else 'teeth' if s<7.6 else 'frown',brow=0. if s<7.6 else .7,sweat=int(s>2),stL=.6,look=(2,-7) if s>7.6 else (0,-3),**q)
    zy=17.9+2.3*min(1,s/8.5); q=pa(s,1.7,1. if s<8.5 else .1); c.M('ztie',2.10,LGZ(1.7,zy+.5)-.2,y=zy,size=.80,flip=True,eyes='strain',mouth='teeth',sweat=1,**q)
    gy=y-.95+.35*U_(s,5.75,.3); q=pa(s,2.5,1. if s<5.6 else .1); q['armR']-=.5*slip; c.M('qx0',-2.12,LGZ(-1.7,gy+.5)-.2,y=gy,eyes='wide' if slip>.4 else 'open',mouth='flat',brow=.4,look=(4,-6),**q)
    for i,(n,x_,t0) in enumerate((('tong0',-1.75,2.6),('tong3',.35,3.8),('tong2',1.5,4.9))): # 别人一个个翻上去
        u=U_(s,t0,.6)
        if u>0: c.M(n,x_,LGZ(x_,24)+.75-.5*(1-u),y=YH-1.15*(1-u)+.10*abs(math.sin(s*6+i))*(s>t0+.8),size=.78,flip=x_>0,contact=0,ying=0,eyes='happy',mouth='grin' if i!=1 else 'smile',armR=-2.2-.35*math.sin(s*8+i),eR=-.3)
    v=U_(s,0,8.6); c.w.bill(bake('qx_ri',400,400,ri,1.5),-13+27*v,46.,17,17,c.cam,y=39.+8.5*math.sin(math.pi/2*v),fl=36,out=c.out,L=(1.05,0)) # 太阳在崖后头
    if 5.6<s<6.5: c.F(lambda F,J:[F.dot(*(J(x+.1+dx,y-.05-1.6*(s-5.6-d)**2*2,z-.1)[0]),7-i,(110,128,140),1,False) for i,(dx,d) in enumerate(((-.1,0),(.12,.05),(.02,.12))) if s>5.6+d])
# ================= 4 崖下：别人都被领走，墨大夫咳着走来，一指 =================
@tk(3,0,3,1,'LG',DAY,[(3,0,R_(.5,1.45,.6,.3,1.1,6.4,1300),5.4),(3,.45,R_(-.1,1.45,1.3,.12,1.12,6.2,1330),4.5),(3,.72,R_(.1,1.35,2.1,.55,1.02,6.,1330),3.8),(3,1,R_(.5,1.30,2.6,1.0,.95,6.,1330),3.3)])
def _(c):
    s=c.T-E3
    for i,(n,x0,z0) in enumerate((('tong0',-.4,7.9),('tong2',-1.2,8.2),('tong3',-2.0,8.0))): X,Z,_,w_,_=way(c,(3,0,x0,z0),(3,.62,x0-6.,z0+.2)); c.M(n,X,Z,size=.78,flip=True,walk=w_,eyes='happy',mouth='smile',armR=-.4)
    X,Z,_,w_,_=way(c,(3,0,-2.9,7.8),(3,.62,-8.9,7.8)); c.M('qx1',X,Z,flip=True,walk=w_,eyes='open',mouth='smile')
    sad=s<4.6; jo=U_(s,5.3,.25); c.M('hlq',.95,5.8,size=KID,flip=True,handR=hg,eyes='open' if sad else 'wide' if s<5.8 else 'happy',mouth='frown' if sad else 'o' if s<5.8 else 'smile',brow=.7 if sad else 0.,tilt=-.12*sad,armR=-.3-.6*jo,eR=-.4-.6*jo,armL=-.3,hy=-8*abs(math.sin(s*9))*(6.<s<6.8),look=(-2,7) if s<2.6 else (3,-3))
    c.M('ztie',1.72,6.0,size=.80,flip=True,eyes='open' if sad else 'wide' if s<5.6 else 'happy',mouth='frown' if sad else 'o' if s<5.6 else 'grin',brow=0.,armR=-.3-1.9*B(s,5.9,7.4,.25),eR=-.3,armL=-.3-1.9*B(s,5.9,7.4,.25),eL=-.3,hy=-9*abs(math.sin(s*9+.6))*(5.9<s<7.2),look=(-2,6) if s<2.8 else (3,-3))
    X,Z,_,w_,_=way(c,(3,.02,-3.2,6.3),(3,.40,-1.15,6.0)); co=B(s,3.3,4.4,.15); pt=B(s,4.6,6.3,.22); pt2=U_(s,5.4,.3)
    c.M('mo2',X,Z,size=TALL,walk=w_,eyes='closed' if co>.5 else 'half',mouth='o' if co>.5 else 'flat',armR=-.2-1.9*co-1.28*pt+.14*pt2*pt,eR=-.3-1.5*co+.2*pt,armL=.3-.2*co,eL=-.7,lean=.10+.16*co+.04*math.sin(s*24)*co,hy=3*abs(math.sin(s*12))*co,look=(4,4))
# ================= 5 神手谷：一个冒热气，一个憋红脸 =================
@tk(4,0,4,1,'SG',DAY,[(4,0,R_(.3,1.75,.2,.3,1.15,6.6,1300),6.2),(4,.35,R_(.15,1.40,1.9,.18,1.,6.4,1330),4.2),(4,.62,R_(.15,1.36,2.15,.16,.98,6.4,1330),3.9),(4,.72,R_(.10,1.34,2.7,.10,1.08,7.,1330),3.6),(4,1,R_(.12,1.42,4.3,.15,1.42,8.1,1330),3.9)])
def _(c):
    s=c.T-E4; g_=U_(s,1.4,1.2); br=math.sin(s*2.2); pop=U_(s,4.3,.15)
    c.M('hlq',-.75,6.0,size=KID,sit=True,handR=hg,eyes='closed',mouth='smile' if s>2.6 else 'flat',armR=-.7,eR=-.9,armL=-.7,eL=-.9,hy=1.5*br)
    r=min(1,max(0,(s-1.)/3.2)); c.M('ztie',1.05,6.0,size=.80,sit=True,eyes=('strain' if s>.9 else 'closed') if pop<.5 else 'half',mouth='teeth' if s>.9 and pop<.5 else 'o' if .5<=pop and s<5.2 else 'frown' if pop>.5 else 'flat',red=round(.85*r*(1-.8*pop),1),sweat=int(s>2),armR=-.8+.5*pop,eR=-1.0+.6*pop,armL=-.8+.5*pop,eL=-1.0+.6*pop,hx=1.4*math.sin(s*38)*r*(1-pop),lean=.14*U_(s,5.,.4),tilt=.14*U_(s,5.,.4))
    X,Z,_,w_,_=way(c,(4,.02,1.6,8.4),(4,.30,.18,8.1)); see=s>2.7; c.M('mo2',X,Z,size=TALL,walk=w_,flip=True,eyes='half' if not see else 'wide' if s<5.0 else 'happy' if s<6.7 else 'closed' if s<7.0 else 'angry',mouth='flat' if not see else 'o' if s<3.5 else 'grin' if 5.0<s<6.7 else 'smile',armR=-1.0,eR=-1.3-.25*math.sin(s*5)*(s>5),armL=-1.0,eL=-1.3+.25*math.sin(s*5)*(s>5),lean=.05+.12*U_(s,2.8,.3)-.10*U_(s,6.7,.3),look=(3,8) if s<6.7 else (-3,2)); s>6.6 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-.42*U_(s,6.7,.8),np.full_like(V.out,(40,26,18)),.42*U_(s,6.7,.8),0)))
    def f(F,J):
        k=J(0,1,6)[1]; F.glow(*J(-.75,.62,6.)[0],k*.8,(255,235,170),.42*g_)
        for i,x in enumerate(np.linspace(-.66,.30,8)):
            v=((s*.55+i*.37)%1); y0=.55+.35*math.cos(x*2.2)+.42*v; F.rib([J(-.75+x*(1+.25*u)+.06*math.sin(u*6+i+s*2),y0+u*.52,6.)[0] for u in np.linspace(0,1,16)],k*.034,(255,240,190),.8*g_*math.sin(math.pi*v),ta=.4,tb=.6)
        if .15<s-4.3<1.1: [puff(F,J,1.12,6.0,(s-4.35)/.75,d,4,.5,3+i) for i,d in enumerate((-1,1))]
    c.F(f)
if __name__=='__main__': chu(sys.argv,SEC)
