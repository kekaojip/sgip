# 把三份代码按 17 场拼成 film_lfy5.py，镜头重新编号，时间表写 b_lfy5.json
import re,json
old=open('film_lfy2.py',encoding='utf-8').read(); sq=open('film_sqsp.py',encoding='utf-8').read(); new=open('new_shots.txt',encoding='utf-8').read(); hp=open('new_help.txt',encoding='utf-8').read()
def cut(src,end): # 按 @tk 切开，每块留到下一个 @tk 或顶格的别的东西
    B={}; P=[m.start() for m in re.finditer(r'^@tk\(',src,re.M)]+[len(src)]
    for a,b in zip(P,P[1:]):
        s=src[a:b]; L=s.split('\n'); k=2
        while k<len(L) and (L[k].startswith((' ','\t')) or not L[k]): k+=1
        s='\n'.join(L[:k]).rstrip()+'\n'; B[int(re.match(r'@tk\((\d+),',s)[1])]=s
    return B
O=cut(old,0); S=cut(sq,0); N=cut(new,0); bo=[q['end'] for q in json.load(open('b_lfy2.json'))['shots']]; do={i:round(bo[i]-(bo[i-1] if i else 0),2) for i in range(len(bo))}
DN={101:5.6,102:6.8,103:5.6,104:7.8,105:6.0,106:7.0,107:4.6,108:4.6,109:5.6,110:5.4,114:4.6,115:3.4,116:6.4,117:8.4,118:5.4,119:3.4,120:2.6,121:4.2}
do[1]=5.4
seq=[(O,i,do[i]) for i in(0,1,2,3)]+[(N,101,0),(N,102,0)]+[(O,i,do[i]) for i in(4,5,6,7,8,9)]+[(N,i,0) for i in(103,104,105,106,107,108,109,110)]+[(S,0,5.4),(S,1,5.4),(S,2,6.4)]+[(N,i,0) for i in(114,115,116,117)]+[(O,11,do[11]),(O,12,do[12]),(N,118,0),(N,119,0),(N,120,0),(N,121,0)]+[(O,i,do[i]) for i in range(13,22)]
out=[hp]; t=0; sh=[]
for k,(D,i,d) in enumerate(seq):
    s=D[i]; d=d or DN[i]; h,rest=s.split('\n',1); h=re.sub(r'(?<=[(\[,])%d(?=,)'%i,lambda m:m[0],h)
    h=re.sub(r'@tk\(%d,([\d.]+),%d,'%(i,i),lambda m:f'@tk({k},{m[1]},{k},',h); h=re.sub(r'\(%d,([\d.]+),R_|\(%d,([\d.]+),CL'%(i,i),lambda m:m[0].replace(f'({i},',f'({k},',1),h); rest=rest.replace(f'T({i})',f'T({k})')
    t=round(t+d,2); sh.append(dict(end=t,line='')); out.append(h+'\n'+rest)
out.append("if __name__=='__main__': run(sys.modules[__name__])\n"); open('film_lfy5.py','w',encoding='utf-8').write('\n'.join(out)); json.dump(dict(shots=sh),open('b_lfy5.json','w')); json.dump(dict(cues=[]),open('s_lfy5.json','w'))
print(len(seq),'镜',t,'秒'); a=0
for k,(D,i,d) in enumerate(seq): print(k,('旧','签','新')[(D is S)+2*(D is N)]+str(i),a,sh[k]['end'],end=' | '); a=sh[k]['end']
