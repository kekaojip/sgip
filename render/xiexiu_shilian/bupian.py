# 局部补渲：python3 bupian.py 旧无字片(不含广告).mp4 补渲.mp4 job.json 输出.mp4  按 segs 把补渲的帧换进去
import sys,json,subprocess
from ep1p import T0,DUR
a0=round(T0['ad']*25); na=round(DUR['ad']*25); S=1920*1080*3; seg=json.load(open(sys.argv[3]))['segs']; I=[i for a,b in seg for i in range(a,b)]; I={(i if i<a0 else i-na) for i in I}
rd=lambda f:subprocess.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
v,n=rd(sys.argv[1]),rd(sys.argv[2]); w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE); k=c=0
while len(b:=v.read(S))==S:
    if k in I: b=n.read(S); assert len(b)==S; c+=1
    w.stdin.write(b); k+=1
w.stdin.close(); w.wait(); print(k,'帧，换了',c); assert c==len(I) and not n.read(1)
