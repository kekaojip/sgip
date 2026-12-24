# 新段落：起帧 = 段号×10000 + 帧，段号 0–5 对应 film_e0 … film_e5
set -e
k=$(( $1/10000 )); a=$(( $1%10000 )); b=$(( $2-k*10000 )); export BEATS=b_e$k.json STORY=s_e$k.json
bash seg.sh film_e$k.py $a $b "$3"
