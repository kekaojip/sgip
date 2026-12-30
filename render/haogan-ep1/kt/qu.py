# 等某次提交的结果取回：qu.py sha 目录 [分支] [秒]
import subprocess,sys,time,os
h,d=sys.argv[1:3];b=sys.argv[3] if len(sys.argv)>3 else 'render-out';W=float(sys.argv[4]) if len(sys.argv)>4 else 560;R='/home/claude/sgip';sh=lambda c:subprocess.run(c,shell=True,cwd=R,capture_output=True,text=True);t=time.time()
while 1:
    sh(f'git fetch -q --depth 1 origin +{b}:refs/remotes/origin/{b} +render-log:refs/remotes/origin/render-log')
    if sh(f'git show origin/{b}:sha.txt').stdout.strip()==h: break
    if sh('git show origin/render-log:sha.txt').stdout.strip()==h: print(sh('git show origin/render-log:log.txt | tail -30').stdout);sys.exit(1)
    if time.time()-t>W: print('还没好');sys.exit(2)
    time.sleep(8)
os.makedirs(d,exist_ok=True);sh(f'git archive origin/{b} | tar x -C {d}');E=[f for f in os.listdir(d) if f.endswith('.err')];print('取回',len(os.listdir(d)),'个文件，坏段',sorted(E))
for e in E[:3]: print(e,open(f'{d}/{e}').read()[-700:])
