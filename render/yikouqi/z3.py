# 补渲：dh 全部 1500 帧，接着是认出张铁 345 帧。python3 z3.py seg 起 止 文件
import sys,os,subprocess
F=[('dh',i/25) for i in range(1500)]+[('d2',82.3+i/25) for i in range(345)]; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; R=[]
for m,t in F[a:b]:
    if not R or R[-1][0]!=m: R.append((m,[]))
    R[-1][1].append(t)
P=[]
for k,(m,T) in enumerate(R): f=f'{o}.{k}'; open(f+'.txt','w').write(' '.join(map(str,T))); subprocess.run([sys.executable,'zong.py','pi',m,f+'.txt',f+'.mp4'],check=True); P.append(f)
open(o+'.l','w').write(''.join(f"file '{os.path.abspath(p)}.mp4'\n" for p in P)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',o+'.l','-c','copy',o+'.mp4'],check=True)
[os.remove(p+e) for p in P for e in ('.txt','.mp4')]; os.remove(o+'.l')
