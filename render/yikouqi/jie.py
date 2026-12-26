import cv2,numpy as np,sys
I=[cv2.resize(cv2.imread(f's{i}.png'),(960,540),interpolation=cv2.INTER_AREA) for i in sys.argv[2:]]
while len(I)%2: I.append(I[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]))
