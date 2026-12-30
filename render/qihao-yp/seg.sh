# bash seg.sh 场 起 止 输出名
set -eo pipefail
for i in 1 2 3; do timeout 90 npm i --no-save --no-audit --no-fund playwright-core && break; sleep 3; done
node zhen.mjs ep01/$1.js ep01/t.json "$2" "$3" "$4.mp4"
