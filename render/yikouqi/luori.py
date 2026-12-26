# -*- coding: utf-8 -*-
"""落日峰死斗场：场景 LR、金光上人、三位师叔、野狼帮，还有金光罩、灰芒飞剑、火弹的贴图。from luori import *（带上 qixuan）"""
from qixuan import *
from kit import flat
import lib6,wind3
# ================= 人物 =================
def jinface(P,O,ink,G,E): # 金光上人：小金冠、细眉、两撇翘胡子、一颗金牙常露着
    P('M-35 -20Q-36 -34 -10 -39Q24 -42 40 -20Q4 -34 -35 -20Z','#8a2320',ink,2); P('M-32 -23Q4 -36 38 -22',None,'#f6cf62',2.2) # 红抹额
    P('M-29 -44Q-32 -62 -20 -66L-12 -78L-3 -66Q8 -62 5 -44Q-12 -38 -29 -44Z','#f0bd3e',ink,2.2); P('M-27 -50Q-12 -44 4 -50',None,'#fff0b0',2); O(-12,-60,4.6,5.2,'#c8342c',ink,1.4); P('M-42 -57L18 -53',None,ink,4.6); P('M-42 -57L18 -53',None,'#ffdf7a',2.4); O(-43,-57,3.6,3.6,'#ffdf7a',ink,1.3) # 罩着发髻的小金冠，横插一根金簪
    P('M12 15Q4 10 -3 15Q-9 18 -13 11M16 15Q24 10 31 15Q37 18 40 11',None,'#2b2326',2.7); P('M-13 13q4 6 9 7M39 12q-2 6 -7 8',None,'#c79a72',1.3); P('M11 31q3 9 5 0Z','#2b2326',ink,1.1)
def jinya(P,O,ink,G,E): jinface(P,O,ink,G,E); P('M1 18Q14 15 28 18Q26 32 14 33Q3 32 1 18Z','#5a2420',ink,2); P('M3 19Q14 17 26 19L25 24Q14 26 4 24Z','#ffd14a',ink,1.2); P('M9 18.5v6M14.5 18v7M20 18.5v6',None,'#a06a14',1.1); O(8,20.6,1.4,1,'#fffbe0')
def jinyi(P,O,ink,G,E): # 大红袍，金边，粗金链，腰里金铃
    P('M-18 -95L-1 -70L17 -95',None,'#f0bd3e',4.6); P('M-28 -43Q0 -34 28 -43',None,'#f0bd3e',5); P('M-13 -56q5 -7 10 0q-5 7 -10 0M7 -56q5 -7 10 0q-5 7 -10 0',None,'#f6d06a',1.8)
    [O(x,y,4.4,4.1,'#f6c84a',ink,1.3) for x,y in ((-15,-91),(-11,-84),(-5,-79),(2,-77),(9,-80),(14,-85),(17,-92))]; P('M-4 -75h12l2 7l-8 7l-8 -7Z','#ffd95e',ink,1.5); O(2,-68,2.6,2.6,'#c8342c')
