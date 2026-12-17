# 渲一段：python3 render/one.py 段号 起帧 止帧
import json,os,subprocess,sys,time,glob,shutil
i,a,b=sys.argv[1:]; j=json.load(open('render/job.json')); t=time.time(); os.makedirs('out',exist_ok=True)
o=os.path.abspath(f'out/s{i}'); cmd=[x.format(a=int(a),b=int(b),o=o) for x in j['cmd'].split()]
subprocess.run(cmd,cwd=j['dir'],env={**os.environ,**j.get('env',{})},check=True)
if not j.get('clean'): [os.remove(f) for f in glob.glob(o+'_clean.mp4')]
json.dump(dict(id=i,frames=int(b)-int(a),sec=round(time.time()-t,1),cpu=os.cpu_count()),open(o+'.json','w')); print(open(o+'.json').read())
