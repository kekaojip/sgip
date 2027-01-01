# -*- coding: utf-8 -*-
"""《不同实力的韩立赴三年之约》：人物、道具、场景。衣服和长相都是我们自己设计的"""
from fanren import *
from sets import wallz,t_lattice,t_dark
import people,sets2,sets3,sets6,lib6,wind3
from qixuan import yanb
_n=people._n
SFT='font-family="Noto Serif CJK SC" font-weight="900"'
# ================= 韩立六档：半睁眼不变，越强衣服越讲究，储物袋一档多一个 =================
def trim(c,hem=True):
    def f(P,O,ink,G,E):
        P('M-20 -97L-1 -66L18 -97',None,c,3.6)
        if hem: P('M-27 -46Q0 -38 27 -46',None,c,3)
    return f
def cape(c,l):
    def f(P,O,ink,G,E): P('M-22 -102Q-52 -72 -50 -20Q-30 -10 0 -16Q30 -10 50 -22Q48 -74 22 -102Z',c,ink,2.6); P('M-34 -76Q-42 -50 -41 -20M34 -76Q42 -50 42 -22',None,l,2)
    return f
def both(*fs):
    def f(*a): [q(*a) for q in fs if q]
    return f
HC=[('#a39b88','#c4bca8','#4b3f36','#4b3f36'),('#c9a640','#e6cb70','#6b5328','#6b5328'),('#5b7f9c','#8fb4cb','#34495c','#34495c'),('#3d7d75','#79b5a8','#26504c','#d8b56c'),('#35507c','#6f90bf','#22324e','#d8b56c'),('#54406e','#8f79ae','#2f2442','#e6c26a')]
FR=[people.patch,None,trim('#dfeaf0',False),trim('#e6d9a8'),trim('#e6c26a'),both(trim('#f0cf7a'),lambda P,O,ink,G,E:O(-1,-64,5,5,'#8fe0c0',ink,1.4))]
BK=[None,None,None,cape('#2f645e','#5f9a90'),cape('#263d63','#5675a6'),cape('#3b2c50','#7d669c')]
for i,(a,b,t,g) in enumerate(HC):
    k=dict(beltItems=people.pouches(i+1)); FR[i] and k.update(front=FR[i]); BK[i] and k.update(back=BK[i]); cs(f'hz{i+1}',a,b,t,'#30383e',g,**k)
# ================= 斗破这边的人 =================
def xyface(P,O,ink,G,E): # 乱翘的短发，贴着头皮长；鼻梁上一块膏药
    P('M-43 2L-55 -12L-42 -16L-54 -34L-36 -33L-38 -54L-20 -44L-12 -63L2 -47L18 -60L22 -42L40 -47L36 -29L48 -22L39 -12L32 -24L26 -8L17 -24L9 -7L-1 -25L-10 -9L-19 -23L-27 -6L-32 -12L-36 8Z','#4a3026',ink,2.2); P('M-34 -28Q-20 -40 -4 -38M6 -39Q20 -38 30 -32',None,'#8a6450',1.7)
    P('M6 9l12 4M7 14l10 -5','none','#e7c9a0',4.4); P('M-9 -6L4 -3M20 -3L34 -7',None,ink,3.6)
def xybun(P,O,ink,G,E): P('M-30 -150L-58 -158L-46 -140L-60 -128L-38 -124Z','#4a3026',ink,2)
def xyfront(P,O,ink,G,E): people.patch(P,O,ink,G,E); P('M12 -88h10v9h-10Z','#d2a06a',ink,1.2); P('M-30 -43l5 7l5 -6l6 7l6 -6',None,ink,1.6)
cs('xy','#9a4a36','#c9785a','#3e332e','#4a3026','#d9913c',back=xybun,faceExtra=xyface,front=xyfront)
def jie_(P,O,ink,G,E): O(1,44,8,4.4,None,'#1f1c20',4.4); O(1,49,4.6,4.2,'#5d4a86',ink,1.6); O(-.4,47.6,1.4,1.2,'#d8c8ff') # 旧戒指
def nlback(P,O,ink,G,E): P('M-16 -180Q-60 -190 -68 -146Q-72 -104 -54 -72Q-50 -100 -48 -128Q-42 -152 -18 -166Z','#4b3547',ink,2.2); P('M-26 -178Q-54 -172 -58 -138',None,'#a58aa0',1.6); P('M-29 -184h17v9h-17Z','#e6c26a',ink,1.4)
def nlface(P,O,ink,G,E): P('M-9 -4l-5 -4M-10 2l-6 -1M33 -4l5 -4M34 2l6 -1',None,ink,1.9); O(12,-26,3.4,4.6,'#b58ad8',ink,1.1)
def yunjian(c='#7fa3c4'): # 胸口的云纹小剑（原著：袖口云彩形状的银剑）
    def f(P,O,ink,G,E): P('M-20 -97L-1 -66L18 -97',None,c,4); P('M4 -56q-7 -2 -4 -8q4 -6 9 -1q7 -2 7 4q2 5 -4 6Z','#f4f8fa',ink,1.1); P('M7 -68L8 -48',None,c,2)
    return f
cs('nl','#b9b6dc','#eceafa','#6d62a4','#4b3547','#e6c26a',back=nlback,faceExtra=nlface,front=yunjian('#8d78c0'))
def ysface(P,O,ink,G,E): # 云山：脸像温玉没有皱纹，一头雪白长发；两鬓垂下来，眉心一道银纹
    P('M-41 -6Q-52 22 -46 58Q-44 78 -50 96Q-32 88 -30 60Q-30 26 -31 2Z','#f3f4f2',ink,2); P('M-42 14Q-43 44 -40 74',None,'#b9c0c8',1.5); P('M38 -14Q50 14 46 46Q44 66 49 80Q37 74 35 50Q40 20 35 -2Z','#f3f4f2',ink,2); P('M42 12Q43 36 41 58',None,'#b9c0c8',1.5)
    P('M-12 -9L5 -5M19 -5L36 -11',None,'#8f99a6',4.4); P('M12 -24L15 -17L12 -9L9 -17Z','#8fb4d8',ink,1)
def ysback(P,O,ink,G,E): P('M-38 -148Q-66 -112 -56 -66Q-52 -40 -60 -14Q-24 -4 4 -10Q36 -4 52 -18Q44 -60 44 -118Z','#f3f4f2',ink,2.4); P('M-46 -106Q-48 -64 -46 -20M-26 -104L-28 -14M26 -100L30 -14',None,'#b9c0c8',1.5)
def guan(P,O,ink,G,E): P('M-34 -50L12 -58',None,ink,4.4); P('M-34 -50L12 -58',None,'#a9c4dc',2.4); P('M-24 -43Q-26 -57 -12 -62Q0 -58 1 -46Q-12 -51 -24 -43Z','#dfe8f0',ink,1.9); O(-11,-53,2.8,3.4,'#6f9cc4',ink,1)
def ysfront(P,O,ink,G,E): P('M-20 -97L-1 -66L18 -97',None,'#a9c0d4',3.6); P('M-27 -46Q0 -38 27 -46',None,'#a9c0d4',2.6); yunjian('#a9c0d4')(P,O,ink,G,E)
cs('ys','#dfe3e4','#f6f6f0','#8fa6bc','#f3f4f2','#a9c4dc',back=ysback,faceExtra=both(ysface,guan),front=ysfront)
def hu(c,l): return lambda P,O,ink,G,E:(P(f'M2 25Q14 33 27 24Q29 {36+l} 14 {46+l}Q1 {36+l} 2 25Z',c,ink,1.7),P('M11 14Q3 13 -3 20M18 14Q26 13 32 20',None,c,3.4))
for i,(a,b,h,l) in enumerate((('#cfd6d8','#eef0ea','#8d8f92',10),('#c4ced4','#e6ecec','#3a3634',2),('#d6d4cc','#f2efe4','#cfccc0',16))): cs(f'zl{i}',a,b,'#4a6484',h,'#4a6484',faceExtra=hu(h,l),front=yunjian('#7f9cba'))
for i,(h,t) in enumerate((('#2f3338','#4f7390'),('#4a3a32','#b0604a'),('#2b2b30','#c9a24a'))): cs(f'yd{i}','#c3d3dc','#eaf1f2','#6f93b0',h,t,front=yunjian())
def danz(P,O,ink,G,E): P('M-74 -96Q0 -112 74 -92',None,ink,7); P('M-74 -96Q0 -112 74 -92',None,'#b98a4e',4.4); [(P(f'M{x} -94L{x-13} -52M{x} -94L{x+13} -52',None,'#7a5a34',1.8),P(f'M{x-19} -54h38l-5 28h-28Z','#cfa866',ink,2),P(f'M{x-17} -46h34M{x-15} -37h30',None,'#8a6a3a',1.4)) for x in (-70,70)]
cs('tf','#8a7a52','#b5a577','#54452e','#38322e','#54452e',faceExtra=douly,over=danz)
DZ=('yd0','yd1','yd2')
# ================= 手里的东西 =================
def xins(P,O,ink,G,E): G('rotate(20 2 48)'); P('M-13 40L16 37L19 60L-10 63Z','#fbf3dc',ink,1.9); P('M-13 40L4 51L16 37',None,ink,1.3); O(4,52,4.2,4.2,'#d8352c',ink,1); E()
def qians(P,O,ink,G,E): [(O(x,y,6.4,6.4,'#d9a441',ink,1.5),P(f'M{x-1.8} {y-1.8}h3.6v3.6h-3.6Z','#6b4a22')) for x,y in ((-3,55),(8,57))]
def xinda(P,O,ink,G,E): # 拆开的信，正对镜头
    G('rotate(84 2 50)'); P('M-30 26L32 22L36 92L-26 96Z','#fbf3dc',ink,2.2); [P(f'M{17-i*26} 36v{38}',None,'#2a2420',0.1) for i in (0,1)]; [(P(f'M{x-7} {y}h14M{x} {y-7}v14M{x-6} {y+7}l6 -5l6 5',None,'#2a2420',2.5)) for x in (16,-8) for y in (40,62)]; O(-14,82,6,7,'#d8352c'); E()
