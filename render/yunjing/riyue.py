# -*- coding: utf-8 -*-
"""日月交班：太阳和月亮是两颗有脸的立体圆球，在真的仙山云海里，山能挡住他们。整片天是一把折扇，开合一次换一段时辰"""
import math,numpy as np,cv2
import people,soft,world,leng
from leng import *
from leng import _svg,_svgn,_big,_tucao
from chuanyue import T2
ZF=lambda z:(z+3.)/33. # 所有位置大小都按 30 米远来写，推远了等比放大，画面不变，只是跑到山后面去
# ---------- 太阳、月亮：只有一颗球，没有身子（用户定的），手是两只飘着的小圆球 ----------
GL=((-.35,.75,.62),(.80,.84,.88),(.26,.27,.27),(.10,.14,.18)) # 光从左上来，暗面偏暖
def _cap(f): return f'<path d="M-41 -17C-38 -58 2 -74 30 -62C54 -52 66 -30 62 -4C54 -20 44 -28 38 -28Q42 -22 41 -17Q0 -40 -41 -17Z" fill="{f}"/><path d="M-30 -40Q-12 -60 16 -58" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".45"/><path d="M-43 -13Q0 -40 43 -13L40 -4Q0 -29 -40 -4Z" fill="#fff6e6"/><circle cx="62" cy="1" r="8.5" fill="#fff6e6"/>'
def _qiu(who,lv,kind,cap,tie,spin): # 一颗会发光的立体球加上脸；返回 (预乘图, 边长/半径)
    sc=3.2; W=int(460*sc); cc=230*sc; KK=300/185*sc; R=41*KK; O=lambda x,y,r,f,o=1:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" opacity="{o}"/>'
    if who=='ri':
        ray=''.join('<path d="M{:.2f} {:.2f}Q{:.2f} {:.2f} {:.2f} {:.2f}Q{:.2f} {:.2f} {:.2f} {:.2f}Z" fill="{}"/>'.format(*[v for d,r in ((-.17,38),(-.10,51),(0,60+5*(i%2)),(.10,51),(.17,38)) for v in (math.cos(a+d)*r,math.sin(a+d)*r)],('#ffb431','#ff962a')[i%2]) for i,a in enumerate(np.linspace(0,2*math.pi,17)[:-1]+spin))
        b=ray+O(0,0,41.5,'#ffd84e')+'<path d="M-27 -21Q-11 -35 11 -33" stroke="#fff8d8" stroke-width="4.5" fill="none" stroke-linecap="round" opacity=".85"/>'
    else: b=O(0,0,41.5,'#fbf4d6')+''.join(O(x,y,r,'#e2d8b2',.85) for x,y,r in ((-25,-13,5),(27,21,6.5),(-17,28,3.6),(31,-13,3.4)))+'<path d="M-27 -21Q-11 -35 11 -33" stroke="#ffffff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>'
    if tie: b='<path d="M-6 38H8L5 48H-3Z" fill="#b52e22"/><path d="M-3 47H5L10 70L1 79L-8 70Z" fill="#dc4636"/><path d="M-12 36L1 44L-10 50Z" fill="#fbf7ee"/><path d="M14 36L1 44L12 50Z" fill="#fbf7ee"/>'+b
    if cap: b+=_cap('#6f8fd0' if who=='ri' else '#5a64ac')
    q=_svgn(W,W,f'<g transform="translate({cc:.1f} {cc:.1f}) scale({KK:.4f})">{b}</g>')/255.; q=soft.relight(q.astype(np.float32),(cc,cc,R),W/520.,*GL)*255.
    f=leng._tface(lv/4,kind); f=f.replace('#bfe8f8','#cdeeff'); e=_svgn(W,W,f'<g transform="translate({cc+R*.035:.1f} {cc:.1f}) scale({R/100:.4f})"><ellipse cx="-62" cy="30" rx="15" ry="10" fill="#ff8a5c" opacity=".5"/><ellipse cx="84" cy="28" rx="13" ry="10" fill="#ff8a5c" opacity=".5"/>{f}</g>'); return q*(1-e[...,3:]/255)+e,W/R
# ---------- 把一个大人物放到山后面 ----------
def _far(c,x,z,y,w): f=ZF(z); return x*f,c.cam[1]+(y-c.cam[1])*f,w*f
def ren(c,who,x,z,y,R,kind,o=.5,cap=False,tie=False,rot=0.,op=1.,spin=0.,key=0.): # 球心 (x,y)，半径 R 米
    x,y,R=_far(c,x,z,y,R); lv=int(round(max(0,min(1,o))*4)); sp=round(spin*40)/40%(math.pi/8) if who=='ri' else 0.; k=('qiu',who,lv,kind,cap,tie,round(sp,3))
    if k not in _big: im,f=_qiu(who,lv,kind,cap,tie,sp); im=cv2.resize(im,None,fx=.68,fy=.68,interpolation=cv2.INTER_AREA); _big[k]=(world.reg('qiu%d'%len(_big),np.clip(im,0,255).astype(np.uint8)),f)
    t,f=_big[k]; w=R*f; c.w.bill(t,x,z,w,w,c.cam,y=y-w/2,fl=36,L=(1.,0),out=c.out,op=op,rot=rot,piv=(0,w/2),key=key)
