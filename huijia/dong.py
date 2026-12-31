# 只画会动的那几块：同一把随机数，有人画一遍、没人画一遍，比出差别贴回干净的底图
from jin import *
def frame_(sh,B,base,spp,pad=24):
    h,w=B.shape[:2]
    a=sh(3)                                   # 先粗看一眼，哪里变了
    L_=lambda x:x.mean(2);d=np.abs(a[2]-base[2]).mean(2)+np.abs(a[1]-base[1]).mean(2);A=cv2.GaussianBlur(L_(a[0]),(0,0),5);C_=cv2.GaussianBlur(L_(B),(0,0),5);m=(cv2.blur(d.astype(np.float32),(5,5))>.10)|(np.abs(A-C_)>.22*C_+.004);m=cv2.dilate(m.astype(np.uint8),np.ones((pad,pad)));ys,xs=np.where(m)
    if not len(ys):return B
    c=(int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1);y=sh(spp,c,7);out=B.copy();q=clean(y,.8,6);s=(slice(c[1],c[3]),slice(c[0],c[2]));k=cv2.GaussianBlur(m[s].astype(np.float32),(0,0),6)[...,None];out[s]=out[s]*(1-k)+q*k;return out
