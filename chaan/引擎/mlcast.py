# -*- coding: utf-8 -*-
"""马良那条的人物、道具和画面工具。长相照 调研.md「形象表」，都是我们自己的圆头小人画法"""
from setsyr import *
import lib6,kit,kit2,kit3,world,xzl,soft,real,people,json,mlsets,real3d as R3,pai
from kit2 import Dry
F32=np.float32
INFO=json.load(open('sp.json'));IDS=INFO['id'];SP=INFO['sp']
n_=lambda k:IDS.index(k)
def t_(k,f=0.):a,b=SP[n_(k)];return a+(b-a)*f # 第 k 段真正开口到闭嘴之间
# ================= 人 =================
def blackhair(col='#1c1a20',tie=None):
    def f(P,O,ink,G,E):P('M-42 -146Q-60 -116 -52 -84Q-48 -56 -58 -30Q-38 -36 -28 -60Q-20 -96 -18 -130Z',col,ink,2);P('M-44 -124Q-50 -100 -44 -72M-36 -120Q-40 -90 -38 -56',None,'#8d938f',1,.5);tie and P('M-52 -78h22',None,tie,3)
    return people._n(f,'hair'+col)
def mlface(P,O,ink,G,E): # 吊梢眉、眼尾一抹红、额上一点
    P('M-17 -9Q-6 -12 6 -6',None,'#1c1a20',3.6);P('M17 -6Q28 -13 39 -10',None,'#1c1a20',3.6);P('M-12 12l-6 -4M36 12l6 -4',None,'#b03a44',2.2,.85);P('M13 -24l3 5l-3 6l-3 -6Z','#b03a44',None)
def loose(P,O,ink,G,E):mlface(P,O,ink,G,E);P('M-22 -34Q-34 -8 -26 22M-14 -36Q-22 -14 -19 6M38 -30Q46 -4 40 24',None,'#1c1a20',3.4)
def torn(P,O,ink,G,E): # 炸剩半件袍子，露一边肩膀
    P('M4 -101Q20 -100 24 -84L25 -60Q12 -62 2 -74Z','#f1e6d4',None);P('M4 -101L-2 -74L8 -70L12 -62L25 -60',None,'#1a1820',2.2);P('M-24 -44l6 8l5 -9l6 10l6 -10l7 9l6 -9',None,'#1a1820',2.6)
def purse(P,O,ink,G,E):P('M-4 -62q-7 10 0 15q8 -2 8 -10q0 -5 -8 -5Z','#6a7a5c',ink,1.3)
def icepin(P,O,ink,G,E):P('M-34 -30l-10 -12l3 14Z M-26 -37l-6 -16l8 12Z M-16 -41l1 -17l7 15Z','#bfe8f6','#5a9ab8',1.4);P('M13 -23l3 4l-3 5l-3 -5Z','#6ab8dc',None)
def wings(P,O,ink,G,E): # 三对霜翅
    for i,(a,l) in enumerate(((-58,92),(-22,84),(16,66))):
        G(f'translate(-12 -84) rotate({a-6})');P(f'M0 0Q{-l*.35} -20 {-l} -8Q{-l*.8} 10 {-l*.3} 11Q-8 9 0 0Z','#d6f1fa','#8fc6dc',1.6,.82);P(f'M-6 0Q{-l*.5} -8 {-l*.9} -5M{-l*.3} -5L{-l*.42} 8M{-l*.55} -8L{-l*.66} 6',None,'#8fc6dc',1.1,.9);E()
        G(f'translate(6 -84) scale(-1 1) rotate({a-6})');P(f'M0 0Q{-l*.35} -20 {-l} -8Q{-l*.8} 10 {-l*.3} 11Q-8 9 0 0Z','#c2e4f2','#8fc6dc',1.4,.6);E()
