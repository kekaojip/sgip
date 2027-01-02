"""气泡和系统字：点阵字，一格一格的，最后才贴，不会被虚化。"""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import os
def ziti(n,sys_):
    a=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','zi',n);return a if os.path.exists(a) else sys_   # 云上用随分支带过去的字体
WQ=ziti('wqy-zenhei.ttc','/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc')
def _f():
    for i in range(3):
        f=ImageFont.truetype(WQ,16,index=i)
        if 'Sharp' in f.getname()[0]:return f
FT=_f();INK=(33,29,49,255);PAPER=(255,250,236,255);YEL=(255,214,74,255)
def txt(t):
    if '\n' in t:   # 长句子分行
        L=[txt(q) for q in t.split('\n')];m=Image.new('1',(max(q.width for q in L),19*len(L)-3))
        for i,q in enumerate(L):m.paste(q,(0,i*19+max(0,(16-q.height)//2)))
        return m
    w=int(FT.getlength(t));m=Image.new('1',(w+2,20));ImageDraw.Draw(m).text((0,1),t,1,font=FT);b=m.getbbox();return m.crop((b[0],b[1],b[2],b[3]))
def bub(size,t,cx,cy,tx,ty,c=PAPER):
    im=Image.new('RGBA',size);m=txt(t);w,h=m.width+15,m.height+11;cx=min(max(cx,w/2+4),size[0]-w/2-6);cy=min(max(cy,h/2+4),size[1]-h/2-6);x0,y0=int(cx-w/2),int(cy-h/2);d=ImageDraw.Draw(im);tx,ty=int(tx),int(ty)
    def rr(x,y,x1,y1,f):d.rectangle((x+2,y,x1-2,y1),f);d.rectangle((x+1,y+1,x1-1,y1-1),f);d.rectangle((x,y+2,x1,y1-2),f)
    rr(x0+2,y0+3,x0+w+2,y0+h+3,(20,16,36,255));up=ty<y0;bx=int(min(max(tx,x0+12),x0+w-12));by=y0 if up else y0+h;ty=by+7 if y0<=ty<=y0+h+4 else ty;D=max(1,abs(ty-by));L=min(72,D);tx=int(min(max(tx,bx-D*1.1),bx+D*1.1));s=-1 if up else 1
    for g in(1,0):
        for k in range(L+1):q=k/L;x=round(bx+(tx-bx)*L/D*q);r=round(5*(1-q));d.line((x-r-g,by+s*k,x+r+g,by+s*k),INK if g else c)
        rr(x0,y0,x0+w,y0+h,INK) if g else rr(x0+1,y0+1,x0+w-1,y0+h-1,c)
    im.paste(Image.new('RGBA',m.size,INK),(x0+8,y0+6),m);return im
def card(size,t,cx,cy):
    im=Image.new('RGBA',size);m=txt(t);m=m.resize((m.width*2,m.height*2),0);w,h=m.width+30,m.height+22;x0,y0=int(cx-w/2),int(cy-h/2);d=ImageDraw.Draw(im);d.rectangle((x0,y0,x0+w,y0+h),(16,34,74,232));[d.rectangle((x0+1,y,x0+w-1,y),(36,74,134,232)) for y in range(y0+2,y0+h,3)];d.rectangle((x0,y0,x0+w,y0+h),outline=(112,214,255,255),width=2)
    for X,a in((x0-4,1),(x0+w+4,-1)):
        for Y,b in((y0-4,1),(y0+h+4,-1)):d.line((X,Y,X+14*a,Y),(226,248,255,255),2);d.line((X,Y,X,Y+12*b),(226,248,255,255),2)
    for dx,dy,c in((3,3,(10,20,50,255)),(1,0,(190,232,255,255)),(0,0,(240,252,255,255))):im.paste(Image.new('RGBA',m.size,c),(x0+15+dx,y0+11+dy),m)
    return im
POP=(.55,.85,1.08)
def pop(im,n,x,y):
    """冒出来的头三帧：小 → 大一点 → 正常"""
    if n>=3:return im
    k=POP[n];return im.transform(im.size,Image.AFFINE,(1/k,0,x-x/k,0,1/k,y-y/k),0)
