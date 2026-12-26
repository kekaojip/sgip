# -*- coding: utf-8 -*-
"""软动作接进线画立体：身子能弯能压扁，头能转，动作带弹性，还会跑、撞、摔、被拎起来。
A=Yan('hlz', 起秒, 长度, 路线, 关键点, …)；镜头函数里 A.fang(c)。
路线 [(秒,x,z)…]，跑多快、迈几步、脸朝哪边自己算；关键点 [(秒,{参数})…]，参数看 xieshi-yuantou-donghua 技能的表。
现成动作都是返回一串关键点的函数，用 + 接起来：jing(1.2)+fadou…"""
import math,numpy as np
import figs,pup,people,kit3
from world import live
figs.bare=lambda t,soft=False:t                 # 线画立体要留描边
figs.MPU=pup.MPU=1.75/185
HL=lambda f:(lambda *a:f(*a[:5])) if f else None # 手里的东西
ez=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)))
MIR=('psi','lx','lean','bend','tilt','hx')
class Yan:
    def __init__(s,who,T0,T,lu,K,size=1.,up=(),hold=(),rot=(),ti=(),dou=(),face=None,L=(1.04,0),ran=None):
        """up [(秒,离地米)…] 直线连；hold [(秒,右手,左手)…]；rot [(秒,弧度)…] 整个人转；ti [(起,止)] 蹬腿；dou [(起,止,力度)] 发抖；face [(秒,±1)…] 硬定朝向"""
        s.who,s.T0,s.T,s.size,s.L,s.ran=who,T0,T,size,L,ran; s.hold=list(hold) or [(0,None,None)]; s.rot,s.ti,s.dou=list(rot),list(ti),list(dou)
        lt=np.array([p[0] for p in lu],float); lx=np.array([p[1] for p in lu],float); lz=np.array([p[2] for p in lu],float); n=int(T*50)+2; g=np.arange(n)/50
        sm=lambda v:np.convolve(np.pad(np.interp(g,lt,v),4,mode='edge'),np.ones(9)/9,'valid'); s.X,s.Z=sm(lx),sm(lz); s.g=g; ut=[p[0] for p in up] or [0]; uh=[p[1] for p in up] or [0]; s.U=np.interp(g,ut,uh)
        v=np.hypot(np.gradient(s.X),np.gradient(s.Z))*50; s.dist=np.cumsum(v)/50; s.v=v; air=np.array([any(a<=t<b for a,b in s.ti) for t in g])|(s.U>.03); s.run=np.clip((v-.35)/1.1,0,1)*(1-air)
        fl=np.zeros(n); f=1
        if face:
            for i,t in enumerate(g): fl[i]=[q for a,q in face if a<=t+1e-9][-1]
        else:
            dx=np.gradient(s.X)*50
            for i in range(n):
                if abs(dx[i])>.5: f=1 if dx[i]>0 else -1
                fl[i]=f
        s.fl=fl; cut=[0]+[i for i in range(1,n) if fl[i]!=fl[i-1]]+[n]; K=sorted(((t,k) for t,k in K),key=lambda q:q[0]); s.seg=[]; cur=dict(pup.REST)
        for a,b in zip(cut,cut[1:]):
            t0,t1=g[a],(g[b-1] if b<=n else T); d=fl[a]; st=dict(cur)
            for t,k in K:
                if t<=t0+1e-6: st.update(k)
            ks=[(0,st)]
            if a: m=dict(st); [m.__setitem__(q,-m[q]) for q in MIR]; ks=[(0,m),(.012,st)] # 转身：从反过来的样子弹过来
            ks+=[(t-t0,k) for t,k in K if t0+1e-6<t<t1+.05]
            pos=lambda t,t0=t0,d=d:(d*float(np.interp(t+t0,g,s.X))/size,float(np.interp(t+t0,g,s.U))/size); ga=lambda t,t0=t0:(float(np.interp(t+t0,g,s.dist))/size,float(np.interp(t+t0,g,s.run)))
            s.seg.append((t0,t1,pup.Actor(who,ks,t1-t0+.15,pos,ga)))
    def fang(s,c,**o): # 放进镜头
        if isinstance(c,kit3.Dry): return
        t=min(s.T,max(0.,c.T-s.T0)); q=next((q for q in s.seg if q[0]-1e-6<=t<=q[1]+.021),s.seg[-1]); st=dict(q[2].at(t-q[0])); fl=s.fl[min(len(s.g)-1,int(t*50))]; I=lambda v:float(np.interp(t,s.g,v)); x,z,y=I(s.X),I(s.Z),I(s.U)
        for a,b,k in s.dou:
            if a<=t<b: st['tilt']+=.05*k*math.sin(t*46); st['hx']+=1.6*k*math.sin(t*52); st['aR']+=.10*k*math.sin(t*49); st['aL']+=.10*k*math.sin(t*44+1)
        for a,b in s.ti:
            if a<=t<b: w=min(1,(t-a)/.15,(b-t)/.15); st['fA']=(-9+17*math.sin(t*17)*w,-8-9*max(0,math.cos(t*17))*w); st['fB']=(11-17*math.sin(t*17)*w,-8-9*max(0,-math.cos(t*17))*w)
        r=float(np.interp(t,[p[0] for p in s.rot],[p[1] for p in s.rot])) if s.rot else 0.; h=[p for p in s.hold if p[0]<=t+1e-9][-1]; k=1.75/300*s.size*o.pop('big',1.); x+=o.pop('dx',0.); y+=o.pop('dy_',0.); z=o.pop('z_',z); W,H=figs.CW*k,figs.CH*k; fy=(figs.CH-figs.FY)*k
        tx=live(('yan',id(s),round(t*50),h[0],getattr(s,'lk',0)),lambda:_u8(pup.draw(st,s.who,holdR=HL(h[1]),holdL=HL(h[2]),fR='open' if h[1] is None or getattr(h[1],'__name__','').startswith('hong') else 'fist',sc=2.6),s.ran))
        c.w.bill(tx,x,z,W,H,c.cam,y=y-fy,ax=figs.FX/figs.CW if fl>0 else 1-figs.FX/figs.CW,ground=o.pop('ground',0.),fl=o.pop('fl',1),L=s.L,flip=fl<0,rot=-r*fl,piv=(0,fy+o.pop('zz',0.)),out=c.out,**o); return x,y,z,fl
