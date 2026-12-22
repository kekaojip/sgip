# 真动画：镜头每帧动，人物一拍二。python3 ani.py 图.jpg 秒 秒… | python3 ani.py seg 起 止 名
from ink import *
from king import LOOK
from actor import Person
FPS=25;DUR=23.4
ez=lambda x:(lambda q:q*q*q*(q*(q*6-15)+10))(min(1.,max(0.,x)))
out=lambda x:1-(1-min(1.,max(0.,x)))**3
def spr(u,ov=7.):return 0. if u<=0 else 1-math.exp(-5.*u)*math.cos(ov*u)
def mixp(a,b,k):
    o={}
    for q in set(a)|set(b):
        x,y=a.get(q),b.get(q)
        if isinstance(x if x is not None else y,str):o[q]=(y if k>.5 else x) or x or y;continue
        z=x if x is not None else y;x=x if x is not None else (tuple(0. for _ in z) if isinstance(z,tuple) else 0.);y=y if y is not None else (tuple(0. for _ in z) if isinstance(z,tuple) else 0.)
        o[q]=tuple(i+(j-i)*k for i,j in zip(x,y)) if isinstance(z,tuple) else x+(y-x)*k
    return o
def seqp(t,K): # [(秒,姿势,到位用时,过冲)]
    p=K[0][1]
    for s,q,d,ov in K[1:]:
        if t>s:p=mixp(p,q,spr((t-s)/d) if ov else ez((t-s)/d))
    return p
KN=dict(hipy=-.325,hipz=-.02,hipyaw=0.,lean=9.,hiplean=4.,twist=0.,footL=(.035,0.,.20,0.),footR=(.02,0.,-.33,72.),armR=(28.,6.,62.,-25.),handR='fist',armL=(42.,16.,60.,0.),handL='relax',headup=16.,headyaw=-4.,tilt=0.,brow=.5)
BOW={**KN,'headup':-30.,'lean':22.,'armR':(48.,4.,40.,-20.),'brow':0.}
CR=dict(hipy=-.17,hipz=0.,hipyaw=0.,lean=24.,hiplean=8.,twist=0.,footL=(.05,0.,.07,0.),footR=(.05,0.,-.08,20.),armR=(-48.,22.,34.,0.),armL=(-48.,22.,34.,0.),handR='fist',handL='fist',headup=-4.,headyaw=0.,tilt=0.,brow=0.)
JP=dict(hipy=.02,hipz=0.,hipyaw=0.,lean=-8.,hiplean=-4.,twist=0.,footL=(.05,.09,-.03,42.),footR=(.03,.20,-.16,58.),armR=(152.,30.,12.,0.),armL=(152.,30.,12.,0.),handR='palm',handL='palm',headup=20.,headyaw=0.,tilt=0.,brow=.8)
LD={**CR,'hipy':-.20,'armR':(50.,62.,30.,0.),'armL':(50.,62.,30.,0.),'lean':16.,'headup':8.,'footR':(.07,0.,-.05,0.),'footL':(.07,0.,.05,0.)}
ST=dict(hipy=0.,hipz=0.,hipyaw=0.,lean=0.,hiplean=0.,twist=0.,footL=(.03,0.,.03,0.),footR=(.03,0.,-.03,0.),armR=(104.,38.,72.,0.),armL=(104.,38.,72.,0.),handR='fist',handL='fist',headup=15.,headyaw=0.,tilt=5.,brow=.6)
SC=[('a',0,3.1),('b',3.1,4.7),('c',4.7,8.0),('d',8.0,10.6),('e',10.6,13.4),('f',13.4,16.5),('g',16.5,18.9),('h',18.9,23.4)]
import os,json;SUB=json.load(open('sub.json')) if os.path.exists('sub.json') else []
BL=[(4.42,4.98),(18.62,19.25)]
X0,Z0=.0,-8.6
def look(p,q,roll=0):p,q=np.array(p,float),np.array(q,float);d=q-p;return [*p,math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))]
L3=lambda a,b,k:np.array(a,float)+(np.array(b,float)-np.array(a,float))*k
def cam(s,u,T,g):
    c=np.array([X0,g,Z0])
    if s=='a':k=ez(u/3.0);return look(c+L3([3.3,.42,-.2],[.75,1.5,-4.6],k),c+L3([.6,.25,-.7],[.45,.75,1.5],k)),L3(1250,1330,k)     # 贴着地面绕过来升起
    if s=='b':k=out(u/.28);return look(c+L3([.75,1.5,-4.6],[.36,1.02,-2.95],k)+[0,.02*math.sin(u*2),0],c+L3([.5,.5,-.4],[.47,.40,-1.27],k)),L3(1330,1900,k)+60*u # 一下子怼上去
    if s=='c':k=ez((u-.25)/1.5);return look(c+L3([.20,.20,-1.55],[.30,.60,-2.15],k),c+L3([-.25,.24,.0],[.02,.62,0],k)),L3(1150,1300,k)-30*u  # 从影子摇上去
    if s=='d':k=out(u/.22);k2=out((u-1.05)/.20);return look(c+L3([.18,.72,-1.9],[.10,.70,-1.30],k),c+L3([.0,.72,0],[.02,.78,0],k)),L3(1350,1700,k)+330*k2+18*u
    if s=='e':k=ez(u/2.8);j=max(0,1-abs(u-.98)/.0001);a=-.55+1.0*k;return look(c+[math.sin(a)*2.7,.30+.25*k,-math.cos(a)*2.7],c+[0,.62+.22*math.exp(-((u-.72)/.22)**2),0]),1230.
    if s=='f':k=ez((u-.4)/2.4);return look(c+L3([.75,.62,-1.9],[1.2,1.75,-2.5],k),c+L3([.0,.62,.0],[-1.3,1.55,7.5],k)),L3(1300,1420,k)
    if s=='g':return look(c+[1.2,1.75,-2.5],c+[-1.5+.05*math.sin(u*1.3),1.5,7.5]),1420+70*u
    k=ez((u-.1)/4.0);k=k*.88+.12*min(1,max(0,u/4.4));p=L3([1.2,g+1.4,-11.6],[-16,24,112],k);p[1]+=9*math.sin(math.pi*k);return look(p,L3([-14,g+7,60],[-62,57,262],ez(u/3.0))),L3(1300,1180,k)
