# -*- coding: utf-8 -*-
"""落日峰死斗整场（无旁白）。python3 zd.py one 图 秒 | grid 图 起 止 隔 | seg 起帧 止帧 文件"""
from texiao import *
from dong import *
from hud import *
LEN=[3.,3.4,3.3,2.7,3.5,3.8,2.5,3.9,4.2,2.7,4.8,2.9,2.2,2.45,4.6]; Z=[0.]
for l in LEN: Z.append(round(Z[-1]+l,3))
SEC=Z[-1]; shijian(Z[1:],[]); lib6.TOTAL=999.; hg=hong_(); W=(1.05,0)
def S_(i,L,*cams,**k): return tk(i,0,i,1,'LR',L,[(i,min(1.,t/LEN[i]),cam,f) for t,cam,f in cams],**dict(dict(dof=.45,every=.2),**k))
E3=lambda x:out3(x); cl=lambda x:min(1.,max(0.,x))
def ren(c,Y,dark=True,**o): return Y.fang(c,**dict(dict(fl=33) if dark else {},**o)) or (0.,0.,5.,1)
def zh(c,x,z,k=1.,op=1.,front=.42): # 金光罩：后壁、前壁
    if op<=.02 or k<=.02: return
    c.P('zhao',x,z+.06,k,y=-.04,fl=36,key=.05,op=op,L=(1.05,0)); c.P('zhao',x,z-.10,k*.985,y=-.04,fl=36,key=-.1,op=front*op,L=(1.1,0))
def lt(F,o,n,r0,r1,w,c,a,seed=1,sq=.75):
    if a<=.02: return
    q=np.random.RandomState(seed)
    for i in range(n): t=q.uniform(0,6.28); v=np.array([math.cos(t),math.sin(t)*sq]); a0,a1=r0*q.uniform(.9,1.5),r1*q.uniform(.7,1.2); F.rib([o+v*(a0+(a1-a0)*u) for u in np.linspace(0,1,10)],w*q.uniform(.4,1.5),c,a,False,ta=.7,tb=.1)
def fj(c,P,s,k=.8,tail=.26,op=1.,rot=None,z0=-9): # 飞剑：P(s) 给位置，自己朝着飞的方向，后面拖灰芒
    x,y,z=P(s); a=proj(c.cam,*P(s-.02)); b=proj(c.cam,*P(s+.02)); d=(b[0]-a[0],a[1]-b[1]); r=rot if rot is not None else math.atan2(d[1],d[0])+math.pi if math.hypot(*d)>.5 else 0.
    t,A_,B_=c.S['jian2']; A_*=k; B_*=k; c.w.bill(t,x,z,A_,B_,c.cam,y=y-B_/2,fl=36,key=-.2,rot=r,piv=(0,B_/2),out=c.out,op=op,L=(1.12,0))
    if tail>0:
        def f(F,J):
            C=[J(*P(q))[0] for q in np.linspace(max(z0,s-tail),s-.015,30)]
            if np.linalg.norm(C[0]-C[-1])<14: return
            m=J(x,y,z)[1]*k; [F.rib(C,m*w,c_,a_,False,ta=.95,tb=.05) for w,c_,a_ in ((.34,(158,166,164),.45),(.20,(206,214,212),.72),(.07,(250,253,251),.95))]
        c.F(f)
def pt(*K_): # 路径：[(秒,x,y,z)…] 顺着平滑走
    t=[k[0] for k in K_]; f=PchipInterpolator(t,np.array([k[1:] for k in K_])); return lambda s:tuple(float(v) for v in f(min(t[-1],max(t[0],s))))
def dang(c,x,y,z,s,big=1.): # 铁碰铁：火星加十字光
    if not 0<=s<.45: return
    def f(F,J):
        o,k=J(x,y,z); u=s/.45; q=np.random.RandomState(abs(int(x*50))+7)
        F.glow(*o,k*.55*big,(170,225,255),.8*(1-u))
        for a in (.3,1.87,3.44,5.01): v=np.array([math.cos(a),math.sin(a)]); F.rib([o+v*k*big*(-.02+(.62*(1-u*.4))*w) for w in np.linspace(0,1,8)],k*.07*big*(1-u),(235,250,255),1-u,False,ta=.1,tb=.95)
        for _ in range(22): a=q.uniform(0,6.28); r=k*big*q.uniform(.2,.95)*out3(u); p=o+r*np.array([math.cos(a),math.sin(a)])+np.array([0,k*.5*u*u]); e=p-r*.18*np.array([math.cos(a),math.sin(a)]); F.rib([e,(e+p)/2,p],k*.025*big,(120,205,255),1-u,False,ta=.5,tb=.3)
    c.F(f)
def bo(c,x,z,s,p=(-.80,.86)): # 护罩上荡开的波纹
    if not 0<=s<.55: return
    def f(F,J):
        u=s/.55; o,k=J(x+p[0],p[1],z-.5)
        for j,w in ((0,.05),(.18,.03)):
            v=cl(u-j); R=k*.75*out3(v); C=[o+np.array([R*.45*math.cos(a),R*math.sin(a)]) for a in np.linspace(0,6.283,46)]; v>0 and F.rib(C,k*w*2*(1-v),(170,240,255),.95*(1-v),False,ta=.02,tb=.02)
    c.F(f)
def yan_(c,x,z,s,n=10,r=1.,col=(96,98,112),seed=3,life=1.6): # 一团团往上冒的烟
    if not 0<=s<life: return
    def f(F,J):
        q=np.random.RandomState(seed)
        for i in range(n):
            u=cl((s-q.uniform(0,.35))/(life-.35)); 
            if u<=0 or u>=1: continue
            X=x+q.uniform(-1,1)*r*(.35+.6*u); Y=.15+q.uniform(.1,1.3)*r*out3(u); p,k=J(X,Y,z+q.uniform(-.2,.2)); R=k*r*q.uniform(.16,.30)*(.5+.9*u)
            for g,a in ((1.,.34),(.8,.34),(.55,.34)): F.dot(p[0]-R*.15,p[1]-R*.2,R*g,tuple(v+34*(1-g) for v in col),a*(1-u)**.8,False)
    c.F(f)
slide=lambda V,s,t0,t1:0 if t0<=s<=t1 else 0
def xia(s,a,b): return E3((s-a)/.32)*(1-ez((s-b)/.25)) # 牌子滑进滑出 0~1
def foe(c,s,hp,b2,a=.1,b=99.,o=None,dy=0.):
    e=xia(s,a,b); e>.01 and c.post(lambda V:pai(V,'jin','金光上人','炼气期',round(hp*50)/50,1268+720*(1-e),26+dy,foe=True,b2=('金光罩',round(b2*40)/40,'#fff0a0','#e8a020'),o=o))
def me(c,s,who,name,tag,hp,a=.1,b=99.,b2=None,dead=None,o=None,dy=0.):
    e=xia(s,a,b)
    if e>.01: c.post(lambda V:pai(V,who,name,tag,round(hp*50)/50,34-720*(1-e),876+dy,b2=b2,o=o)); dead is not None and c.post(lambda V:dui(V,[(w,i<dead) for i,w in enumerate(('shu1','shu2','shu3','hlz'))],52-720*(1-e),780))
