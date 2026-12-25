# -*- coding: utf-8 -*-
"""《厉飞雨的一生》整片，人物不开口。时间在 b_lfy2.json，配音来了改那里。镜头里的动作按秒写，镜头变长就多停一会儿"""
import sys
from leng import *
import kit
from chuanyue import *
kit.SH[:]=[]
import jingren,jingren2
from xijing import *
from changlfy import *
from jingren import mei
from cj1 import wu
Y=lambda x,z:float(dg(x,z))
sm_=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1.,max(0.,(t-a)/(b-a))))
n_=people._n
# ================= 道具 =================
def zhen_(n,k=None): # 头上扎着 n 根银针
    def f(P,O,ink,G,E):
        mei(k or ('tong' if n<3 else 'ping'))(P,O,ink,G,E)
        for x,y,a in ((-17,-26,-22),(6,-33,2),(27,-25,22))[:n]: G(f'translate({x} {y}) rotate({a})'); P('M0 1V-27',None,'#66747f',2.6); P('M-.5 1V-27',None,'#f6fbfd',1.4); P('M0 -20V-29',None,'#d8a63c',3.4); P('M-.7 -20V-29',None,'#ffe9a8',1.2); O(0,-30.4,2.4,2.4,'#e6b84c'); E()
    return n_(f,f'zh{n}{k}')
def nazhen(P,O,ink,G,E): G('translate(1 48) rotate(20)'); P('M0 -4V24',None,'#66747f',2.6); P('M-.5 -4V24',None,'#f6fbfd',1.4); P('M0 -9V0',None,'#d8a63c',3.4); O(0,-10,2.4,2.4,'#e6b84c'); E()
def dao_(ang,L=63,lie=False): # 雁翎刀；lie 裂了的
    def f(P,O,ink,G,E):
        G(f'translate(1 43) rotate({ang})'); P('M-3.6 -20h7.6v24h-7.6Z','#241a20'); [P(f'M-3.6 {-17+i*5}l7.6 3.4',None,'#b8322a',1.9) for i in range(4)]; O(.2,-22,4.8,3.8,'#e2b04a'); O(-.6,-23,2.2,1.4,'#fff0b8'); P('M-1 -25C-6 -31 -3 -36 -7 -42M1 -25C-1 -32 3 -36 0 -43',None,'#c5362c',2.); P('M-9.4 1h19v4.6h-19Z','#9a6e24'); P('M-9.4 .6h19v2.4h-19Z','#f0c860')
        P(f'M-5 5.6H6C8.6 {L*.42:.0f} 9.6 {L*.70:.0f} 7 {L*.84:.0f}C4 {L*.94:.0f} -1 {L*.99:.0f} -7 {L}C-6 {L*.86:.0f} -5.6 {L*.5:.0f} -5 5.6Z','#c9d6de'); P(f'M-5 5.6H-.4C.4 {L*.45:.0f} .6 {L*.75:.0f} -7 {L}C-6 {L*.86:.0f} -5.6 {L*.5:.0f} -5 5.6Z','#7f95a4'); P(f'M1.4 9C3 {L*.4:.0f} 3 {L*.6:.0f} 1.6 {L*.76:.0f}',None,'#8ea3b0',1.3,.9); P(f'M5.4 8C7.8 {L*.42:.0f} 8.6 {L*.68:.0f} 6 {L*.83:.0f}C3 {L*.92:.0f} -2 {L*.97:.0f} -6 {L*.99:.0f}',None,'#ffffff',1.5,.95)
        if lie: P(f'M8 {L*.30:.0f}l-6 4l3 4l-6 5',None,'#2a2430',1.7); P(f'M8.6 {L*.58:.0f}l-7 2l1 5l-6 2',None,'#2a2430',1.6); P(f'M-5 {L*.46:.0f}l4 3',None,'#2a2430',1.3)
        E()
    return n_(f,f'dao{ang}_{L}{lie}')
def wan(P,O,ink,G,E): # 抽髓丸，一颗粉的
    O(2,53,7.4,7.4,'#b8446a'); O(1.4,52.2,6.9,6.9,'#ee7fa0'); O(-.8,49.6,2.6,2.1,'#ffe6ee')
