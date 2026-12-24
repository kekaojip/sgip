# -*- coding: utf-8 -*-
"""真三维运镜：一条连续的飞行路线 + 动态模糊。from yunjing import * 要放在 from leng import * 后面。
@fei(镜号,场景,光,[(秒,相机x,y,z,看向x,y,z,焦距),…])   秒从本镜开头算。"""
from leng import *
import lib6,kit
from scipy.interpolate import PchipInterpolator
from world import look_at
_t0=lib6.track; _f0=lib6.frame
class Lu: # 路线：关键点之间平滑过去，不在每个点上停一下
    def __init__(s,k): k=[tuple(a) for a in k]; s.t=[a[0] for a in k]; s.f=PchipInterpolator(s.t,np.array([a[1:] for a in k],float),axis=0)
    def __call__(s,u): return look_at(*[float(v) for v in s.f(min(s.t[-1],max(s.t[0],u)))])
def fei(n,st,li,lu,foc=5,mo=.5): # lu 可以是关键点，也可以直接给函数 秒→相机。mo 快门开多久（一格的几成），越大越糊
    L=lu if callable(lu) else Lu(lu)
    def dec(fn): kit.tk(n,0,n+1,0,st,li,[(n,0,L(0),foc)])(fn) if n+1<len(kit.E_) else kit.tk(n,0,n,1,st,li,[(n,0,L(0),foc)])(fn); kit.SH[-1].update(lu=L,mo=mo); return fn
    return dec
_SL,_SS=int(os.environ.get('SPPL','0')),int(os.environ.get('SPP','22')) # 镜头在飞的画面糊，底图可以省一点
def track(s,t):
    if _SL and getattr(kit,'V',None) is not None: kit.V.spp=_SL if 'lu' in s else _SS
    return (s['lu'](t-s['t0']),s['cams'][0][2]) if 'lu' in s else _t0(s,t)
lib6.track=track
def kuai(s,t): # 这一格里画面会挪多少像素，按它决定叠几层
    a,b=s['lu'](t-s['t0']),s['lu'](min(s['t1'],t+.04)-s['t0']); return (abs(a[3]-b[3])+abs(a[4]-b[4]))*a[5]+math.dist(a[:3],b[:3])*a[5]/5
def frame(t):
    s=next((s for s in kit.SH if t<s['t1']-1e-6),kit.SH[-1])
    if 'lu' not in s or os.environ.get('NOMB'): return _f0(t)
    n=min(int(os.environ.get('MB','12')),max(1,int(kuai(s,t)*s['mo']/6)))
    if n<2: return _f0(t)
    A=None
    for k in range(n): q=_f0(min(t+.04*s['mo']*k/n,s['t1']-1e-4)).astype(np.float32); A=q if A is None else A+q
    V=kit.V; V.out[:]=(A/n+.5).astype(np.uint8); return V.out
lib6.frame=frame
def rao(cx,cy,cz,r,a0,a1,y0,y1,f0,f1,d,mode=lambda u:u): # 绕着一个点转。角度 0 在正前方，正数往右
    def L(u): k=mode(min(1,max(0,u/d))); a=math.radians(a0+(a1-a0)*k); R=r if not isinstance(r,tuple) else r[0]+(r[1]-r[0])*k; return look_at(cx+R*math.sin(a),y0+(y1-y0)*k,cz-R*math.cos(a),cx,cy,cz,f0+(f1-f0)*k)
    return L
def xiqu(cx,cy,cz,d0,d1,f0,d,y=None,mode=ease): # 希区柯克变焦：人不变大小，背景往后跑（d1<d0）或者压过来
    def L(u): k=mode(min(1,max(0,u/d))); D=d0+(d1-d0)*k; return look_at(cx,cy if y is None else y,cz-D,cx,cy,cz,f0*D/d0)
    return L
shua=lambda k:1-(1-k)**3 # 冲进来再稳住
def tongkong(c,u,x,y,Z=60.): # 往一个点里钻：u 0→1
    u>0 and c.post(lambda V:_tk(V,u,x,y,Z))
def _tk(V,u,x,y,Z): z=Z**(u**1.6); k=min(1,u*1.7); X,Y=x+(960-x)*k,y+(540-y)*k; V.out[:]=cv2.warpAffine(V.out,np.float32([[z,0,X-z*x],[0,z,Y-z*y]]),(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def kai(c,u,x=960,y=540): # 从一个圆孔里张开
    def f(V):
        r=1250*u**1.5
        if r>1240: return
        m=np.zeros((270,480),np.uint8); cv2.circle(m,(x//4,y//4),max(0,int(r/4)),255,-1,cv2.LINE_AA); m=cv2.resize(cv2.GaussianBlur(m,(0,0),2),(1920,1080)); V.out[:]=cv2.multiply(V.out,cv2.merge([m]*3),scale=1/255)
    u<1 and c.post(f)
def hei(c,k=.115): # 上下黑边
    h=int(1080*k); c.post(lambda V:(V.out.__setitem__(slice(0,h),0),V.out.__setitem__(slice(1080-h,1080),0)))
