# 样图后贴：白光、悬浮字、气泡
import sys
sys.argv=sys.argv[:1]+['A','1920','1080','1']
import pian_kaisuo as M
from pian_kaisuo import *
from tie import font
W,H=1920,1080
def proj(p,k):
    e,t,fv,*_=cam(M.SH[k]);F_=nz(t-e);R_=nz(np.cross(F_,[0,1,0]));U=np.cross(R_,F_);v=np.asarray(p,float)-e;s=H/2/np.tan(np.radians(fv/2))/(v@F_);return W/2+v@R_*s,H/2-v@U*s
def heads(f):d=np.load(f'{HERE}/dong/f{f:03d}.npz');return d['head.m'][:,:3,3]
def bubble(im,txt,x,y,tx,ty,sz):
    k=3;I=Image.new('RGBA',(W*k,H*k),(0,0,0,0));d=ImageDraw.Draw(I);f=font(int(sz*k));w=f.getlength(txt)/k;pw,ph=sz*.50,sz*.34;b=[x-w/2-pw,y-sz*.6-ph,x+w/2+pw,y+sz*.6+ph];lw=max(3,sz*.085);bx=min(max(tx,b[0]+sz*.8),b[2]-sz*.8);t=sz*.26
    for q,c in((lw,'#1d1915'),(0,'#fbf7ea')):d.rounded_rectangle([(b[0]-q)*k,(b[1]-q)*k,(b[2]+q)*k,(b[3]+q)*k],radius=(sz*.42+q)*k,fill=c);d.polygon([((bx-t-q)*k,(b[3]-2)*k),((bx+t+q)*k,(b[3]-2)*k),(tx*k,(ty+q*2.2)*k)],fill=c)
    d.text((x*k,(y-sz*.04)*k),txt,'#1a1613',font=f,anchor='mm');return Image.alpha_composite(im.convert('RGBA'),I.resize(im.size,Image.LANCZOS)).convert('RGB')
def scr(a,b):return 1-(1-a)*(1-np.clip(b,0,1))
# A
im=np.asarray(Image.open(f'{HERE}/zhen/0000.jpg').convert('RGB'),np.float32)/255;hx,hy=proj((.44,2.10,-5.34),'A');yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r_=np.hypot(xx-hx,yy-hy)
g=.95*np.exp(-(r_/17)**2)+.42*np.exp(-r_/42)+.15*np.exp(-r_/150);up=np.clip((hy-yy)/250,0,1);beam=np.exp(-((xx-hx)/(7+26*up))**2)*(yy<hy)*(1-up)**1.1*.62;im=scr(im,(g+beam)[...,None]*np.array([.93,.97,1.]))
im=Image.fromarray((im*255).astype(np.uint8));T_=Image.new('L',(W,H),0);d=ImageDraw.Draw(T_);f=font(56);tx,ty=proj((.1,2.95,-5.2),'A');ty=252;d.text((tx,ty),'【F 级：开锁】',255,font=f,anchor='mm');a=np.asarray(T_,np.float32)/255
b=np.asarray(im,np.float32)/255;dk=cv2.GaussianBlur(a,(0,0),12);b=b*(1-np.clip(dk*1.1,0,.65))[...,None];b=scr(b,(cv2.GaussianBlur(a,(0,0),16)*.75+cv2.GaussianBlur(a,(0,0),5)*.5)[...,None]*np.array([.55,.78,1.]));b=b*(1-a[...,None])+a[...,None];im=Image.fromarray((np.clip(b,0,1)*255).astype(np.uint8))
im.save(f'{HERE}/A_wu.jpg',quality=95);hd=[proj(p+[0,.32,0],'A') for p in heads(0)[2:]]
def near(x,y):return min(hd,key=lambda p:np.hypot(p[0]-x,p[1]-y))
for t,x,y,ax,ay,sz in(('开锁？我没看错吧？',520,545,620,640,40),('年级第一觉醒了开锁？',1420,530,1340,620,40),('还是全班唯一的 F 级',400,715,470,800,36),('江澈这运气，买彩票不得中五块？',1470,715,1500,800,36),('以前装得那么厉害',620,880,690,960,36),('结果以后只能蹲在马路边配钥匙',1400,880,1330,985,36)):px,py=near(ax,ay);im=bubble(im,t,x,y,px,py,sz)
im.save(f'{HERE}/A.jpg',quality=95)
# B
im=Image.open(f'{HERE}/zhen/0001.jpg').convert('RGB');h=heads(1);jc,lw,zz=[proj(p+[0,.36,0],'B') for p in h[:3]]
im=bubble(im,'江澈，我们分手吧',lw[0]+150,lw[1]-92,lw[0]+6,lw[1],44);im=bubble(im,'你再说一遍？',jc[0]-95,jc[1]-60,jc[0]-4,jc[1],38);cx,cy=proj((4.6,1.35,5.),'B');im=bubble(im,'嘀——！',cx+60,cy-75,cx-60,cy+12,46)
im.save(f'{HERE}/B.jpg',quality=95)