def jinling(P,O,ink,G,E): [(P(f'M{x} -62v6',None,'#a8762a',1.4),P(f'M{x-5} -47q-1 -9 5 -10q6 1 5 10Z','#f6c84a',ink,1.3),O(x,-46,1.7,1.7,ink)) for x in (-14,-2,11)]
def huizi(P,O,ink,G,E): [O(x,45,2.6,2.1,'#f6c84a',ink,.9) for x in (-3,4)]
def xiazi(P,O,ink,G,E): huizi(P,O,ink,G,E); P('M-13 44L16 41L18 58L-11 61Z','#2a2a30',ink,1.8); P('M-12 48L17 45',None,'#8a8f98',2.2); O(3,53,2.8,2.8,'#c9a04a',ink,1) # 黑木匣
def fuz(P,O,ink,G,E): G('translate(1 48) rotate(-6)'); P('M-8 -8L9 -8L10 34L-7 34Z','#f1dc96',ink,1.7); P('M1 -4L4 20L1 26L-2 20ZM-5 20h12M1 26v5',None,'#5f666c',2.2); E() # 收起来的飞剑：一张画着灰色小剑的符
def hutu(P,O,ink,G,E): P('M-36 6Q-40 44 -12 54Q14 62 34 50Q46 34 41 2Q34 20 24 17Q14 11 3 17Q-20 20 -36 6Z','#3a302b',ink,2.2); P('M-28 22Q-26 38 -14 46M-8 28Q-6 42 2 50M20 26Q24 38 18 48M32 20Q36 32 30 42',None,'#75665a',1.5); P('M6 24q8 5 15 0','#8a3a30','#8a3a30',3); P('M-13 -9L4 -13M19 -13L36 -9',None,'#3a302b',5.5)
def luxiong(P,O,ink,G,E): P('M-13 -98Q0 -90 13 -98L10 -72Q0 -62 -10 -72Z','#efd2ae',ink,1.7); P('M-6 -86q4 3 6 0M4 -84q3 2 5 0M-3 -76q3 2 6 0',None,'#7a5a44',1.4)
def baimei(P,O,ink,G,E): P('M-14 -9Q-6 -15 4 -10M20 -10Q28 -15 37 -9',None,'#f2efe4',5); P('M-14 -9Q-6 -15 4 -10M20 -10Q28 -15 37 -9',None,'#8f8b80',1.2); P('M7 26Q15 30 23 26Q25 44 15 58Q6 44 7 26Z','#eeeae0',ink,1.8); P('M12 13Q4 12 -2 19M18 13Q26 12 32 19',None,'#e8e4d8',3); P('M14 32v18',None,'#aaa69a',1.2)
def beijian(P,O,ink,G,E): P('M-16 -68L-56 -28L-49 -22L-10 -60Z','#6d747a',ink,2); P('M-46 -40l7 7M-24 -62l7 7',None,'#c9a661',3)
def rufu(P,O,ink,G,E): P('M-19 -96L0 -68L18 -96',None,'#f4f0e2',4.4); P('M-1 -68L-3 -41',None,'#f4f0e2',3)
def ruguan(P,O,ink,G,E): P('M-32 -24Q-32 -62 4 -64Q38 -62 40 -22Q6 -38 -32 -24Z','#3c5a72',ink,2.2); P('M-30 -26Q6 -40 39 -24',None,'#8fb0c4',2.6); P('M12 15Q5 13 -1 18M18 15Q25 13 31 18',None,'#4a4038',2.2)
def langf(P,O,ink,G,E): P('M-38 -14Q-34 -34 2 -35Q32 -34 41 -16L41 -7Q26 -22 0 -22Q-26 -21 -39 -5Z','#2a2528',ink,1.8); P('M-6 -32l5 -8l5 6l5 -6l5 8l-10 9Z','#cfd2cc',ink,1.3); P('M-12 -9L4 -4M20 -4L36 -9',None,ink,3.4)
def langyi(P,O,ink,G,E): P('M-23 -94L-8 -84L-13 -66L-25 -72ZM21 -94L9 -84L13 -66L25 -72Z','#7a7f84',ink,1.7); P('M-19 -88l8 6M17 -88l-7 6',None,'#c7ccce',1.4)
def pifeng(P,O,ink,G,E): P('M-22 -100Q-56 -66 -52 -14Q-24 -4 2 -12Q30 -4 52 -16Q52 -70 22 -100Z','#2f2a30',ink,2.4); P('M-36 -70Q-42 -40 -38 -14M34 -70Q42 -40 38 -14',None,'#5c545e',1.6)
def maoling(P,O,ink,G,E): P('M-30 -100L-24 -86L-16 -94L-8 -82L1 -92L10 -82L17 -94L25 -86L28 -100Q0 -114 -30 -100Z','#8f8578',ink,2); P('M-10 -58h20v8h-20Z','#c9a04a',ink,1.4)
def jiaface(P,O,ink,G,E): P('M-13 -13L4 -7M19 -7L36 -13',None,ink,4.4); P('M-2 27Q14 23 30 27Q27 41 14 43Q1 41 -2 27Z','#2b2528',ink,1.6); P('M7 31q7 3 14 0',None,'#8a4a40',2.4); P('M34 -6l-7 16',None,'#b5684e',2)
def jinyim(P,O,ink,G,E): P('M-20 -97L-1 -66L18 -97',None,'#e6c06a',4); P('M-28 -42Q0 -34 28 -42',None,'#e6c06a',3)
def wangface(P,O,ink,G,E): P('M-12 -10L4 -9M20 -9L36 -10',None,ink,3.4); P('M8 28Q15 31 22 28Q23 40 15 48Q8 40 8 28Z','#3a3430',ink,1.5); P('M12 14Q5 13 0 18M18 14Q25 13 30 18',None,'#3a3430',2.4)
cs('jin','#c2322b','#e2574a','#e0a834','#2b2326','#f0bd3e',faceExtra=jinface,front=jinyi,beltItems=jinling)
cs('shu1','#7a6248','#a08662','#3f3228','#3a302b','#5a4636',faceExtra=hutu,front=luxiong)
cs('shu2','#4f7590','#86a9be','#2f4658','#4a4038','#2f4658',faceExtra=ruguan,front=rufu)
cs('shu3','#7f858a','#a9afb2','#4a5056','#e8e4d8','#5a6066',faceExtra=baimei,back=beijian)
cs('jia','#4a4048','#6d626c','#8a6a34','#2b2528','#8a2f28',faceExtra=jiaface,back=pifeng,over=maoling)
cs('wang','#3f6a78','#7fa6ae','#c9a24a','#2f2c2a','#c9a24a',faceExtra=wangface,front=jinyim)
for i,(a,b) in enumerate((('#a83a30','#cf6a56'),('#96322c','#bf5a4a'))): cs(f'lang{i}',a,b,'#2f2628','#2a2528','#2a2528',faceExtra=langf,front=langyi)
JIN_=.60 # 三尺来高
# ================= 特效贴图 =================
def zhao_(g): # 金光罩：半透明的一口金钟，经文一圈圈，罩口有云纹
    W_,H_=500,470; D=cr([[34,420],[22,300],[52,150],[140,48],[250,20],[360,48],[448,150],[478,300],[466,420],[420,446],[340,460],[250,465],[160,460],[80,446]],6,True)
    g.fill(D,g.rg([(0,'#fff0a0',.06),(.5,'#ffd84a',.20),(.84,'#ffc01e',.55),(1,'#fff4b0',.95)],250,280,262)); g.ln(np.vstack([D,D[:1]]),15,'#ffb52e',.50,0,0,0); g.ln(np.vstack([D,D[:1]]),6,'#fff3b4',1,0,0,0)
    for y,rx in ((130,184),(232,217),(336,224)): [g.ln(np.array([[250+rx*math.cos(a),y+o+rx*.12*math.sin(a)] for a in np.linspace(.12,3.02,40)]),3,'#ffe88e',.9,.05,.05) for o in (0,58)]
    for r_,(y,rx,s) in enumerate(((130,184,'金光護體萬法'),(232,217,'不動如山金剛伏'),(336,224,'天地玄宗萬氣本根'))):
        for i,c in enumerate(s): a=2.86-(i+.5)/len(s)*2.58; x=250+rx*.97*math.cos(a); g.add(f'<text transform="translate({x:.0f} {y+42+rx*.12*math.sin(a):.0f}) scale({.35+.65*math.sin(a):.2f} 1)" font-family="Noto Serif CJK SC" font-weight="900" font-size="40" text-anchor="middle" fill="#fffbe2" stroke="#c77a10" stroke-width="3" paint-order="stroke">{c}</text>')
    g.fill(cr([[92,150],[130,92],[196,54],[178,74],[132,128],[104,200]],4,True),'#ffffff',.60,3); [cloudscroll(g,76+i*58,428+24*math.sin(math.pi*(i+.5)/7),22,'#fffbd8',4,1 if i%2 else -1) for i in range(7)]