def shou(c,who,x,z,y,r,key=-.7,rot=0.): # 飘着的小圆手
    x,y,r=_far(c,x,z,y,r); a,b,d=(('#fff3bd','#ffd45a','#e08a2a') if who=='ri' else ('#ffffff','#f3ecd0','#b9ae8c')); g=f'<defs><radialGradient id="h" cx=".36" cy=".30" r=".8"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{d}"/></radialGradient></defs><circle cx="128" cy="128" r="112" fill="url(#h)"/><path d="M96 158q30 16 62 2" stroke="{d}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    c.w.bill(_soft('shou'+who,256,256,g),x,z,2.3*r,2.3*r,c.cam,y=y-1.15*r,fl=36,L=(1.,0),out=c.out,key=key,rot=rot,piv=(0,1.15*r))
def _soft(k,w,h,body): # 注册一张软边贴图
    if k not in _big: im=_svgn(w,h,body); _big[k]=world.reg(k,np.clip(im,0,255).astype(np.uint8))
    return _big[k]
def guang(c,x,z,y,s,col='#ffe08a',a=.8): # 身后的光晕
    x,y,s=_far(c,x,z,y,s)
    c.w.bill(_soft('gw'+col,512,512,f'<defs><radialGradient id="g"><stop offset="0" stop-color="{col}" stop-opacity=".95"/><stop offset=".35" stop-color="{col}" stop-opacity=".55"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs><circle cx="256" cy="256" r="256" fill="url(#g)"/>'),x,z+2.,s,s,c.cam,y=y-s/2,fl=36,L=(1.,0),out=c.out,op=a,key=.1)
