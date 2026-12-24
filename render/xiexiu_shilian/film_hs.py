# -*- coding: utf-8 -*-
"""第 1 集后半段的河神样图：1 瓶子倒扣在河神头上  2 水面上的小绿瓶潜望镜。场景 JYH / JYQ 是机缘台改成的水池"""
import sys
from film_ep1 import *
import kit
kit.SH[:]=[] # 只借第 1 集的函数，不要它的镜头
CX,CZ,PR,WY=0.,7.6,2.35,.34 # 水池中心、半径、水面高
GS,GX,GY=1.36,-.42,-.17     # 河神的大小、左右、脚的高度（泡在水里）
HTOP=lambda s,y:y+(1.2775+.355)*s # 头顶高度
def _prof(): # 圆肚细颈，过点的顺滑曲线
    P=np.array([(.001,.016),(.060,.016),(.082,.002),(.098,.006),(.140,.048),(.172,.100),(.180,.155),(.160,.222),(.112,.290),(.070,.338),(.057,.385),(.057,.430),(.066,.458),(.078,.470),(.070,.478),(.001,.478)]); from cj1 import _cat; Q=_cat(np.c_[P,0*P[:,0]],6)[:,:2]; Q[:,0]=np.maximum(Q[:,0],.001); return Q
def ping3(b,x,y,z,col,k=1.,dao=False,sai='#c8402c'): # 立体瓶子；dao 倒扣，y 是瓶口的高度
    L=dict(lean=(math.pi,0)) if dao else {}; Y=y+.475*k if dao else y
    b.put(M('pz9',lambda:cylm(0,0,0,96,_prof(),False),60),(x,Y,z),0,k,tint=H(col),**L); b.put(M('pz3b',lambda:cylm(0,0,0,96,[(.150,.238),(.161,.243),(.157,.250),(.147,.252)],False),53),(x,Y,z),0,k,tint=H('#e0b04a'),**L); b.put(M('pz4b',lambda:cylm(0,0,0,64,[(.058,.418),(.074,.424),(.084,.450),(.084,.474),(.060,.482)],False),53),(x,Y,z),0,k,tint=H('#e0b04a'),**L)
    if not dao: b.put(M('pz2',lambda:cylm(0,0,0,48,[(.001,.47),(.050,.47),(.058,.53),(.040,.575),(.001,.585)]),50),(x,y,z),0,k,tint=H(sai))
def disc(cx,cz,r,amp): # 一片水面：原点就是波纹中心，外沿仍然是池子
    n,m=60,120; u=np.linspace(0,1,n)[:,None]; a=np.linspace(0,2*np.pi,m,endpoint=False)[None]; X=CX+r*u*np.sin(a)-cx; Z=CZ+r*u*np.cos(a)-cz; V=np.stack([X,0*X,Z],-1).reshape(-1,3); T=gridT(n,m,True); N=np.tile([0,1.,0],(len(V),1)); C=np.ones((len(V),4)); C[:,3]=amp; return V,N,C,T.astype(np.int32)
def heye(r,seed): # 荷叶：缺一个口的圆叶，边上翘
    a=np.linspace(.16,2*np.pi-.16,64); u=np.linspace(0,1,16); V=np.stack([np.outer(u,np.sin(a))*r,(.10*u[:,None]**3+.03*u[:,None]**2*np.sin(a*7+seed))*r,np.outer(u,np.cos(a))*r],-1); return part(V.reshape(-1,3),np.vstack([gridT(16,64),gridT(16,64)[:,[0,2,1]]]),(1,1,1))
