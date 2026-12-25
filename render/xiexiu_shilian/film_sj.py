# -*- coding: utf-8 -*-
"""《厉飞雨的一生》15 秒试片，没声音，人物不开口。
0 溪边：厉飞雨疼得直不起腰，倒下，韩立路过停住  1 韩立蹲下，三根银针  2 傍晚，他醒了，刀架到韩立脖子上"""
import sys
from leng import *
import kit
from chuanyue import *
kit.SH[:]=[]
import jingren
from xijing import *
from jingren import mei
Y=lambda x,z:float(dg(x,z))
sm_=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1.,max(0.,(t-a)/(b-a))))
def zhen_(n): # 头上扎着 n 根银针
    def f(P,O,ink,G,E):
        (mei('tong') if n<3 else mei('ping'))(P,O,ink,G,E)
        for x,y,a in ((-17,-26,-22),(6,-33,2),(27,-25,22))[:n]: G(f'translate({x} {y}) rotate({a})'); P('M0 1V-27',None,'#66747f',2.6); P('M-.5 1V-27',None,'#f6fbfd',1.4); P('M0 -20V-29',None,'#d8a63c',3.4); P('M-.7 -20V-29',None,'#ffe9a8',1.2); O(0,-30.4,2.4,2.4,'#e6b84c'); E()
    return people._n(f,f'zh{n}')
def nazhen(P,O,ink,G,E): G('translate(1 48) rotate(20)'); P('M0 -4V24',None,'#66747f',2.6); P('M-.5 -4V24',None,'#f6fbfd',1.4); P('M0 -9V0',None,'#d8a63c',3.4); O(0,-10,2.4,2.4,'#e6b84c'); E()
def dao_(ang,L=92): # 雁翎刀：血槽、刀尖上翘、缠绳刀柄、红穗子
    def f(P,O,ink,G,E):
        G(f'translate(1 43) rotate({ang})'); P('M-3.6 -20h7.6v24h-7.6Z','#241a20'); [P(f'M-3.6 {-17+i*5}l7.6 3.4',None,'#b8322a',1.9) for i in range(4)]; O(.2,-22,4.8,3.8,'#e2b04a'); O(-.6,-23,2.2,1.4,'#fff0b8'); P('M-1 -25C-6 -31 -3 -36 -7 -42M1 -25C-1 -32 3 -36 0 -43',None,'#c5362c',2.); P('M-9.4 1h19v4.6h-19Z','#9a6e24'); P('M-9.4 .6h19v2.4h-19Z','#f0c860')
        P(f'M-5 5.6H6C8.6 {L*.42:.0f} 9.6 {L*.70:.0f} 7 {L*.84:.0f}C4 {L*.94:.0f} -1 {L*.99:.0f} -7 {L}C-6 {L*.86:.0f} -5.6 {L*.5:.0f} -5 5.6Z','#c9d6de'); P(f'M-5 5.6H-.4C.4 {L*.45:.0f} .6 {L*.75:.0f} -7 {L}C-6 {L*.86:.0f} -5.6 {L*.5:.0f} -5 5.6Z','#7f95a4'); P(f'M1.4 9C3 {L*.4:.0f} 3 {L*.6:.0f} 1.6 {L*.76:.0f}',None,'#8ea3b0',1.3,.9); P(f'M5.4 8C7.8 {L*.42:.0f} 8.6 {L*.68:.0f} 6 {L*.83:.0f}C3 {L*.92:.0f} -2 {L*.97:.0f} -6 {L*.99:.0f}',None,'#ffffff',1.5,.95); E()
    return people._n(f,f'dao{ang}_{L}')
