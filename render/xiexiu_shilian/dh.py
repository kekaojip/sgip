# -*- coding: utf-8 -*-
"""动画公用：推拉、眨眼、弹簧、原地转圈跳、出场卡接进片子、名字牌、扫帚转场"""
import sys,os,math,inspect
import numpy as np,cv2
import film_bu as U_
from film_bu import *
import film_dj as DJ_,ka,lib6,soft
from film_dj import KAP
from film_lz import KAN
from film_bu import KY_
from leng import _svg,_big,_svgn,tucao,dim,shine,put_,drop,bw,seal,gloom,crane,row,plain
from kit import proj
T=kit.T; F32=np.float32; ALL=('hanq',)+KS+('jie','dizi')
cl=lambda x:max(0.,min(1.,x)); es=lambda x:cl(x)**2*(3-2*cl(x)); eo=lambda x:1-(1-cl(x))**3
spr=lambda u,w=13.,k=8.:0. if u<=0 else 1-math.exp(-k*u)*math.cos(w*u)
osc_=lambda u,w,k:0. if u<=0 else math.exp(-k*u)*math.sin(w*u)
def zm(c,z,x=960,y=540): z>1.0005 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,np.float32([[z,0,x-z*x],[0,z,y-z*y]]),(1920,1080),flags=cv2.INTER_CUBIC)))
def bk(u,*ts): return any(0<=u-t<.12 for t in ts)
def ey(u,o='open',*ts): return 'closed' if bk(u,*ts) else o
def tk_(c,a,b): return [.15,.85,.4,.7,.25,.6][int(c.T*11)%6] if a<c.t_<b else None # 说话时嘴张多大
def pk(im,s): return cv2.warpAffine(im,np.float32([[s,0,0],[0,s,0]]),(int(im.shape[1]*s),int(im.shape[0]*s)),flags=cv2.INTER_AREA)
# ---------- 原地转圈跳 ----------
PSI=[12]
exec(inspect.getsource(DJ_.hunimg).replace('def hunimg','def _hunp').replace('psi=12','psi=PSI[0]'),dict(DJ_.__dict__,PSI=PSI),_ns:={}); _hunp=_ns['_hunp']
BPM=128.; BEAT=60/BPM
def zhuan(c,who,x,y,z,a,s=1.,ghost=True,h=300,op=.95,rot=0.,hop=0.,sq=0.): # a 转到哪（弧度）；两手伸直，胳膊朝镜头时变短
    n=24; k=int(round(a/(2*math.pi)*n))%n; q=k/n*2*math.pi; co,si=math.cos(q),math.sin(q); rear=co<-.01; st=max(.22,abs(co)); p=max(-40,min(40,math.degrees(math.atan2(si,abs(co)))))*(-1 if rear else 1)
    rig=dict(sR=-1.57,eR=0,sL=1.57,eL=0,iR=-1.5,iL=1.5,stR=st,stL=st)
    if ghost:
        def f(): PSI[0]=p; r=_hunp(who,h,rig,False,1.,eyes='happy',mouth='grin',**(dict(rear=True) if rear else {})); PSI[0]=12; return r
    else: f=lambda:np.ascontiguousarray(bodyfig(who,h,rig,psi=p,lt=((-.4,.7,.6),(.80,.72,.66),(.62,.54,.52),(.36,.30,.34)),**dict(dict(eyes='none',mouth='none'),**(dict(rear=True) if rear else {}))).clip(0,255).astype(np.uint8))
    t=tex(('zh',who,k,h,ghost),f); kk=1.75/h*s*SIZE.get(who,1.); w_,h_=h*460/300*kk,h*430/300*kk; ax=soft.FX/soft.CW; fy=(soft.CH-soft.FY)/soft.CH*h_
    c.w.bill(t,x,z,w_*(1+sq),h_*(1-sq),c.cam,y=y+hop-fy,ax=ax,fl=36,L=(1.,0),out=c.out,op=op,rot=rot,piv=(0,fy))
def tiao(t,ph=0.): # 踩着拍子跳：高度、压扁
    b=(t/BEAT+ph)%1; return abs(math.sin(math.pi*b)),.10*math.exp(-b*9)-.03*math.sin(math.pi*b)
def zq(c,who,x,y,z,s=1.,sd=0,**o): # 转着跳，每人快慢方向不一样，落地都在拍子上
    r=np.random.RandomState(sd*7+3); d=1 if sd%2 else -1; h,q=tiao(c.T,0 if sd%3 else .5); a=d*c.T/BEAT*math.pi*(1. if sd%4 else .75)+r.uniform(0,6.28); zhuan(c,who,x,y,z,a,s,hop=.34*h*s,sq=q,rot=.10*math.sin(a),**o)
def zpz(c,x,y,z,s=1.,gd=None): # 紫衣那位：转得最起劲
    h,q=tiao(c.T,0); a=c.T/BEAT*math.pi; quan(c,x,(gd if gd is not None else max(0,y-.22)),z,(.50+.14*h)*s,a); zhuan(c,'zipi',x,y,z,a,s,ghost=False,h=560,op=1.,hop=.42*h*s,sq=q)
