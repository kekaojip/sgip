# -*- coding: utf-8 -*-
"""整集剪辑表。python3 zong.py seg 起帧 止帧 文件 | grid 图.jpg 起 止 隔 | biao（列出每段在成片里的时间）"""
import sys,subprocess,numpy as np
Z2=[0,9,16.5,25.3,29.3,36.3,45.3,56.3,62.3,75.3,82.3,96.3]
EDL=[('门口','d1',0,5.5,.64),('门口b','d1',5.5,9,1.),('车上','d1',9,14,1.1),('马车','dh',0,5.6,1.),('爬崖','dh',5.6,15,1.),('点名','d1',24,32,1.1),('练功','d1',32,41,1.08),('野狼帮','dh',15,24.6,1.),('吃药','dh',24.6,32.8,1.),('房顶','dh',32.8,40.2,1.),('捡瓶','dh',40.2,47.2,1.),('床空','dh',47.2,53.2,1.),('铁奴','dh',53.2,60,1.),('喂毒','wd',0,13.2,1.),('滴液','d2',25.3,29.3,1.2),('大草','d2',29.3,36.3,1.1),('练剑','lf',10.9,16.3,1.),('夺舍','ds',0,32,1.),('绿光团','d2',76.6,81.3,1.),('认出张铁','d2',82.3,90,1.),('认出张铁b','d2',90,92.6,.85),('认出张铁bb','d2',92.6,96.2,.42)] # 2026-12-26 照动画重排
F=[]; ST={}
for nm,m,a,b,r in EDL:
    ST[nm]=len(F)/25; n=round((b-a)/r*25); F+=[(m,min(b-.012,a+(i*r)/25)) for i in range(n)]
SEC=len(F)/25; TT=lambda nm,s: ST[nm]+(s)/next(e[4] for e in EDL if e[0]==nm) # 某场第 s 秒（从这场剪进来的地方算）在成片几秒
if __name__=='__main__':
    a=sys.argv
    if a[1]=='biao': [print(k,round(v,2)) for k,v in ST.items()]; print('总长',SEC,len(F))
    if a[1]=='pi': # 内部用：一个模块渲一串时刻
        import importlib; m=importlib.import_module(a[2]); import cv2,kit; from lib6 import frame; kit.SH.sort(key=lambda q:q['t0']); T=[float(x) for x in open(a[3]).read().split()]
        if a[4].endswith('.npy'): np.save(a[4],np.stack([cv2.resize(frame(t),(640,360),interpolation=cv2.INTER_AREA) for t in T]))
        else:
            p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p',a[4]],stdin=subprocess.PIPE); [p.stdin.write(frame(t).tobytes()) for t in T]; p.stdin.close(); assert p.wait()==0
    if a[1] in ('seg','grid'):
        ix=list(range(int(a[2]),int(a[3]))) if a[1]=='seg' else [min(len(F)-1,round(t*25)) for t in np.arange(*map(float,a[3:6]))]; o=a[4] if a[1]=='seg' else a[2]; R=[]
        for i in ix:
            if not R or R[-1][0]!=F[i][0]: R.append((F[i][0],[]))
            R[-1][1].append(F[i][1])
        P=[]
        for k,(m,T) in enumerate(R): f=f'{o}.{k}'; open(f+'.txt','w').write(' '.join(map(str,T))); q=f+('.mp4' if a[1]=='seg' else '.npy'); subprocess.run([sys.executable,'zong.py','pi',m,f+'.txt',q],check=True); P.append(q)
        if a[1]=='seg': open(o+'.l','w').write(''.join(f"file '{__import__('os').path.abspath(p)}'\n" for p in P)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',o+'.l','-c','copy',o+'.mp4'],check=True)
        else:
            import cv2; I=[x for p in P for x in np.load(p)]; [cv2.putText(q,f'{i/25:.1f}',(550,28),0,.7,(0,0,255),2) for q,i in zip(I,ix)]; I+=[I[0]*0]*(-len(I)%4); cv2.imwrite(o,np.vstack([np.hstack(I[k:k+4]) for k in range(0,len(I),4)]))
        import os; [os.remove(x) for p in P for x in (p,p[:-3]+'txt')]
