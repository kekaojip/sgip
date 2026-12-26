# 左上角修为牌，叠在成片上：python3 pai.py 进.mp4 出.mp4
import sys,cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
P=[(0,'十岁','凡人'),(34.6,'十岁','长春功 第一层'),(56.5,'十二岁','长春功 第二层'),(64.5,'十四岁','长春功 第三层'),(84.5,'十五岁','长春功'),(101.5,'十六岁','长春功 第六层')]
F='/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc'; f1=ImageFont.truetype(F,40,index=2); f2=ImageFont.truetype(F,40,index=2)
def pai(a,b):
    S=2; g=ImageFont.truetype(F,40*S,index=2); d=ImageDraw.Draw(Image.new('RGBA',(9,9))); w1,w2=d.textlength(a,font=g),d.textlength(b,font=g); W=int(w1+w2+118*S); H=74*S; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,W-1,H-1],14*S,fill=(34,44,44,178)); d.rounded_rectangle([5*S,5*S,W-1-5*S,H-1-5*S],10*S,outline=(214,190,130,150),width=2*S); d.text((30*S,8*S),a,font=g,fill=(246,238,214,255)); x=30*S+w1+24*S; d.ellipse([x,33*S,x+8*S,41*S],fill=(214,190,130,255)); d.text((x+32*S,8*S),b,font=g,fill=(150,226,190,255) if b!='凡人' else (226,214,186,255)); return np.array(im.resize((W//S,H//S),Image.LANCZOS))[...,[2,1,0,3]].astype(np.float32)
Q=[(t,pai(a,b)) for t,a,b in P]; ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def die(im,t): # 第 t 秒叠上去：换字时亮一下
    i=max(k for k in range(len(Q)) if t>=Q[k][0]-1e-6); v=t-Q[i][0]; q=Q[i][1]; a=ez(v/.4) if i==0 else 1.; k=0. if i==0 else 1-ez(v/.9)
    if t>134.5: a*=1-ez((t-134.5)/.8)
    z=1+.10*k*ez(v/.12); q=cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR) if z>1.002 else q; h,w=q.shape[:2]; x,y=46,42; al=q[...,3:]/255*a; r=im[y:y+h,x:x+w]
    if k>.01: X0,Y0,X1,Y1=0,0,min(1920,x+w+90),y+h+80; m=np.zeros((Y1,X1),np.float32); cv2.rectangle(m,(x,y),(x+w,y+h),1,-1); m=cv2.GaussianBlur(m,(0,0),22)[...,None]; im[:Y1,:X1]=np.clip(im[:Y1,:X1]+m*k*np.array([120,190,235]),0,255).astype(np.uint8)
    r[:]=(r*(1-al)+(q[...,:3]*(1+.25*k)).clip(0,255)*al+.5).astype(np.uint8); return im
if __name__=='__main__':
    v=cv2.VideoCapture(sys.argv[1]); o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-i','sfx_all.wav','-c:v','libx264','-preset','medium','-crf','20','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE); n=0
    while 1:
        ok,f=v.read()
        if not ok: break
        o.stdin.write(die(f,n/25).tobytes()); n+=1
    o.stdin.close(); assert o.wait()==0; print(n)
