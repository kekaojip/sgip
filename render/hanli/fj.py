# -*- coding: utf-8 -*-
"""分镜图，一秒一张。python3 fj.py one 图.png 序号.5"""
from yunlan import *
N=21; SEC=float(N); shijian([i+1. for i in range(N)],[])
def kk(i,S_,L,cam,foc,**k): return tk(i,0,i,1,S_,L,[(0+i,0,cam,foc)],**k)
Y=TE
def M(c,who,x,z,y=Y,pai=1,ph=None,**o):
    if pai and not (who=='zl0' and getattr(c,'_zl',0)): mingpai(c,who,x+(-1 if o.get('flip') else 1)*o.get('lean',0)*.9,z,y,ph or (1.38 if o.get('sit') else 1.80-o.get('hy',0)*.0095-abs(o.get('lean',0))*.25)*o.get('size',1.)); c._zl=getattr(c,'_zl',0) or who=='zl0'
    c.M(who,x,z,y=y,**dict(dict(blink=.3,eyes='open',mouth='flat'),**o))
def HN(c,n,x,z,y=Y,**o): M(c,f'hz{n}',x,z,y,**dict(dict(eyes='half'),**o))
def kan(c,X,e='wide',m='o',z=0,seed=1,skip=()): # 看台第一排前头，吃惊的弟子
    q=np.random.RandomState(seed)
    for i,x in enumerate(X):
        x=max(-7.6,min(7.6,x)); M(c,DZ[i%3],x,CZ+math.sqrt(9.6**2-x*x),1.15,eyes=e,mouth=m,flip=x>0,armR=-.3-.9*q.rand(),armL=-.3)
@kk(0,'YL',YD,R_(0,2.3,-3.2,0,1.75,9.,1180),9.,dof=.3) # 擂台全景：所有人在等
def _(c):
    douqi(c,'nl',-1.3,8.6); M(c,'nl',-1.3,8.6,eyes='open',mouth='frown',brow=.0,armR=-.2,armL=-.3,handR=jianx(20)); luo(c); douqi(c,'ys',0,BZ-.1,BH,.62); M(c,'ys',0,BZ-.1,y=BH,size=1.10,eyes='half',armR=-.3); [M(c,f'zl{i}',x,12.0,pai=0,flip=x>0,eyes='angry',mouth='frown') for i,x in enumerate((-2.2,2.2,3.6))]; HN(c,1,1.9,8.4,flip=True)
    kan(c,np.arange(-7.,7.1,1.0),'open','flat',16.5); hongd(c); douqi(c,'xy',-4.5,10.5); M(c,'xy',-4.5,10.5,eyes='open',mouth='frown',handR=jie_)
@kk(1,'SJ',YD,R_(.7,1.3,.7,.0,2.45,9,1060),5.3) # 炼气：山脚，两个铜板一封信
def _(c):
    qiyan(c,1,-.72,5.9,0); HN(c,1,-.72,5.9,0,armR=-1.35,eR=-.1,armL=-1.0,eL=-.5,handR=xins,handL=qians,lean=.10,look=(4,1)); M(c,'tf',1.05,6.1,0,flip=True,eyes='happy',mouth='smile',armR=-1.3,eR=-.2,armL=-.5)
    [M(c,f'yd{i}',x,9.6,0,flip=x>0,eyes='angry',mouth='frown',handR=jianx(150),armR=-.9,eR=-.9) for i,x in ((0,-2.5),(1,2.65))]
@kk(2,'YL',YD,R_(.35,1.95,3.4,.1,1.72,9,1330),4.8) # 长老拆信
def _(c):
    douqi(c,'zl0',-.55,8.0); M(c,'zl0',-.55,8.0,eyes='angry',mouth='teeth',red=.55,armR=-1.35,eR=-.1,armL=-.9,eL=-1.1); c.P('xinm',.32,7.8,1.,y=Y+.62,fl=0,key=-.35,rot=-.05); M(c,'nl',1.55,8.4,flip=True,blink=.3,eyes='wide',mouth='o',armR=-.3,armL=-.2,look=(1,4)); M(c,'zl1',-1.75,8.9,eyes='wide',mouth='o',lean=.14,look=(4,2)); M(c,'zl2',2.6,9.2,flip=True,eyes='half',mouth='frown'); kan(c,(-5,-4,-3,-.4,.7,3.9,5),'happy','grin',15.8)
