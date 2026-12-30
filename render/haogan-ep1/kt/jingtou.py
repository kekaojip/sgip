import json
SJ=json.load(open(PRJ+'/shijian.json'));S_=SJ['S'];LL=SJ['L'];La=[l['a'] for l in LL];Lb=[l['b'] for l in LL];Lp=[l['p'] for l in LL] # 旁白时间
PIANMING='好感修仙 · 第一集'
_yu=[None]
def yutu(k): # 一幅斜着下的雨
    r=np.random.RandomState(5);im=np.zeros((600,900,4),np.float32)
    for i in range(300):
        x=r.uniform(-40,940);y=(r.uniform(0,600)+k*75)%600;l=r.uniform(50,130);a=r.uniform(.25,.75)
        for o in (-600,0): cv2.line(im,(int(x*8),int((y+o)*8)),(int((x-l*.13)*8),int((y+o+l)*8)),(255*a,250*a,240*a,255*a),1+(i%5==0),cv2.LINE_AA,3)
    return im.clip(0,255).astype(np.uint8)
def yu(c,z,w=9.,h=6.,x=0.,y=-.3,op=.5): # 有前后的雨幕，门框和人能挡住它
    if CHA is None: k=int(c.T*25+z*3)%8;c.w.bill(tex(f'yu{k}',lambda:yutu(k)),x,z,w,h,c.cam,y=y,fl=36,L=(1,0),out=c.out,op=op,key=-.05)
def waiyu(c,op=.42): [yu(c,z,w,w*.6,0,-.4,op) for z,w in ((7.75,5.),(9.6,7.5),(12.5,11.))]
def dishui_(c,x,z,y0=3.6,y1=.0,t0=0.): # 房顶漏下来的一滴一滴
    u=((c.T-t0)*1.6)%1;Y=y0-(y0-y1)*u*u;c.F(lambda F,J:(F.rib([J(x,Y+.10,z)[0],J(x,Y,z)[0]],J(0,1,z)[1]*.014,(255,246,230),.85,False,ta=.9,tb=.2),F.dot(*J(x,Y,z)[0],J(0,1,z)[1]*.016,(255,250,240),.9,False)))
def yuw(c,o=1.): [yu(c,z,w,w*.62,0,-.5,a*o) for z,w,a in ((1.2,5.,.20),(3.2,8.,.26),(5.6,11.,.30),(7.2,14.,.30))]
def jiao(c,x,z,s,P,y=.0,r=.10,a=.5): # 脚底下的影子，P 是每只脚在牌子上的 (横,高)
    def d(F,J):
        for px,py in P:
            q,k=J(x+px*s,y+py*s,z)
            for m in (1.55,1.25,1.0,.75): F.poly([(q[0]+k*r*s*m*1.25*math.cos(t),q[1]+k*r*s*m*.24*math.sin(t)) for t in np.linspace(0,6.28,25)],(12,16,20),a*.38,False)
    c.F(d)
def hujiao(yaw,s): # 老虎四只脚落在牌子上的位置
    w=math.radians(yaw);R=[]
    for X,Y in ((-.15,-.05),(.15,.01),(-.155,1.02),(.155,1.23)): R.append(((X*math.cos(w)-Y*math.sin(w))*s,(X*math.sin(w)+Y*math.cos(w))*s*math.sin(.05)))
    return R
