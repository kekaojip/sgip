# 《觉醒开锁异能》前 20 秒。布景在 pian_kaisuo.py
#   python3 pian_20.py di A 宽 高 | f 起 止 步 宽 高 | fen 第几台 共几台 宽 高
import sys
_C=sys.argv[:];sys.argv=_C[:1]+['A','1920','1080','1']
import pian_kaisuo as M
from pian_kaisuo import *
from tie import font
sys.argv=_C
ss=lambda a,b,t:(lambda k:k*k*(3-2*k))(min(1,max(0,(t-a)/(b-a))))
WD=M.SH['A'][2:]
# 起 止 | 看哪儿 距离 俯角 偏角 视角 光圈 曝光
SH={'A':(0,86,*WD),'N':(86,192,(.42,2.20,-5.4),14.,.22,-.10,18.4,.07,1.32),'F':(192,228,(.78,2.44,-5.25),11.,.10,-.16,10.2,.04,1.34),'H':(228,389,*WD),'M':(389,480,(.72,1.95,-4.4),25.,.34,.06,16.6,.14,1.36)}
SA=[('开锁？我没看错吧？',9.85,520,545,620,640,40),('年级第一觉醒了开锁？',10.85,1420,530,1340,620,40),('还是全班唯一的 F 级',11.8,400,715,470,800,36),('江澈这运气，买彩票不得中五块？',12.75,1470,715,1500,800,36),('以前装得那么厉害',13.8,620,880,690,960,36),('结果以后只能蹲在马路边配钥匙',14.65,1400,880,1330,985,36)]
ZM=[('觉醒仪式上，所有人都盯着我。',.35,3.2),('结果，我觉醒出了全班唯一的 F 级异能——',4.5,6.9),('开锁。',6.9,7.95),('那年十八，站着如喽啰。',16.6,19.6)]
def gl(t): # 掌心白光多亮：涌出来、稳住、灭掉
    a=ss(4.45,4.8,t)*(1+.9*np.exp(-max(0,t-4.8)*2.6)*(t>4.8));return float(a*(1-ss(17.0,18.6,t))*(1+.05*np.sin(t*9)))
def xi(t):return .10+.05*np.sin(t*2.2) if t<4.4 else .10+.9*gl(t)
def proj(p,S,W,H):
    e,t,fv,*_=cam(S);F_=nz(t-e);R_=nz(np.cross(F_,[0,1,0]));U=np.cross(R_,F_);v=np.asarray(p,float)-e;s=H/2/np.tan(np.radians(fv/2))/(v@F_);return W/2+v@R_*s,H/2-v@U*s,s
def dyn(f):
    t=f/24;g=gl(t);x=xi(t);cc=min(1,.10+1.1*max(0,x-.1));mat('石光',c=(cc,cc,cc*1.05),e=(9*x*x*1.0,10*x*x,12*x*x));ren(f'{f:03d}',near=0)
    if g>.02:
        s=Scn(near=0);s.add('石光',lathe([(0,-.085),(.06,-.06),(.085,0),(.06,.06),(0,.085)],20),None,T(.44,2.10,-5.34)@Sc(min(1,g)));s.flush();sph_light((.46,2.16,-5.12),.05,(.92,.96,1.),300*g,0);sph_light((.1,3.1,-4.7),.10,(.86,.93,1.),260*g,0)
def scr(a,b):return 1-(1-a)*(1-np.clip(b,0,1))
pop=lambda k:1. if k>=1 else max(.3,k*(1.9-.9*k))
def bubble(im,txt,x,y,tx,ty,sz):
    k=2;W,H=im.size;m=int(sz*2.2);f=font(int(sz*k));w=f.getlength(txt)/k;pw,ph=sz*.50,sz*.34;b=[x-w/2-pw,y-sz*.6-ph,x+w/2+pw,y+sz*.6+ph];X0,Y0,X1,Y1=int(min(b[0],tx)-m),int(b[1]-m),int(max(b[2],tx)+m),int(max(b[3],ty)+m);I=Image.new('RGBA',((X1-X0)*k,(Y1-Y0)*k),(0,0,0,0));d=ImageDraw.Draw(I);lw=max(2,sz*.085);bx=min(max(tx,b[0]+sz*.8),b[2]-sz*.8);t=sz*.26;o=lambda u,v:((u-X0)*k,(v-Y0)*k)
    for q,c in((lw,'#1d1915'),(0,'#fbf7ea')):d.rounded_rectangle([*o(b[0]-q,b[1]-q),*o(b[2]+q,b[3]+q)],radius=(sz*.42+q)*k,fill=c);ty>b[3]+2 and d.polygon([o(bx-t-q,b[3]-2),o(bx+t+q,b[3]-2),o(tx,ty+q*2.2)],fill=c)
    d.text(o(x,y-sz*.04),txt,'#1a1613',font=f,anchor='mm');I=I.resize((X1-X0,Y1-Y0),Image.LANCZOS);im.paste(I,(X0,Y0),I)
