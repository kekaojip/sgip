# -*- coding: utf-8 -*-
"""画风突变四招：xian 没画完的线稿、ana 没戴眼镜的 3D、jing 水镜揭晓、lian 精细脸配省略脸、he 河神"""
import math,numpy as np,cv2
import people,soft,xzl,leng
from leng import *
from leng import _svg,_big,_tucao,_svgn
from chuanyue import _c,T2,dress,slip
HY,HR=219/300,66.5/300   # 头心离脚的高度、头半径，按身高 h 的比例
_RG=lambda rig:dict(dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=-.05,eR=-.3,sL=.25,eL=-.2,iR=-.2,iL=.15,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0),**(rig or {}))
def xian(who,h,rig=None,**o): # 没上色的原画：白底、黑线，阴影分界用蓝线，高光圈红线，还留着起稿的十字线
    k=('xian',who,h,str(rig),str(o))
    if k not in _big:
        sc=3.4; p=dict(people.LOOK.get(who,{}),**o); p['rig']=_RG(rig); L=((.6,.5,.55),(1.,1.,1.),(0,0,0),(0,0,0)); sk0=soft.SKIN; soft.SKIN=False; t=soft.image(who,p,0,0,1.,0,L,sc).astype(np.float32); s=soft.image(who,p,0,0,1.,0,((.6,.5,.55),(0,0,0),(1.,1.,1.),(0,0,0)),sc).astype(np.float32)
        soft.SKIN=sk0; al=t[...,3]; W,Hh=t.shape[1],t.shape[0]; g=cv2.GaussianBlur(t[...,:3],(0,0),1.6); e=np.zeros((Hh,W),np.float32)
        for a in range(3): e=np.maximum(e,np.hypot(cv2.Sobel(g[...,a],cv2.CV_32F,1,0),cv2.Sobel(g[...,a],cv2.CV_32F,0,1)))
        m=(e>34).astype(np.uint8); m=cv2.ximgproc.thinning(m*255) if hasattr(cv2,'ximgproc') else cv2.morphologyEx(m,cv2.MORPH_ERODE,np.ones((3,3)))*255
        out=np.zeros_like(t); solid=(al>120).astype(np.uint8); out[solid>0]=(244,252,250,255)
        lum=cv2.GaussianBlur(s[...,:3].max(2)/np.maximum(t[...,:3].max(2),1),(0,0),9); lum[solid==0]=0; sh=((lum<.40)&(solid>0)).astype(np.uint8); sh=cv2.morphologyEx(sh,cv2.MORPH_OPEN,np.ones((25,25)))
        for mask,col,w,ln in ((sh,(226,168,96),3,500),(solid,(26,24,26),5,300)):
            for q in cv2.findContours(mask,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]:
                if len(q)>ln: q=q[::1]; f=q[:,0,:].astype(np.float32); f=np.stack([cv2.GaussianBlur(np.tile(f[:,i],3)[:,None],(1,0) if 0 else (0,0),9,borderType=cv2.BORDER_REPLICATE)[len(f):2*len(f),0] for i in (0,1)],1); cv2.polylines(out,[np.int32(f*8)],True,(*col,255),w,cv2.LINE_AA,3)
        lay=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))).astype(np.float32),(0,0),.9)[...,None]/255*(al[...,None]/255); lay=np.clip(lay*1.25,0,1); out=out*(1-lay)+np.array((26,24,26,255),np.float32)*lay
        cx,cy,R=soft.FX*sc,(soft.FY-219)*sc,66.5*sc; I=lambda x,y:(int(cx+x*R),int(cy+y*R)); 
        cv2.ellipse(out,I(-.05,-.62),(int(R*.42),int(R*.11)),-8,0,360,(60,60,214,255),3,cv2.LINE_AA); cv2.ellipse(out,I(0,0),(int(R*.16),int(R*.99)),0,-90,90,(96,196,96,255),2,cv2.LINE_AA); cv2.ellipse(out,I(0,.08),(int(R*.97),int(R*.14)),0,0,180,(96,196,96,255),2,cv2.LINE_AA)
        f=h/300/sc; _big[k]=cv2.resize(out,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC)
    return _big[k]
