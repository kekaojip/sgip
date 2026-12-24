# -*- coding: utf-8 -*-
"""韩立的手机：斗掌门、输光、看广告领灵石；还有凑过来看的一群脸"""
import math,numpy as np,cv2
import people,leng
from leng import *
from leng import _svg,_big,_svgn
from chuanyue import T2,QUE
from huafeng import xiao,_cardx
PX_,PY_,PW_,PH_=170,70,1580,900 # 手机屏幕在画面里的位置
_e=lambda s,c='#7a2d12',w=14:f'stroke="{c}" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"'
def _shell(): # 机身和两只手：蓝绿袖子是韩立的
    s='<defs><linearGradient id="ph" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#4a4f58"/><stop offset=".5" stop-color="#1d2026"/><stop offset="1" stop-color="#0c0d10"/></linearGradient><radialGradient id="hd" cx=".38" cy=".30" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#fbf1e2"/><stop offset="1" stop-color="#e2c4a2"/></radialGradient><linearGradient id="sl" x1="0" x2="1"><stop offset="0" stop-color="#2d5468"/><stop offset="1" stop-color="#5d8da2"/></linearGradient></defs>'
    s+=f'<rect x="{PX_-58}" y="{PY_-34}" width="{PW_+116}" height="{PH_+68}" rx="78" fill="url(#ph)"/><rect x="{PX_-52}" y="{PY_-28}" width="{PW_+104}" height="{PH_+56}" rx="72" fill="none" stroke="#7d8590" stroke-width="3" opacity=".7"/><circle cx="{PX_-28}" cy="540" r="9" fill="#0a0b0d" stroke="#3a4048" stroke-width="3"/>'
    return s
def _hands(dx=0.,dy=0.): # 拇指搭在屏幕边上；右手可以挪过去点按钮
    h=lambda x,y,m,r=92:f'<g transform="translate({x:.0f} {y:.0f}) scale({m} 1)"><path d="M-300 250L-40 40L40 150L-150 420Z" fill="url(#sl)"/><path d="M-60 20L20 120L-20 160L-100 56Z" fill="#dfe8ea"/><circle r="{r}" fill="url(#hd)"/><path d="M-10 26q26 14 52 0" stroke="#c9a684" stroke-width="7" fill="none" stroke-linecap="round"/></g>'
    return h(116,800,1)+h(1804+dx,800+dy,-1)
def _ui(ling): # 斗掌门的牌桌
    X,Y,W,H=PX_,PY_,PW_,PH_; s=f'<defs><linearGradient id="tk" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3fa58f"/><stop offset="1" stop-color="#1f6f66"/></linearGradient><clipPath id="sc"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="40"/></clipPath></defs><g clip-path="url(#sc)"><rect x="{X}" y="{Y}" width="{W}" height="{H}" fill="url(#tk)"/><ellipse cx="960" cy="640" rx="700" ry="250" fill="#c98f4c"/><ellipse cx="960" cy="620" rx="672" ry="230" fill="#e2b06a"/>'
    s+=T2(960,186,86,'欢乐斗掌门','#ffe07a',fam='Noto Serif CJK SC',ex=_e(1,'#7a2d12',18))
    for x,n,t,k,c in ((300,'盖章很累','章',2,'#c8372a'),(1620,'闭关勿扰','闭',1,'#6a4a94')): s+=f'<circle cx="{x}" cy="300" r="72" fill="#fff6dc"/><circle cx="{x}" cy="300" r="62" fill="{c}"/>'+T2(x,328,76,t,'#fff6dc',fam='Noto Serif CJK SC')+f'<rect x="{x-104}" y="386" width="208" height="52" rx="26" fill="#0b3f3acc"/>'+T2(x,424,34,n,'#ffffff')+T2(x,476,30,f'剩 {k} 张','#ffe07a')
    for i,(a,b) in enumerate((('A','♠'),('A','♥'),('A','♣'),('A','♦'))): s+=f'<g transform="translate({800+i*74} 440) scale(1.25)">'+_cardx(0,0,a,b)+'</g>'
    s+=f'<rect x="{X+36}" y="{Y+H-84}" width="290" height="60" rx="30" fill="#0b3f3acc"/>'+T2(X+180,Y+H-42,38,f'灵石 {ling}','#ffe07a')
    L=(('K','♣'),('Q','♦'),('J','♥'),('J','♣'),('10','♠'),('10','♦'),('9','♥'),('8','♦'),('7','♠'),('7','♣'),('6','♣'),('5','♠'),('5','♥'),('4','♥'),('4','♣'),('3','♠'),('3','♦'))
    for i,(a,b) in enumerate(L): s+=f'<g transform="translate({560+i*50} 744) scale(1.42)">'+_cardx(0,0,a,b)+'</g>'
    return s+'</g>'
