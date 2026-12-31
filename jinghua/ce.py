import sys,time,os
SH=sys.argv[1];sys.argv=['pian.py','f','200','201','1','1920','1080','28']
import pian,pyoidn;from pian import *
W,H=1920,1080;t=time.time();start();basemats();mats2();mat('水迹',c='#2a2622',ro=.08)
if SH=='A':sceneA()
else:room(Scn(near=0));L.grime(C.c_float(1.));sky((.09,.11,.14),(.20,.27,.38),0.)
L.neeall(1);L.build();L.freeze();print('搭场景 %.1f'%(time.time()-t),flush=True);os.makedirs('../ce',exist_ok=True)
def od(a):
    c,al,no=[np.ascontiguousarray(a[i],np.float32) for i in range(3)];al=np.clip(al,0,1);al=pyoidn.denoise(al);no=pyoidn.denoise(no) if 0 else no
    return pyoidn.denoise(c,albedo=np.ascontiguousarray(al,np.float32),normal=no,hdr=True)
for f in ((40,41,42) if SH=='A' else (200,201,202)):
    S=A_ if SH=='A' else SBt(f);t=time.time();L.thaw()
    if SH=='A':ready(S,W,H);dynA(f)
    else:ready(S,W,H,.62);RN.KEEP=None;dynB(f)
    t1=time.time();L.build_dyn();t2=time.time();print(f,'捏人水 %.1f 建索引 %.1f'%(t1-t,t2-t1),flush=True);e,tt,fv,ap,fd,ex=cam(S)
    for spp,mb in((4,3),(6,4),(10,4)):
        t=time.time();a=shoot(e,tt,fv,W,H,spp,ap,fd,seed=7,mb=mb);t1=time.time();x=np.asarray(od(a));t2=time.time();im=crisp(film(x,ex*1.02,bloom=.05,sat=1.06),.8);print('  采样',spp,'光线 %.1f AI去噪 %.1f 调色 %.1f'%(t1-t,t2-t1,time.time()-t2),flush=True);cv2.imwrite(f'../ce/{SH}{f}_{spp}.jpg',im[...,::-1],[1,95])
