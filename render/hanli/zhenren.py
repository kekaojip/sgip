# -*- coding: utf-8 -*-
"""真人动作绑到 2D 圆头小人：CMU 动作捕捉库（mocap.cs.cmu.edu，NSF EIA-0196217）→ 软动作小人的关节。
A=Zhen('hz2','跑',起秒,长度,x,z,fl=1)；镜头函数里 A.fang(c)，用法跟 dong.Yan 一样。
su 快慢；qi 从第几秒起；you 幅度；jing 左右手互换；yuan 原地；lian [(秒,{脸})…] 表情自己给；gai [(起,止,{参数})…] 盖掉某只手
python3 zhenren.py 图.jpg 人物 动作 动作…  抽格看样子"""
import re,base64,math,sys,numpy as np
import pup,dong
from rig import U1,U2
PHI=math.radians(33); CP,SP=math.cos(PHI),math.sin(PHI); LEG,ARM=79.,104.; RS=.77 # 小人腿短，走的路同比例缩，脚才不滑
_D={}
def DZ():
    if not _D:
        for n,l,x,b in re.findall(r'"([^"]+)":\[(\d+),(\d),"([^"]+)"\]',open(__file__.rsplit('/',1)[0]+'/zhenren_data.js' if '/' in __file__ else 'zhenren_data.js').read()): q=np.frombuffer(base64.b64decode(b),'<i2').astype(float)/1000; _D[n]=(q.reshape(int(l),-1),int(x))
    return _D
