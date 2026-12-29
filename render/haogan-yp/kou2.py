import cv2,numpy as np,sys,os,collections
S=sys.argv[2];L=collections.defaultdict(list)
for l in open('/tmp/lista.txt'): k,i,w,f=l.split();L[int(k)].append((int(i),w,int(f)))
out=sys.argv[1];os.makedirs(out,exist_ok=True)
for k,v in L.items():
    a=f'{S}/K{k:04d}/q{2*k:04d}.jpg';b=f'{S}/W{k:04d}/q{2*k+1:04d}.jpg'
    if not(os.path.exists(a) and os.path.exists(b)): continue
    B=cv2.imread(a).astype(np.float32);W=cv2.imread(b).astype(np.float32);al=np.clip(1-(W-B).mean(2)/255.,0,1);al=np.clip((al-.05)/.90,0,1);c=np.minimum(B,al[...,None]*255);im=np.dstack([c,al*255]).astype(np.uint8)
    for i,w,f in v:
        cx=int(round(960+(-1.8,-.6,.6,1.8)[i]*390));q=im[:,max(0,cx-234):cx+234];cv2.imwrite(f'{out}/{w}{f:04d}.png',q)
