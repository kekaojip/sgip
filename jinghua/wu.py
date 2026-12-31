# 家当和零件。坐标和 huijia/film.js 一样：x 往右，y 往上，z 朝镜头；家在 y=0
import numpy as np
from jin import *
PI=np.pi;r=np.random.default_rng(11);FH=3.1
def mats():
    m=mat
    for n in['水泥','断面','砖','灰墙','铺路砖','灰','纸板','锈','门墙','楼道后墙','破墙','家墙','家墙2','外墙1','外墙2','外墙3']:m(n,n)
    m('木','木',ro=.75);m('漆木','木',ro=.55,coat=.5);m('铁漆','铁漆',ro=1.);m('布','布',sheen=.25);m('人布','布',sheen=.2,bump=.8);m('毛','毛衣',sheen=.3);m('绒','绒',sheen=.5);m('花布','花布',sheen=.2);m('地板','地板',ro=.95);m('地砖','地砖');m('水磨石','水磨石');m('白瓷砖','白瓷砖');m('叶','叶',ro=.9);m('街','街')
    for n in['福','联左','联右','启事','合影','日历','钟面','报纸','楼号','门牌','小卖部','标语']:m(n,n)
    m('门漆','门漆');m('铁',c='#b9bcbe',ro=.34,me=1);m('旧铁','锈',ro=.9,me=.3);m('铜',c='#c9973f',ro=.30,me=1);m('塑',ro=.42);m('哑',ro=.85);m('瓷',ro=.35,coat=.8);m('黑胶',c='#141414',ro=.7);m('玻璃',c='#dfe9e4',fl=1);m('黑玻璃',c='#0a0d10',ro=.08,f0=.06);m('车漆',ro=.45,coat=.7);m('皮肤',ro=.55);m('水',c='#0c0f10',ro=.04)
    m('屏',c='#050708',ro=.12,f0=.05)
class Scn:
    """拼东西：b 方盒 c 圆柱 l 车件 t 管子 pic 贴片。M 是当前坐标系"""
    def __init__(s,M=np.eye(4),near=1):s.M=M;s.near=near;s.buf={}
    def at(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,k=1):q=Scn(s.M@T(x,y,z)@R('x',rx)@R('y',ry)@R('z',rz)@Sc(k),s.near);q.buf=s.buf;return q
    def add(s,mt,m,c=None,M=None):
        m=m.tf(s.M if M is None else s.M@M)
        if c is not None:
            k=hexc(c) if isinstance(c,str) else np.asarray(c,float);q=m.c.copy() if m.c is not None else np.ones((len(m.v),4));q[:,:3]*=k[:3]
            if len(k)>3:q[:,3]*=k[3]
            m.c=q
        s.buf.setdefault(mt,[]).append(m);return s
    def b(s,mt,w,h,d,x,y,z,rx=0,ry=0,rz=0,c=None,bv=None,wear=1.12):
        mn=min(w,h,d);bv=(min(.006,mn*.22) if bv is None else bv);sg=(2 if s.near and max(w,h,d)>.25 else 1);return s.add(mt,box(w,h,d,bv,sg,wear=wear),c,T(x,y,z)@R('x',rx)@R('y',ry)@R('z',rz))
    def c(s,mt,r0,h,x,y,z,r2=None,rx=0,ry=0,rz=0,c=None,seg=None,b=.003):return s.add(mt,cyl(r0,h,seg or(28 if r0>.03 else 12),b,r2),c,T(x,y,z)@R('x',rx)@R('y',ry)@R('z',rz))
    def l(s,mt,pr,x=0,y=0,z=0,rx=0,ry=0,rz=0,c=None,seg=40):return s.add(mt,lathe(pr,seg),c,T(x,y,z)@R('x',rx)@R('y',ry)@R('z',rz))
    def t(s,mt,P,r_,c=None,seg=8,n=0):return s.add(mt,tube(spline(P,n) if n else P,r_,seg),c)
    def pic(s,mt,w,h,x,y,z,ry=0,rx=0,rz=0,wav=.0,curl=0.,n=24,seed=0,c=None):
        """一张纸贴在面上，朝 +z；wav 起伏，curl 翘角"""
        a,b=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n),indexing='ij');q=np.random.default_rng(seed);z0=wav*(np.sin(a*5+q.random()*6)*np.sin(b*4+q.random()*6)+1)+curl*(np.clip(a+b-1.55,0,1)*2.2)**2+curl*.7*(np.clip(a-b-.62,0,1)*2.6)**2;p=np.stack([(a-.5)*w,(b-.5)*h,z0+.0008],-1);uv=np.stack([a*w,b*h],-1);return s.add(mt,sheet(p,uv),c,T(x,y,z)@R('y',ry)@R('x',rx)@R('z',rz))
    def flush(s):
        for k,v in s.buf.items():put(join(v),k)
        s.buf.clear()
