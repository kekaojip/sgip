"""进程内用 librsvg 画 SVG，省掉每次起进程"""
import ctypes as C,numpy as np
from ctypes.util import find_library as fl
def _l(*n):
    for q in n:
        try:return C.CDLL(q)
        except OSError:pass
    raise OSError(n)
R=_l('librsvg-2.so.2');K=_l('libcairo.so.2','/usr/lib/cairo-ubuntu/libcairo.so.2.11800.0','/usr/lib/x86_64-linux-gnu/libcairo.so');G=_l('libgobject-2.0.so.0');P=C.c_void_p
for f,a,r in ((R.rsvg_handle_new_from_data,[C.c_char_p,C.c_size_t,P],P),(R.rsvg_handle_render_cairo,[P,P],C.c_int),(K.cairo_image_surface_create_for_data,[P,C.c_int,C.c_int,C.c_int,C.c_int],P),(K.cairo_create,[P],P),(K.cairo_destroy,[P],None),(K.cairo_surface_destroy,[P],None),(K.cairo_surface_flush,[P],None),(G.g_object_unref,[P],None)):f.argtypes=a;f.restype=r
R.rsvg_handle_set_flags if hasattr(R,'rsvg_handle_set_flags') else 0
def svg(s,W,H):
    """→ RGBA float32，颜色已乘透明度"""
    b=s.encode();h=R.rsvg_handle_new_from_data(b,len(b),None);assert h,'svg 坏了';a=np.zeros((H,W,4),np.uint8);sf=K.cairo_image_surface_create_for_data(a.ctypes.data,0,W,H,W*4);c=K.cairo_create(sf);R.rsvg_handle_render_cairo(h,c);K.cairo_surface_flush(sf);K.cairo_destroy(c);K.cairo_surface_destroy(sf);G.g_object_unref(h)
    return np.ascontiguousarray(a[...,[2,1,0,3]].astype(np.float32)/255)
