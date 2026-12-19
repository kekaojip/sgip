# python3 seg.py 起帧 止帧 输出名(不带.mp4)
import subprocess,sys,time
from film import *
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];S=Stage()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o+'.mp4'],stdin=subprocess.PIPE)
for i in range(a,b):t0=time.time();p.stdin.write(np.ascontiguousarray(S.frame(i/FPS)).tobytes());print(i,'%.1fs'%(time.time()-t0),flush=True)
p.stdin.close();sys.exit(p.wait())