def _dim(o=.55): return f'<rect x="{PX_}" y="{PY_}" width="{PW_}" height="{PH_}" rx="40" fill="#0a1a1a" opacity="{o}"/>'
def ping(c,kind,u): # 第一视角看手机。kind: bai 输 / tan 弹窗 / dao 到账又输光
    c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(V.out,(480,270)),(0,0),7),(1920,1080)),alpha=.55)))
    sway=(5*math.sin(c.T*1.7),4*math.sin(c.T*2.3)); P=lambda k,b,a=1.,z=1.,cx=960,cy=520:c.post(lambda V:_pz(V,_svg(k,1920,1080,b),a,z,cx,cy,sway))
    pop=lambda t0:(1+.35*math.exp(-(u-t0)*13)*math.cos((u-t0)*22)) if u>t0 else 0
    ling='3000' if (kind=='bai' and u<.7) or (kind=='dao' and .55<u<1.35) else '0'
    P('jishen',_shell()); P('ui'+ling,_ui(ling)); bad=lambda t0:(P('dim55',_dim(),min(1,(u-t0)*6)),P('bai',T2(960,560,300,'惨败','#e9eef2',fam='Noto Serif CJK SC',ex=_e(1,'#39424c',44))+T2(960,690,84,'-3000 灵石','#ff8a6a',ex=_e(1,'#4a1a10',18)),1.,pop(t0)))
    if kind=='bai' and u>.7: bad(.7)
    if kind=='tan':
        P('dim55',_dim()); b='<rect x="540" y="230" width="840" height="560" rx="44" fill="#fffaf0"/><rect x="540" y="230" width="840" height="120" rx="44" fill="#d8402e"/><rect x="540" y="300" width="840" height="50" fill="#d8402e"/>'+T2(960,316,64,'灵石不足','#fff3d0')+T2(960,470,64,'看一个广告','#3a2c2c')+T2(960,560,80,'领 3000 灵石','#e07a1c')
        P('tan',b,1.,pop(.02)); d=u>1.55; P('btn%d'%d,f'<rect x="{690+8*d}" y="{604+6*d}" width="{540-16*d}" height="{104-10*d}" rx="50" fill="{"#d06a14" if d else "#f08a24"}"/><path d="M800 {634+2*d}L846 {656+1*d}L800 {680}Z" fill="#fff"/>'+T2(1000,676,56,'看广告','#ffffff')+T2(960,764,36,'不了，我去修仙','#a8a29a'),1.,pop(.12))
    if kind=='dao':
        if u<1.35: P('dim30',_dim(.35),min(1,u*6)); P('dao',T2(960,540,220,'+3000','#ffe07a',ex=_e(1,'#a04a10',40))+T2(960,660,80,'灵石已到账','#ffffff',ex=_e(1,'#a04a10',18)),1.,pop(.05))
        else: bad(1.35)
    q=ease(min(1,max(0,(u-.85)/.6))) if kind=='tan' else 0; tp=14*math.sin(min(1,max(0,(u-1.5)/.18))*math.pi) if kind=='tan' else 0
    c.post(lambda V:ov(V,_svgn(1920,1080,_shell()[:_shell().index('<rect')]+_hands(-660*q,-110*q+tp)),sway[0],sway[1]))
def _pz(V,q,a,z,cx,cy,sw):
    if z<=0: return
    M=np.float32([[z,0,cx-z*cx+sw[0]],[0,z,cy-z*cy+sw[1]]]); ov(V,cv2.warpAffine(q,M,(1920,1080),flags=cv2.INTER_LINEAR)*a,0,0)
def shouji(c,x,y,s,t=0.): # 从外面看：韩立两只手横拿手机，背面朝我们，屏幕的光照在脸上
    b='<defs><linearGradient id="p" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#5a616c"/><stop offset=".5" stop-color="#2a2e36"/><stop offset="1" stop-color="#15171b"/></linearGradient><radialGradient id="h" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#f7ead8"/><stop offset="1" stop-color="#ddbd98"/></radialGradient></defs><rect x="90" y="60" width="420" height="210" rx="34" fill="url(#p)"/><rect x="96" y="66" width="408" height="198" rx="30" fill="none" stroke="#8b94a0" stroke-width="3" opacity=".6"/><rect x="120" y="84" width="84" height="84" rx="22" fill="#14161a"/><circle cx="146" cy="110" r="16" fill="#2c3a48" stroke="#6d7884" stroke-width="4"/><circle cx="178" cy="142" r="16" fill="#2c3a48" stroke="#6d7884" stroke-width="4"/>'+'<path d="M290 176q-26 0 -26 -24q0 -24 28 -22q8 -26 38 -22q26 4 26 26q28 0 26 24q-2 18 -24 18Z" fill="none" stroke="#8b94a0" stroke-width="6" opacity=".8"/><circle cx="84" cy="178" r="50" fill="url(#h)"/><circle cx="516" cy="178" r="50" fill="url(#h)"/><path d="M70 196q16 8 32 0M500 196q16 8 32 0" stroke="#c9a684" stroke-width="5" fill="none" stroke-linecap="round"/>'
    q=_svg('sjb',600,330,b); Y=y+4*math.sin(c.T*2.4); M=np.float32([[s,0,x-300*s],[0,s,Y-165*s]]); g=.5+.12*math.sin(c.T*9)
    def f(V):
        if 'sg' not in _big: yy,xx=np.mgrid[0:400,0:600].astype(np.float32); _big['sg']=np.exp(-(((xx-300)/210)**2+((yy-250)/150)**2))[...,None]
        G=cv2.warpAffine(_big['sg'],np.float32([[s*1.1,0,x-330*s],[0,s*1.1,Y-430*s]]),(1920,1080))[...,None]; V.out[:]=np.clip(V.out+G*np.array((110,120,60),np.float32)*g,0,255).astype(np.uint8)
        ov(V,cv2.warpAffine(q,M,(1920,1080),flags=cv2.INTER_AREA),0,0)
    c.post(f)
