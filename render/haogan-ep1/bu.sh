#!/bin/bash
# 补渲：帧号 9000 以上是快切开头的雨夜镜头，在 kt/ 里
o=$(realpath -m "$3")
if [ $1 -ge 9000 ]; then cd kt; exec python3 xx.py duan $(($1-9000)) $(($2-9000)) "$o"; fi
exec python3 xx.py duan $1 $2 "$o"