def zui(on): # 手送到嘴边：药丸画在脸前面，再把他自己的手盖上来
    def f(P,O,ink,G,E): on and (O(17,-113,7,7,'#b8446a'),O(16.4,-113.8,6.5,6.5,'#ee7fa0'),O(14.4,-116,2.4,2,'#ffe6ee'))
    q=n_(f,'zui%d'%on); q.shou='R'; return q
def yao(P,O,ink,G,E): # 手里的小药瓶
    P('M-6 46C-9 50 -9 58 -5 61H9C13 58 13 50 10 46L6 42V38H-2V42Z','#b9c8c4'); P('M-5 46.4C-7.6 50 -7.6 57 -4.4 60H4C7 57 7 50 4.6 46.4L3 42.4V38H-1.4V42.4Z','#eef4ee'); O(2,36.6,5,3.8,'#c4301f'); O(1,35.6,2.4,1.3,'#f08a6a'); P('M-4 53h12',None,'#6aa4b0',1.4)
def tong(P,O,ink,G,E): # 袖口里的铁筒
    G('translate(1 40) rotate(-20)'); P('M-7 -14H7V24H-7Z','#3b444e'); P('M-7 -14H-3V24H-7Z','#6d7a86'); P('M-1.6 -14H1V24H-1.6Z','#a4b2be',op=.8); P('M4 -14H7V24H4Z','#20262d'); [P(f'M-8 {y}H8V{y+4}H-8Z','#c39a48') or P(f'M-8 {y}H8',None,'#ffe4a0',1.) for y in(-9,4,18)]; O(0,24,7,3,'#14181d'); O(0,24,4.2,1.7,'#5a6670'); E()
def zhi(P,O,ink,G,E): # 纸条：几行字，底下一个笑脸
    G('translate(4 50) rotate(80)'); P('M-19 -9L17 -11L20 37L-17 39Z','#b8a47c',op=.6); P('M-20 -11L16 -13L18 35L-18 37Z','#fbf5e2'); [P(f'M{-14+q*.3} {y}q4 -2 8 0t8 0t{l} 0',None,'#3a3038',1.6,.85) for q,y,l in((0,-4,8),(1,2.5,5),(2,9,8))]; O(0,23,8.4,8.4,None,'#3a3038',1.7); O(-3,21,1.1,1.6,'#3a3038'); O(3.2,21,1.1,1.6,'#3a3038'); P('M-4 25.4q4 4 8 0',None,'#3a3038',1.6); E()
def cup(P,O,ink,G,E): P('M-8 41h18q-1 12 -9 12t-9 -12Z','#e9e0cc'); P('M4 41h6q-1 12 -9 12q5 -3 3 -12Z','#b9a988',op=.8); O(1,41,9,3.,'#8f4a2a'); O(1,40.6,7.4,2.,'#d08a48')
def ce(P,O,ink,G,E): # 仙官的名册
    G('translate(2 46) rotate(-14)'); P('M-15 -9H17V17H-15Z','#7a5818'); P('M-14 -10H1V15H-14ZM2 -10H17V15H2Z','#fbf5e2'); [P(f'M-11 {y}h9M5 {y}h9',None,'#6a5a60',1.2,.8) for y in(-5,-1,3,7,11)]; P('M1.4 -10V15',None,'#c8b88c',1.6); E()
def chi_(P,O,ink,G,E): # 背上的翅膀
    for s,k in ((-1,'#7fd4ea'),(1,'#b9a6ee')):
        for i in range(9): a=math.radians(-62+i*15); L=84-abs(i-2.5)*7; G(f'translate({s*10} -84) rotate({math.degrees(a)*s:.0f}) scale({s} 1)'); P(f'M0 -5C{L*.4:.0f} -11 {L*.8:.0f} -8 {L:.0f} 0C{L*.8:.0f} 6 {L*.4:.0f} 7 0 5Z',mix(k,'#ffffff',.55+.04*i)); P(f'M6 0H{L*.86:.0f}',None,'#ffffff',1.2,.8); E()
        P(f'M{s*6} -72Q{s*10} -104 {s*40} -112',None,'#e2b04a',5.)
