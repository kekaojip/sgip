# 第三轮：启动 ComfyUI，等它就绪，导出 H3 文生视频要用的节点定义
OUT="$(dirname "$0")/../results/003_start_comfy"; mkdir -p "$OUT"
echo "== dist U03 api files"; ls /root/zealman-app/dist | grep -iE 'U03|h3' | head -20
cp /root/zealman-app/dist/U03*.json "$OUT/" 2>/dev/null
echo "== start-comfyui.sh"; sed -n 1,200p /root/zealman-app/start-comfyui.sh
echo "== start-services.sh (comfy part)"; grep -nE 'comfy|6006|main.py' -i /root/zealman-app/start-services.sh | head -30
up(){ for p in 6006 8188; do curl -s --max-time 3 http://127.0.0.1:$p/system_stats >/dev/null && { echo $p; return 0; }; done; return 1; }
if ! up >/dev/null; then
  echo "== launching ComfyUI"
  cd /root/zealman-app && setsid nohup bash /root/zealman-app/start-comfyui.sh > /tmp/comfy-start.log 2>&1 < /dev/null &
fi
for i in $(seq 1 100); do P=$(up) && break; sleep 6; done
echo "== comfy port: ${P:-NOT UP after 10 min}"; tail -30 /tmp/comfy-start.log 2>/dev/null
[ -n "$P" ] || exit 1
for n in ZealmanVideoOutput VAEDecodeAudio VAEDecode KSamplerSelect BasicScheduler SamplerCustomAdvanced BasicGuider RandomNoise MiniMaxH3ImageToVideo VRAMCleanup RTXVideoSuperResolution H3SigmaRefiner MiniMaxChunkFeedForward MiniMaxLowVRAMAttention ModelPreviewOverrideKJ ZealmanH3ModelLoader ZealmanH3PickReferenceMedia; do
  curl -s --max-time 30 "http://127.0.0.1:$P/object_info/$n" > "$OUT/oi_$n.json"
done
ls -la "$OUT"
curl -s http://127.0.0.1:$P/system_stats