def fus(P,O,ink,G,E): [(G(f'rotate({a} 1 44)'),P('M-7 44h15v34h-15Z','#f2d98a',ink,1.6),P('M0 50q5 5 0 10q-4 5 2 10',None,'#c4332a',2),E()) for a in (-34,-12,10,32)]
def chaz(P,O,ink,G,E): G('rotate(80 1 48)'); O(1,62,13,5,'#e8e2cf',ink,1.6); P('M-12 50h26q-1 14 -13 14t-13 -14Z','#f6f0e0',ink,1.8); O(1,50,13,4,'#b98a3c',ink,1.4); E()
def chahu(P,O,ink,G,E): G('rotate(112 1 46)'); P('M-15 44Q-17 66 1 67Q19 66 17 44Z','#7a4a34',ink,2); O(1,43,15,4.4,'#8f5a40',ink,1.6); O(1,37,4,3,'#5a3424',ink,1.2); P('M17 50Q30 46 31 36',None,ink,7); P('M17 50Q30 46 31 36',None,'#7a4a34',4); E()
def zhen(P,O,ink,G,E): P('M0 44L3 86',None,ink,3.8); P('M0 44L3 86',None,'#eef4f6',2); O(0,44,2.6,2.6,'#dfe8ec',ink,1)
def hongs(P,O,ink,G,E): P('M-9 52L-4 43L7 44L12 54L4 62L-7 60Z','#c8402f',ink,1.8); P('M-4 43L0 53L12 54M0 53L-7 60',None,'#f0937a',1.3)
def diqi(P,O,ink,G,E): G('rotate(86 1 48)'); P('M-46 34h92v44h-92Z','#f6ecd0',ink,2.2); [P(f'M{x} 30h7v52h-7Z','#a8472f',ink,1.8) for x in (-50,43)]; P('M-30 44v24M-20 44v24M-10 44v18',None,'#4a3f34',2.2); P('M12 46h20v20h-20Z','#d8352c',ink,1); P('M17 51h10M17 56h10M17 61h10',None,'#fbe6d8',1.6); E()
def jianx(a): return people.blade(1.,a)
# ================= 贴图 =================
def feij(g): # 青竹色飞剑，剑尖朝下
    g.shp(cr([[30,74,1],[50,74,1],[49,250],[40,300,1],[31,250]],6,True),g.lg([(0,'#e8fff0'),(.5,'#8fe0b0'),(1,'#3f9a70')],28,0,52,0),2.4,'#1f4a38'); g.ln(np.array([[40.,80],[40,284]]),2,'#2f7f5c',.8,0,.2); g.shp(R4(18,64,62,76),'#e0b64a',2.2,'#33282b'); g.shp(R4(33,18,47,66),'#2f6f54',2,'#33282b'); [g.ln(np.array([[33.,y],[47,y+4]]),1.8,'#1a3f30',.9,0,0) for y in (28,38,48)]; g.shp(El(40,13,8,8),'#e0b64a',2,'#33282b')
def hongt(g): g.shp(cr([[10,62,1],[22,26],[50,10],[84,20],[100,58,1],[78,76],[30,78]],6,True),'#c8402f',3,'#3a1c18',lambda:(g.fill(cr([[22,30],[50,12],[60,40],[30,58]],5,True),'#ee8266',.85,2),g.fill(cr([[62,44],[98,54],[78,76],[40,78]],5,True),'#8a2620',.6,3))); g.ln(cr([[50,12],[58,40],[46,76]],4),2,'#5a1c16',.8); g.ln(cr([[58,40],[98,56]],4),2,'#5a1c16',.8)
def xint(ding): # 信；ding 钉在柱子上的那封多一根钉子
    def d(g):
        g.shp(cr([[10,12,1],[90,8],[190,14,1],[186,120],[192,232,1],[100,226],[14,234,1],[16,120]],6,True),'#fbf3dc',3.4,'#3a2c1c',lambda:g.fill(El(40,205,70,36),'#dcc894',.4,12)); [g.add(f'<text x="{x}" y="{y}" {SFT} font-size="78" text-anchor="middle" fill="#231d1a">{t}</text>') for t,x,y in (('认',58,100),('输',142,100),('两',58,184),('清',142,184))]; g.shp(El(166,208,13,15),'#d8352c',1.4,'#8a1f18')
        if ding: g.ln(np.array([[100.,2],[100,26]]),9,'#4a5054',1,0,0); g.shp(El(100,8,13,8),'#8f989c',2,'#26302f')
    return d
def yinj(g): # 纳兰的长剑，横着，剑尖朝右
    g.shp(cr([[78,20,1],[250,18],[306,30,1],[250,42],[78,40,1]],6,True),g.lg([(0,'#ffffff'),(.5,'#d3dcea'),(1,'#9aa6c4')],0,18,0,42),2.4,'#39405a'); g.ln(np.array([[84.,30],[290,30]]),2,'#8a94b4',.8,0,.2); g.shp(cr([[66,8,1],[80,14],[80,46],[66,52,1],[70,30]],3,True),'#e6c26a',2.2,'#33282b'); g.shp(R4(18,23,68,37),'#6a5aa0',2.2,'#33282b'); g.shp(El(12,30,9,9),'#e6c26a',2,'#33282b'); g.ln(cr([[6,34],[-2+6,56],[14,72]],3),4,'#c8503f',1,0,.3)
def juz(g): # 云山的大巴掌：五指张开，手腕在右上，往左下拍
    c=g.lg([(0,'#f4faff'),(1,'#9fc4ee')],0,0,0,460); lc='#3f5f8c'; import numpy as _
    def fin(x,y,a,l,w): d=np.array([math.sin(a),math.cos(a)]); n=np.array([d[1],-d[0]]); p=np.array([x,y]); g.shp(cr([[*(p-n*w*.5),1],[*(p-n*w*.52+d*l*.6)],[*(p-n*w*.42+d*l*.9)],[*(p+d*l)],[*(p+n*w*.42+d*l*.9)],[*(p+n*w*.52+d*l*.6)],[*(p+n*w*.5),1]],6,True),c,6,lc)
    g.shp(cr([[150,-4,1],[250,-4,1],[262,110],[138,110]],4,True),'#8fa3c4',6,lc); [fin(*q) for q in ((116,270,-.42,150,56),(172,296,-.12,176,58),(232,296,.14,168,58),(284,268,.42,138,52),(104,180,-1.12,118,58))]
    g.shp(cr([[140,92],[200,84],[264,92],[306,150],[314,230],[292,290],[200,314],[108,292],[88,220],[96,140]],8,True),c,0,lc); g.ln(cr([[92,160],[96,140],[140,92],[200,84],[264,92],[306,150],[314,230],[306,262]],6),6,lc,1,0,0); [g.ln(cr(p,5),5,lc,.6,.1,.3) for p in ([[130,150],[200,190],[290,170]],[[128,230],[210,250],[290,232]],[[170,120],[196,180],[180,270]])]
def yhuo(g): # 异火：青芯橙边
    g.fill(El(70,110,66,70),'#ffb060',.35,14); g.shp(cr('70,6! 96,54 124,84 126,132! 98,166 70,170 42,166 14,130! 18,90 44,70! 50,88',6,True),g.lg([(0,'#ffd070'),(1,'#f07a2c')],0,0,0,170),3,'#8a3a14'); g.shp(cr('70,60! 86,92 98,112 94,142! 70,158 46,142! 46,112 60,98',5,True),g.lg([(0,'#d8fff4'),(1,'#3fc0b0')],0,60,0,160),2.2,'#1f6a64')
def yaol(g): # 戒指里的老头，半透明，冲你乐
    c='#bfeef0'; lc='#3a7f8a'; g.fill(El(110,120,100,120),'#9fe8f0',.30,18)
    g.shp(cr([[62,138,1],[40,190],[70,232],[110,262],[150,300,1],[142,262],[160,214],[158,138,1]],6,True),g.lg([(0,'#d8f6f6',.95),(.6,c,.8),(1,c,.15)],0,130,0,300),2.6,lc); g.shp(El(110,78,58,54),'#f2fdfc',3,lc); g.shp(El(96,20,17,13),'#e4f6f6',2.4,lc); g.shp(cr([[56,58],[70,28],[110,20],[150,30],[166,60],[140,44],[110,40],[80,44]],5,True),'#e4f6f6',2.4,lc)
    [g.ln(cr([[x-11,76],[x,66],[x+11,76]],4),5,'#2a5f68',1,.1,.1) for x in (94,136)]; [g.ln(cr(p,4),7,'#dff4f4',1,.1,.2) for p in ([[78,58],[92,52],[106,58]],[[126,58],[140,52],[156,60]])]; g.shp(cr([[92,92,1],[116,98],[142,90,1],[134,112],[116,118],[98,110]],4,True),'#5a3a44',2.4,lc); g.shp(cr([[98,94,1],[116,99],[138,93,1],[132,101],[104,101]],3,True),'#fffdf4',1.2,lc)
    g.shp(cr([[84,112,1],[116,126],[150,110,1],[146,160],[118,196,1],[92,160]],5,True),'#eefafa',2.4,lc); [g.ln(cr(p,4),1.8,'#8ab8bc',.9) for p in ([[104,126],[108,160],[116,184]],[[130,124],[128,156],[120,180]])]
