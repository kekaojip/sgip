# python3 seg.py 起帧 止帧 输出名 ：10 秒沙漠样片，250 帧，25 帧每秒
import subprocess,sys,os
if not os.path.exists('rt.so'): subprocess.run('g++ -O3 -march=haswell -ffast-math -fopenmp -shared -fPIC rt.cpp -o rt.so',shell=True,check=True)
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
exec(open('scene.py').read().split("if __name__")[0])
S=build(); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o+'.mp4'],stdin=subprocess.PIPE)
for i in range(a,b): t0=time.time(); p.stdin.write(post(frame(S,i/FPS)).tobytes()); print(i,'%.1fs'%(time.time()-t0),flush=True)
p.stdin.close(); sys.exit(p.wait())
