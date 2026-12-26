# -*- coding: utf-8 -*-
"""重画三张：驱物术、火弹出手、打中。人物全用软动作。python3 zhan2.py one 图.png 0.6|1.6|2.6"""
from texiao import *
from dong import *
from hud import *
N=3; shijian([1.,2.,3.],[]); lib6.TOTAL=99.; hg=hong_()
def kk(i,L,cam,foc,**k): return tk(i,0,i,1,'LR',L,[(i,0,cam,foc)],**dict(dict(dof=.8),**k))
LB=(1.05,0) # 暗场里人的亮度
def ren(c,Y): # 暗场里的人：自己带亮，脸不发蓝；脚下补一块影子
    p=Y.fang(c,fl=33); p and c.F(lambda F,J:F.poly([J(p[0]+.36*Y.size*math.cos(a),.02,p[2]+.05+.16*math.sin(a))[0] for a in np.linspace(0,6.28,26)],(38,24,20),.42 if p[1]<.05 else 0.,False)) if 0 else p
def lt(F,o,n,r0,r1,w,c,a,seed=1,sq=1.): # 从一点往外的速度线，两头尖
    q=np.random.RandomState(seed)
    for i in range(n): t=q.uniform(0,6.28); v=np.array([math.cos(t),math.sin(t)*sq]); a0,a1=r0*q.uniform(.9,1.5),r1*q.uniform(.7,1.2); F.rib([o+v*(a0+(a1-a0)*u) for u in np.linspace(0,1,10)],w*q.uniform(.4,1.5),c,a,False,ta=.7,tb=.1)
A=Yan('hlz',0,1.5,[(0,-1.42,4.3),(3,-1.42,4.3)],lian(0,'hen')+K(0,hy=9.,lean=-.20,bend=-9.,aR=-1.66,eR=-.02,aL=1.0,eL=-1.5,psi=24.,sq=.97,br=-.35,mo=.0,tilt=-.05),size=.93,face=[(0,1)],hold=[(0,hg,None)],L=LB)
AJ=Yan('jin',0,1.5,[(0,1.78,4.9),(3,1.78,4.9)],lian(0,'yao')+K(0,hy=12.,lean=-.42,bend=-10.,aR=-1.75,eR=-.02,aL=-1.55,eL=-.05,mo=.45,sm=-.6,mw=1.3,sq=1.04),size=JIN_*1.0,face=[(0,-1)],hold=[(0,huizi,huizi)],L=LB)
@kk(0,ZHAO,R_(.02,1.0,.70,.16,1.06,5.,1240),4.)
def _(c):
    tx(c.S); ren(c,A); ren(c,AJ); hx,hy=shou(A,c.T,-1.42,0.); X,Y,Z,r=.34,1.13,4.35,-.10
    c.P('zhao',1.80,5.3,1.02,y=-.03,fl=36,key=.05,L=(1.0,0)); c.P('zhen',hx+.12,4.2,.80,y=hy-.40,fl=36,key=-.1,L=(1.25,0),rot=.2); D=lambda k,s,key,L=(1.35,0): (lambda t:c.w.bill(t[0],X,Z,t[1]*s,t[2]*s,c.cam,y=Y-t[2]*s/2,fl=36,key=key,rot=r,piv=(0,t[2]*s/2),out=c.out,L=L))(c.S[k])
    D('rao0',1.0,-.12); D('jian2',1.0,-.16,(1.25,0)); D('rao1',1.0,-.20)
    def f(F,J):
        o,k=J(X,Y,Z); F.glow(*o,430,(170,190,70),.42); F.glow(*J(hx+.2,hy,4.2)[0],240,(190,210,90),.5)
        for i in range(5): h=.10*(i-2); C=[J(hx+.25+(X-.60-hx-.25)*u,hy+(Y+.10-hy)*u+h*math.sin(u*3.14)+.04*math.sin(u*9+i*2),4.25)[0] for u in np.linspace(0,1,26)]; F.rib(C,20,(150,190,60),.7,False,ta=.3,tb=.3); F.rib(C,8,(235,255,215),.95,False,ta=.3,tb=.3)
        for i in range(4): h=.12*(i-1.5); C=[J(1.40-(1.40-X-.66)*u,.80+(Y-.08-.80)*u+h*math.sin(u*3.14),4.75-.4*u)[0] for u in np.linspace(0,1,26)]; F.rib(C,15,(40,150,235),.75,False,ta=.3,tb=.3); F.rib(C,6,(190,240,255),.95,False,ta=.3,tb=.3)
    c.F(f)
B1=Yan('hlz',1,1.5,[(0,-.62,5.0),(3,-.62,5.0)],lian(0,'xiong')+K(0,hy=8.,lean=.36,bend=9.,aR=-1.78,eR=-.02,aL=1.7,eL=-.9,psi=20.,pitch=-.1,mo=.55,mw=1.1,sm=-.2),size=.93,face=[(0,1)],hold=[(0,hg,None)],L=(1.05,0))
@kk(1,ZHAO,R_(.35,.78,2.45,.10,1.02,5.,1000),2.2)
def _(c):
    tx(c.S); ren(c,B1); hx,hy=shou(B1,c.T,-.62,0.)
    def f(F,J):
        lt(F,J(hx+.35,hy,4.6)[0],46,760,1600,15,(95,150,255),.55,3,.75); F.glow(*J(hx+.5,hy,4.5)[0],560,(50,130,255),.45)
    c.F(f); c.w.bill(c.S['huo2'][0],hx+.36,4.30,1.55,.965,c.cam,y=hy-.50,fl=36,key=-.3,out=c.out,L=(1.35,0),rot=-.06)
B2=Yan('jin',2,1.5,[(0,.0,5.6),(3,.0,5.6)],lian(0,'pa')+K(0,hy=4.,lean=-.50,bend=-15.,aR=-2.5,eR=-.1,aL=2.4,eL=.2,psi=6.,mo=.95,mw=1.2,sm=-.4,es=1.4,br=1.,sq=1.08),size=JIN_,face=[(0,-1)],hold=[(0,huizi,huizi)],up=[(0,.34),(3,.34)],ti=[(-1,3)],L=(1.05,0))
@kk(2,ZHAO,R_(-.25,.72,2.95,.02,.86,5.6,1130),2.7)
def _(c):
    tx(c.S); c.w.bill(c.S['bao2'][0],-.02,6.0,2.7,2.7,c.cam,y=-.22,fl=36,key=.1,out=c.out,L=(1.12,0)); ren(c,B2); c.w.bill(c.S['huo2'][0],-.42,5.2,.80,.50,c.cam,y=.36,fl=36,key=-.3,out=c.out,L=(1.35,0),rot=-.04)
    def f(F,J): o=J(-.02,.85,5.9)[0]; lt(F,o,52,560,1350,16,(110,190,255),.75,5,.8)
    c.F(f); c.post(lambda V:pai(V,'jin','金光上人','炼气期',.05,1268,26,foe=True,b2=('金光罩',0.,'#fff0a0','#e8a020'),o=dict(eyes='wide',mouth='o')))
if __name__=='__main__': chu(sys.argv,3.)