def chi(rx,rz,amp=1.,hong=True): # 机缘台：中间一口水池，后面是放瓶子的石座
    b=pk('plain'); st=[('#c4ad84',3.35,.02,.0),('#d0ba90',2.98,.20,.0)]
    b.put(M('ct0',lambda:cylm(0,0,0,96,[(3.42,0),(3.42,.13),(3.38,.16),(2.3,.16)],False),41),(CX,0,CZ),0,1.,tint=H('#c9b28a')); b.put(M('ct1',lambda:cylm(0,0,0,96,[(2.76,.14),(2.76,.42),(2.72,.46),(2.40,.46),(PR,.42),(PR,.05)],False),41),(CX,0,CZ),0,1.,tint=H('#e0cda6'))
    b.put(M(('shui',rx,rz,amp),lambda:disc(rx,rz,PR+.02,amp),59),(rx,WY,rz))
    for i,(x,z,r) in enumerate(((-1.75,8.75,.40),(-1.30,9.20,.27),(1.62,9.05,.36),(-1.72,6.55,.25),(1.95,8.35,.22))): b.put(M(('hy',i),lambda i=i,r=r:heye(r,i),47),(x,WY+.012,z),i*1.7,1.,tint=np.array(H('#4f9a48'))*1.5)
    for x,z,s in ((-1.52,8.98,1.),(1.86,8.98,.8)): # 荷花
        for j in range(16): t=j*2.399; q=.35+.65*(j/16); b.put(M('hb',lambda:sph(12,16,sc=(.42,1,.16)),47),(x+.055*s*q*math.sin(t),WY+.10*s+.02,z+.055*s*q*math.cos(t)),t,.085*s,(.55*q+.15,0),np.array(H('#f0a0b4'))*1.25)
        b.put(M('hbx',lambda:sph(10,14),57),(x,WY+.10*s,z),0,.028*s,tint=H('#f0c84a'))
    for x in (-3.55,3.55): # 两根华表，挂红绸
        s=-1 if x<0 else 1; z=10.2; cyl(b,x,z,.23,0,3.7,41,'#d8c49a',.18); cyl(b,x,z,.36,0,.26,41,'#c4ad84'); box(b,x-.32,x+.32,3.7,3.86,z-.32,z+.32,41,'#c4ad84',.02); b.put(M('hbt',lambda:sph(20,28),53),(x,4.07,z),0,.21,tint=H('#e0a83c')); b.put(M(('yunb',s),lambda s=s:boxm(.95,.24,.10,.05),41),(x-s*.16,3.05,z),0,1.,(0,s*.10),H('#e8d8b4'))
    if hong: b.put(M('hc2',lambda:(lambda V:part(V.reshape(-1,3),np.vstack([gridT(60,3),gridT(60,3)[:,[0,2,1]]]),(1,1,1)))(np.array([[[-3.4+6.8*u,3.62-.46*math.sin(math.pi*u)+q+.03*math.sin(u*40),.02*math.sin(u*30)] for q in (0,.14,.28)] for u in np.linspace(0,1,60)])),57),(0,0,10.0),tint=H('#c4281e')); b.put(M('huaq',lambda:sph(20,30,.12,3),57),(0,3.36,9.95),0,.27,tint=H('#d8382a')); [b.put(M(('hds',s),lambda s=s:boxm(.12,.62,.02,.006),57),(s*.12,2.95,9.95),0,1.,(0,s*.12),H('#c4281e')) for s in (-1,1)]
    wood(b,'jy',tx(430,120,92,'机缘领取处','#2a1a10',900,SFC)+tx(430,232,78,'每人限领一瓶','#a3180f',900,SFC)+tx(430,322,58,'当面点清 离柜不认','#5a4632',900,SFC),-3.95,.98,6.6,1.66,.76,860,366,.98,True)
    for i,(x,z,s) in enumerate(((-6.4,10.2,1.),(6.5,9.8,.95))): R3.pine(b,x,z,s,i,0.,1 if x<0 else -1)
    return b
HL,HR_=(-1.40,1.56),(.56,1.56) # 河神两只手握着瓶颈的位置（对着画面量的）
def jyh():
    b=chi(GX,CZ-.02,1.); z=CZ
    ping3(b,GX+.0,HTOP(GS,GY)-.035,z,'#12964a',1.22,True)
    ping3(b,HL[0],HL[1]-.40*1.05,z+.06,'#c4231c',1.05,sai='#e0b04a'); ping3(b,HR_[0],HR_[1]-.40*1.05,z+.06,'#17171c',1.05,sai='#e0b04a'); return b