def HL(c,x,z,**o): c.M('hl2',x,z,**dict(dict(eyes='open',mouth='flat'),**o))
def LF(c,x,z,**o): c.M('lfy',x,z,**dict(dict(eyes='open',mouth='flat'),**o))
def hui(t,T0=1.05): # 一下一下抡刀：0 举着 1 劈到底
    u=(t%T0)/T0; return sm_(.30,.44,u)*(1-sm_(.66,1.,u))
def qiu(c,x,y,z,r,a=1.,col=(150,225,255)): a>.02 and c.F(lambda F,J:(F.glow(*J(x,y,z)[0],J(x,y,z)[1]*r*4.5,col,.55*a),F.glow(*J(x,y,z)[0],J(x,y,z)[1]*r*2.,(200,245,255),.8*a),F.dot(*J(x,y,z)[0],J(x,y,z)[1]*r*.6,(245,255,255),a,False)))
LWU=[(-6,-.5,13.5,9,.75),(1,-.7,14.5,10,.8),(8,-.5,13.8,9,.75),(-3,-.3,17,12,.7),(6,-.4,18,12,.7)]
CL=R_(.35,1.35,1.0,.65,1.22,6.5,1120)
# ================= 一、要强，吃要命的药 =================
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
# ================= 二、溪边，成了兄弟 =================
@tk(4,0,4,1,'XC',XCL,[(4,0,R_(.15,1.30,.55,.10,1.05,6.2,1080),5.6),(4,.55,R_(.25,1.25,.85,.25,.98,6.2,1130),5.4),(4,1,R_(.45,1.15,1.25,.45,.85,6.2,1210),5)],fade=.45,every=.24)
def _(c):
    t=c.t; u=sm_(.3,3.1,t); x=-3.3+2.55*u; see=t>1.9; w=t>3.3
    HL(c,x,6.25,y=Y(x,6.25),eyes='wide' if w else 'open',look=(5,3) if see else (2,0),armR=-.15 if not w else -.75,eR=-.25 if not w else -.9,armL=.12 if not w else .45,lean=.0 if not w else .12,tilt=0 if not see else .04)
    f=sm_(2.75,3.35,t); b=.03*math.sin(t*9)*(t<2.75); k=min(1.,max(0,(t-3.35)/.5)); bo=.05*math.sin(math.pi*k)*(k<1)
    c.M('lfy' if f<.62 else 'lfyt',1.72+.16*f,6.0,y=Y(1.3,6.0)+.13*f+bo,rot=1.23*f,snap=f>0,contact=0 if f>.3 else 1,blink=9 if f>0 else 0,eyes='strain',mouth='flat',faceExtra=mei('tong'),sweat=t>.8,lean=(.30+b)*(1-f)+.06*f,tilt=.14+b,hy=6+2*math.sin(t*9)*(t<2.75),armR=.30,eR=-1.55,armL=-.62,eL=-1.05)
def tang(c,**o): c.M('lfyt',1.88,6.0,**dict(dict(y=Y(1.3,6.)+.13,rot=1.23,snap=1,contact=0,blink=9,mouth='flat',armR=-.1,eR=-.5,armL=-.35,eL=-.7,hy=7),**o))
def dun(c,dx=0.,**o): HL(c,-.42+dx,5.85,**dict(dict(y=Y(-.4,5.85)-.03,chair=True,lean=.10,tilt=.10,look=(6,4),armR=-1.05,eR=-.75,armL=.30,eL=-.9),**o))
@tk(5,0,5,1,'XC',XCL,[(5,0,R_(.62,1.02,1.75,.58,.66,6.2,1430),5),(5,1,R_(.66,.98,2.15,.62,.64,6.2,1500),4.6)],every=.24)
def _(c):
    t=c.t; Z=(1.05,1.75,2.45); n=sum(t>=z for z in Z); ok=t>3.1; p=0.
    for z in Z: p=max(p,sm_(z-.34,z-.02,t)*(1-sm_(z+.10,z+.34,t)))
    tang(c,eyes='strain' if not ok else 'closed' if t<4.1 else 'open',look=(0,-5),faceExtra=zhen_(n),sweat=t<3.1,armR=-.25 if not ok else -.1,eR=-1.5 if not ok else -.5,eL=-1.4 if not ok else -.7)
    dun(c,blink=9 if p>.2 else 0,lean=.10+.10*p,armR=-1.05-.72*p,eR=-.75+.62*p,handR=n_(nazhen,'nazhen') if (n<3 and p<.97) else None)
