# -*- coding: utf-8 -*-
"""好感片子的夸张版场景：赃物堆 SDB、几十把锁的洞府 DFS，还有成片的人 ren_"""
import cv2
from xijing import cong
from hgcj import *
from hgcj2 import *
import hgcj,hgcj2
from real3d import *
def daizi(k=0): # 布钱袋：鼓肚子、扎紧的口、一圈褶子
    n,m=90,150; r=np.random.default_rng(20+k); u=np.linspace(0,1,n)[:,None]; a=np.linspace(0,2*np.pi,m,endpoint=False)[None]
    from scipy.interpolate import PchipInterpolator as PI
    R_f=PI([0,.05,.16,.34,.52,.66,.76,.82,.90,1.],[.0,.15,.25,.285,.25,.165,.075,.060,.115,.165]); Y=PI([0,.05,.16,.34,.52,.66,.76,.82,.90,1.],[.02,.0,.03,.13,.25,.34,.395,.42,.475,.51]); q=R_f(u); y=Y(u)
    ph=r.uniform(0,6.28,4); zh=np.clip((u-.42)/.34,0,1); f=1+zh*(.16*np.cos(11*a+ph[0])+.10*np.cos(17*a+ph[1]))+.055*np.cos(3*a+ph[2]+u*4)+.04*np.cos(5*a+ph[3]-u*7); y=y+.035*np.clip((u-.86)/.14,0,1)*np.cos(6*a+ph[1])
    V=np.stack([q*f*np.cos(a),y+0*a,q*f*np.sin(a)],-1).reshape(-1,3); V=V*(1+.05*noise3(V*7,40+k,2))[:,None]; T=gridT(n,m,True); T=np.vstack([T,T[:,[0,2,1]]]).astype(np.int32) if False else T
    return part(V,T,(1,1,1))
def sheng(): return tube([(.078*math.cos(a),.412+.006*math.sin(3*a),.078*math.sin(a)) for a in np.linspace(0,6.283,40)],[.013]*40,(1,1,1),8,80)
def yuanbao(): # 元宝：两头翘，中间鼓
    n,m=40,60; u=np.linspace(-1,1,n)[:,None]; a=np.linspace(0,2*np.pi,m,endpoint=False)[None]; w=np.sqrt(np.clip(1-u**2,0,1))**.7; y0=.075*np.abs(u)**2.2; V=np.stack([.15*u+0*a,y0+.045*w*np.sin(a)+.045*np.exp(-(u/.33)**2)*np.clip(np.sin(a),0,1)+.045,.075*w*np.cos(a)],-1).reshape(-1,3); return part(V,gridT(n,m,True)[:,[0,2,1]],(1,1,1))
def zangwu():
    b=hgcj2.shandao(); r=RN(5); X,Z=-1.15,6.0; CL=('#5a3f78','#8a2f28','#2f5a74','#9a7430','#3f6a48','#6a4a34')
    def hh(x,z): return 1.02*math.exp(-(((x-X)/1.15)**2+((z-Z+.05)/.85)**2)*1.1)
    for i in range(620):
        a=r.uniform(0,6.28); d=abs(r.normal(0,.95)); x,z=X+d*1.25*math.cos(a),Z+d*.80*math.sin(a)
        if abs(x-X)<.34 and -.12<z-Z<.5: continue
        y=max(0,hh(x,z)*r.uniform(.72,1.0)-.12); k=r.random()
        if k<.52: yw,kk,rr=r.uniform(0,6),r.uniform(.72,1.2),(r.normal(0,.45),r.normal(0,.45)); b.put(M(('dzz',i%4),lambda i=i:daizi(i%4),57),(x,y,z),yw,kk,rr,H(CL[i%6])); b.put(M('dzs',sheng,53),(x,y,z),yw,kk,rr,H('#c89a3c'))
        elif k<.90: [b.put(M('ybb',yuanbao,53),(x+r.normal(0,.12),y+.05+r.uniform(0,.08),z+r.normal(0,.12)),r.uniform(0,6),1.15,(r.normal(0,.4),r.normal(0,.4)),H('#d89a28')) for _ in range(4)]
        else: b.put(M('mxz',lambda:R3.join([boxm(1,.62,.72,.03)]),42),(x,y+.12,z),r.uniform(0,6),.42,(r.normal(0,.3),r.normal(0,.3)),H('#9a6238'))
    return b
