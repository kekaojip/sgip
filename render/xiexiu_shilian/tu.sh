# 云上出静帧：bash tu.sh 片子.py 第几张 输出前缀    秒数写在环境变量 AT 里，用空格隔开
set -e; bash seg.sh; T=($AT); timeout 1200 python3 "$1" one "$3.jpg" "${T[$2]}"
