# -*- coding: utf-8 -*-
"""查案片 02 马良真仙下凡 整片镜头表。python3 film_ml.py n | at 文件 秒… | grid 文件 起 止 隔 | one 文件 秒 | seg 起帧 止帧 前缀。时间全跟 sp.json、beats.json 走"""
from mlcast import *
import mlcast
_t=mlcast._t
R_=look_at;DAYL=dict(DAY,fog=('#e8ecea',40,400,.3));INL=dict(CJL,lamps=(),fog=('#8a8a8a',90,900,.1));NGT=dict(NIGHT,fog=('#33455f',40,400,.4))
LI={}
def li(k):
    if k not in LI:
        b=dict(NGT if k in('YUE','YUEY','BNG','BAO') else INL if k in('DIA','SHL','MIS','MAP','MAR') else DAYL);LI[k]=b;real.NAME[id(b)]=k
    return LI[k]
D_=real.DAYL
real.REL.update(ZHE=((.60,.50,.54),(.22,.24,.32),(.24,.14,.24),None),KEN=((.58,.58,.60),(.24,.30,.36),(.12,.16,.20),None),XUE=((.34,.32,.52),(.08,.10,.40),(.10,.10,.46),None),XIY=((.54,.56,.66),(.16,.32,.50),(.10,.20,.34),None),MAP=((.46,.50,.56),(.20,.26,.32),(.10,.20,.34),(0,1.,6.6,(.06,.20,.34),2.2)),MAR=((.28,.26,.52),(.10,.12,.38),(.08,.08,.40),None),YUNL=D_,DAY=D_,BIL=D_,
 DIA=((.48,.54,.60),(.24,.34,.44),(.12,.20,.30),None),XUR=((.40,.36,.56),(.10,.14,.46),(.10,.10,.40),None),YUE=((.56,.58,.60),(.20,.28,.36),(.24,.20,.14),None),YUEY=((.56,.57,.58),(.24,.27,.32),(.24,.20,.14),None),BAO=((.52,.46,.44),(.22,.18,.18),(.26,.20,.22),None),BNG=((.62,.50,.38),(.36,.28,.16),(.40,.30,.14),(0,3.,9.,(.52,.40,.18),7.)),MIS=((.46,.50,.44),(.16,.26,.22),(.16,.24,.14),(0,.8,5.8,(.14,.34,.42),2.6)),SHL=((.62,.66,.68),(.33,.38,.40),(.24,.28,.26),None))
real.DIR.update(SHL=(-.3,.6,-.2),DIA=(-.3,.7,.4),MAP=(-.2,.8,.4),MAR=(0,.8,.3),MIS=(0,-.1,.8),BNG=(.1,.5,-.2),XUE=(-.4,.4,-.5))
one=(1,1,1);real.TINT.update(YUNL=one,DAY=one,BIL=one,BAO=(.34,.30,.30),XUR=(.40,.36,.62),YUEY=(.74,.74,.76),YUE=(.78,.80,.84),ZHE=(.6,.5,.55),KEN=(.8,.8,.82),XUE=(.3,.3,.6),XIY=(.8,.84,1),MAP=one,MAR=one,DIA=one,BNG=one,MIS=one,SHL=one)
kit.SH.clear()
def sh(a,f0,b,f1,st,lt,cams,**k):return tk(n_(a),f0,n_(b),f1,st,li(lt),[(n_(q[0]),q[1],q[2],q[3]) for q in cams],**k)
def on(c,k,f=0.,d=.3):return ease((c.T-t_(k,f))/d)
def in_(c,a,f0,b,f1,d=.25):return on(c,a,f0,d)*(1-on(c,b,f1,d))
def h_(c,a,f0,f1):return t_(a,f0)<=c.T<t_(a,f1)
def F_(k,f):return T(n_(k),f)
def seg(k):return T(n_(k),0),T(n_(k),1)
def go(c,a,b,x0,x1): # 匀匀地从 x0 走到 x1，返回 x 和在不在走
    u=min(1,max(0,(c.T-a)/(b-a)));return x0+(x1-x0)*u,0<u<1
def bob(c,p=0.,a=.06,w=2.1):return a*math.sin(c.T*w+p)
def chuan(c,x,y,z,a=1.,s=1.): # 御风的一团小云
    if isinstance(c,Dry):return
    real.cloud(c,x,y-.10,z+.06,1.7*s,int(abs(x)*3)%4,.85*a)
# ======================== 一 · 那句话 ========================
def HB(c,x,z,**o):c.M('hq',x,z,**dict(dict(eyes='open',mouth='flat',armR=-1.15,eR=-.25,armL=.12,handR=HBR,fR='fist'),**o))
def MW(c,x,z,**o):c.M('mlw',x,z,**dict(dict(eyes='half',mouth='flat',flip=True,armR=-.2,armL=.1),**o))
def ash(c,n=16,a=.7): # 炸过以后飘着的灰
    c.F(lambda F,J:[F.dot(*J(-6+12*((i*.618+c.T*.03)%1),4.2*((c.T*.07+i*.37)%1),4.5+(i%5))[0],J(0,1,5)[1]*.016,(120,120,130),a*(1-((c.T*.07+i*.37)%1)),False) for i in range(n)])
@sh('01a',0,'01a',1,'KENG','KEN',[('01a',0,R_(-.15,1.5,2.35,.12,1.33,6,1500),3.6),('01a',1,R_(-.05,1.52,2.75,.22,1.36,6,1500),3.2)])
def _(c): # 开口第一句就是他说的
    y=.10+bob(c,0,.03);HB(c,-.86,5.7,eyes='wide' if c.T<t_('01a',.3) else 'open',brow=.7,look=(4,0),mouth='flat',armR=-1.25);MW(c,1.0,5.8,y=y,mouth='talk',eyes='half',brow=-.3,armR=-1.3+.18*math.sin(c.T*5)*h_(c,'01a',.2,.95),eR=-.5,tilt=-.08,lean=.10,look=(-3,2),fR='point');ash(c)
    tag(c,'动画还没演到','剧透，慎入',-1.9,2.55,5.7,1-on(c,'01a',.98,.2),'#e0584a')
@sh('02a',0,'02b',1,'KENG','KEN',[('02a',0,R_(.1,1.6,-.3,.0,1.55,6,1200),6),('02a',1,R_(.15,1.6,.1,.1,1.5,6,1240),5.6),('02b',1,R_(-.15,1.55,.9,-.25,1.38,6,1300),5)])
def _(c):
    y=.10+bob(c,0,.03);HB(c,-1.0,5.7,eyes='open',brow=.5,look=(3,0),armR=-1.1-.35*in_(c,'02b',.35,'02b',1.),eR=-.35);MW(c,1.25,5.8,y=y,eyes='half',armR=-.3 if c.T<t_('02a',.35) else -2.5,armL=.3,eR=-.1,fR='point',mouth='smile' if c.T>t_('02a',.5) else 'flat',tilt=-.10,look=(0,-4) if h_(c,'02a',.45,1.) else (0,0));ash(c)
    a,b=seg('02a')[0],seg('02b')[1];JI(c,'2j',[(a,dict(turn=.8,sm=.6)),(t_('02a',.05),dict(rx=42,ry=-26,turn=.9,rot=4)),(t_('02a',.42),dict(ry=-52,rx=30,ly=-4,es=1.15,br=.8)),(t_('02a',.98),dict(rx=40,ry=-12,ly=0,es=1.,br=.3)),(t_('02b',.45),dict(rot=8,es=1.18,lx=3,rx=20,ry=8)),(t_('02b',.8),dict(rot=0,es=1.,turn=0))],a,b,-3.6,5.0,walk=[(a,a+1.15,1.15)],hop=[(t_('02a',.62),.34,.16)])
    tag(c,'马良','真仙，天上下来的',1.25,2.35,5.8,in_(c,'02a',.12,'02b',.15),'#e0584a');tag(c,'韩立','凡人修仙传的主角',-1.0,2.25,5.7,in_(c,'02b',.05,'02b',1.3),'#5cc0a0')
def MLF(c,x,y,z,**o):c.M('ml',x,z,**dict(dict(eyes='half',mouth='flat',y=y,armR=-.3,armL=.3,contact=0),**o))
@sh('03a',0,'03b',.42,'YUN','YUNL',[('03a',0,R_(-2.2,1.0,1.4,.3,3.9,9,1050),8),('03a',1,R_(-1.8,1.2,2.2,.2,3.1,9,1200),7),('03b',.42,R_(-1.4,1.4,3.6,.15,2.75,9,1350),5)],fade=.3)
def _(c): # 从天上下来
    u=ease((c.T-seg('03a')[0])/1.5);y=6.0-3.9*u;chuan(c,.2,y,9.);MLF(c,.2,y,9.,eyes='half',tilt=-.08,armR=.5 if c.T<t_('03b',.18) else -1.6,armL=.5,eR=-.2,look=(-3,3),brow=-.3)
    c.F(lambda F,J:(F.rib([J(.2,y+1.4+k*.55,9.1)[0] for k in range(14)],J(.2,y,9)[1]*1.5*(1-u),(255,250,225),.8*(1-u),ta=.05,tb=.6),F.glow(*J(.2,y+1,9)[0],J(.2,y,9)[1]*2.2,(255,240,210),.6*(1-u)),c.T>t_('03b',.18) and F.glow(*J(.85,y+.95,8.8)[0],J(0,1,9)[1]*.45,RED2,.9*on(c,'03b',.18,.4))))
@sh('03b',.42,'04a',.42,'YUN','BAO',[('03b',.42,R_(-.6,2.1,4.3,.1,2.95,9,1150),5),('03b',1,R_(-.4,2.3,5.0,.1,2.75,9,1330),4),('04a',.42,R_(-.2,2.4,5.2,.2,2.75,9,1330),4)])
def _(c): # 天地拿符文捆他
    y=2.1+bob(c,0,.04);a=on(c,'03b',.44,.35);cough=h_(c,'03b',.80,1.05) or h_(c,'04a',.0,.16);sq=.5+.5*on(c,'03b',.6,.4);j=.05*math.sin(c.T*38)*cough
    MLF(c,.2+j,y,9.,eyes='strain' if cough or h_(c,'03b',.52,.8) else 'half',mouth='o' if cough else 'teeth' if c.T<t_('04a',.1) else 'frown',lean=.24*cough+.05,hy=7*cough,armR=-1.5 if c.T<t_('03b',.55) else -.9 if cough else .15,eR=-1.6 if cough else -.2,armL=.25,tilt=.12*cough,brow=.8 if c.T<t_('03b',1) else -.4)
    def g(F,J):
        chains(F,J,.2,y-.12,9.,c.T,a,.72,3,sq);skychain(F,J,.2,y,9.,c.T,a*(1-.4*on(c,'03b',.9,.4)))
        mx,my=.2+.05+.10*cough,y+1.03-.05*cough;bl=on(c,'03b',.80,.15);k=J(0,y,9)[1]
        if bl>.02:F.rib([J(mx+.05+.02*math.sin(v*4),my-.30*v*bl,8.8)[0] for v in np.linspace(0,1,8)],k*.055,(30,20,200),.98*bl,False,ta=.05,tb=.3)
        for i in range(16):
            u=(c.T-t_('03b',.80)-(i%8)*.05-(.45 if i>7 else 0))/.7
            if 0<u<1:p,k=J(mx+(.35+.5*(i%4)/3)*u,my-.05*(i%3)+.25*u-1.5*u*u,8.7);F.dot(*p,k*(.030+.012*(i%3)),(36,24,215),1-u*u,False)
        0<c.T-t_('03b',.46)<.4 and F.glow(*J(.2,y+.6,9.2)[0],J(0,1,9)[1]*1.6,PURP,.6*(1-(c.T-t_('03b',.46))/.4))
    c.F(g);shake(c,t_('03b',.5),9)
@sh('04a',.42,'04b',1,'SHU','SHL',[('04a',.42,R_(-.8,1.5,.9,-.1,1.15,5,1330),4),('04a',1,R_(-.6,1.45,1.3,.0,1.1,5,1360),3.6),('04b',1,R_(-.35,1.4,1.5,.15,1.1,5,1380),3.4)],fade=.25)
def _(c): # 往回翻
    a,b=F_('04a',.42),seg('04b')[1];JI(c,'4j',[(a,dict(rx=-22,ry=-9,turn=0,ly=-3,br=.7,sm=-.2,rot=-5)),(t_('04a',.75),dict(rot=5,lx=-2)),(t_('04a',.95),dict(rx=24,ry=26,turn=.6,ly=0,lx=0,rot=0,br=0,sm=.9)),(t_('04b',.1),dict(rx=50,ry=-4,rot=8)),(t_('04b',.45),dict(rx=14,ry=-18,rot=-4)),(t_('04b',.8),dict(rx=50,ry=-2,rot=8))]+blink(t_('04a',.6)),a,b,-.95,4.55)
    BOOK(c,.62,1.02,4.7,1.75,'b0','第2426章','斩仙（上）','',rate=2.6*(c.T>t_('04b',.05)));STAND(c,.62,4.85)
def STAND(c,x,z): # 书架台
    IM(c,'std',260,150,lambda g:g.add('<path d="M20 10H240V34H20Z" fill="#7a4a30"/><path d="M36 34H60L44 146H20ZM200 34H224L240 146H216Z" fill="#5d3826"/><path d="M50 80H210V94H50Z" fill="#6a412b"/>'),x,.33,z,1.25,1.,2.,key=.0)
# ======================== 二 · 屠城 ========================
@sh('05a',0,'05a',.29,'SHU','SHL',[('05a',0,R_(.3,1.35,2.0,.5,1.08,5,1400),2.8),('05a',.29,R_(.38,1.3,2.35,.6,1.06,5,1420),2.5)],fade=.3)
def _(c):
    a,b=seg('05a')[0],F_('05a',.29);JI(c,'5j',[(a,dict(turn=.8,sm=.5,rx=30,ry=10)),(t_('05a',.02),dict(rx=46,ry=-14,rot=4,br=.4))],a,b,-.75,4.55);BOOK(c,.72,1.08,4.7,1.75,'b1','第2397章','祸水东移');STAND(c,.72,4.85)
@sh('05a',.29,'05a',.62,'CITY','XIY',[('05a',.29,R_(-.4,2.4,-1.5,.0,3.9,16,1050),9),('05a',.62,R_(-.2,1.9,1.4,.0,3.7,16,1100),8)])
def _(c): # 还没出事的时候
    c.F(lambda F,J:[F.dot(*J(-4+8*((i*.37+c.T*.05)%1),2.5+2.5*((i*.61)%1),9+i%6)[0],J(0,1,9)[1]*.02,(150,210,255),.6,False) for i in range(14)]);tag(c,'盖灵城','角蚩族的城',0,6.9,30,in_(c,'05a',.31,'05a',.60))
