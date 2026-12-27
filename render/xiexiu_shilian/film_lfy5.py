# -*- coding: utf-8 -*-
"""《厉飞雨的一生》整片，17 场，人物不开口，无声。由 pin.py 拼出来：旧整片 + 签死契试片 + new_shots.txt。时间在 b_lfy5.json"""
from film_sqsp import *
from changlfy4 import *
import changlfy4
from leng import _svg,_ftex
kit.SH[:]=[]
# ================= 新镜头用的道具 =================
def jianr(P,O,ink,G,E): # 对手手里的直剑
    G('translate(1 43) rotate(-6)'); P('M-3.4 -18h7v20h-7Z','#2c4a6a'); O(.2,-20,4.4,4,'#d8a83a'); P('M-9 1h18v4h-18Z','#d8a83a'); P('M-4.4 5H4.6L4 56L0 64L-4 56Z','#eef5f8'); P('M-4.4 5H0V64L-4 56Z','#8fa2ae'); E()
def shuben(P,O,ink,G,E): G('translate(4 50) rotate(80)'); P('M-15 -10L15 -12L17 22L-13 24Z','#1f3a5c'); P('M-13 -8L13 -10L15 20L-11 22Z','#3f6ea0'); P('M-4 -6L6 -7L7 14L-3 15Z','#fbf5e2'); E()
def yizhi(P,O,ink,G,E): P('M0 44V61',None,'#fffdf4',5.4); P('M2.6 48V60',None,'#c8b8a4',1.,.6) # 竖起来的一根手指
_SK=(('#2f5f8f','#5a92c4'),('#8a3a2c','#c4684e'),('#3f7a52','#74b088'),('#1f3a5c','#4a78a8'),('#8a6a2c','#caa050'))
def SHU(i): a,h=_SK[i]; return f'<rect x="6" y="10" width="288" height="66" rx="9" fill="{a}"/><rect x="22" y="22" width="272" height="43" fill="#f6eed6"/>'+''.join(f'<path d="M24 {28+k*8}H292" stroke="#cbbd98" stroke-width="2.4"/>' for k in range(5))+f'<rect x="6" y="10" width="288" height="13" rx="6" fill="{h}"/><rect x="6" y="64" width="288" height="12" rx="6" fill="{a}"/><rect x="6" y="12" width="22" height="62" rx="8" fill="{h}"/>'+''.join(f'<path d="M8 {24+k*12}h18" stroke="#f6eed6" stroke-width="2.6"/>' for k in range(4))
BAO='<path d="M60 70C10 130 0 260 60 330Q150 366 240 330C300 260 290 130 240 70Q150 40 60 70Z" fill="#8a6a44"/><path d="M76 78C34 140 26 250 74 316Q140 340 200 326C240 250 236 140 210 74Q140 52 76 78Z" fill="#b8925e"/><path d="M96 100C70 160 66 240 92 300M140 92C126 160 128 250 142 320M190 96C200 160 200 240 188 310" stroke="#8a6a44" stroke-width="7" fill="none"/><path d="M54 74Q150 20 246 74Q150 112 54 74Z" fill="#4a3522"/><path d="M50 70Q150 12 250 70" stroke="#d8b27a" stroke-width="12" fill="none"/>'
PAO=f'<path d="M96 250C30 252 10 190 52 162C20 110 70 60 122 78C150 22 238 14 272 62C330 36 400 78 384 138C428 172 400 244 340 240C310 276 250 276 224 254C190 280 130 280 96 250Z" fill="#fffdf6" stroke="#5a4a44" stroke-width="7"/><circle cx="262" cy="292" r="15" fill="#fffdf6" stroke="#5a4a44" stroke-width="6"/><circle cx="286" cy="316" r="8" fill="#fffdf6" stroke="#5a4a44" stroke-width="5"/><g transform="rotate(-6 212 160)"><rect x="146" y="66" width="136" height="180" rx="7" fill="#1f3a5c"/><rect x="152" y="72" width="124" height="168" rx="4" fill="#3f6ea0"/><path d="M166 72V240" stroke="#f6eed6" stroke-width="4" stroke-dasharray="14 10"/><rect x="196" y="88" width="60" height="122" fill="#fbf5e2" stroke="#1f3a5c" stroke-width="3"/><text x="226" y="142" font-size="50" text-anchor="middle" font-family="Noto Serif CJK SC" font-weight="900" fill="#1f1a21">剑</text><text x="226" y="196" font-size="50" text-anchor="middle" font-family="Noto Serif CJK SC" font-weight="900" fill="#1f1a21">谱</text></g>'
_D='<defs><linearGradient id="fj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8"/><stop offset=".5" stop-color="#ffd84e"/><stop offset="1" stop-color="#b8781c"/></linearGradient></defs>'
_B='<path d="M12 55L60 38L420 34V76L60 72Z" fill="url(#fj)"/><path d="M40 55H420" stroke="#fffbe2" stroke-width="6"/>'; _G='<rect x="414" y="14" width="20" height="82" rx="8" fill="#a8301f"/><rect x="434" y="42" width="92" height="26" rx="8" fill="#6a2418"/><path d="M446 42v26M466 42v26M486 42v26M506 42v26" stroke="#e8b84a" stroke-width="5"/><circle cx="534" cy="55" r="17" fill="#e8b84a"/>'
FJIAN=_D+_B+_G; FJ1=_D+'<g><path d="M12 55L60 38L262 36L240 52L266 60L250 74L60 72Z" fill="url(#fj)"/><path d="M40 55H244" stroke="#fffbe2" stroke-width="6"/></g>'; FJ2=_D+f'<g transform="translate(-250 0)"><path d="M262 36H420V76H250L266 60L240 52Z" fill="url(#fj)"/>{_G}</g>'
YAN='<defs><radialGradient id="y"><stop offset="0" stop-color="#6a6470" stop-opacity=".95"/><stop offset=".55" stop-color="#7a7480" stop-opacity=".55"/><stop offset="1" stop-color="#8a8490" stop-opacity="0"/></radialGradient></defs>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#y)"/>' for x,y,r in((150,160,120),(100,120,86),(205,118,90),(150,84,74),(80,190,70),(222,190,72)))
TOUJIN='<path d="M8 34C60 8 110 52 160 30C196 16 226 30 252 18L246 52C214 62 190 48 156 60C110 78 60 40 14 64Z" fill="#8a4a1c"/><path d="M8 34C60 8 110 52 160 30C196 16 226 30 252 18" stroke="#f0a860" stroke-width="7" fill="none"/>'
def svb_(c,key,svg,x,y,z,w,op,W=300,Hh=280): c.w.bill(tex(('svb',key),lambda:np.ascontiguousarray(np.array(_svg(key,W,Hh,svg)).astype(np.uint8)).copy()),x,z,w,w*Hh/W,c.cam,y=y,fl=36,L=(1.,0),out=c.out,op=min(.97,op))
def jiaohen(): # 地上一片焦黑，边上散开
    yy,xx=np.mgrid[0:400,0:400].astype(np.float32); d=np.hypot(xx-200,yy-200)/200; a=np.arctan2(yy-200,xx-200); m=np.clip((.86+.07*np.sin(a*9)+.05*np.sin(a*17+1)-d)/.5,0,1)**.8*.92; return np.ascontiguousarray(np.dstack([24*m,20*m,22*m,255*m]).astype(np.uint8))
def huomo(): # 外头传的「火魔」：韩立的脑袋，浑身是火，个头比山高
    fl='M250 40C286 96 330 92 322 150C360 128 372 176 356 214C396 224 380 292 344 318C330 372 250 392 190 378C126 384 78 340 78 300C38 276 40 222 74 210C60 168 82 128 112 146C104 96 150 92 168 52C188 92 226 84 250 40Z'
    s='<path d="M96 452C26 452 -2 384 34 336C-4 280 6 206 52 180C40 96 118 36 190 62C238 4 356 8 396 74C470 66 530 140 500 208C546 254 528 352 466 372C452 440 370 470 312 440C254 480 150 486 96 452Z" fill="#fff8e8" stroke="#5a3a34" stroke-width="8"/><circle cx="392" cy="486" r="15" fill="#fff8e8" stroke="#5a3a34" stroke-width="7"/><g transform="translate(54 24)"><path d="'+fl+'" fill="#e8431c"/><g transform="translate(34 44) scale(.84)"><path d="'+fl+'" fill="#ff8a24"/></g><g transform="translate(66 84) scale(.70)"><path d="'+fl+'" fill="#ffd24a"/></g></g><path d="M70 420l34 -52l22 30l26 -46l32 62ZM352 420l28 -46l20 28l22 -36l34 54Z" fill="#7a9a8a"/>'
    im=np.array(_svg('huomo',540,506,s)).astype(np.float32); f=figim('hl2',int(im.shape[0]*.66),armR=-2.3,armL=2.3,eyes='open',mouth='grin',brow=-1.2,fR='palm',fL='palm').astype(np.float32); f[...,:3]*=np.array([.80,.86,1.25]); f=np.clip(f,0,f[...,3:]); h,w=f.shape[:2]; y0=int(im.shape[0]*.20); x0=im.shape[1]//2-w//2; x1=max(0,x0); sx=x1-x0; w2=min(w-sx,im.shape[1]-x1); h2=min(h,im.shape[0]-y0); q=f[:h2,sx:sx+w2]; d=im[y0:y0+h2,x1:x1+w2]; d[:]=d*(1-q[...,3:]/255)+q
    return np.ascontiguousarray(im.clip(0,255).astype(np.uint8))
# ================= 新镜头用的群众 =================
def huan(c,k,a=1.): # 围成一圈看比武的师兄弟；k 从 0 到 1 欢呼起来
    K=('dz1','dz2','dz1'); k=k*a
    for i in range(13):
        x=-3.6+i*.64
        if abs(x+2.35)<.42: continue
        z=9.75-.05*(x-.2)**2+(i%2)*.55; u=i%3; j=abs(math.sin(c.t*6.5+i*1.7))*k; o=dict(eyes='happy',mouth='smile') if k>.4 else dict(eyes='open',mouth='flat'); c.M(K[(i*2)%3],x,z,flip=x>.2,armR=-.3-(2.2 if u==0 else 1.6 if u==1 else 0.)*k,eR=-.4,armL=.2+(2.2*k if u==0 else 0),eL=-.4+.8*k*(u==0),fR='fist' if k>.4 else 'open',y=.16*j,**o)
