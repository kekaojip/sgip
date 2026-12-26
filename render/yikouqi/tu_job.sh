# 一段出一张高清样图；13 号错开眨眼
set -e
S=$1.5; [ $1 = 13 ] && S=13.85
python3 tu.py one $3_tu.png $S
ffmpeg -v error -y -loop 1 -framerate 25 -i $3_tu.png -frames:v 1 -pix_fmt yuv420p $3.mp4
