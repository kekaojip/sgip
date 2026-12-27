# -*- coding: utf-8 -*-
"""骨架小人：胯、胸、头各转各的，正面侧面背面都能看；踩地的脚钉在地上，腿不拉长；手能按住世界里的一个点，身子跟过去。
脸型、五官、衣服配色跟 people.py、soft.py 一样，不描边。动作库在 dongzuo.py。
骨架的算法（弹簧带预备、胯胸反着转、肘弯方向先算后揉、手够不着时身子跟过去、手不穿身子）参考改写自
「Histórias em código」的 ator.hpp，Copyright (c) 2026 LABS (github.com/paullabs)，许可见同目录 LICENSE-paullabs.txt：
可免费使用、修改，出片可商用；不能把这套材料拿去卖；转发要留这段话。落脚、画法是我们自己写的。
单位：身高 185 格。方向 r：0 朝镜头，90 朝右，180 背对，-90 朝左。坐标 (右, 里, 上)。lado +1 是画面上朝镜头站时右边那只手脚（R），-1 是左边（L）"""
import math,cv2,subprocess,numpy as np
import people,figs,pup,rig,soft,world,real,kit3
from ink import Ink,mix
from rig import pd,bez
F=np.float32;INK=people.INK;WH=people.WHITE;wk=people.wk
FPS=50;DT=1/FPS;MU=1.75/185
CW,CH,FX,FY=640,560,320,452;K=300/185
A1,A2=27.,25.;L1,L2=29.,29.;HIP,NECK,SHO,HEAD=59.,40.,8.,38.;WA,WP=17.,9.;ANK=5.
V=lambda *a:np.array(a,float);UP=V(0,0,1)
rad=math.radians;tam=np.linalg.norm
def uni(v):return v/(tam(v)+1e-9)
def suav(t):t=np.clip(t,0,1);return t*t*(3-2*t)
def mola(X,f=2.8,z=.52,r=-.6): # 跟着目标走，有惯性；r<0 先往回收一点再去
    X=np.asarray(X,float);w=2*math.pi*f;k1=z/(math.pi*f);k2=1/(w*w);k3=r*z/w;n=4;T=DT/n;y=X[0].copy() if X.ndim>1 else X[0];v=y*0.;Y=np.empty_like(X);Y[0]=y
    for i in range(1,len(X)):
        a,b=X[i-1],X[i];d=(b-a)/DT
        for s in range(n):x=a+(b-a)*(s+1)/n;y=y+T*v;v=v+T*(x+k3*d-y-k1*v)/k2
        Y[i]=y
    return Y
def sino(X,s): # 时间上揉一揉。s 秒
    X=np.asarray(X,float);s=s*FPS;n=int(3*s)+1;g=np.exp(-.5*(np.arange(-n,n+1)/s)**2);g/=g.sum()
    if X.ndim==1:return np.convolve(np.pad(X,n,mode='edge'),g,'valid')
    return np.stack([sino(X[:,j],s/FPS) for j in range(X.shape[1])],1)
grad=lambda X:np.gradient(X,axis=0)/DT if len(X)>1 else X*0
def base(psi):c,s=math.cos(psi),math.sin(psi);return V(c,s,0),V(s,-c,0) # 横（往右手边）、前
def eixo(k,a,v):c,s=math.cos(a),math.sin(a);return v*c+np.cross(k,v)*s+k*(k@v)*(1-c)
def ik3(A,B,l1,l2,pl): # 中间那节，弯向 pl；够不着就把末端拉回来，绝不拉长
    d=B-A;L=tam(d);m=(l1+l2)*.995
    if L>m:B=A+d*(m/L);d=B-A;L=m
    L=max(L,8.);u=uni(d);c=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(l1*l1-c*c,0));return A+u*c+uni(pl-u*(pl@u))*h,B