def soft(w,h,d,fl=.5,sag=0.,seed=0,h_=.012,pip=1,but=0):
    """软垫：鼓的、有坐痕"""
    k=Clay();k.bx((0,0,0),(w/2-.02,h/2-.01,d/2-.02),min(h/2-.012,.05));k.el((0,h*.10,0),(w*.46,h*.55*(1+fl*.25),d*.46),k=.06)
    if sag:k.el((w*.05,h*.95,d*.05),(w*.33,h*.55,d*.33),k=.07,op=1,col=(1,1,1,-1))
    for i in range(but):k.el(((i+.5)/but*w-w/2,h*.62,0),.035,k=.05,op=1,col=(1,1,1,-1))
    m=k.mesh((-w/2-.05,-h/2-.05,-d/2-.05),(w/2+.05,h*.75+.05,d/2+.05),h_);q=np.random.default_rng(seed);f=q.random(6)*6;v=m.v;dn=.0035*(np.sin(v[:,0]*34+f[0]+3*np.sin(v[:,2]*11+f[1]))*np.sin(v[:,2]*23+f[2])+.6*np.sin((v[:,0]+v[:,2])*61+f[3]));m.v=v+m.n*dn[:,None];return m
# ---------- 家具
def chair(s,x,z,a,rz=0,y=0,c='#c79a6a'):
    g=s.at(x,y,z,0,a,rz);g.b('漆木',.42,.03,.40,0,.45,0,c=c)
    for p in(-.17,.17):
        g.b('漆木',.036,.44,.036,p,.22,.16,c=c);g.b('漆木',.036,.92,.036,p,.46,-.175,rx=.06,c=c);g.b('漆木',.022,.03,.33,p,.18,0,c=c)
    for q in(.62,.74,.86):g.b('漆木',.34,.055,.016,0,q,-.19-(q-.46)*.07,rx=.06,c=c)
    g.b('漆木',.33,.03,.022,0,.24,.16,c=c)
def table(s,x,z,w,d,h,a=0,c='#c08a5a',cloth=0,y=0,rz=0):
    g=s.at(x,y,z,0,a,rz);g.b('漆木',w,.032,d,0,h-.016,0,c=c);g.b('漆木',w-.12,.07,.02,0,h-.07,d/2-.06,c=c);g.b('漆木',w-.12,.07,.02,0,h-.07,-d/2+.06,c=c);g.b('漆木',.02,.07,d-.12,w/2-.06,h-.07,0,c=c);g.b('漆木',.02,.07,d-.12,-w/2+.06,h-.07,0,c=c)
    for p in(-1,1):
        for q in(-1,1):g.b('漆木',.048,h-.03,.048,p*(w/2-.055),(h-.03)/2,q*(d/2-.055),c=c)
    if cloth:
        n=90;a_,b_=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n),indexing='ij');X,Z=a_*(w/2+.16),b_*(d/2+.16);ox,oz=np.clip(np.abs(X)-w/2-.004,0,9),np.clip(np.abs(Z)-d/2-.004,0,9);dr=np.hypot(ox,oz);y_=h+.003-dr*.97;fo=.018*np.sin((X+Z*1.3)*26)*np.clip(dr/.1,0,1);X=np.sign(X)*np.minimum(np.abs(X),w/2+.006)+np.sign(X)*(ox>0)*(.012+np.abs(fo));Z=np.sign(Z)*np.minimum(np.abs(Z),d/2+.006)+np.sign(Z)*(oz>0)*(.012+np.abs(fo));p=np.stack([X,y_,Z],-1);uv=np.stack([a_*(w/2+.16),b_*(d/2+.16)],-1);g.add('花布',sheet(p,uv,flip=True))
