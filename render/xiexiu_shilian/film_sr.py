# -*- coding: utf-8 -*-
"""吐槽脸人人能用：换边、心里崩、一个传一个、高人掉线"""
import sys
from leng import *
from chuanyue import *
from changjing import DTL,LINL,KGL,along,gh
from huafeng import *
from leng import _svg
@tk(0,0,1,0,'DT',DTL,[(0,0,R_(-.55,1.62,2.2,-.15,1.50,8,1350),6)])
def _(c): # 1 换边：这回轮到大姐受不了
    put_(c,xiao('ni',640,'sheng',dict(sR=-1.75,eR=-.35,sL=1.75,eL=.35)),640,600,1000); shine(c,600,470,260,230,T(0)); tucao(c,'dajie',T(0)+.5,x=1400,y=600,r=265,rig=RIG_ZHI)
@tk(1,0,2,0,'LIN',LINL,[(1,0,R_(1.6,.95,1.2,.9,.80,6,1350),5)])
def _(c): # 2 心里崩，脸上不崩
    P=along(.9,6.6,22.); [c.M(QUE[(i*5+2)%6],P[i][0]+.6,P[i][2],y=P[i][1],flip=i%4!=1,eyes='half' if i%3 else 'open',mouth='flat') for i in range(len(P)-1,-1,-1)]
    put_(c,xiao('hanli',900,'sheng'),900,1240,1330); xin(c,'hanli',560,370,250,T(1)+.3,kind='ku',tail=(1060,560),rig=RIG_BAO)
@tk(2,0,3,0,'LIN',LINL,[(2,0,R_(.9,1.65,1.,.9,1.05,6,1200),6)])
def _(c): # 3 一个传一个，传到最后是只鹤
    pond(c,960,640,420,86); he(c,960,640,620,rig=dict(sR=-1.75,eR=-.7,sL=1.75,eL=.7)); shine(c,960,330,330,250,T(2))
    chuan(c,[('cy4',330,330,140,'ku',False,RIG_BAO),('dajie',1700,310,150,'hou',True,RIG_ZHI),('ni',300,790,205,'hou',False,RIG_ZHI),('dama',1590,800,195,'ku',True,RIG_BAO)],T(2)+.2,.2); crane(c,1190,1290,760,T(2)+1.)
@tk(3,0,4,0,'CKD',CKD,[(3,0,R_(0,1.6,1.,0,1.6,7,1100),6)])
def _(c): # 4 高人也有今天
    c.post(lambda V:V.out.__setitem__(slice(None),V.out)); jing(c,True,empty=True); diao(c); put_(c,xiao('ni',560,'wu'),560,330,1090); tucao(c,'shizu',T(3)+.4,x=1330,y=600,r=275,kind='ku',rig=RIG_BAO)
@tk(4,0,4,1,'KONG',KGL,[(4,0,R_(0,1.5,.2,0,1.5,6.4,1300),6)])
def _(c): lian(c,'ni','hanli',T(4)) # 查脸色用
if __name__=='__main__': run(sys.modules[__name__])