def dja(c,x,y,z,s,**o): # 神君打碟：两手一直没停，搓、推、点，头跟着拍子
    b=c.T/BEAT; f=b%1; bar=int(b)%8; k=math.sin(b*2*math.pi); up=bar in(3,7); u_=math.sin(math.pi*f); nod=math.exp(-f*5)
    aR=-1.02+.20*k; aL=1.02+.20*math.sin(b*4*math.pi+.6); eR,eL=.1+.22*k,-.1-.2*math.sin(b*4*math.pi)
    if up and bar==3: aR=-1.02-1.55*u_; eR=.1-.35*u_
    if up and bar==7: aL=1.02+1.55*u_; eL=-.1+.35*u_
    c.M(o.pop('who','dayan'),x,z,**dict(dict(y=y+.035*u_*s,size=s,snap=1,contact=0,nosh=1,eyes='none',mouth='grin' if up else 'smile',look=(0,3),armR=aR,eR=eR,armL=aL,eL=eL,stR=1.32+.10*k,stL=1.32-.10*k,tilt=.13*math.sin(b*math.pi)+.05*nod,lean=.05*math.sin(b*math.pi+.5),hy=7*nod),**o))
def pandeng(c,x,y,z): # 盘面上转的光，一搓就抖
    b=c.T/BEAT
    def f(F,J):
        for s,w in ((-1,2.2*b+.7*math.sin(b*2*math.pi)),(1,-1.8*b+.8*math.sin(b*4*math.pi))):
            for q in (0,math.pi): F.rib([J(x+s*.98+.43*math.cos(a),y+.07,z+.43*math.sin(a))[0] for a in np.linspace(w+q,w+q+1.0,16)],9,(255,250,190),.75,ta=.6,tb=.05)
            F.glow(*J(x+s*.98,y+.05,z)[0],60+36*math.exp(-(b%1)*5),(255,220,110),.35)
    c.F(f)
def dengzhu(c,a=1.): # 光柱踩着拍子左右摆
    b=c.T/BEAT; g=.55+.75*math.exp(-(b%1)*3.2)
    def f(V):
        im=np.zeros((270,480,3),F32)
        for i,(x0,q,col) in enumerate(((60,.30,(255,120,220)),(130,.12,(255,230,90)),(350,-.12,(255,230,90)),(420,-.30,(255,120,220)),(240,-.45,(120,160,255)),(240,.45,(120,160,255)))):
            q=q+.34*math.sin(b*math.pi/2+i*1.7); m=np.zeros((270,480),F32); cv2.fillConvexPoly(m,np.array([[x0-3,262],[x0+3,262],[x0+q*430+26,-10],[x0+q*430-26,-10]],np.int32),1.); m=cv2.GaussianBlur(m,(0,0),4)*np.linspace(.35,1,270,dtype=F32)[:,None]; im+=m[...,None]*np.array(col,F32)*.17*g*a
        V.out[:]=cv2.add(V.out,cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8))
    c.post(f)
def ye2(c,seed=0): # 雷夜，闪电一阵一阵
    for i,(x,y,z,w,o) in enumerate(((-30,15,60,34,.95),(2,19,64,42,.95),(32,15,60,34,.95),(-14,20,56,30,.9),(18,21,57,32,.9),(-40,8,66,30,.8),(42,8,66,30,.8))): yunb(c,x+.5*math.sin(c.T*.4+i),y,z,w,i,o,(.26,.18,.20))
    b=int(c.T/BEAT/2)+seed
    for i,(x,y,w,h,k,sd) in enumerate(((-15,3,15,24,'c',5),(17,2,13,25,'d',12),(33,4,10,20,'e',21))):
        u=(c.T/BEAT/2)%1; op=max(.0,1-u*1.6) if (b+i)%3!=1 else .0
        if op>.05: c.w.bill(dian(k,700,1000,sd),x,55,w,h,c.cam,y=y,fl=36,L=(1.,0),out=c.out,key=.2,op=op)
def taizi(c,x,y,z,L=2.7,side=-1): # 蒙眼布的两条带子
    ribbon(c,x,y,z,L,.6,round(.35+c.T,2),.24,side); ribbon(c,x,y-.04,z+.01,L*.86,2.6,round(.8+c.T,2),.22,side)
# ---------- 出场卡接进片子 ----------
KAS=[]
def card(P,g,d,hand=None): # 从 g 秒开始盖住 d 秒，底下是 g 那一刻定住的画面
    KAS.append((ka.Ka(P,dict(gun=g+.02,men=g+.42,zhuan=g+.62,ban=g+.82,jian=(g+.98,g+1.40,g+1.72,g+2.04),tui=g+d-.42),int(os.environ.get('KSPP','16'))),g,d,hand))
