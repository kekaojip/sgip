# 用官方启动脚本的环境启动 ComfyUI，只把最后一行换成跳过重复路由的包装器；然后导出节点定义
OUT="$(dirname "$0")/../results/005_start_comfy_patched"; mkdir -p "$OUT"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
up(){ curl -s --max-time 3 http://127.0.0.1:6006/system_stats >/dev/null; }
if ! up; then
  sed "s#/root/miniconda3/bin/python main.py --port#/root/miniconda3/bin/python $REPO/comfy_patched.py --port#" /root/zealman-app/start-comfyui.sh > /tmp/start-comfyui-patched.sh
  grep -n "comfy_patched" /tmp/start-comfyui-patched.sh
  setsid nohup bash /tmp/start-comfyui-patched.sh > /tmp/comfy-start2.log 2>&1 < /dev/null &
fi
for i in $(seq 1 100); do up && break; sleep 6; done
grep -E "relay-patch|Traceback|Error|To see the GUI|Starting server" /tmp/comfy-start2.log | head -20
up || { echo "COMFY NOT UP"; tail -40 /tmp/comfy-start2.log; exit 1; }
echo "== comfy up on 6006"
for n in ZealmanVideoOutput VAEDecodeAudio VAEDecode KSamplerSelect BasicScheduler SamplerCustomAdvanced BasicGuider RandomNoise MiniMaxH3ImageToVideo VRAMCleanup RTXVideoSuperResolution H3SigmaRefiner MiniMaxChunkFeedForward MiniMaxLowVRAMAttention ModelPreviewOverrideKJ ZealmanH3ModelLoader ZealmanH3PickReferenceMedia; do
  curl -s --max-time 30 "http://127.0.0.1:6006/object_info/$n" > "$OUT/oi_$n.json"
done
ls -la "$OUT"
