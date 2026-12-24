# -*- coding: utf-8 -*-
"""第三段：拉远一屏魂 → 咻唰咻 → 墨大夫的梯子 → 梯子自己走"""
from eh import *
XN,YN,ZN=1.0,2.9,8.6
def quan_(n=(8,12,15),X=1.0,Y=2.0,Z=8.75): # 每个魂围着椅子的位子
    L=[]
    for k,m in enumerate(n):
        R=1.25+.82*k
        for i in range(m): a=math.radians(-14+208*(i+.5*(k%2))/(m-.5)); L.append((Z+.55*k+.10*(i%2),X+R*math.cos(a)*1.10,max(V0+.1,Y+R*math.sin(a)*.92-.75),k*17+i))
    return sorted(L,reverse=True)
QU=quan_()
def wei(c,f=0.,sk=lambda x,y:False): # f 0 围着，1 飞没了。飞的时候拖一道光
    for z,x,y,i in QU:
        if sk(x,y): continue
        g=cl(f*1.25-.25*((i*37)%10)/10); s=1 if x>XN else -1; X=x+s*g*g*(5+(i%5)); Yy=y+2.6*g*g+.05*math.sin(c.T*2+i)
        if g<.97: H1(c,ALL[(i*7+i//17*2)%len(ALL)],('kan','tan','kan','wen')[i%4],X,Yy,z-2.4*g,.98,flip=x>XN,op=.95*(1-g*.4),rot=(.20 if x<XN else -.20)*min(1,abs(x-XN)/2)*(1-g)-s*.7*g,h=460,warm=1.)
        if .02<g<1: c.F(lambda F,J,x=x,y=y,s=s,z=z,g=g:F.rib([J(x+s*v*v*(5+(i%5)),y+.9+2.6*v*v,z-2.4*v)[0] for v in np.linspace(max(0,g-.45),g,14)],9,(255,240,190),.35,ta=.8,tb=.1))
def xie_(c,u,**o): niw(c,armR=-.95-.16*math.sin(u*34),eR=-1.0+.1*math.sin(u*34),**o); zj(c) # 低头写
def mo_(c,x,y,z=8.0,key='wen',**o): H1(c,'mo',key,x,y,z,.98,flip=True,op=.97,h=620,warm=1.,**o)
# 0 从笔尖拉远，拉出一屏魂
@fei(0,'KSR',KSL,[(0,.86,2.70,6.35,.86,2.33,7.5,1500),(.55,.86,2.72,6.2,.88,2.36,7.5,1500),(2.2,1.22,3.02,2.1,1.36,3.28,8,1275),(3.0,1.25,3.05,1.95,1.40,3.32,8,1270)],6,mo=.4)
def _(c): u=c.at(0); wei(c); xie_(c,u); mo_(c,4.45,2.0+.22*abs(math.sin(u*7)))
# 1 咻 唰 咻，越来越快
XI=[0,.92,1.36,1.80,2.16,2.52,2.76,3.0,3.20,3.40,3.56,3.72,3.88,4.0,4.12,4.24,4.4]
def feihui(c,f): # 魂飞回自己身子里。f 0 刚出发，1 到了
    S=[(x,z+.55,{(1,0):'mo',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)],i+j*6) for j,z in enumerate(ZK[:7]) for i,x in enumerate(XS) if (i,j)!=(4,0)]; P0=np.array([NX+.05,3.55,NZ+.6])
    def pt(x,z,k,u): q=np.array([x,1.45,z]); m=(P0+q)/2+np.array([.25*x,2.1+.16*z+.5*math.sin(k*2.1),0]); return (1-u)**2*P0+2*u*(1-u)*m+u*u*q
    def tr(F,J):
        for x,z,w,k in S:
            a=cl(f*1.3-.3*((k*37)%10)/10); b=max(0,a-.5); 
            if b<.99: P=[J(*pt(x,z,k,v))[0] for v in np.linspace(b,a,24)]; F.rib(P,12 if z<12 else 6,(255,215,110),.20,ta=.7,tb=.04); F.rib(P,3.5,(255,250,225),.5 if z<14 else .25,ta=.7,tb=.03)
            else: F.glow(*J(x,1.35,z)[0],60,(255,225,150),.35)
    c.F(tr)
    for x,z,w,k in sorted(S,key=lambda s:-s[1]):
        a=cl(f*1.3-.3*((k*37)%10)/10)
        if .05<a<.96 and (k%2==0 or z<10): p=pt(x,z,k,a); hun(c,w,p[0],p[1]-.55,p[2],.80,'fei%d'%(k%2),x<P0[0],.92*(1-max(0,a-.8)*4),dict(sR=1.0,eR=.2,sL=-1.0,eL=-.2,lean=.35),h=380,rot=(.55 if x>P0[0] else -.55),eyes='closed' if k%2 else 'wide',mouth='o',warm=1.)
def niB(c,w=0.): c.M('ni',NX,NZ+.02,y=1.77,snap=1,contact=0,chair=True,noleg=1,rear=True,armR=-1.05-.2*w*math.sin(c.T*42),eR=-.55,handR=bi,armL=.45,eL=0,blink=0)
def _cut(k):
    a,b=XI[k],XI[k+1]; d=b-a; D=4.4; g=k%2
    @tk(1,a/D,1 if k<len(XI)-2 else 2,b/D if k<len(XI)-2 else 0,*(('KJB',KJB) if g else ('KSR',KSL)),[(1,0,R_(-.55,4.7,-3.0,.05,1.60,8.5,1060) if g else R_(1.20,3.05,2.35,1.30,3.20,8,1270),9 if g else 7)])
    def _(c):
        u=c.at(1)-a
        if g: feihui(c,cl(u/min(.40,d*.6))); quanchang(c,xie=1. if u>min(.22,d*.35) else 0.); niB(c); u<.3 and None
        else: q=.40 if k==0 else .12; wei(c,cl((u-d+min(.36,d*.55))/min(.36,d*.55)) if u<d else 1); xie_(c,u) if u<d*.7 else (niw(c),zj(c)); mo_(c,4.45,2.0+.2*abs(math.sin(c.T*7)))
        shuai(c,cl(1-u/.12)*(k>0),1 if g else -1)
for _k in range(len(XI)-1): _cut(_k)
# 2 墨大夫挤不进去，在外面蹦
@fei(2,'KSR',KSL,[(0,1.6,2.9,3.2,2.6,2.8,8,1350),(.22,3.55,2.62,3.7,4.15,2.72,8,1420),(1.8,3.6,2.62,3.8,4.18,2.72,8,1440)],5,mo=.6)
def _(c): u=c.at(2); wei(c); xie_(c,u); j=abs(math.sin(u*6.2)); mo_(c,4.45,1.75+.75*j,rot=.04*math.sin(u*12)); c.F(lambda F,J:[F.rib([J(4.2+k*.28,1.72+q,8.0)[0] for q in np.linspace(0,.12+.45*j,8)],6,(255,250,235),.6*j,ta=.5,tb=.3) for k in range(3)])
# 3 唰，抽出一把梯子
@tk(3,0,4,0,'KSR',KSL,[(3,0,R_(3.75,2.60,3.6,4.35,2.70,8,1420),5)])
def _(c):
    u=c.at(3); wei(c); xie_(c,u); e=spr(u-.30,13,8); 
    if u>.30: tizi(c,5.15,8.2,2.25*max(.05,e),a=5.+9*es((u-.6)/.25),rot=-.06*osc_(u-.3,16,5))
    H1(c,'mo','kan',4.42,1.85+.03*math.sin(u*5),8.0,.98,flip=u<.55 and u>.02,op=.97,h=620,warm=1.) if u<.30 else hun(c,'mo',4.42,1.85,8.0,.98,'ju_',False,.97,dict(sR=-2.3,eR=-.3,sL=.4,eL=-.4),h=620,eyes='happy',mouth='grin',warm=1.); jolt(c,T(3)+.34,8)
# 4 趁大家飞回去写，赶紧爬
@fei(4,'KSR',KSL,[(0,3.0,2.35,3.6,3.45,2.45,8.9,1420),(1.35,2.95,3.0,3.5,3.45,3.75,8.9,1420),(1.6,2.95,3.02,3.5,3.45,3.80,8.9,1420)],6,mo=.3)
def _(c):
    u=c.at(4); wei(c,cl(u/.3)); xie_(c,u); st=min(6,u/.21); k=math.floor(st)+es((st%1)/.6); y=V0+.05+1.67*min(1,k/6); s=math.sin(st*math.pi); tizi(c,3.55,8.9,2.35,rot=.015*s)
    hun(c,'mo',3.58+.04*s,y,8.75,1.0,'pa%d'%(int(st)%2),True,.97,dict(sR=-2.2 if int(st)%2 else -1.5,eR=-.3,sL=1.5 if int(st)%2 else 2.2,eL=.3,lean=.02),h=620,rot=.06*s,eyes='open',mouth='teeth',warm=1.)
def bao(c,u,x=3.58,y=V0+1.72,w=0.): tizi(c,3.55,8.9,2.35,rot=.05*w); hun(c,'mo',x+.10*w,y,8.75,1.0,'bao',True,.97,dict(sR=-1.0,eR=-1.35,sL=1.0,eL=1.35,lean=.02),h=620,rot=.08*w,eyes='wide',mouth='teeth',warm=1.)
# 5 刚到顶，咻，全回来了
@tk(5,0,6,0,'KSR',KSL,[(5,0,R_(1.75,3.10,2.0,2.05,2.98,8,1260),7)])
def _(c): u=c.at(5); f=1-es(u/.26); bao(c,u,w=osc_(u-.18,17,4)); wei(c,f); xie_(c,u); shuai(c,cl(1-u/.10),-1); jolt(c,T(5)+.22,12)
# 6 你一回头，全停
@tk(6,0,7,0,'KSR',KSL,[(6,0,R_(1.75,3.10,2.0,2.05,2.98,8,1260),7)])
def _(c):
    u=c.at(6); bao(c,u); k=cl((u-.12)/.30); wei(c,k)
    if .1<u<.75:
        def sao(F,J):
            r=RS(2); a_=cl(1-(u-.42)/.33)
            for i in range(26): a=r.uniform(.05,3.10); R0=r.uniform(1.4,2.2)+5*max(0,u-.40); L=r.uniform(2.6,5.); b=[J(1.0+(R0+L*v)*math.cos(a+.25*v),2.3+(R0+L*v)*math.sin(a+.25*v)*.75,9.2)[0] for v in np.linspace(0,1,24)]; F.rib(b,r.uniform(8,18),(255,232,150),.22*a_,ta=.05,tb=.6); F.rib(b,3.5,(255,255,245),.5*a_,ta=.05,tb=.6)
        c.F(sao)
    on=.75<u<1.75; t=es(u/.16); niw(c,eyes='wide' if u>.1 else 'open',mouth='talk' if on else 'o' if u>.2 else 'smile',open=say(c)*.7,look=(7*t,-1),lean=.10*t,armR=-.6,eR=-.9,handR=None if u>.1 else bi,armL=1.15,eL=.5); zj(c); zm(c,1+.05*es((u-1.0)/1.2),1050,470)
# 7 你转回去接着写
@tk(7,0,8,0,'KSR',KSL,[(7,0,R_(1.0,2.76,5.3,1.04,2.72,8,1480),6)])
def _(c): u=c.at(7); xie_(c,u if u<.62 else 0,eyes=ey(u,'open',.15) if u<.66 else 'half',mouth='flat',look=(-2,3) if u<.66 else (6*es((u-.66)/.12),0))
# 8 机位不动，梯子一步一步走出去
@tk(8,0,8,1,'KSR',KSL,[(8,0,R_(2.0,2.65,1.9,2.55,2.55,9,1330),7)])
def _(c):
    u=c.at(8); n=.30; st=max(0,u-.12)/n; i=int(st); f=st-i; X=2.7+.92*(i+es(f/.7)); h=.10*math.sin(math.pi*cl(f/.7)); a=9+17*abs(math.cos(math.pi*(i+es(f/.7))/1.)) if 0 else (26 if i%2==0 else 9)+(-17 if i%2==0 else 17)*es(f/.7)
    if X<9.2: tizi(c,X,8.5,2.25,a=round(a/2)*2.,rot=-.10*math.sin(math.pi*cl(f/.7)),y=V0+h); [chen(c,X-.8-.5*k,V0-.05,8.3,.5*(1-f)*(1-.3*k)+.02,k) for k in range(2)]
    c.M('xiang',5.35,9.3,y=1.5,snap=1,contact=0,eyes=ey(u,'half',1.9),mouth='none',look=(max(-5,min(5,(X-5.35)*3)),1),lean=.10,armR=-.55+.12*math.sin(u*2.6)*(X>7.5 or u<.3),eR=-.2,handR=zhou_,armL=.15,blink=0)
    tucao(c,'ni',T(8)-1,x=350,y=640,r=262,kind='jing',tilt=4,left=False,calm=True,say=lambda q:.35 if u<.3 else .7)
if __name__=='__main__': run_(sys.modules[__name__])
