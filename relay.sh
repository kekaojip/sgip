#!/usr/bin/env bash
# 循环：拉取仓库 -> 执行 jobs/ 里没做过的任务 -> 结果写入 results/<任务名>/ -> 推回 GitHub
cd "$(dirname "$0")" || exit 1
INTERVAL=${RELAY_INTERVAL:-30}
git config user.name "autodl-relay"
git config user.email "autodl-relay@users.noreply.github.com"
log(){ echo "[$(date '+%F %T')] $*"; }

push_results(){
  git add -A results >/dev/null 2>&1
  git diff --cached --quiet && return 0
  git commit -qm "results: $1"
  for i in 1 2 3 4 5; do
    if git pull -q --rebase && git push -q; then log "pushed $1"; return 0; fi
    sleep $((i*5))
  done
  log "push failed: $1"
}

write_status(){
  mkdir -p results
  {
    echo "started: $(date '+%F %T %Z')"
    echo "host: $(hostname)"
    nvidia-smi -L 2>&1 | head -4
    echo "comfy: $(python3 comfy_run.py --probe 2>&1 | tail -1)"
    df -h /root 2>/dev/null | tail -1
  } > results/_status.txt
  push_results status
}

log "relay starting"
git pull -q --rebase || log "first pull failed"
write_status
while true; do
  git pull -q --rebase || log "pull failed"
  # 之前推送失败留下的结果，这里补推
  if [ -n "$(git log --oneline @{u}..HEAD 2>/dev/null)" ]; then git push -q && log "pushed backlog" || log "backlog push failed"; fi
  for job in jobs/*; do
    [ -f "$job" ] || continue
    name=$(basename "$job"); id="${name%.*}"; out="results/$id"
    case "$name" in .gitkeep) continue;; esac
    [ -f "$out/done" ] && continue
    mkdir -p "$out"; log "running $name"; t0=$(date +%s)
    case "$name" in
      *.sh)   timeout "${JOB_TIMEOUT:-900}"  bash "$job"                    > "$out/log.txt" 2>&1; rc=$? ;;
      *.json) timeout "${JOB_TIMEOUT:-1800}" python3 comfy_run.py "$job" "$out" > "$out/log.txt" 2>&1; rc=$? ;;
      *) echo "不认识的任务类型：$name（只支持 .sh 和 .json）" > "$out/log.txt"; rc=2 ;;
    esac
    echo "exit=$rc seconds=$(( $(date +%s) - t0 )) finished=$(date '+%F %T')" > "$out/done"
    push_results "$id"
  done
  [ -n "$RELAY_ONCE" ] && break
  sleep "$INTERVAL"
done
