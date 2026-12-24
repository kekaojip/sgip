# -*- coding: utf-8 -*-
"""《飞升考试》的人：每人一个轮廓，涂黑了也分得出。主要的六个，加一批考生。衣服照 chuanyue 的立体画法（liti、liti2）"""
import math,numpy as np,cv2
import people,soft
from leng import *
from leng import _svg
import chuanyue
from chuanyue import _raw,_lg,_T,liti,liti2,_c,C
from ink import mix
import xzl
_RS=np.random.RandomState
def cd(n,cloth,light,hair='#2b2a30',**k): C[n]=dict(dict(cloth=cloth,light=light,belt=mix(cloth,'#1a1018',.5),tie=mix(cloth,'#1a1018',.35),hair=hair,c1=cloth,c2=light),**k)
# ---------- 头上的东西：画在脑袋的坐标里，头心 (0,0) 半径 41。st=0 在脑袋后面，st=1 在前面；k 头转多少 ----------
_ob=soft.bun; HAT={}
def bun(P,O,c,ink,k,st):
    h=c.get('hat')
    if h: return HAT[h](P,O,c,ink,k,st,3.5*k)
    return _ob(P,O,c,ink,k,st)
soft.bun=bun
def fafa(who): # 披在背后的长发，画在身子后面
    c=C[who]
    def f(P,O,ink,G,E):
        if o_rear[0]: return
        h=c['hair']; l=mix(h,'#ffe0ea',.35) if h<'#9' else mix(h,'#6a86b8',.45); G('translate(0 -135)'); P('M-42 -10C-64 26 -62 66 -54 104C-42 92 -34 100 -26 96L26 96C36 100 44 92 55 102C62 66 64 26 42 -10Z',h); P('M-49 16C-57 48 -54 76 -50 90M-40 30C-44 56 -40 76 -38 88M49 16C57 46 54 74 50 88M40 30C45 54 42 74 39 88',None,l,2.4,.75); E()
    return people._n(f,'fafa'+who)
o_rear=[False]
def tan_(O,c,st): st==1 and c.get('tan') and O(0,0,41,40,c.get('tanc','#b07c48'),op=c['tan'])
def ears(P,O,k):
    for e in (-1,1):
        v=max(0.,min(1.,.75-e*k*.75)); x=e*(41-5*abs(k))
        if v>.05: O(x,8,6*v,7,'#fffdf4'); v>.6 and P(f'M{x+e*3:.1f} 5q{-e*4} -3 {-e*5} 1t{e*2} 5',None,'#c9b494',.9,.8)
def cap_hair(P,c,x,d=0): # 贴着头皮的一层头发，两鬓往下
    h=c['hair']; l=mix(h,'#fff0dc',.34); P(f'M-42 {8+d}C-47 -44 -20 -48 0 -48S47 -44 42 {8+d}C39 -6 32 -20 {8+x} -24C{-14+x} -23 -36 -10 -42 {8+d}Z',h); P('M-31 -27C-24 -38 -14 -43 0 -43.5',None,l,2.,.7)
def h_fang(P,O,c,ink,k,st,x): # 方巾：高高的黑帽子
    tan_(O,c,st)
    if st==0: P(f'M{-30-x} -20L{-27-x} -74L{27-x} -78L{31-x} -20Z','#17181d'); P(f'M{24-x} -76L{27-x} -78L{31-x} -20L{26-x} -20Z','#3a3c46'); P(f'M{-31-x} -40q-16 10 -14 34q8 -10 16 -14Z','#101115'); return
    ears(P,O,k); cap_hair(P,c,x); P(f'M-39 -20C-26 -34 26 -36 39 -20L{33} -37Q0 -50 -33 -37Z','#23252c'); P('M-37 -22C-24 -33 24 -35 37 -22',None,'#6a5a34',2.6); P(f'M{-6+x} -46h13v13h-13Z','#3f8f78'); P(f'M{-4+x} -44h5v4h-5Z','#a8ead4',op=.8)
def h_guan(P,O,c,ink,k,st,x): # 道冠：金莲花
    tan_(O,c,st)
    if st==0: O(-x,-46,17,14,c['hair']); return
    ears(P,O,k); cap_hair(P,c,x); g,l,d='#d9a13a','#ffe39a','#8a5a1c'; P(f'M{-19} -44Q{-24} -60 {-13} -66Q-8 -60 -7 -54Q-5 -68 0 -74Q5 -68 7 -54Q8 -60 13 -66Q24 -60 19 -44Q0 -38 -19 -44Z',g); P('M-6 -46Q-5 -64 0 -72Q1 -58 -1 -45Z',l,op=.8); P('M-19 -44Q0 -38 19 -44L18 -48Q0 -43 -18 -48Z',d); P('M-30 -55h60',None,'#5fae98',3.2); O(-31,-55,3.6,3.6,'#bfeeda')
def h_douli(P,O,c,ink,k,st,x): # 斗笠
    tan_(O,c,st)
    if st==0: P('M-66 -14Q0 8 66 -14Q0 -34 -66 -14Z','#7a5628'); return
    ears(P,O,k); cap_hair(P,c,x); P('M-68 -15Q-40 -34 -3 -78Q4 -78 6 -76Q40 -34 68 -15Q0 5 -68 -15Z','#cf9f55'); P('M6 -76Q40 -34 68 -15Q40 -7 20 -5Q22 -44 6 -76Z','#efcd86',op=.7); P('M-68 -15Q-40 -34 -3 -78Q-20 -40 -34 -7Q-52 -9 -68 -15Z','#8f6428',op=.55); [P(f'M1 -76Q{a*.45} -44 {a} {-15+7*(1-(a/68)**2):.0f}',None,'#8f6428',1.3,.7) for a in (-46,-24,0,24,46)]; [P(f'M{-a} {-15-b}Q0 {-15-b+18*a/68:.0f} {a} {-15-b}',None,'#8f6428',1.2,.6) for a,b in ((52,10),(36,24),(20,42))]
