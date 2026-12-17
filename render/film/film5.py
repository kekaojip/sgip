# -*- coding: utf-8 -*-
"""第5集：镜头表。python3 film5.py still 片段号… | sheet 0.6 | seg 起帧 止帧 文件"""
import sys,json,gc,os
from sets2 import *
from world import _tx
from people import blade,hold,fing,drawk,scarf,mark,hilt,broom,vase,glowhand
BT=json.load(open(os.environ.get('BEATS','beats.json')))['shots']; E_=[b['end'] for b in BT]; CUES=json.load(open(os.environ.get('STORY','story.json')))['cues']; TOTAL=E_[-1]
def T(b,f=0.): a=E_[b-1] if b else 0.; return a+(E_[b]-a)*f
SH=[]
def sh(b0,f0,b1,f1,st,li,A,B=None,foc=4.,mem=0.,hud=None,dof=.8):
    def dec(fn): SH.append(dict(t0=T(b0,f0),t1=T(b1,f1),b=b0,set=st,li=li,A=A,B=B or A,fn=fn,foc=foc,mem=mem,hud=hud,dof=dof)); return fn
    return dec
class C:
    def M(s,who,x,z,**o): ph=sum(map(ord,who))%7+x; o.setdefault('rot',.010*math.sin(s.t*1.7+ph)); o.setdefault('blink',(x*1.37+z)%3); s.w.man(who,x,z,s.cam,s.out,t=s.t,**o)
    def B(s,p,x,z,y=2.15,a=1.): s.w.bar(p,x,z,s.cam,s.out,y=y,a=a)
    def P(s,k,x,z,sz=1.,y=0.,**o):
        if k=='stone': o['fl']=32; o.setdefault('L',(1.06,0))
        put(s.w,s.S,k,x,z,s.cam,s.out,sz,y=y,**o)
    def at(s,b,f=0.): return s.T-T(b,f) # 离第 b 句 f 处过了几秒
    def on(s,b,f=0.,d=.3): return ease(s.at(b,f)/d)
    def post(s,f,*a): s.fx.append((f,a))
def flat(w,t,x0,x1,z0,z1,y,out,fl=36,L=(1,0),key=-.1,op=1.): w.quad([(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)],t,fl=fl,L=L,key=key,out=out,op=op)
# ---------- 画面上的数字和特写 ----------
def ov(V,im,x,y,a=1.):
    h,w=im.shape[:2]; x,y=int(x),int(y); X0,Y0=max(0,x),max(0,y); X1,Y1=min(1920,x+w),min(1080,y+h)
    if X1<=X0 or Y1<=Y0 or a<=0: return
    im=im[Y0-y:Y1-y,X0-x:X1-x]; d=V.out[Y0:Y1,X0:X1]; al=im[...,3:].astype(np.float32)/255*a; d[:]=np.clip(d*(1-al)+im[...,:3]*a+.5,0,255).astype(np.uint8)
_ic={}
def pic(key,w,h,draw,sc):
    if key not in _ic: _ic[key]=svgimg(w,h,draw,sc)
    return _ic[key]
def soften(V,a=1.,k=.62): # 背景虚化压暗，给特写做底
    q=cv2.resize(V.out,(480,270),interpolation=cv2.INTER_AREA); q=cv2.resize(cv2.GaussianBlur(q,(0,0),5),(1920,1080),interpolation=cv2.INTER_LINEAR); q=cv2.convertScaleAbs(q,alpha=k); cv2.addWeighted(q,a,V.out,1-a,0,V.out)
SF='font-family="Noto Serif CJK SC" font-weight="900"'
def counter(V,n,tot,lab,a=1.,bump=0.): # 右上角的秒数
    n=int(n)
    def d(g):
        g.add('<circle cx="110" cy="104" r="84" fill="#22302f" opacity=".86"/><circle cx="110" cy="104" r="76" fill="none" stroke="#e2c994" stroke-width="3"/>'); q=max(0.,min(.9999,n/tot)); X,Y=110+66*math.sin(q*6.28319),104-66*math.cos(q*6.28319)
        if q>0: g.add(f'<path d="M110 38A66 66 0 {1 if q>.5 else 0} 1 {X:.2f} {Y:.2f}" fill="none" stroke="#d9784f" stroke-width="9" stroke-linecap="round"/>')
        g.add(f'<text x="110" y="131" {SF} font-size="76" text-anchor="middle" fill="#fff6de">{n}</text><rect x="22" y="196" width="176" height="40" rx="8" fill="#22302f" opacity=".86"/><text x="110" y="225" {SF} font-size="27" text-anchor="middle" fill="#f0dcae">{lab}</text>')
    im=pic(('cnt',n,tot,lab),220,244,d,1.15); ov(V,im,1920-im.shape[1]-34,34,a)
def bignum(V,n,a): im=pic(('big',n),360,360,lambda g:g.add(f'<text x="180" y="286" {SF} font-size="320" text-anchor="middle" fill="#fff6de" stroke="#7a2c20" stroke-width="14" paint-order="stroke">{n}</text>'),1.); ov(V,im,1330,250,a)
def cells(V,n,tot,fall=0.): # 35 格的长条，花掉的往下掉
    im=pic('cells',1500,140,lambda g:g.add('<rect x="6" y="20" width="1488" height="100" rx="26" fill="#efe6cf" stroke="#33282b" stroke-width="6"/>'),1.); ov(V,im,210,360); cw=1440/tot; c1=pic(('c1',tot),cw,76,lambda g:g.add(f'<rect x="3" y="3" width="{cw-6}" height="70" rx="8" fill="#d9784f" stroke="#8a3d24" stroke-width="2.5"/>'),1.)
    left=tot
    for i in range(tot):
        if i<n: ov(V,c1,240+i*cw,392)
        else:
            k=(tot-1-i)/(tot-n); p=fall*1.9-k*.9
            left-=p>.22
            if p<=0: ov(V,c1,240+i*cw,392)
            elif p<1: ov(V,c1,240+i*cw+14*math.sin(i*2.1)*p,392+520*p*p,1-p**2)
    im=pic(('cl',left),700,130,lambda g:g.add(f'<text x="350" y="92" {SF} font-size="84" text-anchor="middle" fill="#fff6de" stroke="#33282b" stroke-width="10" paint-order="stroke">还剩 {left} 格</text>'),1.); ov(V,im,610,215)
def palm(V,n,dead,a,dy=0.): # 摊开的手心
    soften(V,a,.55)
    def d(g):
        g.shp(cr('60,420! 250,300 360,318 330,440 170,560! 60,560!',3,True),g.lg([(0,'#a99d86'),(1,'#7a705e')],60,300,330,560),6,'#33282b',lambda:[g.ln(cr([[90+i*60,330+i*4],[120+i*60,430],[110+i*56,540]],4),3,'#4f463a',.7) for i in range(4)])
        g.shp(cr('270,296! 345,300 372,330 348,450! 300,462! 320,380',3,True),'#d8cdb4',5,'#33282b')
        P=cr('340,318 440,250 560,226 700,222 820,236 846,262 826,286 742,290 852,296 884,322 862,350 758,346 850,362 872,390 846,414 742,402 812,426 822,450 794,470 690,458 560,480 430,470 350,440',6,True); g.shp(P,g.lg([(0,'#fffdf4'),(.7,'#f4eedd'),(1,'#dccfb4')],560,220,600,480),6,'#33282b'); [g.ln(cr(q,5),3.4,'#b9a888',.9,.1,.5) for q in ([[742,290],[690,296],[650,300]],[[758,346],[700,348],[656,350]],[[742,402],[690,400],[650,396]],[[440,290],[520,330],[540,420]],[[470,270],[580,300],[640,360]])]
        g.shp(cr('430,262 452,196 500,168 538,186 532,230 506,262',5,True),'#fffdf4',6,'#33282b')
        for i in range(n): x=520+i*(260/max(1,n-1))-(0 if n>1 else 0); stone(g,x*.82+80,340+(i%2)*44,44,3+i,dead)
    im=pic(('palm',n,dead),960,600,d,1.35); ov(V,im,330,160+dy,a)
def ledger(V,a,cut): # 账册最后一页
    def d(g):
        g.shp(np.array([[16,18],[604,10],[612,770],[22,778]]),'#e9dcb8',5,'#33282b',lambda:[g.fill(np.array([[x+60*math.cos(t),y+40*math.sin(t)] for t in np.linspace(0,6.28,14)]),'#cbb98a',.3,12) for x,y in ((90,110),(500,650),(420,90))]); [g.ln(np.array([[x,50.],[x,730]]),2,'#b5624a',.8,0,0) for x in np.linspace(60,566,7)]
        for k,tx in ((5,'第三天'),(3.6,'此子甚好'),(1.6,'此子可疑 宜远之')):
            for j,ch in enumerate(tx.replace(' ','　')): g.add(f'<text x="{60+84*k+30:.0f}" y="{118+j*76}" font-family="Noto Serif CJK SC" font-weight="900" font-size="62" text-anchor="middle" fill="#2a2420">{ch}</text>')
        if cut: g.ln(cr([[378,212],[412,250],[384,290],[416,330],[388,366]],5),11,'#a8382a',1,.1,.2); g.ln(cr([[396,205],[392,372]],3),9,'#a8382a',1,.1,.2)
    ov(V,pic(('led',cut),630,790,d,1.12),150,90,a)
# ---------- 灯光 ----------
H35,H36,H37='第35天 · 好感35%','第36天 · 好感36%','第37天 · 好感37%'
DK=dict(DUSK,fog=('#e9bd92',14,120,.6)); LATE=dict(DAY,amb=(.92,.97,1.0),sun=(.55,.85,1.22),sky=sky('#8fb0bd','#f7e3b8','#ffe0a0',-.5,.9),fog=('#f5dfb8',14,120,.72)); DAWN=dict(DAY,amb=(1.02,.97,.94),sun=(.66,.85,1.05),fog=('#f0ead8',7,70,.82)); DKL=dict(DK,lamps=[(x,2.2,FZ-.5,.09,.20,.34,4.2) for x in (.62,2.52)]+[(1.6,1.9,FZ+1.1,.09,.20,.34,3.0)]); CTN=dict(NIGHT,amb=(.66,.56,.52),lamps=[(x,2.2,FZ-.5,.24,.56,.98,6.) for x in (.62,2.52)]+[(1.6,1.9,FZ+1.1,.2,.5,.85,3.6)])
BJN=dict(NIGHT,lamps=[(x,3.6,BZ_-3.1,.2,.5,.9,6.) for x in (-5.4,-3,3,5.4)]+[(0,2.4,3.2,.30,.42,.56,5.)]); TPD=dict(NT_TP,amb=(.88,.86,.84),lamps=[(0,1.8,4.2,.2,.24,.28,5.)])
E0=gk.EL
def queue(c,n0=0,bars=True):
    for i,(x,z) in list(enumerate(((4.2,11.2),(4.75,10.0),(5.2,8.6),(5.6,7.2),(5.9,5.9),(6.4,4.6),(6.9,3.4))))[n0:]:
        c.M('dizi',x,z,flip=True,eyes=['open','happy','happy','open','happy','happy','happy'][i],mouth=['flat','smile','grin','smile','smile','grin','smile'][i],armL=[-1.2,.1,-.2,.2,-.3,.1,-.1][i]+.06*math.sin(c.t*2+i))
        if bars: c.B(35,x,z)
