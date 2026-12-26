# -*- coding: utf-8 -*-
"""放招用的特效贴图（重画版）：火弹 huo2、爆开的火云 bao2、驱物术的法阵 zhen、绕剑的灵气 rao0/rao1、清楚的飞剑 jian2、护罩碎片"""
from luori import *
def wen(g,P,c,o,n,seed,lc): # 火舌：沿着身子往后甩，一条条弯的
    pass
def she(x,y,a,l,w,k=.5): # 一条火舌：根在 x,y，朝 a，长 l，宽 w，尖往一边弯
    d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); p=np.array([x,y],float); T=lambda u,v:(p+d*l*u+n*w*v).tolist(); return cr([T(-.05,-.5),T(.30,-.62),T(.62,-.30+k*.5),T(1.,k*1.5)+[1],T(.66,.22+k*.7),T(.34,.56),T(-.05,.5)],6,True)
def huo2_(g): # 火弹 900×560，头在右边
    q=np.random.RandomState(4); cx,cy,R=610,280,170; g.fill(El(cx,cy,270,270,60),g.rg([(0,'#ffb347',.75),(.6,'#ff6a1e',.30),(1,'#ff4a10',0)],cx,cy,265))
    for r_,l,w,c,n,lw in ((1.0,430,120,'#b8260f',13,4),(.92,360,104,'#e8481a',12,0),(.78,290,88,'#ff7f22',11,0),(.60,220,70,'#ffb836',9,0),(.42,150,50,'#ffe684',7,0)):
        for i in range(n):
            a=math.pi+(i-(n-1)/2)/(n-1)*2.9; b=math.pi+(i-(n-1)/2)/(n-1)*1.15; L_=l*(1-.42*abs(i-(n-1)/2)/(n/2))*q.uniform(.75,1.15); g.shp(she(cx+R*r_*.72*math.cos(a),cy+R*r_*.72*math.sin(a),b+q.normal(0,.08),L_,w,q.uniform(-.75,.75)),c,lw or .01,'#5a120a')
        g.shp(El(cx,cy,R*r_,R*r_,50),c,lw or .01,'#5a120a')
    g.fill(El(cx+18,cy-8,78,74,40),g.rg([(0,'#ffffff'),(.6,'#fff8d0'),(1,'#ffe684',0)],cx+18,cy-8,80))
    for i in range(5): a0=q.uniform(-1.2,2.2)+i*1.1; g.ln(cr([[cx+R*(.62+.06*i)*math.cos(a0+u),cy+R*(.62+.06*i)*math.sin(a0+u)] for u in np.linspace(0,1.5,6)],4),7,'#fff3b0',.85,.5,.5)
    for _ in range(26): x=q.uniform(170,520); y=cy+q.normal(0,120); s=q.uniform(3,9); g.shp(cr([[x-s*2.2,y,1],[x,y-s],[x+s*1.4,y],[x,y+s]],3,True),['#ffcf5a','#ff8a2a','#fff0a8'][q.randint(3)],.01,'#fff')
def yun_(g,x,y,R,c1,c2,lc,seed,n=9): # 一团火云：圆瓣围边，里头卷
    q=np.random.RandomState(seed); P=[]
    for i in range(n):
        a=6.2832*i/n+q.uniform(-.1,.1); r=R*q.uniform(.86,1.08); P.append([x+r*math.cos(a),y+r*math.sin(a)]); b=a+3.14/n; r2=R*.80; P.append([x+r2*math.cos(b),y+r2*math.sin(b),1])
    E=[]; m=len(P)
    for i in range(0,m,2):
        a=np.array(P[i-1][:2]); b=np.array(P[i+1][:2]); c=(a+b)/2; o=c-np.array([x,y]); o/=np.linalg.norm(o)+1e-6; w=np.linalg.norm(b-a)/2; t0=math.atan2(*(a-c)[::-1]); s=1
        E+=[(c+ (a-c)*math.cos(u)+o*w*1.25*math.sin(u)).tolist() for u in np.linspace(0,math.pi,9)]
    g.shp(np.array(E),g.rg([(0,c1),(.62,mix(c1,c2,.45)),(1,c2)],x-R*.2,y-R*.25,R*1.25),5,lc); [g.ln(cr([[x+R*r_*math.cos(a+u),y+R*r_*math.sin(a+u)*.95] for u in np.linspace(0,1.7,7)]+[[x+R*r_*.62*math.cos(a+2.),y+R*r_*.62*math.sin(a+2.)]],4),5,lc,.55,.3,.5) for r_,a in ((.62,q.uniform(0,6)),(.45,q.uniform(0,6)),(.74,q.uniform(0,6)))]
