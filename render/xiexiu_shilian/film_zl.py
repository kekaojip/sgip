# -*- coding: utf-8 -*-
"""好感片子，夸张版十张图"""
import film_hz
#
from hgcj3 import *
import zhen
from film_hz import *
import people as _pp
from leng import _svg
kit.SH[:]=[]
F32=np.float32
bodyfig=film_dj.bodyfig
def rensp(who,key,h=300,rig=None,flip=False,lit=1.,**o): # 远处成片的人：先画成一张牌子
    def f():
        im=bodyfig(who,h,rig or {},sc=2.6,lt=((-.5,.7,.5),(.70*lit,.71*lit,.73*lit),(.32*lit,.40*lit,.45*lit),(.22*lit,.30*lit,.38*lit)),psi=8,**o); im=np.ascontiguousarray(im.clip(0,255).astype(np.uint8)); return im[:,::-1].copy() if flip else im
    return tex(('rsp',who,key,flip,h),f)
def ren_(c,who,x,y,z,key='a',s=1.,flip=False,rot=0.,op=1.,h=300,fl=36,**o):
    t=rensp(who,key,h,flip=flip,**o); k=1.75/300*s*SIZE.get(who,1.); w_,h_=460*k,430*k; ax=soft.FX/soft.CW; fy=(soft.CH-soft.FY)/soft.CH*h_
    c.w.bill(t,x,z,w_,h_,c.cam,y=y-fy,ax=ax if not flip else 1-ax,fl=fl,L=(1.,0),out=c.out,op=op,rot=rot,piv=(0,fy))
def svb(c,key,svg,W,Hh,x,y,z,w,rot=0.): c.w.bill(tex(('svb',key),lambda:np.ascontiguousarray(np.array(_svg(key,W,Hh,svg)).astype(np.uint8)).copy()),x,z,w,w*Hh/W,c.cam,y=y,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,0))
HAPPY=dict(eyes='happy',mouth='smile')
# ---------- 0 韩立：手像被烫了一样缩回去 ----------
@tk(0,0,0,1,'BYY',BYL,[(0,0,R_(-.10,.72,3.35,.55,1.32,6.2,860),3.2)])
def _(c):
    Z(c,-1.02,4.95,look=(5,0),eyes='wide',mouth='smile',armR=-1.45,eR=-.05,fR='palm',armL=.3,eL=-.5,lean=.14)
    A(c,'hl2',1.05,5.75,flip=True,eyes='wide',look=(5,2),brow=.6,sweat=True,mouth='frown',armR=-2.35,eR=-.5,handR=n_(dan,'dan'),armL=1.7,eL=.9,fL='palm',lean=-.34,tilt=-.12,hy=8)
    c.F(lambda F,J:[F.rib([J(.25+.10*i+.55*u,1.05+.17*i+.42*u,5.6)[0] for u in np.linspace(0,1,10)],J(1,1,5.6)[1]*.030,(255,255,250),.85,False,ta=.1,tb=.7) for i in range(4)])
    H(c,1.35,5.75,4,1,64,up=.05); dutch(c,-5,1.10); tian(c,'4','8')
# ---------- 1 劫匪：赃物把你埋到胸口 ----------
@tk(1,0,1,1,'SDB',SDL,[(1,0,R_(-.35,.78,2.35,-.05,1.22,6.2,880),4)])
def _(c):
    Z(c,-1.15,6.12,y=.30,eyes='wide',mouth='flat',look=(3,0),armR=-2.3,eR=-.35,fR='palm',armL=2.3,eL=.35,fL='palm',sweat=True,contact=0)
    c.M('jf',.95,5.0,flip=True,eyes='none',mouth='none',faceExtra=n_(hgren.leih,'leih'),armR=-1.55,eR=-.05,handR=dai_('#8a5ac0'),armL=1.3,eL=.3,lean=.30,hy=20,blink=9)
    c.M('jf1',2.05,5.9,flip=True,eyes='none',mouth='frown',faceExtra=n_(hgren.lei(),'leij1'),armR=-2.5,eR=-.1,handR=dai_('#c8503a'),armL=2.4,eL=.2,handL=dai_('#d89a2a'),lean=.10,blink=9)
    c.M('jf2',.72,7.3,flip=True,eyes='none',mouth='frown',faceExtra=n_(hgren.lei(),'leij2'),armR=-2.6,eR=-.1,handR=dai_('#3a8aa8'),armL=2.6,eL=.1,handL=dai_('#5aa050'),lean=.05,blink=9)
    for i,(x,y,a) in enumerate(((-.42,1.95,.5),(-1.95,2.10,-.6),(.12,2.36,.9),(-1.25,2.45,-.2))): c.w.bill(tex(('t3','dai',i),lambda i=i:tu3('DAI3%d'%i,0,.26,.72,.72,260)),x,5.9,.72,.72,c.cam,y=y,fl=36,L=(1.,0),out=c.out,rot=a,piv=(0,.36))
    H(c,.80,5.0,8,2,56,up=-.12); H(c,2.05,5.9,8,2,44); H(c,.72,7.3,8,2,34); tian(c,'8','128')