def clerk(c): c.M('zhishi',4.5,13.0,eyes='half',armL=-1.1+.15*math.sin(c.t*3))
# ================= 一 · 谷口 =================
def q0(c,b,**o): return dict(dict(armL=-.75,handL=hilt),**o)
@sh(0,0,0,1,'GK',DAWN,look_at(2.5,1.8,-1.0,-.1,2.1,11,1400),look_at(2.1,1.72,-.3,-.1,2.05,11,1400),foc=7)
def _(c): n=c.on(0,.52,.35)-c.on(0,.72,.35); c.M('qing',-1.35,4.5,eyes='happy' if n>.1 else 'open',mouth='smile',tilt=.24*n,armL=-.75,handL=hilt); c.B(33,-1.35,4.5); c.M('you',.95,12.2,y=E0,flip=True,L=(.92,0),mouth='o' if n>.3 else 'flat',brow=1,armR=-.55,armL=-.6,handR=broom,look=(2,0)); c.M('shou',-2.0,12.3,y=E0,L=(.92,0),eyes='half',armL=.1); gk.leaves(c.w,c.S,c.T,c.cam,c.out)
@sh(1,0,1,1,'GK',DAWN,look_at(-.9,1.42,1.5,-1.25,1.28,4.5),look_at(-1.0,1.40,1.95,-1.28,1.26,4.5),foc=2.9)
def _(c): s=c.on(1,.18,.25); h=c.on(1,.55,.5); c.M('qing',-1.35,4.5,eyes='happy' if s<.5 else 'wide',mouth='smile' if s<.5 else 'flat',brow=.9*s,sweat=s>.6,armL=.1-.75*h,handL=hilt if h>.9 else None,tilt=.12*(1-s),look=(0,3*h) if s>.5 else (0,0))
@sh(2,0,2,1,'BJ',DAY,look_at(0,2.0,-1.5,0,1.3,8,1350),look_at(-.8,5.6,-5.5,0,1.5,9,1350),foc=12)
def _(c):
    for i in range(7):
        for j in range(4):
            x=(i-3)*1.75+(j%2)*.6-.3; z=3.2+j*2.6
            if abs(x+1.9)<.2 and j==3: continue
            k=ease((c.at(2,.42)-j*.12-i*.05)/.3); c.M(['dizi','dizi','zhishi','dizi','cun','dizi','huo'][(i*3+j)%7],x,z,flip=(i*5+j)%3==0,eyes='happy' if k>.5 else 'open',mouth='smile' if k>.5 else 'flat'); c.B(35 if k>.5 else 34,x,z,a=1+.28*math.sin(math.pi*k))
@sh(3,0,3,.42,'GK',DAY,look_at(-.1,.95,1.6,-1.0,1.65,5),look_at(-.2,.95,1.9,-1.0,1.7,5),foc=3.2)
def _(c): c.M('qing',-1.1,4.6,eyes='open',look=(3,-4),mouth='flat',tilt=-.12,armL=.5,armR=.5)
@sh(3,.42,3,1,'QS',DAY,look_at(-1.0,2.5,10.9,2.0,1.45,18,1380),look_at(-.7,2.35,11.3,2.0,1.45,18,1380),foc=4.5)
def _(c): k=math.sin(c.t*5); c.M('han',1.95,14.0,y=QE,sit=True,eyes='half',look=(2,3),armL=-.8+.22*k,armR=-.6-.22*k,tilt=.12); c.B(35,1.95,14.0,y=QE+1.85)
@sh(4,0,4,.5,'CT',LATE,look_at(.1,1.5,.4,.5,1.3,5),look_at(.3,1.48,.8,.6,1.28,5),foc=3.6)
def _(c):
    n=1+int(min(5.99,c.u*7)); c.M('qing',1.10,TZ-.17,chair=True,flip=True,L=(.98,0),eyes='half' if c.u<.7 else 'open',mouth='flat',armL=-.8,armR=-1.2+.25*math.sin(c.t*6)); [c.P('bowl',.42-.0*i,TZ+.10,y=TH+.07*i,key=-.12) for i in range(n)]; c.M('huo',-2.2,6.2,eyes='half',mouth='frown',sweat=1,L=(.9,0))
@sh(4,.5,4,1,'GK',DAWN,look_at(3.2,1.8,3.2,-.1,1.65,11),look_at(2.9,1.75,3.7,-.1,1.6,11),foc=6)
def _(c): c.M('shou',1.7,12.2,y=E0,flip=True,L=(.92,0),eyes='closed' if c.u>.35 else 'half',mouth='o' if c.u>.35 else 'flat',armL=-2.2 if c.u>.35 else -.1); c.M('qing',-3.2+3.4*c.u,8.0,walk=True,armL=.55,armR=.55,eyes='open',look=(3,0)); c.M('you',.2,12.6,y=E0,flip=True,L=(.9,0),brow=1,armR=-.55,armL=-.6,handR=broom)
@sh(5,0,5,.55,'CT',DAY,look_at(.1,1.6,5.4,.3,1.4,10),look_at(.1,1.6,5.8,.3,1.4,10),foc=4,mem=1,hud='上个月')
def _(c): a=c.on(5,.10,.3); c.M('you',-.45,9.7,flip=True,armR=-.2-1.4*a,mouth='talk',eyes='open',look=(3,-1)); c.M('qing',1.0,9.7,flip=True,eyes='open',look=(4*a,0),mouth='flat',armL=-.75,handL=hilt)
@sh(5,.55,5,1,'GK',DAY,look_at(.2,1.5,1.7,-1.0,1.35,5),look_at(.1,1.48,2.0,-1.0,1.35,5),foc=3.4,mem=1,hud='上个月')
def _(c): c.M('qing',-1.05,4.9,eyes='angry',mouth='frown',armL=-.75-.12*c.on(5,.7,.2),handL=hilt,red=.25)
@sh(6,0,6,.42,'GK',DAY,look_at(-.8,1.4,1.7,-1.1,1.3,4.7),foc=2.9,mem=.6,hud='后来')
def _(c): c.M('qing',-1.1,4.6,eyes='angry',mouth='flat',armL=.15,armR=.1)
@sh(6,.42,6,1,'GK',DAWN,look_at(.6,1.55,.8,-.7,1.4,5),look_at(.7,1.55,1.0,-.5,1.4,5),foc=4,hud=H35)
def _(c): n=c.on(6,.46,.2)-c.on(6,.62,.2); g=c.on(6,.68,1.4); c.M('qing',-1.1-3.2*g,4.6,flip=g>.02,walk=g>.02,eyes='happy' if n>.1 else 'open',mouth='smile' if n>.1 else 'flat',sweat=g>0,tilt=.24*n,armL=.1)
SIDE=(look_at(1.5,1.20,9.3,.25,.64,11.9,1650),look_at(1.35,1.14,9.6,.2,.61,11.9,1650)) # 从门边横着看门槛
@sh(7,0,7,1,'GK',DAY,*SIDE,foc=3.2)
def _(c): c.M('you',.1,12.1,y=E0,flip=True,L=(1.,0),legs=13,armR=-.55,armL=-.6,handR=broom)
@sh(8,0,8,1,'CT',DKL,look_at(-.2,1.5,-.2,.12,1.5,8,1330),look_at(-.1,1.48,.2,.12,1.48,8,1330),foc=5,hud='两天后')
def _(c):
    c.M('you',-1.12,TZ-.17,chair=True,L=(.98,0),brow=1,sweat=1,armL=-.95,armR=-.6); c.M('qing',1.10,TZ-.17,chair=True,flip=True,L=(.98,0),eyes='happy',mouth='teeth',red=.3,armL=-.6,armR=-1.2); c.P('basket',-.44,TZ-.02,.8,y=TH,key=-.12); flat(c.w,knife(),-.1,.72,TZ-.34,TZ-.06,TH+.012,c.out,fl=4)
def knife():
    def d(g): g.shp(cr('10,40! 150,28! 190,44 150,58! 10,56!',2,True),'#eef4f2',3,'#33282b'); g.ln(np.array([[14.,46],[150,44]]),2,'#9fb7bb',.9); g.shp(np.array([[196,30],[208,30],[208,62],[196,62]]),'#d8b56c',2.4,'#33282b'); g.shp(np.array([[208,37],[290,40],[290,56],[208,55]]),'#4a3029',2.6,'#33282b')
    return bake('knife',300,90,d,1.6)
# ================= 二 · 百机堂 =================
@sh(9,0,9,1,'BJ',DAY,look_at(1.2,1.65,9.0,4.5,1.15,12.5,1420),look_at(1.4,1.6,9.2,4.5,1.15,12.5,1420),foc=4.3)
def _(c):
    k=c.u*3%1; c.M('zhishi',4.3,13.0,eyes='half',mouth='talk' if c.u<.4 else 'flat',armL=-1.0-.4*math.sin(math.pi*k),handL=hold('stone') if k<.5 else None); c.M('dizi',4.5,11.15,flip=True,eyes='happy',mouth='grin',armR=-1.3,handR=hold('stone',1+int(c.u*2.99))); c.B(35,4.5,11.15)
@sh(10,0,10,1,'BJ',DAY,look_at(-3.4,1.9,-1.2,.9,2.5,12,1330),look_at(-3.1,1.85,-.7,.9,2.45,12,1330),foc=8)
def _(c): clerk(c); queue(c); s=.18*math.sin(c.t*4.4); c.M('you',-.95,4.5,armR=-.55+s,armL=-.6+s,handR=broom,eyes='half',look=(1,3)); c.M('wan',-2.75,6.4,eyes='wide',look=(5,0),mouth='o',armR=-.5,armL=-.55,handR=broom); c.M('meng',-6.2,9.2,sit=True,eyes='half',look=(0,5))
@sh(11,0,11,1,'BJ',DAY,look_at(-.3,1.6,.6,.25,1.5,6,1420),look_at(-.2,1.55,1.0,.25,1.48,6,1420),foc=3.7)
def _(c):
    k=c.on(11,.42,.45); g=c.on(11,.66,.25); queue(c,1); c.M('you',-.75,4.5,armR=-.55-.6*g,armL=-.6,handR=hold('peach') if g>.5 else broom,eyes='open',mouth='o' if g>.2 else 'flat',look=(2,0)); c.M('dizi',1.9-1.45*k,4.4,flip=True,walk=0<k<1,eyes='happy',mouth='grin',armR=-.3-1.0*k,handR=hold('peach') if g<.5 else None); c.B(35,1.9-1.45*k,4.4)
    [c.M('dizi',x,z,flip=True,eyes='happy',mouth='smile') or c.B(35,x,z) for x,z in ((2.9,7.6),(-2.6,8.2))]
