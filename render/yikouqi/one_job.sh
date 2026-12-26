# 渲一段；第 0 段顺便出高清样图
set -e
python3 lijia.py seg $1 $2 $3
case $1 in 0) python3 lijia.py one $3_t0.1.png 0.1; python3 lijia.py one $3_t1.3.png 1.3;; 125) python3 lijia.py one $3_t5.2.png 5.2;; 200) python3 lijia.py one $3_t8.9.png 8.9;; esac