def jin(c=(1.,.80,.36),m=.62): # 元神的颜色：整个人罩一层光色
    def f(q): g=(q[...,:3]@np.array([.35,.5,.15],np.float32))[...,None]; q=q.copy(); q[...,:3]=q[...,:3]*(1-m)+(g*.72+q[...,3:]*.28)*np.array(c,np.float32)*m; return q
    return f
def shou(A,t,x,y,big=1.,dx=0.,dy_=0.,zui=False): # 他右手（zui=True 是嘴）在世界里的位置，跟 fang 用一样的 big dx dy_
    from rig import hand
    t=min(A.T,max(0.,t-A.T0)); q=next((q for q in A.seg if q[0]-1e-6<=t<=q[1]+.021),A.seg[-1]); s=q[2].at(t-q[0]); fl=A.fl[min(len(A.g)-1,int(t*50))]; _,w,a=hand(16,-89,s['aR']-s['eR']*.5,s['eR'],1.); p=np.array([w[0]-6.5*math.sin(a),w[1]+6.5*math.cos(a)+57]); m_=pup.head_xf(s)[0]((41*math.sin(math.radians(s['psi'])),21-s['pitch']*11)); c,n=math.cos(s['lean']),math.sin(s['lean'])
    p=pup.warp_pt(np.array(m_) if zui else np.array([c*p[0]-n*p[1]+s['hx'],n*p[0]+c*p[1]-57+s['hy']]),s); k=1.75/185*A.size*big; return x+dx+fl*p[0]*k,y+dy_-p[1]*k
def _u8(q,f=None):
    q=f(q) if f else q; return np.ascontiguousarray((np.clip(q[...,[2,1,0,3]],0,1)*255+.5).astype(np.uint8))
