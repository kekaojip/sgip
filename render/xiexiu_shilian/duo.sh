# 几段片子放在一次里渲：起帧 = 段号×10000 + 帧。段号 0 2 3 4 对应 film_d0 film_d2 film_d3 film_d4
set -e
k=$(( $1/10000 )); a=$(( $1%10000 )); b=$(( $2-k*10000 )); export BEATS=b_d$k.json STORY=s_d$k.json
bash seg.sh film_d$k.py $a $b "$3"
