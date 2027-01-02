"""把生成的绿底半身像抠成原生像素图：python3 kou.py 生成图.png 放哪儿 名字
自动量一个像素格有多大 → 每格取一个颜色 → 去绿底 → 从左到右切开，存成 名字0.png 名字1.png …"""
import sys,numpy as np,cv2
from PIL import Image
src,out,nm=sys.argv[1:4];a=np.array(Image.open(src).convert('RGB')).astype(float)
def ge(ax):
    q=np.abs(np.diff(a,axis=ax)).sum(2).mean(1-ax);q=q-q.mean();t=np.arange(len(q));return max((abs((q*np.exp(-2j*np.pi*t/p)).sum()),p) for p in np.arange(2.5,10,.01))[1]
g_=int(sys.argv[4]) if len(sys.argv)>4 else max(2,round(min((ge(0),ge(1)),key=lambda p:abs(p-round(p)))));print('一格',g_,'像素（不对就在最后加上正确的数）')
m=g_//2;k=[max(0,m-1),m];H,W=a.shape[0]//g_*g_,a.shape[1]//g_*g_
b=np.median(np.stack([a[:H,:W][y::g_,x::g_] for y in k for x in k]),0).astype(int);r,g,bl=b[...,0],b[...,1],b[...,2]
al=~((g>r+45)&(g>bl+45));b[...,1]=np.where(g>np.maximum(r,bl),np.maximum(r,bl),g);n,lab,st,_=cv2.connectedComponentsWithStats(al.astype(np.uint8),connectivity=8)
for j,i in enumerate(sorted([i for i in range(1,n) if st[i,4]>1500],key=lambda i:st[i,0])):
    x,y,w,h,_=st[i];Image.fromarray(np.dstack([b,np.where(lab==i,255,0)])[y:y+h,x:x+w].astype(np.uint8)).save(f'{out}/{nm}{j}.png');print(f'{nm}{j}',w,'×',h)
