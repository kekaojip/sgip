# 读 job.json，把帧数平均拆成几段，交给几台机器同时渲
import json,os
j=json.load(open('render/job.json')); a,b=j['from'],j['to']; n=max(1,min(18,j['parts'],b-a))
c=[a+(b-a)*k//n for k in range(n+1)]
m=[dict(id=f'{k:02d}',a=c[k],b=c[k+1]) for k in range(n)]
open(os.environ['GITHUB_OUTPUT'],'a').write('matrix='+json.dumps(m)+'\nname='+''.join(x for x in j['name'] if x.isalnum() or x in '-_')+'\n')