def yinye_(c): # 银杏叶一片片打着旋落，人脸前面不落
    def ye(F,J):
        ren=[(J(a,b,z_)[0],J(a,b,z_)[1]*q) for a,b,z_,q in((-.36,1.15,5.3,.72),(-1.70,1.15,5.22,.72),(-1.0,1.45,5.2,.45),(2.8,1.05,10.95,.85))]
        for i in range(60):
            x,y,z=-3.6+(i*1.37)%7.4,.3+((i*.83)-c.T*.35)%3.1,6.3+(i*.61)%3.4; (X,Yy),k=J(x,y,z); m=min(1,max(0,min(math.hypot(X-p[0],Yy-p[1])/r for p,r in ren)-1)*6)
            if m<=0: continue
            q=k*(.045+.012*(i%3)); a=i*1.9+c.T*1.3; w=.35+.65*abs(math.cos(i*2.3+c.T*2.)); R=lambda u,v:(X+q*(u*w*math.cos(a)-v*math.sin(a)),Yy+q*(u*w*math.sin(a)+v*math.cos(a)))
            F.poly([R(0,1.1)]+[R(math.sin(e)*1.1,.1-math.cos(e)*(.82 if abs(e)<.1 else 1.)) for e in np.linspace(-1.15,1.15,9)],((52,190,244),(34,158,230),(90,212,250))[i%3],.97*m,False)
    c.F(ye)
def huoy(c,x,y,z,s): k=int((c.T+x)*25)//2%20; c.w.bill(tex('fire%d'%k,lambda:_ftex(k)),x,z,.62*s,.87*s,c.cam,y=y-.06*s,fl=36,out=c.out,L=(1.,0),op=.96) # 远处的火，不带会盖住人的光晕
def huo(c): # 对面山上的殿全在烧，一股股黑烟往上冒
    for i,(x,z,y,k) in enumerate(changlfy4.FW):
        for j,(u,s) in enumerate(((-.55,1.9),(.45,2.3),(-.05,2.9))): huoy(c,x+u*k,y+(.15 if j<2 else 1.0)*k,z-.8*k,s*k*(1+.10*math.sin(c.T*5+i+j)))
        for j in range(6): v=(c.T*.10+j/6+i*.13)%1; svb_(c,'yan%d'%(j%3),YAN,x+(.8+1.2*v)*v*3.0,y+1.4*k+6.2*v,z+.5,(2.2+4.2*v)*k,.95*min(1,v*5)*(1-v)**.5)
    c.F(lambda F,J:[F.dot(*J(-4+8*((i*.618)%1)+.4*math.sin(c.T+i),.4+3.2*((c.T*.16+i*.37)%1),7.5+4*((i*.29)%1))[0],J(0,1,9)[1]*.016,(80,170,255),.85*(1-((c.T*.16+i*.37)%1)),True) for i in range(26)])
def du(c,t,ey='half',mouth='smile',armR=None,eR=None): # 野狼帮那边一伙，带头的贾天龙，前头蹦着个金光上人
    for i,(x,z) in enumerate(((2.75,9.0),(3.45,8.6),(4.15,9.1),(4.85,8.5),(5.4,9.0))): c.M(('lang','lang2')[i%2],x,z,flip=True,eyes=ey,mouth='smile' if i%2 else 'flat',armR=-.5,eR=-1.5,armL=.5,eL=1.4,tilt=.04*math.sin(t*2.2+i*1.3))
    c.M('jtl',3.10,7.55,flip=True,eyes=ey,mouth='smile',armR=-.4,eR=-1.6,armL=.4,eL=1.6,lean=-.05+.03*math.sin(t*2)); c.M('jgs',2.42,7.05,flip=True,size=.66,y=.05*abs(math.sin(t*5)),eyes=ey,mouth=mouth,armR=-.4 if armR is None else armR,eR=-1.6 if eR is None else eR,armL=.4,eL=1.6,fR='jue' if armR is not None else 'open')
def ke(c,t,k=1.): # 喜宴上的客人，拍手
    p=.16*math.sin(t*9.5); a=dict(eyes='happy',mouth='smile')
    for w,x,z,f in(('dz1',-3.42,7.75,False),('dz2',-1.56,7.95,True),('dz2',1.62,7.9,False),('dz1',3.45,7.7,True)): c.M(w,x,z,y=.095,chair=True,flip=f,armR=-1.05-p,eR=-.75,armL=-.75+p,eL=-1.0,fR='palm',fL='palm',**a)
    for x in(-1.05,1.05): fire(c,x,1.30,8.74,.16,.95)
def hun(c,x,t,hui=False,kan=False): # 一对新人，中间牵着红绸花
    q=.02*math.sin(t*7)*(not hui)
    xs=x-1.02; c.M('xiux',xs,6.18,eyes='open' if kan else 'happy',mouth='smile',look=(3,0) if not kan else (-6,0) if t<4.4 else (6,-1),armR=-.95,eR=-.45,armL=.3,eL=-.9,flip=False)
    s=sm_(4.9,5.6,t)*hui; LF_=dict(eyes='happy',mouth='smile',look=(3,0)) if not hui else dict(eyes='open',mouth='smile' if t<1.6 or t>4.2 else 'flat',look=(3,1)) if t<4.3 else dict(eyes='happy',mouth='smile',look=(3,1))
    c.M('lfyx',x,6.12,flip=hui,**dict(LF_,armR=-.85 if hui else -.25-.1*math.sin(t*7)*(t<4.8),eR=-.45 if hui else -.4,armL=.95 if not hui else .25,eL=.1 if not hui else -.4,tilt=.05*hui*sm_(1.6,2.2,t)+.06*s*math.sin(t*4),lean=.0+.08*sm_(4.9,5.5,t)*hui))
    a,b=np.array([xs+.40,.68,5.98]),np.array([x-.36,.72,5.98]); m=(a+b)/2-[0,.16,0]
    c.F(lambda F,J:(F.rib([J(*((1-u)**2*a+2*u*(1-u)*(m*2-(a+b)/2)+u*u*b))[0] for u in np.linspace(0,1,18)],J(*m)[1]*.055,(30,34,206),1.,False,ta=.0,tb=.0),[F.dot(*(np.array(J(*m)[0])+J(*m)[1]*.055*np.array([math.cos(z),math.sin(z)])),J(*m)[1]*.045,(24+16*(i%2),30+30*(i%2),200+30*(i%2)),1.,False) for i,z in enumerate(np.linspace(0,6.283,8)[:-1])],F.dot(*J(*m)[0],J(*m)[1]*.036,(90,205,255),1.,False)))

@tk(0,0,0,1,'LW',LWL,[(0,0,R_(-.55,1.45,.25,-.35,1.25,6.6,1060),6),(0,1,R_(-.30,1.40,1.15,-.15,1.20,6.4,1160),5.4)])
def _(c):
    t=c.t; wu(c,LWU); k=hui(t+.2); i=int((t+.2)/1.05)
    for w,x,l in (('dz2',-2.45,.0),('dz1',-1.55,.0)): c.M(w,x,7.5,sit=True,eyes='half' if t<3 else 'open',mouth='flat',look=(5,0),lean=.03,tilt=.05 if w=='dz1' else -.04,armR=-.5,eR=-.9,armL=.5,eL=.9)
    LF(c,.25,6.2,sweat=t>1.6,faceExtra=mei('nu'),armR=-2.20+1.05*k,eR=-.10-.12*k,armL=.45,eL=-.7,fR='fist',handR=dao_(-6),lean=-.05+.20*k,hy=3*k,tilt=.05*k,hx=2*k)

@tk(1,0,1,1,'LW',LWL,[(1,0,R_(.35,1.30,2.10,.25,1.22,6.2,1380),4.6),(1,1,R_(.28,1.28,2.85,.27,1.24,6.2,1470),4)])
def _(c):
    t=c.t; wu(c,LWU); a=sm_(.5,1.2,t); b=sm_(3.1,3.45,t); d=sm_(3.95,4.4,t); g=t>3.55
    LF(c,.25,6.2,eyes='half' if t<3.1 else 'closed' if t<4.3 else 'open',look=(5,-1) if .7<t<3.1 else (0,0),faceExtra=mei('ping') if t<4.3 else mei('nu'),armR=(-.3-1.79*a-.28*b)*(1-d)-1.3*d,eR=(-.4-1.38*a-.76*b)*(1-d)-1.75*d,handR=n_(wan,'wan') if b<.55 else None,over=zui(not g) if (b>=.55 and d<.25) else None,fR='open' if t<4.1 else 'fist',tilt=-.02-.16*b*(1-d),lean=-.06*b*(1-d),armL=.18,eL=-.35)

@tk(2,0,2,1,'LW',LWL,[(2,0,CL,5.6)])
def _(c):
    t=c.t; wu(c,LWU); k=sm_(1.35,1.52,t); w=sm_(.35,1.0,t)
    c.M('dz2',-2.05,7.3,eyes='open',mouth='flat',look=(5,0)); c.M('dz1',-1.25,7.5,eyes='open',mouth='flat',look=(5,0))
    LF(c,.15+.42*k,6.15,faceExtra=mei('nu'),armR=-.4-2.35*w+1.55*k,eR=-.2,armL=.5,eL=-.6,fR='fist',handR=dao_(-6),lean=-.12*w*(1-k)+.24*k,hy=4*k,hx=-3*w+7*k,sR=0)
    if k>.0: s=min(1.,max(0,(t-1.36)/.26)); c.F(lambda F,J:F.rib([J(.75+2.9*u*s,1.02-.26*u*s+.10*math.sin(3.1*u),6.0)[0] for u in np.linspace(0,1,22)],J(1,1,6)[1]*.085,(255,250,235),.95*(1-.3*s),True,ta=.5,tb=.3))
    flash(c,.85*sm_(1.55,1.62,t)*(1-sm_(1.70,1.9,t)))

@tk(3,0,3,1,'LK',LKL,[(3,0,CL,5.6),(3,.25,CL,5.6),(3,1,R_(.25,1.35,1.35,.50,1.18,6.5,1160),5.3)])
def _(c):
    t=c.t; wu(c,LWU); flash(c,.55*(1-sm_(0,.35,t))); jolt(c,c.T-c.t+.02,9); w=t>.35; b=sm_(.5,1.1,t); r=sm_(1.7,2.4,t)
    for i,(x,z) in enumerate(ZH): c.F(lambda F,J,x=x,z=z,i=i:[F.dot(*J(x+(.2+.35*q)*math.cos(q*2.3+i)*min(1,t*1.6),.10+.35*(q%4)*.3*min(1,t*2),z-.3)[0],J(x,0,z)[1]*(.05+.05*(q%3)),(196,214,226),.42*max(0,1-t/1.3),False) for q in range(9)])
    for w_,x,z in (('dz2',-2.05,7.3),('dz1',-1.25,7.5)): c.M(w_,x-.35*b,z,eyes='wide' if w else 'open',mouth='flat',look=(5,0),lean=-.10*b,armR=-.1-.9*b,eR=-.2-1.4*b,armL=.1+.8*b,eL=.2+1.2*b,fR='palm' if b>.5 else 'open')
    LF(c,.57,6.15,faceExtra=mei('nu') if t<1.8 else mei('ping'),eyes='open' if t<2.2 else 'open',look=(3,2) if t<1.8 else (5,-1),armR=-1.20-.95*r,eR=-.2-.75*r,armL=.5-.3*r,eL=-.6,fR='fist',handR=dao_(-6 if r<.5 else 6),lean=.22*(1-r),hy=4*(1-r),mouth='flat' if t<3. else 'smile')

