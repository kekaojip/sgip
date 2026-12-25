# -*- coding: utf-8 -*-
"""把世界掰弯：先照平常搭好场景，再整个过一遍变形。JUAN 大地卷成筒（第25天） / QIU 世界缩成球（第32天） / XSW 山朝你弯腰（第15天）"""
import math,numpy as np
import real3d as R3
RAW={}; _add0=R3.add
def _add(m,mat,id=-1): i=_add0(m,mat,id); RAW[i]=(tuple(np.array(a) for a in m),mat); return i
R3.add=_add
import hgcj2,hgcj3,hgcj,real,setsyr
from changjing import reg,tx
from real3d import B,M,box,cyl,E,H,FIRE,part,gridT,tube,sph,boxm,tuftm,plane,tiles,xf,lattice
from xijing import lun,shu,RN
from hgcj import deng
import hgren,renwu
F=np.float32; I34=xf((0,0,0))
# ---------- 变形 ----------
def jac(W,p,e=.02): return np.stack([(W(p+np.eye(3)[k]*e)-W(p-np.eye(3)[k]*e))/(2*e) for k in range(3)],-1) # n,3,3
def xifen(V,N,C,T,L=.6,k=7): # 大三角切细，不然弯不动
    for _ in range(k):
        e=np.stack([np.linalg.norm(V[T[:,a]]-V[T[:,b]],axis=1) for a,b in((0,1),(1,2),(2,0))],1); bad=e.max(1)>L
        if not bad.any() or len(T)>900000: break
        q=T[bad]; j=e[bad].argmax(1); a=q[np.arange(len(q)),j]; b=q[np.arange(len(q)),(j+1)%3]; c=q[np.arange(len(q)),(j+2)%3]; key=np.sort(np.stack([a,b],1),1); U,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.reshape(-1); m=len(V)+inv
        V=np.vstack([V,(V[U[:,0]]+V[U[:,1]])/2]); N=np.vstack([N,(N[U[:,0]]+N[U[:,1]])/2]); C=np.vstack([C,(C[U[:,0]]+C[U[:,1]])/2]); T=np.vstack([T[~bad],np.stack([a,m,c],1),np.stack([m,b,c],1)])
    return V,N,C,T
def wan(b,W,ok=None,big=1.1,L=.6): # 整个场景过一遍 W；ok(P) 说哪些地方留着
    S=[];O=[];R={}
    for l in b.L:
        m,Mx,t=l; A,p=Mx[:,:3].astype(float),Mx[:,3].astype(float); (V,N,C,T),mat=RAW[m]; r=R.get(m); r=R.setdefault(m,float(np.abs(V).max())) if r is None else r; k=np.linalg.norm(A,axis=0).max()
        if r*k<big: S.append((m,A,p,t))
        else: O.append((V,N,C,T,mat,A,p,t))
    out=[]
    if S:
        P=np.array([q[2] for q in S]); g=ok(P) if ok else np.ones(len(P),bool); J=jac(W,P); Q=W(P)
        for i,q in enumerate(S): g[i] and out.append((q[0],np.c_[J[i]@q[1],Q[i]].astype(F),q[3]))
    for V,N,C,T,mat,A,p,t in O:
        P=V@A.T+p; Nn=N@np.linalg.inv(A); Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9; T=np.asarray(T)
        if ok: T=T[ok(P[T].mean(1))]
        if not len(T): continue
        P,Nn,C,T=xifen(P,Nn,C,T,L)
        if ok: T=T[ok(P[T].mean(1))]
        u,inv=np.unique(T,return_inverse=True); P,Nn,C,T=P[u],Nn[u],C[u],inv.reshape(-1,3).astype(np.int32); Jn=np.einsum('nij,nj->ni',jac(W,P),Nn); Jn/=np.linalg.norm(Jn,axis=1,keepdims=True)+1e-9
        out.append((R3.add((W(P),Jn,C,T),mat),I34,t))
    b.L=out; return b
def bing(b,s,x=0,y=0,z=0,yaw=0.,k=1.): # 把一小堆东西整个搬过去
    c,n=math.cos(yaw),math.sin(yaw); Q=np.array([[c,0,n],[0,1,0],[-n,0,c]])*k; o=np.array([x,y,z],float)
    for m,Mx,t in s.L: b.L.append((m,np.c_[Q@Mx[:,:3],Q@Mx[:,3]+o].astype(F),t))
