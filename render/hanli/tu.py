# -*- coding: utf-8 -*-
"""第 1 集分镜样图，一秒一张，不加字。python3 tu.py one 图.png 序号.5"""
from qixuan import *
N=14; SEC=float(N); shijian([i+1. for i in range(N)],[])
def kk(i,S_,L,cam,foc,**k): return tk(i,0,i,1,S_,L,[(0+i,0,cam,foc)],**k)
hg=hong_()
@kk(0,'JA',MORN,R_(.25,1.25,2.75,.30,.92,5.6,1400),2.8) # 娘挂皮袋，小妹系红绳
def _(c):
    che(c,4.6,7.2,math.pi/2)
    c.M('hlq',.42,5.45,size=KID,flip=True,blink=1.,eyes='open',mouth='smile',armR=-1.25,eR=-.05,armL=-.2,eL=-.4,handR=hg,look=(3,3))
    c.M('hmei',-.42,5.25,size=MEI,blink=1.,eyes='open',mouth='smile',armR=-1.75,eR=-.1,armL=-1.6,eL=-.15,look=(3,-2))
    c.M('hniang',1.22,5.75,flip=True,blink=1.,eyes='open',mouth='frown',brow=.6,armR=-1.12,eR=-.15,armL=-.95,eL=-.3,lean=.18,look=(3,6))
    c.M('hdie',-1.15,6.45,blink=1.,eyes='open',mouth='flat',brow=.4,armR=-.3,armL=-.8,eL=-1.1,handL=yangan,look=(4,3)); c.M('sanshu',2.45,6.9,flip=True,eyes='happy',mouth='smile',armR=-1.5,eR=-.9,fR='palm')
@kk(1,'LG',DAY,R_(1.5,19.9,7.6,.25,22.1,12.,1000),4.2) # 日头当空，别人到顶了，他还挂在半道
def _(c):
    x=.05; z=LGZ(x,21.)-.18; pa=dict(contact=0,ying=0); c.M('hlq',x-.36,z,y=20.6,size=KID,eyes='strain',mouth='teeth',sweat=1,armR=-2.05,eR=-.45,armL=-1.75,eL=-.35,handR=hg,lean=.06,stL=.6,**pa)
    for n,x,e,m in (('tong0',-1.75,'happy','grin'),('tong2',1.5,'happy','grin'),('tong3',.35,'happy','smile')): c.M(n,x,LGZ(x,24)+.75,y=YH+.05,size=.78,flip=x>0,eyes=e,mouth=m,armR=-1.9 if x<0 else -2.4,eR=-.3)
    c.M('ztie',2.10,LGZ(1.7,20)-.2,y=20.0,size=.80,flip=True,eyes='strain',mouth='teeth',sweat=1,armR=-2.0,eR=-.45,armL=-1.7,eL=-.35,lean=.06,**pa); c.M('qx0',-2.12,LGZ(-1.7,20)-.2,y=19.7,blink=1.,eyes='open',mouth='flat',brow=.4,armR=-1.95,eR=-.4,armL=-1.6,eL=-.4,look=(4,-6),**pa)
    c.F(lambda F,J:(F.glow(1640,110,330,(150,225,255),.8),F.dot(1640,110,58,(215,250,255),1,False)))
@kk(2,'LG',DAY,R_(-.2,1.45,1.4,.15,1.12,6.2,1330),4.4) # 墨大夫一指，点了他和张铁
def _(c):
    c.M('mo2',-1.25,6.0,size=TALL,eyes='half',mouth='flat',armR=-1.45,eR=-.05,armL=-1.9,eL=-1.75,lean=.10,look=(4,4)); c.M('hlq',.72,5.7,size=KID,flip=True,eyes='wide',mouth='o',armR=-.9,eR=-1.0,handR=hg,look=(0,-3)); c.M('ztie',1.42,5.95,size=.80,flip=True,eyes='wide',mouth='smile',armR=-.3,look=(0,-3))
    for i,(n,x,z) in enumerate((('tong0',2.35,8.4),('tong1',-.3,9.3),('tong4',.5,9.5))): c.M(n,x,z,size=.78,rear=False,flip=False,walk=False,eyes='happy',mouth='smile',armR=-.4)
    c.M('qx1',1.75,8.0,eyes='open',mouth='smile',armR=-1.3,eR=-.2); c.M('qx0',-2.7,7.6,eyes='open',mouth='flat',lean=.25,armR=-1.0,eR=-1.2,armL=-1.0,eL=-1.2)
