# 走路检查片：前 3.4 秒侧面跟拍，后面正面迎着走。200 帧以内
from film import *;import film as f
N=165;CUT=85;v=.78;D0=np.array([-.98,-.2]);D0=D0/np.linalg.norm(D0)
def setup(i):
    if i<CUT:t=i/25;d=v*t;P=np.array([1.9,5.4])+D0*d;yaw=math.atan2(*D0);pd=d-1.05;Q=np.array([1.9,5.4])+D0*pd;cen=P-D0*.42
    else:t=(i-CUT)/25;dr=np.array([math.sin(math.pi-.55),math.cos(math.pi-.55)]);d=v*t;P=np.array([-.3,8.2])+dr*d;yaw=math.atan2(*dr);Q=P-dr*.75+np.array([dr[1],-dr[0]])*-.62;pd=d;cen=P
    if i<CUT:c=cen+np.array([-.2,-1])*3.1;ya=math.atan2(*(cen-c));dis=np.linalg.norm(cen-c);foc=1600;hg=.55;cy=.84
    else:ya=-.40+.10*t/3;dis=3.5+.0*t;c=cen-np.array([math.sin(ya),math.cos(ya)])*dis;foc=1650;hg=.55;cy=.88
    gy=H(*cen);return t,d,P,yaw,pd,Q,np.array([c[0],gy+hg,c[1],ya,math.atan2(-hg,dis)-math.atan((.5-cy)*1080/foc)],F),foc
def petgait(d,t,wk=1):
    C=.44;ph=2*math.pi*d/C;L=[]
    for fz in(0,.5,.5,0):q=(d/C+fz)%1;a=.11*wk;L.append((a*(1-4*q),0) if q<.5 else(-a*math.cos(math.pi*(q-.5)*2),.045*wk*math.sin(math.pi*(q-.5)*2)))
    return dict(legs=tuple(L),bob=-.010*math.cos(2*ph-1)*wk,pitch=2*math.cos(ph*2)*wk,roll=2*math.sin(ph)*wk,bend=4*math.sin(ph)*wk,headyaw=-4*math.sin(ph)*wk,headup=3,tail=(7*math.sin(ph-.8)*wk,5*math.sin(ph*2)*wk),blink=blink(t,(1.6,)))
class S2(Stage):
    def frame(s,i,W=1920,Hh=1080,extra=16):
        t,d,P,yaw,pd,Q,c,foc=setup(i);o=walk(d,1.);cy,sy=math.cos(yaw),math.sin(yaw);w=WIND(t);o['wind']=np.array([w[0]*cy-w[2]*sy,0,w[0]*sy+w[2]*cy-.5]);o['blink']=blink(t,(1.4,2.5));g0=H(*P)
        for k in('footR','footL'):a=list(o[k]);sx=(.092 if k[-1]=='R' else -.092)+a[0];a[1]+=H(P[0]+sx*cy+a[2]*sy,P[1]-sx*sy+a[2]*cy)-g0;o[k]=tuple(a)
        s.p.pose(o,t);s.q.pose(petgait(pd,t),t);M=xf((P[0],g0-.012,P[1]),yaw);M2=xf((Q[0],H(*Q)-.008,Q[1]),yaw);inst(None,s.world(t)+s.p.inst(M)+s.q.inst(M2))
        st=[];dr=np.array([math.sin(yaw),math.cos(yaw)])
        for k in range(-8,40):
            e=k*STEP
            if e>d-STEP*.15:break
            p=P-dr*(d-e-STEP*.56);sd=1 if k%2==0 else -1;st.append((p[0]+dr[1]*sd*.075,p[1]-dr[0]*sd*.075,*dr))
        st=np.array(st,F);im=np.zeros((Hh,W,3),F);lib.render(W,Hh,fp(c),ct.c_float(foc*W/1920),ct.c_float(t),len(st),fp(st),fp(np.array([P[0],0,P[1]],F)),extra,ct.c_float(.04),fp(im));return post(im)
if __name__=='__main__':
    S=S2()
    if sys.argv[1]=='at':cv2.imwrite(sys.argv[2],np.vstack([np.hstack([S.frame(int(a),640,360,5) for a in sys.argv[k:k+3]]) for k in range(3,len(sys.argv),3)]),[1,92])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o+'.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(np.ascontiguousarray(S.frame(i)).tobytes())
        p.stdin.close();sys.exit(p.wait())
