# 第四稿的图，一台机器出一张：bash tu4.sh 第几张 输出前缀。第 8 张先渲一遍监控里的画面
set -e; bash seg.sh; [ "$1" = 8 ] && JK=1 timeout 900 python3 film_x4.py one x4_jk.jpg 10.5
timeout 1500 python3 film_x4.py one "$2.jpg" $(python3 -c "print($1*3+1.5)")