BX,BZ=-.72,6.75
def jyq():
    b=chi(BX,BZ,1.5,False); ping3(b,BX,WY-.11,BZ,'#12964a',1.22,True); return b
for k,f in (('JYH',jyh),('JYQ',jyq)): l=dict(JYL); globals()[k+'L']=l; reg(k,f,k+'L',R3.LITS['JYL'],l,real.REL['JYL'],.66)
# ---------- 河神：光头，两撇鲶鱼须，荷叶披肩 ----------
people.CAST['hs']=dict(cloth='#2f8f86',light='#6fcdb8',belt='#e8c65a',hair='#f4f1e4',tie='#e8c65a',cut='tu')
_bn=soft.bun
def _tub(P,O,c,ink,k,st): # 光头，只有两只耳朵
    if c.get('cut')!='tu': return _bn(P,O,c,ink,k,st)
    if st==0: [O(s*41-3.*k,6,6.5,8,'#f2e6d2') for s in (-1,1)]
soft.bun=_tub
def hs_lian(P,O,ink,G,E): # 白寿眉、两撇长须、额头一滴水
    for s in (-1,1): P(f'M{2+s*11} -9C{2+s*18} -15 {2+s*27} -14 {2+s*33} -4C{2+s*27} -9 {2+s*19} -9 {2+s*11} -5Z','#ffffff','#b9b39c',.8)
    for s in (-1,1): P(f'M{2+s*4} 15C{2+s*14} 12 {2+s*24} 18 {2+s*28} 30C{2+s*31} 40 {2+s*38} 42 {2+s*44} 36C{2+s*40} 50 {2+s*26} 48 {2+s*22} 34C{2+s*19} 24 {2+s*12} 19 {2+s*4} 19Z','#ffffff','#b9b39c',.8)
    P('M15 -34q-4 7 0 9q5 -2 0 -9Z','#bfeaf6','#6fb2d2',.8)
def hs_pi(P,O,ink,G,E): # 荷叶披肩，一圈波浪边，上面几颗水珠
    P('M-20 -101C-36 -98 -40 -86 -36 -78Q-30 -84 -25 -76Q-18 -83 -12 -73Q-5 -81 1 -71Q8 -80 14 -73Q20 -82 27 -76Q32 -84 37 -79C40 -88 34 -99 18 -101Q0 -108 -20 -101Z','#3f9150'); P('M-20 -101C-34 -98 -38 -88 -35 -82Q-28 -92 -12 -96Q2 -99 18 -96Q30 -92 36 -83C38 -90 32 -99 18 -101Q0 -108 -20 -101Z','#7cc46c'); P('M-8 -98L-24 -79M0 -99V-75M8 -98L24 -79M-14 -100L-34 -84M14 -100L34 -85',None,'#2c6e3c',1.4,.7); [(O(x,y,2.6,2.2,'#dff6fb'),O(x-.8,y-.8,.9,.8,'#ffffff')) for x,y in ((-21,-90),(12,-86),(27,-90))]
people.LOOK['hs']=dict(beltItems=hs_pi,faceExtra=people._n(hs_lian,'hslian'))
def quan(F,J,x,z,r,a=.7,w=.018,n=3,y=WY+.006): # 身子周围一圈圈白水纹，只画朝镜头这半边
    for i in range(n): R=r*(1+.42*i); C=[J(x+R*math.cos(t),y,z-R*.8*math.sin(t))[0] for t in np.linspace(-.12,math.pi+.12,30)]; F.rib(C,J(x,y,z)[1]*w*(1-.22*i),(250,255,248),a*(1-.30*i),False,ta=.25,tb=.25)