@tk(4,0,4,1,'BW',BWL,[(4,0,R_(-.30,.98,1.55,.40,1.32,6.5,1000),4.6),(4,.45,R_(-.20,.92,2.00,.45,1.40,6.5,1020),4.4),(4,1,R_(-.30,.92,1.75,.30,1.40,6.5,1000),4.6)],every=.24)
def _(c): # 比武：对手冲上来，他一刀把剑震飞
    t=c.t; huan(c,sm_(2.3,2.7,t)); a=sm_(.7,1.55,t); w=sm_(.9,1.4,t); k=sm_(1.55,1.70,t); b=sm_(1.68,2.25,t); s=sm_(.8,1.5,t); d=sm_(2.05,2.35,t)
    c.M('dz1',2.75-1.45*a+1.15*b,6.35,flip=True,eyes='open' if t<1.65 else 'wide',mouth='flat' if t<1.65 else 'o' if t<2.6 else 'frown',brow=-.5*(t<1.65),armR=-.9-1.7*s*(1-b)-.9*b*(1-d),eR=-.5,armL=.3+1.4*b*(1-.6*sm_(3.,3.6,t)),eL=.4,fR='fist' if t<1.62 else 'palm',fL='palm' if b>.3 else 'open',handR=n_(jianr,'jianr') if t<1.62 else None,lean=.16*a*(1-b)-.34*b*(1-d),hy=14*d,look=(3,0) if t<1.7 else (-3,-6) if t<3.2 else (3,1),blink=0)
    LF(c,-1.05+.68*sm_(1.2,1.6,t),6.05,blink=0,faceExtra=mei('nu'),look=(4,0),mouth='flat' if t<2.9 else 'smile',armR=-.7-1.75*w*(1-k)-.95*k*(1-.55*sm_(3.0,3.6,t)),eR=-.35+.2*k,armL=.45+.5*k*(1-sm_(3,3.6,t)),eL=-.5+.9*k*(1-sm_(3,3.6,t)),fR='fist',handR=dao_(-6),lean=-.10*w*(1-k)+.22*k*(1-sm_(2.9,3.5,t)),hy=5*k*(1-sm_(2.9,3.5,t)))
    if t>1.62: # 剑翻着跟头飞上去，掉下来插在地上
        u=min(1.,(t-1.62)/1.55); x,y=.95+2.05*u,1.45+3.6*u*(1-u)-1.02*u; r=.8-13.9*u if u<1 else -1.571+.05*math.sin((t-3.17)*30)*math.exp(-(t-3.17)*6); svb(c,'jian',JIAN,600,90,x,y if u<1 else .43,5.75,1.05,rot=r)
    if 1.5<t<2.1:
        q=1-sm_(1.75,2.1,t); m=sm_(1.52,1.70,t); c.F(lambda F,J:(F.rib([J(-.05+1.05*math.sin(a_)*1.05,1.18-.98*math.cos(a_),5.95)[0] for a_ in np.linspace(2.75,2.75-2.3*m,24)],J(1,1,6)[1]*.15,(255,252,240),.85*q,True,ta=.12,tb=.7),F.glow(*J(.95,1.45,6.)[0],J(1,1,6)[1]*.34,(255,236,180),.8*q),[F.rib([J(.95+.75*z*math.cos(a_),1.45+.75*z*math.sin(a_),6.)[0] for z in(.10,.26,.28+.22*(i%3))],J(1,1,6)[1]*.024,(255,240,190),q,True) for i,a_ in enumerate(np.linspace(0,6.2,11))]))
    jolt(c,T(4)+1.62,12); flash(c,.45*sm_(1.58,1.63,t)*(1-sm_(1.66,1.85,t)))

@tk(5,0,5,1,'BW',BWL,[(5,0,R_(-.25,1.12,2.30,-.10,1.20,6.2,1240),3.9),(5,.45,R_(-.25,1.10,2.85,-.18,1.20,6.2,1300),3.4),(5,1,R_(-.55,1.10,2.05,-.65,1.18,6.2,1160),4.2)],every=.24)
def _(c): # 刚要笑，脸色一变，捂着胸口转身就走
    t=c.t; huan(c,1.,1-sm_(4.0,4.6,t)); p=sm_(1.75,2.15,t); g=t>3.25; u=sm_(3.35,6.6,t); s=.018*math.sin(t*26)*p*(t<3.4)
    LF(c,-.10-3.5*u+s,6.05,flip=g,blink=9 if p>0 else 0,eyes='happy' if .7<t<1.75 else 'strain' if 1.75<=t<3.0 else 'open',mouth='smile' if t<1.8 else 'frown',sweat=t>1.9,faceExtra=mei('ping') if t<1.75 else mei('tong'),look=(3,0) if t<3.1 else (-6,0) if t<3.3 else (3,2),armR=-.45-.45*p,eR=-.35-1.85*p,fR='open',armL=.30+.1*p,eL=-.35,fL='fist',handL=dao_(18),lean=.02+.18*p,tilt=.02+.10*p,hy=5*p)
    for w,x0,x1,z in(('dz2',2.6,1.15,6.5),('dz1',3.3,1.85,6.75)): # 两个师弟跑过来道喜，扑了个空
        a=sm_(1.9,3.3,t); d=sm_(3.9,4.4,t); c.M(w,x0-(x0-x1)*a,z,flip=True,eyes='happy' if t<3.9 else 'open',mouth='smile' if t<3.9 else 'flat',armR=-2.2*(1-d)-.3*d,eR=-.3,armL=2.1*(1-d)+.2*d,eL=.3*(1-d)-.4*d,fR='fist' if t<4 else 'open',look=(5,0),tilt=.09*d*(1 if w=='dz2' else -1))

@tk(6,0,6,1,'XC',XCL,[(6,0,R_(.15,1.30,.55,.10,1.05,6.2,1080),5.6),(6,.55,R_(.25,1.25,.85,.25,.98,6.2,1130),5.4),(6,1,R_(.45,1.15,1.25,.45,.85,6.2,1210),5)],fade=.45,every=.24)
def _(c):
    t=c.t; u=sm_(.3,3.1,t); x=-3.3+2.55*u; see=t>1.9; w=t>3.3
    HL(c,x,6.25,y=Y(x,6.25),eyes='wide' if w else 'open',look=(5,3) if see else (2,0),armR=-.15 if not w else -.75,eR=-.25 if not w else -.9,armL=.12 if not w else .45,lean=.0 if not w else .12,tilt=0 if not see else .04)
    f=sm_(2.75,3.35,t); b=.03*math.sin(t*9)*(t<2.75); k=min(1.,max(0,(t-3.35)/.5)); bo=.05*math.sin(math.pi*k)*(k<1)
    c.M('lfy' if f<.62 else 'lfyt',1.72+.16*f,6.0,y=Y(1.3,6.0)+.13*f+bo,rot=1.23*f,snap=f>0,contact=0 if f>.3 else 1,blink=9 if f>0 else 0,eyes='strain',mouth='flat',faceExtra=mei('tong'),sweat=t>.8,lean=(.30+b)*(1-f)+.06*f,tilt=.14+b,hy=6+2*math.sin(t*9)*(t<2.75),armR=.30,eR=-1.55,armL=-.62,eL=-1.05)

@tk(7,0,7,1,'XC',XCL,[(7,0,R_(.62,1.02,1.75,.58,.66,6.2,1430),5),(7,1,R_(.66,.98,2.15,.62,.64,6.2,1500),4.6)],every=.24)
def _(c):
    t=c.t; Z=(1.05,1.75,2.45); n=sum(t>=z for z in Z); ok=t>3.1; p=0.
    for z in Z: p=max(p,sm_(z-.34,z-.02,t)*(1-sm_(z+.10,z+.34,t)))
    tang(c,eyes='strain' if not ok else 'closed' if t<4.1 else 'open',look=(0,-5),faceExtra=zhen_(n),sweat=t<3.1,armR=-.25 if not ok else -.1,eR=-1.5 if not ok else -.5,eL=-1.4 if not ok else -.7)
    dun(c,blink=9 if p>.2 else 0,lean=.10+.10*p,armR=-1.05-.72*p,eR=-.75+.62*p,handR=n_(nazhen,'nazhen') if (n<3 and p<.97) else None)

@tk(8,0,8,1,'XC',XCL,[(8,0,R_(.50,1.00,2.35,.46,.70,6.2,1500),4.5),(8,1,R_(.52,.98,2.85,.50,.70,6.2,1560),4)],every=.24)
def _(c):
    t=c.t; a=sm_(.4,1.0,t); b=sm_(3.9,4.5,t); d=sm_(4.75,5.2,t); q=t>4.62; he=2.0<t<3.7 # 举着那颗药，犹豫，还是喂给他
    tang(c,eyes='open' if t<4.5 else 'closed',look=(-5,-6),faceExtra=zhen_(3,'jing' if t<4.6 else 'ping'))
    dun(c,dx=.40*b*(1-d),walk=False,stR=1+.14*b*(1-d),armR=-1.05-.95*a+.30*b*(1-d)+.95*d,eR=-.75-.55*a+1.15*b*(1-d)+.55*d,handR=n_(wan,'wan') if (a>.15 and not q) else None,look=(6,-1) if .8<t<2. else (6,5),eyes='half' if he else 'open',tilt=.10-.10*he,lean=.10+.16*b*(1-d),brow=.35 if t<4.2 else 0)