def h_guang(P,O,c,ink,k,st,x): # 光头，九个戒疤
    tan_(O,c,st)
    if st==0: return
    ears(P,O,k); O(-12,-24,13,7,'#ffffff',op=.55); [O(x+a,b,2.3,1.8,'#a87b5c',op=.8) for a,b in ((-9,-33),(0,-34),(9,-33),(-9,-27),(0,-28),(9,-27))]
def h_wusha(P,O,c,ink,k,st,x): # 乌纱帽，两根长翅
    tan_(O,c,st)
    if st==0: P('M-34 -26Q-60 -34 -88 -30Q-60 -24 -34 -20ZM34 -26Q60 -34 88 -30Q60 -24 34 -20Z','#1d1e24'); P(f'M-24 -34Q-24 -66 {-x} -66T24 -34Z','#23242c'); return
    ears(P,O,k); cap_hair(P,c,x,-6); P('M-41 -14C-44 -50 -18 -54 0 -54S44 -50 41 -14Q0 -28 -41 -14Z','#23242c'); P('M8 -52C26 -50 36 -40 38 -24C30 -36 20 -42 6 -43Z','#5a5e70',op=.7); P('M-41 -14Q0 -28 41 -14L40 -20Q0 -34 -40 -20Z','#0f1014'); O(x,-31,6,6,'#3f8f78'); O(x-1.5,-32.5,2.4,2.2,'#c8f4e2')
def h_shuang(P,O,c,ink,k,st,x): # 双丫髻小姑娘
    h=c['hair']; l=mix(h,'#ffd8b8',.4); tan_(O,c,st)
    if st==0: [(O(s*33,-37,18,17,h),P(f'M{s*33-10} -42q6 -8 14 -6',None,l,2.,.7)) for s in (-1,1)]; P('M-42 -4C-52 24 -46 40 -40 46L-28 30ZM42 -4C52 24 46 40 40 46L28 30Z',h); return
    ears(P,O,k); P(f'M-42 8C-48 -46 -18 -50 0 -50S48 -46 42 8C41 -4 38 -12 {30+x*.4} -18Q{16+x} -12 {x} -13T{-30+x*.4} -18C-38 -12 -41 -4 -42 8Z',h); P('M-28 -31C-20 -42 -8 -45 4 -44',None,l,2.4,.7); [(O(s*24,-29,6.4,5.4,c['tie']),O(s*24-1.5,-30.5,2.2,1.8,'#fff',op=.7)) for s in (-1,1)]
def h_pi(P,O,c,ink,k,st,x): # 披肩长发
    h=c['hair']; l=mix(h,'#ffe0ea',.38); tan_(O,c,st)
    if st==0: O(-x,-46,13,11,h); return
    ears(P,O,k); P(f'M-43 16C-50 -46 -20 -51 0 -51S50 -46 43 16C40 0 36 -14 {10+x} -29C{-2+x} -16 -34 -10 -43 16Z',h); P('M-30 -29C-22 -41 -10 -45 2 -45',None,l,2.4,.7)
    g=c.get('zan','#ffd35a'); P(f'M{10} -48L38 -62',None,g,3.2); O(40,-63,6,6,mix(g,'#ffffff',.4)); P('M40 -57v11',None,g,1.6); O(40,-44,2.8,3.6,c['tie'])
def h_mao(P,O,c,ink,k,st,x): # 皮帽子，两只角
    tan_(O,c,st); f,d,l='#7a5232','#4a2f1c','#b98a5a'
    if st==0: [P(f'M{s*30} -34Q{s*62} -40 {s*60} -76Q{s*46} -56 {s*22} -50Z','#efe3c6') for s in (-1,1)]; [P(f'M{s*30} -34Q{s*62} -40 {s*60} -76Q{s*54} -48 {s*28} -42Z','#b8a078',op=.6) for s in (-1,1)]; return
    P('M-42 -10C-46 -52 -18 -56 0 -56S46 -52 42 -10Q0 -26 -42 -10Z',f); P('M6 -54C26 -52 36 -40 38 -24C28 -38 18 -44 4 -45Z',l,op=.6)
    for i in range(13): a=-43+i*7.2; y=-13-9*(1-(a/43)**2); O(a,y,6.4,7.4,l if i%2 else mix(l,f,.45)); P(f'M{a-3} {y+4}l2 6M{a+2} {y+4}l1 6',None,d,1.2,.5)
    [P(f'M{s*36} -14C{s*50} 0 {s*48} 22 {s*40} 30C{s*34} 18 {s*36} 4 {s*36} -14Z',f) for s in (-1,1)]
