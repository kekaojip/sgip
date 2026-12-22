# -*- coding: utf-8 -*-
"""视角测试：第一视角(两只圆手)、第三人称、小人仰拍，按剧情切。python3 pov.py at 图.jpg 比例 秒… | python3 pov.py 起 止 名.mp4"""
import sys,subprocess
from pup import *
import sea,hands
from sea import *
from sea import _pj
from isle import pyramid,boxes
from PIL import Image,ImageDraw,ImageFont
ez=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)))
C_=people.CAST
C_['ni']=dict(cloth='#3c7a82',light='#6fa9ad',belt='#e6bf62',hair='#33302f',tie='#e6bf62')
for n,c,l,b in(('a1','#b5654a','#dc9a78','#5a4a3c'),('a2','#6f8f5c','#a5bd8c','#7a4f34'),('a3','#7a6a9a','#aca0c4','#4a3f58'),('a4','#c7993f','#e6c682','#7a4a2c'),('a5','#8c8478','#beb6a6','#4f4840')):C_[n]=dict(cloth=c,light=l,belt=b,hair='#4a3a32',tie=b)
VP=np.array([-.75,-8.7]);SZ=.125      # 小城在哪；小人是你的八分之一高
SH=[('A',0,3.8),('B',3.8,7.0),('C',7.0,10.6),('D',10.6,14.2),('E',14.2,19.0)];T_=19.0
CUE=[(.9,3.5,'你一睁眼，发现手变圆了'),(4.1,6.8,'四周一个人没有，你就沿着海边瞎走'),(7.7,10.2,'走着走着，差点踩到点东西'),(11.2,14.0,'底下的小人抬头一看，天上蹲着个你'),(14.7,16.7,'一下子全跑光了'),(16.9,18.9,'就剩这个，腿软了没跑动')]
def tr(keys,f=2.2,z=.6,r=-.3,T=6.,fps=25,sub=8): # 一条弹簧轨道
    dt=1/(fps*sub);k1=z/(math.pi*f);k2=max(1/(2*math.pi*f)**2,1.1*(dt*dt/4+dt*k1/2));k3=r*z/(2*math.pi*f);y=np.array(keys[0][1],float);yd=y*0;xs=y.copy();xp=y.copy();tg=y.copy();j=0;O=[]
    for i in range(int(T/dt)+1):
        while j<len(keys) and keys[j][0]<=i*dt+1e-9:tg=np.array(keys[j][1],float);j+=1
        xs+=(tg-xs)*min(1,dt*40);xd=(xs-xp)/dt;xp=xs.copy();y=y+dt*yd;yd=yd+dt*(xs+k3*xd-y-k1*yd)/k2
        if i%sub==0:O.append(y.copy())
    return lambda t:O[min(len(O)-1,max(0,int(round(t*fps))))]
# ---- 手的轨道：x y(1920x1080) 掌半径 转角 ----
AR=tr([(0,(1290,1500,215,.10)),(.75,(1290,640,215,.06)),(2.0,(1270,600,225,-.02)),(3.15,(1640,1560,215,.35))],1.7,.62,-.2)
AL=tr([(0,(630,1500,215,-.10)),(.85,(630,650,215,-.06)),(2.05,(655,612,225,.02)),(3.22,(280,1560,215,-.35))],1.6,.62,-.2)
AC=tr([(0,(1,)),(1.45,(0,)),(2.15,(.85,)),(2.5,(0,)),(3.1,(.5,))],3.2,.5,-.25);AC2=tr([(0,(1,)),(1.55,(0,)),(2.28,(.85,)),(2.62,(0,)),(3.2,(.5,))],3.,.5,-.25)
ER=tr([(0,(1700,1500,300,-.35)),(.12,(1400,900,290,-.42)),(1.15,(1700,1600,300,-.3))],1.7,.68,-.25)
EF=tr([(0,(900,900,-.05)),(2.45,(660,520,-.10)),(3.05,(552,420,-.14))],1.6,.72,-.2)
def lids(im,e): # 眼皮
    if e>=.995:return im
    h,w=im.shape[:2];y,x=np.mgrid[0:h,0:w].astype(F);x=(x/w-.5)*2;y=(y/h-.5)*2;m=sm(0,.10+.10*e,e*1.75*(1-.32*x*x)-np.abs(y+.04));return (im*m[...,None]).astype(np.uint8)