def horns(P,O,ink,G,E):P('M12 -36Q8 -58 20 -74Q24 -56 24 -37Z','#d9c79a',ink,1.8);P('M13 -46h9M13 -54h8',None,'#9a8458',1.4);P('M-13 -8L4 -4M20 -4L37 -9',None,'#1f2a33',4.4);P('M7 27l3 7l3 -7M18 27l3 7l3 -7','#fffdf4',ink,1.)
def fatbeard(P,O,ink,G,E):P('M-16 -9L4 -6M18 -6L38 -10',None,'#7a2a18',5);P('M-15 14Q0 24 12 15Q28 24 43 12Q46 42 14 58Q-15 44 -15 14Z','#a33c20',ink,1.8);P('M6 26q8 5 16 0',None,'#f0c0a0',2.4)
def richm(P,O,ink,G,E):P('M-13 -10Q-4 -15 5 -10M18 -10Q27 -15 37 -9',None,'#3a3038',3.4);P('M12 15Q2 12 -10 21M18 15Q28 12 40 20',None,'#3a3038',3.6);P('M10 31Q15 34 20 31L15 47Z','#3a3038',None)
def hatm(P,O,ink,G,E):P('M-30 -26Q0 -40 34 -26L30 -40Q2 -52 -26 -40Z','#5a3a72',ink,2);O(2,-37,5,5,'#e8c25a',ink,1.4)
def dface(P,O,ink,G,E):P('M-14 -10L5 -5M18 -5L37 -11',None,'#17120f',4.4);P('M10 14Q0 14 -8 24M20 14Q30 14 38 23',None,'#17120f',3);P('M8 30Q15 34 22 30Q20 46 15 56Q9 46 8 30Z','#17120f',None)
def ginpin(P,O,ink,G,E):people.flowers(P,O,ink,G,E)
C.update(ml=dict(cloth='#26232d',light='#474152',belt='#8a1f28',hair='#1c1a20',tie='#8a1f28'),mlw=dict(cloth='#2c2933',light='#4a4454',belt='#4a3a3e',hair='#1c1a20',tie='#1c1a20'),
 hq=dict(cloth='#1f8478',light='#48ab95',belt='#2a4a4a',hair='#23262a',tie='#2f6a60'),hx=dict(cloth='#8c7a58',light='#ad9a74',belt='#5a4630',hair='#2b2a2c',tie='#6a5236'),
 bf=dict(cloth='#b9c9d8',light='#eef5fa',belt='#6fa8c8',hair='#33425c',tie='#8fd0ea'),ly=dict(cloth='#d5dcdc',light='#ffffff',belt='#7f9aa4',hair='#23262a',tie='#9fc6d2'),
 lw=dict(cloth='#d5d3c8',light='#f7f6ee',belt='#9ab0a6',hair='#dedbd0',tie='#9ab0a6'),zei=dict(cloth='#d29a28',light='#f2cf70',belt='#8a4a1c',hair='#1f2226',tie='#f2cf70'),dao=dict(cloth='#3a4a6a',light='#5f7396',belt='#d8c27a',hair='#1a1a1c',tie='#d8c27a'),
 g1=dict(cloth='#5a3a72',light='#7f5a9a',belt='#e0b04a',hair='#3a3038',tie='#e0b04a'),g2=dict(cloth='#8fc4a0',light='#c2e4c4',belt='#e6f2dc',hair='#2a2528',tie='#e88f86'),g3=dict(cloth='#3f5a74',light='#5f7f9a',belt='#c9a45a',hair='#2a3a48',tie='#c9a45a'),
 g4=dict(cloth='#a35a28',light='#c98044',belt='#3a2a22',hair='#7a2a18',tie='#3a2a22'),g5=dict(cloth='#6d7f5e',light='#93a47c',belt='#4a3a28',hair='#b9b4a6',tie='#4a3a28'))
TAN=('#a8733c',.26)
K.update(ml=dict(back=blackhair(),faceExtra=mlface),mlw=dict(back=blackhair(),faceExtra=loose,front=torn),hq=dict(tan=TAN,beltItems=purse),hx=dict(tan=TAN,size=.74),bf=dict(back=blackhair('#33425c','#8fd0ea'),faceExtra=icepin),ly=dict(back=wings,tan=('#a8733c',.12),size=.88),lw=dict(faceExtra=xzl.beardw),zei=dict(back=blackhair('#1f2226','#f2cf70')),
 dao=dict(tan=('#2a1f1c',.74),faceExtra=dface),g1=dict(faceExtra=lambda *a:(richm(*a),hatm(*a))),g2=dict(back=people.longhair,faceExtra=ginpin),g3=dict(tan=('#4f8fb8',.62),faceExtra=horns),g4=dict(faceExtra=fatbeard),g5=dict(faceExtra=xzl.beardw))
