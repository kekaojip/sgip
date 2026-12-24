# -*- coding: utf-8 -*-
"""第四段：中场休息。地底炸出来 → 全场跳舞 → 缩回去 → 当没事发生"""
from eh import *
KB2=dict(setsyr.PKN); reg('KB2',lambda:kbz(0),'KB2L',YB,KB2,((.60,.54,.50),(.42,.36,.28),(.40,.28,.26),(0,3.0,HZ-3,(.46,.40,.32),9.)),.40,(.35,.55,-.45))
_zc={}
def zz(c,who,x,y,z,a,s=1.,h=300,hop=0.,sq=0.,eyes='happy',mouth='grin',rot=0.): # 真身转圈跳，看得见脸
    if type(c).__name__=='Dry': return
    n=24; k=int(round(a/(2*math.pi)*n))%n; q=k/n*2*math.pi; co,si=math.cos(q),math.sin(q); rear=co<-.01; st=max(.22,abs(co)); p=max(-40,min(40,math.degrees(math.atan2(si,abs(co)))))*(-1 if rear else 1); rig=dict(sR=-1.57,eR=0,sL=1.57,eL=0,iR=-1.5,iL=1.5,stR=st,stL=st); m='none' if who in('laotou','man') else mouth
    def mk(old=None):
        ks=set(_big); r=np.ascontiguousarray(bodyfig(who,h,rig,sc=max(1.8,h/300*1.15),psi=p,lt=((-.4,.7,.6),(.62,.53,.49),(.44,.40,.42),(.36,.28,.34)),**(dict(rear=True) if rear else dict(eyes=eyes,mouth=m))).clip(0,255).astype(np.uint8)); [_big.pop(q_) for q_ in set(_big)-ks]; return r
    t=tex(('zz',who,k,h,eyes,mouth),mk)
    kk=1.75/h*s*SIZE.get(who,1.); w_,h_=h*460/300*kk,h*430/300*kk; ax=soft.FX/soft.CW; fy=(soft.CH-soft.FY)/soft.CH*h_; c.w.bill(t,x,z,w_*(1+sq),h_*(1-sq),c.cam,y=y+hop-fy,ax=ax,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,fy))
def bi_(c): return c.T/BEAT
def tw(c,who,x,z,sd,y=0.,s=1.,**o): # n 帧转身，每人角度分 24 份
    b=bi_(c); f=(b+(.5 if sd%3==0 else 0))%1; d=1 if sd%2 else -1; a=d*b*math.pi*(.5 if sd%4 else .375)+sd*1.3; zz(c,who,x,y,z,a,s,hop=.30*abs(math.sin(math.pi*f)),sq=.10*math.exp(-f*9)-.03*math.sin(math.pi*f),rot=.10*math.sin(a),**o)
def shenjun(c,**o): # 神君连台子
    ribbon(c,.30,1.92+1.17,HZ+.80,2.7,1.,round(.4+c.T,2),.20,1); ribbon(c,.30,1.92+1.15,HZ+.81,2.3,3.,round(.7+c.T,2),.20,1); pandeng(c,0,1.92,HZ); dja(c,0,1.32,HZ+.72,1.24,**o)
WU=[(-4.9,9.2,'man'),(4.8,9.4,'shusheng'),(-6.4,11.5,'zi'),(6.5,11.6,'wan2'),(-4.6,13.4,'heshang'),(4.6,13.6,'daozhang'),(-7.8,8.2,'jie'),(7.9,8.4,'diao'),(-2.6,15.2,'yatou'),(2.7,15.3,'lv'),(-5.9,15.6,'fen'),(5.9,15.8,'chan'),(0,16.4,'hanq'),(-8.4,14.2,'dizi'),(8.5,14.3,'laotou'),(-3.6,7.4,'yu')]
def wuhui(c,ni=(3.3,7.6),zi=(-2.75,8.0),lao=True,sk=(),deng=.8,big=0): # 全场在跳
    ye2(c); [tw(c,w,x,z,i+1) for i,(x,z,w) in enumerate(WU) if w not in sk]; shenjun(c); b=bi_(c)
    if zi: zpz2(c,*zi)
    if ni: tw(c,'ni',ni[0],ni[1],2,s=1.10,eyes='wide',mouth='o',h=700 if big else 340)
    if lao: c.M('xiang',.15,7.05,eyes=ey(c.T,'half',19.2),mouth='none',look=(4,1),lean=.10+.04*math.sin(c.T*3),armR=-.55+.22*math.sin(c.T*3),eR=-.2,handR=zhou_,armL=.15,snap=1,blink=0)
    dengzhu(c,deng); zm(c,1+.022*math.exp(-(b%1)*5),960,540)
