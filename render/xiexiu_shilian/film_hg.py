# -*- coding: utf-8 -*-
"""《假如全修仙界对你的好感每天翻倍》十三张剧情图"""
import sys
from leng import *
import kit
from chuanyue import *
import film_dj
from film_dj import hun,yunb,dian
import hgren
from xijing import *
from changlfy import *
from hgcj import *
from jingren import mei
from cj1 import wu
from leng import _svg
from film_lfy2 import dao_
kit.SH[:]=[]
Y=lambda x,z:float(dg(x,z)); n_=people._n
# ---------- 头顶的数字和左上角的天数 ----------
XIN='M0 9C-3 3 -14 2 -14 -6C-14 -13 -4 -14 0 -7C4 -14 14 -13 14 -6C14 2 3 3 0 9Z'
SE={0:('#5a6470','#c9d2da'),1:('#d8506a','#ffd0d8'),2:('#e0344e','#ffc2cc'),3:('#c0142e','#ffb0a8')}
def hao(c,x,y,z,t,k=1,s=44,dy=0.): # 头顶的好感：一颗心加一个数。k 越大越红
    X,Y_=kit.proj(c.cam,x,y,z); a,b=SE[k]; w=int(s*(.62*len(t)+1.75)); h=int(s*1.45); p=14
    im=_svg(f'hao{t}{k}{s}',w+2*p,h+2*p+10,f'<rect x="{p}" y="{p+5}" width="{w}" height="{h}" rx="{h/2}" fill="#1c1418" opacity=".35"/><rect x="{p}" y="{p}" width="{w}" height="{h}" rx="{h/2}" fill="#fffaf2" stroke="{a}" stroke-width="{s*.10:.1f}"/><path transform="translate({p+s*.82:.1f} {p+h/2+s*.05:.1f}) scale({s*.030:.3f})" d="{XIN}" fill="{a if k else "none"}" stroke="{a}" stroke-width="2.4"/><text x="{p+(w+s*1.25)/2:.1f}" y="{p+h/2+s*.36:.1f}" font-family="Noto Sans CJK SC" font-weight="900" font-size="{s}" text-anchor="middle" fill="{a}">{t}</text>')
    c.post(lambda V:ov(V,im,X-im.shape[1]/2,Y_-im.shape[0]+dy))
def tian(c,d,n): # 左上角：第几天，好感多少
    w=int(250+62*len(d)); w2=int(170+44*len(n)); im=_svg('tian'+d+n,760,250,f'<g><rect x="16" y="22" width="{w}" height="104" rx="18" fill="#1a1216" opacity=".78"/><text x="42" y="98" font-family="Noto Sans CJK SC" font-weight="900" font-size="68" fill="#fff6e4">第 <tspan fill="#ffc83a">{d}</tspan> 天</text><rect x="16" y="138" width="{w2}" height="72" rx="16" fill="#c8203a" opacity=".92"/><path transform="translate(56 176) scale(1.5)" d="{XIN}" fill="#fff"/><text x="90" y="192" font-family="Noto Sans CJK SC" font-weight="900" font-size="46" fill="#fff">{n}</text></g>'); c.post(lambda V:ov(V,im,30,24))
