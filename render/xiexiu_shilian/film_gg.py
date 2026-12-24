# -*- coding: utf-8 -*-
"""《飞升考试》广告这一段：向之礼打斗掌门输光，看广告领灵石，考生全跑过来看，看完唰地坐回去"""
import sys,math
import film_bq as Q_
from film_bq import *
import shouji as SJ
from shouji import ping,shouji as phone
from huafeng import xiao
from leng import _svg,_big,tucao,dim,bw,shine,put_,crane,bodyfig
SF='Noto Serif CJK SC'; F32=np.float32; ALL=('hanq',)+KS+('jie','dizi'); kit.SH.clear()
_h0=SJ._hands; SJ._hands=lambda *a:_h0(*a).replace('#dfe8ea','#f6efd8') # 袖子换成向之礼的黄衫
_s0=SJ._shell; SJ._shell=lambda:_s0().replace('#2d5468','#8f6218').replace('#5d8da2','#dba63f')
T0=dict(a=0.,b=3.,c=6.,d=9.,ad=12.,e=26.,f=29.)
import soft as _so2
_lz=_so2.legs
def _zheng(P,O,ink,R,o): # 正对镜头坐着：膝盖朝前，小腿直着往下。zheng 是人比地面抬高了多少（厘米）
    if not o.get('zheng'): return _lz(P,O,ink,R,o)
    k=o['zheng']; hi=mix(ink,'#ffffff',.22)
    for j in (-1,1):
        x=j*13; f=-21+k; P(f'M{x} -48V{f-3}',None,ink,9.5); P(f'M{x-2.2} -44V{f-8}',None,hi,1.8,.6)
        O(x+j*1.5,f,9.5,6.4,ink); O(x+j*1.5-2,f-2.4,4,1.8,hi,op=.6); P(f'M{x+j*1.5-8.5} {f+4.6}h17',None,'#e4d9c0',1.4)
_so2.legs=_zheng
def dengzi(b,x,z,Y): box(b,x-.27,x+.27,Y+.33,Y+.39,z-.22,z+.22,42,'#a8713f',.02); [box(b,x+s*.21-.03,x+s*.21+.03,Y,Y+.33,z+q*.16-.03,z+q*.16+.03,42,'#8a5c36',.01) for s in (-1,1) for q in (-1,1)]
def ksr2(X=1.0):
    b=ksr(X); dengzi(b,2.62,7.86,1.5); cyl(b,3.42,8.3,.025,1.5,2.95,42,'#a87a3c')
    if X>1.001: # 椅子滑出来了，看得见轮子
        Y=1.5; Z=8.4; R='#7c2f20'; box(b,X-.38,X+.38,Y+.36,Y+.42,Z-.34,Z+.34,42,R,.02); box(b,X-.33,X+.33,Y+.42,Y+.47,Z-.30,Z+.30,57,'#d8a23a',.025); cyl(b,X,Z,.045,Y+.12,Y+.37,53,'#9aa4aa')
        for i in range(5): a=i*1.2566+.3; b.put(M('yjj',lambda:tube([(0,.13,0),(.20,.12,0),(.38,.085,0)],[.032,.028,.022],(1,1,1),10,12),50),(X,Y,Z),-a,tint=H('#2a2e34')); b.put(M('ylz',lambda:sph(14,18,sc=(1,1,.7)),50),(X+.38*math.cos(a),Y+.045,Z+.38*math.sin(a)),a,.045,tint=H('#1c1f24'))
        [b.put(M('yfs2',lambda:tube([(0,0,-.30),(0,.03,-.05),(0,0,.34)],[.028]*3,(1,1,1),12,20),42),(X+q*.38,Y+.70,Z),tint=H(R)) for q in (-1,1)]
    return b
KG2=dict(setsyr.PKN); reg('KSG2',lambda:ksr2(1.62),'KSG2L',KE2,KG2,real.DAYL,.66)
KG=dict(setsyr.PKN); reg('KSG',ksr2,'KSGL',KE2,KG,real.DAYL,.66)
def xl(c,x,z,y,**o): c.M('xiang',x,z,**dict(dict(y=y,snap=1,contact=0,nosh=1,eyes='open',mouth='none',look=(-1,3),armR=-.30,eR=2.45,armL=.30,eL=-2.45,lean=0,size=1.0,blink=0),**o))
@tk(0,0,1,0,'KSG',KG,[(0,0,R_(1.25,2.85,3.3,1.25,2.78,8,1380),6)])
def _(c): # 你坐着监考，旁边传来「要不起」
    c.M('ni',1.0,8.35,y=1.70,snap=1,contact=0,nosh=1,eyes='half',mouth='flat',look=(5,0),armL=.5,eL=-.8,armR=-.5,eR=.8,blink=0)
    xl(c,2.62,7.60,1.64,chair=True,zheng=14); phone(c,1405,764,.42)
@tk(1,0,2,0,'KSG2',KG2,[(1,0,R_(2.1,2.72,4.9,2.05,2.66,8,1500),6)])
def _(c): # 椅子滑过去
    xl(c,2.62,7.55,1.64,chair=True,zheng=14); phone(c,1290,854,.74)
    c.F(lambda F,J:[F.rib([J(.2+u*1.1,y,7.9)[0] for u in np.linspace(0,1,10)],7,(255,255,255),.55,ta=.6,tb=.1) for y in (1.95,2.35,2.75)])
    c.M('ni',1.66,8.0,y=1.64,snap=1,contact=0,nosh=1,chair=True,zheng=14,eyes='open',mouth='talk',open=.5,look=(5,2),lean=.16,armL=.5,eL=-.5,armR=-.5,eR=.5,size=1.04,blink=0)