@sh(12,0,12,1,'BJ',DAY,look_at(-.4,1.6,-.4,-.3,1.5,6,1420),look_at(-.7,1.58,-.2,-.6,1.48,6,1420),foc=4.4)
def _(c): x=3.0-3.9*c.u; queue(c,2,False); c.M('you',-1.5,5.4,armR=-.55,armL=-.6,handR=broom,eyes='happy' if c.u<.5 else 'open',mouth='smile' if c.u<.6 else 'flat',look=(4-6*c.u,0)); c.M('jie',x,4.2,flip=True,walk=True,eyes='half',mouth='flat',armL=-1.0,handL=vase); c.B(3,x,4.2)
@sh(13,0,13,1,'BJ',DAY,look_at(-1.2,1.5,1.9,-1.5,1.22,5.4),look_at(-1.3,1.48,2.2,-1.55,1.2,5.4),foc=3.4)
def _(c): queue(c,3,False); c.M('you',-1.5,5.4,flip=c.u>.55,armR=-.55,armL=-.6,handR=broom,eyes='open',mouth='flat',brow=.8*(c.u>.5),look=(4,0) if c.u>.55 else (-3,0)); c.M('jie',-.9-3.2*c.u,4.2,flip=True,walk=True,eyes='half',mouth='flat',armL=-1.0,handL=vase)
@sh(14,0,14,1,'BJ',DAY,look_at(0,1.75,-1.4,0,1.45,5.6,1380),look_at(0,1.75,-.8,0,1.45,5.6,1380),foc=6.5,mem=1,hud='三天前')
def _(c):
    for i,(k,x) in enumerate((('huo',-3.3),('dizi',-1.65),('dizi',0),('meng',1.65),('jie',3.3))): e=c.on(14,.16+i*.145,.35); c.M(k,x,5.6-.2*(i%2),eyes='happy' if e<.2 else 'open',mouth='smile' if e<.2 else 'o' if e<.9 else 'flat',handR=broom if i in (1,2) else None,armR=-.55 if i in (1,2) else .18,handL=vase if i==4 else None,armL=-1. if i==4 else -.18); c.B(round(32*(1-e)),x,5.6-.2*(i%2))
@sh(15,0,15,1,'BJ',DAY,look_at(-3.6,1.7,5.0,-6.3,1.2,10.6,1420),look_at(-4.8,1.5,5.7,-7.0,.95,10.2,1420),foc=4.8)
def _(c): c.M('meng',-7.1,10.0,sit=True,eyes='half',look=(2,5),mouth='flat',armR=-.7+.12*math.sin(c.t*6),armL=-.5); c.B(3,-7.1,10.0,y=1.9); [c.P('stone',-7.35+i*.13,9.55,1.2) for i in range(6)]; c.M('dizi',-4.3,10.8,eyes='happy',mouth='smile'); c.B(35,-4.3,10.8)
@sh(16,0,16,1,'BJ',DAY,look_at(0,1.5,1.2,0,1.25,4.8),look_at(0,1.48,1.5,0,1.25,4.8),foc=3.4,mem=1,hud='从前')
def _(c):
    i=min(2,int(c.u*3)); k=ease((c.u*3-i)*2.6); c.M('you',-.62,4.8,eyes='open' if i==0 else 'happy',mouth='o' if i==0 else 'smile',armR=-.9,handR=hold('stone',i+(k>.8)) if i+(k>.8) else None); c.M('meng',.62+.5*(1-k)*(i>0),4.8,flip=True,eyes=['open','happy','happy'][i],mouth=['smile','smile','grin'][i],armR=-.3-1.05*k,handR=hold('stone') if k<=.8 else None)
def gap(): return bake('gap',80,60,lambda g:g.add('<ellipse cx="40" cy="30" rx="33" ry="23" fill="none" stroke="#c4502e" stroke-width="4" stroke-dasharray="10 8" opacity=".95"/>'),3)
@sh(17,0,17,1,'BJ',DAY,look_at(-7.0,1.25,7.5,-7.02,.16,9.6,1500),look_at(-7.0,1.15,7.75,-7.02,.16,9.6,1500),foc=2.2)
def _(c):
    c.M('meng',-7.0,10.15,sit=True,eyes='half',look=(0,5),mouth='flat',armR=-.8,armL=-.6); 
    for i in range(9):
        x=-7.66+i*.16; k=c.on(17,.22+i*.05 if i<6 else .62+(i-6)*.07,.18)
        if i<6 and k>0: c.P('stone',x,9.35,1.25,y=.25*(1-k)**2*(k<1))
        elif i>=6 and k>0: flat(c.w,gap(),x-.07,x+.07,9.28,9.42,.012,c.out,fl=4,op=k)
@sh(18,0,18,.62,'BJ',DAY,look_at(-6.6,1.15,6.7,-7.0,.95,10.1),look_at(-6.75,1.1,7.5,-7.0,.97,10.1),foc=3)
def _(c): k=c.on(18,.36,.2); c.M('meng',-7.0,10.1,sit=True,eyes='half' if k<.5 else 'open',look=(0,5) if k<.5 else (3,-1),mouth='flat',tilt=.12*(1-k),armR=-.75+.1*math.sin(c.t*7)*(1-k),armL=-.5); [c.P('stone',-7.35+i*.13,9.65,1.2) for i in range(6)]
@sh(18,.62,18,1,'BJ',DAY,look_at(-1.1,1.55,.6,-.9,1.35,5),look_at(-1.1,1.5,1.0,-.95,1.35,5),foc=3.8)
def _(c): queue(c,1); k=c.on(18,.72,.2); c.M('you',-1.0,4.5,flip=True,armR=-.55,armL=-.6,handR=broom,eyes='happy' if k<.5 else 'open',mouth='smile' if k<.5 else 'flat',brow=k,look=(0,0)); [c.M('dizi',x,z,eyes='happy',mouth='grin') or c.B(35,x,z) for x,z in ((-3.0,7.4),(1.0,6.4))]
# ---------- 水缸后头 ----------
YX,NX,WZ=-7.42,-6.62,6.6; TWO=lambda dx=0.,z=3.5,y=1.4,f=1500:look_at(-7.0+dx,y,z,-7.02+dx*.8,1.28,WZ,f)
def grab(c,you={},meng={},hold_=True): c.M('you',YX,WZ,**dict(dict(brow=1,sweat=1,eyes='open',mouth='flat',armL=-.3,armR=-.4,tilt=-.12),**you)); c.M('meng',NX,WZ,flip=True,**dict(dict(eyes='angry',mouth='flat',armR=-1.65 if hold_ else -.1,armL=-.1),**meng))
@sh(19,0,19,1,'BJ',DK,look_at(-4.6,1.7,2.0,-6.6,1.35,7.4,1420),look_at(-5.0,1.65,2.5,-6.7,1.3,7.4,1420),foc=5)
def _(c): k=min(1,c.u/.55); e=c.on(19,.55,.35); c.M('meng',-8.1+.95*e,8.1-1.2*e,walk=0<e<1,eyes='angry',mouth='flat',L=(.94,0)); c.M('you',-3.6-2.2*k,6.6,flip=True,walk=k<1,armR=-.55,armL=-.6,handR=broom,eyes='open' if e<.4 else 'wide',mouth='flat' if e<.4 else 'o')
@sh(20,0,20,1,'BJ',DK,TWO(0,3.0,1.45),TWO(0,3.4,1.4),foc=3.2)
def _(c): k=c.on(20,.48,.14); c.M('you',YX+.16*(1-k),WZ,eyes='happy' if k<.5 else 'wide',mouth='smile' if k<.5 else 'o',brow=k,tilt=-.18*k,armL=-.2,armR=-.4); c.M('meng',NX+.45*(1-k),WZ,flip=True,eyes='angry',mouth='frown',armR=-.2-1.45*k); s=c.at(20,.52); 0<s<.5 and [c.P('drop',-8.0+i*.13,7.0,1.,y=1.15+1.5*s*(1+i%3*.3)-4.5*s*s,fl=0,key=-.2) for i in range(9)]
@sh(21,0,21,1,'BJ',DK,look_at(-5.8,1.6,1.4,-5.9,1.35,6.6,1450),look_at(-5.7,1.6,1.6,-5.8,1.35,6.6,1450),foc=5)
def _(c): a=ease(c.u/.15); grab(c); ghost(c,'dizi',-4.55,6.5,a*.72,flip=True,armR=-2.0,eyes='angry',mouth='teeth'); c.B(35,-4.55,6.5,a=a); c.post(lambda V:counter(V,35-int(c.u*4),35,'愣住',a))
def ghost(c,who,x,z,op,flip=False,**o): k=1.75/300; c.w.bill(pose(who,dict(o,t=0,contact=0)),x,z,420*k,340*k,c.cam,y=-12*k,fl=0,L=(1.1,0),flip=flip,out=c.out,op=op)
@sh(22,0,22,1,'BJ',DK,TWO(.25,3.9,1.4),TWO(.3,4.2,1.38),foc=2.5)
def _(c): i=min(2,int(c.u*3.0)); grab(c,meng=dict(eyes='wide' if c.u<.9 else 'angry')); c.post(lambda V:bignum(V,3-i,1-.5*ease((c.u*3-i-.6)/.4)))
@sh(23,0,23,1,'BJ',DK,TWO(),foc=3.1)
def _(c): grab(c); c.post(lambda V:cells(V,3,35,ease((c.u-.22)/.62)))
@sh(24,0,24,1,'BJ',DAY,look_at(0,1.5,1.5,0,1.22,4.8),look_at(.1,1.48,1.8,.1,1.22,4.8),foc=3.2,mem=1,hud='三天前')
def _(c): k=c.on(24,.42,.4); c.M('you',-.62,4.8,mouth='talk' if c.u<.3 else 'flat',eyes='open',armR=-.4); c.M('meng',.62,4.8,flip=True,eyes='happy' if k<.2 else 'wide',mouth='smile' if k<.2 else 'flat',armR=-1.35+.75*k,handR=hold('stone') if k<.9 else None)
@sh(25,0,25,.5,'BJ',DK,look_at(-6.2,1.35,4.0,-6.72,1.2,WZ),look_at(-6.3,1.33,4.2,-6.72,1.2,WZ),foc=2.5)
def _(c): grab(c,meng=dict(mouth='talk',eyes='half',brow=.6))
@sh(25,.5,25,1,'BJ',DAY,look_at(0,1.5,1.5,0,1.22,4.8),foc=3.2,mem=1,hud='十天前')
def _(c): c.M('you',-.62,4.8,eyes='open',mouth='flat',brow=.8,armR=-.55,handR=broom); c.M('meng',.62,4.8,flip=True,eyes='open',mouth='talk',tilt=.12,armR=-1.2)
@sh(26,0,26,1,'BJ',DAY,look_at(0,1.5,1.5,0,1.22,4.8),look_at(0,1.48,1.7,0,1.22,4.8),foc=3.2,mem=1,hud='十天前')
def _(c): n=c.on(26,.15,.2)-c.on(26,.35,.2); k=c.on(26,.45,.35); c.M('you',-.62,4.8,eyes='open',mouth='o' if k>.5 else 'flat',armR=-.9*k,handR=hold('stone') if k>.95 else None); c.M('meng',.62,4.8,flip=True,eyes='half' if c.u<.4 else 'happy',mouth='flat' if c.u<.4 else 'smile',tilt=.24*n,armR=-.2-1.15*k,handR=hold('stone') if 0<k<=.95 else None)
@sh(27,0,27,1,'BJ',DK,look_at(-6.0,1.4,3.6,-6.75,1.2,WZ),look_at(-6.15,1.36,3.95,-6.72,1.18,WZ),foc=2.8)
def _(c): k=c.on(27,.45,.4); grab(c,meng=dict(eyes='wide' if k>.5 else 'half',mouth='talk' if c.u<.75 else 'flat',look=(-3,5) if k>.5 else (0,0),armL=-.1-1.35*k,brow=.8*k,handL=hold('stone') if .1<k<.95 else None))
@sh(28,0,28,1,'BJ',DK,TWO(0,3.8,1.4),TWO(0,4.0,1.38),foc=2.8)
def _(c): k=c.on(28,.35,.25); grab(c,you=dict(tilt=-.06,look=(3,0)),meng=dict(eyes='angry',mouth='talk',armR=-1.65-.35*k,handR=fing(3) if k>.5 else None))
def talis(): # 护身符
    def d(g): g.shp(np.array([[8,6],[112,8],[110,252],[10,254]]),'#f2dc90',3,'#7a5a2c'); g.ln(np.array([[34.,40],[88,40]]),6,'#b8402e',1,0,0); P=cr([[60,30],[60,70],[34,92],[88,112],[32,136],[86,158],[40,180],[60,224]],4); g.ln(P,6.5,'#b8402e',1,.1,.2); g.ln(cr([[28,206],[60,196],[94,206]],3),5,'#b8402e',1)
    return bake('talis1',120,260,d,2)