def A(c,w,x,z,**o): c.M(w,x,z,**dict(dict(eyes='open',mouth='flat',blink=9),**o))
def Z(c,x,z,**o): A(c,'zj',x,z,**o)
HD=1.92 # 头顶数字的高度
def T1(i,st,li,cam,foc=5.): return tk(i,0,i,1,st,li,[(i,0,cam,foc)])
def shi(P,O,ink,G,E): P('M-8 50L-2 42L8 43L11 52L2 60Z','#3fa8b0'); P('M-2 42L1 51L11 52M1 51L-8 50',None,'#d8fbff',1.4); P('M-2 42L8 43L11 52L1 51Z','#a8eef0')
def dan(P,O,ink,G,E): O(2,53,7.,7.,'#b06a1c'); O(1.4,52.2,6.4,6.4,'#f0b03c'); O(-.6,50,2.4,2.,'#fff2c8')
def dai_(col): # 储物袋
    def f(P,O,ink,G,E): P('M-9 40C-20 48 -22 66 -12 72H14C24 66 22 48 11 40Z',mix(col,'#1a1010',.45)); P('M-8 40C-18 48 -20 64 -11 70H11C20 64 19 48 10 40Z',col); P('M-10 41L-15 31L-4 36L2 29L7 36L16 32L11 41Z',mix(col,'#ffffff',.18)); P('M-10 41H11',None,'#f0c860',3.2); P('M-9 50C-12 56 -12 62 -9 66',None,mix(col,'#ffffff',.5),2.,.7)
    return n_(f,'dai'+col[1:])
def wan2_(P,O,ink,G,E): # 一碗冒尖的饭
    P('M-15 44H19C18 58 11 64 2 64S-14 58 -15 44Z','#d8dfe2'); P('M-14 45H18C17 57 10 62 2 62S-13 57 -14 45Z','#f6f4ec'); P('M-12 45C-10 32 14 32 16 45Z','#fffdf6'); P('M-14 51Q2 56 18 51',None,'#4a86b8',2.)
def yaoshi(P,O,ink,G,E): G('translate(1 46) rotate(8)'); O(0,8,9,9,None,'#8a5a14',5.4); O(0,8,9,9,None,'#f0c040',3.4); P('M-2.4 17H2.4V46H-2.4Z','#e0a828'); P('M2.4 34h9v4h-9ZM2.4 41h7v4h-7Z','#e0a828'); P('M-1 18V45',None,'#fff0b0',1.2); E()
def chu(P,O,ink,G,E): G('translate(1 44) rotate(-168)'); P('M-2.4 -24H2.6V84H-2.4Z','#8a5a32'); P('M-1 -24V84',None,'#c89a62',1.2); P('M-13 80H13L11 106Q0 112 -11 106Z','#6a7682'); P('M-13 80H13L12.4 86H-12.6Z','#a8b4be'); E()
def yujian(P,O,ink,G,E): G('translate(3 47) rotate(-12)'); P('M-8 -13H9V17H-8Z','#2f8a6a'); P('M-7 -14H8V15H-7Z','#7ad8a8'); P('M-5 -12H-1V13H-5Z','#c8ffe0',op=.7); [P(f'M{x} -9V10',None,'#1a4a38',1.2) for x in(1,4.6)]; E()
def jian_(ang,L=70,k='#cfe0ea'):
    def f(P,O,ink,G,E): G(f'translate(1 43) rotate({ang})'); P('M-3 -18h6v20h-6Z','#2a2028'); P('M-10 0h20v4.6h-20Z','#c89a3c'); P('M-10 0h20v1.8h-20Z','#ffe39a'); P(f'M-4.4 4.6H4.4L3.4 {L*.88:.0f}L0 {L}L-3.4 {L*.88:.0f}Z',mix(k,'#405060',.35)); P(f'M-4.4 4.6H0V{L}L-3.4 {L*.88:.0f}Z',k); P(f'M0 6V{L-6}',None,'#fff',1.); O(0,-19,3.4,3.2,'#c89a3c'); E()
    return n_(f,f'jian{ang}_{L}{k[1:]}')
