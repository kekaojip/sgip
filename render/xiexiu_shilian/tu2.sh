# 云上一台机器出几张静帧：bash tu2.sh 片子.py 起 止 输出前缀    每张的秒数按 AT（空格隔开）取；缺图就报错
set -e; bash seg.sh; T=($AT); for i in $(seq $2 $(($3-1))); do for n in 1 2; do timeout 800 python3 "$1" one "$4_$(printf %02d $i).jpg" "${T[$i]}" && break; done; [ -s "$4_$(printf %02d $i).jpg" ]; done
