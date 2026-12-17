# -*- coding: utf-8 -*-
"""七日杀第一集 开头试片。python3 ep1.py film 起 止 输出名 | still 秒… | grid 文件 列 秒…"""
import sys
import plant as PL
from plant import *
FPS=25; CUT=6.72; END=14.72; NF=round(END*FPS)
CUE=[(.12,2.2,'穿越到《七日杀》的第七天'),(2.2,3.95,'你一个人建起了一座'),(3.95,6.55,'号称绝对安全的尸潮防御基地'),(6.85,8.5,'按照教程里的说法'),(8.5,10.35,'只要给发电机加满油'),(10.35,11.6,'今晚的血月'),(11.6,13.1,'你躺着就能过')]
DUSKZ=dict(amb=(.84,.86,.92),sun=(.42,.66,1.0),lamps=(),fog=('#e8b98c',24,150,.80),sky=sky('#5f86a6','#f5cd98','#ffdf9c',-.45,.9),sat=1.02,bright=1.03)
BL=dict(BLOOD,lamps=BLOOD['lamps']+((1.6,BH+2.3,6.9,.20,.40,.62,4.5),),sky=sky('#160a18','#a5302c','#ff7a4c',-1.7,.62))
def mixli(a,b,u):
    if u<=0: return a
    if u>=1: return b
    L=lambda p,q:tuple(x+(y-x)*u for x,y in zip(p,q)); return dict(amb=L(a['amb'],b['amb']),sun=L(a['sun'],b['sun']),lamps=tuple((*l[:3],l[3]*u,l[4]*u,l[5]*u,l[6]) for l in b['lamps']),fog=(mix(a['fog'][0],b['fog'][0],u),*L(a['fog'][1:],b['fog'][1:])),sky=lambda c,W,H:(a['sky'](c,W,H)*(1-u)+b['sky'](c,W,H)*u).astype(np.float32),sat=a['sat']+(b['sat']-a['sat'])*u,bright=a['bright']+(b['bright']-a['bright'])*u)
def kf(t,K_): # 关键点之间缓动
    if t<=K_[0][0]: return K_[0][1]
    for (a,p),(b,q) in zip(K_,K_[1:]):
        if t<b: u=ease((t-a)/(b-a)); return tuple(x+(y-x)*u for x,y in zip(p,q)) if isinstance(p,tuple) else p+(q-p)*u
    return K_[-1][1]
def swing(t,hits): # 锤子角度：往来的方向收着，到点甩出去，慢慢收回来
    a=-1.35
    for h in hits:
        d=t-h
        if -.5<d<-.06: a=-1.35-.22*ease((d+.5)/.44)
        elif -.06<=d<.10: a=-1.57+(d+.06)/.16*2.45
        elif .10<=d<.8: a=.88+.12*math.sin((d-.1)*40)*math.exp(-(d-.1)*9)-2.23*ease((d-.2)/.6)
    return a
def fly(s0,side,d,who,w,cam,out,spin=8.,vs=2.9,**o): # 被打飞：side +1 往左
    y=BH+3.4*d-7.2*d*d; f=min(1,d/1.5); p=bp(s0+.9*f,side*vs*d*(1-.12*d)); g=0.
    if y<g: return (p[0],p[2],d)
    put_man(w,who,p[0],p[2],cam,out,y=y,rot=-side*spin*d,armR=-2.3+.5*math.sin(d*22),armL=2.1+.5*math.cos(d*22),step=d*18,mouth='o')
def burst(w,out,cam,p,d,k=1.):
    if 0<=d<.16: z=(.7+d*5)*k; w.bill(star(),p[0],p[2],1.3*z,1.3*z,cam,y=p[1]-.65*z,fl=36,key=-.6,out=out,L=(1.1,0),rot=d*3,piv=(0,.65*z))
def puff(w,out,cam,x,y,z,s,a,c='smoke',L=(1,.1)):
    t=bake('pf_'+c,200,200,lambda g:[g.fill(np.array([[100+dx+q*math.cos(t),100+dy+q*math.sin(t)] for t in np.linspace(0,6.28,24)]),dict(smoke='#6a6468',dust='#b79a72')[c],.75,7) for dx,dy,q in ((0,0,44),(-34,10,30),(34,8,32),(-10,-30,32),(20,-26,26))],1)
    if a>.02: w.bill(t,x,z,s,s,cam,y=y-s/2,fl=2,op=a,out=out,L=L)
