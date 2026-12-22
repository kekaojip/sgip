# python3 film.py 起帧 止帧 名.mp4 | python3 film.py at 图.jpg 比例 秒…
import sys,subprocess
from demo import *
import sea
from sea import *
Z0=-9.7;X1=.35;PUFF=[(1.20,.0,7),(1.30,.12,9),(1.42,.28,9),(1.55,.40,7),(2.99,.0,10),(3.73,.0,4),(4.04,.0,4),(4.36,.0,4),(4.86,-.15,8)]+[(.18*i+.06,None,3) for i in range(1,6)]
fx0=pos(20)[0]
k_=lambda t,a,b:ez((t-a)/(b-a))
def cam(t): # 全景跟进来 → 他看见你时推近 → 跪下后再慢慢凑近
    a=np.array([1.35,1.62,-15.6,-.55,1.62,1300.]);b=np.array([1.05,1.50,-14.1,-.05,1.20,1360.]);c=np.array([.95,1.62,-13.5,.10,.98,1420.]);p=a+(b-a)*k_(t,1.5,3.1);p=p+(c-b)*k_(t,4.6,8.6)
    x,y,z,tx,ty,f=p;y+=.010*math.sin(t*1.1);x+=.012*math.sin(t*.8+1);g=H(.35,Z0);d=np.array([tx-x,Z0-z]);return [x,g+y,z,math.atan2(*d),math.atan2(ty-y,np.linalg.norm(d))],f
def proj(p,c,f1,W,Hh):
    ya,pi=c[3],c[4];fw=np.array([math.sin(ya)*math.cos(pi),math.sin(pi),math.cos(ya)*math.cos(pi)]);rt=np.array([math.cos(ya),0,-math.sin(ya)]);up=np.cross(fw,rt);q=np.array(p)-c[:3];d=q@fw;return W/2+q@rt/d*f1,Hh/2-q@up/d*f1,f1/d
def dust(im,t,c,f,W,Hh):
    f1=f*W/1920;L_=np.zeros((Hh//2,W//2),F)
    for n,(t0,x0,m) in enumerate(PUFF):
        u=(t-t0)/.75
        if not 0<u<1:continue
        r=np.random.default_rng(n);x=X1+((pos(t0)[0]-fx0) if x0 is None else x0-.0)
        for i in range(m*2):
            sx=r.uniform(-1,1);e=1-(1-u)**2.6;px=x+sx*(.16+.42*e*m/9)+.10*(x0 is not None and t0<1.6)*e;py=r.uniform(.0,.05)+r.uniform(.04,.20)*e*m/9*1.3;R=r.uniform(.035,.085)*(.5+1.1*e)*(.7+m/22);X,Y,s=proj((px,H(px,Z0)+py,Z0-.12),c,f1,W,Hh);T_=np.zeros_like(L_);cv2.circle(T_,(int(X*8),int(Y*8)),max(1,int(R*s*8)),1.,-1,cv2.LINE_AA,4);L_=L_+(1-L_)*T_*.20*(1-u)**1.3
    if L_.max()<=0:return im
    a=cv2.resize(cv2.GaussianBlur(L_,(0,0),W/480),(W,Hh))[...,None];return (im*(1-a)+np.array([176,205,222],F)*a+.5).astype(np.uint8)
def shot(isl,t,W=1920):
    s=A.at(t);q=draw(s,'lai',holdR=CS.conch,fR='fist');x=X1+s['X']-fx0;c,f=cam(t);sea._rl.clear();w=dict(kind='x',o={},xz=(x,Z0),flip=0,up=s['up'],size=1.,img=q,head=head_px(s));Hh=W*9//16
    return dust(real(isl,t,c,f,[w],W,14 if W>1300 else 6),t,np.array(c),f,W,Hh)
if __name__=='__main__':
    S=Isle(1)
    if sys.argv[1]=='at':
        W=int(1920*float(sys.argv[3]))//2*2;I=[shot(S,float(t),W) for t in sys.argv[4:]];I+=[I[0]*0]*(-len(I)%2);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,93])
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(shot(S,i/25).tobytes())
        p.stdin.close();assert p.wait()==0