# ================= 道具 =================
REAL_=('#a6d6a0','#d6f0c8','#3f7f56','#6aa878');FAKE_=('#3f7a5a','#6fa886','#173c2c','#2c5c44')
def bottle_(g,c,x=0,y=0,k=1.,face=None,crack=0): # 细长颈的圆瓶，叶子花纹鼓起来。原点在瓶底正中，高 100
    A,L,D,M_=c;i=g.id();g.d.append(f'<radialGradient id="{i}" cx=".36" cy=".34" r=".8"><stop offset="0" stop-color="{L}"/><stop offset=".55" stop-color="{A}"/><stop offset="1" stop-color="{M_}"/></radialGradient>')
    a=g.add;a(f'<g transform="translate({x} {y}) scale({k})">');a(f'<path d="M-6 -88V-62C-8 -55 -32 -50 -32 -26C-32 -8 -18 0 0 0C18 0 32 -8 32 -26C32 -50 8 -55 6 -62V-88Z" fill="url(#{i})"/><path d="M-9 -90h18v7h-18Z" fill="{M_}"/><path d="M-6 -100Q0 -104 6 -100L7.5 -90H-7.5Z" fill="{D}"/><ellipse cx="0" cy="-2" rx="16" ry="3" fill="{D}" opacity=".45"/>')
    for tx,ty,r,s in ((-13,-26,-28,1.),(12,-24,24,1.),(0,-40,0,.72),(-1,-12,180,.6)):a(f'<g transform="translate({tx} {ty}) rotate({r}) scale({s})"><path d="M0 -13C9 -6 8 7 0 14C-8 7 -9 -6 0 -13Z" fill="{D}" opacity=".82"/><path d="M0 -10V12M0 -3L5 -6M0 -3L-5 -6M0 4L5 1M0 4L-5 1" stroke="{L}" stroke-width="1.3" fill="none" opacity=".8"/></g>')
    a('<path d="M-22 -34C-20 -43 -12 -48 -7 -50" stroke="#ffffff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".75"/><path d="M-3 -84V-66" stroke="#ffffff" stroke-width="2" opacity=".5"/>')
    if crack:a('<path d="M6 -52L12 -42L4 -36L14 -26L8 -18L16 -8" stroke="#16241c" stroke-width="2.6" fill="none"/>')
    if face:a('<g opacity=".95"><path d="M-14 -20C-16 -40 16 -40 14 -20C12 -12 8 -14 6 -8C3 -12 -2 -12 -5 -8C-7 -13 -12 -12 -14 -20Z" fill="#f4fff2"/><ellipse cx="-5" cy="-26" rx="2.2" ry="4" fill="#23332a"/><ellipse cx="5" cy="-26" rx="2.2" ry="4" fill="#23332a"/><path d="M-3 -18q3 3 6 0" stroke="#23332a" stroke-width="1.8" fill="none"/></g>')
    a('</g>')
def hb(c,nm,rt=78): # 手里拿着瓶子
    import types
    def f(P,O,ink,G,E):
        A,L,D,M_=c;G(f'translate(0 {40 if rt<100 else 44}) rotate({rt}) scale(.62)');P('M-6 88V62C-8 55 -32 50 -32 26C-32 8 -18 0 0 0C18 0 32 8 32 26C32 50 8 55 6 62V88Z' if 0 else 'M-6 -88V-62C-8 -55 -32 -50 -32 -26C-32 -8 -18 0 0 0C18 0 32 -8 32 -26C32 -50 8 -55 6 -62V-88Z',A,D,4);P('M-9 -92h18v9h-18Z',D);P('M0 -52C15 -40 15 -18 0 -6C-15 -18 -15 -40 0 -52Z',D);P('M0 -48V-8M0 -34L8 -39M0 -34L-8 -39M0 -22L8 -27M0 -22L-8 -27',None,L,2.2,.8);P('M-30 -22Q-22 -30 -19 -20Q-22 -12 -28 -14ZM30 -22Q22 -30 19 -20Q22 -12 28 -14Z',D);P('M-22 -34C-20 -43 -12 -48 -7 -50',None,'#ffffff',4,.8);E()
    return people._n(f,'hb'+nm+str(rt))