# ---------- 小零件 ----------
def fang(i=0): # 一间瓦房
    b=B(); w,h,d=((2.6,1.7,2.0),(3.2,1.9,2.2),(2.2,2.5,2.0))[i%3]; c=('#b8a890','#a8927a','#9a5a40')[i%3]; hw=w/2
    box(b,-hw,hw,-.3,h,-d/2,d/2,43 if i%3<2 else 42,c,.02); [box(b,x-.06,x+.06,-.3,h,-d/2-.04,-d/2+.02,42,'#5a3a28',.01) for x in(-hw,-.38,.38,hw)]; box(b,-.34,.34,0,1.25,-d/2-.05,-d/2,42,'#5e3c26',.01)
    for s in(-1,1): lattice(b,s*(hw*.5+.19)-.28,s*(hw*.5+.19)+.28,.65,1.2,-d/2-.03,'#4a3022','#ffd9a0',1.2)
    for s in(-1,1): q=B(); tiles(q,-hw-.2,hw+.2,lambda u:h-.02+.85*u**1.15,-d/2-.35,0.,('#5a6670','#4c5a56','#62584e')[i%3]); bing(b,q,yaw=0 if s<0 else math.pi)
    b.put(M(('fj',i%3),lambda:tube([(-hw-.32,.10,0),(-hw,0,0),(hw,0,0),(hw+.32,.10,0)],[.10,.085,.085,.10],(1,1,1),12,50),55),(0,h+.86,0),tint=H('#3e484c')); return b
def zhu_(): b=B(); b.put(M('yz2',lambda:lun([(.001,0),(.62,0),(.62,.2),(.46,.32),(.40,.5),(.36,4.6),(.48,4.8),(.56,5.0),(.001,5.0)],60,160),41),tint=H('#a8b0a8')); b.put(M('yl2',lambda:tube([(.44*math.cos(a),.6+a*.30,.44*math.sin(a)) for a in np.linspace(0,13,90)],[.03]+[.08]*88+[.05],(1,1,1),12,300),53),tint=H('#8a6a34')); return b
# ================= 第25天：大地卷成一个筒，城倒挂在头顶 =================
RJ=8.6
def W25(P): P=np.asarray(P,float); a=P[:,0]/RJ; r=RJ-P[:,1]; return np.stack([r*np.sin(a),RJ-r*np.cos(a),P[:,2]],1)
def juan():
    b=hgcj2.cm(); r=RN(251); X=math.pi*RJ; b.L=[l for l in b.L if l[1][2,3]<34]
    FS=[fang(i) for i in range(3)]; Z_=[]
    for x in(-23.5,-19.5,-15.6,-11.8,-8.2,8.0,11.6,15.4,19.3,23.3,26.6):
        for z in(9.5,13.2,17.0,20.6):
            if abs(x)<9 and z<16: continue
            i=int(r.integers(3)); xx,zz=x+r.uniform(-.5,.5),z+r.uniform(-.5,.5); bing(b,FS[i],xx,0,zz,r.uniform(-.5,.5)); Z_.append((xx,zz))
    for i in range(9000): # 筒子其余地方也种满麦子、长草
        x=r.uniform(-1,1)*X; z=r.uniform(2.9,21)
        if abs(x)<17.5 or any(abs(x-a)<1.7 and abs(z-c)<1.5 for a,c in Z_): continue
        b.put(M(('mai',i%5),lambda i=i:tuftm(60+i%5,44,.42,('#c89a34','#f0cc68')),47),(x,-.02,z),r.uniform(0,6),r.uniform(.95,1.45))
    b.L=[l for l in b.L if not(l[1][1,3]<1.0 and np.linalg.norm(l[1][:,3])>0 and any(abs(l[1][0,3]-a)<1.5 and abs(l[1][2,3]-c)<1.3 for a,c in Z_) and RAW[l[0]][1]==47)]
    for i in range(26):
        x=r.uniform(-1,1)*X; z=r.uniform(6,21)
        if abs(x)<5 or abs(x)>14 and z>9 or z>15 or any(abs(x-a)<2.3 and abs(z-c)<2 for a,c in Z_): continue
        shu(b,x,z,r.uniform(.5,.75),i,0.)
    return wan(b,W25,lambda P:(np.abs(P[:,0])<X)&(P[:,2]<34)&(P[:,2]>-5))