@sh('05a',.62,'05a',1,'CITY','XUE',[('05a',.62,R_(.5,1.7,-1.2,.0,2.9,14,980),7),('05a',1,R_(.3,1.35,.9,-.1,2.3,12,1120),6)],fade=.12)
def _(c): # 说没就没：只剩空街
    a,b=F_('05a',.62),seg('05a')[1];JI(c,'5k',[(a,dict(turn=.9,es=1.25,br=1,sm=-.2,rx=20,ry=12)),(a+.55,dict(turn=-.9)),(a+1.35,dict(turn=.5,es=1.32,hy=5,rx=8,ry=2,qx=-8,qy=2)),(a+2.1,dict(turn=-.4,ly=-3))],a,b,-.55,5.6,walk=[(a,a+.7,.35)],crumbs=[a+.35],talk=False)
    c.F(lambda F,J:(redfall(F,J,c.T,1.),[F.dot(*J(-3+6*((i*.618+c.T*.06)%1),3.5*((c.T*.16+i*.37)%1),4+i%7)[0],J(0,1,6)[1]*.02,(60,70,255),.8*(1-((c.T*.16+i*.37)%1)),False) for i in range(26)]));dim(c,.10*in_(c,'05a',.62,'05a',.7,.1),(40,30,200))
@sh('06a',0,'06a',1,'CITY','XUE',[('06a',0,R_(-1.0,1.2,4.6,.3,11.6,26,1150),20),('06a',1,R_(-.8,1.3,6.2,.3,12.6,26,1400),20)])
def _(c): # 城楼顶上一个黑点，头上悬着血印
    y=11.4+bob(c,0,.12);MLF(c,.3,y,24.,size=1.9,mouth='talk',eyes='half',brow=-.4,armR=-1.4+.2*math.sin(c.T*4),eR=-.2,fR='point',look=(-2,5),armL=.5);SEALB(c,.3,y+6.2+bob(c,1,.15),24.6,4.2);c.F(lambda F,J:(redfall(F,J,c.T,.9,8,-16,17,30,20),[F.rib([J(.3+(2+3.5*u)*math.cos(v),y+1.6+(2+3.5*u)*math.sin(v)*.5,24)[0] for v in np.linspace(0,6.28,40)],J(0,10,24)[1]*.10,RED2,.6*(1-u),ta=.02,tb=.02) for k in range(3) for u in [((c.T*.7+k/3)%1)]]))
@sh('06b',0,'06b',1,'CITY','XUE',[('06b',0,R_(-.7,9.9,19.4,.35,10.9,24,1250),5),('06b',.42,R_(-.5,10.1,20.3,.35,11.0,24,1350),4),('06b',1,R_(-.4,10.2,20.9,.35,11.0,24,1400),3.4)])
def _(c): # 三天
    y=10.+bob(c,0,.05);f=c.T;n=3 if f<t_('06b',.40) else 0;MLF(c,.3,y,24.,mouth='talk',eyes='half',brow=-.5,armR=-2.1 if n else -1.45+.25*math.sin(f*3.2),eR=-.75 if n else -.1,handR=people.fing(3) if n else None,fR='fist' if n else 'point',armL=.35,tilt=-.10 if n else .06,look=(-3,3));SEALB(c,1.75,y+1.9+bob(c,2,.07),24.8,1.25,1.,.12);c.F(lambda F,J:redfall(F,J,c.T,.9,7,-14,15,34,22))
MO=[lambda:0.,lambda:t_('07a',.52),lambda:t_('07a',.70),lambda:t_('07a',.90)]
@sh('07a',0,'07a',1,'MAPT','MAP',[('07a',0,R_(.2,3.2,.9,-.1,.6,7.0,1230),6),('07a',1,R_(.1,2.9,1.4,-.1,.55,7.1,1250),6)])
def _(c): # 地图上的灯一片片灭
    a,b=seg('07a');JI(c,'7j',[(a,dict(turn=.4,sm=0,br=.4)),(t_('07a',.2),dict(turn=-.6,rx=30,ry=6)),(t_('07a',.52),dict(turn=.2,es=1.2,ly=4)),(t_('07a',.70),dict(turn=.6,es=1.3,rot=-4)),(t_('07a',.90),dict(turn=.95,es=1.32,br=1,sm=-.6,rx=14,ry=0,qx=-14,qy=0))],a,b,-2.35,4.7,size=.80)
    c.F(lambda F,J:[0<c.T-m()<.9 and (F.glow(*J(x,.6,z)[0],J(x,.6,z)[1]*1.1*(1-(c.T-m())/.9),RED2,1.),real.puff(F,J,x,z-.3,(c.T-m())/.9,1,8,.8,5),real.puff(F,J,x,z-.3,(c.T-m())/.9,-1,8,.8,6)) for (x,z),m in list(zip(mlsets.CT,MO))[1:]]);tag(c,'盖灵城','空了',-2.55,1.1,6.2,on(c,'07a',.0,.2),'#e0584a')
def beast(k): # 上古真灵：只给正脸剪影和一双眼
    def d(g):
        P=dict(long='M60 430C70 300 150 250 200 230C190 170 214 130 246 116C230 84 190 70 150 74C160 40 214 34 250 62C262 76 268 90 272 104H348C352 90 358 76 370 62C406 34 460 40 470 74C430 70 390 84 374 116C406 130 430 170 420 230C470 250 550 300 560 430Z',peng='M10 150C90 96 180 110 240 176C250 130 280 100 310 84C340 100 370 130 380 176C440 110 530 96 610 150C570 160 560 180 566 204C530 196 520 214 526 240C486 232 470 250 474 280C440 276 420 300 400 430H220C200 300 180 276 146 280C150 250 134 232 94 240C100 214 90 196 54 204C60 180 50 160 10 150Z',yuan='M20 430C24 300 90 230 180 210C176 130 230 70 310 70C390 70 444 130 440 210C530 230 596 300 600 430Z')[k]
        E=dict(long=((276,166),(344,166)),peng=((292,140),(328,140)),yuan=((262,170),(358,170)))[k]
        i=g.id();g.d.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset=".48" stop-color="#14131c"/><stop offset="1" stop-color="#4c4358" stop-opacity="0"/></linearGradient>')
        g.add(f'<path d="{P}" fill="url(#{i})"/>'+''.join(f'<path d="M{x-20} {y-(8 if n else 0)-(0 if n else -0)}L{x+20} {y-(0 if n else 8)*-1-(0 if n else 8)}Q{x} {y+16} {x-20} {y-8 if n else y-8}Z" fill="#ffca4a"/><ellipse cx="{x}" cy="{y}" rx="4.4" ry="7" fill="#17161f"/>' for n,(x,y) in enumerate(E)))
        if k=='long':g.add('<path d="M284 206Q310 220 336 206M250 190C220 200 196 226 190 262M370 190C400 200 424 226 430 262" stroke="#6a6a8c" stroke-width="5" fill="none"/>')
        if k=='peng':g.add('<path d="M298 160L310 196L322 160Z" fill="#c9a04a"/>')
        if k=='yuan':g.add('<path d="M270 226Q310 206 350 226M282 222l6 18l8 -20M338 222l-6 18l-8 -20" stroke="#8a8aa8" stroke-width="5" fill="none"/>')
    return d
