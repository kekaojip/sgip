# -*- coding: utf-8 -*-
"""吐槽大脸：后面的人一本正经，受不了的人从镜头前面顶进来。四场各一张"""
import sys
from leng import *
from chuanyue import *
from changjing import DTL,LINL,along,gh
G_=lambda z:float(gh(0,z))
@tk(0,0,1,0,'DT',DTL,[(0,0,R_(-.55,1.62,2.2,-.15,1.50,8,1350),6)])
def _(c): # 大姐照章办事
    c.M('dajie',-1.15,8.15,y=.34,eyes='half',mouth='flat',look=(3,0),armR=-.35,eR=-1.2,armL=.35,eL=1.2); tucao(c,'ni',T(0)+1.2,x=1420,y=560,r=270,rig=dict(sR=-2.0,eR=-.2,sL=.3,eL=-.3))
@tk(1,0,2,0,'DT',DTL,[(1,0,R_(-.55,1.62,2.2,-.15,1.50,8,1350),6)])
def _(c): # 大姐开始推销三号窗口
    c.M('dajie',-1.15,8.15,y=.34,eyes='happy',mouth='grin',armR=-1.75,eR=-.35,armL=1.75,eL=.35); shine(c,700,400,250,210,T(1)); tucao(c,'ni',T(1)+1.2,x=1440,y=560,r=270,kind='ku',rig=dict(sR=-2.3,eR=-.7,sL=2.3,eL=.7))
@tk(2,0,3,0,'LIN',LINL,[(2,0,R_(.2,1.45,.6,1.0,1.35,6,1250),6)])
def _(c): # 大妈摆摊
    P=along(.9,7.0,22.); [c.M(QUE[(i*5)%6],P[i][0]-1.2,P[i][2],y=P[i][1],flip=i%4!=1,eyes='half' if i%3 else 'open',mouth='flat') for i in range(len(P)-1,-1,-1)]
    c.M('dama',.25,5.0,eyes='happy',mouth='grin',armR=-1.75,eR=-.35,armL=1.75,eL=.35); shine(c,690,420,260,230,T(2)); tucao(c,'ni',T(2)+1.2,x=1430,y=570,r=265,kind='wu')
@tk(3,0,3,1,'LIN',LINL,[(3,0,R_(1.6,.95,1.2,.9,.80,6,1350),5)])
def _(c): # 韩立老老实实排队
    P=along(.9,6.6,22.); [c.M(QUE[(i*5+2)%6],P[i][0]+.6,P[i][2],y=P[i][1],flip=i%4!=1,eyes='half' if i%3 else 'open',mouth='flat') for i in range(len(P)-1,-1,-1)]
    c.M('hanli',1.38,4.9,sit=True,eyes='open',mouth='flat',look=(-2,0),armR=-.55,eR=-1.5,handR=slip(3703)); tucao(c,'ni',T(3)+1.2,x=540,y=560,r=270,left=False,kind='ku',rig=dict(sR=-2.3,eR=-.7,sL=2.3,eL=.7))
if __name__=='__main__': run(sys.modules[__name__])
