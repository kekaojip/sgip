# python3 seg.py 起帧 止帧 输出名：0~124 草原，125~249 沙漠
import subprocess,sys,time
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];S=None;k0=None
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o+'.mp4'],stdin=subprocess.PIPE)
import numpy as np
for i in range(a,b):
    k=i//125
    if k!=k0:m=__import__(('film_meadow','film_desert')[k]);S=m.Stage();k0=k
    t0=time.time();p.stdin.write(np.ascontiguousarray(S.frame((i%125)/25)).tobytes());print(i,'%.1fs'%(time.time()-t0),flush=True)
p.stdin.close();sys.exit(p.wait())