@kk(3,'YL',YD,R_(-.2,1.85,2.9,.25,1.72,8.6,1330),4.6) # 筑基：一摞符炸飞长剑
def _(c):
    qiyan(c,2,-1.25,7.6); HN(c,2,-1.25,7.6,armR=-1.6,eR=-.05,armL=.6,eL=-.5,handR=fus,lean=.16,stR=1.3); douqi(c,'nl',2.1,8.1); M(c,'nl',2.0,8.1,flip=True,eyes='strain',mouth='o',armR=-2.3,eR=.2,armL=1.1,lean=-.34,tilt=-.12); kan(c,(-4.6,-3.4,-2.2,-1,.9,3.5,4.6)); pass
    def f(F,J):
        for i,(x,y,r,s) in enumerate(((.25,.75,.62,3),(.75,1.25,.60,4),(.05,1.45,.5,5),(.95,.55,.55,6),(.5,1.85,.45,7))):
            p,k=J(x,Y+y,7.7); q=np.random.RandomState(s)
            for j in range(9): a=j*.7; F.dot(p[0]+k*r*.55*math.cos(a),p[1]+k*r*.5*math.sin(a),k*r*q.uniform(.42,.6),(150,178,200),.34,False); F.dot(p[0]+k*r*.5*math.cos(a)-k*.06,p[1]+k*r*.45*math.sin(a)-k*.08,k*r*.40,(214,232,242),.38,False)
        burst(F,J,.4,Y+1.15,7.5,.14,1,1.15,3,GOLD)
    c.F(f); t,a,b=c.S['yinj']; c.w.bill(t,1.35,7.4,a,b,c.cam,y=Y+1.98,rot=.85,piv=(0,.16),fl=32,key=-.3,out=c.out)
@kk(4,'YL',YD,R_(.3,1.5,-1.9,0,2.75,9.,1060),8.,dof=.35) # 云山一巴掌拍空
def _(c):
    c.w.bill(c.S['juz'][0],-.1,8.2,5.6,6.4,c.cam,y=Y-.1,rot=-.62,piv=(0,3.2),fl=32,key=-.1,out=c.out); douqi(c,'ys',4.9,10.5,Y+3.3); M(c,'ys',4.9,10.5,y=Y+3.3,size=1.10,flip=True,eyes='angry',mouth='teeth',armR=-1.9,eR=-.1,armL=.5,lean=.2,contact=0,ying=0); kan(c,(-7,-6,-5,-4,4.2,5.2,6.2,7.2)); M(c,'nl',-4.4,9.5,eyes='wide',mouth='o',armR=-.9,eR=-.9)
    c.F(lambda F,J:([puff(F,J,-.5+d*.6,7.4,.34,d*2.6,40,2.3,s) for d,s in ((1,3),(-1,4),(1,6),(-1,7))],[F.rib([J(-.5+x+2.6*u+.4,Y+5.2+u*3,8.3)[0] for u in np.linspace(0,1,8)],13,(255,246,226),.8,False,ta=.1,tb=.9) for x in (-2.2,-1.2,0,1.1,2.1)]))
@kk(5,'CY',YD,R_(-.2,.72,2.3,.15,.68,6,1330),3.7) # 三十里外，贴着草皮飞
def _(c):
    mingpai(c,'hz2',1.28,6.0,.26,1.12); HN(c,2,.35,6.0,.26,pai=0,rot=-1.22,tilt=-.85,armR=-2.9,eR=-.05,armL=.25,eL=-.9,handL=hongs,eyes='open',look=(3,-1),contact=0)
    def f(F,J):
        for i in range(16): q=np.random.RandomState(i); y=.12+q.rand()*1.25; x=-.35-q.rand()*.6; F.rib([J(x-u*(1.1+1.5*q.rand()),y,5.9)[0] for u in np.linspace(0,1,8)],9*q.uniform(.5,1.2),(250,255,246),.8,False,ta=.05,tb=.9)
        puff(F,J,-.3,6.,.35,-1.9,22,1.35,5)
    c.F(f)