def bowl(s,x,y,z,k=1,c='#eef0ea',fill=None):
    s.l('瓷',[(0,.004*k),(.028*k,.004*k),(.03*k,0),(.034*k,0),(.036*k,.010*k),(.062*k,.028*k),(.080*k,.062*k),(.0815*k,.064*k),(.079*k,.064*k),(.060*k,.032*k),(.03*k,.014*k),(0,.012*k)],x,y,z,c=c)
    s.l('塑',[(.0805*k,.055*k),(.0815*k,.057*k),(.0805*k,.059*k)],x,y,z,c='#2f5a8a')
    if fill:s.l('哑',[(0,.052*k),(.04*k,.05*k),(.072*k,.042*k)],x,y,z,c=fill)
def bulb(s,x,y,z,cord=.4,shade=0,c='#2f5a48'):
    s.t('黑胶',[(x,y+cord,z),(x+.004,y+cord*.5,z),(x,y+.06,z)],.0035,n=8);s.c('塑',.020,.05,x,y+.055,z,c='#2a2522')
    if shade:s.l('铁漆',[(.020,.075),(.035,.07),(.06,.055),(.17,-.045),(.185,-.052),(.183,-.056),(.165,-.050),(.055,.048),(.03,.062),(.018,.065)],x,y,z,c=c,seg=56)
def sofa(s,x,z,a=0,c='#8d3b33',w=2.0,y=0,rz=0,k=1):
    g=s.at(x,y,z,0,a,rz);g.b('绒',w,.20,.80,0,.20,0,c=c,bv=.03);bk=soft(w-.1,.16,.56,.3,0,1);g.add('绒',bk,c,T(0,.62,-.33)@R('x',PI/2-.16))
    n=3 if w>1.6 else 2
    for i in range(n):cw=(w-.30)/n;g.add('绒',soft(cw,.16,.66,.5,(.6 if i==1 else .3) if k else 0,i,.014),c,T(-w/2+.15+cw*(i+.5),.385,.03))
    for q in(-1,1):g.add('绒',soft(.18,.42,.80,.2,0,7),c,T(q*(w/2-.07),.40,0));g.b('漆木',.11,.03,.70,q*(w/2-.07),.635,.02,c='#a06a42')
    for p in(-1,1):
        for q in(-1,1):g.c('漆木',.025,.10,p*(w/2-.1),.05,q*.32,r2=.03,c='#6b4530')
def cushion(s,x,y,z,rx,ry,rz,c='#c08a35',mt='绒',w=.40):
    k=Clay();k.el((0,0,0),(w*.52,w*.50,w*.18));k.bx((0,0,0),(w*.46,w*.46,.012),.01,k=.06);m=k.mesh((-w*.6,-w*.6,-w*.25),(w*.6,w*.6,w*.25),.011);s.add(mt,m,c,T(x,y,z)@R('x',rx)@R('y',ry)@R('z',rz))
def tv(s,x,y,z,ry):
    g=s.at(x,y,z,0,ry);g.b('塑',.66,.52,.10,0,.27,.16,c='#26272a',bv=.02);g.b('塑',.56,.44,.34,0,.27,-.03,c='#1f2022',bv=.07);k=Clay();k.bx((0,0,0),(.255,.195,.02),.02);k.el((0,0,-.30),(.6,.55,.332),k=.01);m=k.mesh((-.27,-.21,-.03),(.27,.21,.05),.008);g.add('屏',m,None,T(-.02,.30,.20));g.b('塑',.50,.03,.02,0,.055,.205,c='#34363a')
    for i in range(5):g.c('塑',.008,.012,-.15+i*.06,.055,.218,rx=PI/2,c='#8a8d90')
    for q in(-1,1):g.t('铁',[(0,.52,.0),(q*.28,.98,-.05)],.0025)