class Ani:
    def __init__(s):s.e=-1
    def set(s,era):
        if s.e==era:return
        s.S=Isle(era);s.e=era;s.P=Person(**LOOK) if era==0 else None;s.b=-1;s.g=H(X0,Z0)
        if era==0:s.rk=add(part(s.S.rock[0],s.S.rock[3],(.40,.37,.38)),3)
    def act(s,sc,u,T):
        """返回 姿势,位置x,z,离地,朝向"""
        t=u;w=(-.25-.1*math.sin(T*3),0,.15);yaw=math.pi-.22;y=0.;x,z=X0,Z0;bl=0.;o=None
        if sc=='c':
            o=seqp(t,[(0,BOW,1,0),(1.25,{**BOW,'headup':-38.,'lean':25.},.25,0),(1.50,KN,.42,1)]);o['mood']='calm' if t<1.55 else 'sad';o['look']=(0,.7*ez((t-1.5)/.3));bl=1-ez((t-1.62)/.12) if t<1.9 else max(0,1-abs(t-2.7)/.09);o['pony']=(5*math.sin(T*2.3),-16*(spr((t-1.55)/.5)-spr((t-1.85)/.6))+3*math.sin(T*3));o['talk']=.22 if t>2.0 else 0.
        elif sc=='d':
            tk=[0,.8,1.,.5,0,.2][min(5,int(max(0,t-.28)*9))] if .28<t<.95 else 0.;o=seqp(t,[(0,KN,1,0),(.12,{**KN,'headup':4.,'brow':0.},.12,0),(.26,{**KN,'headup':21.,'lean':1.,'brow':1.2,'tilt':-3.},.30,1),(1.00,{**KN,'headup':8.,'lean':10.},.10,0),(1.12,{**KN,'headup':19.,'lean':3.,'tilt':7.,'armR':(70.,20.,98.,-20.),'armL':(70.,20.,98.,-20.),'handL':'fist'},.32,1)])
            o['mood']='shock' if t<1.05 else 'happy';o['talk']=max(tk,.85 if t<.95 and t>.26 else 0) if t<1.05 else .55+.35*math.sin(t*22);o['look']=(0,.5);o['pony']=(8*math.sin(t*9)*math.exp(-t),-20*(spr((t-.28)/.5)-spr((t-.6)/.5))-14*(spr((t-1.15)/.4)-spr((t-1.5)/.5)))
        elif sc=='e':
            o=seqp(t,[(0,KN,1,0),(.05,CR,.34,0),(.44,JP,.17,0),(.90,LD,.08,0),(1.12,ST,.40,1)]);q=(t-.48)/.44
            if 0<q<1:y=.46*4*q*(1-q)
            if t>1.4:b=abs(math.sin((t-1.4)*7.2));y=.055*b;o['hipy']+=-.04*(1-b);o['armR']=(104+12*b,38.,72.,0.);o['armL']=(104+12*b,38.,72.,0.);o['tilt']=7*math.sin((t-1.4)*3.6)
            o['mood']='happy' if t>.42 else 'effort';o['talk']=.8 if .42<t<1.1 else .5*(t>1.1);o['pony']=(0,20*(0<q<.5)-24*(.5<q<1.1)+9*math.exp(-max(0,t-1.1)*4)*math.sin(t*20))
        elif sc in 'fg':
            tt=t if sc=='f' else t+3.1;t0=.55;k=ez((tt-.10)/.42);yaw=math.pi-.22+(math.pi-.03)*k;V=2.7;r_=max(0,tt-t0);d=V*(r_-.22*(1-math.exp(-r_/.22)));wk=ez((tt-t0)/.25)
            dr=yaw if wk>0 else 0;D=np.array([math.sin(2*math.pi-.25),math.cos(2*math.pi-.25)]);x,z=np.array([X0,Z0])+D*d;S_=.50;ph=math.pi*d/S_;c,n=math.cos(ph),math.sin(ph);F_=[]
            for b in(0,1):
                q=(d/(2*S_)+b*.5)%1;A=S_*.36*wk
                if q<.42:F_.append((.0,0.,A*(1-2*q/.42),30*wk*max(0,(q-.25)/.17)))
                else:h=(q-.42)/.58;F_.append((.0,.17*wk*math.sin(math.pi*h),-A*math.cos(math.pi*h),wk*(52*(1-h)**1.5-10*h)))
            run=dict(hipy=-.035,hipz=0.,hipyaw=9*c,lean=15.,hiplean=6.,twist=-17*c,footR=F_[0],footL=F_[1],armR=(8-52*c,16.,82.,0.),armL=(8+52*c,16.,82.,0.),handR='fist',handL='fist',headup=9.,headyaw=5*c,tilt=0.,brow=0.)
            pt={**ST,'armR':(96.,16.,6.,0.),'handR':'point','armL':(-10.,20.,60.,0.),'headup':8.,'twist':-14.,'tilt':0.}
            o=mixp(seqp(tt,[(0,ST,1,0),(.02,{**ST,'hipy':-.07,'lean':10.,'armR':(40.,20.,90.,0.),'twist':18.},.12,0),(.16,pt,.26,1)]),run,wk);y=.075*wk*abs(math.sin(ph));o['mood']='happy';o['pony']=(5*c*wk,(-26+8*math.cos(2*ph))*wk)
        o['wind']=w;o['blink']=min(1.,max(bl,0.));return o,x,z,y,yaw
    def frame(s,T,W=1920,Hh=1080,q=.75):
        sc,a,b=next((q_ for q_ in SC if q_[1]<=T<q_[2]),SC[-1]);u=T-a;tp=int(u*12.5+1e-6)/12.5;s.set(0 if sc!='h' else 1);L=[];g=s.g;shk=0.;info={}
        c,f=cam(sc,u,T,g)
        if sc in 'ab':
            x,z=.55,-9.5;y=H(x,z);wob=math.sin(tp*5)*.02;lk=.10 if sc=='a' else .10+.16*spr((tp-.45)/.4);s.b=add(bug(tp*4,lk),28,s.b);L=[(s.b,xf((x,y+.34,z),math.pi+.34+.05*math.sin(tp*1.7)+(.16*spr((tp-.45)/.35) if sc=='b' else 0),1.10,(-.46+wob*.5,.06)),(1,1,1),0),(s.rk,xf((x+.05,y-.02,z+.12),.6,1.15,(-.40,0),sy=.62),(1,1,1),0)]
        elif sc!='h':
            o,x,z,y,yaw=s.act(sc,tp,T);s.P.pose(o,int(T*12.5)/12.5);gy=H(x,z);L=s.P.inst(xf((x,gy-.01+y,z),yaw));info=dict(p=(x,gy,z),y=y,u=tp)
        s.S.draw(L)
        if sc=='e' and (u>.94 and u<1.3):shk=math.exp(-(u-.94)*11)
        if sc=='d' and .26<u<.6:shk=.6*math.exp(-(u-.26)*9)
        c=list(c);r=np.random.default_rng(int(T*25));c[3]+=shk*r.normal(0,.010);c[4]+=shk*r.normal(0,.012)
        w,h=int(W*q)//2*2,int(Hh*q)//2*2;im=cv2.resize(shoot(c,f,T,w,h,5),(W,Hh),interpolation=cv2.INTER_CUBIC);A=lines(c,f,W,Hh,1 if W>1200 else 1);im=anime(im,*A)
        return fx(im,T,sc,u,c,f*W/1920,info,W,Hh)
