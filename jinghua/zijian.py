# 自检：捏人的省略算法和完整算法逐点比，必须 0。改过 pt.cpp 就跑一遍：python3 zijian.py 30 196 290
import sys,time; fs=sys.argv[1:] or ['0']; sys.argv=['x','f','0','1','1','1920','1080']
from kuai2 import *
from pai import start
import ren as RN
start(); L.freeze(); bad=0
for f in fs:
    for fi in(.6,1.2,2.4):
        L.thaw(); RN.KEEP=None; RN.FINE=fi; L.dbg(1); RN.ren(f'{int(f):03d}',near=0); b=L.dbg(0); L.thaw(); t=time.time(); RN.ren(f'{int(f):03d}',near=0); print('帧',f,'粗细',fi,'对不上的点',b,'捏人%.1f秒'%(time.time()-t),flush=True); bad+=b
print('自检',bad)
