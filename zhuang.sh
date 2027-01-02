#!/bin/bash
# 渲染机装工具：每一步都有时限，软件源卡住就换个法子
F="fonts-noto-cjk fonts-noto-cjk-extra"
timeout 60 sudo apt-get install -y -qq --no-install-recommends $F >/dev/null 2>&1 || { timeout 70 sudo apt-get update -qq; timeout 90 sudo apt-get install -y -qq --no-install-recommends $F >/dev/null; }
for i in 1 2; do timeout 70 python3 -m pip install -q --break-system-packages numpy scipy opencv-python-headless Pillow imageio-ffmpeg && break; done
[ -d oidn ] || { mkdir oidn; for i in 1 2 3; do timeout 60 curl -sL https://github.com/RenderKit/oidn/releases/download/v2.3.3/oidn-2.3.3.x86_64.linux.tar.gz | tar xz -C oidn --strip-components=1 && break; done; }
fc-list | grep -qi "noto.*cjk" && python3 -c "import cv2,scipy,PIL;print('工具齐了')"