def ana(im,d=16): # 红蓝重影：像没戴眼镜看 3D 电影
    k=('ana',id(im),d)
    if k not in _big:
        q=im.astype(np.float32); a=q[...,3]; g=cv2.cvtColor(np.clip(q[...,:3],0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); o=np.zeros_like(q)
        for dx,col in ((-d,(46,40,232)),(d,(206,206,40))): M=np.float32([[1,0,dx],[0,1,0]]); A=cv2.warpAffine(a,M,(q.shape[1],q.shape[0]))/255*.92; o[...,:3]=o[...,:3]*(1-A[...,None])+np.array(col,np.float32)*A[...,None]; o[...,3]=o[...,3]*(1-A)+255*A
        dk=q.copy(); dk[...,0]=g*1.02; dk[...,1]=g*.86; dk[...,2]=g*.62; b=a[...,None]/255; _big[k]=o*(1-b)+dk
    return _big[k]
# ---------- 水镜：背影很神，屏幕很俗 ----------
def _cardx(x,y,n,s,w=74,h=104): c='#c9352b' if s in '♥♦' else '#26262c'; return f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="8" fill="#fffef8" stroke="#b9b2a0" stroke-width="2"/>'+T2(w*.30,38,34,n,c)+T2(w*.30,70,30,s,c)+T2(w*.70,h-12,38,s,c)+'</g>'
def _mirror(on):
    X,Y,W,H=430,70,1060,610; s='<defs><linearGradient id="br" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#e9cf8a"/><stop offset=".45" stop-color="#a87a35"/><stop offset="1" stop-color="#5e4220"/></linearGradient><radialGradient id="lt"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#d8fbf6"/><stop offset="1" stop-color="#62c4c8"/></radialGradient><linearGradient id="sk" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3fa58f"/><stop offset="1" stop-color="#1f6f66"/></linearGradient></defs>'
    s+=f'<rect x="{X-44}" y="{Y-44}" width="{W+88}" height="{H+88}" rx="56" fill="url(#br)"/><rect x="{X-14}" y="{Y-14}" width="{W+28}" height="{H+28}" rx="34" fill="#3c2a14"/>'
    for i in range(14): a=X+10+i*80; s+=f'<path d="M{a} {Y-30}q14 -16 28 0t28 0" stroke="#5e4220" stroke-width="6" fill="none"/><path d="M{a} {Y+H+30}q14 -16 28 0t28 0" stroke="#e2c27c" stroke-width="5" fill="none"/>'
    s+=f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="26" fill="{"url(#sk)" if on else "url(#lt)"}"/>'
    if not on: return s+''.join(f'<path d="M960 375L{960+900*math.cos(a):.0f} {375+900*math.sin(a):.0f}L{960+900*math.cos(a+.09):.0f} {375+900*math.sin(a+.09):.0f}Z" fill="#fff" opacity=".10"/>' for a in np.linspace(0,6.28,17)[:-1])
    s+=f'<ellipse cx="960" cy="470" rx="440" ry="170" fill="#c98f4c"/><ellipse cx="960" cy="458" rx="420" ry="154" fill="#e2b06a"/><rect x="{X+20}" y="{Y+18}" width="86" height="46" rx="23" fill="#00000055"/>'+T2(X+63,Y+52,30,'←','#fff')
    s+=T2(964,196,78,'欢乐斗掌门','#7a2d12',fam='Noto Serif CJK SC',ex='stroke="#7a2d12" stroke-width="14" stroke-linejoin="round"')+T2(960,192,78,'欢乐斗掌门','#ffe07a',fam='Noto Serif CJK SC')
    for i,(a,b) in enumerate((('K','♦'),('5','♣'),('3','♥'))): s+=f'<g transform="translate({580+i*56} 82) scale(.62)">'+_cardx(0,0,a,b)+'</g>'
    for i,(a,b) in enumerate((('7','♠'),('7','♥'),('7','♣'),('4','♦'))): s+=_cardx(820+i*62,330,a,b)
    s+='<circle cx="1190" cy="380" r="40" fill="#fff8e4" stroke="#d9862a" stroke-width="9"/>'+T2(1190,396,42,'9','#b4301e')
    for i,t in enumerate(('托管','背包','渡劫')): s+=f'<rect x="{1236+i*82}" y="88" width="72" height="42" rx="12" fill="#0b3f3a88"/>'+T2(1272+i*82,118,26,t,'#fff6d8')
    s+='<rect x="450" y="614" width="200" height="50" rx="25" fill="#0b3f3acc"/>'+T2(550,650,30,'灵石 12','#ffe07a')+'<rect x="1260" y="614" width="210" height="50" rx="25" fill="#e58a2c"/>'+T2(1365,650,30,'快点出牌啊','#fff')
    return s
def _hand():
    r=''; L=(('2','♠'),('A','♥'),('K','♣'),('K','♠'),('Q','♦'),('J','♥'),('J','♣'),('10','♠'),('9','♥'),('8','♦'),('6','♣'),('5','♠'),('4','♥'))
    for i,(a,b) in enumerate(L): r+=_cardx(650+i*60,520,a,b)
    return r
def _desk(on): # 石桌、泡面、外卖盒、几块灵石。没揭晓时桌上空着，泡面先露出来就漏底了
    s='<rect x="0" y="800" width="1920" height="280" fill="#2a2f38"/><rect x="0" y="800" width="1920" height="16" fill="#59636f"/>'
    if not on: return s
    s+='<g transform="translate(236 640)"><ellipse cx="80" cy="222" rx="92" ry="16" fill="#0006"/><path d="M6 40H154L136 214Q80 230 24 214Z" fill="#d8482e"/><path d="M12 92H148L141 168Q80 182 19 168Z" fill="#fff4da"/><ellipse cx="80" cy="40" rx="76" ry="17" fill="#f6ead0"/><ellipse cx="80" cy="42" rx="64" ry="12" fill="#c98a3c"/><path d="M22 34Q60 -34 150 4L144 34Q90 44 22 34Z" fill="#f2f2ea"/><path d="M34 30Q70 -14 142 10" stroke="#c4c6c0" stroke-width="4" fill="none"/>'+T2(80,142,44,'辟谷面','#b4301e',fam='Noto Serif CJK SC')+'</g>'
    s+='<g transform="translate(60 742)"><path d="M0 40L176 30L190 96L14 108Z" fill="#e9ebe6"/><path d="M0 40L176 30L158 4L22 12Z" fill="#fbfcf8"/><path d="M30 16L236 58M40 8L242 46" stroke="#d9b98a" stroke-width="7" stroke-linecap="round"/></g>'
    for x,y,k in ((1500,800,1.),(1570,822,.8),(1440,826,.7)): s+=f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0L30 -34L62 -8L50 30L12 32Z" fill="#7fe0d2"/><path d="M0 0L30 -34L30 4L12 32Z" fill="#c6fbf0"/></g>'
    return s
people.CAST['shizu']=dict(cloth='#5a3f7a',light='#8a69ad',belt='#e8c65a',hair='#dfe3e8',tie='#e8b93a')
people.LOOK['shizu']=dict(faceExtra=xzl.beardw)
def jing(c,on,who='shizu',ava=('cy5','dama','cy2'),empty=False): # on False：水镜一片强光，像在布大阵；True：看清了，在打牌
    c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(cv2.GaussianBlur(V.out,(0,0),7),alpha=.40,beta=2)))
    lay_=lambda k,b:c.post(lambda V:ov(V,_svg(k,1920,1080,b),0,0)); lay_('mir%d'%on,_mirror(on))
    if on:
        for w,x,y,e in zip(ava,(520,1370,520),(330,330,545),('strain','happy','half')): put_(c,bodyfig(w,210,eyes=e,mouth='flat' if e!='happy' else 'grin'),210,x,y+46)
        lay_('hand',_hand())
    def glow(V):
        if 'jg' not in _big: m=np.zeros((270,480),np.float32); cv2.rectangle(m,(100,10),(380,176),1.,-1); _big['jg']=cv2.resize(cv2.GaussianBlur(m,(0,0),34),(1920,1080))[...,None]
        V.out[:]=np.clip(V.out+_big['jg']*np.array((120,116,70) if not on else (70,84,40),np.float32)*(.8 if not on else .5),0,255).astype(np.uint8)
    lay_('desk%d'%on,_desk(on)); c.post(glow); empty or put_(c,bodyfig(who,860,dict(sR=-.75,eR=-.9,sL=.75,eL=.9) if on else dict(sR=-2.2,eR=-.4,sL=2.2,eL=.4),rear=True,faceExtra=NF),860,960,1395,dark_=.80 if on else .42)
