#!/bin/bash
# 只渲 [起,止) 帧：bash seg.sh 起 止 输出名
set -e; cd "$(dirname "$0")"; export PROJ=$PWD/film; sh motor/historia.sh segmento film $1 $2 $3.mp4 --raios ${RAIOS:-5}