REST=dict(R=(23.,5.,-51.),L=(-23.,5.,-51.),fr=0.,inc=0.,to=0.,cab=0.,nod=0.,hv=0.,ag=0.,alt=0.,sit=0.,kn=0.,wR=0.,wL=0.,wide=0.,sway=0.,lead=0.)
SPR=dict(R=(2.9,.50,-.8),L=(2.7,.50,-.8),fr=(2.3,.52,-.8),inc=(2.3,.52,-.9),to=(2.2,.55,-.8),cab=(2.6,.45,-.5),nod=(2.8,.62,-.3),hv=(2.8,.62,-.3),ag=(2.6,.50,-.6),sit=(2.8,.55,-.2),kn=(2.2,.62,-.2),sway=(1.8,.6,-.3))
ALL=[] # 这条片子里所有新骨架人物，查动作用
class Ren:
    def __init__(s,who,x,z,r,t0,t1,size=None,y=0.,lp=None,seed=0,**o):
        """who 人物；x,z 站哪；r 朝哪；t0~t1 片子里的秒。o 里放 fR/fL 手形、handR 手里拿的，跟 c.M 一样"""
        ALL.append(s);s.who=who;s.x,s.z,s.y=x,z,y;s.t0,s.t1=t0-.4,t1+.3;s.n=int((s.t1-s.t0)*FPS)+2;s.o=dict(people.LOOK.get(who,{}),**o);s.size=size or s.o.pop('size',1.);s.o.pop('size',0);s.m=MU*s.size
        s.K={};s.mv=[];s.face0=[(s.t0,dict(eyes='open',mouth='flat',brow=0.))];s.gz=[];s.turn=[(s.t0,r,.3)];s.lock=dict(R=[],L=[]);s.hand=dict(R=[(s.t0,o.get('fR','open'))],L=[(s.t0,o.get('fL','open'))]);s.item=[];s.tk=[];s.seed=seed+sum(map(ord,who));s.pin=[];s.trem=[];s.B=None
    # ---- 写动作用的底层 ----
    def k(s,t,ramp=.16,**v): # 从 t 开始，用 ramp 秒去到新的值
        for a,b in v.items():s.K.setdefault(a,[]).append((t,np.array(b,float),ramp))
        return s
    def rest(s,t,ramp=.25,*names):
        for a in names or ('R','L','fr','inc','to','cab','nod','hv','ag','wR','wL','sit','kn','wide','sway','lead'):s.K.setdefault(a,[]).append((t,np.array(REST[a],float),ramp))
        return s
    def move(s,t,d,dx,dz=0.,a=.3,b=.3,back=False,side=False):s.mv.append((t,d,dx,dz,a,b,back or side));return t+d
    def rumo(s,t,r,d=.22):s.turn.append((t,r,d));return s
    def biao(s,t,**f):s.face0.append((t,f));return s
    def kan(s,t,p):s.gz.append((t,p));return s # 看哪：世界里的点、函数、或 None 放开
    def shou(s,t,k,shape):s.hand[k].append((t,shape));return s
    def an(s,t,k,p,w=1.,ramp=.16):s.lock[k].append((t,p));s.k(t,ramp,**{'w'+k:w});return s # 手按住一个点（世界坐标或函数）
    def dou(s,a,b,q=1.):s.trem.append((a,b,q));return s
    # ---- 算 ----
    def ch(s,name,rp=None):
        d=np.array(REST[name],float);X=np.repeat(d[None],s.n,0) if d.ndim else np.full(s.n,float(d));T=s.t0+np.arange(s.n)*DT
        for t,v,r in sorted(s.K.get(name,()),key=lambda q:q[0]):
            u=suav((T-t)/max(r,.02))[(...,)+(None,)*d.ndim];X=X*(1-u)+v*u
        return X
    def build(s):
        n=s.n;T=s.T=s.t0+np.arange(n)*DT;m=s.m
        W=np.zeros((n,3));W[:,0]=s.x;W[:,1]=s.z;VV=np.zeros((n,2));mf=np.zeros(n)
        for t,d,dx,dz,a,b,keep in s.mv: # 起步慢慢加速，停下慢慢收
            u=np.clip((T-t)/d,0,1);v=1/(1-(a+b)/2);S=np.where(u<a,v*u*u/(2*max(a,1e-3)),np.where(u<1-b,v*(u-a/2),1-v*(1-u)**2/(2*max(b,1e-3))));W[:,0]+=dx*S;W[:,1]+=dz*S
            if not keep:mf=np.maximum(mf,((T>t)&(T<t+d))*1.)
        W=sino(W,.035);VV=grad(W)[:,:2];sp=np.hypot(*VV.T)
        r=np.zeros(n);cur=rad(s.turn[0][1]);r[:]=cur
        for t,g,d in s.turn[1:]:r=r+(rad(g)-cur)*suav((T-t)/d);cur=rad(g)
        go=sino(np.clip((sp-.18)/.35,0,1)*mf,.05) # 往哪走就朝哪
        a=np.arctan2(VV[:,0],-VV[:,1]);dl=(a-r+math.pi)%(2*math.pi)-math.pi;dl[go<.02]=0;r=r+sino(dl*go,.05)
        s.psi=mola(r,2.3,.74,-.10);hd=np.roll(r,-int(.13*FPS));hd[-int(.13*FPS):]=r[-1];s.hpsi=mola(hd,2.9,.70,-.25);s.ppsi=np.concatenate([np.repeat(s.psi[:1],2),s.psi[:-2]]) # 头先、胸跟、胯最后
        C={k:s.ch(k) for k in REST};run=s.run=np.clip((sino(sp,.08)-1.5)/1.,0,1)
        for k,q in SPR.items():C[k]=mola(C[k],*q)
        W=W/m;s.W=W;alt=C['alt']/1.;s.alt=alt
        s.feet(W,C,sp)
        ac=mola(np.clip(grad(sino(np.column_stack([VV,VV[:,:1]*0]),.05)),-14,14),2.2,.42,0)*1.9 # 起步后仰、急停前冲（度）
        az=grad(grad(sino(alt-C['ag']*27,.03)));az=mola(np.clip(az,-4500,4500),3.,.35,0)
        # 看哪
        G=np.zeros((n,3))
        for i,t in enumerate(T):
            p=None
            for a,q in sorted(s.gz,key=lambda q:q[0]):
                if a<=t:p=q
            if p is None:continue
            p=p(t) if callable(p) else p;d=V(p[0]/m,p[2]/m,(p[1]-s.y)/m)-(W[i]+UP*(135+alt[i]-C['ag'][i]*27-C['sit'][i]*47));y=(math.atan2(d[0],-d[1])-s.hpsi[i]+math.pi)%(2*math.pi)-math.pi;G[i]=(np.clip(y,-1.25,1.25),np.clip(math.atan2(d[2],math.hypot(d[0],d[1])),-.7,.7),1)
        Ge=G;G=mola(G,2.6,.64,-.2);s.eye=np.stack([np.clip((Ge[:,0]-G[:,0])*9,-6,6),np.clip(-(Ge[:,1]-G[:,1])*7-Ge[:,1]*3,-5,5)],1)
        s.J=[];bx=np.zeros(n);L=s.lock;s.C=C
        def one(i,low,po):
            t=T[i];ps,pp=s.psi[i],s.ppsi[i];Sx,Fx=base(ps);ph=s.seed*1.7;tr=sum(q for a,b,q in s.trem if a<=t<b);tr*=math.sin(t*78+ph)*.6+math.sin(t*121)*.4;res=math.sin(t*2.4+ph);am=s.am[i];ru=run[i];c=lambda k:C[k][i]
            ag,sit,kn=np.clip(c('ag'),-.15,1.1),np.clip(c('sit'),0,1.1),np.clip(c('kn'),0,1.1);ff=s.ff[i];sup=s.sup[i];d_=(ff[1]-ff[0])/50
            hz=HIP-max(ag,-.05)*27-kn*25-sit*48+.5*res*(1-am);H=W[i]+UP*(hz+alt[i])+Sx*(3.2*sup*(1-.6*ru)+.7*math.sin(t*1.3+ph)*(1-am)+c('sway'))-Fx*(max(ag,0)*11+sit*13)-UP*low
            fr=rad(c('fr')+am*3+ru*13+23*max(ag,0)-sit*10+1.1*math.sin(t*1.7+ph)*(1-am)+tr*2)-rad(float(ac[i]@Fx));inc=rad(c('inc')+2.4*sup*am)-rad(float(ac[i]@Sx)*.8)
            pel=pp-rad(11)*np.clip(d_,-1,1)*am;ca=ps+rad(9)*np.clip(d_,-1,1)*am+rad(c('to'))+.22*np.clip(G[i,0],-1,1)
            Ph,_=base(pel);axis=lambda q:uni(UP*math.cos(fr*q)*math.cos(inc*q)+Fx*math.sin(fr*q)+Sx*math.sin(inc*q));c1,c2=axis(.5),axis(1.);est=(1+.012*res+np.clip(az[i]*.000022,-.08,.10))*(1-.06*max(ag,0));M=H+c1*(18*est);N=M+c2*(22*est)
            Sc,Fc=base(ca);Sc=uni(Sc-c2*(Sc@c2));Fc=uni(np.cross(c2,Sc));Fc=Fc if Fc@base(ca)[1]>0 else -Fc
            Lk={}
            for k_ in 'RL':
                w=np.clip(c('w'+k_),0,1)
                if w>.004:
                    p=[q for a,q in L[k_] if a<=t+1e-6] or [L[k_][0][1]];p=p[-1];p=p(t) if callable(p) else p;Lk[k_]=(w,V(p[0]/m,p[2]/m,(p[1]-s.y)/m))
            dv=V(0,0,0);nd=0
            for k_,(w,g) in Lk.items():q=g-(N+Sc*((1 if k_=='R' else -1)*WA)-c2*SHO);l=tam(q);dv+=q/(l+1e-6)*max(l-(A1+A2)*.93,0)*w;nd+=w
            if nd>0:dv/=max(nd,1);dv*=min(1,34/(tam(dv)+1e-6));H=H+dv*V(.45,.45,.25);M=M+dv*.7;N=N+dv
            hy=s.hpsi[i]+rad(c('hv'))+G[i,0]*.92;pit=G[i,1]*.8+rad(c('nod'))-fr*.12;hup=uni(UP*.8+c2*.45+Sx*math.sin(rad(c('cab')+tr*3+1.*math.sin(t*1.9+ph))*.9)*1.1);Hc=N+uni(c2*.5+hup)*HEAD*(1+.0*res)
            legs=[];feet=s.fp[i]
            for j,k_ in enumerate((-1,1)):
                A=H+Ph*(k_*WP);an,yw,pr,con=feet[j];an=an.copy()
                if alt[i]>1.5 and not s.free:q=suav(alt[i]/9);an=an*(1-q)+(A-UP*(50+4*math.sin(t*5+k_))+Fx*(6*k_*math.sin(t*4+1)))*q if an[2]<A[2]-60 else an
                fd=V(math.sin(yw),-math.cos(yw),0);pl=uni(fd*.8+Fx*.5+Sx*(k_*(.12+.5*max(ag,0)*.5))+UP*(.9*sit));kn_,an2=ik3(A,an,L1,L2,pl);legs.append((k_,A,kn_,an2,yw,pr,con))
            arms=[];w3=[];SB=eixo(Sx,-0.,Sc)
            for j,k_ in enumerate((-1,1)):
                nm='L' if k_<0 else 'R';X=C[nm][i].copy();w,g=Lk.get(nm,(0,None));solto=1-min(1.,abs(X[2]+51)/26.);sw=-ff[j]*(.62+.35*ru)*am*solto*np.clip(1.15-.0*ru,0,1.2)
                y=X+V(.8*math.sin(t*2.3+k_+ph),sw+ru*am*solto*7,.7*math.sin(t*2.7+k_*2)+abs(sw)*.22+22*ru*am*solto)
                if -58<y[2]<-3: # 手不穿身子
                    ra=14+11*np.clip(-y[2]/50,0,1);kk=math.hypot(y[0]/ra,y[1]/(ra*.80))
                    if kk<1 and y[1]>-4:y[0]/=max(kk,.25);y[1]/=max(kk,.25)
                elif y[2]>=-3: # 手不进脑袋
                    e=y-V(0,1,HEAD);kk=tam(e)
                    if kk<47:y=V(0,1,HEAD)+e*(47/max(kk,4))
                S0=N+Sc*(k_*(WA-1.5*suav((y[2]+12)/60)))-c2*(SHO-3*suav((y[2]+12)/60));cc=uni(UP*.45+c2*.55);b=N+Sc*y[0]+Fc*y[1]+cc*y[2]
                if w>0:b=b*(1-w)+g*w
                b=b+V(tr*2.2,0,tr*1.4);b[2]=max(b[2],4.);al=suav(((b-S0)[2]+10)/36);per=np.clip(1-((b-S0)@Sc)*k_/36,0,1);pl=-UP*(.95-.45*al)-Fc*(.62-.25*al)+Sc*(k_*(.30+.75*al+.35*per)) if po is None else po[j][i]
                e,b2=ik3(S0,b,A1,A2,pl);u=uni(b2-S0);q=e-S0;w3.append(uni(q-u*(q@u)));arms.append((k_,S0,e,b2))
            return dict(H=H,M=M,N=N,Hc=Hc,c1=c1,c2=c2,Ph=Ph,pel=pel,ca=ca,Sc=Sc,Fc=Fc,hy=hy,pit=pit,hup=hup,legs=legs,arms=arms),w3
        P=[one(i,0.,None) for i in range(n)]
        for i,(p,_) in enumerate(P): # 踩着地的那条腿够不着，胯就往下坐，不拉长腿
            for k_,A,kn_,an2,yw,pr,con in p['legs']:
                if con and alt[i]<1.5:an=s.fp[i][0 if k_<0 else 1][0];d=A-an;h=math.hypot(d[0],d[1]);bx[i]=max(bx[i],d[2]-math.sqrt(max((L1+L2)**2*.985-h*h,60.)))
        q=bx.copy()
        for j in range(-4,5):q=np.maximum(q,np.roll(bx,j) if j else bx)
        low=np.maximum(sino(q,.045),bx);po=[sino(np.array([w[j] for _,w in P]),.06) for j in (0,1)]
        s.J=[one(i,low[i],po)[0] for i in range(n)]
        # 腰带、衣摆、头发按惯性甩
        hx=np.array([j['H'] for j in s.J]);v=grad(sino(hx,.02))*m;s.vel=v;yr=grad(s.psi);s.sway2=mola(np.column_stack([v[:,0],v[:,1],np.clip(yr*.14,-1.2,1.2),v[:,2]]),1.9,.32,0);s.hair=mola(np.column_stack([grad(np.array([j['Hc'] for j in s.J]))[:,0]*m,grad(s.hpsi)*.14]),2.1,.30,0)
        # 脸：换表情夹眨眼，头一缩一弹
        FK=sorted(s.face0,key=lambda q:q[0]);cur=dict(eyes='open',mouth='flat',brow=0.,look=(0,0));s.fx=[];pul=np.zeros(n);bl=[];last=-9;br=np.zeros(n);lk=np.zeros((n,2));j=0
        for i,t in enumerate(T):
            while j<len(FK) and FK[j][0]<=t+1e-9:
                b=dict(cur,**FK[j][1])
                if (b['eyes'],b['mouth'])!=(cur['eyes'],cur['mouth']) and j and t-last>.2:
                    big=b['eyes'] in('wide','strain') or b['mouth'] in('teeth','o');u=T-t;amp=.10 if big else .035;pul+=np.where((u>-.12)&(u<0),-.75*amp*np.sin(np.pi*np.clip((u+.12)/.12,0,1)),0)+np.where(u>=0,amp*np.exp(-8*np.maximum(u,0))*np.cos(17*u-.5),0);last=t;bl.append(t)
                cur=b;j+=1
            s.fx.append(dict(cur));br[i]=-1 if cur['eyes']=='angry' else cur['brow'];lk[i]=cur['look']
        r_=np.random.RandomState(s.seed);t=s.t0+r_.uniform(.5,2)
        while t<s.t1:
            if all(abs(t-q)>.7 for q in bl):bl.append(t)
            t+=r_.uniform(1.8,4.2)
        s.pul=pul;s.br=mola(br,4.,.5,0);s.lk=mola(lk,6.5,.8,0);s.bl=bl;s.B=True;return s
    free=False
    def feet(s,W,C,sp): # 落脚：一只脚踩着，另一只才能抬；踩下去就钉死，直到下次抬
        n=s.n;T=s.T;m=s.m;wid=C['wide'];kn,sit,lead=C['kn'],C['sit'],C['lead'];alt=s.alt;psi=s.ppsi
        def want(i,j,f=0.):
            i=min(n-1,max(0,int(i)));S,Fw=base(psi[i]);k=-1 if j==0 else 1;return W[i]*V(1,1,1)+S*(k*(11.5+wid[i])*(1+.35*max(C['ag'][i],0)))+Fw*((-22 if j==0 else 20)*np.clip(kn[i],0,1)+(34+5*k)*np.clip(sit[i],0,1)+k*2.+lead[i]),psi[i]+k*.20
        spu=sp/m;P=[want(0,0),want(0,1)];st=[None,None];last=[-9.,-9.];fp=[];con=np.zeros((n,2));lastj=0
        for i in range(n):
            v=spu[min(n-1,i+int(.12*FPS))];vm=v*m;Ts=float(np.interp(vm,[0,.5,1.2,2.4],[.26,.27,.29,.20]));ds=float(np.interp(vm,[0,.6,1.2,2.4],[.03,.09,.06,.0]));air=alt[i]>1.5
            if air:st=[None,None];P=[(W[i]*1.+(want(i,j)[0]-W[i]),want(i,j)[1]) for j in (0,1)]
            elif not(st[0] and st[1]) and (not(st[0] or st[1]) or (T[i]-(st[0] or st[1])[0])/(st[0] or st[1])[1]>.25 and tam((W[i]-P[0 if st[1] else 1][0])[:2])>27):
                E=[]
                for j in (0,1):
                    if st[j]:continue
                    il=i+Ts*FPS;g,yw=want(il+(Ts/2+ds)*FPS*(vm>.25),j);e=tam((g-P[j][0])[:2])+16*abs((yw-P[j][1]+math.pi)%(2*math.pi)-math.pi);E.append((e,j,g,yw))
                E.sort(key=lambda q:-q[0]-(6 if q[1]!=lastj else 0));e,j,g,yw=E[0];th=9. if vm>.25 else 5.
                if e>th and (T[i]-last[1-j]>=ds or st[1-j]):st[j]=(T[i],Ts,P[j][0].copy(),P[j][1],g,yw);lastj=j
            row=[]
            for j in (0,1):
                if st[j]:
                    a,Td,p0,y0,g,yw=st[j];u=(T[i]-a)/Td
                    if u>=1:P[j]=(g,yw);st[j]=None;last[j]=T[i]
                    else:
                        L=tam((g-p0)[:2]);e=suav(u);h=(5+min(13,L*.20)+9*s.run[i])*math.sin(math.pi*u**.86);dy=(yw-y0+math.pi)%(2*math.pi)-math.pi;k=min(1,L/30);back=1 if (g-p0)@base(psi[i])[1]>=0 else -.3;pr=k*back*((38+14*math.sin(math.pi*min(1,u*1.6)))*(1-suav((u-.25)/.5))-17*suav((u-.45)/.4));row.append((p0*(1-e)+g*e+UP*h,y0+dy*e,pr,False));continue
                p,yw=P[j];Fw=base(psi[i])[1];bh=float((W[i]-p)@Fw);pr=34*suav((bh-13)/22)*(1-np.clip(sit[i],0,1)) if vm>.15 or kn[i]>.2 else 0.;since=T[i]-last[j];pr=pr-17*max(0,1-since/.07)*(vm>.4) if pr<1 else pr
                if j==0 and kn[i]>.05:pr=max(pr,60*np.clip(kn[i],0,1))
                row.append((p,yw,pr,True));con[i,j]=1
            q=[]
            for p,yw,pr,co in row: # 脚跟抬起来绕着脚尖转，脚跟先着地绕着脚跟转
                f=V(math.sin(yw),-math.cos(yw),0);a=rad(pr);an=p+UP*ANK+(f*(13*(1-math.cos(a)))+UP*(13*math.sin(a)) if pr>=0 else UP*(5*math.sin(-a)));q.append((an,yw,pr,co))
            fp.append(q)
        s.fp=fp;s.con=con;f=np.array([[((q[j][0]-W[i])@base(psi[i])[1]) for j in (0,1)] for i,q in enumerate(fp)]);off=np.stack([-22*np.clip(kn,0,1)+29*np.clip(sit,0,1),20*np.clip(kn,0,1)+39*np.clip(sit,0,1)],1);s.ff=sino(f-off,.03);s.am=sino(np.clip((sp-.10)/.35,0,1),.07);s.sup=sino(con[:,1]-con[:,0],.07)
    def ix(s,t):return min(s.n-1,max(0,int(round((t-s.t0)*FPS))))
    def dian(s,p):return (p[0]*s.m,p[2]*s.m+s.y,p[1]*s.m) # 骨架点 → 世界 (x,y,z)
    def mano(s,t,k='R'): # 手心在世界哪儿，给道具挂上去用
        s.B or s.build();q=s.J[s.ix(t)]['arms'][1 if k=='R' else 0];return s.dian(q[3]+uni(q[3]-q[2])*7)
