# -*- coding: utf-8 -*-
"""一口气看完韩立 · 离家。场景 JA 韩家门口、LU 村外土路，马车、一家人定妆。
python3 lijia.py one 图.jpg 秒 | grid 图.jpg 起 止 隔 | seg 起帧 止帧 文件"""
import sys
from film import *
import film,kit,kit3,wind3,lib6,people
from kuozhang import *
from parts import *
from sets2 import t_thatch
from cheng import maizi
_n=people._n; INK=people.INK
SEC=10.; CUT=4.4
kit.E_[:]=[CUT,SEC]; kit.SH.clear(); lib6.TOTAL=SEC+.62; lib6.hudof=lambda t:''; lib6.PV[0]=None
lib6.CUES[:]=[(.15,2.15,'韩立十岁那年，三叔来村里接他'),(2.3,4.3,'爹让他老实做人，娘让他吃饱睡好'),(4.7,7.0,'他咬着嘴唇，没让眼泪掉下来'),(7.2,9.8,'马车往青牛镇去，爹娘越来越远')]
# ================= 定妆 =================
def hongsheng(P,O,ink,G,E): P('M-26 -36Q-44 -46 -48 -36Q-46 -27 -28 -33Z','#d8472f',ink,1.7); P('M-26 -34Q-42 -26 -40 -16Q-34 -16 -24 -30Z','#d8472f',ink,1.7); P('M-28 -36Q-38 -39 -43 -36',None,'#f39a78',1.4)
def zui(P,O,ink,G,E): P('M3 25q3.4 -4.6 6.8 -1.7t6.8 -.6t6.4 2.7',None,ink,3); P('M8.4 30.4q4.6 1.7 9 -.2',None,ink,1.7,.6) # 抿紧、发抖的嘴
def cayan(P,O,ink,G,E): hongsheng(P,O,ink,G,E); zui(P,O,ink,G,E); P('M-11 -8L2 -12M21 -12L34 -8',None,ink,3.1)
def diebei(P,O,ink,G,E): P('M-41 -12Q-40 -50 0 -53Q40 -50 41 -12Q22 0 0 1Q-22 0 -41 -12Z','#e6dcc2',ink,2.2); P('M-34 -20Q0 -6 34 -20M-28 -34Q0 -22 28 -34',None,'#b3a583',1.4); P('M-6 -3Q-16 14 -10 30Q-2 22 0 2Q4 20 14 26Q14 8 6 -3Z','#e6dcc2',ink,1.9)
def niangbei(P,O,ink,G,E): P('M-41 -8Q-42 -52 0 -54Q42 -52 41 -8Q22 10 0 22Q-22 10 -41 -8Z','#4f7f8c',ink,2.2); [O(x,y,2.4,2.4,'#f3ead0') for x,y in ((-28,-24),(-12,-36),(8,-40),(26,-26),(-18,-8),(2,-16),(20,-6),(2,6))]; P('M-5 -46q5 5 10 0',None,'#2f5560',1.6)
def weibei(P,O,ink,G,E): P('M-3 -64Q-14 -58 -10 -50Q-4 -54 0 -62Q6 -52 13 -52Q14 -60 4 -64M-2 -62L-7 -42M2 -62L8 -41','#efe5cc',ink,1.6)
def yao(P,O,ink,G,E): # 咬着嘴唇，眼里含着泪
    hongsheng(P,O,ink,G,E)
    for u in (-3,26): P(f'M{u-7} 7.5Q{u} 15.5 {u+7} 7.5Q{u} 11.5 {u-7} 7.5Z','#a9dcea','#5f9fb4',1.1); O(u-1.6,1.4,1.6,2.1,'#ffffff'); O(u+3.6,10,1.5,1.2,'#ffffff')
    P('M-11 -9L2 -14M21 -14L34 -9',None,ink,3.1); zui(P,O,ink,G,E)
def bao(P,O,ink,G,E): # 背上的小包袱
    P('M-22 -96Q-46 -100 -50 -78Q-52 -58 -34 -54Q-20 -54 -16 -66Z','#d9a441',ink,2.2); P('M-44 -84Q-34 -78 -24 -88M-46 -68Q-34 -66 -22 -72',None,'#a87420',1.5); [O(x,y,2.6,2.6,'#fbe6b0') for x,y in ((-38,-90),(-42,-74),(-30,-62),(-29,-79))]
def baodai(P,O,ink,G,E): people.patch(P,O,ink,G,E); P('M-20 -95L16 -66',None,ink,7.4); P('M-20 -95L16 -66',None,'#d9a441',5); P('M-4 -88q8 -6 10 2q8 2 1 8q-8 4 -11 -3Z','#e8bb5e',ink,1.5)
def dieface(P,O,ink,G,E): # 白头巾、短胡茬
    P('M-37 -14Q-36 -50 2 -52Q36 -52 41 -20Q20 -34 2 -33Q-20 -32 -37 -14Z','#e6dcc2',ink,2.2); P('M-30 -26Q0 -48 36 -28M-20 -40Q4 -50 26 -42',None,'#b3a583',1.3); P('M-36 -18Q-52 -20 -54 -8Q-46 -4 -36 -12Z','#e6dcc2',ink,1.8)
    P('M4 29Q14 34 25 28Q25 40 15 45Q5 41 4 29Z','#5a4d42',ink,1.4); P('M9 14.5Q3 15 -1 19M19 14.5Q26 15 30 19',None,'#5a4d42',2.6); P('M-14 9l-6 3M-14 13l-5 4M38 10l3 2',None,'#a98a6a',1.2)
def niangface(P,O,ink,G,E): P('M-40 -8Q-44 -52 0 -54Q38 -54 41 -20Q22 -36 0 -34Q-26 -32 -40 -8Z','#4f7f8c',ink,2.2); [O(x,y,2.3,2.3,'#f3ead0') for x,y in ((-28,-30),(-14,-43),(4,-46),(20,-42),(32,-31),(-2,-38))]; P('M-37 -16Q-56 -14 -58 4Q-46 4 -34 -6Z','#4f7f8c',ink,1.8); P('M-11 9l-4 2M36 9l4 2',None,'#c79a80',1.2)
def weiqun(P,O,ink,G,E): P('M-15 -70L14 -70L21 -37Q0 -30 -21 -37Z','#efe5cc',ink,1.7); P('M-10 -60L-13 -40M2 -60L3 -37M11 -60L15 -40',None,'#c2b48f',1.1); P('M-3 -56h11v9h-11Z','#d98a6a',ink,1.1); [O(x,y,1.7,1.7,'#f3d9c8') for x,y in ((-14,-84),(-4,-78),(6,-86),(-8,-92),(12,-78))]
def bianzi(P,O,ink,G,E): P('M-38 4Q-54 22 -48 46Q-46 58 -52 66',None,ink,9.5); P('M-38 4Q-54 22 -48 46Q-46 58 -52 66',None,'#3a322e',7); P('M-53 58l8 2',None,'#e08a4a',5); P('M-49 14l8 5M-52 26l8 3M-50 38l8 2',None,'#857b72',1.2)
def zhuaji(P,O,ink,G,E): # 小妹两个揪揪
    for x in (-30,30): O(x,-38,14,13,'#3a2f2a',ink,2); P(f'M{x-7} -42Q{x} -48 {x+6} -43',None,'#8d857c',1.2); P(f'M{x-9} -28h17',None,'#e25a4a',4.6)
def heye(P,O,ink,G,E): # 三叔：软帽、小胡子、双下巴
    P('M-36 -18Q-40 -62 2 -64Q42 -64 40 -20Q4 -38 -36 -18Z','#5a2f4a',ink,2.4); P('M-36 -20Q4 -40 40 -22L40 -13Q4 -30 -37 -11Z','#d9ab4a',ink,1.8); O(12,-29,5,5,'#7fc4b0',ink,1.4); P('M-24 -46Q0 -58 26 -48',None,'#93607f',1.6)
    P('M12 15Q4 11 -2 17Q-4 13 -8 13M16 15Q24 11 30 17Q32 13 36 13',None,'#2b2523',3); P('M-6 33Q13 42 32 31',None,'#c9b294',1.7)