def pj(p,c,f,W,Hh):
    d=np.array(p,float)-np.array(c[:3]);ya,pi=c[3],c[4];F_=np.array([math.sin(ya)*math.cos(pi),math.sin(pi),math.cos(ya)*math.cos(pi)]);R=np.array([math.cos(ya),0,-math.sin(ya)]);U=np.cross(F_,R);z=d@F_
    return (W/2+f*(d@R)/z,Hh/2-f*(d@U)/z,f/z) if z>.1 else None
def puff(im,x,y,r,k): # 一团赛璐珞烟尘：描边、亮面、暗面
    if r<2 or k<=0:return
    n=5;rr=np.random.default_rng(int(abs(x))%97);B=[(int(x+r*.75*math.cos(a)),int(y-r*.35*abs(math.sin(a))),max(1,int(r*q))) for a,q in zip(np.linspace(0,math.pi,n),rr.uniform(.36,.62,n))];o=im.copy()
    for d,cl in((3,(52,60,92)),(0,(150,190,224))):[cv2.circle(o,(a,b),q+d,cl,-1,cv2.LINE_AA) for a,b,q in B]
    [cv2.circle(o,(a-int(-q*.18),b-int(q*.22)),int(q*.72),(196,226,248),-1,cv2.LINE_AA) for a,b,q in B];cv2.addWeighted(o,k,im,1-k,0,im)
