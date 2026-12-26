# -*- coding: utf-8 -*-
"""照动画剧情重排后，要重做和新加的样图。python3 tu2.py one 图.png 序号.5"""
from dh_ren import *
from lib6 import jian
N=8; SEC=float(N); shijian([i+1. for i in range(N)],[])
def kk(i,S_,L,cam,foc,**k): return tk(i,0,i,1,S_,L,[(i,0,cam,foc)],**k)
hg=hong_(); d45=lambda P,O,ink,G,E: jian(-45)(P,O,ink,G,E)
def dq(P,O,ink,G,E): jian(-45)(P,O,ink,G,E)
def dz(P,O,ink,G,E): jian(-100)(P,O,ink,G,E)
@kk(0,'LU',MORN,R_(.0,1.75,2.55,0,1.38,6.0,1250),3.1) # 马车上认识张铁和厉飞雨
def _(c):
    z=6.0; P=che3(c,0,z,0.,roll=1.,horse=False)
    X,_,Z=P(-.62,-.62,0); c.M('ztie',X,Z,y=.60,sit=True,size=.76,eyes='happy',mouth='grin',armR=-1.55,eR=-.35,armL=-.6,eL=-.9,look=(4,0),fR='palm')
    X,_,Z=P(-.80,.02,0); c.M('hlq',X,Z,y=.60,sit=True,size=.70,handR=hg,eyes='open',mouth='smile',armR=-.95,eR=-1.05,armL=-.62,eL=-.95,brow=.3,look=(4,-1))
    X,_,Z=P(-.62,.66,0); c.M('lfk',X,Z,y=.60,sit=True,size=.76,flip=True,eyes='happy',mouth='grin',armR=-2.2,eR=-1.7,armL=-.7,eL=-1.0,lean=-.06)
@kk(1,'LG',DAY,R_(1.5,19.9,7.2,.30,21.9,12.,960),4.4) # 三个人一起爬崖
def _(c):
    x=.05; z=LGZ(x,21.)-.18; pa=dict(contact=0,ying=0)
    c.M('hlq',x-.36,z,y=20.2,size=KID,eyes='strain',mouth='teeth',sweat=1,armR=-2.05,eR=-.45,armL=-1.75,eL=-.35,handR=hg,lean=.06,stL=.6,**pa)
    c.M('ztie',2.10,LGZ(1.7,20)-.2,y=19.9,size=.80,flip=True,eyes='strain',mouth='teeth',sweat=1,armR=-2.0,eR=-.45,armL=-1.7,eL=-.35,lean=.06,**pa)
    c.M('lfk',-2.10,LGZ(-1.7,21.4)-.2,y=20.9,size=.80,eyes='open',mouth='o',brow=.5,armR=-2.05,eR=-.45,armL=-1.75,eL=-.35,lean=.06,look=(5,7),**pa)
    for n,x,e,m in (('tong0',-.75,'happy','grin'),('tong2',1.5,'happy','grin')): c.M(n,x,LGZ(x,24)+.75,y=YH+.05,size=.78,flip=x>0,eyes=e,mouth=m,armR=-1.9 if x<0 else -2.4,eR=-.3)
    c.F(lambda F,J:(F.glow(1640,110,330,(150,225,255),.8),F.dot(1640,110,58,(215,250,255),1,False)))
@kk(2,'SL',DAY,R_(.15,1.25,2.2,.10,.98,6.,1330),3.6) # 采药被野狼帮堵住，厉飞雨挡在前头
def _(c):
    c.M('hlq',-1.72,5.95,size=.80,sit=True,handR=hg,handL=lingz,eyes='wide',mouth='o',brow=.7,armR=.6,eR=.1,armL=-.95,eL=-1.5,lean=-.16,look=(5,-3))
    c.M('lfy',-.55,5.6,size=.90,eyes='angry',mouth='teeth',brow=-.8,armR=-1.62,eR=-.08,armL=1.5,eL=.2,lean=.18,handR=dq,look=(5,0),stL=.5)
    c.M('lang0',1.10,5.9,size=1.0,flip=True,eyes='wide',mouth='o',armR=.9,eR=-.2,armL=-1.6,eL=-.6,lean=-.24,handR=dz)
    c.M('lang1',2.35,7.0,size=1.08,flip=True,eyes='angry',mouth='teeth',armR=-1.0,eR=-1.1,armL=-.5,eL=-.9,lean=.05); c.M('lang2',.42,8.0,size=.96,flip=True,eyes='wide',mouth='frown',brow=.5,armR=-.7,eR=-1.0,armL=-.5,eL=-.8)