def feijian_(g): # 灰芒飞剑：剑身灰白，外面裹一层灰气
    g.fill(cr([[4,60],[120,18],[330,30],[416,60],[330,90],[120,102]],5,True),g.rg([(0,'#f2f6f4',.75),(.6,'#aeb8b8',.45),(1,'#7f8a8c',0)],230,60,190))
    g.shp(cr([[118,44,1],[330,46],[400,60,1],[330,74],[118,76,1]],3,True),g.lg([(0,'#fbfdfa'),(.5,'#c4cdcc'),(1,'#7d8788')],0,44,0,76),2.6,'#2e3538'); g.ln(np.array([[122.,60],[386,60]]),2.6,'#5c686b',.95,.02,.2); g.shp(cr([[104,28,1],[120,32],[122,88],[104,92,1],[96,60]],3,True),'#8d979a',2.4,'#2e3538'); g.shp(R4(46,50,100,70),'#50585c',2.2,'#2e3538'); [g.ln(np.array([[x,50.],[x+7,70]]),2.4,'#a4adaf',.9,0,0) for x in (54,66,78,90)]; g.shp(El(40,60,9,12),'#8d979a',2.2,'#2e3538')
def huodan_(g): # 火弹：核桃大的芯子，外面三层火舌，尾巴朝左
    for P,c,o in (([[430,100],[400,44],[330,18],[250,34],[180,14],[196,46],[96,40],[136,72],[10,84,1],[130,104],[70,140],[180,134],[160,176],[260,158],[340,182],[408,156]],'#e2461f',.92),([[420,100],[388,58],[320,44],[250,56],[204,50],[214,74],[120,84,1],[210,112],[170,138],[260,138],[330,158],[392,142]],'#ff8a2a',1),([[408,100],[374,72],[320,66],[262,78],[200,96,1],[262,122],[322,136],[378,128]],'#ffd152',1)): g.shp(cr(P,5,True),c,2.4 if c=='#e2461f' else 0.01,'#7a2412')
    g.fill(El(346,100,40,34),'#fffbe2')