# ---------- 2 老祖：几十把锁，一脸慈祥 ----------
def yaochuan(P,O,ink,G,E): # 一大串钥匙
    O(2,54,17,17,None,'#6a4410',6.); O(2,54,17,17,None,'#e8b838',3.6)
    for i in range(9): a=-68+i*17; G(f'translate({2+17*math.sin(math.radians(a)):.1f} {54+17*math.cos(math.radians(a)):.1f}) rotate({-a*.8:.0f})'); O(0,4,5,5,None,'#c89a3c',3.); P('M-1.8 9H1.8V34H-1.8Z',('#e0a828','#b8c4cc','#c87a3a')[i%3]); P('M1.8 25h6v3.4h-6ZM1.8 30.6h5v3.2h-5Z',('#e0a828','#b8c4cc','#c87a3a')[i%3]); E()
@tk(2,0,2,1,'DFS',DFS,[(2,0,R_(-.75,.95,3.55,.10,1.52,7.6,980),3.4)])
def _(c):
    Z(c,-.04,8.45,y=.16,blink=9,eyes='wide',mouth='flat',look=(3,2),armR=-1.05,eR=-1.35,armL=1.05,eL=1.35,fR='fist',fL='fist')
    A(c,'lh',1.38,5.35,flip=True,eyes='happy',mouth='none',armR=-1.75,eR=-.55,fR='fist',handR=n_(yaochuan,'yaochuan'),armL=.6,eL=1.4,lean=-.05,tilt=-.06)
    H(c,1.30,5.35,11,2,60,up=.10); tian(c,'11','1024')
# ---------- 3 韩立把整个家背走 ----------
JIA='''<g stroke-linejoin="round"><path d="M70 640L330 640L360 860L40 860Z" fill="#6a4a30"/><path d="M70 640H330V660H68Z" fill="#8a6440"/><path d="M60 700H342M52 780H350" stroke="#4a3020" stroke-width="8"/>
<rect x="30" y="560" width="350" height="86" rx="40" fill="#3a5a86"/><rect x="30" y="560" width="350" height="34" rx="17" fill="#7a9ac4"/><circle cx="374" cy="603" r="42" fill="#cfd8e4"/><circle cx="374" cy="603" r="24" fill="#8ea2bc"/><path d="M110 560V646M280 560V646" stroke="#c8a25a" stroke-width="14"/>
<path d="M40 500H400V528H40Z" fill="#a8703c"/><path d="M40 500H400V510H40Z" fill="#d09a5a"/><path d="M62 528L52 560M380 528L390 560" stroke="#8a5a30" stroke-width="16"/>
<path d="M92 380Q70 440 96 500H226Q252 440 230 380Z" fill="#5a4034"/><path d="M92 380Q70 440 96 500H130Q106 440 124 380Z" fill="#8a6a56"/><ellipse cx="161" cy="380" rx="72" ry="16" fill="#2a1c16"/><ellipse cx="161" cy="378" rx="72" ry="16" fill="none" stroke="#7a5a48" stroke-width="9"/>
<path d="M262 436H382L364 500H280Z" fill="#b8583a"/><path d="M256 424H388V442H256Z" fill="#d87a52"/><path d="M322 426V330" stroke="#5a7a34" stroke-width="9"/><path d="M322 400Q270 390 262 340Q318 340 322 400ZM322 372Q380 362 392 306Q328 312 322 372ZM322 340Q288 316 296 268Q336 290 322 340Z" fill="#6aa03c"/>
<path d="M60 330Q160 396 262 330L250 312H72Z" fill="#3a3e46"/><path d="M60 330Q100 358 140 362L110 312H72Z" fill="#6a7078"/><path d="M52 306H270V322H52Z" fill="#2a2e34"/><path d="M262 312L330 270" stroke="#7a5030" stroke-width="13" stroke-linecap="round"/>
<path d="M96 306L112 150H214L232 306Z" fill="#9a6238"/><path d="M96 306L112 150H146L136 306Z" fill="#c08a58"/><path d="M104 226H224" stroke="#6a4024" stroke-width="7"/><circle cx="166" cy="190" r="7" fill="#e2b04a"/><circle cx="166" cy="262" r="7" fill="#e2b04a"/>
<path d="M120 150Q164 92 208 150Z" fill="#e8dcc0"/><path d="M164 118V70" stroke="#8a5a30" stroke-width="8"/><path d="M130 92H200L190 60H140Z" fill="#c8a25a"/></g>'''
@tk(3,0,3,1,'ZYN',ZNL,[(3,0,R_(-.55,.62,2.35,.15,1.62,6.0,820),3.8)])
def _(c):
    c.w.bill(tex(('t3','jia'),lambda:tu3('JIA3',0,1.03,1.5,2.2,620,(.55,.66,.88))),-.36,6.05,1.62,1.62*2.2/1.5,c.cam,y=.62,fl=36,L=(1.,0),out=c.out,rot=.12,piv=(0,0))
    A(c,'hl2',.35,5.7,eyes='wide',look=(5,1),brow=.4,sweat=True,mouth='frown',armR=-2.2,eR=-1.1,fR='fist',armL=1.9,eL=1.3,fL='fist',lean=.26,hy=10,walk=True)
    c.F(lambda F,J:[puff(F,J,-.35-.45*i,5.6,.3+.12*i,-1,8,1.0,3+i) for i in range(4)]); dutch(c,4,1.08); tian(c,'11','1024')
