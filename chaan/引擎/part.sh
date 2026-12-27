# part.sh 第几台：两条线一起渲，每条线领几段（见 duan.json）。在合好的工作目录里跑
set -e
gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC pt.cpp -o pt.so; g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.cpp -o sdf.so
export OMP_NUM_THREADS=$(( ($(nproc)+2)/2 )); mkdir -p seg
line(){ set -e; python3 -c "import json;[print(a,b) for a,b in json.load(open('duan.json'))['台'][$1][$2]]" | while read a b; do python3 pian.py seg $a $b seg/$(printf %06d $a) < /dev/null; done; }
export -f line; bash -eo pipefail -c "line $1 0" & x=$!; bash -eo pipefail -c "line $1 1" & y=$!; wait $x; wait $y; ls -la seg
