# -*- coding: utf-8 -*-
"""人物志·向之礼 整集镜头表。python3 film.py n | at 文件 秒… | grid 文件 起 止 隔 | one 文件 秒 | seg 起帧 止帧 前缀"""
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

TJN=dict(NIGHT,amb=(.92,.80,.70),sun=(.52,.44,.34),sky=sky('#22365c','#7f93b4','#cfdcea',.3,.7),fog=('#7088a6',16,130,.66))
from gg import G,raster
_big={}
def fg(c,who,h,x,y,bl=9,**o): # 过肩：前面虚掉的人
    k=(who,h,bl)
    if k not in _big:
        q=dict(armR=-.1,armL=.1,rear=True,faceExtra=NF); q.update(o); im=figim(who,h,**q); p=bl*4; im=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_CONSTANT); im=cv2.GaussianBlur(im,(0,0),bl).astype(np.float32); im[...,:3]*=.62; _big[k]=im
    im=_big[k]; h_,w_=im.shape[:2]; c.post(lambda V:ov(V,im,x-w_/2+3*math.sin(c.T*1.4),y-h_*.5+3*math.sin(c.T*2.0)))
def speed(c,a=1.,col=(255,255,255),n=90,r0=.62): # 集中线
    def f(V):
        s=np.random.RandomState(int(c.T*12.5)); m=np.zeros((1080,1920),np.uint8)
        for i in range(n): t=s.uniform(0,6.2832); w=s.uniform(.002,.012); r=s.uniform(r0,r0+.25); A,B=1250,1250; P=[(960+A*math.cos(t-w),540+B*math.sin(t-w)),(960+A*math.cos(t+w),540+B*math.sin(t+w)),(960+A*r*math.cos(t),540+B*r*.72*math.sin(t))]; cv2.fillPoly(m,[np.int32(P)],255,cv2.LINE_AA)
        q=m[...,None].astype(np.float32)/255*a; V.out[:]=(V.out*(1-q)+np.array(col,np.float32)*q).astype(np.uint8)
    c.post(f)
def _eyes(mouth=True): # 突然变精细的五官，画在同一颗圆头上，头心(0,0) 半径 560
    g=G(); K='#1c171b'; S='#c79a7c'; D='#a8765a'
    g.p('M6 -70Q46 70 92 118Q30 150 -26 126Q8 60 6 -70Z','#dcb79c',op=.9)
    for n,x in ((-1,-196),(1,236)):
        e=f'M{x-122} 6Q{x-60} -70 {x+16} -76Q{x+84} -66 {x+124} -6Q{x+60} 44 {x-20} 50Q{x-86} 42 {x-122} 6Z'; g.p(f'M{x-150} 70Q{x} 132 {x+150} 60Q{x+40} 100 {x-150} 70Z',S,op=.5); g.p(e,'#fffdf8'); g.clip(e); g.p(f'M{x-140} -90H{x+140}V-26Q{x} -58 {x-140} -16Z','#c4bccb'); X=x+4; g.a(f'<circle cx="{X}" cy="-14" r="58" fill="#2a2024"/><circle cx="{X}" cy="-8" r="47" fill="#4f3a30"/>'); [g.p(f'M{X+22*math.cos(q):.0f} {-8+22*math.sin(q):.0f}L{X+45*math.cos(q):.0f} {-8+45*math.sin(q):.0f}',w=4.5,k='#a9825e') for q in np.linspace(.15,3.,12)]; g.a(f'<circle cx="{X}" cy="-14" r="22" fill="#0c090b"/><ellipse cx="{X+21}" cy="-40" rx="15" ry="19" fill="#fff"/><circle cx="{X-22}" cy="14" r="8" fill="#bfe6f2"/>'); g.end()
        g.ln([(x-134,14),(x-64,-74),(x+16,-84),(x+134,-2)],25,K,.4,.4); [g.ln([(x+n*q,-52+abs(q-100)*.5),(x+n*(q+34),-74+abs(q-100)*.5)],9,K,.05,.9) for q in (92,108,120)]; g.ln([(x-84,44),(x-16,62),(x+72,40)],9,D); g.ln([(x-96,-104),(x,-128),(x+100,-94)],9,D)
        g.ln([(x-n*108,-128),(x-n*10,-186),(x+n*142,-176)],54,K,.4,.85); [g.ln([(x+n*u,-150-u*.06),(x+n*(u+44),-184-u*.05)],6,'#6b5d60') for u in (-60,-24,14,54,90)]
    g.ln([(-10,-150),(4,-112),(-6,-70)],9,D); g.ln([(50,-148),(38,-112),(46,-74)],9,D); g.ln([(30,90),(88,122),(24,140)],14,D,.5,.3); mouth and (g.ln([(-60,258),(34,244),(132,264)],17,K,.25,.25), g.ln([(4,300),(40,306),(80,300)],8,S))
    for x in (-420,400): [g.ln([(x+i*24-40,150+i*4),(x+i*24-62,206+i*4)],6,S) for i in range(5)]
    return raster(g.svg(1300,1000,'translate(650 480)')).astype(np.float32)
