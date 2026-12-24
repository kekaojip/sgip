# -*- coding: utf-8 -*-
"""《飞升考试》第四稿新图：门口人山人海、主角看题、这谁会啊、魂围着椅子、咻地飞回去、梯子、梯子自己走、神君炸出来、监控里的魂、倒成线稿"""
import dh
from dh import *
import film_xd,film_lz,film_bq,film_kc
from film_xd import kmk,KML,KKL,kjk,ZK,NX,NZ,jingdeng,kui,paizi,_jian
from film_dj import YE,ding,tai,shandian
from film_gg import chen
from film_kc import ground,rail,far,desk,pai,mast,vban,hall
kit.SH.clear()
V0=1.5
# ================= 新人物：妈妈、奶奶、男孩、女孩、爸爸 =================
def huaz(col): return dian_(col,12,2.6,3)
mk('niang','#d8262a','#f2544a','pi',hair='#2a2028',k=dict(zan='#ffd35a',tie='#ffe08a'),long=True,trim='#ffd35a',sash='#a81420',pat=huaz('#ffd35a'))
mk('niang2','#3f9a8a','#7fd0be','pi',hair='#4a2c22',k=dict(zan='#ff8a7a',tie='#ffd0c0'),long=True,trim='#fff2d8',sash='#1f5a50',pat=huaz('#e8fff4'))
mk('popo','#7a4a7e','#a878ac','shuang',hair='#e4e0da',k=dict(tie='#c8403a'),trim='#f0e0c0',sash='#4a2850')
mk('die','#4a6a8a','#7a9aba','fang',hair='#26242a',trim='#e8e0d0',sash='#2a3a50',face=people._n(hu_ba,'hbd'))
mk('wa','#f2b62a','#ffd866',None,hair='#2a2226',trim='#c8301f',sash='#c8301f')
mk('niu','#ff7aa8','#ffb0cc','shuang',hair='#3a2224',k=dict(tie='#ffe14a'),trim='#ffffff',sash='#c83a6a')
def gun(t,c='#c5281c',w=58): # 举在头上的小牌子，字多的
    def f(P,O,ink,G,E): G('translate(1 42)'); P('M-2.6 -14h5.2v60h-5.2Z','#a87a4c'); P(f'M{-w-3} 42h{2*w+6}v46h{-2*w-6}Z','#8a5a34'); P(f'M{-w} 45h{2*w}v40h{-2*w}Z','#ffe98a'); G(f'">'+f'<text x="0" y="-56" transform="rotate(180)" font-family="{SS}" font-weight="900" font-size="26" text-anchor="middle" fill="{c}">{t}</text>'+'<g transform="'); E(); E(); E()
    return people._n(f,'gun'+t)
def qi(P,O,ink,G,E): # 小红旗
    G('translate(1 42)'); P('M-2 -14h4v84h-4Z','#a87a4c'); P('M2 70Q22 78 42 66V38Q22 50 2 42Z','#e23a2c'); P('M2 70Q22 78 42 66',None,'#ff8a70',2); E()
def ganzhe(P,O,ink,G,E): # 甘蔗：节节高
    G('translate(1 42)'); P('M-4 -30h8v130h-8Z','#6a3a5a'); [P(f'M-4.6 {y}h9.2',None,'#c8a0b8',2.4) for y in range(-20,100,20)]; P('M0 100Q-22 118 -30 108M0 100Q4 128 -8 134M0 100Q24 120 32 106',None,'#5fae4a',5); E()
def jianr(c,x,y,z,rot=0.,w=1.7): # 飞剑，剑尖朝右
    h=w*120/920; c.w.bill(_soft('jgr',512,160,'<defs><radialGradient id="g"><stop offset="0" stop-color="#bff4ff" stop-opacity=".95"/><stop offset=".45" stop-color="#7fe0ff" stop-opacity=".45"/><stop offset="1" stop-color="#7fe0ff" stop-opacity="0"/></radialGradient></defs><ellipse cx="256" cy="80" rx="256" ry="80" fill="url(#g)"/>'),x,z+.03,w*1.35,w*.42,c.cam,y=y-w*.21,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,w*.21),op=.6,key=.05)
    c.w.bill(_soft('jianr',920,120,'<g transform="translate(920 0) scale(-1 1)">'+_jian()+'</g>'),x,z,w,h,c.cam,y=y-h/2,fl=36,L=(1.,0),out=c.out,rot=rot,piv=(0,h/2),key=-.05)
    c.F(lambda F,J:[F.rib([J(x-w*.5-.1-q,y+k,z)[0] for q in np.linspace(L,0,14)],6,(255,250,235),.7,ta=.9,tb=.1) for k,L in ((.10,1.5),(-.05,2.1),(.75,1.2),(1.15,1.6))])
# ================= 0 门口，人山人海 =================
AN=[0]; FEI=[0.]; NIP=[2.2]
def bob(c,x,z): return abs(math.sin(c.T*5.2+x*3.1+z*1.7))*.10*AN[0]
def ren(c,w,x,z,k=0,**o): # 一个送考的
    if AN[0]: q=math.sin(c.T*7+x*2.3+z); o=dict(o,y=bob(c,x,z)); o['armR']=o.get('armR',-.4)+.20*q*(o.get('armR',-.4)<-1.2); o['armL']=o.get('armL',.4)+.20*q*(o.get('armL',.4)>1.2)
    s={'niang':.96,'niang2':.94,'popo':.86,'laotou':.90,'die':1.02,'wa':.60,'niu':.58}.get(w,SIZE.get(w,1.)); c.M(w,x,z,**dict(dict(size=s,snap=1,blink=0,eyes='happy',mouth='none' if w in('laotou','man','sf1','sf2') else 'grin',armR=-.4,armL=.4),**o))