def jin_p(g): g.shp(cr([[20,4,1],[34,14],[36,30,1],[18,36],[4,22,1]],2,True),g.lg([(0,'#fff3b0'),(1,'#f2ad26')],0,0,40,40),1.8,'#8a5a12')
def huopen_(g): # 铁火盆架
    [g.ln(np.array([[90+s*34.,120],[90+s*52,296]]),9,'#3a3436',1,0,0,0) for s in (-1,1)]; g.ln(np.array([[90.,120],[90,290]]),8,'#2f2a2c',1,0,0,0); g.ln(np.array([[46.,222],[134,222]]),6,'#3a3436',1,0,0,0); [g.shp(cr([[90+d,96],[60+d,60],[74+d*1.4,h,1],[100+d,50],[116+d,72]],4,True),c,2 if c=='#e2551f' else .01,'#7a2412') for d,h,c in ((-26,22,'#e2551f'),(22,14,'#e2551f'),(0,-2,'#ff8f2c'),(-6,34,'#ffd45a'))]; g.shp(cr([[26,86,1],[154,86,1],[140,122],[90,136],[40,122]],4,True),'#4a4346',2.8,'#231e20'); g.ln(np.array([[32.,94],[148,94]]),3,'#8a7f80',.9,0,0)
def qi_(c1,c2,t): # 门派大旗，竖幅
    def d(g):
        g.ln(np.array([[22.,4],[22,900]]),12,'#4a3326',1,0,0,0); g.ln(np.array([[19.,4],[19,900]]),4,'#8d6242',1,0,0,0); g.shp(El(22,10,11,13),'#e0b24a',2.4,'#3a2a1c'); g.ln(np.array([[10.,40],[236,40]]),9,'#4a3326',1,0,0,0)
        g.shp(cr([[34,44,1],[230,44,1],[224,200],[236,360],[222,500,1],[176,470],[132,512,1],[88,470],[42,506,1],[48,330],[36,180]],5,True),g.lg([(0,c1),(1,c2)],34,0,236,0),3.4,'#2c1f1c',lambda:[g.ln(cr([[x,46],[x+10,190],[x-4,340],[x+6,500]],5),3.4,mix(c2,'#1a1418',.25),.75,.05,.2) for x in (86,170,208)]); g.ln(cr([[48,60],[216,60],[210,200],[220,360],[208,470]],6),3,'#f0d9a0',.8,0,0)
        [g.add(f'<text x="132" y="{190+i*126}" font-family="Noto Serif CJK SC" font-weight="900" font-size="{118 if len(t)<3 else 104}" text-anchor="middle" fill="#fbeecb" stroke="#2c1f1c" stroke-width="3" paint-order="stroke">{c}</text>') for i,c in enumerate(t)]
    return d
def luo(S):
    if 'zhao' in S: return S
    b=lambda k,w,h,f,W,H,sc=2: S.__setitem__(k,(bake('lr_'+k,w,h,f,sc),W,H))
    b('zhao',500,470,zhao_,1.62,1.52,2); b('feijian',420,120,feijian_,1.05,.30,2.6); b('huodan',440,200,huodan_,.88,.40,2.4); b('jinp',40,40,jin_p,.13,.13,3); b('huopen',180,300,huopen_,.92,1.53,2); b('qi1',250,910,qi_('#3f7f96','#2a5a70','七玄'),1.45,5.3,1.3); b('qi2',250,910,qi_('#8f2f2a','#5f1f20','野狼'),1.45,5.3,1.3); return S
