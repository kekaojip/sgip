# 定妆特写：python3 lian.py 出图.jpg 角色=秒 …（灰底，头肩+全身）
import sys,cv2,os,numpy as np
g={'__file__':os.path.abspath('xx.py'),'__name__':'xx'};exec(compile(open('xx.py').read().split("if __name__")[0],'xx.py','exec'),g)
import json;S=json.load(open('shijian.json'))['S'];A=[(n,int(round((S[int(n[1:].split('_')[0])]+float(t))*25))) for n,t in (a.split('=') for a in sys.argv[2:])];g['renwu'](sorted({f for _,f in A}),4);I=[]
for n,f in A:
    p=cv2.imread(f'dz/{n}_{f:04d}.png',-1).astype(float);q=np.full(p.shape[:2]+(3,),178.)*(1-p[...,3:]/255)+p[...,:3];I.append(q.astype(np.uint8)[200:])
cv2.imwrite(sys.argv[1],np.hstack(I),[1,92]);print(I[0].shape,len(I))