FL=lambda v:('法力',round(v*40)/40,'#a8e4ff','#2f7fb8')
def diao(s,*H): # 掉血：[(秒,剩多少)]
    v=1.
    for t,n in H: v+=(n-v)*ez((s-t)/.28)
    return v
dou_=lambda s,t,a=12:a*math.exp(-9*(s-t))*math.cos(60*(s-t)) if 0<=s-t<.5 else 0.
def hei(c,a,col=(24,16,14)): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,col),a,0)))
def shan(c,s,d=.16,col=(235,248,255)): hei(c,(1-ez(s/d)) if s>=0 else 0.,col)
def qun(c,t,zy='flat',ym='flat',bao=0.,xiao=0.,**k): # 两边看客，bao 惊得往后仰，xiao 哄笑
    j=lambda i:.05*abs(math.sin(t*7+i*1.3))
    for L,f,m in ((ZUO,False,zy),(YOU,True,ym)):
        for i,(n,x,z,s) in enumerate(L):
            e=dict(flat=dict(eyes='open',mouth='flat'),le=dict(eyes='happy',mouth='grin',y=j(i),armR=-2.1-.4*math.sin(t*9+i),eR=-.4),pa=dict(eyes='wide',mouth='o',lean=-.08,armR=-.6,armL=-.4),ji=dict(eyes='open',mouth='frown',brow=.7))[m]; c.M(n,x,z,size=s,flip=f,blink=i*.4,**dict(dict(armR=-.2-.1*(i%3)),**e))
BC,BT=(-2.65,1.90,.55),(.55,1.00,7.2); PX,PZ1,EX,EZ=-1.80,4.45,.72,5.95
# ================= 0 全景：两边下场 =================
a=0
S0=Yan('shu1',Z[a],LEN[a]+.3,[(0,-4.7,6.9),(.25,-4.7,6.9),(2.2,-1.75,6.5),(9,-1.75,6.5)],lian(0,'hen')+K(2.3,hy=8.,sq=.94,aR=-.9,eR=-1.5,aL=-.8,eL=-1.5)+K(2.5,hy=2.,sq=1.03),size=1.06)
J0=Yan('jin',Z[a],LEN[a]+.3,[(0,4.6,8.3),(2.4,1.55,7.4),(9,1.55,7.4)],lian(0,'leng')+K(0,lean=-.14,aR=.5,aL=.5,eR=-1.2,eL=-1.2,pitch=.35),size=JIN_)
@S_(0,LUO,(0,R_(0,4.4,-6.2,0,2.5,12,1020),14),(3.,R_(0,1.75,-.2,0,1.35,8,1080),7))
def _(c):
    s=c.T-Z[0]; tx(c.S); qun(c,c.T,'ji','le'); ren(c,S0,0); ren(c,J0,0); hei(c,1-ez(s/.25))
# ================= 1 对战站位：金光罩升起来 =================
a=1; T1=1.55
J1=Yan('jin',Z[a],LEN[a]+.3,[(0,EX,EZ),(9,EX,EZ)],lian(0,'leng')+daxiao(.25,3,.26)+K(1.15,aR=-.7,eR=-1.9,aL=-.7,eL=-1.9,eo=0.,mo=0.,lean=.12,hy=9.,pitch=-.3)+K(T1,aR=-2.6,aL=2.5,eR=-.1,eL=.1,hy=-3.,sq=1.10,lean=-.08,eo=1.,ba=1.,mo=.7)+K(2.3,aR=.5,aL=.5,eR=-1.3,eL=-1.3,sq=1.,hy=0.,mo=0.,sm=1.,ba=0.,lean=-.12,pitch=.3),size=JIN_,face=[(0,-1)],hold=[(0,huizi,huizi)])
@S_(1,LUO,(0,R_(*BC,*BT,1240),6.),(LEN[1],R_(-2.60,1.86,.70,.55,1.00,7.2,1290),6.))
def _(c):
    s=c.T-Z[1]; tx(c.S); qun(c,c.T,'ji','le'); k=.10*math.sin(s*5); bei(c,s); ren(c,J1,0); e=(s-T1)/.4; g=0. if e<0 else 1.-math.exp(-4.5*e)*math.cos(8*e); zh(c,EX,EZ,g); jolt(c,Z[1]+T1,6)
    c.F(lambda F,J:(ring(F,J,EX,EZ,(s-T1)/.7,2.2,GOLD),F.glow(*J(EX,.7,EZ)[0],J(0,1,EZ)[1]*1.4,(90,200,255),.8*(1-cl((s-T1)/.5))*(s>T1))))
    foe(c,s,1.,cl((s-T1-.1)/.5),.25); me(c,s,'shu1','大胡子师叔','武林高手',1.,.45,dead=0)
def bei(c,s,who='shu1',x=PX,z=PZ1,sz=1.06,**o): # 背影：肩膀一耸一耸，捏拳
    q=math.sin(s*4.2); c.M(who,x+.02*q,z,**dict(dict(size=sz,rear=True,front=None,faceExtra=hongsheng if who=='hlz' else None,armR=-.45-.10*q,armL=.45+.10*q,eR=-.55,eL=.55,lean=.015*q,tilt=.03*math.sin(s*2.1),hy=1.6*q),**o))
# ================= 2 三拳砸在罩子上 =================
a=2; H2=[.88,1.24,1.98]
def quan(t,R=True,big=1.):
    m=dict(aR=.9,eR=-1.7,aL=-1.0,eL=-1.2) if R else dict(aL=.9,eL=-1.7,aR=-1.0,eR=-1.2); h=dict(aR=-1.62,eR=0.,aL=.8,eL=-1.4) if R else dict(aL=-1.62,eL=0.,aR=.8,eR=-1.4); return K(t-.17*big,lean=-.14*big,hy=7.*big,sq=.94,**m)+K(t-.02,lean=.32+.08*big,hy=2.,sq=1.06,**h)
