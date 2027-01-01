# 等结果并取回拼好：bash render/get.sh 输出.mp4
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; S=$(git rev-parse HEAD); t=$(date +%s)
while :; do
  for b in render-hanli-out render-hanli-log; do
    git fetch -q --depth 1 origin +$b:refs/remotes/origin/$b 2>/dev/null && [ "$(git show origin/$b:sha.txt)" = "$S" ] && break 2
  done
  [ $(( $(date +%s)-t )) -gt ${WAIT:-540} ] && { echo 还没好; exit 2; }; sleep 10
done
[ $b = render-hanli-log ] && { git show origin/$b:log.txt | tail -60; exit 1; }
D=$(mktemp -d); git archive origin/render-hanli-out | tar x -C $D; cat $D/s*.json; echo; echo 等了 $(( $(date +%s)-t )) 秒
for f in $D/s??.mp4; do echo "file '$f'"; done > $D/l; ffmpeg -v error -y -f concat -safe 0 -i $D/l -c copy -movflags +faststart "$1"
ls $D/*_clean.mp4 >/dev/null 2>&1 && { for f in $D/s??_clean.mp4; do echo "file '$f'"; done > $D/l; ffmpeg -v error -y -f concat -safe 0 -i $D/l -c copy "${1%.mp4}_无字.mp4"; }; ffprobe -v error -count_packets -show_entries stream=nb_read_packets,duration,width,height -of csv=p=0 "$1"