# ---------- 4 七派拔河 ----------
@tk(4,0,4,1,'XSJ',XSL,[(4,0,R_(0,.66,2.15,0,1.42,6.4,800),4.2)])
def _(c):
    r=np.random.RandomState(4)
    for j in range(8,1,-1): # 后面望不到头的人，都举着剑
        for i in range(-9,10):
            x=i*(.74+.05*j)+.3*(j%2)+r.uniform(-.1,.1); w=('pa%d'%((i*3+j*2)%7)); ren_(c,w,x,0,7.3+.72*j,'jian',flip=x>0,h=260,rig=dict(sR=-2.7,eR=-.1,sL=.5,eL=-.4),fR='fist',handR=jian_(4,62),eyes='open',mouth='frown',brow=-.8,lit=.92)
    Z(c,0,5.55,walk=False,eyes='strain',mouth='frown',armR=-1.52,eR=0,armL=1.52,eL=0,stR=2.05,stL=2.05,sweat=True,tilt=.12,hy=-2)
    for s,W in((-1,('pa1','pa4','pa2','pa6')),(1,('pa0','pa3','pa5','pa1'))):
        for i,w in enumerate(W): A(c,w,s*(1.62+.70*i),5.6+.16*i,walk=False,flip=s>0,eyes='strain',mouth='frown',armR=-1.55,eR=-.05,armL=-1.2,eL=-.2,fR='fist',lean=-.46,tilt=-.10,brow=-.8,hy=14); i in(0,2) and H(c,s*(1.95+.70*i),5.6+.16*i,15,3,44,-.14)
    speed(c,.55); dutch(c,-4,1.08); tian(c,'15','16384')
# ---------- 5 半夜，四面八方的刀 ----------
def daojian(c,L): # 从镜头边上伸进来的刀剑
    def f(V):
        for i,(x,y,a,k,ty) in enumerate(L):
            s='<g transform="translate(130 60)">'+('<path d="M-22 20H22L18 760L0 860L-18 760Z" fill="#8ea2b0"/><path d="M-22 20H0V860L-18 760Z" fill="#e8f2f8"/><path d="M0 40V820" stroke="#fff" stroke-width="4"/>' if ty==0 else '<path d="M-24 20H28C46 330 50 560 34 690C18 790 -10 850 -40 870C-30 700 -26 400 -24 20Z" fill="#dce6ec"/><path d="M-24 20H4C14 380 10 640 -40 870C-30 700 -26 400 -24 20Z" fill="#7f95a4"/><path d="M26 40C44 340 46 560 30 690" stroke="#fff" stroke-width="5" fill="none"/>')+'<path d="M-52 -4H52V24H-52Z" fill="#c89a3c"/><path d="M-52 -4H52V6H-52Z" fill="#ffe39a"/></g>'
            im=_svg('dj%d'%ty,260,980,s); m=cv2.getRotationMatrix2D((130,920),a,k); m[0,2]+=x-130; m[1,2]+=y-920; o=cv2.warpAffine(im,m,(1920,1080),flags=cv2.INTER_AREA); ov(V,o,0,0)
    c.post(f)