_tx={}
def cue(im,t):
    for a,b,s in CUE:
        if a<=t<b:
            if s not in _tx:
                o=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(o);f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',60,index=2);w=d.textlength(s,font=f);d.rounded_rectangle([960-w/2-22,955,960+w/2+22,1040],14,fill=(24,28,28,140));d.text((960-w/2,951),s,font=f,fill='white',stroke_width=3,stroke_fill=(20,20,20,255));_tx[s]=np.array(o).astype(F)
            q=_tx[s];h,w=im.shape[:2];q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA) if w!=1920 else q;k=q[...,3:]/255*min(1,(t-a)/.12,(b-t)/.12);return (im*(1-k)+q[...,2::-1]*k+.5).astype(np.uint8)
    return im
# ---- 角色 ----
BW=1.45
NB=Actor('ni',[(0,dict(psi=14,sm=.3)),(.5,dict(psi=-8,lx=-1)),(1.25,dict(psi=30,lx=2,pitch=.25)),(2.2,dict(psi=16,lx=0,tilt=.06)),(2.7,dict(psi=22,pitch=-.6))],4.,lambda t:(BW*t,0.),lambda t:(BW*t,.62))
ND=Actor('ni',[(0,dict(kn=1.,psi=0,pitch=-.9,lean=.10,bend=10,es=1.,sm=.2,aR=-.5,aL=.2,eR=-.6,eL=-.5,ly=2.5)),(1.1,dict(tilt=.16)),(1.7,dict(es=1.12,br=.5,mo=.3,sm=.3,tilt=-.08)),(2.3,dict(mo=0,sm=1.,mw=1.2,br=0,es=1,aR=-1.25,eR=-.5,lean=.18)),(2.9,dict(tilt=.10,eo=0)),(3.02,dict(eo=1))],4.,lambda t:(0.,0.))
P_=[('a4',-.36,-.12,30,0),('a1',-.17,-.26,20,0),('a2',.06,-.28,-20,1),('a3',.38,-.14,-30,1),('a5',.22,-.02,0,0)]    # 五个小人：谁、位置、脸朝向、画的时候翻不翻
def shock(d):return [(d,dict(psi=0,pitch=.9,br=.4,ly=-1.5)),(d+.22,dict(hy=14,sq=.92,es=1.32,mo=.25,mw=.6,sm=-.5)),(d+.36,dict(hy=-3,sq=1.1,aR=-2.4,aL=2.2,mo=.8,mw=.85)),(d+.72,dict(hy=10,sq=.93)),(d+.86,dict(hy=0,sq=1.,aR=-.8,aL=.6,eR=-1.,eL=-.8))]
def hop(d,h):return lambda t:(0.,h*4*((t-d)/.34)*(1-(t-d)/.34) if 0<t-d<.34 else 0.)
FD=[Actor(w,[(0,dict(psi=p,sm=.6))]+shock(.75+.16*i),4.2,hop(.75+.16*i+.38,.28)) for i,(w,x,z,p,f) in enumerate(P_)]
FC=[Actor(w,[(0,dict(psi=p,sm=.8)),(.9+.3*i,dict(psi=-p*.8,aR=-1.1,eR=-.8)),(1.8+.2*i,dict(psi=p,aR=.1,tilt=.1))],4.2,lambda t:(0.,0.)) for i,(w,x,z,p,f) in enumerate(P_)]
RT=[.45,.60,None,.52,.68]   # 第五镜几时撒腿跑；第三个(a2)没跑
def runp(i):
    s=RT[i];V=2.6;return (lambda t:(V*max(0,t-s-.16),0.)),(lambda t:(V*max(0,t-s-.16),ez((t-s-.10)/.15)))
FE=[]
for i,(w,x,z,p,f) in enumerate(P_):
    if RT[i] is None:
        FE.append(Actor(w,[(0,dict(psi=0,pitch=.8,es=1.3,mo=.5,mw=.7,br=.5,aR=-.8,aL=.5)),(.5,dict(psi=-30,lx=-2)),(.8,dict(psi=28,lx=2)),(1.05,dict(psi=0,lx=0,hy=16,sq=.95,mo=.2,sm=-1,br=.9,ba=0,aR=-1.2,aL=-1.0,eR=-1.4,eL=-1.4,es=1.22))]+[(1.2+.09*k,dict(hx=1.7*(-1)**k,tilt=.05*(-1)**k)) for k in range(13)]+[(2.5,dict(hx=0,tilt=0,eo=.0,hy=17)),(2.95,dict(eo=.55,es=1.,psi=22,sm=-.4)),(3.2,dict(eo=1.,hy=4,aR=-.4,aL=.1,eR=-.5,eL=-.4,mo=0,sm=0,br=.4,tilt=.12)),(3.55,dict(aR=-1.62,eR=-.15,lean=.14,hy=2,psi=24)),(3.95,dict(aR=-1.25)),(4.1,dict(aR=-1.62)),(4.25,dict(eo=-1.,sm=1.,mo=.5,mw=1.2,br=0,tilt=-.08,sq=1.05)),(4.5,dict(sq=1.))],5.2,lambda t:(0.,0.)))
    else:
        a,b=runp(i);s=RT[i];FE.append(Actor(w,[(0,dict(psi=0,pitch=.8,es=1.3,mo=.6,mw=.8,br=.5,aR=-.8,aL=.5)),(s,dict(hy=12,sq=.92,psi=30,pitch=0,lean=-.1)),(s+.16,dict(hy=0,sq=1.,lean=.12,aR=0,aL=0,mo=.9))],5.2,a,b))