def qif(g): # 云纹长旗
    W_,H_=.9*U,3.*U; g.shp(cr([[6,4,1],[W_-6,4,1],[W_-8,H_*.6],[W_-6,H_-10,1],[W_/2,H_-50,1],[6,H_-10,1],[8,H_*.6]],6,True),g.lg([(0,'#5f86ac'),(1,'#456a90')],0,0,0,H_),3.4,'#26384c'); [cloudscroll(g,W_/2+(8 if i%2 else -8),H_*(.2+.2*i),34-4*i,'#e6eef2',3.,1 if i%2 else -1) for i in range(3)]; g.ln(np.array([[W_/2,H_*.72],[W_/2,H_*.9]]),6,'#e6eef2',1,0,.6); g.ln(np.array([[16.,16],[W_-16,16]]),4,'#e0b64a',1,0,0)
def tai(g): # 擂台面：石板，中间一大朵云纹圆
    W_,H_=12*U*.6,9*U*.6; k=.6; paving(g,0,W_,0,H_,.75*U*k,.7*U*k,1.3*U*k,['#d3ccb4','#c3c0ac','#dcd4ba','#bdbba8'],.05,1.2); cx,cy=W_/2,H_/2
    for a,b,c,w in ((3.9,3.9,'#8f9a98',7),(3.65,3.65,'#5f86a0',4)): g.ln(np.array([[cx+a*U*k*math.cos(t),cy+b*U*k*math.sin(t)] for t in np.linspace(0,6.3,90)]),w,c,.9,0,0,.1)
    g.fill(np.array([[cx+3.6*U*k*math.cos(t),cy+3.6*U*k*math.sin(t)] for t in np.linspace(0,6.28,80)]),'#a9c4cc',.45); [cloudscroll(g,cx+2.25*U*k*math.cos(t),cy+2.25*U*k*math.sin(t),62,'#4f7890',4.5,1 if i%2 else -1) for i,t in enumerate(np.linspace(0,6.283,7)[:-1])]; g.ln(np.array([[cx-1.0*U*k,cy],[cx+1.0*U*k,cy]]),9,'#4f7890',.9,0,.7); g.ln(np.array([[cx-.7*U*k,cy-.22*U*k],[cx-.7*U*k,cy+.22*U*k]]),8,'#4f7890',.9,0,0)
def wuy(S):
    if 'feij' in S: return S
    herbs(S); sets3.hlthings(S); b=lambda k,w,h,f,W,H,sc=2: S.__setitem__(k,(bake('yl_'+k,w,h,f,sc),W,H))
    b('feij',80,310,feij,.30,1.16,3); b('hongt',110,86,hongt,.34,.27,3); b('xinp',200,244,xint(1),.66,.80,3); b('xinm',200,244,xint(0),.60,.73,3); b('yinj',312,80,yinj,1.25,.32,3); b('juz',400,460,juz,5.2,6.0,2); b('yhuo',140,180,yhuo,.36,.46,3); b('yaol',210,310,yaol,.62,.92,3); b('qif',.9*U,3*U,qif,.9,3.,1.6); return S
# ================= 云岚宗的砖瓦：白石、蓝瓦、白花树（不借黄枫谷的） =================
import parts
from nature import cloud as yunt,mass as shanm
WS=['#d3d6d0','#c4ccca','#dcdbcf','#b9c4c5']
def gai(src,dst,f): # 拿一张底图换成云岚宗自己的颜色
    if not os.path.exists(dst):
        q=cv2.imread(src,-1).astype(np.float32); q[...,:3]=np.clip(f(q[...,:3]),0,255); cv2.imwrite(dst,q.astype(np.uint8))
    return tex(dst)
def lan(q): g=(q@np.array([.2,.5,.3],np.float32))[...,None]; return g*np.array([1.34,1.03,.80],np.float32)*1.02+6
def huab(q): # 枫叶换成白里透粉的花，树干不动
    m=np.clip((q[...,2]-q[...,0]-62)/50,0,1)[...,None]; g=(q@np.array([.1,.45,.45],np.float32))[...,None]; return q*(1-m)+m*(g*.50*np.array([.98,.93,1.02],np.float32)+np.array([112,112,126],np.float32))
def chuang(q): g=(q@np.array([.2,.5,.3],np.float32))[...,None]; return g*np.array([1.16,1.03,.92],np.float32)*.86+32
def lanwa(fn): # 在这里头盖的屋顶都是蓝瓦
    K_={k:getattr(parts,k) for k in ('t_tiles','t_eave','t_ridge')}; [f() for f in K_.values()]
    for k,n in (('t_tiles','tiles'),('t_eave','eave'),('t_ridge','ridge')): parts.__dict__[k]=lambda *a,n=n:gai(f'T_{n}.png',f'T_yl_b{n}.png',lan)
    try: fn()
    finally: parts.__dict__.update(K_)
def bais(n,w,h,row,m=.0): return t_slabs('yl_w'+n,w,h,row,WS,m,1.15,(.9,1.6))
def jianz(g): # 石剑：整块白石凿的大剑，剑尖插在地里
    W_,H_=2.6*U*.6,10*U*.6; X=lambda x:W_/2+x*U*.6; Y_=lambda y:H_-y*U*.6; c=g.lg([(0,'#f4f2e6'),(.48,'#dde0da'),(.52,'#b9c3c6'),(1,'#a3b0b6')],X(-.6),0,X(.6),0); lc='#4b5a62'
    g.shp(np.array([[X(-.58),Y_(0)],[X(-.62),Y_(6.6)],[X(.62),Y_(6.6)],[X(.58),Y_(0)]]),c,4,lc); g.ln(np.array([[X(0),Y_(0)],[X(0),Y_(6.5)]]),4,'#7f8e94',.9,0,0); [g.ln(np.array([[X(s*.36),Y_(.2)],[X(s*.38),Y_(6.2)]]),2,'#8f9ca0',.7,0,0) for s in (-1,1)]
    for y in (1.3,2.9,4.5): [cloudscroll(g,X(s*.24),Y_(y+.3*(s>0)),20,'#6f8fa6',3,s) for s in (-1,1)]
    g.shp(cr([[X(-1.22),Y_(7.25),1],[X(-.9),Y_(6.62)],[X(0),Y_(6.42)],[X(.9),Y_(6.62)],[X(1.22),Y_(7.25),1],[X(.7),Y_(7.12)],[X(0),Y_(7.22)],[X(-.7),Y_(7.12)]],5,True),'#8fb0c8',4,lc); g.shp(El(X(0),Y_(6.85),20,20),'#dff2f6',3,lc); g.shp(np.array([[X(-.22),Y_(7.2)],[X(-.2),Y_(9.1)],[X(.2),Y_(9.1)],[X(.22),Y_(7.2)]]),'#c9cfcc',4,lc); [g.ln(np.array([[X(-.21),Y_(y)],[X(.21),Y_(y+.16)]]),3,'#6f7f86',.9,0,0) for y in np.arange(7.35,9.,.24)]; g.shp(cr([[X(-.3),Y_(9.3)],[X(0),Y_(9.85),1],[X(.3),Y_(9.3)],[X(0),Y_(9.05)]],4,True),'#8fb0c8',4,lc)
    q=np.random.RandomState(4); [g.ln(cr([[X(x),Y_(y)],[X(x+.08),Y_(y-.2)],[X(x+.02),Y_(y-.42)]],3),2,lc,.6,.1,.4) for x,y in zip(q.uniform(-.5,.5,10),q.uniform(.6,6,10))]
def yunbian(g): # 架在两把剑中间的云头石匾
    W_,H_=7.2*U*.6,2.6*U*.6; c='#eef0e8'; lc='#4b5a62'; P=[[20,150,1]]
    for i in range(6): x=20+(W_-40)*(i+.5)/6; P+=[[x-46,70-34*math.sin(math.pi*(i+.5)/6)],[x,34-30*math.sin(math.pi*(i+.5)/6)],[x+46,70-34*math.sin(math.pi*(i+.5)/6)]]
    P+=[[W_-20,150,1],[W_-60,210],[W_*.7,236],[W_/2,262],[W_*.3,236],[60,210]]; g.shp(cr(P,6,True),g.lg([(0,'#fbfaf0'),(1,'#c6d0d2')],0,0,0,H_),5,lc)
    [cloudscroll(g,x,y,30,'#7f9fb6',4,f) for x,y,f in ((74,150,1),(W_-74,150,-1),(150,92,-1),(W_-150,92,1))]
    for t,x in zip('云岚宗',(.30,.5,.70)): [g.add(f'<text x="{W_*x+d}" y="{186+d}" {SFT} font-size="132" text-anchor="middle" fill="{k}">{t}</text>') for d,k in ((4,'#f8f8ee'),(0,'#2f5878'))]
def bei(g): # 广场上的大石碑，刻历代宗主的名字
    W_,H_=2.2*U*.7,5.6*U*.7; lc='#4b5a62'; g.fill(rect(W_,H_),g.lg([(0,'#e9eae2'),(1,'#c3ccce')],0,0,W_,0)); g.shp(R4(24,24,W_-24,H_-24),'#b9c6cc',4,lc); g.shp(R4(36,36,W_-36,H_-36),'#dfe4de',2.4,lc); cloudscroll(g,W_/2-34,82,34,'#6f8fa6',4,1); cloudscroll(g,W_/2+34,82,34,'#6f8fa6',4,-1)
    for i,t in enumerate('云岚宗'): g.add(f'<text x="{W_/2}" y="{236+i*128}" {SFT} font-size="116" text-anchor="middle" fill="#2f5878">{t}</text>')
    q=np.random.RandomState(2); [g.ln(np.array([[x+q.uniform(-4,4),y],[x+q.uniform(-4,4),y+q.uniform(8,20)]]),4,'#5f7480',.75,0,.2) for x in (60,80,W_-80,W_-60) for y in range(140,int(H_)-60,28)]; g.ln(np.array([[3.,3],[W_-3,3],[W_-3,H_-3],[3,H_-3],[3,3]]),6,lc,1,0,0,0)