reg('SDB',zangwu,'SDL',E((-.46,.40,-.72),(5.2,3.5,2.1),'#5a6cae','#c8a0a0','#f8c890','#ffc070','#e8b898',fogd=.010,ctop=-60.,cden=0.,expo=1.0,sk=.92,gk=1.,cl=1.),SDL,((.60,.60,.64),(.18,.32,.46),(.12,.20,.32),None),.60)
def suo1(b,x,y,z,k,c='#e2a83a',rz=0.):
    b.put(M('sbody',lambda:boxm(.44,.40,.16,.04),53),(x,y,z),0,k,(0,rz),H(c)); b.put(M('suo',lambda:tube([(-.13,0,0),(-.13,.15,0),(-.09,.25,0),(0,.29,0),(.09,.25,0),(.13,.15,0),(.13,0,0)],[.032]*7,(1,1,1),12,60),53),(x-.18*k*math.sin(rz),y+.17*k,z),0,k,(0,rz),H('#a8b2bc')); b.put(M('ky',lambda:sph(14,20,sc=(1,1,.2)),50),(x,y,z-.085*k),0,.05*k,tint=H('#1a1210'))
def suoman():
    b=hgcj.dongfu(True); r=RN(9); Z=7.9; ok=lambda x,y:not(abs(x+.13)<.55 and .84<y<1.98)
    for i in range(17): # 链子一圈一圈，脸那儿留一条缝
        s=1 if i%2 else -1; y0,y1=r.uniform(.1,2.6),r.uniform(.1,2.6); ym=(y0+y1)/2
        if .85<ym<2.1: y0+=1.0 if ym>1.45 else -1.0; y1+=.9 if ym>1.45 else -.9
        lian(b,(-1.5*s,y0,Z-.17-.012*i),(1.5*s,y1,Z-.17-.012*i),sag=.06)
    n=0
    while n<30:
        x,y=r.uniform(-1.35,1.35),r.uniform(.22,2.6)
        if not ok(x,y): continue
        suo1(b,x,y,Z-.42-.03*(n%4),r.uniform(.55,1.15),('#a87a2a','#7c848c','#8a5228')[n%3],r.normal(0,.16)); n+=1
    for i,(x,y,a) in enumerate(((-1.62,2.0,.06),(1.62,1.75,-.08),(-1.58,.95,-.05),(1.6,.7,.07),(-.75,2.72,.1),(.7,2.75,-.06),(-.95,1.45,-.12),(.98,1.42,.10))): decal(b,'fu%d'%i,'<rect width="120" height="300" fill="#f2c838"/><rect x="8" y="8" width="104" height="284" fill="none" stroke="#b8281c" stroke-width="5"/>'+tx(60,92,72,'封','#b8281c',900,SF)+'<path d="M60 110V270M34 140H86M40 170Q60 200 82 170M34 214H86M44 240L76 262M76 240L44 262" stroke="#b8281c" stroke-width="7" fill="none"/>',120,300,x,y,Z-.56,.30,.75,57,1.,a*0,d=420)
    return b
DFS=dict(setsyr.PKN); reg('DFS',suoman,'DFS',hgcj._df(),DFS,real.DAYL,.60)

