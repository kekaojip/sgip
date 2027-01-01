# -*- coding: utf-8 -*-
"""boss 血条，最后叠。python3 xue.py 进.mp4 音.wav 出.mp4 [只抽图 秒 秒…]"""
import cv2,sys,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
FT='/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc'; NAME='墨大夫'; IN,OUT=5.75,26.48
HIT=[(21.45,.70),(21.95,.40),(22.45,.15),(24.18,.08),(26.48,0.)] # 几秒掉到多少
W,H,X0,X1,Y0,Y1=1120,170,70,1050,92,130; S=3
ez=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)))
def kuang(): # 框：深青底、金边，两头云头，中间名字
    o=Image.new('RGBA',(W*S,H*S)); d=ImageDraw.Draw(o); R=lambda a,**k:d.rounded_rectangle([v*S for v in a],**k); f=ImageFont.truetype(FT,46*S,index=2)
    R([X0-14,Y0-12,X1+14,Y1+12],radius=12*S,fill=(24,32,34,235),outline=(58,40,20,255),width=5*S); R([X0-9,Y0-7,X1+9,Y1+7],radius=8*S,outline=(236,200,120,255),width=4*S); R([X0,Y0,X1,Y1],radius=3*S,fill=(58,22,20,255))
    for x in (X0-14,X1+14):
        P=[(x-30,(Y0+Y1)/2),(x,Y0-20),(x+30,(Y0+Y1)/2),(x,Y1+20)]; d.polygon([(a*S,b*S) for a,b in P],fill=(236,200,120,255),outline=(58,40,20,255),width=5*S); P=[(x-14,(Y0+Y1)/2),(x,Y0-1),(x+14,(Y0+Y1)/2),(x,Y1+1)]; d.polygon([(a*S,b*S) for a,b in P],fill=(178,44,34,255),outline=(90,20,16,255),width=3*S)
    w=d.textlength(NAME,font=f); d.text((W*S/2-w/2,6*S),NAME,font=f,fill=(255,238,196,255),stroke_width=6*S,stroke_fill=(40,28,22,255)); return np.array(o.resize((W,H),Image.LANCZOS)).astype(np.float32)
K=kuang(); K=np.dstack([K[...,2::-1],K[...,3:]/255.])
def bar(im,a,b,c1,c2): # 从 a 到 b 填色，上浅下深
    a,b=int(X0+(X1-X0)*a),int(X0+(X1-X0)*b)
    if b<=a: return
    u=np.linspace(0,1,Y1-Y0)[:,None,None]; g=np.array(c1,np.float32)*(1-u)+np.array(c2,np.float32)*u; g[3:9]=g[3:9]*.45+255*.55; im[Y0:Y1,a:b,:3]=g
def val(t): # 现在的血、后面慢慢追的白条
    v=ez((t-IN-.25)/.9); w=v; old=1.
    for h,n in HIT:
        if t>=h: v=old+(n-old)*ez((t-h)/.10); w=old+(n-old)*ez((t-h-.28)/.40); old=n
    return v,max(v,w)
def die(V,t):
    a=ez((t-IN)/.3)*(1-ez((t-OUT-.75)/.35))
    if a<=.01: return V
    im=K.copy(); v,w=val(t); bar(im,0,w,(200,240,255),(150,205,245)); bar(im,0,v,(70,80,235),(28,24,150))
    for q in (.25,.5,.75): x=int(X0+(X1-X0)*q); im[Y0:Y1,x-2:x+2,:3]*=.45
    dx=dy=0.; fl=0.
    for h,n in HIT:
        u=t-h
        if 0<=u<.5: e=math.exp(-8*u); dx+=11*e*math.sin(u*70); dy+=9*e*math.cos(u*61); fl=max(fl,1-u/.14)
    if fl>0: m=im[...,3:]; im[...,:3]+=(255-im[...,:3])*fl*.6
    x,y=int(960-W/2+dx),int(18-60*(1-ez((t-IN)/.3))+dy); parts=[(im,x,y)]
    if t>OUT+.12: # 清空：从中间裂成三块掉下去
        u=t-OUT-.12; parts=[]
        for i,(p,q) in enumerate(((0,400),(400,730),(730,W))):
            M=im.copy(); xs=np.arange(W)[None,:]; ys=np.arange(H)[:,None]; z=((ys//14)%2)*12; M[...,3]*=((xs>=p+z*(p>0))&(xs<q+z*(q<W))); c=((p+q)/2,110); A=cv2.getRotationMatrix2D(c,[14,-9,-16][i]*u*1.6,1.); parts.append((cv2.warpAffine(np.dstack([M[...,:3]*M[...,3:],M[...,3]]),A,(W,H)),x+int([-60,10,70][i]*u),y+int((160+60*i)*u*u*2),1))
    for P in parts:
        m,x,y=P[:3]; pre=len(P)>3; ya,yb=max(0,y),min(1080,y+H); m=m[ya-y:yb-y]; r=V[ya:yb,x:x+W].astype(np.float32); al=m[...,3:]*a; V[ya:yb,x:x+W]=np.clip(r*(1-al)+(m[...,:3]*a if pre else m[...,:3]*al),0,255).astype(np.uint8)
    return V
if __name__=='__main__':
    c=cv2.VideoCapture(sys.argv[1])
    if len(sys.argv)>4:
        I=[]
        for t in map(float,sys.argv[4:]): c.set(1,round(t*25)); I.append(cv2.resize(die(c.read()[1],t),(960,540),interpolation=cv2.INTER_AREA))
        I+=[I[0]*0]*(-len(I)%2); cv2.imwrite(sys.argv[3],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)])); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-i',sys.argv[2],'-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[3]],stdin=subprocess.PIPE); i=0
    while 1:
        ok,q=c.read()
        if not ok: break
        p.stdin.write(die(q,i/25).tobytes()); i+=1
    p.stdin.close(); assert p.wait()==0; print(i)
