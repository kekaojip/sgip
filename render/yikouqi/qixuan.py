# -*- coding: utf-8 -*-
"""七玄门这一段的人物、道具、场景。镜头文件里 from qixuan import *（里面已经带上 fanren）"""
from fanren import *
from sets import table,house
from sets2 import herbs,t_lattice,t_bamboo
import sets2,sets3,sets6,people,os
_n=people._n
# ================= 人物 =================
def _sh(P,O,ink): P('M-10 27.5L10.6 28L10.8 33L-9.6 33Z','#d8352c',ink,1.1); P('M-6 28l3 4.6M0 28l3 4.8M6 28l2.6 4.6',None,'#8f1f1c',1.1); O(-9,31,3.4,3.4,'#e8483a',ink,1); P('M-10 34q-5 5 -3 10M-8 34q0 6 4 8',None,'#d8352c',1.9)
def hong_(item=None): # 手腕上小妹编的红绳；item 是手里另外拿的东西
    def f(P,O,ink,G,E): _sh(P,O,ink); item and item(P,O,ink,G,E)
    return _n(f,'hong_'+(item.__name__ if item else ''))
def _pi(P,O,ink): P('M-15 -98L3 -88L17 -98',None,'#5a3d28',2.2); P('M-4 -90Q3 -93 10 -90Q18 -79 12 -72Q3 -68 -5 -72Q-10 -80 -4 -90Z','#a8703c',ink,1.7); P('M-4 -87Q4 -84 10 -87',None,'#5a3420',1.7); P('M0 -78l2 3M5 -78l2 3',None,'#e0b88a',1.2)
def pidai(P,O,ink,G,E): _pi(P,O,ink)
def lijiaf(P,O,ink,G,E): baodai(P,O,ink,G,E); _pi(P,O,ink)
def cumei(P,O,ink,G,E): P('M-14 -9Q-6 -15 4 -10M19 -10Q28 -15 37 -8',None,'#2b2523',6)
def toudai(P,O,ink,G,E): P('M-39 -14Q-30 -30 0 -31Q28 -30 40 -17L40 -8Q26 -21 0 -21Q-28 -20 -40 -5Z','#e8892c',ink,1.8); P('M-38 -10Q-54 -16 -60 -6Q-50 -2 -40 -4M-40 -6Q-54 2 -52 14Q-42 8 -37 -2Z','#e8892c',ink,1.8); P('M-30 -21Q0 -31 34 -19',None,'#f8bd74',1.4)
def tief(P,O,ink,G,E): toudai(P,O,ink,G,E); cumei(P,O,ink,G,E); [O(x,y,1.4,1.2,'#b9805c') for x,y in ((-20,9),(-15,12),(-23,13),(32,9),(36,12))]
def tief2(P,O,ink,G,E): # 魂没了：木着眼，头带破了
    O(1,1,39.5,38.5,'#7f9a94',op=.30); toudai(P,O,ink,G,E); cumei(P,O,ink,G,E); P('M10 -31l3 6l4 -5',None,ink,1.6); [O(x,y,1.4,1.2,'#8a6a56') for x,y in ((-20,9),(-15,12),(-23,13),(32,9),(36,12))]; P('M-10 13q7 3 13 0M20 13q6 3 13 0',None,'#7d8a86',1.5)
def moface(P,O,ink,G,E): # 墨大夫：焦黄脸、白发披肩、两道垂眉、瘦下去的腮
    O(1,1,39.5,38.5,'#d2a03a',op=.26); P('M-14 -8Q-6 -14 4 -7M19 -7Q28 -14 37 -6',None,'#efeadb',4.6); P('M-14 -8Q-6 -14 4 -7M19 -7Q28 -14 37 -6',None,'#8a8474',1.2); P('M-10 13q6 4 12 1M21 14q6 3 12 -1M-22 16q3 9 9 13M37 15q-1 8 -6 13',None,'#a27a3c',1.5)
    P('M-38 -10Q-54 14 -50 48Q-47 66 -54 78Q-36 72 -33 48Q-34 24 -30 6Z','#e6e2d4',ink,2); P('M-44 14Q-46 36 -43 58M-38 8Q-40 30 -38 50',None,'#aaa593',1.3); P('M37 -14Q49 10 46 40Q45 56 50 68Q38 62 36 42Q40 18 35 0Z','#e6e2d4',ink,2); P('M42 10Q43 28 41 46',None,'#aaa593',1.3)
def moback(P,O,ink,G,E): P('M-34 -150Q-58 -120 -50 -84Q-46 -64 -52 -50Q-20 -40 6 -46Q36 -42 46 -54Q38 -80 40 -120Z','#d8d3c2',ink,2.2); P('M-40 -110Q-42 -80 -38 -54M-22 -106L-24 -50M20 -100L24 -52',None,'#a49f8d',1.3)
def moyi(P,O,ink,G,E): P('M-20 -97L-6 -70L-9 -41M17 -96L4 -70L8 -41',None,'#8fa08e',2.2)
def douf(P,O,ink,G,E): # 兜帽：脸全在黑影里，只有两点眼白
    O(2,2,42,41,'#23282c',ink,2.4); O(-2,5,3,3.4,'#cfd8d2'); O(25,5,3,3.4,'#cfd8d2'); P('M-52 30Q-64 -40 -18 -57Q8 -64 34 -54Q62 -36 56 30Q50 44 40 42Q46 4 34 -20Q14 -38 -10 -28Q-30 -14 -26 42Q-44 46 -52 30Z','#4a5058',ink,2.8); P('M-44 24Q-50 -34 -12 -56M44 26Q50 -16 30 -44',None,'#7c848c',1.8)