nm=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def sm(v,w=3): k=np.hanning(w+2)[1:-1]; k/=k.sum(); return np.convolve(np.pad(v,w//2,mode='edge'),k,'valid')
def man(v,m=.30): # 一格最多转这么多，多出来的摊到前后
    v=sm(v,5)
    for _ in range(12):
        b=np.abs(np.diff(v))>m
        if not b.any(): break
        g=sm(np.convolve(np.r_[b,False].astype(float),np.ones(9),'same').clip(0,1),9); v=v*(1-g)+sm(v,9)*g
    return v
def qu(n,T,su=1.,qi=0.,fps=50): # 取一段，循环的接着循环
    O,xun=DZ()[n]; L=(len(O)-1)/24; t=np.arange(int(T*fps)+2)/fps; u=t*su+qi; k=np.zeros(len(u))
    if xun: k=np.floor(u/L); u=u-k*L
    u=np.clip(u,0,L); f=np.arange(len(O))/24; Q=np.stack([np.interp(u,f,O[:,i]) for i in range(O.shape[1])],1)
    if xun: d=O[-1,:2]-O[0,:2]; Q[:,:2]+=k[:,None]*d
    return t,Q
def zhuan(n,T,su=1.,qi=0.,you=1.,jing=0):
    t,Q=qu(n,T,su,qi); lean,side,tw=Q[:,4]*you,Q[:,5]*you,Q[:,6]; N=nm(np.stack([-np.sin(side),np.cos(lean)*np.cos(side),np.sin(lean)],1)); fr=np.stack([np.sin(tw),0*tw,np.cos(tw)],1); fr=nm(fr-N*np.sum(fr*N,1,keepdims=True)); sd=nm(np.cross(N,fr)); hp=np.stack([0*tw,Q[:,3],0*tw],1); neck=hp+N*.505 if you==1 else hp+nm(np.stack([-np.sin(Q[:,5]),np.cos(Q[:,4])*np.cos(Q[:,5]),np.sin(Q[:,4])],1))*.505
    pj=lambda v:np.stack([v[:,2]*CP+v[:,0]*SP,-v[:,1]],1) # 斜侧着看：前是右，他的左手边在远处
    R=dict(t=t); ln=np.arctan2(pj(N)[:,0],N[:,1]); ln=np.where(ln>.7,.7+.42*np.tanh((ln-.7)/.42),ln); R['lean']=sm(ln,5); c,s=np.cos(-ln),np.sin(-ln)
    for i,k in ((0,7),(1,13)): # 左手、右手
        sg=-1 if i else 1; S0=neck-N*.098+sd*sg*.084; h=pj(Q[:,k:k+3]-S0)*ARM; e=pj(Q[:,k+3:k+6]); h,e=[np.stack([c*v[:,0]-s*v[:,1],s*v[:,0]+c*v[:,1]],1) for v in (h,e)]
        sx=16 if i==0 else -17; y0=-57+np.cos(ln)*-32+np.sin(ln)*sx+np.maximum(54-(Q[:,3]-.08)*LEG,-5.); wy=y0+np.sin(ln)*h[:,0]+np.cos(ln)*h[:,1]; ov=np.maximum(0,wy+11); h=h-np.stack([np.sin(ln)*ov,np.cos(ln)*ov],1) # 手不插进地里
        d=np.clip(np.linalg.norm(h,axis=1)*(1 if you==1 else you**.5),17,U1+U2-.4); h=np.stack([sm(h[:,0],5),sm(h[:,1],5)],1); th=np.unwrap(np.arctan2(-h[:,0],h[:,1])); w_=np.minimum(np.hypot(h[:,0],h[:,1])/30,1)**2+.01; th=sm(th*w_,15)/sm(w_,15) # 手贴着肩膀时角度不可信，听前后的; th=th-2*np.pi*np.round(np.median(th)/2/np.pi)
        al=np.arccos(np.clip((U1*U1+d*d-U2*U2)/(2*U1*d),-1,1)); be=np.pi-np.arccos(np.clip((U1*U1+U2*U2-d*d)/(2*U1*U2),-1,1)); p=e[:,0]*-np.cos(th)+e[:,1]*-np.sin(th); w=np.zeros(len(t)); g=1.
        p=sm(p,15); g=1. if np.median(p[:24])>-.5 else -1.
        for j in range(len(t)): g=1. if p[j]>.35 else -1. if p[j]<-.75 else g; w[j]=g # 肘弯朝哪边：没把握就不翻
        w=sm(w,23); s_=th+al*w; E_=-be*w; m=('aR','eR') if i==jing else ('aL','eL'); R[m[1]]=man(E_); R[m[0]]=man(s_+E_*.5)
    hip=np.maximum(54-(Q[:,3]-.08)*LEG,-5.); R['hy']=sm(hip,3)
    for m,k,o in (('FB',19,8.),('FA',24,-8.)): R[m]=np.stack([sm((Q[:,k+2]*CP+Q[:,k]*SP)*LEG+o*.9,3),-sm(np.maximum(0,Q[:,k+1])*LEG,3)],1)
    R['psi']=sm(np.clip(17.5+np.degrees(Q[:,29]+tw*.6)*.75,-34,46),5); R['pitch']=sm(np.clip(-Q[:,30]*1.0,-.9,.9),5); R['tilt']=sm(np.clip(Q[:,30]*.38-R['lean']*.25,-.35,.4),5); R['kn']=0*t
    return t,R,Q
class Zhen(dong.Yan):
    def __init__(s,who,n,T0,T,x,z,fl=1,su=1.,qi=0.,you=1.,jing=0,yuan=0,lian=(),gai=(),size=1.,hold=(),rot=(),dou=(),L=(1.04,0),ran=None,y=0.):
        s.who,s.T0,s.T,s.size,s.L,s.ran=who,T0,T,size,L,ran; s.hold=list(hold) or [(0,None,None)]; s.rot,s.ti,s.dou=list(rot),[],list(dou)
        t,R,Q=zhuan(n,T,su,qi,you,jing); s.g=t; f=1; F=np.ones(len(t)); cy=np.cos(Q[:,2])
        for i in range(len(t)): f=1 if cy[i]>.25 else -1 if cy[i]<-.25 else f; F[i]=f
        s.fl=fl*F; r=0. if yuan else RS*size; s.X=x+fl*r*Q[:,1]; s.Z=z+r*.6*Q[:,0]; s.U=0*t+y; cut=[0]+[i for i in range(1,len(t)) if F[i]!=F[i-1]]+[len(t)]; s.seg=[]; lian=sorted(list(lian),key=lambda q:q[0])
        for a,b in zip(cut,cut[1:]):
            t0=t[a]; q={k:(v[a:b]-t0 if k=='t' else v[a:b]) for k,v in R.items()}
            for u0,u1,P in gai: # 盖掉：慢慢进、慢慢出
                w=np.clip(np.minimum((t[a:b]-u0)/.18,(u1-t[a:b])/.18),0,1); w=w*w*(3-2*w)
                for k,v in P.items(): q[k]=q[k]*(1-w)+v*w if k in q else w*v
            st={}; [st.update(k) for u,k in lian if u<=t0+1e-6]; ks=[(0,st)]+[(u-t0,k) for u,k in lian if u>t0+1e-6]
            s.seg.append((t0,t[b-1],pup.Actor(who,ks,t[b-1]-t0+.1,lambda u,t0=t0,d=s.fl[a]:(d*float(np.interp(u+t0,t,s.X))/size,0.),raw=q)))
def tou(A,c): # 头顶在世界里的位置，名字牌跟着走
    t=min(A.T,max(0.,c.T-A.T0)); q=next((q for q in A.seg if q[0]-1e-6<=t<=q[1]+.021),A.seg[-1]); st=q[2].at(t-q[0]); p=pup.warp_pt(np.array(pup.head_xf(st)[0]((0,0))),st); k=1.75/185*A.size; I=lambda v:float(np.interp(t,A.g,v)); return I(A.X)+A.fl[min(len(A.g)-1,int(t*50))]*p[0]*k,I(A.U)+(-p[1]+60)*k,I(A.Z)
def biao(out,who,W):
    import cv2; rows=[]
    for n in W:
        T=min(4.,(len(DZ()[n][0])-1)/24*(1 if not DZ()[n][1] else 1)); A=Zhen(who,n,0,T,0,0); row=[]
        for t in np.linspace(0,T*.97,9):
            q=next((q for q in A.seg if q[0]-1e-6<=t<=q[1]+.021),A.seg[-1]); im=dong._u8(pup.draw(q[2].at(t-q[0]),who,sc=.62)); im=im[:,::-1] if A.fl[min(len(A.g)-1,int(t*50))]<0 else im; b=np.full((im.shape[0],210,3),(232,224,212),np.uint8); m=im.shape[1]//2-105; im=im[:,max(0,m):max(0,m)+210]; b=b[:,:im.shape[1]]; b[:]=np.clip(b*(1-im[...,3:]/255.)+im[...,:3],0,255); row.append(b[90:])
        h=np.hstack(row); from PIL import Image,ImageDraw,ImageFont
        p=Image.fromarray(h[...,::-1]); ImageDraw.Draw(p).text((8,4),f'{n} {T:.1f}s',font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',26,index=2),fill=(50,60,80)); rows.append(np.array(p)[...,::-1])
    cv2.imwrite(out,np.vstack(rows))
if __name__=='__main__':
    import yunlan; biao(sys.argv[1],sys.argv[2],sys.argv[3:])
