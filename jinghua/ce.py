import sys,time;sys.argv=['pian.py','f','200','201','1','1920','1080','28']
import pian;from pian import *
W,H=1920,1080;t=time.time();start();basemats();mats2();mat('水迹',c='#2a2622',ro=.08);room(Scn(near=0));L.grime(C.c_float(1.));sky((.09,.11,.14),(.20,.27,.38),0.);L.neeall(1);L.build();L.freeze();print('搭场景(每台机器一次) %.1f'%(time.time()-t))
f=200;S=SBt(f);L.thaw();ready(S,W,H,.62);RN.KEEP=None;t=time.time();dynB(f);print('捏人和水 %.1f'%(time.time()-t));t=time.time();L.build_dyn();print('建索引 %.1f'%(time.time()-t))
e,tt,fv,ap,fd,ex=cam(S)
for spp in(4,28):t=time.time();a=shoot(e,tt,fv,W,H,spp,ap,fd,seed=7,mb=6);print('光线',spp,'%.1f'%(time.time()-t))
t=time.time();x=clean(a,.55,6);print('去噪 %.1f'%(time.time()-t));t=time.time();crisp(film(x,ex,bloom=.05),.8);print('调色 %.1f'%(time.time()-t))
