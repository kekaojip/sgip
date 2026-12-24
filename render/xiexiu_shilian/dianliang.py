# -*- coding: utf-8 -*-
"""手机没电、滴一滴风油精充满电（12 月 24 日他想的收尾）。mei(c,u) 第一视角：弹 1%、黑屏；chong(c,u) 第一视角：瓶子倒进来，滴一滴，电量涨满，牌桌亮起来"""
import math,numpy as np,cv2
from leng import *
from leng import _svg,_svgn
from chuanyue import T2,BOT
import shouji as J_
from shouji import _shell,_hands,_ui,_dim,_e,_pz,PX_,PY_,PW_,PH_
def _bg(c): c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(V.out,(480,270)),(0,0),7),(1920,1080)),alpha=.55)))
def _hei(a=1.): return f'<rect x="{PX_}" y="{PY_}" width="{PW_}" height="{PH_}" rx="40" fill="#07090b" opacity="{a}"/><path d="M{PX_+60} {PY_+PH_-40}L{PX_+520} {PY_+40}H{PX_+760}L{PX_+300} {PY_+PH_-40}Z" fill="#ffffff" opacity="{.05*a}"/>'
def _dianchi(p,col,op=1.): # 大电池，p 0~1
    w=max(46,int(592*p)); return f'<g opacity="{op}"><rect x="640" y="360" width="640" height="280" rx="52" fill="none" stroke="#e9eef2" stroke-width="20"/><rect x="1290" y="446" width="38" height="108" rx="16" fill="#e9eef2"/><rect x="664" y="384" width="{w}" height="232" rx="22" fill="{col}"/></g>'
def _tools(c):
    sw=(5*math.sin(c.T*1.7),4*math.sin(c.T*2.3)); return sw,(lambda k,b,a=1.,z=1.,cx=960,cy=520:c.post(lambda V:_pz(V,_svg(k,1920,1080,b),a,z,cx,cy,sw)))
def mei(c,u): # 0 弹出来；.95 黑屏
    _bg(c); sw,P=_tools(c); P('jishen',_shell()); pop=lambda t0:(1+.35*math.exp(-(u-t0)*13)*math.cos((u-t0)*22)) if u>t0 else 0
    if u<.95:
        P('ui0',_ui('0')); P('dim55',_dim()); b='<rect x="560" y="290" width="800" height="440" rx="44" fill="#fffaf0"/>'+f'<g transform="translate(338 200) scale(.42)" >{_dianchi(.05,"#e0402c").replace("#e9eef2","#3a4148")}</g>'+T2(960,440,84,'电量 1%','#e0402c','start')+T2(960,610,66,'手机即将关机','#3a2c2c')+T2(960,685,38,'排队这么久，充电宝都没带？','#a8a29a'); P('mei',b,1.,pop(.02))
    else:
        v=u-.95; P('hei',_hei()); k=max(0,1-v/.16)
        if k>0: c.post(lambda V:cv2.rectangle(V.out,(int(960-760*k),int(520-5-60*k*k)),(int(960+760*k),int(520+5+60*k*k)),(245,250,250),-1))
        if v>.35 and (v-.35)%.5<.32: P('kong',_dianchi(.03,'#e0402c'))
    c.post(lambda V:ov(V,_svgn(1920,1080,_shell()[:_shell().index('<rect')]+_hands()),sw[0],sw[1]))
_G='<defs><linearGradient id="v" x1="0" x2="1"><stop offset="0" stop-color="#0f5a34"/><stop offset=".22" stop-color="#4fd18a"/><stop offset=".55" stop-color="#17874c"/><stop offset="1" stop-color="#0a4226"/></linearGradient></defs>'
def _ping(): # 风油精，盖子拧掉了，瓶口朝下斜着；手捏着瓶身
    lab='<rect x="106" y="420" width="288" height="236" fill="#fdfbf0"/><rect x="106" y="420" width="288" height="44" fill="#d8402e"/><rect x="106" y="612" width="288" height="44" fill="#d8402e"/>'+T2(250,570,88,'风油精','#14663a',fam='Noto Serif CJK SC')
    b=f'<g transform="translate(250 230) rotate(152) translate(-250 -230)"><path d="M196 200H304V262Q400 290 400 372V690Q400 756 334 756H166Q100 756 100 690V372Q100 290 196 262Z" fill="url(#v)"/>{lab}<rect x="186" y="178" width="128" height="34" rx="12" fill="#e9efe9"/></g>'
    return _G+b
