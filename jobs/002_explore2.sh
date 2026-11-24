# 第二轮：ComfyUI 怎么启动、面板 API、H3 工作流原文
W=/root/ComfyUI/user/default/workflows
OUT="$(dirname "$0")/../results/002_explore2"; mkdir -p "$OUT/wf"
echo "== processes"; ps aux | grep -iE 'comfy|main.py|python|node|uvicorn|panel' | grep -v grep | cut -c1-220 | head -30
echo "== listening"; (ss -ltnp 2>/dev/null || netstat -ltnp 2>/dev/null || cat /proc/net/tcp | head -30)
echo "== curl ports"; for p in 6006 6008 8188 8189 7860 3000; do printf "%s: " $p; curl -s --max-time 3 -o /dev/null -w "%{http_code}\n" http://127.0.0.1:$p/ ; done
echo "== panel health"; curl -s --max-time 3 http://127.0.0.1:6008/api/health; echo
echo "== autostart log"; tail -40 /tmp/zealman-app-improved-autostart.log 2>/dev/null
echo "== merged log"; tail -40 /tmp/merged-service.log 2>/dev/null
echo "== zealman-app tree"; ls -la /root/zealman-app /root/zealman-app/scripts 2>/dev/null | head -60
echo "== how comfy is started"; grep -rnE 'main\.py|ComfyUI|8188|--port|--listen' /root/zealman-app --include=*.sh --include=*.py --include=*.js --include=*.json --include=*.yaml --include=*.toml 2>/dev/null | grep -v node_modules | head -40
echo "== workflow lists"; for d in "$W"/*/; do echo "-- $d"; ls -la "$d"; done
cp "$W"/U视频-H3专项/*.json "$OUT/wf/" 2>/dev/null
for f in "$W"/B视频类/*.json; do case "$f" in *[Hh]3*|*文生*|*t2v*|*T2V*) cp "$f" "$OUT/wf/";; esac; done
echo "== copied"; ls -la "$OUT/wf"