def shelf(s,x,z,ry,w=1.0,h=1.9,d=.36,c='#a86e42',y=0,rz=0,n=5,stuff=1,rx=0):
    g=s.at(x,y,z,rx,ry,rz)
    for q in(-1,1):g.b('漆木',.022,h,d,q*(w/2-.011),h/2,0,c=c)
    g.b('漆木',w-.04,h,.008,0,h/2,-d/2+.006,c=c)
    for i in range(n+1):g.b('漆木',w-.04,.020,d-.01,0,.05+(h-.07)*i/n,0,c=c)
    if stuff:
        for i in range(n):
            x_=-w/2+.05
            while x_<w/2-.10:
                yb=.06+(h-.07)*i/n;t_=r.random();sh=(h-.07)/n
                if t_<.62:
                    for _ in range(r.integers(3,9)):
                        tw,hh=.015+r.random()*.03,min(sh-.05,.17+r.random()*.09)
                        if x_>w/2-.06:break
                        g.b('纸板',tw,hh,.15+r.random()*.06,x_+tw/2,yb+hh/2+.002,.03,rz=(r.random()-.5)*.05,c=['#7a2f2a','#2f4a63','#d8ccb0','#3f5a45','#b08a4a','#5a4a5a','#c9c2ae'][r.integers(7)],bv=.002);x_+=tw+.002
                    x_+=.03
                elif t_<.85:hh=.08+r.random()*.14;hh=min(hh,sh-.05);rr=.03+r.random()*.03;g.l('瓷',[(0,0),(rr*.7,0),(rr,hh*.3),(rr,hh*.6),(rr*.5,hh*.85),(rr*.55,hh),(rr*.45,hh),(rr*.35,hh*.8),(0,hh*.7)],x_+rr,yb,.04,c=['#d8d3c2','#7a3a2c','#3f6a7a','#b3914a'][r.integers(4)],seg=24);x_+=2*rr+.04
                else:x_+=.10
def cabinet(s,x,z,ry,w,h,d,c='#a5673c',y=0,rz=0,nd=2,dr=0,top=None,rx=0,mt='漆木'):
    g=s.at(x,y,z,rx,ry,rz);g.b(mt,w,h-.06,d,0,.06+(h-.06)/2,0,c=c,bv=.006);g.b(mt,w-.06,.06,d-.05,0,.03,0,c='#3b2519');g.b(mt,w+.03,.024,d+.02,0,h+.012,0,c=top or c)
    for i in range(nd):
        dw=(w-.02)/nd;hh=h-.10-dr*.16;g.b(mt,dw-.008,hh,.018,-w/2+.01+dw*(i+.5),.08+hh/2,d/2+.009,c=c);g.b(mt,dw-.10,hh-.10,.008,-w/2+.01+dw*(i+.5),.08+hh/2,d/2+.020,c=c,bv=.003);g.c('铜',.009,.022,-w/2+.01+dw*(i+.5)+(1 if i%2==0 else -1)*(dw/2-.035),.08+hh*.6,d/2+.03,rx=PI/2)
    for j in range(dr):
        for i in range(nd):dw=(w-.02)/nd;g.b(mt,dw-.008,.145,.018,-w/2+.01+dw*(i+.5),h-.09-j*.16,d/2+.009,c=c);g.b('铜',.08,.012,.014,-w/2+.01+dw*(i+.5),h-.09-j*.16,d/2+.03)