def rays(im,cx,cy,n,k,seed,col=(255,255,255),r0=.42):
    H_,W_=im.shape[:2];r=np.random.default_rng(seed);o=im.copy();R=math.hypot(W_,H_)
    for a in r.uniform(0,2*math.pi,n):
        q=r.uniform(r0,r0+.25)*W_*.62;w=r.uniform(.003,.012);P=np.array([[cx+math.cos(a)*q,cy+math.sin(a)*q],[cx+math.cos(a-w)*R,cy+math.sin(a-w)*R],[cx+math.cos(a+w)*R,cy+math.sin(a+w)*R]],np.int32);cv2.fillPoly(o,[P],col,cv2.LINE_AA)
    cv2.addWeighted(o,k,im,1-k,0,im)
import cut
DU=cut.DU
def fx(im,T,sc,u,c,f,info,W,Hh):
    k=W/1920
    if sc=='b' and u<.42:rays(im,W*.5,Hh*.52,90,.75*(1-u/.42),int(T*12.5),(235,245,255),.50)
    if sc=='d':
        if .26<=u<.34:im[:]=cv2.addWeighted(im,.35,np.full_like(im,255),.65,0)
        if .30<u<1.02:rays(im,W*.5,Hh*.5,120,.85,int(T*12.5),(250,252,255),.46)
    if sc=='e':
        x,y,z=info['p']
        for t0,n,sp in((.50,3,.5),(.94,7,1.)):
            v=u-t0
            if 0<v<.75:
                for i in range(n):
                    a=2*math.pi*i/n+.4;q=pj((x+math.sin(a)*(.18+.62*sp*out(v/.6)),y+.05+.10*v,z+math.cos(a)*(.12+.5*sp*out(v/.6))),c,f,W,Hh);q and puff(im,q[0],q[1],q[2]*.13*sp*(.6+v),.9*(1-v/.75)**.7)
        if 0.96<=u<1.04:rays(im,W*.5,Hh*.62,60,.6,7,(255,255,255),.4)
    if sc in 'fg':
        tt=u if sc=='f' else u+3.1;V=2.7
        for i in range(24): # 跑一步踢起一团沙
            ts=.62+i*.185;v=tt-ts
            if 0<v<.6:d=V*max(0,ts-.55-.15);x,z=X0+math.sin(-.25)*d,Z0+math.cos(-.25)*d;q=pj((x+.07*(-1)**i,H(x,z)+.05+.16*v,z-.25*v),c,f,W,Hh);q and puff(im,q[0],q[1],q[2]*.12*(.5+v*1.3),.85*(1-v/.6))
    wd=ez((T-16.6)/.7)*(T<18.9)
    if wd>0:
        o=im.copy();tt=int(T*12.5)/12.5
        for x,y,v in DU[:int(150*wd)]:a=((x+tt*v*1.9)%1.2-.1)*W;b=(y+.02*math.sin(tt*5+x*9))*Hh;l=(70+260*v)*k;cv2.line(o,(int(a),int(b)),(int(a-l),int(b+l*.10)),(200,228,248),1+int(v*2.6*k),cv2.LINE_AA)
        im=cv2.addWeighted(o,.65,im,.35,0)
    n=0
    if T<.55:n=1-out(T/.5)
    for a,b in BL:
        if a<=T<b:n=min(1,(T-a)/.12) if T<a+.12 else 1. if T<b-.24 else 1-out((T-b+.24)/.24)
    if 4.0<T<4.42:n=max(n,.25*(T-4)/.42)
    if 17.3<T<18.62:n=max(n,.12+.09*math.sin(T*26)+.10*(T-17.3))
    if W==1920:
        im=cut.lids(im,n)
        for a,b,s in SUB:
            if a<=T<b:im=cut.sub(im,s)
    return im
if __name__=='__main__':
    A=Ani()
    if sys.argv[1]=='seg':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];import subprocess
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o+'.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):t0=time.time();p.stdin.write(np.ascontiguousarray(A.frame(i/25)).tobytes());print(i,'%.1fs'%(time.time()-t0),flush=True)
        p.stdin.close();sys.exit(p.wait())
    I=[]
    for t in sys.argv[2:]:t0=time.time();I.append(cv2.resize(A.frame(float(t)),(640,360),interpolation=3));print(t,'%.1fs'%(time.time()-t0),flush=True)
    I+=[I[0]*0]*(-len(I)%3);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,92])