@kk(6,'YL',YD,R_(.9,2.55,.9,.15,1.75,9,1230),6.6,dof=.5) # 结丹：七十二把剑悬在头上，他蹲着捡石头
def _(c):
    for i,(n,x,z) in enumerate((('zl0',-3.5,9.6),('zl1',-2.55,8.6),('zl2',-1.45,9.9),('zl0',-.35,8.9),('zl1',.75,10.0),('zl2',1.75,9.1),('zl0',2.9,10.0),('zl1',3.8,9.0))): (i%2==1 and douqi(c,n,x,z,Y,.86)); c.M(n,x,z,y=Y,blink=1.,eyes='wide',mouth=['teeth','o'][i%2],sweat=1,flip=x>1.3,armR=-1.05,eR=-.4,handR=jianx(-60),armL=-.3,look=(0,-5))
    mingpai(c,'zl0',-2.45,8.6,Y,1.8); q=np.random.RandomState(2); n=0
    for r in range(6):
        for i in range(12): x=-4.6+i*.83+(r%2)*.4; z=7.6+r*.75; c.P('feij',x,z,1.,y=Y+1.84+q.uniform(-.04,.10)+.04*r,fl=32,key=-.1); n+=1
    qiyan(c,3,1.35,6.05); HN(c,3,1.35,6.05,hy=24,lean=.32,armR=-.75,eR=-.1,armL=-.9,eL=-.7,handR=hongs,look=(3,5)); hongd(c,4,2.35,5.85)
    c.F(lambda F,J:[F.glow(*J(-4.2+i*1.2,Y+2.5,8.5)[0],150,(190,255,205),.20) for i in range(8)])
@kk(7,'YL',dict(YD,amb=(1.0,1.0,.86)),R_(0,2.5,-2.2,0,3.35,10,880),9.,dof=.15) # 元婴：剑阵罩住整座山
def _(c):
    qiyan(c,4,0,7.4); HN(c,4,0,7.4,ph=2.78,armR=-.9,eR=-.05,armL=-.2,lean=.2); douqi(c,'ys',3.0,10.4,Y+2.2,.8); M(c,'ys',3.0,10.4,y=Y+2.2,flip=True,size=1.10,eyes='wide',mouth='o',sweat=1,armR=-2.5,eR=.2,armL=.9,contact=0,ying=0); kan(c,np.arange(-9,9.1,1.0),z=16.4); [M(c,f'zl{i}',x,11.,flip=x>0,eyes='wide',mouth='o',sweat=1) for i,x in enumerate((-3.4,3.2,4.4))]
    for i in range(26): a=i/26*6.283; x,z=11*math.cos(a),12+9*math.sin(a); z>5 and abs(x)>6.6 and c.P('feij',x,z,2.3,y=.5+.25*math.sin(i*2.),fl=36,key=-.1)
    def f(F,J):
        R,H=12.5,10.5; pt=lambda a,b:J(R*math.cos(b)*math.cos(a),H*math.sin(b),11+R*math.cos(b)*math.sin(a))[0]
        for i in range(16): a=i/16*6.283; back=math.sin(a)>=-.3; back and F.rib([pt(a,b) for b in np.linspace(.02,1.57,26)],6,(165,225,120),.85,False,ta=.02,tb=.02); back and F.rib([pt(a,b) for b in np.linspace(.02,1.57,26)],10,(150,235,130),.5,ta=.02,tb=.02)
        for b in (.03,.36,.72,1.06): F.rib([pt(a,b) for a in np.linspace(-.25,math.pi+.25,50)],6,(170,230,130),.8,False,ta=.02,tb=.02)
        F.glow(*pt(0,1.57),230,(190,255,190),.35); ring(F,J,0,7.3,.45,3.4,QI,1.,.10)
    c.F(f)