def hat(w,out,cam,x,y,z,rot=0.,s=.62):
    def d(g): 
        P=lambda t:cr(t,3,True); g.shp(P('22,74! 24,30 60,10 100,14 124,44 126,76!'),g.lg([(0,'#ffd84e'),(1,'#dc9a20')],20,0,120,80),3.4,LC); g.shp(P('8,78 60,66 150,74 158,86 120,92 40,92 10,90'),'#ffd84e',3.2,LC); g.shp(P('62,12! 86,8 100,14! 102,64! 66,62!'),'#f7c437',2.6,LC); g.ln(cr('34,56 40,34 54,24',3),4,'#fff6c4',.9)
    w.bill(bake('hat',166,100,d,2),x,z,s,s*.6,cam,y=y,fl=1,out=out,L=(1.06,0),rot=rot,piv=(0,s*.3))
_W={}
def world(op):
    if op not in _W: _W[op]=build(op)
    return _W[op]
_S={}
def genr(w,out,dy,dx=0.): 
    a=np.array(w.gen,np.float64); a[:,[1,8,15]]+=dy; a[:,[2,9,16]]+=dx; out.extend(a.tolist())
# ---------- 镜头一：从他的脸拉到整座基地 ----------
def camA(t):
    P=kf(t,[(0,(2.75,11.42,4.35,1.75,11.12,8.)),(1.25,(2.65,11.45,4.15,1.65,11.12,8.)),(4.6,(-1.0,5.4,-16.6,-2.5,6.6,6.)),(CUT,(-1.5,4.7,-18.0,-2.7,6.65,6.))]); return look_at(*P,kf(t,[(0,1450),(1.25,1450),(4.6,1180),(CUT,1180)]))
def shotA(t,V):
    w=world(True); PL.HC=cam=camA(t)
    if 'A' not in _S: _S['A']=pack(w.T+props(w,camA(CUT)))
    out=[]; HIT=4.05; genr(w,out,0)
    # 你：先敲最后两下，再举矛显摆
    k=max(0,math.sin(t*2*math.pi/.42)) if t<.86 else 0; up=ease((t-.95)/.22)
    if t<.95: put_man(w,'you',2.02,7.6,cam,out,y=BH,flip=True,armR=-1.55-1.0*k,handR='wrench',armL=.3,eyes='open',mouth='grit',brow=-1,look=(3,2),tilt=.10,lean=.05*(1-k))
    else: j=abs(math.sin((t-.95)*7.5))*math.exp(-(t-.95)*.9)*.22; put_man(w,'you',2.02,7.6,cam,out,y=BH,dy=j,flip=True,armR=.18-1.1*up,handR='spear',spa=180+1.1*up*DG-10.3*(1-0)+10.3,armL=.2+1.9*up-(0 if t<2.6 else .9*ease((t-2.6)/.4)),eyes='happy',mouth='grin',tilt=.08*math.sin(t*5))
    # 桥上那只试工的
    s=H1-.62-(HIT-t)*1.25
    if t<HIT: p=bp(max(-.9,s)) ; put_man(w,'gong',p[0],p[2],cam,out,y=BH,step=t*8,armR=-1.4+.1*math.sin(t*6),armL=-1.1,tilt=.1+.08*math.sin(t*5))
    else:
        r=fly(H1-.62,1,t-HIT,'gong',w,cam,out); d=t-HIT-1.42
        if r and d>0:
            for i in range(7): a=i*.9; puff(w,out,cam,r[0]*0+-9.3+math.cos(a)*(.4+1.6*d),.4+2.2*d*(1+.3*math.sin(i*2)),5.2+math.sin(a)*(.4+d),1.1+1.5*d,.9*max(0,1-d/1.0),'dust')
            hat(w,out,cam,-8.9+.9*d,max(0,2.0+5.6*d-6.*d*d),4.9,rot=d*9,s=.7)
    burst(w,out,cam,bp(H1-.55,.1,1.05),t-HIT)
    hammer(w,out,H1,-1,swing(t,[HIT])); hammer(w,out,H2,1,-1.3)
    return w,_S['A'],out,cam,DUSKZ,dict(foc=kf(t,[(0,3.6),(1.25,3.8),(3.0,14),(4.6,24)]),dof=kf(t,[(0,.6),(1.4,.6),(3,.15),(5,.1)]),hud='第7天',shk=7*math.exp(-((t-HIT)/.12)**2)*(t>=HIT))