# ---- 0 倒下 ----
@tk(0,0,0,1,'XC',XCL,[(0,0,R_(.15,1.30,.55,.10,1.05,6.2,1080),5.6),(0,.55,R_(.25,1.25,.85,.25,.98,6.2,1130),5.4),(0,1,R_(.45,1.15,1.25,.45,.85,6.2,1210),5)])
def _(c):
    t=c.t
    # 韩立从左边走进来，看见他，站住
    u=sm_(.2,3.0,t); x=-3.3+2.55*u; see=t>1.9
    c.M('hl2',x,6.25,y=Y(x,6.25),eyes='wide' if t>3.2 else 'open',mouth='flat',look=(5,3) if see else (2,0),armR=-.15 if t<3.2 else -.75,eR=-.25 if t<3.2 else -.9,armL=.12 if t<3.2 else .45,lean=.0 if t<3.2 else .12,tilt=0 if not see else .04)
    # 厉飞雨：捂肚子弯腰，晃两下，倒在草上
    f=sm_(2.75,3.35,t); b=.03*math.sin(t*9)*(t<2.75); k=min(1.,max(0,(t-3.35)/.5)); bo=.05*math.sin(math.pi*k)*(k<1)
    c.M('lfy' if f<.62 else 'lfyt',1.72+.16*f,6.0,y=Y(1.3,6.0)+.13*f+bo,rot=1.23*f,snap=f>0,contact=0 if f>.3 else 1,flip=False,blink=9 if f>0 else 0,eyes='strain',mouth='flat',faceExtra=mei('tong'),sweat=t>.8,lean=(.30+b)*(1-f)+.06*f,tilt=.14+b,hy=6+2*math.sin(t*9)*(t<2.75),armR=.30,eR=-1.55,armL=-.62,eL=-1.05)
# ---- 1 扎针 ----
@tk(1,0,1,1,'XC',XCL,[(1,0,R_(.62,1.02,1.75,.58,.66,6.2,1430),5),(1,1,R_(.66,.98,2.15,.62,.64,6.2,1500),4.6)],fade=.0)
def _(c):
    t=c.t; Z=(1.05,1.75,2.45); n=sum(t>=z for z in Z); ok=t>3.1
    c.M('lfyt',1.88,6.0,y=Y(1.3,6.)+.13,rot=1.23,snap=1,contact=0,blink=9,eyes='strain' if not ok else 'closed' if t<3.9 else 'open',look=(0,-5),mouth='flat',faceExtra=zhen_(n),sweat=t<3.1,armR=-.25 if not ok else -.1,eR=-1.5 if not ok else -.5,armL=-.35,eL=-1.4 if not ok else -.7,hy=7)
    p=0.
    for z in Z: p=max(p,sm_(z-.34,z-.02,t)*(1-sm_(z+.10,z+.34,t))) # 伸手扎一下，收回来
    j=min(n,2)
    c.M('hl2',-.42,5.85,y=Y(-.4,5.85)-.03,chair=True,blink=9 if p>.2 else 0,eyes='open' if not ok else 'happy' if t>4.2 else 'open',look=(6,4),mouth='flat' if t<4.2 else 'smile',lean=.10+.10*p,tilt=.10,armR=-1.05-.72*p,eR=-.75+.62*p,handR=people._n(nazhen,'nazhen') if (n<3 and p<.97) else None,fR='open',armL=.30,eL=-.9)
# ---- 2 刀架脖子 ----
@tk(2,0,2,1,'XD',XDL,[(2,0,R_(.05,1.10,.95,.05,1.08,6.1,1200),5.4),(2,.45,R_(.05,1.08,1.25,.05,1.10,6.1,1250),5),(2,1,R_(-.02,1.10,2.05,-.02,1.17,6.1,1340),4.4)],fade=.5)
def _(c):
    t=c.t; s=sm_(1.05,1.30,t); a=t>1.25
    # 韩立背对着他收拾东西，听见动静转过来，刀已经到了
    c.M('hl2',-.62,6.15,y=Y(-.6,6.15),flip=t<.95,eyes='open' if t<1.2 else 'wide' if t<3.4 else 'open',look=(0,2) if t<.95 else (4,0) if t<1.9 else (6,7) if t<3.2 else (6,-2),mouth='flat',brow=.0 if t<1.2 else .35,lean=.0 if t<1.2 else -.09,tilt=0 if t<1.2 else -.05,armR=-.2 if t<1.2 else -.55,eR=-.8 if t<1.2 else -1.35,armL=.2 if t<1.2 else .62,eL=-.4 if t<1.2 else 1.25,fR='palm' if t>1.2 else 'open')
    c.M('lfy',.95-.24*s,5.80,y=Y(.9,5.8),flip=True,eyes='half',mouth='frown',faceExtra=mei('nu'),lean=.02+.08*s,armR=-.35-1.42*s,eR=-.55+.50*s,handR=dao_(4 if s>.3 else 30,63),fR='fist',armL=.35,eL=-.5)
if __name__=='__main__': run(sys.modules[__name__])
