# 沙漠短片：行者背影翻过沙脊，往岩山走，身后留一串脚印。6 秒
from desert import *
from walker import Walker
FPS=25;DUR=6.
class Stage:
    def __init__(s):lib.setscene(2);lib.setL(ct.c_float(-.86),ct.c_float(.31),ct.c_float(.06),0);s.S=build();s.more();s.w=Walker();s.z0=7.6
    def more(s): # 仙人掌脚下多种几丛，前景才不空
        S=s.S;R=np.random.default_rng(3);A=lambda m,k=2:add(m,k);po=[A(poppy(i,9)) for i in(21,22)];sh=[A(shrub(24,(.60,.67,.60),30,.55)),A(shrub(25,(.66,.60,.42),18,.5,46))];ag=A(agave(26,40),0);dr=[A(tuft(i,70,.55,(.58,.44,.28),(.93,.80,.55),.006,1.1,.08,.4)) for i in(27,28)]
        for m,x,z,k,w in((po[0],-2.7,1.0,1.7,.6),(po[1],-2.0,.3,1.5,.6),(sh[0],-7.2,.3,1.9,.35),(sh[0],-6.6,2.6,1.3,.35),(ag,-4.4,1.6,1.7,0),(ag,-3.6,.5,1.1,0),(dr[0],-3.7,2.2,1.7,1),(dr[1],-1.3,2.0,1.2,1),(dr[0],-4.9,.3,1.3,1),(sh[1],-3.2,8.6,1.4,.35),(sh[0],-4.2,9.0,1.5,.35),(dr[1],-2.4,9.2,1.2,1),(po[0],6.6,1.6,1.4,.6),(dr[0],7.6,2.6,1.5,1),(sh[1],8.3,1.2,1.5,.35),(dr[1],5.9,.6,1.2,1)):S.st.append((m,xf((x,H(x,z)-.02,z),R.uniform(0,6),k),(1,1,1),w))
    def cam(s,t):
        z=-11.4+.55*t;return np.array([.35+.08*t,H(0,2)+4.9,z,-.012,-.118],F),1290.
    def frame(s,t,W=1920,Hh=1080,extra=12):
        d=.88*t+.2;x,z=0.,s.z0+d;S=s.S;s.w.pose(d,1.,t,(.95,.15));M=xf((x,H(x,z)-.015,z),0.);L=[];g=.75+.35*math.sin(t*.8+.6)
        for m,Q,tn,sw in S.st:
            if m==S.sw or 455<Q[2,3]<520 and abs(Q[0,3]+85)<40:continue   # 这一片不要巨剑
            if sw:a,b=Q[0,3],Q[2,3];w=sw*(.16*g+.10*math.sin(t*2.6-a*.5-b*.2)*g+.04*math.sin(t*6.1-a*2.1+b));Q=Q.copy();Q[0,1]+=w*Q[1,1];Q[2,1]+=.3*w*Q[1,1]
            L.append((m,Q,tn,0))
        inst(None,L+s.w.inst(M));st=[]
        for i in range(-14,40):
            q=i*.64
            if q>d-.30:break
            st.append((x+(.095 if i%2==0 else -.095),s.z0+q,0.,1.))
        st=np.array(st,F);c,f=s.cam(t);im=np.zeros((Hh,W,3),F);mp=np.array([x,0,z],F);lib.render(W,Hh,fp(c),ct.c_float(f*W/1920),ct.c_float(t),len(st),fp(st),fp(mp),extra,ct.c_float(.04),fp(im));return post(im)
if __name__=='__main__':
    sc=float(sys.argv[1]);W=int(1920*sc)//2*2;Hh=int(1080*sc)//2*2;S=Stage();I=[]
    for a in sys.argv[3:]:t0=time.time();I.append(S.frame(float(a),W,Hh));print(a,'%.1fs'%(time.time()-t0),flush=True)
    cv2.imwrite(sys.argv[2],np.vstack(I),[1,93])