HBR=hb(REAL_,'r');HBZ=hb(REAL_,'r',150);HBF=hb(FAKE_,'f')
def hold_pai(P,O,ink,G,E):P('M-9 36L10 34L12 46L4 52L8 62L-2 74L-11 70L-7 56Z','#cfe0c6',ink,1.6);O(1,50,4,5,'#8e2a26')
def hold_deng(P,O,ink,G,E):P('M1 34V48',None,'#5a4030',2.4);P('M-11 48h24l3 22h-30Z','#ffdf90','#a8702a',2.2);O(1,60,6,7,'#fff6d0')
def hold_xi(P,O,ink,G,E):P('M-12 40h26v20h-26Z','#b3202a',ink,1.8);P('M-6 40q7 -14 14 0','#7a1218',ink,1.6)
_t={}
def tex(k,w,h,d,sc=2.):
    if k not in _t:_t[k]=world.reg('ml'+str(k),world.svgimg(w,h,d,sc))
    return _t[k]
def IM(c,k,w,h,d,x,y,z,W,a=1.,sc=2.,rot=0.,key=-.15,flip=False,L=(1,0),fog=36): # 世界里摆一张画：x,y 是正中
    if isinstance(c,Dry) or a<=.01:return
    H_=W*h/w;c.w.bill(tex(k,w,h,d,sc),x,z,W,H_,c.cam,y=y-H_/2,fl=fog,L=L,op=min(.985,a),key=key,rot=rot,piv=(0,H_/2),flip=flip,out=c.out)
def BT_(c,kind,x,y,z,h,a=1.,rot=0.,glow=0.,face=0,crack=0): # 大瓶子，h 米高
    col=dict(r=REAL_,f=FAKE_)[kind];IM(c,('bt',kind,face,crack),90,116,lambda g:bottle_(g,col,45,110,1.,face,crack),x,y,z,h*90/116,a,6. if h>.7 else 4.,rot)
    if glow>0:c.F(lambda F,J:F.glow(*J(x,y,z)[0],J(x,y,z)[1]*h*.9,(150,240,150) if kind=='r' else (90,190,90),min(glow,1.)*.42*a))
def seal(g): # 方印：上头蹲一只兽，底下一道印边，正面刻一个古字
    g.add('<g transform="translate(110 126)"><path d="M-78 6L-60 -18H60L78 6Z" fill="#c8303c"/><path d="M-78 6H78V80H-78Z" fill="#94101b"/><path d="M-78 6H78V14H-78Z" fill="#e0505a"/><path d="M-78 64H78V80H-78Z" fill="#5e0810"/><path d="M-46 -18C-50 -44 -34 -58 -14 -58C-10 -76 4 -92 24 -92C34 -92 38 -86 46 -84C54 -82 56 -74 50 -68L34 -62C40 -52 44 -36 42 -18H26L22 -34H-14L-18 -18Z" fill="#a81824"/><path d="M-46 -24C-62 -28 -66 -46 -56 -56C-52 -46 -48 -44 -40 -44Z" fill="#a81824"/><path d="M10 -86L4 -100L20 -92ZM28 -92L30 -104L38 -90Z" fill="#c8303c"/><circle cx="32" cy="-78" r="3.4" fill="#ffd98a"/><path d="M-30 -50Q-10 -56 6 -50M-26 -40Q-8 -46 8 -40" stroke="#e0606a" stroke-width="4" fill="none"/>'+f'<text x="0" y="58" {SF} font-size="44" text-anchor="middle" fill="#ffc4b8">灵</text>'+'<path d="M-60 24v30M-50 24v30M60 24v30M50 24v30" stroke="#d04650" stroke-width="4"/></g>')