def yunp(k): # 勾线的云，几种长短
    def d(g): [yunt(g,x,y,w,n,'#8fb0c0',s) for x,y,w,n,s in (((300,190,430,9,1.25),(190,215,260,6,1.),(430,222,280,6,1.)) if k else ((300,200,520,11,1.05),(330,226,330,7,.9)))]
    return d
def _yf(g):
    for a in [(140,300,660,50),(330,150,660,58),(500,270,660,44),(700,70,660,66),(905,250,660,50),(1110,120,660,60),(1300,290,660,46),(1500,170,660,58),(1710,60,660,62),(1860,280,660,48)]: shanm(g,*a,'#c3d3dc','#93aabb','#f2f2ea',1.0,seed=int(a[0])+3,dens=.3,tree=.12)
def _ym(g):
    for a,s_ in [((90,210,820,74),15),((300,420,820,60),18),((640,330,800,58),22),((930,440,820,64),37),((1180,300,820,66),31),((1450,430,820,60),43),((1720,190,820,78),51)]: shanm(g,*a,'#93b2c0','#56758a','#eef0ea',1.3,seed=s_,dens=.6,tree=.45,ochre='#cfd3cc')
def yshan(w,o,x=0.): # 一座座像剑一样立在云海里的山
    for nm,f,z,W_ in (('yl_far',_yf,150,236),('yl_mid',_ym,95,150)):
        t=bake(nm,1920,1080,f,1.2,4); H_=W_*1080/1920
        for k in (-1,0,1): x0=x-W_/2+k*W_*.92; zz=z+k*k; w.quad([(x0,H_*.70,zz),(x0+W_,H_*.70,zz),(x0+W_,-H_*.30,zz),(x0,-H_*.30,zz)],t,(1,0,0,1) if k else (0,0,1,1),4,1,0,(.98,0),o)
    for nm,z,W_,h,y,sd in (('fA',120,340,40,-12,3),('fB',76,250,26,-9,5),('fC',52,190,13,-5.,8)): w.quad([(x-W_/2,y+h,z),(x+W_/2,y+h,z),(x+W_/2,y,z),(x-W_/2,y,z)],soft(nm,seed=sd),fl=4,op=.95,L=(1,0),out=o)
def ge(w,x,y,z,S,n=3,k=1.): # 白墙蓝瓦的楼阁，n 层，立在云里的石崖上
    la=gai('T_lattice.png','T_yl_la.png',chuang); ws=bais('q',4,2.4,.6); h=y
    def f():
        nonlocal h
        for i in range(n):
            a=(3.6-.85*i)*k; H_=(2.7-.25*i)*k; w.box(x-a,x+a,h,h+H_,z-a*.8,z+a*.8,ws); m=3-(i>1)
            for j in range(m): c=x+(j-(m-1)/2)*a*2/m*.94; w.quad([(c-a*.24,h+H_-.3,z-a*.8-.05),(c+a*.24,h+H_-.3,z-a*.8-.05),(c+a*.24,h+.15,z-a*.8-.05),(c-a*.24,h+.15,z-a*.8-.05)],la,(0,0,1,.95))
            hiproof(w,x,z,a*1.42,a*1.22,a*.42,h+H_,h+H_+(1.9 if i==n-1 else 1.25)*k,.55*k,ux=a,uz=a*.8,S=None); h+=H_+.62*k
    lanwa(f)
def huash(w,o,x,z,cam,s=1.,y=0.): t_tree('maple'); a,b=TREE['maple']; w.bill(gai('T_maple.png','T_yl_hua.png',huab),x,z,a*s,b*s,cam,y=y,out=o)
def hou(w,t,cx,cy,z,W_,H_,d=.5,n=7,out=None): # 有厚度的牌子：前后叠几层
    for i in range(n): zz=z+d*(1-i/(n-1)); w.quad([(cx-W_/2,cy+H_,zz),(cx+W_/2,cy+H_,zz),(cx+W_/2,cy,zz),(cx-W_/2,cy,zz)],t,fl=3,L=(.86,.05) if i<n-1 else None,out=out)
def yun(w,o,cam,L): # 一朵朵云 (哪种,x,y,z,大小)
    for k,x,y,z,s in L: w.bill(bake(f'yl_yun{k}',600,270,yunp(k),1.5,3+k),x,z,6.*s,2.7*s,cam,y=y,fl=4,L=(1.02,0),out=o)
# ================= 云岚宗第三版：照动画的样子。浮空的石头山、云海、粉花、圆石台、石墩铁链，偏蓝的光 =================
TE=.64; CX,CZ,RR=0.,9.,7.2; BX,BZ,BH=0.,16.4,5.2; TZ0,TZ1=4.6,13.6
LC='#26344e'
YD=dict(DAY,amb=(1.0,.945,.90),sun=(.72,.83,.98),sky=sky('#5f8cd8','#d3ddf6','#ffffff',.25,.55),fog=('#bccbee',15,130,.72))
def lanshi(q): g=(q@np.array([.2,.5,.3],np.float32))[...,None]; return (g-128)*1.12+np.array([150,118,100],np.float32)*.86
def hua(g,x,y,w,h,seed,n=420): # 一团粉花
    q=np.random.RandomState(seed); C=[(x+w*a,y+h*b,w*c,h*d) for a,b,c,d in ((-.55,.12,.52,.55),(.5,.1,.55,.58),(0,-.25,.66,.70),(-.2,.35,.5,.42),(.28,.34,.46,.40))]
    for c_,o,k in (('#a8557f',1,1.06),('#d37ba6',1,.94),('#eaa0c2',.9,.70)): [g.fill(cr([[a+c*k*math.cos(t)*q.uniform(.88,1.1)-(1-k)*c*.5,b_+d*k*math.sin(t)*q.uniform(.86,1.12)-(1-k)*d*.7] for t in np.linspace(0,6.283,15)[:-1]],6,True),c_,o) for a,b_,c,d in C]
    for _ in range(n): a,b_,c,d=C[q.randint(5)]; t=q.uniform(0,6.28); r_=q.rand()**.5; px,py=a+c*r_*math.cos(t),b_+d*r_*math.sin(t); z=q.uniform(3.4,6.6)*min(1.25,w/90); g.fill(El(px,py,z,z*.72,8),['#f8c6dc','#e38fb5','#c5638f','#fbdcea'][q.randint(4)],.95)
def shitou(g,T,B,seed,top='#8ea6c4'): # T 顶边一串点，B 底下尖尖一串点：倒挂的石头山
    q=np.random.RandomState(seed); P=cr(list(T)+list(B),7,True); x0,x1=P[:,0].min(),P[:,0].max(); y0,y1=P[:,1].min(),P[:,1].max(); H_=y1-y0; W_=x1-x0
    def inn():
        for i in range(int(W_/16)): # 竖着的石棱，左亮右暗
            x=x0+W_*q.rand(); w=q.uniform(12,34); y=y0+H_*q.uniform(-.05,.5); h=H_*q.uniform(.3,.8); g.fill(cr([[x-w,y],[x,y-10],[x+w*.3,y+h*.5],[x-w*.1,y+h,1],[x-w*.8,y+h*.5]],6,True),['#a9bddb','#7f97ba','#4d6288','#3d5076'][q.randint(4)],q.uniform(.45,.85),1)
        g.fill(R4(x0+W_*.60,y0,x1+10,y1),'#2c3c60',.42,26)
        for i in range(int(W_/9)): x=x0+W_*q.rand(); y=y0+H_*q.uniform(.02,.8); g.ln(cr([[x,y],[x+q.normal(0,7),y+H_*.07],[x+q.normal(0,9),y+H_*q.uniform(.12,.25)]],5),q.uniform(1.6,3.6),LC,q.uniform(.5,.95),.2,.5,.5)
    g.shp(P,g.lg([(0,top),(.35,'#6f88ae'),(1,'#3e5279')],0,y0,0,y1),4.4,LC,inn)
def daot(k): # 三种浮空石山：带花树；带小亭；光秃秃的尖石
    def d(g):
        if k==0: shitou(g,[[40,250],[110,214],[200,226],[290,196],[390,214],[470,250,1]],[[440,330],[384,380],[372,520],[330,640,1],[286,560],[262,470],[232,590],[206,690,1],[170,560],[120,420],[70,330]],3); [g.ln(cr(p,6),w,'#4a3040',1,0,.4) for p,w in (([[196,232],[188,170],[204,110]],17),([[192,180],[150,140],[130,110]],9),([[196,160],[240,130],[262,104]],9))]; hua(g,198,92,104,66,2); hua(g,402,190,44,30,7,150)
        elif k==1:
            shitou(g,[[30,300],[120,272],[260,262],[400,268],[500,300,1]],[[470,380],[420,420],[404,540],[366,600,1],[330,520],[290,640],[262,760,1],[226,640],[190,520],[150,600,1],[120,470],[60,370]],5)
            [g.shp(R4(x,170,x+12,266),'#8a5a52',2.4,LC) for x in (210,258,318)]; g.shp(R4(196,256,346,272),'#a9b9d2',2.6,LC); g.shp(cr([[150,172,1],[196,150],[226,112,1],[316,112,1],[346,150],[392,172,1],[346,178],[196,178]],6,True),'#3f6b98',3.4,LC,lambda:[g.ln(np.array([[271+(x-271)*.5,112.],[x,178]]),2,'#223a5c',.8,0,0) for x in range(160,390,15)]); g.shp(cr([[240,112,1],[262,84],[271,60,1],[280,84],[302,112,1]],5,True),'#3f6b98',3,LC); hua(g,104,238,54,38,9,190); hua(g,446,262,40,26,11,120); g.fill(El(268,222,13,18),'#ffd58a',.95,3)
        else: shitou(g,[[60,140],[110,60],[150,30,1],[186,70],[240,110],[290,170,1]],[[270,290],[238,340],[226,470],[196,590,1],[168,470],[140,520,1],[110,400],[76,270]],8); hua(g,232,112,42,28,4,120)
    return d
