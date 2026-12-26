# -*- coding: utf-8 -*-
"""韩立打金光上人：战场和分镜样图。python3 zhan.py one 图.png 序号.5"""
from luori import *
from hud import *
N=9; SEC=float(N); shijian([i+1. for i in range(N)],[])
def kk(i,cam,foc,**k): return tk(i,0,i,1,'LR',LUO,[(i,0,cam,foc)],**dict(dict(dof=.35),**k))
hg=hong_()
BATTLE=R_(-2.65,1.90,.55,.55,1.00,7.2,1290) # 对战机位：我方背影左前，对手正脸右后
PX,PZ1,EX,EZ=-1.80,4.45,.72,5.95
def zhao(c,x,z,k=1.,op=1.,key=-.12): op>.02 and c.P('zhao',x,z-.45,k,y=-.05,fl=36,key=key,op=op,L=(1.10,0)); op>.02 and c.F(lambda F,J:F.glow(*J(x,.72,z)[0],J(x,1,z)[1]*1.25*k,(70,190,255),.10*op))
def jian_(c,x,y,z,rot=0.,k=1.): c.P('feijian',x,z,k,y=y,fl=36,key=-.15,rot=rot)
FA=('法力',1.,'#a8e4ff','#2f7fb8'); ZH=lambda v:('金光罩',v,'#fff0a0','#e8a020')
TEAM=lambda n:[('shu1',n>0),('shu2',n>1),('shu3',n>2),('hlz',False)]
ME=lambda V,**k:pai(V,**dict(dict(who='hlz',name='韩立',tag='炼气期',hp=1.,x=34,y=876,b2=FA),**k))
FOE=lambda V,**k:pai(V,**dict(dict(who='jin',name='金光上人',tag='炼气期',hp=1.,x=1268,y=26,foe=True,b2=ZH(1.)),**k))
def jin(c,x=EX,z=EZ,**o): c.M('jin',x,z,**dict(dict(size=JIN_,flip=True,blink=1.,eyes='open',mouth='flat',handR=huizi,handL=huizi),**o))
def bei(c,who,x=PX,z=PZ1,**o): c.M(who,x,z,**dict(dict(rear=True,front=None,faceExtra=hongsheng if who=='hlz' else None,armR=-.35,armL=.35,eR=-.3,eL=.3),**o)) # 背影
@kk(0,R_(0,3.7,-5.4,0,2.9,12,1020),14)
def _(c): kan(c); jin(c,1.7,8.); c.M('shu1',-1.7,6.4,armR=-.5,eR=-1.2)
@kk(1,BATTLE,6.) # 站位：第一位师叔上场
def _(c):
    kan(c,dict(brow=.4),dict(mouth='grin',brow=0)); bei(c,'shu1',armR=-.75,eR=-1.1,armL=.75,eL=1.1,size=1.06); jin(c,mouth='none',faceExtra=jinya,eyes='half',armR=-.35,eR=1.5,armL=.35,eL=-1.5,lean=-.08); zhao(c,EX,EZ)
    c.post(lambda V:(pai(V,'shu1','大胡子师叔','武林高手',1.,34,876),dui(V,TEAM(0),52,780),FOE(V)))
@kk(2,R_(-.2,1.20,2.7,.35,.92,7.,1290),4.3) # 拳头砸在金光罩上：没用
def _(c):
    kan(c); jin(c,1.05,7.,mouth='none',faceExtra=jinya,eyes='happy',lean=-.12,armR=-.5,eR=-1.6,armL=-.5,eL=-1.6); zhao(c,1.05,7.,1.06)
    c.M('shu1',-.72,6.65,size=1.06,lean=.24,armR=-1.62,eR=-.02,armL=.8,eL=-1.3,eyes='strain',mouth='teeth',sweat=1,stR=.8,stL=-.7)
    def f(F,J): burst(F,J,.36,1.06,6.3,.10,-1,1.05,4,GOLD); [F.rib([J(1.05+r_*.82*math.cos(a),.78+r_*.78*math.sin(a),6.4)[0] for a in np.linspace(2.2,3.7,20)],10,(150,230,255),.8,ta=.4,tb=.4) for r_ in (1.06,1.18,1.32)]
    c.F(f); c.post(lambda V:(FOE(V),pai(V,'shu1','大胡子师叔','武林高手',.55,34,876),zhang(V,'打不动',300,250,-10,128,'#e8a020')))
