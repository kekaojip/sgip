# 角色表：python3 sheet.py 图.jpg 人名…  5 个转头 + 5 个动作，新角色先过这张
import sys
from pup import *
import qin
P5=[dict(psi=p) for p in(35,17.5,0,-17.5,-35)]+[dict(psi=0,es=1.3,mo=.8,mw=.8,br=.8,sq=1.1,aR=-2.4,aL=2.3),dict(psi=-5,eo=-1,mo=.8,sm=1,mw=1.3,aL=2.2,eL=.6,tilt=.12),dict(psi=16,ba=1,sm=-1,lean=.15,aR=-1.5,sq=.95),dict(psi=8,kn=1,eo=0,aR=-1.9,aL=-1.7,bend=-5),dict(psi=-14,tilt=-.2,br=.5,sm=0)]
R=[]
for w in sys.argv[2:] or 'saoxue laoda guanshi xiaomei dizi zhou qishou zhanzhang nainai laoban nv xuesheng chushi'.split():
    I=[]
    for p in P5:q=draw(Actor(w,[(0,p)],1.6,lambda t:(0.,0.)).at(1.5),w,sc=.62);I.append((q[...,[2,1,0]]+(1-q[...,3:])*np.array([.78,.84,.86],F))[90:,70:-70])
    R.append(np.hstack(I))
cv2.imwrite(sys.argv[1],np.vstack(R)*255)