def maobei(P,O,ink,G,E): P('M-38 -14Q-40 -62 2 -64Q42 -64 41 -14Q4 -2 -38 -14Z','#5a2f4a',ink,2.4); P('M-39 -18Q2 -4 42 -18L42 -8Q2 6 -39 -8Z','#d9ab4a',ink,1.8)
def duzi(P,O,ink,G,E): # 缎子袍、圆肚子、团花
    P('M-24 -92Q-38 -66 -31 -42Q0 -29 33 -42Q40 -66 22 -92Q0 -102 -24 -92Z','#8f4470',ink,2.4); P('M-22 -88Q-33 -66 -28 -46',None,'#d793b8',2.8,.9); P('M-10 -95Q4 -80 20 -92',None,'#e6c06a',2.6)
    for x,y,q in ((3,-74,8),(-18,-60,6),(23,-60,6)): O(x,y,q,q,'#a95a86','#e6c06a',1.5); P(f'M{x-q*.5} {y}q{q*.5} -{q*.6} {q} 0q-{q*.5} {q*.6} -{q} 0',None,'#e6c06a',1.2)
    P('M-31 -44Q0 -31 33 -44',None,'#e6c06a',2.2); P('M-30 -56Q2 -43 34 -56',None,'#e6c06a',5); O(4,-49.5,4.5,4.5,'#7fc4b0',ink,1.4)
