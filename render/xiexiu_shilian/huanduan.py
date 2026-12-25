# 把补渲的一段换进整片：python3 huanduan.py 整片.mp4 补渲.mp4 起帧 输出.mp4 [crf]
import sys,subprocess
S=1920*1080*3; rd=lambda f:subprocess.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
v,n=rd(sys.argv[1]),rd(sys.argv[2]); a=int(sys.argv[3]); k=c=0
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-crf',(sys.argv+['20'])[5],'-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[4]],stdin=subprocess.PIPE)
while len(b:=v.read(S))==S:
    if k>=a and len(q:=n.read(S))==S: b=q; c+=1
    w.stdin.write(b); k+=1
w.stdin.close(); w.wait(); print(k,'帧，换了',c)