@tk(2,0,3,0,'KSG',KG,[(2,0,R_(2.1,2.72,4.9,2.05,2.66,8,1500),6)])
def _(c): ping(c,'bai',c.T-T0['c'])
@tk(3,0,4,0,'KSG',KG,[(3,0,R_(2.1,2.72,4.9,2.05,2.66,8,1500),6)])
def _(c): ping(c,'tan',c.T-T0['d'])
# 广告：手机往外看。左边三分之一和最下面留给素材
WHO=[('hanq',565,95,92,9.0),('jie',760,80,92,9.6),('yatou',960,70,92,8.9),('dizi',1180,75,92,9.4),('laotou',1400,85,92,10.0),('chan',1620,80,92,9.8),('lv',1840,85,92,10.3),
 ('lv',640,235,112,8.6),('fen',860,190,108,7.4),('heshang',1075,215,112,6.6),('zi',1290,180,112,7.9),('shusheng',1510,220,112,5.8),('diao',1735,200,112,9.2),
 ('wan2',745,375,132,5.2),('chan',1660,395,138,4.6),('daozhang',1850,420,130,8.2),('man',985,345,148,3.6),('mo',1420,345,150,2.8),
 ('hanli',1760,585,158,6.2),('yu',640,585,165,2.0)]
def tou(c,w,x,y,r,k,u,t0=-9.,big=0):
    q=1-(1-min(1,max(0,(u-t0)/.45)))**3
    if q<=0: return
    h=r/SJ.HR_; bl=((u+x*.013)%3.3)<.12; f=xiao(w,int(h),'sheng' if bl else k); yy=y+(1-q)*(1250-y)+4*math.sin(c.T*1.3+x); put_(c,f if big else SJ._ban(f,(w,int(h),bl,k),int(h)),int(h),x,yy+h*SJ.HY_)
@tk(4,0,5,0,*DAY,[(4,0,R_(.8,3.0,1.6,.5,1.9,12,1050),12)])
def _(c):
    u=c.T-T0['ad']; dim(c,.72,4)
    for w,x,y,r,t0 in WHO: tou(c,w,x,y,r,'kan',u,t0)
    tou(c,'xiang',1010,615,185,'kan',u,big=1); tou(c,'ni',1385,590,205,'kan',u,big=1)
    c.post(lambda V:V.out.__setitem__(slice(None),np.clip(V.out*np.array((1.03,1.02,.98))+np.array((58,54,26))*(.18+.05*math.sin(c.T*7)),0,255).astype(np.uint8)))
@tk(5,0,6,0,*DAY,[(5,0,R_(.8,3.0,1.6,.5,1.9,12,1050),12)])
def _(c): # 看完了：全场一起点头，再看一个
    dim(c,.72,4); u=9.
    for w,x,y,r,t0 in [(w,x-60*(x<700),y+20,r,-9) for w,x,y,r,_ in WHO]+[('dizi',330,300,120,-9),('jie',430,520,140,-9),('laotou',190,480,140,-9)]: tou(c,w,x,y,r,'mo' if w in('yu','man') else 'kan',u)
    tou(c,'xiang',850,640,205,'kan',u,big=1); tou(c,'ni',1290,620,220,'wu',u,big=1)
def chen(c,x,y,z,w,k): # 跑起来的灰
    c.w.bill(tex(('chen',k%4),lambda:(real._cloud(k%4).astype(F32)*np.array([.92,.98,1.,1.],F32)).clip(0,255).astype(np.uint8)),x,z,w,w*.36,c.cam,y=y,fl=36,L=(1,0),out=c.out,op=.95,key=.35)
@tk(6,0,6,1,*DAY,[(6,0,R_(.0,3.5,-.35,0,1.35,12,1080),9)])
def _(c): # 唰地全坐回去了
    seats(c,ZB,skip=((3,0),(1,1)))
    c.M('man',.62,8.35,flip=False,eyes='closed',mouth='flat',walk=True,armR=-1.35,eR=-1.2,armL=1.0,eL=1.4,lean=.22,legs=26,size=1.12,blink=0) # 没来得及坐下，闭着眼定住
    c.M('fen',-4.55,ZB[1]+.66,y=.10,sit=True,contact=0,eyes='closed',mouth='flat',size=.84,blink=0); c.M('heshang',-3.85,ZB[1]+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='flat',size=1.0,blink=0) # 两个人挤一张蒲团
    for i,(x,z,w) in enumerate(((-6.5,7.3,2.),(-2.7,7.1,2.1),(1.2,7.4,2.2),(4.4,7.2,2.2),(6.8,8.9,2.),(-.6,9.6,2.),(2.7,11.2,2.))): chen(c,x,-.10,z,w*1.7,i)
    for x,y in ((250,560),(1015,520),(1600,520),(610,600)): c.post(lambda V,x=x,y=y:ov(V,_svg('hanz',40,60,'<path d="M20 4Q4 30 8 42Q20 58 32 42Q36 30 20 4Z" fill="#bfe8f8" stroke="#6fb2d2" stroke-width="3"/>'),x,y))
if __name__=='__main__': run(sys.modules[__name__])