def jing_(c,w,k,x,z,**o): # 孩子骑在大人脖子上
    ren(c,w,x,z,armR=-2.15,eR=-.75,armL=2.15,eL=.75,**{a:b for a,b in o.items() if a=='rear'}); h=1.75*{'die':1.02,'hanq':1.,'lv':1.}.get(w,1.); c.M(k,x+.02,z-.03,**dict(dict(y=h*.86+bob(c,x,z),size=.60,sit=True,contact=0,nosh=1,snap=1,blink=0,eyes='happy',mouth='grin',armR=-2.5,eR=-.1,armL=2.4,eL=.1),**o))
def hengfu(c,t,x,y,z,w,h,key): bl(c,_soft(key,1400,int(1400*h/w),f'<rect width="1400" height="{1400*h/w:.0f}" rx="6" fill="#c8261c"/><path d="M0 12H1400M0 {1400*h/w-12:.0f}H1400" stroke="#ffd35a" stroke-width="8"/>'+tx(700,1400*h/w*.74,1400*h/w*.62,t,'#ffe88a',900,SS)),x,y,z,w,h)
@tk(0,0,1,0,'KMK',KML,[(0,0,R_(-.12,3.75,-7.9,.0,2.22,8,1130),10)])
def _(c):
    c.M('dizi',2.62,6.05,eyes='open',mouth='flat',armR=-.35,eR=-.2,blink=0); c.M('shou',4.92,9.1,eyes='wide',mouth='o',armR=-2.7,armL=2.7,eR=0,eL=0,blink=0)
    w8=math.sin(c.T*8)*AN[0]; c.M('ni',.05,NIP[0],rear=True,walk=bool(AN[0]),armR=.3+.3*w8,armL=-.3+.3*w8,size=1.05,blink=0)
    c.M('man',4.60,1.95,y=1.62,size=1.02,snap=1,contact=0,nosh=1,eyes='open',mouth='none',look=(-3,1),armR=-2.35,eR=-.2,armL=.5,eL=.3,handR=paizi('准考'),blink=0)
    for x,y,z,w in ((-4.3,5.05,5.6,'shou'),(-1.3,5.75,6.6,'shusheng')): # 送考的飞剑，往右飞，脸朝右
        x+=FEI[0]; y+=.07*math.sin(c.T*5+x)*AN[0]
        jianr(c,x,y,z,-.05,2.1); c.M(w,x-.05,z-.02,y=y+.08,size=.92,snap=1,contact=0,nosh=1,eyes='open' if w=='shou' else 'wide',mouth='talk' if w=='shou' else 'teeth',open=.8,look=(4,0),armR=-1.6 if w=='shou' else -2.3,eR=0 if w=='shou' else -.7,armL=.5 if w=='shou' else 2.3,eL=.2,lean=.10,blink=0)
        w=='shou' and jingdeng(c,x-.78,y-.02,z-.05)
    # 路两边，靠近大门的两排，脸朝外
    r=RS(3); P1=('die','niang2','popo','hanq','lv','niang','laotou','wan2','diao','jie','heshang','zi')
    k=0
    for z in (6.3,5.2,4.2):
        for s in (-1,1):
            for i in range(5):
                x=s*(1.75+.78*i+r.uniform(-.12,.12)); k+=1
                if (s<0 and x<-2.7 and z<5.3) or (s>0 and z<4.6 and x>1.9) or (s>0 and x>2.1 and z>5.8): continue
                ren(c,P1[k%len(P1)],x,z+r.uniform(-.15,.15),armR=-2.4 if k%3==0 else -.5,armL=2.4 if k%4==1 else .5,flip=s>0)
    # 旗袍师父、爸妈、爷爷奶奶、孩子
    ren(c,'sf1',-2.0,1.5,size=1.02,armR=-2.45,eR=-.15,armL=.3,handR=kui); ren(c,'sf2',-3.0,1.7,size=1.06,armR=.2,armL=2.5,eL=.1,handL=paizi('必过'))
    jing_(c,'die','wa',-1.75,-.45,handR=gun('哥加油')); ren(c,'niang',-2.62,-.25,armR=-2.4,eR=-.1,handR=kui); ren(c,'niu',-3.25,-.65,armR=-2.5,handR=qi,armL=.9)
    ren(c,'popo',-4.0,-.3,eyes='closed',mouth='smile',armR=-1.0,eR=-1.5,armL=1.0,eL=1.5); ren(c,'laotou',-4.85,-.1,armR=-.7,eR=-.4,handR=ganzhe); ren(c,'niang2',-5.7,-.4,armL=2.4,eL=.1); ren(c,'wa',-6.3,-.9,armR=-2.4,handR=qi); ren(c,'heshang',-6.9,0,armR=-1.0,eR=-1.5,armL=1.0,eL=1.5,eyes='closed',mouth='smile')
    jing_(c,'hanq','niu',1.85,-.5,handR=gun('爹必过')); ren(c,'niang2',2.75,-.2,armR=-.9,eR=-1.0,armL=2.45,handL=kui); ren(c,'wa',3.35,-.8,armR=-2.5,handR=qi,armL=2.3); ren(c,'popo',4.1,-.45,armR=-2.3,eR=-.2,flip=True); ren(c,'die',4.95,-.25,armR=-2.4,armL=2.4,mouth='yell'); ren(c,'fen',5.7,-.7,armL=2.4); ren(c,'niang',6.45,-.2,armR=-2.4,eR=-.1,flip=True); ren(c,'laotou',7.15,-.4)
    for x,z,w,o in ((-1.62,-1.55,'niu',dict(armR=-2.5,handR=qi)),(1.62,-1.5,'wa',dict(armL=2.4)),(-6.6,-1.5,'fen',dict(armR=-2.4)),(6.7,-1.5,'niu',dict(armR=-2.5,handR=qi))): ren(c,w,x,z,**o)
    W_=('niang','die','niang2','laotou','popo','hanq','diao','lv','wan2','heshang','jie','daozhang'); q=0
    for x,z in [(-7.6+.8*i,8.6+.25*(i%2)) for i in range(5)]+[(5.9+.8*i,7.4+.3*(i%2)) for i in range(5)]+[(-8.6+.75*i,5.9) for i in range(3)]+[(7.4+.75*i,4.9) for i in range(4)]+[(-8.4+.8*i,1.3) for i in range(3)]+[(7.3+.8*i,1.5) for i in range(3)]: q+=1; ren(c,W_[(q*5)%12],x+r.uniform(-.1,.1),z,armR=-2.4 if q%3 else -.5,armL=2.4 if q%4==1 else .5,flip=x>0,handR=qi if q%5==0 else None) if q%5==0 else ren(c,W_[(q*5)%12],x+r.uniform(-.1,.1),z,armR=-2.4 if q%3 else -.5,armL=2.4 if q%4==1 else .5,flip=x>0)
    hengfu(c,'全村的希望　就看今天',-3.72,.38,-1.25,3.7,.56,'hf_a'); hengfu(c,'考不上　也回家吃饭',3.78,.38,-1.25,3.6,.56,'hf_b')
    AN[0] or mingzi(c,'你','#8ff6ff',.05,2.12,2.2,50)