# ---------- 会动的真 3D 道具：用同一套光追先渲成透明底的图 ----------
def jia3():
    b=B(); W='#7a5234'
    box(b,-.42,.42,.0,.52,-.24,.24,42,W,.02); [box(b,-.44,.44,y,y+.05,-.26,.26,42,'#4e3322',.01) for y in(.02,.44)]; box(b,-.07,.07,.24,.36,-.275,-.25,53,'#b88a34',.01)
    b.put(M('jt1',lambda:tube([(-.56,0,0),(.56,0,0)],[.155,.155],(1,1,1),30,60),57),(0,.68,0),tint=H('#3c5c86')); b.put(M('jt2',lambda:lun([(.001,0),(.155,0),(.158,.01),(.12,.02),(.001,.02)],40,20),57),(.56,.68,0),0,1.,(0,-math.pi/2),H('#b8c0c8')); [b.put(M('jt3',lambda:tube([(0,.162*math.cos(a),.162*math.sin(a)) for a in np.linspace(0,6.283,30)],[.016]*30,(1,1,1),8,60),57),(x,.68,0),tint=H('#b08a4a')) for x in(-.30,.28)]
    box(b,-.60,.60,.86,.92,-.30,.30,42,'#8a5e38',.012); [box(b,x-.03,x+.03,.70,.88,z-.03,z+.03,42,'#6a4428',.008) for x in(-.52,.52) for z in(-.24,.24)]
    b.put(M('jg',lambda:lun([(.001,0),(.15,0),(.23,.10),(.245,.24),(.20,.36),(.225,.40),(.19,.40),(.17,.35),(.001,.30)],60,60),50),(-.26,.92,0),tint=H('#4e362a'))
    b.put(M('jp',lambda:lun([(.001,0),(.09,0),(.13,.16),(.15,.17),(.15,.20),(.12,.20),(.001,.17)],40,40),41),(.30,.92,0),tint=H('#a8583a')); b.put(M('jy',lambda:cong(61,('#4e7a34','#84a84a'),420,(.35,.6),.40),47),(.30,1.30,0),0,.21); cyl(b,.30,0,.014,1.08,1.34,48,'#6a5030')
    b.put(M('jgg',lambda:lun([(.001,0),(.16,.02),(.27,.09),(.31,.17),(.30,.18),(.24,.10),(.001,.04)],60,40),53),(-.24,1.32,0),0,1.,(0,.10),H('#3a3e44')); b.put(M('jgb',lambda:tube([(0,0,0),(.42,.10,0)],[.018,.022],(1,1,1),12,20),48),(.05,1.49,0),tint=H('#6a4428'))
    for i in range(3): b.put(M(('jz',i),lambda i=i:lun([(.001,0),(.17-.012*i,0),(.175-.012*i,.02),(.175-.012*i,.13),(.165-.012*i,.145),(.001,.145)],50,40),42),(-.22+.015*i,1.46+.145*i,0),i*.7,1.,tint=H(('#a8824e','#9a7444','#b08a56')[i]))
    b.put(M('jzg',lambda:lun([(.001,.10),(.05,.09),(.14,.03),(.15,0),(.001,.0)],40,40),42),(-.19,1.90,0),tint=H('#8a6438')); deng(b,.02,1.98,0,0) if 0 else None
    return b
def dai3(i=0):
    b=B(); c=('#8a2f28','#2f5a74','#5a3f78','#9a7430')[i]; b.put(M(('dzz',i%4),lambda:daizi(i%4),57),(0,0,0),.4*i,1.,tint=H(c)); b.put(M('dzs',sheng,53),(0,0,0),0,1.,tint=H('#c89a3c')); return b
reg('JIA3',jia3,'JIA3L',E((-.55,.62,-.55),(4.6,3.9,3.2),'#6a7484','#6a7484','#8a8e94','#ffffff','#8a8e94',fogd=0.,cl=0.,gk=0.,expo=.95,sk=.9),dict(setsyr.PKN),real.DAYL,.5)
for i in range(4): reg('DAI3%d'%i,lambda i=i:dai3(i),'JIA3L',R3.LITS['JIA3L'],dict(setsyr.PKN),real.DAYL,.5)
def tu3(k,cx,cy,w,h,px,dim=(1,1,1)): # 场景 k 里以 (cx,cy) 为中心、宽 w 高 h 米的一块，渲成透明底
    import world; D=7.; W,Hh=int(px),int(px*h/w); f=W/w*D*1920/W; cam=world.look_at(cx-.9,cy+.5,-D,cx,cy,0,f); old=R3.cur[0]; im,z=R3.render(k,'JIA3L',cam,W*2,Hh*2,0.,20); old and R3.use(old); a=(z>1e-5).astype(np.float32); a=cv2.resize(a,(W,Hh),interpolation=cv2.INTER_AREA); m=cv2.resize(im.astype(np.float32)*(z>1e-5)[...,None],(W,Hh),interpolation=cv2.INTER_AREA)*np.array(dim[::-1],np.float32); return np.ascontiguousarray(np.dstack([m,a*255]).clip(0,255).astype(np.uint8))