def wo(c,x,y,s): # 头上筑的鸟窝，等太久了
    b=''.join(f'<path d="M{60+i*9} {150+14*math.sin(i*1.3):.0f}q{60+20*math.sin(i):.0f} {26*math.cos(i*2):.0f} {150+20*math.cos(i*3):.0f} {10*math.sin(i*4):.0f}" stroke="{("#8a5a34","#b07c48","#6b4426","#c79a5e")[i%4]}" stroke-width="{9+i%3*2}" fill="none" stroke-linecap="round"/>' for i in range(20))
    ck='<circle cx="196" cy="98" r="44" fill="#ffd95a"/><circle cx="182" cy="90" r="6" fill="#3a2c2c"/><circle cx="212" cy="90" r="6" fill="#3a2c2c"/><path d="M188 102L206 102L197 116Z" fill="#f08a24"/><path d="M190 54q4 -18 12 -4q6 -14 10 4" stroke="#e8b53a" stroke-width="6" fill="none" stroke-linecap="round"/>'
    q=_svg('wo',400,220,ck+b); c.post(lambda V:ov(V,cv2.warpAffine(q,np.float32([[s,0,x-196*s],[0,s,y-170*s]]),(1920,1080),flags=cv2.INTER_AREA),0,0))
def pai2(c,x,y,s,price): # 大妈的价牌，每次出现都涨
    b='<path d="M150 180V520" stroke="#7a4a28" stroke-width="22" stroke-linecap="round"/><rect x="14" y="14" width="272" height="190" rx="12" fill="#c98f4c"/><rect x="14" y="14" width="272" height="180" rx="12" fill="#dda55e" stroke="#8a5a34" stroke-width="8"/>'+T2(150,92,66,'板凳','#4a2412',fam='Noto Serif CJK SC')+T2(150,166,60,price,'#c0301e',fam='Noto Serif CJK SC')
    q=_svg('pj'+price,300,540,b); c.post(lambda V:ov(V,cv2.warpAffine(q,np.float32([[s,0,x-150*s],[0,s,y]]),(1920,1080),flags=cv2.INTER_AREA),0,0))
def _ban(im,k,h): # 后排只露头和肩，往下淡掉，免得露着脚悬在半空
    k=('ban',)+k
    if k not in _big: r=h*HR_; cy=im.shape[0]*(366-219)/430; y=np.arange(im.shape[0],dtype=np.float32); _big[k]=im.astype(np.float32)*np.clip((cy+2.5*r-y)/(1.0*r),0,1)[:,None,None]
    return _big[k]
def kanke(c,u): # 广告背后：一颗颗脑袋凑过来，谁都不出声。左边和下面留给素材
    c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(V.out,(480,270)),(0,0),5),(1920,1080)),alpha=.62)))
    L=[('cy3',1560,330,150,6.2),('cy2',860,250,150,4.8),('cy4',1180,215,140,7.6),('cy6',625,320,135,9.0),('cy1',1800,480,165,8.4),('dama',1610,600,200,3.4),('ni',1290,520,215,1.9),('hanli',960,610,225,-1.)]
    for w,x,y,r,t0 in L:
        if u<t0: continue
        q=1-(1-min(1,(u-t0)/.5))**3; bl=((u+x*.013)%3.1)<.12; h=r/HR_; f=xiao(w,int(h),'sheng' if bl else 'kan'); yy=y+(1-q)*(1180-y)+4*math.sin(c.T*1.3+x); put_(c,_ban(f,(w,int(h),bl),int(h)) if y<560 else f,int(h),x,yy+h*HY_)
    if u>10.6: crane(c,1450,900+(1-ease(min(1,(u-10.6)/.6)))*600,760,0)
    def lit(V): g=.10+.03*math.sin(c.T*7); V.out[:]=np.clip(V.out*np.array((1.04,1.03,.97))+np.array((70,64,30))*g,0,255).astype(np.uint8)
    c.post(lit)
HY_,HR_=219/300,66.5/300
