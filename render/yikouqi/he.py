# -*- coding: utf-8 -*-
"""拼整集、叠修为牌和血条。python3 he.py 声音.wav或- 出.mp4 牌0/1 | python3 he.py 图 k.jpg 秒 秒…"""
import sys,cv2,subprocess,numpy as np,zong,xue,pai
OLD=[('门口',9,1.),('车上',5,1.1),('炼骨崖',10,1.2),('点名',8,1.1),('练功',9,1.08),('捡瓶',9,1.05),('吸光',6.9,1.15),('留信',8.8,1.05),('滴液',4,1.2),('大草',7,1.1),('厉飞雨',9,1.25),('喂毒',13.2,1.),('练剑',6,1.3),('夺舍',32,1.),('绿光团',5.7,1.),('认出张铁',13.8,1.)]
o={}; n=0
for k,d,r in OLD: o[k]=n; n+=round(d/r*25)
M=[]; N0=round(zong.ST['车上']*25); N1=round(zong.ST['认出张铁b']*25)
for nm,m,a,b,r in zong.EDL:
    c=round((b-a)/r*25); M+=[('E',len(M)+i) if nm.startswith('门口') else ('F',len(M)+i-N1) if nm.startswith('认出张铁b') else ('C',round(a*25)+i) if m=='dh' else ('C',1500+i) if nm=='认出张铁' else ('B',round(a*25)+i) if m=='lf' else ('A',o[nm]+i) for i in range(c)] # C＝dh 1500 帧＋认出张铁
M=[('D',j-140) if k=='C' and 140<=j<375 else (k,j) for k,j in M] # D＝镜头抬高后重渲的爬崖；E＝拉长的门口（三叔朝向改对）；F＝拉长的结尾
ST=zong.ST; D0=ST['夺舍']; P=[(0,'十岁','凡人'),(ST['练功']+1.5,'十岁','入门'),(ST['野狼帮'],'十四岁','长春功 第一层'),(ST['滴液'],'十五岁','长春功 第二层'),(ST['大草']+4.1,'十五岁','长春功 第六层'),(D0,'十六岁','长春功 第六层')]
pai.Q=[(t,pai.pai(a,b)) for t,a,b in P]; ez=pai.ez
def fr(c,i): 
    k,j=M[i]; v=c[k]
    if v[1]!=j: v[0].set(1,j)
    ok,q=v[0].read(); v[1]=j+1; assert ok,(k,j); return q
def die(q,t,p): 
    s=t-D0
    if p and not (3.0<s<28.8) and t<zong.SEC-2: q=pai.die(q,t)
    return xue.die(q,s) if 0<s<32 else q
from PIL import Image,ImageDraw,ImageFont
import dui
def zimu(T): # 一行字幕，只用下面正中
    F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',120,index=2); w=int(ImageDraw.Draw(Image.new('RGBA',(9,9))).textlength(T,font=F)); assert w<3000,T
    g=Image.new('RGBA',(w+72,164),(0,0,0,0)); p=ImageDraw.Draw(g); p.rounded_rectangle([0,0,w+71,163],26,fill=(24,28,28,150)); p.text((36,-10),T,font=F,fill='white',stroke_width=7,stroke_fill=(20,20,20,255)); q=np.array(g.resize((g.width//2,82),Image.LANCZOS))[...,[2,1,0,3]].astype(np.float32); return q
Z_=[(a-.05,min(b+.25,dui.ZM[i+1][0]-.05 if i+1<len(dui.ZM) else 9e9),zimu(s)) for i,(a,b,s) in enumerate(dui.ZM)]
def zi(q,t):
    for a,b,g in Z_:
        if a<=t<b: h,w=g.shape[:2]; x,y=960-w//2,955; r=q[y:y+h,x:x+w]; al=g[...,3:]/255; r[:]=(r*(1-al)+g[...,:3]*al+.5).astype(np.uint8)
    return q
if __name__=='__main__':
    c={k:[cv2.VideoCapture(f),-1] for k,f in (('A','/tmp/z1/all.mp4'),('B','/tmp/z2/all.mp4'),('C','/tmp/z3/all.mp4'),('D','/tmp/pa.mp4'),('E','/tmp/mk2.mp4'),('F','/tmp/jw.mp4'))}; assert len(M)==len(zong.F)
    if sys.argv[1]=='图':
        I=[cv2.resize(zi(die(fr(c,round(t*25)),t,1),t),(640,360),interpolation=cv2.INTER_AREA) for t in map(float,sys.argv[3:])]; I+=[I[0]*0]*(-len(I)%3); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)])); sys.exit()
    # python3 he.py 声音.wav 出：一次出两份，出_有字幕有牌.mp4 和 出_干净.mp4
    W=[subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-i',sys.argv[1],'-c:a','aac','-b:a','192k','-shortest','-c:v','libx264','-preset','medium','-crf','20','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]+s],stdin=subprocess.PIPE) for s in ('_有字幕有牌.mp4','_没字幕没牌.mp4')]
    for i in range(len(M)): f=fr(c,i); g=f.copy(); W[1].stdin.write(die(f,i/25,0).tobytes()); W[0].stdin.write(zi(die(g,i/25,1),i/25).tobytes())
    for p in W: p.stdin.close(); assert p.wait()==0
    print(len(M),'done')