@kk(3,'SG',DAY,R_(.2,1.35,2.2,.18,.98,6.4,1330),3.9) # 同一套口诀，一个冒气，一个憋红脸
def _(c):
    c.M('hlq',-.75,6.0,size=KID,sit=True,eyes='closed',mouth='flat',armR=-.7,eR=-.9,armL=-.7,eL=-.9,handR=hg); c.M('ztie',1.05,6.0,size=.80,sit=True,eyes='strain',mouth='teeth',red=.8,sweat=1,armR=-.8,eR=-1.0,armL=-.8,eL=-1.0); c.M('mo2',.18,8.1,size=TALL,eyes='wide',mouth='smile',armR=-1.0,eR=-1.3,armL=-1.0,eL=-1.3,lean=.10,flip=True,look=(3,8))
    def f(F,J): # 热气从身上往上冒
        k=J(0,1,6)[1]; F.glow(*J(-.75,.62,6.)[0],k*.8,(255,235,170),.42)
        for i,x in enumerate(np.linspace(-.66,.30,8)): y0=.55+.35*math.cos(x*2.2)+.12*(i%2); F.rib([J(-.75+x*(1+.25*u)+.07*math.sin(u*6+i),y0+u*(.62+.14*(i%3)),6.)[0] for u in np.linspace(0,1,16)],k*.034,(255,240,190),.72,ta=.4,tb=.6)
    c.F(f)
@kk(4,'SL',DAY,R_(-.35,.62,3.3,.10,.50,5.8,1330),2.5) # 踢落叶踢伤脚，土里露出小瓶
def _(c):
    c.M('hlq',-.42,5.9,size=KID,eyes='strain',mouth='teeth',sweat=1,armR=-.9,eR=-.5,armL=-1.0,eL=-.4,handR=hg,lean=.20,tilt=.10,stR=.4)
    c.P('niping',.50,5.5,1.35,y=-.02,rot=.50,key=-.12)
    def f(F,J):
        p,k=J(.36,.20,5.45)
        for i in range(9): a=2.0+i*.30; F.rib([(p[0]+k*r*math.cos(a),p[1]-k*r*math.sin(a)) for r in np.linspace(.15,.34+.07*(i%2),6)],k*.022,(90,215,255),1,False)
    c.F(f); q=np.random.RandomState(3)
    for i in range(24):
        t,a,b=c.S['leaf']; x=q.uniform(.1,1.75); c.w.bill(t,x,5.3+q.uniform(-.4,.8),a*1.35,b*1.35,c.cam,y=.45+abs(q.normal(0,.35))+.25*(x-.3),rot=q.uniform(0,6),piv=(0,b*.7),fl=0,out=c.out)
