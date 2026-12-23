# -*- coding: utf-8 -*-
"""第 1 集整集剧情图（重画版）：默认原版 3D，人全都用 c.M 站在场景里。平面的只有三处，都是梗：电视购物、寻人启事、精细大脸"""
import sys
from leng import *
from chuanyue import *
from riyue import *
from liti import *
import riyue
from changjing import KGL as KGL_
riyue.GL=((-.55,.70,.50),(.66,.72,.78),(.40,.40,.38),(.12,.15,.18)) # 太阳月亮也要看得出是球
def P(c,who,x,z,kind=None,o=.6,wo=False,**k): c.M(who,x,z,**{**dict(y=gy(z)),**biao(who,kind,o,wo),**k})
def dui(c,z0=6.6,n=99,skip=(),z1=29.,**k): # 长队
    Q=lu(.92,z0,z1); r=np.random.RandomState(4)
    for i in range(min(n,len(Q))-1,-1,-1):
        x,y,z=Q[i]; w=QUE[(i*5+i//6)%6]; u=r.uniform(-.16,.16)
        if i not in skip: c.M(w,x+u,z,**dict(dict(y=gy(z),flip=i%5!=2,eyes='half' if i%4==1 else 'open',mouth='o' if i%7==3 else 'flat',look=(-4,1),armR=-.3 if i%3 else -.9,eR=-.2 if i%3 else -.7,handR=slip(1) if i%3==0 and i<14 else None),**k))
KAN=dict(armR=-.1,armL=.1); ZHI=dict(armR=-1.75,eR=-.1,armL=.5,eL=.5); BAO=dict(armR=-2.55,eR=-.75,armL=2.55,eL=.75); TIAN=dict(eyes='half',brow=-.7,mouth='flat',armR=-2.25,eR=-.1,armL=.5,eL=.9)
S=[]; CUE=[]
def J(st,li,cam,line='',foc=6): # 第几张图：场景、光、相机、字幕
    i=len(S); S.append(i); CUE.append([2*i,2*i+2,line] if line else None); L=[(i,0,cam,foc)]; return tk(i,0,i+1,0,st,li,L) if not J.end else tk(i,0,i,1,st,li,L)
J.end=False
UP=dict(eyes='closed',mouth='flat',look=(0,-6)) # 大姐：一直低着头
# ---------- 一、穿越大厅 ----------
@J('DT2',DT2L,R_(1.25,1.75,1.9,-.55,1.35,8,1180),'3702 号，修仙，盖章')
def _(c): c.M('dajie',-1.1,8.45,y=.18,tilt=.10,**UP,armR=-.8,eR=-1.0); c.M('ni',-1.0,6.2,flip=True,eyes='open',mouth='smile',look=(-3,-1),armR=-1.1,eR=-.7,handR=slip(1)); c.M('cy4',2.3,5.9,flip=True,eyes='half',mouth='flat'); c.M('cy3',3.3,6.3,eyes='open',mouth='o'); c.M('cy1',-3.6,5.6,eyes='half',mouth='flat',handR=slip(1),armR=-.9,eR=-.7)
@J('DT2',DT2L,R_(-.75,1.62,5.0,-1.12,1.42,8.45,1500),'一，别去抢韩立的小绿瓶')
def _(c): c.M('dajie',-1.1,8.45,y=.18,tilt=.12,eyes='closed',mouth='talk',open=.5,armR=-.9,eR=-1.1)
@J('KONG',KGL_,R_(0,1.5,.2,0,1.5,6.4,1300),'一，别去抢韩立的小绿瓶')
def _(c): advert(c)
@J('KONG',KGL_,R_(0,1.5,.2,0,1.5,6.4,1300),'二，别追韩立')
def _(c): wanted(c)
@J('DT2',DT2L,R_(-1.1,1.65,3.4,-.95,1.6,8,1500),'三，别揉眼睛')
def _(c): bigface(c,'dajie2',c.T-c.t-.2)
# ---------- 二、落地，排队 ----------
@J('PO',POL,R_(1.35,.32,2.55,.78,1.50,5.2,1200),'这段，我看过')
def _(c): P(c,'ni',.80,5.0,**TIAN); beams(c,.55); dutch(c,5,1.12)
@J('PO',POL,R_(1.05,1.70,-1.0,1.05,1.72,6,1160),'天命之子？往后排',7)
def _(c): # 镜头一拉开，人人都是天命之子
    for x,z,w in ((7.3,10.4,'cy6'),(-4.8,10.2,'cy2'),(2.3,9.7,'cy2'),(-.2,9.7,'cy6'),(5.2,7.4,'cy1'),(-3.4,6.9,'cy4'),(3.05,6.4,'cy3'),(-1.05,6.3,'cy5'),(1.0,5.3,'ni')): c.M(w,x,z,y=float(g2(x,z)),**TIAN)
@J('PO',POL,R_(-1.9,3.1,-1.2,1.6,2.15,10,1020),'前面还有 3701 人',7)
def _(c): dui(c,5.6); c.M('dama',3.95,6.9,y=gy(6.9),flip=True,eyes='happy',mouth='grin',armR=-1.9,eR=-.6); c.M('ni',.35,3.6,y=0,rear=True,beltItems=None,faceExtra=NF,armR=-.2,armL=.2)
@J('PO',POL,R_(.95,1.45,1.35,.98,1.18,5.2,1330),'你不是韩立吗？！你也排队？',5)
def _(c): dui(c,7.0); P(c,'hanli',1.62,5.2,'sheng',armR=-.8,eR=-.8,handR=slip(1)); P(c,'ni',.28,5.0,'jing',.8,armR=-1.65,eR=-.1,armL=.45,eL=.5)
@J('PO',POL,R_(1.85,1.42,2.95,1.50,1.30,5.2,1400),'三千七百零一号。不插队',4)
def _(c): dui(c,7.0); P(c,'hanli',1.5,5.2,'sheng',.6,armR=-1.25,eR=-1.15,handR=slip(1)); P(c,'ni',.35,5.5,'wu',**KAN)
# ---------- 三、日月翻过三年 ----------
CAM=R_(0,6.2,-3.,0,7.6,16,1180); Zr=48
@J('PK',PKN,CAM,'',14)
def _(c): y=11.2; x=-3.2; guang(c,x,Zr,y,30); ren(c,'ri',x,Zr,y,4.8,'haqian',.9,rot=.10); shou(c,'ri',x-6.6,Zr-1,y+5.6,1.25); shou(c,'ri',x+3.4,Zr-1,y-1.4,1.25)
@J('PK',PKN,CAM,'',14)
def _(c): y=12.; guang(c,0,20,y,27,a=.7); ren(c,'ri',0,20,y,4.7,'mo',.7,tie=True,spin=.7); yun(c,0,19.6,-2.2,25); yu(c,7.2,19.4,4.7,6.4,rot=.07); shou(c,'ri',6.2,19.2,8.6,1.15); shou(c,'ri',-5.6,19.2,6.4,1.15); pai_(c,'ban',-8.3,19.3,3.2,6.4,'上班中')
@J('PK',HSN,CAM,'起来！',14)
def _(c): guang(c,-1.4,Zr,9.6,28,'#ffc060',.7); ren(c,'yue',5.6,20,14.6,3.7,'jing',.8,cap=True,rot=.12); ren(c,'ri',-1.4,Zr-1,9.6,4.5,'ka',1.,tie=True,rot=-.12,spin=1.); shou(c,'yue',9.8,19.4,16.4,1.05); shou(c,'yue',3.0,19.2,12.0,1.05); shou(c,'ri',3.4,Zr-2,11.2,1.2); shou(c,'ri',-6.8,Zr-2,8.4,1.2)
@J('PK',TJN,CAM,'',14)
def _(c): y=12.; guang(c,0,20,y,26,'#fff2c0',.55); ren(c,'yue',0,20,y,4.4,'kun',1.,cap=True,rot=-.12); yun(c,0,19.6,-2.2,25,3,tone=('#e6ecfa','#7f8fb4')); shou(c,'yue',-5.2,19.2,7.5,1.1); shou(c,'yue',5.2,19.2,7.5,1.1); zzz(c,5.,19,15.,s=1.3)
YEAR=len(S)
@J('PK',PKN,CAM,'',14)
def _(c): y=12.; guang(c,0,20,y,27,a=.7); ren(c,'ri',0,20,y,4.7,'mo',.7,tie=True,spin=.7); yun(c,0,19.6,-2.2,25); yu(c,7.2,19.4,4.7,6.4,rot=.07); shou(c,'ri',6.2,19.2,8.6,1.15); shou(c,'ri',-5.6,19.2,6.4,1.15)
# ---------- 四、三年后，掏手机 ----------
@J('PO3',PO3L,R_(1.55,1.55,1.0,1.42,1.28,5.4,1180),'',5)
def _(c): dui(c,7.0); c.M('dama',3.95,6.9,y=gy(6.9),flip=True,eyes='happy',mouth='grin',armR=-1.6,eR=-.6); P(c,'hanli',1.62,5.2,'sheng',**duan()); P(c,'ni',.25,5.0,'wu',wo=True,**KAN)
@J('PO3',PO3L,R_(.45,1.38,2.35,.72,1.32,5.0,1320),'你不修仙吗？！哪来的手机？！',4)
def _(c): dui(c,7.0); P(c,'hanli',1.72,5.5,'sheng',**duan()); P(c,'ni',.45,4.7,'hou',.9,wo=True,lean=.06,**ZHI)
@J('PO3',PO3L,R_(1.95,1.28,3.05,1.55,1.18,5.2,1330),'捡的。这叫机缘',4)
def _(c): dui(c,7.0); P(c,'hanli',1.6,5.2,'sheng',.8,**duan()); P(c,'ni',.42,5.7,'wu',wo=True,**KAN)
@J('PO3',PO3L,R_(1.15,1.45,2.75,1.24,1.22,5.2,1330),'绝世功法？',4)
def _(c): dui(c,7.0); P(c,'hanli',1.62,5.2,'sheng',**duan()); P(c,'ni',.86,5.05,'kan',.5,wo=True,lean=.16,tilt=.10,**KAN)
# ---------- 五、斗掌门、广告 ----------
PC=R_(.80,1.40,1.72,.85,1.365,2.7,1330)
@J('SJbai',SJL['bai'],PC,'十七张牌，一张没出',2)
def _(c): dui(c,7.0)
@J('SJtan',SJL['tan'],PC,'',2)
def _(c): dui(c,7.0)
AD=len(S)
@J('PO3',PO3L,R_(.05,2.20,1.95,.05,1.50,5.2,1180),'',5)
def _(c): # 一群脑袋凑过来看，左边和下面空出来放广告
    for x,z,w in ((.25,7.8,'cy6'),(1.39,7.9,'cy4'),(2.50,7.8,'cy2'),(3.62,7.8,'cy5'),(-.44,6.4,'cy3'),(1.46,6.4,'dama'),(3.12,6.4,'cy1')): P(c,w,x,z,'kan',.5,lean=.05,**KAN)
    P(c,'ni',.45,5.1,'kan',.5,wo=True,**KAN); P(c,'hanli',1.6,5.0,'kan',.4,**duan())
@J('SJdao',SJL['dao'],PC,'',2)
def _(c): dui(c,7.0)
@J('PO3',PO3L,R_(.50,1.42,2.15,.78,1.32,5.0,1300),'你排三年，就看了三年广告？！',4)
def _(c): dui(c,7.0); P(c,'hanli',1.76,5.5,'sheng',**duan()); P(c,'ni',.42,4.7,'ku',.9,wo=True,**BAO)
@J('PO3',PO3L,R_(1.95,1.28,3.05,1.55,1.18,5.2,1330),'再看一个',4)
def _(c): dui(c,7.0); P(c,'hanli',1.6,5.2,'kan',.3,**duan()); P(c,'ni',.42,5.7,'wu',wo=True,tilt=.08,**KAN)
# ---------- 六、轮到你 ----------
@J('PZ0',PZ0L,R_(-1.15,.72,2.25,-.42,1.30,5.0,1230),'三年了，终于轮到我了',5)
def _(c): c.M('ni',-1.0,5.0,y=0,eyes='wide',look=(4,0),armR=-1.35,eR=-.15,armL=.4,eL=.4,lean=.10,**{k:v for k,v in biao('ni',None,0,True).items()},mouth='grin'); beams(c,.8)
@J('PZ',PZL,R_(.02,1.13,3.72,-.13,1.055,4.72,1650),'风油精',1)
def _(c): c.M('ni',-.95,7.0,y=0,**biao('ni','jing',.6,True),**KAN)
@J('PZ',PZL,R_(-.1,1.42,2.1,-.1,1.30,5,1330),'早说过，别揉眼睛',4)
def _(c): c.M('ni',-.1,4.35,y=0,**{**biao('ni',None,0,True),'eyes':'strain','mouth':'teeth'},brow=1,armR=-.3,armL=.3); fount(c,1013,590,1.45,c.T,84); bw(c); seal(c,c.T-c.t+.1,'早说过',1500,330)
# ---------- 七、柜台里面 ----------
@J('DTB',DTBL,R_(-1.12,1.86,9.40,-1.06,1.42,7.6,980),'盖章很累：大胜',2)
def _(c): c.M('cy1',1.5,5.0,y=0,eyes='half',mouth='flat'); c.M('cy5',.45,6.0,y=0,eyes='open',mouth='smile',handR=slip(1),armR=-.9,eR=-.7); c.M('dajie',-1.90,8.28,y=.10,rear=True,beltItems=None,faceExtra=NF,armR=-.9,eR=-.6,armL=.9,eL=.6)
J.end=True
@J('DT2',DT2L,R_(-.75,1.62,5.0,-1.12,1.42,8.45,1500),'下一位')
def _(c): c.M('dajie',-1.1,8.45,y=.18,tilt=.12,eyes='closed',mouth='smile',armR=-.9,eR=-1.1)
def nian(): # 折扇翻到第三年
    import lib6
    f0=lib6.frame
    def frame(t):
        if int(t//2)!=YEAR: return f0(t)
        V=fan(f0(2*YEAR-1.).copy(),f0(t).copy(),.72); ov(riyue._W(V),_svg('nian3',1920,1080,T2(960,960,300,'第三年','#ffffff',fam='Noto Serif CJK SC',ex='stroke="#7a2d12" stroke-width="40" paint-order="stroke" stroke-linejoin="round"')),0,0); return V
    lib6.frame=frame
from leng import _svg
nian()
if __name__=='__main__':
    if sys.argv[1]=='cue': # 写时间表
        import json; d=json.load(open('pian.json')); d['b_e1.json']={'shots':[{'end':2.*(i+1),'line':''} for i in S]}; d['s_e1.json']={'cues':[q for q in CUE if q]}; open('pian.json','w').write('{\n'+',\n'.join(json.dumps(k)+': '+json.dumps(v,ensure_ascii=False) for k,v in d.items())+'\n}\n'); print(len(S),'张')
    else: run(sys.modules[__name__])