def h_gui(P,O,c,ink,k,st,x): # 鬼面具推在头顶，红发
    h=c['hair']; tan_(O,c,st)
    if st==0: P('M-40 -8C-58 10 -58 44 -66 62C-46 58 -34 50 -26 36L26 36C34 50 46 58 66 62C58 44 58 10 40 -8Z',h); [P(f'M{a} -18L{a*1.55:.0f} {-74+abs(a)*.5:.0f}L{a+14} -18Z',h) for a in (-36,-22,-6,10,24)]; return
    ears(P,O,k); cap_hair(P,c,x)
    P(f'M{x-22} -58Q{x} -68 {x+22} -58Q{x+26} -36 {x+10} -22Q{x} -16 {x-10} -22Q{x-26} -36 {x-22} -58Z','#f4efe2'); P(f'M{x+4} -63Q{x+22} -60 {x+22} -50Q{x+22} -34 {x+8} -22Q{x+12} -44 {x+4} -63Z','#c9bfa8',op=.6); [P(f'M{x+s*4} -46Q{x+s*10} -54 {x+s*17} -49Q{x+s*12} -40 {x+s*4} -46Z','#1a1014') for s in (-1,1)]; [P(f'M{x+s*18} -58L{x+s*28} -76L{x+s*10} -63Z','#c5281c') for s in (-1,1)]; P(f'M{x-9} -33Q{x} -28 {x+9} -33L{x+6} -26L{x+3} -30L{x} -25L{x-3} -30L{x-6} -26Z','#c5281c')
def h_jing(P,O,c,ink,k,st,x): # 白绸带蒙眼，白长发，玉耳机
    h=c['hair']; d=mix(h,'#6a86b8',.45)
    if st==0: O(-x*.6,-50,15,13,h); P(f'M{-x*.6-14} -43h28v6h-28Z','#2f8f78'); return
    P(f'M-43 14C-50 -46 -20 -51 0 -51S50 -46 43 14C41 0 38 -12 {28+x*.5} -20C{18+x} -30 {8+x} -30 {2+x} -36C{-6+x} -26 -34 -18 -43 14Z',h); P(f'M{2+x} -36C{-6+x} -26 -30 -20 -40 2M{2+x} -36C{10+x} -28 30 -26 39 0',None,d,1.8,.7); P('M-30 -31C-22 -43 -10 -46 2 -46',None,'#ffffff',3.,.9)
def bandm(P,O,ink,G,E): # 绸带盖在眼睛上，耳机最外面
    P('M-54 -12Q12 -2 64 -13L66 11Q12 22 -54 11Z','#b9c4dc'); P('M-54 -13Q12 -3 64 -14L65 8Q12 19 -54 8Z','#fbfcff'); P('M-52 -4Q12 5 64 -5M-52 3Q12 13 64 2',None,'#b4bfd8',1.6,.9); P('M-54 -13Q-30 -8 -12 -7L-14 13Q-34 12 -54 8Z','#93a2c4',op=.45)
def erji(P,O,ink,G,E): # 玉耳机，头心在 (0,-135)
    G('translate(0 -135)'); P('M-45 0C-50 -58 -22 -61 0 -61S50 -58 45 0',None,'#10352e',10); P('M-45 0C-50 -58 -22 -61 0 -61S50 -58 45 0',None,'#3fae92',6.4); P('M-38 -34C-28 -54 -14 -58 4 -58',None,'#c8ffe9',2.2,.9)
    for s in (-1,1): P(f'M{s*36} -16Q{s*40} -22 {s*50} -20Q{s*60} -14 {s*60} 3T{s*50} 25Q{s*40} 26 {s*36} 20Z','#14463c'); O(s*51,2,10.5,19,'#3fae92'); O(s*52,2,7,14,'#7fe8cc'); O(s*52,2,3.6,8,'#14463c'); O(s*50,-6,2.4,5,'#ffffff',op=.8)
    E()
for k,f in dict(fang=h_fang,guan=h_guan,douli=h_douli,guang=h_guang,wusha=h_wusha,shuang=h_shuang,pi=h_pi,mao=h_mao,gui=h_gui,jing=h_jing).items(): HAT[k]=f
# ---------- 脸上的 ----------
def hu_da(col='#2a1c18'): # 络腮大胡子
    l=mix(col,'#ffd0a0',.28)
    def f(P,O,ink,G,E): P('M-28 10C-26 26 -6 14 13 17C32 14 50 26 54 8C60 40 44 62 13 72C-16 62 -34 40 -28 10Z',col); P('M-16 34C-10 50 0 58 10 62M40 32C36 48 28 56 20 61M12 36v24',None,l,2.2,.6); P('M13 14Q-4 6 -14 20Q2 26 13 20Q26 26 40 20Q30 6 13 14Z',mix(col,l,.4)); O(13,25,5.5,3.4,'#7a2f28')
    return people._n(f,'huda'+col)
def hu_shan(col='#d8d2c6'): # 山羊胡，眉毛耷拉
    d=mix(col,'#5a4a44',.4)
    def f(P,O,ink,G,E): P('M7 27Q13 32 21 27Q23 46 15 66Q7 48 7 27Z',col); P('M14 32Q17 46 15 62',None,d,1.4,.7); P('M12 16Q2 14 -7 28Q4 24 12 20ZM16 16Q26 14 35 28Q24 24 16 20Z',col); P('M-14 -6Q-4 -15 7 -10Q-3 -8 -13 -1ZM19 -10Q30 -15 40 -6L39 -1Q29 -8 19 -10Z',d); P('M-13 14q6 4 12 3M39 14q-6 4 -11 3',None,'#b08a68',1.6,.8)
    return people._n(f,'hushan'+col)