def cara_yaw(y): # 侧身时脸往镜头这边偏一点，不然只剩半只眼
    y=(math.degrees(y)+180)%360-180;a=abs(y);return math.copysign(float(np.interp(a,[0,40,112,150,180],[0,37,60,146,180])),y)
# ================= 画 =================
def lado2(P,O,a,b,fw,pr,w=8.4): # 一条腿一只鞋。a 胯 b 膝 e 脚踝都在外面算好
    pass
def hua(g,who,o,D):
    c=people.CAST[who];out=[];ink=INK;deg=math.degrees
    def P(d,f=None,b=None,w=1,op=1):out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b==ink else 1):.2f}" opacity="{op:.3f}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1):out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{max(.1,a):.2f}" ry="{max(.1,b_):.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b else 1):.2f}" opacity="{op:.3f}"/>')
    G=lambda q:out.append(f'<g transform="{q}">');E=lambda:out.append('</g>')
    def cl(a,b,x0,y0,x1,y1):i=g.id();g.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>');return f'url(#{i})'
    pt=(P,O,ink,G,E);Q=D['Q'];z=D['z'];J=D['J'];H,M,N=Q(J['H']),Q(J['M']),Q(J['N'])
    # 腿：远的先画
    for k_,A,kn,an,yw,pr,con in sorted(J['legs'],key=lambda q:-z(q[2])):
        a,b,e=Q(A),Q(kn),Q(an);C=np.vstack([[a],bez(a+(b-a)*.55,b,b+(e-b)*.45,8),[e]]);P(pd(C),None,ink,8.4/wk);fd=V(math.sin(yw),-math.cos(yw),0);q=rad(pr);f3=fd*math.cos(q)-UP*math.sin(q);t2=Q(an+f3*9-UP*(2*math.cos(q)))-Q(an-UP*0);l=t2/(tam(t2)+1e-6);wd=max(6.4,min(11,3.2+tam(t2)));cen=e+t2*.45+V(0,1.) if 0 else e+t2*.45;n=np.array([-l[1],l[0]]);n=n if n[1]>0 else -n
        if abs(l[1])>.8 and tam(t2)>1e-3:l=np.array([1.,0]);n=np.array([0,1.]);cen=e+np.array([t2[0]*.45,1.5+max(0,t2[1])*.35]);wd=7.6
        th=4.9;E_=[cen+l*wd*math.cos(v)+n*th*math.sin(v) for v in np.linspace(0,6.28,22)];P(pd(E_,True),ink,ink,1);P(pd([cen-l*wd*.8+n*3.2,cen+l*wd*.85+n*3.2]),None,'#e4d9c0',1.4)
    # 身子：一根会弯的脊梁，外面一圈袍子。surf(经度,高低) 给出袍子上的点和看不看得见
    ya,yp=D['ya'],D['yp'];dn=uni(H-M);dn=dn if tam(H-M)>3 else np.array([0,1.]);sw=D['hem'];Hm=H+dn*17+np.array([sw,0.]);SP=[(0.,N-uni(M-N)*0,18.5,12.5,ya),(.36,M+(N-M)*.35,18.,13.,ya),(.56,M+(H-M)*.55,20.5,15.,(ya+yp)/2),(.70,H-dn*2,22.5,17.5,yp),(1.,Hm,29.,24.5,yp)]
    vs=[q[0] for q in SP]
    def at(v):
        cx=np.array([np.interp(v,vs,[q[1][i] for q in SP]) for i in (0,1)]);a=np.interp(v,vs,[q[2] for q in SP]);b=np.interp(v,vs,[q[3] for q in SP]);y=np.interp(v,vs,[q[4] for q in SP]);v2=min(1,v+.12);v1=max(0,v-.12);d=np.array([np.interp(v2,vs,[q[1][i] for q in SP])-np.interp(v1,vs,[q[1][i] for q in SP]) for i in (0,1)]);d=d/(tam(d)+1e-6);n=np.array([d[1],-d[0]]);n=n if n[0]>0 else -n;return cx,a,b,y,n,d
    def surf(lo,v):
        cx,a,b,y,n,d=at(v);l=rad(lo);x=a*math.sin(l)*math.cos(y)+b*math.cos(l)*math.sin(y);zz=b*math.cos(l)*math.cos(y)-a*math.sin(l)*math.sin(y);return cx+n*x+d*(zz*.10*D['dwn']),zz/b
    hw=lambda a,b,y:math.hypot(a*math.cos(y),b*math.sin(y))
    LO,RO=[],[]
    for v in np.linspace(0,1,13):cx,a,b,y,n,d=at(v);w=hw(a,b,y)*(1 if v>.04 else .92);LO.append(cx-n*w);RO.append(cx+n*w)
    TL=D['tail']
    def tails(front):
        for j,T_ in enumerate(TL):
            p,vv=surf(-118+9*j if not D.get('fl') else 118,.66)
            if (vv>-.1)!=front:continue
            C=p+np.array(T_);d=np.gradient(C,axis=0);d/=tam(d,axis=1)[:,None]+1e-6;n=np.stack([-d[:,1],d[:,0]],1)*np.linspace(2.2,4.2,len(C))[:,None];P(pd(np.vstack([C+n,(C-n)[::-1]]),True),mix(c['belt'],'#fff0c8',.10*j),ink,1.3)
    bodyT=lambda:f'translate({N[0]:.2f} {N[1]:.2f}) rotate({deg(math.atan2(-(N-H)[0],-(N-H)[1])*-1):.2f}) scale(1 {max(.5,tam(N-H)/40):.3f}) translate(0 97)'
    bk=math.cos(ya)<-.05;sgn=1 if math.sin(ya)>=0 else -1
    def back():
        if not o.get('back'):return
        q=min(1,abs(math.sin(D['yh']))*2.2);G(bodyT()+f' translate({-40*q*sgn+D["hair"]*.0:.2f} 0) scale({sgn*(.72+.28*q):.3f} 1) translate(40 0) rotate({D["hair"]*sgn:.2f} -36 -140)');o['back'](*pt);E()
    tails(False)
    if not bk:back()
    Lg=cl(mix(c['light'],'#fff0c8',.22),mix(c['light'],c['cloth'],.45),N[0]-10,N[1]-10,H[0]+14,H[1]+17);cuff=mix(c['light'],'#fff6dc',.45)
    def arm(k_):
        S0,e,b=[Q(q) for q in J['arms'][0 if k_<0 else 1][1:]];nm='L' if k_<0 else 'R';l=tam(b-e);q=(b-e)/(l+1e-6) if l>3 else uni(b-S0);C=np.vstack([bez(S0,S0+(e-S0)*.5,S0+(e-S0)*.55,5)[:-1],bez(S0+(e-S0)*.55,e,e+(b-e)*.45,9),[b]]);d=np.gradient(C,axis=0);d/=tam(d,axis=1)[:,None]+1e-6;n=np.stack([-d[:,1],d[:,0]],1);u=np.linspace(0,1,len(C));W=7.4+1.8*u+3.2*np.clip((u-.6)/.4,0,1)**1.5;A,B=C+n*W[:,None],C-n*W[:,None]
        for (h0,h1),op in D['smear'].get(nm,()):P(pd([h0[0],h0[1],h1[1],h1[0]],True),WH if op>0 else cuff,None,1,abs(op))
        P(pd(np.vstack([A,B[::-1]]),True),Lg,ink,2);O(S0[0],S0[1],7.6,7.6,Lg);k=len(C)-3;P(pd([A[k],A[-1],B[-1],B[k]],True),cuff,ink,1.2);x=(b-e)[0]*(e-S0)[1]-(b-e)[1]*(e-S0)[0]
        if abs(x)>250:m=len(C)//2;I=A if x>0 else B;P(f'M{I[m][0]:.1f} {I[m][1]:.1f}L{C[m][0]:.1f} {C[m][1]:.1f}',None,mix(c['light'],'#20161a',.5),1.1,.6)
        Hd=b+q*6.5;n=np.array([-q[1],q[0]])*(-1 if k_*math.cos(ya)<0 else 1);fs=D['fist'][nm];hx,hy=Hd
        fg=lambda a,b_,w=4.4:(P(pd([a,b_]),None,WH,w+1.6))
        if fs in('jue','point'):
            for o_,ll in ((-2.6,17),(2.4,18)) if fs=='jue' else ((1.4,18),):fg(Hd+n*o_,Hd+n*o_+q*ll,4.6 if fs=='jue' else 4.2)
            O(hx,hy,7.4,7.6,WH);[P(pd([Hd-n*a+q*3,Hd-n*(a+3.2)+q*5]),None,mix(WH,INK,.45),1.1,.8) for a in (0,3)]
        elif fs in('fist','grab'):
            R_=[];q6=[Hd+q*a+n*b_ for a,b_ in ((-6,-7),(5,-8.4),(9,-5),(9.6,3),(6,8),(-6,7))]
            for i in range(6):p,r=q6[i],q6[(i+1)%6];R_+=[p*.75+r*.25,p*.25+r*.75]
            P(pd(R_,True),WH);[P(pd([Hd+q*8.6+n*b_,Hd+q*3.5+n*b_]),None,mix(WH,INK,.55),1.1,.8) for b_ in (-3.8,0,3.8)]
        elif fs=='palm':fg(Hd-q*4,Hd+q*10,11);fg(Hd+n*5-q*1,Hd+n*9.6+q*4.6,3);[P(pd([Hd+n*b_+q*6,Hd+n*b_+q*13]),None,mix(WH,INK,.45),1,.7) for b_ in (-2.4,2)]
        elif fs=='zhang': # 五指张开：抓、扑、吓着
            O(hx,hy,7.4,7.6,WH);[fg(Hd+q*2,Hd+q*(12.5*math.cos(a))+n*(12.5*math.sin(a)),2.6) for a in (-.75,-.25,.25,.75,1.5)]
        else:O(hx,hy,7.6,8,WH);P(pd([Hd-n*4+q*2,Hd+q*4]),None,mix(WH,INK,.5),1,.6)
        it=D['item'].get(nm)
        if it:G(f'translate({hx:.1f} {hy:.1f}) rotate({deg(math.atan2(-q[0],q[1]))+it[1]*sgn:.1f}) translate(-1 -43)');it[0](*pt);E()
    zc=z((J['N']+J['H'])*.5);AZ={k_:(z(b)*.6+z(e)*.4) for k_,S0,e,b in J['arms']};far=[k_ for k_ in sorted(AZ,key=lambda k:-AZ[k]) if AZ[k_]>zc+4]
    for k_ in far:arm(k_)
    P(pd(np.vstack([LO,RO[::-1]]),True),c['light'],ink,2.5)
    # 里层深色的襟和裙，边上留一条浅的
    x0=[surf(-100,v) for v in np.linspace(.02,1,11)]
    def band(l0,l1,v0,v1,col,op=1,n=9): # 袍子上的一块：看不见的部分贴到边上
        A,B=[],[]
        for v in np.linspace(v0,v1,n):
            for l,Z in((l0,A),(l1,B)):
                Z.append(edge(l,v))
        if all(tam(a-b)<.6 for a,b in zip(A,B)):return
        P(pd(np.vstack([A,B[::-1]]),True),col,None,1,op)
    def edge(l,v):
        p,zz=surf(l,v)
        if zz>=0:return p
        cx,a,b,y,n,d=at(v);w=hw(a,b,y);return cx+n*(w if (p-cx)@n>0 else -w)
    dk=cl(mix(c['cloth'],'#fff0c8',.14),mix(c['cloth'],'#2a2026',.18),N[0]-10,N[1],H[0]+10,H[1]+16)
    def panel(a,b): # 经度 a→b 的一整片（分两半，免得绕背后折回来）
        m=(a+b)/2;band(a,m,.03,.985,dk);band(m,b,.03,.985,dk)
    panel(-62,60);panel(118,242)
    fold=mix(c['cloth'],'#20161a',.55)
    for l in range(-165,180,30):
        A=[surf(l,v) for v in(.72,.85,.98)]
        if min(q[1] for q in A)>.12:P('M'+'L'.join(f'{q[0][0]:.1f} {q[0][1]:.1f}' for q in A),None,fold,1.3,.65)
    col_=mix(c['light'],'#fff6dc',.5);cz=[[surf(-46+l*70,.0+l*.55) for l in np.linspace(0,1,8)],[surf(46-l*46,.0+l*.33) for l in np.linspace(0,1,6)]]
    for A in cz:
        A=[q[0] for q in A if q[1]>.0];len(A)>1 and P(pd(A),None,col_,2.6)
    if o.get('front') and not bk:G(bodyT());o['front'](*pt);E()
    A,B=[],[];cx,a,b,y,n,d=at(.60);w=hw(a,b,y)+.7;cx2,a2,b2,y2,n2,d2=at(.70);w2=hw(a2,b2,y2)+.7;P(pd([cx-n*w,cx+n*w,cx2+n2*w2,cx2-n2*w2],True),c['belt'],ink,1.8);cx3=(cx+cx2)/2;P(pd([cx3-n*(w-1.5),cx3+n*(w-1.5)]),None,mix(c['belt'],'#fff0c8',.4),.9,.8)
    if o.get('beltItems') and not bk:G(bodyT()+f' translate({14*math.sin(yp):.1f} 0)');o['beltItems'](*pt);E()
    tails(True)
    if bk:back()
    near=[k_ for k_ in sorted(AZ,key=lambda k:-AZ[k]) if k_ not in far];hz=z(J['Hc']);hc=Q(J['Hc']);over=[k_ for k_ in near if AZ[k_]<hz-9 and (tam(Q(J['arms'][0 if k_<0 else 1][3])-hc)<62 or Q(J['arms'][0 if k_<0 else 1][3])[1]<hc[1]+20)]
    for k_ in near:k_ in over or arm(k_)
    # 头
    up=Q(J['Hc']+J['hup']*20)-hc;tl=math.atan2(up[0],-up[1]);G(f'translate({hc[0]:.2f} {hc[1]:.2f}) rotate({deg(tl):.2f}) scale({D["hx_"]:.3f} {D["hy_"]:.3f})');cabeza(g,P,O,G,E,ink,c,o,D);E()
    for k_ in over:arm(k_)
    if o.get('over') and not bk:G(bodyT());o['over'](*pt);E()
    return f'<g transform="translate({FX} {FY}) scale({K})">'+figs.bare(''.join(out))+'</g>'
_HL=(-88,-84,-75,-70,-67,-65.5,-60,-50,-41,-33,-25,-17.5,-10,0,5,12,13.5,16,19,23,32,47,65.5,67,70,75,84,88);_HY=(24,16,6,1,-6,-19.8,-19.7,-19.5,-19.9,-20.7,-22.1,-24,-26.2,-28.8,-30.2,-31.7,-30.3,-26.5,-25.1,-24,-22.6,-22,-22,-8,0,6,16,24)
import re as _re
_TK=_re.compile(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?')
def poly(d): # 路径 → 一段段折线（绝对坐标），好往球面上贴
    T=_TK.findall(d);R=[];cur=np.zeros(2);st=cur;i=0;c='M';pc=None;L_=[];n=dict(M=2,L=2,H=1,V=1,Q=4,T=2,C=6,A=7,Z=0)
    def end(z=False):
        if len(L_)>1:R.append((np.array(L_),z))
    while i<len(T):
        if T[i].isalpha():c=T[i];i+=1
        u=c.upper();rel=c.islower()
        if u=='Z':end(True);L_=[];cur=st;continue
        v=[float(x) for x in T[i:i+n[u]]];i+=n[u];o=cur if rel else np.zeros(2)
        if u=='M':end();cur=o+v;st=cur;L_=[cur];c='l' if rel else 'L';pc=None;continue
        if not L_:L_=[cur]
        if u=='H':q=[np.array([o[0]+v[0],cur[1]])]
        elif u=='V':q=[np.array([cur[0],o[1]+v[0]])]
        elif u=='L':q=[o+v]
        elif u in'QT':
            p1=(o+v[:2]) if u=='Q' else (2*cur-pc if pc is not None else cur);e=o+v[-2:];q=list(bez(cur,p1,e,9)[1:]);pc=p1
        elif u=='C':p1,p2,e=o+v[:2],o+v[2:4],o+v[4:];w=np.linspace(0,1,12)[1:,None];q=list(cur*(1-w)**3+3*p1*w*(1-w)**2+3*p2*w*w*(1-w)+e*w**3)
        else:q=[o+v[-2:]]
        if u not in'QT':pc=None
        if u in'HVL':a,b=cur,q[0];q=[a+(b-a)*w for w in np.linspace(0,1,max(2,int(tam(b-a)/4)+1))[1:]]
        L_+=q;cur=q[-1]
    end();return R
def qiu(P,O,ph): # 贴在脸上的东西（眉、胡子、额饰、鬓发）：原来按 17.5 度画的，换到现在的角度，转过去就藏起来
    p0=math.radians(17.5)
    def go(A):
        r=41*np.sqrt(np.maximum(.10,1-(A[:,1]/44)**2));u=A[:,0]/r;la=np.arcsin(np.clip(u,-1,1));ov=A[:,0]-np.clip(u,-1,1)*r;a=la-p0+ph;f=np.cos(a);x=r*np.sin(a)
        x=np.where(f<0,np.sign(np.sin(a))*r,x)+ov*np.where(np.abs(ov)>0,np.clip(np.sin(a)*np.sign(ov),-.2,1),0);return np.stack([x,A[:,1]],1),f
    def P2(d,f=None,b=None,w=1,op=1):
        for A,z in poly(d):
            B,k=go(A)
            if f:
                if k.max()>.05:P(pd(B,z),f,b,w,op)
            else:
                run=[]
                for q,v in zip(B,k):
                    if v>.04:run.append(q)
                    else:len(run)>1 and P(pd(run),None,b,w,op);run=[]
                len(run)>1 and P(pd(run),None,b,w,op)
    def O2(x,y,a,b_,f=None,b=None,w=1,op=1):
        B,k=go(np.array([[x,y]],float));k[0]>.05 and O(B[0,0],B[0,1],a*(.3+.7*k[0]),b_,f,b,w,op)
    return P2,O2
def cabeza(g,P,O,G,E,ink,c,o,D): # 球形的头，五官和发际线按经度滑，转一圈都成立
    psi=D['face'];ph=math.radians(psi);fy=-D['pit']*15;S_,C_=math.sin(ph),math.cos(ph);hl='#8d938f' if c['hair']<'#8' else '#efeee6';pt=(P,O,ink,G,E)
    bx=-np.interp(abs(S_),[0,.30,1],[0,12,21])*np.sign(S_);by=-43+max(0,-C_)*0+fy*-.25
    def bun():O(bx,by,16,14,c['hair'],ink,2);P(f'M{bx-10:.1f} {by-3:.1f}Q{bx-2:.1f} {by-13:.1f} {bx+8:.1f} {by-7:.1f}M{bx-11:.1f} {by+2:.1f}Q{bx:.1f} {by-7:.1f} {bx+12:.1f} {by-1:.1f}',None,hl,1,.7);P(f'M{bx-15:.1f} {by+5:.1f}h30v7h-30Z',c['tie'],ink,2)
    C_>-.45 and bun();ear=lambda e:(41*math.sin(ph+e*math.radians(92)),math.cos(ph+e*math.radians(92)))
    def ears(front):
        for e in(-1,1):
            x,zz=ear(e)
            if (zz>=-.02)!=front:continue
            if not front and zz<-.55:continue
            x=x*1.0+(e*2 if abs(x)>36 else 0)*np.sign(x*e);O(x,8+fy*.4,6-1.2*max(0,zz),7,WH,ink,1.8);s=1 if x>0 else -1;front and P(f'M{x-s*2.5:.1f} {5+fy*.4:.1f}q{s*4} -3 {s*5} 1t{-s*2} 5',None,mix(WH,INK,.5),.9,.6)
    ears(False);O(0,0,41,40,c['hair'],ink,2.6)
    i=g.id();g.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="46" fx="-14" fy="-14"><stop offset="0" stop-color="#fffdf4"/><stop offset=".7" stop-color="#f5f1e4"/><stop offset="1" stop-color="#e2d3b8"/></radialGradient>')
    def sp(la,y):
        r=41*math.sqrt(max(0.,1-(y/40.6)**2));a=ph+math.radians(la);x=r*math.sin(a);return np.array([x if math.cos(a)>=0 else math.copysign(r,x),y]),math.cos(a)
    hy_=lambda la:float(np.interp(la,_HL,_HY))+fy*.8 # 发际线照原来那条，两鬓落到耳边
    LA=np.linspace(-88,88,89);vis=[la for la in LA if math.cos(ph+math.radians(la))>-.0]
    if len(vis)>1:
        top=[sp(la,max(-40,hy_(la)))[0] for la in vis];y1,y0=top[-1][1],top[0][1];R_=[sp(vis[-1],y)[0] for y in np.linspace(y1,40.2,9)[1:]];L_=[sp(vis[0],y)[0] for y in np.linspace(40.2,y0,9)[:-1]];d=pd(np.vstack([top,R_,L_]),True);P(d,f'url(#{i})')
        if o.get('red'):P(d,'#d8412f',None,1,.5*o['red'])
        if o.get('tan'):P(d,o['tan'][0],None,1,o['tan'][1])
        q=[t*[.97,1]+[0,-5.5] for t,la in zip(top,vis) if abs(la)<70 and math.cos(ph+math.radians(la))>.25];len(q)>3 and P(pd(q),None,hl,1.1,.5)
    if C_<.3: # 后脑勺的发丝
        for y in(-14,2,16):
            q=[sp(la,y+7*math.cos(math.radians(la-180))) for la in np.linspace(125,235,14)];q=[a for a,zz in q if zz>.18];len(q)>3 and P(pd(q),None,hl,1.2,.5)
    ears(True)
    if C_<=-.45:bun()
    if C_<.22:return
    sph=lambda la,y:(41*math.sin(ph+math.radians(la))*math.sqrt(max(.05,1-(y/44)**2)),math.cos(ph+math.radians(la)));Q=2.6/wk
    for la in(-43,41):
        x,q=sph(la,14);q>.2 and O(x,14+fy*.8,6*q,4,'#f2a58f',op=.45)
    lx,ly=D['look'];e=D['eyes'];b=D['brow'];eo=D['eo'];e='closed' if eo<.2 and e not in('none','happy','strain') else e
    for n,la in((-1,-21.8),(1,21.8)):
        x0,q0=sph(la,4)
        if q0<.12:continue
        q=.5+.5*q0;ex,ey=x0+lx*.8*q0,4+ly*.8+fy;ex=max(-37,min(37,ex));h=eo if e not in('closed','happy','strain') else 1.
        if e=='closed':P(f'M{ex-6.2*q:.1f} {ey:.1f}Q{ex:.1f} {ey+2.2:.1f} {ex+6.2*q:.1f} {ey:.1f}',None,ink,Q)
        elif e=='happy':P(f'M{ex-6.2*q:.1f} {ey+2.4:.1f}Q{ex:.1f} {ey-6.6:.1f} {ex+6.2*q:.1f} {ey+2.4:.1f}',None,ink,Q)
        elif e=='half':P(f'M{ex-7*q:.1f} {ey-3:.1f}h{14*q:.1f}',None,ink,Q);O(ex,ey+.8,3.1*q,3.3*h,ink)
        elif e=='wide':O(ex,ey,6.0*q,9.4*h,'#ffffff','#33282c',1.3);O(ex+lx*.3,ey+ly*.3,2.8*q,3.7*min(1,h),ink)
        elif e=='strain':P(f'M{ex+n*5*q:.1f} {ey-5:.1f}L{ex-n*5*q:.1f} {ey:.1f}L{ex+n*5*q:.1f} {ey+5:.1f}',None,ink,Q)
        elif e!='none':O(ex,ey,3.5*q,6.7*h,ink)
        if abs(b)>.06:P(f'M{x0-6.5*q:.1f} {-11+fy+(0 if n<0 else -b*5 if b<0 else 0):.1f}l{13*q:.1f} {(-b if n<0 else b)*5:.1f}',None,ink,Q)
    x,q=sph(1,22);m=D['mouth'];y=21+fy;T=lambda f:(G(f'translate({x:.2f} {fy:.2f}) scale({.35+.65*q:.2f} 1) translate(-13 0)'),f(),E())
    if m=='flat':T(lambda:P('M8 22h10',None,ink,2.2/wk))
    elif m=='o':T(lambda:O(13,22,4.2,5.,'#7a3b32',ink,1.6))
    elif m=='smile':T(lambda:P('M6 19q7 7 14 0',None,ink,2.4/wk))
    elif m=='grin':T(lambda:(P('M2 16Q13 34 26 16Z','#7a3b32',ink,2),P('M7 23Q13 30 20 23Q13 20 7 23Z','#d9705c')))
    elif m=='frown':T(lambda:P('M5 24q8 -6 16 0',None,ink,2.4/wk))
    elif m=='teeth':T(lambda:(P('M2 17h23v9h-23Z',WH,'#4a3836',1.8),P('M2 21.5h23M8 17v9M13.5 17v9M19 17v9',None,'#4a3836',1)))
    elif m=='talk':T(lambda:O(13,21,D['mw']+.4,1+4.6*D['open'],'#7a3b32',ink,1.5))
    if o.get('faceExtra'):P2,O2=qiu(P,O,ph);G(f'translate(0 {fy:.2f})');o['faceExtra'](P2,O2,ink,G,E);E()
def fig(s,t,cam,light,sc): # 这一拍的贴图：BGRA8 预乘
    s.B or s.build();i=s.ix(t);J=s.J[i];m=s.m;R0=s.W[i];X,Y,Z,yw,pt_,f=cam;Cc=V(X/m,Z/m,(Y-s.y)/m)-R0;Rx=V(math.cos(yw),-math.sin(yw),0);nn=V(math.sin(yw),math.cos(yw),0);d0=-(Cc@nn)
    def Q(p):v=(p-R0)-Cc;k=d0/max(v@nn,20);h=Cc+v*k;return np.array([h@Rx,-h[2]])
    z=lambda p:float((p-R0)@nn);va=math.atan2(-(Cc@Rx),-(Cc@nn)) # 镜头看过来的方向
    va=math.atan2(Cc[0],-Cc[1]);rel=lambda a:(a-va+math.pi)%(2*math.pi)-math.pi;ya,yp,yh=rel(J['ca']),rel(J['pel']),rel(J['hy']);v=s.sway2[i];vx=float(v[0]*Rx[0]+v[1]*Rx[1])
    TL=[]
    for k in(0,1):
        a0=float(np.clip(-vx*.85-v[2]*.9,-1.3,1.3));p=[(0.,0.)];xx=yy=0.
        for j in range(5):a=a0*(.5+.12*j)+(.10+.2*min(1,abs(vx)))*math.sin(t*(2.2+2.6*min(1,abs(vx)))-j*.8+k*1.3+s.seed)*(j/5);xx+=8*math.sin(a)-.6+k*.5;yy+=8*math.cos(a)*(1-.5*np.clip(s.C['sit'][i],0,1));p.append((xx,min(yy,60)))
        TL.append(p)
    cur=lambda L_:([q for a,q in sorted(L_,key=lambda q:q[0]) if a<=t+1e-6] or [L_[0][1]])[-1];FC=s.fx[i];mouth=FC['mouth'];op=mw=0.
    if mouth=='talk':
        a,b=kit3.op_(t);mouth='flat' if a<.10 else 'talk';op=a*1.25;mw=3.6+1.8*b
    sm={}
    for nm,j in(('L',0),('R',1)):
        h=[Q(s.J[max(0,i-q)]['arms'][j][3]-s.W[max(0,i-q)]+R0) for q in(0,1,2,3)];e=[Q(s.J[max(0,i-q)]['arms'][j][2]-s.W[max(0,i-q)]+R0) for q in(0,1,2,3)];sp=tam(h[0]-h[2])
        if sp>15:sm[nm]=[(((h[q+1]+uni(h[q+1]-e[q+1])*13,h[q+1]*.6+e[q+1]*.4),(h[q]+uni(h[q]-e[q])*13,h[q]*.6+e[q]*.4)),.26-.07*q) for q in(0,1,2)]
    eo=1.
    for tb in s.bl:u=abs(t-tb);eo=min(eo,0. if u<.035 else (u-.035)/.075 if u<.11 else 1.)
    it={};
    for nm in'RL':
        q=[(a,b) for a,k_,b,ang in s.item if k_==nm and a<=t+1e-6];
        if q:b=[(b,ang) for a,k_,b,ang in sorted(s.item,key=lambda w:w[0]) if k_==nm and a<=t+1e-6][-1];it[nm]=(b[0],b[1](t) if callable(b[1]) else b[1]) if b[0] else None
        elif s.o.get('hand'+nm):it[nm]=(s.o['hand'+nm],0)
    pu=s.pul[i];face=cara_yaw(yh);ey=s.eye[i]*(1 if 1 else 0)
    D=dict(Q=Q,z=z,J=J,ya=ya,yp=yp,yh=math.radians(face),face=face,pit=float(np.clip(J['pit'],-.8,.8)),hem=float(np.clip(-vx*5-v[2]*4,-13,13)),hair=float(np.clip(s.hair[i,0]*7+s.hair[i,1]*10,-26,26)),tail=TL,smear=sm,fist={k:cur(s.hand[k]) for k in'RL'},item=it,look=(float(np.clip(s.lk[i,0]+ey[0],-6,6)),float(np.clip(s.lk[i,1]+ey[1],-5,5))),eyes=FC['eyes'],mouth=mouth,brow=float(s.br[i]),eo=eo,open=op,mw=mw,hx_=1-.7*pu,hy_=1+pu,dwn=float(np.clip(Cc[2]-60,-60,160)/160))
    g=Ink(1);b=hua(g,s.who,s.o,D);svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(CW*sc)}" height="{round(CH*sc)}" viewBox="0 0 {CW} {CH}"><defs>{"".join(g.d)}</defs>{b}</svg>'
    q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','--unlimited'],input=svg.encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(F)/255;q[...,:3]*=q[...,3:]
    # 只在有画的那块打光，省时间
    a=q[...,3]>0;ys=np.where(a.any(1))[0];xs=np.where(a.any(0))[0];p_=int(24*sc);y0,y1,x0,x1=max(0,ys[0]-p_),min(q.shape[0],ys[-1]+p_),max(0,xs[0]-p_),min(q.shape[1],xs[-1]+p_);hc=Q(J['Hc']);w=soft.relight(q[y0:y1,x0:x1],((FX+hc[0]*K)*sc-x0,(FY+hc[1]*K)*sc-y0,41*K*sc),soft.CW*sc/520.,*light)
    q[y0:y1,x0:x1]=w;return np.ascontiguousarray((np.clip(q,0,1)*255+.5).astype(np.uint8)),J
def REN(c,s,contact=1): # 镜头里：REN(c,人)
    from kit2 import Dry
    if isinstance(c,Dry):return
    t=c.T;s.B or s.build();i=s.ix(t);x,z=s.W[i,0]*s.m,s.W[i,1]*s.m;lt,lk=real.light(c,x,s.y,z,1);sc=real.scale(c,x,z,s.size);tx=world.live(('guge',id(s),round(t,4),lk),lambda:fig(s,t,c.cam,lt,sc)[0]);k=s.size*1.75/300;fy=(CH-FY)*k
    if contact:
        for k_,A,kn,an,yw,pr,con in s.J[i]['legs']:p=s.dian(an);h=max(0,p[1]-s.y-.05);h<.35 and real.blob(c,p[0]+.05*math.sin(yw),s.y,p[2]-.05*math.cos(yw)*(1 if math.cos(yw)>0 else .3),s.size*.50*(1-h*2))
        q=s.C['sit'][i]+s.C['kn'][i]*.6;p=s.dian(s.J[i]['H']);q>.2 and real.blob(c,p[0],s.y,p[2],s.size*q)
    c.w.bill(tx,x,z,CW*k,CH*k,c.cam,y=s.y-fy,ground=s.y,fl=1 if contact else 0,L=(1,0),piv=(0,fy),out=c.out)
    # 脚伸到身子前面时会被地面切掉：整张牌往镜头挪一点、同比缩小，画面上一模一样，脚露出来
    X,Y,Z,yw=c.cam[:4];nn=V(math.sin(yw),math.cos(yw),0);J=s.J[i];d0=float((s.W[i]*s.m-V(X,Z,0))@nn);off=max([0.]+[-float((q-s.W[i])@nn) for l in J['legs'] for q in(l[3],l[2])]+[-float((b-s.W[i])@nn) for *_,b in J['arms'] if b[2]<25])*s.m+.10*s.size;f=max(.5,(d0-off)/d0)
    del c.out[-2:];c.w.bill(tx,X+(x-X)*f,Z+(z-Z)*f,CW*k*f,CH*k*f,c.cam,y=Y+(s.y-fy-Y)*f,fl=0,L=(1,0),out=c.out)
    for j in(-2,-1):c.out[j][-3]=36
def qian(c,p,w,by=.55): # 手里的东西要压在人前面：沿着镜头的视线往前挪，画面上位置大小不变。返回 (x,y,z,大小)
    X,Y,Z=c.cam[:3];d=math.hypot(p[0]-X,p[2]-Z);g=max(.4,(d-by)/d);return X+(p[0]-X)*g,Y+(p[1]-Y)*g,Z+(p[2]-Z)*g,w*g
