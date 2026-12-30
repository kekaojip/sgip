# bash seg.sh 片名 起 止 输出名   片名在 pian.json 里：按场拆开画，再接起来
set -eo pipefail
for i in 1 2 3; do timeout 90 npm i --no-save --no-audit --no-fund playwright-core && break; sleep 3; done
python3 - "$@" > /tmp/jh.txt <<'P'
import json,sys
n,a,b,o=sys.argv[1:];a=int(a);b=int(b);p=json.load(open('pian.json'))[n]
for f,s,e in p['c']:
    x,y=max(a,s),min(b,e)
    if x<y:print(f,p['z'],x-s,y-s)
P
rm -f /tmp/l.txt;k=0;while read f z x y; do node zhen.mjs ep01/$f.js $z $x $y /tmp/p$k.mp4 </dev/null; echo "file '/tmp/p$k.mp4'" >> /tmp/l.txt; k=$((k+1)); done < /tmp/jh.txt
if [ $k = 1 ]; then cp /tmp/p0.mp4 "$4.mp4"; else ffmpeg -v error -y -f concat -safe 0 -i /tmp/l.txt -c copy "$4.mp4"; fi