@tk(9,0,9,1,'XD',XDL,[(9,0,R_(.05,1.10,.95,.05,1.08,6.1,1200),5.4),(9,.45,R_(.05,1.08,1.25,.05,1.10,6.1,1250),5),(9,1,R_(-.02,1.10,2.05,-.02,1.17,6.1,1340),4.4)],fade=.5,every=.24)
def _(c):
    t=c.t-.3; s=sm_(1.05,1.30,t)
    HL(c,-.62,6.15,y=Y(-.6,6.15),flip=t<.95,eyes='open' if t<1.2 else 'wide' if t<3.4 else 'open',look=(0,2) if t<.95 else (4,0) if t<1.9 else (6,7) if t<3.2 else (6,-2),brow=.0 if t<1.2 else .35,lean=.0 if t<1.2 else -.09,tilt=0 if t<1.2 else -.05,armR=-.2 if t<1.2 else -.55,eR=-.8 if t<1.2 else -1.35,armL=.2 if t<1.2 else .62,eL=-.4 if t<1.2 else 1.25,fR='palm' if t>1.2 else 'open')
    LF(c,.95-.24*s,5.80,y=Y(.9,5.8),flip=True,eyes='half',mouth='frown',faceExtra=mei('nu'),lean=.02+.08*s,armR=-.35-1.42*s,eR=-.55+.50*s,handR=dao_(4 if s>.3 else 30),fR='fist',armL=.35,eL=-.5)

@tk(10,0,10,1,'XD',XDL,[(10,0,R_(-.40,.62,3.55,-.52,.60,6.1,1650),2.6),(10,1,R_(-.44,.62,3.80,-.54,.60,6.1,1700),2.4)],every=.24)
def _(c): # 袖口：手一直搭在铁筒上
    t=c.t; k=sm_(.4,1.3,t); HL(c,-.62,6.15,y=Y(-.6,6.15),eyes='open',look=(6,-2),lean=-.09,armR=-.45,eR=-1.2,fR='palm',armL=.10+.10*k,eL=-.30-1.05*k,handL=n_(tong,'tong'),fL='fist')
    LF(c,.71,5.80,y=Y(.7,5.8),flip=True,eyes='half',mouth='frown',faceExtra=mei('nu'),lean=.10,armR=-1.77,eR=-.05,handR=dao_(4),fR='fist',armL=.35,eL=-.5)

@tk(11,0,11,1,'XD',XDL,[(11,0,R_(.05,1.10,1.55,.05,1.10,6.1,1290),4.8),(11,1,R_(.08,1.08,2.25,.08,1.10,6.1,1370),4.2)],every=.24)
def _(c): # 递药瓶，刀放下，接过去
    t=c.t; a=sm_(.5,1.2,t); s=1-sm_(2.4,3.2,t); g=t>4.45; r=sm_(3.7,4.4,t); d=sm_(4.6,5.2,t)
    HL(c,-.62,6.15,y=Y(-.6,6.15),eyes='open' if t<4.9 else 'happy',mouth='flat' if t<4.9 else 'smile',look=(6,0),lean=-.06*(1-a)+.05*a,armR=-.45-.70*a+.65*d,eR=-1.2+.95*a-.3*d,handR=n_(yao,'yao') if (a>.2 and not g) else None,armL=.2,eL=-.6)
    LF(c,.75,5.80,y=Y(.7,5.8),flip=True,eyes='half' if t<1.6 else 'open',look=(5,3) if t>1.4 else (0,0),mouth='frown' if t<3.6 else 'flat',faceExtra=mei('nu') if t<2.6 else mei('ping'),lean=.08*s,armR=-.30-1.47*s,eR=-.35+.30*s,handR=dao_(4 if s>.4 else 24),fR='fist',armL=.35+0*r,eL=-.5) if r<=0 else LF(c,.75,5.80,y=Y(.7,5.8),flip=True,eyes='open',look=(5,3),mouth='flat' if t<5.2 else 'smile',faceExtra=mei('ping'),armR=-.30,eR=-.35,handR=dao_(24),fR='fist',armL=.35-1.85*r+.75*d,eL=-.5+.35*r-1.0*d,handL=n_(yao,'yao') if g else None)

@tk(12,0,12,1,'XD',XDL,[(12,0,R_(.10,1.18,1.65,.05,1.22,6.1,1230),4.6),(12,1,R_(.05,1.18,2.15,-.02,1.25,6.1,1290),4.1)],fade=.35,every=.24)
def _(c): # 他拍胸口：要什么尽管说。韩立竖起一根手指，只要一本剑谱
    t=c.t; p=sm_(.5,.85,t)*(1-sm_(1.9,2.3,t)); d=.12*abs(math.sin((t-.85)*6.5))*(.85<t<1.95); a=sm_(2.1,2.6,t); q=sm_(2.7,3.05,t); w=t>4.1
    LF(c,.80,5.95,y=Y(.8,5.95),flip=True,eyes='open' if t<4.1 else 'happy',mouth='smile',faceExtra=mei('ping') if t<3. else mei('jing') if t<4. else mei('ping'),look=(3,0) if t<2.9 else (4,-5) if t<4.1 else (3,0),armR=-.35-.42*p,eR=-.45-1.75*p+d*2,fR='open',armL=.25+.5*sm_(4.1,4.6,t),eL=-.4,tilt=-.03+.03*math.sin(t*9)*w,lean=-.05*p,hy=2.5*abs(math.sin(t*9))*w)
    HL(c,-.72,6.15,y=Y(-.7,6.15),eyes='open',look=(5,0),armR=-.25-1.72*a,eR=-.35-1.20*a,fR='fist' if a>.3 else 'open',handR=n_(yizhi,'yizhi') if a>.3 else None,armL=.15,eL=-.35,tilt=.05*a,mouth='flat')
    q>.02 and svb(c,'pao1',PAO,420,330,-1.02,1.78+.03*math.sin(t*2.2),6.05,.98*(.6+.4*q))

@tk(13,0,13,1,'XD',XDL,[(13,0,R_(.00,1.15,1.70,-.05,1.18,6.1,1150),4.6),(13,.5,R_(-.05,1.10,1.45,-.10,1.25,6.1,1100),4.8),(13,1,R_(-.25,1.12,1.95,-.30,1.22,6.1,1150),4.4)],every=.24)
def _(c): # 他扛来一大包往下倒，书堆得比韩立还高
    t=c.t; X0,Z0=-.72,5.80; y0=Y(X0,Z0); g=sm_(.6,1.1,t); e=t>5.0; o=sm_(5.5,6.1,t); h=sm_(6.3,6.75,t)
    HL(c,X0-.03-.88*o,6.42,y=Y(X0,6.42),flip=False,eyes='open' if t<1.3 else 'wide' if t<6.8 else 'half',mouth='flat' if t<1.6 else 'o' if t<3.3 else 'flat',look=(5,0) if t<1.2 else (3,-7) if t<5.4 else (6,-5),lean=-.05*g-.0*o,tilt=.02+.12*o,armR=-.4-.9*g*(1-sm_(4.8,5.3,t)),eR=-.8,fR='palm' if g>.3 else 'open',armL=.3+.5*g*(1-o),eL=.6*g)
    for i in range(34): # 一本本落下来，三本一层，越往上越窄
        lay,n0=0,0
        for L_,n in enumerate((4,4,4,3,3,3,3,2,2,2,2,1,1)):
            if i<n0+n: lay=L_; k=i-n0; m=n; break
            n0+=n
        T1=1.15+i*.112; f=min(1.,(t-T1)/.34); r=np.random.RandomState(i)
        if f<=0: continue
        x1=X0+(k-(m-1)/2)*.40+r.uniform(-.05,.05); y1=y0+lay*.128; q=f*f; x=.12+(x1-.12)*f; y=1.98+(y1-1.98)*q; svb(c,'shu%d'%(i%5),SHU(i%5),300,84,x,y,Z0-.012*(i%4),.46,rot=(1-f)*(2.2 if i%2 else -2.6)+r.uniform(-.05,.05)*(f>=1))
    b=1-sm_(4.95,5.3,t); s=.05*math.sin(t*21)*(1.1<t<4.95)
    v=sm_(5.0,5.35,t); (g<1 or v<1) and svb(c,'bao',BAO,300,360,1.62-.58*g+.55*v+s*.3,(y0+.02)*(1-g)+1.98*g-1.75*v+s,6.08,.86,rot=1.72*g*(1-v)-.12*(1-g)) if t<1.1 or t<5.35 else None; g>=1 and t>=5.35 and svb(c,'bao',BAO,300,360,1.59,y0,6.3,.80,rot=-.10)
    top=t>6.3; z=sm_(5.35,5.75,t)*(1-sm_(6.25,6.45,t)) # 从怀里又摸出一本，搁到最上头
    LF(c,.88-.42*z,5.95,y=Y(.88,5.95),flip=True,eyes='open' if t<5.1 else 'happy' if t>6.6 else 'open',mouth='smile',faceExtra=mei('ping') if t>5 else mei('nu'),look=(4,-3),armR=(-.4-1.95*g)*b-(1-b)*(.35+2.25*z),eR=-.25-.25*(1-b)*(1-z)-.9*h,armL=(.45+1.95*g)*b+(1-b)*(.35+.35*h),eL=(-.35+.5*g)*b-(1-b)*(.35+1.15*h),fR='fist' if t<5 else 'open',handR=n_(shuben,'shuben') if 5.4<t<6.35 else None,lean=-.06*g*b+.10*z,hy=3*abs(s)*20*b)
    if t>6.35: svb(c,'shu3',SHU(3),300,84,X0+.02,y0+13*.128+.05*(1-sm_(6.35,6.5,t)),Z0-.02,.46,rot=.05)

@tk(14,0,14,1,'SX',SXL,[(14,0,R_(.95,1.10,2.75,1.45,1.18,8.2,1330),6.2),(14,.40,R_(.75,1.10,2.45,1.05,1.20,7.8,1230),5.),(14,1,R_(.25,1.10,2.05,.42,1.24,7.2,1130),4)],fade=.45,every=.24)
def _(c): # 坡下袖儿在晾草药，回头笑着招手；树下的人看傻了
    t=c.t; g=t>1.9; h=sm_(2.2,2.6,t)*(1-sm_(5.0,5.5,t)); u=sm_(.2,1.5,t)
    c.M('xiu',3.05-.43*u,10.95,flip=g,eyes='open' if t<2.1 else 'happy',mouth='flat' if t<1.9 else 'smile',look=(4,2),armR=-1.25-.12*math.sin(t*5)*(not g)-1.25*h,eR=-.35-.35*h*math.sin(t*9),fR='palm' if h>.3 else 'open',armL=.35,eL=-.6,size=1.02,tilt=.05*h)
    LF(c,-.36,5.30,y=.095,chair=True,blink=0,eyes='open' if t<3.4 else 'happy',mouth='smile',faceExtra=mei('jing') if t<3.4 else mei('ping'),look=(6,-1),armR=-1.62,eR=-2.25,armL=.3,eL=-.7,lean=.05+.03*math.sin(t*1.7),tilt=.10+.05*math.sin(t*1.7))
    HL(c,-1.70,5.22,y=.095,chair=True,eyes='open' if t<4.9 else 'half',look=(6,-1) if t<4.4 else (4,1),armR=-.35,eR=-.9,armL=.3,eL=-.8); yinye_(c)

