# 导出有人的镜头；两份同时跑
cd /home/claude/ws; rm -rf jinghua/dong; mkdir -p jinghua/dong
r(){ python3 jinghua/daoquan.py zc4 $1 $2 jinghua/dong 1 | tail -1; }
(r 0 56; r 124 183; r 250 438; r 549 618; r 691 770)& (r 770 809; r 1109 1400; r 1463 1526; r 1576 2004)& wait