def hu_ba(P,O,ink,G,E): P('M12 15Q2 11 -8 19Q-14 22 -17 16Q-16 28 -5 25Q6 24 12 19ZM15 15Q25 11 35 19Q41 22 44 16Q43 28 32 25Q21 24 15 19Z','#2b2329')
def sha_(P,O,ink,G,E): P('M-28 12Q13 20 53 11Q54 38 36 58Q13 68 -9 58Q-28 40 -28 12Z','#ffffff',op=.78); P('M-28 12Q13 20 53 11L53 15Q13 24 -28 16Z','#e8b8c8'); P('M-14 24Q-10 44 0 58M40 24Q36 44 26 58',None,'#c9b8d4',1.4,.7)
def pang(P,O,ink,G,E): O(-17,18,9,6.5,'#ff9a84',op=.55); O(39,17,7,6,'#ff9a84',op=.5); hu_ba(P,O,ink,G,E); P('M-12 -8Q-3 -17 8 -11M18 -11Q29 -17 38 -8',None,'#2b2329',4.2)
# ---------- 衣服 ----------
LONG='M-20 -98Q0 -106 17 -97C22 -84 23 -70 24 -60L31 -5Q0 5 -31 -5L-24 -60C-24 -74 -24 -86 -20 -98Z'
def pao(who,long=False,trim=None,sash=None,pat=None,deep=False,rear=False): # 交领袍子
    c=C[who]; a=c['c1']; T=LONG if long else _T; tr=trim or mix(a,'#fff4d8',.6); sa=sash or mix(a,'#160e14',.55)
    def f(P,O,ink,G,E):
        if long: b,h,d=mix(a,'#160c18',.45),mix(a,'#ffd9a0',.30),mix(a,'#140a14',.62); _raw(G,E,'<defs>'+_lg(who+'a',-28,-60,30,-46,(0,b,1),(.38,a,1),(.74,h,1),(1,mix(a,h,.3),1))+_lg(who+'b',0,-104,0,-74,(0,'#1a0c14',.62),(1,'#1a0c14',0))+_lg(who+'c',0,-40,0,0,(0,'#1a0c14',0),(1,'#1a0c14',.42))+'</defs>'); P(T,f'url(#{who}a)'); [P(f'M{x} -58Q{x*1.2:.0f} -30 {x*1.4:.0f} -4',None,d,w,.6) for x,w in ((-15,2.2),(-5,1.6),(7,1.6),(16,2.2))]; [P(f'M{x+2.4} -56Q{(x+2)*1.2:.0f} -30 {(x+2)*1.4:.0f} -5',None,h,1.5,.55) for x in (-15,-5,7,16)]
        else: d,h=liti(P,G,E,who,a)
        if pat: pat(P,O)
        if long: P(T,f'url(#{who}b)'); P(T,f'url(#{who}c)'); P('M-31 -5Q0 5 31 -5L29.5 -13Q0 -3 -29.5 -13Z',tr)
        else: liti2(P,who,d,h,bool(pat)); P('M-29 -44Q0 -34 29 -44L28.4 -50Q0 -40 -28.4 -50Z',tr)
        if rear: P('M-17 -100Q0 -90 15 -100L17 -96Q0 -84 -19 -96Z',tr)
        elif deep: P('M-9 -103L2 -68L12 -103Z','#f3e2cc'); P('M-9 -103L-3 -86Q3 -90 7 -86L12 -103Z','#b8987c',op=.6); P('M-10 -104L-18 -98L-1 -63L5 -66ZM13 -104L18 -98L4 -63L-1 -68Z',d,op=.5); P('M-11 -105L-19 -99L-2 -65L4 -68ZM13 -105L19 -99L4 -65L0 -71Z',tr)
        else: P('M12 -104L18 -98L-7 -64L-14 -68Z',d,op=.55); P('M-11 -104L-18 -98L-2 -80L4 -86Z',mix(tr,'#000000',.18)); P('M12 -106L19 -99L-6 -66L-13 -70Z',tr); P('M12 -106L15 -103L-10 -68.5L-13 -70Z','#ffffff',op=.35)
        P('M-24.6 -68Q0 -58 24.6 -68L25.4 -58Q0 -48 -25.4 -58Z',mix(sa,'#000000',.45),op=.6); P('M-24.6 -70Q0 -60 24.6 -70L25.2 -61Q0 -51 -25.2 -61Z',sa); P('M-24 -68.4Q0 -58.6 24 -68.4',None,mix(sa,'#fff0c8',.5),1.4,.8)
        if not rear: P('M-7 -65h13v11h-13Z',mix(tr,'#c98a2e',.4)); P('M-5 -63.4h5v4h-5Z','#ffffff',op=.6)
    return people._n(f,f'pao{who}{int(rear)}')
def dian_(col,n=14,r=2.6,seed=1,long=False): # 团花
    q=_RS(seed); pts=[(q.uniform(-20,20),q.uniform(-94,-46 if not long else -14)) for _ in range(n)]
    return lambda P,O:[(O(x,y,r,r,col,op=.9),O(x,y,r*.4,r*.4,'#fff',op=.7)) for x,y in pts]
def yun_(col): return lambda P,O:[P(f'M{x} {y}q4 -6 8 0q5 -4 6 2q-3 4 -14 2q-3 -2 0 -4Z',col,op=.8) for x,y in ((-21,-54),(8,-50),(-10,-86),(12,-80),(-18,-74))]
def wear(who,**k):
    ph=dict(people.LOOK.get(who,{})); kk=k.pop('extra',{}); ph.update(beltItems=pao(who,**k),**kk); C[who].get('hat') in('pi','jing') and ph.update(back=fafa(who)); people.LOOK[who]=ph; REAR[who]=pao(who,**{**k,'rear':True})
