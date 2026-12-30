o=$1;shift;cd /home/claude/pian/fj;python3 - $o "$@" <<'P'
import sys,cv2,numpy as np
I=[cv2.resize(cv2.imread(f),(1000,562),interpolation=cv2.INTER_AREA) for f in sys.argv[2:]]
for i,f in zip(I,sys.argv[2:]): cv2.putText(i,f[:-4],(900,40),0,1,(0,0,255),2)
if len(I)%2: I.append(I[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
P
