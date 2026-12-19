# 样片：少年走来，回头等貂，两个一起亮招。8 秒 200 帧。新片照这个写：path/act 写人，pet 写宠物，cam 写镜头，after 写特效
from actor import *;from actor import _inst;from desert import *;import desert as ds
from fx import Glow,speedlines,proj
FPS=25;DUR=8.;ez=lambda x:(lambda q:q*q*q*(q*(q*6-15)+10))(min(1.,max(0.,x)))
def spr(t,a,d,ov=5.5):u=(t-a)/d;return 0. if u<=0 else 1-math.exp(-5.*u)*math.cos(ov*u)   # 到位时冲过头一点再回来
def ant(t,a,d=.22,k=.18):u=(t-a)/d;return -k*math.sin(math.pi*u) if 0<u<1 else 0.          # 起手前先反着收一下
def key(t,K): # 关键点 [(秒,值)] 之间平滑过去
    for(a,x),(b,y) in zip(K,K[1:]):
        if t<b:return x+(y-x)*ez((t-a)/(b-a)) if t>a else x
    return K[-1][1]
blink=lambda t,T:max([0.]+[max(0.,1-abs(t-b)/.085) for b in T])
WIND=lambda t:np.array([-.30-.18*math.sin(t*.9+.5),.0,.12])
# 走：按走过的路程算步子，脚踩住不滑
STEP=.31;V=.80;STOP=2.75;YAW=math.pi-.40+.42
def dist(t):b=STOP;a=b-.5;return V*t if t<a else V*a+V*((min(t,b)-a)-(min(t,b)-a)**2/(2*(b-a)))
END=np.array([.063,5.56]);DIR=np.array([math.sin(YAW),math.cos(YAW)]);LEN=dist(9)
def feet(d,wk,stance=.0): # 左右脚 (x,y,z,俯)
    o=[]
    for b in(0,1):
        u=(d/(2*STEP)+b*.5)%1;a=STEP*wk
        if u<.5:z=a*(1-4*u)/1;y=0;p=-16*wk*max(0,1-u/.10)+26*wk*max(0,(u-.36)/.14)**1.5
        else:h=(u-.5)*2;z=-a*math.cos(math.pi*h);y=.075*wk*math.sin(math.pi*h)**1.2;p=wk*(26*(1-h)**2-16*h**2+22*math.sin(math.pi*h)*(1-h))
        o.append([0,y,z*.5*1.0,p])
    return o
def act(t):
    d=dist(t);v=max(0,(dist(t+.02)-dist(t-.02))/.04);wk=min(1.,v/.6);ph=math.pi*d/STEP;c=math.cos(ph);fR,fL=feet(d,wk)
    lb=ez((t-3.05)/.40)*(1-ez((t-4.75)/.40));he=ez((t-2.95)/.32)*(1-ez((t-4.65)/.34));a=5.35;st=ez((t-a)/.30);j=spr(t,a+.22,.40)+ant(t,a,.24);br=math.sin(t*2.1)*(1-wk)
    x,z=END-DIR*(LEN-d);w=WIND(t)*(1+1.6*st);cy,sy=math.cos(YAW),math.sin(YAW);toL=lambda q:np.array([q[0]*cy-q[2]*sy,q[1],q[0]*sy+q[2]*cy])
    o=dict(wind=toL(w)+[0,0,-.55*wk],hipy=(.016*math.cos(2*ph)-.014)*wk-.055*st+.003*br,hiproll=2.5*math.sin(ph)*wk,hipyaw=6*c*wk,twist=-11*c*wk+15*lb+18*st*j,lean=5*wk+1.0*br+6*st,headyaw=5*c*wk+22*he-16*st*j,headup=-2*wk+1.5*math.cos(2*ph+.6)*wk-9*he+3*st,tilt=6*he*math.sin((t-3.2)*3)*.6,
        pony=(6*math.sin(ph-.9)*wk+14*(spr(t,3.05,.5)-spr(t,4.7,.5)),8*math.cos(2*ph-.8)*wk+10*(spr(t,STOP-.1,.5)-1)*(t>STOP-.1)*0),shrug=.12*br)
    sR,sL=-c*wk,c*wk
    o['armR']=(4+30*sR+86*j-0*st,14+10*j,18+14*wk+10*max(0,sR)*wk+12*j,0);o['armL']=(4+30*sL+10*lb-18*st,14+26*st,18+14*wk+10*max(0,sL)*wk+78*st,55*st)
    fR[0]+=.045*st;fR[2]+=.11*st;fL[0]-=.05*st;fL[2]-=.10*st;hop=math.sin(math.pi*min(1,max(0,(t-a)/.30)));fR[1]+=.04*hop;o.update(footR=tuple(fR),footL=tuple(fL))
    o['handR']='relax' if t<a+.16 else 'jue';o['handL']='relax' if t<a+.10 else 'fist'
    o['mood']='calm' if t<4.0 else 'happy' if t<4.85 else 'calm' if t<a+.1 else 'angry';o['blink']=blink(t,(1.2,3.06,4.0,4.86,a+.1));o['look']=(.5*he,-.5*he)
    return o,x,z,YAW