DS={0:(510,720),1:(530,790),2:(340,620)}
def dao(w,o,cam,k,x,y,z,h,flip=False): a,b=DS[k]; w.bill(bake(f'yl_dao{k}',a,b,daot(k),1.7,k+2),x,z,h*a/b,h,cam,y=y,fl=0,flip=flip,out=o,L=(1.02,.06))
def yhait(g): # 云海
    q=np.random.RandomState(7); g.fill(rect(900,900),'#dfe7fa'); [g.fill(cr([[x+a*math.cos(t)*q.uniform(.8,1.15),y+a*.36*math.sin(t)*q.uniform(.8,1.15)] for t in np.linspace(0,6.28,13)[:-1]],8,True),c,.55,13) for x,y,a,c in zip(q.uniform(0,900,110),q.uniform(0,900,110),q.uniform(40,140,110),['#ffffff','#b9c9ee','#f2f6ff','#a6bbe6']*28)]
def _yyuan(g):
    for a in [(120,330,720,64),(420,200,720,82),(700,360,720,58),(960,170,720,96),(1260,310,720,70),(1540,150,720,92),(1800,300,720,66)]: shanm(g,*a,'#a9bdec','#7f97d0','#e3eafb',1.0,seed=int(a[0])+11,dens=.35,tree=.05)
def ytian(w,o,cam): # 远处：云海、山影、高高低低的浮空石山
    t=bake('yl_yyuan',1920,1080,_yyuan,1.2,4); W_,z=250,150; H_=W_*1080/1920
    for k in (-1,0,1): x0=-W_/2+k*W_*.92; w.quad([(x0,H_*.64,z+k*k),(x0+W_,H_*.64,z+k*k),(x0+W_,-H_*.36,z+k*k),(x0,-H_*.36,z+k*k)],t,(1,0,0,1) if k else (0,0,1,1),4,1,0,(.98,0),o)
    for nm,z,W_,h,y,sd in (('yA',120,340,40,-16,3),('yB',70,250,20,-10,5),('yC',40,170,9,-5.,8)): w.quad([(-W_/2,y+h,z),(W_/2,y+h,z),(W_/2,y,z),(-W_/2,y,z)],soft(nm,'#eef3ff',sd),fl=4,op=.95,L=(1,0),out=o)
    for q in ((1,-21,6,58,26),(0,23,9,62,28,1),(2,4,20,66,16),(0,-42,14,70,26),(2,38,2,54,20),(1,46,16,84,30),(2,-11,17,48,11),(0,10,15.5,50,10,1),(2,-30,3,40,13),(1,27,4,42,13,1),(2,17,12,38,6),(2,-17,11.5,36,5.5,1)): dao(w,o,cam,q[0],q[1],q[2]-q[4]*.55,q[3],q[4],len(q)>5)
def yunhai(w,y=-3.2): t=bake('yl_yhai',900,900,yhait,1); w.grid(lambda a,b:(-90+180*a,y+.5*math.sin(a*40)*math.sin(b*31),80-100*b),12,8,t,fl=2,uv=lambda a,b:(a*3%1.0001,b*3%1.0001))
def dun(w,x,z,y,h=.86): # 石墩子：方身、四角盖
    f=bake('yl_dun',60,160,lambda g:(g.fill(rect(60,160),g.lg([(0,'#9db0cc'),(1,'#6b81a6')],0,0,60,0)),g.shp(R4(10,22,50,140),'#8399bc',2.4,LC),cloudscroll(g,30,80,15,LC,2.6),g.ln(np.array([[1.,1],[59,1],[59,159],[1,159],[1,1]]),3,LC,1,0,0,0)),1.6); c=bake('yl_dungai',80,40,lambda g:(g.fill(rect(80,40),'#c3d1e6'),[g.ln(np.array([[0.,v],[80,v]]),2.4,LC,.9,0,0) for v in (2,38)]),1.6)
    w.box(x-.15,x+.15,y,y+h,z-.15,z+.15,f); w.cyl(x,z,.33,y+h,y+h+.07,c,4); w.cyl(x,z,.33,y+h+.07,y+h+.30,c,4,r1=.05)
def lian3(w,p,q,y): # 两个石墩中间的铁链
    t=bake('yl_lian',300,70,lambda g:[g.ln(np.array([[X+13*math.cos(v)*(1 if i%2 else .9),Y_+(7.5 if i%2 else 3.4)*math.sin(v)] for v in np.linspace(0,6.3,18)]),3.6,'#33415c',1,0,0,0) for i in range(15) for X,Y_ in [(12+i*19.7,10+46*(1-((i-7)/7.)**2))]],2); (x0,z0),(x1,z1)=p,q; w.quad([(x0,y+.74,z0),(x1,y+.74,z1),(x1,y+.18,z1),(x0,y+.18,z0)],t,fl=2,key=-.02,L=(.95,.1))
def taiy(g): # 圆石台面：一圈圈刻纹
    k=.42*U; c=7.3*k; E_=lambda R,n=140:np.array([[c+R*k*math.cos(t),c+R*k*math.sin(t)] for t in np.linspace(0,6.2832,n)]); q=np.random.RandomState(5); g.shp(E_(7.2),g.rg([(0,'#c9d2e2'),(.6,'#b1bfd6'),(1,'#93a6c5')],c,c,7.2*k),5,LC)
    for i,(r0,r1,n) in enumerate(((5.5,7.1,20),(4.1,5.4,15),(2.7,4.0,11),(1.4,2.6,7))):
        for j in range(n): t0,t1=(j+.5*(i%2))/n*6.2832,(j+1+.5*(i%2))/n*6.2832; A=[[c+r1*k*math.cos(t),c+r1*k*math.sin(t)] for t in np.linspace(t0+.006,t1-.006,8)]+[[c+r0*k*math.cos(t),c+r0*k*math.sin(t)] for t in np.linspace(t1-.006,t0+.006,8)]; g.shp(np.array(A),['#bccae0','#a9b9d3','#c6d1e3','#9fb1ce'][q.randint(4)],1.8,'#4f638a')
    for R,w_ in ((7.08,7),(5.45,8),(4.05,5),(2.65,8),(1.35,6)): g.ln(E_(R),w_,'#5b76a8',.95,0,0,.1)
    [cloudscroll(g,c+4.75*k*math.cos(t),c+4.75*k*math.sin(t),30,'#4c689c',4,1 if i%2 else -1) for i,t in enumerate(np.linspace(.2,6.483,13)[:-1])]; [g.ln(np.array([[c+1.5*k*math.cos(t),c+1.5*k*math.sin(t)],[c+2.5*k*math.cos(t),c+2.5*k*math.sin(t)]]),5,'#4c689c',.9,.2,.2) for t in np.linspace(0,6.283,17)]; g.fill(E_(1.3),'#8fb0de',.6); [cloudscroll(g,c+a*26,c+b*20,34,'#3f5c92',4.5,s) for a,b,s in ((-1,0,1),(1,0,-1))]
    for _ in range(60): R=7*q.rand()**.5; t=q.uniform(0,6.28); x,y=c+R*k*math.cos(t),c+R*k*math.sin(t); g.ln(cr([[x,y],[x+q.normal(0,12),y+q.normal(0,8)],[x+q.normal(0,22),y+q.normal(0,14)]],4),1.8,'#50648c',.55,.1,.4)
def dengt(w,x,z,y,h=2.9): # 高石灯柱；信就钉在它身上
    zt=bais('dz',.5,1.,1.); gs=gai('T_yl_wdz.png','T_yl_dengb.png',lambda q:(q@np.array([.2,.5,.3],np.float32))[...,None]*np.array([1.02,.84,.74],np.float32)); w.box(x-.55,x+.55,y,y+.26,z-.5,z+.5,gs); w.box(x-.31,x+.31,y+.26,y+h,z-.29,z+.29,gs); w.box(x-.46,x+.46,y+h,y+h+.12,z-.44,z+.44,gs); w.box(x-.24,x+.24,y+h+.12,y+h+.6,z-.22,z+.22,bake('yl_deng3',60,60,lambda g:(g.fill(rect(60,60),'#3a4a6a'),g.shp(R4(12,8,48,52),'#ffd98c',2.6,LC),g.ln(np.array([[30.,8],[30,52]]),2.6,LC,1,0,0)),2)); w.cyl(x,z,.66,y+h+.6,y+h+.98,gs,4,r1=.08)