# ================= 显示器屏保：你一直没看监控 =================
def pm(key,x,y,z,w,h,yaw,s,W): # 贴在屏幕上的画
    return key,x,y,z,w,h,yaw,s,W
BAO='<rect width="1062" height="400" fill="#0b2a3c"/><circle cx="531" cy="150" r="78" fill="#dff6ff"/><path d="M531 72A78 78 0 0 1 531 228A39 39 0 0 1 531 150A39 39 0 0 0 531 72Z" fill="#0b2a3c"/><circle cx="531" cy="111" r="12" fill="#0b2a3c"/><circle cx="531" cy="189" r="12" fill="#dff6ff"/>'+tx(531,326,62,'屏保：心静自然凉','#a8e4ff',700,SS)
def kjb():
    b=kjk(); T_=1.5+.76; box(b,.42-1.06,.42+1.06,T_+.17,T_+.99,1.925,1.94,50,'#0b2a3c',.004); decal(b,'pbao',BAO,1062,400,.42,T_+.58,1.915,2.12,.80,51,.036,0,420); return b
KJB=dict(setsyr.PKN); reg('KJB',kjb,'KJBL',KE2,KJB,real.DAYL,.66)
# ================= 1 主角视角看题 =================
def shiti(nm=3):
    s='<rect width="1120" height="1060" fill="#fffaf0"/><rect x="14" y="14" width="1092" height="1032" fill="none" stroke="#d8cdb4" stroke-width="4"/>'+tx(560,92,62,'越国飞升统一考试','#1d1a1c',900,SF)+tx(960,92,34,'监考官卷','#c5281c',900,SS)+tx(70,262,54,'姓名：','#1d1a1c',800,SF,'start')+tx(288,276,128,'监考官'[:nm],'#17151a',900,SF,'start')+'<path d="M230 296H760" stroke="#2a2c34" stroke-width="4"/><path d="M50 340H1070" stroke="#1d1a1c" stroke-width="5"/>'
    for i,(q,f) in enumerate((('一、简述御剑飞行的原理。','（50 分）'),('二、写出灵气的化学式。','（30 分）'),('三、画出你的元婴，并上色。','（20 分）'))): y=430+i*205; s+=tx(64,y,60,q,'#1d1a1c',900,SF,'start')+tx(1064,y,34,f,'#8a8274',700,SS,'end')+(''.join(f'<path d="M70 {y+58+k*52}H1050" stroke="#b9ae98" stroke-width="3" stroke-dasharray="3 9"/>' for k in range(2)) if i<2 else f'<rect x="70" y="{y+28}" width="300" height="180" fill="none" stroke="#b9ae98" stroke-width="4"/>'+tx(220,y+132,34,'画在这里','#c4b9a2',700,SS))
    return s
def shoub(k,pen): # 从下面伸上来的手
    s='<defs><radialGradient id="a" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fbf1e2"/><stop offset="1" stop-color="#dcb98f"/></radialGradient><linearGradient id="s" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#f08a4a"/><stop offset="1" stop-color="#b8481c"/></linearGradient></defs>'
    if pen: s+='<g transform="rotate(-32 250 250)"><rect x="232" y="-190" width="30" height="430" rx="14" fill="#a8742c"/><rect x="238" y="-190" width="9" height="430" fill="#e2b878"/><path d="M230 236h34v30h-34Z" fill="#d9a13a"/><path d="M230 266Q220 320 247 372Q274 320 264 266Z" fill="#1d1a1c"/></g>'
    return s+'<path d="M150 380L352 380L640 1500H-130Z" fill="url(#s)"/><path d="M136 352H366L374 424H128Z" fill="#fff0d8"/><circle cx="250" cy="250" r="132" fill="url(#a)"/><path d="M150 200q40 -46 96 -30M140 252q46 -36 104 -18M150 306q40 -28 92 -14" stroke="#c9a07a" stroke-width="9" fill="none" stroke-linecap="round"/>'