def SEALB(c,x,y,z,W,a=1.,rot=0.):
    IM(c,'seal',220,216,seal,x,y,z,W,a,3.,rot);c.F(lambda F,J:F.glow(*J(x,y,z)[0],J(x,y,z)[1]*W*1.0,(40,30,230),.42*a))
def beetle(g):g.add('<g transform="translate(60 50)"><path d="M-30 18l-14 12M-12 24l-6 16M12 24l6 16M30 16l14 12" stroke="#7a5212" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-40 14C-42 -22 -10 -34 8 -32C34 -30 44 -6 40 14C20 26 -24 26 -40 14Z" fill="#f0bb38"/><path d="M-4 -32C-2 -10 -2 6 -4 23" stroke="#9a6a14" stroke-width="3.4" fill="none"/><path d="M-32 -4C-26 -20 -14 -26 -8 -27" stroke="#fff3c0" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M36 -8C50 -12 56 0 50 10C46 16 40 14 38 12Z" fill="#b98420"/><circle cx="48" cy="-1" r="3.4" fill="#2a1c0a"/><path d="M50 -8q6 -10 14 -10M46 -10q0 -12 6 -16" stroke="#7a5212" stroke-width="3" fill="none"/></g>')
def BUG(c,x,y,z,W=.4,a=1.,flip=False,rot=0.):IM(c,'bug',124,100,beetle,x,y,z,W,a,3.,rot,flip=flip);c.F(lambda F,J:F.glow(*J(x,y,z)[0],J(x,y,z)[1]*W*.9,(90,200,255),.55*a))
def boat(g):g.add('<g><path d="M20 96C80 128 420 132 520 60C500 120 440 168 300 170C150 172 60 150 20 96Z" fill="#8a5a34"/><path d="M20 96C80 128 420 132 520 60L512 78C420 144 90 142 28 108Z" fill="#c98f56"/><path d="M70 146C180 168 380 166 470 118" stroke="#5a3820" stroke-width="5" fill="none"/><path d="M505 70C530 40 540 30 560 22C548 48 540 66 520 84Z" fill="#e0b04a"/><path d="M190 118V14" stroke="#5a3820" stroke-width="9"/><path d="M196 18C290 26 330 70 322 112L196 108Z" fill="#dff0f2"/><path d="M196 48C250 52 300 66 318 84M196 80C250 82 300 90 322 104" stroke="#8fb8c4" stroke-width="4" fill="none"/></g>')
def quote(c,k,L_,src,x,y,a,vert=0): # 原话条子：立在画面边上，让人看清
    if a<=.01:return
    def d(g):
        w,h=dims
        g.add(f'<rect x="10" y="12" width="{w-20}" height="{h-20}" rx="5" fill="#000" opacity=".28"/><rect x="4" y="4" width="{w-20}" height="{h-20}" rx="5" fill="#f3e8c8"/><rect x="13" y="13" width="{w-38}" height="{h-38}" rx="3" fill="none" stroke="#b5624a" stroke-width="2.4"/>')
        for i,s in enumerate(L_):g.add(f'<text x="{(w-12)/2}" y="{92+i*66}" {SF} font-size="50" text-anchor="middle" fill="#2a2024">{s}</text>')
        g.add(f'<text x="{w-46}" y="{h-42}" {SF} font-size="27" text-anchor="end" fill="#a8432f">{src}</text>')
    dims=(max(len(s) for s in L_)*51+120,len(L_)*66+128)
    c.post(lambda V:ov(V,pic(('qt',k),*dims,d,1.),x,y+26*(1-a),a))
