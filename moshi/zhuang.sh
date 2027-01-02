# 装渲染要的东西；安装偶尔断网，限时重试，换镜像
cat > /tmp/z.sh <<'X'
set -e
sudo apt-get update -qq; sudo apt-get install -y -qq --no-install-recommends fonts-noto-cjk fonts-noto-cjk-extra ffmpeg >/dev/null
python3 -m pip install -q --break-system-packages playwright Pillow numpy scipy; python3 -m playwright install --with-deps chromium >/dev/null
X
for i in 1 2 3 4 5 6; do timeout -k 5 300 bash /tmp/z.sh && exit 0; sudo pkill apt || true; sudo dpkg --configure -a || true
  [ $i = 2 ] && sudo sed -i 's#azure\.archive\.ubuntu\.com#archive.ubuntu.com#g' /etc/apt/sources.list /etc/apt/sources.list.d/* /etc/apt/apt-mirrors.txt 2>/dev/null; sleep 15; done; exit 1
