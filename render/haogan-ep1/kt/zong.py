import cv2,glob,numpy as np
F=sorted(glob.glob('tu/fj/*.jpg'));D={int(f[6:8]):f for f in F}
import os
I=[]
for i in range(1,20):
    f=D.get(i) or f'fj/d{i}.jpg'
    q=cv2.resize(cv2.imread(f),(960,540),interpolation=cv2.INTER_AREA);cv2.putText(q,str(i),(890,520),0,1.4,(0,0,0),8);cv2.putText(q,str(i),(890,520),0,1.4,(255,255,255),3);I.append(q)
while len(I)%2: I.append(I[0]*0+24)
cv2.imwrite('tu/分镜总览.jpg',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,88])