@kk(3,R_(-2.1,1.35,2.1,.35,1.05,7.4,1230),3.6) # 灰芒飞剑
def _(c):
    kan(c,dict(eyes='wide',mouth='o'),dict(mouth='grin')); jin(c,1.75,8.3,armR=-1.75,eR=-.05,fR='jue',lean=.10,eyes='angry',mouth='grin'); zhao(c,1.75,8.3)
    c.M('shu1',-2.1,8.6,size=1.06,rot=-1.45,y=.05,eyes='closed',mouth='frown',armR=-.6,armL=.5,contact=0)
    c.M('shu2',-1.15,5.6,lean=-.42,armR=-2.2,armL=1.9,eR=-.2,eL=.3,eyes='wide',mouth='o',sweat=1,stR=.9,stL=-.5,tilt=-.14,y=.10)
    def f(F,J):
        P_=lambda u:(1-u)**2*np.array([1.75,1.1,8.2])+2*u*(1-u)*np.array([2.3,2.5,6.2])+u*u*np.array([-.30,1.02,5.0]); C=[J(*P_(u))[0] for u in np.linspace(0,1,60)]
        for w,c_,a in ((92,(150,158,156),.42),(54,(196,204,202),.70),(20,(246,250,248),.95)): F.rib(C,w,c_,a,False,ta=.95,tb=.03)
        for i in range(5): F.rib([p+np.array([18*math.sin(j*.35+i*1.3),20*math.cos(j*.3+i)]) for j,p in enumerate(C)],7,(236,242,240),.6,False,ta=.8,tb=.1)
    c.F(f); jian_(c,-.92,1.02,4.9,rot=-2.86,k=1.25); c.post(lambda V:(FOE(V),pai(V,'shu2','儒衫师叔','武林高手',.12,34,876),dui(V,TEAM(1),52,780),zhaoming(V,'飞剑',46,60,bg='#4a5356')))
@kk(4,R_(-1.1,1.15,1.7,-.25,1.02,7.,1230),3.4) # 灰衣师叔剑断倒地，韩立伸手
def _(c):
    kan(c,dict(eyes='wide',mouth='o')); jin(c,2.05,8.4,armR=-2.3,eR=-.1,eyes='angry',mouth='grin'); zhao(c,2.05,8.4)
    c.M('shu3',.45,6.2,chair=False,rot=-.55,lean=-.12,y=-.16,eyes='strain',mouth='teeth',sweat=1,armR=1.0,eR=.2,armL=-1.7,eL=-.2,handL=blade(.42,-100)); c.P('sui',.95,5.7,.30)
    c.M('hlz',-1.55,5.0,size=.93,handR=hg,armR=-1.78,eR=-.06,fR='palm',armL=.2,eyes='open',mouth='flat',brow=-.35,look=(4,-4),lean=.05)
    jian_(c,.62,1.92,5.9,rot=-2.5,k=1.05)
    def f(F,J):
        C=[J(.95+1.3*u,2.15+.42*math.sin(u*3.1),6.+2.2*u)[0] for u in np.linspace(1,0,40)]; [F.rib(C,w,c_,a,False,ta=.95,tb=.03) for w,c_,a in ((60,(160,168,166),.45),(16,(244,248,246),.9))]
    c.F(f); c.post(lambda V:(FOE(V),pai(V,'shu3','灰衣师叔','武林高手',.10,34,876),dui(V,TEAM(2),52,780)))
ZJ=[('火','火弹术','打不穿金罩',False),('物','驱物术','能抢飞剑',True),('风','御风诀','身法变快',True),('眼','天眼术','看他修为',True)]
@kk(5,BATTLE,6.) # 选招
def _(c):
    kan(c,dict(mouth='o')); bei(c,'hlz',size=.93,armR=-.5,armL=.45); jin(c,eyes='angry',mouth='frown',armR=-2.1,eR=-.1,brow=-1); zhao(c,EX,EZ); jian_(c,.05,1.62,5.7,rot=-2.75,k=.95)
    c.F(lambda F,J:F.rib([J(.42+.55*u,1.85+.3*math.sin(u*3.1),5.8+.5*u)[0] for u in np.linspace(1,0,30)],34,(200,208,206),.7,False,ta=.95,tb=.05)); c.post(lambda V:(FOE(V),ME(V),jian4(V,ZJ,1,1262,590)))
@kk(6,R_(-.35,1.30,1.9,.12,1.12,7.,1230),4.6) # 驱物术：抢剑
def _(c):
    kan(c,dict(eyes='wide',mouth='o'),dict(eyes='wide',mouth='o',brow=0)); c.M('hlz',-1.55,6.0,size=.93,handR=hg,armR=-1.75,eR=-.05,armL=-1.2,eL=-.9,eyes='angry',mouth='flat',lean=-.12,stR=.7,stL=-.6)
    jin(c,1.75,7.0,eyes='strain',mouth='teeth',sweat=1,red=.35,armR=-1.8,eR=-.05,armL=-1.7,eL=-.1,lean=-.22,stR=.7); zhao(c,1.75,7.0,1.,.72); jian_(c,-.15,1.55,6.3,rot=math.pi+.08*0,k=1.15)
    def f(F,J):
        q=np.random.RandomState(3)
        for i in range(9): h=q.uniform(-.30,.30); F.rib([J(-1.02+.62*u,1.03+.52*u+h*math.sin(u*3.14)+.05*math.sin(u*11+i),6.2)[0] for u in np.linspace(0,1,24)],q.uniform(7,17),(178,232,120),.85,False,ta=.25,tb=.25); F.rib([J(-1.02+.62*u,1.03+.52*u+h*math.sin(u*3.14)+.05*math.sin(u*11+i),6.2)[0] for u in np.linspace(0,1,24)],q.uniform(12,26),(170,220,80),.45,ta=.25,tb=.25)
        for i in range(4): h=q.uniform(-.2,.2); F.rib([J(1.35-.92*u,.66+.92*u+h*math.sin(u*3.14),6.3)[0] for u in np.linspace(0,.8+.05*i,24)],q.uniform(5,10),(120,215,250),.7,False,ta=.25,tb=.5)
        F.glow(*J(-.15,1.68,6.2)[0],230,(190,230,120),.65); F.glow(*J(-1.02,1.03,6.)[0],120,(190,230,120),.7); ring(F,J,-1.55,6.,.35,1.5)
    c.F(f); c.post(lambda V:(FOE(V,b2=ZH(.72)),ME(V,b2=('法力',.86,'#a8e4ff','#2f7fb8')),zhaoming(V,'驱物术',46,60,bg='#1f6a5a')))
