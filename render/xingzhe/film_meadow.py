# 草原短片：行者背影往前走，风一阵阵过草，走近时鹿抬头。6 秒
from meadow import *
from walker import Walker
FPS=25;DUR=6.
class Stage:
    def __init__(s):s.S=Meadow();s.w=Walker()
    def cam(s,t):
        z=-22.5+.62*t;x=.55+.10*t;return np.array([x,H(0,-3)+4.35,z,-.022,-.135],F),1500.
    def frame(s,t,W=1920,Hh=1080,extra=8):
        V_=.95;d=V_*t+.2;x,z=.05,-.6+d;s.w.pose(d,1.,t,(.75,.1));M=xf((x,H(x,z)-.03,z),0.);s.S.draw(s.w.inst(M),t);c,f=s.cam(t);im=np.zeros((Hh,W,3),F);st=np.array([[99,99,0,1]],F);mp=np.array([x,0,z],F)
        lib.render(W,Hh,fp(c),ct.c_float(f*W/1920),ct.c_float(t),1,fp(st),fp(mp),extra,ct.c_float(.05),fp(im));return grade(im)
if __name__=='__main__':
    sc=float(sys.argv[1]);W=int(1920*sc)//2*2;Hh=int(1080*sc)//2*2;S=Stage();I=[]
    for a in sys.argv[3:]:t0=time.time();I.append(S.frame(float(a),W,Hh));print(a,'%.1fs'%(time.time()-t0),flush=True)
    cv2.imwrite(sys.argv[2],np.vstack(I),[1,93])