@tk(6,0,6,1,'XC',XCL,[(6,0,R_(.50,1.00,2.35,.46,.70,6.2,1500),4.5),(6,1,R_(.52,.98,2.85,.50,.70,6.2,1560),4)],every=.24)
def _(c):
    t=c.t; a=sm_(.4,1.0,t); b=sm_(3.9,4.5,t); d=sm_(4.75,5.2,t); q=t>4.62; he=2.0<t<3.7 # 举着那颗药，犹豫，还是喂给他
    tang(c,eyes='open' if t<4.5 else 'closed',look=(-5,-6),faceExtra=zhen_(3,'jing' if t<4.6 else 'ping'))
    dun(c,dx=.40*b*(1-d),walk=False,stR=1+.14*b*(1-d),armR=-1.05-.95*a+.30*b*(1-d)+.95*d,eR=-.75-.55*a+1.15*b*(1-d)+.55*d,handR=n_(wan,'wan') if (a>.15 and not q) else None,look=(6,-1) if .8<t<2. else (6,5),eyes='half' if he else 'open',tilt=.10-.10*he,lean=.10+.16*b*(1-d),brow=.35 if t<4.2 else 0)
@tk(7,0,7,1,'XD',XDL,[(7,0,R_(.05,1.10,.95,.05,1.08,6.1,1200),5.4),(7,.45,R_(.05,1.08,1.25,.05,1.10,6.1,1250),5),(7,1,R_(-.02,1.10,2.05,-.02,1.17,6.1,1340),4.4)],fade=.5,every=.24)
def _(c):
    t=c.t-.3; s=sm_(1.05,1.30,t)
    HL(c,-.62,6.15,y=Y(-.6,6.15),flip=t<.95,eyes='open' if t<1.2 else 'wide' if t<3.4 else 'open',look=(0,2) if t<.95 else (4,0) if t<1.9 else (6,7) if t<3.2 else (6,-2),brow=.0 if t<1.2 else .35,lean=.0 if t<1.2 else -.09,tilt=0 if t<1.2 else -.05,armR=-.2 if t<1.2 else -.55,eR=-.8 if t<1.2 else -1.35,armL=.2 if t<1.2 else .62,eL=-.4 if t<1.2 else 1.25,fR='palm' if t>1.2 else 'open')
    LF(c,.95-.24*s,5.80,y=Y(.9,5.8),flip=True,eyes='half',mouth='frown',faceExtra=mei('nu'),lean=.02+.08*s,armR=-.35-1.42*s,eR=-.55+.50*s,handR=dao_(4 if s>.3 else 30),fR='fist',armL=.35,eL=-.5)
@tk(8,0,8,1,'XD',XDL,[(8,0,R_(-.40,.62,3.55,-.52,.60,6.1,1650),2.6),(8,1,R_(-.44,.62,3.80,-.54,.60,6.1,1700),2.4)],every=.24)
def _(c): # 袖口：手一直搭在铁筒上
    t=c.t; k=sm_(.4,1.3,t); HL(c,-.62,6.15,y=Y(-.6,6.15),eyes='open',look=(6,-2),lean=-.09,armR=-.45,eR=-1.2,fR='palm',armL=.10+.10*k,eL=-.30-1.05*k,handL=n_(tong,'tong'),fL='fist')
    LF(c,.71,5.80,y=Y(.7,5.8),flip=True,eyes='half',mouth='frown',faceExtra=mei('nu'),lean=.10,armR=-1.77,eR=-.05,handR=dao_(4),fR='fist',armL=.35,eL=-.5)