def bigface(c,who,t0,mouth=True): # 圆头还是那颗，五官换成精细的
    if ('bf',who) not in _big:
        o=dict(armR=.1,armL=-.1,eyes='none',mouth='none'); p=dict(people.LOOK.get(who,{}),**o); p.pop('beltItems',None); p['rig']=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=.2,eR=-.3,sL=.1,eL=-.3,iR=.1,iL=-.1,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0)
        t=soft.image(who,p,3.,0,1.,0,((.62,.5,.55),(.50,.50,.52),(.42,.46,.50),(.3,.3,.3)),3.4); Z=560/(41*300/185*3.4); t=cv2.resize(t,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC).astype(np.float32); cx,cy=230*3.4*Z,(366-135*300/185)*3.4*Z; e=_eyes(mouth); e[...,:3]*=e[...,3:]/255; X,Y=int(cx-650+14),int(cy-480+20); d=t[Y:Y+1000,X:X+1300]; m=d[...,3:]/255; a=e[...,3:]/255*m; d[...,:3]=d[...,:3]*(1-a)+e[...,:3]*m; yy,xx=np.mgrid[0:t.shape[0],0:t.shape[1]].astype(np.float32); sh=np.clip(((xx-cx)*-.80+(yy-cy)*.60)/560-.34,0,1)[...,None]; t[...,:3]*=1-np.array([.26,.36,.38])*np.clip(sh*22,0,1); _big[('bf',who)]=(t,cx,cy)
    t,cx,cy=_big[('bf',who)]; u=c.T-t0; z=1.0+.32*math.exp(-u*16)+.035*u; h,w=t.shape[:2]
    def f(V):
        q=cv2.GaussianBlur(cv2.resize(V.out,(480,270)),(0,0),9); V.out[:]=cv2.convertScaleAbs(cv2.resize(q,(1920,1080)),alpha=.42); sx=7*math.exp(-u*7)*math.sin(u*90)
        im=cv2.warpAffine(t,np.float32([[z,0,960+sx-z*cx],[0,z,560-z*cy]]),(1920,1080),flags=cv2.INTER_LINEAR); ov(V,im,0,0)
    c.post(f); speed(c,.9)
