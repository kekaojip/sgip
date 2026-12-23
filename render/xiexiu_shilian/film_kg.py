# -*- coding: utf-8 -*-
"""《这段我看过》第 1 集 小绿瓶：定样图"""
import sys
from leng import *
from chuanyue import *
from changjing import DTL,LINL,along,gh
ZZ=6.
@tk(0,0,1,0,'DT',DTL,[(0,0,R_(-1.75,1.72,-.85,-.55,1.62,7,1060),6)])
def _(c): # 穿越大厅
    c.M('dajie',-.62,8.15,y=.34,flip=True,eyes='half',mouth='talk',open=.4,look=(-3,3),armR=-1.0,armL=-.9); c.M('ni',-1.72,6.35,eyes='wide',mouth='grin',look=(5,-3),armR=-1.6,eR=-.5,handR=slip(1),tilt=-.05)
    c.M('jie',-3.5,8.3,y=.34,eyes='half',mouth='flat',look=(3,2)); c.M('cy1',1.3,8.3,y=.34,flip=True,eyes='open',mouth='flat'); c.M('cy4',.95,6.7,rear=True,faceExtra=NF)
    for w,z,e,k in (('cy2',5.55,'open',-.0),('cy5',4.95,'closed',.30),('cy3',4.32,'half',0),('cy6',3.72,'open',0)): c.M(w,-5.30,z,chair=True,eyes=e,mouth='flat' if e!='closed' else 'o',look=(4,-2),tilt=k,armR=-.7,eR=-.7,handR=slip(1) if e!='closed' else None)
    for w,x,k in (('cy2',2.03,0),('cy6',3.19,.34),('cy1',3.77,0)): c.M(w,x,4.12,chair=True,rear=True,faceExtra=NF,tilt=k)
@tk(1,0,2,0,'LIN',LINL,[(1,0,R_(-.6,2.35,-1.6,.75,2.0,9,1080),6)])
def _(c): # 后山，一条盘山的长队
    P=along(.78,5.1,27.); r=np.random.RandomState(4)
    for i in range(len(P)-1,-1,-1):
        x,y,z=P[i]; w=QUE[(i*5+i//6)%6]; c.M(w,x+r.uniform(-.12,.12),z,y=y,flip=i%5!=2,eyes='half' if i%4==1 else 'open',mouth='o' if i%7==3 else 'flat',look=(-4,1) if i%5!=2 else (-3,1),armR=-.9,eR=-.7,handR=slip(1) if i<14 else None)
    c.M('dama',3.2,6.0,flip=True,eyes='happy',mouth='grin',armR=-1.9,eR=-.6); c.M('ni',-.15,2.7,rear=True,faceExtra=NF,armR=-.9,armL=-.9,hy=3)
@tk(2,0,3,0,'LIN',LINL,[(2,0,R_(.75,1.22,.35,1.22,1.0,5,1480),4)])
def _(c): # 韩立：占个位
    c.M('cy1',2.25,6.5,y=float(gh(0,6.5)),eyes='wide',mouth='o',look=(-4,2)); c.M('cy2',2.95,7.2,y=float(gh(0,7.2)),eyes='wide',mouth='o',look=(-4,2)); c.M('ni',1.42,5.35,flip=True,eyes='wide',mouth='flat',brow=.5,look=(4,5),armR=-.3)
    c.M('hanli',.42,4.95,sit=True,eyes='open',mouth='talk',open=.35,look=(3,-1),armR=-.55,eR=-1.5,handR=slip(1))
@tk(3,0,3,1,'LIN',LINL,[(3,0,R_(0,1.5,.2,0,1.5,6.4,1300),6)])
def _(c): dim(c,.62,5); halo_(c,960,520,1.); oil(c,960,540,1.02)
if __name__=='__main__': run(sys.modules[__name__])
