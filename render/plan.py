# 读 job.json，把帧数拆成几段，交给几台机器同时渲。cuts 给了就按它切（有的镜头特别慢，平均切会拖住整批），不给就平均分；segs 直接给 [[起,止],…]，中间可以跳过已经渲好的
import json,os
j=json.load(open('render/job.json')); a,b=j['from'],j['to']; n=max(1,min(18,j['parts'],b-a))
c=j.get('cuts') or [a+(b-a)*k//n for k in range(n+1)]
m=[dict(id=f'{k:02d}',a=x,b=y) for k,(x,y) in enumerate(j['segs'])] if j.get('segs') else [dict(id=f'{k:02d}',a=c[k],b=c[k+1]) for k in range(len(c)-1)]
open(os.environ['GITHUB_OUTPUT'],'a').write('matrix='+json.dumps(m)+'\nname='+''.join(x for x in j['name'] if x.isalnum() or x in '-_')+'\nold='+str(j.get('old',''))+'\nold2='+str(j.get('old2',''))+'\nold3='+str(j.get('old3',''))+'\n')