S2=Yan('shu1',Z[a],LEN[a]+.3,[(0,-3.6,5.1),(.72,-.55,5.1),(1.98,-.42,5.1),(2.40,-1.72,5.0),(9,-1.72,5.0)],lian(0,'xiong')+quan(H2[0])+quan(H2[1],False)+quan(H2[2],True,2.2)+K(H2[2]+.06,eo=0.,mo=.8,sm=-.8,lean=-.42,aR=-2.4,aL=2.,eR=-.4)+K(2.42,hy=12.,lean=.10,sq=.92,aR=-1.0,eR=-1.7,aL=-1.0,eL=-1.7)+lian(2.5,'ku')+sum([K(2.55+i*.15,aR=-1.7,eR=-.9)+K(2.62+i*.15,aR=-1.2,eR=-1.5) for i in range(5)],[]),size=1.06,face=[(0,1)],up=[(0,0),(2.02,0),(2.2,.28),(2.40,0),(9,0)],L=W,dou=[(2.45,4,.7)])
J2=Yan('jin',Z[a],LEN[a]+.3,[(0,.98,5.45),(9,.98,5.45)],lian(0,'leng')+K(0,aR=.5,aL=.5,eR=-1.3,eL=-1.3,lean=-.10)+K(H2[0],sq=.96,tilt=.05)+K(H2[1],tilt=-.05)+K(H2[2],sq=.90,hy=5.)+K(2.2,sq=1.)+daxiao(2.35,4,.24),size=JIN_,face=[(0,-1)],L=W)
@S_(2,ZHAO,(0,R_(-.55,1.10,1.0,-.10,.95,5.,1080),4.2),(.8,R_(-.10,1.0,1.55,.22,.92,5.,1120),3.7),(1.8,R_(-.05,.95,1.85,.25,.92,5.,1140),3.4),(2.4,R_(-.45,1.0,1.35,-.20,.92,5.,1120),3.9),(LEN[2],R_(-.50,1.0,1.5,-.22,.92,5.,1130),3.7))
def _(c):
    s=c.T-Z[2]; tx(c.S); q=sum(.10*math.exp(-9*(s-t))*math.sin(34*(s-t)) for t in H2 if s>t); ren(c,J2); zh(c,1.0,5.45,1.+q); ren(c,S2)
    for i,t in enumerate(H2):
        b=1+.7*(i==2); bo(c,1.0,5.45,s-t); c.F(lambda F,J,t=t,b=b,i=i:(burst(F,J,.26,.92,4.85,(s-t)/.32,-1,.62*b,4+i,GOLD),i==2 and lt(F,J(.26,.92,4.9)[0],40,420,1500,15,(150,220,255),(.8*(1-cl((s-t)/.25)) if s>=t else 0.),3))); jolt(c,Z[2]+t,5+5*(i==2))
    c.F(lambda F,J:[puff(F,J,-1.0-.3*i,5.0,(s-2.2-i*.07)/.6,-1,6,1.,i) for i in range(3)]); me(c,s,'shu1','大胡子师叔','武林高手',diao(s,(H2[2]+.02,.5)),H2[2]-.15,dy=dou_(s,H2[2]),o=dict(eyes='strain',mouth='teeth') if s>H2[2] else None)
# ================= 3 黑匣开，飞剑出来 =================
a=3; T3=.85
J3=Yan('jin',Z[a],LEN[a]+.3,[(0,.10,5.2),(9,.10,5.2)],lian(0,'leng')+K(0,aR=-1.25,eR=-.9,aL=-1.1,eL=-1.1)+K(.35,eo=0.,mo=.3,tilt=.06)+K(.55,tilt=-.06,mo=.1)+K(.72,hy=9.,sq=.93,mo=.3)+lian(T3,'xiong')+K(T3,hy=-3.,sq=1.10,aR=-2.5,eR=-.2,aL=-1.2,pitch=.5,ly=-2.)+K(1.9,aR=-2.7,eR=-1.2,lean=-.16,hy=5.)+K(2.12,aR=-1.62,eR=0.,lean=.28,hy=0.,sq=1.05,pitch=0.,ly=0.,mo=.9),size=JIN_,face=[(0,-1)],hold=[(0,huizi,xiazi)],L=W)
def P3(s):
    u=s-T3; a_=2.2+u*7.2; e=ez(u/.30); g=ez((u-1.12)/.22); x,y,z=.10+.62*math.cos(a_)*e,.60+e*(.72+.12*math.sin(a_*.5)),5.0+.42*math.sin(a_)*e; return x*(1-g)+(-.9-9*max(0,u-1.22))*g,y*(1-g)+.95*g,z*(1-g)+4.7*g
@S_(3,ZHAO,(0,R_(-.12,.72,3.05,.06,.76,5.2,1080),2.1),(.8,R_(-.10,.72,3.15,.06,.80,5.2,1080),2.),(1.3,R_(-.15,.78,2.6,.04,.95,5.2,1060),2.6),(LEN[3],R_(-.25,.80,2.5,-.10,.92,5.2,1060),2.7))
def _(c):
    s=c.T-Z[3]; tx(c.S); ren(c,J3); s>T3 and fj(c,P3,s,.18+.42*ez((s-T3)/.35),.30,z0=T3)
    c.F(lambda F,J:(F.glow(*J(-.12,.62,5.0)[0],J(0,1,5.)[1]*.5,(190,205,200),.42*(1-cl((s-T3)/.5))*(s>T3-.12)),burst(F,J,-.12,.66,4.9,(s-T3)/.35,-1,.5,6),s>1.98 and lt(F,J(-.5,.95,5.)[0],34,520,1500,13,(225,232,228),.7*(1-cl((s-2.3)/.4)),4))); jolt(c,Z[3]+T3,5); jolt(c,Z[3]+2.0,4)
# ================= 4 一剑一个 =================
a=4; H4=[.62,2.20]
S4=Yan('shu1',Z[a],LEN[a]+.3,[(0,-.75,5.1),(H4[0],-.80,5.1),(1.12,-3.2,5.3),(9,-3.2,5.3)],lian(0,'hen')+K(0,aR=-1.,eR=-1.5,aL=-1.,eL=-1.5)+K(.30,es=1.34,br=.9,mo=.3,hy=8.,sq=.94,ba=0.)+K(H4[0],hy=0.,eo=0.,mo=.9,sm=-.6,lean=-.5,bend=-16.,aR=-2.4,aL=2.4,sq=1.08)+K(1.15,sq=.86,lean=0.,bend=0.)+K(1.3,sq=1.),size=1.06,face=[(0,1)],up=[(0,0),(H4[0],0),(.87,.75),(1.12,.36),(1.25,.50),(1.38,.36),(9,.36)],rot=[(0,0),(H4[0],0),(1.12,1.45),(9,1.50)],L=W)
R4_=Yan('shu2',Z[a],LEN[a]+.3,[(0,-4.6,5.6),(.95,-4.2,5.6),(1.62,-.95,5.5),(H4[1],-.75,5.5),(2.72,1.05,5.8),(9,1.05,5.8)],lian(0,'xiong')+K(1.62,hy=9.,lean=.16,aR=-1.7,eR=-.3,aL=.7,eL=-1.4)+K(1.95,psi=-10.,pitch=.7,ly=-2.,es=1.3,ba=0.,br=.9,mo=.2)+K(H4[1],eo=0.,mo=.9,sm=-.6,lean=.45,bend=14.,aR=-2.4,aL=2.2,sq=1.08)+K(2.75,sq=.86,lean=0.,bend=0.)+K(2.9,sq=1.),size=1.,face=[(0,1)],up=[(0,0),(H4[1],0),(2.46,.75),(2.72,.36),(2.84,.48),(2.96,.36),(9,.36)],rot=[(0,0),(H4[1],0),(2.72,-1.45),(9,-1.5)],L=W)
P4=pt((0,3.6,1.35,4.4),(.36,1.4,1.12,4.7),(H4[0],-.55,.95,4.9),(.86,-2.2,1.2,4.9),(1.15,-3.0,2.3,5.2),(1.5,-1.6,2.75,5.6),(1.82,-3.2,1.9,5.4),(1.98,-2.6,1.2,5.2),(H4[1],-.80,1.0,5.2),(2.45,1.2,1.25,5.2),(2.8,2.6,2.0,5.4),(3.2,2.2,2.5,5.6),(3.8,1.6,2.45,5.6))
@S_(4,ZHAO,(0,R_(-.50,1.15,.70,-.55,1.02,5.2,1000),4.4),(1.0,R_(-.80,1.15,.55,-.95,1.05,5.2,1000),4.6),(1.7,R_(-.55,1.2,.45,-.55,1.20,5.2,1000),4.8),(LEN[4],R_(-.35,1.2,.40,-.25,1.15,5.2,1000),4.9),every=.16)
def _(c):
    s=c.T-Z[4]; tx(c.S); ren(c,S4); ren(c,R4_); fj(c,P4,s,.72,.24,z0=0)
    for t,x,d in ((H4[0],-.72,-1),(H4[1],-.72,1)): c.F(lambda F,J,t=t,x=x,d=d:(burst(F,J,x,.95,4.8,(s-t)/.36,d,1.0,5,GOLD),lt(F,J(x,.95,5.)[0],34,480,1500,14,(228,236,232),.8*(1-cl((s-t)/.22)) if s>=t else 0.,int(t*9)))); jolt(c,Z[4]+t,8)
    c.F(lambda F,J:[puff(F,J,x,5.2,(s-t)/.7,d,7,1.1,i) for i,(x,t,d) in enumerate(((-3.1,1.12,-1),(-3.1,1.12,1),(1.05,2.72,-1),(1.05,2.72,1)))]); jolt(c,Z[4]+1.12,3); jolt(c,Z[4]+2.72,3)
    me(c,s,'shu1','大胡子师叔','武林高手',.5*(1-ez((s-H4[0])/.25)),H4[0]-.35,1.42,dead=int(s>.95),dy=dou_(s,H4[0]),o=dict(eyes='strain',mouth='o') if s>H4[0] else None); s>1.68 and me(c,s,'shu2','儒衫师叔','武林高手',diao(s,(H4[1],0.)),1.70,dead=1+int(s>2.5),dy=dou_(s,H4[1]),o=dict(eyes='strain',mouth='o') if s>H4[1] else None)
