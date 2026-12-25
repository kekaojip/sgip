# -*- coding: utf-8 -*-
"""「修仙原理」系列：小弟子 xd、师姐 sj、灵力小球 ling()、悬崖试剑坪 YJ、肚子里的丹田 NEI、腿里的通道 TUI"""
import math,numpy as np,cv2
import people,soft,world,real,setsyr,real3d as R3
import jingren as J, jingren2 as J2
from jingren2 import ren as _ren,fu,dai,yun
from changjing import reg,decal,tx
from real3d import B,M,box,cyl,E,H,part,gridT,tube,sph,tuftm,noise3,pk
from xijing import RN,hua,lun
from changlfy import caodi
from cj1 import wood
from leng import _svgn,_big
from riyue import _soft,GL
SF='Noto Serif CJK SC'; LK=people.LOOK; C_=people.CAST
# ================= 人 =================
_ren('xd','#e0862a','#f7b654','#1f6660','#2a1f1e','#54c4b2','jie2','wu','#3f5560','#33302f','#54c4b2')
LK['xd']=dict(front=fu('xd','#e0862a','#ffc468','#8c4a12','#1f6660','#ffe2a0','#fbf4e4','#17504c','#26766e','#a8ecdf'),beltItems=dai('xd','#1f6660','#4aa89c','#0e3a38','#a8ecdf'))
C_['sj']=dict(C_['jie'],cloth='#7a5aa8',light='#a888d8',belt='#e2b04a',tie='#e2b04a',hair='#2a2230',jing='wen',ku='#5a4a78',xue='#f0e6f4',xb='#e2b04a')
LK['sj']=dict(LK['jie'],front=fu('sj','#7a5aa8','#b69ae4','#43306a','#3a2a60','#f0cc6a','#ffffff','#4a3478','#5f4694','#f6dc8a',yun('#e8c872',((14,-79,1.1),(-15,-76,.9)))),beltItems=dai('sj','#e2b04a','#ffe08a','#8a6018','#fff4c8'))
# ================= 灵力小球：立体、发光、有脸有小手 =================
K='#17414e'
def _face(k):
    e=lambda x,y,rx,ry,f:f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}"/>'; l=lambda d,w=9:f'<path d="{d}" stroke="{K}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    big=lambda dx,dy,r=11:''.join(e(x,-8,25,29,'#fff')+e(x+dx,-8+dy,r,r*1.15,K)+e(x+dx-3,-12+dy,3.4,3.4,'#fff') for x in(-36,40))
    ck=e(-66,30,15,10,'#ff9aa0')+e(70,30,15,10,'#ff9aa0')
    return ck+dict(shui=l('M-56 -4Q-38 12 -20 -4')+l('M22 -4Q40 12 58 -4')+l('M-4 34Q4 40 12 34',7),kai=e(-36,-6,10,14,K)+e(40,-6,10,14,K)+e(-39,-11,3.4,4,'#fff')+e(37,-11,3.4,4,'#fff')+l('M-12 30Q3 42 18 30',8),jing=big(0,0)+e(3,44,10,13,K),pa=big(0,17)+l('M-22 48Q-12 38 -2 48T18 48',8),pao=e(-36,-6,10,15,K)+e(40,-6,10,15,K)+f'<path d="M-14 26H20Q18 54 3 54T-14 26Z" fill="{K}"/><path d="M-6 44Q3 36 12 44Q8 53 3 53T-6 44Z" fill="#f08a80"/>',jin=l('M-56 -18L-26 -4L-56 8')+l('M60 -18L30 -4L60 8')+l('M-18 36H24',9),xiao=l('M-54 2Q-37 -20 -20 2')+l('M24 2Q41 -20 58 2')+f'<path d="M-18 22H24Q20 52 3 52T-18 22Z" fill="{K}"/><path d="M-8 43Q3 34 14 43Q9 51 3 51T-8 43Z" fill="#f08a80"/>')[k]
HD=dict(shui=((-70,66),(74,66)),kai=((-98,34),(102,34)),jing=((-104,-52),(108,-52)),pa=((-74,58),(80,58)),pao=((-108,10),(108,-22)),jin=((-88,84),(92,84)),xiao=((-100,-46),(104,-46)))
FT={'pao':((-44,104),(46,92))}
def _ltex(k,hue):
    n=f'lq_{k}_{hue}'
    if n not in _big:
        W=560; c=W/2; col=('#a6ecf6','#b9f2d6','#c8dcff')[hue]; O=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
        ft=FT.get(k,((-36,100),(40,100))); s=''.join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="17" fill="{col}"/>' for x,y in ft)+O(0,0,100)+''.join(O(x,y,22) for x,y in HD[k])
        q=_svgn(W,W,f'<g transform="translate({c} {c}) scale(1.9)">{s}</g>')/255.; q=soft.relight(q.astype(np.float32),(c,c,190),W/520.,(-.35,.75,.62),(.96,.90,.82),(.24,.25,.25),(.3,.26,.2))*255.
        hi=_svgn(W,W,f'<g transform="translate({c} {c}) scale(1.9)"><path d="M-66 -44Q-46 -80 -6 -84" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round" opacity=".9"/>{_face(k)}</g>'); q=q*(1-hi[...,3:]/255)+hi
        _big[n]=world.reg(n,np.clip(q,0,255).astype(np.uint8))
    return _big[n]