# ---------- 两种脸同框 ----------
def diao(c,t='灵气不足，已掉线'): # 水镜上弹出来的掉线框
    c.post(lambda V:ov(V,_svg('diao'+t,1920,1080,'<rect x="430" y="70" width="1060" height="610" rx="26" fill="#000" opacity=".55"/><rect x="660" y="250" width="600" height="210" rx="22" fill="#fffaf0"/><rect x="660" y="250" width="600" height="16" rx="8" fill="#d8402e"/>'+T2(960,340,46,t,'#3a2c2c')+'<rect x="850" y="376" width="220" height="60" rx="30" fill="#e58a2c"/>'+T2(960,418,34,'重新闭关','#fff')),0,0))
def lian(c,who1,who2,t0): # 左边青筋暴起、每根睫毛都画了；右边只剩三笔
    plain(c,(38,44,40),(58,70,60))
    bigface(_Fake(c),who1,t0,mouth=False); t,cx,cy=_big[('bf',who1)]; s=390/560
    g='<g transform="translate(650 560)"><path d="M-70 208L-40 176L80 168L172 190L186 262L120 292L-20 296L-74 262Z" fill="#6e2430" stroke="#1c171b" stroke-width="13" stroke-linejoin="round"/><path d="M-62 212L-38 184L78 176L164 197L168 226L52 236L-60 240Z" fill="#fffdf6"/><path d="M-58 262L50 250L176 244L178 260L118 284L-18 288Z" fill="#fffdf6"/>'+''.join(f'<path d="M{x} 178L{x+3} 236" stroke="#8a7f78" stroke-width="5"/><path d="M{x} 250L{x-2} 286" stroke="#8a7f78" stroke-width="5"/>' for x in (-22,20,62,104,142))+'<path d="M-250 -196l34 24l-12 36M-196 -214l-6 44l42 8M-262 -140l40 -6" stroke="#d8483a" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M-116 210Q-140 250 -112 300M214 196Q240 240 214 290" stroke="#a8765a" stroke-width="10" fill="none" stroke-linecap="round"/></g>'
    e=_svg('zhu',1300,1100,g)
    if 'zh' not in _big: q=t.copy(); X,Y=int(cx-650+14),int(cy-560+20-0); d=q[Y:Y+1100,X:X+1300]; ee=e[:d.shape[0],:d.shape[1]]; m=d[...,3:]/255; ee=ee*m; d[:]=d*(1-ee[...,3:]/255)+ee; _big['zh']=q
    q=_big['zh']; u=c.T-t0
    def f(V): a=math.radians(5); C_,S_=math.cos(a)*s,math.sin(a)*s; A=np.float32([[C_,-S_,0],[S_,C_,0]]); X=500+4*math.sin(u*43); Y=520+3*math.sin(u*51); A[0,2]=X-A[0,0]*cx-A[0,1]*cy; A[1,2]=Y-A[1,0]*cx-A[1,1]*cy; ov(V,cv2.warpAffine(q,A,(1920,1080),flags=cv2.INTER_AREA),0,0)
    c.post(f); tucao(c,who2,t0-1,x=1420,y=540,r=290,tilt=0,kind='sheng',calm=True)