def zpz2(c,x,z,s=1.05): b=bi_(c); f=b%1; a=b*math.pi*.5; h=abs(math.sin(math.pi*f)); quan(c,x,.10,z,(.50+.14*h)*s,a); zhuan(c,'zipi',x,.10,z,a,s,ghost=False,h=560,op=1.,hop=.42*h*s,sq=.10*math.exp(-f*9))
# 0 你站起来，嘴刚张开
@tk(0,0,1,0,'KSR',KSL,[(0,0,R_(1.05,2.95,5.2,1.15,2.92,8,1420),6)])
def _(c): u=c.at(0); e=spr(u-.05,14,9); ni_(c,u,y=1.70+.42*e,eyes='wide',mouth='talk' if u>.42 else 'flat',open=.6,look=(6,0),armL=.5+1.0*e,eL=-.8+.7*e,armR=-.5,lean=.10*e); zj(c)
# 1 地砖裂一道缝，漏出彩光
@tk(1,0,2,0,'KCA',KCAL,[(1,0,R_(.0,1.05,7.4,.0,.0,HZ+.1,2700),4)])
def _(c):
    u=c.at(1); g=cl((u-.08)/.6); r=RS(3); col=[(255,140,220),(120,230,255),(255,210,90)]
    def f(F,J):
        for i in range(9):
            a=i*.698+r.uniform(-.2,.2); L=r.uniform(.7,1.7)*g; P=[]; x,z=0.,HZ
            for v in np.linspace(0,L,12): P.append(J(math.cos(a)*v+.10*math.sin(v*9+i),.03,HZ+math.sin(a)*v*.9+.08*math.cos(v*11+i))[0])
            F.rib(P,60,col[i%3],.40*g,ta=.05,tb=.3); F.rib(P,8,(255,255,250),.9,ta=.05,tb=.3)
        F.glow(*J(0,.05,HZ)[0],900*g,col[int(c.T*12)%3],.10*g)
    c.F(f); s=5*g; c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,np.float32([[1,0,s*math.sin(c.T*97)],[0,1,s*math.cos(c.T*83)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)))
# 2 咚！时间停住，镜头绕半圈
FL=[(-5.3,1.9,11.4,'man',.5),(-4.1,3.3,12.4,'heshang',-.4),(-6.3,3.6,13.,'zi',.7),(-3.2,4.7,13.4,'yatou',-.6),(4.2,3.2,12.4,'daozhang',.4),(5.6,2.0,11.2,'shusheng',-.5),(6.6,3.7,13.,'wan2',-.7),(3.1,4.8,13.4,'lv',.6),(-7.6,2.1,12.,'jie',.3),(7.9,2.3,12.,'diao',-.3),(-1.5,5.4,14.,'fen',.3),(1.6,5.5,14.,'chan',-.35)]
def zha(c,q,e): # q 停住的时间慢慢挪，e 炸开几成
    ye2(c); r=RS(6)
    def guang(F,J):
        for i in range(26): x=r.uniform(1.3,3.4)*(1 if i%2 else -1); L=r.uniform(3,8)*e; F.rib([J(x*(1+.10*u*L),.2+u*L,HZ+1.4)[0] for u in np.linspace(0,1,20)],r.uniform(10,34),((255,190,120),(200,140,255),(140,230,255))[i%3],.085,ta=.05,tb=.7)
        P=[J(4.7*e*math.cos(a),.12,HZ+3.0*e*math.sin(a))[0] for a in np.linspace(0,2*math.pi,60)]; F.rib(P,8,(255,250,225),.35,ta=.01,tb=.01)
    c.F(guang)
    for i,(x,z,w) in enumerate(((-4.6,HZ-.6,3.2),(4.6,HZ-.6,3.2),(-3.0,HZ-2.2,2.8),(3.1,HZ-2.2,2.8),(0,HZ-2.8,2.6),(-6.2,HZ+1.,3.),(6.2,HZ+1.,3.))): chen(c,x*(.6+.4*e),-.05,z,w*.8*e,i)
    for i,(x,y,z,w,rr) in enumerate(FL): c.M(w,x*(.55+.45*e),z,y=y*e+.05*q,rot=rr*(e+.25*q),size=SIZE.get(w,1.),snap=1,contact=0,nosh=1,eyes='wide',mouth='none' if w in('laotou','man') else 'o',armR=-2.3,eR=-.2,armL=2.3,eL=.2,flip=x>0,blink=0)
    ribbon(c,.30,1.92+1.17,HZ+.80,2.7,1.,round(.4+q*.2,2),.20,1); pandeng(c,0,1.92,HZ); c.M('dayan',0,HZ+.72,y=1.32,size=1.24,snap=1,contact=0,nosh=1,eyes='none',mouth='grin',look=(0,3),armR=-2.45,eR=-.25,armL=1.02,eL=-.1,stR=1.32,stL=1.32,tilt=.12,blink=0)
    zhuan(c,'zipi',-2.75,.55*e,8.0,.15,1.05,ghost=False,h=560,op=1.,rot=-.08)
    c.M('ni',3.0,7.3,y=.75*e,rot=-.22-.05*q,size=1.12,snap=1,contact=0,nosh=1,eyes='wide',mouth='yell',open=1.,armR=-1.9,eR=-.1,armL=1.75,eL=.1,flip=True,blink=0)
    c.M('xiang',.15,7.05,eyes='half',mouth='none',look=(4,1),lean=.10,armR=-.55,eR=-.2,handR=zhou_,armL=.15,snap=1,blink=0); dengzhu(c,.8*e)
