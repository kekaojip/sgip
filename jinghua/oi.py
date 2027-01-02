# 英特尔 AI 去噪，直接调官方程序（不用装 pyoidn）。OIDN 环境变量指到解压后的文件夹
import ctypes as C,numpy as np,os,glob
D_=os.environ.get('OIDN') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','oidn')
def _ld():
    l=D_+'/lib/';fs=sorted(glob.glob(l+'libtbb.so*'))+[l+'libOpenImageDenoise_core.so.2.3.3']
    for f in fs:
        try:C.CDLL(f,C.RTLD_GLOBAL)
        except OSError:pass
    return C.CDLL(l+'libOpenImageDenoise.so.2')
O=_ld();V=C.c_void_p
for n,r,a in(('oidnNewDevice',V,[C.c_int]),('oidnCommitDevice',None,[V]),('oidnNewFilter',V,[V,C.c_char_p]),('oidnSetSharedFilterImage',None,[V,C.c_char_p,V,C.c_int]+[C.c_size_t]*5),('oidnSetFilterBool',None,[V,C.c_char_p,C.c_bool]),('oidnSetFilterInt',None,[V,C.c_char_p,C.c_int]),('oidnCommitFilter',None,[V]),('oidnExecuteFilter',None,[V]),('oidnReleaseFilter',None,[V]),('oidnGetDeviceError',C.c_int,[V,C.POINTER(C.c_char_p)])):f=getattr(O,n);f.restype=r;f.argtypes=a
DV=O.oidnNewDevice(1);O.oidnCommitDevice(DV)
def _run(imgs,hdr,q=6,clean=0):
    h,w=imgs['color' if 'color' in imgs else 'albedo'].shape[:2];out=np.empty((h,w,3),np.float32);f=O.oidnNewFilter(DV,b'RT');keep=[]
    for k,v in imgs.items():v=np.ascontiguousarray(v,np.float32);keep.append(v);O.oidnSetSharedFilterImage(f,k.encode(),v.ctypes.data,3,w,h,0,0,0)
    O.oidnSetSharedFilterImage(f,b'output',out.ctypes.data,3,w,h,0,0,0);O.oidnSetFilterBool(f,b'hdr',hdr);O.oidnSetFilterInt(f,b'quality',q)
    if clean:O.oidnSetFilterBool(f,b'cleanAux',True)
    O.oidnCommitFilter(f);O.oidnExecuteFilter(f);O.oidnReleaseFilter(f);m=C.c_char_p();e=O.oidnGetDeviceError(DV,C.byref(m))
    if e:raise RuntimeError(m.value)
    return out
def denoise(c,alb,nor,q=6):
    """q 6 最好 5 一般 4 快"""
    return _run(dict(color=c,albedo=np.clip(alb,0,1),normal=nor),True,q)