# ================= 场景 LR：落日峰顶，七玄殿前的死斗场 =================
RX,RZ0,RZ1=5.6,3.2,11.6 # 圈子：半宽、前、后
QS_=['#8fa3a0','#7d9396','#a3b0a4','#879b9c','#98a69c'] # 青石
def dian(w,cx,cz,hw,hd,pl,wh,ry,S,sign=None,big=True): # 一座石殿：台基高 pl，墙高 wh，脊高 ry
    ws=t_slabs('lr_qiang',6,3.6,.6,QS_,.22,1.2,(.7,1.4)); pf=t_slabs('lr_taiji',8,1.2,.4,['#a4ab9c','#b4b39e','#949f98'],.4,wm=(.8,1.4)); st=t_slabs('step',3.6,.34,.34,['#b4b19c','#c2bda2','#a9ab98'],.5,wm=(.6,1.1)); n=max(1,round(pl/.16)); e=1.5 if big else .7
    w.box(cx-hw-e,cx+hw+e,0,pl,cz-hd-e,cz+hd+e,pf,top=t_slabs('bplat_t',8,4,.8,wm=(.7,1.2))); steps(w,cx-(3. if big else 1.1),cx+(3. if big else 1.1),cz-hd-e,n-1,st); zf=cz-hd; dw=1.5 if big else .7; dh=pl+(3.4 if big else 2.4); tp=pl+wh
    N=max(1,round((hw-dw)/3.)); L=(hw-dw)/N
    for s in (-1,1):
        for i in range(N): a,b=sorted((cx+s*(dw+i*L),cx+s*(dw+(i+1)*L))); w.quad([(a,tp,zf),(b,tp,zf),(b,pl,zf),(a,pl,zf)],ws,(0,0,min(1,L/6+.1),1))
        x=cx+s*hw; w.quad([(x,tp,zf if s>0 else cz+hd),(x,tp,cz+hd if s>0 else zf),(x,pl,cz+hd if s>0 else zf),(x,pl,zf if s>0 else cz+hd)],ws)
    w.quad([(cx-dw,tp,zf),(cx+dw,tp,zf),(cx+dw,dh,zf),(cx-dw,dh,zf)],ws,(0,0,.5,.4)); w.quad([(cx-dw-.4,dh+.2,zf+1.2),(cx+dw+.4,dh+.2,zf+1.2),(cx+dw+.4,pl,zf+1.2),(cx-dw-.4,pl,zf+1.2)],t_dark('dark2',5.4,4.6) if big else t_wood('lr_men',2.,2.6,'#5a3a30',planks=6),L=(.62,0) if big else None)
    if big:
        dr=t_door()
        for s in (-1,1): a,b=cx+s*dw,cx+s*(dw-.5); p,q=(a,zf),(b,zf+1.1); (p,q)=(p,q) if s<0 else (q,p); w.quad([(p[0],dh,p[1]),(q[0],dh,q[1]),(q[0],pl,q[1]),(p[0],pl,p[1])],dr)
    co=t_slabs('lr_zhu',1.8,3.6,.9,['#93a5a2','#a6b2a8','#83979a'],.1,1.2,(.8,1.8)); xs=([dw+.7,hw*.62,hw-.25] if big else [hw-.2])
    for s in (-1,1):
        for x in xs: r_=.42 if big else .24; X=cx+s*x; w.cyl(X,zf-.9,r_*1.35,pl,pl+.26,pf,16); w.cyl(X,zf-.9,r_,pl+.24,tp,co,16)
    lt=t_slabs('lr_liang',8,.6,.6,['#7d9396','#8fa3a0'],.1,1.3,(1.6,2.4)); w.box(cx-hw-.3,cx+hw+.3,tp-.05,tp+.55,zf-1.35,cz+hd+.2,lt)
    if sign: w.box(cx-1.75,cx+1.75,tp-.75,tp+.45,zf-1.55,zf-1.42,t_sign(sign,3.5,1.2),lt)
    hiproof(w,cx,cz-.3,hw+1.9,hd+2.2,hw*.52,tp+.55,ry,.75 if big else .4,ux=hw+.3,uz=hd+1.05,S=S if big else None)