# ================= 5 灰衣师叔硬挡，剑断 =================
a=5; H5=[.85,1.42,2.10]
def dg(t): return K(t-.16,aR=-2.6,eR=-.6,lean=-.12,hy=5.)+K(t,aR=-1.35,eR=-.05,lean=.22,sq=1.04,hy=2.)
S5=Yan('shu3',Z[a],LEN[a]+.3,[(0,-3.0,5.2),(.50,-.85,5.2),(H5[0],-.80,5.2),(1.0,-1.02,5.2),(H5[1],-.92,5.2),(1.58,-1.18,5.2),(H5[2],-1.05,5.2),(2.45,-1.75,5.1),(9,-1.75,5.1)],lian(0,'xiong')+K(0,aR=-2.7,eR=-.3,aL=1.4,lean=.10)+K(.5,sq=.88,hy=10.)+K(.62,sq=1.)+dg(H5[0])+dg(H5[1])+dg(H5[2])+K(H5[2]+.05,eo=0.,mo=.8,sm=-.8,lean=-.45,aR=-2.2,aL=2.,sq=1.06)+zuo(2.45)+lian(2.7,'pa')+K(2.85,pitch=.8,ly=-3.,aL=-1.9,eL=-.6,aR=.9,psi=24.),size=1.,face=[(0,1)],up=[(0,1.15),(.25,.85),(.50,0),(2.15,0),(2.32,.30),(2.47,0),(9,0)],hold=[(0,blade(1.,-88),None),(H5[2],blade(.40,-88),None)],L=W,dou=[(2.6,4,.8)])
P5=pt((0,3.2,1.9,5.),(.5,1.9,1.6,4.9),(H5[0],-.02,1.12,4.8),(1.05,.95,1.75,4.9),(1.2,1.1,1.2,5.),(H5[1],-.12,.95,4.8),(1.62,.9,.7,4.9),(1.85,1.5,1.5,5.),(H5[2],-.25,1.10,4.8),(2.35,.8,1.9,5.),(2.75,.1,2.55,5.),(3.35,-.25,2.62,5.),(3.8,-.95,1.55,5.))
def dj(c,s): # 断掉的半截剑打着转飞出去
    u=s-H5[2]
    if 0<u<1.6: t,A_,B_=c.S['jian2']; x=-.35-1.4*u; y=max(.06,1.1+2.6*u-4.2*u*u); w=s*16 if y>.07 else 3.0; k=.34; c.w.bill(t,x,5.0,A_*k,B_*k,c.cam,y=y-B_*k/2,fl=36,key=-.15,rot=w,piv=(0,B_*k/2),out=c.out,L=(1.05,0))
@S_(5,ZHAO,(0,R_(-.25,1.2,.9,-.35,1.12,5.2,1040),4.3),(.8,R_(-.25,1.05,1.7,-.30,1.02,5.2,1060),3.5),(2.1,R_(-.30,1.0,2.0,-.40,1.0,5.2,1070),3.2),(2.7,R_(-.35,1.15,1.1,-.55,1.22,5.2,1060),4.),(LEN[5],R_(-.45,1.15,1.2,-.70,1.20,5.2,1060),3.9),every=.16)
def _(c):
    s=c.T-Z[5]; tx(c.S); ren(c,S5); fj(c,P5,s,.72,.22,z0=0,rot=None if not 2.72<s<3.42 else .95+.05*math.sin(s*30)); dj(c,s)
    for i,t in enumerate(H5): dang(c,-.42,1.08,4.7,s-t,1.+.6*(i==2)); jolt(c,Z[5]+t,5+4*(i==2)); i==2 and c.F(lambda F,J,t=t:lt(F,J(-.42,1.08,4.8)[0],34,460,1500,14,(200,230,250),.8*(1-cl((s-t)/.25)) if s>=t else 0.,8))
    c.F(lambda F,J:[puff(F,J,-1.75,5.0,(s-2.47)/.7,d,7,1.,3+d) for d in (-1,1)]); me(c,s,'shu3','灰衣师叔','武林高手',diao(s,(H5[0],.75),(H5[1],.5),(H5[2],.1)),.3,dead=2,dy=dou_(s,H5[2]),o=dict(eyes='strain',mouth='teeth') if s>H5[2] else None)
