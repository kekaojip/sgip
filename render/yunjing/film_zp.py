# -*- coding: utf-8 -*-
"""御剑站：断崖边的站牌，下一班三百年后"""
import sys,math
from leng import *
from chuanyue import *
import real3d as R3,real,setsyr
from real3d import box,cyl,H,M,tuftm,pk
from changjing import decal,tx,reg
SF='Noto Serif CJK SC'
def sword(k=1.): return f'<g transform="scale({k})"><path d="M0 0L150 -13H300V13H150Z" fill="#fff" opacity=".95"/><path d="M300 -30h16V30h-16Z" fill="#f0c24a"/><path d="M316 -9h70V9h-70Z" fill="#f0c24a"/><circle cx="394" r="13" fill="#f0c24a"/></g>'
def zhan():
    b=pk('plain'); r=np.random.RandomState(5)
    # 站牌：一根旧铁杆，圆顶牌加线路牌
    X,Z=2.25,6.7; cyl(b,X,Z,.20,0,.10,41,'#8f8b7c'); cyl(b,X,Z,.045,.0,3.30,53,'#7f8a90')
    b.put(M('zpd',lambda:R3.cylm(.46,.46,.05,48),50),(X,2.92,Z-.02),0,1.,(-math.pi/2,0),tint=H('#1f6fb0')) if 0 else None
    box(b,X-.78,X+.78,2.62,3.22,Z-.075,Z-.045,50,'#1c5f96',.012)
    decal(b,'zpt','<rect width="1000" height="380" fill="#1f6fb0"/><rect x="14" y="14" width="972" height="352" fill="none" stroke="#fff" stroke-width="10"/>'+tx(500,170,140,'御剑 3 路','#fff')+f'<g transform="translate(300 270)">{sword(1.)}</g>',1000,380,X,2.92,Z-.080,1.52,.578,57,1.,d=420)
    box(b,X-.62,X+.62,1.12,2.54,Z-.075,Z-.045,50,'#8a9298',.012)
    st=('凡人村','断天崖','南天门'); s='<rect width="800" height="920" fill="#f7f3e6"/><rect width="800" height="150" fill="#1f6fb0"/>'+tx(400,108,88,'本站 断天崖','#fff')+'<path d="M130 260H670" stroke="#1f6fb0" stroke-width="16"/>'+''.join(f'<circle cx="{130+i*270}" cy="260" r="26" fill="{"#d8402e" if i==1 else "#fff"}" stroke="#1f6fb0" stroke-width="12"/>'+tx(130+i*270,370,62,t,'#d8402e' if i==1 else '#2a2c34') for i,t in enumerate(st))+'<path d="M50 430H750" stroke="#c9c0a4" stroke-width="5"/>'+tx(400,550,92,'下一班','#2a2c34')+tx(400,735,158,'三百年后','#d8402e')+tx(400,860,58,'过时不候','#7a7466')
    decal(b,'zpx',s,800,920,X,1.83,Z-.080,1.20,1.38,57,1.,d=420)
    # 长条石凳
    bx,bz=-.10,6.9; box(b,bx-1.0,bx+1.0,.42,.54,bz-.24,bz+.24,41,'#c9ab7e',.03); [box(b,bx+u-.14,bx+u+.14,0,.42,bz-.19,bz+.19,41,'#a8906a',.03) for u in (-.7,.7)]
    return b
def grass_(b): # 老头脚边的草都长起来了
    r=np.random.RandomState(9)
    for i in range(30): a=r.uniform(0,6.28); d=.20+.42*r.rand(); b.put(M(('tf',i%4,1),lambda i=i:tuftm(i%4,col=('#5f7a34','#93a54c')),47),(-.42+d*math.cos(a)*1.3,-.01,6.62+d*math.sin(a)*.7),r.uniform(0,6),r.uniform(.5,1.05))
    return b
R3.SC['PK']=lambda:grass_(zhan()) # 底子是仙山石坪，云雾、仙鹤、天光都跟着来
def wo(P,O,ink,G,E): # 等太久，头上筑了鸟窝，住着一只小鸡
    O(-10,-55,10,9.5,'#ffd95a'); O(-13.5,-57,1.5,1.7,'#3a2c2c'); O(-6.5,-57,1.5,1.7,'#3a2c2c'); P('M-12 -54h4l-2 4Z','#f08a2a')
    P('M-34 -48Q-10 -40 16 -49Q14 -34 -9 -31Q-30 -33 -34 -48Z','#8a5a34'); [P(f'M{-35+i*6} {-45+(i*7)%9}q9 {-5+(i%3)*3} 17 {(-1)**i*2}',None,('#b07c48','#6b4426','#c99a5e')[i%3],2.2) for i in range(7)]
_hu=people.LOOK['xzl2']['faceExtra']
def hu(*a): _hu(*a); wo(*a)
@tk(0,0,0,1,'PK',PKN,[(0,0,R_(-1.30,.80,1.55,.72,1.62,6.6,1200),5)])
def _(c):
    c.M('xzl2',-.42,6.56,chair=True,eyes='closed',mouth='none',tilt=.10,armR=-.35,eR=-.9,armL=.35,eL=.9,faceExtra=people._n(hu,'huwo'))
    c.M('ni',.88,6.1,eyes='wide',mouth='o',look=(4,-4),armR=-1.55,eR=-.35,armL=.45,eL=.25,brow=.6,lean=-.05)
if __name__=='__main__': run(sys.modules[__name__])