class _Fake: # 只为了借 bigface 建图，不真的画上去
    def __init__(s,c): s.T=c.T; s.t=c.t
    def post(s,f): pass
# ---------- 河神 ----------
people.CAST['heshen']=dict(cloth='#3f9a80',light='#74c6a8',belt='#e8d28a',hair='#e4ece2',tie='#e8d28a')
def pond(c,x,y,rx,ry): # 树林里的一口小水潭
    b=f'<defs><radialGradient id="wa"><stop offset="0" stop-color="#c8fff2"/><stop offset=".45" stop-color="#46b7ae"/><stop offset="1" stop-color="#14525c"/></radialGradient></defs><ellipse cx="{x}" cy="{y+8}" rx="{rx+30}" ry="{ry+20}" fill="#4a3c2a"/>'+''.join(f'<ellipse cx="{x+(rx+16)*math.cos(a):.0f}" cy="{y+8+(ry+10)*math.sin(a):.0f}" rx="{34+10*math.sin(a*5):.0f}" ry="{19+5*math.cos(a*7):.0f}" fill="{("#7d8078","#92948a","#6b6e68")[i%3]}"/>' for i,a in enumerate(np.linspace(0,6.283,25)[:-1]))+f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#wa)"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx*k:.0f}" ry="{ry*k:.0f}" fill="none" stroke="#eafffa" stroke-width="4" opacity="{.75-k*.6:.2f}"/>' for k in (.42,.62,.84))
    c.post(lambda V:ov(V,_svg('pond',1920,1080,b),0,0))