@sh(29,0,29,1,'CT',DKL,look_at(.0,1.75,-1.0,.4,1.5,8,1380),look_at(-.25,1.62,7.6,1.35,1.6,13.2,1380),foc=7)
def _(c): c.M('qing',1.10,TZ-.17,chair=True,flip=True,L=(.98,0),eyes='half',armR=-1.1); c.M('pu',1.7,FZ+2.4,flip=True,eyes='half',L=(.95,0))
def note(): return bake('note',210,120,lambda g:(g.shp(np.array([[4,6],[206,3],[204,116],[7,117]]),'#f4ecd4',3,'#5a4a3a'),g.add(f'<text x="105" y="76" {SF} font-size="36" text-anchor="middle" fill="#2a2420">给孟师兄留</text>')),2)
@sh(30,0,30,1,'CT',DKL,look_at(1.75,1.75,12.5,1.72,.95,15.0,1500),look_at(1.72,1.68,12.8,1.70,.95,15.0,1500),foc=2.1)
def _(c): c.M('pu',1.75,FZ+2.35,eyes='half',L=(1.0,0),armL=-.5); flat(c.w,talis(),1.42,1.66,14.52,14.98,.826,c.out,fl=4); c.w.quad([(1.84,1.03,14.86),(2.28,1.03,14.86),(2.28,.825,14.80),(1.84,.825,14.80)],note(),fl=4,L=(1,0),key=-.1,out=c.out); c.P('rock2',1.54,14.72,.12,y=.825,fl=0,key=-.14)
@sh(31,0,31,1,'BJ',DK,look_at(-7.5,1.35,3.9,-7.25,1.2,WZ),look_at(-7.45,1.33,4.1,-7.22,1.2,WZ),foc=2.7)
def _(c): grab(c,you=dict(tilt=0.,eyes='open'),meng=dict(eyes='happy' if .35<c.u<.9 else 'half',mouth='talk' if c.u<.85 else 'smile',armR=-1.65+.12*math.sin(c.t*6),armL=-.1))
@sh(32,0,32,1,'BJ',DK,look_at(-6.1,1.5,2.4,-6.7,1.35,WZ),look_at(-6.15,1.48,2.7,-6.7,1.35,WZ),foc=4.1)
def _(c): k=c.on(32,.4,.3); grab(c,you=dict(look=(4,-2) if k>.5 else (0,0)),meng=dict(eyes='half' if k<.5 else 'open',look=(-5,-3) if k>.5 else (0,0),tilt=-.24*k,mouth='talk' if c.u<.85 else 'flat'))
@sh(33,0,33,1,'TP',NT_TP,look_at(0,1.5,-1.3,-.2,1.2,2.2),look_at(0,1.48,-1.0,-.2,1.2,2.2),foc=3.4,mem=.9,hud='前天')
def _(c): c.M('zhou',.95,2.2,flip=True,eyes='open' if c.u<.5 else 'half',mouth='flat' if c.u<.5 else 'frown',brow=.8,armL=-2.5+.18*math.sin(c.t*8),armR=-.7); c.post(lambda V:ledger(V,1.,c.u>.42))
@sh(34,0,34,1,'TP',dict(NT_TP,amb=(.50,.40,.36)),look_at(2.2,1.45,-1.0,2.35,1.15,2.5),look_at(2.25,1.42,-.4,2.4,1.12,2.5),foc=3.2,mem=.25,hud='要是他俩碰了头')
def _(c): k=c.on(34,.55,.16); f=dict(eyes='half' if k<.5 else 'wide',look=(2,2) if k<.5 else (0,0),armR=-.9); c.M('meng',1.55,2.35,mouth='talk' if c.u<.3 else 'flat',**f); c.M('zhou',3.1,2.35,flip=True,mouth='talk' if .3<c.u<.55 else 'flat',**f)
@sh(35,0,35,.5,'BJ',DK,TWO(),foc=3.)
def _(c): grab(c,you=dict(look=(0,5))); c.post(lambda V:palm(V,3,True,ease(c.u/.12),60*(1-ease(c.u/.2))))
@sh(35,.5,35,1,'TP',NT_TP,look_at(-.5,1.5,-.6,-.75,1.2,3.5),look_at(-.55,1.48,-.2,-.78,1.2,3.5),foc=3.8,mem=1,hud='从前')
def _(c): k=c.on(35,.78,.15); c.M('you',-.8,3.55,y=.45,sit=True,eyes='closed' if k<.5 else 'open',mouth='flat',armL=-.5,armR=-.5,tilt=.12*c.on(35,.9,.2)); [c.P('stone' if k<.5 else 'ash',-1.0+i*.2,3.28,1.2,y=.45) for i in range(3)]
@sh(36,0,36,1,'BJ',DK,look_at(-6.9,1.75,3.2,-6.9,1.55,6.6,1500),look_at(-6.75,1.9,3.9,-6.75,1.75,6.6,1500),foc=2.9)
def _(c): grab(c,you=dict(look=(4,-5),tilt=-.12)); c.B(3,NX,WZ,y=2.12,a=1.15+.18*math.sin(c.t*5))
@sh(37,0,37,1,'TP',TPD,look_at(.2,1.6,-1.4,0,1.2,3.4),look_at(.3,1.55,-1.0,.1,1.2,3.4),foc=4.4,mem=.45,hud='要是花了')
def _(c):
    g=c.on(37,.52,1.1)
    if c.u<.5: c.M('meng',-.85,3.6,y=.45,sit=True,eyes='strain' if c.u<.25 else 'wide',mouth='frown' if c.u<.25 else 'o',armL=-2.45,armR=2.45 if 0 else -2.45,brow=1)
    else: c.M('meng',-.85+4.2*g,2.3,walk=True,eyes='angry',mouth='frown',armL=-.4,armR=.4)
@sh(38,0,38,1,'BJ',DK,look_at(-6.4,1.6,1.8,-6.6,1.2,6.8),look_at(-6.5,1.55,2.1,-6.8,1.15,6.8),foc=4.4)
def _(c):
    g=c.on(38,.42,1.3); s=c.on(38,.62,.35); c.M('meng',NX+3.4*g,WZ,flip=g<.02,walk=g>.02,eyes='half',armR=-1.65*(g<.02),armL=.1)
    if s<.5: c.M('you',YX,WZ+.1,eyes='open',mouth='talk' if c.u<.3 else 'flat',look=(2,0),sweat=1,brow=1,dy=-.05*s)
    else: c.M('you',YX,WZ+.1,sit=True,eyes='closed',mouth='o',sweat=1,brow=1,armL=.1,armR=.1,dy=.12*(1-s)*2)
# ================= 三 · 通铺 =================
def basketK(c,x,z,n=.8): c.P('basket',x,z,n,y=.45,key=-.05)
def sit_you(c,**o): c.M('you',-.95,3.5,**dict(dict(y=.45,sit=True,eyes='open',front=mark if o.pop('mk',0) else people.patch),**o))
@sh(39,0,39,.5,'TP',NT_TP,look_at(.2,1.5,-2.2,.05,1.15,3,1330),look_at(.15,1.48,-1.8,.05,1.15,3,1330),foc=4.6)
def _(c): sit_you(c,look=(3,0)); p=c.t*1.6; x=.75+.85*math.sin(p); c.M('wan',x,2.0,flip=math.cos(p)<0,walk=True,eyes='wide',mouth='talk',brow=1,sweat=1,back=None,front=None,armL=-.6,armR=-.6)
@sh(39,.5,39,1,'BJ',DAY,look_at(.3,1.55,.6,.2,1.3,5),look_at(.3,1.52,.9,.2,1.3,5),foc=3.9,mem=1,hud='三天前')
def _(c): c.M('wan',-1.4+1.5*c.u,4.6,walk=True,eyes='happy',mouth='grin',armL=-1.1,armR=-1.2,handL=hold('bowl'),handR=hold('bowl')); c.M('zhou',1.5,4.8,flip=True,eyes='open',look=(0,3),mouth='o',armR=-.7)
WN=dict(back=None,front=None)
@sh(40,0,40,1,'TP',NT_TP,look_at(.3,1.45,-1.2,.1,1.15,2.8),look_at(.35,1.42,-.8,.2,1.15,2.8),foc=3.5)
def _(c): k=c.on(40,.3,.3); sit_you(c,look=(3,0)); c.M('wan',.85,2.1,flip=True,eyes='happy' if k>.5 else 'open',mouth='talk',armL=1.5*k,armR=-1.5*k,**WN)
@sh(41,0,41,1,'TP',NT_TP,look_at(.7,1.42,-.6,.75,1.18,2.1),look_at(.72,1.4,-.35,.78,1.18,2.1),foc=2.6)
def _(c): k=c.on(41,.2,.25); c.M('wan',.85,2.1,flip=True,eyes='happy',mouth='talk' if c.u<.8 else 'grin',armR=-.3-1.7*k,handR=fing(3) if k>.6 else None,**WN)
@sh(42,0,42,1,'TP',NT_TP,look_at(-.7,1.5,.6,-.92,1.32,3.5),look_at(-.86,1.28,1.75,-.95,1.17,3.5),foc=2.2)
def _(c): k=c.on(42,.15,.3); sit_you(c,mk=k>.5,armL=-.3+.1*k,armR=.2,tilt=-.30*k,look=(4,0))
def sil(who,o):
    o=dict(people.LOOK.get(who,{}),**o); return live(('sil',who,key_(o)),lambda:(lambda q:np.ascontiguousarray(np.dstack([np.zeros_like(q[...,:3]),(q[...,3]*.62).astype(np.uint8)])))(svgimg(420,340,lambda g:people.person(g,210,328,300,1,who,dict(o,contact=0)),1.6)))