@tk(15,0,15,1,'SX',SXL,[(15,0,R_(-.65,1.12,1.65,-.95,1.05,5.6,1140),3.7),(15,1,R_(-.60,1.12,2.15,-.75,1.05,5.6,1220),3.2)],every=.24)
def _(c): # 韩立把药瓶举到他眼前晃了晃，他笑停住了
    t=c.t; a=sm_(.7,1.2,t); k=1.2<t<2.9; s=math.sin(t*17)*k; r=sm_(4.3,4.9,t); d=sm_(4.95,5.6,t); w=t>2.2
    c.M('xiu',2.62,10.95,flip=True,eyes='happy',mouth='smile',armR=-.6,eR=-.5,armL=.2,eL=-.4,size=1.02)
    HL(c,-1.70,5.22,y=.095,chair=True,blink=0,eyes='open' if t<4.8 else 'half',look=(6,1),armR=-.35-1.27*a*(1-d)+.10*s-.2*d,eR=-.9+.35*a+.10*s,handR=n_(yaoda,'yaoda') if a>.15 and t<4.92 else None,armL=.3,eL=-.8,tilt=.04)
    LF(c,-.36,5.30,y=.095,chair=True,blink=0,eyes='happy' if t<1.9 else 'wide' if t<2.6 else 'open' if t<5.8 else 'half',mouth='smile' if t<2.3 else 'flat',faceExtra=mei('ping') if t<1.9 else mei('jing') if t<2.6 else mei('tong'),look=(6,-1) if t<1.9 else (-7,2) if t<3.3 else (7,-1) if t<4.2 else (-6,3) if t<4.9 else (1,6),armR=-1.62+1.22*sm_(2.0,2.4,t),eR=-2.25+1.35*sm_(2.0,2.4,t),armL=.3+.95*r-.95*d,eL=-.7+.65*r-1.0*d,fL='open',handL=n_(yao,'yao') if t>4.92 else None,lean=.05-.08*sm_(1.9,2.2,t)+.08*sm_(5.2,6.,t),tilt=.10-.16*sm_(1.9,2.2,t)+.16*sm_(5.2,6.,t)); yinye_(c)
    if k: c.F(lambda F,J:[F.rib([J(-1.06+z*.20+.04*z*math.cos(a_),1.34+.12*math.sin(a_),5.15)[0] for a_ in np.linspace(-1.0,1.0,8)],J(1,1,5.7)[1]*.020,(70,52,46),.85*(.5+.5*abs(s)),False,ta=.3,tb=.3) for z in(-1,1)])

@tk(16,0,16,1,'TH',THL,[(16,0,R_(-.55,1.15,.95,.10,1.85,8.0,1120),6.4),(16,1,R_(-.40,1.12,1.45,-.05,1.60,7.6,1190),5.4)],fade=.6,every=.24)
def _(c): # 一身破烂逃回来，身后山上全是火光
    t=c.t; huo(c); u=sm_(.0,3.5,t); x,z=1.75-1.55*u,9.3-3.1*u; f=sm_(3.3,3.65,t); q=math.sin(t*8.5)*(1-f)
    c.M('lfyp',x,z,flip=True,eyes='strain' if t<1.0 or t>3.3 else 'open',mouth='frown',sweat=True,look=(3,2) if not 1.7<t<2.4 else (-6,-2),lean=.24+.03*q+.16*f,tilt=.06+.04*q,hy=5+12*f,armR=-.75-.12*q,eR=-.25,fR='fist',handR=dao_(8),armL=.55-.5*f,eL=-1.5,rot=.03*q)
    v=sm_(1.6,3.3,t); HL(c,-3.2+2.10*v,6.1,eyes='wide' if t>1.5 else 'open',look=(5,0),mouth='flat' if t<2.4 else 'frown',armR=-.4-1.0*sm_(2.6,3.4,t),eR=-.5,armL=.35+.5*sm_(2.6,3.4,t),eL=.2,lean=.14*v*(1-f)+.05,brow=.5)

@tk(17,0,17,1,'TH',THL,[(17,0,R_(-.45,1.02,2.15,-.30,1.22,6.3,1300),4.1),(17,.45,R_(-.45,1.02,2.0,-.25,1.27,6.5,1280),4.2),(17,1,R_(-.55,1.05,1.05,-.10,1.70,7.4,1130),5.4)],every=.24)
def _(c): # 韩立扶住他，他抬手指着身后的山，韩立看过去，脸沉下来
    t=c.t; huo(c); a=sm_(1.1,1.6,t); b=math.sin(t*6.5)
    c.M('lfyp',.26,6.2,flip=True,eyes='strain' if t<.9 else 'open',mouth='frown',sweat=True,look=(4,-3) if t<1.3 else (-6,-2) if t<2.6 else (4,-1),lean=.34-.16*a+.02*b*(1-a),tilt=.10-.05*a,hy=17-9*a+1.2*b,armR=-.75,eR=-.25,fR='fist',handR=dao_(8),armL=.05+1.75*a,eL=-1.5+1.6*a,fL='jue' if a>.4 else 'open')
    HL(c,-.92,6.05,eyes='wide' if t<2.0 else 'open',look=(6,2) if t<1.5 else (6,-6),mouth='frown' if t<2.6 else 'flat',armR=-1.45,eR=-.15,fR='open',armL=.2+.2*(t>2.6),eL=-.5,lean=.16-.14*sm_(1.5,2.1,t),brow=.6 if t<2.4 else -.7)

@tk(18,0,18,1,'SQ1',SQ1L,[(18,0,R_(3.3,1.15,1.35,3.15,1.42,7.6,1360),6.2),(18,.35,R_(3.0,1.15,1.35,2.70,1.42,7.6,1330),6.2),(18,1,R_(-.7,1.20,.45,-.75,1.50,7.4,1060),6.4)],fade=.45,every=.24)
def _(c): # 两边人马对站：野狼帮人多，得意；这边一个个耷拉着脸，中间只站着袖儿
    t=c.t; bei_(c,False); du(c,t); c.M('xiub',-2.62,5.92,eyes='open',mouth='frown',look=(5,-1),armR=-1.05,eR=-1.35,armL=.5,eL=-1.1,brow=.7)
    LF(c,-5.6+1.15*sm_(2.6,4.6,t),6.10,look=(4,0),armR=-.25,eR=-.35); HL(c,-6.6+1.08*sm_(2.7,4.8,t),6.30,look=(4,0),armR=-.2,eR=-.4)

@tk(19,0,19,1,'SQ1',SQ1L,[(19,0,R_(-4.60,1.12,2.55,-4.70,1.16,6.2,1290),3.8),(19,.40,R_(-4.60,1.12,2.65,-4.68,1.16,6.2,1300),3.7),(19,.62,R_(-3.25,1.12,2.65,-2.95,1.14,6.0,1300),3.5),(19,1,R_(-3.20,1.12,2.75,-3.05,1.14,6.0,1270),3.5)],every=.24)
def _(c): # 他一眼看见袖儿也在场上
    t=c.t; bei_(c); w=t>1.1; g=t>3.2
    LF(c,-4.45+.0*w,6.10,eyes='open' if not w else 'wide' if t<4.2 else 'open',mouth='flat' if t<1.3 else 'o' if t<2.4 else 'frown',faceExtra=mei('ping') if not w else mei('jing') if t<4.2 else mei('nu'),look=(2,0) if not w else (6,0),armR=-.25-.45*sm_(1.2,1.6,t),eR=-.35-.4*sm_(1.2,1.6,t),fR='open' if t<4.2 else 'fist',armL=.2,eL=-.4,lean=.10*sm_(1.1,1.5,t))
    HL(c,-5.52,6.30,look=(6,0) if t>.8 else (3,0),eyes='open',armR=-.2,eR=-.4,armL=.2,eL=-.4)
    c.M('xiub',-2.62,5.92,flip=g,eyes='open' if t<3.4 else 'wide' if t<4.2 else 'open',mouth='frown',look=(5,-1) if not g else (4,-1),armR=-.95,eR=-1.35,armL=.5,eL=-1.1,brow=.7)

@tk(20,0,20,1,'SQ1',SQ1L,[(20,0,R_(-4.10,1.08,2.35,-4.15,1.14,6.2,1250),4),(20,.42,R_(-4.05,1.08,2.45,-4.05,1.14,6.2,1250),4),(20,1,R_(-2.35,1.08,2.05,-2.30,1.16,6.4,1130),4)],every=.24)
def _(c): # 拍拍韩立的肩，自己走进去，从袖儿面前过
    t=c.t; bei_(c); p=sm_(.7,1.1,t)*(1-sm_(2.0,2.4,t)); d=.10*max(0,math.sin((t-1.1)*7.2))*(1.1<t<1.98); g=t>2.3; u=sm_(2.4,5.3,t); x=-4.45+3.65*u
    HL(c,-5.52,6.30,eyes='open' if t<2.2 else 'wide' if t<3.0 else 'open',look=(6,-1),mouth='flat' if t<2.8 else 'frown',tilt=.03*p,lean=.02+.03*d*8*(t<2),armR=-.2-.9*sm_(2.7,3.2,t),eR=-.4,armL=.2,eL=-.4,brow=.4*(t>2.6))
    c.M('xiub',-2.62,5.92,flip=x<-2.7,eyes='open' if x<-3.4 else 'wide' if t<4.6 else 'open',mouth='frown',look=(3,-1),armR=-.95-.5*sm_(4.3,4.8,t),eR=-1.35,armL=.5,eL=-1.1,brow=.7)
    LF(c,x,6.10+.18*u,flip=not g and t>.45,eyes='open',look=(5,0) if t<.45 else (3,1),mouth='flat' if t<.9 else 'smile' if t<2.3 else 'flat',faceExtra=mei('ping'),armR=-.25-(1.22-d)*p,eR=-.35+.20*p,fR='palm' if p>.5 else 'open',armL=.2,eL=-.4,tilt=.04*p)