def hou(f):
    """后贴：光晕、半空的字、气泡"""
    fn=f'{HERE}/zhen/{f:04d}.jpg';im=Image.open(fn).convert('RGB');W,H=im.size;u=H/1080;t=f/24;c=[k for k,v in SH.items() if v[0]<=f<v[1]][0];S=SH[c];g=gl(t);a=np.asarray(im,np.float32)/255
    if g>.01:
        hx,hy,s=proj((.44,2.10,-5.34),S,W,H);z=min(s/84.,2.6);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r_=np.hypot(xx-hx,yy-hy)/z;G=.95*np.exp(-(r_/17)**2)+.42*np.exp(-r_/42)+.15*np.exp(-r_/150);up=np.clip((hy-yy)/z/250,0,1);bm=np.exp(-((xx-hx)/z/(7+26*up))**2)*(yy<hy)*(1-up)**1.1*.62
        fl=.5*np.exp(-((t-4.72)/.16)**2);a=scr(a,((G*min(g,1.5)+bm*min(g,1.3))+fl)[...,None]*np.array([.93,.97,1.],np.float32))
    k=ss(6.9,7.15,t)*(1-ss(17.3,18.5,t))
    if k>.01:
        if c=='N':tx,ty,_=proj((.42,3.36,-5.2),S,W,H);sz=104*u
        elif c=='F':tx,ty,_=proj((.78,3.16,-5.2),S,W,H);sz=150*u
        elif c=='M':tx,ty,_=proj((.30,3.35,-5.2),S,W,H);sz=82*u
        else:tx,ty,sz=proj((.1,2.95,-5.2),S,W,H)[0],252*u,56*u
        sz*=pop((t-6.9)/.22);T_=Image.new('L',(W,H),0);ImageDraw.Draw(T_).text((tx,ty),'【F 级：开锁】',255,font=font(int(sz)),anchor='mm');m=np.asarray(T_,np.float32)/255;q=sz/56;dk=cv2.GaussianBlur(m,(0,0),12*q);a=a*(1-np.clip(dk*1.1,0,.65)*k)[...,None];a=scr(a,k*(cv2.GaussianBlur(m,(0,0),16*q)*.75+cv2.GaussianBlur(m,(0,0),5*q)*.5)[...,None]*np.array([.55,.78,1.],np.float32));m=m*k;a=a*(1-m[...,None])+m[...,None]
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    for txt,t0,t1 in ZM:   # 旁白字幕
        if t0<=t<t1:k=min(1,(t-t0)/.12,(t1-t)/.12);d=ImageDraw.Draw(im);ff=font(int(50*u),'serif');y=(1002 if c!='H' else 1010)*u;I=Image.new('L',(W,H),0);ImageDraw.Draw(I).text((W/2,y),txt,255,font=ff,anchor='mm',stroke_width=int(5*u));q=np.asarray(cv2.GaussianBlur(np.asarray(I),(0,0),3*u),np.float32)/255;a=np.asarray(im,np.float32)*(1-.85*k*np.clip(q*1.5,0,1))[...,None];im=Image.fromarray(a.astype(np.uint8));I=Image.new('L',(W,H),0);ImageDraw.Draw(I).text((W/2,y),txt,int(255*k),font=ff,anchor='mm');im.paste(Image.new('RGB',(W,H),'#fffdf6'),(0,0),I)
    if c=='H':
        hd=[proj(p+[0,.32,0],S,W,H)[:2] for p in np.load(f'{HERE}/dong/f{f:03d}.npz')['head.m'][2:,:3,3]];h0=[proj(p+[0,.32,0],S,W,H)[:2] for p in np.load(f'{HERE}/dong/f388.npz')['head.m'][2:,:3,3]]
        for txt,t0,x,y,ax,ay,sz in SA:
            if t<t0:continue
            j=int(np.argmin([np.hypot(p[0]-ax*u,p[1]-ay*u) for p in h0]));bubble(im,txt,x*u,y*u,*hd[j],sz*u*pop((t-t0)/.18))
    if c=='M':
        e=ss(16.3,18.6,t);P_=[(330,300),(1590,300),(300,560),(1620,560),(420,830),(1480,830)]   # 一句句话从四周往他身上挤
        for i,(txt,*_) in enumerate(SA):x,y=P_[i];x+=(960-x)*.17*e;y+=(520-y)*.06*e;bubble(im,txt,x*u,y*u,x*u,0,(40-3*(i==3)-2*(i==5))*u)
    im.save(fn,quality=96,subsampling=0)
def scene():
    RN.STY=SE['sty'];RN.HUAN=0;begin();L.grime(C.c_float(.9));M.sph_light_old=None;scA();L.neeall(1);print(L.build(),flush=True);L.freeze();L.lrr(1.5)
def zou(F_,W,H,spp=5):
    F_=[f for f in F_ if not os.path.exists(f'{HERE}/zhen/{f:04d}.ok')];
    if not F_:return
    scene()
    for f in F_:
        t0=time.time();c=[k for k,v in SH.items() if v[0]<=f<v[1]][0];S=SH[c];px=1.65*H/(2*S[3]*np.tan(np.radians(S[6]/2)));x=kuai.quan(S,lambda:dyn(f),W,H,spp,mb=4,fine=float(np.clip(318/px,.6,2.4 if px<130 else 1.6)));kuai2.cun(f,x,S[-1],diao=True);hou(f);open(f'{HERE}/zhen/{f:04d}.ok','w').close();print(f'帧 {f} {time.time()-t0:.1f}秒',flush=True)
if __name__=='__main__':
    A=sys.argv;W,H=map(int,A[-2:])
    if A[1]=='di':begin()
    elif A[1]=='fen':zou(range(480)[int(A[2])::int(A[3])],W,H)
    else:zou(range(*map(int,A[2:5])),W,H)