@sh(43,0,43,1,'TP',NT_TP,look_at(-.2,1.55,-2.0,-.15,1.3,4),look_at(-.15,1.55,-1.6,-.1,1.3,4),foc=5)
def _(c):
    sit_you(c,mk=1,mouth='talk' if c.u<.5 else 'flat',look=(3,0)); k=1.75/300*.92
    for i in range(4): a=c.on(43,.30+i*.12,.25); a>0 and c.w.bill(sil('dizi',dict(armR=-1.5)),-.10+i*.74,4.78,420*k,340*k,c.cam,y=.42,fl=4,L=(1,0),flip=True,out=c.out,op=a*.9,key=-.2)
    c.M('wan',-2.2,2.5,flip=False,eyes='happy' if c.u<.4 else 'wide',mouth='grin' if c.u<.4 else 'o',look=(0,0),**WN)
@sh(44,0,44,.35,'TP',NT_TP,look_at(.7,1.42,-.8,.75,1.18,2.1),foc=2.8)
def _(c): c.M('wan',.85,2.1,flip=True,eyes='open',mouth='talk',armR=-1.0+.3*math.sin(c.t*6),**WN)
@sh(44,.35,44,1,'CT',DAY,look_at(0,1.6,5.2,.2,1.35,10),look_at(0,1.58,5.6,.2,1.35,10),foc=4.2,mem=1,hud='上个月')
def _(c): k=c.on(44,.5,.2); g=c.on(44,.62,.9); c.M('shou',-.95,9.7,eyes='angry',mouth='frown',armR=-.3-1.3*k,handR=blade(1.,-12) if k>.4 else None,back=people.sword if k<.4 else None); c.M('qing',1.1+1.1*g,9.7,flip=True,eyes='wide',mouth='flat',walk=0<g<1,armL=-.3,armR=-.5,sweat=1)
@sh(45,0,45,1,'TP',NT_TP,look_at(0,1.5,-1.1,.1,1.15,3),look_at(.05,1.46,-.8,.15,1.12,3),foc=3.9)
def _(c): k=c.on(45,.55,.22); sit_you(c,mk=1,mouth='talk' if c.u<.5 else 'flat',look=(3,0)); c.M('wan',1.0,2.5 if k<.5 else 3.5,flip=True,y=0 if k<.5 else .45,sit=k>=.5,eyes='wide',mouth='o',armL=-.1,**WN)
# ================= 四 · 第36天谷口 =================
@sh(46,0,46,1,'GK',DAWN,look_at(3.3,1.85,2.6,-.2,1.7,11),look_at(3.0,1.8,3.1,-.2,1.65,11),foc=6)
def _(c): x=-4.0+2.6*ease(c.u); c.M('shou',1.9,12.2,y=E0,flip=True,L=(.92,0),eyes='half'); c.M('qing',x,7.6,walk=c.u<.92,armL=.55,armR=.55,eyes='open',look=(3,0)); c.B(34,x,7.6); c.M('you',.2,12.5,y=E0,flip=True,L=(.9,0),armR=-.55,armL=-.6,handR=broom)
@sh(47,0,47,1,'GK',DAWN,*SIDE,foc=3.2)
def _(c): k=c.on(47,.25,1.0); c.M('you',.1-.1*k,12.0-.62*k,y=E0+.10*math.sin(math.pi*k),flip=True,legs=13+16*k,armL=-.3-.4*k,armR=.2+.4*k)
def strainq(c,n=0.,**o): return dict(dict(flip=False,eyes='strain' if int(c.t*1.4)%3 else 'angry',mouth='teeth',red=.75,sweat=1,armL=-.75,handL=drawk(n) if n else hilt,back=scarf if n else people.sheath,rot=.018*math.sin(c.t*46)),**o)
@sh(48,0,48,1,'GK',DAWN,look_at(-.7,1.45,4.3,-1.2,1.22,7.6),look_at(-.85,1.42,4.9,-1.25,1.2,7.6),foc=2.9)
def _(c): c.M('qing',-1.4,7.6,**strainq(c)); c.post(lambda V:counter(V,1+c.t*1.6,34,'他愣着'))
@sh(49,0,49,1,'GK',DAWN,look_at(2.0,1.65,3.4,.1,1.5,11),look_at(1.9,1.62,3.8,.2,1.48,11),foc=6.2)
def _(c): k=c.on(49,.35,.25); c.M('qing',-1.0,7.6,**strainq(c,armR=-.9)); c.M('shou',1.35,11.9,y=E0,flip=True,L=(.95,0),eyes='happy' if k>.5 else 'half',mouth='talk' if k>.5 else 'flat',armR=-.1,armL=.2+1.4*k); c.M('you',.1,12.1,y=E0,flip=True,L=(.92,0),armR=-.3,eyes='open',look=(2,0)); c.post(lambda V:counter(V,6+c.t*3.2,34,'他愣着'))
@sh(50,0,50,.66,'GK',DAWN,look_at(-.1,1.85,8.4,.1,1.72,12),look_at(-.05,1.82,8.8,.1,1.70,12),foc=3.3)
def _(c): c.M('you',.15,11.95,y=E0,flip=True,L=(.97,0),eyes='open',mouth='talk',brow=.6,sweat=1,look=(1,0)); c.post(lambda V:counter(V,14+19*c.u,34,'他愣着'))
@sh(50,.66,50,1,'GK',DAWN,look_at(-.8,1.3,5.2,-1.3,1.0,7.6),look_at(-.9,1.28,5.6,-1.35,1.0,7.6),foc=2.2)
def _(c): k=c.on(50,.74,.2); c.M('qing',-1.4,7.6,**strainq(c,round(.1+.4*k,1),eyes='wide' if k>.4 else 'strain')); c.post(lambda V:(counter(V,34,34,'他愣着'),glint(V,ease((c.u-.3)/.2)*(1-ease((c.u-.55)/.3)))))
def glint(V,a,x=960,y=560):
    if a>.01: q=pic('glint',600,600,lambda g:g.add('<defs><radialGradient id="q"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#f4fbff" stop-opacity=".7"/><stop offset="1" stop-color="#dff" stop-opacity="0"/></radialGradient></defs><ellipse cx="300" cy="300" rx="290" ry="14" fill="url(#q)"/><ellipse cx="300" cy="300" rx="14" ry="290" fill="url(#q)"/><circle cx="300" cy="300" r="90" fill="url(#q)"/>'),1.4); ov(V,q,x-420,y-420,a)
@sh(51,0,51,.5,'GK',DAWN,*SIDE,foc=3.2)
def _(c): k=1-c.on(51,.1,.22); c.M('you',.1-.1*k,12.0-.62*k,y=E0+.10*math.sin(math.pi*k),flip=True,legs=13+16*k,armL=-.3-.4*k,armR=.2+.4*k)
@sh(51,.5,51,1,'GK',DAWN,look_at(.6,1.6,2.9,-1.2,1.4,8),foc=4.6)
def _(c): g=ease((c.u-.1)/.9); c.M('qing',-1.4-1.6*g,7.6,flip=True,walk=True,eyes='half',mouth='frown',red=.3,sweat=1,armL=-.4)
@sh(52,0,52,.45,'CT',DAY,look_at(-.1,1.5,6.2,.2,1.3,10),foc=3.6,mem=1,hud='上个月')
def _(c): k=c.on(52,.10,.2); q=c.on(52,.28,.15); c.M('qing',.95,9.7,flip=True,eyes='angry' if q>.5 else 'wide',mouth='flat',armL=-.2-.6*k,handL=drawk(round(.4*q,1)) if q>.1 else hilt); c.M('you',-.75,9.7,eyes='wide',mouth='o',brow=1); c.post(lambda V:counter(V,0 if q>.5 else 1,1,'愣住'))
@sh(52,.45,52,1,'GK',DAWN,look_at(.0,1.85,8.2,.1,1.72,12),look_at(.0,1.83,8.5,.1,1.70,12),foc=3.5,hud=H36)
def _(c): c.M('you',.15,11.95,y=E0,flip=True,L=(.97,0),eyes='happy',mouth='smile',armR=-.55,armL=-.6,handR=broom)
@sh(53,0,53,1,'GK',DAWN,look_at(.5,1.95,15.9,.0,1.45,8,1420),look_at(.45,1.92,15.6,.0,1.45,8,1420),foc=5.5)
def _(c): z=6.6-4.6*c.u; c.M('qing',-1.0,z,rear=True,walk=True,faceExtra=None,armL=.2); c.B(34,-1.0,z); c.M('you',1.25,12.3,y=E0,flip=True,L=(.95,0),eyes='open',armR=-.55,armL=-.6,handR=broom)
# ---------- 借灵石 ----------
@sh(54,0,54,1,'BJ',DAY,look_at(-.2,1.6,-.2,0,1.4,6),look_at(.1,1.58,.2,.2,1.4,6),foc=4.6)
def _(c):
    i=min(2,int(c.u*3)); X=(-2.3,0.,2.3); k=ease((c.u*3-i)*3); x=(X[i-1] if i else -4.2)+(X[i]-(X[i-1] if i else -4.2))*k-.95
    for j,xx in enumerate(X): c.M(['dizi','zhishi','dizi'][j],xx,5.0+.4*(j%2),flip=True,eyes='happy',mouth='smile',armL=-.2); c.B(36,xx,5.0+.4*(j%2))
    c.M('you',x,4.7,walk=k<1,eyes='happy',mouth='talk' if k>=1 else 'smile',sweat=1,armR=-1.0+.12*math.sin(c.t*12),armL=-.9-.12*math.sin(c.t*12))
@sh(55,0,55,1,'BJ',DAY,look_at(-.3,1.65,-1.0,-.3,1.45,6),look_at(-.3,1.62,-.6,-.3,1.45,6),foc=5)
def _(c):
    c.M('you',-.4,5.6,eyes='open',mouth='o' if c.u<.4 else 'flat',brow=1,look=(4-8*c.u,0),armR=-1.0*(1-c.u),armL=-.4)
    for j,(k,z) in enumerate((('jie',4.4),('huo',4.9),('meng',4.3))): x=2.2+j*1.75-5.2*c.u; c.M(k,x,z,flip=True,walk=True,eyes='half',mouth='flat',armL=-1. if k=='jie' else -.1,handL=vase if k=='jie' else None); c.B(4,x,z)
@sh(56,0,56,1,'BJ',DAY,look_at(0,1.65,-.8,0,1.42,6),look_at(0,1.62,-.4,0,1.42,6),foc=5.6)
def _(c):
    for j in range(6): x=-3.7+j*1.48; k=c.on(56,.52+.02*j,.16); c.M(['dizi','cun','dizi','zhishi','dizi','dizi'][j],x,5.6+.3*(j%2),flip=x>0,eyes='happy' if k<.5 else 'wide',mouth='grin' if k<.5 else 'flat',armL=-.2-.75*k,armR=.18-1.0*k,look=(0,0)); c.B(36,x,5.6+.3*(j%2))