@tk(9,0,9,1,'XD',XDL,[(9,0,R_(.05,1.10,1.55,.05,1.10,6.1,1290),4.8),(9,1,R_(.08,1.08,2.25,.08,1.10,6.1,1370),4.2)],every=.24)
def _(c): # 递药瓶，刀放下，接过去
    t=c.t; a=sm_(.5,1.2,t); s=1-sm_(2.4,3.2,t); g=t>4.45; r=sm_(3.7,4.4,t); d=sm_(4.6,5.2,t)
    HL(c,-.62,6.15,y=Y(-.6,6.15),eyes='open' if t<4.9 else 'happy',mouth='flat' if t<4.9 else 'smile',look=(6,0),lean=-.06*(1-a)+.05*a,armR=-.45-.70*a+.65*d,eR=-1.2+.95*a-.3*d,handR=n_(yao,'yao') if (a>.2 and not g) else None,armL=.2,eL=-.6)
    LF(c,.75,5.80,y=Y(.7,5.8),flip=True,eyes='half' if t<1.6 else 'open',look=(5,3) if t>1.4 else (0,0),mouth='frown' if t<3.6 else 'flat',faceExtra=mei('nu') if t<2.6 else mei('ping'),lean=.08*s,armR=-.30-1.47*s,eR=-.35+.30*s,handR=dao_(4 if s>.4 else 24),fR='fist',armL=.35+0*r,eL=-.5) if r<=0 else LF(c,.75,5.80,y=Y(.7,5.8),flip=True,eyes='open',look=(5,3),mouth='flat' if t<5.2 else 'smile',faceExtra=mei('ping'),armR=-.30,eR=-.35,handR=dao_(24),fR='fist',armL=.35-1.85*r+.75*d,eL=-.5+.35*r-1.0*d,handL=n_(yao,'yao') if g else None)
@tk(10,0,10,1,'XD',XDL,[(10,0,R_(2.35,1.05,1.75,2.80,.80,6.3,1270),4.8),(10,1,R_(2.50,1.02,2.45,2.86,.82,6.3,1340),4.2)],fade=.4,every=.24)
def _(c): # 并排坐在石头上，一巴掌拍得韩立往前一栽
    t=c.t; a=sm_(1.0,1.45,t); b=sm_(1.55,1.70,t); r=sm_(2.6,3.2,t); q=sm_(1.66,1.80,t)*(1-sm_(2.1,2.7,t))
    LF(c,2.30,5.46,y=PH-.24,chair=True,eyes='happy' if t>1.9 else 'open',mouth='flat' if t<1.7 else 'smile',look=(5,0),faceExtra=mei('ping'),armR=-.3-1.25*a-.35*(a-b)+.0*r,eR=-.4+.25*a,armL=.3,eL=-.8,lean=.04+.05*b,tilt=.05)
    HL(c,3.42,5.42,y=PH-.24,chair=True,flip=True,eyes='open' if t<1.62 else 'wide' if t<2.7 else 'happy',mouth='flat' if t<3. else 'smile',look=(3,2),lean=.02+.30*q,tilt=.02+.12*q,armR=-.35-.5*q,eR=-.9,armL=.3,eL=-.8,hy=3*q,snap=0)
# ================= 三、韩立走了，在外头一直报他的名 =================
@tk(11,0,11,1,'XE',XEL,[(11,0,R_(1.55,1.20,.95,1.75,.95,6.2,1130),5.3),(11,1,R_(1.90,1.12,1.85,2.10,.88,6.2,1240),4.5)],fade=.5,every=.24)
def _(c):
    t=c.t; u=sm_(.3,3.6,t); x=-1.2+3.0*u; w=t>3.5
    LF(c,x,6.1,y=Y(x,6.1),look=(2,0) if t<2.8 else (5,5),eyes='open' if t<3.7 else 'wide' if t<5. else 'open',mouth='smile' if t<2.6 else 'flat',faceExtra=mei('ping') if t<3.6 else mei('jing') if t<5 else mei('tong'),armR=-.2-.2*w,eR=-.3-.5*w,armL=.15,lean=.10*w,tilt=.05*w)