@tk(21,0,21,1,'SQ1',SQ1L,[(21,0,R_(.05,1.12,2.75,.30,1.16,6.9,1330),4),(21,.58,R_(.05,1.12,2.95,.28,1.16,6.9,1330),4),(21,1,R_(-1.05,1.08,2.35,-1.10,1.16,6.6,1230),4)],every=.24)
def _(c): # 写下自己的名字，转身站到袖儿跟前
    t=c.t; bei_(c); i,k,q=xie(t,.55,3); W=0<=q<3.05; [zi(c,1,j) for j in range(3) if q>j+.62]; e=sm_(.1,.5,t)*(1-sm_(3.0,3.35,t)); y=i+sm_(.75,1.,k)*(i<2); g=t>3.35; u=sm_(3.45,4.75,t); x=-.19-1.43*u
    c.M('xiub',-2.62,5.92,eyes='open' if t<4.6 else 'open',mouth='frown' if t<5.0 else 'flat',look=(5,-1),armR=-1.25+.3*sm_(4.7,5.2,t),eR=-1.35,armL=.5,eL=-1.1,brow=.7)
    LF(c,x,6.28,flip=g,eyes='open',mouth='flat' if t<3.2 else 'smile',look=(4,-2+2.*i) if t<3. else (3,1),faceExtra=mei('ping'),armR=(-.25-(2.20-.27*y+.07*math.sin(t*19)*W*(k<.7))*e)*(1-0*u)-.70*sm_(4.6,5.1,t),eR=-.30*(1-e)-.06*e-.25*sm_(4.6,5.1,t),fR='open',handR=n_(bi,'bi') if t<3.2 else None,armL=.25,eL=-.5,lean=.05*e)

@tk(22,0,22,1,'SQ2',SQ2L,[(22,0,R_(-.75,1.04,1.72,-.35,1.26,6.8,1050),4),(22,1,R_(-.40,1.04,1.95,.02,1.24,6.8,1130),4)],every=.24)
def _(c): # 韩立从后面走过来，也拿起笔；厉飞雨回头愣住，笑了
    t=c.t; bei_(c); u=sm_(0,2.3,t); xx,zz=-3.9+3.40*u,7.45-1.15*sm_(1.1,2.3,t); i,k,q=xie(t,2.95,2,.85); W=0<=q<2.05; [zi(c,2,j) for j in range(2) if q>j+.62]; e=sm_(2.45,2.85,t)*(1-sm_(4.75,5.1,t)); y=i+sm_(.75,1.,k)*(i<1); b=t>1.75
    HL(c,xx,zz,flip=t>5.12,eyes='open' if t<5.4 else 'happy',mouth='flat' if t<4.8 else 'smile',look=(4,-1) if t<5.12 else (3,0),armR=-.25-(2.20-.27*y+.07*math.sin(t*19)*W*(k<.7))*e,eR=-.30*(1-e)-.06*e,handR=n_(bi,'bi') if e>.08 else None,armL=.25,eL=-.5,lean=.04*e)
    c.M('xiub',-2.62,5.92,eyes='open' if t<4.4 else 'happy',mouth='flat' if t<3.9 else 'smile',look=(3,0) if not b else (6,-1),armR=-.95,eR=-1.35,armL=.4,eL=-.9,brow=.5*(1-sm_(3.6,4.,t)))
    LF(c,-1.62,6.28,flip=not b,eyes='open' if t<1.95 else 'wide' if t<3.7 else 'open' if t<4.5 else 'happy',mouth='smile' if t<1.75 or t>3.9 else 'flat',faceExtra=mei('ping') if t<1.95 or t>3.7 else mei('jing'),look=(3,1) if not b else (6,-1),armR=-.95 if not b else -.30,eR=-.55 if not b else -.4,armL=.3 if not b else 1.0,eL=-.4 if not b else .35,tilt=.05 if not b else -.02)

@tk(23,0,23,1,'SQ3',SQ3L,[(23,0,R_(1.75,1.15,1.55,1.85,1.58,7.0,1120),5.4),(23,.42,R_(1.35,1.15,1.65,1.35,1.58,7.0,1120),5.2),(23,.64,R_(-.65,1.10,1.55,-.55,1.36,6.4,1150),4.7),(23,1,R_(-.75,1.10,2.15,-.70,1.20,6.3,1150),4.1)],fade=.35,every=.24)
def _(c): # 金光上人放出飞剑，直奔三个人。韩立抬手，两根手指夹住了
    t=c.t; bei_(c,False); a=sm_(.5,1.1,t); th=sm_(2.05,2.2,t); du(c,t,armR=-.4-2.2*a+1.1*th,eR=-1.6+1.4*a,mouth='smile'); Tz=2.62; q=t>=Tz; k=sm_(2.05,Tz,t)
    x,y,z=(2.05,1.0+1.05*a+.04*math.sin(t*6),6.7) if t<2.05 else (2.05-1.83*k**1.4,2.05-1.08*k,6.7-.20*k); r=-1.2*(1-sm_(1.3,1.9,t)) if t<2.05 else .45*(1-k); j=.02*math.sin(t*70)*math.exp(-max(0,t-Tz)*3)*q
    c.M('xiub',-2.62,5.92,eyes='open' if t<1.6 else 'wide' if t<3.8 else 'open',mouth='flat' if t<1.6 else 'frown',look=(6,-1),armR=-.95,eR=-1.35,armL=.4,eL=-.9,lean=-.08*sm_(1.8,2.2,t),brow=.5)
    LF(c,-1.62-.12*sm_(2.,2.3,t),6.28,blink=0,eyes='open' if t<1.5 else 'wide',mouth='flat' if t<2.2 else 'frown',faceExtra=mei('ping') if t<1.5 else mei('jing'),look=(6,-1),armR=-.4-.6*sm_(1.9,2.2,t),eR=-.4,armL=.3+.85*sm_(1.9,2.2,t),eL=.35,fL='palm',lean=.05)
    HL(c,-.50+.06*sm_(2.3,2.6,t),6.30,blink=0,look=(6,-1),armR=-.30-1.34*sm_(2.3,2.58,t),eR=-.35+.25*sm_(2.3,2.58,t),fR='jue' if t>2.35 else 'open',armL=.15,eL=-.3,lean=-.05*sm_(Tz,Tz+.08,t)*(1-sm_(3.,3.5,t)))
    if a>.05: svb(c,'fjian',FJIAN,560,110,x+.42+j,y-.08,z-.35,.98*(.4+.6*a),rot=r); c.F(lambda F,J:F.glow(*J(x+.35,y,z)[0],J(x,y,z)[1]*(.38+.05*math.sin(t*9)),(120,215,255),.38*a))
    if 2.05<t<Tz+.12: c.F(lambda F,J:F.rib([J(x+.8+1.3*min(1,k*1.5)*u,y+.32*u,z)[0] for u in np.linspace(0,1,14)],J(x,y,z)[1]*.10,(150,225,255),.75*(1-sm_(Tz,Tz+.12,t)),True,ta=.1,tb=.9))
    if q: c.F(lambda F,J:[F.rib([J(.24+.5*e*math.cos(b),1.0+.5*e*math.sin(b),6.0)[0] for e in(.08+.5*(t-Tz),.22+1.0*(t-Tz),.30+1.4*(t-Tz))],J(1,1,6)[1]*.018,(170,235,255),max(0,1-(t-Tz)/.4),True) for b in np.linspace(.2,6.1,10)])
    jolt(c,T(23)+Tz,9)

@tk(24,0,24,1,'SQ3',SQ3L,[(24,0,R_(-.55,1.16,2.75,-.25,1.20,6.3,1330),3.5),(24,1,R_(-.50,1.16,3.05,-.18,1.20,6.3,1360),3.2)],every=.24)
def _(c): # 韩立两指一折，剑断了；另一只手心里冒出一团火
    t=c.t; bei_(c,False); k=t>1.0; a=sm_(1.6,2.1,t); s=sm_(1.9,3.0,t); n=sm_(.75,1.0,t)
    LF(c,-1.74,6.28,blink=0,eyes='wide',mouth='flat' if t<1.1 else 'o',faceExtra=mei('jing'),look=(6,-1) if t<2 else (6,1),armR=-1.0,eR=-.4,armL=1.15,eL=.35,fL='palm'); c.M('xiub',-2.62,5.92,eyes='wide',mouth='frown',look=(6,0),armR=-.95,eR=-1.35,armL=.4,eL=-.9)
    HL(c,-.44,6.30,blink=0,eyes='open' if t<1.5 else 'half',brow=0,look=(6,-1),armR=(-1.64+.06*n)*(1-a)-1.30*a,eR=-.10-.16*n*(t<1.2)-.42*a,fR='jue' if t<1.65 else 'palm',armL=.15,eL=-.3)
    if not k: svb(c,'fjian',FJIAN,560,110,.64,.89+.006*math.sin(t*50)*(1-n),6.15,.98,rot=.10*n)
    else: [svb(c,nm,sv,300,110,.64+dx+vx*(t-1),.89+.9*(t-1)*(i==1)*.6-2.6*(t-1)**2,6.15,.52,rot=(2.5,-3.4)[i]*(t-1)) for i,(nm,sv,dx,vx) in enumerate((('fj1',FJ1,-.22,-.12),('fj2',FJ2,.24,.9))) if .89-2.6*(t-1)**2>-.2]
    if k and t<1.5: c.F(lambda F,J:[F.rib([J(.62+e*math.cos(b),1.0+e*math.sin(b),6.0)[0] for e in(.05+.8*(t-1),.16+1.4*(t-1))],J(1,1,6)[1]*.02,(170,235,255),1-(t-1)/.5,True) for b in np.linspace(.2,6.1,9)])
    if s>.02: fire(c,.27,.80,6.2,.95*s,1.)