def tag(c,name,sub,x,y,z,a,col='#e0b04a'): # 名字条：跟着人走，头几次出场打一下
    if a<=.01 or isinstance(c,Dry):return
    p,_=kit2.proj2(c.cam,x,y,z);w=max(len(name)*46,len(sub)*27)+64
    def d(g):g.add(f'<rect x="3" y="3" width="{w-6}" height="{112 if sub else 74}" rx="9" fill="#1c1f24" opacity=".84"/><rect x="3" y="3" width="9" height="{112 if sub else 74}" rx="4" fill="{col}"/><text x="{w/2+4}" y="55" {SF} font-size="44" text-anchor="middle" fill="#fff8e6">{name}</text>'+(f'<text x="{w/2+4}" y="96" font-family="Noto Sans CJK SC" font-weight="700" font-size="26" text-anchor="middle" fill="{col}">{sub}</text>' if sub else ''))
    c.post(lambda V:ov(V,pic(('tag',name,sub),w,120,d,1.),min(1920-w-20,max(20,p[0]-w/2)),max(24,p[1]-120)+16*(1-a),a))
def bookimg(ch,nm,sub='',seed=1):
    def d(g):
        g.add('<path d="M30 60C160 30 280 36 330 62C380 36 500 30 630 60V440C500 412 380 418 330 446C280 418 160 412 30 440Z" fill="#6a3a26"/><path d="M44 50C170 24 284 30 330 56V430C284 404 170 400 44 426Z" fill="#f4e9cc"/><path d="M616 50C490 24 376 30 330 56V430C376 404 490 400 616 426Z" fill="#efe2c0"/><path d="M330 56V430" stroke="#b59a6c" stroke-width="5"/><path d="M306 44C318 48 326 52 330 56V430C322 422 312 418 300 414Z" fill="#c9b084" opacity=".55"/>')
        r=np.random.RandomState(seed)
        for i in range(8):x=80+i*27;g.add(f'<path d="M{x} 84V{r.randint(300,384)}" stroke="#8a7a62" stroke-width="7" stroke-dasharray="15 7" opacity=".5"/>')
        g.add(f'<text x="474" y="150" {SF} font-size="{46 if len(ch)<8 else 40}" text-anchor="middle" fill="#a8432f">{ch}</text><text x="474" y="{238 if sub else 250}" {SF} font-size="{min(78,250/max(1,len(nm)))}" text-anchor="middle" fill="#2a2024">{nm}</text>'+(f'<text x="474" y="292" {SF} font-size="34" text-anchor="middle" fill="#6a5a4a">{sub}</text>' if sub else '')+''.join(f'<path d="M372 {322+i*22}H{r.randint(520,590)}" stroke="#8a7a62" stroke-width="6" opacity=".45"/>' for i in range(4)))
    return d
def leaf_(g):g.add('<path d="M4 8C90 -2 190 2 296 26V420C190 398 90 396 4 402Z" fill="#f8efd6"/><path d="M4 8C90 -2 190 2 296 26V420C190 398 90 396 4 402Z" fill="none" stroke="#c9b084" stroke-width="3"/>'+''.join(f'<path d="M{40+i*30} 50V{330-(i%3)*40}" stroke="#8a7a62" stroke-width="7" stroke-dasharray="15 7" opacity=".45"/>' for i in range(8)))
def BOOK(c,x,y,z,W,k,ch,nm,sub='',flip=0,rate=0.,a=1.): # 摊开的大书；rate>0 往回翻，每秒几页
    IM(c,('bk',k),660,470,bookimg(ch,nm,sub,len(ch)+len(nm)),x,y,z,W,a,2.2,key=-.05)
    if rate and not isinstance(c,Dry):
        for j in range(3):
            u=(c.T*rate+j/3)%1;q=-math.cos(math.pi*(1-u) if flip else math.pi*u);w_=abs(q)*W*.455;H_=W*.60;lift=.10*math.sin(math.pi*u)*W*.35
            if w_>.01:c.w.bill(tex('leaf',300,424,leaf_,1.6),x+math.copysign(w_/2,-q)*(1),z-.02-.02*j,w_,H_,c.cam,y=y-H_*.5+lift,fl=36,L=(1-.18*math.sin(math.pi*u),0),op=.98,key=-.07-.01*j,flip=q>0,out=c.out)