@sh(57,0,57,1,'BJ',BJN,look_at(-.6,1.8,-2.4,0,1.7,9,1380),look_at(-.5,1.75,-1.8,0,1.65,9,1380),foc=6)
def _(c): c.M('you',0,4.2,eyes='half',mouth='frown',brow=1,armL=-1.0,armR=-.9,L=(1.15,0)); c.P('basket',.16,4.1,.78,y=.30,key=-.1,fl=0,L=(1.15,0))
@sh(58,0,58,1,'TP',NT_TP,look_at(.1,1.45,-.4,.05,1.1,3.4),look_at(.1,1.42,-.1,.05,1.1,3.4),foc=3.6)
def _(c): k=c.on(58,.55,.18); sit_you(c,eyes='open',armR=-.55-.65*k,mouth='flat',brow=-.6*k,look=(2,2)); basketK(c,0.02,3.3); m=.5+.5*math.sin(c.t*9); c.M('wan',1.0,3.5,y=.45,sit=True,flip=True,eyes='happy' if k<.5 else 'wide',mouth=('grin' if m>.5 else 'smile') if k<.5 else 'o',armL=-2.1,handL=hold('peach'),armR=-.3-.95*c.on(58,.4,.25),**WN)
@sh(59,0,59,1,'TP',NT_TP,look_at(-.3,1.4,.2,-.45,1.05,3.4),look_at(-.32,1.36,.6,-.45,1.02,3.4),foc=2.9)
def _(c): sit_you(c,eyes='half',armR=-1.2,mouth='talk' if c.u<.6 else 'flat',look=(2,4)); basketK(c,0.02,3.3)
# ================= 五 · 第37天 =================
def carry(c,x,z,y=0.,sg=1,h=.16,**o): c.P('basket',x+sg*.20,z-.06,.72,y=y+h,key=-.06,fl=0,**o)
@sh(60,0,60,1,'GK',LATE,look_at(-2.4,1.9,3.0,.3,1.75,12),look_at(-2.0,1.85,3.6,.2,1.7,12),foc=7.5)
def _(c): z=16.5-3.6*c.u; c.M('you',.3,z,y=E0 if z<15.3 else .1,walk=True,L=(.94,0),flip=True,armR=-.7,armL=-.5,eyes='open',mouth='flat',brow=.6); carry(c,.3,z,E0 if z<15.3 else .1,-1); c.M('shou',-1.6,12.0,y=E0,L=(.95,0),eyes='half'); c.B(34,-1.6,12.0,y=E0+2.1)
@sh(61,0,61,1,'GK',DAY,look_at(-.7,1.95,8.0,-.6,1.75,12),look_at(-.7,1.95,8.3,-.6,1.75,12),foc=3.8,mem=1,hud='上个月')
def _(c): e=c.on(61,.45,.5); c.M('you',-.1,11.95,y=E0,flip=True,armR=-.55,armL=-.6,handR=broom,eyes='open',look=(2,-3),brow=.6); c.M('shou',-1.35,11.95,y=E0,eyes='half' if e<.3 else 'wide' if e<.95 else 'open',mouth='flat'); c.B(round(3*(1-e)),-1.35,11.95,y=E0+2.12)
@sh(62,0,62,1,'GK',LATE,look_at(-.8,1.95,7.0,-.5,1.7,12),look_at(-.6,1.95,6.6,-.4,1.65,12),foc=5)
def _(c): k=c.on(62,.2,.5); g=ease((c.u-.4)/.6); c.M('shou',-1.0-.75*k,12.1,y=E0,eyes='happy',mouth='talk' if c.u>.45 else 'smile',armR=-.2-.9*k); c.B(34,-1.0-.75*k,12.1,y=E0+2.12); z=12.6-2.4*g; y=E0 if z>10.8 else max(0.,E0-(10.8-z)*.5); c.M('you',.35,z,y=y,walk=0<g<1,flip=True,armR=-.7,armL=-.5,eyes='open',mouth='o' if c.u<.5 else 'smile'); carry(c,.35,z,y,-1)
@sh(63,0,63,1,'CT',DKL,look_at(-1.0,1.8,-3.6,.2,1.65,8,1380),look_at(-.8,1.75,-2.8,.2,1.6,8,1380),foc=8)
def _(c): c.M('qing',1.10,TZ-.17,chair=True,flip=True,L=(.98,0),eyes='half',mouth='flat',armR=-1.1); c.P('bowl',.5,TZ+.1,y=TH,key=-.1); c.M('huo',-3.6,11.6,eyes='wide',mouth='flat',sweat=1)
YS,QSX=-1.12,1.10; CZ=TZ-.17
def tabl(c,st=0,bk=True,pe=None,bowl=True,half=0):
    if bk: c.P('basket',-.46,TZ-.0,.8,y=TH,key=-.12)
    if bowl: c.P('bowl',.52,TZ+.16,y=TH,key=-.12)
    if pe is not None: c.P('peach',pe,TZ-.22,y=TH,key=-.13)
    for i in range(int(st)): c.P('stone',.02+i*.105,TZ-.33,.95,y=TH,fl=0,key=-.14)
    if half: c.P('half',-.30,TZ-.24,y=TH,key=-.13); c.P('half',-.30+.24*half,TZ-.24,y=TH,key=-.13)
def Y(c,**o): c.M('you',YS,CZ,**dict(dict(chair=True,L=(.98,0),armL=-.6,armR=-.5,brow=.7),**o))
def Q(c,n=0.,**o): # 青纹坐着：armL 那只手在拔刀
    k=dict(chair=True,flip=True,L=(.98,0),eyes='happy',mouth='smile',armL=-.55,armR=-.6,handL=drawk(round(n,1)) if n else hilt,back=scarf if n else people.sheath); k.update(o); c.M('qing',QSX,CZ,**k)
CD0=T(65,0)
def cnt(c): n=max(0,35-int(c.T-CD0)); c.post(lambda V:counter(V,n,35,'刀出鞘前'))
def drawn(c): return min(1,max(0,(c.T-CD0)/35.04)) # 刀拔出来几成
def both(dx=0,z=-.1,y=1.46,f=1330): return look_at(-.05+dx,y,z,.1+dx*.6,1.42,8,f)
@sh(64,0,64,1,'CT',DKL,both(-.3,-.5),both(0,-.1),foc=4.8)
def _(c):
    k=min(1,c.u/.42); s=c.on(64,.62,.18); Q(c,eyes='open',look=(3,0) if 1 else 0,mouth='flat',armR=-1.0)
    if s<.5: c.M('you',-3.3+2.2*k,CZ,walk=k<1,eyes='open',brow=1,armR=-.8,armL=-.4); carry(c,-3.3+2.2*k,CZ) if k<1 else None
    else: Y(c,sweat=1)
    if k>=1: c.P('basket',-.46,TZ,.8,y=TH+.05*max(0,1-c.at(64,.42)/.12),key=-.12)
    c.P('bowl',.52,TZ+.16,y=TH+.05*math.exp(-max(0,c.at(64,.44))*9)*(c.at(64,.44)>0),key=-.12); c.B(35,QSX,CZ,y=1.97)
CQ=lambda z=1.5,x=.75:look_at(x,1.35,z,1.02,1.12,CZ,1450); CY=lambda z=1.5,x=-.75:look_at(x,1.35,z,-1.02,1.12,CZ,1450)
@sh(65,0,65,1,'CT',DKL,look_at(.62,1.5,.4,.9,1.35,CZ),look_at(.66,1.48,.7,.92,1.33,CZ),foc=3.5)
def _(c): Q(c,armL=-.55-.15*c.on(65,.1,.2),mouth='teeth',red=.15); tabl(c); c.B(35,QSX,CZ,y=1.97); cnt(c)
@sh(66,0,66,1,'CT',DKL,both(0,.1),both(.1,.5),foc=4.4)
def _(c): Y(c,sweat=1,eyes='open'); Q(c,drawn(c)*.5,mouth='talk' if c.u<.85 else 'teeth',red=.2,armR=-1.1+.3*math.sin(c.t*4)); tabl(c); cnt(c)
@sh(67,0,67,1,'CT',DKL,CY(1.1),CY(1.35),foc=3)
def _(c): k=c.on(67,.5,.3); Y(c,mouth='talk' if .05<c.u<.8 else 'flat',brow=0,eyes='open',armR=-1.65-.06*k+.1*math.sin(c.t*14)*(k<.1),handR=hold('peach') if k<.8 else None); tabl(c,pe=-.1+.5*k if k>=.8 else None); cnt(c)
@sh(68,0,68,1,'CT',DKL,both(.1,.3),both(.15,.6),foc=4.2)
def _(c): Y(c,brow=0); Q(c,drawn(c)*.5,eyes='wide' if c.u<.7 else 'half',mouth='o' if c.u<.5 else 'flat',red=.2,armR=-.7,look=(0,0)); tabl(c,pe=.4); cnt(c)
@sh(69,0,69,1,'CT',DKL,CQ(1.2),CQ(1.35),foc=3)
def _(c): n=c.on(69,.35,.25)-c.on(69,.7,.25); Q(c,drawn(c)*.5,eyes='half' if c.u<.35 else 'open',look=(0,3) if c.u<.35 else (0,0),mouth='flat' if c.u<.4 else 'smile',tilt=.24*n,red=.25); tabl(c,pe=.4); cnt(c)
@sh(70,0,70,1,'CT',DKL,look_at(.5,1.25,.9,.95,1.45,CZ),look_at(.5,1.22,1.2,.95,1.45,CZ),foc=3.2)
def _(c): k=c.on(70,.25,.25); Q(c,drawn(c)*.5,eyes='open',look=(-3,-4) if k>.5 else (0,0),tilt=-.24*k,mouth='talk' if c.u<.85 else 'flat',armR=-.6-1.2*k,red=.3); tabl(c,pe=.4); cnt(c)
@sh(71,0,71,1,'CT',DKL,CY(1.2),CY(1.4),foc=2.9)
def _(c): k=c.on(71,.15,.2); Y(c,mouth='talk' if c.u<.8 else 'smile',eyes='open',brow=0,armL=-.6-1.6*k,armR=-.5-1.15*k,handL=fing(5) if k>.5 else None,handR=fing(5) if k>.5 else None); tabl(c); cnt(c)
def stones(c): return sum(c.T>T(72,.45)+i*(T(75,.12)-T(72,.45))/6 for i in range(7))
@sh(72,0,72,1,'CT',DKL,both(.2,.2),both(.3,.6),foc=4.2)
def _(c): Y(c,brow=0,look=(1,3)); s=stones(c); Q(c,drawn(c)*.5,mouth='talk' if c.u<.45 else 'teeth',eyes='open',red=.4,armR=-1.3-.25*math.sin(c.t*7)*(s>0)); tabl(c,s); cnt(c)
@sh(73,0,73,1,'CT',DKL,look_at(.75,1.15,1.5,1.0,.78,CZ),look_at(.78,1.12,1.7,1.02,.78,CZ),foc=2.6)
def _(c): Q(c,drawn(c)*.5,mouth='teeth',eyes='strain',red=.55,sweat=1,armL=-.6-.1*math.sin(c.t*30),armR=-1.35-.25*math.sin(c.t*6),rot=.012*math.sin(c.t*40)); tabl(c,stones(c)); cnt(c)
@sh(74,0,74,1,'CT',DKL,both(.1,.7),both(.12,1.1),foc=3.6)
def _(c): Y(c,brow=1,sweat=1,eyes='wide',look=(1,2)); Q(c,drawn(c)*.5,mouth='teeth',eyes='strain',red=.7,sweat=1,armR=-1.35-.2*math.sin(c.t*6),rot=.014*math.sin(c.t*44)); tabl(c,stones(c)); cnt(c)
@sh(75,0,75,1,'CT',DKL,both(.05,.3),both(.05,.6),foc=4.2)
def _(c):
    k=c.on(75,(CD0+35.04-T(75))/(T(75,1)-T(75)),.18); Y(c,brow=1,sweat=1,eyes='wide',tilt=-.12*k,mouth='o' if k>.5 else 'flat'); Q(c,drawn(c)*.5 if k<.3 else 0,**dict(mouth='teeth' if k<.5 else 'o',eyes='strain' if k<.5 else 'open',red=.7*(1-k),sweat=1,armR=-1.3,**(dict(armL=-2.2,handL=blade(1.,18)) if k>=.3 else {}))); tabl(c,stones(c)); cnt(c); g=c.at(75,0)-(CD0+35.04-T(75)); c.post(lambda V:glint(V,ease(g/.12)*(1-ease((g-.2)/.5)),1180,300))