@kk(8,'YL',YD,R_(.15,1.85,4.6,.0,1.62,9,1330),3.6) # 巴掌拐弯倒茶，他拿银针试毒
def _(c):
    M(c,'ys',-1.05,8.0,size=1.10,eyes='happy',mouth='smile',sweat=1,armR=-1.15,eR=-.1,handR=chahu,armL=-1.0,eL=-.8,lean=.22); qiyan(c,4,1.0,7.9,k=.62); HN(c,4,1.0,7.9,flip=True,armR=-1.15,eR=-.35,handR=zhen,armL=-1.2,eL=-.2,handL=chaz,look=(3,5),tilt=.08); [M(c,f'zl{i}',x,10.4,flip=x>0,eyes='wide',mouth='o',look=(0,2)) for i,x in enumerate((-2.9,0,2.9))]; kan(c,(-5,-4,4,5))
@kk(9,'SJ',BIAN5,R_(.1,1.55,.2,0,2.55,9,1030),5.7,dof=.5) # 化神：全宗抱腿求他当老祖
def _(c):
    qiyan(c,5,0,5.95,0,k=.72); mingpai(c,'hz5',0,5.95,0,1.8); c.M('hz5',0,5.95,blink=1.,eyes='half',mouth='frown',sweat=1,armR=-.6,eR=-.9,armL=-.5,eL=-.6)
    for n,x,f in (('zl0',-.98,False),('zl2',1.0,True)): c.M(n,x,6.05,blink=1.,sit=True,flip=f,eyes='strain',mouth='o',armR=-1.5,eR=-.05,armL=-1.3,eL=-.1,lean=.34)
    q=np.random.RandomState(4)
    for r in range(5):
        for i in range(-4,5):
            x=i*.95+(r%2)*.45; z=7.5+r*.95
            if abs(x)<1.0 and r<3 or abs(x)>4.6: continue
            c.M((DZ+('zl1',))[(i+r*2)%4],x,z,blink=1.,sit=True,flip=x>0,eyes=['happy','strain'][(i+r)%2],mouth=['grin','o'][(i+r)%2],armR=[-2.3,-1.6][(i+r)%2],armL=-1.5,lean=.16)
@kk(10,'YL',YD,R_(-.7,1.9,2.6,.05,1.55,9,1300),5.0) # 云山指给他看：那小子身上就有
def _(c):
    M(c,'ys',-1.05,7.8,size=1.10,eyes='happy',mouth='smile',armR=-1.5,eR=-.03,armL=-.4,lean=.1); qiyan(c,5,-2.45,7.9,k=.55); HN(c,5,-2.45,7.9,armR=-.9,eR=-1.4,armL=-.3,look=(5,3)); douqi(c,'xy',2.25,8.0,Y,.72); M(c,'xy',2.25,8.0,0+Y,sit=True,flip=True,eyes='open',mouth='frown',armR=-.9,eR=-.9,handR=jie_,armL=-.7,eL=-.8); c.P('yhuo',2.62,7.75,1.25,y=Y+.42,fl=36,key=-.25); kan(c,(-5,-4,-3,3.4,4.5)); c.F(lambda F,J:F.glow(*J(2.62,Y+.7,7.7)[0],150,(120,200,255),.55))
@kk(11,'YL',YD,R_(-.1,1.35,4.3,.32,1.42,8,1330),3.3) # 大乘：看见戒指里的老头冲他乐
def _(c):
    M(c,'xy',1.15,7.55,eyes='half',mouth='frown',flip=True,armR=-1.15,eR=-.35,handR=jie_,armL=-.2); qiyan(c,1,-1.05,7.5); HN(c,6,-1.05,7.5,hy=4,lean=-.16,blink=.3,eyes='wide',mouth='teeth',sweat=1,blush=0,armR=-.8,eR=-1.1,armL=-.6,eL=-.9,handL=hongs,look=(2,-1)); c.P('yaol',.28,7.2,1.05,y=Y+.72,fl=36,key=-.4); mingpai(c,'yaol',.28,7.2,Y+.72,.97); c.P('yhuo',1.5,7.3,.8,y=Y+.40,fl=36,key=-.3); M(c,'ys',-1.05,10.3,size=1.10,eyes='happy',mouth='smile',armR=-1.3,eR=-.2,armL=-1.2,handR=diqi); kan(c,(-4,),'open','flat')
    c.F(lambda F,J:F.glow(*J(.3,Y+1.2,7.2)[0],240,(250,240,170),.35))
