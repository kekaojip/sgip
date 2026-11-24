# ComfyUI 手动启动报 HEAD 路由重复；看面板怎么启动画布、完整报错是哪个插件引起的
OUT="$(dirname "$0")/../results/004_comfy_debug"; mkdir -p "$OUT"
cp /tmp/comfy-start.log "$OUT/comfy-start.log" 2>/dev/null
echo "== import lines / route hints"; grep -nE "IMPORT FAILED|seconds|Traceback|add_get|route|aiohttp" /tmp/comfy-start.log | head -80
echo "== aiohttp version"; /root/miniconda3/bin/python -c "import aiohttp;print(aiohttp.__version__)"
echo "== server.js: how the canvas/comfy is started"; grep -nE "start-comfyui|spawn\(|exec\(|6006|canvas|/api/[a-z-]*(start|launch|comfy)" /root/zealman-app/server.js | head -60
echo "== routes dir"; ls /root/zealman-app/routes; grep -nE "start-comfyui|spawn\(|6006|router\.(get|post)\(" /root/zealman-app/routes/*.js 2>/dev/null | head -60
echo "== comfyui-versions"; ls -la /root/zealman-app/comfyui-versions /root/zealman-app/comfyui-versions/* 2>/dev/null | head -30
echo "== custom_nodes"; ls /root/ComfyUI/custom_nodes | head -120