# ================= 现成动作：每个返回一串关键点 =================
K=lambda t,**k:[(t,k)]
def zhan(t): return K(t,hy=0.,hx=0.,sq=1.,lean=0.,bend=0.,tilt=0.,kn=0.,aR=.1,aL=-.05,eR=-.3,eL=-.3)               # 站回来
def lian(t,m): return K(t,**dict(xiao=dict(eo=1.,mo=0.,sm=1.,mw=1.,br=0.,ba=0.,es=1.),le=dict(eo=-1.,mo=.75,sm=1.,mw=1.2,br=.2,ba=0.,es=1.),leng=dict(eo=.72,mo=0.,sm=0.,mw=.8,br=0.,ba=.3,es=1.),xiong=dict(eo=1.,mo=.55,sm=-.35,mw=1.25,br=-.3,ba=1.2,es=1.),pa=dict(eo=1.,mo=.35,sm=-.8,mw=.8,br=.9,ba=0.,es=1.34),ku=dict(eo=0.,mo=.35,sm=-.9,mw=1.1,br=.8,ba=0.,es=1.),hen=dict(eo=1.,mo=0.,sm=-.6,mw=.9,br=-.2,ba=1.3,es=1.),yao=dict(eo=0.,mo=0.,sm=-.9,mw=.7,br=-.2,ba=.9,es=1.))[m]) # 脸
def jing(t): return K(t,hy=16.,sq=.90,es=1.34,mo=.25,sm=-.6,mw=.6,br=.9,aR=.35,aL=.35)+K(t+.16,hy=-3.,sq=1.11,aR=-2.5,aL=2.3,eR=-.2,eL=.3,mo=.85,mw=.85)+K(t+.62,hy=13.,sq=.93,aR=-.6,aL=1.2)+K(t+.82,hy=0.,sq=1.,mo=.3) # 吓一跳，离地自己给 up
def sha(t): return K(t,lean=-.34,hy=9.,hx=-13.,aR=-.9,aL=.9,eR=-.5,eL=-.4,sq=.90,bend=-16.)+K(t+.40,lean=.05,hy=0.,hx=0.,sq=1.,bend=0.,aR=.1,aL=-.05) # 刹车
def zhuang(t): return K(t,sq=.80,hx=10.,lean=-.25,bend=-14.,aR=-1.6,aL=1.6,eo=0.,mo=.6,sm=-.5)+K(t+.13,sq=1.10,lean=-.45,bend=-16.,aR=-2.2,aL=2.2,es=1.3,eo=1.) # 撞上，往后弹
def zuo(t): return K(t,hy=30.,sq=.88,lean=-.30,bend=-6.,aR=.9,aL=.9,eR=-.1,eL=-.1)+K(t+.2,sq=1.,hy=26.)               # 一屁股坐地上，手撑后面
def tai(t): return K(t,pitch=.8,ly=-3.,psi=10.)                                                                    # 抬头看
def pu(t): return K(t,hy=12.,lean=-.22,aR=.6,aL=.9,sq=.92)+K(t+.22,hy=2.,lean=.42,aR=-1.7,aL=-1.5,eR=-.05,eL=-.05,sq=1.08) # 往前扑、抓
def shen(t): return K(t,lean=-.12,aR=.5,eR=-1.)+K(t+.18,lean=.30,aR=-1.62,eR=-.02,bend=6.)                           # 猛地伸手过去
def han(t,n=3,d=.36,h=20.): return sum([K(t+i*d,bend=15.,lean=.42,hy=h,mo=.6,eo=0.,sq=.94)+K(t+i*d+.16,bend=6.,lean=.26,hy=h-3,mo=.15,sq=1.02) for i in range(n)],[]) # 弯腰咳
def kou(t): return K(t,aR=-2.05,eR=-1.55,aL=-1.95,eL=-1.6,pitch=.3)                                                   # 两手抠脖子
def daxiao(t,n=5,d=.24): return K(t,lean=-.20,pitch=.6,aR=.7,aL=.8,eR=-1.6,eL=-1.7,eo=-1.,mo=.9,sm=1.,mw=1.3,br=.2,ba=.5)+sum([K(t+i*d,sq=.94,hy=5.)+K(t+i*d+.12,sq=1.05,hy=-1.) for i in range(n)],[]) # 仰头大笑，肩膀一颠一颠
def yaotou(t,n=3,d=.22): return sum([K(t+i*d,psi=-14.,tilt=-.12)+K(t+i*d+d/2,psi=22.,tilt=.12) for i in range(n)],[]) # 拼命摇头
# ================= 动作表：python3 dong.py 图.jpg 人物 =================
def biao(out,who='hlz'):
    import cv2
    W=[('jing',jing(.3)),('sha',sha(.3)),('zhuang',zhuang(.3)+zhan(.8)),('zuo',zuo(.3)+tai(.6)),('pu',pu(.3)),('shen',shen(.3)),('han',lian(0,'ku')+han(.3)),('kou',lian(0,'pa')+kou(.3)),('daxiao',daxiao(.3)),('yaotou',lian(0,'yao')+yaotou(.3,4))]
    R=[]
    for n,k in W:
        A=pup.Actor(who,k,2.,lambda t:(0.,.3*max(0,4*((t-.46)/.42)*(1-(t-.46)/.42)) if n=='jing' and .46<t<.88 else 0.)); row=[]
        for t in (.2,.36,.46,.56,.72,.95,1.2):
            s=A.at(t); q=_u8(pup.draw(s,who,sc=.6)); b=np.full((q.shape[0]+40,200,3),(214,226,232),np.uint8); y=30-round(s['up']/pup.MPU*300/185*.6); x=q.shape[1]//2-100; q=q[:,x:x+200]; q=q[max(0,-y):]; y=max(0,y); r=b[y:y+len(q)]; q=q[:len(r)]; r[:]=np.clip(r*(1-q[...,3:]/255.)+q[...,:3],0,255); row.append(b)
        h=np.hstack(row); cv2.putText(h,n,(10,30),0,.9,(60,60,60),2); R.append(h)
    m=len(R)//2; cv2.imwrite(out,np.hstack([np.vstack(R[:m]),np.vstack(R[m:])]))
if __name__=='__main__': import sys,qixuan; biao(sys.argv[1],*sys.argv[2:3])