@tk(12,0,12,1,'XF',XFL,[(12,0,R_(2.20,1.18,2.45,2.05,1.06,6.1,1450),4),(12,1,R_(2.12,1.18,3.15,2.0,1.10,6.1,1540),3.4)],every=.24)
def _(c):
    t=c.t; d=sm_(3.6,4.4,t); LF(c,1.80,6.1,y=Y(1.8,6.1),eyes='open',look=(5,5) if t<3.5 else (6,-4),faceExtra=mei('tong') if t<4.6 else mei('ping'),armR=-1.55+.35*d,eR=-.95+.25*d,handR=n_(zhi,'zhi'),armL=.12,eL=-.25,tilt=.10*(1-d)-.05*d,lean=.03*(1-d),mouth='flat' if t<5. else 'smile')
@tk(13,0,13,1,'HA',HAL,[(13,0,R_(-.62,1.18,1.35,-.02,1.25,6.2,1230),5),(13,1,R_(-.50,1.18,2.05,.06,1.26,6.2,1310),4.3)],fade=.45)
def _(c): # 妖王搂着他喝酒，问他贵姓。他眼珠一转
    t=c.t; q=.05*math.sin(t*3.2); a=sm_(3.0,3.6,t); b=sm_(5.4,6.1,t)
    c.M('hl2',-.52,6.02,eyes='open' if t<1.6 else 'wide' if t<5.2 else 'happy',mouth='flat' if t<5.4 else 'smile',look=(4,-3) if t<2.6 else (-7,1) if t<4.0 else (7,1) if t<4.9 else (4,-3),brow=0 if t<1.6 else .5 if t<5.2 else 0,sweat=1.6<t<6.2,tilt=-.08+.05*b,lean=-.06+.06*b,armR=-.55-.95*b,eR=-1.3-.2*b,handR=n_(cup,'cup'),armL=.2,eL=-.5)
    c.M('fx2',.74,5.95,size=1.26,flip=True,eyes='happy' if t<1.0 else 'open' if t<5.6 else 'happy',mouth='smile',look=(5,4),lean=.05+.10*sm_(.6,1.3,t)+.03*q,tilt=.05+q,armR=-1.35+.12*q,eR=.05,armL=.6+.4*math.sin(t*1.4),eL=1.2,handL=n_(cup,'cup'))
@tk(14,0,14,1,'HB',HBL,[(14,0,R_(-1.05,1.35,.75,-.75,1.65,7.2,1090),6.2),(14,.45,R_(-1.05,1.35,.85,-.75,1.65,7.2,1100),6.2),(14,1,R_(-.95,1.30,.95,-.35,2.35,8.,1090),7)])
def _(c): # 一回头，翅膀没了，人背着翅膀飞远了
    t=c.t; u=sm_(.2,1.5,t); x=1.35-1.35*u; w=t>1.9; p=sm_(3.3,3.7,t)
    c.M('fx2',x,6.9,size=1.22,flip=t<3.0,eyes='happy' if t<1.7 else 'wide',mouth='smile' if t<1.8 else 'flat' if t<3.4 else 'frown',look=(3,1) if t<3. else (5,-8),armR=-.4-.4*w-1.35*p,eR=-.6-.2*w+.4*p+.14*p*math.sin(t*22),armL=.4+.3*w,eL=.7,fR='open' if p<.5 else 'fist',lean=.08*w*(1-p)-.05*p,tilt=.04-.12*p)
    if t>2.4: v=(t-2.4)/4.1; c.M('hl2',-.6+7.0*v,17.,y=4.1+3.4*v+.18*math.sin(t*5),contact=0,walk=False,snap=1,rot=-.42,size=1.35,back=n_(chi_,'chi'),eyes='happy',mouth='smile',armR=-1.4,eR=-.1,armL=.8,eL=.2,hy=0)