# ================= 0 开头：三拨杀手，个个红着眼眶 =================
@T1(0,'WS',WSL,R_(.10,1.62,1.55,.12,1.02,6.2,1230),4.7)
def _(c):
    c.M('gl',-1.62,5.75,eyes='none',mouth='frown',armR=-1.45,eR=-.15,fR='fist',handR=jian_(4),armL=.3,eL=-.5,lean=.10,blink=9)
    c.M('gl',-2.55,6.15,eyes='none',mouth='frown',armR=-1.0,eR=-.6,fR='fist',handR=jian_(20),armL=.3,lean=.06,blink=9)
    c.M('sk2',2.02,5.75,flip=True,eyes='none',mouth='frown',armR=-1.45,eR=-.15,fR='fist',handR=dao_(4),armL=.3,eL=-.5,lean=.10,blink=9)
    c.M('sk2',2.95,6.2,flip=True,eyes='none',mouth='frown',armR=-1.0,eR=-.6,fR='fist',handR=dao_(16),armL=.3,lean=.06,blink=9)
    c.M('sk1',-1.0,7.95,eyes='none',mouth='none',armR=-1.2,eR=-.5,fR='fist',handR=jian_(6),armL=.3,lean=.06,blink=9); c.M('sk1',1.62,7.95,flip=True,eyes='none',mouth='none',armR=-1.2,eR=-.5,fR='fist',handR=jian_(6),armL=.3,lean=.06,blink=9)
    Z(c,.20,6.62,y=.42,chair=False,eyes='wide',mouth='flat',sweat=True,armR=-.75,eR=-1.35,armL=.75,eL=1.35,hy=14,look=(-4,0),contact=0,snap=1)
    for x,z in((-1.62,5.75),(-2.55,6.15),(2.02,5.75),(2.95,6.2)): hao(c,x,HD+.10+(.18 if x>0 else 0),z,'131072',3,30)
    tian(c,'18','131072')
# ================= 1 第一天：便宜一块 =================
@T1(1,'JS',JSL,R_(-.35,1.50,1.30,.05,1.18,6.2,1250),4.8)
def _(c):
    A(c,'tz',1.42,7.22,flip=True,eyes='happy',mouth='none',look=(3,0),armR=-1.25,eR=-.5,fR='palm',armL=.3,eL=-.4,lean=.06)
    Z(c,-.95,6.05,eyes='wide',mouth='smile',look=(5,0),armR=-1.25,eR=-.25,fR='open',handR=n_(shi,'shi'),armL=.35,eL=-.6,lean=.04)
    A(c,'dz1',-3.55,8.35,flip=True,eyes='open',look=(3,0)); A(c,'pa3',4.6,8.4,eyes='happy',mouth='smile')
    hao(c,1.42,HD+.02,7.22,'1',1,46); tian(c,'1','1')
# ================= 2 第四天：韩立把手缩回去 =================
@T1(2,'GK',DAY,R_(-.25,1.42,1.95,.10,1.20,6.2,1330),4.3)
def _(c):
    A(c,'hl2',.95,6.1,flip=True,eyes='wide',look=(2,7),brow=.35,sweat=True,armR=-.62,eR=-1.75,handR=n_(dan,'dan'),armL=.55,eL=1.55,fL='palm',lean=-.10,tilt=-.05)
    Z(c,-.95,6.0,eyes='open',mouth='smile',look=(5,2),armR=-1.35,eR=-.15,fR='palm',armL=.25,eL=-.5,lean=.05)
    A(c,'xzlg',-2.75,8.6,eyes='happy',mouth='none',armR=-.9,eR=-.8); A(c,'dizi',2.95,8.7,flip=True,eyes='happy',mouth='smile')
    hao(c,.95,HD,6.1,'8',1,48); hao(c,-2.75,HD,8.6,'8',1,34); hao(c,2.95,HD,8.7,'8',1,34); tian(c,'4','8')
