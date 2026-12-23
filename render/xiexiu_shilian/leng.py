# -*- coding: utf-8 -*-
"""3D 冷笑话工具箱：过肩、金光、毛笔报名号、精细大脸、黑线、腿框、盖章、白眼排排站……新片 from leng import * 就能用，结尾写 run(sys.modules[__name__])"""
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
        o=dict(armR=.1,armL=-.1,eyes='none',mouth='none'); p=dict(people.LOOK.get(who,{}),**o); people.CAST.get(who,{}).get('top') or p.pop('beltItems',None); p['rig']=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=.2,eR=-.3,sL=.1,eL=-.3,iR=.1,iL=-.1,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0)
        t=soft.image(who,p,3.,0,1.,0,((.62,.5,.55),(.50,.50,.52),(.42,.46,.50),(.3,.3,.3)),3.4); Z=560/(41*300/185*3.4); t=cv2.resize(t,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC).astype(np.float32); cx,cy=230*3.4*Z,(366-135*300/185)*3.4*Z; e=_eyes(mouth); e[...,:3]*=e[...,3:]/255; X,Y=int(cx-650+14),int(cy-480+20); d=t[Y:Y+1000,X:X+1300]; m=d[...,3:]/255; a=e[...,3:]/255*m; d[...,:3]=d[...,:3]*(1-a)+e[...,:3]*m; yy,xx=np.mgrid[0:t.shape[0],0:t.shape[1]].astype(np.float32); sh=np.clip(((xx-cx)*-.80+(yy-cy)*.60)/560-.34,0,1)[...,None]; t[...,:3]*=1-np.array([.27,.20,.13])*np.clip(sh*22,0,1); _big[('bf',who)]=(t,cx,cy)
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
def legs_(c,who='xzlg'): # 老祖两条腿，像门框一样
    if ('lg',who) not in _big:
        q=dict(people.LOOK.get(who,{}),rear=True,faceExtra=NF,eyes='open',mouth='none'); q['rig']=dict(fA=(-29,0),fB=(29,0),hx=0,hy=2,lean=0,tilt=0,hem=2,sR=-1.9,eR=1.0,sL=1.9,eL=-1.0,iR=-.2,iL=.15,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0)
        sc=3.4; t=soft.image(who,q,0,0,1.,0,((.5,.6,.5),(.52,.52,.53),(.24,.28,.32),(.2,.24,.3)),sc); k=5000/300/sc; _big[('lg',who)]=cv2.GaussianBlur(cv2.warpAffine(t,np.float32([[k,0,960-soft.FX*sc*k],[0,k,1190-soft.FY*sc*k]]),(1920,1080),flags=cv2.INTER_CUBIC),(0,0),3).astype(np.float32)
    c.post(lambda V:ov(V,_big[('lg',who)],0,0))

def plain(c,top=(112,92,78),bot=(232,226,206)): # 背景抽掉，只剩一块上深下浅的渐变
    def bg(V):
        k=('gr',top,bot)
        if k not in _big: y=np.linspace(0,1,1080,dtype=np.float32)[:,None,None]; _big[k]=np.broadcast_to(np.clip(np.array(top,np.float32)*(1-y)+np.array(bot,np.float32)*y,0,255),(1080,1920,3)).astype(np.uint8).copy()
        V.out[:]=_big[k]
    c.post(bg)
LTW=((.4,.6,.7),(.74,.72,.70),(.24,.26,.28),(.2,.2,.2))
def row(c,L,mouth=None): # 白眼排排站。L=[(谁,脚的横坐标,身高像素)…]，mouth={谁:'talk'}
    for w,x,h in L:
        m=(mouth or {}).get(w,'flat'); o=dict(eyes='blank',mouth=m)
        if m=='talk': o['open']=[.2,.8,.5][int(c.T*9)%3]
        put_(c,bodyfig(w,h,dict(sR=.12,eR=-.12,sL=.12,eL=-.1),lt=LTW,**o),h,x,1500)
def bw(c): c.post(lambda V:V.out.__setitem__(slice(None),cv2.cvtColor(cv2.convertScaleAbs(cv2.cvtColor(V.out,cv2.COLOR_BGR2GRAY),alpha=.92,beta=-6),cv2.COLOR_GRAY2BGR)))
def seal(c,t0,s,x=1290,y=330): # 红章砸下来
    im=stamp(s); u=c.T-t0
    if u>0: z=1+1.6*math.exp(-u*24); q=im if z<1.01 else cv2.resize(im,None,fx=z,fy=z); c.post(lambda V:ov(V,q,x-q.shape[1]/2,y-q.shape[0]/2,min(1,u*18)))
    jolt(c,t0+.02,9)