def Qk(c,a=-2.2,g=18,**o): Q(c,0,**dict(dict(armL=a,handL=blade(1.,g),mouth='flat',eyes='open',armR=-.5),**o))
@sh(76,0,76,1,'CT',DKL,both(.15,.6),both(.2,1.0),foc=3.8)
def _(c): u=c.u; Y(c,brow=1,sweat=1,eyes='open'); Qk(c,look=(-4,-4) if u<.28 else (4,0) if u<.55 else (3,5) if u<.75 else (-3,-5),brow=.5,mouth='flat' if u<.75 else 'o'); tabl(c,7); c.post(lambda V:counter(V,0,35,'刀出鞘前',1-ease(u/.2)))
@sh(77,0,77,1,'CT',DKL,look_at(.0,1.5,1.6,.1,.78,TZ,1450),look_at(.0,1.45,1.8,.1,.78,TZ,1450),foc=2.8)
def _(c): k=c.on(77,.36,.14); h=c.on(77,.60,.35); Y(c,brow=1,eyes='closed' if .3<c.u<.5 else 'open',mouth='flat'); Qk(c,-2.2+1.0*k,18+30*k if k<1 else 48,eyes='open',look=(3,4),armR=-.9-.4*h); tabl(c,7,half=0 if k<.9 else .25+.75*h); k<.9 and c.P('peach',-.22,TZ-.24,y=TH,key=-.13); c.post(lambda V:glint(V,ease((c.u-.36)/.04)*(1-ease((c.u-.42)/.1)),930,640))
@sh(78,0,78,1,'CT',DKL,both(.1,.7),both(.12,1.05),foc=3.5)
def _(c): k=c.on(78,.62,.25); Y(c,brow=0,eyes='open',mouth='flat',handR=None); Q(c,0,eyes='half' if k<.5 else 'open',look=(0,0) if k<.5 else (-4,-5),mouth='talk' if c.u<.85 else 'smile',lean=.06,armR=-1.4 if k<.5 else -1.9,armL=-.3,handL=None); tabl(c,7 if c.u<.3 else 7,half=1)
@sh(79,0,79,1,'CT',DKL,look_at(-.3,1.55,8.6,.5,1.35,13.4),look_at(.0,1.5,9.8,.5,1.32,13.4),foc=3.8)
def _(c): c.M('meng',.30,FZ+.40,eyes='wide',mouth='o',L=(.98,0)); c.M('pu',1.9,FZ+2.3,flip=True,eyes='half',L=(.92,0))
SY,SM,SZ=.25,1.42,12.2; SHOP=lambda z=8.8,dx=0.:look_at(.9+dx,1.55,z,.85+dx,1.35,SZ,1450)
@sh(80,0,80,1,'CT',CTN,SHOP(8.6),SHOP(8.9),foc=3.4)
def _(c): k=c.on(80,.35,.3); c.M('you',SY,SZ,armR=-1.35,handR=hold('stone',3),eyes='open',mouth='flat'); c.M('meng',SM,SZ,flip=True,eyes='wide' if c.u<.5 else 'open',brow=1,sweat=1,mouth='talk' if c.u>.45 else 'o',armR=-.2-.75*k); c.M('pu',2.0,FZ+2.3,flip=True,eyes='half',L=(.95,0))
@sh(81,0,81,1,'CT',CTN,SHOP(8.4,.2),SHOP(8.6,.2),foc=3.8)
def _(c):
    c.M('pu',2.35,FZ-.25,flip=True,eyes='half',armR=-1.3,armL=-1.2); x=1.6-.0*c.u; b=t_shop('fboards',2.,2.4,'boards'); x=2.9-1.0*ease(c.u*1.3); c.w.quad([(x-.45,2.35,FZ-.02),(x+.1,2.35,FZ-.02),(x+.1,0,FZ-.02),(x-.45,0,FZ-.02)],b,(.0,0,.3,1),fl=2,key=-.02,out=c.out)
    c.M('you',SY,SZ,armR=-1.35,handR=hold('stone',3),eyes='open',mouth='talk' if c.u<.7 else 'flat'); c.M('meng',SM,SZ,flip=True,eyes='wide',brow=1,sweat=1,armR=-.9)
