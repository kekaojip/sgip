import sys,cv2,numpy as np
import zd
import kit; kit.SH.sort(key=lambda q:q['t0'])
I=[]
for t in map(float,sys.argv[2:]): q=cv2.resize(zd.frame(t),(800,450),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{t:.2f}',(690,30),0,.8,(0,0,255),2); I.append(q)
I+=[I[0]*0]*(-len(I)%3); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]))