def fridge(s,x,z,ry=0,y=0,rz=0,c='#c3cbc4',rx=0):
    g=s.at(x,y,z,rx,ry,rz);g.b('塑',.60,1.56,.58,0,.82,0,c=c,bv=.025);g.b('塑',.598,.98,.05,0,.54,.31,c=c,bv=.014);g.b('塑',.598,.50,.05,0,1.31,.31,c=c,bv=.014);g.b('铁',.022,.28,.03,-.25,.86,.35);g.b('铁',.022,.22,.03,-.25,1.24,.35);g.b('黑胶',.60,.012,.04,0,1.045,.30)
    for i in range(6):a=(r.random()-.5)*.4;g.b('塑',.05,.05,.006,a,1.2+r.random()*.28,.338,rz=(r.random()-.5)*.5,c=['#b3261e','#e2b04a','#3f7fb8','#5a9a5a','#efe9da'][i%5],bv=.002)
    g.pic('启事',.17,.238,.10,.75,.337,rz=.05,wav=.002,curl=.006);g.pic('花布',.62,.22,0,1.60,.0,rx=-PI/2)
def bed(s,x,z,ry=0,y=0,c='#8a8f9a',mt='布'):
    g=s.at(x,y,z,0,ry);g.b('木',1.5,.10,2.0,0,.26,0,c='#8a5f42');g.b('漆木',1.5,.75,.04,0,.5,-1.0,c='#8a5a3a');[g.b('木',.06,.26,.06,p*.7,.13,q*.92,c='#7a5038') for p in(-1,1) for q in(-1,1)];g.add('花布',soft(1.46,.20,1.94,.2,.2,3,.03),None,T(0,.40,0))
    n=70;a,b=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n),indexing='ij');q=np.random.default_rng(int(abs(x*100)));f=q.random(6)*6;h=.55+.05*np.sin(a*5+b*3+f[0])+.03*np.sin(a*11-b*8+f[1])+.015*np.sin(a*23+b*19+f[2])-np.clip(np.abs(a)-.80,0,1)*1.6;g.add(mt,sheet(np.stack([a*.88+.05*np.sin(b*4),h,b*.62+.35],-1),flip=True),c)
    g.add('花布',soft(.62,.14,.38,.8,.3,5,.02),None,T(-.32,.56,-.72)@R('y',.2))
def bike(s,x,y,z,ry,lean=.12,c='#1f2a2c'):
    g=s.at(x,y,z,0,ry,0).at(0,0,0,lean)
    for wx in(-.54,.54):
        a=np.linspace(0,2*PI,49);ring=lambda R_:np.stack([wx+np.cos(a)*R_,.34+np.sin(a)*R_,0*a],-1);g.t('黑胶',ring(.33),.017);g.t('铁',ring(.308),.011);g.c('铁',.022,.09,wx,.34,0,rx=PI/2)
        for i in range(32):q=i*2*PI/32;o=.02*(1 if i%2 else -1);q2=q+(.35 if i%4<2 else -.35);g.t('铁',[(wx+.02*np.cos(q2),.34+.02*np.sin(q2),o),(wx+.305*np.cos(q),.34+.305*np.sin(q),0)],.0011,seg=4)
        g.t('铁漆',np.stack([wx+np.cos(np.linspace(.2,2.7,20))*.365,.34+np.sin(np.linspace(.2,2.7,20))*.365,0*np.linspace(0,1,20)],-1),.013,c=c)
    f=[((-.08,.30),(-.18,.78)),((-.08,.30),(.38,.68)),((-.17,.72),(.36,.80)),((-.54,.34),(-.17,.72)),((-.54,.34),(-.08,.30)),((.54,.34),(.35,.86))]
    for(p,q)in f:g.t('铁漆',[(*p,0),(*q,0)],.015,c=c)
    g.t('铁',[(.35,.86,0),(.33,.98,0),(.40,1.0,.14),(.24,.98,.28)],.011,n=14);g.t('铁',[(.33,.98,0),(.40,1.0,-.14),(.24,.98,-.28)],.011,n=14)
    for q in(-1,1):g.t('黑胶',[(.28,.99,q*.22),(.22,.98,q*.31)],.016)
    k=Clay();k.cap((-.02,0,0),(-.20,.02,0),.035,.085);k.el((-.10,-.06,0),(.2,.05,.12),k=.02,op=1,col=(1,1,1,-1));g.add('黑胶',k.mesh((-.32,-.1,-.12),(.05,.12,.12),.008),None,T(-.08,.80,0));g.b('铁漆',.36,.014,.13,-.52,.70,0,c=c);g.c('铁',.09,.006,-.08,.30,.05,rx=PI/2);g.t('铁',[(-.08,.30,.06),(-.02,.16,.08)],.008);g.b('黑胶',.09,.02,.06,-.02,.15,.12);g.t('铁',[(-.54,.34,.03),(-.60,.02,.16)],.008)
