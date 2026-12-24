# -*- coding: utf-8 -*-
"""第四稿拼片：python3 pinjie.py 新段.mp4 旧片.mp4 输出.mp4。旧镜头按段取，倒带和快进用片子自己的画面"""
import sys,subprocess,numpy as np,cv2,math
EO={0:0,1:915,2:1348,3:1833,4:2296,5:2827}; OO={0:0,1:887,2:1677,3:2711,4:3748} # 每段在大文件里的起点
L=[('o',0,0,200),('e',0,0,915),('e',1,0,153),('o',1,105,663),('e',1,153,433),('e',2,0,485),('e',3,0,463),('e',4,0,233),('o',3,115,155),('e',4,233,323),('r',0,0,50),('e',4,323,438),('f',0,0,35),('o',3,937,967),('e',4,438,531),('e',5,0,190),('o',4,60,240),('e',5,190,355),('o',4,390,880),('e',5,355,460)]
P=[]; s=0
for q in L: P.append((s,)+q); s+=q[3]-q[2]
N=s; F=25; AD=(200+915+153+255-105)/F
def at(kind,k,u): # 第 k 段第 u 秒，在成片的第几秒
    f=round(u*F)
    for s,a,b,x,y in P:
        if a==kind and b==k and x<=f<y: return s/F+u-x/F
    raise SystemExit(f'{kind}{k} {u} 不在片里')
ST=lambda t:next(s for s,a,*_ in P if a==t)/F
def main():
    e,o,out=sys.argv[1:4]; W,H=1920,1080
    rd=lambda p,a,n:subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,a-.5)/F:.4f}','-i',p,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    S=[] ; n0=0 # 小图留着给倒带用
    lab=lambda im,t:(cv2.fillPoly(im,[np.int32([[90+i*70+(0 if t<0 else 0)+(60 if t<0 else 0),90],[90+i*70+(0 if t<0 else 60),130],[90+i*70+(60 if t<0 else 0),170]]) for i in range(3)],(255,255,255),cv2.LINE_AA),im)[1]
    r=np.random.RandomState(1)
    def dai(p,v,i,sg): # 磁带快转：几格叠在一起，横条撕开
        g=[cv2.imdecode(S[int(min(len(S)-1,max(0,p+q*v)))],1).astype(np.float32) for q in (-.35,-.12,.12,.35)]; im=(sum(g)/4).clip(0,255).astype(np.uint8); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
        for _ in range(3):
            y=int((r.uniform(0,H)+i*37*sg)%H); h=r.randint(14,60); d=r.randint(-90,90); im[y:y+h]=np.roll(im[y:y+h],d,1); im[y:y+h]=cv2.addWeighted(im[y:y+h],.72,np.full_like(im[y:y+h],235),.28,0)
        im[::3]=(im[::3]*.86).astype(np.uint8); nz=r.randint(0,26,(H//4,W//4,1),np.uint8); im=cv2.add(im,cv2.cvtColor(cv2.resize(nz,(W,H),interpolation=cv2.INTER_NEAREST),cv2.COLOR_GRAY2BGR)); im=lab(im,sg); return im
    a0,a1=int(AD*F)-4,int((AD+13.88)*F)+4; tot=0
    for s,a,k,x,y in P:
        n=y-x
        if a in 'rf':
            m=len(S); idx=[i for i in range(m)]
            for i in range(n):
                u=i/(n-1)
                if a=='r': q=u*u*(3-2*u)*.35+u**2.6*.65; p=(m-1)*(1-q); v=max(1,(m-1)*(.35*6*u*(1-u)+.65*2.6*u**1.6)/n); im=dai(p,min(v,90),i,-1)
                else: q=u**1.7; p=(m-1)*q; v=(m-1)*1.7*u**.7/n; im=dai(p,min(v,90),i,1)
                w.stdin.write(im.tobytes())
        else:
            g=rd(e if a=='e' else o,(EO if a=='e' else OO)[k]+x,n)
            for i in range(n):
                b=g.stdout.read(W*H*3); assert len(b)==W*H*3,(a,k,x,i)
                w.stdin.write(b)
                if not a0<=s+i<a1 and s<ST('r')*F: S.append(cv2.imencode('.jpg',cv2.resize(np.frombuffer(b,np.uint8).reshape(H,W,3),(960,540),interpolation=cv2.INTER_AREA),[1,88])[1])
            g.kill()
        tot+=n
    w.stdin.close(); w.wait(); print('共',tot,'格，广告从',AD,'秒')
if __name__=='__main__': main()
