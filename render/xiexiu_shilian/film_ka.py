# -*- coding: utf-8 -*-
"""韩立出场卡：你认出他 → 定格 → 罗盘滚进来 → 旁白报家门 → 收走，接着演"""
import sys
from leng import *
from chuanyue import *
from cj1 import *
from cj1 import zhan as _z
import lib6,ka
G0,G1=.72,9.08 # 定格的那一刻；圆盘开始收的那一刻
P=dict(who='hanli',name='韩立',zi='凡',tou='能跑就跑　绝不逞强',xiao='七玄门弟子，爱好排队，擅长跑路',zhi=[('排队','第 3701 号'),('跑路','9999'),('寿命','未完待续')],zhu=[('木','#2f9a4a',0),('火','#d8402a',0),('土','#c8902a',0),('缺','#999',1),('水','#2f7fc8',0)])
TT=dict(gun=G0,men=1.30,zhuan=1.62,ban=2.02,jian=(2.28,4.92,5.72,6.92),tui=G1)
K=ka.Ka(P,TT,int(os.environ.get('SPP','28')))
@tk(0,0,0,1,'YT',YTL,[(0,0,R_(-.95,1.30,2.7,.42,1.36,6.9,1330),5)])
def _(c):
    wu(c,[(-9,1.2,24,15,.5),(9,4.,30,14,.45)]); u=c.T if c.T<G0 else G0+max(0,c.T-G1-.42)
    r=np.random.RandomState(6)
    for i in range(15,-1,-1): x,y,z=_z(1.9+i*1.32,r.uniform(-.32,.32)); c.M(QUE[(i*5+i//6+2)%6],x,z,y=y,flip=i%5==2,eyes='half' if i%4==1 else 'open',mouth='flat',look=(3,-3),handR=slip(1) if i%3==0 else None,armR=-.9 if i%3==0 else -.2)
    c.M('hanli',1.02,6.75,flip=True,eyes='open' if u>.12 else 'closed',mouth='flat',look=(3,0),armR=-.9,eR=-.7,handR=slip(1)); c.M('ni',-.42,6.15,eyes='wide',mouth='o' if u<.2 or u>.62 else 'talk',look=(5,0),armR=-1.6,eR=-.2,armL=.7,eL=.4,brow=.7,lean=-.06)
if __name__=='__main__':
    f0=lib6.frame; keep={}
    def cue(t,V):
        q=next((x[2] for x in CUES if x[0]<=t<x[1]),''); q and kit.V.put(*kit.V.text('cue',q))
    def fr(t):
        if t<G0: return f0(t)
        if t>=G1+.44: return f0(t)
        if 'z' not in keep: C=list(CUES); CUES[:]=[]; keep['z']=f0(G0).copy(); CUES[:]=C
        u=t-G0; b=keep['z'].astype(np.float32); g=b.mean(2,keepdims=True); k=.32*min(1,u*7); b=(b*(1-k)+g*k)*(1-.12*min(1,u*7)); fl=max(0,1-u*9)*.55; b=b*(1-fl)+255*fl
        V=kit.V; V.out[:]=K.draw(t,b); cue(t,V); return V.out
    lib6.frame=fr; run(sys.modules[__name__])