def stamp(s):
    from PIL import Image,ImageDraw,ImageFont
    k=('st',s)
    if k not in _big:
        w,h=190*len(s)+90,290; im=Image.new('L',(w+80,h+80),0); d=ImageDraw.Draw(im); d.rounded_rectangle((40,40,40+w,40+h),14,outline=255,width=15); d.rounded_rectangle((64,64,16+w,16+h),6,outline=255,width=5); d.text((40+w/2,34+h/2),s,255,font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',178,index=2),anchor='mm'); a=np.array(im).astype(np.float32)/255; r=np.random.RandomState(1); n=cv2.GaussianBlur(r.randn(*a.shape).astype(np.float32),(0,0),2.2)*7; a*=np.clip(1.5+n*.55,0.25,1); M=cv2.getRotationMatrix2D((w/2+40,h/2+40),11,1); H,W=a.shape; M[:,2]+=(60,110); a=cv2.warpAffine(a,M,(W+120,H+220),flags=cv2.INTER_LINEAR); _big[k]=np.dstack([a*28,a*26,a*214,a*255])
    return _big[k]

def _svg(k,w,h,body,sc=1.):
    if k not in _big:
        q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','-z',str(sc)],input=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+body+'</svg>').encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(np.float32); q=q if q.shape[2]==4 else np.dstack([q,np.full(q.shape[:2],255,np.float32)]); q[...,:3]*=q[...,3:]/255; _big[k]=q
    return _big[k]
_W='#cfe4f5'
def _ln(d,w=4,f='none',o=1,dash=''): return f'<path d="{d}" stroke="{_W}" stroke-width="{w}" fill="{f}" opacity="{o}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def _tx_(x,y,s,z=34,a='start',f='#e8f3fb'): return f'<text x="{x}" y="{y}" font-family="Noto Serif CJK SC" font-weight="700" font-size="{z}" text-anchor="{a}" fill="{f}">{s}</text>'
_AX=_ln('M190 850H880M190 850V330',3)+f'<path d="M880 850l-20 -10v20ZM190 330l-10 20h20Z" fill="{_W}"/>'
_BOLT='l-46 120h44l-40 116l118 -156h-50l40 -80Z'
def _pic(name): # 示意图：(白描, [小人…])，小人=(谁,身高,x,脚,姿势,表情)；加新主题就在这里加一段
    if name=='御剑': return _AX+_ln('M190 830C360 800 420 420 560 400S760 560 860 836',3,dash='14 10')+_tx_(840,900,'时间')+_tx_(96,350,'高度')+f'<g transform="translate(0 56)"><path d="M410 518l300 -34l34 6l-30 12l-300 30Z" fill="{_W}" opacity=".9"/>'+_ln('M410 516l-34 -20M414 530l-20 26',7)+'</g>',[('hanq',330,560,556,dict(sR=-1.5,eR=-.1,sL=1.5,eL=.1),dict(eyes='open',mouth='flat',brow=.4))]
    if name=='炼丹': return _ln('M250 560H590M282 560C262 700 320 770 420 770S578 700 558 560',5,'#ffffff14')+_ln('M286 560C300 480 360 450 420 450S540 480 554 560M396 450v-26h48v26',5)+_ln('M310 748l-26 92M530 748l26 92M420 770v70',7)+_ln('M250 590c-46 -6 -46 66 6 62M590 590c46 -6 46 66 -6 62',5)+_ln('M360 640h120M380 676h80',3,o=.7)+''.join(_ln(f'M{x} 400c-34 -40 34 -70 0 -110s30 -60 4 -90',4,o=.75) for x in (356,420,484))+''.join(f'<path d="M{x} 856c-20 -34 14 -40 8 -74c30 24 34 52 14 74Z" fill="#ffb14a"/>' for x in (366,410,454))+_ln('M596 380l44 -30M612 440l58 -6M588 330l24 -44',4)+_tx_(420,926,'药材 · 火 · 手',30,'middle'),[('dizi',330,760,860,dict(sR=-1.1,eR=-.5,sL=.3,eL=-.2),dict(eyes='strain',mouth='teeth'))]
    if name=='避雷': return '<g transform="translate(0 62) scale(.92)">'+_ln('M150 860H940',4)+_ln('M190 860L330 500L470 860',4,'#ffffff12')+_ln('M560 860V650M560 660c-70 10 -84 -70 -30 -90c0 -60 80 -60 84 0c50 20 30 96 -54 90Z',4,'#ffffff12')+f'<path d="M344 250{_BOLT}" fill="#ffd86b"/><path d="M574 330{_BOLT}" fill="#ffd86b"/>'+_ln('M250 236c-30 -60 60 -90 90 -46c40 -40 110 0 84 46ZM500 300c-30 -60 60 -90 90 -46c40 -40 110 0 84 46Z',4,'#1d4470')+'</g>',[('xzlg',390,690,860,dict(sR=.5,eR=-1.2,sL=-.4,eL=1.2),dict(eyes='half',mouth='none',brow=.5)),('hanq',235,800,864,dict(sR=-.5,eR=-.6),dict(eyes='happy',mouth='smile'))]
    if name=='理财': return _AX+_ln('M190 820C420 800 660 770 850 700',5)+f'<path d="M190 790C460 770 680 660 800 350" stroke="#ff8d6b" stroke-width="6" fill="none" stroke-linecap="round"/>'+_tx_(690,692,'灵石',34)+_tx_(640,400,'包子价',34,'end','#ffb39c')+_tx_(840,900,'年')+f'<g transform="translate(850 330)"><path d="M-62 30C-70 -20 -20 -52 0 -52S70 -20 62 30Q0 54 -62 30Z" fill="#fff6e6"/><path d="M0 -50q-6 26 -26 40M0 -50q0 30 0 46M0 -50q6 26 26 40" stroke="#d9b98a" stroke-width="4" fill="none"/></g>',[('dizi',270,330,790,dict(sR=-1.9,eR=-.7,sL=.2),dict(eyes='wide',mouth='o'))]
    if name=='机缘': return _AX+_ln('M190 838C500 830 640 800 700 640S760 380 800 340',5)+_tx_(840,900,'人数')+_tx_(96,320,'等多久')+_ln('M300 836V776M360 836V764M420 836V770M480 836V758M540 836V766M600 836V750',7)+''.join(f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="{_W}" stroke-width="5"/>' for x,y in ((300,758),(360,746),(420,752),(480,740),(540,748),(600,732)))+f'<path d="M806 300q26 -20 0 -44q-30 24 0 44Z" fill="#7fe08a"/>',[('ni',300,690,628,dict(sR=-2.4,eR=-.3,sL=-1.2,eL=-.6,lean=.3),dict(eyes='wide',mouth='grin'))]
    if name=='闭关': return _ln('M170 850H900',4)+f'<path d="M900 850l-22 -11v22Z" fill="{_W}"/>'+_ln('M220 838v24M800 838v24',5)+_tx_(220,910,'第 1 天',32,'middle')+_tx_(800,910,'第 300 年',32,'middle')+_ln('M300 836V640M480 836V640M270 640H510L460 570H320ZM340 570L390 510L440 570M350 836V720H430V836',5,'#ffffff12')+_ln('M690 836V760M880 836V700l-30 -20M676 790l40 -60l60 24l30 -40M720 836l30 -30l50 16l36 -26l50 40',5)+_ln('M730 690l-16 -40M830 650l20 -44M780 680v-50',3,o=.6)+_ln('M520 760C570 700 620 700 660 752',4,dash='12 10')+_tx_(390,480,'宗门',32,'middle')+_tx_(786,590,'宗门',32,'middle',),[('hanq',300,592,846,dict(sR=-.3,sL=.3),dict(eyes='blank',mouth='o'))]
def kepu(c,title,steps,end,t0,pic='御剑'): # 一本正经的科普页：前面几行全像真的，最后一行摆烂。steps=[(秒,'公式')…]，end=(秒,'结论')；字尾写 ✗ ✓ 会画成红叉绿勾；pic 御剑 炼丹 避雷 理财 闭关
    plain(c,(74,38,16),(112,66,30)); L=f'stroke="{_W}" fill="none" stroke-width="3"'; svg,men=_pic(pic)
    grid=''.join(f'<path d="M{x} 0V1080" stroke="#fff" opacity=".055" stroke-width="1.5"/>' for x in range(0,1920,60))+''.join(f'<path d="M0 {y}H1920" stroke="#fff" opacity=".055" stroke-width="1.5"/>' for y in range(0,1080,60))
    c.post(lambda V:ov(V,_svg('kg'+title,1920,1080,grid+f'<text x="110" y="150" font-family="Noto Serif CJK SC" fill="#e8f3fb" font-weight="900" font-size="76">{title}</text><path d="M110 182H{130+76*len(title)}" {L}/>'+svg),0,0))
    for w,h,x,f,rg,o in men: put_(c,bodyfig(w,h,rg,**o),h,x,f,sw=2)
    for i,(t,tx) in enumerate(list(steps)+[end]):
        u=c.T-t0-t
        if u>0:
            last=i==len(steps); mk=tx[-1] if tx[-1] in '✗✓' else ''; s_=tx.rstrip('✗✓ '); z=80 if last else 60; mx=30+sum(z if ord(q)>255 else z*.52 for q in s_)
            m=dict((('✗',f'<path d="M{mx} 46l44 48M{mx+44} 46l-44 48" stroke="#ff6b5a" stroke-width="12" stroke-linecap="round"/>'),('✓',f'<path d="M{mx} 72l20 24l40 -58" stroke="#7fe08a" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'))).get(mk,'')
            q=_svg('kt'+tx+str(last),940,130,f'<text x="10" y="92" font-family="Noto Serif CJK SC" fill="#e8f3fb" font-weight="{900 if last else 500}" font-size="{z}">{s_}</text>'+m); w=int(940*min(1,u/.45)); w>4 and c.post(lambda V,q=q,w=w,i=i:ov(V,q[:,:w],970,300+118*i))
def crane(c,x,feet,h,t0=0.): # 站在队尾一起翻白眼的仙鹤
    b='<path d="M150 560C120 470 176 400 168 300C164 240 150 214 156 176" stroke="#2b2d33" stroke-width="46" fill="none" stroke-linecap="round"/><path d="M60 700C40 560 120 500 190 520C290 548 330 640 300 760Z" fill="#f7f5ee"/><path d="M190 540C280 560 326 650 300 760L236 760C262 690 250 600 190 540Z" fill="#2b2d33"/><path d="M172 132L20 176L168 182Z" fill="#caa257"/><circle cx="188" cy="140" r="66" fill="#faf8f1"/><path d="M134 100C150 66 226 62 246 104C214 88 168 88 134 100Z" fill="#cf3b2c"/><ellipse cx="166" cy="136" rx="17" ry="11" fill="#fff" stroke="#26262c" stroke-width="4"/><ellipse cx="222" cy="136" rx="17" ry="11" fill="#fff" stroke="#26262c" stroke-width="4"/><path d="M148 112h34M206 112h34" stroke="#26262c" stroke-width="5" stroke-linecap="round"/>'
    im=_svg(('cr',h),340,760,b,h/760); k=ease((c.T-t0)/.5); c.post(lambda V:ov(V,im,x-170*h/760+(1-k)*420,feet-h))
def mirror(P,O,ink,G,E): O(3,56,21,21,'#8a5f22',ink,1.6); O(3,56,17,17,'#ffe9a6'); O(-2,50,7,6,'#ffffff',op=.9) # 打光用的铜镜
def ray(c,x0,y0,x1,y1,w,a=1.): # 从镜子射到地上的一束光
    def f(V):
        k=('ry',x0,y0,x1,y1,w)
        if k not in _big: m=np.zeros((540,960),np.uint8); d=np.array([y1-y0,x0-x1],float); d/=np.linalg.norm(d); P=[(x0+d[0]*22,y0+d[1]*22),(x0-d[0]*22,y0-d[1]*22),(x1-w,y1),(x1+w,y1)]; P=cv2.convexHull(np.float32(P)); cv2.fillPoly(m,[np.int32(P/2)],150,cv2.LINE_AA); cv2.ellipse(m,(int(x1/2),int(y1/2)),(int(w/2),int(w/9)),0,0,360,255,-1,cv2.LINE_AA); _big[k]=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(1920,1080))[...,None].astype(np.float32)/255
        V.out[:]=np.clip(V.out+_big[k]*np.array([70,140,190],np.float32)*a,0,255).astype(np.uint8)
    c.post(f)

# ================= 梗的机关：天劫、睁眼的山、一擦就漏底的石碑、打开的包袱、举牌 =================
def storm(c,hits=(),a=1.): # 天劫压顶：四周压暗发紫，hits 里的时刻劈一道雷
    if 'st0' not in _big: yy,xx=np.mgrid[0:270,0:480].astype(np.float32); _big['st0']=cv2.resize(np.clip(.42+.55*np.clip(1-((xx-240)/300)**2-((yy-165)/170)**2,0,1),0,1),(1920,1080))[...,None]
    def f(V):
        k=max([math.exp(-(c.T-h)*7) if c.T>=h else 0 for h in hits]+[0]); g=_big['st0']*np.array([1.0,.78,.74],np.float32); g=1-(1-g)*a; V.out[:]=np.clip(V.out*g*(1+.9*k)+np.array([70,48,40],np.float32)*k,0,255).astype(np.uint8)
        for j,h in enumerate(hits):
            u=c.T-h
            if 0<=u<.22:
                r=np.random.RandomState(int(h*100)+int(u*25)//2); x=r.uniform(250,1670); P=[(x,-10)]
                while P[-1][1]<620: P.append((P[-1][0]+r.uniform(-70,70),P[-1][1]+r.uniform(45,95)))
                m=np.zeros((540,960),np.uint8); q=np.int32(np.array(P)/2); cv2.polylines(m,[q],False,255,5,cv2.LINE_AA); gl=cv2.GaussianBlur(m,(0,0),14); o=V.out.astype(np.float32)+cv2.resize(gl,(1920,1080))[...,None]*np.array([1.6,1.0,1.1],np.float32)*(1-u/.22)+cv2.resize(m,(1920,1080))[...,None].astype(np.float32)*(1-u/.3); V.out[:]=np.clip(o,0,255).astype(np.uint8)
    c.post(f)
def wake(c,x,y,s,u,look=(0,0),mad=.5): # 背景里的山睁眼。u 0 闭着看不出来，1 全睁开
    if u<=0: return
    k=min(1,u); h=30*k; b='<g stroke-linecap="round">'
    for n in (-1,1):
        X=200+n*78; b+=f'<ellipse cx="{X}" cy="150" rx="46" ry="{max(2,h):.1f}" fill="#fbf6e6" stroke="#4a4036" stroke-width="6"/>'+(f'<circle cx="{X+look[0]*9}" cy="{150+look[1]*6}" r="{min(15,h*.72):.1f}" fill="#2a2420"/>' if k>.3 else '')+f'<path d="M{X-50} {150-h}Q{X} {118-h*1.1:.1f} {X+50} {150-h}L{X+52} {158-h*.9:.1f}Q{X} {136-h*.9:.1f} {X-52} {158-h*.9:.1f}Z" fill="#8d8374" stroke="#5a5044" stroke-width="3"/>'+f'<path d="M{X-54} {92-n*mad*-16-h*.3:.1f}L{X+54} {92-n*mad*16-h*.3:.1f}" stroke="#4f7d34" stroke-width="22"/>'
    b+='</g>'; q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','-z',str(s)],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" viewBox="0 0 400 300">{b}</svg>'.encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(np.float32); q[...,:3]*=q[...,3:]/255; c.post(lambda V:ov(V,q,x-200*s,y-150*s,min(1,u*3)))
def _stone(w,h,seed=3,base=(150,158,166)): # 旧石头，BGR
    r=np.random.RandomState(seed); n=sum(cv2.resize(r.randn(max(2,h//k),max(2,w//k)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*a for k,a in ((160,9),(60,6),(18,5),(5,4),(2,3))); yy=np.linspace(1.10,.86,h)[:,None]; return np.clip((np.array(base,np.float32)+n[...,None])*yy[...,None],0,255)
def tablet(c,word,u,rune=1.): # 石碑特写：先是发光的古怪符文，手一抹（u 0→1），露出底下的大字
    from PIL import Image,ImageDraw,ImageFont
    if ('tb',word) not in _big:
        im=_stone(1920,1080,5); f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',560 if len(word)==1 else 300,index=2); m=Image.new('L',(1920,1080),0); ImageDraw.Draw(m).text((960,500),word,255,font=f,anchor='mm'); m=np.array(m).astype(np.float32)/255; e=cv2.GaussianBlur(m,(0,0),4); dx=np.roll(e,5,1)-np.roll(e,-5,1); dy=np.roll(e,5,0)-np.roll(e,-5,0); a=im*(1-.62*m[...,None])+((dy+dx)*70)[...,None]*(1-.5*m[...,None]); cv2.rectangle(a,(190,90),(1730,910),(96,100,106),10,cv2.LINE_AA); cv2.rectangle(a,(204,104),(1716,896),(176,184,192),3,cv2.LINE_AA)
        d=_stone(1920,1080,9,(96,122,140)); g=np.zeros((1080,1920),np.uint8); r=np.random.RandomState(4)
        for X in range(330,1640,190):
            for Y in (270,500,730):
                P=[(X+r.randint(-58,58),Y+r.randint(-78,78)) for _ in range(4)]; cv2.polylines(g,[np.int32(P)],False,255,9,cv2.LINE_AA); cv2.circle(g,(X+r.randint(-40,40),Y+r.randint(-50,50)),r.randint(12,34),255,7,cv2.LINE_AA)
        gl=cv2.GaussianBlur(g,(0,0),16).astype(np.float32)[...,None]; _big[('tb',word)]=(np.clip(a,0,255).astype(np.float32),d,g.astype(np.float32)[...,None]/255,gl/255)
    a,d,g,gl=_big[('tb',word)]; hx=-250+2400*ease(u); hy=520+90*math.sin(u*9)
    def f(V):
        p=(.75+.25*math.sin(c.T*3))*rune; D=np.clip(d*(1-.35*gl)+np.array([190,230,120],np.float32)*(g*.9+gl*.9)*p,0,255); xx=np.arange(1920,dtype=np.float32)[None]; yy=np.arange(1080,dtype=np.float32)[:,None]; w=np.clip((hx-xx+46*np.sin(yy*.013)+22*np.sin(yy*.041+1))/70,0,1)[...,None]; V.out[:]=np.clip(a*w+D*(1-w),0,255).astype(np.uint8)
        if 0<u<1:
            r=np.random.RandomState(int(c.T*25)); [cv2.circle(V.out,(int(hx+r.uniform(-160,60)),int(r.uniform(80,1000))),int(r.uniform(3,16)),(128,150,166),-1,cv2.LINE_AA) for _ in range(46)]
    c.post(f)
    if 0<u<1: im=_svg('sleeve',900,560,'<path d="M330 210C480 150 700 120 900 130V470C690 450 480 400 330 340Z" fill="#3fa27f"/><path d="M330 210C480 150 700 120 900 130V210C700 200 480 230 334 262Z" fill="#5cbf98"/><path d="M322 200C360 190 390 196 398 210V338C376 352 342 350 322 340Z" fill="#cfeedd"/><circle cx="236" cy="272" r="104" fill="#f7f2e4"/><path d="M160 340A104 104 0 0 0 330 316A120 120 0 0 1 160 340Z" fill="#dccdb0"/><path d="M196 250q24 16 20 44" stroke="#3a3034" stroke-width="7" fill="none" stroke-linecap="round"/>'); c.post(lambda V:ov(V,im,hx-150,hy-272))
def snacks(c,u): # 包袱打开：一包零食。u 0 扎着口，1 摊开
    k=ease(u); G=lambda x,y,s,b:f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
    bun='<path d="M-62 30C-70 -20 -20 -52 0 -52S70 -20 62 30Q0 54 -62 30Z" fill="#fff6e6"/><path d="M-62 30Q0 54 62 30Q50 44 0 46Q-50 44 -62 30Z" fill="#e3cfa8"/><path d="M0 -50q-6 26 -26 40M0 -50q0 30 0 46M0 -50q6 26 26 40" stroke="#d2b07c" stroke-width="5" fill="none"/>'; tang='<path d="M0 -190V120" stroke="#c99a5a" stroke-width="10" stroke-linecap="round"/>'+''.join(f'<circle cx="0" cy="{y}" r="38" fill="#d8322a"/><path d="M-20 {y-12}q8 -14 22 -14" stroke="#ff9a86" stroke-width="8" fill="none" stroke-linecap="round"/>' for y in (-150,-76,-2)); nut='<path d="M-52 0C-56 -34 -12 -34 0 -16C14 -36 56 -30 52 2C50 34 12 32 0 16C-14 34 -50 32 -52 0Z" fill="#dcae6a"/><path d="M-34 -10v18M-18 -14v26M18 -12v24M34 -10v18" stroke="#b5813f" stroke-width="4"/>'; seed='<path d="M0 -26C16 -12 14 18 0 26C-14 18 -16 -12 0 -26Z" fill="#2f2a2c"/><path d="M-4 -14v26M4 -14v26" stroke="#f0e8d6" stroke-width="4"/>'; r=np.random.RandomState(6)
    it=G(700,560,1.5,bun)+G(880,520,1.65,bun)+G(1250,560,1.4,tang)+G(1360,600,1.3,'<g transform="rotate(24)">'+tang+'</g>')+G(1060,560,1.5,bun)+''.join(G(r.randint(640,1330),r.randint(650,770),r.uniform(.95,1.25),f'<g transform="rotate({r.randint(0,180)})">{nut}</g>') for _ in range(15))+''.join(G(r.randint(600,1370),r.randint(690,800),1.05,f'<g transform="rotate({r.randint(0,180)})">{seed}</g>') for _ in range(34))
    c1,c2,c3='#a8744c','#8a5a3a','#6b4329'; L=lambda p,q:p+(q-p)*k
    cloth=f'<ellipse cx="960" cy="{L(860,850):.0f}" rx="{L(330,640):.0f}" ry="{L(60,110):.0f}" fill="#000" opacity=".28"/><path d="M{L(640,300):.0f} {L(640,560):.0f}L{L(800,960):.0f} {L(520,400):.0f}L{L(1280,1620):.0f} {L(640,560):.0f}L{L(1240,1330):.0f} {L(820,860):.0f}Q960 {L(900,960):.0f} {L(680,590):.0f} {L(820,860):.0f}Z" fill="{c2}"/><path d="M{L(640,300):.0f} {L(640,560):.0f}L{L(700,470):.0f} {L(700,650):.0f}L{L(680,590):.0f} {L(820,860):.0f}Z" fill="{c1}"/><path d="M{L(1280,1620):.0f} {L(640,560):.0f}L{L(1220,1450):.0f} {L(700,650):.0f}L{L(1240,1330):.0f} {L(820,860):.0f}Z" fill="{c3}"/>'
    ball=f'<g opacity="{max(0,1-k*2.2):.2f}"><path d="M960 380C1120 430 1290 520 1290 690C1290 850 1130 880 960 880S630 850 630 690C630 520 800 430 960 380Z" fill="{c1}"/><path d="M960 380C1120 430 1290 520 1290 690C1290 850 1130 880 960 880C1120 800 1130 560 960 380Z" fill="{c2}"/><path d="M930 420C880 520 820 600 760 640M990 420C1020 520 1080 600 1150 650" stroke="{c3}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M940 392C830 330 760 250 720 282C700 340 830 400 940 412ZM980 392C1090 330 1160 250 1200 282C1220 340 1090 400 980 412Z" fill="{c2}"/><rect x="908" y="366" width="104" height="54" rx="22" fill="#d9a441"/></g>'
    q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert'],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080">{cloth}<g transform="translate(0 {60*(1-k):.0f})" opacity="{min(1,k*2.4):.2f}">{it}</g>{ball}</svg>'.encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(np.float32); q[...,:3]*=q[...,3:]/255; c.post(lambda V:ov(V,q,0,0))
def sack(P,O,ink,G,E): P('M-16 38Q2 28 22 38Q34 62 22 78Q2 88 -18 78Q-30 60 -16 38Z','#a8744c',ink,2); P('M-10 36L-16 24L2 32L20 22L15 37Z','#8a5a3a',ink,1.6); P('M-12 38Q2 44 18 38',None,'#d9a441',4) # 手里的包袱
def halo_(c,x,y,a=1.): # 宝物出世那种放射光
    def f(V):
        yy,xx=np.mgrid[0:135,0:240].astype(np.float32); th=np.arctan2(yy-y/8,xx-x/8); r=np.hypot(yy-y/8,xx-x/8)/150; m=np.clip(.55+.45*np.sin(th*14+c.T*1.1),0,1)*np.clip(1.15-r,0,1); V.out[:]=np.clip(V.out*(1-.45*a)+cv2.resize(m,(1920,1080))[...,None]*np.array([70,170,235],np.float32)*a,0,255).astype(np.uint8)
    c.post(f)
def gate(c,x=0.,z=7.6,y=0.,h=4.6): # 上古石门，立在场景里
    if 'gt' not in _big:
        w_,h_=900,1000; a=_stone(w_,h_,12,(138,146,152)); k=np.zeros((h_,w_),np.float32); cv2.rectangle(k,(60,60),(w_-60,h_),1,14); cv2.line(k,(w_//2,60),(w_//2,h_),1,12); [cv2.circle(k,(w_//2+n*170,520),92,1,9,cv2.LINE_AA) for n in (-1,1)]; [cv2.rectangle(k,(w_//2+n*170-120,150),(w_//2+n*170+120,370),1,8) for n in (-1,1)]; [cv2.rectangle(k,(w_//2+n*170-120,680),(w_//2+n*170+120,940),1,8) for n in (-1,1)]; k=cv2.GaussianBlur(k,(0,0),1.5); a=a*(1-.5*k[...,None])+np.roll(k,(5,5),(0,1))[...,None]*34; al=np.zeros((h_,w_),np.uint8); cv2.rectangle(al,(10,70),(w_-10,h_),255,-1); cv2.ellipse(al,(w_//2,80),(w_//2-10,72),0,180,360,255,-1,cv2.LINE_AA); _big['gt']=np.dstack([np.clip(a,0,255),al]).astype(np.uint8)
    real.blob(c,x-.5,0,z-.1,h*1.15); c.w.bill(tex('shimen',lambda:_big['gt']),x,z,h*.9,h,c.cam,y=y,fl=36,L=(1.,0),out=c.out)

# ================= 画风三级跳：圆滚滚的鹤 → 半写实 → 真鹤 =================
def _lay(c,q,k=1.,sh=0.): # 贴一张 1920x1080 预乘图，带一点推近和抖
    z=k; dx=sh*math.sin(c.T*83); M=np.float32([[z,0,(1-z)*900+dx],[0,z,(1-z)*480+dx*.6]]); im=q if abs(z-1)<1e-3 and not sh else cv2.warpAffine(q,M,(1920,1080),flags=cv2.INTER_LINEAR); c.post(lambda V:ov(V,im,0,0))
def dim(c,k=.42,blur=9): # 把背景压暗糊掉，只留主角
    def f(V): q=cv2.GaussianBlur(cv2.resize(V.out,(480,270)),(0,0),blur); V.out[:]=cv2.convertScaleAbs(cv2.resize(q,(1920,1080)),alpha=k)
    c.post(f)
def crane2(c,t0): # 第二档：线条硬朗、影子两层、眯着眼
    b='<path d="M1010 1100C1030 900 1010 760 940 660C1000 560 1180 520 1230 640C1300 790 1300 960 1330 1100Z" fill="#eef0ec"/><path d="M1010 1100C1030 900 1010 760 930 650C860 600 800 590 770 560C860 540 960 560 1040 640C1120 740 1130 900 1140 1100Z" fill="#2a2b31"/><path d="M1250 690C1300 820 1300 960 1330 1100H1240C1250 960 1262 820 1250 690Z" fill="#b9c2c8"/><path d="M760 470C760 330 900 250 1040 280C1190 310 1260 430 1240 560C1230 640 1150 660 1080 640C980 610 880 620 800 570C770 550 760 510 760 470Z" fill="#f3f4ef"/><path d="M790 372C850 280 960 250 1056 282C1130 304 1182 350 1206 404C1120 350 1010 340 930 356C880 366 830 392 806 420Z" fill="#c8352a"/><path d="M930 262C1010 256 1100 290 1160 344C1080 306 990 296 900 308Z" fill="#e8604c"/><path d="M1190 420C1250 480 1250 600 1190 640C1230 560 1220 480 1190 420Z" fill="#b9c2c8"/><path d="M764 440C820 420 900 440 960 500C1010 560 1010 610 1080 640C980 620 880 620 800 570C770 550 758 500 764 440Z" fill="#2a2b31"/><path d="M786 430C640 430 420 470 250 520C420 560 640 574 790 560Z" fill="#c9a24e"/><path d="M790 506C640 512 420 520 250 520C420 560 640 574 790 560Z" fill="#8f6d2e"/><path d="M250 520C430 514 640 510 800 508" stroke="#3a2c18" stroke-width="6" fill="none"/><path d="M640 470q40 -8 70 2" stroke="#3a2c18" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M860 440C890 414 950 410 990 436C960 462 900 466 860 440Z" fill="#fbf4dc"/><circle cx="928" cy="437" r="19" fill="#9a4a1c"/><circle cx="928" cy="437" r="9" fill="#161214"/><circle cx="921" cy="430" r="5" fill="#fff"/><path d="M850 436C886 398 956 396 1000 430" stroke="#1c1a1e" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M836 392C890 368 960 374 1006 402" stroke="#8c2a22" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M1010 470l34 14M1004 492l30 22" stroke="#aeb6bb" stroke-width="6" stroke-linecap="round"/><g fill="#f4efe2" stroke="#cdbb93" stroke-width="2"><circle cx="300" cy="524" r="9"/><circle cx="352" cy="516" r="12"/><circle cx="410" cy="526" r="8"/><circle cx="520" cy="514" r="11"/></g>'
    u=c.T-t0; _lay(c,_svg('he2',1920,1080,b),1+.22*math.exp(-u*15)+.02*u)
def crane3(c,t0): # 第三档：真鹤
    if 'he3' not in _big: import zhenhe; _big['he3']=zhenhe.make()
    u=c.T-t0; _lay(c,_big['he3'],1.06+.30*math.exp(-u*14)+.022*u)

# ================= 同音实物：飞舟 / 飞粥 =================
def _bowl(front): # 画布 1200x760，碗口中心 (600,250)，半宽 470
    if not front: return '<ellipse cx="600" cy="250" rx="470" ry="104" fill="#e8eef2"/><ellipse cx="600" cy="258" rx="440" ry="90" fill="#f6ecd2"/><path d="M200 246C340 190 860 186 1000 246C860 214 340 216 200 246Z" fill="#fffaf0"/>'+''.join(f'<ellipse cx="{600+400*math.cos(i*2.4)*((i%9)/9)**.5:.0f}" cy="{260+76*math.sin(i*2.4)*((i%9)/9)**.5:.0f}" rx="9" ry="4.5" fill="#fffdf6" stroke="#e2d2a8" stroke-width="1.5" transform="rotate({i*37%180} {600+400*math.cos(i*2.4)*((i%9)/9)**.5:.0f} {260+76*math.sin(i*2.4)*((i%9)/9)**.5:.0f})"/>' for i in range(90))+'<g fill="#5f9a3e">'+''.join(f'<rect x="{x}" y="{y}" width="26" height="8" rx="4" transform="rotate({r} {x} {y})"/>' for x,y,r in ((300,262,20),(520,312,-30),(700,214,40),(860,280,-15),(420,226,10)))+'</g>'
    arc=lambda y,a:' '.join(f'M{x} {y+a*(1-((x-600)/430)**2):.0f}q26 -34 52 0q-26 30 -52 0' for x in range(214,960,92))
    return '<path d="M130 250C130 480 330 640 440 664H760C870 640 1070 480 1070 250C1000 372 200 372 130 250Z" fill="#f4f8fa"/><path d="M1070 250C1070 480 870 640 760 664H640C820 610 960 480 985 322C1030 302 1060 280 1070 250Z" fill="#c4d2de"/><path d="M130 250C200 372 1000 372 1070 250L1068 280C990 404 210 404 132 280Z" fill="#3a6cae"/><path d="'+arc(424,54)+'" stroke="#3a6cae" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M438 640H762L742 712H458Z" fill="#e2eaf0"/><path d="M640 640H762L742 712H650Z" fill="#b4c4d2"/><path d="M452 690H748" stroke="#3a6cae" stroke-width="8"/><path d="M190 372C220 470 290 548 360 592" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>'
def porridge(c,x,y,s,crew=(),rot=0.,oar=0.,a=1.,steam=1.,sil=0.,shade=0.): # 会飞的一大碗粥。(x,y) 碗口中心，crew=[(谁,碗里横向位置,露出多高,表情dict)…]；sil 1 是逆光剪影
    def f(V):
        if shade: m=np.zeros((270,480),np.float32); cv2.ellipse(m,(int((x+90*s)/4),int((y+462*s)/4)),(int(330*s/4),int(46*s/4)),0,0,360,.62*shade,-1); V.out[:]=(V.out*(1-cv2.resize(cv2.GaussianBlur(m,(0,0),4),(1920,1080)))[...,None]).astype(np.uint8)
        cv=np.zeros((1080,1920,4),np.float32); K=lambda q:np.float32([[s,0,x-600*s],[0,s,y-250*s]])
        def add(im,M=None): ov2(cv,cv2.warpAffine(im,M,(1920,1080),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR) if M is not None else im)
        add(_svg('zhou0',1200,760,_bowl(0)),K(0))
        for w,px,up,o in crew: # 只露出上半截，下半截泡在粥里
            H=590; im=bodyfig(w,H,o.get('rig'),lt=LTW,**{k:v for k,v in o.items() if k!='rig'}); im=im.astype(np.float32); al=np.where(im[...,3].max(1)>40)[0]; top=al[0]; cut=int(top+up); cx=soft.FX*H/300; hh,ww=im.shape[:2]; yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32); im*=np.clip((cut-26*np.minimum(1,((xx-cx)/110)**2)-yy)/5,0,1)[...,None]; rp=_svgn(400,90,'<ellipse cx="200" cy="45" rx="150" ry="30" fill="#fffaf0" stroke="#dccb9c" stroke-width="4"/>'); add(rp,np.float32([[s,0,x+px*s-200*s],[0,s,y+(8-45)*s]])); add(im,np.float32([[s,0,x+px*s-cx*s],[0,s,y+22*s-cut*s]]))
        for n,sx in ((-1,215),(1,985)): # 两根筷子当桨
            r=n*(34+16*math.sin(oar+n*.6)); b=f'<g transform="rotate({r:.1f} {sx} 262)"><path d="M{sx-13} -190h26l-7 720h-12Z" fill="#b5532f"/><path d="M{sx+2} -190h11l-7 720h-6Z" fill="#8a3a20"/><path d="M{sx-13} -190h26v60h-26Z" fill="#e2b04a"/></g>'
            add(_svgn(1200,1100,b),K(0))
        add(_svg('zhou1',1200,760,_bowl(1)),K(0))
        if rot: cv=cv2.warpAffine(cv,cv2.getRotationMatrix2D((x,y+200*s),rot,1),(1920,1080),flags=cv2.INTER_LINEAR)
        if a<1: cv*=a
        if sil: cv[...,:3]=cv[...,:3]*(1-sil)+cv[...,3:]/255*np.array((38,58,84),np.float32)*sil
        ov(V,cv,0,0)
        if steam: # 热气
            m=np.zeros((270,480),np.float32)
            for i in range(7): u=(c.T*.45+i*.143)%1; px=x+(-330+110*i)*s+30*s*math.sin(c.T*2+i*2+u*5); py=y-40*s-330*s*u; cv2.ellipse(m,(int(px/4),int(py/4)),(max(1,int((26+50*u)*s/4)),max(1,int((60+40*u)*s/4))),0,0,360,.55*math.sin(math.pi*u),-1)
            m=cv2.resize(cv2.GaussianBlur(m,(0,0),max(1.5,7*s)),(1920,1080))[...,None]*steam; V.out[:]=np.clip(V.out*(1-m)+252*m,0,255).astype(np.uint8)
    c.post(f)
def ov2(cv,q): a=1-q[...,3:]/255; cv*=a; cv+=q
def _svgn(w,h,body): # 不进缓存的 _svg，给每帧都变的东西用
    q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert'],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{body}</svg>'.encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(np.float32); q=q if q.shape[2]==4 else np.dstack([q,np.full(q.shape[:2],255,np.float32)]); q[...,:3]*=q[...,3:]/255; return q
# ---------- 吐槽大脸：后面那个人一本正经，受不了的人从镜头前面顶进来，嘴掉出脸外 ----------
_TR=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=.2,eR=-.3,sL=.1,eL=-.3,iR=.1,iL=-.1,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0)
def _tface(o,kind): # 头半径=100，头心(0,0)，朝右画。o 嘴张多大 0~1。kind: hou 吼 / ku 哭着吼 / wu 无语 / sheng 省略脸
    # 他说过第一版「很恐怖」：尖牙、发黑的脸、皱纹、血红大嘴都不许再有。脸要干净明亮，头保持圆的。
    K='#3a2c2c'; P=[]; p=lambda d,f='none',w=0,k=K,op=1,x='':P.append(f'<path d="{d}" fill="{f}" stroke="{k if w else 'none'}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}" {x}/>')
    e=lambda x,y,a,b,f,w=0,k=K,op=1,r=0:P.append(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{k if w else 'none'}" stroke-width="{w}" opacity="{op}" transform="rotate({r} {x} {y})"/>')
    if kind=='sheng': # 省略脸：离得很开的两道弯线，一张小到快没有的嘴
        p('M-58 6Q-44 -8 -26 2M52 0Q68 -10 86 2',w=6.5); p('M12 62Q20 58 29 61L22 74Q17 77 14 72Z','#c4574f',2.6); return ''.join(P)
    if kind in('wu','kun'):
        for x,a in ((-24,25),(48,23)): P.append(f'<clipPath id="w{a}"><path d="M{x-a-4} -8H{x+a+4}V40H{x-a-4}Z"/></clipPath><g clip-path="url(#w{a})">'); e(x,2,a,22,'#ffffff',4); e(x+5,2,6,7,K); P.append('</g>'); p(f'M{x-a-3} -8H{x+a+3}',w=6)
        p('M-46 -26L-6 -28M30 -29L70 -24',w=5); p('M-2 48Q14 40 26 47T50 45',w=5)
        kind=='wu' and p('M84 -52Q66 -26 74 -14Q86 -6 94 -18Q96 -34 84 -52Z','#bfe8f8',2.4,'#6fb2d2'); return ''.join(P)
    if kind=='haqian': # 打哈欠：眼睛眯死，嘴一点点张圆，挤出一滴泪
        p('M-52 -8Q-32 -24 -8 -6M30 -8Q52 -24 76 -8',w=6.5); p('M-54 -34L-14 -42M34 -44L74 -36',w=5); e(14,44+7*o,11+16*o,7+27*o,'#a8443f',4); o>.4 and e(14,56+22*o,8+8*o,3+9*o,'#f7a6a0'); o>.6 and p('M84 4Q96 22 90 34Q80 38 76 28Q76 16 84 4Z','#bfe8f8',2.4,'#6fb2d2'); return ''.join(P)
    if kind=='mo': # 摸鱼：眼珠往边上瞟，嘴角翘一边
        for x,a in ((-26,24),(50,22)): e(x,-6,a,a,'#ffffff',4); e(x+(o-.5)*18,-3,8,9,K)
        p('M-54 -42Q-32 -54 -8 -44M32 -46Q56 -58 78 -44',w=5); p('M-12 42Q18 60 44 36M44 36q8 -3 9 -10',w=5.5); return ''.join(P)
    if kind=='shui': # 睡着，鼻涕泡一大一小
        p('M-50 -6Q-30 10 -8 -6M30 -8Q52 8 74 -8',w=6.5); e(12,46,8,6,'#a8443f',3.4); P.append(f'<circle cx="{34+10*o:.0f}" cy="{36+4*o:.0f}" r="{10+17*o:.0f}" fill="#dff4ff" opacity=".8" stroke="#8cc4de" stroke-width="2.6"/><circle cx="{29+8*o:.0f}" cy="{30-4*o:.0f}" r="{3+3*o:.0f}" fill="#ffffff"/>'); return ''.join(P)
    if kind=='jing': # 吓醒：眼珠缩成一点
        for x,a in ((-26,26),(50,24)): e(x,-8,a,a+3,'#ffffff',4); e(x,-8,4,4.5,K)
        p('M-56 -50L-14 -56M34 -58L76 -50',w=5); e(14,50,11,14+6*o,'#a8443f',4); return ''.join(P)
    if kind=='ka': # 咬牙使劲
        p('M-52 -22L-14 -6L-50 8M76 -24L38 -8L74 6',w=6.5); p('M-18 36H46V60H-18Z','#ffffff',4.5); p('M-2 36V60M14 36V60M30 36V60M-18 48H46',w=2.6); return ''.join(P)
    if kind=='kan': # 盯着屏幕看入迷：大眼睛往下看，眼里有屏幕的反光，嘴微张
        for x,a in ((-26,28),(50,26)): e(x,-6,a,a,'#ffffff',4); e(x-5,3,14,15,K); p(f'M{x-13} -3h10v7h-10Z','#6ff0e0')
        p('M-56 -46Q-34 -54 -12 -46M32 -48Q56 -56 80 -44',w=5); e(16,50,8,6+7*o,'#a8443f',3.4); return ''.join(P)
    for x,a,b,r in ((-26,27,22,-6),(50,24,20,6)): e(x,-10,a,b,'#ffffff',4,r=r)
    p('M-58 -40Q-34 -50 -10 -34M34 -36Q58 -52 80 -36',w=6)
    y1=(46 if kind!='lou' else 74)+(34 if kind!='lou' else 40)*o; M=f'M-20 26Q16 14 54 22Q64 24 62 34L56 {y1-8:.0f}Q54 {y1+4:.0f} 40 {y1+4:.0f}H2Q-12 {y1+4:.0f} -15 {y1-8:.0f}L-28 38Q-30 28 -20 26Z'
    if kind=='lou': p(f'M-60 40Q-46 {y1+20:.0f} 18 {y1+22:.0f}Q74 {y1+20:.0f} 82 40Z','#f6e2d0')
    P.append(f'<clipPath id="mo"><path d="{M}"/></clipPath><g clip-path="url(#mo)">'); p(M,'#a8443f'); e(18,y1+4,30,(y1-26)*.42,'#f7a6a0'); p('M-40 10H76V33Q18 26 -40 38Z','#ffffff'); P.append('</g>'); p(M,w=4)
    if kind=='ku': [(p(f'M{x-8} 8Q{x-14} 50 {x-11+d} 86Q{x-12+d} 104 {x+d} 104Q{x+12+d} 104 {x+11+d} 86Q{x+8} 50 {x+8} 8Z','#bfe8f8',2.2,'#7fc0dc'),p(f'M{x} 22Q{x-3} 60 {x+d} 92',w=3,k='#ffffff')) for x,d in ((-38,-4),(64,4))]
    else: p('M-86 -62Q-104 -36 -96 -24Q-84 -16 -76 -28Q-74 -44 -86 -62Z','#bfe8f8',2.4,'#6fb2d2')
    return ''.join(P)
SIG={} # 每个人自己的崩法：SIG['谁']=f(kind,o)，返回画在脸上的 SVG，头半径 100。眼镜的已经写好，别的在各自的角色文件里登记
_LEFT=[False] # 现在画的是不是要左右翻过来贴：牌子上有字的要自己先反一次
def _sig(who,kind,o):
    if kind=='kan' and people.CAST.get(who,{}).get('glass'): return '<g stroke="#2a2c34" stroke-width="5" fill="none" stroke-linecap="round"><circle cx="-26" cy="-6" r="35"/><circle cx="50" cy="-6" r="33"/><path d="M9 -8h8M83 -8L96 -14"/></g>'
    if kind not in('hou','ku','wu'): return '' if who!='heshen' else SIG[who]('sheng',o) if who in SIG else ''
    if who in SIG: return SIG[who](kind,o)
    if not people.CAST.get(who,{}).get('glass') or kind=='sheng': return ''
    if kind in('wu','kun'): return '<g stroke="#2a2c34" stroke-width="4.5" fill="none" stroke-linecap="round" transform="rotate(5) translate(4 34)"><circle cx="-26" cy="8" r="25"/><circle cx="48" cy="8" r="25"/><path d="M-1 6h24M73 4L92 -8"/></g>' # 滑到脸上
    return f'<g transform="translate(6 {-92-30*o:.0f}) rotate(-17)" stroke="#2a2c34" stroke-width="5" stroke-linecap="round" fill="#dff3fa" fill-opacity=".55"><circle cx="-30" cy="0" r="25"/><circle cx="34" cy="0" r="25"/><path d="M-5 -2h14M59 -4L84 8M-55 -4L-78 6" fill="none"/><path d="M-44 -14L-28 -2L-36 8L-20 18M24 -18L36 -4L30 14" stroke-width="2.6" fill="none"/></g><path d="M-34 -84L-40 -100M8 -88V-106M48 -82L58 -98" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' # 被吼飞，还裂了
def _tucao(who,lv,cry,rig,kw): # cry 这里是 kind
    k=('tc',who,lv,cry,str(rig),str(kw),who=='dama' and _LEFT[0])
    if k not in _big:
        sc=3.4; q=dict(people.LOOK.get(who,{}),eyes='none',mouth='none',**kw); q['rig']=dict(_TR,**(rig or {})); _g=people.CAST[who].get('glass'); _g and people.CAST[who].__setitem__('glass',0 if cry!='sheng' else _g); t=soft.image(who,q,0,0,1.,0,((.45,.55,.70),(.70,.72,.75),(.20,.23,.25),(.06,.06,.06)) if not people.CAST[who].get('glow') else ((-.35,.75,.60),(.90,.93,.95),(.22,.22,.22),(.10,.12,.14)),sc).astype(np.float32); _g and people.CAST[who].__setitem__('glass',_g); R=41*300/185*sc; cx,cy=230*sc,(366-135*300/185)*sc
        w,h=t.shape[1],t.shape[0]; e=_svgn(w,h,f'<g transform="translate({cx+R*.035:.1f} {cy:.1f}) scale({R/100:.4f})">{_tface(lv/4,cry)}{_sig(who,cry,lv/4)}</g>'); _big[k]=(t*(1-e[...,3:]/255)+e,cx,cy,R)
    return _big[k]
def tucao(c,who,t0,x=1480,y=430,r=330,tilt=-9,left=True,kind='hou',say=None,rig=None,calm=False,**kw): # 头心 (x,y)，头半径 r 像素；left 朝左吼。say(秒)→嘴张多大 0~1；说完会自己抖
    u=c.T-t0
    if u<0: return
    o=say(u) if say else (.78+.22*math.sin(u*23)); _LEFT[0]=left; im,cx,cy,R=_tucao(who,int(round(max(0,min(1,o))*4)),kind,rig,kw); s=r/R; k=min(1,u/.16); inn=(1-k)**2*900-34*math.sin(min(1,max(0,(u-.16)/.22))*math.pi); d=1 if left else -1
    z=0. if calm else 1.; a=math.radians(tilt*d+z*1.3*math.sin(u*31)); C_,S_=math.cos(a)*s,math.sin(a)*s; X=x+d*inn+z*5*math.sin(u*47); Y=y+.35*max(0,inn)+z*4*math.sin(u*39); A=np.float32([[-C_*d if left else C_,-S_,0],[-S_ if left else S_,C_,0]]) if left else np.float32([[C_,-S_,0],[S_,C_,0]])
    A[0,2]=X-A[0,0]*cx-A[0,1]*cy; A[1,2]=Y-A[1,0]*cx-A[1,1]*cy; c.post(lambda V:ov(V,cv2.warpAffine(im,A,(1920,1080),flags=cv2.INTER_AREA),0,0))
def xin(c,who,x,y,r,t0,kind='ku',tail=(0,0),**k): # 心里崩、脸上不崩：头上冒一个想法泡，泡里是同一个人在崩。tail 是他头顶的位置
    u=c.T-t0
    if u<0: return
    z=1-(1-min(1,u/.22))**3; W,H=r*1.62*z,r*1.36*z; w=3*math.sin(c.T*3)
    B=[(x+W*.86*math.cos(a)+w,y+H*.84*math.sin(a),r*.46*z) for a in np.linspace(0,6.2832,12)[:-1]]; T_=[(tail[0]+(x-tail[0])*q,tail[1]+(y+H*.8-tail[1])*q,r*s_*z) for q,s_ in ((.10,.055),(.34,.085),(.60,.13))]
    def f(V):
        m=np.zeros((1080,1920),np.uint8); [cv2.circle(m,(int(X),int(Y)),max(1,int(R)),255,-1,cv2.LINE_AA) for X,Y,R in B+T_]; cv2.ellipse(m,(int(x+w),int(y)),(int(W*1.02),int(H*1.02)),0,0,360,255,-1,cv2.LINE_AA); e=cv2.dilate(m,np.ones((9,9),np.uint8)); q=e[...,None]/255.; V.out[:]=(V.out*(1-q)+np.array((96,78,70))*q).astype(np.uint8); q=m[...,None]/255.; V.out[:]=(V.out*(1-q)+np.array((250,246,236))*q).astype(np.uint8)
        g=_F2(c); tucao(g,who,t0-1,x=x+w,y=y-r*.16,r=r*.60*z,kind=kind,**k); o=V.out.copy(); [h_(V) for h_ in g.L]; V.out[:]=(o*(1-q)+V.out*q).astype(np.uint8)
    c.post(f)
class _F2:
    def __init__(s,c): s.T=c.T; s.t=c.t; s.L=[]
    def post(s,f): s.L.append(f)
def chuan(c,L,t0,gap=.28): # 一个传一个：L=[(谁,x,y,r,kind,朝左,rig)…]，隔 gap 秒冒一个，先冒的在后面
    for i,(w,x,y,r,k,l,g) in enumerate(L): tucao(c,w,t0+i*gap,x=x,y=y,r=r,kind=k,left=l,rig=g,tilt=-7 if i%2 else -11)
RIG_ZHI=dict(sR=-2.0,eR=-.2,sL=.3,eL=-.3); RIG_BAO=dict(sR=-2.3,eR=-.7,sL=2.3,eL=.7) # 伸手指人；抱头
def shine(c,x,y,rx,ry,t0=0.,n=7,seed=3,col=(255,255,255)): # 一本正经营业的人身边冒的小亮星
    r=np.random.RandomState(seed); L=[(x+rx*math.cos(a+r.uniform(-.3,.3)),y+ry*math.sin(a+r.uniform(-.3,.3)),r.uniform(.6,1.3),r.uniform(0,6)) for a in np.linspace(math.pi*.95,math.pi*2.05,n)]
    def f(V):
        for X,Y,s,p in L:
            z=s*46*max(0.,.55+.45*math.sin((c.T-t0)*7+p)); i=z*.17; cv2.fillPoly(V.out,[np.int32([(X,Y-z),(X+i,Y-i),(X+z*.72,Y),(X+i,Y+i),(X,Y+z),(X-i,Y+i),(X-z*.72,Y),(X-i,Y-i)])],col,cv2.LINE_AA)
    c.post(f)
import os,kit3
hudof=lambda t:None
def run(mod): # 装好引擎，按命令行干活：n | at 图 秒… | grid 图 起 止 隔 | one 图 秒 | seg 起帧 止帧 前缀
    global frame
    SH=kit.SH
    lib6.hudof=hudof; lib6.POPS=[]
    kit.SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,(bad,SH[-1]['t1'],TOTAL)
    frame=lib6.frame
    if not os.environ.get('OLD'): kit3.install(lib6,mod)
    mod.things_=lambda:tian(hlthings(hxthings())); mod.puff=real.puff
    real.install(mod)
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
    