def doup(P,O,ink,G,E): P('M-26 -104Q0 -114 28 -103Q42 -70 45 -22Q30 -14 14 -20Q0 -12 -14 -19Q-30 -13 -42 -22Q-40 -72 -26 -104Z','#4a5058',ink,2.8); P('M-18 -94Q-26 -60 -26 -22M2 -100Q0 -60 2 -20M22 -94Q30 -58 31 -21',None,'#2b3036',2); P('M-22 -96Q-32 -64 -34 -26',None,'#7c848c',2); P('M-10 -100q12 8 24 0',None,'#b9a06a',3)
def doub(P,O,ink,G,E): P('M-26 -104Q-58 -70 -52 -16Q-30 -8 0 -14Q30 -8 54 -18Q54 -70 26 -104Z','#383d44',ink,2.8)
def posui(P,O,ink,G,E): P('M-24 -96Q-46 -90 -44 -60Q-40 -40 -30 -30L-24 -48L-18 -36Z','#4a5058',ink,2); P('M-10 -88L14 -52M-14 -66L-2 -48',None,'#6b5238',2)
def mawei_(P,O,ink,G,E): P('M-14 -180Q-52 -188 -64 -150Q-70 -122 -58 -98Q-50 -118 -46 -134Q-40 -152 -20 -164Z','#26282c',ink,2.2); P('M-24 -178Q-50 -174 -56 -142',None,'#7d868a',1.6); P('M-27 -183h18v9h-18Z','#c8372c',ink,1.4)
def lidao(P,O,ink,G,E): mawei_(P,O,ink,G,E); P('M-16 -74L-58 -30L-51 -24L-10 -66Z','#3a2b26',ink,2); P('M-46 -42l7 7',None,'#d8b56c',3.4); P('M-14 -76L2 -92',None,ink,8); P('M-14 -76L2 -92',None,'#b8372c',5)
def limei(P,O,ink,G,E): P('M-13 -12L4 -7M19 -7L36 -12',None,'#26282c',4)
def dizif(P,O,ink,G,E): P('M-20 -97L-1 -66L18 -97',None,'#f0ead8',4); P('M4 -92h9v9h-9Z','#f0ead8',ink,1.2); P('M6 -89h5M6 -86h5',None,'#3b5a58',1.2)
cs('hlj','#3f7390','#6fa2b8','#7a4a32','#30383e','#d8472f',faceExtra=hongsheng,back=bao,front=lijiaf)
cs('hlq','#3f7390','#6fa2b8','#7a4a32','#30383e','#d8472f',faceExtra=hongsheng,front=pidai)
cs('hlz','#31607e','#5b8ea8','#5e3a28','#30383e','#d8472f',faceExtra=hongsheng,front=pidai)
cs('ztie','#8a6238','#b98d5a','#4a3526','#2e2a28','#e8892c',faceExtra=tief)
cs('ztie2','#5f5648','#857b69','#3b3029','#2e2a28','#e8892c',faceExtra=tief2,front=posui)
cs('tienu','#3f454c','#555c64','#2b3036','#23282c','#2b3036',faceExtra=douf,back=doub,over=doup)
cs('mo2','#33443c','#5a6e62','#1f2b27','#e4e0d2','#33443c',faceExtra=moface,back=moback,front=moyi)
cs('lfy','#3a3f4a','#6a7180','#b8372c','#26282c','#c8372c',faceExtra=limei,back=lidao)
for i,(a,b,t) in enumerate((('#5f7f86','#93b0b2','#3b5a58'),('#5f7f86','#93b0b2','#c9a24a'))): cs(f'qx{i}',a,b,'#2f4644','#2b2f33',t,front=dizif)
for i,(a,b,t) in enumerate((('#a8794a','#cda271','#6b4a2e'),('#7f8f5a','#a9b783','#4f5a36'),('#a86a62','#cf978c','#6b3a34'),('#7a7490','#a59fba','#4a4460'),('#b59a52','#d8c084','#6b5526'))): cs(f'tong{i}',a,b,t,['#30302e','#3a322c'][i%2],t)
TALL,JU=1.09,1.36 # 墨大夫瘦高，铁奴是巨汉
# ================= 手里的东西 =================
def pingni(P,O,ink,G,E): P('M-3 30h9v9q9 4 9 14q0 10 -13 10t-13 -10q0 -10 8 -14Z','#8a6f4c',ink,1.8); P('M-4 26h11v6h-11Z','#7a5f40',ink,1.4); P('M-6 48q4 5 9 3M4 44q5 2 6 8',None,'#4fae7c',2.6)
def pinglv(P,O,ink,G,E): O(1,48,24,24,'#c8ffd8',op=.28); P('M-3 30h9v9q9 4 9 14q0 10 -13 10t-13 -10q0 -10 8 -14Z','#43a873',ink,1.8); P('M-4 25h11v7h-11Z','#2f7f58',ink,1.4); P('M-7 54q0 5 5 6',None,'#d2f8dd',2.2); P('M4 44q-5 4 0 9q5 -4 0 -9M4 53v5',None,'#cfe89a',1.4)
def pingz(P,O,ink,G,E): G('rotate(72 1 47)'); pinglv(P,O,ink,G,E); E() # 胳膊平举时瓶口朝上
def pingn2(P,O,ink,G,E): G('rotate(72 1 47)'); pingni(P,O,ink,G,E); E()
def pingd(P,O,ink,G,E): G('rotate(205 1 47)'); pinglv(P,O,ink,G,E); E() # 往外倒
def wanzi(P,O,ink,G,E): P('M-4 40Q-12 30 -3 24Q6 18 0 8M10 42Q18 34 11 26',None,'#8a5aa8',2.6,.85); O(4,55,9,9,'#5a3470',ink,1.9); O(1,52,2.6,2.2,'#d0a4e4')
def xinz(P,O,ink,G,E): # 信：几行字，底下画了个扎橙头带往远处走的小人
    G('rotate(82 4 58)'); P('M-26 28L26 22L33 84L-19 91Z','#f8efd6',ink,2); [P(f'M{-15+i*9} 34L{-12+i*9} 54',None,'#4a3f34',2.2) for i in range(4)]; O(5,65,7,7,'#fffdf4',ink,1.5); P('M-2 62.5L12 61',None,'#e8892c',3.4); P('M-2 62.5l-6 -2M-2 62.5l-6 3',None,'#e8892c',2); P('M5 72L6 79M6 79l-4 6M6 79l5 5',None,ink,1.8); P('M14 80q6 -2 11 -6',None,'#8a7a5c',1.6); E()