# ================= 6 韩立伸手，剑停在半空 =================
a=6; T6=1.02
S6=Yan('shu3',Z[a],LEN[a]+.3,[(0,1.15,5.9),(9,1.15,5.9)],lian(0,'pa')+K(0,hy=26.,lean=-.30,aR=.9,aL=-1.9,eL=-.7,pitch=.6)+K(.8,eo=0.,br=.9)+K(1.5,eo=1.,es=1.4,aL=-1.2,pitch=.5,psi=-20.),size=1.,face=[(0,-1)],L=W,dou=[(0,1.2,.8)])
A6=Yan('hlz',Z[a],LEN[a]+.3,[(0,-2.7,4.9),(.72,-1.10,4.85),(9,-1.10,4.85)],lian(0,'leng')+K(.78,hy=6.,lean=-.10,aR=.4,eR=-1.4)+K(T6,aR=-1.80,eR=-.02,lean=.14,hy=2.,sq=1.05,ba=1.,br=-.2,psi=22.)+K(1.35,sq=1.,lean=.06),size=.93,face=[(0,1)],hold=[(0,hg,None)],L=W)
def P6(s): u=1.-math.exp(-7*max(0,s-T6)); y=3.0-.86*ez(s/T6)-.10*u; return (.70+.50*ez(s/T6)*1.0+.012*math.sin(s*60)*(s>T6),y+.010*math.sin(s*71)*(s>T6),5.3)
@S_(6,ZHAO,(0,R_(-.20,1.15,1.0,-.02,1.28,5.2,1080),4.1),(LEN[6],R_(-.12,1.12,1.35,.04,1.24,5.2,1100),3.7))
def _(c):
    s=c.T-Z[6]; tx(c.S); ren(c,S6); p=ren(c,A6); fj(c,P6,s,.72,.22 if s<T6+.1 else 0.,rot=1.50+.04*math.sin(s*50)*(s>T6),z0=0); hx,hy=shou(A6,c.T,p[0],0.); e=cl((s-T6)/.18); k=.62*(1.-math.exp(-5*max(0,s-T6)/.35)*math.cos(9*max(0,s-T6)/.35))
    if s>T6: c.P('zhen',hx+.14,4.75,k,y=hy-k/2,piv=(0,k/2),fl=36,key=-.1,L=(1.2,0),rot=s*.9); qi_xian(c,s,(hx+.2,hy,4.7),(1.06,2.0,5.2),e)
    c.F(lambda F,J:(ring(F,J,1.1,5.4,(s-T6)/.6,1.6),burst(F,J,1.15,2.0,5.2,(s-T6)/.4,1,.7,3),F.glow(*J(1.15,2.0,5.2)[0],300,(190,210,90),.45*e))); jolt(c,Z[6]+T6,6)
def qi_xian(c,s,A_,B_,k,col=((150,190,60),(235,255,215)),n=5,sp=.10,ph=0.): # 一束灵气牵着，自己会扭
    if k<=.02: return
    A_,B_=np.array(A_),np.array(B_)
    def f(F,J):
        for i in range(n): h=sp*(i-(n-1)/2); C=[J(*(A_+(B_-A_)*u*k+np.array([0,h*math.sin(u*3.14)+.035*math.sin(u*10+i*2-s*13),0])))[0] for u in np.linspace(0,1,28)]; F.rib(C,19,col[0],.7,False,ta=.3,tb=.3); F.rib(C,7,col[1],.95,False,ta=.3,tb=.3)
    c.F(f)
# ================= 7 选招 =================
a=7
J7=Yan('jin',Z[a],LEN[a]+.3,[(0,EX,EZ),(9,EX,EZ)],lian(0,'xiong')+K(0,aR=-2.4,eR=-.2,lean=.06)+sum([K(.4+i*.30,hy=8.,sq=.93,aR=-2.7,tilt=.08)+K(.55+i*.30,hy=-2.,sq=1.06,aR=-1.7,tilt=-.08) for i in range(4)],[])+K(1.8,aR=-1.9,aL=-1.8,lean=-.22,eo=0.,mo=.4,sm=-.7,hy=6.)+K(2.9,eo=1.,es=1.3,br=.8,ba=0.,mo=.3,psi=26.),size=JIN_,face=[(0,-1)],hold=[(0,huizi,huizi)],dou=[(1.8,3.0,.8)])
ZJ=[('火','火弹术','打不穿金罩',False),('物','驱物术','能抢飞剑',True),('风','御风诀','身法变快',True),('眼','天眼术','看他修为',True)]
@S_(7,LUO,(0,R_(*BC,*BT,1240),6.),(LEN[7],R_(-2.55,1.82,.85,.50,1.00,7.2,1300),6.))
def _(c):
    s=c.T-Z[7]; tx(c.S); qun(c,c.T,'pa','flat'); bei(c,s,'hlz',sz=.93); ren(c,J7,0); zh(c,EX,EZ); x=-.05+.02*math.sin(s*40); fj(c,lambda q:(x,1.72+.05*math.sin(s*3),5.6),s,.66,0.,rot=.35+.05*math.sin(s*33))
    foe(c,s,1.,1.,.1,3.45); me(c,s,'hlz','韩立','炼气期',1.,.1,3.45,b2=FL(1.)); e=xia(s,.45,3.35); sel=0 if s<1.85 else 1; dx=dou_(s,1.15,18) if s<1.8 else 0.; bl=s>2.75 and int((s-2.75)*12)%2==0 and s<3.2
    if e>.01: c.post(lambda V:jian4(V,ZJ,-1 if bl else sel,1262+680*(1-e)+dx,590))