@kk(5,'SG',dict(NIGHT,amb=(.80,.68,.58),lamps=[(1.35,1.0,6.0,.45,.55,.45,3.)]),R_(.75,1.05,3.2,.95,.78,6.4,1330),3.1) # 夜里，瓶子自己在吸光
def _(c):
    c.M('hlq',.42,6.3,size=KID,blink=1.,eyes='wide',mouth='o',armR=-1.0,eR=-.6,armL=-1.2,eL=-1.2,handR=hg,lean=.12,look=(3,4)); m=t_wood('qx_deng',.6,.3,'#a07a50'); c.w.quad([(1.05,.46,6.15),(1.75,.46,6.15),(1.75,.46,5.75),(1.05,.46,5.75)],m,out=c.out,fl=2); c.w.quad([(1.05,.46,5.75),(1.75,.46,5.75),(1.75,.38,5.75),(1.05,.38,5.75)],m,out=c.out,fl=2,L=(.7,.1)); [c.w.quad([(x,.38,5.77),(x+.09,.38,5.77),(x+.09,0,5.77),(x,0,5.77)],m,out=c.out,fl=2,L=(.62,.1)) for x in (1.09,1.62)]
    c.P('lvping',1.4,5.93,1.5,y=.46,fl=36,key=-.2)
    def f(F,J):
        p,k=J(1.4,.66,5.9); q=np.random.RandomState(5); F.glow(*p,k*.75,(190,255,210),.32)
        for i in range(40):
            a=q.uniform(-.8,2.0); R0=q.uniform(.6,2.1); e=.24+.5*q.rand(); C=[J(1.4+R0*r_*math.cos(a+(1-r_)*1.2),.66+R0*r_*.8*math.sin(a+(1-r_)*1.2),5.9)[0] for r_ in np.linspace(e+.32,e,9)]; F.rib(C,k*.018,(215,255,230),.75,ta=.8,tb=.05); F.dot(*C[-1],k*.017,(240,255,245),1)
    c.F(f)
@kk(6,'WU',WUL,R_(-.35,1.25,1.1,.20,.85,4.6,1050),3.0) # 张铁的床空了，只剩一封信
def _(c):
    c.M('hlq',-.50,3.9,size=.82,blink=1.,eyes='wide',mouth='frown',brow=.7,armR=-1.0,eR=-.55,armL=-.85,eL=-.75,handR=hong_(xinz),look=(2,5))
@kk(7,'SG',MORN,R_(-1.5,1.35,.6,-2.65,1.12,5.8,1230),4.3) # 一夜之间，草长得比人高
def _(c):
    for x in (-4.3,-1.95): c.P('miao',x,4.72,1.6,y=.18)
    c.P('dacao',-3.25,5.0,1.08,y=.16,key=-.1); c.M('hlq',-1.72,4.25,flip=True,size=.84,blink=1.,eyes='wide',mouth='o',armR=-1.25,eR=-.35,armL=-.9,eL=-.6,handR=hong_(pinglv),look=(2,-5))
    c.F(lambda F,J:[(F.glow(*J(-3.25+a,b,4.9)[0],16,(200,255,215),.8),F.dot(*J(-3.25+a,b,4.9)[0],3.4,(235,255,240),1)) for a,b in ((-.7,1.2),(.62,1.55),(-.35,2.1),(.35,.7),(.75,2.0),(-.6,.6))])
@kk(8,'SL',DAY,R_(.35,1.05,2.2,.15,.72,6.,1300),4.) # 路边救了厉飞雨
def _(c):
    c.M('lfy',.72,6.1,size=.96,sit=True,flip=True,eyes='strain',mouth='teeth',sweat=1,armR=-1.2,eR=-1.3,armL=-.4,lean=.16,tilt=.10); c.M('hlq',-.62,5.95,size=.90,blink=1.,eyes='open',mouth='flat',brow=.3,armR=-1.35,eR=-.05,armL=-.4,eL=-.5,handR=hong_(yao1),lean=.18,look=(4,4)); c.P('dao',1.6,5.75,1.,y=.05,rot=.1) if 'dao' in c.S else None
@kk(9,'MW',MWL,R_(.65,1.25,.9,-.05,1.12,4.3,1150),3.4) # 墨大夫翻脸，逼他吞药；身后多了个巨汉
def _(c):
    c.M('tienu',1.95,5.5,size=JU,flip=True,mouth='none',armR=-.1,armL=.1); c.M('mo2',-1.05,4.1,size=TALL,blink=1.,eyes='angry',mouth='teeth',armR=-1.5,eR=-.05,armL=-.6,eL=-.9,handR=wanzi,lean=.20,look=(3,3)); c.M('hlq',.62,4.05,size=.90,flip=True,blink=1.,eyes='wide',mouth='frown',brow=.8,sweat=1,armR=-.7,eR=-1.0,armL=-.4,eL=-.8,handR=hg,lean=-.14,look=(1,-3))
