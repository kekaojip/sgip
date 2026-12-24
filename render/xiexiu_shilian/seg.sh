# bash seg.sh 片子.py 起帧 止帧 输出前缀   （第一次或换了机器会先编译；不带参数就只编译）
set -e
C=$(grep -m1 -E '^flags' /proc/cpuinfo | md5sum | cut -c1-12)
if [ "$(cat .cpu 2>/dev/null)" != "$C" ] || [ ! -f r3.so ]; then
  g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC pt.cpp -o pt.so
  g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.cpp -o sdf.so
  gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread
  echo $C > .cpu
fi
[ -z "$2" ] && exit 0
for n in 1 2 3; do timeout -k 5 1500 python3 "$1" seg "$2" "$3" "$4" && exit 0; echo "退出码 $? 第 $n 次没成，重来"; done; exit 1
