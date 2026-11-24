#!/usr/bin/env bash
# 在 AutoDL 机器上启动中转（后台常驻）。重复运行不会开出第二份。
cd "$(dirname "$0")" || exit 1
[ -f /etc/network_turbo ] && source /etc/network_turbo >/dev/null 2>&1
git config core.sshCommand "ssh -F /root/.ssh/relay_ssh_config -o ControlMaster=auto -o ControlPath=/tmp/gh-ssh-%C -o ControlPersist=600"
PIDFILE=/tmp/autodl-relay.pid
if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
  echo "中转已经在运行了（pid $(cat "$PIDFILE")），不用再开。"
  exit 0
fi
nohup bash relay.sh >> /root/autodl-relay.log 2>&1 &
echo $! > "$PIDFILE"
echo "中转已启动，现在可以关掉这个页面了。日志在 /root/autodl-relay.log"
