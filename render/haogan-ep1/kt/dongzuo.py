# 第 a 到 b 镜每个角色两排：上排整镜匀着抽 10 张，下排中段连着 10 张（隔 2 帧）
import sys,cv2,json,numpy as np,os
g={'__file__':os.path.abspath('xx.py'),'__name__':'xx'};exec(compile(open('xx.py').read().split("if __name__")[0],'xx.py','exec'),g)
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];J=[j for j in g['renwu']([]) if a<=int(j[0][1:].split('_')[0])<b];F={}
for n,x,y,_ in J: x,y=int(x),int(y);m=min(max(x,(x+y)//2-10),max(x,y-19));F[n]=([int(round(x+(y-x)*i/9)) for i in range(10)],[min(y,m+2*i) for i in range(10)])
g['renwu'](sorted({f for v in F.values() for r in v for f in r}),1)
for k in range(a,b):
    R=[]
    for n in F:
        if int(n[1:].split('_')[0])!=k: continue
        for r in F[n]:
            I=[]
            for f in r:
                p=cv2.imread(f'dz/{n}_{f:04d}.png',-1).astype(float);q=np.full(p.shape[:2]+(3,),165.)*(1-p[...,3:]/255)+p[...,:3];q=cv2.resize(q[230:1080].astype(np.uint8),(190,345),interpolation=cv2.INTER_AREA);q[:,0]=60;I.append(q)
            R.append(np.hstack(I))
        cv2.putText(R[-2],n,(5,20),0,.6,(0,0,200),2)
    if R: cv2.imwrite(f'{o}_{k:02d}.jpg',np.vstack(R),[1,85])
