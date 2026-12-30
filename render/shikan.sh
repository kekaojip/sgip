# 取试看图：bash render/shikan.sh 目录/
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; S=$(git log -1 --format=%H -- render/shikan.json); t=$(date +%s); mkdir -p "$1"
while :; do git fetch -q --depth 1 origin +shikan-out:refs/remotes/origin/shikan-out 2>/dev/null && [ "$(git show origin/shikan-out:sha.txt)" = "$S" ] && break
[ $(( $(date +%s)-t )) -gt ${WAIT:-500} ] && { echo 还没好; exit 2; }; sleep 6; done
git archive origin/shikan-out | tar x -C "$1"; echo 等了 $(( $(date +%s)-t )) 秒; grep -hE "报错|Error|没成|秒" "$1"/log-*.txt | sort | uniq -c | head -20
