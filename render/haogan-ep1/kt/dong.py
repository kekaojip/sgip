# 只看动作：python3 dong.py 图.jpg 角色 起秒(镜内) 张数 隔几帧 [角色 …]
import sys,cv2,json,numpy as np,os
g={'__file__':os.path.abspath('xx.py'),'__name__':'xx'};exec(compile(open('xx.py').read().split("if __name__")[0],'xx.py','exec'),g)
S=json.load(open('shijian.json'))['S'];a=sys.argv[2:];Q=[a[i:i+4] for i in range(0,len(a),4)];F={}
JZ=os.environ.get('JZ')
for i,(r,s,n,d) in enumerate(Q): k=int(r[1:].split('_')[0]);f0=int(round((S[k]+float(s))*25));F[i]=[f0+int(d)*j for j in range(int(n))]
R=[]
if not JZ: g['renwu'](sorted({f for v in F.values() for f in v}),1)
for i,q in enumerate(Q):
    I=[]
    for f in F[i]:
        if not os.path.exists(f'dz/{q[0]}_{f:04d}.png'): continue
        p=cv2.imread(f'dz/{q[0]}_{f:04d}.png',-1).astype(float);im=np.full(p.shape[:2]+(3,),165.);im=im*(1-p[...,3:]/255)+p[...,:3];im=im[230:1070,20:448];I.append(cv2.resize(im.astype(np.uint8),(214,420),interpolation=cv2.INTER_AREA))
    R.append(np.hstack(I))
w=max(r.shape[1] for r in R);cv2.imwrite(sys.argv[1],np.vstack([np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in R]))
