# -*- coding: utf-8 -*-
"""夸张用的：一批凡人和街坊的定妆、头顶爱心数字、铺满画面的人海。2026-12-26 从 3D 冷笑话那套搬过来，按线画立体重写。
from kuozhang import *（放在 from film import * 之后）"""
from film import *
import people
from world import live,svgimg
INK=people.INK
# ---------- 定妆：mo 墨大夫 cai 墨彩环 nong1/nong2 庄稼汉 weng 老翁 dama 大妈 zhang 账房 tu 屠户 shu 书生 ----------
def cs(n,a,b,belt,hair,tie,**k): people.CAST[n]=dict(cloth=a,light=b,belt=belt,hair=hair,tie=tie); people.LOOK[n]=k
def douly(P,O,ink,G,E): # 草帽
    P('M-62 -34Q-30 -46 -22 -62Q4 -84 30 -62Q38 -46 70 -34Q36 -22 4 -24Q-32 -22 -62 -34Z','#e2c67e',ink,2.4); P('M-22 -56Q4 -46 31 -56M-20 -48Q4 -38 34 -48M-44 -34Q4 -24 54 -34',None,'#a98a48',1.6)
def futou(P,O,ink,G,E): P('M-34 -28Q-34 -66 -4 -70Q32 -74 42 -30Q4 -44 -34 -28Z','#2c3034',ink,2.4); P('M-26 -34Q4 -48 38 -34',None,'#5a6266',2)
def baihu(P,O,ink,G,E): P('M-3 22Q14 30 31 21Q33 46 14 64Q-3 46 -3 22Z','#eeeadd',ink,1.7); P('M10 13Q1 13 -7 21M18 13Q27 13 35 21',None,'#eeeadd',5); P('M8 34Q12 46 14 54M20 34Q18 44 16 52',None,'#b9b5a6',1.4)
def shanhu(P,O,ink,G,E): futou(P,O,ink,G,E); P('M5 25Q14 30 24 25Q24 46 14 58Q5 46 5 25Z','#4a4644',ink,1.6); P('M10 13Q3 13 -2 19M18 13Q25 13 30 19',None,'#4a4644',3)
def hong(P,O,ink,G,E): [P(f'M{x} {y}q-8 -9 -13 0q4 9 13 0q8 -9 13 0q-4 9 -13 0Z','#d8574a',ink,1.5) for x,y in ((-30,-34),(38,-32))]; O(-30,-34,3,3,'#ffe08a'); O(38,-32,3,3,'#ffe08a'); P('M-46 2Q-58 30 -52 52M54 2Q64 30 58 52',None,'#2a2528',6)
def shuai(P,O,ink,G,E): P('M-40 -14Q-42 -54 2 -56Q48 -56 48 -14Q24 -36 2 -36Q-20 -36 -40 -14Z','#7d9ab0',ink,2); P('M-38 -18Q-54 -14 -58 2',None,'#7d9ab0',7)
def dahu(P,O,ink,G,E): P('M-24 14Q14 34 52 12Q50 54 14 62Q-20 54 -24 14Z','#3a2c25',ink,1.8); P('M4 28Q14 34 24 28',None,'#f0d8c8',3)
cs('mo','#3f4f42','#66776a','#2a332c','#3a3a38','#2a332c',faceExtra=shanhu); cs('cai','#d98a4a','#f2bd84','#5a9a72','#2a2528','#d8574a',faceExtra=hong); cs('nong1','#7c8f9a','#a9b9c0','#5a4a3a','#30302e','#5a4a3a',faceExtra=douly); cs('nong2','#a57a4e','#c9a478','#4a3a2c','#38322e','#4a3a2c',faceExtra=douly); cs('weng','#8a7a9a','#b3a6c0','#4a4054','#d8d5c8','#8a7a4a',faceExtra=baihu); cs('dama','#b06a62','#d29a90','#4a5a4a','#4a3f3a','#7d9ab0',faceExtra=shuai); cs('zhang','#5f7a5a','#8fa886','#3a4a38','#2f2f2f','#3a4a38',faceExtra=futou); cs('tu','#c9b48e','#e6d8b8','#8a3a30','#33302e','#8a3a30',faceExtra=dahu); cs('shu','#6f86a8','#a3b6d0','#34445e','#2c2e34','#34445e',faceExtra=futou)
ZR=('nong1','dama','zhang','weng','tu','nong2','shu','cun','cai','huo','pu','lao')
def aixin(n): # 头顶好感
    def d(g):
        w=62+len(n)*17+26*('万' in n); g.add(f'<rect x="4" y="6" width="{w}" height="44" rx="22" fill="#fbf1d8" stroke="{INK}" stroke-width="3.4"/><path d="M30 42C10 28 14 14 23 14C28 14 30 18 30 20C30 18 32 14 37 14C46 14 50 28 30 42Z" fill="#d8503c" stroke="{INK}" stroke-width="2.4"/><text x="54" y="39" font-family="Noto Sans CJK SC" font-weight="900" font-size="31" fill="#c4402e">{n}</text>')
    return live(('ax',n),lambda:svgimg(210,56,d,2.6))
# ---------- 人海 ----------
ZT=(dict(armR=-1.55,armL=-1.25,lean=.14,mouth='grin',t=.1),dict(armR=-2.45,armL=2.35,lean=.08,mouth='grin',t=.3),dict(armR=-1.85,armL=.7,lean=.16,mouth='smile',t=.5),dict(armR=-2.7,armL=-1.3,lean=.10,mouth='grin',t=.2))
def renhai(c,z0=7.7,rows=20,dz=.8,w0=3,grow=.8,dx=.80,who=ZR,y=0.,adv=0.,seed=8,eyes='happy',still=False,skip=None):
    """铺人海。z0 第一排多远，rows 排数，w0 第一排半边几个人，grow 每往后一排多几个，adv 整体往前涌了几米（随时间加大就是追上来），
    skip(x,z) 返回 True 的地方不站人。12 种人乘 4 个姿势一共 48 张贴图，几百个人也不慢；别再加姿势，引擎一帧最多存 150 张人物贴图，超了会串脸"""
    q=np.random.RandomState(seed); L=[]
    for j in range(rows):
        z=z0+j*dz; W=int(w0+j*grow)
        for i in range(-W,W+1): L.append((z+q.uniform(-.22,.22),i*(dx+.012*j)+dx/2*(j%2)+q.uniform(-.13,.13),q.randint(len(who)),q.randint(4),q.uniform(0,6.28),q.normal(0,.03)))
    for z,x,n,g,p,rr in sorted(L,reverse=True):
        zz=z-adv
        if skip and skip(x,zz): continue
        h=0 if still else abs(math.sin(c.t*8+p)); o=dict(ZT[g]); c.w.man(who[n],x,zz,c.cam,c.out,y=y,flip=x>0,dy=.10*h,eyes=eyes,walk=True,rot=(-.05 if x>0 else .05)+rr+(0 if still else .03*math.sin(c.t*7+p)),**o)
def tou(c,n,x,z,y=1.98,a=.98): c.w.bill(aixin(n),x,z,a,a*56/210,c.cam,y=y,ax=.40,fl=36,key=-.4,L=(1.04,0),out=c.out) # 头顶挂好感