@tk(25,0,25,1,'SQ3',SQ3L,[(25,0,R_(.70,1.20,.55,.95,1.58,7.0,1050),6.2),(25,.35,R_(.70,1.20,.55,.95,1.58,7.0,1050),6.2),(25,.62,R_(.10,1.15,1.05,.30,1.45,6.8,1060),5.2),(25,1,R_(-1.25,1.12,2.35,-1.25,1.18,6.2,1200),3.9)],every=.24)
def _(c): # 火光一闪，对面空了。他张着嘴，手还护着袖儿
    t=c.t; Th=.95; v=sm_(.40,.58,t); hit=t>=Th; bei_(c,False); f=lambda s:(.30+2.9*min(1,max(0,(s-.56)/(Th-.56))),1.05+.25*math.sin(math.pi*min(1,max(0,(s-.56)/(Th-.56)))),6.2+.9*min(1,max(0,(s-.56)/(Th-.56)))); e=max(0,t-Th)
    if hit: flat(c.w,tex('jiao_',jiaohen),1.7,5.7,6.5,9.6,.05,c.out,op=.80)
    if t<Th+.05: du(c,t+3,armR=-1.4,eR=-.4,ey='wide' if t>.6 else 'half')
    c.M('xiub',-2.62,5.92,eyes='wide' if t<3.6 else 'open',mouth='o' if Th<t<3.4 else 'flat',look=(6,0),armR=-.95-.5*sm_(Th,Th+.3,t)*(1-sm_(2.6,3.2,t)),eR=-1.35,armL=.4,eL=-.9,lean=-.10*sm_(Th,Th+.2,t)*(1-sm_(2.2,3.,t)))
    LF(c,-1.74,6.28,blink=9 if t<4.4 else 0,eyes='wide',mouth='o' if t>Th else 'flat',faceExtra=mei('jing'),look=(6,1) if t<4.6 else (6,-1),armR=-1.0+.6*sm_(1.8,2.4,t),eR=-.4,armL=1.15,eL=.35,fL='palm',lean=-.10*sm_(Th,Th+.15,t)*(1-sm_(1.8,2.4,t)))
    d=sm_(2.6,3.0,t)*(1-sm_(4.0,4.4,t)); HL(c,-.44,6.30,flip=t>4.5,eyes='half' if t<1.6 else 'open',look=(5,0) if t<4.5 else (3,0),armR=-1.30+.10*(1-v)-.35*v*(1-sm_(2.1,2.6,t))+.35*sm_(2.1,2.6,t),eR=-.52+.45*v*(1-sm_(2.1,2.6,t))-.75*d,fR='palm',armL=.15-1.1*d,eL=-.3-.85*d+.12*math.sin(t*15)*d,fL='palm' if d>.3 else 'open',lean=.12*v*(1-sm_(1.6,2.1,t)))
    if t<.56: fire(c,.27,.80,6.2,.95,1.)
    elif t<Th: c.F(lambda F,J:ball(F,J,f,t,.17))
    if hit:
        g=max(0,1-e/1.9)
        for i in range(9): u=(i*.618)%1; fire(c,2.1+3.4*u,.05+.12*(i%3),7.0+2.*((i*.37)%1),(2.9-1.1*e)*(.7+.3*(i%2)) if e<1.9 else .001,g)
        for i in range(14): # 散开的青烟
            u=(i*.618)%1; o=min(1,e/.3)*max(0,1-e/(3.4+.9*(i%3))); o>.02 and svb_(c,'yan%d'%(i%3),YAN,2.0+3.6*u+.2*e*math.sin(i),.15+.30*(i%4)+.42*e,6.9+1.9*((i*.43)%1),(1.1+.45*e)*(.8+.2*(i%3)),.62*o)
        c.F(lambda F,J:[F.dot(*J(2.0+3.6*((i*.618)%1)+.15*math.sin(e*3+i),.2+(.5+.5*((i*.31)%1))*e*.7,6.8+((i*.77)%1)*1.6)[0],J(3,1,7.5)[1]*.013,(90,180,255),max(0,1-e/(2.2+1.6*((i*.53)%1))),True) for i in range(40)])
        q=min(1,e/2.6); svb(c,'toujin',TOUJIN,260,80,3.05+.38*math.sin(e*3.1)*(1-q),1.9*(1-q)+.06,6.75,.50,rot=.55*math.sin(e*3.1+1)*(1-q)) # 只剩一条头巾飘下来
    flash(c,.95*sm_(Th-.03,Th+.03,t)*(1-sm_(Th+.08,Th+.50,t)),(150,215,255)); jolt(c,T(25)+Th,22,5.)

@tk(26,0,26,1,'XG',XGL,[(26,0,R_(1.95,1.18,.75,2.20,1.62,6.2,1270),5.3),(26,.5,R_(1.95,1.18,.95,2.20,1.60,6.2,1310),5.),(26,1,R_(1.95,1.12,1.85,2.25,1.15,6.2,1330),4.4)],fade=.6,every=.24)
def _(c): # 他张牙舞爪学外头传的「火魔」，笑得直拍腿；韩立面无表情
    t=c.t; b=sm_(.5,1.,t)*(1-sm_(4.5,4.9,t)); a=sm_(.4,.9,t)*(1-sm_(4.4,4.8,t)); s=math.sin(t*6.2); L=sm_(4.8,5.2,t); k=abs(math.sin(t*8.5))*L
    LF(c,1.42+.16*math.sin(t*3.1)*a,5.95,y=Y(1.4,5.95),blink=9 if L>0 else 0,eyes='wide' if .5<t<4.5 else 'happy' if t>=4.7 else 'open',mouth='grin' if .6<t<4.5 or t>4.7 else 'smile',faceExtra=mei('nu') if .5<t<4.5 else mei('ping'),look=(5,0),armR=-.3-2.15*a+.22*s*a-(.75+.35*k)*L,eR=-.35-.55*a-.1*s*a+.1*L,armL=.25+2.05*a+.22*s*a+.55*L,eL=-.4+.95*a-1.3*L,fR='palm',fL='palm' if a>.3 else 'open',hy=(7*abs(s))*a+(9+4*k)*L,lean=.10*a+(.26+.04*k)*L,tilt=.10*s*a+.08*L)
    HL(c,3.02,5.46,y=PH-.24,chair=True,flip=True,eyes='open' if t<1.4 else 'half',look=(4,-2),armR=-.4,eR=-1.0,armL=.3,eL=-.8,mouth='flat' if t<7.4 else 'smile',tilt=-.02,lean=.0)
    if b>.02: c.w.bill(tex('huomo',huomo),2.28,6.9,1.75*(.7+.3*b),1.64*(.7+.3*b),c.cam,y=1.72+.03*math.sin(t*2.4),fl=36,L=(1.,0),out=c.out,op=.99*min(1,b*1.5))

@tk(27,0,27,1,'XE',XEL,[(27,0,R_(1.55,1.20,.95,1.75,.95,6.2,1130),5.3),(27,1,R_(1.90,1.12,1.85,2.10,.88,6.2,1240),4.5)],fade=.5,every=.24)
def _(c):
    t=c.t; u=sm_(.3,3.6,t); x=-1.2+3.0*u; w=t>3.5
    LF(c,x,6.1,y=Y(x,6.1),look=(2,0) if t<2.8 else (5,5),eyes='open' if t<3.7 else 'wide' if t<5. else 'open',mouth='smile' if t<2.6 else 'flat',faceExtra=mei('ping') if t<3.6 else mei('jing') if t<5 else mei('tong'),armR=-.2-.2*w,eR=-.3-.5*w,armL=.15,lean=.10*w,tilt=.05*w)

@tk(28,0,28,1,'XF',XFL,[(28,0,R_(2.20,1.18,2.45,2.05,1.06,6.1,1450),4),(28,1,R_(2.12,1.18,3.15,2.0,1.10,6.1,1540),3.4)],every=.24)
def _(c):
    t=c.t; d=sm_(3.6,4.4,t); LF(c,1.80,6.1,y=Y(1.8,6.1),eyes='open',look=(5,5) if t<3.5 else (6,-4),faceExtra=mei('tong') if t<4.6 else mei('ping'),armR=-1.55+.35*d,eR=-.95+.25*d,handR=n_(zhi,'zhi'),armL=.12,eL=-.25,tilt=.10*(1-d)-.05*d,lean=.03*(1-d),mouth='flat' if t<5. else 'smile')

@tk(29,0,29,1,'CQ',CQL,[(29,0,R_(.10,1.35,.70,.0,1.62,7.2,1230),6.2),(29,1,R_(.05,1.30,1.25,.0,1.52,7.0,1270),5.4)],fade=.6,every=.24)
def _(c): # 成亲：他牵着袖儿走过红毯，两边拍手
    t=c.t; ke(c,t); u=sm_(.2,4.8,t); x=-3.35+3.75*u; hun(c,x,t)

@tk(30,0,30,1,'CQ',CQL,[(30,0,R_(-.30,1.18,1.85,-.25,1.22,6.4,1270),4.5),(30,1,R_(-.20,1.18,2.15,-.05,1.20,6.2,1350),4.1)],every=.24)
def _(c): # 走着走着他停下，回过头，笑慢慢没了
    t=c.t; ke(c,t); g=t>.9; hun(c,.40,t,g,g and t>1.5)

@tk(31,0,31,1,'CQ',CQL,[(31,0,R_(-2.35,1.30,4.05,-2.45,.72,7.2,1330),3.0),(31,1,R_(-2.37,1.26,4.35,-2.45,.72,7.2,1370),2.7)],every=.24)
def _(c): # 那个位子空着，酒倒好了，碗筷摆好了，牌子上写着韩立
    ke(c,c.t+3)

@tk(32,0,32,1,'CQ',CQL,[(32,0,R_(-.20,1.18,2.15,-.05,1.20,6.2,1350),4.1),(32,1,R_(-.10,1.20,1.55,.10,1.26,6.3,1230),4.7)],every=.24)
def _(c): # 他冲那个位子笑了一下，转回来，牵着袖儿接着走
    t=c.t; ke(c,t); g=t<1.9; hun(c,.40+1.0*sm_(2.0,4.0,t),t+(4.4 if g else 0),g,g)

@tk(33,0,33,1,'HA',HAL,[(33,0,R_(-.62,1.18,1.35,-.02,1.25,6.2,1230),5),(33,1,R_(-.50,1.18,2.05,.06,1.26,6.2,1310),4.3)],fade=.45)
def _(c): # 妖王搂着他喝酒，问他贵姓。他眼珠一转
    t=c.t; q=.05*math.sin(t*3.2); a=sm_(3.0,3.6,t); b=sm_(5.4,6.1,t)
    c.M('hl2',-.52,6.02,eyes='open' if t<1.6 else 'wide' if t<5.2 else 'happy',mouth='flat' if t<5.4 else 'smile',look=(4,-3) if t<2.6 else (-7,1) if t<4.0 else (7,1) if t<4.9 else (4,-3),brow=0 if t<1.6 else .5 if t<5.2 else 0,sweat=1.6<t<6.2,tilt=-.08+.05*b,lean=-.06+.06*b,armR=-.55-.95*b,eR=-1.3-.2*b,handR=n_(cup,'cup'),armL=.2,eL=-.5)
    c.M('yw',.74,5.95,size=1.26,flip=True,eyes='happy' if t<1.0 else 'open' if t<5.6 else 'happy',mouth='smile',look=(5,4),lean=.05+.10*sm_(.6,1.3,t)+.03*q,tilt=.05+q,armR=-1.35+.12*q,eR=.05,armL=.6+.4*math.sin(t*1.4),eL=1.2,handL=n_(cup,'cup'))