def gloom(c,a,x0,x1,y1=420): # 黑线：人还笑着，头顶的线先下来
    def f(V):
        k=ease(a); q=cv2.cvtColor(cv2.cvtColor(V.out,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); q=cv2.multiply(q,np.array([.92,.74,.66,0.])); cv2.addWeighted(q,.62*k,V.out,1-.62*k,0,V.out); s=np.random.RandomState(4); m=np.zeros((1080,1920),np.uint8)
        for i in range(34): x=x0+(x1-x0)*(i+.5+s.uniform(-.3,.3))/34; L=y1*s.uniform(.35,1.)*k; w=s.uniform(2,5); cv2.fillPoly(m,[np.int32([[x-w,0],[x+w,0],[x,L]])],255,cv2.LINE_AA)
        q=m[...,None].astype(np.float32)/255*.85; V.out[:]=(V.out*(1-q)+np.array((70,44,30),np.float32)*q).astype(np.uint8)
    c.post(f)
def drop(c,x,y,u,s=1.):
    if u<=0: return
    im=pic('drop',120,170,lambda g:(g.shp(cr('60,8! 96,80 100,118 60,152 20,118 24,80',8,True),'#a9e0f2',0,'#a9e0f2'),g.add('<ellipse cx="44" cy="106" rx="9" ry="22" fill="#fff" opacity=".9"/>')),1.); c.post(lambda V:ov(V,cv2.resize(im,None,fx=s,fy=s),x,y+90*ease(u/1.6),min(1,u*6)))

ZZ=6.0; A,B,D='hanq','dizi','feng'; LZ='xzlg'
def dutch(c,deg,z=1.10): c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,cv2.getRotationMatrix2D((960,540),deg,z),(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)))
def beams(c,a=1.,seed=2): # 斜着打下来的金光，光里有飞尘；四周压暗
    if 'bm' not in _big:
        m=np.zeros((270,480),np.float32); r=np.random.RandomState(seed)
        for x,w,g in ((-40,60,.8),(50,26,.5),(110,74,1.),(215,20,.45),(262,46,.6)): q=np.zeros_like(m); cv2.fillPoly(q,[np.int32([[x,-10],[x+w,-10],[x+w*1.9+210,290],[x+210-w*.3,290]])],1.,cv2.LINE_AA); m=np.maximum(m,q*g)
        yy=np.linspace(1,.25,270)[:,None]; m=cv2.GaussianBlur(m,(0,0),2.4)*yy; _big['bm']=cv2.resize(m,(1920,1080),interpolation=cv2.INTER_CUBIC)[...,None]; yy,xx=np.mgrid[0:270,0:480].astype(np.float32); v=np.clip(1.02-.62*np.clip(((xx-250)/300)**2+((yy-120)/190)**2-.12,0,1),0,1); _big['vg']=cv2.resize(v,(1920,1080))[...,None]
    def f(V):
        g=(.88+.12*math.sin(c.T*2.2))*a; o=V.out.astype(np.float32)*(1-(1-_big['vg']*np.array([.74,.80,.88],np.float32))*a); m=_big['bm']; o+=m*np.array([42,92,128],np.float32)*g; r=np.random.RandomState(9); o=np.clip(o,0,255).astype(np.uint8)
        for i in range(60):
            x=(r.uniform(0,1920)+c.T*r.uniform(8,40))%1920; y=(r.uniform(0,1080)+c.T*r.uniform(-30,12))%1080; k=float(m[int(y),int(x),0]); k>.12 and cv2.circle(o,(int(x*8),int(y*8)),int(8*r.uniform(1.5,4)),(150,225,255),-1,cv2.LINE_AA,3)
        V.out[:]=o
    c.post(f)
