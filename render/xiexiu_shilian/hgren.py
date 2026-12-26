# -*- coding: utf-8 -*-
"""《好感每天翻倍》的人物，跟 jingren2 一个精细度。zj 主角（橘红短打、青绿领、胸口补丁）/ ws 万小山（背大包袱）/ tz 摊主 / jf jf1 jf2 劫匪 / lh 令狐老祖 / gl 鬼灵门 / sk1 sk2 另外两拨杀手 / pa0-6 七派弟子"""
import math,numpy as np,people,soft
import renwu
from ink import mix
import jingren as J,jingren2 as J2
from jingren2 import ren,fu,dai,LK,huzi,yun
from jingren import mei
n_=people._n
def buding(P,O,G,E): P('M-20 -84l11 -2l2 10l-11 2Z','#2c7a72'); P('M-19 -83l9 -1.6l1.4 8l-9 1.8Z','#48a498'); [P(f'M{x} {y}l{a} {b}',None,'#fff0c8',1.2) for x,y,a,b in((-20.6,-81,3,-.4),(-10.4,-83,3,-.4),(-19,-76,3,-.4),(-9,-78,3,-.6),(-15,-87,.4,3),(-13,-75,.4,3))]
ren('zj','#e0622a','#ff9650','#1f5a56','#33262a','#ffd9a0','song','wu','#4a3a38','#33282a','#2c7a72',tan=.03)
LK['zj']=dict(front=fu('zj','#e0622a','#ffa868','#8a2c12','#1f5a56','#ffd9a0','#fff6e6','#174642','#2c7a72','#ffd9a0',buding),beltItems=dai('zj','#1f5a56','#48a498','#123632','#ffd9a0'))
ren('ws','#c89a34','#ecc866','#5a3a22','#3a2a20','#f0dca0','jie2','wu','#5a4634','#3a2c22','#8a6a40',tan=.10)
LK['ws']=dict(front=fu('ws','#c89a34','#f4d680','#7a5414','#5a3a22','#f0dca0','#f6eeda','#46301c','#6b4a2e','#f0dca0'),beltItems=dai('ws','#5a3a22','#8a6240','#2e1c10','#f0dca0'),back=people.bundle)
ren('tz','#3f7d78','#74b0a4','#5a3a22','#3a2a20','#e8cf98','hu2','wu','#4a3c30','#33271f','#a07a48',tan=.20)
LK['tz']=dict(front=fu('tz','#3f7d78','#84c0b4','#1c4644','#5a3a22','#e8cf98','#efe4cc','#2e2018','#4a3222','#e8cf98'),beltItems=dai('tz','#5a3a22','#8a6240','#2e1c10','#e8cf98'),faceExtra=n_(huzi,'huzi3'))
def yanzhao(P,O,ink,G,E): huzi(P,O,ink,G,E); P('M-40 -14L36 -2',None,'#1a1418',2.6); P('M16 -8C22 -11 32 -10 36 -6C38 4 34 13 26 13C18 13 14 4 16 -8Z','#1a1418'); P('M19 -5C23 -8 29 -8 33 -5',None,'#5a4e60',1.4,.9)
def lei(k=1,lian=True): # 红眼眶加两行泪
    def f(P,O,ink,G,E):
        for x in(-3,26): O(x,8,11,8.5,'#f0584e',op=.26); O(x,9,8.4,6.4,'#f0584e',op=.30); O(x,4,3.6,6.8,'#33282b'); O(x-1.1,1.4,1.4,2.,'#fff')
        P('M-14 -10Q-8 -17 0 -18M37 -10Q31 -17 23 -18',None,'#33282b',2.8)
        if k:
            for x,h in((-5,18),(28,20)): P(f'M{x-3} 13C{x-4} {13+h*.5} {x-5} {13+h*.7} {x-4.6} {13+h}C{x-3} {17+h} {x+3} {17+h} {x+4} {13+h}C{x+4} {13+h*.6} {x+3} {13+h*.4} {x+3} 13Z','#5fb4e0'); P(f'M{x-1} 15C{x-1.6} {15+h*.5} {x-2} {13+h*.7} {x-1.6} {12+h}',None,'#e6f8ff',1.8)
    return f
