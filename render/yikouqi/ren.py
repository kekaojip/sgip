from qixuan import *
from mulu import biao
L=[]
for k,t,o in (('hlq','韩立 十岁',{'handR':hong_()}),('hlz','韩立 十六岁',{'handR':hong_()}),('ztie','张铁',{}),('mo2','墨大夫',{'mouth':'flat'}),('tienu','铁奴',{'mouth':'none'}),('ztie2','斗篷底下',{'eyes':'half','mouth':'flat','blush':0}),('lfy','厉飞雨',{}),('qx0','七玄门师兄',{})):
    im=figim(k,440,**dict(dict(eyes='open',mouth='smile'),**o)).astype(np.float32); al=im[...,3:]/255; q=(np.full((*im.shape[:2],3),(214,232,240),np.float32)*(1-al)+im[...,:3]).clip(0,255).astype(np.uint8); c=q.shape[1]//2; L.append(q[:,max(0,c-200):c+200])
cv2.imwrite('ren.jpg',np.vstack([np.hstack(L[:4]),np.hstack(L[4:])]))