def yun(c,x,z,y,w,seed=1,op=1.,tone=('#ffffff','#b9c9dc')): # 能坐人的一朵厚云：一团团圆，上亮下暗，边是软的
    x,y,w=_far(c,x,z,y,w)
    r=np.random.RandomState(seed); L=[(120+i*62+r.uniform(-12,12),250-70*math.sin((i+.5)/9*math.pi)+r.uniform(-14,14),62+42*math.sin((i+.5)/9*math.pi)+r.uniform(-6,10)) for i in range(9)]+[(150+i*95,290,62) for i in range(5)]
    b=f'<defs><radialGradient id="g" cx=".42" cy=".28" r=".78"><stop offset="0" stop-color="{tone[0]}"/><stop offset=".55" stop-color="{tone[0]}"/><stop offset="1" stop-color="{tone[1]}"/></radialGradient><filter id="f" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="4" seed="{seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="34"/><feGaussianBlur stdDeviation="3.2"/></filter></defs><g filter="url(#f)">'+''.join(f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{R:.0f}" fill="url(#g)"/>' for X,Y,R in sorted(L,key=lambda a:a[1]))+'</g>'
    c.w.bill(_soft('yun%d%s'%(seed,tone[1]),740,400,b),x,z,w,w*400/740,c.cam,y=y,fl=36,L=(1.,0),out=c.out,op=op,key=-.1)
def yu(c,x,z,y,w,rot=0.): # 被摸的鱼，圆滚滚的，很享受
    x,y,w=_far(c,x,z,y,w)
    b='<defs><radialGradient id="b" cx=".42" cy=".25" r=".85"><stop offset="0" stop-color="#a8e4f6"/><stop offset=".5" stop-color="#5fb8dc"/><stop offset="1" stop-color="#2f7ea8"/></radialGradient></defs><path d="M388 150L500 60Q470 150 500 240Z" fill="#3f93bc"/><path d="M200 60Q260 -6 330 70Z" fill="#3f93bc"/><path d="M30 156Q90 40 250 44Q380 52 420 150Q360 256 220 260Q84 258 30 156Z" fill="url(#b)"/><path d="M44 176Q130 250 240 238Q350 228 408 164Q360 256 220 260Q96 258 44 176Z" fill="#e6f7fc"/><path d="M104 128q20 -22 42 0" stroke="#1f3f52" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M44 170q18 16 40 4" stroke="#1f3f52" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="146" cy="166" rx="22" ry="13" fill="#ff9a8a" opacity=".75"/>'+''.join(f'<path d="M{x_} 110q24 22 0 44" stroke="#3f93bc" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>' for x_ in (226,276,326))
    c.w.bill(_soft('yu',512,300,b),x,z,w,w*300/512,c.cam,y=y,fl=36,L=(1.02,0),out=c.out,rot=rot,piv=(0,w*.2),key=-.5)
def pai_(c,k,x,z,y,w,l1,l2=None,bg='#c8372a',fg='#fff3d0',rot=0.): # 小牌子
    x,y,w=_far(c,x,z,y,w)
    b=f'<rect x="8" y="8" width="384" height="184" rx="18" fill="#7a1f16"/><rect x="8" y="4" width="384" height="180" rx="18" fill="{bg}"/><rect x="22" y="18" width="356" height="152" rx="10" fill="none" stroke="#ffd98a" stroke-width="6"/>'+T2(200,128 if not l2 else 92,96 if not l2 else 70,l1,fg)+(T2(200,162,66,l2,fg) if l2 else '')
    c.w.bill(_soft('pai'+k,400,200,b),x,z,w,w/2,c.cam,y=y,fl=36,L=(1.,0),out=c.out,rot=rot,key=-.55)
def zzz(c,x,z,y,t0=0.,s=1.): # 往上飘的 Z
    x,y,s=_far(c,x,z,y,s)
    for i in range(3):
        q=((c.t-t0)*.55+i/3)%1; b=_soft('zz',128,128,T2(64,104,120,'Z','#ffffff',ex='stroke="#5a64ac" stroke-width="18" paint-order="stroke" stroke-linejoin="round"')); w=(.7+1.0*q)*s; c.w.bill(b,x+1.5*q*s+.3*math.sin(q*6)*s,z,w,w,c.cam,y=y+3.2*q*s,fl=36,L=(1.,0),out=c.out,op=math.sin(math.pi*q),key=-.6)
# ---------- 折扇 ----------
FN=30; CX,CY,R0,R1=960,1290,250,1640; _pol=None
def fan(under,new,th): # under 原来的画面，new 画在扇面上，th 0 合上 → 1 全开。扇面真的一折一折展开，画跟着挤
    global _pol
    if _pol is None: y,x=np.mgrid[0:1080,0:1920].astype(np.float32); dx,dy=x-CX,CY-y; _pol=(np.hypot(dx,dy),np.arctan2(dy,dx))
    if th<=.004: return under.copy()
    if th>=.996: return new.copy()
    V=under.astype(np.float32); r,a=_pol; O=math.pi*th; inn=(a<=O)&(a>=0); src=np.clip(a/th,0,math.pi); q=cv2.remap(new.astype(np.float32),(CX+r*np.cos(src)).astype(np.float32),(CY-r*np.sin(src)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    tri=np.abs((src/math.pi*FN%1)*2-1); z=.05+.55*(1-th)**.8; q*=(1-z*tri+.28*z*(1-tri))[...,None]*(1-.4*np.exp(-((O-a)*r/70)**2)*(a<=O))[...,None]; w=np.clip((R0+70-r)/3,0,1)[...,None]; q=q*(1-w)+np.array((62,92,140),np.float32)*(.72+.28*tri)[...,None]*w; al=(np.clip((O-a)*r/1.5,0,1)*inn)[...,None]
    V*=(1-np.exp(-np.maximum(0,(a-O)*r)/60)*.5*(a>O)*(r<R1))[...,None]; V=np.clip(V*(1-al)+q*al,0,255).astype(np.uint8)
    c_,s_=math.cos(O),math.sin(O); n=np.array([-s_,-c_]); p0=np.array([CX+60*c_,CY-60*s_]); p1=np.array([CX+R1*c_,CY-R1*s_]); cv2.fillPoly(V,[np.int32([p0+n*15,p1+n*27,p1-n*27,p0-n*15])],(44,74,124),cv2.LINE_AA); cv2.line(V,tuple(np.int32(p0+n*7)),tuple(np.int32(p1+n*13)),(96,142,204),7,cv2.LINE_AA); return V
def install(cuts,years=None): # cuts=[(秒,用几秒,'kai'|'he')…] 换镜头的那一刻用扇子；years=(开始秒,每下几秒,白天取哪一秒,晚上取哪一秒,[字…]) 连翻几年
    import lib6
    f0=lib6.frame; keep={}
    def get(t): k=round(t,3); keep[k]=keep[k] if k in keep else f0(t).copy(); return keep[k]
    def frame(t):
        if years and years[0]<=t<years[0]+years[1]*2*len(years[4]):
            a,seg,td,tn,w=years; v=(t-a)/seg; i=int(v); f=v-i; V=fan(get(tn),get(td),f if i%2==0 else 1-f); ov(_W(V),_svg('nian%d'%(i//2),1920,1080,T2(960,650,300,w[i//2],'#ffffff',fam='Noto Serif CJK SC',ex='stroke="#7a2d12" stroke-width="40" paint-order="stroke" stroke-linejoin="round"')),0,0); return V
        for a,d,how in cuts:
            if a<=t<a+d: old=get(a-.04); new=f0(t).copy(); q=ease((t-a)/d); return fan(old,new,q) if how=='kai' else fan(new,old,1-q)
        return f0(t)
    lib6.frame=frame
class _W: # 让 ov 能往一张普通图上贴
    def __init__(s,o): s.out=o
