# -*- coding: utf-8 -*-
"""给整个镜头文件换上软动作：import ruan 之后，站着的人（c.M）全走 dong.Yan。坐着、背身、吊着、倒下的照旧。"""
import math,numpy as np,kit3,people,dong
from dong import Yan
DT=kit3.DT; _seg,_draw=kit3.seg,kit3.draw; HK=('front','back','over','faceExtra','beltItems')
EY=dict(open=dict(eo=1.,es=1.),half=dict(eo=.50,es=1.),closed=dict(eo=0.,es=1.),wide=dict(eo=1.,es=1.32),happy=dict(eo=-1.,es=1.),angry=dict(eo=1.,es=1.),strain=dict(eo=0.,es=1.),none=dict(eo=0.,es=1.))
MO=dict(flat=(0.,0.,.8),smile=(0.,1.,1.),grin=(.62,1.,1.25),frown=(0.,-.85,.9),o=(.50,-.2,.7),teeth=(.40,-.55,1.35),talk=(.35,.3,.9),none=(0.,0.,.8))
def face(o):
    e,m=o.get('eyes','open'),o.get('mouth','flat'); a=MO.get(m,MO['flat']); d=dict(EY.get(e,EY['open']),mo=a[0],sm=a[1],mw=a[2]); b=o.get('brow',0.)
    d['ba']=1.2 if e=='angry' or b<-.3 else .9 if e=='strain' else 0.; d['br']=.9 if e=='wide' else -.25 if d['ba'] else .75*max(0,b); lx,ly=o.get('look',(0,0)); d['lx'],d['ly']=.35*lx,.30*ly; d['psi']=17.5+.9*lx if lx>=0 else 17.5+2.2*lx; d['pitch']=max(-.8,min(.8,-.085*ly)); return d
def seg(key,I,D,t0,ev=(),pre=None):
    q=_seg(key,I,D,t0,ev,pre); O=[d[1] for d in D]; N=[d[0] for d in D]; who,m=key
    if len(I)<3 or any(o.get('sit') or o.get('chair') or o.get('rear') or o.get('snap') or abs(o.get('rot') or 0)>.3 or not o.get('contact',1) for o in O): return q
    n=len(I); g=np.arange(n)*DT; K=[(0.,{})]; last={}; yb=min(o.get('y',0.) for o in O); r=np.random.RandomState(sum(map(ord,who))*7+m); pf=None
    for i in range(n):
        o,N_=O[i],N[i]; d=face(o); d.update(aR=N_['armR'],aL=N_['armL'],eR=N_['eR'],eL=N_['eL'],tilt=1.15*N_['tilt'],lean=1.2*N_['lean'],hy=N_['hy'],hx=N_['hx'],bend=26*N_['lean'])
        ch={k:float(v) for k,v in d.items() if abs(v-last.get(k,99))>(.02 if k not in ('hy','hx','bend','psi') else .4)}
        if ch: K.append((g[i],ch)); last.update(ch)
        f=(o.get('eyes','open'),o.get('mouth','flat'))
        if pf and f!=pf and i>3: # 换脸的时候身子也动一下
            big=f[0] in ('wide','strain','angry') or f[1] in ('o','teeth','grin'); a=1. if big else .45; K+=[(g[i]-.06,dict(sq=1-.09*a)),(g[i]+.10,dict(sq=1+.09*a)),(g[i]+.30,dict(sq=1.))]
        pf=f
    t=r.uniform(.6,2.2)
    while t<g[-1]: # 眨眼，站着不动也有小动静
        i=int(t/DT); e=O[i].get('eyes','open')
        if e in ('open','angry','wide') and O[min(n-1,i+8)].get('eyes','open')==e: K+=[(t,dict(eo=0.)),(t+.09,dict(eo=1.))]
        if e in ('open','half','happy'): p=last_psi(K,t); K+=[(t+.5,dict(psi=p+r.uniform(-7,3)))]
        t+=r.uniform(1.6,3.4)
    hold=[(0.,O[0].get('handR'),O[0].get('handL'))]; hk=[(0.,{k:O[0][k] for k in HK if k in O[0]})]
    for i in range(1,n):
        h=(O[i].get('handR'),O[i].get('handL'))
        if h!=hold[-1][1:]: hold.append((g[i],*h))
        k_={k:O[i][k] for k in HK if k in O[i]}
        if k_!=hk[-1][1]: hk.append((g[i],k_))
    lu=[(g[i],N[i]['x'],N[i]['z']) for i in range(0,n,3)]+[(g[-1]+.3,N[-1]['x'],N[-1]['z'])]; up=[(g[i],O[i].get('y',0.)-yb) for i in range(0,n,2)]; fl=[(0.,int(N[0]['fl']))]
    for i in range(1,n):
        if N[i]['fl']!=fl[-1][1]: fl.append((g[i],int(N[i]['fl'])))
    q['yan']=(Yan(who,t0+I[0]*DT,g[-1]+.2,lu,[k for k in K if k[1]],size=O[0].get('size',1.),up=up,hold=hold,face=fl,L=O[0].get('L',(1.04,0))),yb,hk); return q
def last_psi(K,t): return next((k['psi'] for a,k in reversed(K) if a<=t and 'psi' in k),17.5)
def draw(c,who,x,z,o,q,i,t,m):
    if not q.get('yan'): return _draw(c,who,x,z,o,q,i,t,m)
    A,yb,hk=q['yan']; k=[h for a,h in hk if a<=max(0,c.T-A.T0)+1e-6][-1]; old=people.LOOK.get(who); people.LOOK[who]=dict(old or {},**k); A.lk=id(k)
    try: A.fang(c,dy_=yb,ground=yb)
    finally:
        if old is None: people.LOOK.pop(who)
        else: people.LOOK[who]=old
kit3.seg,kit3.draw=seg,draw