def carton(s,x,y,z,ry,w=.46,h=.34,d=.36,op=0,rz=0):
    g=s.at(x,y,z,0,ry,rz);g.b('纸板',w,h,d,0,h/2,0,bv=.004,wear=.9);g.b('塑',w+.002,.002,.05,0,h+.001,0,c='#b59a62');g.b('塑',.002,.10,.05,w/2+.001,h-.05,0,c='#b59a62')
    if op:
        for q in(-1,1):g.b('纸板',w,.004,d*.5,0,h+.07,q*(d*.62),rx=q*.8,bv=.001)
def coal(s,x,y,z,ry=0):
    g=s.at(x,y,z,0,ry);g.c('哑',.055,.075,0,.0375,0,c='#1b1a1a',seg=24)
    for i in range(12):a=i*PI/6*2 if i<6 else (i-6)*PI/3+.5;R_=.036 if i<6 else .018;g.c('黑胶',.0055,.002,R_*np.cos(a),.0755,R_*np.sin(a),seg=8,c='#101010')
def slipper(s,x,y,z,ry,c='#3f7fb8'):
    k=Clay();k.cap((0,.012,-.10),(0,.012,.09),.036,.046);k.bx((0,-.03,0),(.2,.035,.3),.001,k=0,op=1,col=(1,1,1,-1));k.bx((0,.055,0),(.2,.028,.3),.001,k=.004,op=1,col=(1,1,1,-1));m=k.mesh((-.06,-.01,-.15),(.06,.05,.15),.004);s.add('塑',m,c,T(x,y,z)@R('y',ry));a,b=np.meshgrid(np.linspace(0,PI,20),np.linspace(0,1,10),indexing='ij');w=.047;p=np.stack([np.cos(a)*w,.018+np.sin(a)*(.046-.012*b),.015+b*.075],-1);s.add('塑',sheet(p),c,T(x,y,z)@R('y',ry));s.add('塑',sheet(p*[.94,.96,1],flip=True),c,T(x,y,z)@R('y',ry))
def thermos(s,x,y,z,c='#a8362c'):s.l('铁漆',[(0,0),(.058,0),(.06,.01),(.06,.25),(.056,.265),(.032,.30),(.030,.325)],x,y,z,c=c);s.l('铁',[(.0605,.012),(.0615,.02),(.0605,.028)],x,y,z);s.l('铁',[(.0605,.235),(.0615,.243),(.0605,.25)],x,y,z);s.l('铁',[(.029,.32),(.034,.325),(.034,.35),(.022,.365),(0,.367)],x,y,z);s.t('铁',[(x+.06,y+.23,z),(x+.10,y+.20,z),(x+.10,y+.12,z),(x+.06,y+.08,z)],.006,n=14)
def bottle(s,x,y,z,h,c,rr=.034):s.l('塑',[(0,0),(rr,0),(rr,.01),(rr,h*.6),(rr*.8,h*.72),(rr*.38,h*.82),(rr*.36,h*.96),(rr*.42,h*.965),(rr*.42,h),(0,h)],x,y,z,c=c,seg=20)
def rad(s,x,y,z,ry,n=9):
    g=s.at(x,y,z,0,ry)
    for i in range(n):g.b('铁漆',.05,.58,.07,(i-(n-1)/2)*.058,.40,0,c='#cfc8b4',bv=.02)
    g.c('铁漆',.018,n*.058+.2,0,.16,0,rz=PI/2,c='#cfc8b4');g.c('铁漆',.018,n*.058,0,.64,0,rz=PI/2,c='#cfc8b4');g.c('铁漆',.014,2.2,n*.029+.1,1.2,0,c='#cfc8b4')