# 貂：小跑，晚到一点，停在他右手边
PEND=END+np.array([-.60,-.16]);P0=np.array([END[0]+1.35,END[1]+3.35]);PM=np.array([END[0]-.75,END[1]+1.0]);PT=(.1,4.15)
def ppath(u):return (1-u)**2*P0+2*u*(1-u)*PM+u*u*PEND
_u=np.linspace(0,1,200);_p=np.array([ppath(a) for a in _u]);_s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_p,axis=0),axis=1))]
def pd_(t):T=PT[1]-PT[0];q=min(1,max(0,(t-PT[0])/T));r=.16;return _s[-1]*((q/(1-r/2)) if q<1-r else (1-r+(q-1+r)-(q-1+r)**2/(2*r))/(1-r/2))
def pet(t):
    d=pd_(t);v=max(0,(pd_(t+.02)-pd_(t-.02))/.04);wk=min(1,v/.7);u=float(np.interp(d,_s,_u));P=ppath(u);Q=ppath(min(1,u+.02))-ppath(min(1,u+.02)-.02);yaw=math.atan2(Q[0],Q[1]);face=math.pi-.40-.80;k=ez((t-3.95)/.5);dy=(face-yaw+math.pi)%(2*math.pi)-math.pi;yaw+=dy*k
    C=.40;ph=2*math.pi*d/C;L=[]
    for i,f in enumerate((0,.5,.5,0)): # 小跑：对角的腿一起动
        q=(d/C+f)%1;a=.10*wk;L.append((a*(1-4*q),0) if q<.5 else(-a*math.cos(math.pi*(q-.5)*2),.045*wk*math.sin(math.pi*(q-.5)*2)))
    up=ez((t-4.05)/.35)*(1-ez((t-4.9)/.35));st=ez((t-5.45)/.22);j=spr(t,5.5,.45)
    if k>0 and k<1:L=[(a,b+.02*abs(math.sin(k*9+i%3))) for i,(a,b) in enumerate(L)]
    o=dict(legs=tuple((a+(.035 if i<2 else -.03)*st,b) for i,(a,b) in enumerate(L)),bob=.014*abs(math.sin(ph))*wk-.028*st+.002*math.sin(t*3),pitch=3*math.cos(ph*2)*wk-10*st,roll=2*math.sin(ph)*wk,bend=10*math.sin(ph)*wk*.4,headyaw=-4*math.sin(ph)*wk+34*up+30*k*(1-up)*(1-.2*st),headup=2*wk+24*up+10*st,tilt=10*up*math.sin((t-4)*4),tail=(7*math.sin(ph-.8)*wk+7*math.sin(t*9)*up,6*math.sin(ph*2)*wk+34*j),mood='happy' if 4.2<t<4.95 else 'calm',blink=blink(t,(1.9,4.15,4.97,6.6)))
    return o,P[0],P[1],yaw,L
def prints(t):
    o=[];D_=dist(t)
    for i in range(-6,30):
        d=i*STEP
        if d>D_-STEP*.4:break
        p=END-DIR*(LEN-d-STEP*.0);sd=1 if i%2==0 else -1;o.append((p[0]+DIR[1]*sd*.075,p[1]-DIR[0]*sd*.075,DIR[0],DIR[1]))
    return np.array(o or [(99,99,0,1)],F)
def cam(t):
    k=ez(t/3.4);k2=ez((t-5.1)/.9);M=np.array([END[0],H(*END),END[1]])+[-.20,0,0];ya=-.40+.16*(1-k)-.03*k2-.004*max(0,t-6);dist_=5.0-1.15*k-.55*k2-.03*max(0,t-6);c=M-np.array([math.sin(ya),0,math.cos(ya)])*dist_;hg=.75-.35*k2;foc=1750;cy=.88+.06*k2;c[1]+=hg
    return np.array([c[0],c[1],c[2],ya+.03*(1-k),math.atan2(-hg,dist_)-math.atan((.5-cy)*1080/foc)],F),foc
