# -*- coding: utf-8 -*-
"""《厉飞雨》补剧情用的人：xiu 张袖儿（荷绿裙、碧玉簪、两条小辫，原著写的）/ xiub 死斗那天的白裙 / jj1 jj2 女同门不用；lang 野狼帮的人 / jtl 贾天龙 / jgs 金光上人（矮，用 size=.66）。import 在 jingren2 之后"""
import people,soft
from ink import mix
import jingren as J
from jingren import C_,_raw,_lg,fa,si,defs,WH
from jingren2 import ren,fu,dai,LK,yun
for n,cl,li,bt,ti in (('xiu','#5fae84','#96d8ae','#2f7a5a','#e8f4d8'),('xiub','#f2ece0','#ffffff','#c8b89c','#fff8ea')): ren(n,cl,li,bt,'#2a2226',ti,'bian2','wen','#d8d8cc','#7a4a42' if n=='xiu' else '#8fa8a0','#e8dcc0')
ren('lang','#6a5a4e','#9a8876','#33281f','#2a2320','#b89a70','hu2','wu','#3a322c','#261f1a','#8a6a44',tan=.24)
ren('lang2','#4e5660','#7e8894','#2a2c33','#241f22','#a8a090','jie2','wu','#33343a','#222025','#7a6a58',tan=.26)
ren('jtl','#4a3a5e','#7a689a','#221a2c','#1f1b22','#d8a848','hu2','wen','#2e2836','#1e1a22','#d8a848',tan=.16)
ren('jgs','#d8a02c','#ffd668','#8a3a24','#3a2c26','#fff0b0','jie2','wen','#6a4a2a','#4a3020','#8a3a24',tan=.14)
_b4=soft.bun
def bun(P,O,c,ink,k,st):
    if c.get('cut')!='bian2': return _b4(P,O,c,ink,k,st)
    h=c['hair']; x=3.5*k; hi=mix(h,'#e0b8b0',.45)
    if st==0: # 两条小辫：一条在脑后，一条从另一边露出来，编成一节一节，绿头绳
        for s,a in ((-1,1.),(1,.92)):
            X=-35 if s<0 else 39
            for i in range(4): q=9.6-1.0*i; O(X+s*(4+i*2.2-.25*i*i),14+i*9,q,q*.80,mix(h,'#000000',.25)); O(X+s*(4+i*2.2-.25*i*i)-1,13+i*9,q*.86,q*.66,mix(h,'#a08080',.10)); P(f'M{X+s*(4+i*2.2-.25*i*i)-q*.6:.1f} {11+i*9:.1f}q{q*.6:.1f} {q*.7:.1f} {q*1.2:.1f} 0',None,hi,1.1,.55)
            Y=49; Q=X+s*8; P(f'M{Q-6} {Y}L{Q+6} {Y}L{Q+3} {Y+7}L{Q+7} {Y+18}Q{Q} {Y+22} {Q-7} {Y+18}L{Q-3} {Y+7}Z',h); P(f'M{Q-6} {Y-3}h12v5h-12Z','#2f9a72'); P(f'M{Q-1} {Y}C{Q-12} {Y-8} {Q-14} {Y+4} {Q-1} {Y+1}C{Q+12} {Y-8} {Q+14} {Y+4} {Q+1} {Y+1}Z','#5cc49a')
        return
    fa(P,'xf',h,-20,-50,30,10); O(-41,9,6,7,WH); P('M-43.4 6.4q3.4 -2.6 4.6 1t-2 4.6',None,'#a08070',1.,.75)
    P(f'M-41 10C-48 -44 -18 -52 2 -51C34 -50 47 -25 41 8C40 14 38 18 36 20C36 6 36 -4 32 -10C26 -13 20 -14 {15+x} -14C{16+x} -19 {15+x} -24 {13+x} -27C{8+x} -18 {-2+x} -13 -12 -12C-11 -16 -12 -19 -14 -22C-22 -16 -31 -9 -34 -2C-36 6 -36 14 -37 20C-40 18 -40.6 14 -41 10Z','url(#xf)')
    si(P,(f'M{13+x} -28C{12+x} -38 6 -46 0 -50',f'M{10+x} -25C-2 -20 -14 -24 -24 -32',f'M{16+x} -26C{24+x} -22 30 -18 34 -12','M-16 -23C-26 -20 -33 -12 -36 -4','M8 -49C24 -44 34 -32 38 -16','M-6 -49C-22 -44 -33 -32 -38 -16'),h,1.1,.5); P('M-31 -29C-24 -41 -12 -46 2 -46C-9 -41 -19 -35 -25 -26Z',hi,op=.55)
    P('M-33 -33L-8 -49',None,'#2c7a5c',4.4); P('M-33 -33.8L-8 -49.8',None,'#7ee0b4',1.9); O(-5,-51,5.4,5.4,'#2c7a5c'); O(-5.6,-51.8,4.2,4.2,'#6ad8a8'); O(-7,-53.2,1.5,1.3,'#eafff4') # 碧玉簪