# ================= 3 第八天：劫匪哭着送东西 =================
@T1(3,'XC',XCL,R_(.05,1.40,1.05,.10,1.02,6.2,1180),5)
def _(c):
    c.M('jf',.62,5.95,y=Y(.62,5.95),flip=True,eyes='none',mouth='none',faceExtra=n_(hgren.leih,'leih'),armR=-1.45,eR=-.1,handR=dai_('#8a5ac0'),armL=-1.2,eL=.0,lean=.20,hy=16,blink=9)
    c.M('jf1',1.85,6.4,y=Y(1.85,6.4),flip=True,eyes='none',mouth='frown',faceExtra=n_(hgren.lei(),'leij1'),armR=-1.5,eR=-.2,handR=dai_('#c8503a'),armL=.4,eL=-.6,lean=.14,hy=6,blink=9)
    c.M('jf2',2.95,6.15,y=Y(2.95,6.15),flip=True,eyes='none',mouth='frown',faceExtra=n_(hgren.lei(),'leij2'),armR=-1.3,eR=-.5,handR=dai_('#3a8aa8'),armL=.4,eL=-.6,lean=.10,hy=4,blink=9)
    Z(c,-1.15,6.0,y=Y(-1.15,6.),eyes='wide',mouth='flat',look=(5,3),armR=-.75,eR=-1.25,handR=dai_('#d8a030'),armL=.75,eL=1.25,handL=dai_('#4a9a5a'),lean=-.06)
    for x,z,h in((.62,5.95,-.04),(1.85,6.4,0),(2.95,6.15,0)): hao(c,x,HD+h+Y(x,z),z,'128',2,38)
    tian(c,'8','128')
# ================= 4 第十一天：老祖把你锁起来 =================
@T1(4,'DF',DFL,R_(-.55,1.45,1.75,.12,1.32,7.4,1370),5.2)
def _(c):
    Z(c,-.02,8.42,eyes='wide',mouth='flat',look=(3,2),armR=-1.0,eR=-1.35,armL=1.0,eL=1.35,fR='fist',fL='fist',lean=.04)
    A(c,'lh',1.72,6.35,flip=True,eyes='happy',mouth='none',armR=-1.05,eR=-1.05,fR='fist',handR=n_(yaoshi,'yaoshi'),armL=.35,eL=.7,lean=-.02)
    hao(c,1.72,HD+.20,6.35,'1024',2,44); tian(c,'11','1024')
# ================= 5 第十五天：七派抢人 =================
@T1(5,'PK',PKN,R_(0,1.62,.35,0,1.22,6.4,1130),6)
def _(c):
    Z(c,0,6.1,eyes='strain',mouth='frown',armR=-1.57,eR=0,armL=1.57,eL=0,stR=1.18,stL=1.18,sweat=True,tilt=.08)
    for s,W in((-1,('pa1','pa4','pa2')),(1,('pa0','pa3','pa6'))):
        for i,w in enumerate(W): A(c,w,s*(1.18+.92*i),6.1+.10*i,flip=s>0,eyes='strain' if i!=1 else 'wide',mouth='frown',armR=-1.55,eR=-.05,armL=-1.15,eL=-.2,fR='fist',lean=-.24,brow=-.6,hy=5); hao(c,s*(1.18+.92*i)+s*.18,HD-.06,6.1+.1*i,'16384',2,30)
    for i,(w,x,z) in enumerate((('pa2',-4.1,8.9),('pa5',-2.9,9.5),('pa1',-1.6,9.9),('pa6',1.7,9.9),('pa3',3.0,9.4),('pa0',4.2,8.8))): A(c,w,x,z,flip=x>0,eyes='open',mouth='frown',brow=-.8,armR=-2.5,eR=-.2,fR='fist',handR=jian_(4,62),armL=.4,eL=-.6)
    tian(c,'15','16384')
# ================= 6 骂走万小山 =================
@T1(6,'XD',XDL,R_(.10,1.25,1.35,.12,1.02,6.2,1240),4.9)
def _(c):
    def beng(P,O,ink,G,E): P('M-24 -84L18 -72L19 -63L-24 -75Z','#fbf6ea'); P('M-24 -80L18 -68',None,'#d8ccb4',1.2); P('M-6 -82C2 -84 8 -78 4 -73C-2 -69 -10 -74 -6 -82Z','#d8402e',op=.85)
    A(c,'ws',1.15,6.05,y=Y(1.15,6.05),flip=True,eyes='open',mouth='frown',look=(4,2),brow=.7,armR=-1.0,eR=-.75,handR=n_(wan2_,'fan'),armL=.95,eL=.8,handL=n_(wan2_,'fan'),front=n_(lambda *a:(people.LOOK['ws']['front'](*a),beng(*a)),'wsb'))
    Z(c,-1.10,6.0,y=Y(-1.1,6.0),flip=True,eyes='closed',mouth='frown',tilt=.12,armL=-1.45,eL=.05,fL='palm',armR=.2,eR=-.3,lean=.05)
    hao(c,1.15,HD+Y(1.15,6.05),6.05,'16384',2,44); tian(c,'15','16384')