@tk(1,0,2,0,'KJB',KJB,[(1,0,R_(-.75,3.35,-.35,-.2,2.35,2.6,1080),4)])
def _(c):
    r=RS(1)
    for j,z in enumerate(ZK[:6]):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='open',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,size=SIZE.get(w,1.),blink=0)
    dim(c,.80,3.2); q=_svg('shiti',1120,1060,shiti()); q=cv2.warpPerspective(q,cv2.getPerspectiveTransform(np.float32([[0,0],[1120,0],[1120,1060],[0,1060]]),np.float32([[455,40],[1465,40],[1570,1100],[350,1100]])),(1920,1080),flags=cv2.INTER_AREA)
    sh=np.zeros((1080,1920,4),np.uint8); sh[...,3]=(cv2.GaussianBlur(q[...,3],(0,0),16)*.55).astype(np.uint8); c.post(lambda V:ov(V,sh,14,22)); c.post(lambda V:ov(V,q,0,0))
    c.post(lambda V:ov(V,_svg('shl',500,820,shoub(0,False)),-10,700)); c.post(lambda V:ov(V,_svg('shr',500,820,'<g transform="translate(500 0) scale(-1 1)">'+shoub(1,True)+'</g>') if 0 else _svg('shr2',620,1000,'<g transform="translate(70 180)">'+shoub(1,True)+'</g>'),1350,470))
# ================= 2 这谁会啊 =================
@tk(2,0,3,0,'KSR',KSL,[(2,0,R_(.75,2.85,4.4,.95,2.85,8,1400),6)])
def _(c):
    c.M('xiang',3.0,8.9,y=1.5,snap=1,contact=0,eyes='closed',mouth='none',lean=.10,armR=-.55,eR=-.2,handR=zhou_,armL=.15,blink=0); dim(c,.86,5); speed(c,.55); tucao(c,'ni',T(2)-1,x=1000,y=470,r=335,kind='hou',tilt=-3,left=False,rig=dict(sR=-1.9,eR=-.1,sL=1.3,eL=1.2),say=lambda q:1.)
    q=_svg('shiti',1120,1060,shiti()); a=cv2.warpPerspective(q,cv2.getPerspectiveTransform(np.float32([[0,0],[1120,0],[1120,1060],[0,1060]]),np.float32([[70,560],[560,470],[660,1010],[150,1100]])),(1920,1080),flags=cv2.INTER_AREA); c.post(lambda V:ov(V,a,0,0))
# ================= 魂围着椅子 =================
def tizi_svg(a=17.,walk=0): # 人字梯，侧着一点看
    W_,D_='#c98a4c','#8a5226'; s='<defs><linearGradient id="t" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#f0bd7c"/><stop offset=".5" stop-color="#d0924e"/><stop offset="1" stop-color="#8f5a28"/></linearGradient></defs>'
    def leg(ang,front): # 一边的梯子：两根腿加横档
        g=f'<g transform="rotate({ang} 300 70)">'
        for i in range(5): y=210+i*150; g+=f'<path d="M{262-i*9} {y}H{338+i*9}" stroke="{D_ if not front else W_}" stroke-width="{24 if front else 18}" stroke-linecap="round"/>'+(f'<path d="M{262-i*9} {y-6}H{338+i*9}" stroke="#ffdca8" stroke-width="6" stroke-linecap="round"/>' if front else '')
        for d in (-1,1): g+=f'<path d="M{300+d*30} 60L{300+d*78} 960" stroke="{"#5f3a1a" if not front else "#7a4a20"}" stroke-width="36" stroke-linecap="round"/><path d="M{300+d*30} 60L{300+d*78} 960" stroke="{"url(#t)" if 0 else (W_ if front else "#a06a34")}" stroke-width="26" stroke-linecap="round"/>'
        return g+'</g>'
    s+='<g transform="translate(150 0)">'+leg(-a,False)+'<path d="M190 470Q300 500 420 470" stroke="#e8dcc0" stroke-width="8" fill="none"/>'+leg(a,True)+'<rect x="232" y="34" width="140" height="46" rx="14" fill="#8a5226"/><rect x="232" y="30" width="140" height="34" rx="12" fill="#e8b070"/><circle cx="302" cy="60" r="13" fill="#d8dcdf"/></g>'; return s
