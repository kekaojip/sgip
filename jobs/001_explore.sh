# 第一次摸清镜像：ComfyUI 在哪、端口、自带工作流、H3 模型
echo "== comfy probe"; python3 comfy_run.py --probe
echo "== listening ports"; (ss -ltnp 2>/dev/null || netstat -ltnp 2>/dev/null) | grep -E 'LISTEN' | head -20
echo "== comfy dirs"; ls -d /root/*/ 2>/dev/null; find / -maxdepth 4 -type d -name ComfyUI 2>/dev/null | head
echo "== workflows (json with H3/minimax/t2v in name)"; find / -xdev \( -path /proc -o -path /sys \) -prune -o -type f -iname '*.json' -print 2>/dev/null | grep -iE 'h3|minimax|hailuo|t2v|文生|视频' | head -60
echo "== user workflows dir"; find / -maxdepth 6 -type d -path '*user/default/workflows' 2>/dev/null | head; 
for d in $(find / -maxdepth 6 -type d -path '*user/default/workflows' 2>/dev/null | head -3); do ls -la "$d" | head -60; done
echo "== models mentioning h3/minimax"; find / -maxdepth 7 \( -path /proc -o -path /sys \) -prune -o \( -iname '*h3*' -o -iname '*minimax*' \) -print 2>/dev/null | grep -iE 'model|safetensors|gguf' | head -40
echo "== autostart script head"; sed -n 1,60p /root/zealman-app/scripts/improved-autostart.sh 2>/dev/null