# ================= 7 第二十一天：元婴排队夺舍 =================
@T1(7,'PK',PKN,R_(.55,1.55,1.05,.62,1.82,6.3,1190),5.4)
def _(c):
    Z(c,-.75,6.1,eyes='strain',mouth='frown',armR=-2.35,eR=-1.15,armL=2.35,eL=1.15,sweat=True,tilt=-.06)
    P0=[(-.62,1.72,6.02,.50,.0),(.10,2.10,6.1,.50,-1.0),(1.02,2.22,6.3,.50,-.12),(1.78,2.36,6.5,.52,-.06),(2.58,2.50,6.8,.54,0),(3.45,2.62,7.2,.56,0)]
    q=[dict(eyes='happy',mouth='smile',rig=dict(sR=-.3,eR=-.3,sL=.3,eL=.3)),dict(eyes='strain',mouth='frown',brow=-1,rig=dict(sR=-1.8,eR=-.1,sL=-1.3,eL=0,lean=.1))]+[dict(eyes=e,mouth=m,rig=dict(sR=a,eR=-.4,sL=.3,eL=-.4,lean=.06)) for e,m,a in(('open','frown',-1.2),('happy','smile',-.5),('open','flat',-.4),('happy','smile',-2.3))]
    for i,((x,y,z,s,r),w,o) in enumerate(zip(P0,('lh','pa1','xg','pa4','lh','pa0'),q)): hun(c,w,x,y,z,s,'yy%d'%i,i>0,.96,rot=r if i!=1 else .25,h=560,**o)
    for i,(x,y,z,s,r) in enumerate(P0): i>1 and hao(c,x,y+.98*s/.5*.52+.42,z,'104万',3,30)
    tian(c,'21','104万')
# ================= 8 第二十五天：人全来了 =================
RQ=('man','wan2','chan','shusheng','diao','yatou','laotou','lv','fen','tz','dz1','dz2','ws','pa3','pa1')
@T1(8,'GK',DAY,R_(.0,2.05,1.10,.0,1.25,8.2,1120),6)
def _(c):
    r=np.random.RandomState(8); n=0
    for j,z in enumerate((6.3,7.1,7.9,8.8,9.7)):
        m=6+j
        for i in range(m):
            x=(i-(m-1)/2)*(.98)+.18*(j%2)+r.uniform(-.08,.08); w=RQ[(i*4+j*7)%len(RQ)]; a=r.uniform(-1.6,-1.1); A(c,w,x,z+r.uniform(-.1,.1),flip=x>0,eyes='happy',mouth='smile' if w not in('tz','laotou','man') else 'none',look=(0,0),armR=a,eR=-.25,armL=-a if (i+j)%3==0 else .4,eL=.25,handR=n_(chu,'chu') if (i+j*2)%5==0 else None,fR='palm' if (i+j*2)%5 else 'fist',lean=.05)
            if j<2 and i%2==j: hao(c,x,HD+.06,z,'1677万',3,26)
    Z(c,.05,3.75,rear=True,armR=-.7,eR=-.9,armL=.7,eL=.9,lean=-.05)
    tian(c,'25','1677万')
