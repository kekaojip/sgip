# -*- coding: utf-8 -*-
"""《小绿瓶》第二版分镜样图：每个包袱都让画面来抖。十三镜各一张"""
import sys
from leng import *
from chuanyue import *
from changjing import DTL,LINL,KGL,along,gh
G_=lambda z:float(gh(0,z)); TIAN=dict(eyes='half',brow=-.7,mouth='flat',armR=-2.85,eR=-.1,armL=.5,eL=.9)
@tk(0,0,1,0,'KONG',KGL,[(0,0,R_(0,1.5,.2,0,1.5,6.4,1300),6)])
def _(c): advert(c)
@tk(1,0,2,0,'KONG',KGL,[(1,0,R_(0,1.5,.2,0,1.5,6.4,1300),6)])
def _(c): wanted(c)
@tk(2,0,3,0,'DT',DTL,[(2,0,R_(-1.1,1.65,3.4,-.95,1.6,8,1500),5)])
def _(c): bigface(c,'dajie2',T(2)-.2) # 从头到尾第一次抬头
@tk(3,0,4,0,'KONG',KGL,[(3,0,R_(0,8.,0,0,10.2,9,900),8)])
def _(c): # 往下掉，连掉都在排队
    r=np.random.RandomState(2)
    def wind(V):
        m=np.zeros((1080,1920),np.uint8); [cv2.line(m,(int(x),int(y)),(int(x+r.uniform(-6,6)),int(y+l)),int(a),int(w),cv2.LINE_AA) for x,y,l,a,w in zip(r.uniform(0,1920,60),r.uniform(-200,1000,60),r.uniform(120,420,60),r.uniform(60,190,60),r.choice([2,3,5],60))]; q=m[...,None]/255.; V.out[:]=(V.out*(1-q)+255*q).astype(np.uint8)
    for i in range(9,0,-1): w=QUE[(i*2+1)%6]; h=int(620*.80**i); put_(c,bodyfig(w,h,dict(sR=-.9,eR=-.8,sL=.2,eL=-.2),eyes='half' if i%3 else 'closed',mouth='flat',handR=slip(1)),h,1010+680*(1-.80**i)*1.25,660-560*(1-.80**i)*1.05+h*.42)
    c.post(wind); im=bodyfig('ni',900,dict(sR=-2.5,eR=-.5,sL=2.6,eL=.5,lean=.1,tilt=.12,fA=(-26,-12),fB=(24,-4)),eyes='wide',mouth='o',brow=1).astype(np.float32); h,w=im.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h*.55),24,1); M[0,2]+=520-w/2; M[1,2]+=560-h*.55; q=cv2.warpAffine(im,M,(1920,1080)); c.post(lambda V:ov(V,q,0,0))
@tk(4,0,5,0,'LIN',LINL,[(4,0,R_(1.75,.30,2.75,1.02,1.42,5.4,1300),4)])
def _(c): # 天命之子，排场拉满
    c.M('ni',1.05,5.0,y=G_(5.),**TIAN); beams(c,.62); dutch(c,6,1.14)
    for ch,x,y in (('天',300,330),('命',300,790),('之',1640,330),('子',1640,790)): slam(brush(ch,400,(70,205,255)),c,T(4),x,y)