REAR={}; _p1=soft.person
def _per(g,who,o,*a):
    o_rear[0]=bool(o.get('rear'))
    if o.get('rear') and who in REAR: o=dict(o,beltItems=REAR[who]); o.pop('faceExtra',None); (C[who].get('hat') and o.update(over=houtou(who)))
    return _p1(g,who,o,*a)
soft.person=_per
def houtou(who): # 背影：脑后的头发和帽子
    c=C[who]
    def f(P,O,ink,G,E):
        G('translate(0 -135)'); h=c['hat']; H_=c['hair']; l=mix(H_,'#fff0dc',.3)
        if h=='guang': O(0,0,41,40,'#f6eadb'); P('M-16 24q16 8 32 0',None,'#cdb79c',2)
        elif h=='douli': HAT['douli'](P,O,c,ink,0,1,0)
        elif h in('pi','jing'): P('M-43 -8C-60 30 -54 74 -46 94C-20 86 20 86 46 94C54 74 60 30 43 -8C40 -52 -40 -52 -43 -8Z',H_); [P(f'M{x} -20Q{x*1.4:.0f} 30 {x*1.2:.0f} 80',None,l,2.,.5) for x in (-26,-8,10,28)]
        elif h=='shuang': [O(s*33,-37,18,17,H_) for s in (-1,1)]; O(0,0,42,41,H_); P('M0 -40V38M-30 -20Q-10 10 -30 30M30 -20Q10 10 30 30',None,l,1.6,.6)
        elif h=='wusha': P('M-34 -22Q-60 -30 -88 -26Q-60 -20 -34 -16ZM34 -22Q60 -30 88 -26Q60 -20 34 -16Z','#1d1e24'); P('M-43 2C-46 -52 -18 -58 0 -60S46 -52 43 2Q0 18 -43 2Z','#23242c'); P('M-24 -36Q-22 -68 0 -68T24 -36Z','#30323e')
        elif h=='mao': P('M-43 10C-46 -52 -18 -56 0 -56S46 -52 43 10Q0 26 -43 10Z','#7a5232'); [O(-41+i*7,8+6*(1-((-41+i*7)/41)**2),6,7,'#b98a5a') for i in range(13)]; [P(f'M{s*30} -34Q{s*62} -40 {s*60} -76Q{s*46} -56 {s*22} -50Z','#efe3c6') for s in (-1,1)]
        elif h=='fang': P('M-31 -6L-28 -74L28 -78L32 -6Q0 6 -31 -6Z','#23252c'); P('M-34 -14Q0 0 34 -14',None,'#6a5a34',2.6)
        elif h=='guan': HAT['guan'](P,O,dict(c),ink,0,0,0); P('M-19 -36Q-24 -56 -13 -62Q-8 -56 -7 -50Q-5 -64 0 -70Q5 -64 7 -50Q8 -56 13 -62Q24 -56 19 -36Q0 -30 -19 -36Z','#d9a13a')
        elif h=='zi':
            piao(P); O(0,0,41,40,'#7a4c96'); P('M2 -40C22 -40 36 -28 40 -12Q24 -6 10 -14Q-2 -26 2 -40Z','#a57bbd',op=.45); P('M-42.5 -13Q0 -7 42.5 -13L43 13Q0 20 -43 13Z','#a8977c'); P('M-42.5 -14Q0 -8 42.5 -14L43 11.5Q0 18.5 -43 11.5Z','#f3e9d0'); P('M-42.5 -14Q-22 -10 -4 -10.4L-4 15.6Q-24 15 -43 11.5Z','#cdbd9c',op=.6); P('M-38 -16Q-20 -2 -6 -2M38 -16Q20 -2 8 -2',None,'#fff8e6',3.4); P('M-9 -7L9 -7L11 5L5 10H-5L-11 5Z','#e6d9b8','#a3937a',1.6)
        elif h=='gui': P('M-43 -4C-58 14 -58 46 -66 62C-30 52 30 52 66 62C58 46 58 14 43 -4C40 -50 -40 -50 -43 -4Z',H_)
        E()
    return f
def ga(who,**k): people.LOOK[who]=dict(people.LOOK.get(who,{}),**k)
def both(*F):
    F=[f for f in F if f]
    return people._n(lambda P,O,ink,G,E:[f(P,O,ink,G,E) for f in F],'b'+'_'.join(getattr(f,'__name__','x') for f in F))
# ================= 主要的六个 =================
# 向之礼：用他人物志那一版（黄衫、白胡子），矮，驼背，扫帚不离手
C['xiang']=dict(C['xzl']); people.LOOK['xiang']=dict(people.LOOK['xzl'])
def zhou_(P,O,ink,G,E): # 大扫帚
    G('translate(1 42) rotate(4)'); P('M-3 -96h6v116h-6Z','#8a6230'); P('M-3 -96h2.4v116h-2.4Z','#d9ac66'); P('M-11 14H12L24 50Q0 58 -23 50Z','#b8904c'); [P(f'M{-9+i*3} 18Q{-14+i*4.4} 36 {-21+i*6.6} 51',None,'#76521f' if i%2 else '#ecca84',1.8,.8) for i in range(7)]; P('M-11 18h23M-12 24h25',None,'#a8402e',3.2); E()