def brush(ch,sz=560,col=(26,22,24),seed=0): # 毛笔大字：宋体黑字揉歪、毛边、飞白
    from PIL import Image,ImageDraw,ImageFont
    k=('br',ch,sz)
    if k not in _big:
        n=int(sz*1.35); im=Image.new('L',(n,n),0); ImageDraw.Draw(im).text((n/2,n/2),ch,255,font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',sz,index=2),anchor='mm'); m=np.array(im).astype(np.float32)/255; r=np.random.RandomState(seed+ord(ch)); N=lambda s:cv2.GaussianBlur(r.randn(n,n).astype(np.float32),(0,0),s)*s*3.54
        m=cv2.GaussianBlur(m,(0,0),sz*.012); yy,xx=np.mgrid[0:n,0:n].astype(np.float32); a=sz*.013; X=xx+a*N(sz*.09)+a*.30*N(sz*.014); Y=yy+a*N(sz*.09)+a*.30*N(sz*.014)-(xx-n/2)*.10; m=cv2.remap(m,X,Y,cv2.INTER_LINEAR); d=cv2.resize(r.rand(n,14).astype(np.float32),(n,n),interpolation=cv2.INTER_LINEAR); st=cv2.warpAffine(d,cv2.getRotationMatrix2D((n/2,n/2),-6,1.2),(n,n),borderMode=cv2.BORDER_REFLECT); st=cv2.GaussianBlur(cv2.resize(r.rand(n//3,8).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC),(0,0),1.2); m=np.clip((m-.5)*7+.5,0,1); dry=np.clip((st-.86)*7,0,1)*np.clip((xx/n-.42)*3,0,1); al=np.clip(m*(1-.9*dry),0,1)
        for i in range(16): q=r.uniform(0,6.28); R=sz*r.uniform(.40,.62); p=(int(n/2+R*math.cos(q)),int(n/2+R*math.sin(q))); b=np.zeros((n,n),np.uint8); cv2.circle(b,p,int(sz*r.uniform(.004,.016)),255,-1,cv2.LINE_AA); al=np.maximum(al,b/255.)
        _big[k]=np.dstack([al*col[0],al*col[1],al*col[2],al*255]).astype(np.float32)
    return _big[k]
def slam(im,c,t0,x,y,behind=None): # 大字砸下来
    s=c.T-t0
    if s<0: return
    z=1+1.1*math.exp(-s*20); q=im if z<1.01 else cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR); c.post(lambda V:ov(V,q,x-q.shape[1]/2,y-q.shape[0]/2,min(1,s*14)))
def bodyfig(who,h,rig=None,crop=None,sc=3.2,lt=((.5,.6,.6),(.60,.62,.64),(.30,.36,.42),(.2,.24,.3)),psi=0.,**o): # 单独画一个人，姿势自己定
    k=('bd',who,h,str(rig),str(sorted((a,str(b)) for a,b in o.items())),psi)
    if k not in _big:
        p=dict(people.LOOK.get(who,{}),**o); p['rig']=dict(dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=-.05,eR=-.3,sL=.25,eL=-.2,iR=-.2,iL=.15,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0),**(rig or {})); t=soft.image(who,p,psi,0,1.,0,lt,sc); f=h/300/sc; _big[k]=cv2.resize(t,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC if f>1 else cv2.INTER_AREA)
    return _big[k]
def put_(c,im,h,x,feet,dark_=1.,bl=0,sw=0.): # 按脚的位置贴到镜头前
    k=h/300; q=im
    if bl or dark_<1:
        kk=('pp',id(im),bl)
        if kk not in _big: t=im.astype(np.float32); t=cv2.GaussianBlur(t,(0,0),bl) if bl else t; t[...,:3]*=dark_; _big[kk]=t
        q=_big[kk]
    c.post(lambda V:ov(V,q,x-soft.FX*k+sw*math.sin(c.T*1.6),feet-soft.FY*k+sw*math.sin(c.T*2.1)))
def legs_(c): # 老祖两条腿，像门框一样
    if 'lg' not in _big:
        q=dict(people.LOOK.get(LZ,{}),rear=True,faceExtra=NF,eyes='open',mouth='none'); q['rig']=dict(fA=(-29,0),fB=(29,0),hx=0,hy=2,lean=0,tilt=0,hem=2,sR=-1.9,eR=1.0,sL=1.9,eL=-1.0,iR=-.2,iL=.15,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0)
        sc=3.4; t=soft.image(LZ,q,0,0,1.,0,((.5,.6,.5),(.52,.52,.53),(.24,.28,.32),(.2,.24,.3)),sc); k=5000/300/sc; _big['lg']=cv2.GaussianBlur(cv2.warpAffine(t,np.float32([[k,0,960-soft.FX*sc*k],[0,k,1190-soft.FY*sc*k]]),(1920,1080),flags=cv2.INTER_CUBIC),(0,0),3).astype(np.float32)
    c.post(lambda V:ov(V,_big['lg'],0,0))
def BELT(c): # 装酷特写一：只给腰带和拳头，不给脸
    LAOZU(c,armR=-.35,eR=-.9); beams(c,.85); dutch(c,-7,1.16)
def LAOZU(c,**o): c.M(LZ,0,ZZ,**dict(dict(eyes='half',mouth='none',brow=-.7,look=(3,-3),armR=-2.0,eR=-1.35,armL=.35,tilt=-.06),**o))
def HERO(c): LAOZU(c,mouth='talk' if c.t<1.1 else 'none'); beams(c,1.); dutch(c,6,1.14)
BC=[R_(-.75,.62,4.25,.03,.60,6.0,2150),R_(-.62,.62,4.35,.03,.64,6.0,2230)]; HC=[R_(.95,.30,3.35,-.02,1.28,6.0,1430),R_(.80,.30,3.50,-.02,1.32,6.0,1490)]
@tk(0,0,1,0,'PK',PKN,[(0,0,BC[0],4),(0,1,BC[1],4)])
def _(c): BELT(c)
@tk(1,0,2,0,'PK',PKN,[(1,0,HC[0],4),(1,1,HC[1],4)])
def _(c): HERO(c); flash(c,.5*math.exp(-c.t*16),(190,235,255))
@tk(2,0,3,0,'PK',PKN,[(2,0,R_(0,1.0,2.2,0,.98,6,2050),4),(2,1,R_(0,1.0,2.35,0,1.0,6,2050),4)])
def _(c): # 大字报名号，只拍身子，头不给；前面一个小后脑勺
    for i,(ch,x,y) in enumerate((('化',330,290),('神',360,760),('老',1590,290),('祖',1560,760))): slam(brush(ch,430),c,T(2)+.10+.16*i,x,y)
    im=bodyfig(LZ,1750,dict(sR=.35,eR=-1.5,sL=-.35,eL=1.5,lean=0),eyes='half',mouth='none'); put_(c,im,1750,960,1130,sw=2); fg(c,A,1500,960,1290,bl=5); jolt(c,T(2)+.10,10); jolt(c,T(2)+.58,10)
@tk(3,0,4,0,'PK',PKN,[(3,0,BC[0],4),(3,1,BC[1],4)])
def _(c): BELT(c)
@tk(4,0,5,0,'PK',PKN,[(4,0,HC[0],4),(4,1,HC[1],4)])
def _(c): HERO(c); flash(c,.5*math.exp(-c.t*16),(190,235,255))
@tk(5,0,6,0,'PK',PKN,[(5,0,BC[0],4),(5,1,BC[1],4)])
def _(c): BELT(c)
@tk(6,0,7,0,'PK',PKN,[(6,0,R_(-.30,1.45,3.0,-.55,1.38,6.2,1560),4)])
def _(c): # 打断：脸冲到镜头前喊
    u=c.t; k=1-math.exp(-u*14); LAOZU(c,mouth='none') if 0 else c.M(LZ,.95,ZZ+.5,flip=True,eyes='wide' if u>.12 else 'half',mouth='none',armR=-2.0 if u<.3 else -.4,eR=-1.35 if u<.3 else -.2,armL=.3,lean=-.10*k)
    h=1150+240*k; im=bodyfig(A,1500,dict(sR=-1.5,eR=-.7,sL=1.0,eL=.6,lean=.10),psi=9.,eyes='strain',mouth='grin' if int(u*9)%2 or u>1.7 else 'teeth',brow=1); put_(c,im,1500,520-260*(1-k),1700,sw=9 if u<1.6 else 2); speed(c,.55*min(1,u*8)*(u<1.7),n=60,r0=.80)
@tk(7,0,8,0,'PK',PKN,[(7,0,R_(-.10,.42,2.7,0,.98,6.2,1500),4),(7,1,R_(-.10,.42,2.85,0,1.0,6.2,1520),4)])
def _(c): # 从老祖两条腿中间看三个小的
    m=say(c,(7,.24,.62)); c.M(A,0,ZZ,eyes='half' if c.at(7,.70)>0 else 'open',look=(0,-5),mouth=m,brow=.5,armR=-.9 if c.at(7,.2)>0 else -.2,eR=-.9,tilt=.08); c.M(B,-.95,ZZ+.9,eyes='open',look=(3,-4),mouth='o'); c.M('jie',.95,ZZ+.9,flip=True,eyes='open',look=(3,-4),mouth='flat')
    legs_(c)
@tk(8,0,9,0,'PK',PKN,[(8,0,R_(-1.05,1.5,3.0,-1.05,1.45,6.2,1660),4)])
def _(c): bigface(c,LZ,T(8),mouth=False); flash(c,.55*math.exp(-c.t*22))
J0,J1,J2=16.75,17.15,19.0 # 起跳、出画、摔下来
@tk(9,0,10,0,'PK',PKN,[(9,0,R_(0,1.55,-1.6,0,1.75,7,1240),8)])
def _(c):
    f=c.T; hit=f-J2; wd=f>J0; look=(3,0) if not wd else (0,-6) if hit<-.25 else (3,5)
    for w,x,z in ((A,-1.75,5.9),(B,-2.65,6.7),('jie',-3.35,6.0)): c.M(w,x,z,eyes='open' if hit<0 else 'wide' if hit<.62 else 'blank',look=look,mouth='o' if J0<f<J1+.5 or 0<hit<.6 else 'flat',tilt=-.12 if wd and hit<-.25 else 0)
    if f<J0: k=ease((f-T(9))/.45); OLD(c,.9,ZZ,LZ,flip=True,eyes='half',brow=-.6,hy=15*k,armR=.9*k,armL=.9*k,lean=.16*k)
    elif f<J1+.1: v=(f-J0)/(J1-J0); OLD(c,.9,ZZ,LZ,flip=True,y=6.5*v**1.1,eyes='half',brow=-.6,armR=-2.9,armL=.3,snap=1,contact=0)
    elif hit<0: 
        v=max(0,1+hit/.22); hit>-.22 and OLD(c,.9,ZZ,LZ,y=6.5*(1-v**1.6)+.1,rot=1.2,eyes='strain',armR=-2.4,armL=-2.2,snap=1,contact=0)
    else: b=.35*math.exp(-hit*9)*abs(math.sin(hit*16)); OLD(c,.9,ZZ,LZ,rot=1.36,y=.12+b,eyes='closed',armR=-2.7,armL=-2.4,snap=1,contact=0)
    c.F(lambda F,J:([puff(F,J,.9,ZZ-.1,(f-J0)/.8,d,8,1.1,3) for d in(-1,1)],[puff(F,J,.9+.4*d,ZZ-.15,hit/1.0,d,12,1.9,7) for d in(-1,1)],J0<f<J0+.5 and [F.rib([J(.9+x,.2+h,ZZ)[0] for h in np.linspace(0,5.5*min(1,(f-J0)*5),6)],J(0,1,ZZ)[1]*.03,(255,250,235),.7*(1-(f-J0)*2),False,ta=.6,tb=.2) for x in(-.4,-.15,.2,.45)])); jolt(c,J2,26)
    fz=J2+.62
    if f>fz: # 黑白定格，盖章
        def g(V): q=cv2.cvtColor(V.out,cv2.COLOR_BGR2GRAY); q=cv2.convertScaleAbs(q,alpha=.92,beta=-6); V.out[:]=cv2.cvtColor(q,cv2.COLOR_GRAY2BGR)
        c.post(g); im=stamp('飞升失败'); s=f-fz-.12
        if s>0: z=1+1.6*math.exp(-s*24); q=im if z<1.01 else cv2.resize(im,None,fx=z,fy=z); c.post(lambda V:ov(V,q,1290-q.shape[1]/2,330-q.shape[0]/2,min(1,s*18)))
        jolt(c,fz+.14,9)
def stamp(s):
    from PIL import Image,ImageDraw,ImageFont
    k=('st',s)
    if k not in _big:
        w,h=190*len(s)+90,290; im=Image.new('L',(w+80,h+80),0); d=ImageDraw.Draw(im); d.rounded_rectangle((40,40,40+w,40+h),14,outline=255,width=15); d.rounded_rectangle((64,64,16+w,16+h),6,outline=255,width=5); d.text((40+w/2,34+h/2),s,255,font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',178,index=2),anchor='mm'); a=np.array(im).astype(np.float32)/255; r=np.random.RandomState(1); n=cv2.GaussianBlur(r.randn(*a.shape).astype(np.float32),(0,0),2.2)*7; a*=np.clip(1.5+n*.55,0.25,1); M=cv2.getRotationMatrix2D((w/2+40,h/2+40),11,1); H,W=a.shape; M[:,2]+=(60,110); a=cv2.warpAffine(a,M,(W+120,H+220),flags=cv2.INTER_LINEAR); _big[k]=np.dstack([a*28,a*26,a*214,a*255])
    return _big[k]
@tk(10,0,11,0,'PK',PKN,[(10,0,R_(0,1.55,-1.6,0,1.75,7,1240),8)])
def _(c): # 全员白眼，站一排，背景只剩一块渐变
    def bg(V):
        if 'gr' not in _big: y=np.linspace(0,1,1080,dtype=np.float32)[:,None,None]; _big['gr']=np.broadcast_to(np.clip(np.array([112,92,78],np.float32)*(1-y)+np.array([232,226,206],np.float32)*y,0,255),(1080,1920,3)).astype(np.uint8).copy()
        V.out[:]=_big['gr']
    c.post(bg); lt=((.4,.6,.7),(.74,.72,.70),(.24,.26,.28),(.2,.2,.2))
    for i,(w,x,h) in enumerate(((B,390,1180),(A,960,1280),('jie',1530,1150))):
        m='talk' if w==A and T(10)+1.3<c.T<T(10)+2.35 else 'o' if w==B else 'flat'; o=dict(eyes='blank',mouth=m)
        if m=='talk': o['open']=[.2,.8,.5][int(c.T*9)%3]
        put_(c,bodyfig(w,h,dict(sR=.12,eR=-.12,sL=.12,eL=-.1),lt=lt,**o),h,x,1500,sw=0)
@tk(11,0,11,1,'PK',PKN,[(11,0,R_(-.35,1.25,1.9,-.15,.62,6,1560),5),(11,1,R_(-.35,1.35,1.3,-.15,.80,6,1500),5)])
def _(c): # 趴着，慢慢举起一根手
    f=c.T; k=ease((f-T(11)-.55)/.5); OLD(c,.9,ZZ,LZ,rot=1.36,y=.12,eyes='closed' if f<T(11)+.8 else 'half',mouth='talk' if T(11)+1.2<f<T(11)+2.7 else 'none',armR=-2.7+1.15*k,armL=-2.4,snap=1,contact=0)
# ---------- 左上角的牌 ----------
hudof=lambda t:None
lib6.hudof=hudof; lib6.POPS=[]
kit.SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,(bad,SH[-1]['t1'],TOTAL)
frame=lib6.frame
import os,kit3 # 新动作层；OLD=1 退回老动作，用来做对比
if not os.environ.get('OLD'): kit3.install(lib6,sys.modules[__name__])
things_=lambda:tian(hlthings(hxthings()))
for m_ in (sys.modules[__name__],): m_.puff=real.puff
real.install(sys.modules[__name__])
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