# ================= 8 驱物术：拔河 =================
a=8; T8=3.15
A8=Yan('hlz',Z[a],LEN[a]+.3,[(0,-1.42,4.3),(1.,-1.42,4.3),(T8,-1.52,4.3),(9,-1.52,4.3)],lian(0,'hen')+K(0,hy=4.,lean=.05,aR=-1.7,eR=-.02,aL=.8,eL=-1.4,psi=24.)+K(.5,hy=9.,lean=-.18,bend=-8.)+K(1.35,lean=.10,bend=4.,mo=.2,sm=-.7)+K(1.95,hy=11.,lean=-.26,bend=-11.,eo=0.,mo=.35)+K(T8-.15,lean=-.08,hy=7.,eo=1.)+K(T8,hy=13.,lean=-.42,bend=-14.,aR=-2.1,eR=-.7,sq=1.05,mo=.6)+K(3.6,hy=0.,lean=0.,bend=0.,aR=-1.7,eR=-.3,mo=0.,sq=1.),size=.93,face=[(0,1)],hold=[(0,hg,None)],L=W,dou=[(.6,T8,.5)])
J8=Yan('jin',Z[a],LEN[a]+.3,[(0,1.80,4.95),(1.35,1.80,4.95),(1.95,1.62,4.95),(T8-.1,1.45,4.95),(T8+.35,2.05,4.95),(9,2.05,4.95)],lian(0,'yao')+K(0,hy=10.,lean=-.36,bend=-9.,aR=-1.75,eR=-.02,aL=-1.55,eL=-.05,mo=.45,mw=1.3)+K(1.35,lean=-.48,hy=13.)+K(1.95,lean=.05,hy=6.,es=1.3,eo=1.,br=.8,ba=0.)+K(2.5,lean=-.30,eo=0.,ba=.9)+zuo(T8+.30)+lian(T8+.4,'pa')+K(T8+.45,mo=.9),size=JIN_,face=[(0,-1)],hold=[(0,huizi,huizi)],L=W,dou=[(0,T8,.9)],up=[(0,0),(T8,0),(T8+.16,.25),(T8+.32,0),(9,0)])
def X8(s): return .34+.16*ez((s-.7)/.6)-.34*ez((s-1.6)/.5)+.10*ez((s-2.3)/.4)-.5*ez((s-T8)/.22)
@S_(8,ZHAO,(0,R_(.02,1.0,.95,.14,1.02,5.,1240),3.7),(1.9,R_(.02,.98,1.25,.10,1.00,5.,1240),3.4),(T8,R_(.02,.98,1.4,.06,1.00,5.,1240),3.2),(LEN[8],R_(.0,1.0,.95,.10,1.0,5.,1240),3.7))
def _(c):
    s=c.T-Z[8]; tx(c.S); p=ren(c,A8); q=ren(c,J8); zh(c,1.85,5.0,1.,1.,0.); hx,hy=shou(A8,c.T,p[0],0.); jx,jy=shou(J8,c.T,q[0],q[1]); X=X8(s)+.012*math.sin(s*47); Y=1.13+.02*math.sin(s*39); r=-.06-.10*math.sin(s*2.2)
    c.P('zhen',hx+.12,4.2,.80,y=hy-.40,piv=(0,.40),fl=36,key=-.1,L=(1.2,0),rot=s*1.1,op=1-cl((s-T8-.6)/.3))
    def D(k,s_,key,L=(1.3,0),op=1.,fx=False): t=c.S[k]; c.w.bill(t[0],X,4.35,t[1]*s_,t[2]*s_,c.cam,y=Y-t[2]*s_/2,fl=36,key=key,rot=r,piv=(0,t[2]*s_/2),out=c.out,L=L,op=op)
    w=1+.06*math.sin(s*15); D('rao0',w,-.12); D('jian2',1.,-.16,(1.18,0)); D('rao1',w,-.20)
    v=1.3 if s<T8 else 0.; qi_xian(c,s,(hx+.20,hy,4.25),(X-.60,Y+.08,4.25),1.); s<T8 and qi_xian(c,s,(jx-.08,jy,4.7),(X+.68,Y-.06,4.35),1.,((40,150,235),(190,240,255)),4,.10)
    c.F(lambda F,J:(F.glow(*J(X,Y,4.35)[0],420,(170,190,70),.34+.08*math.sin(s*20)),burst(F,J,.95,1.0,4.4,(s-T8)/.4,1,1.0,3,GOLD),lt(F,J(.6,1.05,4.5)[0],36,480,1500,14,(200,240,225),.8*(1-cl((s-T8)/.28)) if s>=T8 else 0.,6),puff(F,J,2.05,4.9,(s-T8-.32)/.6,1,7,.9,4))); jolt(c,Z[8]+T8,8)
    foe(c,s,1.,1.,99.)
# ================= 9 剑到手里，原来是张符 =================
a=9; T9=1.12
A9=Yan('hlz',Z[a],LEN[a]+.3,[(0,-.10,5.),(9,-.10,5.)],lian(0,'leng')+K(0,aR=-2.0,eR=-.3,psi=30.,pitch=.3)+K(.4,psi=-10.,pitch=.5)+K(.75,psi=28.)+K(T9-.1,aR=-2.4,eR=-.2,hy=-2.,sq=1.05)+K(T9+.05,aR=-1.7,eR=-1.0,hy=6.,sq=.92,es=1.25,br=.6)+K(1.4,sq=1.,hy=0.,pitch=-.35,ly=1.5,psi=26.,aR=-1.35,eR=-1.05,es=1.,br=.3)+K(1.8,tilt=.12)+lian(2.05,'xiao')+K(2.05,tilt=-.04,pitch=0.,ly=0.,sm=1.,eo=.8),size=.93,face=[(0,1)],hold=[(0,hg,None),(T9,hong_(fuz),None)],L=W)
def P9(s): a_=.4+s*7.6; R=1.15*(1-ez((s-.55)/.55)); return (-.10+R*math.cos(a_)+.32*(1-R/1.15),(.70+.16*math.sin(a_*.5))+.35*ez((s-.7)/.4),5.-.55*R*math.sin(a_)-.35)
@S_(9,ZHAO,(0,R_(.18,1.02,2.2,.0,.98,5.,1080),2.8),(LEN[9],R_(.22,1.02,3.0,.05,1.02,5.,1100),2.))
def _(c):
    s=c.T-Z[9]; tx(c.S); p=ren(c,A9); s<T9 and fj(c,P9,s,.62*(1-.55*ez((s-.8)/.3)),.34,z0=-.3); hx,hy=shou(A9,c.T,p[0],0.)
    c.F(lambda F,J:(burst(F,J,hx,hy,4.7,(s-T9)/.4,1,.7,3),F.glow(*J(hx,hy,4.7)[0],260,(190,220,150),.8*(1-cl((s-T9)/.7))*(s>T9)))); jolt(c,Z[9]+T9,4)
# ================= 10 装老实，把符还他；他自己收了罩子 =================
a=10; T10=2.35; hgf=hong_(fuz)
A10=Yan('hlz',Z[a],LEN[a]+.3,[(0,-1.15,6.4),(.55,-.72,6.45),(9,-.72,6.45)],lian(0,'xiao')+K(.55,aR=-1.72,eR=-.10,aL=-1.60,eL=-.12,lean=.24,eo=-1.,tilt=.06)+K(1.4,lean=.12,eo=1.,br=.5)+K(1.65,lean=.28,eo=-1.)+K(3.9,eo=.8,lean=.18,br=0.),size=.93,face=[(0,1)],hold=[(0,hgf,None)])
J10=Yan('jin',Z[a],LEN[a]+.3,[(0,1.42,6.6),(3.2,1.42,6.6),(3.95,.86,6.55),(9,.86,6.55)],lian(0,'pa')+K(0,lean=-.18,aR=-1.0,eR=-1.4,aL=-1.,eL=-1.4)+K(.9,mo=0.,es=1.1,lean=.08,psi=26.)+K(1.35,psi=6.,tilt=.1,eo=.6,br=.2)+lian(1.7,'le')+sum([K(1.7+i*.16,aR=-1.35,aL=-1.05,eR=-1.0,eL=-1.2)+K(1.78+i*.16,aR=-1.05,aL=-1.35) for i in range(4)],[])+K(T10,aR=-2.5,aL=2.4,eR=-.1,eL=.1,hy=-2.,sq=1.07)+K(2.8,aR=-.4,aL=.2,sq=1.,hy=0.)+lian(3.2,'le')+K(3.75,aR=-1.65,eR=-.03,aL=-1.55,eL=-.05,lean=.30,es=1.3,eo=1.,mo=.6),size=JIN_,face=[(0,-1)],hold=[(0,huizi,huizi)])
@S_(10,LUO,(0,R_(-.05,1.15,1.7,.25,.95,7.,1120),4.7),(1.6,R_(.05,1.10,2.1,.30,.92,7.,1130),4.3),(LEN[10],R_(-.05,1.05,2.9,.12,.88,7.,1150),3.5))
def _(c):
    s=c.T-Z[10]; tx(c.S); qun(c,c.T,'ji','flat'); ren(c,A10,0); ren(c,J10,0); u=(s-T10)/.5; zh(c,1.42,6.6,1+.10*ez(u),1-ez(u)); q=np.random.RandomState(5)
    if 0<=s-T10<2.:
        w=s-T10
        for i in range(46): a_=q.uniform(.1,3.04); r_=q.uniform(.75,.95); d=q.uniform(.4,1.3); y=.1+1.25*math.sin(a_)*r_+.25*w-1.0*w*w*q.uniform(.5,1.1); y>.0 and w<1.7 and c.P('jinp',1.42+r_*.8*math.cos(a_)*(1+d*w*.7),6.4+q.uniform(-.4,.2),q.uniform(.4,1.1)*(1-w/2.2),y=y,L=(1.4,0),fl=36,key=-.2,rot=q.uniform(0,6.28)+w*q.uniform(-6,6))
    foe(c,s,1.,1-cl((s-T10-.1)/.45),1.9,4.3,dy=dou_(s,T10,8)); jolt(c,Z[10]+T10,3); c.F(lambda F,J:F.glow(*J(1.42,.7,6.4)[0],J(0,1,6.4)[1]*1.2,(90,210,255),.7*(1-cl(u*1.2))*(u>0)))