# ================= 9 第三十一天：天雷拐弯，天合上了 =================
@T1(9,'FS',FSL,R_(.0,1.05,.10,.0,2.35,7.,1010),6.6)
def _(c):
    for i,(x,y,z,w,o) in enumerate(((-26,14,60,36,.96),(26,15,60,36,.96),(-9,21,64,34,.96),(11,21.5,64,34,.96),(-38,8,66,32,.9),(38,8,66,32,.9),(0,25,66,40,.96),(-18,9,70,26,.8),(19,9,70,26,.8))): yunb(c,x,y,z,w,i,o,(.34,.24,.27))
    c.w.bill(dian('hgx',700,1000,12),17,55,12,22,c.cam,y=3,fl=36,L=(1.,0),out=c.out,key=.2,op=.7)
    storm(c,(),.55)
    Z(c,-.05,6.35,y=.305,eyes='wide',mouth='flat',look=(3,-7),armR=-1.9,eR=-.3,fR='palm',armL=1.9,eL=.3,fL='palm',lean=-.05)
    def lei_(F,J):
        r=np.random.RandomState(4); P=[]
        for u in np.linspace(0,1,15): P.append((-.35+.10*math.sin(u*9)+r.uniform(-.14,.14),7.4-4.35*u,6.35))
        for u in np.linspace(.08,1,17): a=u*math.pi*.62; P.append((-.35+3.9*u**1.1+r.uniform(-.07,.07),3.05-.42*math.sin(u*math.pi)+1.5*u*u+r.uniform(-.09,.09),6.35+.6*u))
        Q=[J(*p)[0] for p in P]; k=J(0,1,6.35)[1]
        for w,col,a in((.42,(255,190,150),.30),(.20,(255,226,180),.60),(.085,(255,250,235),1.)): F.rib(Q,k*w,col,a,True,ta=.02,tb=.25)
        for i0,sg in((5,-1),(9,1),(20,1),(25,-1)):
            p=np.array(P[i0]); B_=[p]; 
            for _ in range(6): p=p+[sg*r.uniform(.08,.24),r.uniform(-.24,.02),0]; B_.append(p)
            F.rib([J(*q)[0] for q in B_],k*.035,(255,240,215),.9,True,ta=.05,tb=.6)
        F.glow(*J(-.05,3.0,6.35)[0],k*1.5,(255,220,170),.5)
    c.F(lei_)
    hao(c,.95,5.05,6.5,'10.7亿',3,70); tian(c,'31','10.7亿')
# ================= 10 第三十二天：道友，借过 =================
@T1(10,'XE',XEL,R_(.05,1.32,1.75,.10,1.12,6.2,1300),4.4)
def _(c):
    A(c,'hl2',1.0,5.95,y=Y(1.,5.95),flip=True,eyes='half',look=(-1,0),armR=-.2,eR=-.3,armL=.35,eL=-.4,lean=.04)
    def han_(P,O,ink,G,E): [ (P(f'M{x-6} 12Q{x} 16 {x+6} 12',None,'#5fb4e0',2.6)) for x in(-3,26)]; P('M-14 -10Q-8 -16 0 -17M37 -10Q31 -16 23 -17',None,'#33282b',2.4)
    Z(c,-.95,6.1,y=Y(-.95,6.1),eyes='wide',mouth='smile',look=(5,0),faceExtra=n_(han_,'hanlei'),armR=-.75,eR=-1.7,armL=.75,eL=1.7,lean=.03)
    hao(c,1.0,HD+Y(1.,5.95),5.95,'0',0,56); tian(c,'32','21亿')