def shou(col,col2,tr): # 一只手，从右边伸进来推
    return f'<defs><radialGradient id="a" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fbf1e2"/><stop offset="1" stop-color="#dcb98f"/></radialGradient><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{col2}"/><stop offset="1" stop-color="{col}"/></linearGradient></defs><path d="M250 150L1100 60V480L250 400Z" fill="url(#s)"/><path d="M210 136L330 118V432L210 414Z" fill="{tr}"/><circle cx="150" cy="270" r="142" fill="url(#a)"/><path d="M40 210q-30 60 4 124M70 180q60 -26 110 4" stroke="#c9a07a" stroke-width="10" fill="none" stroke-linecap="round"/>'
def ruka(mod): # run 之前叫一次
    f0=lib6.frame; keep={}
    def fr(t):
        K=next((k for k in KAS if k[1]<=t<k[1]+k[2]-.001),None)
        if K is None: return f0(t)
        A,g,d,hand=K
        if keep.get('g')!=g: C_0=list(CUES); CUES[:]=[]; tw=lib6.TWIN[0]; lib6.TWIN[0]=None; keep['z']=f0(g).copy(); lib6.TWIN[0]=tw; CUES[:]=C_0; keep['g']=g
        u=t-g; b=keep['z'].astype(F32); m=b.mean(2,keepdims=True); k=.32*min(1,u*7)*min(1,max(0,(g+d-t)*8)); b=(b*(1-k)+m*k)*(1-.4*k); fl=max(0,1-u*9)*.55; b=b*(1-fl)+255*fl; V=kit.V; V.out[:]=A.draw(t,b)
        if hand:
            v=t-(g+d-.80)
            if v>0: x=960+A.pos(t)[0]*190+ka.RO*190; ov(V,_svg('shou'+hand[0],1100,560,shou(*hand)),x+900*(1-eo(v/.26))-40-26*osc_(v-.2,20,4),240)
        if lib6.TWIN[0] is not None: lib6.TWIN[0].stdin.write(V.out.tobytes())
        q=next((x[2] for x in CUES if x[0]<=t<x[1]),''); q and V.put(*V.text('cue',q)); return V.out
    lib6.frame=fr
def mingzi(c,t,col,x,y,z,s=52): # 手写名字加小箭头，跟着人走
    X,Y=proj(c.cam,x,y,z)
    if -300<X<2200: im=_svg('mz'+t+str(s),len(t)*s*2+60,s*3,''.join(f'<text transform="translate({len(t)*s+30+(i-(len(t)-1)/2)*s} {s*1.25+(-6 if i%2 else 5)}) rotate({(-7,6,-4,8)[i%4]})" font-family="Noto Sans CJK SC" font-weight="900" font-size="{s}" text-anchor="middle" fill="{col}" stroke="#1d1a24" stroke-width="{s*.2:.0f}" paint-order="stroke" stroke-linejoin="round">{ch}</text>' for i,ch in enumerate(t))+''.join(f'<path d="M{len(t)*s+30} {s*1.6}v{s*.8}m{-s*.28} {-s*.3}l{s*.28} {s*.3}l{s*.28} {-s*.3}" stroke="{k}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for k,w in (('#1d1a24',16),(col,8)))); c.post(lambda V:ov(V,im,X-im.shape[1]/2,Y-im.shape[0]+4*math.sin(c.T*5)))
def saozhou(c,u): # 扫帚从右往左扫过去，后面跟着灰。u 0~1
    if u<=0: return
    x=2300-3300*u
    def f(V):
        for i in range(9): k=real._cloud(i%4).astype(F32); s=2.2+.3*(i%3); q=cv2.resize(k,None,fx=s,fy=s); q=q*np.array([.80,.90,.96,1.],F32); ov(V,q,x+120+i*230,60+(i*337)%760,1.)
        im=_svg('sz',900,1300,'<g transform="rotate(24 450 650)"><rect x="420" y="-300" width="58" height="1000" rx="26" fill="#b98a4c"/><rect x="430" y="-300" width="14" height="1000" fill="#e2b878"/><path d="M380 660H520L700 1200Q450 1290 200 1200Z" fill="#c99a4a"/>'+''.join(f'<path d="M{392+i*9} 670L{215+i*34} {1200+14*math.sin(i*2.2):.0f}" stroke="{("#8a5a24","#e8c27a","#a8742c")[i%3]}" stroke-width="9"/>' for i in range(15))+'<rect x="372" y="640" width="156" height="60" rx="12" fill="#8a2f22"/></g>'); ov(V,im,x-450,-60)
    c.post(f)
def runf(mod): kit.SH.sort(key=lambda s:s['t0']); run_(mod)
def run_(mod):
    import leng
    a=sys.argv[1]; i0=leng.kit3.install
    def ins(*q): r=i0(*q); return r
    f=real.install
    def inst(m): f(m); ruka(m); leng.frame=lib6.frame
    real.install=inst; leng.run(mod)
from riyue import _soft
__all__=[n for n in list(globals()) if not n.startswith('__') and n!='_']
