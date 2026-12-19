# 灵光特效：画在渲好的画面上，位置用真实的三维点投影。im 是 uint8 BGR，c 是镜头 [x,y,z,yaw,pitch]，foc 是 1920 宽时的焦距
import numpy as np,cv2,math
def proj(c,foc,P,W=1920,H=1080):
    P=np.atleast_2d(np.asarray(P,float))-np.array(c[:3]);ya,pi=c[3],c[4];Fw=np.array([math.sin(ya)*math.cos(pi),math.sin(pi),math.cos(ya)*math.cos(pi)]);R=np.array([math.cos(ya),0,-math.sin(ya)]);U=np.cross(Fw,R);z=np.maximum(P@Fw,.05);f=foc*W/1920;return np.stack([W/2+P@R*f/z,H/2-P@U*f/z],1),f/z
class Glow:
    """先 add 各种光，最后 put 一次叠到画面上"""
    def __init__(s,im,c,foc):s.im=im;s.c=c;s.foc=foc;s.H,s.W=im.shape[:2];s.L=np.zeros((s.H,s.W,3),np.uint8)
    def p(s,P):return proj(s.c,s.foc,P,s.W,s.H)
    def line(s,P,w,col,a=1.): # 一串三维点，w 是米，两头尖
        q,k=s.p(P);n=len(q);col=np.array(col[::-1])*255
        for i in range(n-1):
            e=math.sin(math.pi*(i+.5)/(n-1))**.6;cv2.line(s.L,tuple(int(v*16) for v in q[i]),tuple(int(v*16) for v in q[i+1]),tuple(float(v) for v in np.clip(col*a*e,0,255)),max(1,int(w*k[i]*e)),cv2.LINE_AA,4)
    def trail(s,P,w,col,a=1.): # 剑光拖尾：从旧到新，越新越亮
        q,k=s.p(P);n=len(q);col=np.array(col[::-1])*255
        for i in range(n-1):e=(i+1)/n;cv2.line(s.L,tuple(int(v*16) for v in q[i]),tuple(int(v*16) for v in q[i+1]),tuple(float(v) for v in np.clip(col*a*e,0,255)),max(1,int(w*k[i]*e)),cv2.LINE_AA,4)
    def dot(s,P,r,col,a=1.):
        q,k=s.p(P)
        for (x,y),z in zip(q,k):cv2.circle(s.L,(int(x*16),int(y*16)),max(8,int(r*z*16)),tuple(float(v) for v in np.clip(np.array(col[::-1])*255*a,0,255)),-1,cv2.LINE_AA,4)
    def ring(s,C,r,w,col,a=1.,gnd=None,n=90): # 贴地的一圈；gnd(x,z) 给地面高度
        t=np.linspace(0,2*np.pi,n);P=np.stack([C[0]+r*np.cos(t),0*t+C[1],C[2]+r*np.sin(t)],1)
        if gnd is not None:P[:,1]=gnd(P[:,0],P[:,2])+.01
        q,k=s.p(P);cv2.polylines(s.L,[np.round(q*16).astype(np.int32)],True,tuple(float(v) for v in np.clip(np.array(col[::-1])*255*a,0,255)),max(1,int(w*k.mean())),cv2.LINE_AA,4)
    def motes(s,C,r,h,n,t,col,seed=1,a=1.): # 往上飘的光点
        g=np.random.default_rng(seed).random((n,4));u=(g[:,0]+t*(.25+.25*g[:,1]))%1;an=g[:,2]*6.283+t*.8+u*2;R=r*(.35+.65*g[:,3])*(1-.5*u)
        for i in range(n):s.dot([[C[0]+R[i]*math.cos(an[i]),C[1]+h*u[i],C[2]+R[i]*math.sin(an[i])]],.006+.008*g[i,1],col,a*math.sin(math.pi*u[i]))
    def put(s,k=1.,mask=None):
        L=s.L if mask is None else cv2.bitwise_and(s.L,s.L,mask=mask);q=cv2.resize(L,(s.W//4,s.H//4),interpolation=cv2.INTER_AREA);b=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),s.W/480),1.1,cv2.GaussianBlur(q,(0,0),s.W/120),1.6,0);im=cv2.addWeighted(s.im,1,cv2.resize(b,(s.W,s.H)),k,0);return cv2.addWeighted(im,1,L,.85*k,0)
def speedlines(im,x,y,a,seed=0,n=46): # 出招那一下的速度线，白色，朝 (x,y) 收
    H,W=im.shape[:2];g=np.random.default_rng(seed);o=im.copy()
    for i in range(n):
        t=(i+g.random())/n*6.283;d=np.array([math.cos(t),math.sin(t)]);r0=(.40+.16*g.random());p=np.array([x+d[0]*W*r0,y+d[1]*H*r0*1.1]);q=p+np.array([d[0]*W,d[1]*H])*.9;m=np.array([-d[1],d[0]])*(3+8*g.random());cv2.fillPoly(o,[np.round(np.stack([p,q+m,q-m])*4).astype(np.int32)],(255,255,255),cv2.LINE_AA,2)
    return cv2.addWeighted(o,a,im,1-a,0)
