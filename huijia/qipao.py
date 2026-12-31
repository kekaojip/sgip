# 气泡：跟着说话的人的头走。python3 qipao.py 进.mp4 声.wav 出.mp4 动作目录 xc15|j6
import sys,re,json,subprocess,numpy as np
from PIL import Image
src=open('/root/jin/he.py').read();src=src[:src.index("for n in [")];
import types,os
os.chdir('/root/jin');A=sys.argv[:];sys.argv=A[:1];exec(src);sys.argv=A
_,vi,au,vo,dg,kd=A;Y=-6.5
Y=-6.44;BF=Y+5.98;BX_=-2.4;BZ1=-9.55
CAM={'j6':{'a':(0,84,(.9,Y+1.5,-1.9),37.,.61,0.,29.5),'b':(84,137,(2.3,Y+.7,1.4),20.,.50,-.12,13.5),'c':(137,223,(1.7,Y+.7,1.9),22.,.50,-.30,20.)},
 'xc15':{'1':(0,134,(-2.72,BF+1.08,BZ1-.5),13.5,.33,.30,13.2),'2':(134,242,(-.6,Y+1.4,-1.9),28.,.50,.30,25.5),'3':(242,300,(6.2,Y+4.6,4.4),15.,.40,-.42,25.),'4':(300,360,(.9,Y+1.5,-1.9),37.,.61,0.,29.5)}}
EC=((-.4,Y+.7,-1.1),15.5,.93,np.pi+.05,27.)
CAM['xc16']={'A':(0,48,(-.2,Y,-2.2),13.1,.80,-2.84,40.),'B':(48,96,(2.3,Y+.7,1.4),20.,.50,-.12,13.5),'C':(96,168,(1.7,Y+.7,1.9),22.,.50,-.30,20.),'Q':(168,192,*EC),'D':(192,264,(-2.95,BF+.98,BZ1-.5),13.5,.27,.26,10.6),'E':(264,360,*EC)}
CAM=CAM[kd]
W,H=1920,1080
def proj(p,f):
    c=[v for v in CAM.values() if v[0]<=f<v[1]][0];_,_,t,D,pt,yw,fv=c;t=np.array(t);e=t+D*np.array([np.sin(yw)*np.cos(pt),np.sin(pt),np.cos(yw)*np.cos(pt)]);F=(t-e)/np.linalg.norm(t-e);R=np.cross(F,[0,1,0]);R/=np.linalg.norm(R);U=np.cross(R,F);v=np.asarray(p,float)-e;z=v@F;s=H/2/np.tan(np.radians(fv/2));return W/2+v@R/z*s,H/2-v@U/z*s
def heads(f):return np.load(f'{dg}/f{f:03d}.npz')['head.m'][:,:3,3]
def head(i,f):return proj(heads(f)[i]+[0,.36,0],f)
# (起帧 止帧 谁 字 字号 往右偏 往上抬)
B={'j6':[(34,62,'a1','什么东西？！',34,60,60),(50,82,'a2','快跑！',40,-50,62),(106,136,-6,'等等我！',50,90,96),(141,171,-5,'快上来！',44,110,92),(150,186,-1,'等等我！',46,-120,92),(188,221,-3,'快骑啊！',46,-60,100)],
 'xc15':[(148,182,'s1','今天的菜新鲜！',34,-110,80),(190,228,'s2','给我来两斤',34,90,84),(254,299,('px',868,412),'滋滋滋……',44,-60,120),(330,360,'q','演习？',40,0,64)]
 ,'xc16':[(8,44,'r1','快跑！',52,40,90),(62,92,-6,'等等我！',50,90,96),(98,130,-5,'快上来！',44,110,92),(106,146,-1,'等等我！',46,-130,92),(251,264,('dog',BX_+.50,BF+1.22,BZ1-.05),'汪！',92,150,120)]}[kd]
def pick(tag,a,b):
    want={'a1':(1060,560),'a2':(800,640),'s1':(320,690),'s2':(500,640),'q':(1000,560),'r1':(1010,330)}[tag];h0,h1=heads(a+4),heads(b-4);best=None
    for i in range(1,61):
        try:p,q=proj(h0[i],a+4),proj(h1[i],b-4)
        except IndexError:break
        if h1[i][1]<-40 or not(150<q[0]<1770 and 260<q[1]<1000):continue
        d=np.hypot(p[0]-want[0],p[1]-want[1])
        if best is None or d<best[0]:best=(d,i)
    print(tag,best);return best[1]
B=[(a,b,pick(w,a,b) if isinstance(w,str) else w,*r) for a,b,w,*r in B]
def draw(im,f):
    for a,b,w,txt,sz,dx,up in B:
        if not a<=f<b:continue
        k=(f-a)/4;s=min(1,k*(1.9-.9*k)) if k<1 else 1.;s=max(.35,s)
        if b-f<3 and b<350 and txt!='汪！':s*=(b-f)/3*.4+.6
        x,y=(proj(w[1:],f) if w[0]=='dog' else w[1:]) if isinstance(w,tuple) else head(w,f);j=(np.sin(f*2.3)*1.5,np.cos(f*1.7)*1.5) if txt[0]=='滋' else (0,0);bw=len(txt)*sz*.55+30;cx=min(max(x+dx,bw+14),W-bw-14)+j[0];cy=max(y-up,60)+j[1]
        im=bubble(im,txt,cx,cy,x,y,sz*s)
    return im
if __name__=='__main__':
    r=subprocess.Popen(['ffmpeg','-loglevel','error','-i',vi,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);o=None
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-i',au,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',vo];o=subprocess.Popen(cmd,stdin=subprocess.PIPE);f=0
    while True:
        d=r.stdout.read(W*H*3)
        if len(d)<W*H*3:break
        im=Image.frombytes('RGB',(W,H),d)
        if any(a<=f<b for a,b,*_ in B):im=draw(im,f)
        o.stdin.write(im.tobytes());f+=1
    o.stdin.close();o.wait();print(f,'帧')