def tizi(c,x,z,h=2.2,y=V0,a=17.,rot=0.,op=1.): bl(c,_soft('tizi%d'%a,900,1000,tizi_svg(a)),x,y-.02*h,z,h*.9,h,rot,op)
def weizhe(c,n=(8,12,15),X=1.0,Y=2.0,Z=8.75,sk=lambda x,y:False,h=460): # 一层一层围着椅子，全往里探头
    L=[]
    for k,m in enumerate(n):
        R=1.25+.82*k
        for i in range(m): a=math.radians(-14+208*(i+.5*(k%2))/(m-.5)); x=X+R*math.cos(a)*1.10; y=Y+R*math.sin(a)*.92-.75; sk(x,y) or L.append((Z+.55*k+.10*(i%2),x,max(V0+.1,y),k*17+i))
    for z,x,y,i in sorted(L,reverse=True): H1(c,ALL[(i*7+i//17*2)%len(ALL)],('kan','tan','kan','wen')[i%4],x,y+.05*math.sin(c.T*2+i),z,.98,flip=x>X,op=.95,rot=(.20 if x<X else -.20)*min(1,abs(x-X)/2),h=h,warm=1.)
def niw(c,**o): c.M('ni',1.0,8.35,**dict(dict(y=1.70,snap=1,contact=0,nosh=1,eyes='open',mouth='smile',look=(-2,3),armL=.9,eL=-1.1,armR=-.95,eR=-1.0,handR=bi,lean=-.04,size=1.06,blink=0),**o))
def zj(c): bl(c,_soft('zjuan',300,200,'<path d="M40 20H270L240 180H8Z" fill="#fffaf0" stroke="#d8cdb4" stroke-width="4"/><path d="M60 60H230M52 90H210M46 120H222" stroke="#4a463e" stroke-width="7" opacity=".6"/>'),.72,2.255,7.30,.62,.30)
@tk(3,0,4,0,'KSR',KSL,[(3,0,R_(1.25,3.05,1.95,1.40,3.32,8,1270),7)])
def _(c):
    if os.environ.get('JK'): # 监控里那一刻：墨大夫的梯子已经架到你肩膀边上
        weizhe(c,sk=lambda x,y:1.5<x<3.4 and y<3.6); tizi(c,2.62,8.75,2.0,a=14.); hun(c,'mo',2.42,V0+1.02,8.6,1.02,'jk',True,.98,dict(sR=-1.75,eR=-.5,sL=.6,eL=-.6,lean=.34),h=620,rot=.16,eyes='happy',mouth='smile',warm=1.); niw(c); zj(c); return
    weizhe(c); niw(c); zj(c)
    tizi(c,5.05,8.2,2.25,rot=-.08,a=5.); H1(c,'mo','wen',4.45,2.0,8.0,.98,flip=True,op=.97,rot=.05,h=520,warm=1.) # 墨大夫挤不进去，跳着看
    c.F(lambda F,J:[F.rib([J(4.25+k*.32,1.62-.03*k+q,8.0)[0] for q in np.linspace(0,.30,8)],7,(255,250,235),.8,ta=.5,tb=.3) for k in range(3)])
    c.M('xiang',-2.55,6.4,y=1.5,snap=1,contact=0,eyes='half',mouth='none',look=(3,1),lean=.10,armR=-.55,eR=-.2,handR=zhou_,armL=.15,blink=0) if 0 else None
# ================= 4 咻地飞回去，全场一起写 =================
@tk(4,0,5,0,'KJB',KJB,[(4,0,R_(-.55,5.0,-3.55,.05,1.55,8.5,1030),9)])
def _(c):
    S=[]
    for j,z in enumerate(ZK[:9]):
        for i,x in enumerate(XS):
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed' if w!='hanli' else 'half',mouth='none' if w in('laotou','man') else 'flat',armR=-1.05 if w!='hanli' else -.3,eR=-.55 if w!='hanli' else 0,armL=.45,handR=bi if w!='hanli' else None,size=SIZE.get(w,1.),blink=0) if w!='hanli' else c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='half',mouth='flat',armR=-.3,armL=.3,size=SIZE.get(w,1.),blink=0); w!='hanli' and S.append((x,z+.55,w,i+j*6))
    P0=np.array([NX+.05,3.55,NZ+.6])
    def pt(x,z,k,u): q=np.array([x,1.45,z]); m=(P0+q)/2+np.array([.25*x,2.1+.16*z+.5*math.sin(k*2.1),0]); return (1-u)**2*P0+2*u*(1-u)*m+u*u*q
    def tr(F,J):
        for x,z,w,k in S:
            a=[J(*pt(x,z,k,u))[0] for u in np.linspace(.02,.97,40)]; F.rib(a,13 if z<12 else 6,(255,215,110),.13,ta=.55,tb=.04); F.rib(a,3.5 if z<12 else 1.6,(255,250,225),.42 if z<14 else .22,ta=.6,tb=.03); z<14 and F.glow(*J(x,1.35,z)[0],46,(255,225,150),.20)
    c.F(tr)
    for x,z,w,k in sorted(S,key=lambda s:-s[1]):
        u=.62+.22*((k*37)%10)/10
        if (k%2==0 or z<10) : p=pt(x,z,k,u); hun(c,w,p[0],p[1]-.55,p[2],.80,'fei%d'%(k%2),x<P0[0],.92,dict(sR=1.0,eR=.2,sL=-1.0,eL=-.2,lean=.35),h=380,rot=(.55 if x>P0[0] else -.55),eyes='closed' if k%2 else 'wide',mouth='o',warm=1.)
    c.M('ni',NX,NZ+.02,y=1.77,snap=1,contact=0,chair=True,noleg=1,rear=True,armR=-1.05,eR=-.55,handR=bi,armL=.45,eL=0,blink=0)
# ================= 5 这哪来的梯子 =================
@tk(5,0,6,0,'KSR',KSL,[(5,0,R_(1.75,3.10,2.0,2.05,2.98,8,1260),7)])
def _(c):
    def sao(F,J):
        r=RS(2)
        for i in range(30): a=r.uniform(.05,3.10); R0=r.uniform(1.4,2.2); L=r.uniform(2.6,5.); b=[J(1.0+(R0+L*u)*math.cos(a+.25*u),2.3+(R0+L*u)*math.sin(a+.25*u)*.75,9.2)[0] for u in np.linspace(0,1,24)]; F.rib(b,r.uniform(8,20),(255,232,150),.30,ta=.05,tb=.6); F.rib(b,4,(255,255,245),.7,ta=.05,tb=.6)
    c.F(sao)
    tizi(c,3.55,8.9,2.35); H1(c,'mo','wen',3.60,V0+1.86,8.75,1.0,flip=True,op=.97,h=620,warm=1.) if 0 else hun(c,'mo',3.58,V0+1.72,8.75,1.0,'bao',True,.97,dict(sR=-1.0,eR=-1.35,sL=1.0,eL=1.35,lean=.02),h=620,eyes='wide',mouth='teeth',warm=1.)
    niw(c,eyes='wide',mouth='o',look=(7,-1),lean=.10,armR=-.6,eR=-.9,handR=None,armL=1.15,eL=.5); zj(c)
# ================= 6 梯子自己走了 =================
@tk(6,0,7,0,'KSR',KSL,[(6,0,R_(2.0,2.65,1.9,2.55,2.55,9,1330),7)])
def _(c):
    X=3.2; tizi(c,X,8.5,2.25,a=26.,rot=-.13,y=V0+.10)
    def tt_(F,J): # 一步一步迈过来的印子
        for k in range(3): x1=X-.80-.62*k; F.rib([J(x1-.56*u,V0+.05+.34*math.sin(math.pi*u),8.2)[0] for u in np.linspace(0,1,16)],8,(255,255,255),.85-.2*k,ta=.15,tb=.15)
        for k in range(3): F.rib([J(X-1.0-.10*k-q,V0+1.0+.42*k,8.5)[0] for q in np.linspace(.8,0,10)],8,(255,255,255),.8,ta=.8,tb=.1)
    c.F(tt_); [chen(c,X-.95-.62*k,V0-.05,8.3,.62-.12*k,k) for k in range(3)]
    c.M('xiang',5.35,9.3,y=1.5,snap=1,contact=0,eyes='half',mouth='none',look=(-5,1),lean=.10,armR=-.55,eR=-.2,handR=zhou_,armL=.15,blink=0)
    tucao(c,'ni',T(6)-1,x=350,y=640,r=262,kind='jing',tilt=4,left=False,calm=True,say=lambda q:.7)
# ================= 7 中场休息：地底炸出来 =================
HZ=10.6
def kbz(sk=1):
    b=B(); r=RS(7); ground(b,17,3.6,42); [rail(b,s*12.4,5,40) for s in (-1,1)]; peaks(b,7); isle_(b,-30,14,80,7.,3); isle_(b,31,17,86,7.5,1,2); n=0
    for z in ZK:
        for x in XS:
            n+=1
            if abs(x)<5 and abs(z-HZ)<3.4: continue
            desk(b,x,z,n,False)
    decal(b,'keng','<rect width="800" height="600" fill="none"/><ellipse cx="400" cy="300" rx="392" ry="292" fill="#0a0812"/>',800,600,0,.022,HZ,6.9,4.5,57,1.,d=120,flat=True)
    for i in range(34): # 翻起来的地砖，绕着坑一圈
        a=i/34*6.283+r.uniform(-.06,.06); R=1+r.uniform(-.04,.10); x,z=3.55*R*math.cos(a),HZ+2.35*R*math.sin(a); w=r.uniform(.5,1.0); b.put(M(('zk',i%6),lambda i=i:boxm(1.,.13,.72,.02),41),(x,.16+r.uniform(0,.16),z),-a+math.pi/2+r.uniform(-.3,.3),w,(r.uniform(.35,.95),r.uniform(-.2,.2)),np.array(H('#a9a294'))*r.uniform(.8,1.1))
    for i in range(46 if sk else 0): # 飞在半空的石块
        a=r.uniform(0,6.283); R=r.uniform(2.6,6.4); y=r.uniform(1.0,6.4); x,z=R*math.cos(a)*1.1,HZ+.8+R*math.sin(a)*.6; s_=r.uniform(.14,.52)
        if abs(x)<2.4 and z<HZ+1.6: continue
        b.put(M(('zk',i%6),lambda:boxm(1.,.13,.72,.02),41),(x,y,z),r.uniform(0,6),s_,(r.uniform(-1.4,1.4),r.uniform(-1.4,1.4)),H('#b3ab9b'))
    box(b,-3.2,3.2,-.6,.62,HZ-1.05,HZ+1.5,41,'#6f6a78',.05); tai(b,0,1.92,HZ,False); box(b,-.62,.62,.62,1.42,HZ-.42,HZ+.42,41,'#8f8a92',.05); ding(b,-2.55,.62,HZ+.75,.98); ding(b,2.55,.62,HZ+.75,.98)
    pai(b,31.,'诚信飞升　沉着冷静',back=True); return b
YB=E((.30,.42,.80),(.46,.64,1.10),'#0c0e24','#1c1c40','#4a3048','#d8743a','#262440',fogd=.005,ctop=-3.0,cden=1.,expo=1.45,sk=.50,gk=.7,cl=1.,lamps=[(0,4.,HZ-3.6,2.6,2.9,4.2,.7),(0,.9,HZ,3.4,2.4,1.0,.6),(-3.2,3.4,HZ-1,2.9,1.1,.35,.4),(3.2,3.4,HZ-1,2.9,1.1,.35,.4),(-6.5,5.,14.,2.2,.7,3.6,.8),(6.5,5.,14.,.5,2.2,3.6,.8),(0,4.6,3.,1.6,1.7,2.2,.7)])
KBZ=dict(setsyr.PKN); reg('KBZ',kbz,'KBZL',YB,KBZ,((.60,.54,.50),(.42,.36,.28),(.40,.28,.26),(0,3.0,HZ-3,(.46,.40,.32),9.)),.40,(.35,.55,-.45))
@tk(7,0,8,0,'KBZ',KBZ,[(7,0,R_(.0,3.75,.55,.0,2.75,10,1220),11)])
def _(c):
    ye2(c); b_=0
    def guang(F,J): # 坑里往上冲的光
        r=RS(6)
        for i in range(26): x=r.uniform(1.3,3.4)*(1 if i%2 else -1); L=r.uniform(3,8); F.rib([J(x*(1+.10*u*L),.2+u*L,HZ+1.4)[0] for u in np.linspace(0,1,20)],r.uniform(10,34),((255,190,120),(200,140,255),(140,230,255))[i%3],.085,ta=.05,tb=.7)
        F.glow(*J(0,.6,HZ+1)[0],480,(255,170,110),.04)
        P=[J((4.7)*math.cos(a),.12,HZ+3.0*math.sin(a))[0] for a in np.linspace(0,2*math.pi,60)]; F.rib(P,8,(255,250,225),.35,ta=.01,tb=.01)
    c.F(guang)
    for i,(x,z,w) in enumerate(((-4.6,HZ-.6,3.2),(4.6,HZ-.6,3.2),(-3.0,HZ-2.2,2.8),(3.1,HZ-2.2,2.8),(0,HZ-2.8,2.6),(-6.2,HZ+1.,3.),(6.2,HZ+1.,3.))): chen(c,x,-.05,z,w*.8,i)
    r=RS(12); fl=[(-5.3,1.9,11.4,'man',.5),(-4.1,3.3,12.4,'heshang',-.4),(-6.3,3.6,13.,'zi',.7),(-3.2,4.7,13.4,'yatou',-.6),(4.2,3.2,12.4,'daozhang',.4),(5.6,2.0,11.2,'shusheng',-.5),(6.6,3.7,13.,'wan2',-.7),(3.1,4.8,13.4,'lv',.6),(-7.6,2.1,12.,'jie',.3),(7.9,2.3,12.,'diao',-.3),(-1.5,5.4,14.,'fen',.3),(1.6,5.5,14.,'chan',-.35)]
    for x,y,z,w,q in fl: c.M(w,x,z,y=y,rot=q,size=SIZE.get(w,1.),snap=1,contact=0,nosh=1,eyes='wide',mouth='none' if w in('laotou','man') else 'o',armR=-2.3,eR=-.2,armL=2.3,eL=.2,flip=x>0,blink=0)
    for i,(x,y,z) in enumerate(((-5.0,.5,15.5),(5.0,.5,15.5),(-7.3,.4,16.5),(7.3,.4,16.5),(-2.8,2.2,16.),(2.8,2.2,16.))): zhuan(c,ALL[(i*5+4)%len(ALL)],x,y,z,.3+i*1.1,1.,h=300)
    ribbon(c,.30,1.92+1.17,HZ+.80,2.7,1.,.4,.20,1); ribbon(c,.30,1.92+1.15,HZ+.81,2.3,3.,.7,.20,1); pandeng(c,0,1.92,HZ); c.M('dayan',0,HZ+.72,y=1.32,size=1.24,snap=1,contact=0,nosh=1,eyes='none',mouth='grin',look=(0,3),armR=-2.45,eR=-.25,armL=1.02,eL=-.1,stR=1.32,stL=1.32,tilt=.12,blink=0)
    zhuan(c,'zipi',-2.75,.55,8.0,.15,1.05,ghost=False,h=560,op=1.,rot=-.08); quan(c,-2.75,.10,8.0,.6,0.)
    c.M('ni',3.0,7.3,y=.75,rot=-.22,size=1.12,snap=1,contact=0,nosh=1,eyes='wide',mouth='yell',open=1.,armR=-1.9,eR=-.1,armL=1.75,eL=.1,flip=True,blink=0)
    dengzhu(c,.8); c.M('xiang',.15,7.05,eyes='half',mouth='none',look=(4,1),lean=.10,armR=-.55,eR=-.2,handR=zhou_,armL=.15,size=1.0,blink=0); jolt(c,T(7)+.02,0)
# ================= 8 监控里全是魂 =================
def jkt(): # 屏幕上的画：第 3 张截下来，发绿、扫描线、人脸框
    f='x4_jk.jpg'; q=cv2.imread(f) if os.path.exists(f) else np.full((1080,1920,3),90,np.uint8); W,H_=1620,610; q=q[230:230+int(1920*H_/W)] if 0 else cv2.resize(q[190:190+723],(W,H_),interpolation=cv2.INTER_AREA).astype(F32); g=q@np.array([.2,.6,.2],F32); q=q*.62+g[...,None]*np.array([.36,.44,.32],F32); q[::4]*=.80; q=np.dstack([q,np.full((H_,W),255,F32)]).clip(0,255)
    s='<rect x="0" y="0" width="1620" height="58" fill="#06140c" opacity=".72"/>'+tx(24,44,40,'01 号机位　监考台','#d8ffe0',700,SS,'start')+f'<rect x="1000" y="66" width="250" height="58" fill="#ff4a38"/>'+tx(1125,110,42,'疑似偷看','#fff',900,SS)+tx(1596,44,40,'● 异常','#ff5a48',900,SS,'end')
    for x,y,w in BOX: s+=f'<path d="M{x-w/2} {y-w/2+26}v-26h26M{x+w/2-26} {y-w/2}h26v26M{x+w/2} {y+w/2-26}v26h-26M{x-w/2+26} {y+w/2}h-26v-26" stroke="#ff4a38" stroke-width="6" fill="none"/>'
    o=_svg('jkbox',W,H_,s).astype(F32); a=o[...,3:]/255; q[...,:3]=q[...,:3]*(1-a)+o[...,:3]; cv2.imwrite('x4_pm.png',q[...,:3].astype(np.uint8))
BOX=[(885,165,215),(458,158,122),(545,352,130),(548,90,118),(1185,312,160)]
YC2='<rect width="760" height="600" fill="#2c0d10"/><rect width="760" height="92" fill="#c5281c"/>'+tx(380,66,56,'考场情况','#fff')+tx(60,200,54,'应到','#f4b8b0',700,a='start')+tx(700,200,64,'五十四','#fff',a='end')+tx(60,304,54,'坐着的','#f4b8b0',700,a='start')+tx(700,304,64,'五十四','#fff',a='end')+'<path d="M40 348H720" stroke="#9c3a34" stroke-width="4"/>'+tx(60,440,54,'飘着的','#f4b8b0',700,a='start')+tx(700,448,80,'五十三','#ffde4a',a='end')+tx(380,558,46,'您看着办','#ff8a70',700)
def kjy():
    jkt(); b=kjk(); T_=1.5+.76; yaw=.38; b.put(M('jkpm',lambda:film_xd.imgm('x4_pm.png',2.12,.80,560),51),(.42,T_+.58,1.925),0,tint=(.032,)*3); decal(b,'yichang',YC2,760,600,2.08-.012*math.sin(yaw),T_+.50,1.72-.012*math.cos(yaw),.83,.655,51,.036,yaw,480); return b
KJY=dict(setsyr.PKN); reg('KJY',kjy,'KJYL',KE2,KJY,real.DAYL,.66)
@tk(8,0,9,0,'KJY',KJY,[(8,0,R_(.62,3.10,-1.35,.90,2.76,2,1620),3.6)])
def _(c):
    for j,z in enumerate(ZK[:8]):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,size=SIZE.get(w,1.),blink=0)
    T_=2.26; 
    c.F(lambda F,J:F.glow(*J(.42,T_+.6,1.9)[0],520,(150,255,190),.10))
    put_(c,bodyfig('ni',980,dict(sR=-.2,sL=.35,eL=.2,tilt=.04),rear=True,lt=((.4,.6,.5),(.50,.52,.54),(.36,.42,.46),(.2,.24,.3))),940,130,1300)
# ================= 9 倒过头，变成线稿 =================
def xiangao(V): # 整张画面抽成铅笔稿
    g=cv2.cvtColor(V.out,cv2.COLOR_BGR2GRAY); g=cv2.bilateralFilter(g,9,40,9).astype(F32); a,b=cv2.GaussianBlur(g,(0,0),1.3),cv2.GaussianBlur(g,(0,0),3.2); e=np.clip((b-a-.9)/7.,0,1); m=np.hypot(cv2.Sobel(a,cv2.CV_32F,1,0),cv2.Sobel(a,cv2.CV_32F,0,1)); e=np.maximum(e,np.clip((m-26)/70.,0,1)*.85); r=RS(3); n=cv2.GaussianBlur(r.randn(1080,1920).astype(F32),(0,0),1.); e=e*np.clip(.86+n*.5,0,1); p=np.array([238,247,251],F32); V.out[:]=(p*(1-e[...,None])+np.array([92,84,82],F32)*e[...,None]).clip(0,255).astype(np.uint8)
@tk(9,0,9,1,'KJB',KJB,[(9,0,R_(-.2,4.6,-3.2,.05,1.75,9,1080),9)])
def _(c):
    for j,z in enumerate(ZK[:9]):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='wide',mouth='none' if w in('laotou','man') else 'o',armR=-1.6,armL=1.6,size=SIZE.get(w,1.),blink=0)
    c.post(xiangao)
    s='<g fill="none" stroke-linecap="round"><path d="M960 330L-40 1010M960 330L1960 1010M960 330L420 1090M960 330L1500 1090M0 330H1920" stroke="#5a9adf" stroke-width="2.5" opacity=".55"/><path d="M960 0V1080" stroke="#5a9adf" stroke-width="2" opacity=".35" stroke-dasharray="14 10"/><rect x="60" y="46" width="1800" height="988" stroke="#3a3a40" stroke-width="3"/><path d="M60 46l-26 -26M1860 46l26 -26M60 1034l-26 26M1860 1034l26 26" stroke="#3a3a40" stroke-width="3"/></g>'
    s+='<g transform="rotate(-4 1500 160)">'+tx(1560,150,46,'背景待画','#d8402e',900,SS)+'<path d="M1430 172Q1560 190 1690 166" stroke="#d8402e" stroke-width="5" fill="none"/></g>'
    c.post(lambda V:ov(V,_svg('gaozi',1920,1080,s),0,0))
    put_(c,xian('mo',720,dict(sR=-1.0,eR=-1.35,sL=1.0,eL=1.35),eyes='wide',mouth='teeth'),720,330,1090)
    put_(c,xian('yu',1020,dict(sR=-2.5,eR=-.2,sL=.4,eL=-.3),eyes='open',mouth='talk',open=.6),1020,900,1330); put_(c,xian('ni',1000,dict(sR=-.95,eR=-.55,sL=1.9,eL=.6),eyes='wide',mouth='yell',open=1.),1000,1480,1310)
    m='<g transform="translate(120 90)"><path d="M60 50q-70 -60 40 -80" stroke="#3a3a40" stroke-width="6" fill="none"/><rect x="0" y="40" width="130" height="180" rx="62" fill="#f7fbfa" stroke="#1d1a1c" stroke-width="7"/><path d="M4 116H126M65 42V116" stroke="#1d1a1c" stroke-width="6"/><path d="M8 100V104Q8 48 62 44V112H8Z" fill="#d8402e" opacity=".55"/></g>'+''.join(f'<path d="M{110-i*4} {150-i*22}L{70-i*14} {126-i*34}" stroke="#d8402e" stroke-width="8" stroke-linecap="round"/>' for i in range(0))
    c.post(lambda V:ov(V,_svg('shubiao',420,360,m),1560,760)); q='<g fill="#d8402e">'+''.join(f'<path d="M{60+i*62} 20L{10+i*62} 56L{60+i*62} 92Z"/>' for i in range(4))+'</g>'+tx(300,86,74,'点太快了','#d8402e',900,SS,'start'); c.post(lambda V:ov(V,_svg('daoo',760,130,q),90,70))
if __name__=='__main__':
    if sys.argv[1]=='one' and sys.argv[2].endswith('_08.jpg') and not os.path.exists('x4_jk.jpg'): print('缺监控截图 x4_jk.jpg')
    leng_run=__import__('leng').run; leng_run(sys.modules[__name__])