PT=lambda R,t:(CX+R*math.cos(t),CZ+R*math.sin(t))
TIER=((9.0,11.0,1.15),(11.0,13.0,2.15),(13.0,15.2,3.2)) # 看台三层：半径、高
def yl_build():
    w=World(sun=(-.50,.66,-.52)); S=wuy(things_(tian7(tian(hxthings())))); yunhai(w); bake('qx_yan',12*U,12*U,yanb,.8); ya=gai('T_qx_yan.png','T_yl_yab.png',lanshi); bi=bake('yl_bi',600,90,lambda g:(g.fill(rect(600,90),'#8ea2c4'),[g.shp(R4(4+i*100,8,98+i*100,84),['#98abc9','#8499bd','#a3b4d0'][i%3],2.6,LC) for i in range(6)],[cloudscroll(g,54+i*100,48,20,'#4c689c',3.4,1 if i%2 else -1) for i in range(6)]),1.5)
    for i in range(10): t0=i/10*6.2832; w.grid(lambda a,b:(lambda p:(p[0],TE-.62*b,p[1]))(PT(7.2,t0+a*.62832)),6,1,bi,nz=1,uv=lambda a,b:(1-a,b)); w.grid(lambda a,b:(lambda p:(p[0],TE-.62-8*b,p[1]))(PT((7.1-4.2*b**.8)*(1+.05*math.sin(t0*5+a*4+b*9)),t0+a*.62832)),6,6,ya,nz=1,uv=lambda a,b:(i%3*.3+a*.3,b*.7))
    w.quad([(CX-7.3,TE,CZ+7.3),(CX+7.3,TE,CZ+7.3),(CX+7.3,TE,CZ-7.3),(CX-7.3,TE,CZ-7.3)],bake('yl_taiy',14.6*.42*U,14.6*.42*U,taiy,1.5),fl=2,key=-.02)
    V=[PT(6.85,t) for t in np.linspace(-1.571+.34,-1.571+6.2832-.34,19)]; V[1:3]=[(4.95,4.75)]; V[-3:-1]=[(-4.95,4.75)]; [dun(w,x,z,TE) for x,z in V if abs(z-4.75)>.01]; [lian3(w,p,q,TE) for p,q in zip(V,V[1:])]
    st=bake('yl_kt',400,200,lambda g:paving(g,0,400,0,200,66,70,130,['#a9b9d3','#98aac9','#b8c5da','#8fa3c4'],.0,1.6),1.5); M_=8
    for r0,r1,y in TIER:
        for i in range(M_): t0=.30+i/M_*2.54; d=2.54/M_; w.grid(lambda a,b:(lambda p:(p[0],y,p[1]))(PT(r1+(r0-r1)*b,t0+(1-a)*d)),5,1,st,fl=2); w.grid(lambda a,b:(lambda p:(p[0],y-1.05*b,p[1]))(PT(r0,t0+(1-a)*d)),5,1,bi,nz=-1)
    for i in range(M_): t0=.22+i/M_*2.70; d=2.70/M_; w.grid(lambda a,b:(lambda p:(p[0],.12-7*b,p[1]))(PT(9.05+2.5*b,t0+(1-a)*d)),5,4,ya,nz=-1,uv=lambda a,b:(i%3*.3+a*.3,b*.6))
    V=[PT(9.25,t) for t in np.linspace(.34,2.80,14)]; [dun(w,x,z,1.15,.62) for x,z in V]; [lian3(w,p,q,.98) for p,q in zip(V,V[1:])]
    for k in range(9): z=CZ-7.3-.52*k; w.box(-1.5+.05*math.sin(k*3),1.5+.06*math.sin(k*5),TE-.34-.05*k,TE-.08-.05*k,z-.46,z,bi,ya,st) # 一块块浮着的踏石，通到台上
    dengt(w,-5.0,5.1,TE); dengt(w,5.0,5.1,TE); dengt(w,-5.3,12.4,TE,2.3); dengt(w,5.3,12.4,TE,2.3); return w,S
def shiyi(g): # 长老的石座
    g.shp(cr([[20,150,1],[20,60],[46,34],[60,14],[90,4],[120,14],[134,34],[160,60],[160,150,1]],6,True),'#5f7fae',4,LC); cloudscroll(g,90,64,30,'#c9d8f0',4); g.shp(R4(8,104,40,190),'#6f8fbc',4,LC); g.shp(R4(140,104,172,190),'#6f8fbc',4,LC); g.shp(R4(4,94,44,108),'#d9b25c',3,LC); g.shp(R4(136,94,176,108),'#d9b25c',3,LC); g.shp(R4(36,140,144,190),'#4d6a98',4,LC)
def yl_prop(w,S,cam):
    o=[]; ytian(w,o,cam); q=np.random.RandomState(9)
    yun(w,o,cam,((1,-12,-3.6,4,1.3),(0,12,-3.8,3,1.3),(0,-16,-2.6,14,1.7),(1,17,-2.8,13,1.7),(1,-20,-1.5,26,2.2),(0,21,-1.5,25,2.2),(0,-4,-4.6,-1.2,.9),(1,5,-4.6,-1.,.9),(1,0,4.2,34,2.2),(0,-13,2.6,31,1.9),(0,14,2.6,32,2.)))
    for i,(r0,r1,y) in enumerate(TIER):
        n=(13,15,11)[i]
        for j in range(n):
            t=.42+2.30*(j+.5*(i==1)*.3)/(n-1)*.985; x,z=PT((r0+r1)/2+.1,t)
            if i==2: w.bill(bake('yl_shiyi',180,194,shiyi,2),x,z+.25,1.25,1.34,cam,y=y,fl=0,out=o); w.man(f'zl{q.randint(3)}',x,z,cam,o,y=y+.42,sit=True,flip=x>0,eyes='closed',mouth='flat')
            else: w.man(DZ[q.randint(3)],x+q.uniform(-.12,.12),z,cam,o,y=y,sit=i==0 and 0,flip=x>0,eyes='open',mouth='flat',armR=-.3*q.rand(),armL=-.2)
    for t,h,y,f in ((.16,11.5,-6.2,0),(2.98,12.5,-6.6,1),(.02,7.,-4.6,1),(3.13,7.4,-5.,0)): x,z=PT(12.4,t); dao(w,o,cam,0 if h>8 else 2,x,y,z,h,f)
    return o
def luo(c): c.w.bill(bake('yl_luo',260,170,lambda g:shitou(g,[[14,40],[80,22],[170,26],[246,42,1]],[[214,84],[176,96],[150,156,1],[118,104],[60,90]],6,'#b9c9e2'),2),BX,BZ,2.5,1.65,c.cam,y=BH-1.37,fl=0,out=c.out)
def hongd(c,n=5,x=2.35,z=5.6,y=TE): # 台角那堆红石头
    for i,(a,b,h) in enumerate(((-.30,.1,0),(.02,.16,0),(.34,.08,0),(-.13,0,.16),(.19,0,.17))[:n]): c.P('hongt',x+a,z+b-.02*i,1.15,y=y+h-.02,fl=0,key=-.04*i-.02)
def xinq(c,x=-5.0,z=4.72,y=TE+1.25,s=.9): c.P('xinp',x,z,s,y=y,fl=0,key=-.25)
# ================= 场景 SJ：山脚。云海边上的石坪，石梯顺着浮空石山一路上去，没进云里；大石头上刻着宗名 =================
def mingshi(g): # 刻字的大石头
    shitou(g,[[40,330],[70,170],[120,70],[190,24],[270,40],[330,120],[370,240],[392,420]],[[384,560,1],[250,584],[120,580],[30,560,1]],12,'#b3c3dd'); [g.add(f'<text x="{214+d}" y="{188+i*128+d}" {SFT} font-size="124" text-anchor="middle" fill="{c}">{t}</text>') for i,t in enumerate('云岚宗') for d,c in ((4,'#dbe6f6'),(0,'#b03a34'))]
def sj_build():
    w=World(sun=(-.60,.64,-.44)); S=wuy(things_(tian7(tian(hxthings())))); yunhai(w,-3.6); bake('qx_yan',12*U,12*U,yanb,.8); ya=gai('T_qx_yan.png','T_yl_yab.png',lanshi); SL=['#b6c3d8','#a3b3ce','#c4cfe0','#98aac8']
    pg=t_slabs('yl_sjd',7,9,1.2,SL,.04,1.15,(1.1,2.)); [w.quad([(-3.5,.01,-5+(j+1)*9),(3.5,.01,-5+(j+1)*9),(3.5,.01,-5+j*9),(-3.5,.01,-5+j*9)],pg,fl=2) for j in range(2)]
    gr=t_grass('yl_sjg3',24*.7,18*.7,1.1,None,('#8fa9a8',['#7b9a98','#a4bab6','#6f8f92','#9ab3b0'])); w.quad([(-10,0,13.4),(10,0,13.4),(10,0,-5),(-10,0,-5)],gr,fl=2)
    st=t_slabs('yl_sjs',3.6,.34,.34,SL,.0,1.3,(.8,1.4))
    for k in range(78): w.box(-2.3+.08*math.sin(k*.7),2.3+.08*math.sin(k*.9),.17*k-.5,.17*k+.17,13.+k*.34,13.55+k*.34,st)
    for s in (-1,1): # 石梯两边的石山
        w.grid(lambda a,b:(s*(2.5+.35*math.sin(a*21)+5.5*b),.5*26*a*.98-.3+1.1*math.sin(a*13)*b-9*b**1.6,13+26*a),16,8,ya,uv=lambda a,b:(a*2%1,b*.6),nz=1)
        V=[(s*2.55,13.3+i*2.4) for i in range(10)]; [dun(w,x,z,.5*(z-13),.8) for x,z in V]
        V=[(s*3.75,z) for z in np.arange(1.6,13.5,2.4)]; [dun(w,x,z,0) for x,z in V]; [w.quad([(p[0],.74,p[1]),(q[0],.74,q[1]),(q[0],.18,q[1]),(p[0],.18,p[1])],bake('yl_lian',300,70,lambda g:None,2),fl=2,key=-.02,L=(.95,.1)) for p,q in zip(V,V[1:])]
        w.grid(lambda a,b:(s*(10+1.2*b+.4*math.sin(a*17)),-.02-6*b,-5+18.4*a),14,4,ya,uv=lambda a,b:(a*1.5%1,b*.5),nz=1)
    return w,S