def tiny(A,i,t,dx=0.,flip=None):
    w,x,z,p,f=P_[i];s=A.at(t);fl=f if flip is None else flip;return dict(kind='x',o={},xz=(VP[0]+x+dx,VP[1]+z),flip=fl,up=s['up']*SZ*2.2,size=SZ,img=draw(s,w,sc=1.6),head=head_px(s,1.6))
def me(s,x,z,flip=0):return dict(kind='x',o={},xz=(x,z),flip=flip,up=s['up'],size=1.,img=draw(s,'ni',sc=3.2 if flip>=0 else 1.),head=head_px(s,3.2))
STAND=Actor('ni',[(0,dict(psi=0))],1.,lambda t:(0.,0.)).at(.9);KNEEL=ND.at(.5)
def selfcard(c,s): # 自己的影子：立牌放在镜头背后，画面里看不见，影子照样落下来
    return dict(kind='x',o={},xz=(c[0]-math.sin(c[3])*.22,c[2]-math.cos(c[3])*.22),flip=0,up=0.,size=1.,img=draw(s,'ni',sc=1.),head=None)
def lk(p,q):d=np.array(q,float)-p;return [*map(float,p),math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))]
gv=lambda:H(*VP)
def village(S): # 脚边的小城：一座神殿、一圈石屋，周围的大石子清掉
    S.raw=list(S.fix);keep=[]
    for f in S.fix:
        x,z=f[1][0,3],f[1][2,3];r=math.hypot(x-VP[0],z-VP[1]-.35)
        if f[0]>=2 and r<1.25 or (math.hypot(x+1.5,z+13)<1.4 and f[0]>=2 and abs(f[1][0,0])>.09):continue
        keep.append(f)
    S.raw=list(keep);S.fix=keep;S.fix.append((add(pyramid(),27),xf((VP[0]+.05,H(VP[0],VP[1]+1.75)-.03,VP[1]+1.75),-.12,.0165),(1,1,1)));R=np.random.default_rng(8);hs=[add(boxes([((0,.9,0),(1.5,1.5,1.2)),((0,2.5,0),(1.65,.14,1.35)),((-.5,.8,-1.21),(.35,.9,.03))],c),27) for c in((.60,.53,.43),(.52,.455,.375))]
    for k in range(26):
        a=R.uniform(-1.9,1.9);q=R.uniform(.62,1.35);x,z=VP[0]+math.sin(a)*q*1.05,VP[1]+1.0+math.cos(a)*q*.8
        if abs(x-VP[0])<.62 and z<VP[1]+1.3:continue
        S.fix.append((hs[R.integers(2)],xf((x,H(x,z)-.006,z),R.normal(0,.25),R.uniform(.052,.075)),(1,1,1)))
    S.city=S.fix