# ================= 11 「族长！」他一回头 =================
a=11
A11=Yan('hlz',Z[a],LEN[a]+.3,[(0,-.72,6.45),(9,-.72,6.45)],lian(0,'xiao')+K(0,aR=-1.72,eR=-.10,aL=-1.60,eL=-.12,lean=.20,eo=-1.)+K(.32,hy=13.,sq=.91,eo=1.,es=1.3,mo=.3,br=.9)+K(.48,hy=-3.,sq=1.10,mo=.9,sm=-.4)+K(.66,hy=0.,sq=1.,aR=-2.05,eR=-.02,aL=.4,eL=-.4,mo=.8,es=1.34,lx=2.5,ly=-1.2,psi=26.,lean=-.06)+K(1.75,mo=0.,es=1.,eo=.6,br=-.1)+lian(2.0,'hen')+K(2.0,aR=.75,eR=-1.0,hy=12.,lean=.10,lx=0.,ly=0.,sq=.95,ba=1.1),size=.93,face=[(0,1)],hold=[(0,hgf,None),(1.9,hg,None)],up=[(0,0),(.46,0),(.60,.14),(.76,0),(9,0)])
J11=Yan('jin',Z[a],LEN[a]+.3,[(0,.86,6.55),(9,.86,6.55)],lian(0,'le')+K(0,aR=-1.65,eR=-.03,aL=-1.55,eL=-.05,lean=.26)+K(.62,aR=-.8,aL=-.6,lean=0.,es=1.34,mo=.4,sm=-.5,br=.8,eo=1.)+K(.98,hy=8.,sq=.93)+K(1.18,hy=-2.,sq=1.05)+K(1.35,lean=.16,aR=-1.9,eR=-1.5,aL=.2,hy=-3.,pitch=.3,mo=.2)+K(1.9,psi=2.)+K(2.2,psi=26.,tilt=.12),size=JIN_,face=[(0,-1),(1.05,1)],hold=[(0,huizi,huizi)])
@S_(11,LUO,(0,R_(-.05,1.05,2.9,.12,.88,7.,1150),3.5),(.9,R_(.0,1.0,3.0,.18,.90,7.,1150),3.4),(1.75,R_(-.05,1.0,3.1,.10,.90,7.,1150),3.3),(LEN[11],R_(-.35,1.0,3.9,-.40,.95,7.,1160),2.5))
def _(c):
    s=c.T-Z[11]; tx(c.S); qun(c,c.T,'flat','flat'); ren(c,J11,0); p=ren(c,A11,0); hx,hy=shou(A11,c.T,p[0],0.); k=cl((s-2.15)/.5)
    if k>0: c.P('huo2',hx-.05,6.2,.22*k,y=hy-.12,piv=(0,.12*k),fl=36,key=-.2,L=(1.3,0),rot=1.2+.2*math.sin(s*30)); c.F(lambda F,J:F.glow(*J(hx,hy,6.2)[0],190*k,(50,140,255),.8))
# ================= 12 御风诀冲上去，火弹出手 =================
a=12; T12=1.15
B12=Yan('hlz',Z[a],LEN[a]+.3,[(0,-2.3,5.0),(.62,-2.35,5.0),(.98,-.62,5.0),(9,-.62,5.0)],lian(0,'hen')+K(0,hy=10.,lean=.05,aR=.9,eR=-.7,aL=-.8,eL=-1.2)+K(.45,hy=17.,sq=.90,lean=-.05,aR=1.2)+K(.65,hy=2.,sq=1.06,lean=.48)+lian(.95,'xiong')+K(T12-.12,aR=.9,eR=-.9,lean=-.10,hy=9.)+K(T12,aR=-1.72,eR=-.02,aL=1.7,eL=-.9,lean=.38,bend=9.,hy=7.,sq=1.05,mo=.8),size=.93,face=[(0,1)],hold=[(0,hg,None)],L=W)
@S_(12,ZHAO,(0,R_(-1.75,1.0,2.3,-2.1,.92,5.,1060),2.8),(.55,R_(-1.70,.98,2.5,-2.05,.92,5.,1060),2.6),(1.0,R_(.15,.85,2.2,-.05,.98,5.,1000),2.6),(LEN[12],R_(.30,.80,2.35,.10,.98,5.,1000),2.5),every=.12)
def _(c):
    s=c.T-Z[12]; tx(c.S); p=ren(c,B12); hx,hy=shou(B12,c.T,p[0],0.); q=np.random.RandomState(4)
    if s<T12: k=.20+.28*ez(s/.5); c.P('huo2',hx-.10*(s>.62),4.75,k,y=hy-.56*k,piv=(0,.56*k),fl=36,key=-.3,L=(1.3,0),rot=(1.35 if s<.6 else .1)+.1*math.sin(s*34))
    else: u=s-T12; k=.55+.55*E3(u/.25)+.5*u; c.w.bill(c.S['huo2'][0],hx+.30+.45*E3(u/.2)+(4.6*max(0,u-.45))**1.4,4.35,1.75*k,1.09*k,c.cam,y=hy-.56*k-.14,fl=36,key=-.3,out=c.out,L=(1.3,0),rot=-.05+.03*math.sin(s*40))
    def f(F,J):
        F.glow(*J(hx+.1,hy,4.6)[0],300+260*(s>T12),(50,130,255),.55)
        if .60<s<1.25:
            for i in range(24): y=q.uniform(.1,1.7); l=q.uniform(.8,2.4); C=[J(p[0]-.35-l*w,y+.03*math.sin(w*6+i),5.1)[0] for w in np.linspace(1,0,12)]; F.rib(C,q.uniform(5,16),(240,240,205),.75*(1-cl((s-1.)/.25)),False,ta=.8,tb=.1)
        s>=T12 and lt(F,J(hx+.4,hy,4.6)[0],46,740,1600,15,(95,150,255),.6,3+int(s*8)%3); [puff(F,J,-2.2+.5*i,5.,(s-.66-.07*i)/.5,-1,6,1.,i) for i in range(3)]
    c.F(f); jolt(c,Z[12]+T12,8); jolt(c,Z[12]+.62,3)