@kk(12,'YL',YD,R_(-3.55,1.95,1.75,-4.05,1.72,5.1,1120),3.3,dof=.7) # 人没了，灯柱上一封信
def _(c):
    xinq(c); hongd(c,5,-3.45,5.9); c.P('hongt',-2.8,5.8,1.15,y=Y-.02,fl=0); c.P('hongt',-4.08,5.7,1.15,y=Y-.02,fl=0,key=-.3); M(c,'ys',-2.45,7.6,size=1.10,flip=True,eyes='wide',mouth='o',armR=-1.2,eR=-.2,handR=diqi,armL=-1.1)
    c.F(lambda F,J:puff(F,J,-3.0,6.6,.5,1.6,16,1.2,3))
@kk(13,'YL',BIAN6,R_(.3,1.5,-2.6,.1,3.9,10,900),9.5,dof=.3) # 大乘落地：法相站起来，全宗趴下
def _(c):
    qiyan(c,6,0,8.4); HN(c,6,0,8.4,armR=-.3,armL=-.2); hongd(c)
    M(c,'ys',-2.6,7.4,size=1.10,eyes='wide',mouth='smile',sweat=1,lean=.34,armR=-1.35,eR=-.15,armL=-1.2,handR=diqi); M(c,'xy',4.2,9.4,flip=True,eyes='wide',mouth='o',armR=-.9,eR=-.9,handR=jie_)
    [c.M(DZ[i%3],x,CZ+math.sqrt(9.8**2-x*x),y=1.15,blink=.3,sit=True,lean=.6,flip=x>0,eyes='strain',mouth='teeth',armR=-1.6,armL=-1.5) for i,x in enumerate((-7.5,-6.4,-5.3,-4.2,-3.1,3.1,4.2,5.3,6.4,7.5))]
for _n6 in range(1,7): # 气场对照：同一个机位，一档一张
    def _f(c,n=_n6): qiyan(c,n,0,8.2); HN(c,n,0,8.2,ph=2.78 if n==4 else None,armR=-.35,armL=-.25)
    kk(13+_n6,'YL',{5:BIAN5,6:BIAN6}.get(_n6,YD),R_(0,1.9,-3.6,0,3.9,9,1080),11.8,dof=.5)(_f)
@kk(20,'YL',YD,R_(0,1.75,2.6,0,1.42,9,1330),5.,dof=1.6)
def _(c):
    [douqi(c,w,x,7.6,Y,k,w!='ys') for w,x,k in (('xy',-2.7,.9),('nl',-.45,.9),('ys',.85,.62),('zl0',2.0,.8))]; M(c,'xy',-2.7,7.6,eyes='open',mouth='frown',armR=-1.0,eR=-.6,handR=jie_); c.P('yhuo',-2.05,7.3,.9,y=Y+1.0,fl=36,key=-.3); c.P('yaol',-1.55,7.5,1.15,y=Y+.45,fl=36,key=-.2); mingpai(c,'yaol',-1.55,7.5,Y+.45,1.06); M(c,'nl',-.45,7.6,brow=.0,armR=-.3,armL=-.2); t,a,b=c.S['yinj']; c.w.bill(t,-.02,7.4,a*.9,b*.9,c.cam,y=Y+.52,rot=-1.45,piv=(0,b*.45),fl=32,key=-.3,out=c.out); M(c,'ys',.85,7.6,size=1.10,eyes='half',mouth='flat',armR=-.5,eR=-.8); M(c,'zl0',2.0,7.6,eyes='angry',mouth='frown'); M(c,'yd0',2.9,7.6,eyes='open',mouth='smile')
if __name__=='__main__': chu(sys.argv,SEC)
