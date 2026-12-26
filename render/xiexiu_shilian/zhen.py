# -*- coding: utf-8 -*-
"""写实加强：石头有大小几层起伏，叶子更小更密，颜色收灰。片子里 import 它就生效"""
import numpy as np,math,sys
import real3d as R3, hgcj,hgcj2
from real3d import part,gridT,noise3,H
def fb(V,seed,o=5,l=2.03):
    s=0;a=.5
    for i in range(o): s=s+a*noise3(V*l**i,seed+i*3,1); a*=.52
    return s
def shitou(seed): # 崩裂过的石头：先切出棱面，再叠层理、崩口、坑洼
    n,m=130,190; a=np.linspace(0,np.pi,n)[:,None];b=np.linspace(0,2*np.pi,m,endpoint=False)[None];V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3);r=np.random.default_rng(170+seed);V=V*(1+.16*noise3(V*1.2,seed,2))[:,None]
    for k in range(22): q=r.normal(0,1,3)*[1,.8,1];q/=np.linalg.norm(q);d=V@q;V=V-np.maximum(0,d-r.uniform(.50,.84))[:,None]*q*.96
    D=V/np.linalg.norm(V,axis=1,keepdims=True); lay=V[:,1]*7.5+1.6*noise3(V*1.3+3,seed+8,2); st=np.abs((lay%1)-.5)*2; ri=1-np.abs(noise3(V*2.3+5,seed+11,3))*3.2
    k=1+.085*noise3(V*2.6,seed+1,3)+.050*noise3(V*6.5,seed+4,3)+.024*noise3(V*15,seed+6,2)+.012*noise3(V*34,seed+7,2)-.030*np.clip(st-.72,0,1)*3-.055*np.clip(ri-.80,0,1)*5
    return part(V*k[:,None]*[1.15,.80,.92],gridT(n,m,True),(1,1,1))
R3.rockm=hgcj.rockm=hgcj2.rockm=shitou
_ml=R3.maple_leaf
def ye(seed,col,n=2600): # 树冠的叶子：小一半，多三倍
    if n<10: # 地上的落叶：带尖的小叶子，边上卷起来
        r=np.random.default_rng(seed); K=11; t=np.linspace(0,2*np.pi,K,endpoint=False); q=.028*(1+.42*np.cos(5*t)); V=np.stack([q*np.cos(t),.010+.012*np.cos(2*t+1),q*np.sin(t)],-1); V=np.vstack([[0,.004,0],V]); T=np.array([[0,1+(i+1)%K,1+i] for i in range(K)]); T=np.vstack([T,T[:,[0,2,1]]]).astype(np.int32); C=np.ones((K+1,4)); C[:,:3]=np.array(H(col[seed%len(col)])); C[0,:3]*=.6; return V,np.tile([0,1.,0],(K+1,1)),C,T
    V,N,C,T=_ml(seed,col,int(n*3.4)); c=V.reshape(-1,4,3).mean(1); V=(c[:,None]+(V.reshape(-1,4,3)-c[:,None])*.52).reshape(-1,3); return V,N,C,T
R3.maple_leaf=hgcj2.maple_leaf=ye; MAP=('#c8862a','#b0581e','#dcae44')
R3.MAP=MAP
F=np.float32
def tone(c): # 压高光，颜色收一点，暗部有层次
    c=np.maximum(c,0);l=(c@np.array([.3,.59,.11],F))[...,None];c=np.maximum(l+(c-l)*.94,0);y=1-np.exp(-c*1.10);y=np.clip(y/.96,0,1)**(1/2.2);return np.clip(y+(y*y*(3-2*y)-y)*.42,0,1)
R3.tone=tone
def qi(k,sc=.55): # 太阳别那么黄：往中性白收
    e,l=R3.LITS[k]; e=e.copy(); S=e.reshape(-1); s=S[3:6]; L=float(s@np.array([.3,.59,.11],s.dtype)); S[3:6]=s*(1-sc)+np.array([1.06,1.,.90],s.dtype)*L*sc; g=S[15:18]; Lg=float(g@np.array([.3,.59,.11],g.dtype)); S[15:18]=g*.6+np.array([1.04,1.,.93],g.dtype)*Lg*.4; R3.LITS[k]=(e,l)
for k,v in (('SDL',.45),('ZYL',.40),('BYL',.5),('DFL',.6),('DF0',.6),('DFS',.6),('CML',.45),('JSL',.4),('JS0',.4),('XSL',.35)):
    if k in R3.LITS: qi(k,v)

def suishi(k,xr,zr,n,ok=None,cols=('#8a8276','#6e685e','#a0927c','#5e5a54'),s=(.012,.07),ye=None,gy=lambda x,z:0.): # 给场景撒真的碎石、碎土块、枯叶
    f=R3.SC[k]
    def g():
        b=f(); r=np.random.default_rng(len(k)*7+n)
        for i in range(n):
            x,z=r.uniform(*xr),r.uniform(*zr)
            if ok and not ok(x,z): continue
            q=s[0]+(s[1]-s[0])*r.random()**3.2; b.put(R3.M(('rk',i%6),lambda i=i:shitou(i%6),41),(x,gy(x,z)+q*.22,z),r.uniform(0,6),q,(r.normal(0,.3),r.normal(0,.3)),np.array(H(cols[i%len(cols)]))*r.uniform(.7,1.15))
        for i in range(ye or 0): x,z=r.uniform(*xr),r.uniform(*zr); b.put(R3.M(('fl9',i%3),lambda i=i:R3.maple_leaf(i%3,('#7a5a34','#5e4a30','#94744a'),1),47),(x,.012+.02*r.random(),z),r.uniform(0,6),r.uniform(.6,1.4),(r.normal(0,.4),r.normal(0,.4)))
        return b
    R3.SC[k]=g
for k in('SD','SDB'):
    if k in R3.SC: suishi(k,(-5,5),(.8,16),3200,None,('#94806a','#7a6a5a','#a89478','#665a50'),(.012,.085),160)
suishi('BYY',(-1.15,1.15),(.8,13),900,lambda x,z:abs(x-.10*math.sin(z*1.7))>.35,s=(.01,.05),ye=60)
for k in('DF','DF0','DFS'): suishi(k,(-6,6),(1,7.6),1500,None,s=(.01,.06),ye=140)
for k in('JS','JS0'): suishi(k,(-6,6),(1,8),900,None,s=(.008,.035),ye=60)
for k in('ZY','ZYF','ZYN'): suishi(k,(-7,7),(.6,9.6),1500,None,s=(.01,.05))
suishi('XSJ',(-9,9),(.8,14),2600,None,('#7a4a40','#5e3a34','#94604e','#4e3630'),(.012,.09))
suishi('CM',(-1.9,1.9),(-1,20),1500,None,s=(.01,.05))
suishi('CSZ',(-5.4,5.4),(1.5,11),1500,lambda x,z:(x-1.05)**2+(z-8.9)**2>8,s=(.012,.08))
