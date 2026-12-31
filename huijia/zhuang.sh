set -e
for n in 1 2 3; do sudo timeout 150 apt-get install -y -qq --no-install-recommends fonts-noto-cjk fonts-noto-cjk-extra >/dev/null 2>&1 && break; sudo timeout 60 apt-get update -qq || true; done
python3 -m pip install -q --break-system-packages numpy scipy opencv-python-headless Pillow
cd "$(dirname "$0")" && g++ -O3 -march=x86-64-v3 -ffast-math -fno-finite-math-only -fopenmp -shared -fPIC -std=c++17 pt.cpp -o libpt.so