def hujiao2(q,yaw=-16,s=.98): # 老虎每一刻四只脚真正踩在哪，跟 renwu.hpp 里 hu_ 用同一套步态
    global FOXT
    if 'FOXT' not in globals():
        import re,os;t=open(PRJ+'/yq/renwu/fox.hpp').read();FOXT={k:np.array([float(v) for v in re.findall(r'-?[\d.]+',b)]).reshape(24,4,2) for k,b in re.findall(r'FOX_([QH][LR])\[24\]\[4\]\[2\]=(.*?);',t)}
    ph=2.9*huan_(q,0,2.05);zz=1-huan_(q,1.62,2.0);x=(ph%1)*24;i=int(x)%24;f=x-int(x);w=math.radians(yaw);R=[]
    for k,j,X,Y,st in (('QL',2,-.155,.10,(2,-40)),('QR',2,.155,.10,(2,-40)),('HL',3,-.155,1.04,(-4,-46)),('HR',3,.155,1.04,(-4,-46))):
        v=FOXT[k][i,j]*(1-f)+FOXT[k][(i+1)%24,j]*f;v=np.array(st)*(1-zz)+v*zz;y=Y-v[0]*.0125-(.075 if j==2 else .03);h=max(0,(.64-.143 if j==2 else .625-.055)+v[1]*.0125);R.append(((X*math.cos(w)-y*math.sin(w))*s,(X*math.sin(w)+y*math.cos(w))*s*math.sin(.05),min(1,h/.12)))
    return R
def huodui(c,yan_=1): huo(c,-.25,.10,4.33,1.0);yan_ and yan(c,-.05,.85,4.35,7,.16)
def yingzi(c,x,z): # 火光把人影拖在地上：离火越远越淡
    P=[(-.13,0),(-.17,.35),(-.10,.70),(-.13,.92),(-.30,1.05),(-.31,1.45),(-.20,1.72),(0,1.80),(.20,1.72),(.31,1.45),(.30,1.05),(.13,.92),(.10,.70),(.17,.35),(.13,0)]
    dx,dz=x+.25,z-4.33;l=math.hypot(dx,dz);dx/=l;dz/=l
    c.F(lambda F,J:[F.poly([J(x+dx*b*1.25-dz*a*q,.004,z+dz*b*1.25+dx*a*q)[0] for a,b in P],(10,14,26),.44,False) for q in (1.,1.12)])
def JW_(k,*c): # 第 k 镜，几个机位平均分在整个镜头里，慢慢走
    d=S_[k+1]-S_[k];return [(d*i/max(1,len(c)-1),x) for i,x in enumerate(c)] if len(c)>1 else c[0]
def qs_(c,k): return c.T-S_[k]
def huan_(t,a,b): return ease(min(1,max(0,(t-a)/max(.01,b-a))))
def jitian_(t): # 第一句“每天都会增加一点”里过了几天
    a=Lp[0][2];return 1+sum(t>=a+.2+.38*i for i in range(4))
XZ='一二三四五'
MA=dict(MEN1='第一天|伏风庙')

def dian_(t): # 两道闪电：第一道什么都没有，第二道雨里多了个撑伞的人
    return sum(a*math.exp(-(t-t0)*k) for t0,a,k in ((.42,.75,9),(.54,.5,7),(1.40,.8,9),(1.52,1.,3.2)) if t>=t0)
def ye_(c,q):
    def d(V):
        f=dian_(q);I=V.out.astype(np.float32);g=I.mean(2,keepdims=True);I=I*.45+g*.55;m=np.float32([1.10,.86,.70])*(.30+1.0*min(1.1,f));I=I*m+np.float32([26,16,10])*f;V.out[:]=np.clip(I,0,255).astype(np.uint8)
    c.post(d)
@jing('MIAOW',[(0,(-.10,1.00,-1.0,-.02,1.35,8,1000)),(2.4,(-.02,1.08,1.35,.02,1.25,8,1180)),(3.2,(.0,1.10,2.1,.03,1.25,8,1230))],hud='')
def _(c):
    q=c.T
    if q>=1.40: jiao(c,.04,6.3,1.05,[(-.07,.0),(.07,.0)],0.,.16);ren(c,'k_liu',.04,6.3,1.08,ying=0)
    yuw(c,1.6);ye_(c,q)

@jing('MEN1',(.22,1.05,2.05,.02,1.22,7,1120),hud='')
def _(c): waiyu(c) # 广告那 14 秒的背景：空着的庙门，雨 8 帧一循环
