# -*- coding: utf-8 -*-
"""好感修仙 第一集 分镜。python3 film.py n | at 文件 秒… | grid 文件 起 止 隔 | one 文件 秒 | seg 起帧 止帧 前缀"""
from setsyr import *
import lib6,kit,world,xzl,soft,real
from scipy.interpolate import PchipInterpolator
_p6=lib6.prep
def prepx(S): _p6(S); tian7(S); S['cush']=(bake('cush',120,52,cushion,2),.95,.41)
lib6.prep=prepx; lib6.SETS6=SETSX
def figim(who,h,**o): # 小人单独一张图
    q=dict(armR=-.25,armL=.12);q.update(o);a,b=q.pop('armR'),q.pop('armL');p=dict(people.LOOK.get(who,{}),**q);p['rig']=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=a+.15,eR=-.3,sL=b+.1,eL=-.3,iR=a,iL=b,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0)
    t=soft.image(who,p,12.,0,1.,0,((.5,.6,.6),(.66,.66,.64),(.28,.30,.32),(.2,.2,.2)),2.4);k=h/300/2.4*1.0;return cv2.resize(t,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
def dark(c,a,x=0.,z=5.6): a>.01 and c.post(lambda V:_dk(V,a))
_DV=[None]
def _dk(V,a):
    if _DV[0] is None: yy,xx=np.mgrid[0:270,0:480].astype(np.float32); _DV[0]=cv2.resize(np.clip(((xx-240)/290)**2+((yy-150)/170)**2,0,1),(1920,1080))
    V.out[:]=(V.out*(1-a*(.35+.65*_DV[0]))[...,None]).astype(np.uint8)
def flash(c,a,col=(225,245,255)): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,col),a,0)))
def jolt(c,t0,amp,k=8.):
    s=c.T-t0; 0<=s<.6 and c.post(lambda V:shake(V,amp*math.exp(-s*k),c.T))