# ================= 13 打中 =================
a=13; T13=.62
B13=Yan('jin',Z[a],LEN[a]+.3,[(0,.0,5.6),(T13,.0,5.6),(1.5,.75,5.75),(9,.95,5.8)],lian(0,'leng')+K(0,psi=26.,lean=.10,aR=-1.9,eR=-1.5)+K(.24,hy=12.,sq=.91,es=1.36,mo=.5,br=1.,lean=-.1)+K(.38,hy=-3.,sq=1.09,aR=-1.6,aL=1.4,mo=.9)+K(T13,eo=1.,hy=4.,lean=-.50,bend=-15.,aR=-2.5,eR=-.1,aL=2.4,eL=.2,psi=6.,mo=.95,mw=1.2,sm=-.4,es=1.4,br=1.,sq=1.10),size=JIN_,face=[(0,1),(.26,-1)],hold=[(0,huizi,huizi)],up=[(0,0),(T13,0),(T13+.15,.34),(1.15,.55),(1.55,1.6),(1.9,3.4),(9,3.6)],rot=[(0,0),(1.10,0),(1.9,-5.),(9,-5.)],ti=[(T13,3)],L=W)
@S_(13,ZHAO,(0,R_(-.15,.80,2.7,.0,.72,5.6,1100),2.9),(T13,R_(-.20,.74,2.95,.02,.80,5.6,1120),2.7),(1.2,R_(-.25,.80,2.2,.05,.98,5.6,1100),3.4),(LEN[13],R_(-.25,1.0,.9,.05,1.15,5.6,1080),4.7),every=.16)
def _(c):
    s=c.T-Z[13]; tx(c.S); u=s-T13
    if u>=0: g=2.9*(1-math.exp(-9*u))*(1+.05*math.sin(u*20))+.35*u; o_=1-ez((u-.72)/.30); o_>.02 and c.w.bill(c.S['bao2'][0],.0,6.0,g,g,c.cam,y=1.08-g/2,fl=36,key=.1,out=c.out,L=(1.12,0),op=o_,rot=.10*u,piv=(0,g/2))
    s<1.95 and ren(c,B13)
    if .22<s<T13+.06: v=(s-.22)/(T13-.22); c.w.bill(c.S['huo2'][0],-3.4+3.05*v,5.2,1.1,.69,c.cam,y=.28,fl=36,key=-.3,out=c.out,L=(1.3,0),rot=-.04)
    yan_(c,.05,5.7,u-.30,24,1.7,(104,108,124),3,2.2)
    c.F(lambda F,J:(u>=0 and lt(F,J(-.02,.95,5.9)[0],52,560,1400,16,(110,190,255),.85*(1-cl((u-.35)/.3)),5+int(s*8)%3),ring(F,J,0,5.8,u/.7,3.2,GOLD))); shan(c,u,.14); jolt(c,Z[13]+T13,14,5.); jolt(c,Z[13]+T13+.35,6)
    foe(c,s,1-ez((u-.05)/.45),0.,T13-.35,o=dict(eyes='wide',mouth='o') if u>0 else None,dy=dou_(s,T13,20))
# ================= 14 一堆灰，一块令牌 =================
a=14; T14=2.35
def ling(P,O,ink,G,E): G('translate(1 48) rotate(180)'); P('M-13 -26L0 -34L13 -26L11 16L0 24L-11 16Z','#e9b83e',ink,2); P('M-8 -20h16v32h-16Z','#c98f22','#7a5210',1.4); P('M0 -16v24M-5 -10h10M-5 2h10',None,'#fff1b8',2); E()
def hui_(g): g.shp(cr([[10,118,1],[46,74],[96,44],[150,34],[206,52],[256,84],[292,118,1],[150,128]],5,True),'#6a666c',4,'#2c282c',lambda:[g.fill(El(x,y,a_,a_*.45),k,.7,3) for x,y,a_,k in ((90,86,40,'#8b878c'),(170,66,46,'#97939a'),(230,98,36,'#56525a'),(140,108,60,'#7a767c'))]); g.shp(cr([[186,50],[176,18,1],[196,28],[206,4,1],[218,28],[240,20,1],[226,58]],3,True),'#f0bd3e',3.4,'#33282b'); [g.shp(El(x,y,7,6),'#f6c84a',2.4,'#33282b') for x,y in ((70,96),(120,72),(250,104))]
A14=Yan('hlz',Z[a],LEN[a]+.3,[(0,-3.0,5.8),(.5,-3.0,5.8),(1.75,-.55,5.8),(9,-.55,5.8)],lian(0,'leng')+K(1.85,psi=26.,pitch=-.5,ly=2.)+K(2.05,lean=.52,bend=14.,hy=16.,aR=-1.0,eR=-.05,pitch=-.4)+K(T14+.25,lean=0.,bend=0.,hy=0.,aR=-1.95,eR=-.75,pitch=.15,ly=-1.,sq=1.05)+K(2.9,sq=1.,tilt=.10)+lian(3.2,'xiao')+K(3.2,eo=-1.,tilt=.0),size=.93,face=[(0,1)],hold=[(0,hg,None),(T14,hong_(ling),None)])
@S_(14,LUO,(0,R_(-.6,1.5,.2,.55,1.25,8.,1040),6.),(1.7,R_(-.35,1.25,1.2,.35,1.05,8.,1080),4.8),(2.6,R_(-.20,1.05,2.3,-.10,1.02,8.,1120),3.6),(LEN[14],R_(-.15,1.05,2.7,-.15,1.05,8.,1120),3.2))
def _(c):
    s=c.T-Z[14]; tx(c.S); q=c.S.setdefault('huid',(bake('lr_huid',300,132,hui_,2.4),.78,.34)); c.P('huid',.12,5.6,1.,y=-.02,fl=0,key=-.1); t=c.T
    for i,(n,x,z,sz) in enumerate(ZUO): c.M(n,x,z,size=sz,blink=i*.4,eyes='wide' if s<1.6 else 'happy',mouth='o' if s<1.6 else 'grin',armR=-.3 if s<1.6 else -2.4+.3*math.sin(t*9+i),y=0 if s<1.6 else .06*abs(math.sin(t*8+i)))
    for i,(n,x,z,sz) in enumerate(YOU):
        g=1.0+.10*(i%4); w=max(0,s-g); X=x+3.6*w*w*.5+1.4*w; c.M(n,X,z+.25*w,size=sz,flip=w<=0,blink=i*.4,eyes='wide',mouth='o' if w<=0 else 'teeth',lean=-.10 if w<=0 else .16,armR=-1.2 if w<=0 else -1.6,armL=-1.0 if w<=0 else 1.2,sweat=1,walk=w>0,run=w>0,hx=1.2*math.sin(t*40+i)*(w<=0))
    ren(c,A14,0); yan_(c,.1,5.7,s+.35,9,.8,(120,122,134),7,1.8)
    s>T14+.2 and c.F(lambda F,J:F.glow(*J(-.12,1.32,5.6)[0],150+20*math.sin(s*6),(110,215,255),.5)); hei(c,1-ez(s/.35),(150,150,150)); hei(c,ez((s-LEN[14]+.45)/.42))
if __name__=='__main__': chu(sys.argv,SEC)