# ================= 四、回来人已经不在了 =================
@tk(15,0,15,1,'CT',CTL,[(15,0,R_(-.25,1.55,.55,.0,1.42,7.,1130),5.6),(15,1,R_(-.15,1.48,1.75,.05,1.32,7.,1230),4.8)],fade=.6)
def _(c):
    t=c.t; u=sm_(.2,2.7,t); a=sm_(2.7,3.4,t); smoke(c)
    HL(c,-2.7+1.75*u,6.2,look=(3,0) if t<3.4 else (6,1),eyes='open' if t<4.6 else 'wide' if t<6. else 'open',lean=.05*sm_(4.6,5.2,t),armR=-.15,eR=-.25)
    c.M('hr',1.35,6.45,flip=True,eyes='happy' if t<2.4 else 'open',mouth='none',look=(4,0) if t<2.5 else (3,-2),armR=(-.3-1.35*a)*(1-sm_(4.4,5.0,t))-.35*sm_(4.4,5.,t),eR=-.3,armL=.2,eL=.5,fR='palm',lean=.06*(t<1.6),walk=False)
@tk(16,0,16,1,'CT',CTL,[(16,0,R_(-.20,1.35,3.15,-.18,1.26,7.2,1420),4),(16,1,R_(-.14,1.35,3.95,-.12,1.30,7.2,1500),3.4)])
def _(c):
    t=c.t; a=sm_(.6,1.5,t); d=sm_(3.4,4.2,t); smoke(c)
    HL(c,-.92,6.85,eyes='open' if t<4.3 else 'closed',look=(6,4),armR=-.2-1.72*a+1.4*d,eR=-.3+.10*a-.4*d,fR='open',armL=.12+.0*d,eL=-.3,tilt=.06*a+.12*d,lean=.10*a+.02*d,brow=.4*a)
def smoke(c): c.F(lambda F,J:[F.rib([J(1.02+u+.05*math.sin(q*1.1+c.T*1.2+i),1.42+q*.10,7.52)[0] for q in np.linspace(0,9,20)],J(1,1,7.5)[1]*.028,(214,222,226),.30,True,ta=.2,tb=.9) for i,u in enumerate((-.05,0,.05))]); [fire(c,x,1.33,7.44,.17,.95) for x in (-1.48,1.48)]
# ================= 五、回到从前，帮他一把 =================
def xiao(c,t,**o): # 小时候的他，还在练
    k=hui(t); c.M('lfy',1.15,5.95,**dict(dict(y=Y(1.15,5.95),size=.76,eyes='open',mouth='flat',faceExtra=mei('nu'),sweat=True,armR=-2.20+1.05*k,eR=-.1-.12*k,armL=.45,eL=-.7,fR='fist',handR=dao_(-6),lean=-.05+.20*k,hy=3*k,tilt=.05*k,hx=2*k),**o))
@tk(17,0,17,1,'XC',XCL,[(17,0,R_(.35,1.25,1.05,.20,.98,6.2,1140),5.2),(17,1,R_(.10,1.18,1.75,.02,.98,6.2,1220),4.6)],fade=.7,every=.24)
def _(c):
    t=c.t; u=sm_(.6,3.2,t); x=-3.0+1.95*u; xiao(c,t)
    c.M('hl3',x,6.75,y=Y(x,6.75),eyes='open' if t<4.4 else 'happy',mouth='flat' if t<4.4 else 'smile',look=(5,3),armR=-.12,eR=-.25,armL=.1)
