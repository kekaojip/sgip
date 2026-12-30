set -e
for i in 1 2 3; do timeout 90 npm i --no-save --no-audit --no-fund playwright-core && break; sleep 3; done
node zhen.mjs ep01/yangpian.js ep01/t.json "$1" "$2" "$3.mp4"