def yangan(P,O,ink,G,E): G('translate(1 46) rotate(-64)'); P('M-2.4 -10h4.6V40h-4.6Z','#6f4a30',ink,1.4); P('M-3.4 -18h6.6v9h-6.6Z','#cfe0cf',ink,1.3); P('M-5 38h10v8q-5 5 -10 0Z','#c9a04a',ink,1.5); P('M2 6q10 4 7 16q-2 7 -9 2Z','#4a5a78',ink,1.4); E()
def bianh(P,O,ink,G,E): G('translate(1 44) rotate(160)'); P('M-1 -10L2 78',None,ink,4.4); P('M-1 -10L2 78',None,'#a8753f',2.4); P('M2 78Q16 96 6 112',None,'#5a4030',1.8); E()
cs('hli','#3f7390','#6fa2b8','#7a4a32','#30383e','#d8472f',faceExtra=hongsheng,back=bao,front=baodai)
cs('hdie','#86684a','#ab8c69','#43352a','#3a332e','#e6dcc2',faceExtra=dieface); cs('hniang','#a8584c','#cd8674','#efe5cc','#37312e','#4f7f8c',faceExtra=niangface,front=weiqun)
cs('hjie','#6f8f5e','#9db98a','#e08a4a','#3a322e','#e08a4a',faceExtra=bianzi); cs('hge','#7a7768','#a3a08e','#4a4034','#353331','#7a7768',front=people.patch); cs('hmei','#e08a72','#f5b9a0','#c8503f','#3a2f2a','#e25a4a',faceExtra=zhuaji)
cs('sanshu','#8f4470','#b56c95','#e6c06a','#2f2a2c','#e6c06a',faceExtra=heye,front=duzi)
KID,MEI=.74,.56 # 十岁一米三，小妹一米
# ================= 贴图 =================
def nitu(g,W_,H_,c='#c9a779',seed=3): # 黄泥墙：抹痕、草筋、裂缝、墙根返潮
    q=np.random.RandomState(seed); g.fill(rect(W_,H_),g.lg([(0,mix(c,'#fff0c8',.22)),(.7,c),(1,mix(c,'#5a4a38',.35))],0,0,0,H_))
    for _ in range(int(W_*H_/9000)): x,y=q.uniform(0,W_),q.uniform(0,H_); a=q.uniform(30,120); g.fill(np.array([[x+a*math.cos(t),y+a*.42*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#b8935f','#dcc096','#a98455','#e3cba4'][q.randint(4)],q.uniform(.2,.4),12)
    for _ in range(int(W_*H_/900)): x,y=q.uniform(0,W_),q.uniform(0,H_); a=q.uniform(0,3.14); l=q.uniform(5,17); g.ln(np.array([[x,y],[x+l*math.cos(a),y+l*math.sin(a)*.6]]),1.3,['#8f6f42','#ead6a6','#7a5c36'][q.randint(3)],q.uniform(.45,.9),.1,.3,0)
    for _ in range(int(W_/70)):
        x,y=q.uniform(0,W_),q.uniform(0,H_*.8); P=[[x,y]]
        for k in range(q.randint(3,7)): P.append([P[-1][0]+q.normal(0,16),P[-1][1]+q.uniform(12,30)])
        g.ln(cr(P,3),1.8,'#6b4f32',.85,.2,.6)
    g.fill(np.array([[x,H_*.86+9*math.sin(x*.021)+6*math.sin(x*.057)] for x in np.linspace(0,W_,60)]+[[W_,H_],[0,H_]]),'#7a6248',.55,3)
def qiang(g): # 韩家前脸：门、窗、掉色的春联
    W_,H_=6.6*U,2.35*U; nitu(g,W_,H_)
    def mu(x0,y0,x1,y1,c,n=5,v=True):
        g.shp(R4(x0,y0,x1,y1),c,2.8,'#33241c'); 
        for i in range(1,n): x=x0+(x1-x0)*i/n; g.ln(np.array([[x,y0+2],[x,y1-2]]) if v else np.array([[x0+2,y0+(y1-y0)*i/n],[x1-2,y0+(y1-y0)*i/n]]),2.2,'#33241c',.85,0,0)
        q=np.random.RandomState(int(x0)); [g.ln(cr([[a,b],[a+q.normal(0,2),b+l/2],[a,b+l]],3),1.1,'#4a3224',.55,.2,.5) for a,b,l in [(q.uniform(x0+4,x1-4),q.uniform(y0+4,y1-40),q.uniform(20,70)) for _ in range(26)]]
    dx=3.75*U; g.shp(R4(dx-14,H_-2.02*U-14,dx+1.05*U+14,H_+4),'#6b4a34',2.8,'#33241c'); g.fill(R4(dx,H_-2.02*U,dx+1.05*U,H_),'#3a2a22'); mu(dx,H_-2.02*U,dx+.50*U,H_,'#8f6a48',4); g.fill(R4(dx+.50*U,H_-2.02*U,dx+1.05*U,H_),g.lg([(0,'#2a201c'),(1,'#54402f')],0,H_-2*U,0,H_))
    g.shp(R4(dx+.93*U,H_-2.02*U,dx+1.05*U,H_),'#7d5a3c',2.2,'#33241c')
    for x in (dx-.27*U,dx+1.13*U): g.shp(cr([[x,H_-1.86*U,1],[x+.145*U,H_-1.87*U,1],[x+.15*U,H_-.62*U,1],[x+.05*U,H_-.60*U],[x-.004*U,H_-.66*U,1]],3,True),'#cc6a52',1.8,'#7a3426'); [g.ln(cr([[x+9+q_[0],y],[x+18+q_[1],y+6],[x+13,y+17]],3),3,'#5a2a22',.6,.1,.4) for y,q_ in [(H_-1.75*U+i*34,(i%3*2,i%2*3)) for i in range(6)]]
    wx=1.35*U; wy=H_-1.62*U; w_=1.15*U; h_=.78*U; g.shp(R4(wx-11,wy-11,wx+w_+11,wy+h_+11),'#7d5a3c',2.8,'#33241c'); g.fill(R4(wx,wy,wx+w_,wy+h_),'#f1e3bd'); g.shp(R4(wx+w_*.58,wy+h_*.5,wx+w_*.8,wy+h_*.82),'#fbf4de',1.2,'#a08a60')
    [g.ln(np.array([[wx+w_*i/6,wy],[wx+w_*i/6,wy+h_]]),5,'#6b4a34',1,0,0) for i in range(1,6)]; [g.ln(np.array([[wx,wy+h_*i/4],[wx+w_,wy+h_*i/4]]),5,'#6b4a34',1,0,0) for i in range(1,4)]
def liba(g): # 树枝篱笆
    q=np.random.RandomState(4); W_,H_=4*U,1.15*U
    for y in (H_*.34,H_*.72): g.ln(cr([[x,y+q.normal(0,3)] for x in np.linspace(0,W_,14)],4),9,'#5a412c',1,0,0); g.ln(cr([[x,y+q.normal(0,2)-1] for x in np.linspace(0,W_,14)],4),5.5,'#a5825a',1,0,0)
    x=8
    while x<W_-6:
        t=q.uniform(4,H_*.17); a=q.normal(0,5); w=q.uniform(7,12); c=['#b08d62','#9a774e','#c2a276','#8a6a45'][q.randint(4)]; P=cr([[x-w/2,H_],[x-w/2+a*.5+q.normal(0,1.5),H_*.5],[x-w/2+a+1,t+6],[x+a,t,1],[x+w/2+a-1,t+7],[x+w/2+a*.5+q.normal(0,1.5),H_*.5],[x+w/2,H_]],3,True); g.shp(P,c,1.9,'#3f2c1f'); g.ln(np.array([[x-w*.16+a*.9,t+14],[x-w*.18,H_-6]]),1.5,'#e2c79a',.6,.1,.2); q.rand()<.3 and g.ln(np.array([[x+a*.6,H_*.42],[x+a*.6+q.choice([-1,1])*15,H_*.42-17]]),3.4,'#7a5c3c',1,0,.6); x+=q.uniform(17,30)
    for x in (W_*.3,W_*.72): [g.ln(cr([[x+k*14,H_*.25+k*3],[x+k*14+10,H_*.36],[x+k*14+3,H_*.48]],3),3,'#d9c08a',1,.1,.1) for k in range(2)]
def chai(g): # 一垛柴
    q=np.random.RandomState(6); W_,H_=1.7*U,1.15*U
    for j in range(8):
        y=H_-14-j*25
        for i in range(12-(j>5)): x=16+i*27+(j%2)*12+q.normal(0,2); a=q.uniform(11,14.5); a+y>0 and x<W_-10 and (g.shp(El(x,y,a,a*.96,20),['#d9b47c','#e6c791','#c99f66'][q.randint(3)],2.4,'#4a3020'),g.ln(El(x+1,y,a*.6,a*.58,16),1.2,'#9a7040',.9,0,0),g.ln(El(x+1,y,a*.28,a*.26,12),1.1,'#9a7040',.9,0,0),g.ln(np.array([[x,y],[x+a*.8,y-a*.3]]),1,'#8a6034',.8,0,.3))
def yumi(g): # 一串玉米
    g.ln(np.array([[70,0],[70,40.]]),4,'#8a6a45',1,0,0); q=np.random.RandomState(2)
    for k in range(5,-1,-1):
        for s in (-1,1):
            y=44+k*30; x=70+s*19; T=lambda a,b:(x+a*math.cos(s*-.42)-b*math.sin(s*-.42),y+a*math.sin(s*-.42)+b*math.cos(s*-.42)); g.shp(cr([[*T(-9,-14)],[*T(-12,12)],[*T(-6,36)],[*T(0,42)],[*T(6,36)],[*T(12,12)],[*T(9,-14)]],3,True),'#eab63c',2,'#7a5010'); [g.ln(np.array([T(u,-8),T(u*.6,34)]),1,'#b07c18',.8,0,0) for u in (-5,0,5)]; [g.ln(np.array([T(-9,v),T(9,v+1)]),.9,'#b07c18',.6,0,0) for v in range(-6,34,7)]; g.shp(cr([[*T(-10,-10),1],[*T(-8,-30)],[*T(0,-38),1],[*T(8,-30)],[*T(10,-10),1],[*T(0,-16)]],3,True),'#d9d2a0',1.5,'#7a6a3a')
def lajiao(g):
    g.ln(np.array([[50,0],[50,200.]]),3,'#8a6a45',1,0,0); q=np.random.RandomState(3)
    for k in range(34): y=20+k*5.4; s=1 if k%2 else -1; x=50+s*q.uniform(4,18); a=q.uniform(20,32); g.shp(cr([[x-4,y,1],[x+s*6,y+a*.4],[x+s*5,y+a,1],[x,y+a*.5],[x+4,y-1,1]],3,True),['#cf3a2a','#b52a20','#e0543a'][q.randint(3)],1.1,'#5a1610'); g.ln(np.array([[x,y],[50,y-6]]),1.6,'#5f7a3a',1,0,0)
def ji_(c1,c2):
    def f(g): g.ln(np.array([[74,112],[72,142],[82,143]],float),3.4,'#c98a3a',1,0,0); g.ln(np.array([[92,112],[94,142],[104,143]],float),3.4,'#c98a3a',1,0,0); g.shp(cr([[24,40,1],[30,66],[52,72],[86,70],[108,52],[112,34],[124,28],[136,38],[132,58],[126,88],[104,112],[66,114],[38,96],[22,66],[10,50,1]],4,True),c1,2.4,INK); g.fill(cr([[52,80],[80,78],[96,92],[78,104],[54,98]],3,True),c2,.9); [g.ln(cr([[56+i*9,84],[64+i*9,92],[60+i*9,100]],2),1.4,INK,.6,.1,.4) for i in range(4)]; g.shp(cr([[114,30,1],[113,18],[119,23],[123,13],[127,22],[134,18],[132,32,1]],2,True),'#d8402f',1.6,INK); g.shp(np.array([[135,38],[148,43],[134,48]]),'#e8a33c',1.6,INK); g.fill(El(127,38,2.6,2.8),INK); g.fill(El(133,54,4,6),'#d8402f')
    return f
def ma(g): # 马身子，朝右
    C='#9a6238'; D='#5a3420'; L='#c08a56'
    for x,d in ((116,.8),(322,.8)): g.shp(cr([[x-13,232],[x-8,290],[x-10,338],[x-13,382,1],[x+13,382,1],[x+9,338],[x+12,290],[x+17,232]],4,True),'#74452a',2.6,INK); g.fill(R4(x-13,370,x+13,383),'#33241c')
    g.shp(cr([[70,150],[96,120],[160,124],[226,132],[286,112],[338,108],[362,140],[360,190],[338,232],[280,250],[200,254],[134,250],[92,232],[68,196]],6,True),g.lg([(0,L),(.45,C),(1,'#74452a')],0,108,0,254),3,INK,lambda:([g.ln(cr(p,4),1.8,'#74452a',.6,.2,.4) for p in ([[120,160],[106,196],[118,232]],[[330,140],[318,176],[326,214]],[[180,240],[230,246],[280,238]])],g.fill(cr([[110,132],[170,132],[230,140],[300,122],[230,134],[170,126]],4,True),'#e6b984',.55,4)))
    for x in (88,344): g.shp(cr([[x-20,214],[x-10,268],[x-13,316],[x-9,342],[x-15,384,1],[x+15,384,1],[x+9,342],[x+11,316],[x+15,268],[x+24,214]],4,True),C,2.8,INK); g.fill(cr([[x-14,366],[x+13,366],[x+16,385,1],[x-16,385,1]],3,True),'#33241c'); g.fill(cr([[x-17,222],[x-4,266],[x+20,220]],4,True),C)
    g.shp(cr([[200,126],[250,120],[262,170],[258,250],[206,254],[196,180]],5,True),'#c9593f',2.2,INK,lambda:[g.ln(np.array([[204.,y],[258,y-4]]),2.4,'#e6c06a',.9,0,0) for y in (138,244)]); g.ln(cr([[336,110],[352,170],[338,232]],5),9,'#4a3024',1,0,0); g.ln(cr([[336,110],[352,170],[338,232]],5),4,'#8a5a3c',1,0,0); g.ln(np.array([[0,196],[346,190.]]),9,'#4a3222',1,0,0); g.ln(np.array([[0,194],[346,188.]]),5,'#b08a58',1,0,0)
def mahou(g): # 马屁股和后腿，从车后面看
    for x in (62,138): g.shp(cr([[x-22,120],[x-17,190],[x-13,250],[x-17,318,1],[x+17,318,1],[x+13,250],[x+17,190],[x+22,120]],4,True),'#8a5732',2.8,INK); g.fill(R4(x-17,303,x+17,319),'#33241c')
    g.shp(cr([[34,130],[28,80],[52,34],[100,18],[148,34],[172,80],[166,130],[130,164],[100,140],[70,164]],6,True),g.lg([(0,'#c08a56'),(1,'#8a5732')],0,18,0,164),3,INK); g.shp(cr([[90,40],[84,110],[74,190],[84,250,1],[100,262,1],[116,250,1],[126,190],[116,110],[110,40]],5,True),'#3a2620',2.4,INK); [g.ln(cr([[96+i*4,60],[90+i*8,150],[88+i*9,236]],4),1.4,'#7a5a48',.7,.1,.5) for i in range(3)]
def mawei(g): g.shp(cr([[66,8],[40,16],[24,60],[26,120],[14,178,1],[40,160],[56,110],[58,60],[78,30]],5,True),'#3a2620',2.4,INK); [g.ln(cr([[58,18+i*3],[36+i*5,70],[34+i*4,130]],4),1.4,'#7a5a48',.7,.1,.5) for i in range(4)]
def matou(g): # 脖子和头，转轴在左下
    C='#9a6238'; L='#c08a56'
    for s in (0,1): g.shp(cr([[168+s*16,44,1],[166+s*18,14],[176+s*18,4,1],[186+s*16,22],[186+s*14,46,1]],3,True),C if s else '#74452a',2.2,INK)
    g.shp(cr([[8,190],[40,120],[96,56],[150,30],[190,36],[222,66],[256,104],[268,128],[256,146],[234,146],[196,118],[168,112],[140,140],[112,190],[90,250],[30,250]],6,True),g.lg([(0,L),(.5,C),(1,'#7d4c2e')],0,30,0,250),3,INK,lambda:g.fill(cr([[236,96],[262,112],[262,146],[236,148],[226,124]],4,True),'#5f3a2a',.75,3))
    g.shp(cr([[188,34],[196,50],[214,74],[206,78],[190,60],[180,40]],3,True),'#f3ead6',1.4,INK)
    g.shp(cr([[176,28,1],[140,24],[92,44],[44,96],[6,170],[-4,206,1],[30,176],[44,150],[56,138],[72,112],[88,100],[104,82],[122,72],[134,58],[152,52]],4,True),'#3a2620',2.2,INK); [g.ln(cr([[150-i*24,34+i*20],[136-i*24,50+i*22],[132-i*24,66+i*22]],3),1.4,'#7a5a48',.7,.1,.5) for i in range(6)]
    g.fill(El(196,74,6,7.5),INK); g.fill(El(198,71,2,2.4),'#fff'); g.ln(cr([[184,64],[196,60],[206,66]],3),2.2,INK,.9,.1,.2); g.fill(El(254,120,3.4,4.4),INK); g.ln(cr([[262,136],[248,138],[236,132]],3),2,INK,.9,.1,.3); [g.ln(np.array(p,float),5,'#4a3024',1,0,0) for p in ([[226,72],[214,132]],[[178,40],[170,112]],[[172,66],[218,102]])]
def lunzi(g): # 木轮
    c=120
    for i in range(12): a=i*math.pi/6; d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); g.shp(np.array([c+d*14+n*4.4,c+d*96+n*4,c+d*96-n*4,c+d*14-n*4.4]),'#a57a4c',1.9,'#33241c')
    t=np.linspace(0,2*math.pi,60); o=np.stack([c+112*np.cos(t),c+112*np.sin(t)],1); i_=np.stack([c+90*np.cos(t),c+90*np.sin(t)],1); g.fill(np.vstack([o,i_[::-1]]),'#8f6640'); g.ln(o,5,'#33241c',1,0,0); g.ln(np.stack([c+107*np.cos(t),c+107*np.sin(t)],1),2.4,'#c79a66',.9,0,0); g.ln(i_,2.6,'#33241c',1,0,0); [g.ln(np.array([[c+90*math.cos(a),c+90*math.sin(a)],[c+112*math.cos(a),c+112*math.sin(a)]]),2,'#33241c',.9,0,0) for a in np.arange(.26,6.3,math.pi/3)]
    g.shp(El(c,c,20,20,24),'#7a5232',2.6,'#33241c'); g.shp(El(c,c,8,8,16),'#c9a04a',2,'#33241c')
def peng(g): # 车篷：蓝灰粗布，一道道竹撑
    W_,H_=2.6*U,1.35*U; g.fill(rect(W_,H_),g.lg([(0,'#7f97a0'),(.5,'#a9bcbf'),(1,'#6f8790')],0,0,W_,0)); q=np.random.RandomState(8)
    for _ in range(26): x,y=q.uniform(0,W_),q.uniform(0,H_); g.fill(np.array([[x+50*math.cos(t),y+34*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#5f7882','#c3d0cc','#8f9f98'][q.randint(3)],.28,12)
    [g.ln(np.array([[0,y],[W_,y+3.]]),7,'#4f646e',.9,0,0) for y in (4,H_*.33,H_*.66,H_-4)]; [g.ln(np.array([[0,y-3],[W_,y]]),2,'#dfe8e2',.7,0,0) for y in (H_*.33,H_*.66)]; g.shp(cr([[300,60,1],[352,56,1],[356,100,1],[304,104,1]],3,True),'#c2a884',1.8,'#5a4636'); [g.ln(np.array([[304+i*9,56.],[307+i*9,66]]),1.5,'#5a4636',1,0,0) for i in range(6)]
def dao_(g): # 稻草
    q=np.random.RandomState(5); g.fill(rect(1.2*U,.9*U),'#c9a85c')
    for _ in range(420): x,y=q.uniform(-10,1.2*U),q.uniform(0,.9*U); a=q.normal(0,.6); l=q.uniform(20,60); g.ln(np.array([[x,y],[x+l*math.cos(a),y+l*math.sin(a)]]),2,['#e6cc84','#b08c44','#f3e0a4','#8f7034'][q.randint(4)],.9,.1,.3,0)
def caoduo(g): # 草垛
    g.shp(cr([[20,236],[30,150],[70,70],[128,14,1],[136,14,1],[196,72],[232,150],[244,236],[130,246]],6,True),g.lg([(0,'#ecd089'),(1,'#b58f48')],20,0,244,0),2.8,'#5a4020',lambda:[g.ln(cr([[132+(x-132)*.1,18],[132+(x-132)*.7,110],[x,240]],5),2,['#8f6c30','#f3dfa0','#a9843e'][int(x)%3],.8,.1,.3) for x in range(26,244,6)]); g.ln(np.array([[132,0],[132,20.]]),6,'#7a5834',1,0,0)
def cai_(g): # 一畦青菜
    q=np.random.RandomState(7)
    for k in range(9): a=(k-4)*.3; l=q.uniform(34,46); x,y=60+l*math.sin(a),66-l*math.cos(a)*.95; n=np.array([math.cos(a),math.sin(a)])*11; g.shp(cr([[60,68,1],[(60+x)/2-n[0],(68+y)/2-n[1]],[x-n[0]*.7,y-n[1]*.6],[x,y-5],[x+n[0]*.7,y+n[1]*.6],[(60+x)/2+n[0],(68+y)/2+n[1]]],3,True),['#6fa050','#8dba62','#578a45'][k%3],1.4,'#2f5030'); g.ln(np.array([[60,66],[x,y+3]]),1.8,'#e3edc0',.9,0,.4)
def things_(S):
    if 'ji1' in S: return S
    b=lambda k,w,h,f,W,H,sc=2: S.__setitem__(k,(bake('yk_'+k,w,h,f,sc),W,H))
    b('yumi',140,240,yumi,.60,1.03); b('lajiao',100,230,lajiao,.36,.83); b('ji1',160,150,ji_('#f3ead6','#d9c9a8'),.46,.43,3); b('ji2',160,150,ji_('#b8683a','#8a4626'),.44,.41,3); b('chai',1.7*U,1.15*U,chai,1.7,1.15); b('duo',264,250,caoduo,2.6,2.46,1.6); b('cai',120,76,cai_,.52,.33,2.4); b('mai',140,180,maizi,.74,.95,2.4)
    S['ma']=(bake('yk_ma',400,390,ma,1.7),400/175,390/175); S['mawei']=(bake('yk_mawei',90,190,mawei,1.7),90/175,190/175); S['mahou']=(bake('yk_mahou',200,324,mahou,1.7),200/200,324/200); S['matou']=(bake('yk_matou',290,255,matou,1.7),290/175,255/175)
    return S
def TEX(): W=dict(lun=bake('yk_lun',240,240,lunzi,1.8),peng=bake('yk_peng',2.6*U,1.35*U,peng,1.3),ban=t_wood('ykban',2.,.36,'#a07a4e',False,True,3),bans=t_wood('ykbans',1.2,.36,'#94703f',False,True,3),mu=t_wood('ykmu',.4,.4,'#7a5636'),cao=bake('yk_cao',1.2*U,.9*U,dao_,1.4),kou=t_wood('ykkou',1.2,.08,'#5a6f78',False)); return W
_TX=[]
# ================= 马车 =================
def che(c,x,z,h,roll=0.,horse=True): # x,z 车厢中心；h 车头朝向（0 朝里，π/2 朝右）；返回 (往前 u, 往右 v)→世界坐标
    if not _TX: _TX.append(TEX())
    X=_TX[0]; w,out=c.w,c.out; F=np.array([math.sin(h),0,math.cos(h)]); R=np.array([math.cos(h),0,-math.sin(h)]); O_=np.array([x,0,z]); j=.012*math.sin(c.T*11)*min(1,roll*4) if roll else 0.; P=lambda u,v,y:O_+F*u+R*v+np.array([0,y,0]); B=lambda u,v,y:P(u,v,y+j)
    def q(a,b,c_,d,t,uv=(0,0,1,1),L=None,fl=2): w.quad([a,b,c_,d],t,uv,fl=fl,out=out,L=L)
    BY,HW,L0,L1=.62,.62,-1.05,1.05; Ls=lambda n:w.lt(n)
    q(B(L1,-HW,BY),B(L1,HW,BY),B(L0,HW,BY),B(L0,-HW,BY),X['cao'],L=Ls((0,1,0))); q(B(L0,-HW,BY-.02),B(L0,HW,BY-.02),B(L0,HW,BY-.14),B(L0,-HW,BY-.14),X['bans'],(0,0,1,.5),L=Ls(-F))
    for s in (-1,1): # 两边栏板，里外两面
        q(B(L0,s*HW,BY+.26),B(L1,s*HW,BY+.26),B(L1,s*HW,BY-.14),B(L0,s*HW,BY-.14),X['ban'],L=Ls(R*s)); q(B(L0,s*(HW-.05),BY+.26),B(L1,s*(HW-.05),BY+.26),B(L1,s*(HW-.05),BY),B(L0,s*(HW-.05),BY),X['ban'],L=(.80,.05)); q(B(L0,s*HW,BY+.26),B(L0,s*(HW-.05),BY+.26),B(L0,s*(HW-.05),BY-.14),B(L0,s*HW,BY-.14),X['mu'],L=Ls(-F)); q(B(L0,s*HW,BY+.265),B(L1,s*HW,BY+.265),B(L1,s*(HW-.05),BY+.265),B(L0,s*(HW-.05),BY+.265),X['ban'],(0,0,1,.2),L=Ls((0,1,0)))
    n=18; r=HW+.03; a=[math.pi*i/n for i in range(n+1)]; A=[(-r*math.cos(t),BY+.24+1.50*math.sin(t)**.72) for t in a]; u0,u1=-.18,1.0
    for i in range(n):
        (v0,y0),(v1,y1)=A[i],A[i+1]; m=R*(v0+v1)/2/r+np.array([0,math.sin((a[i]+a[i+1])/2),0]); q(B(u0,v0,y0),B(u1,v0,y0),B(u1,v1,y1),B(u0,v1,y1),X['peng'],(.1,i/n,.9,(i+1)/n),L=Ls(m)); q(B(u0,v0*.97,y0-.03),B(u1,v0*.97,y0-.03),B(u1,v1*.97,y1-.03),B(u0,v1*.97,y1-.03),X['peng'],(.1,i/n,.9,(i+1)/n),L=(.62,.0))
        for U0,nn in ((u0,-F),(u1,F)): q(B(U0-.01,v0*1.03,y0+.03),B(U0-.01,v1*1.03,y1+.03),B(U0-.01,v1*.93,y1-.07),B(U0-.01,v0*.93,y0-.07),X['kou'],(0,0,.3,1),L=Ls(nn))
    WR=.56; th=-roll/WR
    for s in (-1,1):
        for v in (s*(HW+.08),s*(HW+.18)):
            C_=[P(0+WR*1.07*math.sqrt(2)*math.cos(th+k*math.pi/2+math.pi/4),v,WR+WR*1.07*math.sqrt(2)*math.sin(th+k*math.pi/2+math.pi/4)) for k in (1,0,3,2)]; q(*C_,X['lun'],L=Ls(R*s) if abs(v)>HW+.1 else (.7,.05))
        for k in range(20):
            t0,t1=th+k*.31416,th+(k+1)*.31416; f=lambda t,v:P(WR*math.cos(t),v,WR+WR*math.sin(t)); nn=F*math.cos((t0+t1)/2)+np.array([0,math.sin((t0+t1)/2),0]); q(f(t0,s*(HW+.08)),f(t0,s*(HW+.18)),f(t1,s*(HW+.18)),f(t1,s*(HW+.08)),X['mu'],(.1,k%4*.25,.9,k%4*.25+.25),L=Ls(nn))
    for s in (-1,1): q(P(L1,s*.42,.60),P(3.1,s*.34,.86),P(3.1,s*.34,.79),P(L1,s*.42,.52),X['ban'],(0,.4,1,.6),L=Ls(R*s))
    if horse:
        hb=.03*math.sin(c.T*1.7); t,a_,b_=c.S['ma']; w.bill(t,*P(2.35,0,0)[[0,2]],a_,b_,c.cam,out=out,fl=1); t,a_,b_=c.S['mawei']; w.bill(t,*(P(1.28,0,0)[[0,2]]),a_,b_,c.cam,y=.36,out=out,fl=0,rot=.10*math.sin(c.T*2.6),piv=(.1,b_*.95)); t,a_,b_=c.S['matou']; w.bill(t,*(P(3.62,0,0)[[0,2]]),a_,b_,c.cam,y=1.08,out=out,fl=0,rot=hb-.05,piv=(-a_*.42,.1),key=-.05)
    else: t,a_,b_=c.S['mahou']; w.bill(t,*(P(2.0,.02*math.sin(c.T*5),0)[[0,2]]),a_,b_,c.cam,y=.02*abs(math.sin(c.T*10)),out=out,fl=1)
    return P
# ================= 场景 JA：韩家门口 =================
def ja_build():
    w=World(sun=(-.60,.66,-.46)); S=things_(tian7(tian(hxthings()))); turf(w,'#a9b27c')
    def lu(g):
        X=lambda x:(x+14)*U*.75; Z=lambda z:(17-z)*U*.75; q=np.random.RandomState(3)
        P=[[X(x),Z(z)] for x,z in ((-14,5.9),(-9,6.6),(-5,7.2),(-1.9,8.5),(-1.9,10.4),(.2,10.4),(.4,8.5),(3,7.7),(8,7.8),(14,7.7),(14,3.3),(8,3.5),(3,3.0),(-1,2.6),(-6,3.2),(-14,3.6))]; g.fill(cr(P,8,True),'#cdb283',1,12)
        for _ in range(520): x,z=q.uniform(-13,13),q.uniform(3.4,7.4); a=q.uniform(4,26); g.fill(El(X(x),Z(z),a,a*.42,12),['#b89a6a','#dcc79c','#a98c5e','#e6d3aa'][q.randint(4)],q.uniform(.25,.5),3)
        for _ in range(330): x,z=q.uniform(-13,13),q.uniform(3.2,7.6); a=q.uniform(2.5,6); g.shp(El(X(x),Z(z),a*1.4,a,9),['#a99f8a','#c5bca4','#8f8674'][q.randint(3)],1.1,'#5a5040')
        for z in (4.55,5.75): g.ln(cr([[X(x),Z(z+.10*math.sin(x*.7))] for x in np.linspace(1.2,14,14)],4),16,'#a5865a',.7,.1,0); g.ln(cr([[X(x),Z(z-.05+.10*math.sin(x*.7))] for x in np.linspace(1.2,14,14)],4),4,'#7f6440',.6,.1,0)
    w.quad([(-14,0,17),(14,0,17),(14,0,-4),(-14,0,-4)],t_grass('yk_jagr',28*.75,21*.75,1.15,lu),fl=2)
    # 正屋
    x0,x1,z,d=-5.6,1.0,9.6,4.2; f=bake('yk_qiang',6.6*U,2.35*U,qiang,1.5); s=bake('yk_shan',4.2*U,2.35*U,lambda g:nitu(g,4.2*U,2.35*U,seed=9),1.1); gb=bake('yk_gab',4.2*U,2.*U,lambda g:nitu(g,4.2*U,2.*U,'#bf9d70',5),1.); ye,yr=2.35,4.35
    w.quad([(x0,ye,z),(x1,ye,z),(x1,0,z),(x0,0,z)],f); w.quad([(x0,ye,z+d),(x0,ye,z),(x0,0,z),(x0,0,z+d)],s); w.quad([(x1,ye,z),(x1,ye,z+d),(x1,0,z+d),(x1,0,z)],s)
    def ding(x0,x1,z,d,ye,yr,o=.75,e=.55):
        th=t_thatch(); zm=z+d/2
        for sg in (-1,1): [w.grid(lambda a,b,sg=sg,k=k:(x0-e+(x1-x0+2*e)*(a+k)/N,yr-(yr-ye+.30)*b**.94-.05*math.sin((a+k)*4)*b,zm+sg*(d/2+o)*b),6,6,th,uv=lambda a,b,k=k:(1-a if k%2 else a,b)) for N in (max(1,round((x1-x0+2*e)/3.6)),) for k in range(N)]
        w.quad([(x0-e,ye-.24,z-o),(x1+e,ye-.24,z-o),(x1+e,ye-.46,z-o+.03),(x0-e,ye-.46,z-o+.03)],t_mao(),key=-.03)
        for x in (x0,x1): w.tri([np.array([x,yr-.1,zm]),np.array([x,ye-.05,z]),np.array([x,ye-.05,z+d])],[(.5,0),(0,1),(1,1)],gb,3,1.,0.,[(.72,.1)]*3)
        w.box(x0-e-.05,x1+e+.05,yr-.12,yr+.10,zm-.18,zm+.18,th)
    ding(x0,x1,z,d,ye,yr)
    for x in (-5.5,-2.4,.9): w.cyl(x,z-.55,.075,0,2.18,t_wood('ykpost',.4,2.2,'#8a6644',edge=False),12)
    # 灶房（右后）和邻居
    w.quad([(2.7,1.9,11.6),(5.6,1.9,11.6),(5.6,0,11.6),(2.7,0,11.6)],s); w.quad([(2.7,1.9,14.4),(2.7,1.9,11.6),(2.7,0,11.6),(2.7,0,14.4)],s); w.quad([(3.6,1.62,11.57),(4.35,1.62,11.57),(4.35,0,11.57),(3.6,0,11.57)],t_wood('ykdoor2',.75,1.6,'#6b4a34',True,True,4),key=-.05); ding(2.7,5.6,11.6,2.8,1.9,3.3,.5,.4)
    for a,b,c_ in ((-14.5,21,4.6),(9.5,24,5.),(17,20,4.4),(-6,30,5.)):
        w.quad([(a,2.1,b),(a+c_,2.1,b),(a+c_,0,b),(a,0,b)],s); w.quad([(a,2.1,b+3.6),(a,2.1,b),(a,0,b),(a,0,b+3.6)],s); w.quad([(a+c_,2.1,b),(a+c_,2.1,b+3.6),(a+c_,0,b+3.6),(a+c_,0,b)],s); w.quad([(a+c_*.45,1.7,b-.03),(a+c_*.45+.8,1.7,b-.03),(a+c_*.45+.8,0,b-.03),(a+c_*.45,0,b-.03)],t_wood('ykdoor2',.75,1.6,'#6b4a34',True,True,4),key=-.05); ding(a,a+c_,b,3.6,2.1,3.9)
    lb=bake('yk_liba',4*U,1.15*U,liba,1.5)
    for a in (-12.6,-8.6,-4.6+.0): w.quad([(a,1.12,8.1),(a+min(4,-1.75-a),1.12,8.1),(a+min(4,-1.75-a),-.02,8.1),(a,-.02,8.1)],lb,(0,0,min(4,-1.75-a)/4,1),fl=1)
    for a in (.35,4.35,8.35): w.quad([(a,1.12,8.1),(a+4,1.12,8.1),(a+4,-.02,8.1),(a,-.02,8.1)],lb,fl=1)
    for x in (-1.72,.32): w.cyl(x,8.1,.085,0,1.75,t_wood('ykpost',.4,2.2,'#8a6644',edge=False),12)
    return w,S
def t_mao(): # 檐口参差的草茬
    def d(g):
        q=np.random.RandomState(4)
        for i in range(760): x=q.uniform(0,6*U); l=q.uniform(14,40); g.ln(np.array([[x,0],[x+q.normal(0,3),l]]),q.uniform(1.8,3.4),['#d9bf7c','#a98a4c','#7f6536','#c6aa64','#5f4a2a'][q.randint(5)],1,0,.5,0)
    return bake('yk_mao',6*U,.22*U,d,1.4)
def ja_prop(w,S,cam):
    o=[]; q=np.random.RandomState(6)
    for k,x,z,s in (('maple',-8.6,13.5,1.05),('pine',7.6,15.5,1.),('maple',3.1,18,.95),('pine',-11.8,17,1.1),('pine',13.5,17,1.1),('maple',12.,27,1.),('pine',-3,27,1.),('maple',-17,25,1.1)): tree(w,k,x,z,cam,o,s)
    put(w,S,'chai',-4.75,9.28,cam,o); put(w,S,'vat',1.55,9.5,cam,o,.95); put(w,S,'yumi',-2.15,8.98,cam,o,1.,y=1.10,key=-.08); put(w,S,'yumi',-2.75,8.98,cam,o,.9,y=1.22,key=-.08); put(w,S,'lajiao',-1.98+3.2,8.98,cam,o,1.,y=1.2,key=-.08); put(w,S,'lajiao',.55,8.98,cam,o,.92,y=1.26,key=-.08)
    for x in np.arange(1.0,7.6,.52): [put(w,S,'cai',x+q.uniform(-.06,.06),z,cam,o,q.uniform(.85,1.1),fl=0) for z in (8.75,9.3,9.85) if not(abs(x-1.55)<.8 and z>9)]
    for x in np.arange(-12,13,.62):
        for z in (2.55,7.95,8.3): abs(x+.7)>1.3 and q.rand()<.75 and put(w,S,'tuft2' if q.rand()<.5 else 'tuft',x+q.uniform(-.25,.25),z+q.uniform(-.15,.25)+(0 if z>3 else -.4*abs(math.sin(x))),cam,o,q.uniform(.8,1.3),fl=0)
    for x,z,s in ((-6.3,7.6,.6),(6.4,8.0,.7),(-9.5,7.4,.9)): put(w,S,'rock',x,z,cam,o,s)
    put(w,S,'duo',9.6,10.6,cam,o,1.); mountains(w,o); return o
# ================= 场景 LU：村外土路 =================
rx=lambda z:.0 if z<12 else .016*(z-12)**2
def lu_build():
    w=World(sun=(-.60,.62,-.50)); S=things_(tian7(tian(hxthings()))); turf(w,'#a9b27c')
    def lu(g):
        k=.5; X=lambda x:(x+15)*U*k; Z=lambda z:(50-z)*U*k; q=np.random.RandomState(3); zz=np.linspace(-10,50,90)
        for s,x0 in ((-1,-15),(1,3.0)): # 两边田，一块一块
            for i in range(9): a,b=-9+i*6.4,-9+i*6.4+5.9; P=[[X(x0 if s<0 else 2.6+max(rx(a),0)),Z(a)],[X(-2.6+min(0,rx(a)) if s<0 else 15),Z(a)],[X(-2.6 if s<0 else 15),Z(b)],[X(x0 if s<0 else 2.6+rx(b)),Z(b)]]; g.fill(np.array(P,float),['#c9b25c','#9fb566','#d6c06a','#8fab5e'][(i+(s>0))%4],.9,3); g.ln(np.array(P[:2],float),5,'#7a7a4a',.6,.1,.1); [g.ln(np.array([[P[0][0],Z(y)],[P[1][0],Z(y)]],float),2,'#77803f',.35,.05,.05) for y in np.arange(a+.5,b,.55)]
        e=lambda s,w_:[[X(rx(z)+s*(w_+.10*math.sin(z*1.7+s))),Z(z)] for z in zz]; g.fill(np.array(e(-1,2.15)+e(1,2.15)[::-1]),'#a7ad72',1,4); g.fill(np.array(e(-1,1.65)+e(1,1.65)[::-1]),'#cdb283',1,3)
        for _ in range(1500): z=q.uniform(-10,49); x=rx(z)+q.uniform(-1.5,1.5); a=q.uniform(3,14); g.fill(El(X(x),Z(z),a*.6,a,10),['#b89a6a','#dcc79c','#a98c5e','#e6d3aa'][q.randint(4)],q.uniform(.3,.6),2)
        for _ in range(700): z=q.uniform(-10,49); x=rx(z)+q.uniform(-1.6,1.6); a=q.uniform(1.6,3.6); g.shp(El(X(x),Z(z),a*1.2,a,8),['#a99f8a','#c5bca4','#8f8674'][q.randint(3)],.8,'#5a5040')
        for s in (-1,1): L=[[X(rx(z)+s*.74+.03*math.sin(z*2)),Z(z)] for z in zz]; g.ln(np.array(L),13,'#a5865a',.85,0,0); g.ln(np.array(L)+[2,0],3.4,'#7f6440',.7,0,0)
    w.quad([(-15,0,50),(15,0,50),(15,0,-10),(-15,0,-10)],t_grass('yk_lugr',30*.5,60*.5,1.35,lu),fl=2)
    s=bake('yk_shan',4.2*U,2.35*U,lambda g:nitu(g,4.2*U,2.35*U,seed=9),1.1); th=t_thatch()
    for a,b,c_ in ((-12.5,27,4.6),(9.,34,5.)):
        w.quad([(a,2.1,b),(a+c_,2.1,b),(a+c_,0,b),(a,0,b)],s); w.quad([(a+c_,2.1,b),(a+c_,2.1,b+3.6),(a+c_,0,b+3.6),(a+c_,0,b)],s); w.quad([(a,2.1,b+3.6),(a,2.1,b),(a,0,b),(a,0,b+3.6)],s)
        for sg in (-1,1): w.grid(lambda u,v,sg=sg:(a-.5+(c_+1)*u,3.9-2.0*v**.94,b+1.8+sg*2.5*v),8,5,th)
        for x in (a,a+c_): w.tri([np.array([x,3.8,b+1.8]),np.array([x,2.05,b]),np.array([x,2.05,b+3.6])],[(.5,0),(0,1),(1,1)],s,3,1.,0.,[(.72,.1)]*3)
    return w,S
def lu_prop(w,S,cam):
    o=[]; q=np.random.RandomState(9)
    for k,x,z,s in (('maple',-5.4,13,1.),('pine',6.4,19,1.),('pine',-8.6,22,1.1),('maple',9.6,27,1.1),('maple',-3.4,33,1.),('pine',12,16,1.1),('pine',-13,17,1.2),('maple',4.0,43,1.1),('pine',-7,42,1.)): tree(w,k,x,z,cam,o,s)
    for z in np.arange(30,1.4,-.62):
        for x in np.arange(2.75,11,.60):
            for s in (-1,1):
                b=int((z+9)//6.4); kind=(b+(s>0))%4; xx=s*(x+q.uniform(-.14,.14))+(rx(z) if s>0 else 0)
                if kind in (0,2): put(w,S,'mai',xx,z+q.uniform(-.2,.2),cam,o,q.uniform(.72,.98),y=-.03,fl=0,L=(1.02+.05*q.normal(),.10))
                elif x<9 and q.rand()<.8: put(w,S,'cai',xx,z+q.uniform(-.1,.1),cam,o,q.uniform(.9,1.2),fl=0)
    for z in np.arange(34,.2,-.55): [put(w,S,'flower' if q.rand()<.16 else 'tuft2' if q.rand()<.5 else 'tuft',rx(z)+s*(1.95+q.uniform(-.2,.35)),z+q.uniform(-.2,.2),cam,o,q.uniform(.8,1.35),fl=0) for s in (-1,1)]
    for x,z,s in ((-2.5,8.5,.6),(2.6,14,.8),(-2.7,20,.9)): put(w,S,'rock',x,z,cam,o,s)
    for x,z in ((-7.2,10.6),(8.2,12.5),(-9.6,14)): put(w,S,'duo',x,z,cam,o,1.)
    mountains(w,o); return o
lib6.SETS6['JA']=(ja_build,wind3.grab(ja_prop)); lib6.SETS6['LU']=(lu_build,wind3.grab(lu_prop))
MORN=dict(DAY,amb=(.98,.99,1.0),sun=(.74,.94,1.16),fog=('#f3ecd2',16,120,.72))
P2=lambda *p:PchipInterpolator([a[0] for a in p],[a[1] for a in p])
def U_(t,a,d): return ease((t-a)/d)
# ================= 镜头一：门口告别 =================
@tk(0,0,0,1,'JA',MORN,[(0,0,R_(1.75,1.78,-2.1,1.80,1.38,5.8,1350),7.7),(0,.44,R_(-.05,1.38,1.75,-.05,1.0,5.6,1350),3.8),(0,1,R_(.75,1.40,1.55,.95,1.02,5.7,1350),4.1)])
def _(c):
    t=c.T; go=1.72; fix=t<1.35
    che(c,3.55,6.5,math.pi/2)
    # 哥姐在篱笆门口
    c.M('hjie',-2.35,7.25,size=.92,eyes='open' if t<2.6 else 'happy',mouth='flat' if t<2.6 else 'smile',armR=-.25-2.0*U_(t,2.6,.3)-.28*math.sin(t*11)*(t>2.9),eR=-.35,armL=-.2,look=(3,0)); c.M('hge',-3.15,7.45,size=.94,eyes='open',mouth='flat',armR=-.2,armL=-.2,look=(4,0))
    # 娘：系包袱 → 摸脸 → 手伸着
    a=-1.18+.13*math.sin(t*13)*fix if t<1.45 else -1.62 if t<go+.15 else -1.35; c.M('hniang',-.80+.10*U_(t,go,.6),5.72,eyes='open' if t<1.4 else 'open',mouth='smile' if t<go else 'frown',brow=.55,armR=a,eR=-.55 if t<go else -.12,armL=-1.02-.13*math.sin(t*13+1)*fix if t<1.45 else -.55,eL=-.75,lean=.20 if t<go else .20-.10*U_(t,go,.5),hy=7 if t<go else 2,look=(3,5) if t<go else (4,2),fR='palm' if t>1.4 else 'open')
    # 爹：手搭在肩上，嘱咐两句，点头
    pat=.10*max(0,math.sin((t-.2)*9))*(t<1.3); c.M('hdie',.66,6.10,flip=t<go+.35,eyes='open',mouth='flat',brow=.35,armR=-1.05-pat if t<go else -.25,eR=-.35,armL=-.75 if t<go else -.95,eL=-1.1,handL=yangan,tilt=.10*max(0,math.sin((t-.55)*7))*(.5<t<1.5),lean=.12 if t<go else .02,look=(4,5) if t<go else (4,3))
    # 小妹：拽着袖子，跟两步，站住
    X,Z,_,w_,_=way(c,(0,.40,-1.78,5.45),(0,.72,.05,5.25)); c.M('hmei',X,Z,size=MEI,walk=w_,run=w_,eyes='open' if t<2.0 else 'wide',mouth='frown',brow=.6,armR=-1.0+.12*math.sin(t*8)*(t<go) if t<3.4 else -2.3-.3*math.sin(t*12),eR=-.2,armL=-.3 if t<3.4 else 1.9,look=(4,-4))
    # 韩立：听着，点头 → 转身走 → 回头
    x,z,_,w_,_=way(c,(0,go/CUT,-.02,5.5),(0,.74,1.32,5.62)); back=t>3.42; c.M('hli',x,z,size=KID,walk=w_,flip=t<go or back,eyes='open' if t<3.5 else 'wide',mouth='smile' if t<1.3 else 'flat' if t<3.5 else 'frown',brow=0 if t<3.4 else .6,armR=-.35 if not w_ else -.2,eR=-.5,armL=-.7 if not w_ else -.2,eL=-1.2,tilt=.16*max(0,math.sin((t-.75)*8.5))*(.75<t<1.5),look=(3,-6) if t<go else (3,0) if not back else (3,-3))
    # 三叔：招手，扶车
    k=.5+.5*math.sin(t*7.5); c.M('sanshu',2.30,5.95,flip=True,size=1.,eyes='happy' if t<3.3 else 'open',mouth='grin' if t<3.3 else 'smile',armR=(-1.25-.75*k) if t<3.3 else -1.15,eR=-.25-.55*k if t<3.3 else -.2,fR='palm',armL=.35,eL=-.9,lean=.07,hy=3*k,tilt=.05*math.sin(t*3.7))
    for i,(kk,x_,z_) in enumerate((('ji1',-3.1,4.9),('ji2',-3.7,5.7),('ji1',3.0,4.6))): p=max(0,math.sin(t*4.2+i*2.1)); c.P(kk,x_+.10*math.sin(t*.8+i),z_,1.,rot=-.75*p**3,flip=i==1)
# ================= 镜头二：车走远 =================
ZC=lambda s:4.0+.42*s+.165*s*s
CZ=[(0,1.55),(.5,1.72),(1.45,2.42),(2.2,1.0),(3.1,-2.2),(4.2,-3.7),(5.6,-4.05)]; CY=[(0,1.36),(1.45,1.40),(3.1,1.70),(5.6,1.86)]; LY=[(0,1.30),(1.45,1.34),(3.1,1.22),(5.6,1.28)]
_cz,_cy,_ly=P2(*CZ),P2(*CY),P2(*LY); _S=np.linspace(0,5.6,29)
@tk(1,0,1,1,'LU',MORN,[(1,s/5.6,R_(.12*(1-s/5.6),float(_cy(s)),float(_cz(s)),.0,float(_ly(s)),float(ZC(s)),1350),max(1.6,float(ZC(s)-.75-_cz(s)) if s<2 else 4.6)) for s in _S],dof=.7,every=.16)
def _(c):
    s=c.T-CUT; z=ZC(s); P=che(c,0,z,0.,roll=z-4.,horse=False); j=.012*math.sin(c.T*11); X,_,Z=P(-.74,.02,0); wv=U_(s,3.0,.35); wipe=U_(s,1.15,.2)*(1-U_(s,1.95,.25))
    c.M('sanshu',*P(1.55,.03,0)[[0,2]],y=.30+j,sit=True,rear=True,faceExtra=maobei,front=None,armR=-.9,eR=-.7,armL=-.9,eL=-.7,L=(.92,.0))
    c.M('hli',X,Z,y=.60+j,sit=True,size=KID,eyes='open' if wipe<.5 else 'closed',mouth='none',faceExtra=yao if wipe<.5 else cayan,brow=0,armR=-.62-1.75*wipe-1.30*wv-.32*math.sin(s*10)*(wv>.9),eR=-.95-.75*wipe+.72*wv,armL=-.62,eL=-.95,tilt=.03*math.sin(s*2.2)+.07*wipe,hy=1.2*math.sin(c.T*11),lean=0.)
    # 爹娘背影：镜头从两人中间退出来
    c.M('hniang',1.12,.25,rear=True,faceExtra=niangbei,front=None,beltItems=weibei,armR=-.3-1.75*U_(s,2.5,.4)-.24*math.sin(s*7)*(s>2.9),eR=-.35,armL=-.5-1.4*U_(s,4.3,.4),eL=-.8-.9*U_(s,4.3,.4),tilt=.05*U_(s,4.3,.5)); c.M('hdie',-1.18,.35,rear=True,faceExtra=diebei,armR=-.2,armL=-.35,eL=-.7,handL=yangan,tilt=.02)
    x_,z_,_,w_,_=way(c,(1,1.7/5.6,.52,.9),(1,3.9/5.6,.86,5.1)); c.M('hmei',x_,z_,size=MEI,rear=True,walk=w_,run=w_,armR=-2.4-.3*math.sin(s*12),eR=-.2,armL=2.2+.3*math.sin(s*12+1),eL=.2)
    c.F(lambda F,J:[puff(F,J,s_*.74,z-.7-.55*u*2,u,s_,4,.42,k+(3 if s_>0 else 0)) for s_ in (-1,1) for k in range(3) for u in [((s*1.15+k/3)%1)] if s>.4 and u>.04])
kit.SH.sort(key=lambda q:q['t0'])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='one': cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,95])
    if a=='grid':
        I=[]
        for t in np.arange(*map(float,sys.argv[3:6])): q=cv2.resize(frame(min(t,SEC-.03)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{t:.1f}',(570,28),0,.7,(0,0,255),2); I.append(q)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,88])
    if a=='seg':
        n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; e=lambda f:subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p {f}'.split(),stdin=subprocess.PIPE); A=e(o+'.mp4'); B=e(o+'_clean.mp4'); lib6.TWIN[0]=B
        for i in range(n0,n1): A.stdin.write(frame(i/25).tobytes())
        for p in (A,B): p.stdin.close(); assert p.wait()==0