def leih(P,O,ink,G,E): huzi(P,O,ink,G,E); P('M-40 -14L36 -2',None,'#1a1418',2.6); P('M16 -8C22 -11 32 -10 36 -6C38 4 34 13 26 13C18 13 14 4 16 -8Z','#1a1418'); O(-3,5,10,11,'#e8504a',op=.34); O(-3,4,3.4,6.4,'#33282b'); P('M-8 13C-9 22 -10 26 -9.6 31C-8 35 -2 35 -1 31C-1 25 -2 20 -2 13Z','#5fb4e0'); P('M-6 15C-6.6 22 -7 25 -6.6 30',None,'#e6f8ff',1.8)
ren('jf','#7a2f2a','#a8544a','#241a1c','#241c20','#c98a5a','hu2','wu','#352a2c','#241c1e','#6a4a34',tan=.26)
LK['jf']=dict(front=fu('jf','#7a2f2a','#b8645a','#3a1212','#241a1c','#c98a5a','#d8c8ac','#1a1214','#33262a','#c98a5a'),beltItems=dai('jf','#241a1c','#5a464a','#120c0e','#c98a5a'),faceExtra=n_(yanzhao,'yanzhao'))
for n,c,l,d in(('jf1','#5a5048','#8a7c6c','#2a241e'),('jf2','#4a5a54','#789086','#1e2a26')):
    ren(n,c,l,'#241a1c','#2a2224','#b89a70','hu2','wu','#352a2c','#241c1e','#6a4a34',tan=.2); LK[n]=dict(front=fu(n,c,mix(l,'#ffffff',.1),d,'#241a1c','#b89a70','#d8c8ac','#1a1214','#33262a','#b89a70'),beltItems=dai(n,'#241a1c','#5a464a','#120c0e','#b89a70'))
def baihu(P,O,ink,G,E): # 老祖的长白胡子、白眉
    P('M-20 16C-24 36 -12 66 6 78C24 66 38 38 34 16C28 22 18 20 7 17C-4 20 -14 22 -20 16Z','#c9c6be'); P('M-18 18C-20 36 -10 62 5 74C20 62 34 38 32 18C26 22 17 21 7 18C-3 21 -12 23 -18 18Z','#f6f4ec'); P('M-8 24C-6 42 0 58 4 68M7 24C7 42 7 56 6 70M22 24C20 42 14 56 9 68',None,'#b9b6ae',1.3,.8)
    P('M-10 15C-2 9 4 11 7 14C10 11 18 9 25 15C18 19 11 19 7 16C2 19 -4 19 -10 15Z','#fffef8','#c9c6be',.8)
    for s in(-1,1): X=lambda q:11+s*q; P(f'M{X(6)} -13C{X(14)} -19 {X(24)} -17 {X(33)} -6C{X(24)} -11 {X(14)} -12 {X(7)} -9Z','#f6f4ec','#c9c6be',.8)
ren('lh','#2f4f9a','#5f86cc','#c79a3c','#e9e7df','#f0cc6a','guan','wen','#c9c0aa','#2a2a3a','#d8b050')
LK['lh']=dict(front=fu('lh','#2f4f9a','#7aa0e0','#15264e','#c79a3c','#fff0b8','#ffffff','#a87a24','#d8a840','#fff4c8',yun('#f0cc6a',((14,-79,1.1),(-15,-76,.9)))),beltItems=dai('lh','#c79a3c','#ffe08a','#7a5818','#fff4c8'),faceExtra=n_(baihu,'baihu'))
# 杀手三拨：鬼灵门（紫黑兜帽）、蒙面（黑衣）、斗笠（灰蓝）
def h_dou(P,O,c,ink,k,st,x):
    a,l,d=c['cloth'],mix(c['light'],'#e8d8ff',.2),mix(c['cloth'],'#08040c',.5)
    if st==0: P('M-46 0C-58 -56 -20 -70 4 -70C44 -68 60 -34 46 4C52 24 40 40 28 40H-28C-42 36 -50 20 -46 0Z',d); return
    P(f'M-44 14C-56 -46 -20 -62 2 -62C38 -62 56 -34 44 14C42 -10 34 -26 {14+x} -30C{-6+x} -34 -32 -22 -36 14Z',a); P('M-36 -20C-28 -44 -10 -54 8 -54',None,l,3.,.8); P(f'M-44 14C-46 -8 -38 -26 {-10+x} -30C{12+x} -34 38 -20 44 14',None,'#c9a0f0',1.8,.8)
renwu.HAT['dou']=h_dou
def cs(n,c,l,d,hat=None,cut='jie2',fe=None,**k):
    ren(n,c,l,mix(d,'#000000',.3),'#231e26','#c9a0f0' if n=='gl' else '#a8b4c4',cut,'wu','#28222c','#1c181e','#5a4e60',**k)
    if hat: J.C_[n]['hat']=hat; J.C_[n]['cut']=None
    LK[n]=dict(front=fu(n,c,l,d,mix(d,'#000000',.2),J.C_[n]['tie'],'#cfc8d0',mix(d,'#000000',.3),mix(c,d,.5),J.C_[n]['tie']),beltItems=dai(n,d,mix(d,'#ffffff',.25),mix(d,'#000000',.4),J.C_[n]['tie']))
    if fe: LK[n]['faceExtra']=fe
