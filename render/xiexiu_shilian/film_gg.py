# -*- coding: utf-8 -*-
"""第 1 集中段：认出韩立 → 日月交班过了三年 → 掏手机 → 斗掌门输光 → 看广告领灵石 → 又输光。广告素材在本机抠绿贴上去，不进仓库"""
import sys
from leng import *
from chuanyue import *
from changjing import LINL,along,gh
from huafeng import *
from riyue import *
from shouji import *
import riyue
from leng import _svg
CAM=R_(0,6.2,-3.,0,7.6,16,1180); Z=90; LC=[(0,R_(.1,1.45,.6,.9,1.35,6,1200),6)]
def dui(c,a0=6.4): P=along(.9,a0,24.); [c.M(QUE[(i*5)%6],P[i][0]+.55,P[i][2],y=P[i][1],flip=i%4!=1,eyes='half' if i%3 else 'open',mouth='flat') for i in range(len(P)-1,-1,-1)]
def lia(c,ni='wu',han='sheng',rn=None,rh=None,nx=560): put_(c,xiao('hanli',860,han,rh or dict(sR=.1,eR=-.2,sL=.2,eL=-.1)),860,1240,1190); put_(c,xiao('ni',980,ni,rn or dict(sR=.1,eR=-.2,sL=.2,eL=-.1)),980,nx,1330)
E=lambda a:ease(min(1.,max(0.,a)))
@tk(0,0,1,0,'LIN',LINL,[(0,0,LC[0][1],6)])
def _(c): # 认出他
    dui(c); pai2(c,1720,470,1.,'五文'); u=c.t; lia(c,'jing' if .5<u<2.1 else 'wu' if u>2.1 else 'kan',rn=dict(sR=-1.5,eR=-.1,sL=.2,eL=-.1) if .5<u<2.1 else None)
@tk(1,0,2,0,'PK',PKN,[(1,0,CAM,14)])
def _(c): # 太阳起床：从山后面爬上来，伸手打哈欠
    u=c.t; q=E((u-.25)/1.15); w=math.sin(min(1,max(0,(u-1.15)/1.35))*math.pi); y=-3.5+16.0*q; x=-5+1.6*q; guang(c,x,Z,y,30); ren(c,'ri',x,Z,y,4.4,'haqian',w,cap=True,rot=.10*w,spin=u*.3); h=1.3+6.2*w; shou(c,'ri',x-6.3,Z-1,y-1.+h*.8,1.15); shou(c,'ri',x+(6.3-3.0*(w>.2)*w),Z-1,y-1.-1.2*w,1.15)
@tk(2,0,3,0,'PK',PKN,[(2,0,CAM,14)])
def _(c): # 中午上班：摸鱼
    u=c.t; q=E(u/.45); X=-5.4*(1-q); y=11.2+1.2*q; f=math.sin(u*7.5); guang(c,X,20,y,27,a=.7); ren(c,'ri',X,20,y+.12*math.sin(u*2.6),4.4,'mo',.5+.5*math.sin(u*2.1),tie=True,spin=u*.3+.7); yy=(1-q)*-9; yun(c,0,19.6,-2.2+yy,25); yu(c,7.2,19.4,4.7+yy,6.4,rot=.07*math.sin(u*7.5+.6)); shou(c,'ri',7.2+1.7*f,19.2,8.9+.25*abs(f)+yy,1.15); pai_(c,'sb',-7.6,19.4,4.9+yy,5.4,'上班中',rot=.08); shou(c,'ri',-4.6,19.2,7.5+yy,1.15)
@tk(3,0,4,0,'PK',HSN,[(3,0,CAM,14)])
def _(c): # 下山犯困，把睡着的月亮一把拽起来，自己躺下
    u=c.t; q=E(u/1.25); X=-4.+5.6*q; Y=12.6-3.6*q; g=E((u-1.15)/.3); pull=min(1.,max(0.,(u-1.62)/.62)); pl=1-(1-pull)**2.2; dn=E((u-2.45)/.45); mx,my=10.6,12.2; MX=mx-6.6*pl; MY=my+3.4*math.sin(pl*math.pi/2)+1.6*math.sin(pl*math.pi); ju=.18*math.sin(u*45)*(1.4<u<1.65); hm=(MX-3.7*(1-.35*pl),MY-1.6-1.7*pl)
    y=Y-13.5*dn+ju; guang(c,X,Z,y,28,'#ffc060',.7*(1-dn)); mk=dict(rot=-.15+.45*pl+.10*math.sin(u*34)*(0<pull<1),cap=True); ren(c,'yue',MX,20,MY,3.5,'shui' if u<1.62 else 'jing',.5+.5*math.sin(u*4),**mk); shou(c,'yue',hm[0],19.4,hm[1],1.0)
    ren(c,'ri',X+ju,Z-1,y,4.3,'kun' if u<1.35 else 'ka' if u<2.4 else 'haqian',1. if u<2.4 else .7,tie=True,rot=.09*math.sin(u*5)*(u<1.2)-.16*pl*(1-dn),spin=u*.3+1.); hx,hy=X+5.2+(hm[0]-X-5.2)*g,Y-1.5+(hm[1]-Y+1.5)*g; b=E((pl-.80)/.2); shou(c,'ri',hx+(X+5.6-hx)*b,18.6,hy+(Y+2.5-hy)*b-13.5*dn,1.15); shou(c,'ri',X-5.4,Z-2,Y-1.8+2*g-13.5*dn,1.1)
    if u<1.5: zzz(c,13.4,19,14.6,s=1.5)
    if 1.55<u<2.4: c.post(lambda V:ov(V,_svg('qilai',1920,1080,T2(420,520,150,'起来！','#ffffff',ex='stroke="#c8372a" stroke-width="26" paint-order="stroke" stroke-linejoin="round"')),0,0,min(1,(2.4-u)*6)))