@tk(18,0,18,1,'XC',XCL,[(18,0,R_(.05,1.12,2.15,.05,.96,6.2,1330),4.4),(18,1,R_(.10,1.10,2.75,.12,.94,6.2,1390),3.8)],every=.24)
def _(c):
    t=c.t; a=sm_(.5,1.1,t); d=sm_(3.2,3.9,t); u=min(1,max(0,(t-1.35)/1.25)); s=sm_(1.7,2.2,t)*(1-sm_(3.9,4.4,t)); g=max(0,1-abs(t-2.75)/.6)
    c.M('hl3',-.78,6.55,y=Y(-.78,6.55),eyes='open' if t<3.3 else 'happy',mouth='flat' if t<3.3 else 'smile',look=(6,3),armR=-.15-1.45*a+1.35*d,eR=-.25+.15*a,fR='jue' if .3<a and d<.6 else 'open',armL=.12,eL=-.2)
    xiao(c,max(0,t-4.0) if t>3.9 else .25+t if t<1.8 else 0) if s<.05 else c.M('lfy',1.15,5.95,y=Y(1.15,5.95),size=.76,eyes='open' if t<2.5 else 'closed' if t<3.2 else 'open',mouth='flat',look=(0,0) if t<3.2 else (0,-6),faceExtra=mei('jing'),sweat=True,armR=-.6,eR=-.3,armL=.25,eL=-.4,fR='fist',handR=dao_(20),tilt=.08*(t>3.2))
    if 0<u<1: e=u*u*(3-2*u); qiu(c,-.10+1.32*e,1.18-.06*e+.30*math.sin(math.pi*e),6.2-.3*e,.05,1.)
    if 1.05<t<1.4: qiu(c,-.10,1.18,6.2,.05*(t-1.05)/.35,1.)
    qiu(c,1.22,1.10,5.85,.09,g)
@tk(19,0,19,1,'FS',FSL,[(19,0,R_(.0,1.55,-.35,.0,2.05,7.,1040),6.8),(19,.38,R_(.0,1.50,.10,.0,1.75,7.,1080),6.4),(19,1,R_(-.05,1.45,1.25,-.05,1.42,6.6,1190),5.3)],fade=.7)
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
@tk(20,0,20,1,'FS',FSL,[(20,0,R_(.42,1.52,1.55,.50,1.42,6.3,1240),4.9),(20,1,R_(.42,1.50,2.35,.48,1.42,6.3,1320),4.2)])
def _(c): # 仙官翻册子，指指远处；他挠头，觉得耳熟
    t=c.t; wu(c,LWU); a=sm_(2.2,2.8,t); d=sm_(4.3,4.9,t); q=sm_(5.0,5.6,t); w=q*math.sin(t*13)*.10
    c.M('xg',1.40,6.2,y=.305,flip=True,eyes='open' if t<2.1 else 'happy',mouth='flat' if t<2. else 'smile',look=(4,5) if t<1.7 else (3,0),armR=-1.0,eR=-1.25,handR=n_(ce,'ce'),armL=.3+1.75*a*(1-d),eL=.9-.7*a*(1-d),fL='jue' if .4<a and d<.5 else 'open',lean=.03,tilt=.05*a)
    c.M('lyu',-.35,6.0,y=.305,eyes='open',mouth='flat',look=(4,0) if t<2.6 else (7,-4) if t<4.6 else (1,-6),faceExtra=n_(jingren2.pingmei if t<4.8 else jingren2.pingmei_t,'pm%d'%(t>=4.8)),armR=-.35-2.15*q+w,eR=-.35-1.55*q-w,fR='open' if q>.1 else 'fist',handR=dao_(24,63,True) if q<=.1 else None,handL=dao_(24,63,True) if q>.1 else None,armL=.25-.1*q,eL=-.3,fL='fist' if q>.1 else 'open',tilt=.0+.16*q,lean=-.02)
@tk(21,0,21,1,'PK',PKN,[(21,0,R_(-.9,1.50,1.35,-.55,1.62,6.6,1220),5.2),(21,.55,R_(-.8,1.48,1.75,-.45,1.55,6.6,1260),4.8),(21,1,R_(-.6,1.60,.55,-.35,1.95,7.5,1140),6)],fade=.6)
def _(c): # 韩立在远处看着，笑了一下，转身走了
    t=c.t; u=sm_(3.9,7.4,t); c.M('hl3',-.35-2.6*u,6.4+.8*u,flip=t>3.6,eyes='open' if t<1.7 else 'happy' if t<3.5 else 'open',mouth='flat' if t<1.6 else 'smile',look=(6,0) if t<3.5 else (3,0),armR=-.15,eR=-.3,armL=.12,eL=-.2,tilt=.03)
if __name__=='__main__': run(sys.modules[__name__])
