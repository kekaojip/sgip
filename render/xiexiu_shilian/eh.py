# -*- coding: utf-8 -*-
"""第四稿整集公用：借旧片子里的零件，不把它们的镜头带进来；接上「搞笑剪辑」的真运镜"""
import kit,sys
_tk,_T=kit.tk,kit.T; REC=[]
kit.T=lambda b,f=0.: _T(b,f) if b<len(kit.E_) else kit.E_[-1]
def _dum(*a,**k):
    def d(fn): REC.append((fn.__module__,a[0],a,k,fn)); return fn
    return d
kit.tk=_dum
from dh import *
import dh
import film_x4 as X4, film_d1 as D1, film_d2 as D2, film_d3 as D3, film_d4 as D4, film_d0 as D0
from film_x4 import *
from film_gg import KG,xl,phone,ping
from film_d1 import KF,lao,sj,tap
from film_kc import KCAL,ZA
from film_dj import YE,ding,tai,KAP
from film_lz import KAN,KML2,KXL
kit.SH.clear(); KAS.clear(); kit.tk=_tk; tk=_tk; T=kit.T
from yunjing import fei,rao,xiqu,shua,tongkong,kai
import yunjing
dh.BEAT=.4; BEAT=.4
def FN(m,b): return next(r[4] for r in REC if r[0]==m and r[1]==b)
class Sh: # 借别的片子的镜头：把它自己的第 b 镜当成现在这一镜
    def __init__(s,c,u,**k): s.__dict__['_c']=c; s.__dict__['u']=u
    def __getattr__(s,k): return getattr(s._c,k)
    def __setattr__(s,k,v): setattr(s._c,k,v)
    def at(s,b,f=0.): return s.u
def jie(m,b,c,u): FN(m,b)(Sh(c,u))
def shuai(c,v,dx=1): # 甩镜：横着糊一把。v 1→0
    if v<=.02: return
    n=int(170*v)|1; k=np.zeros((1,n),np.float32); k[0]=1/n
    c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(cv2.filter2D(V.out,-1,k),np.float32([[1,0,dx*420*v*v],[0,1,0]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)))
def pan(c,z,x0,y0): zm(c,z,x0,y0)
NI=dict(y=1.70,snap=1,contact=0,nosh=1,blink=0)
def ni_(c,u,**o): c.M('ni',1.0,8.35,**dict(dict(NI,eyes=ey(u,'open',.75,2.6),mouth='flat',armL=.5,eL=-.8,armR=-.5,eR=.8,lean=0),**o))
def xz(c,u,on=0,**o): c.M('xiang',2.45,7.3,**dict(dict(y=1.5+.012*abs(math.sin(u*13))*on,snap=1,contact=0,eyes=ey(u,'half',1.15,2.9),mouth='none',look=(4,1),lean=.10+.03*math.sin(u*2.6),tilt=.02*math.sin(u*11)*on,armR=-.55+.14*math.sin(u*2.6),eR=-.2,handR=zhou_,armL=.15,blink=0),**o))
def say(c,a=0,b=9): return [.2,.8,.4,.65,.3][int(c.T*11)%5]
def quanchang(c,Z=ZK,n=9,shut=lambda i,j:True,xie=0.,yy=0.,**o): # 坐满的考场，韩立睁着眼。xie 大家一起写字
    for j,z in enumerate(Z[:n]):
        for i,x in enumerate(XS):
            if z+.62<c.cam[2]+.5: continue
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; h=w=='hanli'; s=shut(i,j)
            c.M(w,x,z+.62,**dict(dict(y=.10,sit=True,contact=0,eyes='half' if h else 'closed' if s else 'open',mouth='none' if w in('laotou','man') else 'flat',look=(0,-1),armR=-.4 if h else -.40-.65*xie-.22*xie*math.sin(c.T*42),eR=0 if h else -.55*xie,armL=.4,tilt=0 if h else .03*math.sin(c.T*1.2+i*2+j),size=SIZE.get(w,1.),snap=1,blink=0),**({'handR':bi} if xie>0 and not h else {}),**o))
from riyue import _soft
from leng import _svg,_big
import huafeng as HF_, film_kc
__all__=[n for n in list(globals()) if not n.startswith('__') and n!='_']
