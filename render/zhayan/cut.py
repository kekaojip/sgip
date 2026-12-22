# 有限动画：几张画 + 推拉摇 + 换嘴型 + 眨眼。python3 cut.py 出.mp4 [只看这几秒…]
import cv2,numpy as np,math,subprocess,sys,time
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,25;F=np.float32
import os
A={k:cv2.imread(f'A_{k}.png') for k in('bug','k0','n0','n1','n2','temple') if os.path.exists(f'A_{k}.png')};SEA={k:np.load(f'M_{k}.npy') for k in A}
ez=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)))
fnt=ImageFont.truetype(subprocess.run(['fc-match','-f','%{file}','Noto Sans CJK SC:bold'],capture_output=True,text=True).stdout,54,index=2)
# (起,止,图,(中心x,y,放大)起,止,字幕)；中心按整张图的比例
SH=[]
BL=[(7.05,7.65),(25.05,25.95)]  # 你眨眼的时刻：合上、睁开
rng=np.random.default_rng(3);DU=np.c_[rng.uniform(0,1,(150,2)),rng.uniform(.4,1,(150,1))]
def spark(im,k,t):
    n=int(t*8);r=np.random.default_rng(n%7+5);s=np.zeros(im.shape[:2],np.uint8);yy,xx=np.where(SEA[k]);j=r.integers(0,len(yy),260);top=yy.min();[cv2.ellipse(s,(int(xx[i]),int(yy[i])),(int(3+(yy[i]-top)*.030),max(1,int(1+(yy[i]-top)*.004))),0,0,360,255,-1,cv2.LINE_AA) for i in j];m=(s.astype(F)/255*SEA[k])[...,None]*.9;ys=np.where(SEA[k].any(1))[0]
    a,b=ys[0],ys[-1]+1;o=im.copy();o[a:b]=np.clip(o[a:b]*(1-m[a:b])+np.array([235,250,255],F)*m[a:b],0,255).astype(np.uint8);return o
_c={}
def base(k,t):
    q=(k,int(t*8)%7)
    if q not in _c:_c[q]=spark(A[k],k,t)
    return _c[q]
def sub(im,s):
    if not s:return im
    if s not in _c:
        g=Image.new('L',(W,130),0);d=ImageDraw.Draw(g);w=d.textlength(s,font=fnt);d.text(((W-w)/2,30),s,font=fnt,fill=255);a=np.array(g);b=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));_c[s]=(cv2.GaussianBlur(b,(0,0),1.2)[...,None].astype(F)/255,a[...,None].astype(F)/255)
    b,a=_c[s];y=H-170;r=im[y:y+130].astype(F);r=r*(1-b)+np.array([44,26,24],F)*b;r=r*(1-a)+np.array([240,250,255],F)*a;im[y:y+130]=r.astype(np.uint8);return im
YY,XX=np.mgrid[0:H,0:W].astype(F)
def lids(im,c): # c 0 睁 1 合
    if c<=0:return im
    if c>=.995:return im*0
    x=(XX/W-.5)*2;op=(1-c)*.80;up=H*.5-H*op*(1-.55*x*x);dn=H*.5+H*op*(1-.42*x*x);m=np.clip((YY-up)/26,0,1)*np.clip((dn-YY)/26,0,1);return (im*m[...,None]).astype(np.uint8)
def frame(t):
    s=next((q for q in SH if q[0]<=t<q[1]),SH[-1]);u=(t-s[0])/(s[1]-s[0]);e=ez(u)*.6+u*.4;cx,cy,z=[a+(b-a)*e for a,b in zip(s[3],s[4])];k=s[2]
    if k=='n':
        v=t-s[0];k='n1' if (s[0]==11.0 and v>1.5 and v<2.7 and int(v*7)%2==0) else 'n2' if .55<v<.68 or (s[0]>15 and 1.7<v<1.84) else 'n0'
    sx=sy=0
    if 19.4<=t<22.6:q=np.random.default_rng(int(t*12));sx,sy=q.normal(0,2.2,2)*ez((t-20.3)/1)
    wd=ez((t-22.6)/.5)*(t<25.5)+.25*(t>=25.95)
    I=base(k,t);h0,w0=I.shape[:2];sc=W/w0*z;hw,hh=W/2/sc,H/2/sc;X=min(max(cx*w0,hw),w0-hw);Y=min(max(cy*h0,hh),h0-hh);im=cv2.warpAffine(I,np.array([[sc,0,W/2-X*sc+sx],[0,sc,H/2-Y*sc+sy]],F),(W,H),flags=cv2.INTER_CUBIC if sc>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    if 14.2<=t<16.2:g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(F);im=np.clip(np.stack([g*.80,g*.96,g*1.08],-1)+8,0,255).astype(np.uint8) # 回想：旧照片色
    if wd>0: # 风沙
        o=im.copy();tt=int(t*12.5)/12.5
        for x,y,v in DU[:int(150*wd)]:
            a=((x-tt*v*1.5)%1.2-.1)*W;b=(y+.02*math.sin(tt*5+x*9))*H;l=(60+190*v)*(.4+.6*wd);cv2.line(o,(int(a),int(b)),(int(a+l),int(b-l*.10)),(190,222,246),1+int(v*2.4),cv2.LINE_AA)
        im=cv2.addWeighted(o,.62,im,.38,0)
    c=max(0,1-t/.55) if t<.6 else 0.
    for a,b in BL:
        if a<t<b:n=.14;c=min(1,(t-a)/n) if t<a+n else 1-ez((t-(b-.30))/.30)
    if 21.4<t<25.05:c=max(c,.10+.05*math.sin(t*23)) # 眼皮打颤
    if 6.0<t<7.05:c=max(c,.22*ez((t-6)/.9))
    im=lids(im,c);return sub(im,s[5]) 
if __name__=='__main__':
    if len(sys.argv)>2:cv2.imwrite(sys.argv[1],np.vstack([np.hstack([cv2.resize(frame(float(b)),(640,360),interpolation=3) for b in sys.argv[2+i:5+i]]) for i in range(0,len(sys.argv)-2,3)]));sys.exit()
    t0=time.time();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','c.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(int(SH[-1][1]*FPS)):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();p.wait();print('合成 %.0fs'%(time.time()-t0))
