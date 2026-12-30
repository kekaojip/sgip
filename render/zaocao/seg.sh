# 渲一段：bash seg.sh 起帧 止帧 输出名（不带后缀）。无声，声音由 sheng.py 另做
set -e
F=$(python3 -c "print($1/24)"); T=$(python3 -c "print($2/24)")
python3 chupian.py . --out "$3.mp4" --from "$F" --to "$T" --sub 4 --scale "${SCALE:-1.5}"
python3 - "$3.mp4" $(($2-$1)) <<'P'
import subprocess,sys
n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',sys.argv[1]]).decode().strip().strip(','));print('帧数',n,'应该',sys.argv[2]);sys.exit(n!=int(sys.argv[2]))
P