class Stage:
    def __init__(s):s.S=build();s.p=Person();s.q=Ferret()
    def world(s,t):
        L=[];S=s.S;g=.75+.35*math.sin(t*.8+.6)
        for m,M,tn,sw in S.st:
            if sw:x,z=M[0,3],M[2,3];w=sw*(.16*g+.10*math.sin(t*2.6-x*.5-z*.2)*g+.04*math.sin(t*6.1-x*2.1+z));M=M.copy();M[0,1]+=w*M[1,1];M[2,1]+=.3*w*M[1,1]
            L.append((m,M,tn,0))
        ds.add(banner(t),2,S.ban);L.append((S.ban,S.swM,(1,1,1),0))
        for i,b in enumerate(S.birds):a=t*.16+i*.55+.3*math.sin(i*5);r=46+9*(i%3);ds.add(bird(t,i*1.7),0,b);L.append((b,xf((-70+math.cos(a)*r,118+9*math.sin(i*2.4)+3*math.sin(t*.6+i),455+math.sin(a)*r),-a,1.5),(1,1,1),0))
        return L
    def frame(s,t,W=1920,Hh=1080,extra=16):
        o,x,z,yaw=act(t);g0=H(x,z);c_,s_=math.cos(yaw),math.sin(yaw)
        for k in('footR','footL'): # 脚跟着坡走
            f=list(o[k]);sx=(.092 if k[-1]=='R' else -.092)+f[0];f[1]+=H(x+sx*c_+f[2]*s_,z-sx*s_+f[2]*c_)-g0;o[k]=tuple(f)
        M=xf((x,g0-.012,z),yaw);s.p.pose(o,t);q,px,pz,pyaw,_=pet(t);s.q.pose(q,t);gp=H(px,pz);M2=xf((px,gp-.008,pz),pyaw)
        L=s.world(t)+s.p.inst(M)+s.q.inst(M2);inst(None,L);c,foc=cam(t);st=prints(t);im=np.zeros((Hh,W,3),F);mp=np.array([x,0,z],F)
        lib.render(W,Hh,fp(c),ct.c_float(foc*W/1920),ct.c_float(t),len(st),fp(st),fp(mp),extra,ct.c_float(.04),fp(im));im=post(im);return s.after(im,t,c,foc,M,M2)
    def after(s,im,t,c,foc,M,M2):
        a=5.75
        if t<a:return im
        G=Glow(im,c,foc);TE=(.35,.95,.85);GO=(1.,.80,.35);w=lambda M,P:np.atleast_2d(P)@np.asarray(M)[:,:3].T+np.asarray(M)[:,3];u=t-a;on=ez(u/.35);pul=.75+.25*math.sin(t*9)
        b=w(M2,s.q.last['blade']);G.line(b,.016,TE,.75*on*pul);G.dot(b[-1:],.03,TE,.6*on*pul)
        tip=w(M,s.p.last['tip']['R']);G.dot(tip,.014+.03*math.exp(-u*6),GO,on)
        cen=np.array([M2[0,3],M2[1,3],M2[2,3]])
        for k,d in((0,0),(1,.22)):
            v=u-d
            if 0<v<.9:G.ring(cen,.15+1.35*(1-(1-v/.9)**3),.020*(1-v/.9)+.004,TE,(1-v/.9)**1.2,lambda X,Z:hgt(X.astype(F),Z.astype(F)))
        G.motes(cen,.55,1.0,34,t,TE,3,.9*on);im=G.put(1.)
        return speedlines(im,im.shape[1]*.5,im.shape[0]*.56,.42*(1-u/.28),int(t*25)) if u<.28 else im
if __name__=='__main__':
    sc=float(sys.argv[1]);W=int(1920*sc)//2*2;Hh=int(1080*sc)//2*2;S=Stage();I=[]
    for a in sys.argv[3:]:t0=time.time();I.append(S.frame(float(a),W,Hh,16 if sc>.7 else 5));print(a,'%.1fs'%(time.time()-t0),flush=True)
    n=1 if len(I)<3 else 3 if sc>.3 else 4;I+=[I[-1]*0]*(-len(I)%n);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,93])