@sh(82,0,82,.36,'CT',CTN,SHOP(9.0),foc=3.2)
def _(c): k=ease((c.u-.25)/.25); c.M('you',SY,SZ,armR=-1.35,handR=hold('stone',3) if k<.6 else None,eyes='open',mouth='o' if k>.6 else 'flat'); c.M('meng',SM-.22*k,SZ,flip=True,eyes='angry',mouth='teeth',armR=-.6-.75*k*(1-.5*ease((c.u-.6)/.3)),handR=hold('stone',3) if k>=.6 else None)
@sh(82,.36,82,1,'CT',CTN,look_at(1.75,1.8,12.45,1.72,.98,15.0,1500),look_at(1.72,1.72,12.7,1.70,.98,15.0,1500),foc=2.2)
def _(c):
    k=c.on(82,.5,.1); h=c.on(82,.72,.4); c.M('pu',1.75,FZ+2.35,eyes='half' if k<.5 else 'wide',mouth='flat',L=(1.05,0),armL=-.5-.6*h); flat(c.w,talis(),1.42,1.66,14.52,14.98,.826,c.out,fl=36,op=h) if h>0 else None
    if k>0: [c.P('stone',1.86+.10*(i%5)+.05*(i//5),14.62+.13*(i//5),1.05,y=.825+.12*(1-k),fl=0,key=-.14) for i in range(9)]
@sh(83,0,83,1,'CT',CTN,SHOP(9.2,-.4),foc=2.9)
def _(c): c.M('you',SY,SZ,armR=-1.0,eyes='open',look=(2,4)); c.post(lambda V:palm(V,4,False,ease(c.u/.1),50*(1-ease(c.u/.16))))
NGK=dict(NT_GK,lamps=NT_GK['lamps']+[(.9,.8,8.2,.22,.52,.90,4.6)])
@sh(84,0,84,1,'GK',NGK,look_at(.6,1.6,3.8,.1,1.4,9),look_at(.5,1.56,4.3,.1,1.38,9),foc=4.2)
def _(c): p=c.u*2.4; x=.62*math.cos(p*2); z=8.2+.4*math.sin(p*2); c.M('you',-.15,8.2,eyes='open' if c.u<.6 else 'half',mouth='flat',tilt=.12 if c.u>.5 else 0,armL=-.9 if c.u>.45 else -.1,armR=.9 if c.u>.45 else .18); c.M('wan',-.15+(.85 if x>0 else -.85)*1.0,8.0,flip=x>0,eyes='wide',mouth='o',brow=1,sweat=1,armR=-1.35-.3*math.sin(c.t*12),armL=-.9+.3*math.sin(c.t*12)); c.P('lantern',1.35,7.9,.75,y=.0,fl=0,L=(1.05,0))
@sh(85,0,85,1,'GK',NGK,look_at(.4,1.45,5.0,.2,1.15,8.1),look_at(.4,1.4,5.4,.25,1.1,8.1),foc=2.9)
def _(c): k=c.on(85,.28,.3); c.M('you',-.5,8.1,eyes='happy',mouth='smile',armR=-.3-1.0*k*(1-c.on(85,.6,.3)),handR=hold('stone') if k<.95 else None); c.M('wan',.72,8.1,flip=True,eyes='wide' if c.u<.6 else 'happy',mouth='o' if c.u<.6 else 'grin',armR=-1.25,armL=-1.25,look=(1,4),handR=hold('stone') if k>=.95 else None); c.P('lantern',1.45,7.7,.75,fl=0,L=(1.05,0))
# ================= 六 · 青石岭 =================
def path_x(z): return math.sin(z*.32)*.9*min(1,(8.2-z)/5)
def QL(u): z=-1.+5.2*u; return dict(NT_QS,lamps=NT_QS['lamps']+[(path_x(z)+.5,.7,z-.1,.24,.56,.98,4.6)])
@sh(86,0,86,1,'QS',QL,look_at(-5.4,2.6,-5.2,.6,2.0,8,1380),look_at(-4.6,2.4,-4.2,.6,2.0,8,1380),foc=8)
def _(c): z=-1.+5.2*c.u; x=path_x(z); c.M('you',x,z,walk=True,eyes='open',brow=.8,armR=-.8,L=(1.0,0)); c.P('lantern',x+.42,z-.05,.62,y=.14,fl=0,L=(1.05,0))
@sh(87,0,87,.34,'TP',NT_TP,look_at(0,1.75,3.0,0,1.78,4.9,1500),foc=2,mem=1,hud='第2天')
def _(c): c.M('han0',0,4.1,y=.55,eyes='half',look=(2,0)); c.post(slit)
def slit(V): V.out[:330]=(14,18,24); V.out[560:]=(14,18,24); cv2.line(V.out,(0,330),(1920,330),(40,56,78),10); cv2.line(V.out,(0,560),(1920,560),(40,56,78),10)
@sh(87,.34,87,.67,'GK',LATE,look_at(.4,1.7,6.8,.3,1.8,12),look_at(.4,1.72,7.1,.3,1.82,12),foc=4,mem=1,hud='第2天')
def _(c): c.M('han0',.3,11.9,y=E0,flip=True,eyes='half',mouth='flat',look=(0,0),armL=.5,armR=.5)
@sh(87,.67,87,1,'BJ',DAY,look_at(.1,1.45,1.8,0,1.25,4.8),look_at(.08,1.43,2.1,0,1.25,4.8),foc=2.9,mem=1,hud='第15天')
def _(c): c.M('han',0,4.8,eyes='half',mouth='talk' if c.u<.5 else 'flat')
@sh(88,0,88,1,'CT',DKL,look_at(-.3,1.6,4.9,.2,1.5,10),look_at(-.2,1.58,5.2,.2,1.5,10),foc=4.5,mem=.25,hud='要是不带')
def _(c): c.M('qing',-.55,9.6,eyes='happy',mouth='talk',armR=-2.0+.1*math.sin(c.t*5),armL=-.75,handL=hilt,look=(2,-4)); c.M('cun',.95,9.7,flip=True,eyes='wide',mouth='o',brow=1,armR=-.6,look=(-2,-3))
def pit(): return bake('pit',80,50,lambda g:(g.shp(cr('8,26 24,10 50,8 72,24 52,42 24,42',4,True),'#9a6a44',2.6,'#33282b'),[g.ln(cr(q,3),1.8,'#5a3a26',.9) for q in ([[18,24],[36,16],[58,22]],[[20,32],[40,28],[60,30]])]),3)
@sh(89,0,89,1,'CT',DKL,look_at(.0,1.55,1.3,.05,.85,TZ,1450),look_at(.0,1.5,1.55,.05,.85,TZ,1450),foc=3,mem=.25,hud='要是不带')
def _(c): k=c.on(89,.35,.6); [c.w.bill(pit(),x,TZ-.2,.16,.10,c.cam,y=TH,fl=0,key=-.12,out=c.out) for x in (-.35,.4)]; c.P('bowl',.52,TZ+.16,y=TH,key=-.1); c.M('han',1.9-1.9*k,TZ+.95,flip=True,walk=0<k<1,eyes='half',look=(1,5),mouth='flat',armL=.5,armR=.5,L=(.78,0)); flat(c.w,shade(),.2-1.2*k,1.6-1.2*k,TZ-.42,TZ+.42,TH+.008,c.out,fl=4,op=.7*k)
def shade():
    if 'shade' not in _tx: y,x=np.mgrid[0:64,0:64]/63.; a=np.clip(1.15-np.hypot((x-.5)*2,(y-.5)*2),0,1)**.6*150; reg('shade',np.dstack([a*.12,a*.10,a*.14,a]).astype(np.uint8))
    return _tx['shade']
def veil(n=0): # 白光
    k=f'veil{n}'
    if k not in _tx:
        q=np.random.RandomState(4); h,w=300,260; a=np.zeros((h,w),np.float32)
        for o in range(5): a+=cv2.resize(q.rand(2*2**o+2,5*2**o+2).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.55**o
        a=(a-a.min())/(a.max()-a.min()); m=np.clip(.90+.14*a,0,1); x=np.mgrid[0:h,0:w][1]/(w-1.); m=np.maximum(m,np.clip((x-.93)/.05,0,1)) if n else m; c=np.dstack([np.full((h,w),250.),np.full((h,w),255.),np.full((h,w),244.)]); reg(k,np.dstack([c*(.93+.12*a)[...,None]*m[...,None],m*255]).clip(0,255).astype(np.uint8))
    return _tx[k]
def barrier(c,g,a=1.): # g 裂开的半宽（米）
    n=26
    for s in (-1,1):
        for j in range(n): # 边缘像化冰，弯弯曲曲
            y0,y1=QE+.02+j*2.72/n,QE+.02+(j+1)*2.72/n; e=lambda y:max(0.,g*(1+.16*math.sin(y*4.1+s)+.07*math.sin(y*10+c.T*2)-.5*abs((y-QE)/2.72*2-1)**3)-(0 if g<.02 else 0)) if g>0 else 0.
            Q=[(-1.4,y1,QZ),(-e(y1),y1,QZ),(-e(y0),y0,QZ),(-1.4,y0,QZ)] if s<0 else [(1.4,y1,QZ),(e(y1),y1,QZ),(e(y0),y0,QZ),(1.4,y0,QZ)]; c.w.quad(Q,veil(1),(0,1-(j+1)/n,1,1-j/n),fl=36,op=a*(.93+.05*math.sin(c.T*2.2+j)),key=-.02,out=c.out)
QV=dict(NT_QS,lamps=[(x,QE+2.,QZ-.6,.18,.42,.72,4.5) for x in (-1.85,1.85)]+[(0,QE+1.4,QZ-.8,.62,.64,.58,5.2)]); QW=dict(QV,lamps=QV['lamps']+[(0,QE+1.4,QZ+1.6,.20,.48,.84,4.5)])
@sh(90,0,90,1,'QS',QV,look_at(-2.6,2.1,1.6,.1,2.2,10,1380),look_at(-1.9,2.1,3.4,.1,2.15,10,1380),foc=6.5)
def _(c): k=min(1,c.u/.45); h=c.on(90,.62,.3); z=6.6+2.4*k; y=0 if z<6.6 else min(QE,(z-6.5)*.47); c.M('you',-.35,z,y=y,walk=k<1,eyes='open' if h<.5 else 'wide',brow=1,armR=-.2-1.1*h,armL=-.6); c.P('lantern',-.72,z-.05,.6,y=y+.12,fl=0,L=(1.05,0)); barrier(c,0)
@sh(91,0,91,1,'QS',QW,look_at(-.35,2.1,5.9,.05,2.0,10,1420),look_at(-.25,2.1,6.5,.02,2.0,10,1420),foc=3.6)
def _(c): k=c.on(91,.18,1.5); c.M('you',-.95,8.9,y=QE,eyes='wide',mouth='o',brow=1,armR=-1.3,armL=-.6); barrier(c,.42*k); [c.P('spark',.55*math.sin(i*2.4)*k,9.8,1.,y=QE+.3+((i*.37+c.t*.5)%1)*2.1,fl=36,key=-.1) for i in range(14)] if k>0 else None
@sh(92,0,92,1,'QS',QW,look_at(-.2,2.1,6.3,.05,2.12,10,1420),look_at(-.1,2.1,6.6,.05,2.12,10,1420),foc=4.2)
def _(c): barrier(c,.50); c.M('han',.04,10.55,y=QE,eyes='happy' if c.u<.35 else 'open',mouth='talk' if .25<c.u<.9 else 'smile',armL=.5,armR=.55,L=(1.12,0)); c.B(37,.04,10.55,y=QE+2.12); c.M('you',-1.05,8.9,y=QE,eyes='open',mouth='flat',brow=1,sweat=1,armL=-.5,armR=-.3)
@sh(93,0,93,1,'QS',QW,look_at(.9,QE+1.45,13.9,.1,QE+1.15,10.6,1450),look_at(.32,QE+.92,12.35,.08,QE+.66,10.55,1450),foc=2.1)
def _(c): barrier(c,.50,.8); c.M('you',-.95,8.7,y=QE,eyes='open',mouth='flat',brow=1,sweat=1); c.M('han',.04,10.55,y=QE,rear=True,beltItems=None,over=glowhand,armL=.0,armR=.0,L=(1.0,0),rot=0.); c.P('glow',.15,10.8,(.62+.05*math.sin(c.t*2.6))*c.on(93,.15,.8),y=QE+.30,fl=36,key=-.3)
SH.sort(key=lambda s:s['t0']); assert abs(SH[-1]['t1']-TOTAL)<1e-6 and all(abs(a['t1']-b['t0'])<1e-6 for a,b in zip(SH,SH[1:])),[ (a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]
W={}; ST={}
def world(k):
    if k not in W:
        w,S=SETS[k][0](); w.flat=True
        if k!='GK': pass
        S['drop']=(bake('drop',30,40,lambda g:g.shp(cr('15,4! 24,22 15,34 6,22',3,True),'#9fd0dc',2,'#3f6f80'),3),.06,.08); S['spark']=(bake('spark',40,40,lambda g:(g.fill(np.array([[20+16*math.cos(t),20+16*math.sin(t)] for t in np.linspace(0,6.28,16)]),'#ffffff',.5,4),g.fill(np.array([[20+6*math.cos(t),20+6*math.sin(t)] for t in np.linspace(0,6.28,12)]),'#ffffff')),3),.10,.10); W[k]=(w,S); S['glow']=(bake('glow',120,100,lambda g:(g.fill(np.array([[60+44*math.cos(a),50+34*math.sin(a)] for a in np.linspace(0,6.28,24)]),'#ffd35e',.30,14),g.fill(np.array([[60+24*math.cos(a),50+18*math.sin(a)] for a in np.linspace(0,6.28,24)]),'#fff0b0',.55,8)),3),.78,.65)
    return W[k]
def hudof(t): return H35 if t<T(46) else H36 if t<T(60) else H37
V=None
def frame(t):
    global V
    V=V or View(); i=next(i for i,s in enumerate(SH) if t<s['t1']-1e-6 or i==len(SH)-1); s=SH[i]; w,S=world(s['set']); V.clean=CLEAN; sec=s['t1']-s['t0']; u=(t-s['t0'])/sec
    if ST.get('i')!=i: ST.clear(); gc.collect(); ST['i']=i; ST['p']=pack(w.T+SETS[s['set']][1](w,S,s['A']))
    camf=lambda q:lerp_(s['A'],s['B'],min(1,max(0,q/sec))); c=C(); c.w,c.S=w,S; c.cam=camf(t-s['t0']); c.out=[]; c.fx=[]; c.t=t-s['t0']; c.u=u; c.d=sec; c.T=t; s['fn'](c); li=s['li'](u) if callable(s['li']) else s['li']
    V.shot(w,ST['p'],camf,t-s['t0'],sec,c.out,li,foc=s['foc'],dof=s['dof'],mem=s['mem'],tag=i)
    for f,a in c.fx: f(V,*a)
    k=1. # 换天压黑，进出回忆闪一下
    for b in (46,60): k=min(k,ease(abs(t-T(b))/.36)+.0)
    if k<1: V.out[:]=cv2.convertScaleAbs(V.out,alpha=k)
    if i and (s['mem']>=.9)!=(SH[i-1]['mem']>=.9) and t-s['t0']<.22: q=.6*(1-(t-s['t0'])/.22); V.out[:]=cv2.addWeighted(V.out,1-q,np.full_like(V.out,(205,232,246)),q,0)
    if t>TOTAL-.6: V.out[:]=cv2.convertScaleAbs(V.out,alpha=ease((TOTAL-t)/.6))
    if TWIN is not None: TWIN.stdin.write(V.out.tobytes())
    if not CLEAN:
        h=s['hud'] or hudof(t); V.put(*V.text('hud',h)); q=next((x[2] for x in CUES if x[0]<=t<x[1]),'')
        if q: V.put(*V.text('cue',q))
    return V.out
CLEAN=False; TWIN=None
if __name__=='__main__':
    a=sys.argv[1]
    if a=='sheet': # 每个镜头抽一帧：sheet 0.6 起 止
        f=float(sys.argv[2]); lo,hi=int(sys.argv[3]),int(sys.argv[4]); I=[]
        for i,s in list(enumerate(SH))[lo:hi]:
            q=cv2.resize(frame(s['t0']+(s['t1']-s['t0'])*f),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{i} b{s['b']}",(500,350),0,.8,(0,0,255),2); I.append(q)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(f'sh_{f:g}_{lo}.jpg',np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,88])
    if a=='still': [cv2.imwrite(f'st_{x}.jpg',frame(T(int(x.split(".")[0]),float('0.'+x.split('.')[1]))),[1,92]) for x in sys.argv[2:]]
    if a=='seg':
        # 一遍出两份：带字幕的和不带字幕的
        n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; TWIN=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}_clean.mp4'.split(),stdin=subprocess.PIPE); film(o+'.mp4',lambda i:frame((n0+i)/25),n1-n0); TWIN.stdin.close(); TWIN.wait()
    if a=='n': print(len(SH),TOTAL)
