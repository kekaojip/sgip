# 抖动：同一像素一帧亮一帧暗来回跳的量，对比新旧片
import cv2,sys,json,numpy as np
B=json.load(open('beats.json'))['shots'];E=[0]+[round(b['end']*25) for b in B];R=[]
for f in sys.argv[1:]:
    c=cv2.VideoCapture(f);H=[];r=np.zeros(5300);n=0;blk=[]
    while 1:
        ok,g=c.read()
        if not ok: break
        if g.mean()<4: blk.append(n)
        g=cv2.GaussianBlur(cv2.resize(cv2.cvtColor(g,6),(480,270),interpolation=cv2.INTER_AREA),(0,0),1.2).astype(np.float32);H=(H+[g])[-4:]
        if len(H)==4:
            a,b,d=H[1]-H[0],H[2]-H[1],H[3]-H[2];r[n]=np.where((a*b<0)&(b*d<0),np.minimum(np.minimum(abs(a),abs(b)),abs(d)),0).mean()
        n+=1
    print(f,n,'黑帧',blk);R.append([r[x+4:y-1].mean() for x,y in zip(E,E[1:])])
R=np.array(R)
for k in np.argsort(-R[0])[:12]: print(k,np.round(R[:,k],3))
print('全片',np.round(R.mean(1),3))