def paperbits(s,x0,x1,z0,z1,y,n,kinds=('报纸','启事')):
    for i in range(n):
        w=.10+r.random()*.12;k=kinds[r.integers(len(kinds))];m=24;a,b=np.meshgrid(np.linspace(0,1,12),np.linspace(0,1,12),indexing='ij');p=np.stack([(a-.5)*w,.004+.02*r.random()*np.sin(a*3+r.random()*6)**2+.03*r.random()*np.clip(a+b-1.4,0,1),(b-.5)*w*1.3],-1);s.add(k,sheet(p,np.stack([a*w,b*w*1.3],-1),flip=True),None,T(x0+r.random()*(x1-x0),y,z0+r.random()*(z1-z0))@R('y',r.random()*6))
def rubble(s,x0,x1,z0,z1,y,n,sz=.05,mt=('断面','砖','灰墙','木'),c=None):
    for i in range(n):
        k=mt[r.integers(len(mt))];a=sz*(.3+1.6*r.random()**2.5);b=box(a*(1+r.random()),a*(.4+r.random()*.5),a*(.7+r.random()*.6),a*.12,1) if k!='木' else box(a*4,a*.35,a*.6,a*.06,1);j=(r.random(b.v.shape)-.5)*a*.05;b.v=b.v+j;s.add(k,b,c,T(x0+r.random()*(x1-x0),y+a*.18,z0+r.random()*(z1-z0))@R('y',r.random()*6)@R('x',(r.random()-.5)*.6)@R('z',(r.random()-.5)*.6))
def ashpile(s,P,wd,h,y,seed=0,step=None,n=1):
    """鬼化成的灰：一溜一溜的灰堆，高低不平，带碎渣"""
    q=np.random.default_rng(seed);from scipy.ndimage import gaussian_filter,zoom
    P=np.asarray(P,float);x0,x1=P[:,0].min()-wd*1.6,P[:,0].max()+wd*1.6;z0,z1=P[:,1].min()-wd*1.6,P[:,1].max()+wd*1.6;e=.012*max(1,(x1-x0)/6);nx,nz_=int((x1-x0)/e),int((z1-z0)/e);X,Z=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(z0,z1,nz_),indexing='ij');d=np.full(X.shape,9.)
    for a,b in zip(P[:-1],P[1:]):v=b-a;t=np.clip(((X-a[0])*v[0]+(Z-a[1])*v[1])/(v@v+1e-9),0,1);d=np.minimum(d,np.hypot(X-a[0]-t*v[0],Z-a[1]-t*v[1]))
    def nn(k):g=gaussian_filter(q.normal(size=X.shape),k);return g/g.std()
    f=np.exp(-(d/wd)**2)*(1+.55*nn(.16/e)+.25*nn(.05/e))-.28;H_=h*np.clip(f,-.02,9)+.0022*nn(1.0)*(f>0);H_=np.where(f<=0,-.012,H_);s.add('灰',sheet(np.stack([X,y+H_,Z],-1),np.stack([X,Z],-1),flip=True))
    ix=np.argwhere(f>.03)
    if not len(ix):return
    ix=ix[q.integers(len(ix),size=int(900*n))]
    for i,j in ix:a=.004+.016*q.random()**3;s.add('灰',box(a*1.6,a*.35,a,a*.1,1),['#8f8a84','#4a4643','#d0cac0','#1d1b1a'][q.integers(4)],T(X[i,j],y+H_[i,j]+a*.15,Z[i,j])@R('y',q.random()*6)@R('x',(q.random()-.5)*1.2))