# ---------- 镜头二：加油，躺下，血月 ----------
def camB(u): return look_at(*kf(u,[(0,(2.85,11.5,4.75,1.62,10.98,8.2)),(2.8,(2.6,11.5,4.95,1.62,10.98,8.2)),(4.1,(5.3,11.5,7.0,-1.2,10.45,7.25)),(8.,(4.75,11.42,7.05,-1.2,10.5,7.25))]),1330)
def propsB(w,cam):
    out=[]
    for k,(x,z,s,v) in enumerate(((-64,-34,1.5,0),(-70,-19,1.7,1),(-62,-6,1.4,2),(-72,8,1.7,3),(-63,22,1.5,1),(-74,36,1.7,0),(-60,-48,1.5,2),(-66,50,1.6,3))): w.bill(far_house(v),x,z,9*s,7.1*s,cam,y=-.4,fl=2,out=out,flip=bool(k%2))
    c2=camB(0)
    for k,(x,z,s,v) in enumerate(((-46,52,1.5,0),(-33,60,1.6,1),(-20,50,1.4,2),(-6,62,1.6,3),(7,54,1.4,0),(20,60,1.6,1))): w.bill(far_house(v),x,z,9*s,7.1*s,c2,y=-.4,fl=2,out=out,flip=bool(k%2))
    for x,z,s,v in ((-24,-9,1.1,0),(-30,14,1.2,1),(-21,20,1.,0),(-34,-20,1.2,1),(-17.5,9,1.,1)): w.bill(deadtree(v),x,z,5.6*s,8.5*s,cam,y=-.1,fl=3,out=out)
    return out
