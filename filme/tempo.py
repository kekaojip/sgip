# 生成 tempo.hpp：每句的起止帧。有录音用录音时长，没有就按字数估。用法 tempo.py zh|en [wav目录]
import sys,re,os,wave,json
l=sys.argv[1];D=sys.argv[2] if len(sys.argv)>2 else '';H=os.path.dirname(os.path.abspath(__file__));R=[x.strip() for x in open(f'{H}/{l}.txt') if x.strip()]
zh=lambda i:i if l=='zh' or i<=19 else i-1        # 英文第 19、20 句合成中文第 19 句
P={4:1.1,9:.45,10:.9,11:1.0,14:.35,15:.25,16:.6,18:1.0,19:2.6,22:.5,24:.6,25:1.3,26:.5,27:.7,28:1.1,29:1.2,30:.8,31:.7,32:1.1,33:1.2,35:.5,37:.7,38:.6,39:.9,40:.9,41:.8,42:1.6,43:1.0,44:.5,45:.4,46:1.0,47:.4,48:.4,49:.4,52:1.3,54:.4,55:.3,56:.3,57:.9,58:.25,59:.1,60:1.6,61:1.8,62:.7,63:.7,64:.7,65:.9,66:.6,67:.7,68:1.0,69:2.6}
CU=dict(zhuang=(1,6),men=(1,9),gou=(2,7),shuo=(2,11),er=(2,15),zhuai=(3,3),burang=(3,6),tian=(4,3),mai=(4,7),shi=(4,9),guan=(4,14)) if l=='zh' else dict(zhuang=(1,6),men=(1,9),gou=(2,7),shuo=(2,11),er=(2,15),zhuai=(3,6),burang=(3,8),tian=(4,3),mai=(4,7),shi=(4,8),guan=(4,11))
if l=='zh': P.update({1:.41,2:-.22,3:.3,4:.35})
t=1.25;S={};E={};V=[]
for i,x in enumerate(R,1):
    k=zh(i);f=f'{D}/{l[0]}{i:02d}_1.wav'
    if re.fullmatch(r'(咚[，。]?)+|(Thud\. ?)+',x): d=1.0 if len(x)<6 else 1.3
    elif D and os.path.exists(f): w=wave.open(f);d=w.getnframes()/w.getframerate();V.append([os.path.basename(f),round(t,3),round(d,3),x])
    else: d=(len(re.findall('[\u4e00-\u9fff]',x))/4.6+.25) if l=='zh' else (len(x.split())/2.75+.3)
    S.setdefault(k,t);E[k]=t+d
    if l=='en' and i==19: t+=d+.25
    else: t+=d+P.get(k,.3)
n=round(t*30);G=json.load(open(f'{H}/som/ting.json'))
IN={int(f[1:3]):s for f,s,d,x in V}
def cue(k,i):
    ts=[]
    for wd,a,z in G[f'{l[0]}{k:02d}_1']['w']:
        m=[c for c in wd if '\u4e00'<=c<='\u9fff'] if l=='zh' else [wd]
        ts+=[a+(z-a)*j/len(m) for j in range(len(m))]
    return round((IN[k]+ts[min(i,len(ts)-1)])*30)
CQ={k:cue(*v) for k,v in CU.items()}
open(f'{H}/tempo.hpp','w').write('#pragma once\nconstexpr int NQ = %d;\ninline const double LS[71] = {0,%s,%d};\ninline const double LE[71] = {0,%s,%d};\n'%(n,','.join(str(round(S[i]*30)) for i in range(1,70)),n,','.join(str(round(E[i]*30)) for i in range(1,70)),n));open(f'{H}/tempo.hpp','a').write(''.join(f'constexpr double q_{k} = {v};\n' for k,v in CQ.items()));json.dump(dict(n=n,v=V,c=CQ),open(f'{H}/som/voz-{l}.json','w'),ensure_ascii=False);print(l,n,n/30)