def shui(F,J,x,z,y0,n,s,seed): # 溅起来的水：一颗颗水珠
    r=np.random.RandomState(seed)
    for i in range(n): a=r.uniform(-1.3,1.3); d=r.uniform(.25,1.)*s; p,k=J(x+d*math.sin(a)*1.1,y0+d*math.cos(a)*.95,z-.1); q=k*r.uniform(.010,.034); F.dot(*p,q,(246,250,236),.92,False); F.dot(p[0]-q*.3,p[1]-q*.3,q*.35,(255,255,255),1.,False)
def JJ(i,st,li,cam,foc=5): return tk(i,0,i if i==1 else i+1,1 if i==1 else 0,st,li,[(i,0,cam,foc)])
@JJ(0,'JYH',JYHL,R_(.62,1.34,2.15,.40,1.50,7.4,1420))
def _(c):
    wu(c,[(-6,.2,14,9,.5),(6,.4,15,9,.5)])
    c.M('hs',GX,CZ,y=GY,size=GS,rot=0,snap=1,contact=0,blink=9,eyes='closed',mouth='talk',open=.55,armR=-1.75,eR=-.75,armL=1.75,eL=.75,look=(0,0))
    c.M('ni',1.86,5.82,y=.46,flip=True,snap=1,eyes='half',mouth='flat',brow=-.35,armR=-2.25,eR=-.12,armL=.15,eL=.1,look=(-2,-5),fR='jue',faceExtra=wo_())
    c.F(lambda F,J:quan(F,J,GX,CZ-.12,.62,.75))
def pao(F,J,x,z,n,seed): # 水底下冒上来的泡
    r=np.random.RandomState(seed)
    for i in range(n): a=r.uniform(0,6.28); d=r.uniform(.22,.52); p,k=J(x+d*math.cos(a),WY+.012,z+d*.7*math.sin(a)-.05); q=k*r.uniform(.012,.030); F.dot(*p,q,(238,250,240),.75,False); F.dot(*p,q*.74,(196,214,150),.9,False); F.dot(p[0]-q*.35,p[1]-q*.35,q*.28,(255,255,255),1.,False)
@JJ(1,'JYQ',JYQL,R_(.02,.86,4.75,.10,.72,8,1130))
def _(c):
    wu(c,[(-6,.2,15,9,.5),(6,.4,16,9,.5)])
    for w,x,z,o in (('huhan',.30,11.5,dict(size=1.32)),('cy4',.98,11.3,dict(flip=True)),('cy6',-.62,11.3,{}),('cy1',-.36,10.85,{}),('cy3',.70,10.8,dict(flip=True))): c.M(w,x,z,y=.10,**dict(dict(eyes='happy' if w in('cy3','cy1') else 'open',mouth='grin' if w=='cy3' else 'o' if w=='cy1' else 'none' if w=='huhan' else 'smile',look=(3,6),snap=1,blink=9),**o))
    c.M('hanli',.16,10.5,y=.16,snap=1,eyes='open',mouth='flat',look=(2,7),blink=9,**SHJ)
    c.M('ni',1.38,7.7,y=-.44,flip=True,snap=1,contact=0,eyes='wide',mouth='o',brow=.7,armR=-1.75,eR=-.05,armL=-1.45,eL=-.1,lean=.20,look=(4,3),faceExtra=wo_())
    def f(F,J):
        quan(F,J,1.30,7.55,.46,.85,.022); shui(F,J,1.95,7.75,WY+.02,16,.55,5); shui(F,J,.62,7.6,WY+.0,14,.42,8); quan(F,J,BX,BZ-.06,.20,.9,.016,2); pao(F,J,BX,BZ-.1,16,4)
        for s in (-1,1): # 瓶子划出来的人字水纹
            C=[J(BX-.12-1.0*u,WY+.006,BZ+s*(.12+.30*u))[0] for u in np.linspace(0,1,16)]; F.rib(C,J(BX,WY,BZ)[1]*.016,(250,255,248),.7,False,ta=.05,tb=.95)
    c.F(f)
if __name__=='__main__': run(sys.modules[__name__])