@kk(7,R_(-.25,1.10,3.0,.22,.86,7.,1290),3.6) # 装老实，把剑符还给他：罩子自己收了
def _(c):
    kan(c,dict(brow=.6)); c.M('hlz',-.62,6.5,size=.93,armR=-1.42,eR=-.08,armL=-1.30,eL=-.12,handR=hong_(fuz),eyes='happy',mouth='smile',brow=.7,lean=.24,tilt=.10)
    jin(c,.92,6.6,mouth='none',faceExtra=jinya,eyes='wide',armR=-1.75,eR=-.05,armL=-1.65,eL=-.1,lean=.16,look=(4,-3)); c.w.bill(c.S['zhao'][0],.92,6.15,1.62,1.52,c.cam,y=.0,fl=36,op=.26,key=-.1,out=c.out)
    q=np.random.RandomState(5)
    for i in range(46): a=q.uniform(.1,3.04); r_=q.uniform(.80,1.25); c.P('jinp',.92+r_*.95*math.cos(a),6.1+q.uniform(-.3,.2),q.uniform(.4,1.1),y=.1+r_*1.22*math.sin(a)*q.uniform(.5,1.15),L=(1.45,0),fl=36,key=-.2,rot=q.uniform(0,6.28))
    c.post(lambda V:(FOE(V,b2=ZH(0.)),ME(V,b2=('法力',.86,'#a8e4ff','#2f7fb8')),zhang(V,'罩子没了',330,210,-8,112,'#ffd25a')))
@kk(8,R_(-.55,1.02,3.35,.18,.86,7.,1290),3.3) # 他一回头，火弹到胸口
def _(c):
    kan(c,dict(eyes='wide',mouth='o'),dict(eyes='wide',mouth='o',brow=0)); X=-.62
    for i,o_ in ((3,.16),(2,.28),(1,.45)): c.M('hlz',X-.42*i,6.45+.02*i,size=.93,lean=.42,armR=-1.6,eR=-.02,armL=1.2,eL=-.6,eyes='angry',mouth='flat',stR=1.2,stL=-1.2,op=o_) if 0 else None
    c.M('hlz',X,6.4,size=.93,lean=.44,armR=-1.75,eR=-.02,armL=1.35,eL=-.7,eyes='angry',mouth='teeth',stR=1.3,stL=-1.3)
    jin(c,.98,6.7,flip=False,eyes='wide',mouth='o',sweat=1,armR=-2.3,eR=-.2,armL=2.0,eL=.2,lean=.20,look=(5,0),stL=.7); c.P('huodan',.56,5.8,1.0,y=.22,L=(1.3,0),fl=36,key=-.25)
    def f(F,J):
        q=np.random.RandomState(4)
        for i in range(26): y=q.uniform(.15,1.55); x=q.uniform(-.75,-.35); l=q.uniform(.8,2.3); F.rib([J(x-l*u,y+.04*math.sin(u*5+i),6.6)[0] for u in np.linspace(1,0,14)],q.uniform(4,15),(240,240,205),.62,False,ta=.8,tb=.1)
        o=J(.78,.45,5.9)[0]; F.glow(*o,360,(40,110,255),.55); burst(F,J,.88,.45,5.9,.36,1,1.15,7,GOLD)
        for i in range(34): a=q.uniform(-1.5,1.5); r_=q.uniform(90,400); F.dot(o[0]+r_*math.cos(a),o[1]-r_*math.sin(a)*.8,q.uniform(4,11),(70,170,255),.9,False)
    c.F(f); jolt; c.post(lambda V:(FOE(V,hp=.03,b2=ZH(0.)),ME(V,b2=('法力',.62,'#a8e4ff','#2f7fb8')),zhaoming(V,'火弹术',46,60,bg='#b0341c')))
if __name__=='__main__': chu(sys.argv,SEC)
