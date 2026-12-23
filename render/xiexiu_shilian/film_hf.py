# -*- coding: utf-8 -*-
"""画风突变四招，都套在《小绿瓶》里：没画完、斗掌门、省略脸、河神"""
import sys
from leng import *
from chuanyue import *
from changjing import DTL,LINL,KGL,along,gh
from huafeng import *
from leng import _svg
G_=lambda z:float(gh(0,z))
@tk(0,0,1,0,'LIN',LINL,[(0,0,R_(.2,1.45,.6,1.0,1.35,6,1250),6)])
def _(c): # 1 排到后面的人还没画完
    P=along(.9,6.2,22.); [c.M(QUE[(i*5)%6],P[i][0]-1.2,P[i][2],y=P[i][1],flip=i%4!=1,eyes='half' if i%3 else 'open',mouth='flat') for i in range(len(P)-1,-1,-1)]
    put_(c,xiao('ni',900,'wu',dict(sR=.1,eR=-.2,sL=.2,eL=-.1)),900,470,1190); put_(c,ana(bodyfig('cy2',800,dict(sR=-2.5,eR=-.3,sL=.2,eL=-.2),eyes='happy',mouth='grin'),15),800,960,1120)
    put_(c,xian('cy3',1250,dict(sR=.1,eR=-1.1,sL=.2,eL=-.2),eyes='half',mouth='talk',open=.35),1250,1480,1440)
@tk(1,0,2,0,'CKD',CKD,[(1,0,R_(0,1.6,1.,0,1.6,7,1100),6)])
def _(c): jing(c,False) # 2 师祖在布大局
@tk(2,0,3,0,'CKD',CKD,[(2,0,R_(0,1.6,1.,0,1.6,7,1100),6)])
def _(c): jing(c,True); tucao(c,'ni',T(2)+.5,x=1690,y=700,r=200,kind='hou',tilt=-8)
@tk(3,0,4,0,'KONG',KGL,[(3,0,R_(0,1.5,.2,0,1.5,6.4,1300),6)])
def _(c): lian(c,'ni','hanli',T(3)) # 3 两种脸
@tk(4,0,5,0,'LIN',LINL,[(4,0,R_(.9,1.65,1.,.9,1.05,6,1200),6)])
def _(c): # 4 河神
    pond(c,1010,850,560,120); he(c,1010,850,900,rig=dict(sR=-1.75,eR=-.7,sL=1.75,eL=.7)); bottle(c,610,420,.62,'jin'); bottle(c,1410,420,.62,'yin'); put_(c,xiao('ni',560,'wu',dict(sR=.1,eR=-.2,sL=.2,eL=-.1)),560,230,1010)
@tk(5,0,5,1,'LIN',LINL,[(5,0,R_(.9,1.65,1.,.9,1.05,6,1200),6)])
def _(c):
    pond(c,760,850,560,120); he(c,760,850,900,rig=dict(sR=-1.9,eR=-.5,sL=.3,eL=-.3)); bottle(c,1080,560,.42,'lv')
    c.post(lambda V:ov(V,_svg('hao',420,250,'<g transform="rotate(-7 210 125)"><rect x="24" y="24" width="372" height="200" rx="12" fill="#fffdf2" stroke="#c9bfa4" stroke-width="3"/><rect x="24" y="24" width="372" height="48" rx="12" fill="#d8402e"/>'+T2(210,60,32,'绿瓶子 取号单','#fff')+T2(210,162,84,'3702','#26262c')+T2(210,206,26,'前面还有 3701 位','#7a7466')+'</g>'),170,330))
    tucao(c,'ni',T(5)+.5,x=1500,y=570,r=265,kind='ku',rig=dict(sR=-2.3,eR=-.7,sL=2.3,eL=.7))
if __name__=='__main__': run(sys.modules[__name__])
