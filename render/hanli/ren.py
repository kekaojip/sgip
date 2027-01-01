# -*- coding: utf-8 -*-
"""把几段真人动作接成一串：Ren('hz2',起秒,长度,x,z,[(第几秒,'动作',{su,qi,you,jing,yuan,fl})…])，两段之间三分之一秒过渡。秒都写成片时间。
zou [(秒,x,z)…] 硬定走位；up [(秒,离地)…]；gai [(起,止,{参数})…] 盖掉某只手、身子；lian [(秒,{脸})…]；hold [(秒,右手,左手)…]"""
from zhenren import *
from zhenren import zhuan as _zh
ES=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
LI=dict(ban=dict(eo=.5,sm=0.,mw=.8,br=0.,ba=0.,mo=0.,es=1.),ping=dict(eo=1.,sm=0.,mw=.8,br=0.,ba=0.,mo=0.,es=1.),nu=dict(eo=1.,mo=.12,sm=-.7,ba=1.3,mw=1.,br=-.2,es=1.),hou=dict(eo=1.,mo=.75,sm=-.5,ba=1.3,mw=1.1,br=-.2,es=1.),jing=dict(eo=1.,es=1.35,mo=.5,sm=-.3,br=.9,ba=0.,mw=.8),xiao=dict(eo=-1.,sm=1.,mo=0.,br=.2,ba=0.,es=1.,mw=1.),pa=dict(eo=1.,es=1.3,mo=.3,sm=-.8,br=.9,mw=.8,ba=0.),meng=dict(eo=1.,es=1.1,mo=0.,sm=-.3,br=.6,ba=0.,mw=.7),yao=dict(eo=0.,mo=0.,sm=-.9,mw=.7,br=-.2,ba=.9,es=1.))
def lian_(*a): return [(t,LI[n]) for t,n in a]
class Ren(dong.Yan):
    def __init__(s,who,T0,T,x,z,duan,fl=1,y=0.,gai=(),lian=(),hold=(),rot=(),dou=(),size=1.,zou=None,up=(),L=(1.04,0),ran=None):
        s.a=(x,z,duan,fl,y,gai,lian,zou,up); s.who,s.T0,s.T,s.size,s.L,s.ran=who,T0,T,size,L,ran; r=lambda q:[(p[0]-T0,*p[1:]) for p in q]; s.hold=r(hold) or [(0,None,None)]; s.hold=([(0,None,None)] if s.hold[0][0]>0 else [])+s.hold; s.rot,s.ti,s.dou=r(rot),[],[(a-T0,b-T0,k) for a,b,k in dou]; s._ok=0
    def jian(s):
        if s._ok: return
        s._ok=1; x,z,duan,fl,y,gai,lian,zou,up=s.a; T0,T=s.T0,s.T; n=int(T*50)+2; t=np.arange(n)/50; cur=None; vx=np.zeros(n); vz=np.zeros(n); F=np.ones(n)
        for i,d in enumerate(duan):
            ts,nm_=max(0.,d[0]-T0),d[1]; o=dict(d[2]) if len(d)>2 else {}; f0=o.pop('fl',fl); yu=o.pop('yuan',0); a=min(n-1,int(round(ts*50))); tt,R,Q=_zh(nm_,T-ts+.2,**o); m=n-a; R={k:v[:m] for k,v in R.items()}; Q=Q[:m]
            f=1; ff=np.ones(m); cy=np.cos(Q[:,2])
            for j in range(m): f=1 if cy[j]>.25 else -1 if cy[j]<-.25 else f; ff[j]=f
            if yu or np.ptp(Q[:,0])+np.ptp(Q[:,1])<1.: ff[:]=1 # 原地的动作不许自己转身，朝哪边由 fl 定
            k=0. if yu else RS*s.size; qx=fl*0+f0*k*np.gradient(Q[:,1]); qz=k*.6*np.gradient(Q[:,0])
            if cur is None: cur={q:v.copy() for q,v in R.items()}; vx[a:]=qx; vz[a:]=qz
            else:
                w=ES(np.arange(m)/16.)
                for q,v in R.items():
                    if q=='t': continue
                    ww=w[:,None] if v.ndim>1 else w; cur[q][a:]=cur[q][a:]*(1-ww)+v*ww
                vx[a:]=vx[a:]*(1-w)+qx*w; vz[a:]=vz[a:]*(1-w)+qz*w
            F[a:]=f0*ff
        R=cur; R['t']=t; s.g=t; s.fl=F; s.X=x+np.cumsum(vx)-vx[0]; s.Z=z+np.cumsum(vz)-vz[0]
        if zou: u=[p[0]-T0 for p in zou]; s.X,s.Z=[sm(np.interp(t,u,[p[j] for p in zou]),13) for j in (1,2)]
        s.U=y+(sm(np.interp(t,[p[0]-T0 for p in up],[p[1] for p in up]),5) if up else 0*t)
        for u0,u1,P in gai:
            w=ES(np.minimum((t-(u0-T0))/.16,((u1-T0)-t)/.16))
            for k,v in P.items(): R[k]=R[k]*(1-w)+(v(t+T0) if callable(v) else v)*w
        if s.who=='ys': R['psi']=np.clip(R['psi'],9,26); R['tilt']=np.clip(R['tilt'],-.12,.2) # 发冠是正着画的，头别转太过
        cut=[0]+[i for i in range(1,n) if F[i]!=F[i-1]]+[n]; s.seg=[]; lian=sorted([(u-T0,k) for u,k in lian],key=lambda q:q[0]); bl=[(u,u+.16) for u in np.arange(1.1+(sum(map(ord,s.who))%7)*.2,T,2.9)]
        for a,b in zip(cut,cut[1:]):
            if b-a<2 and s.seg: continue
            t0=t[a]; q={k:(v[a:b]-t0 if k=='t' else v[a:b]) for k,v in R.items()}; st={}; [st.update(k) for u,k in lian if u<=t0+1e-6]; ks=[(0,st)]+[(u-t0,k) for u,k in lian if t0+1e-6<u<t[b-1]]
            for p,r in bl: # 眨眼
                e=dict(st); [e.update(k) for u,k in lian if u<=p]
                if t0+.1<p<t[b-1]-.3 and e.get('eo',1)>.4 and e.get('es',1)<1.2: ks+=[(p-t0,dict(eo=.05)),(r-t0,dict(eo=e.get('eo',1)))]
            s.seg.append((t0,t[b-1],pup.Actor(s.who,ks,max(.1,t[b-1]-t0)+.1,lambda u,t0=t0,d=F[a]:(d*float(np.interp(u+t0,t,s.X))/s.size,0.),raw=q)))
    def fang(s,c,**o): s.jian(); return super().fang(c,**o)
    def tou(s,c): s.jian(); return tou(s,c)
    def shou(s,c,zuo=0): # 手在世界里的位置；zuo=1 左手
        s.jian(); from rig import hand
        t=min(s.T,max(0.,c.T-s.T0)); q=next((q for q in s.seg if q[0]-1e-6<=t<=q[1]+.021),s.seg[-1]); st=q[2].at(t-q[0]); f=s.fl[min(len(s.g)-1,int(t*50))]; a,e=('aL','eL') if zuo else ('aR','eR'); _,w,g=hand(-17 if zuo else 16,-89,st[a]-st[e]*.5,st[e],1.); p=np.array([w[0]-6.5*math.sin(g),w[1]+6.5*math.cos(g)+57]); C,S_=math.cos(st['lean']),math.sin(st['lean']); p=pup.warp_pt(np.array([C*p[0]-S_*p[1]+st['hx'],S_*p[0]+C*p[1]-57+st['hy']]),st); k=1.75/185*s.size; I=lambda v:float(np.interp(t,s.g,v)); return I(s.X)+f*p[0]*k,I(s.U)-p[1]*k,I(s.Z)