def duanjian(P,O,ink,G,E): jian(-80)(P,O,ink,G,E)
def yao1(P,O,ink,G,E): O(3,53,5,5,'#7fc48a',ink,1.6); O(1.4,51,1.5,1.3,'#e6ffe6')
def doupn(P,O,ink,G,E): P('M-8 40Q2 36 12 41Q34 56 32 92Q22 86 14 94Q4 86 -6 94Q-14 86 -20 90Q-22 62 -8 40Z','#4a5058',ink,2.4); P('M-2 46Q-9 68 -8 86M6 46Q15 66 14 86',None,'#2b3036',1.8)
def ping_(ni): # 小瓶立着：细颈圆肚
    def d(g):
        c1,c2=('#a58a62','#6b5334') if ni else ('#8fe0b0','#2f8a5c'); g.shp(cr([[33,34,1],[47,34,1],[48,50],[66,66],[70,90],[58,110],[40,114],[22,110],[10,90],[14,66],[32,50]],4,True),g.lg([(0,c1),(1,c2)],10,0,70,0),2.6,'#33282b',lambda:([g.fill(cr([[40+x,y,1],[40+x+9,y+9],[40+x,y+24,1],[40+x-9,y+9]],3,True),'#d8f8b8' if not ni else '#4fae7c',.8) for x,y in ((-10,66),(12,72))],ni and [g.fill(El(x,y,a,a*.6),'#57422a',.8) for x,y,a in ((22,98,13),(52,60,10),(60,96,12),(34,54,7))]))
        g.shp(R4(29,18,51,36),'#2f7f58' if not ni else '#7a5f40',2.4,'#33282b'); g.fill(cr([[20,72],[17,88],[24,102],[22,86]],3,True),'#ffffff',.55)
    return d