# ================= 小鸡排 =================
_P={}
def JI(c,k,keys,T0,T1,x,z,walk=(),hop=(),flip=False,y=0.,size=1.,page=None,crumbs=(),talk=True,L=None,rn=.62):
    """walk=[(起秒,止秒,走多少米)]，正数往脸朝的方向；hop=[(秒,多久,多高)]；keys 用片子里的秒"""
    if isinstance(c,Dry):return
    if k not in _P:
        def pos(t):
            t+=T0;X=sum(m*min(1,max(0,(t-a)/(b-a))) for a,b,m in walk);u=0.
            for a,d,h in hop:
                q=(t-a)/d
                if 0<q<1:u=h*4*q*(1-q)
            return X,u
        def gait(t):X=pos(t)[0];t+=T0;return X/rn*.6,max([min(ease((t-a+.12)/.18),1-ease((t-b+.06)/.18)) for a,b,m in walk] or [0])
        _P[k]=pai.Pai([(max(0,a-T0),v) for a,v in keys],T1-T0+.2,pos,gait if walk else None,[q-T0 for q in crumbs],page or ('第2271章','马良'))
    s=dict(_P[k].at(c.T-T0));fb=-1 if flip else 1;X=x+fb*s['X'];o,w=kit3.op_(c.T)
    if talk and o>.10 and s['es']<1.25:s['mo']=max(s['mo'],.12+.62*o)
    if abs((c.T+x)%3.7-1.8)<.06 and s['eo']>.5:s['eo']=0.
    lt,_=real.light(c,X,y,z,fb);D=max(.8,math.hypot(X-c.cam[0],z-c.cam[2]));px=c.cam[5]*2.2*size/D/300;sc=1.2 if px<.8 else 1.8 if px<1.5 else 2.6
    q=pai.draw(dict(s,up=0.,mir=flip),sc)[...,[2,1,0,3]];q=soft.relight(np.ascontiguousarray(q),(-900*sc,-900*sc,20*sc),sc,*lt);q=np.ascontiguousarray((np.clip(q,0,1)*255+.5).astype(np.uint8))
    tx=world.live(('ji',k,c.T),lambda:q);kk=1.75/300*size;Y=y+s['up'];fy=(pai.CH-pai.FY)*kk
    if s['up']<.05:real.blob(c,X,y,z,size*1.05)
    c.w.bill(tx,X,z,pai.CW*kk,pai.CH*kk,c.cam,y=Y-fy,ground=y-fy*0,fl=1,L=(1,0),flip=flip,piv=(0,fy),out=c.out);c.out[-1][-3]=c.out[-2][-3]=36
blink=lambda *ts:[(t+d,dict(eo=e)) for t in ts for d,e in ((0,0.),(.09,1.))]
# ================= 光、效果 =================
PURP=(235,120,200);GOLD2=(60,190,255);RED2=(40,30,230);GRN2=(110,235,130);ICEB=(255,225,160)
def chains(F,J,x,y,z,t,a,r=.85,n=4,sq=1.): # 紫金符文一圈圈勒着
    if a<=.01:return
    for i in range(n):
        h=y+.25+.42*i;ph=t*(1.1+.25*i)*(1 if i%2 else -1)+i;R=r*(1.25-.25*sq)*(1+.12*math.sin(t*9+i)*(1-sq))
        for half in (0,1):
            P=[J(x+R*math.cos(v),h+.16*math.sin(v+i)*1.,z-R*.35*math.sin(v))[0] for v in np.linspace(math.pi*half,math.pi*(half+1),22)];k=J(x,h,z)[1];A=a*(1. if half==0 else .45);F.rib(P,k*.06,(190,60,130),.65*A,False,ta=.1,tb=.1);F.rib(P,k*.035,(150,220,255),.95*A,False,ta=.1,tb=.1)
        for j in range(8):
            v=ph+j*math.pi/4
            if math.sin(v)<0:continue
            p,k=J(x+R*math.cos(v),h+.16*math.sin(v+i),z-R*.35*math.sin(v));F.glow(*p,k*.11,PURP,.7*a);F.rib([p+k*.05*np.array([-1,-1]),p+k*.05*np.array([.2,0]),p+k*.05*np.array([-.4,1])],k*.022,(225,250,255),a,False,ta=.1,tb=.1);F.rib([p+k*.05*np.array([-.2,-1.2]),p+k*.05*np.array([.6,-.2]),p+k*.05*np.array([.4,1.2])],k*.018,(225,250,255),a,False,ta=.1,tb=.1)