def bottle(c,x,y,s,kind,t=0.): # 金瓶子、银瓶子、小绿瓶
    A,B,D={'jin':('#fff3b0','#f0b92e','#a86a10'),'yin':('#ffffff','#c9d3dc','#76838f'),'lv':('#dcffe4','#46c47a','#14663a')}[kind]
    b=f'<defs><linearGradient id="b{kind}" x1="0" x2="1"><stop offset="0" stop-color="{D}"/><stop offset=".25" stop-color="{A}"/><stop offset=".55" stop-color="{B}"/><stop offset="1" stop-color="{D}"/></linearGradient><radialGradient id="g{kind}"><stop offset="0" stop-color="{A}" stop-opacity=".85"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></radialGradient></defs><circle cx="250" cy="250" r="245" fill="url(#g{kind})"/>'+''.join(f'<path d="M{250+150*math.cos(a):.0f} {250+150*math.sin(a):.0f}L{250+(225+18*(i%2))*math.cos(a):.0f} {250+(225+18*(i%2))*math.sin(a):.0f}" stroke="{A}" stroke-width="7" stroke-linecap="round" opacity=".8"/>' for i,a in enumerate(np.linspace(0,6.283,19)[:-1]))+f'<path d="M224 150H276V190Q340 214 340 290Q340 372 250 374Q160 372 160 290Q160 214 224 190Z" fill="url(#b{kind})"/><path d="M216 140Q250 128 284 140V160H216Z" fill="url(#b{kind})"/><path d="M230 104H270L276 136H224Z" fill="{D}"/><path d="M186 270Q194 226 226 212" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" opacity=".9"/><path d="M168 306Q250 334 332 306" stroke="{D}" stroke-width="5" fill="none" opacity=".6"/>'
    q=_svg('bt'+kind,500,500,b); Y=y+10*math.sin(c.T*2.2+x); im=cv2.warpAffine(q,np.float32([[s,0,x-250*s],[0,s,Y-250*s]]),(1920,1080),flags=cv2.INTER_AREA); c.post(lambda V:ov(V,im,0,0))
def _hey(k,o): # 河神的崩法：荷叶被吼得弹起来
    y=-70-(0 if k in('wu','sheng') else 62*o)
    return f'<g transform="translate(0 {y:.0f}) rotate({0 if y==-70 else 13})"><path d="M-128 6Q-116 -40 -52 -50Q0 -76 62 -48Q120 -38 130 8Q96 34 62 16Q34 36 4 18Q-30 38 -58 16Q-96 32 -128 6Z" fill="#3f9150"/><path d="M-118 2Q-104 -34 -50 -44Q0 -66 56 -42Q20 -30 0 -34Q-60 -28 -118 2Z" fill="#7cc46c"/><path d="M0 -36Q-50 -20 -92 12M0 -36Q-10 -8 -12 18M0 -36Q36 -14 48 14M0 -36Q70 -22 110 6" stroke="#2c6e3c" stroke-width="4" fill="none"/></g>'
def _hanli(k,o): # 韩立的崩法：发带崩断，两截飞出去
    return '' if k in('wu','sheng') else f'<path d="M-22 -112q-26 -10 -44 6q-8 8 -20 2M26 -116q24 -20 46 -8q10 6 22 -4" stroke="#7fd0e8" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-34 -134l-12 -16M0 -156v-20M36 -136l14 -16" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
def _dama(k,o): # 大妈的崩法：崩了也不耽误卖板凳
    return '' if k=='wu' else '<g transform="translate(-120 -84) rotate(-10)"><path d="M0 20V96" stroke="#8a5a34" stroke-width="9" stroke-linecap="round"/><rect x="-46" y="-44" width="92" height="68" rx="5" fill="#d9a45c" stroke="#8a5a34" stroke-width="4"/>'+('<g transform="scale(-1 1)">' if leng._LEFT[0] else '<g>')+T2(0,-14,27,'板凳','#5a2a14',fam='Noto Serif CJK SC')+T2(0,15,27,'三文！','#c0301e',fam='Noto Serif CJK SC')+'</g></g>'
SIG.update(heshen=_hey,hanli=_hanli,dama=_dama)
def he(c,x,y,h,kind='sheng',rig=None): # 荷叶由 SIG 画
    return _he(c,x,y,h,kind,rig)
def _he(c,x,y,h,kind,rig): # 河神从潭里冒出半截，头上顶一片荷叶。(x,y) 水面中心
    ft=y+h*.30; im=xiao('heshen',h,kind,rig); k=h/300
    def f(V):
        dy=5*math.sin(c.T*1.7); m=np.zeros((1080,1920,4),np.float32); ov2(m,cv2.warpAffine(im,np.float32([[1,0,x-soft.FX*k],[0,1,ft-soft.FY*k+dy]]),(1920,1080))); m[int(y):]*=0; ov(V,m,0,0)
    c.post(f)
def xiao(who,h,kind,rig=None): # 用 tucao 那套脸画一个平常大小的人
    k=('xi',who,h,kind,str(rig))
    if k not in _big: im,cx,cy,R=_tucao(who,3,kind,rig,{}); f=h/300/3.4; _big[k]=cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)
    return _big[k]