def tdai(g): g.shp(cr([[6,30],[40,10],[90,14],[126,30],[118,46],[88,32],[42,30],[16,46]],4,True),'#e8892c',2.2,'#33282b'); g.shp(cr([[120,30],[150,18],[156,34],[126,42]],3,True),'#e8892c',2,'#33282b')
# ================= 贴图 =================
def yanb(g): # 崖壁 12×12 米，左右上下能接
    W_=H_=12*U; q=np.random.RandomState(5); g.fill(rect(W_,H_),g.lg([(0,'#bdb49c'),(.5,'#a9a48f'),(1,'#bdb49c')],0,0,W_,0))
    for k in range(9): # 大块竖棱
        x=W_*(k+.5)/9+q.normal(0,24); a=W_/9*q.uniform(.55,.95); L=[[x-a*.5+q.normal(0,16),y] for y in np.linspace(-10,H_+10,14)]; R_e=[[x+a*.5+q.normal(0,16),y] for y in np.linspace(H_+10,-10,14)]; g.fill(cr(L+R_e,14,True),['#cbc2a8','#b5ae98','#9c9a88','#c2b89a'][k%4],.75,2); g.fill(cr([[p[0]+a*.72,p[1]] for p in L]+R_e,14,True),'#6f776f',.42,4); g.ln(cr(L,10),5,'#4c5552',.85,0,0,.5); g.ln(cr([[p[0]+9,p[1]] for p in L],10),3.5,'#efe6c8',.55,0,0,.4)
    for _ in range(190):
        x,y=q.uniform(0,W_),q.uniform(0,H_); l=q.uniform(40,210); d=q.normal(0,.25); P=cr([[x,y],[x+l*d+q.normal(0,8),y+l*.35],[x+l*d*1.4+q.normal(0,10),y+l*.7],[x+l*d*1.2,y+l]],6); g.ln(P,q.uniform(1.6,4.4),'#4c5552',q.uniform(.5,.95),.2,.5,.6); g.ln(P+[4,1],1.6,'#efe6c8',.5,.2,.5,.3)
    for _ in range(70): x,y=q.uniform(0,W_),q.uniform(0,H_); a=q.uniform(40,120); g.ln(cr([[x,y],[x+a*.5,y-9],[x+a,y+3],[x+a+16,y+q.uniform(10,34)]],5),q.uniform(2,4),'#4c5552',.8,.1,.4,.5); g.fill(cr([[x,y+2],[x+a*.5,y-6],[x+a,y+5],[x+a*.9,y+22],[x+a*.3,y+16]],5,True),'#6f776f',.35,3)
    for _ in range(34):
        x,y=q.uniform(20,W_-20),q.uniform(20,H_-20); a=q.uniform(24,80); g.fill(np.array([[x+a*math.cos(t),y+a*.4*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#6f9460','#87a56a'][q.randint(2)],.45,7); [g.ln(cr([[x+u*a,y],[x+u*a+q.normal(0,5),y+q.uniform(12,34)]],3),2,['#5f8a55','#8fae6a'][q.randint(2)],.9,0,.5) for u in np.linspace(-.8,.8,9)]
def shengzi(g): # 麻绳，一尺多一个拳头大的结；1 米一段能接
    for y in (0,95):
        g.shp(np.array([[33.,y+30],[33,y+97],[47,y+97],[47,y+30]]),'#c9a56a',1.6,'#54391f'); [g.ln(cr([[34,y+32+i*9],[40,y+38+i*9],[46,y+36+i*9]],2),1.7,'#7a5630',.95,.1,.1) for i in range(8)]
        g.shp(cr([[40,y+2],[56,y+8],[59,y+20],[50,y+32],[40,y+34],[29,y+31],[22,y+19],[26,y+7]],3,True),'#d9b67a',2.2,'#54391f'); [g.ln(cr(p,3),2.2,'#7a5630',.95,.1,.1) for p in ([[25,y+12],[38,y+16],[52,y+30]],[[30,y+6],[46,y+12],[57,y+22]],[[24,y+22],[34,y+26],[42,y+33]])]
def t_tu(): # 药圃的土
    def d(g):
        q=np.random.RandomState(3); g.fill(rect(3*U,2.2*U),'#8a6a4a'); [g.fill(np.array([[x+a*math.cos(t),y+a*.5*math.sin(t)] for t in np.linspace(0,6.28,12)]),['#6f5238','#a5825c','#7d5f42'][i%3],.5,3) for i,(x,y,a) in enumerate(zip(q.uniform(0,3*U,90),q.uniform(0,2.2*U,90),q.uniform(8,34,90)))]; [g.ln(cr([[0,y],[U,y+6],[2*U,y-4],[3*U,y+3]],5),3.4,'#553c28',.8,0,0) for y in np.linspace(30,2.2*U-30,7)]
    return bake('qx_tu',3*U,2.2*U,d,1.1)
def zhu_(g): # 一丛竹子 3.4×8 米
    W_,H_=3.4*U,8*U; q=np.random.RandomState(4)
    for k in range(9):
        x=W_*(.16+.68*(k*.37%1)); b=q.normal(0,60); w=q.uniform(13,20); top=q.uniform(30,300); f=lambda t:np.array([x+b*(t**2),H_-(H_-top)*t]); c=['#7fa65a','#94b566','#6a9350'][k%3]; n=13
        A=[f(t)+[-w/2*(1-.5*t),0] for t in np.linspace(0,1,24)]; B=[f(t)+[w/2*(1-.5*t),0] for t in np.linspace(1,0,24)]; g.shp(np.array(A+B),g.lg([(0,mix(c,'#f4f6c8',.4)),(1,mix(c,'#2c4a34',.35))],x-w,0,x+w,0),2,'#2f4a35'); [g.ln(np.array([f(i/n)+[-w*.6,0],f(i/n)+[w*.6,0]]),3,'#2f4a35',.9,0,0) for i in range(1,n)]
        for i in range(5,n+1):
            for s in (-1,1):
                p=f(i/n); e=p+[s*q.uniform(50,120),q.uniform(-70,10)]; g.ln(np.array([p,e]),2,'#4f7548',.9,0,.3)
                for j in range(8): o=p+(e-p)*q.uniform(.3,1.05); a=q.uniform(.1,1.35); l=q.uniform(34,64); d=np.array([s*math.cos(a),math.sin(a)]); m=np.array([-d[1],d[0]]); g.shp(cr([[*o,1],[*(o+d*l*.4+m*6)],[*(o+d*l),1],[*(o+d*l*.4-m*6)]],3,True),['#7fae5c','#9cc26e','#5f8f50','#b4cc7c'][q.randint(4)],1,'#2f4a35')
def luoye(g,X,Z,x0,x1,z0,z1,n,seed=1): # 落叶铺地
    q=np.random.RandomState(seed)
    for _ in range(n): x,z=q.uniform(x0,x1),q.uniform(z0,z1); mleaf(g,X(x),Z(z),q.uniform(9,17),q.uniform(0,6.28),YL[q.randint(len(YL))] if q.rand()<.75 else ['#b8562e','#cf6f38'][q.randint(2)],'#7a4420')
def shu_(g): # 一架书
    q=np.random.RandomState(8); W_,H_=1.7*U,2.3*U; g.fill(rect(W_,H_),'#4a3328')
    for j in range(5):
        y=H_*(.2+.19*j); x=12
        while x<W_-22:
            if q.rand()<.22: a=q.uniform(40,66); [g.shp(R4(x,y-9-i*10,x+a,y-i*10),['#e6dabb','#5d7a80','#8f5a48','#b99a5a'][q.randint(4)],1.3,'#2c1d16') for i in range(q.randint(2,5))]; x+=a+5
            else: b=q.uniform(8,15); h=q.uniform(42,60); g.shp(R4(x,y-h,x+b,y),['#5d7a80','#8f5a48','#b99a5a','#6f7a52','#4b5a70','#a88a60'][q.randint(6)],1.3,'#2c1d16'); g.fill(R4(x+2,y-h+7,x+b-2,y-h+20),'#efe4c6'); x+=b+1
        g.fill(R4(5,y,W_-5,y+10),'#a5774c'); g.ln(np.array([[5.,y+10],[W_-5,y+10]]),1.8,'#2c1d16',1,0,0)
    g.ln(np.array([[4.,4],[W_-4,4],[W_-4,H_-4],[4,H_-4],[4,4]]),8,'#7d5038',1,0,0,0)
def yiz(g): # 太师椅
    c='#7a4632'; [g.shp(R4(x,150,x+13,300),c,2.2,'#2c1d16') for x in (24,163)]; g.shp(R4(30,18,170,160),'#8d553b',2.6,'#2c1d16'); g.shp(R4(48,34,152,140),'#a96b48',1.8,'#2c1d16'); cloudscroll(g,100,86,30,'#5a2f22',2.6); g.shp(cr([[20,24,1],[100,2],[180,24,1],[174,36,1],[100,16],[26,36,1]],4,True),c,2.4,'#2c1d16'); g.shp(R4(14,186,186,206),'#99603f',2.4,'#2c1d16'); g.shp(R4(8,130,34,142),c,2,'#2c1d16'); g.shp(R4(166,130,192,142),c,2,'#2c1d16'); g.shp(R4(12,140,24,190),c,2,'#2c1d16'); g.shp(R4(176,140,188,190),c,2,'#2c1d16'); g.shp(R4(30,262,170,274),c,1.8,'#2c1d16')
def dacao(g): # 一夜长大的药草：一人高，开紫花
    for s,h in ((-1.3,130),(-.6,60),(0,16),(.6,50),(1.3,120)):
        C=cr([[150,420],[150+s*30,300],[150+s*62,h]],6); g.ln(C,9,'#2f5a38',1,0,.35); g.ln(C-[2,0],4.5,'#7fbf6a',1,0,.35)
        for k in range(3,len(C),max(4,len(C)//8)):
            for d in (-1,1): p=C[k]; a=d*1.0-math.pi/2+s*.2; l=56-k*.35; e=p+[l*math.cos(a+d*.5),l*math.sin(a+d*.5)*.7+8]; m=(p+e)/2; n=np.array([-(e-p)[1],(e-p)[0]])*.22; g.shp(cr([[*p,1],[*(m+n)],[*e,1],[*(m-n)]],3,True),['#6fb45c','#8fcf72','#559a50'][k%3],1.8,'#234a30'); g.ln(np.array([p,e]),1.3,'#d6f0b0',.8,.1,.3)
        x,y=C[-1]; [g.shp(cr([[x,y,1],[x+22*math.cos(t)-8*math.sin(t),y+22*math.sin(t)+8*math.cos(t)],[x+34*math.cos(t),y+34*math.sin(t),1],[x+22*math.cos(t)+8*math.sin(t),y+22*math.sin(t)-8*math.cos(t)]],3,True),'#a878d0' if i%2 else '#c49be6',1.8,'#4a2a66') for i,t in enumerate(np.arange(0,6.2,.785))]; g.shp(El(x,y,9,9),'#f6d868',1.6,'#7a5010')
def xiaocao(g): [g.shp(cr([[40,60,1],[40+s*8-5,42],[40+s*20,26+abs(s)*8,1],[40+s*8+6,44]],3,True),c,1.5,'#2f4a35') for s,c in ((-1,'#8fb566'),(1,'#7fa65a'),(0,'#a6c878'))]
def qiu(c1,c2,c3,f): # 元神光球，里头一张脸
    def d(g):
        g.fill(El(120,120,112,112),g.rg([(0,c1),(.45,c2),(.75,c2,.55),(1,c2,0)],120,120,112)); g.shp(cr([[120,58],[164,70],[184,112],[172,158],[136,182],[92,176],[60,144],[58,98],[82,68]],4,True),g.rg([(0,'#ffffff'),(.55,c1),(1,c2)],112,104,72),3,c3); f(g)
    return d
def f_mo(g): [g.shp(El(x,116,9,12),'#fffdf0',2.4,'#5a3a10') for x in (100,142)]; [g.fill(El(x,118,4,5),'#33282b') for x in (100,142)]; g.ln(cr([[84,92],[98,86],[110,96]],3),6,'#f7f2e2',1,.1,.1); g.ln(cr([[132,96],[144,86],[158,92]],3),6,'#f7f2e2',1,.1,.1); g.shp(El(121,148,12,14),'#5a3a10',2,'#33282b')
def f_yu(g): [g.fill(El(x,116,6,10),'#1f3a2a') for x in (100,142)]; g.ln(cr([[86,100],[100,96],[110,103]],3),4,'#1f3a2a',1,.1,.1); g.ln(cr([[132,103],[142,96],[156,100]],3),4,'#1f3a2a',1,.1,.1); g.shp(El(121,146,8,8),'#1f3a2a',1.5,'#1f3a2a'); g.shp(cr([[172,70],[186,92],[172,104],[162,90]],3,True),'#d8fff0',2,'#3f8a6a')
def shimen(g): # 石门破了一个大豁口
    W_,H_=1.5*U,2.2*U; g.fill(rect(W_,H_),'#2a2a2c'); P=cr([[0,0,1],[W_,0,1],[W_,H_*.30,1],[W_*.8,H_*.36,1],[W_*.72,H_*.24,1],[W_*.5,H_*.33,1],[W_*.36,H_*.2,1],[W_*.2,H_*.42,1],[W_*.26,H_*.62,1],[W_*.12,H_*.8,1],[W_*.18,H_,1],[0,H_,1]],4,True); g.shp(P,'#a39c88',3,'#3a3c38'); [g.ln(cr([[W_*a,H_*b],[W_*(a+.05),H_*(b+.07)],[W_*(a+.02),H_*(b+.13)]],3),2,'#3a3c38',.8,.1,.4) for a,b in ((.1,.1),(.4,.05),(.7,.08),(.06,.5),(.08,.66))]
def suishi(g): q=np.random.RandomState(2); [rock(g,40+i*34,86-(i%3)*6,q.uniform(18,34),q.uniform(20,44),['#a9a48f','#bdb49c','#96937f'][i%3],i+3) for i in range(7)]
def beizi(g): g.fill(R4(0,0,200,60),'#4f6e75'); g.shp(R4(3,3,197,57),'#5f7f86',2.4,'#26302f',lambda:[g.ln(cr([[x,4],[x+6,30],[x,56]],3),1.5,'#33484a',.7,.1,.1) for x in range(18,196,22)]); g.fill(R4(5,5,195,14),'#a9c2c0',.8)
def wuq(S): # 这一段的小件
    if 'zhu' in S: return S
    herbs(S); sets3.hlthings(S); b=lambda k,w,h,f,W,H,sc=2: S.__setitem__(k,(bake('qx_'+k,w,h,f,sc),W,H))
    b('zhu',3.4*U,8*U,zhu_,3.4,8.,1.1); b('yizi',200,304,yiz,.95,1.44); b('dacao',300,430,dacao,1.45,2.08,2); b('miao',80,64,xiaocao,.26,.21,3); b('mohun',240,240,qiu('#fff0a0','#f2b632','#a8701c',f_mo),.92,.92); b('yuhun',240,240,qiu('#d8ffe0','#52c98a','#2f7f58',f_yu),.62,.62); b('sui',280,110,suishi,1.6,.63); b('xin',60,44,lambda g:(g.shp(np.array([[4,10],[50,4],[57,34],[9,41]],float),'#fbf3dc',2,'#3a2c1c'),[g.ln(np.array([[14.+i*9,13-i],[17+i*9,34-i]]),2,'#4a3f34',.9,.1,.2) for i in range(4)]),.30,.22,4)
    b('niping',80,120,ping_(1),.17,.255,4); b('lvping',80,120,ping_(0),.17,.255,4); b('dplou',220,70,lambda g:(g.shp(cr([[6,62,1],[20,30],[60,16],[96,26],[130,8],[176,24],[214,62,1],[110,68]],5,True),'#4a5058',2.6,'#33282b'),[g.ln(cr([[x,24],[x-8,42],[x+4,62]],3),2,'#2b3036',.9,.1,.1) for x in (46,92,140,178)]),.95,.30); b('toudai',160,56,tdai,.55,.19,3); return S
# ================= 场景 LG：炼骨崖 =================
YH=24. # 崖高
def lg_build():
    w=World(sun=(-.55,.70,-.62)); S=wuq(things_(tian7(tian(hxthings())))); turf(w,'#9aa876'); yb=bake('qx_yan',12*U,12*U,yanb,.8)
    def di(g):
        X=lambda x:(x+13)*U*.7; Z=lambda z:(13-z)*U*.7; q=np.random.RandomState(3); g.fill(cr([[X(x),Z(z)] for x,z in ((-13,11),(-7,11.6),(0,12),(7,11.6),(13,11),(13,6.5),(6,5.4),(2.4,2),(1.8,-5),(-1.8,-5),(-2.4,2),(-6,5.4),(-13,6.5))],8,True),'#c9bb95',1,10)
        for _ in range(600): x,z=q.uniform(-12,12),q.uniform(-4,12); a=q.uniform(3,11); g.shp(El(X(x),Z(z),a*1.4,a*.8,9),['#a99f8a','#c5bca4','#8f8674'][q.randint(3)],1.1,'#5a5040')
    w.quad([(-13,0,13),(13,0,13),(13,0,-5),(-13,0,-5)],t_grass('qx_lggr',26*.7,18*.7,1.15,di),fl=2)
    f=lambda x,y:12.+.55*math.sin(x*.62+.6)+.4*math.sin(x*1.7+y*.23)+.35*math.sin(y*.5+x*.3)
    for i in range(-2,2):
        for j in range(2): w.grid(lambda a,b,i=i,j=j:((i+a)*12,YH-(j+b)*12,f((i+a)*12,YH-(j+b)*12)),16,16,yb,uv=lambda a,b,i=i,j=j:(1-a if i%2 else a,1-b if j%2 else b),nz=1)
    tg=t_grass('hill',6,6,1.2,None,('#6f8f62',['#5d7f58','#86a06c','#4f7352','#94a873']))
    for i in range(-4,4): w.grid(lambda a,b,i=i:((i+a)*6,YH+.02+.10*math.sin((i+a)*9),f((i+a)*6,YH)-.12+8*b),10,3,tg,fl=2)
    ro=bake('qx_sheng',80,190,shengzi,1.6)
    for k in range(-6,7):
        x=k*1.7+.15*math.sin(k*3); y=YH+.05
        while y>.1: z=min(f(x,y),f(x,y-1))-.22; w.quad([(x-.21,y,f(x,y)-.24),(x+.21,y,f(x,y)-.24),(x+.21,y-1,f(x,y-1)-.24),(x-.21,y-1,f(x,y-1)-.24)],ro,fl=3,key=-.05); y-=1
        w.cyl(x,f(x,YH)+.9,.12,YH,YH+.55,t_wood('ykpost',.4,2.2,'#8a6644',edge=False),10); w.quad([(x-.21,YH+.12,f(x,YH)+.9),(x+.21,YH+.12,f(x,YH)+.9),(x+.21,YH+.10,f(x,YH)-.24),(x-.21,YH+.10,f(x,YH)-.24)],ro,fl=2)
    return w,S
LGZ=lambda x,y:12.+.55*math.sin(x*.62+.6)+.4*math.sin(x*1.7+y*.23)+.35*math.sin(y*.5+x*.3)-.42 # 贴着崖站的 z
def lg_prop(w,S,cam):
    o=[]; q=np.random.RandomState(2)
    for s in (-1,1):
        for i in range(16): put(w,S,'zhu',s*(3.6+q.uniform(0,8)),q.uniform(-1,8.6),cam,o,q.uniform(.8,1.1))
    for _ in range(170): x,z=q.uniform(-12,12),q.uniform(-3,11); (abs(x)>2.5 and (z<5.6 or z>10.6)) and put(w,S,['tuft','tuft2'][q.randint(2)],x,z,cam,o,q.uniform(.8,1.4),fl=0)
    for x,z,s in ((-5.4,10.4,1.4),(4.7,10.6,1.2),(8.6,10,1.7),(-9.2,9.9,1.8)): put(w,S,'rock',x,z,cam,o,s)
    for x,k,s in ((-9,'pine',.6),(-5.5,'maple',.45),(6.4,'pine',.62),(10,'maple',.5),(14,'pine',.6),(-14,'pine',.7)): t,(a,b)=t_tree(k),TREE[k]; w.bill(t,x,LGZ(x,YH)+4.4,a*s,b*s,cam,y=YH,out=o)
    mountains(w,o); return o
# ================= 场景 SG：神手谷 =================
def sg_build():
    w=World(sun=(-.60,.64,-.46)); S=wuq(things_(tian7(tian(hxthings())))); turf(w,'#93a96e')
    def lu(g):
        X=lambda x:(x+15)*U*.62; Z=lambda z:(24-z)*U*.62; q=np.random.RandomState(3); zz=np.linspace(-6,24,50); g.fill(np.array([[X(.35*math.sin(z*.4)-1.25),Z(z)] for z in zz]+[[X(.35*math.sin(z*.4)+1.25),Z(z)] for z in zz[::-1]]),'#cdbb8c',1,7); g.fill(cr([[X(x),Z(z)] for x,z in ((.4,8.4),(3,9.6),(12,9.6),(12,5.6),(4,5.2),(.6,4.6))],6,True),'#cdbb8c',1,8)
        for _ in range(420): z=q.uniform(-6,23); x=.35*math.sin(z*.4)+q.uniform(-1.2,1.2) if q.rand()<.55 else q.uniform(1,11.6); z=z if x<1.6 else q.uniform(5.7,9.4); a=q.uniform(3,9); g.shp(El(X(x),Z(z),a*1.4,a*.8,9),['#a99f8a','#d8ccaa','#b0a285'][q.randint(3)],1.1,'#6a5f48')
    w.quad([(-15,0,24),(15,0,24),(15,0,-6),(-15,0,-6)],t_grass('qx_sggr',30*.62,30*.62,1.2,lu,('#9fb878',['#84a466','#b9c088','#739658','#a8b872'])),fl=2)
    so=t_tu(); sd=t_slabs('bedge',3,.2,.2,['#a9ab98','#8f9c88'],.5,wm=(.4,.8))
    for j in range(5):
        for i in range(3): x=-3.2-i*3.3; z=5.4+j*2.7; w.box(x-1.45,x+1.45,0,.18,z-.95,z+.95,sd,top=so)
    for a,b,z,d in ((2.6,7.4,10.4,3.4),(8.3,13.2,10.4,3.4),(5.,9.8,17,3.4)): house(w,a,b,z,d,S,front=t_shop_('home'),ye=2.7,yr=4.5)
    gt=t_grass('hill',6,6,1.2,None,('#6f8f62',['#5d7f58','#86a06c','#4f7352','#94a873']))
    for cx,cz,rx_,rz,h in ((-24,22,13,22,12),(25,24,13,22,13),(-9,42,15,10,8),(12,44,16,10,9)): w.grid(lambda a,b:(cx-rx_+2*rx_*a,h*max(0,1-((a*2-1)**2+(b*2-1)**2))**.7-.1,cz+rz-2*rz*b),14,10,gt,fl=2)
    return w,S
def t_shop_(k): from_=__import__('sets').t_shop; return from_('fhome',4.8,3.3,k)
def sg_prop(w,S,cam,big=None):
    o=[]; q=np.random.RandomState(6)
    for j in range(5):
        for i in range(3):
            x=-3.2-i*3.3; z=5.4+j*2.7
            for a in np.arange(-1.2,1.25,.48):
                for b in (-.6,0,.6): put(w,S,'miao' if i+j==0 else 'h'+'abcd'[(i+j*2)%4],x+a+q.uniform(-.06,.06),z+b,cam,o,q.uniform(.75,1.05),y=.16,fl=0) # 最前那块只种小苗，好跟催熟的比
    for k,x,z,s in (('pine',-13,9,1.1),('maple',13.6,16,1.05),('pine',1.8,19.5,1.),('pine',-12.5,20,1.2),('maple',-2.6,21.5,1.),('pine',15,8,1.1),('maple',12.4,22,1.1),('pine',-7,23,1.1)): tree(w,k,x,z,cam,o,s)
    for x,z in ((-13.4,14),(-14,6.5),(14.5,12)): put(w,S,'zhu',x,z,cam,o,.9)
    put(w,S,'vat',2.35,9.7,cam,o,.9); put(w,S,'rock',2.6,3.4,cam,o,.7); put(w,S,'rock2',-7.6,3.6,cam,o,.8)
    for _ in range(420): x,z=q.uniform(-14,14),q.uniform(-3,22); (abs(x-.35*math.sin(z*.4))>1.4 and not(x<-1.5 and 4.2<z<17.6) and not(x>1.2 and 5.2<z<14.5)) and put(w,S,['tuft','tuft2','flower'][q.randint(3)],x,z,cam,o,q.uniform(.7,1.3),fl=0)
    mountains(w,o); return o
# ================= 场景 SL：落叶山路 =================
slx=lambda z:1.1*math.sin(z*.22)
def sl_build():
    w=World(sun=(-.62,.60,-.46)); S=wuq(things_(tian7(tian(hxthings())))); turf(w,'#b0a468',('#c69a4e','#a59a5a'))
    def lu(g):
        X=lambda x:(x+11)*U*.72; Z=lambda z:(17-z)*U*.72; q=np.random.RandomState(3); zz=np.linspace(-5,17,60); g.fill(np.array([[X(slx(z)-1.4-.1*math.sin(z*2)),Z(z)] for z in zz]+[[X(slx(z)+1.4+.1*math.sin(z*1.7)),Z(z)] for z in zz[::-1]]),'#bfa074',1,5)
        for _ in range(500): z=q.uniform(-5,17); x=slx(z)+q.uniform(-1.3,1.3); a=q.uniform(3,10); g.shp(El(X(x),Z(z),a*1.3,a*.8,9),['#a3927a','#c8b592','#8f806a'][q.randint(3)],1.1,'#5a4a38')
        luoye(g,X,Z,-11,11,-5,17,5200)
    w.quad([(-11,0,17),(11,0,17),(11,0,-5),(-11,0,-5)],t_grass('qx_slgr',22*.72,22*.72,1.3,lu,('#b3a565',['#a08f52','#c9ac5e','#8f8a50','#c08a44'])),fl=2)
    gt=t_grass('qx_qiuhill',6,6,1.2,lambda g:luoye(g,lambda x:x*U,lambda z:z*U,0,6,0,6,420,5),('#a89a58',['#8f8a4e','#c69a4a','#7f8a4c','#b8853e']))
    for cx,cz,rx_,rz,h in ((-13,12,9,16,5.5),(13.5,14,9,17,6.5),(0,38,18,14,8)): w.grid(lambda a,b:(cx-rx_+2*rx_*a,h*max(0,1-((a*2-1)**2+(b*2-1)**2))**.7-.1,cz+rz-2*rz*b),14,10,gt,fl=2)
    return w,S
def sl_prop(w,S,cam):
    o=[]; q=np.random.RandomState(8)
    for k,x,z,s in (('maple',-4.6,7.2,1.),('maple',4.9,8.6,1.05),('maple',-6.5,12,1.1),('maple',3.6,14,1.),('maple',-2.9,17.5,1.),('pine',7.8,13,1.1),('maple',8.6,20,1.1),('pine',-9,17,1.1),('maple',.8,23,1.),('pine',-13,9,1.)): tree(w,k,x,z,cam,o,s)
    for x,z,s in ((-2.7,6.0,1.),(2.9,5.4,.8),(3.4,10.5,1.3),(-3.6,10.2,1.1)): put(w,S,'rock',x,z,cam,o,s)
    for _ in range(210): x,z=q.uniform(-9,9),q.uniform(-2,16); abs(x-slx(z))>1.5 and put(w,S,['tuft','tuft2'][q.randint(2)],x,z,cam,o,q.uniform(.7,1.2),fl=0,L=(1.05,.1))
    mountains(w,o); return o
# ================= 场景 MW：墨大夫屋里 =================
def mw_build():
    w=World(sun=(-.3,.8,-.4)); S=wuq(things_(tian7(tian(hxthings())))); H=3.3; pl=sets6.plaster('qx_mwpl',9.,3.3,'#b8a686'); sets6.shell(w,4.,-4,7.2,H,t_wood('qx_mwfl',8,11.2,'#8d6a4c',True,planks=16),pl,pl)
    s=bake('qx_shu',1.7*U,2.3*U,shu_,1.5); sd=t_wood('tppost',.18,2.9,'#6d4632')
    for x in (-3.85,-2.1,2.15): w.box(x,x+1.7,0,2.3,6.7,7.15,s,sd,fl=2)
    w.quad([(-.05,2.55,7.16),(1.75,2.55,7.16),(1.75,1.35,7.16),(-.05,1.35,7.16)],t_lattice(),(0,.02,1,.62),fl=38,L=(1.02,0),key=-.05); br=t_wood('beam2',4.6,.3,'#8d5a40',False); [w.box(a,a+4.,H-.3,H,z-.13,z+.13,br,fl=2) for z in (1.4,5.) for a in (-4.,0)]; table(w,-2.55,4.3,1.7,.75,.62,n='qx_mwtab'); return w,S
def mw_prop(w,S,cam):
    o=[]; put(w,S,'ce',-2.9,4.2,cam,o,y=.62,fl=0,key=-.1); put(w,S,'lamp',-2.2,4.3,cam,o,y=.62,fl=0,key=-.1); [put(w,S,'ping',x,4.35,cam,o,y=.62,fl=0,key=-.08) for x in (-3.25,-1.92)]; put(w,S,'hang',3.,5.5,cam,o,y=2.35,fl=0); put(w,S,'hang',-3.3,5.5,cam,o,y=2.35,fl=0); return o
MWL=dict(sets6.IN,amb=(.84,.88,.93),lamps=[(-2.6,1.05,4.6,.16,.32,.50,3.4),(.8,2.0,6.6,.40,.38,.34,3.4)])
# ================= 场景 WU：韩立和张铁的屋子 =================
def wu_build():
    w=World(sun=(-.3,.8,-.4)); S=wuq(things_(tian7(tian(hxthings())))); H=2.9; pl=sets6.plaster('qx_wupl',7.,2.9,'#cdbd9c'); sets6.shell(w,3.4,-4,5.6,H,t_wood('qx_wufl',6.8,9.6,'#a07a50',True,planks=14),pl,pl); wd=t_wood('ykbans',1.2,.36,'#94703f',False,True,3); bz=bake('qx_bei',200,60,beizi,2); xi=t_wood('qx_xi',2.,1.,'#d8c48c',False,True,12)
    for x in (-3.3,1.3): w.box(x,x+2.,0,.45,3.6,4.9,wd,top=xi,fl=2); w.box(x+(.1 if x<0 else 1.35),x+(.65 if x<0 else 1.9),.45,.60,3.9,4.7,t_wood('qx_zhen',.5,.2,'#e6d8b4',False,False),fl=2)
    w.box(1.35,2.55,.46,.62,3.62,4.88,bz,fl=2); w.box(-1.95,-1.4,.46,.76,3.85,4.65,bz,fl=2) # 右边被窝摊着，左边叠得整整齐齐
    w.quad([(-.95,2.2,5.56),(.65,2.2,5.56),(.65,1.15,5.56),(-.95,1.15,5.56)],t_lattice(),(0,.02,1,.62),fl=38,L=(1.05,0),key=-.05); br=t_wood('tpbeam',3.5,.2,'#6d4632',False); [w.box(a,a+3.4,H-.24,H,z-.1,z+.1,br,fl=2) for z in (.8,3.9) for a in (-3.4,0)]; return w,S
WUL=dict(sets6.IN,amb=(.90,.93,.96),lamps=[(-.1,1.7,5.,.42,.42,.40,4.)])
# ================= 场景 SW：石屋里头；SM：石屋门外 =================
def sw_build():
    w=World(sun=(-.3,.8,-.4)); S=wuq(things_(tian7(tian(hxthings())))); H=3.1; ws=t_slabs('qx_swwall',7,3.1,.5,['#8f8a7c','#a09a88','#7f7d72','#96907e'],.06,1.1,(.5,1.)); sets6.shell(w,3.5,-4,6.,H,t_slabs('dffl',9,11.6,.8,['#9f917c','#b3a48c','#8f8270'],0,1.,(.7,1.2)),ws,ws)
    m=t_slabs('qx_men',1.3,2.2,2.2,['#a9a290'],.1,1.4,(1.3,1.4)); w.box(-.72,.72,0,2.25,5.86,5.99,m,fl=2); fr=t_slabs('qx_kuang',.3,2.4,.5,['#b9b29c','#a8a28e'],.05,1.6,(.3,.4)); w.box(-.95,-.72,0,2.45,5.8,6.,fr,fl=2); w.box(.72,.95,0,2.45,5.8,6.,fr,fl=2); w.box(-.95,.95,2.25,2.5,5.8,6.,fr,fl=2)
    for x in (-3.3,3.3): w.box(min(x,x*.9),max(x,x*.9),1.35,1.43,4.3,4.8,fr,fl=2)
    return w,S
def sw_prop(w,S,cam):
    o=[]; [put(w,S,'lamp',x,4.5,cam,o,1.2,y=1.43,fl=0,key=-.1) for x in (-3.12,3.12)]; put(w,S,'lamp',2.5,5.6,cam,o,1.1,fl=0,key=-.1); return o
SWL=dict(sets6.IN,amb=(.80,.80,.84),lamps=[(-3.0,1.8,4.8,.10,.28,.52,2.6),(3.0,1.8,4.8,.10,.28,.52,2.6)])
def sm_build():
    w=World(sun=(-.60,.64,-.46)); S=wuq(things_(tian7(tian(hxthings())))); turf(w,'#93a96e'); w.quad([(-11,0,16),(11,0,16),(11,0,-5),(-11,0,-5)],t_grass('qx_smgr',22*.7,21*.7,1.2,lambda g:g.fill(cr([[11*U*.7+a*U*.7,(16-z)*U*.7] for a,z in ((-1.6,8.6),(1.8,8.6),(3.4,6),(2.6,2),(1.6,-5),(-1.6,-5),(-2.6,2),(-3.2,6))],8,True),'#c2b48c',1,9)),fl=2)
    ws=t_slabs('qx_smwall',6.6,2.9,.5,['#a9a48f','#bdb49c','#96937f','#b0ab95'],.4,1.2,(.5,1.)); z=9.; w.quad([(-3.3,2.9,z),(3.3,2.9,z),(3.3,0,z),(-3.3,0,z)],ws); w.quad([(-3.3,2.9,z+4),(-3.3,2.9,z),(-3.3,0,z),(-3.3,0,z+4)],ws); w.quad([(3.3,2.9,z),(3.3,2.9,z+4),(3.3,0,z+4),(3.3,0,z)],ws); w.box(-3.6,3.6,2.9,3.15,z-.35,z+4.3,t_slabs('step',3.6,.34,.34,['#b4b19c','#c2bda2','#a9ab98'],.5,wm=(.6,1.1)))
    w.quad([(-.85,2.2,z-.03),(.85,2.2,z-.03),(.85,0,z-.03),(-.85,0,z-.03)],bake('qx_pomen',1.5*U,2.2*U,shimen,1.4),key=-.05); return w,S
def sm_prop(w,S,cam):
    o=[]; q=np.random.RandomState(4); put(w,S,'sui',.1,8.4,cam,o,1.); put(w,S,'sui',1.5,7.7,cam,o,.6)
    for k,x,z,s in (('pine',-5.4,10,1.1),('pine',5.8,11,1.1),('maple',-8.,14,1.1),('pine',9,15,1.2),('pine',-2,17,1.2),('maple',3.4,18,1.1),('pine',-11,11,1.1),('pine',12,10,1.1)): tree(w,k,x,z,cam,o,s)
    for _ in range(260): x,z=q.uniform(-10,10),q.uniform(-2,15); (abs(x)>2.9 or z>9.5) and put(w,S,['tuft','tuft2','flower'][q.randint(3)],x,z,cam,o,q.uniform(.8,1.4),fl=0)
    for x,z,s in ((-3.9,8.6,1.2),(4.1,8.4,1.),(5.8,6.5,.8)): put(w,S,'rock',x,z,cam,o,s)
    mountains(w,o); return o
for k,a,b in (('LG',lg_build,lg_prop),('SG',sg_build,sg_prop),('SL',sl_build,sl_prop),('MW',mw_build,mw_prop),('WU',wu_build,lambda w,S,cam:[]),('SW',sw_build,sw_prop),('SM',sm_build,sm_prop)): lib6.SETS6[k]=(a,wind3.grab(b))