@kk(3,'SL',DAY,R_(.05,1.10,2.85,.05,.86,5.9,1330),3.0) # 打完，他背过身偷偷吃药，让韩立看见了
def _(c):
    c.M('lfy',.55,5.8,size=.90,sit=True,eyes='strain',mouth='teeth',sweat=1,armR=-1.0,eR=-1.75,armL=-.5,eL=-1.2,lean=.18,handR=yao1)
    c.M('hlq',-.72,5.95,size=.80,eyes='wide',mouth='o',brow=.6,handR=hg,armR=-1.1,eR=-.5,armL=.2,eL=-.4,lean=.14,look=(5,4))
@kk(4,'SG',dict(DUSK),R_(4.6,5.35,7.9,5.0,5.05,12.,1330),3.6) # 房顶上三个人
def _(c):
    y,z=4.30,11.9; c.M('ztie',3.95,z,y=y,size=.88,sit=True,contact=0,eyes='happy',mouth='grin',armR=-2.0,eR=-.6,armL=-.6,eL=-.8,lean=-.04)
    c.M('hlq',5.0,z-.1,y=y,size=.80,sit=True,contact=0,handR=hg,eyes='happy',mouth='smile',armR=-.7,eR=-.9,armL=-.7,eL=-.9); c.M('lfy',6.05,z,y=y,size=.90,sit=True,contact=0,flip=True,eyes='happy',mouth='grin',armR=-1.3,eR=-.3,fR='palm',armL=.7,eL=.3,lean=-.12)
@kk(5,'LN',dict(NIGHT,lamps=[(.72,.35,5.5,.55,.95,.60,2.2)]),R_(.35,1.05,2.7,.30,.72,6.0,1330),3.3) # 夜里，树根底下有东西在发光
def _(c):
    c.S['lvping']=(bake('qx_lvping',80,120,ping_(0),4),.17,.255)
    c.M('hlq',-.35,5.9,size=.80,handR=hg,eyes='wide',mouth='o',armR=-1.15,eR=-.1,armL=-.3,eL=-.5,lean=.42,hy=16,look=(6,7))
    c.F(lambda F,J:(F.glow(*J(.72,.18,5.75)[0],300,(150,255,190),.42),F.glow(*J(.72,.18,5.75)[0],95,(190,255,215),.30))); tree(c.w,'pine',1.30,6.5,c.cam,c.out,1.); c.P('lvping',.72,5.7,1.5)
@kk(6,'WU',dict(WUL,amb=(.62,.56,.50)),R_(.0,1.35,.9,.15,.98,4.6,1200),3.4) # 跑回来想告诉张铁，床空着
def _(c):
    c.M('hlq',-.35,3.9,size=.80,handR=hong_(pingz),eyes='wide',mouth='frown',brow=.7,armR=-1.35,eR=-.3,armL=-.2,eL=-.4,lean=.05,look=(6,2)); c.F(lambda F,J:F.glow(*J(.17,.62,3.85)[0],230,(150,255,190),.6))
@kk(7,'MW',MWL,R_(.15,1.40,.55,.15,1.12,4.2,1130),3.6) # 师父领回来一个铁奴，说张铁回家了
def _(c):
    c.M('tienu',1.75,4.9,size=JU,flip=True,mouth='none'); c.M('mo2',.55,4.4,size=TALL,flip=True,eyes='happy',mouth='smile',armR=-1.5,eR=-.5,fR='palm',armL=-.6,eL=-1.2,lean=.08); c.M('hlq',-1.05,4.2,size=.84,handR=hg,eyes='open',mouth='frown',brow=.7,armR=-.5,eR=-.6,armL=-.4,eL=-.5,look=(5,-6))
if __name__=='__main__': chu(sys.argv,SEC)
