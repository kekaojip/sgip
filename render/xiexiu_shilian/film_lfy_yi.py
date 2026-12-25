# -*- coding: utf-8 -*-
"""妖王的宝贝翅膀（风雷翅）。yumao 是架子上那对立体的，chi 是韩立背在身上那对平面的，样子一致：
翅骨先抬后展，长羽从里到外一根压一根扇开，根上白、尖上蓝。第一版一根根分开像冰棍，用户说「好丑」，羽毛要宽、要压着排"""
import math,numpy as np
from real3d import M,sph,H
WX,WY_,WZ_=-1.95,1.02,8.35
def gu(u): # 翅骨：肩 -> 腕 -> 尖
    P=np.array([(.04,-.06),(.18,.66),(.66,.98),(1.16,.86)]); return (1-u)**3*P[0]+3*u*(1-u)**2*P[1]+3*u*u*(1-u)*P[2]+u**3*P[3]
CENG=((17,.92,1.62,.165,0.,1.),(14,.52,.86,.150,-.05,.55),(12,.27,.42,.125,-.10,.12)) # 根数、里外长度、半宽、前后、尖上多蓝
def jiao(u): return 184-112*u**1.25 # 羽毛朝向：180 直着往下，90 往外
def chang(u,l0,l1): return (l0+(l1-l0)*math.sin(math.pi*.5*min(1,u*1.15))**1.2)*(1-.16*max(0,u-.86)/.14)
def yu(s,lan): # 一根羽：根窄尖圆，往外弯一点，根白尖蓝
    V,N,C,T=sph(40,22,sc=(1,1,.16)); V=np.array(V,float); y=V[:,1].copy(); V[:,0]=V[:,0]*(.80+.26*y); m=np.abs(V[:,0])<.06; V[:,0]-=s*.16*(y*y-.3); C=np.array(C,float); w=np.clip(y+.1,0,1)[:,None]**1.4*lan; C[:,:3]=C[:,:3]*(1-w)+np.array(H('#2f86c8'))*w; C[m,:3]*=.72; return V,N,C,T
def yumao(b,s,c1=None,c2=None):
    o=np.array([WX,WY_+.12,WZ_])
    for lay,(n,l0,l1,wd,dz,lan) in enumerate(CENG):
        for i in range(n):
            u=i/(n-1); g=gu(.06+.94*u); a=math.radians(jiao(u)); l=chang(u,l0,l1); d=np.array([s*math.sin(a),math.cos(a),0]); p=o+[s*g[0],g[1],dz-.006*i]+d*l/2
            b.put(M(('yum4',s,lay),lambda:yu(s,lan),50),tuple(p),0,wd,(0,-s*a),np.array(H('#f4f8fc'))*(1.-.03*(i%2)),sy=l/2)
    for i in range(22): u=i/21; g=gu(u); b.put(M('gu4',lambda:sph(16,20),50),(o[0]+s*g[0],o[1]+g[1],o[2]-.13),0,.085*(1-.55*u),tint=np.array(H('#ffffff'))*(.96-.04*(i%2)))
def chi(P,O,ink,G,E,K=62.): # 韩立背上那对
    for s in(-1,1):
        X=lambda q:(s*(6+q[0]*K),-78-q[1]*K*.92)
        for lay,(n,l0,l1,wd,dz,lan) in enumerate(CENG):
            for i in range(n):
                u=i/(n-1); a=math.radians(jiao(u)); l=chang(u,l0,l1)*K*.92; d=np.array([s*math.sin(a),-math.cos(a)]); m=np.array([-d[1],d[0]]); o=np.array(X(gu(.06+.94*u))); w=wd*K*.95; q=lambda f,v:'%.1f %.1f'%tuple(o+d*l*f+m*w*v)
                P(f'M{q(0,-.4)}C{q(.35,-.9)} {q(.8,-1.15)} {q(1,0)}C{q(.8,1.15)} {q(.35,.9)} {q(0,.4)}Z','#b4c8dc'); P(f'M{q(0,-.36)}C{q(.35,-.8)} {q(.78,-1.0)} {q(.97,-.05)}C{q(.78,.7)} {q(.35,.6)} {q(0,.2)}Z','#ffffff')
                if lan>.3: P(f'M{q(.62,-.98)}C{q(.8,-1.0)} {q(.95,-.5)} {q(1,0)}C{q(.95,.5)} {q(.8,1.0)} {q(.62,.98)}Q{q(.74,0)} {q(.62,-.98)}Z','#4a9ad4' if lay==0 else '#8cc4e8')
                P(f'M{q(.05,0)}L{q(.9,0)}',None,'#8aa6c0',.9,.6)
        c='M'+'L'.join('%.1f %.1f'%X(gu(u)) for u in np.linspace(0,1,14)); P(c,None,'#b4c8dc',9.); P(c,None,'#ffffff',6.4)