def bao2_(g): # 炸开：外圈尖焰，中间火云一朵朵 1000×1000
    q=np.random.RandomState(9); C=500; g.fill(El(C,C,490,490,60),g.rg([(0,'#fff0b0',1),(.45,'#ffa030',.75),(1,'#ff5a10',0)],C,C,490))
    for r0,l,w,c,n in ((190,225,86,'#c42d10',19),(170,190,74,'#ff6a1c',17),(150,160,62,'#ffbe3c',15)): [g.shp(she(C+r0*math.cos(a),C+r0*math.sin(a),a+q.normal(0,.10),l*q.uniform(.65,1.2),w,q.uniform(-.5,.5)),c,4 if c=='#c42d10' else .01,'#5a120a') for a in np.linspace(0,6.2832,n,endpoint=False)]
    L=[(6.2832*i/8+q.uniform(-.15,.15),q.uniform(195,222),q.uniform(84,108)) for i in range(8)]; [yun_(g,C+r*math.cos(a),C+r*math.sin(a),R,'#ff9c34','#c8330f','#5a120a',i+2) for i,(a,r,R) in enumerate(L)]
    [yun_(g,C+106*math.cos(a),C+106*math.sin(a),104,'#ffe078','#ff8a24','#8a2a0e',i+20) for i,a in enumerate(np.linspace(.4,6.6,6,endpoint=False))]; yun_(g,C,C,120,'#fffde8','#ffd65c','#c8641a',40)
def zhen_(g): # 掌前的法阵：两圈、八格云纹、中间一个「御」
    C=300; c='#c8fff0'; o='#2f9a86'; E=lambda r:El(C,C,r,r,90); g.fill(E(290),g.rg([(0,'#7ff0d8',.10),(.8,'#3fc8ac',.28),(1,'#3fc8ac',0)],C,C,290))
    for r,w in ((262,9),(238,4),(150,7),(136,3)): P=np.vstack([E(r),E(r)[:1]]); g.ln(P,w+7,o,.75,0,0,0); g.ln(P,w,c,1,0,0,0)
    for i in range(8): a=6.2832*i/8; x,y=C+194*math.cos(a),C+194*math.sin(a); cloudscroll(g,x,y,34,o,9,1 if i%2 else -1); cloudscroll(g,x,y,34,c,4.4,1 if i%2 else -1); b=a+.3927; g.ln(np.array([[C+152*math.cos(b),C+152*math.sin(b)],[C+236*math.cos(b),C+236*math.sin(b)]]),5,c,.9,0,0)
    g.add(f'<text x="{C}" y="{C+62}" font-family="Noto Serif CJK SC" font-weight="900" font-size="172" text-anchor="middle" fill="#eafff8" stroke="{o}" stroke-width="12" paint-order="stroke">御</text>')
def rao_(fr): # 绕着剑转的灵气，前半圈、后半圈分两张 1000×300
    def d(g):
        for k,(ph,w,c) in enumerate(((0,34,'#2fae95'),(0,17,'#8ff5dc'),(0,6,'#f2fffb'),(2.2,24,'#2fae95'),(2.2,11,'#8ff5dc'),(4.1,14,'#5fdcc0'))):
            U=np.linspace(0,1,240); X=30+940*U; A=(62+54*np.sin(U*3.14))*(1 if k<3 else .82); T=U*17+ph; Y=150+A*np.sin(T); S=np.cos(T)>0 if fr else np.cos(T)<=0; i=0
            while i<240:
                if S[i]:
                    j=i
                    while j<240 and S[j]: j+=1
                    j-i>5 and g.ln(np.stack([X[i:j],Y[i:j]],1),w*(1 if fr else .7),c,1 if fr else .55,.45,.45); i=j
                else: i+=1
    return d
def jian2_(g): # 飞剑，横着，尖在左 900×200
    g.shp(cr([[14,100,1],[120,66],[610,58,1],[610,142,1],[120,134]],4,True),g.lg([(0,'#ffffff'),(.48,'#d5e2e2'),(.5,'#8fa3a6'),(1,'#c3d0d0')],0,58,0,142),5,'#22292c'); g.ln(np.array([[40.,100],[606,100]]),4,'#5a6a6e',1,.02,.02); g.ln(cr([[120,78],[360,72],[600,71]],5),5,'#ffffff',.9,.2,.1)
    [g.ln(cr([[x,86],[x+16,100],[x,114]],3),3,'#7f9296',.8,.1,.1) for x in range(200,560,60)]; g.shp(cr([[600,40,1],[640,52],[652,100],[640,148],[600,160,1],[618,100]],4,True),'#c9a24a',5,'#22292c'); g.shp(R4(648,78,800,122),'#4a3a34',5,'#22292c'); [g.ln(np.array([[x,80.],[x+14,120]]),6,'#b98f4a',1,0,0) for x in range(662,790,24)]; g.shp(El(818,100,26,30),'#c9a24a',5,'#22292c'); g.ln(cr([[842,100],[866,120],[858,160],[880,190]],4),7,'#b8362c',1,.1,.5)
def tx(S):
    if 'huo2' in S: return S
    b=lambda k,w,h,f,W,H,sc=1.6: S.__setitem__(k,(bake('tx_'+k,w,h,f,sc),W,H))
    b('huo2',900,560,huo2_,1.8,1.12); b('bao2',1000,1000,bao2_,2.,2.); b('zhen',600,600,zhen_,1.,1.,2); b('rao0',1000,300,rao_(0),1.7,.51); b('rao1',1000,300,rao_(1),1.7,.51); b('jian2',900,200,jian2_,1.5,.333,2); return S
ZHAO=dict(LUO,amb=(.60,.47,.42),sun=(.30,.30,.42),fog=('#2c3a5c',10,60,.86),sky=sky('#121d3a','#4a4a72','#8a6a7a',-.42,.7),lamps=[]) # 放招时四周暗下来，人用 L 提亮