# 墨大夫：又高又瘦，一身墨绿黑袍拖地，方巾，山羊胡，脸蜡黄，腰上药葫芦
cd('mo','#2f3f3c','#4c605a',hair='#8d8a86',hat='fang',tan=.30,tanc='#c9a24a'); 
def hulu(P,O,ink,G,E): G('translate(17 -50) rotate(-8)'); O(0,18,12,13,'#8f4a1c'); O(0,0,7.5,8,'#8f4a1c'); O(1.5,17,9,10.5,'#d98a3c'); O(1.2,0,5.4,6.4,'#d98a3c'); O(4,13,3,4.4,'#ffdca0',op=.8); P('M-2.4 -12h5v5h-5Z','#5a3a1c'); P('M-8 8Q0 12 8 8',None,'#c5281c',3); P('M-6 17h12v8h-12Z','#fff4d8'); P('M-3 21h6M0 18.4v5.4',None,'#c5281c',1.6); E()
wear('mo',long=True,trim='#7f8f6a',sash='#1a2422',extra=dict(faceExtra=hu_shan('#cfc9bd')))
_mb=people.LOOK['mo']['beltItems']; ga('mo',beltItems=both(_mb,hulu))
# 于坤：圆滚滚，大红团花袍，八字胡，嘴不停
cd('yu','#c8342a','#e04a38',hair='#2b2329',belt='#c8342a')
def dudu(rear): # 大肚子
    def f(P,O,ink,G,E):
        T='M-20 -98Q0 -107 18 -97C40 -90 49 -72 48 -56C48 -36 30 -24 0 -23S-49 -36 -48 -56C-49 -74 -40 -92 -20 -98Z'; _raw(G,E,'<defs><radialGradient id="yk" gradientUnits="userSpaceOnUse" cx="4" cy="-62" r="58" fx="18" fy="-76"><stop offset="0" stop-color="#ff8462"/><stop offset=".45" stop-color="#d63c2e"/><stop offset="1" stop-color="#7a1520"/></radialGradient>'+_lg('yk2',0,-104,0,-80,(0,'#4a0a12',.6),(1,'#4a0a12',0))+'</defs>'); P(T,'url(#yk)')
        if not rear:
            for x,y,r in ((-26,-76,8),(27,-74,8),(-32,-46,7.5),(32,-45,7.5),(0,-35,8)): O(x,y,r,r,'#f2b843',op=.9); O(x,y,r*.68,r*.68,'#d63c2e'); O(x,y,r*.4,r*.4,'#ffe08a')
        else:
            for x,y,r in ((0,-72,13),(-30,-52,7),(30,-52,7)): O(x,y,r,r,'#f2b843',op=.9); O(x,y,r*.7,r*.7,'#d63c2e'); O(x,y,r*.4,r*.4,'#ffe08a')
        P(T,'url(#yk2)'); P('M-47 -54Q0 -34 47 -54L46 -45Q0 -25 -46 -45Z','#5a0f18',op=.5); P('M-48 -57Q0 -37 48 -57L47 -48Q0 -28 -47 -48Z','#2f5f8a'); P('M-47 -55Q0 -35 47 -55',None,'#9fd0f0',1.6,.8)
        if not rear: O(0,-43,9,8,'#a8741c'); O(0,-44,7.6,6.6,'#ffd35a'); O(-2,-46,2.6,2.,'#fff',op=.8); P('M12 -106L20 -98L-8 -72L-15 -78Z','#5a0f18',op=.5); P('M-11 -105L-19 -98L-3 -84L4 -90Z','#d8a030'); P('M12 -108L20 -100L-7 -75L-14 -81Z','#ffd35a')
        P('M-41 -33.5Q0 -17 41 -33.5L37 -29Q0 -13 -37 -29Z','#ffd35a',op=.95)
    return people._n(f,'dudu%d'%rear)
people.LOOK['yu']=dict(beltItems=dudu(0),faceExtra=pang); REAR['yu']=dudu(1)
def shan_(P,O,ink,G,E): G('translate(1 46) rotate(8)'); P('M-2 -4h5v18h-5Z','#6b3f1c'); P('M0 14Q-34 26 -40 52Q-20 66 0 64T41 52Q34 26 1 14Z','#f6ead0'); [P(f'M0 16L{-36+i*12} {52+10*(1-abs(i-3)/3):.0f}',None,'#b98a4a',1.6,.8) for i in range(7)]; P('M-40 52Q-20 66 0 64T41 52',None,'#c8342a',3); E()
# 韩立：青衣，肤色深，背一个随时能走的大包袱，腰上两只储物袋
def baofu(P,O,ink,G,E):
    P('M-50 -58C-58 -96 -34 -128 0 -126C36 -128 58 -96 50 -58C30 -44 -30 -44 -50 -58Z','#5a3420'); P('M-46 -62C-52 -96 -32 -122 0 -121C30 -122 50 -98 46 -64C24 -56 -20 -52 -46 -62Z','#b8793f'); P('M8 -120C32 -118 48 -96 45 -68C36 -92 24 -106 2 -110Z','#e8b070',op=.7); [P(f'M{x-4} {y}h8M{x} {y-4}v8',None,'#fff0cc',2.2,.75) for x,y in ((-36,-84),(-40,-68),(38,-86),(42,-72))]
