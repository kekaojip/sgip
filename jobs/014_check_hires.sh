# 看看提清晰度要用的模型在不在
cd /root/ComfyUI/models 2>/dev/null || exit 1
echo "== loras 768p / turbo"; find -L loras -iname "*h3*turbo*" 2>/dev/null | head -20
echo "== latent upscaler"; find -L . -maxdepth 3 -iname "*latent_upscaler*" 2>/dev/null | head
echo "== nodes"; for n in MinimaxH3LatentUpscaler3D MMH3LatentUpscaleWithModelParams RTXVideoSuperResolution; do printf "%s: " $n; curl -s --max-time 10 http://127.0.0.1:6006/object_info/$n | head -c 600; echo; done
nvidia-smi --query-gpu=memory.used,memory.total --format=csv