def skychain(F,J,x,y,z,t,a): # 从云里直下来的锁链，挂在两边的符环上，不挡脸
    for i in range(6):
        s=-1 if i<3 else 1;e=x+s*(.62+.05*(i%3));X=x+s*(1.3+1.1*(i%3));h=.25+.38*(i%3)
        P=[J(X+(e-X)*u**1.6+.05*math.sin(u*20+t*6+i),y+h+9*(1-u)**1.2,z+1.2*(1-u))[0] for u in np.linspace(0,1,26)];k=J(x,y,z)[1];F.rib(P,k*.07,(190,60,130),.6*a,False,ta=.05,tb=.05);F.rib(P,k*.028,(160,225,255),.8*a,False,ta=.05,tb=.05)
def redfall(F,J,t,a,n=8,x0=-14,x1=14,z=26,h=15): # 天上落下来的红光带（不画成血）
    for i in range(n):
        X=x0+(x1-x0)*(i+.5)/n+.6*math.sin(i*2.1);P=[J(X+.12*math.sin(u*4+t*1.1+i),h*1.8*(1-u),z+2*(i%3))[0] for u in np.linspace(0,1,22)];k=J(X,3,z)[1];F.rib(P,k*(1.0+.3*math.sin(t*2+i)),(34,24,190),.30*a,ta=.05,tb=.35);F.rib(P,k*.35,(70,60,255),.32*a,ta=.05,tb=.35)
def dash(c,p0,p1,a,u=1.,scat=0.,col=(70,80,235),n=13): # 虚线箭头：推断用的
    if a<=.01:return
    def g(F,J):
        A=np.array(p0,float);B_=np.array(p1,float);k=J(*((A+B_)/2))[1]
        for i in range(n):
            q=(i+.5)/n
            if q>u:break
            r=np.random.RandomState(i);d=np.array([r.uniform(-1,1),r.uniform(.2,1.4),0])*scat*1.4;m=A+(B_-A)*q+[0,.55*math.sin(math.pi*q),0]+d;s_=(B_-A)/n*.31;e=a*(1-scat)**.7;P=[J(*(m+s_*w))[0] for w in (-1,-.3,.3,1)];F.rib(P,k*.075,(255,255,255),.8*e,False,ta=.05,tb=.05);F.rib(P,k*.052,col,e,False,ta=.05,tb=.05)
        if u>.97 and scat<.02:
            e=J(*B_)[0];d=J(*B_)[0]-J(*(A+(B_-A)*.93+[0,.55*math.sin(math.pi*.93),0]))[0];d=d/np.linalg.norm(d);nn=np.array([-d[1],d[0]]);F.poly([e+d*k*.10,e-d*k*.16+nn*k*.13,e-d*k*.16-nn*k*.13],col,a,False)
    c.F(g)
def dust(F,J,x,z,u,s=1.,seed=3):[real.puff(F,J,x,z-.2,u,d,12,1.7*s,seed+i) for i,d in enumerate((-1,1))]
def white(c,a):c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-min(1,a),np.full_like(V.out,(250,252,255)),min(1,a),0))) if a>.01 else None
def dim(c,a,col=(16,14,18)):c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,col),a,0))) if a>.01 else None
def shake(c,t0,amp,k=6.,d=.8):
    s=c.T-t0
    if 0<=s<d:c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,np.array([[1,0,amp*math.exp(-s*k)*math.sin(int(s*25)*2.4+1)],[0,1,amp*.8*math.exp(-s*k)*math.sin(int(s*25)*3.1+1)]],np.float32),(1920,1080),borderMode=cv2.BORDER_REFLECT)))