def lu2(u):
    k=min(1,max(0,(u-.16)/2.3)); k=k*k*(3-2*k); a=math.radians(-26+50*k); R=10.05; o=max(0,1-u/.22)**2; return R_((R-5.2*o)*math.sin(a),3.75-.6*o,HZ-(R-5.2*o)*math.cos(a),0,2.75,HZ-.6,1220-160*(1-abs(2*k-1)))
@fei(2,'KBZ',KBZ,lu2,11,mo=.4)
def _(c): u=c.at(2); zha(c,u,1-.75*math.exp(-u*14)); jolt(c,T(2),34); flash(c,cl(1.15-u/.20))
# 3 出场卡：时间还没恢复
P3=dict(KAP[3],tou='不考不抄　只管打碟',zhi=[('神识','满格'),('肉身','没有'),('职业','中场休息')])
@tk(3,0,4,0,'KBZ',KBZ,[(3,0,lu2(2.6),11)])
def _(c): zha(c,2.6,1.)
card(P3,T(3),2.8)
# 4 贴着打碟台环绕
@fei(4,'KB2',KB2,rao(0,2.45,HZ+.75,(4.9,5.6),-44,40,3.05,3.15,1230,1230,3.4,lambda u:u*u*(3-2*u)*.35+u*.65),5.5,mo=.35)
def _(c): wuhui(c,ni=(3.0,13.0),zi=(-3.2,13.2),lao=False,sk=('yu',)); flash(c,cl(1-c.at(4)/.12))
# 5 你也在转
@tk(5,0,6,0,'KB2',KB2,[(5,0,R_(2.5,1.75,3.9,3.1,1.25,7.6,1500),4)])
def _(c): wuhui(c,zi=None,lao=False,big=1); shuai(c,cl(1-c.at(5)/.10))
# 6 紫衣，转得最起劲
@tk(6,0,7,0,'KB2',KB2,[(6,0,R_(-2.2,1.55,4.1,-2.70,1.25,8.0,1450),4)])
def _(c): wuhui(c,ni=None,lao=False,sk=('yu',)); shuai(c,cl(1-c.at(6)/.10),-1)
# 7 他扫他的
@tk(7,0,8,0,'KB2',KB2,[(7,0,R_(.12,1.75,2.7,.15,1.42,8,1330),4.4)])
def _(c): wuhui(c,ni=(3.0,8.4),zi=(-2.9,8.6),deng=.6)
# 8 倒着吸回去
@fei(8,'KBZ',KBZ,lambda u:lu2(2.5*(1-min(1,u/1.0))**1.5+.0),11,mo=.4)
def _(c): u=c.at(8); v=cl(u/1.0); zha(c,0,1-.8*v**3); jolt(c,T(8)+.98,26); zm(c,1+2.6*max(0,(v-.55)/.45)**3,960,620); flash(c,cl((u-.92)/.14))
# 9 当没事发生，就你两只手还张着
@tk(9,0,9,1,'KJB',KJB,[(9,0,R_(.42,4.02,.62,.42,1.30,8,1010),9)])
def _(c):
    u=c.at(9); quanchang(c,yy=0); k=es((u-1.15)/.35); c.M('ni',0.,8.75,y=.0,eyes=ey(u,'wide',.55,.95),mouth='flat',look=(5*es((u-.6)/.12)-10*es((u-.95)/.12),0),armR=-1.57+1.1*k,eR=0,armL=1.57-1.1*k,eL=0,size=1.1,snap=1,blink=0); flash(c,cl(1-u/.16)); u<.3 and chen(c,0,-.05,9.,2.6*(1-u),1)
if __name__=='__main__': run_(sys.modules[__name__])