def sj_prop(w,S,cam):
    o=[]; ytian(w,o,cam); q=np.random.RandomState(5); dao(w,o,cam,1,0,9.6,44,22); dao(w,o,cam,0,-12,3.4,25,11); dao(w,o,cam,2,11.5,3.5,23,9.5)
    w.bill(bake('yl_ming',420,600,mingshi,1.7),-5.9,11.2,3.5,5.,cam,y=-.15,fl=0,out=o)
    for x,z,s in ((6.9,10.8,1.),(-8.6,8.2,.8),(9.2,7.4,.9)): w.bill(bake('yl_shu3',520,560,lambda g:([g.ln(cr(p,6),w_,'#4b3144',1,0,.35) for p,w_ in (([[262,560],[250,440],[276,330],[262,240]],40),([[256,420],[180,330],[120,270]],22),([[270,370],[350,290],[410,236]],22))],hua(g,258,170,215,140,21,2200)),1.6),x,z,5.2*s,5.6*s,cam,y=-.1,fl=0,out=o)
    yun(w,o,cam,((1,0,8.4,33,1.6),(0,-3.4,5.4,27,1.2),(1,3.6,6.2,29,1.3),(0,-15,-2.4,15,1.7),(1,15,-2.4,15,1.7),(0,-14,-1.8,7,1.2),(1,14,-1.8,7,1.2)))
    for _ in range(300): x,z=q.uniform(-9.5,9.5),q.uniform(-2,13); abs(x)>4.1 and put(w,S,['tuft','tuft2','flower'][q.randint(3)],x,z,cam,o,q.uniform(.8,1.4),fl=0,L=(1.,.1))
    return o
# ================= 场景 CY：三十里外的野地 =================
def cy_build():
    w=World(sun=(-.60,.62,-.50)); S=wuy(things_(tian7(tian(hxthings())))); turf(w,'#a3b56e',('#86a65e','#c3c684')); w.quad([(-14,0,18),(14,0,18),(14,0,-4),(-14,0,-4)],t_grass('yl_cy',28*.7,22*.7,1.2,None,('#a6ba6e',['#8aa85c','#c0c880','#7c9c56','#b0b870'])),fl=2); gt=t_grass('hill',6,6,1.2,None,('#6f8f62',['#5d7f58','#86a06c','#4f7352','#94a873']))
    for cx,cz,rx_,rz,h in ((-20,24,15,14,5),(16,27,17,14,6),(0,44,22,14,7)): w.grid(lambda a,b:(cx-rx_+2*rx_*a,h*max(0,1-((a*2-1)**2+(b*2-1)**2))**.7-.1,cz+rz-2*rz*b),14,10,gt,fl=2)
    return w,S
def shu3(w,o,cam,L): [w.bill(bake('yl_shu3',520,560,None,1.6),x,z,5.2*k,5.6*k,cam,y=-.1,fl=0,out=o) for x,z,k in L]
def cy_prop(w,S,cam):
    o=[]; q=np.random.RandomState(6); ytian(w,o,cam); dao(w,o,cam,0,-9,3.2,30,9); dao(w,o,cam,2,-2,5,34,8); shu3(w,o,cam,((8.5,13,1.1),(-9.5,14,1.),(14,19,1.2)))
    for _ in range(620): x,z=q.uniform(-11,11),q.uniform(.5,15); put(w,S,['tuft','tuft2','tuft','flower'][q.randint(4)],x,z,cam,o,q.uniform(.9,1.7),fl=0)
    yun(w,o,cam,((0,-9,5,34,1.6),(1,8,7,38,1.8))); return o
import world as _wd
def ding_(f):
    def g(*a_):
        _wd.PIN[0]=1
        try: return f(*a_)
        finally: _wd.PIN[0]=0
    return g
yl_prop,sj_prop,cy_prop=map(ding_,(yl_prop,sj_prop,cy_prop))
for k,a,b in (('YL',yl_build,yl_prop),('SJ',sj_build,sj_prop),('CY',cy_build,cy_prop)): lib6.SETS6[k]=(a,wind3.grab(b))

# ================= 气场：一档比一档高、一档多一样东西 =================
# 1 脚边一点白气  2 金色薄气裹住身子  3 蓝焰，肚子里亮起金丹，地上起一圈  4 青焰，头顶坐着小元婴，碎石浮起  5 深蓝焰，背后一轮法轮，云绕着转  6 紫金光柱冲天，身后站起一尊法相
QC={1:('#ffffff','#c9d6da',1.1,.9,.55),2:('#fff6c8','#e9b93c',2.5,1.9,.85),3:('#e2f7ff','#4fa6e6',3.7,2.9,.85),4:('#e0fff0','#2fb98a',5.2,4.0,.85),5:('#e6ecff','#3d62d8',7.0,5.2,.88),6:('#fff0c8','#8a48d8',6.6,6.4,.85),7:('#fffbe6','#b9cfe6',3.4,2.8,.8)}
def yan_(n): # 毛笔画的气焰：一条条火舌，外深里亮
    a,b,_,_,_=QC[n]; q=np.random.RandomState(n+2)
    def d(g):
        g.fill(El(200,430,150,170),b,.30,34)
        for lay,(m,R,hh,c,o) in enumerate(((11,150,520,b,.50),(9,112,400,mix(a,b,.45),.60),(7,70,270,a,.75))):
            for i in range(m):
                u=(i/(m-1)-.5)*2; x=200+R*u; h=hh*(1-.42*abs(u)**2)*q.uniform(.62,1.08); w=R/m*q.uniform(1.7,2.4); k=q.uniform(-12,12)+u*14; P=cr([[x-w,560],[x-w*.95+k*.2,560-h*.35],[x-w*.25+k,560-h*.72],[x+k*1.5,560-h,1],[x+w*.45+k*.8,560-h*.66],[x+w*.95,560-h*.30],[x+w,560]],6,True)
                g.fill(P,g.lg([(0,c,o*.35),(.45,c,o),(1,c,o*.15)],0,560-h,0,560)); lay<2 and g.ln(P[3:-10],2.6 if lay else 3.4,mix(b,'#ffffff',.15 if lay==0 else .7),.75,.3,.3,.4)
    return d
def falun(g): # 背后的法轮
    c='#f0cf7a'; l='#8a6420'; th=np.linspace(0,6.3,100); E_=lambda R:np.stack([200+R*np.cos(th),200+R*np.sin(th)],1)
    g.fill(E_(190),'#5f86f0',.28,10); [g.ln(E_(R),w,c,1,0,0,.1) for R,w in ((184,7),(160,3.5),(112,5))]
    for i in range(24): t=i/24*6.283; p=lambda R,d=0:[200+R*math.cos(t+d),200+R*math.sin(t+d)]; g.shp(np.array([p(160,-.05),p(183+(i%2==0)*14),p(160,.05)]),c,1.4,l)
    for i in range(8): t=i/8*6.283; G_=[[200+R*math.cos(t+d),200+R*math.sin(t+d)] for R,d in ((118,-.16),(152,-.02),(118,.16),(128,0))]; g.shp(cr(G_,5,True),'#fff2c4',2,l); cloudscroll(g,200+136*math.cos(t+.39),200+136*math.sin(t+.39),13,c,2.6)
def guangz(g): g.fill(R4(60,0,340,600),g.lg([(0,'#b98af0',0),(.25,'#c9a0f4',.55),(.5,'#fff0d0',.95),(.75,'#c9a0f4',.55),(1,'#b98af0',0)],60,0,340,0)); [g.ln(np.array([[x,0.],[x,600]]),w,'#fff8e6',.5,0,0) for x,w in ((150,3),(182,5),(226,4),(262,3))]
def _tint(im,c,m,al): # 把一张小人图染成一团光
    q=im.astype(np.float32); g=(q[...,:3]@np.array([.2,.5,.3],np.float32))[...,None]; q[...,:3]=q[...,:3]*(1-m)+(g*.62+q[...,3:]*.38)*hx(c)[::-1].astype(np.float32)/255*m*1.25; q[...,:3]=np.minimum(q[...,:3],q[...,3:]); return np.ascontiguousarray((q*al).clip(0,255).astype(np.uint8))
def xiang(who,c,m,al,sc=2.4,**o): # who 的光影；做小元婴和大法相
    k=('xiang',who,c,repr(sorted(o.items()))); return live(k,lambda:_tint(svgimg(420,340,lambda g:people.person(g,210,328,300,1,who,dict(people.LOOK.get(who,{}),contact=0,**o)),sc),c,m,al))