QK=['hushi','gong','pang','ban','hua','nai','hushi','pang','ban']; T0=4.55; GAP=.78; LEAK=3 # 第四只漏过去，归第二台
def shotB(t,V):
    u=t-CUT; w=world(False); PL.HC=cam=camB(u)
    if 'B' not in _S: _S['B']=pack(w.T+propsB(w,camB(4.4)))
    out=[]; red=ease((u-3.05)/.95); li=mixli(DUSKZ2,BL,red); run=u>2.35
    genr(w,out,(.018*math.sin(u*70) if run else .006*math.sin(u*30)*(u>.4)),(.010*math.sin(u*83) if run else 0))
    gx,gz=w.gp
    if run:
        for i in range(9): a=((u-2.35)*1.5+i/9)%1; b=(u-2.35)-a/1.5; b>0 and puff(w,out,cam,gx+.3-.2*a,BH+1.1+1.5*a,gz+.35+.25*a+.1*math.sin(i*2),.22+.6*a,.55*(1-a),L=(.8,.1))
    # 月亮升起来
    if red>0: y=-8+44*ease((u-3.15)/1.6); moon(w,out,cam,-138,y,-15,14)
    # 你
    J0,J1=2.95,3.45; px,pz=2.02,8.1; qx,qz=1.75,7.45
    if u<J0:
        g_=math.sin(u*9)*.05; lift=ease(u/.3); put_man(w,'you',px,pz,cam,out,y=BH,flip=True,armR=-2.4+g_*.5,handR='can',canr=(97-70*lift)+g_*40+(50*ease((u-2.3)/.25)),armL=.25,eyes='half' if .5<u<1.6 else 'happy',mouth='smile' if u<2.3 else 'grin',tilt=.12+.03*math.sin(u*6),lean=.05)
        if .28<u<2.3: # 汽油
            for i in range(10): a=((u*3.2+i/10)%1); w.bill(bake('drop',40,60,lambda g:g.shp(cr('20,4! 34,36 20,56 6,36',3,True),'#e8b04a',3,LC),1.5),px-.43*math.cos(cam[3])+.012*math.sin(i*3),pz+.43*math.sin(cam[3])-.03,.06,.10,cam,y=BH+.86-.17*a,fl=0,out=out,key=-.3,L=(1.05,0))
    elif u<J1: f=(u-J0)/(J1-J0); put_man(w,'you',px+(qx-px)*f,pz+(qz-pz)*f,cam,out,y=BH,dy=1.0*4*f*(1-f)*.36,rot=-.55*f,armR=-2.4,armL=2.3,eyes='happy',mouth='grin',step=1.)
    d=u-J1; HATT=6.35; wk=u>HATT+.18
    if d>=0: put_man(w,'you',qx,qz,cam,out,y=BH,lounge=1,bounce=round(math.exp(-d*5)*math.cos(d*20)*1.6,1),eyes=('open' if wk else 'happy') if u>4.1 else 'happy',look=(2,6) if wk else (0,0),mouth='flat' if wk else 'grin' if u<4.6 else 'smile',tilt=-.16+.03*math.sin(u*2.2)+(.18*ease((u-HATT-.15)/.2)))
    elif u>J0-.1: put_man(w,'you',qx,qz,cam,out,y=BH,dy=max(0,1.3*(1-((u-J0+.1)/.3)**2)),lounge=1,empty=1)
    # 尸潮
    hits=[]; h2=[]
    if u>3.3:
        q=np.random.RandomState(2)
        for k,who in enumerate(QK):
            T=T0+k*GAP; s=H1-.62-(T-u)*2.1; a=dict(armR=-1.5+.2*math.sin(u*9+k),armL=-1.1+.2*math.cos(u*8+k),tilt=.1+.1*math.sin(u*7+k),step=u*13+k)
            if k==LEAK: # 弯腰从锤子底下过去了
                S2=H2-.55; T2=T+(S2-(H1-.62))/2.6
                if u>=T: s=H1-.62+(u-T)*2.6
                if u<T2 and s>-.6: p=bp(s); put_man(w,who,p[0],p[2],cam,out,y=BH,lean=.35*ease(1-abs(u-T)/.35),**a)
                elif u>=T2: fly(S2,-1,u-T2,who,w,cam,out,vs=3.2); 
                h2.append(T2); burst(w,out,cam,bp(S2,-.1,1.05),u-T2); continue
            hits.append(T)
            if u<T:
                if s>-.9: p=bp(s); put_man(w,who,p[0],p[2],cam,out,y=BH,**a)
            else: fly(H1-.62,1,u-T,who,w,cam,out); burst(w,out,cam,bp(H1-.55,.1,1.05),u-T)
        X0,X1,zf,zb=-9.,-14.2,-.75,.6
        for k in range(8): f=((k/8+u*.16)%1); put_man(w,QK[(k*2)%9],X1+(X0-X1)*f,zb,cam,out,y=5+5*f+.12,step=u*12+k,armR=-1.5,armL=-1.2)
    hammer(w,out,H1,-1,swing(u,hits)); hammer(w,out,H2,1,swing(u,h2) if h2 else -1.35)
    # 安全帽掉到脚边
    e=u-HATT+.55
    if e>0:
        f=min(1,e/.55); b=max(0,e-.55); y=2.6*(1-f*f) if f<1 else abs(math.sin(b*9))*.30*math.exp(-b*5); hat(w,out,cam,-.9+2.72*f,BH+.50+y,5.6+1.86*f,rot=(-7*(1-f) if f<1 else .5*math.sin(b*16)*math.exp(-b*4)),s=.5)
    shk=sum(3.2*math.exp(-(u-h)*16) for h in hits+h2 if 0<=u-h<.5)+(6*math.exp(-(u-J1)*14) if u>=J1 else 0)+(5*math.exp(-(u-HATT)*18) if u>=HATT else 0)
    return w,_S['B'],out,cam,li,dict(foc=kf(u,[(0,3.1),(3,3.2),(4.4,4.4),(8,4.)]),dof=.35,hud='第7天' if u<3.3 else '第7天 · 血月',shk=shk)
DUSKZ2=dict(DUSKZ,sky=sky('#5f86a6','#f5cd98','#ffdf9c',-1.75,.95))
_V=[]
def render(i,ss=1.3):
    if not _V: _V.append(View(ss=ss,span=58.,so=(-2,4,6)))
    V=_V[0]; t=i/FPS; w,st,out,cam,li,o=(shotA if t<CUT else shotB)(t,V)
    k=o.pop('shk',0.); r=np.random.RandomState(i); c=list(cam); c[3]+=k*r.uniform(-1,1)/cam[5]; c[4]+=k*r.uniform(-1,1)/cam[5]
    cue=next((c_ for a,b,c_ in CUE if a<=t<b),''); return V.draw(w,st,out,tuple(c),li=li,cue=cue,**o)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='film': a,b=int(sys.argv[2]),int(sys.argv[3]); film(sys.argv[4]+'.mp4',lambda i:render(a+i),b-a,FPS)
    elif m=='grid':
        n=int(sys.argv[3]); L=[]
        for s in sys.argv[4:]: t0=time.time(); q=cv2.resize(render(round(float(s)*FPS)),(1920//n,1080//n),interpolation=cv2.INTER_AREA); cv2.putText(q,s,(8,1080//n-10),0,.6,(0,255,255),2); L.append(q)
        print('末帧',round(time.time()-t0,2),'秒'); 
        while len(L)%n: L.append(np.zeros_like(L[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