PR,PZ_=3.9,7.3 # 石盘半径、圆心
def pan_(g): # 圈子当中的石盘：一圈回纹、七颗星，七玄门的记号
    k=U*.7; C=PR*k; q=np.random.RandomState(9); pt=lambda r,a:[C+r*k*math.cos(a),C+r*k*math.sin(a)]; rg=lambda r:np.array([pt(r,a) for a in np.linspace(0,6.2832,140)])
    g.shp(rg(3.82)[:-1],'#a9ab9a',5,'#4e5550')
    for r0,r1,n,cs_ in ((3.28,3.82,30,('#9aa496','#b3b29c','#a5a893')),(1.45,3.12,14,('#b9b59f','#c6bd9f','#aeb0a0')),(0,1.32,5,('#8fa09b','#9caaa0','#869893'))):
        for i in range(n): a,b=6.2832*i/n+r0,6.2832*(i+1)/n+r0; A=[pt(r1,u) for u in np.linspace(a,b,8)]; B=[pt(max(r0,.02),u) for u in np.linspace(b,a,8)]; g.shp(np.array(A+B),cs_[q.randint(3)],2.2,'#5d635c')
    for r in (3.20,1.38): g.ln(rg(r),15,'#4f5f60',1,0,0,0); g.ln(rg(r),5,'#cdb878',.95,0,0,0)
    for i in range(30): a=6.2832*(i+.5)/30; x,y=pt(3.55,a); cloudscroll(g,x,y,20,'#59635c',2.6,1 if i%2 else -1)
    S7=[(-2.3,-.75),(-1.45,-1.15),(-.72,-.82),(.05,-.62),(.42,.35),(1.55,.72),(2.05,-.30)]; X=lambda p:[C+p[0]*k,C+p[1]*k]
    for a,b in zip(S7,S7[1:]): g.ln(np.array([X(a),X(b)]),9,'#4f5f60',.95,0,0,0); g.ln(np.array([X(a),X(b)]),3,'#e2cd8c',1,0,0,0)
    for p in S7: x,y=X(p); g.shp(El(x,y,.21*k,.21*k),'#4f6f74',3.4,'#38484a'); g.shp(El(x,y,.12*k,.12*k),'#f0dc9a',2,'#8a6f34')
    for _ in range(40): a,r=q.uniform(0,6.28),q.uniform(.3,3.7); x,y=pt(r,a); g.ln(cr([[x,y],[x+q.uniform(-20,20),y+14],[x+q.uniform(-26,26),y+34]],3),1.5,'#4e5550',.7,.1,.4)
def ri_(g): g.fill(El(150,150,148,148),g.rg([(0,'#fff6cf',1),(.42,'#ffe9a0',.95),(.5,'#ffcf74',.55),(1,'#ffb75a',0)],150,150,148)); g.fill(El(150,150,64,64),'#fffbe6')
def lr_build():
    w=World(sun=(-.70,.44,-.46)); S=luo(wuq(things_(tian7(tian(hxthings()))))); turf(w,'#a3a06c',('#b99a58','#8a9460'))
    yd=t_slabs('lr_di',20,18,1.05,['#b9b39c','#a9aa9c','#c6bb9b','#a2a69c','#b3a98e'],.22,.62,(.9,1.7))
    for i in (-2,-1,0,1):
        for j in range(-1,2): x=i*20+13; w.quad([(x,0,(j+1)*18-2),(x+20,0,(j+1)*18-2),(x+20,0,j*18-2),(x,0,j*18-2)],yd,(1,0,0,1) if i%2 else (0,0,1,1),fl=2)
    w.quad([(-PR,.012,PZ_+PR),(PR,.012,PZ_+PR),(PR,.012,PZ_-PR),(-PR,.012,PZ_-PR)],bake('lr_pan',2*PR*U*.7,2*PR*U*.7,pan_,1.3),fl=2)
    dian(w,0,29,8.4,3.6,1.6,5.0,12.4,S,'七玄殿')
    for s in (-1,1): dian(w,s*17.5,27.5,3.2,2.4,.64,3.0,6.6,S,big=False); dian(w,s*26,21,3.,2.4,.64,3.0,6.4,S,big=False)
    ye=t_slabs('lr_langan',4,.9,.45,['#b4b39e','#a4ab9c'],.3,1.2,(.8,1.4))
    for s in (-1,1):
        for z in range(-2,18,4): w.box(s*19.6-.18,s*19.6+.18,0,.95,z,z+4,ye)
    wd=t_wood('ykpost',.4,2.2,'#8a6644',edge=False); ro=bake('qx_sheng',80,190,shengzi,1.6)
    Q=[(-RX,RZ0),(-RX,6.),(-RX,8.8),(-RX,RZ1),(-1.9,RZ1+.25),(1.9,RZ1+.25),(RX,RZ1),(RX,8.8),(RX,6.),(RX,RZ0)]
    for x,z in Q: w.cyl(x,z,.10,0,1.28,wd,10,r1=.085)
    for (x0,z0),(x1,z1) in zip(Q,Q[1:]):
        for h in (1.06,.58): n=7; f=lambda u:(x0+(x1-x0)*u,h-.16*math.sin(math.pi*u),z0+(z1-z0)*u); [w.quad([(*f(i/n)[:1],f(i/n)[1]+.045,f(i/n)[2]-.02),(f((i+1)/n)[0],f((i+1)/n)[1]+.045,f((i+1)/n)[2]-.02),(f((i+1)/n)[0],f((i+1)/n)[1]-.045,f((i+1)/n)[2]-.02),(f(i/n)[0],f(i/n)[1]-.045,f(i/n)[2]-.02)],t_wood('lr_sheng',1.,.09,'#d9b67a',False),fl=3) for i in range(n)]
    return w,S
