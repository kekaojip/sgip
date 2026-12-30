# 把会走路的人的路线从 jingtou.py 导出成 yq/renwu/lujing.hpp。改了走位、镜头或时间就要重跑。python3 luxian.py
import os,re,json,subprocess,sys
P=os.path.dirname(os.path.abspath(__file__));J='/tmp/guiji.json'
N=set(re.findall(r'^R3_\((\w+),\d+\)(?=.*\blu_\()',open(P+'/renwu.hpp').read(),re.M))
if subprocess.run([sys.executable,'gongju.py','guiji',J],cwd=P+'/yq/changjing',env={**os.environ,'PRJ':P,'BEATS':P+'/beats.json','STORY':P+'/story.json'}).returncode: sys.exit('路线没导出来')
G={};DI=eval(re.search(r'^DIMIAN=(\{.*?\})  #',open(P+'/jingtou.py').read(),re.M).group(1))
for r in json.load(open(J)):
    if r[1] in N: G.setdefault(r[1],[]).append(r)
o='// luxian.py 生成，别手改\ninline bool lujing_ok_=[]{auto&M=LUJING_();\n'
for n in sorted(N):
    R=sorted(G[n]);assert [r[0] for r in R]==list(range(R[0][0],R[0][0]+len(R))),n+' 中间断帧'
    o+=f'M["{n}"]={{{{'+','.join('{%.5f,%.5f,%.4f,%.5f,%.5f,%.4f}'%(r[7],r[8],r[9],(r[12]-r[10])/(r[8]-r[13]),(r[7]-r[11])/(r[8]-r[13]),r[10]) for r in R)+'},{'+','.join('{%.3f,%.3f}'%d for d in DI.get(n,[]))+'}};\n'
o+='return true;}();\n'
f=P+'/yq/renwu/lujing.hpp'
if not os.path.exists(f) or open(f).read()!=o: open(f,'w').write(o)
print('路线',len(N),'条：',' '.join(sorted(N)))