# ================= 11 玉简上的字 =================
@T1(11,'XE',XEL,R_(.45,1.20,2.35,.75,1.05,6.2,1350),3.2)
def _(c):
    dim(c,.62,13)
    s='<defs><linearGradient id="y" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8ffe8"/><stop offset=".35" stop-color="#86dcb0"/><stop offset="1" stop-color="#2f9068"/></linearGradient><radialGradient id="h" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#fffdf6"/><stop offset=".65" stop-color="#f6ecdc"/><stop offset="1" stop-color="#d0b294"/></radialGradient><linearGradient id="x" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#7db4c4"/><stop offset="1" stop-color="#28505f"/></linearGradient></defs>'
    s+='<g transform="rotate(-5 700 420)"><rect x="432" y="72" width="560" height="760" rx="36" fill="#123a2a" opacity=".45"/><rect x="420" y="50" width="560" height="760" rx="34" fill="#1f6a4c"/><rect x="420" y="44" width="560" height="752" rx="34" fill="url(#y)"/><rect x="452" y="76" width="496" height="688" rx="20" fill="none" stroke="#1f7a56" stroke-width="7" opacity=".8"/><path d="M470 110Q520 300 476 700" stroke="#fff" stroke-width="16" opacity=".4" fill="none" stroke-linecap="round"/>'
    for i,l in enumerate(('见到此人','快跑！')):
        for j,ch in enumerate(l): x=(820,600)[i]+(-5,6,-3,5)[j]; y=(210+j*150) if i==0 else (240+j*205); z=(140,190)[i]; s+=f'<text transform="translate({x} {y+z*.36:.0f}) rotate({(-5,4,-3,6)[j]})" font-family="Noto Serif CJK SC" font-weight="900" font-size="{z}" text-anchor="middle" fill="{("#123a2a","#b8182a")[i]}">{ch}</text>'
    s+='</g><path d="M-40 1000L330 640L470 800L250 1100Z" fill="url(#x)"/><path d="M318 628L486 794L446 838L280 670Z" fill="#22404e"/><path d="M326 634L486 790" stroke="#a8d2d4" stroke-width="7"/><circle cx="462" cy="716" r="104" fill="url(#h)"/><path d="M500 640Q580 620 596 668Q590 712 520 716Z" fill="url(#h)"/><path d="M430 770q40 26 80 2" stroke="#c4a488" stroke-width="7" fill="none" stroke-linecap="round"/>'
    s+='<path d="M1440 1000L1070 640L930 800L1150 1100Z" fill="url(#x)"/><path d="M1082 628L914 794L954 838L1120 670Z" fill="#22404e"/><path d="M1074 634L914 790" stroke="#a8d2d4" stroke-width="7"/><circle cx="938" cy="716" r="104" fill="url(#h)"/><path d="M900 640Q820 620 804 668Q810 712 880 716Z" fill="url(#h)"/><path d="M970 770q-40 26 -80 2" stroke="#c4a488" stroke-width="7" fill="none" stroke-linecap="round"/>'
    im=_svg('yujian',1400,1000,s); c.post(lambda V:ov(V,im,260,70))
# ================= 12 0 变成 1，拔腿就跑 =================
@T1(12,'XE',XEL,R_(-.05,1.30,1.25,.20,1.10,6.2,1200),5)
def _(c):
    A(c,'hl2',1.85,6.0,y=Y(1.85,6.)+.10,eyes='wide',look=(-4,0),mouth='flat',sweat=True,lean=.30,armR=-1.3,eR=-1.2,handR=n_(yujian,'yj'),armL=1.1,eL=1.0,walk=True,snap=1,contact=0)
    Z(c,-1.35,6.15,y=Y(-1.35,6.15),eyes='wide',mouth='flat',look=(5,0),armR=-1.45,eR=-.1,fR='palm',armL=.3,eL=-.5,lean=.06)
    c.F(lambda F,J:([puff(F,J,1.35-.35*i,5.9,.35+.12*i,-1,7,.8,3+i) for i in range(3)],[F.rib([J(1.45-1.5*u,Y(1,6)+h,5.95)[0] for u in np.linspace(0,1,12)],J(1,1,6)[1]*.022,(255,255,250),.7,False,ta=.1,tb=.7) for h in(.55,.95,1.35)]))
    hao(c,1.98,HD+Y(1.85,6.)+.14,6.0,'1',2,58); tian(c,'32','21亿')
if __name__=='__main__': run(sys.modules[__name__])
