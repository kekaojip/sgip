import huo,pup,numpy as np,cv2
o=[]
KS=[dict(sm=.2),dict(es=1.35,br=1,mo=.6),dict(ba=1.2,mo=.7,sm=-.9),dict(ba=1.2,sm=-.9),dict(eo=-1,sm=1.2),dict(es=1.3,br=.8),dict(mo=.5,sm=.4)]
for i,w in enumerate(list(huo.WHO)[:14]):
    st=dict(pup.Actor(w,[(0,dict(psi=[10,-8][i%2],aR=-1.35 if i%2==0 else -.1,eR=-1.7 if i%2==0 else -.2,**KS[i%7]))],1.,lambda t:(0,0)).at(.8))
    im,x,y=huo.draw(st,w,huo.phone if i%2==0 else None,sc=1.); c=np.full((520,330,3),(214,232,250),np.uint8); h,ww=im.shape[:2]; ox=165-(huo.FX-x); oy=500-(huo.FY-y)
    a0,a1=max(0,-ox),min(ww,330-ox); b0=max(0,-oy); s=im[b0:,a0:a1]; r=c[oy+b0:oy+h,ox+a0:ox+a1]; r[:]=s[...,:3]+r*(1-s[...,3:]/255.); o.append(c)
cv2.imwrite('/tmp/h1.png',np.vstack([np.hstack(o[:7]),np.hstack(o[7:])]))