def ling(c,x,y,z,r,k='kai',hue=0,rot=0.,sq=1.,glow=.55,sh=None,key=0.,op=1.): # 球心 y，半径 r 米；sq 压扁；sh 地面高度，给了就有影子
    if op<=.01: return
    if sh is not None: a=max(0,1-(y-r-sh)/(r*5)); c.w.bill(_soft('lsh',256,64,'<defs><radialGradient id="g"><stop offset="0" stop-color="#5a2a24" stop-opacity=".62"/><stop offset=".6" stop-color="#5a2a24" stop-opacity=".30"/><stop offset="1" stop-color="#5a2a24" stop-opacity="0"/></radialGradient></defs><ellipse cx="128" cy="32" rx="128" ry="32" fill="url(#g)"/>'),x,z+.01,r*2.7,r*.62,c.cam,y=sh-r*.18,fl=36,L=(1.,0),out=c.out,op=a*op,key=key+.02)
    if glow>.01: c.w.bill(_soft('lgw',256,256,'<defs><radialGradient id="g"><stop offset="0" stop-color="#d8fbff" stop-opacity=".95"/><stop offset=".42" stop-color="#9ceeff" stop-opacity=".42"/><stop offset="1" stop-color="#7fe0ff" stop-opacity="0"/></radialGradient></defs><circle cx="128" cy="128" r="128" fill="url(#g)"/>'),x,z+.02,r*4.4,r*4.4,c.cam,y=y-r*2.2,fl=36,L=(1.,0),out=c.out,op=glow*op,key=key+.01)
    w=560/190*r; c.w.bill(_ltex(k,hue),x,z,w/sq**.5,w*sq,c.cam,y=y-w*sq/2,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,w*sq/2),op=op,key=key)
# ================= 试剑坪 =================
CD=(.30,6.75) # 草垛中心
def caoduo(b,x,z,s): # 接人的草垛
    r=RN(5); b.put(M('cdj',lambda:sph(30,44,.10,3,(1.,.36,.72)),57),(x,.02,z),0,s,tint=H('#c99a3e'))
    for i in range(620):
        a=r.uniform(0,6.283); q=math.sqrt(r.random()); X,Z=q*math.cos(a),q*math.sin(a)*.72; y=.36*math.sqrt(max(0,1-q*q)); b.put(M(('cd',i%5),lambda i=i:tuftm(60+i%5,26,.20,('#b98427','#f2d27a')),47),(x+X*s,y*s-.03,z+Z*s),r.uniform(0,6.28),r.uniform(.7,1.25)*s,(r.normal(0,.7),r.normal(0,.7)))
def shijian(cao=True):
    b=pk('plain'); r=RN(9); cao and caoduo(b,*CD,1.02)
    caodi(b,lambda x,z:((x/5.0)**2+((z-6.4)/3.6)**2>1) and (x/8.4)**2+((z-6)/6.5)**2<1 and r.random()<.75,1900,52)
    for i in range(80):
        a=r.uniform(0,6.28); q=r.uniform(1.0,1.35); x,z=5.0*q*math.cos(a),6.6+3.7*q*math.sin(a); j=i%3; b.put(M(('hu2',j),hua(*((('#f7f3ea','#f0bc3c'),('#f4c542','#c4782a'),('#e98fae','#f6dc7a'))[j])),47),(x,-.01,z),r.uniform(0,6),r.uniform(.14,.24))
    R3.pine(b,-5.0,9.6,.86,0,0.,1); R3.pine(b,5.6,10.4,.80,2,0.,-1)
    return b
YE=lambda:E((-.60,.56,-.50),(4.5,3.75,2.75),'#2f7cc0','#7cbce0','#d4e8ea','#fff2d2','#dce8e6',fogd=.0026,ctop=-3.4,cden=1.,expo=.96,sk=.96,gk=.4,cl=1.)
YJL=dict(setsyr.PKN); reg('YJ',shijian,'YJL',YE(),YJL,real.DAYL,.62)
def yunshang(): # 云上面，只有几座山尖
    b=B(); [b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x,y,z),i*1.9,w,sy=w*k) for i,(x,z,w,k,y) in enumerate(((-26,60,5.,1.2,-16),(22,72,6.,1.3,-18),(46,96,8.,1.2,-18),(-60,110,9.,1.2,-18),(4,130,8.,1.4,-20)))]; return b
YSL=dict(setsyr.PKN); reg('YS',yunshang,'YSL',E((-.60,.56,-.50),(4.5,3.75,2.75),'#2f7cc0','#7cbce0','#d4e8ea','#fff2d2','#dce8e6',fogd=.0022,ctop=-2.6,cden=1.,expo=.98,sk=.96,gk=.4,cl=1.),YSL,real.DAYL,.5)
# ================= 肚子里 =================
def _ke(f,n,m,seed,a=.10): # 软乎乎的内壁，法线朝里
    V=f; q=noise3(V*.55,seed,3); return q*a
