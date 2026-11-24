# 让中转更快：直连 GitHub 优先、复用 SSH 连接、每 4 秒看一次任务。然后等这份结果推完，自动重启中转
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cp "$REPO/gh_proxy.py" /root/.ssh/gh_proxy.py && echo "gh_proxy updated"
cat > /tmp/relay-restart.sh <<RS
for i in \$(seq 1 90); do grep -q "pushed 008_speedup" /root/autodl-relay.log && break; sleep 2; done
sleep 2
kill \$(cat /tmp/autodl-relay.pid) 2>/dev/null; sleep 1
rm -f /tmp/autodl-relay.pid "$REPO/.git/index.lock"
cd "$REPO" && bash start.sh
RS
setsid nohup bash /tmp/relay-restart.sh > /tmp/relay-restart.log 2>&1 < /dev/null &
echo "restart scheduled"