@tk(5,0,5,1,'WS',WSL,[(5,0,R_(.10,2.05,2.25,.16,1.12,6.3,900),4.2)])
def _(c):
    chuang(c,eyes='wide',mouth='frown',blink=9,look=(0,-3),armR=-1.0,eR=-1.7,armL=1.0,eL=1.7,sweat=True,hy=20)
    for x,z,w,f in((-1.45,6.1,'gl',0),(-2.2,7.0,'gl',0),(-1.15,8.0,'sk1',0),(.15,8.25,'sk1',0),(1.5,8.0,'sk1',1),(1.95,6.1,'sk2',1),(2.75,7.0,'sk2',1)): c.M(w,x,z,flip=bool(f),eyes='none',mouth='none' if w=='sk1' else 'frown',armR=-2.15,eR=-.15,fR='fist',handR=jian_(4) if w!='sk2' else dao_(4),armL=.4,eL=-.6,lean=.16,blink=9)
    daojian(c,((800,590,128,.95,0),(1130,590,-128,.95,1),(815,330,62,.80,1),(1120,330,-62,.80,0)))
    H(c,-1.45,6.1,18,3,40,.10); H(c,1.95,6.1,18,3,40,.26); tian(c,'18','131072')
# ---------- 6 元婴排队，绕了大殿好几圈 ----------
@tk(6,0,6,1,'XTD',XTL,[(6,0,R_(-.55,.62,2.35,.15,2.35,8.0,720),4.2)])
def _(c):
    N=46; P=[]
    for i in range(N): u=i/N; a=-1.15+u*15.; q=3.1-.5*u; P.append((q*math.sin(a)+.25,1.55+4.6*u,10.4-q*math.cos(a),i))
    for x,y,z,i in sorted(P,key=lambda p:-p[2]): i>0 and hun(c,('lh1','xg','lh2','lh3')[i%4],x,y,z,.46,'q%d'%(i%4),x>0,.95,h=420,eyes=('open','happy','open','happy')[i%4],mouth=('flat','smile')[i%2],rig=dict(sR=-.5,eR=-.4,sL=.3,eL=-.4))
    Z(c,-1.05,5.2,eyes='wide',mouth='frown',look=(5,-6),armR=-2.0,eR=-1.0,armL=2.0,eL=1.0,lean=-.22,sweat=True,hy=6)
    hun(c,'lh1',.62,1.05,4.95,.95,'da',True,.97,rot=.30,h=720,eyes='happy',mouth='smile',rig=dict(sR=-1.75,eR=-.05,sL=-1.4,eL=0,lean=.2))
    hao(c,.70,2.72,4.95,'104万',3,54); tian(c,'21','104万')
# ---------- 7 满城的人漫过来 ----------
RS7=('shusheng','yatou','laotou','fen','dz1','chan','lv','dz2','diao','man','tz','wan2')
@tk(7,0,7,1,'CM',CML,[(7,0,R_(.30,.70,1.35,.0,1.72,7.,760),3.2)])
def _(c):
    r=np.random.RandomState(7)
    for i in range(-22,23): i%2 or ren_(c,RS7[i%12],i*.72,5.55,23.3,'ju%d'%(i%2),h=200,rig=dict(sR=-2.6,eR=-.2,sL=2.6,eL=.2),**HAPPY)
    for j in range(19,-1,-1):
        z=5.9+j*.80; W=int(5+j*1.5)
        for i in range(-W,W+1):
            x=i*(.66+.012*j)+.33*(j%2)+r.uniform(-.12,.12); q=r.randint(3); w=RS7[r.randint(12)]; y=(.0 if j<3 else .10*abs(S_(i*2.1+j)))
            ren_(c,w,x,y,z+r.uniform(-.2,.2),'p%d'%q,flip=x>0,h=300 if j<4 else 220,rig=(dict(sR=-1.6,eR=-.1,sL=-1.3,eL=0,lean=.14),dict(sR=-2.6,eR=-.2,sL=2.5,eL=.2,lean=.08),dict(sR=-1.9,eR=-.5,sL=.6,eL=-.6,lean=.18))[q],**HAPPY)
    Z(c,-.05,4.0,eyes='wide',mouth='frown',look=(-6,0),sweat=True,armR=-2.0,eR=-1.2,fR='fist',armL=1.7,eL=1.3,fL='fist',lean=.22,walk=True,hy=4)
    c.F(lambda F,J:[puff(F,J,-.5-.3*i+(.9 if i%2 else 0),4.1+.2*i,.4,-1,8,1.,5+i) for i in range(4)])
    for x,z in((-1.6,6.0),(1.35,6.1),(3.2,6.8),(-3.3,6.8)): hao(c,x,2.15,z,'1677万',3,44)
    tian(c,'25','1677万')
