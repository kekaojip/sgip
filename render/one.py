# 渲一段：python3 render/one.py 段号 起帧 止帧
import json,os,subprocess,sys,time,glob,shutil
i,a,b=sys.argv[1:]; j=json.load(open('render/job.json')); t=time.time(); os.makedirs('out',exist_ok=True)
o=os.path.abspath(f'out/s{i}'); cmd=[x.format(a=int(a),b=int(b),o=o) for x in j['cmd'].split()]
L=o+'.log'; r=subprocess.run('set -o pipefail; '+' '.join(cmd)+f' 2>&1 | tee {L}',shell=True,executable='/bin/bash',cwd=j['dir'],env={**os.environ,**j.get('env',{})}).returncode
if r: # 这一截没成：留下报错，不连累别的机器
    q=open(L,errors='ignore').read()[-6000:]; open(o+'.err','w').write(f'退出码 {r}\n'+q); [os.remove(f) for f in glob.glob(o+'*.mp4')+[L]]; sys.exit(0)
os.remove(L)
if not j.get('clean'): [os.remove(f) for f in glob.glob(o+'_clean.mp4')]
json.dump(dict(id=i,frames=int(b)-int(a),sec=round(time.time()-t,1),cpu=os.cpu_count()),open(o+'.json','w')); print(open(o+'.json').read())
