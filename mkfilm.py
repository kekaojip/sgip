# 从旁白时间算出镜头表，写进 zc4/shots.json
import json
T={i:(a,b) for i,_,a,b in json.load(open('/home/claude/v3/shijian.json'))}
# 镜头：名字、从第几句开始
L=[('beng1',1),('cheng',2),('gao1',3),('ta1',4),('beng2',5),('beng3',6),('yin',8),('che',9),('gang',10),('lou',11),('hai',12),('shi',14),('pan',15),('si',16),('yu',18),('ta2',19),('zhuang',20),('gao2',22),('ti',24),('deng',26),('han',27),('dao',28),('xiang',29),('hao',30),('yun',32),('shu',34)]
st=[0.]+[round((T[i-1][1]+T[i][0])/2*24)/24 for _,i in L[1:]]+[2004/24]
S=[dict(n=n,t0=st[k],t1=st[k+1],say=[[round(T[j][0]-st[k],3),round(T[j][1]-st[k],3)] for j in range(i,(L+[('',36)])[k+1][1])]) for k,(n,i) in enumerate(L)]
json.dump(S,open('zc4/shots.json','w'));json.dump(S,open('jinghua/shots.json','w'))
for s in S:print(s['n'],round(s['t0']*24),round((s['t1']-s['t0'])*24),s['say'])
