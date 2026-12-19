# 血条、招式牌、喊招大字、字幕，和平面的特效（爆闪、烟尘、火、速度线、月牙剑气）。im 都是 uint8 BGR
import cv2,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
from fx import proj,speedlines,Glow
_f=subprocess.run(['fc-match','-f','%{file}|%{index}','Noto Serif CJK SC:bold'],capture_output=True,text=True).stdout.split('|');_F={}
def ft(z):
    if z not in _F:_F[z]=ImageFont.truetype(_f[0],z,index=int(_f[1]))
    return _F[z]
INKC=(38,34,40);PAP=(244,236,216);lin=lambda t,a,b:min(1.,max(0.,(t-a)/(b-a)));ez=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)))
def slip(d,x,y,w,h,hl=False): # 竹简玉牌样的底板
    d.rounded_rectangle((x+4,y+5,x+w+4,y+h+5),10,fill=(0,0,0,70));d.rounded_rectangle((x,y,x+w,y+h),10,fill=(*(PAP if not hl else (255,226,150)),240),outline=(*INKC,255),width=3);d.line((x+10,y+7,x+w-10,y+7),fill=(176,140,80,255),width=2);d.line((x+10,y+h-7,x+w-10,y+h-7),fill=(176,140,80,255),width=2)
def plate(d,x,y,nm,lv,hp,mp=None): # 名牌：名字、境界、气血、灵力
    w,h=470,128 if mp is not None else 100;slip(d,x,y,w,h);d.text((x+22,y+12),nm,font=ft(34),fill=INKC);q=d.textlength(lv,font=ft(26));d.text((x+w-22-q,y+18),lv,font=ft(26),fill=(140,60,40))
    for k,(v,c) in enumerate(((hp,(86,168,96) if hp>.5 else (226,150,50) if hp>.2 else (206,66,50)),(mp,(70,140,190)))):
        if v is None:continue
        yy=y+64+k*32;d.text((x+22,yy-5),'气血' if k==0 else '灵力',font=ft(20),fill=INKC);d.rounded_rectangle((x+78,yy,x+w-22,yy+16),8,fill=(90,80,76))
        if v>.01:d.rounded_rectangle((x+80,yy+2,x+86+(w-110)*v,yy+14),6,fill=c)
def menu(d,x,y,names,pick,t,t0=.35): # 四个招式牌依次滑进来，pick 那块亮起
    for i,n in enumerate(names):
        k=ez(lin(t,t0+.07*i,t0+.4+.07*i));X,Y=x+(i%2)*240+int(700*(1-k)),y+(i//2)*92;slip(d,X,Y,228,78,i==pick and t>t0+.8 and(t>t0+1.1 or int(t*25)%4<2));q=d.textlength(n,font=ft(36));d.text((X+114-q/2,Y+14),n,font=ft(36),fill=INKC)
def vname(d,x,y,nm,k,edge): # 竖排招名，一个字一个字砸出来
    for i,c in enumerate(nm):
        q=lin(k,i*.10,i*.10+.16)
        if q<=0:continue
        z=int(128*(1.7-.7*q));f=ft(z);w=d.textlength(c,font=f);d.text((x+64-w/2,y+i*150-(z-128)/2),c,font=f,fill=(255,246,220,int(255*q)),stroke_width=9,stroke_fill=(*edge,int(255*q)))
def sub(d,s):q=d.textlength(s,font=ft(54));d.rounded_rectangle((960-q/2-34,950,960+q/2+34,1034),14,fill=(20,18,24,165));d.text((960-q/2,952),s,font=ft(54),fill=(255,250,240))
def hud(im,fn):I=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB));fn(ImageDraw.Draw(I,'RGBA'));return cv2.cvtColor(np.array(I),cv2.COLOR_RGB2BGR)
def star(im,x,y,r,k,sd=1): # 打中那一下的爆闪，k 从 0 到 1
    if k<=0 or k>=1:return im
    g=np.random.default_rng(sd);o=im.copy()
    for sc,c in((1.,(60,170,255)),(.74,(170,240,255)),(.42,(255,255,255))):
        n=13;P=[]
        for i in range(2*n):a=i*math.pi/n+.3*sd;q=r*sc*(g.uniform(.75,1.25) if i%2==0 else .36)*(.55+.6*k);P.append([x+math.cos(a)*q,y+math.sin(a)*q])
        cv2.fillPoly(o,[np.round(np.array(P)*8).astype(np.int32)],c,cv2.LINE_AA,3)
    q=min(1,(1-k)*2.4);return cv2.addWeighted(o,q,im,1-q,0)
def blobs(im,L,a=1.):
    """一团团平涂的烟或火：L 是 (x,y,半径像素,里色RGB,边色RGB)。先铺边色再铺里色，叠成一整片卡通云"""
    if not L:return im
    o=im.copy();b=lambda c:tuple(float(v)*255 for v in c[::-1]);C=lambda x,y,r,c:cv2.circle(o,(int(x*16),int(y*16)),max(16,int(r*16)),b(c),-1,cv2.LINE_AA,4)
    for x,y,r,c,e in L:C(x,y,r*1.10+1.5,e)
    for x,y,r,c,e in L:C(x,y,r,c)
    for x,y,r,c,e in L:C(x-r*.22,y-r*.25,r*.55,np.clip(np.array(c)*1.07+.02,0,1))
    return cv2.addWeighted(o,a,im,1-a,0) if a<1 else o
def crescent(im,c,foc,P,d,size,col,a=1.,tilt=.3): # 飞出去的剑气：一弯月牙，P 三维点，d 飞的方向(x,z)
    d=np.array([d[0],0,d[1]],float);d/=np.linalg.norm(d);u=np.array([0,1.,0]);t=np.linspace(-1.3,1.3,40);v=u*math.cos(tilt)+d*math.sin(tilt);w=d*math.cos(tilt)-u*math.sin(tilt)
    def arc(k,sz):return np.array(P)+sz*size*((np.sin(t)*k)[:,None]*v+(np.cos(t)*k-1)[:,None]*w)
    o=im.copy()
    for sz,th,cc in((1.12,.46,np.array(col)*.75),(1.,.34,np.array(col)),(.97,.17,np.array([.96,1,1]))):
        A=arc(1,sz);B=np.array(P)+sz*size*(np.sin(t)[:,None]*v+(np.cos(t)*(1-th*1.0)-1+ (0 if 1 else 0))[:,None]*w);q=np.r_[proj(c,foc,A,im.shape[1],im.shape[0])[0],proj(c,foc,B[::-1],im.shape[1],im.shape[0])[0]];cv2.fillPoly(o,[np.round(q*16).astype(np.int32)],tuple(float(x)*255 for x in cc[::-1]),cv2.LINE_AA,4)
    return cv2.addWeighted(o,a,im,1-a,0)