JUL=dict(setsyr.PKN); print(real.REL['XSL'],real.REL.get('CML'),real.REL.get('JYL')) if 0 else None; reg('JUAN',juan,'JUL',E((0,.96,-.28),(1.5,1.4,1.2),'#4a86bc','#9ac4dc','#f4ead0','#fff0c8','#e8d8b0',fogd=.004,ctop=-60.,cden=0.,expo=1.0,sk=.85,gk=.6,cl=1.,lamps=[(0,RJ,16.5,330,285,205,1.4),(-1.2,6.6,1.5,70,64,54,.9),(0,13.5,9,90,80,60,.9)]),JUL,((.70,.71,.74),(.32,.44,.52),(.16,.26,.36),None),.6,(-.35,.75,.55))
# ================= 第15天：山一座座朝你弯腰 =================
def W15(P): P=np.asarray(P,float); y=np.clip(P[:,1],0,99); k=.085*y**1.9; x=P[:,0]; return np.stack([x-k*np.tanh(x/2.2),P[:,1]-.02*y**2,P[:,2]-.35*k],1)
CAM15=(0,.45,.55,0,3.05,7.,610) # 这一镜的机位，山尖按画面上的位置反着算
def _tip(px,py,D):
    c=np.array(CAM15[:3],float); w=np.array(CAM15[3:6])-c; w/=np.linalg.norm(w); r=np.cross([0,1.,0],w); r/=np.linalg.norm(r); u=np.cross(w,r); d=w*CAM15[6]+r*(px-960)-u*(py-540); return c+d/np.linalg.norm(d)*D
SHAN=((-19,17,3.9,590,290,17.5),(19,17.5,3.9,1330,290,17.5),(-15,31,4.7,770,150,22),(15.5,32,4.7,1150,150,22),(0,46,5.6,960,265,29),(-31,24,4.2,330,470,23),(31,25,4.2,1590,470,23)) # 山脚 x z、粗、山尖在画面哪里、多远
def shanxian(q,n=400): # 山的中线：从山脚拱起来，再低头探到你跟前
    p0=np.array([q[0],-1.,q[1]],float); p3=_tip(*q[3:]); h=max(p3[1],6.); m=p3-p0; d=np.array([m[0],0,m[2]]); L=np.linalg.norm(d); d/=L; u=np.linspace(0,1,n)[:,None]; p1=p0+[0,h*1.05,0]; p2=p3+[0,h*.42,0]-d*L*.30; P=(1-u)**3*p0+3*u*(1-u)**2*p1+3*u*u*(1-u)*p2+u**3*p3; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; return P,T,d
def shanjian(q,s): P,T,d=shanxian(q); i=int(s*399); return P[i],T[i],d
def wanshan(b,i,q):
    w=q[2]; V,N,C,T=[np.array(a) for a in R3.peak(i%5+3)]; y0,y1=V[:,1].min(),V[:,1].max(); s=(V[:,1]-y0)/(y1-y0); rr=np.abs(V[:,[0,2]]).max(); n=400; c,t,d=shanxian(q,n); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]/1.; l/=l[-1]; u=np.linspace(0,1,n); e=np.array([-d[2],0,d[0]]); g=lambda a:np.stack([np.interp(s,l,a[:,k]) for k in range(3)],1); ct,tt=g(c),g(t); tt/=np.linalg.norm(tt,axis=1)[:,None]; nn=np.cross(e,tt); fat=1.25+.40*np.clip((s-.55)/.35,0,1)
    o=lambda v:(v[:,0]*d[0]+v[:,2]*d[2],v[:,0]*e[0]+v[:,2]*e[2]); sg=np.sign((nn*d).sum(1).mean()) or 1.; nn=nn*sg; p,q_=o(V*(w/rr)); P=ct+nn*(p*fat)[:,None]+e*(q_*fat)[:,None]; np_,no=o(N); Nn=nn*np_[:,None]+tt*N[:,1:2]+e*no[:,None]; b.L.append((R3.add((P,Nn,C,T),41),I34,np.array(H('#9a6a5c'))))
def xsw():
    b=hgcj2.xsj(); b.L=[l for l in b.L if l[1][2,3]<30]; wan(b,W15,lambda P:np.abs(P[:,0])<60,big=1.4,L=.8); [wanshan(b,i,q) for i,q in enumerate(SHAN)]; return b