def _shou2(): return _shell()[:_shell().index('<rect')]+'<g transform="translate(-249 -73)"><path d="M560 -260L700 -40L470 60L330 -120Z" fill="url(#sl)"/><path d="M690 -50L712 10L506 104L470 44Z" fill="#dfe8ea"/><circle cx="560" cy="70" r="96" fill="url(#hd)"/></g>'
DI=.62 # 这一刻滴到屏幕上
def chong(c,u):
    _bg(c); sw,P=_tools(c); P('jishen',_shell()); P('hei',_hei()); f=u-DI; lit=f-1.42
    if lit>0: P('ui3000',_ui('3000'),min(1,lit*8)); 
    if f<1.42:
        p=.03 if f<.12 else min(1.,.03+.97*ease(min(1,(f-.12)/.95))); n=round(p*100) if f>.12 else 0; q=round(p*37)/37
        if f>.12 or (u%.5)<.32: P('dc%.3f'%q+('g' if f>.12 else ''),_dianchi(q,'#e0402c' if f<.12 else '#3fcf74'))
        if f>.12: P('n%d'%n,T2(960,800,120,f'{n}%','#c9ffd9')); 
        if n>=100: P('man',T2(960,280,104,'满电','#ffe07a',fam='Noto Serif CJK SC',ex=_e(1,'#1c5a34',22)),1.,1+.35*math.exp(-(f-1.07)*13))
    if lit>.18: k=lit-.18; P('jiao',f'<g transform="translate(-900 120)"><path d="M1330 480q0 -96 110 -96h170q110 0 110 96t-110 96h-140l-70 62l8 -66q-78 -14 -78 -92Z" fill="#fffaf0" stroke="#7a2d12" stroke-width="10"/>'+T2(1525,512,88,'叫地主','#c8372a',fam='Noto Serif CJK SC')+'</g>',1.,1+.4*math.exp(-k*12)*math.cos(k*20),625,600)
    if 0<f<.7: # 滴下去那一下的绿圈
        for i in range(3):
            r=(f-.08*i)*900
            if r>0: c.post(lambda V,r=r,i=i:ov(V,_quan(int(r)//12*12,max(0,1-f/.7)*(1-.25*i)),0,0))
    if 0<lit<.3: c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1,np.full_like(V.out,(235,255,240)),.55*(1-lit/.3),0)))
    c.post(lambda V:ov(V,_svgn(1920,1080,_shell()[:_shell().index('<rect')]+J_hands1()),sw[0],sw[1]))
    k=ease(min(1,u/.34))*(1-ease(min(1,max(0,(f-.30)/.35)))) # 瓶子从上面探进来，滴完收走
    if k>.01:
        im=_svg('pingd',1000,1100,'<g transform="translate(300 420)">'+_ping()+_shou2()+'</g>'); y=-560*(1-k); s=.82
        c.post(lambda V:ov(V,cv2.warpAffine(im,np.float32([[s,0,520],[0,s,-240+y]]),(1920,1080),flags=cv2.INTER_AREA),0,0))
    if .36<u<DI+.02: g=(u-.36)/(DI-.36); Y=350+160*g*g; q=_svg('dd',80,110,'<path d="M40 4Q74 60 66 78Q56 104 40 104Q24 104 14 78Q6 60 40 4Z" fill="#35c27a" stroke="#0f5a34" stroke-width="4"/><ellipse cx="30" cy="72" rx="7" ry="13" fill="#d9ffe8"/>'); c.post(lambda V:ov(V,q,945,Y-55))
def _quan(r,a): return _svg(f'q{r}{a:.1f}',1920,1080,f'<ellipse cx="985" cy="510" rx="{r}" ry="{r*.62:.0f}" fill="none" stroke="#7dffb4" stroke-width="{max(3,26-r//34)}" opacity="{a:.1f}"/>')
def J_hands1(): h=_hands(); i=h.index('<g',5); return h # 两只手还搭着
def dianshou(c,x,y,s): # 手里举着的风油精（站着那镜用）
    from chuanyue import oil; oil(c,x,y,s)
if __name__=='__main__': pass
