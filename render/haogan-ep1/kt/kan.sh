#!/bin/bash
# 第 a 到 b 镜各抽 4 帧：kan.sh a b 出到哪
set -e
[ -n "$DONG" ] && [ $1 != 99 ] && { python3 dongzuo.py $1 $2 $3; exit; }
[ $1 = 99 ] && [ -n "$DONG" ] && { echo ok > $3.txt; exit; }
[ $1 = 99 ] && { bash ../haogan-asr/run.sh $3; exit; }
python3 - $1 $2 $3 <<'P'
import json,sys,subprocess,os
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];S=json.load(open('shijian.json'))['S']
g={'__file__':os.path.abspath('xx.py'),'__name__':'xx'};exec(compile(open('xx.py').read().split("if __name__")[0],'xx.py','exec'),g)
T={k:[round(round((S[k]+(S[k+1]-S[k])*u)*25)/25,3) for u in (.12,.4,.68,.93)] for k in range(a,b)}
g['renwu']([int(round(t*25)) for k in T for t in T[k]],3)
for k in T: assert g['cj']('kan',f'{o}_{k:02d}.jpg',','.join(map(str,T[k])),SPP='4',BGS='.45')==0
P