XWL=dict(setsyr.PKN); reg('XSW',xsw,'XWL',R3.LITS['XSL'],XWL,real.REL['XSL'],.60)
# ================= 第32天：世界缩成一个球 =================
RQ_,D0,ZC=6.6,3.3,7.4
def W32(P): P=np.asarray(P,float); x,z=P[:,0],P[:,2]-ZC; d=np.hypot(x,z)+1e-9; a=np.maximum(0,d-D0)/RQ_; e=np.stack([x/d,z/d],1); r=RQ_-P[:,1]; q=np.where(d<D0,d,D0+r*np.sin(a)); y=np.where(d<D0,P[:,1],RQ_-r*np.cos(a)); return np.stack([e[:,0]*q,y,e[:,1]*q+ZC],1)
DM=D0+RQ_*math.pi*.93
def qiu():
    b=B(); r=RN(321); f=lambda x,z:.05*hgcj2.nz(x,z,.7,2)-.03; hgcj2.di_(b,'qiud',f,(-26,26),(-19,34),56,(.95,.92,.80),260,260)
    c=hgcj2.csz(); s=B(); s.L=[l for l in c.L if math.hypot(l[1][0,3]-1.05,l[1][2,3]-8.9)<2.95 and l[1][1,3]<3.6]; bing(b,s,.0,0,-1.3)
    pol=lambda a,d:(d*math.sin(a),ZC+d*math.cos(a)); FS=[fang(i) for i in range(3)]; Zz=[]
    def ok(x,z,q): return all(math.hypot(x-u,z-v)>q+w for u,v,w in Zz)
    ps=[]; [ps.append((a+.26*(j%2),d)) for j,d in enumerate((7.2,11.4,15.6,19.6)) for a in np.arange(-math.pi,math.pi,2*math.pi/(9,11,10,7)[j])]
    zh=zhu_(); QP=hgcj2.QP
    for n,(a,d) in enumerate(ps):
        if abs(a)>2.2 and d<9: continue
        x,z=pol(a+r.uniform(-.06,.06),d+r.uniform(-.5,.5)); k=(n*5+n//9)%8; Zz.append((x,z,1.5))
        if k in(0,2,5): bing(b,FS[n%3],x,0,z,a,1.05)
        elif k==1: bing(b,zh,x,0,z,0,1.0)
        elif k==3: R3.maple(b,x,z,.85,n)
        elif k==4: q=B(); hgcj2.qizi(q,0,0,*QP[n%7],3.4); bing(b,q,x,0,z,a)
        elif k==6: b.put(M(('pk',n%5),lambda n=n:R3.peak(n%5+3),41),(x,-.4,z),n*1.9,.62,tint=H('#8a827a'),sy=.85)
        else: shu(b,x,z,.72,n,0.)
    for i in range(12000):
        a,d=r.uniform(-math.pi,math.pi),math.sqrt(r.uniform(3.4**2,DM**2)); x,z=pol(a,d)
        if math.hypot(x-1.05,z-7.6)<3 or not ok(x,z,-.2): continue
        w=(math.sin(a*3)>.2 and d>8); b.put(M(('mai' if w else 'cp',i%5) if w else ('cp',i%5,2),(lambda i=i:tuftm(60+i%5,44,.42,('#c89a34','#f0cc68'))) if w else (lambda i=i:tuftm(20+i%5,46,.15,('#6a8a34','#b8c460'))),47),(x,-.01,z),r.uniform(0,6),r.uniform(.7,1.5))
    return wan(b,W32,lambda P:np.hypot(P[:,0],P[:,2]-ZC)<DM,L=.7)
QUL=dict(setsyr.PKN); reg('QIU',qiu,'QUL',E((.05,.98,-.18),(.4,.4,.4),'#6a5a8a','#c8a0a8','#ffd8b0','#fff0c8','#c8b0a0',fogd=.004,ctop=-60.,cden=0.,expo=1.0,sk=.8,gk=.5,cl=1.,lamps=[(0,8.2,8.4,190,165,125,1.2),(-1.2,4.6,.4,48,45,39,.8),(1.05,1.3,7.5,.6,3.2,2.8,.4)]),QUL,((.70,.71,.74),(.32,.43,.51),(.18,.26,.34),None),.6,(-.35,.75,.55))
# ================= 云做的大手：一团团云叠出高低，再按高低打光 =================
def yunshou(W=2600,Hh=1500):
    import cv2; r=np.random.RandomState(8); yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32); yy-=200; h=np.zeros((Hh,W),np.float32)
    def tuan(P,R,n,z=0.,j=.30):
        P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        for i in range(n):
            u=i/(n-1)*s[-1]; p=[np.interp(u,s,P[:,k]) for k in(0,1)]; q=np.interp(u,s,R)
            for m in range(5):
                k=q*(1. if m==0 else r.uniform(.45,.75)); a=r.uniform(0,6.28); d=0 if m==0 else q*r.uniform(.4,.72); cx,cy=p[0]+d*math.cos(a),p[1]+d*math.sin(a); x0,x1,y0,y1=[int(v) for v in(max(0,cx-k),min(W,cx+k+1),max(0,cy+200-k),min(Hh,cy+200+k+1))]
                if x1<=x0 or y1<=y0: continue
                v=k*k-(xx[y0:y1,x0:x1]-cx)**2-(yy[y0:y1,x0:x1]-cy)**2; hh=np.where(v>0,np.sqrt(np.maximum(v,0))+z+(0 if m==0 else r.uniform(-.1,.25)*k),0); h[y0:y1,x0:x1]=np.maximum(h[y0:y1,x0:x1],hh)
    tuan([(2620,130),(2000,270),(1400,400),(900,500)],[300,265,215,165],40); tuan([(900,480),(720,600)],[185,205],7,30)
    for P,R in(([(700,560),(480,560),(300,640),(215,760)],[95,88,80,62]),([(690,640),(500,700),(390,830),(350,950)],[92,86,78,60]),([(730,700),(620,820),(560,950),(550,1060)],[90,84,76,58]),([(820,700),(790,840),(760,960),(765,1050)],[84,78,70,54])): tuan(P,R,16,45)
    tuan([(930,620),(990,740),(985,850)],[96,86,64],9,70)
    a=cv2.GaussianBlur((h>0).astype(np.float32),(0,0),7); n=sum(cv2.resize(r.normal(0,1,(Hh//k+3,W//k+3)).astype(np.float32),(W,Hh),interpolation=cv2.INTER_CUBIC)*w for k,w in((90,1.),(42,.6),(20,.35),(9,.2)))
    a=np.clip((a-.5+.10*n)*3.2+.5,0,1); a=cv2.GaussianBlur(a,(0,0),4.5); h2=cv2.GaussianBlur(h,(0,0),15)*.8+cv2.GaussianBlur(h,(0,0),6)*.2+cv2.GaussianBlur(n,(0,0),9)*7; gx=cv2.Sobel(h2,cv2.CV_32F,1,0,ksize=5)/128; gy=cv2.Sobel(h2,cv2.CV_32F,0,1,ksize=5)/128; q=1/np.sqrt(gx*gx+gy*gy+1); L=np.clip((-gx*-.45-gy*-.75+.55)*q*1.0,0,1); L=np.clip((gx*.45+gy*.75+.62)*q,0,1.1); L=cv2.GaussianBlur(L,(0,0),6)
    lo=np.array([150,112,118],np.float32); hi=np.array([255,250,246],np.float32); t=np.clip(L*1.05,0,1)[...,None]; t=t*t*(3-2*t)*.75+t*.25; c=lo*(1-t)+hi*t; hole=np.array([190,220,255],np.float32); under=np.clip((yy-500)/600,0,1)[...,None]*(1-t)*.45; c=c*(1-under)+hole*under
    f=np.clip((xx-0)/1,0,1)*np.clip((W-xx)/420,0,1)*1.; a=a*f; return np.ascontiguousarray(np.dstack([c*a[...,None],a*255]).clip(0,255).astype(np.uint8))
# ================= 新角色 =================
renwu.mk('caih','#d8923a','#f4bc64','shuang',hair='#2e2226',k=dict(tie='#4aa070'),trim='#fff4d8',sash='#3a8a5c',pat=renwu.dian_('#fff0c0',10,2.4,3)) # 墨彩环
renwu.mk('qiaoq','#5a9ac8','#90c4e6','pi',hair='#2a2028',k=dict(zan='#ffe08a',tie='#e8b83a'),trim='#ffe9a8',sash='#d8a030',pat=renwu.yun_('#e8f4ff')) # 陈巧倩
renwu.mk('jiyin','#2a2434','#4a4058','guan',hair='#8a8494',face=renwu.hu_shan('#a8a0b0'),k=dict(tan=.12,tanc='#a8b0a0'),trim='#6aa06a',sash='#4a1a5a',pat=renwu.yun_('#5a8a5a')) # 极阴老祖
renwu.mk('tianm','#e8e0c8','#fffaf0','guan',hair='#3a3436',trim='#c89a3c',sash='#8a5a20',pat=renwu.yun_('#d8b860')) # 万天明