def lr_prop(w,S,cam):
    o=[]; q=np.random.RandomState(6)
    for x,z in ((-2.3,RZ1+.9),(2.3,RZ1+.9)): put(w,S,'huopen',x,z,cam,o)
    for i,(x,z) in enumerate(((-8.4,14.6),(-11.4,15.6),(-13.6,12.6))): put(w,S,'qi1',x,z,cam,o); put(w,S,'qi2',-x,z,cam,o)
    for k,x,z,s in (('pine',-23,16,1.2),('maple',-22,24,1.1),('pine',23,15,1.2),('maple',22,24.5,1.1),('pine',-12.5,33,1.1),('pine',12.5,33,1.1)): tree(w,k,x,z,cam,o,s)
    for _ in range(90): x,z=q.uniform(-18,18),q.uniform(0,22); (abs(x)>RX+.4 or z>RZ1+.5) and q.rand()<.55 and put(w,S,['tuft','leaf'][q.randint(2)],x,z,cam,o,q.uniform(.6,1.),fl=0)
    w.bill(bake('lr_ri',300,300,ri_,1.6),-44,120,34,34,cam,y=11,fl=36,out=o); mountains(w,o); return o
lib6.SETS6['LR']=(lr_build,wind3.grab(lr_prop))
LUO=dict(amb=(.92,.93,.99),sun=(.42,.76,1.24),lamps=[(-2.3,1.5,RZ1+.3,.10,.26,.48,3.6),(2.3,1.5,RZ1+.3,.10,.26,.48,3.6)],fog=('#f2c79c',16,120,.66),sky=sky('#86a3bf','#f8cf9c','#ffdf9a',-.42,.95),sat=1.02,bright=1.03) # 落日的光
ZUO=[('wang',-6.6,12.6,1.02),('qx0',-7.2,11.3,1.),('qx1',-8.3,12.4,1.),('qx0',-9.2,10.6,1.),('qx1',-7.0,9.9,1.),('qx1',-9.8,13.2,1.),('qx0',-6.9,8.4,1.),('qx0',-10.8,11.8,1.),('qx1',-8.0,7.2,1.)] # 七玄门在左
YOU=[('jia',4.5,12.6,1.12),('lang0',5.9,12.9,1.02),('lang1',2.9,13.2,1.),('lang1',7.3,11.4,1.02),('lang0',7.4,13.9,1.),('lang0',8.8,12.7,1.),('lang1',7.0,9.6,1.),('lang1',9.4,11.,1.),('lang0',7.2,8.0,1.)] # 野狼帮在右后，帮主站他正后头
def kan(c,zuo=None,you=None,skip=()): # 两边看热闹的；zuo/you 是这一边的表情参数
    for L,f,o in ((ZUO,False,zuo),(YOU,True,you)):
        for i,(n,x,z,s) in enumerate(L):
            if n in skip: continue
            c.M(n,x,z,size=s,flip=f,blink=i*.4,**dict(dict(eyes='open',mouth='flat',armR=-.2-.1*(i%3)),**(o or {})))