# ---------- 8 雷像伞一样绕着你散开 ----------
@tk(8,0,8,1,'LJ',LJL,[(8,0,R_(.35,.42,3.15,-.05,2.55,6.6,700),3.6)])
def _(c):
    storm(c,(),.30)
    Z(c,-.10,6.0,eyes='wide',mouth='frown',look=(0,-8),armR=-2.35,eR=-.25,fR='palm',armL=2.35,eL=.25,fL='palm',lean=-.06)
    def f(F,J):
        r=np.random.RandomState(12)
        for b,(a,sp) in enumerate(((-1.35,4.8),(1.30,4.9),(-.85,4.2),(.80,4.0),(-1.9,5.2),(1.85,5.2),(-.35,3.2),(.30,3.0))):
            P=[]; sg=1 if a>0 else -1
            for q in np.linspace(0,1,14): P.append((-.1+a*1.9*(1-q)**1.5+a*.42*q+r.uniform(-.11,.11),7.6-(4.35+.10*abs(a))*q,6.2))
            for q in np.linspace(.06,1,18): P.append((-.1+a*.42+sg*sp*.72*q**.9,3.20-.20*abs(a)+.10*S_(q*3.14)-(2.6-.7*abs(a))*q*q+r.uniform(-.09,.09),6.2-.3*q))
            Q=[J(*p)[0] for p in P]; k=J(0,1,6.2)[1]; m=(.62 if b<2 else .42)*(1.-.25*(b>5))
            for w,col,al in((.46,(255,170,140),.30),(.21,(255,215,175),.62),(.085,(255,250,238),1.)): F.rib(Q,k*w*m,col,al,True,ta=.02,tb=.30)
            for i0 in(6,11,20,26):
                p=np.array(P[i0]); B_=[p]
                for _ in range(6): p=p+[sg*r.uniform(.05,.24),r.uniform(-.22,.08),0]; B_.append(p)
                F.rib([J(*q)[0] for q in B_],k*.034,(255,240,220),.9,True,ta=.05,tb=.6)
        F.glow(*J(-.1,3.2,6.2)[0],J(0,1,6.2)[1]*1.7,(255,215,175),.55)
    c.F(f); dutch(c,5,1.10); tian(c,'31','10.7亿')
# ---------- 9 韩立飞身扑进传送阵 ----------
@tk(9,0,9,1,'CSZ',CSL,[(9,0,R_(-.60,.92,3.35,.45,1.38,8.,840),4.6)])
def _(c):
    zgx(c,.9,.42)
    A(c,'hl2',-1.05,7.3,y=1.32,rear=False,rot=-1.12,snap=1,contact=0,eyes='wide',mouth='frown',look=(3,0),sweat=True,armR=-2.75,eR=-.1,fR='palm',armL=2.6,eL=.1,fL='palm',handL=n_(yujian,'yj'),lean=.1)
    Z(c,-1.95,5.0,eyes='wide',mouth='flat',look=(6,-2),armR=-1.85,eR=-.05,fR='palm',armL=.7,eL=.6,lean=.22)
    speed(c,.8); hao(c,.30,2.75,7.3,'1',2,64); tian(c,'32','21亿')
import leng
leng.TOTAL=kit.TOTAL=kit.SH[-1]['t1']
if __name__=='__main__': run(sys.modules[__name__])