@tk(5,0,6,0,'LIN',LINL,[(5,0,R_(1.0,1.55,-1.5,1.0,1.55,6,1130),7)])
def _(c): # 镜头一拉开：每个人都是天命之子
    cx,cy,cz,f=1.0,1.55,-1.5,1130; L=[(-3.3,6.6,'cy4'),(-1.15,6.1,'cy5'),(1.05,5.6,'ni'),(3.25,6.1,'cy3'),(5.4,6.6,'cy1'),(-4.9,9.6,'cy2'),(7.0,9.6,'cy6'),(2.15,9.,'cy2'),(-.05,9.,'cy6')]
    for x,z,w in sorted(L,key=lambda a:-a[1]):
        y=G_(z); c.M(w,x,z,y=y,**TIAN); px=960+f*(x-cx)/(z-cz); hy=540-f*(y+1.75-cy)/(z-cz)
        def ry(V,px=px): m=np.zeros((270,480),np.uint8); cv2.fillPoly(m,[np.int32([[px/4-46,-5],[px/4-14,-5],[px/4+26,235],[px/4-30,235]])],46,cv2.LINE_AA); m=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(1920,1080))[...,None]/255.; V.out[:]=np.clip(V.out+m*np.array((70,170,225)),0,255).astype(np.uint8)
        c.post(ry); s=74*8.2/(z-cz)
        for i,ch in enumerate('天命之子' if z<7 else ''): slam(brush(ch,int(s)//4*4,(70,205,255)),c,T(5)-1,px-s*2.0,hy-s*.1+i*s*1.05)
@tk(6,0,7,0,'LIN',LINL,[(6,0,R_(-.6,2.35,-1.6,.75,2.0,9,1080),6)])
def _(c): # 长队
    P=along(.78,5.1,27.); r=np.random.RandomState(4)
    for i in range(len(P)-1,-1,-1): x,y,z=P[i]; c.M(QUE[(i*5+i//6)%6],x+r.uniform(-.12,.12),z,y=y,flip=i%5!=2,eyes='half' if i%4==1 else 'blank' if i%9==4 else 'open',mouth='o' if i%7==3 else 'flat',look=(-4,1),armR=-.9,eR=-.7,handR=slip(1) if i<14 else None)
    c.M('dama',3.2,6.0,flip=True,eyes='happy',mouth='grin',armR=-1.9,eR=-.6); c.M('ni',-.15,2.7,rear=True,faceExtra=NF,armR=-2.85,eR=-.1,armL=.5)
@tk(7,0,8,0,'LIN',LINL,[(7,0,R_(.62,.50,1.7,.62,.72,5.2,1650),4)])
def _(c): # 从腿缝里看见他：韩立
    c.M('hanli',.62,5.1,sit=True,eyes='open',mouth='talk',open=.35,look=(0,-4),armR=-.55,eR=-1.5,handR=slip(1)); legs_(c,'cy4')
@tk(8,0,9,0,'LIN',LINL,[(8,0,R_(0,1.5,.2,0,1.5,6.4,1300),6)])
def _(c): kepu(c,'捡机缘原理',[(-9,'机缘 = 天意 × 腿速'),(-9,'腿速 = 你 ÷ 3701 人'),(-9,'瓶子 = 1 个')],(-9,'∴ 早点睡'),T(8),'机缘')
@tk(9,0,10,0,'LIN',LINL,[(9,0,R_(1.1,1.15,-.6,1.25,1.0,6,1230),6)])
def _(c): # 人全跑了，鞋没跑
    r=np.random.RandomState(8); shoes(c,[(1.1+r.normal(0,.95),G_(z)+.0,z,r.rand()<.5) for z in np.linspace(2.4,8.6,24)])
    c.M('hanli',.35,4.9,sit=True,eyes='half',mouth='flat',look=(3,-3),armR=-.55,eR=-1.5,handR=slip(1)); c.M('ni',1.95,5.2,eyes='wide',mouth='flat',look=(-3,4),armR=-1.55,eR=0,brow=.5,flip=False)
    c.F(lambda F,J:[puff(F,J,1.4+i*.5,6.4+i*.6,.62+.05*i,d,8,1.3,i+3) for i in range(4) for d in (-1,1)])
@tk(10,0,11,0,'LIN',LINL,[(10,0,R_(0,1.5,.2,0,1.5,6.4,1300),6)])
def _(c): bigface(c,'cy5',T(10)-.6); tears(c,T(10)-1)
@tk(11,0,12,0,'LIN',LINL,[(11,0,R_(.9,1.0,1.,.9,.9,6,1300),6)])
def _(c): dim(c,.62,6); crygrass(c,1.); oil(c,420,560,.55); c.post(lambda V:cv2.ellipse(V.out,(560,770),(20,30),0,0,360,(120,220,140),-1,cv2.LINE_AA))
@tk(12,0,12,1,'LIN',LINL,[(12,0,R_(1.05,1.42,2.35,1.05,1.36,5,1500),3)])
def _(c): c.M('ni',1.05,5.0,y=G_(5.),eyes='strain',mouth='teeth',brow=1,armR=-.3,armL=.3); fount(c,1112,540,1.2,c.T); bw(c); seal(c,T(12)-1,'早说过',560,830)
if __name__=='__main__': run(sys.modules[__name__])