def dai(P,O,ink,G,E): P('M-20 -98Q-2 -84 20 -66',None,'#4a2a18',7,.7); P('M-20 -100Q-2 -86 20 -68',None,'#c98a4c',5.4); P('M-2 -92L-14 -84L-8 -78L2 -84L8 -74L15 -78L6 -90Z','#a8662e'); O(1,-87,5,4.4,'#e0a866')
C['hanli'].update(cloth='#2a7a9a',light='#58b0cc',c1='#2a7a9a',c2='#58b0cc'); people.LOOK['hanli']=dict(people.LOOK['hanli'],back=baofu,front=None); wear('hanli',trim='#cfe0e2',sash='#26404e',extra={}); ga('hanli',beltItems=both(people.LOOK['hanli']['beltItems'],dai,people.pouches(2)))
def hanbei(P,O,ink,G,E): REAR0(P,O,ink,G,E); baofu(P,O,ink,G,E); P('M-8 -122L-22 -138L-2 -130L16 -140L10 -121Z','#d99a5c'); O(1,-122,8,6,'#8a5226')
REAR0=REAR['hanli']; REAR['hanli']=hanbei
# 你：橘卫衣，加红袖章和哨子
def zhang(P,O,ink,G,E): G('translate(0 21)'); P('M-13 -8Q0 -4 14 -8L14.6 12Q0 16 -13.6 12Z','#8f1a14'); P('M-13 -10Q0 -6 14 -10L14.4 9.5Q0 13.5 -13.4 9.5Z','#e23a2c'); P('M-12.6 -7.6Q0 -3.6 13.6 -7.6M-13 7Q0 11 14 7',None,'#ffd35a',1.5); P('M-8 -3h5.6M-8 1h5.6M-8 5h5.6M-5.2 -4.6v11M1 -3.4h7.6M1 .6h7.6M4.6 -5v11.4M2 5l6 1',None,'#ffe9a0',1.7); E()
def shao(P,O,ink,G,E): P('M-12 -90Q0 -66 11 -90',None,'#c5281c',2.6); P('M-6 -72h12v7h-7q-1 5 -6 4t-3 -8Z','#d9a13a'); P('M-4 -71h9v2.4h-9Z','#fff0b0')
ga('ni',beltItems=both(people.LOOK['ni']['beltItems'],shao),handL=zhang)
# 大衍神君：只剩神魂，白发白袍，白绸带蒙着眼，戴一副玉耳机
cd('dayan','#dfe6f4','#ffffff',hair='#eef3ff',belt='#2f8f78',hat='jing')
wear('dayan',trim='#5fc2a6',sash='#2f8f78',deep=True,pat=yun_('#b8c8e4'),extra=dict(faceExtra=bandm,over=erji))
# 紫皮蒙眼的那位：用户 2026-12-24 给的图，打碟那场里跟大家一起转圈跳。大衍神君不是他，神君的样子不许动
SKIN={'zipi':('#8a5fa6','#7a4c96','#4b2a63','#7d5199','#5e3a78')} # 亮、中、暗、手、腮红
_p2=soft.person
def _perz(g,who,o,*a):
    if who in SKIN: o=dict(o,rig=dict(o['rig'],tail=()))
    n0=len(g.d); r=_p2(g,who,o,*a)
    if who in SKIN:
        l,m,d,h,b=SKIN[who]; g.d[:]=[q.replace('#fffdf4',l).replace('#f5f1e4',m).replace('#e2d3b8',d) if i>=n0 else q for i,q in enumerate(g.d)]; r=r.replace('#fffdf4',h).replace('#f2a58f','none')
    return r
soft.person=_perz
def piao(P,sw=0.): # 布条两头，从脑后往上飘
    P('M-38 -8C-62 -20 -70 -48 -60 -62C-52 -74 -38 -72 -28 -69C-40 -68 -52 -62 -54 -50C-55 -36 -46 -24 -36 -15Z','#e8dcc0'); P('M-38 -8C-62 -20 -70 -48 -60 -62C-64 -44 -56 -22 -36 -12Z','#a8977c',op=.75); P('M-58 -58C-60 -40 -52 -24 -40 -14',None,'#fff8e4',1.6,.7)
    P('M38 -10C52 -18 52 -34 51 -48C50 -62 60 -76 74 -82C68 -72 70 -62 68 -50C66 -32 56 -16 41 -3Z','#f2e8cf'); P('M41 -3C56 -16 66 -32 68 -50C70 -62 68 -72 74 -82C70 -74 63 -66 61 -52C59 -34 52 -20 41 -10Z','#b8a888',op=.6); P('M44 -14C54 -24 55 -40 55 -52C56 -64 62 -72 68 -77',None,'#ffffff',1.5,.7)
def h_zi(P,O,c,ink,k,st,x):
    if st==0: piao(P); return
    P('M2 -40C22 -40 36 -28 40 -12Q24 -6 10 -14Q-2 -26 2 -40Z','#a57bbd',op=.45); P('M-30 -22C-24 -32 -14 -37 -2 -38',None,'#c8a6dc',2.2,.5)
    P('M-42.5 -13Q0 -7 42.5 -13L43 13Q0 20 -43 13Z','#a8977c'); P('M-42.5 -14Q0 -8 42.5 -14L43 11.5Q0 18.5 -43 11.5Z','#f3e9d0'); P('M-42.5 -14Q-22 -10 -4 -10.4L-4 15.6Q-24 15 -43 11.5Z','#cdbd9c',op=.6); P('M-42.6 -8Q0 -2 42.6 -8M-42.8 -1Q0 5.4 42.8 -1M-43 6Q0 12.6 43 6',None,'#a8977c',1.1,.8)
HAT['zi']=h_zi
def bandz(P,O,ink,G,E): # 抿着的嘴、胡子
    G('translate(10.5 0)'); P('M-11 26Q3 21 17 26L16 40Q3 46 -9 40Z','#4a2a60',op=.75); [P(f'M{-8+i*5.6:.1f} {27.5-(1 if i in(1,2,3) else 0)}L{-6+i*4.6:.1f} {39.5+(1.5 if i in(1,2,3) else 0)}',None,'#2c1740',1.7,.95) for i in range(5)]; P('M-5 22.5Q3 18.5 12 22.5',None,'#24123a',2.4); E()