@sh('08a',0,'08b',.38,'YUN','BAO',[('08a',0,R_(-.8,1.6,-3.0,.3,4.2,22,950),14),('08a',1,R_(-.6,1.6,-1.0,.3,5.2,22,1000),14),('08b',.38,R_(-.4,1.6,.0,.3,5.2,22,1040),14)],fade=.3)
def _(c):
    f=c.T;y=2.6+bob(c,0,.06);rise=lambda k:ease((f-t_('08a',k))/.8)
    for i,(k,x,z,w,q) in enumerate((('long',-9.2,26,15.,.12),('peng',.6,33,23.,.38),('yuan',10.6,27,15.,.62))):IM(c,k,620,470,beast(k),x+.2*math.sin(f*.8+i),-6.+w*.36+6*rise(q)-(4.4 if k!='peng' else 1.6)+.15*math.sin(f*1.1+i),z,w,min(1,rise(q)*2),2.,key=.1);c.F(lambda F,J,x=x,z=z,w=w,q=q:rise(q)>.5 and F.glow(*J(x,4,z)[0],J(x,4,z)[1]*w*.35,(150,110,90),.16))
    MLF(c,.3,y,9.5,rear=True,armR=-.9 if f>t_('08b',0) else .3,armL=.9 if f>t_('08b',0) else .3);chuan(c,.3,y,9.5)
    c.F(lambda F,J:f>t_('08b',0) and [(lambda u,P:(F.rib(P,J(0,3,16)[1]*.5*(1-u),(255,190,150) if i%2 else RED2,.9*(1-u),False,ta=.2,tb=.2),F.glow(*P[len(P)//2],J(0,3,16)[1]*2.4*(1-u),(255,210,180),.7*(1-u))))(((f*1.9+i*.37)%1),[J(.3+(X-.3)*v,y+1+(4-y)*v+.5*math.sin(v*9+f*20+i),9.5+17*v)[0] for v in np.linspace(0,1,16)]) for i,X in enumerate((-9,.8,11))])
@sh('08b',.38,'08b',1,'YUN','YUEY',[('08b',.38,R_(-.6,1.8,-1.2,.3,3.6,22,980),14),('08b',1,R_(-.5,1.8,-.4,.3,3.4,22,1000),14)],fade=.35)
def _(c): # 静了，三头都没影
    y=2.6+bob(c,0,.06);MLF(c,.3,y,9.5,armR=.2+.5*math.sin(c.T*7)*h_(c,'08b',.55,.85),armL=.3,flip=True,look=(0,3),eyes='half');chuan(c,.3,y,9.5);a,b=F_('08b',.38),seg('08b')[1]
    chuan(c,-2.9,.92,7.2,1,1.1);JI(c,'8j',[(a,dict(turn=.9,es=1.25,br=.8,sm=0)),(a+.5,dict(turn=-.8)),(a+1.0,dict(turn=.6,rx=30,ry=-22,qx=-30,qy=-22,sm=-.2))],a,b,-2.9,7.2,y=.95,talk=True)
def BF(c,x,y,z,**o):c.M('bf',x,z,**dict(dict(eyes='open',mouth='flat',y=y,armR=.7,armL=.9,contact=0),**o))
def LY(c,x,y,z,**o):c.M('ly',x,z,**dict(dict(eyes='open',mouth='flat',y=y,armR=.7,armL=.9,contact=0),**o))
def wind(F,J,t,z=8.,n=16,d=1,a=.6): # 掠过去的风
    for i in range(n):u=(t*.9+i*.618)%1;y=.6+4.2*((i*.377)%1);X=(7-14*u)*d;zz=z+(i%4);F.rib([J(X+q*d,y,zz)[0] for q in np.linspace(0,1.8,8)],J(X,y,zz)[1]*.03,(255,255,255),a*math.sin(math.pi*u),False,ta=.4,tb=.4)
@sh('09a',0,'09a',1,'YUN','YUNL',[('09a',0,R_(-2.2,2.4,.6,.6,2.7,8,1180),7),('09a',.32,R_(-1.4,2.4,1.6,.3,2.75,8,1230),6.4),('09a',1,R_(-.6,2.4,2.2,.2,2.8,8,1260),6)],fade=.3)
def _(c): # 俩小辈
    f=c.T;y1,y2=2.05+bob(c,0,.10),1.85+bob(c,2,.10);BF(c,-.75,y1,7.8,lean=.16,eyes='open',look=(3,0) if f<t_('09a',.75) else (-2,0),mouth='flat',brow=-.3);LY(c,1.35,y2,7.3,lean=.16,eyes='open',look=(-3,0) if f<t_('09a',.75) else (2,0),mouth='flat' if f<t_('09a',.8) else 'smile');chuan(c,-.75,y1,7.8);chuan(c,1.35,y2,7.3)
    c.F(lambda F,J:(wind(F,J,f),[F.dot(*J(1.35-1.5*((f*.5+i*.13)%1),y2+1.1+.8*math.sin(i*2.1),7.4)[0],J(0,1,7)[1]*.022,(255,240,215),.9*(1-((f*.5+i*.13)%1)),False) for i in range(14)]));tag(c,'冰凤','本体是只冰凤',-.75,y1+2.05,7.8,in_(c,'09a',.26,'09a',1.2),'#8fd0ea');tag(c,'六翼','长翅膀的蜈蚣，长得像韩立',1.35,y2+1.85,7.3,in_(c,'09a',.50,'09a',1.2),'#cfe6ec')
@sh('09b',0,'09b',1,'YUN','YUNL',[('09b',0,R_(.4,2.3,-.6,.3,2.7,8,1130),8),('09b',.6,R_(.6,2.3,.0,.5,2.7,8,1150),7.4),('09b',1,R_(1.0,2.3,-.2,1.4,2.7,8,1130),7.6)])
def _(c): # 不干，跑了
    f=c.T;r=ease((f-t_('09b',.60))/1.0);y1,y2=2.1+bob(c,0,.10),1.95+bob(c,2,.10);no=h_(c,'09b',.38,.66)
    MLF(c,-2.3+.9*r,2.1+bob(c,1,.08),8.,armR=-1.35+.3*math.sin(f*7)*(f<t_('09b',.4)),eR=-.4,mouth='smile' if f<t_('09b',.45) else 'frown',eyes='half' if f<t_('09b',.45) else 'open',brow=0 if f<t_('09b',.45) else 1.,lean=.18*r);chuan(c,-2.3+.9*r,2.1,8.)
    BF(c,1.2+5.6*r,y1+.6*r,8.2,flip=not r>.02,tilt=.14*math.sin(f*17)*no,lean=.25*r,armR=-.9 if no else .8,eyes='closed' if no else 'open');LY(c,2.7+6.2*r,y2+.8*r,7.6,flip=not r>.02,tilt=.14*math.sin(f*17+1)*no,lean=.25*r,armR=-1.1 if no else .8,eyes='closed' if no else 'open');chuan(c,1.2+5.6*r,y1+.6*r,8.2);chuan(c,2.7+6.2*r,y2+.8*r,7.6);c.F(lambda F,J:r>.02 and wind(F,J,f*2,7.,22,1,.9*(1-.5*r)))
def ELD(c,m=0): # 一屋子老怪
    f=c.T;s=lambda i,w=1.1,p=0:math.sin(f*w+i*1.7+p);S=mlsets.SEAT
    P=dict(armR=-.55,armL=.4,eR=-.7);c.M('g1',S[2][0],S[2][1]-.05,chair=True,y=0,**dict(P,eyes='half',mouth='flat',look=(3*s(0),2)));c.M('g2',S[1][0],S[1][1]-.05,chair=True,**dict(P,eyes='open',mouth='flat',look=(4*s(1),0),flip=s(1,.7)<0));c.M('g3',S[3][0],S[3][1]-.05,chair=True,**dict(P,eyes='open',mouth='flat',flip=s(2,.8)>-.2,armR=-1.9 if m==0 else -.6,eR=-1.7 if m==0 else -.7,tilt=.10*s(3)));c.M('g4',S[0][0],S[0][1]-.05,chair=True,**dict(P,eyes='open',mouth='flat' if s(1,2.)<0 else 'o',tilt=.08*s(4),armR=-.9+.5*max(0,s(4,1.6))));c.M('g5',S[4][0],S[4][1]-.05,chair=True,flip=True,**dict(P,eyes='closed' if s(5,.6)>.3 else 'half',mouth='none',tilt=.12*s(5,.8)))
@sh('10a',0,'10a',1,'DIAN','DIA',[('10a',0,R_(-1.5,1.35,-.2,-3.1,1.0,3.4,1350),3.6),('10a',1,R_(-1.7,1.35,.2,-3.1,1.0,3.4,1380),3.3)],fade=.3)
def _(c): # 扒着柱子问一句
    ELD(c);a,b=seg('10a');JI(c,'10j',[(a,dict(turn=-.5,sm=.2,br=.4)),(t_('10a',.35),dict(rx=34,ry=-14,qx=-34,qy=-14,br=1,rot=4)),(t_('10a',.62),dict(rx=22,ry=20,qx=-22,qy=20,turn=.9,rot=9,es=1.18))]+blink(t_('10a',.5)),a,b,-3.35,3.3)
@sh('10b',0,'10b',1,'DIAN','DIA',[('10b',0,R_(-2.2,1.9,-1.4,.0,1.35,7.5,1120),7),('10b',.55,R_(-.4,1.8,-.3,.0,1.3,7.6,1150),6.6),('10b',1,R_(1.6,1.75,-.2,.0,1.25,7.6,1170),6.6)])
def _(c):
    ELD(c);f=c.T;tag(c,'一屋子大乘老怪','各族最能打的',0,2.28,8.4,in_(c,'10b',.12,'10b',.62));c.F(lambda F,J:[F.soft(*J(.10*math.sin(f+i)+.05*i,1.0+.9*((f*.25+i/7)%1),6.4)[0],J(0,1,6.4)[1]*.16*(1+((f*.25+i/7)%1)*2),(210,205,200),.16*(1-((f*.25+i/7)%1))) for i in range(7)])
    if f>t_('10b',.72):[tag(c,'？','',x,1.95 if x else 2.0,z,on(c,'10b',.72+.05*i,.2)*(1-0),'#8a8f96') for i,(x,z) in enumerate(((-3.0,5.6),(1.95,8.2),(3.0,5.6)))]
# ======================== 三 · 案底 ========================
@sh('11a',0,'11a',1,'SHU','SHL',[('11a',0,R_(-.2,1.5,.6,.0,1.12,5,1330),4.2),('11a',.6,R_(-.1,1.45,1.0,.05,1.1,5,1370),3.8),('11a',1,R_(-.25,1.35,1.9,-.15,1.12,5,1420),2.9)],fade=.3)
def _(c):
    a,b=seg('11a');s=t_('11a',.72);JI(c,'11j',[(a,dict(turn=.8,sm=.3,rx=50,ry=-2,rot=6))]+[(a+.35*i,dict(rx=50 if i%2 else 20,ry=-2 if i%2 else -20,rot=7 if i%2 else -2)) for i in range(1,8) if a+.35*i<s-.1]+[(s,dict(rx=50,ry=-14,es=1.32,br=1,sq=1.08,rot=0)),(s+.25,dict(sq=1.,es=1.)),(t_('11a',.86),dict(pg=1,turn=.2,mo=.3,sm=1.,rx=26,ry=27,br=.4))],a,b,-.95,4.55,page=('第2271章','马良'),crumbs=[s])
    BOOK(c,.72,1.05,4.7,1.75,'b2','第2271章','马良',rate=2.8*(c.T<s-.05));STAND(c,.72,4.85)
@sh('12a',0,'12a',1,'GUAN','DAY',[('12a',0,R_(2.2,3.4,-5.0,-.2,3.6,13,1050),12),('12a',.55,R_(1.4,2.2,-1.6,-.1,2.8,13,1150),10),('12a',1,R_(.9,1.75,1.0,-.1,2.1,12,1230),9)],fade=.3)
def _(c):
    f=c.T;tag(c,'九元观','天上的大门派',0,7.6,13,in_(c,'12a',.22,'12a',.80));MLF(c,-.55,.48,11.2,y=.48,contact=1,armR=-.9 if f>t_('12a',.6) else .2,armL=.3,eyes='half',mouth='smile' if f>t_('12a',.8) else 'flat',eR=-1.4)if 0 else c.M('ml',-.55,8.6,eyes='half',mouth='smile' if f>t_('12a',.8) else 'flat',armR=.25,armL=-.2,tilt=-.07);c.M('dizi',1.05,9.6,flip=True,rear=False,eyes='open',armR=-.6);c.M('dao',2.5,9.9,flip=True,armR=-.5);tag(c,'马良','',-.55,2.2,8.6,in_(c,'12a',.62,'12a',1.2),'#e0584a')
@sh('12b',0,'12b',1,'GUAN','DAY',[('12b',0,R_(-1.4,1.8,1.8,-3.6,2.4,12,1150),9),('12b',.45,R_(-1.4,1.8,1.6,-4.0,1.8,10,1180),8),('12b',1,R_(-1.7,1.7,1.0,-4.0,1.4,8,1180),7.4)])
def _(c): # 叛徒揣着宝贝翻墙跑了
    f=c.T;j0,j1=t_('12b',.10),t_('12b',.36);u=min(1,max(0,(f-j0)/(j1-j0)));w=min(1,max(0,(f-j1-.12)/(seg('12b')[1]-j1)));x=-3.4-.8*u-3.0*w;z=12.4-3.0*u-1.8*w;y=2.6*(1-u)+2.0*math.sin(math.pi*u)*.8 if u<1 else 0.
    if f>=j0-.3:c.M('zei',x,z,y=y+(2.4 if f<j0 else 0)*0,flip=True,walk=w>0 and w<1,run=1,eyes='wide' if u<1 else 'open',armR=-1.5,eR=-1.2,handR=HBZ,fR='fist',armL=.9 if u<1 else .5,lean=.15*(w>0),snap=1 if u<1 else 0,contact=1 if u>=1 else 0)
    q=max(0,min(1,(f-t_('12b',.50))/1.5));c.M('dao',.3-1.9*q,10.2-.8*q,flip=True,walk=0<q<1,run=1,armR=-1.7+.3*math.sin(f*11),eyes='wide',mouth='o' if f<t_('12b',.85) else 'teeth',brow=-1)
    c.F(lambda F,J:(0<f-j1<.7 and dust(F,J,x,z,(f-j1)/.7),F.glow(*J(x-.35,y+1.15,z-.2)[0],J(x,1,z)[1]*.5,GRN2,.75),f>j1 and [F.rib([J(x+.25+q_,.4+.45*i,z)[0] for q_ in np.linspace(0,1.1,8)],J(x,1,z)[1]*.03,(255,255,255),.6,False,ta=.5,tb=.3) for i in range(3)]));tag(c,'叛徒','偷了件宝贝',x,2.35+y*.7,z,in_(c,'12b',.05,'12b',.95),'#e0b04a')
@sh('13a',0,'13a',1,'GUAN','DAY',[('13a',0,R_(1.5,1.7,2.4,-.1,1.7,10,1230),6),('13a',.5,R_(1.2,1.65,2.6,-.1,1.6,10,1280),6),('13a',1,R_(.8,1.55,3.0,-.2,1.5,9,1330),5.4)])
def _(c): # 推断：所以是虚线
    f=c.T;x,w=go(c,t_('13a',.40),t_('13a',.95),0,1);c.M('dao',1.7,8.9,flip=True,armR=-1.4 if f>t_('13a',.12) else -.4,fR='point',mouth='talk' if 0 else 'frown',eyes='open',brow=-.8,tilt=.05*math.sin(f*8));c.M('ml',-.35,10.4-2.3*x,eyes='half',mouth='flat' if f<t_('13a',.7) else 'smile',walk=w,armR=.25 if f<t_('13a',.8) else -2.2,eR=-1.4 if f>t_('13a',.8) else -.2,tilt=.10*(f>t_('13a',.8)),armL=-.1)
    dash(c,(1.2,1.5,8.7),(.15,1.35,8.3),in_(c,'13a',.40,'13a',1.3),ease((f-t_('13a',.42))/.5));tag(c,'推断','资料写的是「可能派他」',-.35,2.35,10.4-2.3*x,on(c,'13a',.5,.25),'#e0584a');a,b=seg('13a');JI(c,'13j',[(a,dict(turn=.9,rx=-22,ry=-9,sm=.1,br=.4,rot=-4)),(t_('13a',.45),dict(rx=44,ry=-20,rot=4,br=.7))],a,b,-2.0,6.6)
@sh('14a',0,'14a',1,'GUAN','DAY',[('14a',0,R_(-1.4,1.3,3.4,-2.1,1.02,6.6,1400),3.2),('14a',1,R_(-1.5,1.25,3.8,-2.1,1.0,6.6,1420),2.8)])
def _(c):
    c.M('ml',-.2,8.3,eyes='happy',mouth='smile',armR=-2.5+.25*math.sin(c.T*8),eR=-.4);a,b=seg('14a');JI(c,'14j',[(a,dict(turn=.2,br=.8,sm=-.4)),(t_('14a',.25),dict(rx=-20,ry=-46,eo=0.,rot=-6,hy=4)),(t_('14a',.8),dict(rot=4))],a,b,-2.05,6.3)
@sh('14b',0,'14b',.60,'MAPT','MAR',[('14b',0,R_(.0,3.4,-1.8,.0,2.0,8.0,1050),7),('14b',.60,R_(.0,3.1,-.8,.0,2.0,8.0,1100),6)],fade=.3)
def _(c): # 一整个国，红光漫过去
    f=c.T;u=ease((f-t_('14b',.24))/1.4);MLF(c,0,2.0+bob(c,0,.05),9.6,eyes='half',mouth='smile' if f>t_('14b',.3) else 'flat',brow=-.4,armR=-1.0,armL=1.0,eR=-.8,eL=.8,look=(0,4));SEALB(c,0,4.7+bob(c,1,.06),9.8,1.6,1.)
    def g(F,J):
        for i in range(16):
            a_=i/16*6.28;R=5.6*u;P=[J(R*math.cos(a_+v),.12,7.4+R*.62*math.sin(a_+v))[0] for v in np.linspace(0,.5,10)];F.rib(P,J(0,0,7)[1]*.30*(1-.5*u),RED2,.9*(1-u*.6),ta=.2,tb=.2)
        for i in range(40):q=(f*.35+i*.0618*3)%1;r=np.random.RandomState(i);x,z=r.uniform(-5,5),r.uniform(4.2,10.4);v=q*q;p=J(x+(0-x)*v,.3+4.2*v,z+(9.8-z)*v)[0];F.dot(*p,J(0,1,8)[1]*.02,(110,120,255),u*math.sin(math.pi*q),False)
    c.F(g);tag(c,'一亿多条命','第 2271 章',0,.9,5.3,in_(c,'14b',.60,'14b',.60) if 0 else 0,'#e0584a')
@sh('14b',.60,'14b',1,'BI','BIL',[('14b',.60,R_(-1.5,1.7,.3,.6,1.6,6.4,1200),6),('14b',1,R_(-1.1,1.6,1.0,.6,1.45,6.2,1270),5)],fade=.2)
def _(c): # 面壁：打哈欠，划道道
    f=c.T;c.M('ml',.55,5.25,y=.0,sit=True,flip=False,eyes='closed' if h_(c,'14b',.80,1.02) else 'half',mouth='o' if h_(c,'14b',.80,1.02) else 'flat',armR=-2.6 if h_(c,'14b',.80,1.02) else -1.3+.15*math.sin(f*9),eR=-.5,armL=-2.4 if h_(c,'14b',.80,1.02) else .3,tilt=-.12 if h_(c,'14b',.8,1.02) else .05);tag(c,'罚面壁一万年','就这',.55,1.95,5.25,on(c,'14b',.72,.25),'#8fd0ea')
@sh('15a',0,'15a',1,'CITY','XUE',[('15a',0,R_(-.55,1.45,2.7,.1,1.5,6,1350),3.4),('15a',.55,R_(-.45,1.5,3.0,.1,1.55,6,1400),3.),('15a',1,R_(-.6,1.6,2.0,.35,1.75,6,1300),4)],fade=.3)
def _(c): # 红光映在脸上；俩小辈是个借口
    f=c.T;q=on(c,'15a',.55,.35);c.M('ml',.0,6.0,eyes='happy' if h_(c,'15a',.12,.42) else 'half',mouth='grin' if h_(c,'15a',.12,.5) else 'smile',brow=-.4,armR=-1.35,eR=-.3,armL=-1.2 if q>.3 else .2,eL=-.3,red=.18,tilt=.06*math.sin(f*1.3));SEALB(c,.72,1.72+bob(c,0,.04),5.7,.62*(1-.35*q))
    for i,(w,x) in enumerate((('bf',1.55),('ly',2.35))):IMG_M(c,w,x,1.75+bob(c,i*2,.06),6.3,1.25,q)
    c.F(lambda F,J:(redfall(F,J,f,.8),[F.dot(*J(-2.5+5*((i*.618+f*.05)%1),3.2*((f*.2+i*.37)%1),5+i%4)[0],J(0,1,6)[1]*.018,(60,70,255),.8*(1-((f*.2+i*.37)%1)),False) for i in range(24)]));tag(c,'借口','',1.95,2.75,6.3,on(c,'15a',.72,.25),'#e0b04a')
def IMG_M(c,who,x,y,z,h,a): # 空中浮出来的一个小人像
    if isinstance(c,Dry) or a<=.01:return
    k='pm'+who
    if k not in _t:
        Rg=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=.1,eR=-.3,sL=.1,eL=-.3,iR=.0,iL=.0,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0);_t[k]=world.reg(k,soft.image(who,dict(K.get(who,{}),rig=Rg,eyes='open',mouth='flat'),8.,0,1.,0,((.4,.5,.6),(.62,.60,.60),(.24,.24,.26),(.3,.2,.2)),2.4))
    W=h*soft.CW/soft.CH*1.35;H_=h*1.35;c.w.bill(_t[k],x,z,W,H_,c.cam,y=y-H_/2,fl=36,L=(1,0),op=.93*a,key=-.1,out=c.out);c.F(lambda F,J:F.rib([J(x+.52*h*math.cos(v),y+.02+.58*h*math.sin(v),z)[0] for v in np.linspace(0,6.3,40)],J(x,y,z)[1]*.02,(255,230,190),.8*a,False,ta=.01,tb=.01))
# ======================== 四 · 撞上 ========================
@sh('16a',0,'16a',1,'DIAN','DIA',[('16a',0,R_(.4,1.8,-.8,.0,1.4,7.6,1180),7),('16a',1,R_(.2,1.7,.4,.0,1.45,7.8,1230),6)],fade=.3)
def _(c): # 坐不住了
    f=c.T;up=[t_('16a',.06+.07*i) for i in range(5)];S=mlsets.SEAT;W=('g4','g2','g1','g3','g5')
    for i,w in enumerate(W):
        x,z=S[i];s=f<up[i];hit=i==2 and t_('16a',.44)<f<t_('16a',.62);c.M(w,x*(1 if s else .93),z-(.05 if s else .55),chair=True if s else None,flip=x>0,eyes='open' if s else 'wide' if i in(0,3) else 'open',mouth='talk' if i==2 and not s else ('o' if i%2 and not s else 'none' if w=='g5' else 'flat'),brow=-.7 if not s else 0,armR=(-1.3 if hit else -.9+.5*math.sin(f*5+i)) if not s else -.5,armL=.3,eR=-.3,lean=.10*(not s))if not s else c.M(w,x,z-.05,chair=True,flip=x>0,eyes='open',armR=-.5,armL=.4)
    c.F(lambda F,J:0<f-t_('16a',.46)<.5 and ring(F,J,0,6.4,(f-t_('16a',.46))/.5,1.4,GOLD2));shake(c,t_('16a',.46),8);tag(c,'明尊','牵头的',0,2.30,8.5,in_(c,'16a',.45,'16a',1.2),'#b98ad0')
@sh('16b',0,'16b',1,'YUN','YUNL',[('16b',0,R_(-1.5,2.8,-1.8,.6,2.7,9,1080),9),('16b',.5,R_(-.6,2.7,-1.2,.2,2.7,9,1080),9),('16b',1,R_(.8,2.6,-1.2,.0,2.6,9,1080),9)],fade=.25)
def _(c): # 飞舟在前，黑影在后
    f=c.T;y=2.0+bob(c,0,.12,1.7);x=2.4+.5*math.sin(f*.7);IM(c,'boat',580,180,boat,x,y+.18,8.6,4.6,1.,2.6,.03*math.sin(f*1.7),key=.02);BF(c,x-.55,y+.05,8.7,eyes='open',look=(-4,0),flip=f>t_('16b',.35),armR=.2,armL=.1);LY(c,x+.75,y+.05,8.7,eyes='wide' if f>t_('16b',.4) else 'open',armR=-1.3,fR='point',look=(2,0));q=.6*ease((f-seg('16b')[0])/3);MLF(c,-3.6+q*1.6,2.7+bob(c,1,.1),9.4,lean=.24,armR=-1.4+.1*math.sin(f*6),armL=.8,eyes='angry' if 0 else 'half',mouth='teeth',brow=-1);chuan(c,-3.6+q*1.6,2.7,9.4)
    c.F(lambda F,J:(wind(F,J,f*1.6,7.4,20,1,.8),F.rib([J(-3.6+q*1.6-.3-v,3.6+.25*math.sin(v*3+f*5),9.5)[0] for v in np.linspace(3.2,0,18)],J(0,3,9.4)[1]*.55,(40,30,120),.55,False,ta=.9,tb=.1),skychain(F,J,-3.6+q*1.6,2.7,9.4,f,.35)))
@sh('17a',0,'17b',.42,'DIAN','DIA',[('17a',0,R_(1.6,1.6,.4,.9,1.3,5.6,1250),5),('17a',1,R_(1.4,1.55,.9,.9,1.3,5.6,1280),4.6),('17b',.42,R_(.9,1.55,1.1,.2,1.35,6,1280),5)],fade=.25)
def _(c): # 韩立坐着，手揣袖子里
    f=c.T;c.M('hq',1.55,5.55,flip=True,eyes='half',mouth='flat',armR=-.95,eR=-1.35,armL=-.75,eL=-1.5,look=(2,0),brow=.2);c.M('g1',-.95,6.0,eyes='open',mouth='flat',armR=-1.0+.3*math.sin(f*3),eR=-.5);q=on(c,'17b',.0,.3);IMG_M(c,'bf',.35,2.15+bob(c,0,.05),6.2,1.05,q);tag(c,'韩立','手揣袖子里，听着',2.15,2.12,5.55,in_(c,'17a',.1,'17b',.05),'#5cc0a0');tag(c,'老熟人','',1.22,2.45,6.2,q*on(c,'17b',.08,.2),'#8fd0ea')
@sh('17b',.42,'17c',1,'DIAN','DIA',[('17b',.42,R_(-.3,1.55,1.2,.4,1.42,6,1330),4.6),('17b',1,R_(.0,1.5,1.6,.5,1.4,6,1360),4.2),('17c',.3,R_(.5,1.5,1.9,.95,1.4,6,1420),3.8),('17c',1,R_(.7,1.5,1.7,1.0,1.4,6,1400),4)])
def _(c):
    f=c.T;y=f>t_('17c',.02);c.M('g1',-.95,6.0,eyes='open',mouth='talk' if h_(c,'17b',.40,1.) else 'flat',armR=-1.45 if h_(c,'17b',.62,1.) else -.8,fR='point',eR=-.2,brow=-.5,lean=.08);x,w=go(c,t_('17c',.72),t_('17c',1.2),1.35,2.3);c.M('hq',x,5.55,flip=f<t_('17c',.72),walk=w,eyes='wide' if h_(c,'17b',.66,1.05) else 'half',mouth='talk' if h_(c,'17c',.16,1.) else 'flat',armR=-1.9 if h_(c,'17c',.10,.34) else -.95,eR=-.7 if h_(c,'17c',.1,.34) else -1.35,armL=-.75,eL=-1.5,brow=.8 if h_(c,'17b',.66,1.05) else .2,tilt=.10*h_(c,'17c',.12,.3)-.05,look=(0,0))
    c.F(lambda F,J:0)
def BEAM(F,J,t,a): # 阵柱上的光连成一圈
    Z=mlsets.ZR
    for i,(x,z) in enumerate(Z):
        X,Z_=Z[(i+1)%8];P=[J(x+(X-x)*u,5.1+.35*math.sin(u*math.pi)+.1*math.sin(u*14+t*9),z+(Z_-z)*u)[0] for u in np.linspace(0,1,16)];k=J(x,5,z)[1];F.rib(P,k*.24,(230,90,170),.65*a,False,ta=.05,tb=.05);F.rib(P,k*.08,(255,225,250),.95*a,False,ta=.05,tb=.05);F.glow(*J(x,5.2,z)[0],k*1.1,PURP,.8*a);F.rib([J(x,5.1+q,z)[0] for q in np.linspace(0,14,10)],k*.35,(220,110,190),.55*a,ta=.02,tb=.8)
def ROCK(g):g.add('<path d="M10 300C0 210 60 150 100 120C130 60 210 30 270 60C330 50 390 120 400 180C440 220 440 270 430 300Z" fill="#4a4248"/><path d="M100 120C130 60 210 30 270 60C230 80 190 120 180 180C150 160 120 140 100 120Z" fill="#6a5f64"/><path d="M270 60C330 50 390 120 400 180C350 150 300 130 270 60Z" fill="#3a3338"/><path d="M180 180L160 260M300 150L320 240L300 300" stroke="#2c262b" stroke-width="5" fill="none"/>')
@sh('18a',0,'18a',1,'ZHEN','ZHE',[('18a',0,R_(-1.6,1.5,.6,.9,1.9,10,1150),5),('18a',1,R_(-1.4,1.45,1.2,.7,1.75,10,1200),4.6)],fade=.25)
def _(c): # 躲石头后头看
    f=c.T;pk=.22*math.sin(f*1.6);c.M('hq',-1.05+pk,5.5,eyes='open',mouth='flat',look=(4,-2),brow=.5,armR=-.6,lean=.16);IM(c,'rock',440,310,ROCK,-1.75,.62,5.15,2.4,1.,2.,key=-.3)
    for i,w in enumerate(('g4','g3','g2','g5')):x,z=((-3.6,11),(3.4,10.2),(4.9,14),(-4.8,14.5))[i];c.M(w,x,z,flip=x>0,armR=-1.6+.2*math.sin(f*6+i),armL=-1.2,eyes='open',brow=-.8,mouth='teeth' if i%2 else 'none')
    c.M('ml',0,15,y=2.4+bob(c,0,.2),contact=0,eyes='half',mouth='teeth',brow=-1,armR=-1.6+.6*math.sin(f*7),armL=1.4)
    c.F(lambda F,J:(BEAM(F,J,f,.9),chains(F,J,0,2.4,15,f,.5,1.,4),[(lambda u,s:u<.5 and (F.rib([J(s[0]+(0-s[0])*v,1.4+2*v+.4*math.sin(v*8),s[1]+(15-s[1])*v)[0] for v in np.linspace(max(0,u*2-.35),min(1,u*2),10)],J(0,2,12)[1]*.14,s[2],.95,False,ta=.8,tb=.1),u>.42 and F.glow(*J(0,3.4,15)[0],J(0,2,15)[1]*2.6,s[2],.8)))(((f*1.3+i*.27)%1),s) for i,s in enumerate(((-3.6,11,GOLD2),(3.4,10.2,ICEB),(4.9,14,GRN2),(-4.8,14.5,PURP)))]))
@sh('18b',0,'18b',1,'ZHEN','ZHE',[('18b',0,R_(-1.5,.95,2.6,-1.0,.55,5.4,1250),2.6),('18b',1,R_(-.8,.7,2.7,-.2,.4,6.,1300),2.8)])
def _(c): # 袖子里放只虫
    f=c.T;q=ease((f-t_('18b',.30))/1.5);c.M('hq',-1.55,5.6,eyes='half',mouth='flat',look=(4,5),armR=-1.0,eR=-.05,lean=.30,hy=16,tilt=.10);x=-1.05+2.3*q;y=max(.09,.78-1.6*ease((f-t_('18b',.2))/.35));BUG(c,x,y+.03*abs(math.sin(f*16))*(q>0),4.9,.40,1.);c.F(lambda F,J:([F.dot(*J(x-.15*i,.08+.04*math.sin(i*2+f*9),4.95)[0],J(0,1,5)[1]*.018,(120,220,255),.8*(1-i/9),False) for i in range(9)],BEAM(F,J,f,.7)));tag(c,'噬金虫','什么都咬得动',x,.62,4.9,in_(c,'18b',.40,'18b',1.4),'#e0b04a')
@sh('19a',0,'19a',1,'ZHEN','ZHE',[('19a',0,R_(.6,3.4,-6.5,.0,3.0,15,980),16),('19a',.55,R_(.4,3.2,-5.0,.0,3.2,15,1000),16),('19a',1,R_(.3,3.6,-7.5,.0,3.6,15,950),18)])
def _(c): # 柱子一根根暗下去，最后全炸了
    f=c.T;b=t_('19a',.60);u=max(0,(f-b)/1.5);out=[t_('19a',.05+.055*i) for i in range(6)]
    for i,w in enumerate(('g4','g3','g2','g5','zhou','lao')):
        x,z=((-4.6,10.2),(4.4,9.6),(6.6,13.4),(-6.6,14.),(-2.6,8.6),(2.4,8.4))[i];a=1-ease((f-out[i]-.25)/.3)
        if a>.02:c.M(w,x,z,flip=x>0,armR=-1.7,armL=-1.3,eyes='wide' if f>out[i] else 'open',mouth='o' if f>out[i] else 'teeth')
    f<b+.25 and c.M('ml',0,15,y=2.6,contact=0,size=1.8+.9*ease((f-seg('19a')[0])/2),eyes='open',mouth='teeth',brow=-1,armR=-2.2+.5*math.sin(f*8),armL=1.9,red=.2)
    def g(F,J):
        f<b and BEAM(F,J,f*1.6,.9+.4*math.sin(f*20))
        for i,o in enumerate(out):
            x,z=((-4.6,10.2),(4.4,9.6),(6.6,13.4),(-6.6,14.),(-2.6,8.6),(2.4,8.4))[i];v=(f-o)/.9
            if 0<v<1:F.glow(*J(x,1.2,z)[0],J(x,1,z)[1]*2.4*(1-v),(210,235,255),1.);[F.dot(*J(x+.6*math.sin(j*2.4)*v,.6+.2*j*.6+2.4*v,z)[0],J(x,1,z)[1]*.04,(200,235,255),1-v,False) for j in range(10)]
        if u>0:
            p,k=J(0,2.6,15);R=k*(1.2+26*u**1.7)
            for q_,al in ((1.5,.55),(1.15,.8),(.85,1.)):F.glow(*p,R*q_,(255,250,240),al*1.6)
            F.dot(*p,R*.55,(255,255,252),min(1,u*3),False)
            for i in range(26):a_=i*.2417;F.rib([p+R*np.array([math.cos(a_),math.sin(a_)*.8])*q_ for q_ in np.linspace(.4,1.5+.4*(i%3),8)],k*.4,(255,250,235),.8*(1-u*.5),ta=.1,tb=.7)
    c.F(g);shake(c,b,26,2.,1.8);white(c,ease((u-.45)/.4))
def golem(g):g.add('<path d="M120 300C60 260 70 190 120 176C110 150 118 104 160 92C160 50 200 34 224 50C262 40 290 72 280 104C316 118 330 160 316 184C366 200 372 268 322 300Z" fill="#e2a83a"/><path d="M160 92C160 50 200 34 224 50C262 40 290 72 280 104C250 124 190 122 160 92Z" fill="#f6d27a"/><path d="M190 86l14 5M236 90l16 -6M206 108h28" stroke="#6a4310" stroke-width="7" stroke-linecap="round"/><path d="M150 180l30 40l-14 34l28 46M300 178l-34 30l12 40l-26 50M220 124l-8 40l20 30" stroke="#fff6d8" stroke-width="6" fill="none"/>')
def GOLDML(c,x,z,h,a): # 真仙的金身：一个金色的大马良
    if isinstance(c,Dry) or a<=.01:return
    if 'gml' not in _t:
        Rg=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=4,sR=.7,eR=-.5,sL=.7,eL=-.5,iR=.6,iL=.6,tail=tuple(tuple((X-8*j*.2,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=-.6);q=soft.image('ml',dict(K['ml'],rig=Rg,eyes='open',mouth='teeth'),5.,0,1.,0,((.4,.5,.6),(.62,.60,.60),(.24,.24,.26),(.3,.2,.2)),2.6).astype(np.float32);l=(q[...,:3]@np.array([.114,.587,.299],np.float32))/255;A=q[...,3]/255;q[...,0]=40*A+l*120;q[...,1]=120*A+l*130;q[...,2]=190*A+l*65;_t['gml']=world.reg('gml',q.clip(0,255).astype(np.uint8))
    W=h*soft.CW/soft.CH*1.35;c.w.bill(_t['gml'],x,z,W,h*1.35,c.cam,y=-.9,fl=36,L=(1,0),op=.93*a,key=.2,out=c.out)
@sh('19b',0,'19b',1,'KENG','KEN',[('19b',0,R_(.5,1.9,-2.4,.1,2.6,10,1050),10),('19b',1,R_(.3,1.6,.2,.1,1.5,8,1200),7.4)],fade=.0)
def _(c): # 白光退下去，金身碎成光点，剩个光杆的他
    f=c.T;a0=seg('19b')[0];white(c,1-ease((f-a0)/.75));k=ease((f-t_('19b',.42))/.9);y=.0;MW(c,.1,8.2,y=y,flip=False,hy=22,lean=.34,eyes='strain' if f<t_('19b',.8) else 'open',mouth='o' if f>t_('19b',.8) else 'teeth',armR=-.5,armL=.4,tilt=.12,brow=.8);GOLDML(c,.1,9.4,7.4,(1-k)*.92)
    c.F(lambda F,J:([F.dot(*J(.1+3.2*math.sin(i*2.4)*(.4+.6*k),1.2+4.2*((i*.37)%1)+1.5*k,9.2)[0],J(0,1,9)[1]*(.03+.03*(i%3)),(90,200,255),k*(1-k)*3.6,False) for i in range(46)] if k>0 else 0,F.glow(*J(.1,3,9.4)[0],J(0,1,9)[1]*4,GOLD2,.6*(1-k)),[F.soft(*J(-5+1.1*i,.5+.3*math.sin(i),9+i%3)[0],J(0,1,9)[1]*1.4,(165,165,172),.45*(1-.5*k)) for i in range(10)]));ash(c)
@sh('20a',0,'20a',1,'KENG','KEN',[('20a',0,R_(-1.9,1.2,1.4,-.9,.9,5.6,1250),4.2),('20a',.45,R_(-1.5,1.3,1.8,-.5,1.05,5.8,1280),4),('20a',1,R_(-1.2,1.55,.8,.2,1.35,6,1230),5)])
def _(c): # 捡虫子，一抬头
    f=c.T;x,w=go(c,seg('20a')[0]-.3,t_('20a',.30),-2.5,-1.05);pick=h_(c,'20a',.34,.56);got=f>t_('20a',.46);up=f>t_('20a',.62);c.M('hq',x,5.7,walk=w,eyes='wide' if up else 'half',mouth='o' if up and f<t_('20a',.85) else 'flat',hy=16 if pick else 0,lean=.42 if pick else .02-.10*(up and f<t_('20a',.8)),armR=-.55 if pick else -1.2 if got else .2,eR=-.05 if pick else -.6,armL=.2,brow=.9 if up else 0,look=(3,4) if not up else (4,0))
    bx=-.42 if not got else -.52;BUG(c,bx,.10 if not got else 1.16,5.55 if not got else 5.45,.40 if not got else .26,1.,True);xm=3.4-2.1*ease((f-t_('20a',.50))/.7);MW(c,xm,6.0,y=.10+bob(c,0,.03),eyes='wide' if h_(c,'20a',.7,.95) else 'half',mouth='frown',armR=-.4,lean=.1);ash(c);c.F(lambda F,J:0<f-t_('20a',.64)<.4 and lines(F,.5*(1-(f-t_('20a',.64))/.4),int(f*25),np.array([960,520])))
@sh('20b',0,'20b',1,'KENG','KEN',[('20b',0,R_(-.05,1.5,1.4,.1,1.4,6,1330),4.6),('20b',.55,R_(.0,1.45,2.0,.1,1.45,6,1360),4),('20b',1,R_(.0,1.45,2.2,.1,1.5,6,1370),3.8)])
def _(c): # 两只瓶子一起震
    f=c.T;q=ease((f-t_('20b',.52))/.5);j=.02*math.sin(f*60)*(q>0);HB(c,-1.25,5.75,handR=None,fR='open',eyes='wide' if q>.2 else 'open',brow=.8,armR=-.7 if q<.2 else -1.0,look=(3,3),mouth='o' if q>.5 else 'flat');MW(c,1.45,5.85,y=.10+bob(c,0,.03),eyes='wide' if q>.2 else 'half',mouth='o' if q>.5 else 'flat',brow=.6,armR=-.8,look=(-3,3));BT_(c,'r',-.42+j,1.12+.45*q,5.5,.30+.32*q,q,.10*math.sin(f*52)*(q>.3),.9*q);BT_(c,'f',.62-j,1.12+.45*q,5.5,.30+.32*q,q,.10*math.sin(f*55+1)*(q>.3),.9*q);ash(c)
    c.F(lambda F,J:q>.3 and [F.rib([J(x+(.35+.75*u)*math.cos(v),1.6+(.35+.75*u)*math.sin(v),5.45)[0] for v in np.linspace(0,6.3,36)],J(0,1,5.5)[1]*.03,(190,255,190),.8*(1-u),False,ta=.01,tb=.01) for x in (-.42,.62) for k in (0,.5) for u in [((f*1.5+k)%1)]])
def sprout(u): # 人参：从小苗长成老参
    def d(g):
        k=.25+.75*u;g.add(f'<g transform="translate(150 300) scale({k:.3f})"><path d="M0 0C-26 6 -40 40 -30 80C-24 110 -44 130 -58 150M0 0C26 6 40 40 30 80C26 110 40 130 60 146M-8 84C-6 116 -14 140 -10 164" stroke="#d9a860" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M0 -6C-34 -2 -44 40 -28 84C-10 104 12 104 28 84C44 40 34 -2 0 -6Z" fill="#e8c080"/><path d="M-26 24h24M4 44h26M-28 62h26" stroke="#b98a48" stroke-width="4"/><path d="M0 -4V-120" stroke="#6a8a3a" stroke-width="9"/>'+''.join(f'<g transform="translate(0 {-60-i*22}) rotate({a})"><path d="M0 0C30 -34 76 -34 100 -8C70 16 30 16 0 0Z" fill="{"#6fa84c" if i%2 else "#8ac25e"}"/></g>' for i,a in enumerate((10,170,-20,-160,-60,-120)[:2+int(4*u)]))+(f'<circle cx="0" cy="-136" r="16" fill="#d8402f"/><circle cx="-16" cy="-124" r="11" fill="#e8604a"/><circle cx="16" cy="-124" r="11" fill="#c8301f"/>' if u>.75 else '')+'</g>')
    return d
@sh('21a',0,'21a',.36,'LUO','YUE',[('21a',0,R_(-.9,1.5,-.2,.3,1.1,6,1200),5.4),('21a',.36,R_(-.4,1.2,1.0,.55,.85,5.6,1300),4.2)],fade=.4)
def _(c): # 落叶里踢着个东西
    f=c.T;x,w=go(c,seg('21a')[0]-.2,t_('21a',.13),-1.7,.1);k=t_('21a',.13);d=h_(c,'21a',.19,.5);c.M('hx',x,5.3,walk=w,eyes='wide' if f>k else 'open',mouth='o' if h_(c,'21a',.13,.2) else 'smile' if f>t_('21a',.3) else 'flat',hy=22*d,lean=.36*d,armR=-.75 if d else .15,eR=-.1,look=(4,4) if f>k else (0,0));BT_(c,'r',.98,.20+.25*ease((f-t_('21a',.27))/.4),5.0,.26,1.,.9-.9*ease((f-t_('21a',.27))/.4),.6);tag(c,'少年韩立','第 10 章，落叶堆里捡的',.1,1.75,5.3,in_(c,'21a',.06,'21a',.62),'#5cc0a0')
    c.F(lambda F,J:0<f-k<.8 and [F.dot(*J(.9+1.1*math.cos(i*2.1)*(f-k),.15+1.7*(f-k)-2.4*(f-k)**2+.1*(i%3),5.0)[0],J(0,1,5)[1]*.045,(60,150,230),.95,False) for i in range(12)])
@sh('21a',.36,'21a',1,'LUO','YUE',[('21a',.36,R_(.1,1.0,1.9,.35,.95,5.4,1330),3.4),('21a',1,R_(.15,1.0,2.2,.4,.95,5.4,1360),3.1)])
def _(c): # 月光攒成一滴，滴下去，一夜一百年
    f=c.T;dr=t_('21a',.62);g_=ease((f-dr-.35)/1.3);q=int(g_*20)/20;BT_(c,'r',-.25,1.32,5.2,.62,1.,1.9*ease((f-t_('21a',.50))/.45) if f<dr+.5 else 1.9*(1-ease((f-dr-.6)/.5)),.8);IM(c,('gs',q),300,480,sprout(q),.62,.62,5.2,1.15,1.,2.)
    def g(F,J):
        for i in range(26):u=(f*.55+i*.0618*2.6)%1;a_=i*2.4;R=1.5*(1-u)**1.2;p,k=J(-.25+R*math.cos(a_+u*3),1.35+R*math.sin(a_+u*3)*.8,5.1);F.dot(*p,k*.020,(245,250,255),.95*math.sin(math.pi*min(1,u*1.05)),False);F.glow(*p,k*.07,(255,245,225),.5*u)
        v=(f-dr)/.35
        if 0<v<1:p,k=J(.42,1.15-.62*v*v,5.1);F.dot(*p,k*.05,(90,235,120),1.,False);F.glow(*p,k*.3,GRN2,1.)
        0<v<4 and F.glow(*J(.62,.6,5.1)[0],J(0,1,5)[1]*.9,GRN2,.9*(1-v/4))
    c.F(g);n=int(1+99*g_);f>dr+.3 and tag(c,f'{n} 年','一夜',.62,1.5,5.2,1.,'#8ac25e')
@sh('21b',0,'21b',1,'LUO','YUE',[('21b',0,R_(-.6,1.5,-.6,.0,1.25,6,1200),6),('21b',1,R_(-.3,1.45,.2,.1,1.25,6,1250),5.4)],fade=.2)
def _(c): # 山村小子，一路修到今天
    f=c.T;b=seg('21b')[1];q=ease((f-t_('21b',.35))/.9);c.M('hx',-1.5,5.4,eyes='happy',mouth='smile',armR=-1.2,eR=-.5,handR=HBR,fR='fist')
    for i,(w,x,s) in enumerate((('han',.0,.9),('hq',1.55,1.))):a=ease((f-t_('21b',.22+.26*i))/.4);a>.03 and c.M(w,x,5.5,y=.0,size=s*(.7+.3*a),eyes='half',mouth='flat',armR=-1.05,eR=-.5,handR=HBR,fR='fist')
    c.F(lambda F,J:[0<f-t_('21b',.22+.26*i)<.6 and (dust(F,J,x,5.4,(f-t_('21b',.22+.26*i))/.6),F.glow(*J(x,1,5.4)[0],J(0,1,5.4)[1]*1.5*(1-(f-t_('21b',.22+.26*i))/.6),GRN2,.8)) for i,x in enumerate((.0,1.55))]);BT_(c,'r',.05,2.55+bob(c,0,.05),6.2,.7,on(c,'21b',.7,.3),.05*math.sin(f*2),1.)
@sh('21c',0,'21c',1,'LUO','YUE',[('21c',0,R_(-.2,1.3,2.4,.0,1.05,5.5,1400),3.),('21c',1,R_(-.1,1.25,2.8,.05,1.02,5.5,1420),2.7)])
def _(c): # 谁也没告诉
    f=c.T;hid=f>t_('21c',.45);c.M('hx',.0,5.4,flip=h_(c,'21c',.08,.28) or h_(c,'21c',.62,.8),eyes='wide' if f<t_('21c',.42) else 'half',mouth='flat',brow=.7,armR=-1.05 if not hid else -.75,eR=-.9 if not hid else -1.7,handR=HBR if not hid else None,fR='fist',armL=-.7 if hid else .1,eL=-1.6 if hid else -.3,look=(5*math.sin(f*4),0),hy=3)
def arrow(c,a,u=1.,scat=0.):dash(c,(1.05,1.75,5.6),(-.75,1.75,5.5),a,u,scat)
@sh('22a',0,'22b',1,'KENG','KEN',[('22a',0,R_(-.6,1.5,.6,-.4,1.35,6,1250),5),('22a',1,R_(-.3,1.55,.4,-.1,1.4,6,1230),5.2),('22b',1,R_(.0,1.6,.1,.0,1.5,6,1210),5.6)],fade=.4)
def _(c):
    f=c.T;a,b=seg('22a')[0],seg('22b')[1];HB(c,-1.55,5.8,eyes='open',look=(3,0),brow=.4);MW(c,1.75,5.9,y=.10+bob(c,0,.03),eyes='open',mouth='flat',armR=-1.1,eR=-.4,look=(-3,0));q=in_(c,'22a',.42,'22b',.1);BT_(c,'r',-.1,2.35,5.6,.62,q,.05*math.sin(f*3),1.)
    JI(c,'22j',[(a,dict(turn=-.9,es=1.15,br=.6)),(t_('22a',.45),dict(rx=30,ry=-46,ly=-4,turn=0)),(t_('22a',.95),dict(rx=24,ry=22,ly=0)),(t_('22b',.28),dict(turn=.95,rx=44,ry=-10,es=1.1)),(t_('22b',.62),dict(turn=-.95,rx=24,ry=20,qx=-44,qy=-10,br=1)),(t_('22b',.92),dict(turn=0,qx=-23,qy=27,rx=-22,ry=-9,rot=-4))],a,b,.05,4.7,size=.94);arrow(c,in_(c,'22b',.25,'22b',1.3),ease((f-t_('22b',.3))/.7));tag(c,'冲他来的？','',.15,2.45,5.6,on(c,'22b',.55,.25),'#e0584a');ash(c)
@sh('23a',0,'23a',.46,'KENG','KEN',[('23a',0,R_(-.4,1.5,2.0,.5,1.42,6,1400),3.8),('23a',.46,R_(-.2,1.5,2.4,.6,1.45,6,1430),3.4)])
def _(c):
    f=c.T;HB(c,-1.15,5.6,eyes='open',look=(3,0),brow=.4);MW(c,.95,5.8,y=.10+bob(c,0,.03),mouth='talk' if h_(c,'23a',.22,.40) else 'frown',eyes='open' if f>t_('23a',.2) else 'half',brow=-.8,armR=-1.5,fR='point',eR=-.05,lean=.14,look=(-3,1));ash(c)
@sh('23a',.46,'23a',1,'SHU','SHL',[('23a',.46,R_(-.3,1.35,2.2,.1,1.2,5,1380),2.8),('23a',1,R_(-.25,1.35,2.5,.1,1.2,5,1400),2.5)],fade=.15)
def _(c): # 瓶子里头住的那个魂
    f=c.T;a,b=F_('23a',.46),seg('23a')[1];JI(c,'23j',[(a,dict(turn=.8,rx=42,ry=-18,sm=.8)),(t_('23a',.8),dict(rx=36,ry=-30,rot=4))],a,b,-.85,4.5);s=1+.05*math.sin(f*5);BT_(c,'r',.62,1.28,4.6,1.45*s,1.,.04*math.sin(f*3),.8,face=1);tag(c,'瓶灵','住在瓶子里的魂',.62,2.05,4.6,on(c,'23a',.55,.2),'#8ac25e')
@sh('23b',0,'23b',1,'KENG','KEN',[('23b',0,R_(-.9,1.5,2.1,-.75,1.4,6,1400),3.6),('23b',1,R_(-.85,1.48,2.4,-.75,1.38,6,1430),3.3)])
def _(c): # 倒过来晃晃，啥也没有
    f=c.T;sk=h_(c,'23b',.40,1.02);c.M('hq',-.95,5.7,eyes='wide' if f<t_('23b',.45) else 'open',mouth='talk' if h_(c,'23b',.55,1.) else 'flat',brow=.9,armR=-1.25+.12*math.sin(f*24)*sk,eR=-.35,armL=-1.0,eL=-.9,tilt=.14 if f<t_('23b',.5) else -.10,look=(3,-1) if sk else (4,1));BT_(c,'r',-.22,1.16,5.45,.52,1.,math.pi*.86*ease((f-t_('23b',.36))/.25)+.22*math.sin(f*24)*sk,.35);MW(c,1.25,6.3,y=.1+bob(c,0,.03),eyes='half',mouth='flat',armR=-.4);tag(c,'？','',-.95,2.35,5.7,on(c,'23b',.3,.2),'#8a8f96')
@sh('24a',0,'24a',1,'KENG','KEN',[('24a',0,R_(-.9,1.4,1.8,-1.0,1.15,5,1350),3.4),('24a',1,R_(-.8,1.4,2.1,-1.0,1.15,5,1380),3.1)],fade=.2)
def _(c): # 掏出那一章
    f=c.T;a,b=seg('24a');JI(c,'24j',[(a,dict(turn=.6,sm=.8,rx=18,ry=20)),(t_('24a',.40),dict(pg=1,turn=.3,rot=3)),(t_('24a',.75),dict(rot=-2,br=.4))],a,b,-1.35,4.9,page=('第2426章','斩仙（上）'));MW(c,1.75,6.6,y=.1+bob(c,0,.03),mouth='flat',eyes='half',armR=-1.2,eR=-.3);HB(c,.45,7.0,eyes='open')
    quote(c,'q1',['「看来多半你和那叛徒','没有多大关系」'],'第 2426 章 斩仙（上）',1200,56,on(c,'24a',.12,.3))
@sh('24b',0,'24b',1,'KENG','KEN',[('24b',0,R_(1.6,1.5,2.3,1.15,1.42,6,1330),3.8),('24b',1,R_(1.5,1.5,2.7,1.05,1.42,6,1360),3.4)])
def _(c): # 原话立在旁边，停住让人看
    f=c.T;MW(c,1.95,5.9,y=.10+bob(c,0,.03),mouth='talk' if h_(c,'24b',.30,.98) else 'smile',eyes='happy' if h_(c,'24b',.68,1.05) else 'half',armR=-1.2+.2*math.sin(f*4),eR=-.6,armL=.2,tilt=.06*math.sin(f*2.2));ash(c);quote(c,'q2',['「能将此瓶躯壳收回','也算是意外之喜了」'],'第 2426 章 斩仙（上）',170,250,on(c,'24b',.08,.3));BT_(c,'r',.95,1.25+bob(c,1,.03),5.5,.50,on(c,'24b',.35,.3),.05*math.sin(f*3),.9)
@sh('25a',0,'25a',1,'KENG','KEN',[('25a',0,R_(.0,1.6,.4,.0,1.35,6,1230),5.2),('25a',1,R_(.0,1.55,.7,.0,1.3,6,1250),4.9)])
def _(c): # 虚线散掉，小鸡排一屁股坐空
    f=c.T;a,b=seg('25a');HB(c,-1.55,5.8,eyes='half',look=(2,0));MW(c,1.75,5.9,y=.10+bob(c,0,.03),eyes='happy',mouth='grin',armR=-1.2,eR=-.5);arrow(c,1.,1.,ease((f-t_('25a',.15))/.9));JI(c,'25j',[(a,dict(turn=.2,es=1.2,br=1)),(t_('25a',.30),dict(hy=16,sq=.84,rot=9,eo=0.,sm=-.4,rx=34,ry=26,qx=-34,qy=26)),(t_('25a',.80),dict(rot=5,sq=.92,eo=1.))],a,b,.05,4.7,size=.94,crumbs=[t_('25a',.35)])
# ======================== 五 · 贼在哪 ========================
@sh('26a',0,'26a',1,'KENG','KEN',[('26a',0,R_(-.5,1.55,1.4,.2,1.4,6,1280),4.8),('26a',1,R_(-.3,1.5,2.0,.1,1.4,6,1330),4.2)],fade=.4)
def _(c): # 要搜魂
    f=c.T;g_=on(c,'26a',.42,.5);HB(c,-1.35,5.75,eyes='wide' if g_>.3 else 'half',mouth='flat' if g_<.3 else 'teeth',brow=.8,armR=-1.0,lean=-.10*g_,tilt=-.06*g_);MW(c,1.45-.9*g_,5.85,y=.10+.15*g_+bob(c,0,.03),eyes='half' if g_<.3 else 'open',mouth='smile' if g_<.3 else 'grin',brow=-1*g_,armR=-.3-1.35*g_,eR=-.05,fR='open',armL=.3+.5*g_,lean=.20*g_)
    def g(F,J):
        if g_<.05:return
        h=J(1.45-.9*g_-.72,1.42,5.7)[0];k=J(0,1,5.7)[1];F.glow(*h,k*.38,(200,60,150),.8*g_)
        for i in range(5):P=[h*(1-u)+J(-1.35,1.45,5.7)[0]*u+np.array([0,k*(.32*math.sin(math.pi*u)*math.sin(i*1.3+f*3)+.10*math.sin(u*14+f*12+i))]) for u in np.linspace(0,g_,18)];F.rib(P,k*.06,(210,70,160),.8*g_,False,ta=.1,tb=.3);F.rib(P,k*.022,(255,220,250),.9*g_,False,ta=.1,tb=.3)
    c.F(g);ash(c)
def SHELL(c,x,z,a): # 蜕下来的空壳：发白、半透明、没五官，从头顶裂到肚子
    if isinstance(c,Dry) or a<=.01:return
    if 'shell' not in _t:
        Rg=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=0,sR=.1,eR=-.1,sL=.1,eL=-.1,iR=.0,iL=.0,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0);q=soft.image('hq',dict(K['hq'],rig=Rg,eyes='none',mouth='none'),5.,0,1.,0,((.4,.5,.6),(.62,.60,.60),(.24,.24,.26),(.3,.2,.2)),2.6).astype(np.float32);l=(q[...,:3]@np.array([.114,.587,.299],np.float32))[...,None];A=q[...,3:]/255;q[...,:3]=(q[...,:3]*.25+l*.35+np.array([190,215,200],np.float32)*.42*A);_t['shell']=world.reg('shell',q.clip(0,255).astype(np.uint8))
    H_=1.75*soft.CH/300;W=H_*soft.CW/soft.CH;k_=1.75/300;c.w.bill(_t['shell'],x,z,W,H_,c.cam,y=0-(soft.CH-soft.FY if hasattr(soft,'FY') else 20)*k_,fl=36,L=(1,0),op=.62*a,key=.1,out=c.out)
    def g(F,J):
        P=[J(x+.02+dx,yy,z-.1)[0] for dx,yy in ((0,1.74),(.05,1.62),(-.04,1.52),(.04,1.40),(-.03,1.28),(.03,1.16),(-.02,.95),(.02,.78))];k=J(x,1,z)[1];F.rib(P,k*.09,(60,70,60),.85*a,False,ta=.1,tb=.3);F.rib(P,k*.05,(20,28,22),a,False,ta=.1,tb=.3)
    c.F(g)
@sh('26b',0,'26b',.62,'KENG','KEN',[('26b',0,R_(-1.2,1.5,1.9,-1.0,1.5,6,1330),4),('26b',.30,R_(-1.0,1.5,1.6,-.9,1.5,6,1300),4.2),('26b',.62,R_(-.6,.9,-.6,-.1,3.0,7,1120),6)])
def _(c): # 壳还在那儿，人早溜了
    f=c.T;q=ease((f-t_('26b',.22))/.6);u=ease((f-t_('26b',.36))/1.0);(c.M('hq',-1.35,5.75,eyes='half',mouth='smile',armR=-1.0*(1-q),armL=.1) if q<.5 else SHELL(c,-1.35,5.75,1.));MW(c,.75,5.85,y=.2,eyes='open' if f<t_('26b',.5) else 'wide',mouth='grin' if f<t_('26b',.45) else 'flat',brow=-.6,armR=-1.6,eR=-.05,armL=.8)
    x,y=-1.35+2.05*u,.4+3.9*u;u>.02 and c.M('hq',x+.001,6.3,y=y,contact=0,flip=False,eyes='half',mouth='flat',armR=-2.4 if u>.7 else .4,eR=-.2,armL=.5,size=.98,n=1) if 0 else None
    if u>.02:c.M('hqs',x,6.3,y=y,contact=0,eyes='half',mouth='flat',armR=-2.5 if u>.75 else .5,eR=-.2,armL=.6,lean=.1)
    c.F(lambda F,J:(0 and [F.rib([J(-1.35+.28*math.sin(i*2+v*3),.5+.35*i*.6+v*.35,5.6)[0] for v in np.linspace(0,1,6)],J(0,1,5.6)[1]*.02,(200,240,255),q,False,ta=.2,tb=.2) for i in range(6)],u>.02 and F.rib([J(-1.35+2.05*v,1.3+3.9*v+.35*math.sin(v*5),6.35)[0] for v in np.linspace(max(0,u-.6),u,16)],J(0,2,6.3)[1]*.30,(170,240,170),.6*(1-u*.6),False,ta=.8,tb=.1)));ash(c);tag(c,'空壳','',-1.35,2.3,5.75,on(c,'26b',.30,.2)*(1-on(c,'26b',.55,.2)),'#e0b04a')
@sh('26b',.62,'26b',1,'KENG','KEN',[('26b',.62,R_(.3,1.7,-5.0,.3,3.4,8,1100),12),('26b',1,R_(.3,1.7,-5.6,.3,3.4,8,1100),12)])
def _(c): # 远远一道翠绿的剑光落下来
    f=c.T;s=t_('26b',.86);u=(f-s)/.16;y=5.6;f<s+.22 and c.M('hqs',.7,8.2,y=y-1.6*ease(max(0,u)),contact=0,eyes='open',mouth='flat',brow=-.8,armR=-2.9 if f<s else -1.0,armL=-.4,eR=-.1,lean=.2);f<s+.10 and MW(c,.7,8.3,y=.15,flip=False,eyes='wide' if f>t_('26b',.76) else 'half',look=(0,-6) if f>t_('26b',.76) else (0,0),mouth='o' if f>t_('26b',.76) else 'flat',armR=-.4)
    def g(F,J):
        k=J(.7,2,8.2)[1];ch=ease((f-t_('26b',.66))/.7)
        if u<0:tip=J(1.0,y+1.9,8.1)[0];F.rib([J(1.0+.10*v,y+1.7+2.6*v*ch,8.1)[0] for v in np.linspace(0,1,8)],k*.26,(90,230,110),.95*ch,False,ta=.05,tb=.4);F.rib([J(1.0+.10*v,y+1.7+2.5*v*ch,8.1)[0] for v in np.linspace(0,1,8)],k*.09,(235,255,235),ch,False,ta=.05,tb=.4);F.glow(*tip,k*2.*ch,GRN2,.9*ch)
        else:
            e=math.exp(-(f-s)*2.6);v1=min(1,u);P=[J(.7,9.-9.*v1*q,8.0)[0] for q in np.linspace(0,1,14)];F.rib(P,k*2.4*e,(100,235,120),1.*e,ta=.02,tb=.1);F.rib(P,k*1.1*e,(180,255,190),1.,False,ta=.02,tb=.1);F.rib(P,k*.5*e,(250,255,250),1.,False,ta=.02,tb=.1);u>1 and (F.rib([J(-7+14*q,.05,8.2)[0] for q in np.linspace(0,1,20)],k*.30*e,(150,250,160),e,False,ta=.4,tb=.4),F.glow(*J(.7,.5,8)[0],k*5*e,GRN2,1.),[real.puff(F,J,.7,8,min(.99,(f-s-.16)/.9),d,16,3.2,7+i) for i,d in enumerate((-1,1))])
    c.F(g);shake(c,s+.12,24,4.);white(c,.92*math.exp(-abs(f-s-.16)*14) if f>s else 0)
def bangle(g):g.add('<ellipse cx="80" cy="50" rx="66" ry="34" fill="none" stroke="#5a7a4a" stroke-width="20"/><ellipse cx="80" cy="47" rx="66" ry="34" fill="none" stroke="#a9cf8e" stroke-width="13"/><path d="M22 34C40 16 90 10 118 20" stroke="#f0ffe4" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M60 78l8 6l8 -6l8 6l8 -6" stroke="#4a6a3a" stroke-width="3.4" fill="none"/>')
@sh('27a',0,'27a',1,'KENG','KEN',[('27a',0,R_(.9,.75,2.8,.5,.35,5.4,1300),2.6),('27a',.36,R_(.5,1.0,2.4,-.1,.7,5.4,1300),3.2),('27a',1,R_(.2,1.3,1.4,-.3,1.0,5.4,1280),4)],fade=.35)
def _(c): # 镯子落在地上，叮铃滚两圈
    f=c.T;a,b=seg('27a');u=f-a-.05;h=max(0,1.6*(1-(u/.42)**2)) if u<.42 else .38*max(0,math.sin((u-.42)/.34*math.pi)) if u<.76 else .12*max(0,math.sin((u-.76)/.24*math.pi)) if u<1. else 0;IM(c,'ban',160,100,bangle,.95-.35*min(1,u/1.4),.13+h,5.0,.44,1.,4.,.5*math.sin(u*14)*max(0,1-u/1.3));JI(c,'27j',[(a,dict(turn=.8,lx=2,ly=4,rot=6)),(t_('27a',.20),dict(turn=-.9,rx=30,ry=-34,ly=0,es=1.12,br=.5)),(t_('27a',.45),dict(turn=.9)),(t_('27a',.66),dict(turn=0,rx=34,ry=-18,qx=-34,qy=-18,sm=-.5,br=1,rot=0)),(t_('27a',.97),dict(rx=24,ry=24,qx=-22,qy=24))]+blink(t_('27a',.55)),a,b,-.75,5.1,walk=[(a,a+.5,.2)]);ash(c);c.F(lambda F,J:0<u-.42<.5 and dust(F,J,.8,5.,(u-.42)/.5,.5))
def tablet(g):g.add('<path d="M70 14L190 10L210 60L178 96L206 150L150 292L96 300L60 250L88 180L52 120Z" fill="#cfe0c6"/><path d="M70 14L190 10L196 26L80 32L66 118L52 120Z" fill="#f0f8e6"/><path d="M178 96L140 120L160 170L118 210L140 250" stroke="#5a6a52" stroke-width="5" fill="none"/><path d="M110 60v60M96 78h30M100 104h26M132 190l22 10M126 214l18 8" stroke="#5a7a5a" stroke-width="7" opacity=".75"/><path d="M96 206C120 190 150 214 140 246C128 262 100 250 96 206ZM80 150c10 -6 18 4 12 14c-8 6 -16 -4 -12 -14Z" fill="#8e2326" opacity=".85"/>')
@sh('28a',0,'28a',1,'KENG','KEN',[('28a',0,R_(-.4,1.4,2.2,.1,1.2,5.6,1350),3.5),('28a',1,R_(-.2,1.4,2.5,.25,1.25,5.6,1380),3.2)])
def _(c): # 碎牌子，沾着血
    f=c.T;up=f>t_('28a',.36);c.M('hq',-.75,5.6,eyes='half',mouth='flat',armR=-1.15,eR=-.3,armL=-.8 if up else -.4,eL=-.7,look=(4,2) if not up else (4,0),brow=.4*up);q=ease((f-t_('28a',.30))/.5);IM(c,'ban',160,100,bangle,.05,1.12,5.4,.42*(1-.3*q),1.,4.);IM(c,'tab',260,310,tablet,.05+.65*q,1.2+.35*q,5.35,.20+.62*q,q,3.,.10*math.sin(f*1.8));c.F(lambda F,J:F.glow(*J(.05,1.15,5.4)[0],J(0,1,5.4)[1]*.6,(190,240,190),.7*(1-q)));tag(c,'本命牌','碎的，第 2430 章',.7,2.1,5.35,on(c,'28a',.52,.25),'#cfe0c6')
@sh('28b',0,'28b',.62,'ZIQI','DIA',[('28b',0,R_(-.7,1.6,.4,.0,1.35,6,1230),5.4),('28b',.62,R_(-.5,1.55,1.0,.05,1.35,6,1280),4.8)],fade=.3)
def _(c): # 灵王认得
    f=c.T;g_=f>t_('28b',.20);c.M('hq',-1.25,5.4,eyes='half',mouth='flat',armR=-1.3 if f<t_('28b',.28) else -.3,eR=-.05,handR=hold_pai if not g_ else None);kn=h_(c,'28b',.33,.60);c.M('lw',.95,5.5,flip=True,eyes='wide' if kn else 'half',mouth='none',armR=-1.25,eR=-.35 if g_ else -.1,handR=hold_pai if g_ else None,brow=.9 if kn else .2,look=(-2,4),tilt=.10*math.sin(f*9)*h_(c,'28b',.42,.6));tag(c,'灵王','灵族的头儿',.95,2.3,5.5,in_(c,'28b',.04,'28b',.7),'#cfe0d6')
def LAMP(c,x,y,z):IM(c,'deng',60,100,lambda g:g.add('<path d="M30 4V24" stroke="#5a4030" stroke-width="4"/><path d="M10 26H50L54 84H6Z" fill="#ffd988"/><path d="M10 26H50V32H10ZM6 78H54V86H6Z" fill="#8a5a2a"/><ellipse cx="30" cy="56" rx="11" ry="15" fill="#fffbe0"/>'),x,y,z,.24,1.,4.);c.F(lambda F,J:F.glow(*J(x,y,z)[0],J(x,y,z)[1]*.6,(70,170,255),.6))
def ZEI(c,a=1.,x=0.,y=2.35,z=10.0): # 冻在冰里的俊美青年，金袍，金色符链锁着
    if isinstance(c,Dry):return
    if 'zeiI' not in _t:
        Rg=dict(fA=(-9,0),fB=(9,0),hx=0,hy=0,lean=0,tilt=.12,hem=0,sR=.05,eR=-.2,sL=.02,eL=-.2,iR=.0,iL=.0,tail=tuple(tuple((X-8*j*.05,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0);_t['zeiI']=world.reg('zeiI',soft.image('zei',dict(K['zei'],rig=Rg,eyes='closed',mouth='flat'),6.,-.1,1.,0,((.2,.6,.6),(.86,.66,.46),(.40,.32,.18),(.5,.4,.2)),3.))
    W=soft.CW/soft.CH*3.35;c.w.bill(_t['zeiI'],x,z,W*1.0,3.35,c.cam,y=y-1.45,fl=36,L=(1,0),op=.90*a,key=-.1,out=c.out)
    IM(c,'icev',300,460,lambda g:g.add('<path d="M20 450L44 130L150 10L256 130L280 450Z" fill="#8fd0ee" opacity=".30"/><path d="M44 130L150 10L150 450H92Z" fill="#dff4ff" opacity=".20"/><path d="M70 420L96 150M210 440L196 190M120 200L170 120" stroke="#f4fcff" stroke-width="5" opacity=".6"/>'),x,y+.25,z-.06,3.5,.98*a,2.,key=-.2)
    def g(F,J):
        for i,(x0,y0,x1,y1) in enumerate(((-1.5,3.7,1.35,1.5),(1.5,3.75,-1.35,1.45),(-1.5,2.5,1.5,2.35),(-1.1,1.0,1.2,1.25))):
            P=[J(x+x0+(x1-x0)*u,y0+(y1-y0)*u-.12*math.sin(math.pi*u)+(y-2.35),z-.12)[0] for u in np.linspace(0,1,18)];k=J(x,y,z)[1];q=.75+.25*math.sin(c.T*2+i);F.rib(P,k*.10,(30,120,190),.95*a,False,ta=.02,tb=.02);F.rib(P,k*.045,(120,225,255),q*a,False,ta=.02,tb=.02)
            for u in (.2,.4,.6,.8):F.glow(*J(x+x0+(x1-x0)*u,y0+(y1-y0)*u-.1+(y-2.35),z-.15)[0],k*.22,(80,200,255),.6*q*a)
    c.F(g)
@sh('28b',.62,'28b',1,'BING','BNG',[('28b',.62,R_(-1.4,1.7,.8,-3.6,1.9,7.6,1200),7),('28b',1,R_(-1.0,1.7,.6,-2.8,1.6,7.4,1200),7)],fade=.3)
def _(c): # 提着灯往山底下走
    f=c.T;a=F_('28b',.62);w=(f-a);P=lambda d:(-5.2+.62*(w*1.0-d)+.55,)
    st=lambda q:max(0.,2.2-.571*max(0,q));
    for i,(k,d) in enumerate((('lw',0.),('hq',1.15))):
        s=.9+w*1.05-d;z=9.0-s*.95;y=max(0.,.24*math.floor(max(0,(z-5.6)/.42)+1)) if z>5.6 else 0.;x=-4.35+.35*max(0,s-2.6);c.M(k,x,z,y=y,walk=True,armR=-1.0 if i==0 else -.95,eR=-.4 if i==0 else -1.3,armL=.2 if i==0 else -.7,eL=-.3 if i==0 else -1.5,eyes='half',mouth='none' if i==0 else 'flat');i==0 and LAMP(c,x+.55,y+.95,z-.25)
    b=seg('28b')[1];ZEI(c,.9);JI(c,'28j',[(a,dict(turn=.9,es=1.15,rot=5))],a,b,-3.2,4.6,walk=[(a,b,.7)],size=.96)
@sh('29a',0,'29a',1,'BING','BNG',[('29a',0,R_(-.6,1.1,3.2,.0,1.2,10,1050),6.6),('29a',1,R_(-.2,1.6,3.6,.0,2.4,10,1080),6.4)],fade=.3)
def _(c): # 冰里头，锁着个仙人
    f=c.T;ZEI(c);c.M('hq',-1.7,6.6,rear=True,armR=.2,armL=.2,tilt=-.08);c.M('lw',1.75,6.5,rear=True,armR=-1.0,eR=-.3);LAMP(c,2.3,.95,6.3);tag(c,'偷瓶子的贼','早锁在这儿了',0,4.75,10.,on(c,'29a',.62,.25),'#e0b04a')
@sh('30a',0,'30a',1,'BING','BNG',[('30a',0,R_(-1.5,1.9,2.9,.0,2.1,9,1200),5.4),('30a',1,R_(-1.2,2.0,3.5,.05,2.3,9,1250),5)])
def _(c): # 翻记忆，翻到一半断了
    f=c.T;ZEI(c);c.M('hq',-1.35,7.0,y=.0,eyes='closed' if f<t_('30a',.80) else 'wide',mouth='flat' if f<t_('30a',.8) else 'o',brow=.4,armR=-1.75,eR=-.05,armL=.2,lean=.1);cut_=t_('30a',.78);a=on(c,'30a',.05,.4)*(1-ease((f-cut_)/.25)*.0)
    def g(F,J):
        k=J(0,2,9)[1];h=J(-.85,1.75,6.9)[0];e=J(-.05,3.25,9.8)[0]
        for i in range(4):P=[h*(1-u)+e*u+np.array([0,k*(.16*math.sin(math.pi*u)*math.sin(i*1.6+f*4)+.05*math.sin(u*16+f*13+i))]) for u in np.linspace(0,1 if f<cut_ else max(.05,.45-.5*(f-cut_)),18)];F.rib(P,k*.06,(230,190,110),.7*a,False,ta=.1,tb=.1);F.rib(P,k*.02,(255,250,230),.95*a,False,ta=.1,tb=.1)
        f>cut_ and F.glow(*e,k*1.2*max(0,1-(f-cut_)*2.5),(255,240,210),1.)
    c.F(g);IM(c,'mem',420,300,memimg,1.75,2.75+bob(c,0,.04),7.6,1.9,on(c,'30a',.25,.3),2.);shake(c,cut_,7);tag(c,'只翻着一半','',1.75,3.65,7.6,on(c,'30a',.80,.2),'#8fd0ea')
def memimg(g): # 一段没翻完的记忆：右半边碎了
    g.add('<path d="M14 14H262L236 74L268 128L232 178L258 240L240 286H14Z" fill="#1c2c4a"/><path d="M14 14H262L236 74L268 128L232 178L258 240L240 286H14Z" fill="none" stroke="#bfe6f6" stroke-width="5"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x,y,r in ((50,50,2),(110,36,3),(190,60,2),(70,120,2),(214,110,3),(150,80,2)))+'<path d="M60 40L176 206" stroke="#ffe7a8" stroke-width="7" opacity=".7"/>');bottle_(g,REAL_,186,262,.62);g.add('<path d="M292 40l34 -14l10 34ZM300 120l44 8l-22 36ZM290 200l30 20l-34 24ZM356 70l24 18l-28 12ZM352 210l32 -8l-8 32Z" fill="#1c2c4a" stroke="#bfe6f6" stroke-width="3" opacity=".8"/>')
@sh('30b',0,'30b',1,'YUN','YUEY',[('30b',0,R_(-1.0,2.6,-4.0,.6,6.2,14,1000),12),('30b',.62,R_(-.8,2.2,-2.6,.4,3.6,13,1050),11),('30b',1,R_(-.6,2.2,-1.0,.4,2.9,12,1130),10)],fade=.4)
def _(c): # 跟着他从天上掉下来
    f=c.T;a,b=seg('30b');u=min(1,(f-a)/(t_('30b',.98)-a));x=4.2-3.8*u;y=11.5-8.8*u**1.2;z=11.;c.M('zei',x,z,y=y,contact=0,rot=2.4+3.2*u,eyes='strain',mouth='o',armR=-2.3,armL=-2.0,snap=1,size=1.9);cr=f>t_('30b',.76);BT_(c,'r',x-1.1,y+.75+.3*math.sin(f*3),z-.6,.95,1.,f*2.2,.45,crack=1 if cr else 0)
    def g(F,J):
        for q,w_,col,al in ((0,.9,(255,225,170),.6),(0,.35,(255,250,235),.95)):F.rib([J(x+.9+3.8*v*.5,y+1.2+8.8*v*.62,z+.1)[0] for v in np.linspace(.8,0,18)],J(x,y,z)[1]*w_,col,al,False,ta=.9,tb=.05)
        for i in range(20):v=(f*.9+i*.05)%1;p,k=J(x+.8+1.5*v+.4*math.sin(i*2.),y+1+3*v,z);F.dot(*p,k*.04,(190,235,255),1-v,False)
        s=(f-t_('30b',.76))/.6
        if 0<s<1:p,k=J(x-1.1,y+.75,z-.7);F.glow(*p,k*2*(1-s),(255,255,240),1.);[F.rib([p+k*(.3+1.3*s)*np.array([math.cos(i),math.sin(i)])*q for q in (.6,.8,1.)],k*.05,(200,255,210),1-s,False,ta=.2,tb=.2) for i in range(9)]
    c.F(g)
def card2(k,ch,nm): # 两张书页，底下贴着同一个人
    def d(g):
        g.add('<rect x="10" y="12" width="380" height="490" rx="6" fill="#000" opacity=".25"/><rect x="4" y="4" width="380" height="490" rx="6" fill="#f3e8c8"/><rect x="14" y="14" width="360" height="470" rx="3" fill="none" stroke="#c9b084" stroke-width="3"/>');g.add(f'<text x="194" y="72" {SF} font-size="46" text-anchor="middle" fill="#a8432f">{ch}</text><text x="194" y="124" {SF} font-size="36" text-anchor="middle" fill="#2a2024">{nm}</text>')
        g.add('<rect x="54" y="148" width="280" height="250" fill="#17303f"/><path d="M110 398L122 240L194 166L266 240L278 398Z" fill="#7fc4e4"/><path d="M122 240L194 166L194 398H132Z" fill="#b5e2f5"/><circle cx="194" cy="262" r="27" fill="#fff8ea"/><path d="M168 256C168 226 220 226 220 256C206 244 184 244 168 256Z" fill="#1f2226"/><circle cx="194" cy="230" r="9" fill="#1f2226"/><path d="M182 266h9M198 266h9" stroke="#33282b" stroke-width="3.4" stroke-linecap="round"/><path d="M170 294H218L230 372H158Z" fill="#e0ac3a"/><path d="M118 300L270 340M270 296L118 344M124 366H266" stroke="#ffe08a" stroke-width="5"/>'+''.join(f'<path d="M60 {424+i*20}H{(330,300,260)[i]}" stroke="#8a7a62" stroke-width="6" opacity=".45"/>' for i in range(3)))
    return d
@sh('31a',0,'31b',1,'SHU','SHL',[('31a',0,R_(-.5,1.5,1.0,-.15,1.2,5,1300),4),('31a',1,R_(-.2,1.45,1.5,.0,1.2,5,1330),3.6),('31b',1,R_(.0,1.4,1.9,.12,1.25,5,1380),3.1)],fade=.3)
def _(c): # 两页并在一起
    f=c.T;a,b=seg('31a')[0],seg('31b')[1];q=ease((f-t_('31a',.14))/.35);m=ease((f-t_('31b',.05))/.5);JI(c,'31j',[(a,dict(turn=.8,rx=40,ry=-10,sm=.4)),(t_('31a',.32),dict(rx=46,ry=-24,rot=4)),(t_('31a',.72),dict(turn=.9,ly=-1,rx=-22,ry=-9,br=.5,rot=-4)),(t_('31b',.1),dict(rx=30,ry=-14,es=1.2,rot=4)),(t_('31b',.7),dict(es=1.,eo=1,sm=1.,rot=0))]+blink(t_('31a',.6)),a,b,-1.25,4.55);x0=.35+.13*m;x1=1.72-.20*m;IM(c,'p22',392,502,card2(0,'第 2268 章','冰峰'),x0,1.35,4.75,.98,q,3.,-.04*(1-m));IM(c,'p24',392,502,card2(1,'第 2432 章','再见灵王'),x1,1.35,4.70,.98,on(c,'31a',.02,.3),3.,.05*(1-m));tag(c,'像是同一个','看前后推的',(x0+x1)/2,1.95,4.6,on(c,'31b',.45,.2),'#e0584a')
@sh('32a',0,'32a',1,'BING','BNG',[('32a',0,R_(1.0,2.0,2.4,1.5,2.35,10,1100),7),('32a',1,R_(1.1,2.0,2.7,1.55,2.35,10,1120),6.8)],fade=.35)
def _(c): # 一边是冰，一边他才往下飞
    ZEI(c);f=c.T;a=seg('32a')[0];u=(f-a)/(seg('32a')[1]-a);im=_down();y0=0
    def p(V):
        W=930;k=ease((f-a)/.35);x=int(1920-W*k);h=im.shape[0]-1080;q=im[int(h*.45*u):int(h*.45*u)+1080,:W];q=q.copy();s=_mlsm();X=int(520-40*u);Y=int(120+430*u+10*math.sin(f*3));ovl(q,s,X-s.shape[1]//2,Y);V.out[:,x:]=q[:,:1920-x];V.out[:,max(0,x-8):x]=(200,235,250)
    c.post(p)
_im={}
def _down(): # 右半边的天：预先算一张高的
    if 'd' not in _im:
        q=cv2.resize(cv2.imread('m_sky.jpg'),(1920,1080));q=cv2.resize(q[:,480:1440],(1500,1688),interpolation=cv2.INTER_LINEAR)[:, 200:1130];_im['d']=q
    return _im['d']
def _mlsm():
    if 's' not in _im:
        Rg=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=-.06,hem=6,sR=.75,eR=-.3,sL=.75,eL=-.3,iR=.7,iL=.7,tail=tuple(tuple((X-8*j*.8,-66+5*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=-.3);_im['s']=soft.image('ml',dict(K['ml'],rig=Rg,eyes='half',mouth='flat',look=(0,4)),14.,-.2,1.,0,((.5,.7,.5),(.70,.68,.68),(.24,.34,.42),(.1,.2,.2)),1.35)
    return _im['s']
def ovl(d,im,x,y):
    h,w=im.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(d.shape[1],x+w),min(d.shape[0],y+h)
    if X1<=X0 or Y1<=Y0:return
    q=im[Y0-y:Y1-y,X0-x:X1-x];al=q[...,3:].astype(np.float32)/255;d[Y0:Y1,X0:X1]=(d[Y0:Y1,X0:X1]*(1-al)+q[...,:3]).clip(0,255).astype(np.uint8)
@sh('33a',0,'33a',1,'MISHI','MIS',[('33a',0,R_(-.6,1.6,1.4,.0,1.45,6,1250),4.6),('33a',1,R_(-.4,1.55,1.8,.0,1.45,6,1280),4.2)],fade=.4)
def _(c): # 两只瓶子摆一块儿
    f=c.T;a,b=seg('33a');q=ease((f-t_('33a',.25))/.4);JI(c,'33j',[(a,dict(turn=.6,es=1.2,br=.8,rx=26,ry=-34)),(t_('33a',.22),dict(rx=44,ry=-16,es=1.)),(t_('33a',.80),dict(turn=.9,rx=46,ry=-10,ba=.6,sm=-.2,rot=5))],a,b,-1.9,5.0);BT_(c,'r',-.35,1.45+bob(c,0,.04),5.7,1.05,1.,0,.9);BT_(c,'f',1.05,1.38+bob(c,1.5,.04),5.6,.86*q+.01,q,0,.6);tag(c,'韩立那只','真的',-.35,2.35,5.7,on(c,'33a',.02,.25),'#8ac25e');tag(c,'马良那只','仿的',1.05,2.25,5.6,on(c,'33a',.72,.2),'#e0584a')
def circle(F,J,t,a): # 淡金色的阵
    for R,w,n,s in ((1.62,.030,0,1),(1.30,.018,0,-1),(.82,.022,0,1)):F.rib([J(R*math.cos(v),.16,6.0+R*math.sin(v))[0] for v in np.linspace(0,6.29,70)],J(0,.1,6)[1]*w,(120,215,255),.9*a,False,ta=.01,tb=.01)
    for i in range(16):v=i*.3927+t*.35;F.rib([J(R*math.cos(v+d),.16,6.0+R*math.sin(v+d))[0] for R,d in ((1.34,0),(1.45,.05),(1.58,-.02))],J(0,.1,6)[1]*.022,(170,235,255),.95*a,False,ta=.1,tb=.1)
    for k in (0,1):F.rib([J(1.28*math.cos(j*2.0944+k*1.047-t*.2),.16,6.0+1.28*math.sin(j*2.0944+k*1.047-t*.2))[0] for j in (0,1,2,3)],J(0,.1,6)[1]*.018,(130,215,255),.8*a,False,ta=.01,tb=.01)
    for i in range(22):u=(t*.35+i*.0455*7)%1;v=i*2.4;F.dot(*J(1.5*math.cos(v),.2+2.2*u,6.0+1.5*math.sin(v))[0],J(0,1,6)[1]*.013,(150,225,255),a*(1-u),False)
@sh('33b',0,'33b',1,'MISHI','MIS',[('33b',0,R_(.5,1.7,.4,.0,1.35,6,1200),5.6),('33b',.55,R_(.3,1.6,1.2,.0,1.35,6,1260),4.8),('33b',1,R_(.1,1.5,2.0,.0,1.3,6,1350),4)])
def _(c): # 小的在上头倒着，化进底下那只
    f=c.T;m=ease((f-t_('33b',.50))/1.7);c.M('hq',-1.95,6.5,sit=True,eyes='closed',mouth='flat',armR=-.9,eR=-1.3,armL=-.7,eL=-1.4);BT_(c,'r',0,.98+bob(c,0,.03),6.0,1.05,1.,0,.8+1.3*m);BT_(c,'f',0,2.22-.62*m+bob(c,1,.02)*(1-m),5.95,.62*(1-.75*m)+.01,1-ease((m-.7)/.3),math.pi,.8)
    c.F(lambda F,J:(circle(F,J,f,1.),[F.rib([J(.18*math.sin(i*1.3+u*9+f*5)*(1-u*.6),2.0-.62*m-u*(.55-.3*m),5.9)[0] for u in np.linspace(0,1,12)],J(0,1,6)[1]*.05,(120,240,150),.8*in_(c,'33b',.30,'33b',1.),False,ta=.2,tb=.2) for i in range(4)],m>.9 and F.glow(*J(0,1.,5.9)[0],J(0,1,6)[1]*2.*(1-(m-.9)*4),(200,255,210),1.)));f<t_('33b',.6) and tag(c,'闭关两年','第 2432 章',-1.95,1.85,6.5,on(c,'33b',.18,.25),'#5cc0a0')
@sh('34a',0,'34a',1,'PK','YUNL',[('34a',0,R_(.3,1.45,1.6,.2,1.25,6,1330),4.4),('34a',.42,R_(.4,1.5,.4,.1,1.4,6.4,1250),5.4),('34a',1,R_(.5,1.7,-1.2,-.2,1.9,8,1130),7)],fade=.45)
def _(c): # 揣回怀里，走了
    f=c.T;a,b=seg('34a');g_=t_('34a',.98);tk_=t_('34a',.55);x,w=go(c,g_,b+1.,.15,-3.6);hid=f>tk_+.35;c.M('hq',x,5.9+1.2*max(0,(f-g_)/3),flip=f>g_-.12,rear=False,walk=w,eyes='half',mouth='smile' if f>tk_ and f<g_ else 'flat',armR=-1.25 if f<tk_ else -.8,eR=-.4 if f<tk_ else -1.7,handR=HBR if not hid else None,fR='fist',armL=-.7 if hid else .1,eL=-1.5 if hid else -.2)
    JI(c,'34j',[(a,dict(turn=-.7,sm=.3,rx=-20,ry=-6,rot=-3)),(tk_,dict(rx=26,ry=27,rot=3,es=1.1)),(g_+.2,dict(turn=-.95)),(g_+.9,dict(turn=.05,rx=32,ry=-20,qx=-32,qy=-20,br=1,sm=.4,es=1.)),(g_+1.7,dict(rx=26,ry=27,qx=-23,qy=27,br=0,sm=1.,eo=-1.,sq=1.05)),(g_+2.0,dict(sq=1.))],a,b,1.75,5.4,flip=False)
C['hqs']=dict(C['hq']);K['hqs']=dict(K['hq'])
# ---------- 收尾 ----------
lib6.hudof=lambda t:'';lib6.POPS=[];lib6.CUES=[];TJN=dict()
kit.SH.sort(key=lambda s:s['t0']);bad=[(IDS[a['b']],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6];assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6 and SH[0]['t0']==0,(bad,SH[-1]['t1'],TOTAL)
frame=lib6.frame;jolt=lambda *a,**k:None;kit3.install(lib6,sys.modules[__name__])
import film_things
things_=film_things.things
def _lk(lit,T_):
    if lit=='MAP':return [0.,*(float(1-ease((T_-m())/.18)) for m in MO[1:]),1.]
real.LK[0]=_lk;real.install(sys.modules[__name__])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='n':print(len(SH),TOTAL/len(SH),[(IDS[s['b']],round(s['t0'],1),round(s['t1']-s['t0'],1)) for s in SH])
    if a in('grid','at'):
        I=[];ts=[float(x) for x in sys.argv[3:]] if a=='at' else list(np.arange(*map(float,sys.argv[3:6])))
        for t in ts:q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(q,f"{t:.1f}",(560,30),0,.7,(0,0,255),2);I.append(q)
        while len(I)%3:I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,86])
    if a=='mid':
        I=[];s0,s1=int(sys.argv[3]),int(sys.argv[4])
        for s in SH[s0:s1]:
            for u in (.3,.85):
                t=s['t0']+(s['t1']-s['t0'])*u;q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(q,f"{IDS[s['b']]} {t:.1f}",(500,30),0,.7,(0,0,255),2);I.append(q)
        while len(I)%4:I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+4]) for k in range(0,len(I),4)]),[1,88])
    if a=='pick': # 每个镜头存一张静帧
        for i in range(int(sys.argv[3]),len(SH),int(sys.argv[4])):
            s=SH[i];u={'19a':.35,'33b':.35,'14a':.85,'05a':.8,'08a':.85,'03b':.5,'30b':.8}.get(IDS[s['b']],.7);cv2.imwrite(f'{sys.argv[2]}/{i:02d}.jpg',frame(min(s['t0']+(s['t1']-s['t0'])*u,TOTAL-.65)),[1,90]);print(i,flush=True)
    if a=='one':cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,93])
    if a=='seg':
        n0,n1=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p {sys.argv[4]}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(n0,n1):p.stdin.write(frame(i/25).tobytes())
        p.stdin.close();assert p.wait()==0
