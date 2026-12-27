#!/bin/bash
# seg.sh 起帧 止帧(不含) 输出名(不带后缀)
cd "$(dirname "$0")"; W=${W:-1920}; H=${H:-1080}; SS=${SS:-1.5}
v(){ "$1" -p 'process.versions.node.split(".")[0]' 2>/dev/null || echo 0; }
N=node; [ "$(v node)" -ge 22 ] || N=$(ls -d /opt/hostedtoolcache/node/2[2-9]*/x64/bin/node | tail -1)
"$N" -v; google-chrome --version
"$N" tools/capture.mjs --url engine/still.html --video "$3.mp4" --start "$1" --end "$(($2-1))" --format jpeg --quality 0.97 --crf 14 --maxrate 0 --params "s=${S:-pomiao}&film=1&w=$W&h=$H&ss=$SS" --flags "--use-angle=swiftshader --enable-unsafe-swiftshader"
