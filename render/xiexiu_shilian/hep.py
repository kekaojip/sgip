# -*- coding: utf-8 -*-
"""旁白版合成：python3 hep.py 渲好的(不含广告段).mp4 旧整片.mp4 广告.mov 混音.wav ali.json 输出.mp4
广告那 353 帧画面跟旧整片一模一样，直接拿来用，不重渲。字幕在这一步烧，改字不用重渲画面。"""
import sys,json,subprocess,re,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from ep1p import *
V,OLD,A,WAV,AL,O=sys.argv[1:]; F=25; N=round(TOTAL*F); a0=round(T0['ad']*F); b0=a0+round(DUR['ad']*F); AD=13.88; ot=1680
R=json.load(open(AL))
if __import__('os').environ.get('FILM'): film=lambda a:a # ali 已经是片子时间
MER={'一问':'人家说我叫厉飞雨','叮咚':'叫到韩立了'}; C=[]; i=0
while i<len(R):
    r=dict(R[i])
    if r['t'] in MER: q=R[i+1]; r=dict(t=r['t']+'，'+q['t'],a=r['a'],b=q['b']); i+=1
    C.append(r); i+=1
cu=[]
for k,r in enumerate(C):
    a=film(r['a']+1e-6)-.04; b=film(r['b'])+.12; n=film(C[k+1]['a']+1e-6)-.04 if k+1<len(C) else 1e9; cu.append([a,min(n,b if n-b>.7 else n),r['t']])
ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
open(re.sub(r'\.mp4$','.srt',O),'w').write('\n'.join(f'{k+1}\n{ts(a)} --> {ts(b)}\n{s}\n' for k,(a,b,s) in enumerate(cu)))
_t={}
def cap(s):
    if s not in _t:
        f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',62,index=2); im=Image.new('RGBA',(1920,110)); p=ImageDraw.Draw(im); w=p.textlength(s,font=f); x=960-w/2; p.rounded_rectangle([x-18,10,x+w+18,94],13,fill=(24,28,28,150)); p.text((x,5),s,font=f,fill='white',stroke_width=4,stroke_fill=(20,20,20,255)); a=np.array(im).astype(np.float32); _t[s]=(a[...,2::-1],a[...,3:]/255)
    return _t[s]
def key(f):
    x=f.astype(np.int16); gr=x[...,1]-np.maximum(x[...,0],x[...,2]); a=1-np.clip((gr-30)/110.,0,1); a=a.astype(np.float32)
    m=(a>.5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); full=np.zeros_like(m)
    for c in cs:
        X,Y,w_,h=cv2.boundingRect(c)
        if w_>110 and h>110: cv2.drawContours(full,[c],-1,1,-1)
    inn=cv2.erode(full,np.ones((3,3),np.uint8)); a=np.maximum(a,inn.astype(np.float32)); lim=np.maximum(x[...,0],x[...,2]); G=np.where((inn==0)&(gr>0),lim+np.minimum(gr,8),x[...,1]); o=f.copy(); o[...,1]=np.clip(G,0,255); return a,o
rd=lambda a:subprocess.Popen(['ffmpeg','-v','error',*a,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
v=rd(['-i',V]); old=rd(['-ss',str(ot/F),'-i',OLD]); g=rd(['-i',A,'-vf','fps=25,scale=1920:1080:flags=lanczos']); S=1920*1080*3
t=T0['ad']
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-i',WAV,'-i',A,'-filter_complex',f'[2:a]aresample=48000,loudnorm=I=-15:TP=-2,aresample=48000,adelay={int(t*1000)}:all=1[b];[1:a][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.88:level=0[m]','-map','0:v','-map','[m]','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
for i in range(N):
    b=(old if a0<=i<b0 else v).stdout.read(S); assert len(b)==S,('缺帧',i); f=np.frombuffer(b,np.uint8).reshape(1080,1920,3).copy()
    if a0<=i<a0+int(AD*F):
        q=g.stdout.read(S)
        if len(q)==S: a,o=key(np.frombuffer(q,np.uint8).reshape(1080,1920,3)); f=np.clip(o*a[...,None]+f*(1-a[...,None]),0,255).astype(np.uint8)
    s=next((c[2] for c in cu if c[0]<=i/F<c[1]),None)
    if s: c,m=cap(s); f[950:1060]=np.clip(f[950:1060]*(1-m)+c*m,0,255).astype(np.uint8)
    w.stdin.write(f.tobytes())
w.stdin.close(); w.wait(); print('共',N,'帧')
