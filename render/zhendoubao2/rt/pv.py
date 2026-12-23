import sys,post,cv2,numpy as np
o=[]
for a in sys.argv[2:]:
    n,e=a.split(':'); o.append(post.finish(f'/tmp/p_{n}.bin','/tmp/x.png',exp=float(e),sat=.82,edge=.45,brush=1.2))
while len(o)%3:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)]),[1,92])