def dantian():
    b=B(); a=np.linspace(0.02,np.pi-.02,110)[:,None]; p=np.linspace(0,2*np.pi,170,endpoint=False)[None]
    D=np.stack([np.sin(a)*np.cos(p),np.cos(a)*np.ones_like(p),np.sin(a)*np.sin(p)],-1).reshape(-1,3); k=1+.10*noise3(D*2.2,3,3)[:,None]+.035*np.sin(9*np.arctan2(D[:,2],D[:,0]))[:,None]*(1-np.abs(D[:,1:2]))
    V=D*k*np.array([5.6,3.5,7.2])+[0,1.9,5.6]; b.put(M('dtk',lambda:part(V,gridT(110,170,True)[:,[0,2,1]],(1,1,1)),57),tint=H('#ffd8bd'))
    b.put(M('dtd',lambda:sph(50,80,.03,8,(5.2,.42,6.4)),57),(0,-.44,5.9),tint=H('#ffe6cf'))
    b.put(M('dtc',lambda:lun([(.001,0),(1.9,0),(2.12,.10),(2.14,.26),(1.98,.38),(1.78,.36),(1.66,.24),(.001,.20)],110,90),57),(0,-.04,6.6),tint=H('#3f9c98')) # 圆床
    b.put(M('dtc2',lambda:lun([(.001,.21),(1.60,.21),(1.66,.25),(.001,.27)],100,40),57),(0,-.04,6.6),tint=H('#f6ecd2'))
    for i,z0 in enumerate((3.6,5.4,7.6,9.6)): # 发金光的经脉，从地上绕过顶再到地上，看不见断口
        t=np.linspace(-.25,np.pi+.25,40); w=math.sqrt(max(.1,1-((z0-5.6)/7.2)**2))*.88; P=[(5.6*w*math.cos(u)*.98,1.9+3.5*w*math.sin(u)*.97,z0+.35*math.sin(u*3+i)) for u in t]; b.put(M(('jm',i),lambda P=P:tube(P,[.05]*40,(1,1,1),12,160),50),(0,0,0),tint=H('#ffd257'))
    wood(b,'dantian',tx(300,205,190,'丹田','#8a2f1c',900,SF),0.,1.42,9.2,2.0,.92,600,276,post=1.42,col='#a87a4c')
    return b
_LN=dict(setsyr.CJL); NRL=((.62,.68,.74),(.22,.30,.36),(.20,.24,.28),None)
reg('NEI',dantian,'NEIL',E((0,1,0),(0,0,0),'#f0c4b0','#f0c4b0','#e8b09c','#ffffff','#000000',fogd=0.,ctop=-60.,cden=0.,cl=0,gk=0,expo=.92,sk=.42,lamps=[(0,4.1,4.6,5.2,4.6,4.0,.5),(-2.6,2.6,2.2,1.5,1.25,.95,.35),(2.6,2.6,2.2,1.5,1.25,.95,.35),(0,1.2,7.0,.35,.8,.9,.4)]),_LN,NRL,.30,(-.25,.8,-.45))
def tuibu():
    b=B(); s=np.linspace(-5,34,260)[:,None]; p=np.linspace(0,2*np.pi,120,endpoint=False)[None]; R=1.75+.10*np.cos(s*2*np.pi/1.5)
    X=R*1.12*np.cos(p)*np.ones_like(s)+.9*np.sin(s*.16); Y=1.25+R*np.sin(p)-.0*s; Y=np.maximum(Y,-.02+.03*np.cos(s*2*np.pi/1.5)); V=np.stack([X,Y,s*np.ones_like(p)],-1).reshape(-1,3)
    b.put(M('tuik',lambda:part(V,gridT(260,120,True)[:,[0,2,1]],(1,1,1)),57),tint=H('#ffd8bd'))
    for i,(a,q) in enumerate(((2.55,0),(.60,1),(2.05,2),(1.05,3))): P=[(1.66*1.1*math.cos(a+.10*math.sin(z*.9+q))+.9*math.sin(z*.16),1.25+1.62*math.sin(a+.10*math.sin(z*.9+q)),z) for z in np.linspace(-4,33,60)]; b.put(M(('tjm',i),lambda P=P:tube(P,[.038]*60,(1,1,1),12,400),50),(0,0,0),tint=H('#ffd257'))
    return b
_LT=dict(setsyr.CJL); reg('TUI',tuibu,'TUIL',E((0,1,0),(0,0,0),'#f0c4b0','#f0c4b0','#ffd8b8','#ffffff','#f6c8ac',fogd=.03,ctop=-60.,cden=0.,cl=0,gk=0,expo=.95,sk=.42,lamps=[(.9*math.sin(z*.16),2.55,z,1.25,1.08,.9,.3) for z in (-1.,3.,7.,11.,15.,20.,26.)]),_LT,NRL,.30,(-.25,.8,-.45))