def junpao(rear): # 米白交领袍，腰带两道，下摆打褶，往下渐渐发紫
    def f(P,O,ink,G,E):
        u='zr' if rear else 'zf'; _raw(G,E,'<defs>'+_lg(u+'a',-28,-60,30,-46,(0,'#a3937a',1),(.36,'#ddd0b2',1),(.74,'#f7eed8',1),(1,'#e6dabd',1))+_lg(u+'b',0,-104,0,-78,(0,'#3a2430',.65),(1,'#3a2430',0))+_lg(u+'c',0,-64,0,-36,(0,'#7a4c96',0),(1,'#7a4c96',.85))+'</defs>')
        P(_T,f'url(#{u}a)'); P(_T,f'url(#{u}b)'); P('M-23 -66L-30 -38Q0 -28 30 -38L23 -66Q0 -58 -23 -66Z',f'url(#{u}c)'); [P(f'M{x*.72:.1f} -60L{x} -36',None,'#6a4a62',1.2,.6) for x in (-22,-14,-6,2,10,18,25)]
        if rear: P('M0 -98V-72',None,'#a3937a',1.4,.8)
        else: P('M-9 -103L3 -82L13 -103Z','#6b4386'); P('M-13 -105L-20 -98L9 -70L13 -76Z','#fff8e6'); P('M14 -106L20 -99L-3 -76L-6 -82Z','#e2d6b8'); P('M-11 -96L10 -73M15 -98L0 -82',None,'#8f7f66',1.1,.7)
        P('M-24 -72Q0 -63 24 -72L25 -58Q0 -49 -25 -58Z','#b5a588'); P('M-24 -73.5Q0 -64.5 24 -73.5L25 -60Q0 -51 -25 -60Z','#f7eed8'); P('M-24.5 -67Q0 -58 24.5 -67',None,'#b5a588',1.4)
        if rear: P('M-7 -70L7 -70L9 -60L4 -55H-4L-9 -60Z','#d8caa8','#a3937a',1.4)
    return people._n(f,'junpao%d'%rear)
cd('zipi','#e2d6b8','#f7eed8',hair='#7a4c96',belt='#f3e9d0',hat='zi'); people.LOOK['zipi']=dict(beltItems=junpao(0),faceExtra=bandz,eyes='none',mouth='none'); REAR['zipi']=junpao(1)
MAIN=('ni','hanli','xiang','mo','yu','dayan')
# ================= 考生 =================
def mk(n,cl,li_,hat,hair='#2b2a30',face=None,k=None,**p): cd(n,cl,li_,hair=hair,hat=hat,**(k or {})); wear(n,extra=dict(faceExtra=face) if face else {},**p)
mk('man','#6b4a2c','#8f6a42','mao',face=hu_da(),k=dict(tan=.32),trim='#d9b98a',sash='#2a1a12',deep=True) # 蛮胡子
mk('wan2','#e9dff2','#fbf6ff','pi',hair='#2a2330',face=sha_,k=dict(zan='#e8b8c8',tie='#e88aa8'),trim='#e88aa8',sash='#b98ac8',pat=dian_('#e8a8c0',12,2.4,2)) # 南宫婉
mk('chan','#5a1520','#8f2a30','gui',hair='#8a1f22',trim='#1a0c10',sash='#1a0c10',pat=yun_('#d8402e')) # 王蝉
mk('zi','#6a3f9a','#9a6fd0','pi',hair='#3a2450',k=dict(zan='#c8a0ff',tie='#ff9ad0'),trim='#f0c8ff',sash='#3a2066',pat=dian_('#d8a8ff',12,2.2,4)) # 紫灵
mk('heshang','#e08a2a','#f6b454','guang',trim='#8a2f1c',sash='#8a2f1c')
mk('shusheng','#3f7fb8','#78b0dc','wusha',trim='#f4f0e4',sash='#1d2a44',face=people._n(hu_ba,'hb'))
mk('diao','#7f9a4a','#a8c070','douli',k=dict(tan=.2),trim='#efe0b0',sash='#5a4020',face=hu_shan('#efeae0'))
mk('yatou','#ff9a5a','#ffc08a','shuang',k=dict(tie='#e23a4c'),hair='#3a2a28',trim='#fff0d8',sash='#e23a4c',pat=dian_('#fff0b0',10,2.6,6))
mk('daozhang','#4a5a9a','#7a8ac8','guan',trim='#ffe39a',sash='#22285a',pat=yun_('#c8d4ff'))
mk('laotou','#8a8f98','#b4bac2','guan',hair='#ece6da',face=people._n(xzl.beardw,'bw2'),trim='#4a5058',sash='#3a4048'); people.LOOK['laotou']['faceExtra'].hu=1
mk('lv','#2f9a6a','#5fc898','fang',hair='#22242a',trim='#e8ffd8',sash='#14503a')
mk('fen','#e86a9a','#ff9ac0','shuang',hair='#5a2a3a',k=dict(tie='#ffe08a'),trim='#fff4f8',sash='#8a2a5a')
KS=('man','wan2','chan','zi','heshang','shusheng','diao','yatou','daozhang','laotou','lv','fen')
SIZE=dict(xiang=.86,mo=1.17,yu=1.0,hanli=.98,man=1.10,wan2=.95,zi=.97,yatou=.80,fen=.84,laotou=.92,heshang=1.02)
