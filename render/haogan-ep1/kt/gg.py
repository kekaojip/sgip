# 广告：绿幕抠掉，铺在空庙门上。python3 gg.py 广告.mov 背景帧目录或单图 出.mp4 [只要第几秒 图.jpg]
import sys,subprocess,cv2,numpy as np,glob,os
V,B,O=sys.argv[1:4];cap=cv2.VideoCapture(V);F=[]
while 1:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
N=round(len(F)/30*25);bg=[cv2.imread(x) for x in sorted(glob.glob(B+'/*.png'))] if os.path.isdir(B) else [cv2.imread(B)]
key=np.median(F[0][:200].reshape(-1,3),0);print('绿',key,len(F),'帧 →',N)
def one(i):
    f=cv2.resize(F[min(len(F)-1,round(i*30/25))],(1920,1080),interpolation=cv2.INTER_CUBIC).astype(np.float32);b,g,r=f[...,0],f[...,1],f[...,2]
    ex=g-np.maximum(b,r);k=key[1]-max(key[0],key[2]);a=1-np.clip((ex/k-.10)/.62,0,1) # 绿得越纯越透明
    fg=(f-(1-a[...,None])*key)/np.maximum(a[...,None],.05);fg[...,1]=np.minimum(fg[...,1],np.maximum(fg[...,0],fg[...,2])+np.where(a>.98,255,6));fg=fg.clip(0,255)
    z=1+.05*i/N;h=bg[i%len(bg)];h=cv2.resize(h,(1920,1080)) if h.shape[1]!=1920 else h;h=cv2.warpAffine(h,np.float32([[z,0,960*(1-z)],[0,z,540*(1-z)]]),(1920,1080),flags=cv2.INTER_LINEAR).astype(np.float32)*.86
    return (h*(1-a[...,None])+fg*a[...,None]).clip(0,255).astype(np.uint8)
if len(sys.argv)>4: cv2.imwrite(sys.argv[5],np.vstack([cv2.resize(one(int(float(t)*25)),(1280,720)) for t in sys.argv[4].split(',')]));sys.exit()
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p {O}'.split(),stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(one(i).tobytes())
p.stdin.close();p.wait()