def shake(V,a,t): n=int(t*25); V.out[:]=cv2.warpAffine(V.out,np.float32([[1,0,a*math.sin(n*2.4)],[0,1,a*.8*math.sin(n*3.1+1)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)
class KP: # 飞行路线：绝对时间的关键点
    def __init__(s,*k): s.t=[a[0] for a in k]; s.f=PchipInterpolator(s.t,np.array([a[1:] for a in k],float),axis=0)
    def __call__(s,t): return s.f(min(s.t[-1],max(s.t[0],t)))
def gtrail(F,J,f,t,n=18,dt=.014,w=.15,a=.85): P=[J(*f(t-j*dt)[:3])[0] for j in range(n,-1,-1)]; k=J(*f(t)[:3])[1]; F.rib(P,k*w,(84,150,40),.72*a,False,ta=.95,tb=.05); F.rib(P,k*w*.42,(190,245,205),.95*a,False,ta=.95,tb=.05)
def ball(F,J,f,t,r=.16): # 火弹
    P=[J(*f(t-j*.016)[:3])[0] for j in range(18,-1,-1)]; p,k=J(*f(t)[:3]); F.rib(P,k*r*1.9,(40,110,235),.85,False,ta=.95,tb=.05); F.rib(P,k*r*1.1,(60,190,255),.95,False,ta=.95,tb=.05); F.rib(P,k*r*.45,(200,245,255),1.,False,ta=.95,tb=.05); F.dot(*p,k*r*(1+.1*math.sin(t*40)),(60,170,250),.95,False); F.dot(*p,k*r*.62,(190,240,255),.95,False); F.glow(*p,k*r*4.2,GOLD,.75)
def flames(F,J,x,y,z,t,s=1.,n=9,a=1.):
    for i in range(n): u=(t*1.5+i*.37)%1; b=(i*.73%1-.5)*.30*s; p,k=J(x+b*(1-u*.4),y+.55*s*u,z); F.rib([p+np.array([k*.03*s*math.sin(j*.9+t*9+i),k*.07*s*(4-j)]) for j in range(9)],k*.10*s*(1-u),(40,120,240) if i%2 else (80,200,255),a*(1-u)**.6,False,ta=.5,tb=.6)
NF=lambda P,O,ink,G,E:None
G_=GOLD; RED=(40,30,215); BLUE=(255,210,120); CY=(210,245,150)
def OLD(c,x,z,who='xzl',**o): # 老头：默认笑眯眯，说话时胡子跟着动
    o=dict(dict(eyes='happy',mouth='none',armL=.12),**o)
    if o.get('rear'): o['faceExtra']=NF
    c.M(who,x,z,**o)
def HANQ(c,x,z,**o): c.M('hanq',x,z,**dict(dict(eyes='open',mouth='flat',armR=-.2,armL=.12),**o))
_t={}
def tex(k,f):
    if k not in _t: _t[k]=world.reg(k,f())
    return _t[k]
def GHO(c,x,z,s=6.4,a=1.,y=-.95,hal=True): # 他真正的样子：金身和光轮
    if a<=.01: return
    hal and c.w.bill(tex('halo',xzl.halo),x,z+.1,s*.67,s*.67,c.cam,y=y+s*.165,fl=36,L=(1,0),out=c.out,op=a,key=-.1); c.w.bill(tex('ghost',xzl.ghost),x,z,s,s*340/420,c.cam,y=y,fl=36,L=(1.04,0),out=c.out,op=a,key=-.2)
def POR(c,z=9.35,y=-.35,s=4.5,a=1.,x=0.): # 旋着的青光通道
    if a>.01 and s>.05: c.w.bill(tex('portal',portal),x,z,s,s,c.cam,y=y+(4.5-s)/2,fl=36,L=(1,0),out=c.out,op=a,key=-.2,rot=-c.t*.9,piv=(0,s/2))
def _ftex(k,n=20): # 一簇会动的火，画成牌子，人能挡在它前面
    t=k/12.5;W_,H_=300,420;im=np.zeros((H_,W_,3),np.float32);a=np.zeros((H_,W_),np.float32)
    for lay,(col,sz) in enumerate((((30,95,235),1.),((60,165,255),.74),((150,232,255),.46))):
        m=np.zeros((H_,W_),np.uint8)
        for i in range(n):
            T_=n/12.5*1.6;u=((t/1.6+i*.6180339)%1);b=(i*.7548%1-.5)*2;x=W_/2+b*78*sz*(1-u*.75);y=H_-30-(40+250*sz*(1-abs(b)*.45))*u;r=(1-u)**.8*46*sz*(1-abs(b)*.35)+3;w=.30*math.sin(6.2832*(t/1.6*2+i*.37))
            P=[(x+r*math.sin(q)*(1-.0*math.cos(q))+w*r*max(0,-math.cos(q)+.2),y-r*(1.9*math.cos(q) if math.cos(q)>0 else math.cos(q))) for q in np.linspace(0,6.2832,26)];cv2.fillPoly(m,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4)
        q=cv2.GaussianBlur(m,(0,0),(9,6,5)[lay]).astype(np.float32)/255;q=q[...,None];im=im*(1-q)+np.array(col,np.float32)*q;a=np.maximum(a,q[...,0]*(.88 if lay==0 else 1))
    return np.dstack([im,a*255]).clip(0,255).astype(np.uint8)
def fire(c,x,y,z,s=1.,a=1.,n=11):
    k=int((c.T+x)*25)//2%20
    if a>.02: c.w.bill(tex('fire%d'%k,lambda:_ftex(k)),x,z,.62*s,.87*s,c.cam,y=y-.06*s,fl=36,out=c.out,L=(1.,0),op=min(.97,a),key=-.05); c.F(lambda F,J:F.glow(*J(x,y+.3*s,z)[0],J(x,y,z)[1]*.7*s,G_,.28*a))
def BF(c,k=1.): fire(c,-2.55,.10,6.42,1.25); c.F(lambda F,J:[F.dot(*J(-2.55+.25*math.sin(i*2.3+c.t),.7+1.5*((c.t*.5+i*.19)%1),6.4)[0],J(0,1,6.4)[1]*.016,AMB,.9*(1-((c.t*.5+i*.19)%1)),False) for i in range(7)])
_cd={}
def card(c,fn,a,x,y,w=700,r=0.,gray=0.): # 回想：一张旧照片似的小画面
    if a<=.01 or not os.path.exists(fn): return
    k=(fn,w,r,gray)
    if k not in _cd:
        im=cv2.imread(fn); h=int(w*im.shape[0]/im.shape[1]); im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); g=im.mean(2,keepdims=True)*np.array([.86,.98,1.08],np.float32); m=.35+.4*gray; im=np.clip(im*(1-m)+g*m,0,255); b=16; q=np.zeros((h+2*b+60,w+2*b+60,4),np.float32); q[36:36+h+2*b,36:36+w+2*b]=(20,18,16,120); q[...,:]=cv2.GaussianBlur(q,(0,0),9); q[22:22+h+2*b,22:22+w+2*b]=(214,236,246,255); q[22+b:22+b+h,22+b:22+b+w,:3]=im; H_,W_=q.shape[:2]; M=cv2.getRotationMatrix2D((W_/2,H_/2),r,1.); q[...,:3]*=q[...,3:]/255; _cd[k]=cv2.warpAffine(q,M,(W_,H_),flags=cv2.INTER_LINEAR).astype(np.uint8)
    im=_cd[k]; c.post(lambda V:ov(V,im,x,y+30*(1-a),a))
def bolt(F,J,x,z,t,a=1.,n=5,h=1.6,col=BLUE): # 身上乱窜的电
    s=np.random.RandomState(int(t*14)); k=J(x,1,z)[1]
    for i in range(n): y0=s.uniform(.1,h); P=[J(x+s.uniform(-.42,.42),y0+s.uniform(-.3,.3),z-.1)[0] for _ in range(5)]; F.rib(P,k*.035,col,a,False,ta=.3,tb=.3); F.rib(P,k*.014,(255,255,250),a,False,ta=.3,tb=.3)
def fu(ch='#c4332a'): return hold_fu
def hold_fu(P,O,ink,G,E): P('M-9 38L13 36L16 70L-7 72Z','#d9e0b0',ink,1.6); P('M2 43q8 6 0 12q-7 6 4 11',None,'#5a2a8a',2.4)
def shake_(c,b,f0,f1,a=.10,w=11): return a*math.sin(c.t*w)*has(c,b,f0,f1)
for k_,b_ in (('han','#7a4a22'),('dizi','#7a4a22'),('meng','#a03c28'),('jie','#2f8a7c'),('shou','#2f5f8a')): people.CAST[k_].update(cloth='#d29a32',light='#e6b855',belt=b_,tie=b_)

# ================= 好感修仙 第一集 · 定妆 =================
import hgset
TJN=dict(QJN)  # real.py 会认这个名字
def L_(n,base): d=dict(base);real.NAME[id(d)]=n;return d
PUZL=L_('PUZ',KZL);YUAL=L_('YUA',QJN);FANL=L_('FAN',KZL);PAIL=L_('PAI',QJD);PADL=L_('PAD',QJD);YUQL=L_('YUQ',QJN);MENL=L_('MEN',DAY);WUZL=L_('WUZ',KZL);FADL=L_('FAD',KZL);LIAL=L_('LIA',KZL);YUHL=L_('YUH',QJN);YUDL=L_('YUD',DAY)
CA,LO=people.CAST,people.LOOK
CA['ni']=dict(cloth='#d8512c',light='#f3e3bd',belt='#33506b',hair='#24262d',tie='#33506b')      # 你：柿红短褂、米白袖子、蓝布带
CA['zhou']=dict(cloth='#5f4a68',light='#84698c',belt='#2f2536',hair='#aaa39a',tie='#7a4528')    # 周福生：旧紫袍、麻布围裙、软尺
CA['zhou1']=dict(cloth='#e4dcc8',light='#f4eee0',belt='#8f836b',hair='#aaa39a',tie='#7a4528')   # 夜里披单衣
CA['lcq']=dict(cloth='#2f9c93',light='#d9f1ea',belt='#f4f1e4',hair='#20262f',tie='#f4f1e4')     # 陆长青：青衣白袖
def nif(P,O,ink,G,E): # 额前碎发，头顶翘一撮
    h=CA['ni']['hair'];P('M-29 -20Q-24 -34 -4 -37Q20 -39 37 -23L33 -9Q29 -14 27 -20Q24 -10 17 -8Q15 -15 14 -21Q9 -9 0 -8Q0 -15 1 -21Q-7 -11 -16 -9Q-15 -16 -14 -21Q-20 -14 -27 -10Q-30 -14 -29 -20Z',h,None);P('M-20 -27Q-8 -33 8 -33',None,'#7f8894',1.4,.7);P('M12 -36Q12 -52 28 -55Q20 -47 24 -34Z',h,None);P('M4 -37Q0 -50 9 -57Q8 -47 14 -37Z',h,None)
def nib(P,O,ink,G,E): # 补丁和一串铜板
    P('M8 -57l11 1l-1 11l-10 -1Z','#7fa3b4',None);P('M10 -54.5h6.5M10 -48.5h5.5',None,'#f3e3bd',1,.9);P('M-13 -63V-44',None,'#8a5a34',1.6);[(O(-13+.8*(i%2),-55+4.4*i,3.6,3.4,'#e2a83a'),P(f'M{-14.1+.8*(i%2)} {-56.1+4.4*i}h2.2v2.2h-2.2Z','#7a4a1a')) for i in range(4)]
def zhf(P,O,ink,G,E): # 长寿眉、瘦下去的腮、八字胡、一把山羊胡
    P('M-7 18Q-3 24 -5 31M33 18Q29 24 31 31',None,'#c79a78',1.6,.75);P('M-9 -20q14 -4 30 0M-5 -26q12 -3 24 0',None,'#d2ab8a',1.2,.7);P('M-9 11q5 3.4 11 .4M20 11.4q5 3 11 -.4',None,'#cfa582',1.3,.7)
    P('M0 27Q13 33 27 27Q26 45 20.5 59Q17 69 13 78Q8 67 4 57Q0 44 0 27Z','#a8977c',None);P('M3.4 28Q13 32 23.6 28Q22.5 44 17.6 56Q15.5 64 13 71Q10 62 7.4 54Q3.6 42 3.4 28Z','#fffaf0',None);P('M9 36Q9 48 12 60M17 36Q17.5 47 14.6 58',None,'#d6c8ac',1.4)
    P('M13 13Q3 11.5 -6 21Q-12 30 -13 42Q-5 33 3 27Q9 24 13 21Q18 24 24 27Q32 32 39 41Q38 29 32 21Q23 11.5 13 13Z','#a8977c',None);P('M13 15Q4 14 -4 22.5Q-9 29 -10 37Q-5 30 2 25Q8 22 13 19Q19 22 25 25Q31 29 36 36Q35 28.5 30 22.5Q22 14 13 15Z','#fffaf0',None)
    P('M-16 -5Q-8 -18.5 7 -10Q-3 -8 -7.5 -3Q-12 4 -14.5 17Q-21.5 4 -16 -5ZM41 -5Q33 -18.5 18 -10Q28 -8 32.5 -3Q37 4 39.5 17Q46.5 4 41 -5Z','#d9c9a8',None);P('M-14 -5Q-7 -16 5 -9.6Q-4 -9 -9 -4Q-13.6 3 -15 12Q-19 3 -14 -5ZM39 -5Q32 -16 20 -9.6Q29 -9 34 -4Q38.6 3 40 12Q44 3 39 -5Z','#fffaf0',None)
def zha(P,O,ink,G,E): # 围裙、挂脖子上的软尺
    P('M-15 -64L17 -64L22 -42Q0 -36 -21 -42Z','#dcc9a0',None);P('M-15 -64L17 -64L17.6 -60L-15.8 -60Z','#c2aa7c',None);P('M-7 -56h15v10h-15Z','#cdb78a',None);P('M-7 -56h15',None,'#a98f60',1.2)
def zht(P,O,ink,G,E):
    for x,l in ((-13,42),(12,33)): P(f'M{x} -97L{x+1} {-97+l}',None,'#f0c440',5.2);[P(f'M{x-2} {-93+4.6*i}h3',None,'#6a4a1a',1) for i in range(int(l/4.8))]
def lcf(P,O,ink,G,E): # 剑眉、两缕鬓发
    h=CA['lcq']['hair'];P('M-31 -20Q-25 -36 0 -37Q24 -37 37 -22Q28 -24 20 -30Q8 -20 -10 -20Q-20 -20 -31 -20Z',h,None);P('M-30 -22Q-37 0 -31 26Q-29 34 -33 42Q-24 34 -25 20Q-26 0 -22 -20ZM36 -24Q43 -4 39 18Q38 28 41 36Q33 28 34 14Q35 -4 31 -22Z',h,None)
def lcb(P,O,ink,G,E): h=CA['lcq']['hair'];P('M-34 -140Q-58 -110 -50 -70Q-46 -52 -52 -38Q-34 -46 -30 -66Q-26 -90 -14 -104Z',h,None);P('M-40 -118Q-48 -92 -42 -66',None,'#5f7084',1.6,.6)
LO['ni']=dict(faceExtra=nif,beltItems=nib);LO['zhou']=dict(faceExtra=zhf,front=lambda *a:(zht(*a)),beltItems=zha);LO['zhou1']=dict(faceExtra=zhf);LO['lcq']=dict(faceExtra=lcf,back=lcb)
def bowl_(P,O,ink,G,E,legs=0): # 捧着的大碗
    G('translate(1 38) rotate(8)')
    if legs: [P(d,'#d8873a',None) for d in ('M-10 -8Q-22 -16 -20 -26Q-14 -34 -4 -26Q2 -18 2 -8Z','M8 -8Q4 -20 12 -28Q24 -32 26 -20Q24 -12 16 -6Z')];P('M-17 -28L-25 -40M21 -27L30 -38',None,'#fbf3e0',4.4);[O(x,y,3.4,3.,'#fbf3e0') for x,y in ((-27,-41),(-23.5,-43),(29,-41),(32.5,-38))];P('M-15 -26Q-10 -30 -5 -24M13 -25Q18 -28 22 -22',None,'#f3b766',1.8,.9)
    P('M-15 -6Q-8 -15 1 -12Q10 -16 17 -6Z','#fffdf4',None);P('M-20 -7H22Q20 8 8 13H-6Q-18 8 -20 -7Z','#f3f1e6',None);P('M-18.6 -2H20.6L19 2.4H-17Z','#3f74a8',None);P('M-7 13h16v3h-16Z','#d9d3c0',None);E()
def bowlR(P,O,ink,G,E): bowl_(P,O,ink,G,E)
def bowlL(P,O,ink,G,E): bowl_(P,O,ink,G,E,1)
def chop(P,O,ink,G,E): P('M-6 40L30 16M-5 45L31 22',None,'#7a3f22',2.2)
def neck(P,O,ink,G,E): P('M-6 42L26 18M-5 47L27 23',None,'#7a3f22',2.2);P('M20 24Q30 14 42 14Q50 16 48 22Q38 22 30 31Q22 34 20 24Z','#d8873a',None);[P(f'M{27+5*i} {16-.6*i}l2 8',None,'#a85a1e',1.2,.7) for i in range(4)]
def pipe_(P,O,ink,G,E): P('M-14 34L26 60',None,'#6a3a22',3.6);P('M-18 31.5L-12 35.4',None,'#d8a848',4);P('M22 52q9 -4 12 4q0 9 -9 9q-6 -3 -3 -13Z','#d8a848',None);O(29,54,4.6,2.4,'#ff7a30')
def fing2(P,O,ink,G,E): P('M-2 46L-4 58M4 46L5 58',None,'#fffdf4',5.4)
def cloth_(P,O,ink,G,E): P('M-10 40Q0 34 12 40Q16 52 10 62Q2 58 -4 64Q-14 54 -10 40Z','#dfe8ee',None);P('M-3 44Q-1 52 -4 60M6 43Q8 51 5 58',None,'#a9bcc8',1.4)
def jianr(P,O,ink,G,E): P('M-3 40h8v3h-8Z','#f4f1e4',None);P('M1 24L1 40',None,'#f4f1e4',5);P('M-7 47h17v4.4h-17Z','#dca63c',None);P('M-2.6 51.4H5L4 104L1.2 114L-1.6 104Z','#eaf6ff',None);P('M1.2 52V110',None,'#a9c4d4',1.2)
def sheath(P,O,ink,G,E): G('translate(0 43) rotate(-62)');P('M-4 -14H5L4 62L.5 66L-3 62Z','#23485a',None);P('M-4.4 -14H5.4V-7H-4.4Z','#dca63c',None);P('M-3.6 8H4.6V12H-3.6Z','#dca63c',None);E()
def coat(P,O,ink,G,E): # 那件厚衣裳
    G('translate(2 44) rotate(52) translate(6 0)');P('M-24 0Q0 -9 24 0L35 30L23 35L20 22L22 60Q0 67 -22 60L-20 22L-23 35L-35 30Z','#a8324a',None);P('M-24 0L-35 30L-23 35L-18 14Z','#8a2438',None);P('M24 0L35 30L23 35L18 14Z','#8a2438',None);P('M-10 -4Q0 6 10 -4L6 12L2 61H-3L-6 12Z','#fbf1da',None);P('M-22 57Q0 64 22 57V64Q0 71 -22 64ZM-37 28L-22 34L-24 40L-39 34ZM37 28L22 34L24 40L39 34Z','#fbf1da',None);[P(f'M{a} {y}q5 3 9 0',None,'#c85a6c',1.3,.7) for a,y in ((-16,20),(-15,34),(-15,48),(8,20),(8,34),(8,48))];E()
def bao(P,O,ink,G,E): P('M-20 -96Q-50 -100 -52 -76Q-50 -58 -26 -62Q-14 -74 -20 -96Z','#c9974e',None);P('M-46 -84Q-34 -74 -22 -78',None,'#8f6428',2);P('M-34 -98Q-44 -112 -30 -112Q-28 -104 -24 -98Z','#b5823c',None)
def tag(c,who,n,x,y,z,hot=0,s=1.): # 只有你看得见的那行小字
    X,Y=proj(c.cam,x,y,z)[:2]
    def d(g):
        k='#ff4a30' if hot else '#ffd75a';f=f'{SF} font-size="44" stroke="#1c1512" stroke-width="9" stroke-linejoin="round" paint-order="stroke"';a=f'【{who}，好感度';g.add(f'<text x="390" y="78" text-anchor="middle" {f} fill="#fffaf0">{a}<tspan font-size="{66 if hot else 52}" fill="{k}">{n}</tspan>】</text>')
    im=pic(('tag',who,n,hot),780,110,d,1.);c.post(lambda V:ov(V,im,min(1910-im.shape[1],max(10,X-im.shape[1]/2)),max(8,Y-im.shape[0]),1.))
def RB(c,k,n,x,z,size=1.,y=0.,sh=1): # 立体黑边小人：xin/koutu.sh 抠好的牌子，k 是哪场戏
    f=lambda:cv2.imread(f'A{k}_{n}.png',-1);H_=1080/390*size;W_=600/390*size;y0=.405*size
    if sh: real.blob(c,x,y,z,size*.85)
    c.w.bill(tex(f'A{k}{n}',f),x,z,W_,H_,c.cam,y=y-y0,ground=y,fl=1,L=(1,0),out=c.out);c.out[-1][-3]=c.out[-2][-3]=36

# ================= 开头样片 14.6 秒：动作牌子在 dz/，每 1/25 秒一张 =================
def RD(c,w,x,z,size=1.,y=0.,sh=1,sx=1.,sy=1.,gy=None):
    n=int(round(c.T*25));lo,hi=RNG[w];n=max(lo,min(hi,n))
    if not os.path.exists(f'dz/{w}{n:04d}.png'): n=min((abs(int(f[1:5])-n),int(f[1:5])) for f in os.listdir('dz') if f[0]==w)[1]
    H_=1080/390*size*sy;W_=468/390*size*sx;y0=.405*size*sy;g=y if gy is None else gy
    if sh: real.blob(c,x,g,z,size*.85*max(.25,1-(y-g)*.25))
    c.w.bill(world.live(('dz',w,n),lambda:cv2.imread(f'dz/{w}{n:04d}.png',-1)),x,z,W_,H_,c.cam,y=y-y0,ground=g,fl=1,ax=.6 if w=='i' else .5,L=(1,0),out=c.out);c.out[-1][-3]=c.out[-2][-3]=36
RNG=dict(a=(0,54),b=(55,139),c=(55,139),d=(55,139),f=(55,139),e=(140,171),g=(172,246),h=(172,246),i=(247,364),j=(247,364))
def tg(c,who,n,x,y,z,hot=0,t0=0.,k=.35,fi=1): # 会弹一下的小字
    s=c.T-t0
    if s<0: return
    X,Y=proj(c.cam,x,y,z)[:2]
    def d(g):
        kc='#ff4a30' if hot else '#ffd75a';f=f'{SF} font-size="44" stroke="#1c1512" stroke-width="9" stroke-linejoin="round" paint-order="stroke"';g.add(f'<text x="390" y="78" text-anchor="middle" {f} fill="#fffaf0">【{who}，好感度<tspan font-size="{66 if hot else 52}" fill="{kc}">{n}</tspan>】</text>')
    im=pic(('tg',who,n,hot),780,110,d,1.);v=1+k*math.exp(-s*9)*math.cos(s*22);im=cv2.resize(im,None,fx=v,fy=v,interpolation=cv2.INTER_LINEAR) if abs(v-1)>.01 else im
    c.post(lambda V:ov(V,im,min(1910-im.shape[1],max(10,X-im.shape[1]/2)),max(8,Y-im.shape[0]),min(1,s*12) if fi else 1.))
def up1(c,x,y,z,t0,dx=0): # 冒上去的 +1
    s=c.T-t0
    if 0<=s<.38:
        X,Y=proj(c.cam,x,y,z)[:2];X+=dx;Y+=8-64*(1-(1-s/.38)**2);im=pic(('up1',),120,80,lambda g:g.add(f'<text x="60" y="58" text-anchor="middle" {SF} font-size="50" stroke="#1c1512" stroke-width="8" stroke-linejoin="round" paint-order="stroke" fill="#ffd75a">＋1</text>'),1.);c.post(lambda V:ov(V,im,X-60,Y-60,1-(s/.38)**3))
TICK=(3.5,3.9,4.3,4.7,5.1)
@tk(0,0,0,1,'MEN',MENL,[(0,0,R_(-2.75,1.05,-.05,-3.02,2.75,3.9,1180),5),(0,.23,R_(-2.75,1.05,-.05,-3.02,1.12,3.9,1180),5),(0,.36,R_(-2.75,1.10,.0,-3.03,1.12,3.9,1180),5),(0,1,R_(-2.85,1.22,.55,-3.05,1.18,3.9,1180),5)])
def _(c): # 从天上掉下来
    t=c.T;u=min(1,t/.50);y=4.4*(1-u*u) if t<.5 else 0.;s=t-.5;q=0 if s<0 else math.exp(-s*11)*math.cos(s*26)
    RD(c,'c',-6.55,7.62,1.0,0,0)
    RD(c,'a',-3.05,3.9,1.02,y,1,1+.16*q,1-.20*q,0.)
    def g(F,J):
        a=max(0,1-t/.95)
        if a>0:
            p0,k=J(-3.05,6.2,4.0);p1,_k=J(-3.05,0,4.0);P=[p0+(p1-p0)*v for v in np.linspace(0,1,8)];F.rib(P,k*.95,(255,236,190),.34*a,False,ta=.98,tb=.98);F.rib(P,k*.42,(255,248,226),.55*a,False,ta=.98,tb=.98);F.glow(*J(-3.05,max(.3,y+.8),4.0)[0],k*1.5,(255,240,200),.55*a)
        if t<.5: [F.rib([J(-3.05+dx,y+1.7+l*.1,3.95)[0],J(-3.05+dx,y+2.6+l*.2,3.95)[0]],J(0,1,3.95)[1]*.02,(255,255,250),.75,False,ta=.4,tb=.9) for l,dx in enumerate((-.42,-.22,.05,.26,.45))]
        for d_ in (-1,1): real.puff(F,J,-3.05+.12*d_,3.75,s/.95,d_,11,1.25,3+d_)
    c.F(g);flash(c,max(0,1-t/.16)*.9,(255,252,240));jolt(c,.5,15.,7.)
@tk(1,0,1,1,'MEN',MENL,[(1,0,R_(-3.1,1.45,-.75,-3.15,1.45,6,1270),5),(1,1,R_(-3.12,1.42,-.25,-3.17,1.45,6,1270),5)])
def _(c): # 见过你的人，每天涨一点
    t=c.T;n=1+sum(t>=q for q in TICK);last=max([q for q in TICK if t>=q],default=None)
    RD(c,'c',-6.55,7.62,1.0,0,0);RD(c,'d',-4.75,5.6);RD(c,'f',-1.15,5.5);RD(c,'b',-3.05,3.9,1.02)
    for who,x,y,z,t0 in (('烧饼大娘',-6.55,1.90,7.62,2.30),('路过的年轻人',-4.45,2.42,5.6,2.62),('周福生',-1.15,1.85,5.5,2.94)): tg(c,who,n,x,y,z,0,last or t0,.22 if last else .35,last is None);[up1(c,x,y,z,q,22*(len(who)+6)+88) for q in TICK]
    for q in TICK: dark(c,.55*max(0,1-abs(t-q+.05)/.13)) # 一天一天过去：天色闪一下
@tk(2,0,2,1,'MEN',MENL,[(2,0,R_(-6.35,1.42,4.35,-6.52,1.52,7.6,1420),3),(2,1,R_(-6.40,1.42,4.62,-6.54,1.50,7.6,1420),3)])
def _(c): # 一百点满
    t=c.T;u=ease((t-5.65)/.62);n=int(round(7+93*u));RD(c,'e',-6.55,7.62,1.0,0,0);hot=n>=100
    tg(c,'烧饼大娘',n,-6.55,1.98,7.62,hot,6.27 if hot else 5.0,.5,0)
    s=t-6.27
    if s>0: c.F(lambda F,J:[F.dot(*(J(-6.55+(.35+.9*(1-math.exp(-s*4)))*math.cos(a),1.72+(.2+.55*(1-math.exp(-s*4)))*math.sin(a)-.4*s*s,7.3)[0]),J(0,1,7.3)[1]*.018,(90,200,255),max(0,1-s/.6),False) for a in np.linspace(0,6.28,17)[:-1]])
@tk(3,0,3,1,'FAN',FANL,[(3,0,R_(.0,1.56,.95,.0,1.16,4.5,1400),5),(3,1,R_(-.10,1.52,1.42,-.12,1.18,4.5,1400),5)])
def _(c): # 吃喝不愁
    RD(c,'g',-.70,4.92,1.05,0,0);RD(c,'h',.76,4.92,1.05,0,0)
    c.F(lambda F,J:[F.soft(*J(-.10+.07*i+.05*math.sin(c.t*1.3+i*2),1.06+(.13*(i%4)+.03*i+.22*c.t)%.62,4.3)[0],J(0,1,4.3)[1]*(.05+.014*i),(236,240,244),.17) for i in range(6)])
@tk(4,0,4,1,'PUZ',PUZL,[(4,0,R_(.42,1.72,.35,.98,1.30,2.75,1160),3),(4,.44,R_(.40,1.74,.45,.96,1.30,2.75,1160),3),(4,.64,R_(.04,2.34,-.42,.06,.86,2.75,1090),4),(4,1,R_(.02,2.28,-.24,.0,.86,2.75,1090),4)])
def _(c): # 直到有人给你打了口棺材
    t=c.T;RD(c,'j',-1.27,5.2,1.12);X,Y,Z=c.cam[:3];k=.70;x,z=1.20,2.70;real.blob(c,x,0,z,.95);RD(c,'i',X+k*(x-X),Z+k*(z-Z),1.16*k,Y*(1-k),0)
    hot=t>=11.30;tg(c,'周福生',100 if hot else 99,1.0,2.12-.30*(1-ease((t-11.94)/.95)),2.75,hot,11.30 if hot else 9.2,.5,0);dark(c,.42*ease((t-12.75)/1.2))
HD=['第一天|镇上','','第一百天|镇上','第三十天|晚饭','后来|棺材铺'];CN='一二三四五六七八九'
def hudof(t):
    i=next((i for i,s in enumerate(SH) if t<s['t1']-1e-6),len(SH)-1);return '好感修仙 · 第一集|'+(HD[i] or f'第{CN[sum(t>=q for q in TICK)]}天|镇上')
lib6.hudof=hudof; lib6.POPS=[]
kit.SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,(bad,SH[-1]['t1'],TOTAL)
frame=lib6.frame
import os,kit3 # 新动作层；OLD=1 退回老动作，用来做对比
if not os.environ.get('OLD'): kit3.install(lib6,sys.modules[__name__])
things_=lambda:tian(hlthings(hxthings()))
for m_ in (sys.modules[__name__],): m_.puff=real.puff
def _lk(lit,T_): # 灯跟着戏走
    if lit=='DGL': return [float(1-ease((T_-t+.35)/.35)) for t in OUT]+[1.]
    if lit=='QJN': return [float(ease((T_-T(45,.66))/.7))]
    if lit=='CKD': return [float(1-ease((T_-T(11,.62))/.4))]
real.LK[0]=_lk; real.install(sys.modules[__name__])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='mem': pass
    if a=='n': print(len(SH),TOTAL/len(SH),[(s['b'],round(s['t1']-s['t0'],1)) for s in SH])
    if a in('grid','at'):
        I=[]; ts=[float(x) for x in sys.argv[3:]] if a=='at' else list(np.arange(*map(float,sys.argv[3:6])))
        for t in ts: q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{t:.1f}",(560,30),0,.7,(0,0,255),2); I.append(q)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,86])
    if a=='one': cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,93])
    if a=='seg': n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; lib6.TWIN[0]=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p {o}_clean.mp4'.split(),stdin=subprocess.PIPE); film(o+'.mp4',lambda i:frame((n0+i)/25),n1-n0); lib6.TWIN[0].stdin.close(); lib6.TWIN[0].wait()