def qiyan(c,n,x,z,y=TE,k=1.,fa=True):
    a,b,H_,W_,op=QC[n]; H_*=k; W_*=k; q=np.random.RandomState(n*7); B=lambda t,x_,z_,w_,h_,y_,**o:c.w.bill(t,x_,z_,w_,h_,c.cam,y=y_,fl=36,out=c.out,L=(1.05,0),**o)
    if n==6 and fa: B(bake('yl_zhu6',400,600,guangz,1),x*.5,z+12.,11*k,24*k,-.5,op=.9); B(xiang('hz6','#d2a2ff',.62,.97,3.,eyes='half',mouth='flat',armR=-.9,armL=-.7),x*.5,z+11.,18.*k,18.*k*340/420,1.2) ; B(bake('yl_falun',400,400,falun,2),x*.5,z+11.3,12.5*k,12.5*k,4.6,op=.85)
    if n==5: B(bake('yl_falun',400,400,falun,2),x,z+.55,3.1*k,3.1*k,y+.35*k)
    sw=1+.05*math.sin(c.t*9+n); B(bake(f'yl_qi{n}',400,570,yan_(n),1.5,n),x,z+.32,W_,H_*sw,y-.08,op=op)
    if n>=4: # 碎石浮起来
        for i in range({4:6,5:11,6:14,7:0}[n] if n<7 else 0): r_=W_*.5*q.uniform(.5,1.15); t=q.uniform(0,6.28); c.P('rock',x+r_*math.cos(t),z+.25*abs(math.sin(t))+.1,q.uniform(.10,.26)*(1+.12*n-.4),y=y+q.uniform(.3,.24*H_)+.06*math.sin(c.t*2+i),fl=0)
    if n==4: B(xiang('hz4','#ffd970',.62,.95,sit=True,eyes='closed',mouth='flat'),x,z+.1,1.05*k,1.05*k*340/420,y+1.86*k)
    if n in (5,6) and fa: yun(c.w,c.out,c.cam,[(i%2,x+W_*.62*math.cos(t),y+.15+.5*(n-5)+.3*(i%3),z+1.1*math.sin(t)+.5,.20*n/5*k) for i,t in enumerate(np.linspace(.3,6.0,7)) if math.sin(t)>-.35])
    def f(F,J):
        m={1:4,2:8,3:11,4:14,5:18,6:24,7:8}[n]; col=tuple(hx(mix(a,b,.35))[::-1]); deep=tuple(hx(b)[::-1])
        for i in range(m): # 两边往上卷的气，不挡脸
            sd=-1 if i%2 else 1; r_=max(.52 if n>1 else .30,W_*.5*q.uniform(.45,1.0)); h0=q.uniform(0,.5)*H_; L_=H_*q.uniform(.16,.34); ph=q.uniform(0,6.28); C=[J(x+sd*(r_+.10*W_*math.sin(ph+u*3.4)*.5),y+.05+h0+L_*u,z-.1)[0] for u in np.linspace(0,1,18)]; kk=J(x,y,z)[1]; F.rib(C,kk*(.020+.007*n),deep,.5,False,ta=.5,tb=.5); F.rib(C,kk*(.009+.003*n),col,.9,False,ta=.5,tb=.5)
        for j in range({1:0,2:0,3:1,4:2,5:3,6:4,7:1}[n]): # 脚下荡开的圈
            R=W_*(.38+.24*j); C=[J(x+R*math.cos(t),y+.03,z+.55*R*math.sin(t))[0] for t in np.linspace(0,6.283,60)]; kk=J(x,y,z)[1]; F.rib(C,kk*(.055-.007*j),deep,.75-.12*j,False,ta=.02,tb=.02); F.rib(C,kk*.022,col,.9-.12*j,False,ta=.02,tb=.02)
        if n==3: p,kk=J(x+.05,y+.66,z-.2); F.glow(*p,kk*.42,(90,210,255),.9); F.dot(*p,kk*.075,(70,190,250),1,False); F.dot(p[0]-kk*.02,p[1]-kk*.025,kk*.03,(220,250,255),1,False)
        if n==6: # 直冲天顶的光柱，几道电
            kk=J(x,y,z)[1]
            for i in range(4): sd=-1 if i%2 else 1; C=[J(x+sd*(1.5+.55*(i//2)+.9*u)+q.normal(0,.20),y+.5+(1.4+i*.9)*u*1.6+1.2*(i//2),z-.1)[0] for u in np.linspace(0,1,8)]; F.rib(C,kk*.05,(255,150,215),.85,False,ta=.1,tb=.4); F.rib(C,kk*.018,(255,250,255),1,False,ta=.1,tb=.4)
        
    c.F(f)
BIAN5=dict(YD,amb=(1.0,.90,.86),sun=(.72,.80,.92),sky=sky('#5f7fb0','#dfe6ee','#fff0d0',-.3,.5),fog=('#d5dfea',14,120,.75)); BIAN6=dict(YD,amb=(.96,.80,.84),sun=(.66,.62,.82),sky=sky('#4a3f78','#d9b9d6','#ffe2b0',0.,.7),fog=('#cbb6d4',14,110,.70)) # 天色跟着变

# ================= 头顶名字牌：叠在画面最上层，字大小不随远近变太多 =================
JING=('','炼气','筑基','结丹','元婴','化神','大乘'); JC=('','#dfe6ea','#ffd75e','#7fd0ff','#7df0b8','#9db4ff','#e3b0ff')
MING=dict(xy=('萧炎','#ffb08a'),nl=('纳兰嫣然','#d9c8ff'),ys=('云山','#cfe6ff'),zl0=('长老','#e8ecef'),tf=('挑夫','#f0dca0'),yaol=('药老','#a8f2f2'))
DJ=dict(xy=('大斗师','#8ff0c0'),nl=('大斗师','#a8ecf0'),ys=('斗宗','#5fe0e8'),zl0=('斗王','#c4e4f4')) # 斗破这边的等级（三年之约当天）
def pai_(who):
    hz=who.startswith('hz'); n,c=('韩立','#ffffff') if hz else MING[who]; r,rc=(JING[int(who[2])],JC[int(who[2])]) if hz else DJ.get(who,('',c)); w1=44*len(n); W_=w1+44+(26+40*len(r) if r else 0)
    def d(g):
        g.add(f'<rect x="3" y="3" width="{W_-6}" height="58" rx="14" fill="#16202e" fill-opacity=".86" stroke="{rc}" stroke-width="3"/><path d="M{W_/2-9} 60L{W_/2} 73L{W_/2+9} 60Z" fill="{rc}"/>')
        g.add(f'<text x="{22}" y="47" font-family="Noto Sans CJK SC" font-weight="900" font-size="44" fill="{c}">{n}</text>')
        if r: g.add(f'<circle cx="{22+w1+13}" cy="32" r="4" fill="{rc}"/><text x="{22+w1+26}" y="46" font-family="Noto Sans CJK SC" font-weight="900" font-size="40" fill="{rc}">{r}</text>')
    return W_,d
def mingpai(c,who,x,z,y,h=1.75,dx=0.): # h 头顶离脚多高
    if who not in MING and not who.startswith('hz'): return
    X,Y=kit.proj(c.cam,x+dx,y+h,z);
    if not -30<X<1950: return
    dist=math.hypot(x-c.cam[0],z-c.cam[2]); q=min(1.,max(.66,5.2/dist)); W_,d=pai_(who); im=kit.pic(('pai2',who,round(q,2)),W_,76,d,q); a,b=im.shape[1],im.shape[0]; c.post(lambda V:kit.ov(V,im,min(1910-a,max(10,X-a/2)),max(10,Y-b-6)))

# ================= 斗气：斗破那边的气场，样子跟韩立的灵气分开 =================
# 大斗师=斗气绕身成风（萧炎是青焰）；斗王=斗气化翼；斗宗=不长翅膀，踏空，四周空间荡波纹
QC.update({11:('#f0ffff','#63c3cf',2.5,2.0,.8),12:('#eafff0','#1fa878',2.6,2.1,.88),13:('#ffffff','#8fb6cc',2.2,1.8,.6),14:('#eaffff','#1b8fa4',4.6,3.8,.88)})
def yi_(g): # 一对斗气翅膀
    for sd in (-1,1):
        for lay in (0,1):
            for i in range(7):
                t=-.98+i*.27; L_=(292-i*23)*(1 if lay==0 else .62); w=(25-i*1.2)*(1 if lay==0 else .8); u=np.array([math.cos(t),math.sin(t)]); v=np.array([-u[1],u[0]]); o=np.array([18.+i*3,212.+i*9])
                P=cr([o-v*w*.3,o+u*L_*.45-v*w,o+u*L_*.85-v*w*.55+v*14,(*(o+u*L_+v*30),1),o+u*L_*.75+v*w*.8+v*8,o+u*L_*.35+v*w*.7],6,True); P=np.array([[320+sd*p[0],p[1]] for p in P])
                g.fill(P,'#7fc0dc' if lay==0 else '#eefcff',.62 if lay==0 else .7); g.ln(np.vstack([P,P[:1]]),2.6,'#3f7f9c' if lay==0 else '#bfe8f4',.85,.2,.2)
def douqi(c,who,x,z,y=TE,k=1.,yi=True):
    n={'nl':11,'xy':12,'zl':13,'ys':14}[who[:2]]; a,b,H_,W_,op=QC[n]; H_*=k; W_*=k; B=lambda t,x_,z_,w_,h_,y_,**o:c.w.bill(t,x_,z_,w_,h_,c.cam,y=y_,fl=36,out=c.out,L=(1.05,0),**o); sw=1+.05*math.sin(c.t*9+n)
    B(bake(f'yl_dq{n}',400,570,yan_(n),1.5,n),x,z+.34,W_,H_*sw,y-.08,op=op)
    if n==13 and yi: B(bake('yl_yi',640,420,yi_,1.7,3),x,z+.20,3.3*k,3.3*k*420/640*(1+.06*math.sin(c.t*6)),y+.18,op=.95)
    def f(F,J):
        col=tuple(hx(mix(a,b,.25))[::-1]); deep=tuple(hx(b)[::-1]); kk=J(x,y,z)[1]
        if n in (11,12) and yi: # 一圈圈绕着身子的风，头那一截让开
            for h,R,ph in ((.12,.66,.2),(.40,.58,1.5),(.66,.64,2.9)):
                C=[J(x+R*math.cos(t),y+h+.10*(t-ph)/4,z-.12+.5*R*math.sin(t))[0] for t in np.linspace(ph+c.t*4,ph+c.t*4+4.4,40)]; F.rib(C,kk*.060,deep,.75,False,ta=.5,tb=.4); F.rib(C,kk*.024,col,.95,False,ta=.5,tb=.4)
        if n==14: # 斗宗：空间一圈圈荡开，脚下踩着波纹
            for j in range(4 if yi else 0):
                R=(1.18+.46*j)*max(k,.8); th=np.linspace(.35,2.79,50) if j%2 else np.linspace(-.5,3.64,60)
                C=[J(x+R*(1+.035*math.sin(t*9+j*2))*math.cos(t),y+.95+R*(1+.035*math.sin(t*9+j*2))*math.sin(t),z+.3)[0] for t in th]; F.rib(C,kk*(.050-.007*j),deep,.75-.13*j,False,ta=.3,tb=.3); F.rib(C,kk*.018,(255,255,240),.9-.15*j,False,ta=.3,tb=.3)
            for j in range(3): R=(.6+.42*j)*k; C=[J(x+R*math.cos(t),y-.03,z+.5*R*math.sin(t))[0] for t in np.linspace(0,6.283,50)]; F.rib(C,kk*(.045-.008*j),deep,.85-.18*j,False,ta=.02,tb=.02); F.rib(C,kk*.018,col,.95-.2*j,False,ta=.02,tb=.02)
    c.F(f)