@kk(10,'LN',dict(NIGHT,amb=(.86,.78,.72)),R_(.4,1.25,2.2,.5,1.0,6.2,1330),4.0) # 夜里偷偷练剑
def _(c):
    c.M('hlz',-.15,6.1,size=.93,eyes='angry',mouth='flat',armR=-1.55,eR=-.05,armL=.9,eL=-.6,handR=hong_(duanjian),lean=.18,stR=1.); c.M('lfy',1.95,7.0,flip=True,eyes='open',mouth='smile',armR=-1.0,eR=-1.4,armL=-1.0,eL=-1.4)
    c.F(lambda F,J:trail(F,[J(-.10+1.10*math.cos(a),.92+1.05*math.sin(a),6.0)[0] for a in np.linspace(2.5,.48,18)],J(0,1,6)[1],(255,240,205),.8,.22))
@kk(11,'SW',SWL,R_(.35,1.2,.9,.22,.98,4.8,1150),3.7) # 夺舍：墨大夫的元神扑进来，反被他压住
def _(c):
    c.M('hlz',1.05,4.6,size=.93,sit=True,flip=True,blink=1.,eyes='angry',mouth='teeth',sweat=1,armR=-.9,eR=-.9,armL=-.9,eL=-.9,handR=hg,lean=-.04); c.M('mo2',-1.75,4.75,size=TALL,sit=True,eyes='closed',mouth='o',armR=-.2,armL=-.1,tilt=-.30,lean=-.08); c.P('mohun',-.22,4.45,1.2,y=.62,fl=36,key=-.15); c.P('yuhun',2.35,5.3,1.,y=1.45,fl=36,key=-.1)
    def f(F,J):
        A=J(-1.5,1.15,4.7)[0]; B=J(-.36,1.10,4.45)[0]; C=J(.62,.92,4.5)[0]; k=J(0,1,4.5)[1]
        for d in (-22,0,22): F.rib([(A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u-40*math.sin(u*3.14)+d*u) for u in np.linspace(0,1,14)],k*.05,(90,200,255),.7,ta=.6,tb=.1)
        F.glow(*J(.98,.86,4.5)[0],k*.6,(120,215,255),.45); [F.rib([(B[0]+k*.42+(C[0]-B[0]-k*.42)*u,B[1]+d*(1-u)) for u in np.linspace(0,1,10)],k*.03,(170,235,255),.9,ta=.1,tb=.6) for d in (-60,-25,10,45)]
    c.F(f)
@kk(12,'SW',SWL,R_(.35,1.25,1.3,-.1,.95,4.8,1150),3.6) # 赢了：墨大夫倒在地上，头发散开
def _(c):
    c.M('mo2',-.95,4.6,size=TALL,rot=1.5,y=.27,eyes='closed',mouth='flat'); c.M('hlz',1.05,4.5,size=.93,flip=True,blink=1.,eyes='wide',mouth='flat',brow=.6,sweat=1,armR=-.2,armL=-.3,eL=-.3,handR=hg,lean=.10,look=(2,7))
@kk(13,'SM',MORN,R_(-.2,1.30,2.6,-.02,1.22,7.,1330),4.) # 扯下斗篷，是张铁
def _(c):
    c.M('ztie2',.85,6.9,size=JU,flip=True,eyes='half',mouth='flat',blush=0,armR=0,armL=0); c.M('hlz',-1.0,6.3,size=.93,blink=2.4,eyes='wide',mouth='o',brow=.8,armR=-1.2,eR=-.2,armL=-.5,eL=-.5,handR=hong_(doupn),lean=-.08,look=(2,-7))
if __name__=='__main__': chu(sys.argv,SEC)
