# -*- coding: utf-8 -*-
"""定妆检查：新人物进场景之前先过这一关。
python3 dingzhuang.py 图.jpg 名字 名字…    出正面、伸手、背面三个姿势，旁边站着原版的 hanq 当尺子，并量两个数：
  层次：衣服里明暗差多大。太小就是平色块，像贴图。
  跳不跳：衣服和天、雾的颜色差多大。太小就会糊进背景。"""
import sys,cv2,numpy as np
from leng import *
import chuanyue
from film_lfy5 import *
try: import renwu # 飞升考试那批人，在仓库 故事/飞升考试_代码
except ImportError: pass
LT=((.6,.5,.45),(.60,.62,.64),(.42,.48,.52),(.12,.16,.2)); BG=((214,176,120),(236,232,226)) # 天、雾，BGR
CENG,TIAO=36.,22. # 用户否掉的灰蓝卫衣是 32 和 19，原版 hanq 是 44 和 38
lab=lambda q:cv2.cvtColor(np.float32(q)/255.,cv2.COLOR_BGR2LAB)
def liang(who): # 只看躯干那一块，不算胳膊和腿
    im=bodyfig(who,900,dict(sR=-2.6,eR=0,sL=2.6,eL=0),psi=12,lt=LT).astype(np.float32); k=900/300; cx,ft=soft.FX*k,soft.FY*k; u=300/185*k; q=im[int(ft-84*u):int(ft-44*u),int(cx-20*u):int(cx+20*u)]; m=q[...,3]>240; L=lab(q[...,:3])[m]
    c=np.percentile(L[:,0],92)-np.percentile(L[:,0],8); t=min(float(np.median(np.linalg.norm((L-lab(np.uint8([[b]]))[0,0])*[.5,1,1],axis=1))) for b in BG); return c,t
if __name__=='__main__':
    W=['hanq']+sys.argv[2:]; R=[]; bad=0
    for w in W:
        c,t=liang(w); ok=c>=CENG and t>=TIAO; bad+=not ok; print(f'{w:8s} 层次 {c:5.1f}  跳 {t:5.1f}  '+('过' if ok else '不过：'+('衣服太平，加褶子、投影、渐变 ' if c<CENG else '')+('颜色跟天和雾太近，换一个' if t<TIAO else '')))
        row=[]
        for r,o in ((None,dict(eyes='open',mouth='flat')),(dict(sR=-1.7,eR=-.2),dict(eyes='wide',mouth='o')),(None,dict(rear=True,faceExtra=NF))):
            im=bodyfig(w,560,r,psi=12,lt=LT,**o).astype(np.float32); h=im.shape[0]; g=np.linspace(0,1,h)[:,None,None]; b=np.array(BG[0])*(1-g)+np.array(BG[1])*g; a=im[...,3:]/255; row.append((b*(1-a)+im[...,:3])[40:740,190:690])
        R.append(np.hstack(row))
    n=2 if len(R)>3 else 1; R+=[np.zeros_like(R[0])]*(-len(R)%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]).clip(0,255).astype(np.uint8),[1,92]); sys.exit(1 if bad else 0)