@tk(4,0,5,0,'PK',TJN,[(4,0,CAM,14)])
def _(c): # 月亮上夜班，没睡醒
    u=c.t; y=12.+.15*math.sin(u*2.2); guang(c,0,20,y,26,'#fff2c0',.55); ren(c,'yue',0,20,y,4.2,'kun',1.,cap=True,rot=-.12+.08*math.sin(u*2)); yun(c,0,19.6,-2.2,25,3,tone=('#e6ecfa','#7f8fb4')); shou(c,'yue',-5.,19.2,7.5,1.05); shou(c,'yue',5.,19.2,7.5,1.05)
@tk(5,0,6,0,'LIN',LINL,[(5,0,LC[0][1],6)])
def _(c): # 三年后：鸟窝、涨价；韩立掏出手机
    dui(c); pai2(c,1720,470,1.,'五十文'); u=c.t; lia(c,'wu' if u<1.5 else 'jing',rh=None); wo(c,545,430,1.15); q=E((u-1.)/.35); u>1. and shouji(c,1240,880+390*(1-q),.86)
@tk(6,0,7,0,'LIN',LINL,[(6,0,LC[0][1],6)])
def _(c): # 吐槽
    dui(c); put_(c,xiao('hanli',860,'sheng'),860,1290,1190); shouji(c,1290,880,.86); tucao(c,'ni',T(6)-.5,x=560,y=560,r=285,left=False,kind='hou',rig=RIG_ZHI); wo(c,530,275,1.25)
@tk(7,0,8,0,'LIN',LINL,[(7,0,LC[0][1],6)])
def _(c): # 捡的
    dui(c); put_(c,xiao('hanli',1150,'sheng'),1150,980,1370); shouji(c,980,935,1.1); put_(c,xiao('ni',900,'wu',dict(sR=.1,eR=-.2,sL=.2,eL=-.1)),900,300,1420); wo(c,285,590,1.05)
@tk(8,0,9,0,'LIN',LINL,[(8,0,LC[0][1],6)])
def _(c): # 凑过去看
    dui(c); u=c.t; q=E(u/.5); put_(c,xiao('hanli',1150,'sheng'),1150,1080,1370); put_(c,xiao('ni',1050,'kan',dict(sR=.1,eR=-.2,sL=.2,eL=-.1)),1050,330+330*q,1390+20*math.sin(q*3.1)); wo(c,315+330*q,425+20*math.sin(q*3.1),1.2); shouji(c,1080,935,1.1)
@tk(9,0,10,0,'LIN',LINL,[(9,0,LC[0][1],6)])
def _(c): ping(c,'bai',c.t)
@tk(10,0,11,0,'LIN',LINL,[(10,0,LC[0][1],6)])
def _(c): ping(c,'tan',c.t)
@tk(11,0,12,0,'LIN',LINL,[(11,0,LC[0][1],6)])
def _(c): kanke(c,c.t)
@tk(12,0,13,0,'LIN',LINL,[(12,0,LC[0][1],6)])
def _(c): ping(c,'dao',c.t)
@tk(13,0,13,1,'LIN',LINL,[(13,0,LC[0][1],6)])
def _(c): # 看了三年广告
    dui(c); u=c.t; put_(c,xiao('hanli',900,'sheng'),900,1300,1230); shouji(c,1300,905,.9)
    if u<2.4: tucao(c,'ni',T(13)-.5,x=560,y=560,r=285,left=False,kind='ku',rig=RIG_BAO); wo(c,530,275,1.25)
    else: put_(c,xiao('ni',980,'wu',dict(sR=.1,eR=-.2,sL=.2,eL=-.1)),980,560,1330); wo(c,545,430,1.15)
t=T
riyue.install([(t(1),.5,'kai'),(t(3),.45,'he'),(t(4),.45,'kai'),(t(5),.5,'he')],years=(t(4)+1.15,.2,t(2)+1.3,t(4)+1.,['第一年','第二年','第三年']))
if __name__=='__main__': run(sys.modules[__name__])