@tk(34,0,34,1,'HB',HBL,[(34,0,R_(-1.05,1.35,.75,-.75,1.65,7.2,1090),6.2),(34,.45,R_(-1.05,1.35,.85,-.75,1.65,7.2,1100),6.2),(34,1,R_(-.95,1.30,.95,-.35,2.35,8.,1090),7)])
def _(c): # 一回头，翅膀没了，人背着翅膀飞远了
    t=c.t; u=sm_(.2,1.5,t); x=1.35-1.35*u; w=t>1.9; p=sm_(3.3,3.7,t)
    c.M('yw',x,6.9,size=1.22,flip=t<3.0,eyes='happy' if t<1.7 else 'wide',mouth='smile' if t<1.8 else 'flat' if t<3.4 else 'frown',look=(3,1) if t<3. else (5,-8),armR=-.4-.4*w-1.35*p,eR=-.6-.2*w+.4*p+.14*p*math.sin(t*22),armL=.4+.3*w,eL=.7,fR='open' if p<.5 else 'fist',lean=.08*w*(1-p)-.05*p,tilt=.04-.12*p)
    if t>2.4: v=(t-2.4)/4.1; c.M('hl2',-.6+7.0*v,17.,y=4.1+3.4*v+.18*math.sin(t*5),contact=0,walk=False,snap=1,rot=-.42,size=1.35,back=n_(chi_,'chi'),eyes='happy',mouth='smile',armR=-1.4,eR=-.1,armL=.8,eL=.2,hy=0)

@tk(35,0,35,1,'CT',CTL,[(35,0,R_(-.25,1.55,.55,.0,1.42,7.,1130),5.6),(35,1,R_(-.15,1.48,1.75,.05,1.32,7.,1230),4.8)],fade=.6)
def _(c):
    t=c.t; u=sm_(.2,2.7,t); a=sm_(2.7,3.4,t); smoke(c)
    HL(c,-2.7+1.75*u,6.2,look=(3,0) if t<3.4 else (6,1),eyes='open' if t<4.6 else 'wide' if t<6. else 'open',lean=.05*sm_(4.6,5.2,t),armR=-.15,eR=-.25)
    c.M('hr',1.35,6.45,flip=True,eyes='happy' if t<2.4 else 'open',mouth='none',look=(4,0) if t<2.5 else (3,-2),armR=(-.3-1.35*a)*(1-sm_(4.4,5.0,t))-.35*sm_(4.4,5.,t),eR=-.3,armL=.2,eL=.5,fR='palm',lean=.06*(t<1.6),walk=False)

@tk(36,0,36,1,'CT',CTL,[(36,0,R_(-.20,1.35,3.15,-.18,1.26,7.2,1420),4),(36,1,R_(-.14,1.35,3.95,-.12,1.30,7.2,1500),3.4)])
def _(c):
    t=c.t; a=sm_(.6,1.5,t); d=sm_(3.4,4.2,t); smoke(c)
    HL(c,-.92,6.85,eyes='open' if t<4.3 else 'closed',look=(6,4),armR=-.2-1.72*a+1.4*d,eR=-.3+.10*a-.4*d,fR='open',armL=.12+.0*d,eL=-.3,tilt=.06*a+.12*d,lean=.10*a+.02*d,brow=.4*a)

@tk(37,0,37,1,'XC',XCL,[(37,0,R_(.35,1.25,1.05,.20,.98,6.2,1140),5.2),(37,1,R_(.10,1.18,1.75,.02,.98,6.2,1220),4.6)],fade=.7,every=.24)
def _(c):
    t=c.t; u=sm_(.6,3.2,t); x=-3.0+1.95*u; xiao(c,t)
    c.M('hl3',x,6.75,y=Y(x,6.75),eyes='open' if t<4.4 else 'happy',mouth='flat' if t<4.4 else 'smile',look=(5,3),armR=-.12,eR=-.25,armL=.1)

@tk(38,0,38,1,'XC',XCL,[(38,0,R_(.05,1.12,2.15,.05,.96,6.2,1330),4.4),(38,1,R_(.10,1.10,2.75,.12,.94,6.2,1390),3.8)],every=.24)
def _(c):
    t=c.t; a=sm_(.5,1.1,t); d=sm_(3.2,3.9,t); u=min(1,max(0,(t-1.35)/1.25)); s=sm_(1.7,2.2,t)*(1-sm_(3.9,4.4,t)); g=max(0,1-abs(t-2.75)/.6)
    c.M('hl3',-.78,6.55,y=Y(-.78,6.55),eyes='open' if t<3.3 else 'happy',mouth='flat' if t<3.3 else 'smile',look=(6,3),armR=-.15-1.45*a+1.35*d,eR=-.25+.15*a,fR='jue' if .3<a and d<.6 else 'open',armL=.12,eL=-.2)
    xiao(c,max(0,t-4.0) if t>3.9 else .25+t if t<1.8 else 0) if s<.05 else c.M('lfy',1.15,5.95,y=Y(1.15,5.95),size=.76,eyes='open' if t<2.5 else 'closed' if t<3.2 else 'open',mouth='flat',look=(0,0) if t<3.2 else (0,-6),faceExtra=mei('jing'),sweat=True,armR=-.6,eR=-.3,armL=.25,eL=-.4,fR='fist',handR=dao_(20),tilt=.08*(t>3.2))
    if 0<u<1: e=u*u*(3-2*u); qiu(c,-.10+1.32*e,1.18-.06*e+.30*math.sin(math.pi*e),6.2-.3*e,.05,1.)
    if 1.05<t<1.4: qiu(c,-.10,1.18,6.2,.05*(t-1.05)/.35,1.)
    qiu(c,1.22,1.10,5.85,.09,g)

@tk(39,0,39,1,'FS',FSL,[(39,0,R_(.0,1.55,-.35,.0,2.05,7.,1040),6.8),(39,.38,R_(.0,1.50,.10,.0,1.75,7.,1080),6.4),(39,1,R_(-.05,1.45,1.25,-.05,1.42,6.6,1190),5.3)],fade=.7)
def _(c): # 一道雷光落下来，烟里站起来一个人
    t=c.t; wu(c,LWU); k=t-1.7; fl=sm_(1.7,1.8,t)*(1-sm_(1.95,2.7,t)); up=sm_(4.0,4.9,t)
    if 1.35<t<2.6:
        a=sm_(1.35,1.7,t)*(1-sm_(1.95,2.6,t)); sd=np.random.RandomState(int(t*14)); C=[(-.35+(sd.uniform(-.22,.22) if 0<j<15 else 0),6.2-j*.40+0,6.0) for j in range(16)]; c.F(lambda F,J:[F.rib([J(*p)[0] for p in C],J(-.35,1,6)[1]*w,col,o*a,True) for w,col,o in ((.60,(255,226,170),.28),(.20,(255,240,200),.7),(.07,(255,255,255),1.))])
    flash(c,.75*fl); jolt(c,c.T-c.t+1.75,13)
    c.M('xg',1.55,6.35,y=.305,flip=True,eyes='open' if t<1.7 else 'wide' if t<4.6 else 'open',mouth='flat',look=(3,1),lean=.0-.12*(1.7<t<4),armR=-.6 if t<1.7 else -1.25 if t<4 else -.6,eR=-1.2 if t<1.7 else -1.4 if t<4 else -1.2,handR=n_(ce,'ce'),armL=.3,eL=.9)
    if t>1.85: c.M('lyu',-.35,6.0,y=.305,eyes='closed' if t<4.3 else 'open',mouth='flat',look=(0,0) if t<5.4 else (3,-3),hy=16*(1-up),lean=.34*(1-up),tilt=.22*(1-up)-.03*up,armR=-.75+.35*up,eR=-.35,fR='fist',handR=dao_(24,63,True),armL=.55-.3*up,eL=.5-.8*up)
    if t>1.8:
        o=max(0,1-(t-1.8)/3.6)
        from real import cloud
        [cloud(c,-.35+.75*math.sin(i*1.9)*(1+.35*(t-1.8)),.32+.18*(i%3)+.16*(t-1.8),5.8+.12*(i%4),1.5+.35*(t-1.8),i,.50*o) for i in range(7)]

@tk(40,0,40,1,'FS',FSL,[(40,0,R_(.42,1.52,1.55,.50,1.42,6.3,1240),4.9),(40,1,R_(.42,1.50,2.35,.48,1.42,6.3,1320),4.2)])
def _(c): # 仙官翻册子，指指远处；他挠头，觉得耳熟
    t=c.t; wu(c,LWU); a=sm_(2.2,2.8,t); d=sm_(4.3,4.9,t); q=sm_(5.0,5.6,t); w=q*math.sin(t*13)*.10
    c.M('xg',1.40,6.2,y=.305,flip=True,eyes='open' if t<2.1 else 'happy',mouth='flat' if t<2. else 'smile',look=(4,5) if t<1.7 else (3,0),armR=-1.0,eR=-1.25,handR=n_(ce,'ce'),armL=.3+1.75*a*(1-d),eL=.9-.7*a*(1-d),fL='jue' if .4<a and d<.5 else 'open',lean=.03,tilt=.05*a)
    c.M('lyu',-.35,6.0,y=.305,eyes='open',mouth='flat',look=(4,0) if t<2.6 else (7,-4) if t<4.6 else (1,-6),faceExtra=n_(jingren2.pingmei if t<4.8 else jingren2.pingmei_t,'pm%d'%(t>=4.8)),armR=-.35-2.15*q+w,eR=-.35-1.55*q-w,fR='open' if q>.1 else 'fist',handR=dao_(24,63,True) if q<=.1 else None,handL=dao_(24,63,True) if q>.1 else None,armL=.25-.1*q,eL=-.3,fL='fist' if q>.1 else 'open',tilt=.0+.16*q,lean=-.02)

@tk(41,0,41,1,'PK',PKN,[(41,0,R_(-.9,1.50,1.35,-.55,1.62,6.6,1220),5.2),(41,.55,R_(-.8,1.48,1.75,-.45,1.55,6.6,1260),4.8),(41,1,R_(-.6,1.60,.55,-.35,1.95,7.5,1140),6)],fade=.6)
def _(c): # 韩立在远处看着，笑了一下，转身走了
    t=c.t; u=sm_(3.9,7.4,t); c.M('hl3',-.35-2.6*u,6.4+.8*u,flip=t>3.6,eyes='open' if t<1.7 else 'happy' if t<3.5 else 'open',mouth='flat' if t<1.6 else 'smile',look=(6,0) if t<3.5 else (3,0),armR=-.15,eR=-.3,armL=.12,eL=-.2,tilt=.03)

if __name__=='__main__': run(sys.modules[__name__])