soft.bun=bun
def qun(n,a,h,d,li): # 长裙：从腰上一直盖到脚面，褶子往下散
    def more(P,O,G,E):
        _raw(G,E,'<defs>'+_lg(n+'sk',-30,-40,32,-40,(0,mix(a,d,.55),1),(.3,a,1),(.66,h,1),(1,a,1))+'</defs>'); P('M-23 -61C-27 -42 -32 -22 -36 -7Q0 3 36 -7C32 -22 27 -42 23 -61Q0 -55 -23 -61Z',f'url(#{n}sk)')
        for x0,x1,o in((-14,-22,.55),(-6,-9,.5),(4,5,.45),(14,21,.5)): P(f'M{x0} -58C{x0-1} -40 {x1} -22 {x1} -4L{x1+5} -4C{x1+4} -22 {x0+3} -40 {x0+2} -58Z',d,op=o)
        P('M-35.4 -10Q0 0 35.4 -10',None,li,2.2,.95); P('M-34 -15Q0 -5 34 -15',None,li,1.,.7)
        P('M-23.4 -71.6Q0 -67 23.6 -71.6L24.6 -61.6Q0 -56 -24.6 -61.6Z',d); P('M-23.4 -71Q0 -66.4 23.8 -71M-24.4 -62.4Q0 -56.8 24.4 -62.4',None,li,1.2,.9)
        P('M9 -62C3 -48 4 -34 0 -22L6 -21C9 -34 10 -48 12 -60Z',mix(d,h,.35)); P('M11 -62C15 -50 15 -40 19 -30L14 -28C11 -38 10 -50 9 -60Z',mix(d,h,.2)); O(10,-65,4.6,4.4,d); O(9.4,-65.6,3.6,3.4,h)
    return more
def lianx(P,O,ink,G,E): # 弯眉、别的不加
    for s in(-1,1): P(f'M{6+s*9} -9C{6+s*15} -14 {6+s*22} -14 {6+s*29} -9',None,'#3a2a2c',2.1,.95)
for n,a,h,d,li in(('xiu','#5fae84','#a8e4bc','#24624a','#f0f8dc'),('xiub','#f0eadc','#ffffff','#9a8a74','#fffaf0')):
    LK[n]=dict(front=fu(n,a,h,d,mix(d,a,.3),li,'#ffffff',d,mix(d,a,.45),li),beltItems=(lambda q:(lambda P,O,ink,G,E:q(P,O,G,E)))(qun(n,a,h,d,li)),faceExtra=people._n(lianx,'lianx'))
def pimao(P,O,G,E): # 野狼帮：左肩搭一块狼皮，一眼认出不是自己人
    P('M-26 -98C-14 -106 8 -104 16 -96C14 -88 8 -86 4 -80L0 -86L-4 -78L-9 -86L-14 -77L-18 -85L-25 -78C-29 -84 -30 -92 -26 -98Z','#8c857c'); P('M-24 -98C-12 -104 6 -102 13 -96C6 -93 -14 -92 -26 -88Z','#d6d0c6'); [P(f'M{x} {y}l{2-i%2*3} 7',None,'#5e574f',1.2,.6) for i,(x,y) in enumerate(((-20,-92),(-14,-94),(-8,-93),(-2,-94),(5,-94)))]
for n,a,h,d,b,t in(('lang','#6a5a4e','#a89684','#2e251e','#33281f','#b89a70'),('lang2','#4e5660','#8e98a4','#20242a','#2a2c33','#a8a090')): LK[n]=dict(front=fu(n,a,h,d,b,t,'#d8ccb4','#1e1814','#3a2e26',t),beltItems=dai(n,b,mix(b,'#ffffff',.25),'#14100c',t,True,pimao))
LK['jtl']=dict(front=fu('jtl','#4a3a5e','#8a78ac','#1c1428','#221a2c','#d8a848','#e8dcc8','#181220','#33284a','#d8a848',yun('#d8a848',((14,-79,1.),))),beltItems=dai('jtl','#d8a848','#ffe08a','#7a5818','#fff0b8',True,pimao))
LK['jgs']=dict(front=fu('jgs','#d8a02c','#ffe07a','#7a4a10','#8a3a24','#fff0b0','#ffffff','#7a2a1a','#a84a2c','#ffe08a'),beltItems=dai('jgs','#8a3a24','#c86a44','#4a1a10','#ffe08a'))
def nu(P,O,ink,G,E):
    for s in(-1,1): P(f'M{6+s*8} -4C{6+s*14} -11 {6+s*22} -16 {6+s*32} -16C{6+s*24} -11 {6+s*16} -7 {6+s*9} 0Z','#241c20')
LK['jtl']['faceExtra']=people._n(nu,'nujtl')
