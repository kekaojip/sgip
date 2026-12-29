#!/bin/bash
# 好感修仙：一台机器渲一段。bash run.sh 起帧 止帧 输出名
set -euo pipefail
A=$1; B=$2; O=$3; D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); X=$W/xr
# 场景引擎和贴图：公开仓库 xuanran- 的 rwz02
for n in 1 2 3; do git clone -q --depth 1 https://github.com/kekaojip/xuanran-.git $X && break; rm -rf $X; sleep 5; done
git -C $X fetch -q --depth 1 origin tex-rwz01
mkdir $W/f; cp -r $X/rwz02/src/. $W/f/; git -C $X show FETCH_HEAD:tex.tar | tar x -C $W/f; cp -r $D/film/. $W/f/
cd $W/f
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC pt.cpp -o pt.so
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.cpp -o sdf.so
gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread
# 人物：只画这一段要用的动作
cp -r $D/dong $D/ep01 $W/; cd $W; export PROJ=$W/dong FAIXA="$A $B"; H=${MOTOR:-$D/../chushibiao10/motor}/historia.sh
bash $H segmento dong 0 1 /tmp/k.mp4 --limpo --raios 5 | tail -3; N=$(( ($(tail -1 /tmp/lista.txt | cut -d' ' -f1)+1)*2 ))
bash $H segmento dong 0 $N /tmp/k.mp4 --limpo --raios 5 | tail -3
python3 $D/kou2.py $W/f/dz $W/dong/_obra/seg; echo "人物 $(ls $W/f/dz | wc -l) 张"
cd $W/f; python3 yangpian.py seg $A $B $O; rm -rf $W
