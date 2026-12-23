# -*- coding: utf-8 -*-
"""贴 TapTap 绿幕广告：python3 guanggao.py 片子.mp4 广告.mov 开始秒 声音.wav 输出.mp4
原速、原大小铺满，不挡字不改色。手机画面和 Tap 图标里头整块填实，不会被抠透；只清边上一圈绿。"""
import sys,subprocess,cv2,numpy as np
V,A,T,W,O=sys.argv[1:]; T=float(T); F=25; AD=13.88
import json
n0=round(T*F); nf=int(AD*F)
g=subprocess.Popen(['ffmpeg','-v','error','-i',A,'-vf','fps=25,scale=1920:1080:flags=lanczos','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
r=subprocess.Popen(['ffmpeg','-v','error','-i',V,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-i',W,'-i',A,'-filter_complex',
 f'[1:a]aresample=48000[a];[2:a]aresample=48000,loudnorm=I=-16:TP=-2,aresample=48000,adelay={int(T*1000)}:all=1[b];[a][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0[m]','-map','0:v','-map','[m]','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
S=1920*1080*3
def key(f):
    x=f.astype(np.int16); gr=x[...,1]-np.maximum(x[...,0],x[...,2]); a=1-np.clip((gr-30)/110.,0,1); a=a.astype(np.float32)
    m=(a>.5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); full=np.zeros_like(m)
    for c in cs:
        X,Y,w_,h=cv2.boundingRect(c)
        if w_>110 and h>110: cv2.drawContours(full,[c],-1,1,-1) # 手机、图标
    inn=cv2.erode(full,np.ones((3,3),np.uint8)); a=np.maximum(a,inn.astype(np.float32))
    lim=np.maximum(x[...,0],x[...,2]); G=np.where((inn==0)&(gr>0),lim+np.minimum(gr,8),x[...,1]); o=f.copy(); o[...,1]=np.clip(G,0,255); return a,o
i=0
while 1:
    b=r.stdout.read(S)
    if len(b)<S: break
    if n0<=i<n0+nf:
        q=g.stdout.read(S)
        if len(q)==S:
            a,o=key(np.frombuffer(q,np.uint8).reshape(1080,1920,3)); f=np.frombuffer(b,np.uint8).reshape(1080,1920,3); b=np.clip(o*a[...,None]+f*(1-a[...,None]),0,255).astype(np.uint8).tobytes()
    w.stdin.write(b); i+=1
w.stdin.close(); w.wait(); g.kill(); print('共',i,'帧')