def mengmian(P,O,ink,G,E): lei(0)(P,O,ink,G,E); P('M-33 14C-16 9 18 7 40 10C40 27 28 40 8 41C-14 41 -30 31 -33 14Z','#232a38'); P('M-31 17.6C-14 12.6 16 10.6 38 13.4M-27 27C-10 23 14 21 34 23',None,'#5a6478',1.4,.7); lei2(P,O)
def lei2(P,O): [ (P(f'M{x-3} 11C{x-4} 19 {x-5} 23 {x-4.6} 28C{x-3} 32 {x+3} 32 {x+4} 28C{x+4} 22 {x+3} 18 {x+3} 11Z','#5fb4e0'),P(f'M{x-1} 13C{x-1.6} 20 {x-2} 23 {x-1.6} 27',None,'#e6f8ff',1.8)) for x in(-5,28)]
cs('gl','#5a3a80','#9468c0','#24123a',hat='dou',fe=n_(lei(),'leigl')); cs('sk1','#343a48','#66708a','#141820',fe=n_(mengmian,'meng1')); cs('sk2','#8a3a30','#c06a58','#3a1410',hat='douli',fe=n_(lei(),'leisk2'))
PA=(('#3a78c0','#84b8ec','#163a6a'),('#c23a34','#f08070','#5a1414'),('#3f9a5c','#84d49a','#164a2a'),('#8a52b0','#c090e0','#3c1c58'),('#e0a82c','#ffdc78','#7a5410'),('#a8b6d4','#dce6fa','#4c5a80'),('#2f9aa0','#7ad8d8','#0f4a50'))
for i,(c,l,d) in enumerate(PA): cs('pa%d'%i,c,l,d,cut=('jie2','ji2','gao2','jie2','ji2','jie2','gao2')[i])
ren('hlx','#3d7288','#6ea0b2','#223a48','#201f26','#8fc0c8','ji2','wen','#4a5560','#3a3432','#8a9aa0',tan=.13)

# 马师伯、几位老祖、巨剑门（背一把一人高的大剑）
ren('ma','#8a8a5a','#b8b884','#4a4a2c','#d8d6cc','#e0d8a8','ji2','wen','#5a5644','#3a3630','#b0a878',tan=.12)
LK['ma']=dict(front=fu('ma','#8a8a5a','#c8c894','#44442a','#4a4a2c','#e0d8a8','#f2eedc','#34341e','#5a5a38','#e0d8a8'),beltItems=dai('ma','#4a4a2c','#7c7c50','#26261a','#e0d8a8'),faceExtra=n_(lambda P,O,ink,G,E:(P('M0 30Q8 35 16 30Q17 46 9 60Q0 46 0 30Z','#f0eee6','#c9c6be',.8),P('M7 15Q-2 13 -8 20M9 15Q18 13 25 20',None,'#e4e2da',3.2)),'mahu'))
for n,c,l,d in(('lh1','#a83a34','#e07a68','#4c1414'),('lh2','#3f8a5a','#80c898','#164428'),('lh3','#7a4aa4','#b488dc','#34184c')):
    ren(n,c,l,'#c79a3c','#e9e7df','#f0cc6a','guan','wen','#c9c0aa','#2a2a3a','#d8b050'); LK[n]=dict(front=fu(n,c,l,d,'#c79a3c','#fff0b8','#ffffff','#a87a24','#d8a840','#fff4c8',yun('#f0cc6a',((14,-79,1.1),(-15,-76,.9)))),beltItems=dai(n,'#c79a3c','#ffe08a','#7a5818','#fff4c8'),faceExtra=n_(baihu,'baihu'))
def jujian(P,O,ink,G,E): G('translate(-6 -78) rotate(28)'); P('M-15 -30H15V88L0 106L-15 88Z','#5a6672'); P('M-15 -30H0V106L-15 88Z','#8a98a6'); P('M-9 -26V84',None,'#dfe8ee',2.); P('M-24 -38H24V-29H-24Z','#c89a3c'); P('M-5 -74H5V-38H-5Z','#2a2028'); O(0,-77,7,7,'#c89a3c'); E()
cs('jj','#3a3e4a','#6a7080','#14161c',cut='jie2'); LK['jj']['back']=jujian
def bei(n): # 背面：没有衣领，一道后领、一条中缝
    c=J.C_[n]; a,h,d=c['cloth'],mix(c['light'],'#ffffff',.12),mix(c['cloth'],'#180810',.55)
    def f(P,O,ink,G,E): J.dise(P,G,E,n+'z',a,h,d); J.xiabai(P,n+'z',(a,h,d),0,c['belt'],c['tie']); P(J.BD,f'url(#{n}za)'); P('M-18 -99Q0 -90 17 -98L18 -92Q0 -84 -19 -93Z',c['belt']); P('M0 -88C1 -80 0 -74 1 -67',None,d,1.4,.6); P('M-14 -86C-10 -80 -9 -74 -9 -68M13 -86C10 -80 9 -74 9 -68',None,d,1.3,.4); P(J.BD,f'url(#{n}zb)')
    return n_(f,'bei'+n)
