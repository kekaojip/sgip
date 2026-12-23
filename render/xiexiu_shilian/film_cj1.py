# -*- coding: utf-8 -*-
"""第 1 集场景图。每镜 2 秒，一镜一个场景，先看地方对不对，人只当比例尺"""
import sys
from leng import *
from chuanyue import *
from riyue import *
import riyue
from cj1 import *
from cj1 import zhan as _z
riyue.GL=((-.50,.68,.52),(.68,.73,.78),(.36,.37,.36),(.12,.15,.18))
KJ=[]
def J(st,li,cam,foc=7):
    i=len(KJ); KJ.append(i); return tk(i,0,i+1,0,st,li,[(i,0,cam,foc)]) if i<N-1 else tk(i,0,i,1,st,li,[(i,0,cam,foc)])
N=8
def dui(c,a,n,gap=1.32,**k): # 台阶上的长队，从远到近放
    r=np.random.RandomState(6)
    for i in range(n-1,-1,-1): x,y,z=_z(a+i*gap,r.uniform(-.32,.32)); w=QUE[(i*5+i//6+2)%6]; c.M(w,x,z,y=y,**dict(dict(flip=i%5==2,eyes='half' if i%4==1 else 'open',mouth='o' if i%7==3 else 'flat',look=(3,-3),armR=-.9 if i%3==0 else -.2,eR=-.7 if i%3==0 else -.2,handR=slip(1) if i%3==0 else None),**k))
@J('DTY',DTYL,R_(1.55,1.62,.3,-1.55,1.42,7.4,1080))
def _(c): c.M('dajie',-1.1,8.45,y=.18,tilt=.10,eyes='closed',mouth='flat',armR=-.8,eR=-1.0); c.M('ni',-1.62,6.1,flip=True,eyes='open',mouth='smile',look=(-3,-1),armR=-1.35,eR=-.6,handR=slip(1)); c.M('cy4',2.7,6.5,flip=True,eyes='half',mouth='flat',armR=-.9,eR=-.7,handR=slip(1))
@J('YT',YTL,R_(-1.05,.95,.2,1.15,3.05,11,1020),7)
def _(c):
    wu(c,[(-9,1.2,24,15,.55),(9,4.,30,14,.5),(-6,6.5,40,18,.55),(11,10,48,20,.5)]); dui(c,1.2,22); c.M('dama',4.45,6.4,flip=True,eyes='happy',mouth='grin',armR=-1.9,eR=-.6); c.M('ni',-.55,4.9,rear=True,faceExtra=NF,armR=-.4,armL=.4)
@J('YT3',YT3L,R_(-1.05,.95,.2,1.15,3.05,11,1020),7)
def _(c):
    wu(c,[(-9,1.2,24,15,.45),(9,4.,30,14,.4),(-6,6.5,40,18,.5),(11,10,48,20,.45)]); dui(c,2.6,20,eyes='half'); c.M('dama',4.45,6.4,flip=True,eyes='happy',mouth='grin',armR=-1.9,eR=-.6); x,y,z=_z(.9); c.M('ni',.45,7.2,flip=True,eyes='half',mouth='flat',armR=-.1,armL=.1,tilt=.10)
CAM=R_(0,6.2,-3.,0,7.6,16,1180)
@J('PK',PKN,CAM,14)
def _(c): # 正午：太阳坐在云上上班
    u=c.t; f=math.sin(u*7.5); y=11.6; guang(c,0,20,y,27,a=.6); ren(c,'ri',0,20,y,4.4,'mo',.5+.5*math.sin(u*2.1),tie=True,spin=u*.3+.7); yun(c,0,19.6,-2.6,25); yu(c,7.2,19.4,4.4,6.4,rot=.07*f); shou(c,'ri',7.2+1.7*f,19.2,8.7,1.15); pai_(c,'sb',-7.6,19.4,4.6,5.4,'上班中',rot=.08); shou(c,'ri',-4.6,19.2,7.3,1.15)
@J('PK',TJN,CAM,14)
def _(c): # 夜里：月亮值夜班，困得睁不开眼
    u=c.t; y=11.6; guang(c,0,20,y,26,'#fff2c0',.5); ren(c,'yue',0,20,y,4.2,'kun',1.,cap=True,rot=-.12); yun(c,0,19.6,-2.6,25,3,tone=('#e6ecfa','#7f8fb4')); shou(c,'yue',-5.,19.2,7.3,1.05); shou(c,'yue',5.,19.2,7.3,1.05); pai_(c,'yb',7.4,19.4,4.4,5.4,'夜班',bg='#3a4a8a',rot=-.08); zzz(c,5.2,19,14.4,s=1.4)
@J('JY',JYL,R_(-.75,.72,.35,.20,1.78,7.4,1080),6)
def _(c): wu(c,[(-6,.2,13,9,.5),(6,.4,14,9,.5)]); c.M('ni',.85,5.1,flip=True,eyes='wide',mouth='grin',look=(-3,-4),armR=-1.9,eR=-.5,armL=1.6,eL=.8); beams(c,.38)
@J('GT',GTL,R_(-.80,1.86,9.44,-1.22,1.30,7.4,960),2)
def _(c): c.M('cy3',-1.75,5.6,eyes='half',mouth='flat',look=(0,2)); c.M('cy1',-.95,5.9,eyes='open',mouth='o'); c.M('cy4',-.2,4.4,eyes='half',mouth='flat'); c.M('dajie',-.42,8.62,y=-.34,rear=True,faceExtra=NF,armR=-1.0,eR=-.9,armL=.8,eL=.9)
@J('PK',TJN,CAM,14)
def _(c): # 扇子合上，白天收走，露出夜里
    y=11.4; guang(c,-8.6,20,y,24,'#fff2c0',.5); ren(c,'yue',-8.6,20,y,3.9,'kun',1.,cap=True,rot=-.12); yun(c,-8.8,19.6,-2.0,21,3,tone=('#e6ecfa','#7f8fb4')); shou(c,'yue',-13.0,19.2,7.2,1.); shou(c,'yue',-4.4,19.2,7.2,1.)
riyue.install([(T(7),.6,'kai')]) if 0 else None
import lib6
if __name__=='__main__':
    f0=lib6.frame
    def fr(t): # 最后一镜：白天的扇子正在合上，露出夜里
        if T(7)<=t: return fan(f0(t).copy(),f0(T(3)+1.).copy(),.50)
        return f0(t)
    lib6.frame=fr; run(sys.modules[__name__])