def bgblur(im,s):
    if s<.4:return im
    h,w=im.shape[:2];return cv2.resize(cv2.GaussianBlur(cv2.resize(im,(w//2,h//2),interpolation=cv2.INTER_AREA),(0,0),s*w/3840),(w,h),interpolation=cv2.INTER_LINEAR)
def frame(S,T,W=1920):
    n,a,b=next((q for q in SH if q[1]<=T<q[2]),SH[-1]);t=T-a;k=W/1920;ex=10 if W>1300 else 5;sea._rl.clear();S.fix=S.raw if n in 'AB' else S.city
    PH=lambda im,q,v,sh=None:hands.paste(im,q,v[0]*k,v[1]*k,v[2]*k,v[3],sh)
    if n=='A':
        p=np.array([-1.55,H(-1.55,-18.6)+1.36,-18.6]);c=lk(p,p+[.13,-.10,1.]);f=1080.;im=real(S,T,c,f,[selfcard(c,STAND)],W,ex,'A')
        u=ez((t-.9)/.5)*(1-ez((t-2.9)/.5));im=bgblur(im,9*u);r,l=AR(t),AL(t);ca,cb=AC(t)[0],AC2(t)[0];cu=[min(1.,max(0,ca+.10*math.sin(t*5+i*.9)*(1-ca))) for i in range(4)];cv=[min(1.,max(0,cb+.10*math.sin(t*5+i*.9+1)*(1-cb))) for i in range(4)]
        im=PH(im,hands.hand(cv,max(0,min(1,cb)),l[3],-1,1),l);im=PH(im,hands.hand(cu,max(0,min(1,ca)),r[3],1,1),r)
        e=.62*ez((t-.25)/.35)-.55*ez((t-.72)/.16)+.93*ez((t-.92)/.38);im=lids(im,max(0.,e))
    elif n=='B':
        s=NB.at(t);x=-3.2+s['X']*.96;z=-12.2;cx=x+.75-.5*ez(t/3.2);p=np.array([cx,H(-1.2,-17.)+.95,-17.6]);c=lk(p,[cx+.25,p[1]+.42,-10.]);f=1230.;im=real(S,T,c,f,[me(s,x,z)],W,ex)
    elif n=='C':
        q=ez(t/2.35);st=1-ez((t-2.0)/.5);ph=t*2*math.pi*1.9;z=-14.5+4.0*(t/2.35 if t<2 else 2/2.35+(1-2/2.35)*(1-(1-min(1,(t-2)/.6))**2));x=-1.35+.55*ez(t/2.6);cr=ez((t-2.35)/.75);h=1.36-.62*cr-.04*math.sin(math.pi*min(1,max(0,(t-3.02)/.3)))
        p=np.array([x+.018*math.sin(ph/2)*st,H(x,z)+h+.032*abs(math.sin(ph/2))*st,z]);L=ez((t-1.05)/.55);tg=np.array([p[0]+.55,p[1]+1.62,p[2]+4])*(1-L)+np.array([VP[0],gv()+.20,VP[1]+.35])*L;c=lk(p,tg);f=1080.+80*cr;im=real(S,T,c,f,[selfcard(c,STAND)]+([tiny(FC[i],i,t) for i in range(5)] if 1 else []),W,ex)
        sw=math.sin(ph/2);g=st*(1-ez((t-2.1)/.4));dn=1-g
        for sd,v in((1,sw),(-1,-sw)):u=(1520+60*v if sd>0 else 400+60*v,1120-150*v+520*dn,205,(-.42+.10*v)*sd);im=PH(im,hands.hand((.62,.66,.68,.72),.55,u[3],-sd,0),u)
    elif n=='D':
        s=ND.at(t);u=ez((t-.35)/1.35);g=gv();p=np.array([VP[0]+.10,g+.10,VP[1]+.66-.08*ez(t/3.6)]);tg=np.array([VP[0]+.0,g+.14+.50*u,VP[1]-1.10]);c=lk(p,tg);f=1060.;ym=VP[1]-1.12
        im=real(S,T,c,f,[me(s,VP[0]+.02,ym)]+[tiny(FD[i],i,t,flip=0) for i in range(5)],W,ex)
    else:
        u=ez((t-1.55)/.75);x=-.80+.02*u;z=-10.45+.72*u;p=np.array([x,H(x,z)+.74-.36*u,z]);gx,gz=VP[0]+P_[2][1],VP[1]+P_[2][2];c=lk(p,np.array([VP[0]+.02,gv()+.17,VP[1]+.2])*(1-u)+np.array([gx+.05,H(gx,gz)+.10,gz])*u);f=1180.+260*u;L=[selfcard(c,KNEEL)]
        for i in range(5):
            s=FE[i].at(t);d=1 if P_[i][1]>.1 else -1
            if RT[i] is None or s['X']*SZ*3.2<1.9:L.append(tiny(FE[i],i,t,dx=0 if RT[i] is None else d*s['X']*SZ*3.2,flip=0 if RT[i] is None else (0 if d>0 else 1)))
        im=real(S,T,c,f,L,W,ex,'E1' if u<=0 else 'E2' if u>=1 else None)
        if t<2.0:v=ER(t);im=PH(im,hands.hand((.35,.28,.22,.18),.3,v[3],-1,0),v,(-70*k,46*k,16*k,.5))
        if t>2.2: # 伸一根手指，指尖停在小人手边
            g=_pj([[gx,H(gx,gz)+.095,gz]],c,f*k,W,W*9//16)[0]/k;q=EF(t);an=q[2];im=PH(im,hands.hand((1,1,.95,-1.0),.95,an,-1,0),(g[0]+q[0],g[1]+q[1],300,an),(-60*k,40*k,14*k,.5))
    return cue(im,T)
if __name__=='__main__':
    S=Isle(0);village(S)
    if sys.argv[1]=='at':
        W=int(1920*float(sys.argv[3]))//2*2;I=[frame(S,float(t),W) for t in sys.argv[4:]];w=3;I+=[I[0]*0]*(-len(I)%w);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+w]) for i in range(0,len(I),w)]),[1,92])
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(S,i/25).tobytes())
        p.stdin.close();assert p.wait()==0
