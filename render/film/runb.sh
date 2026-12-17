# 8287 帧分成小段，两个进程轮流领
cd "$(dirname "$0")"; mkdir -p outb
one(){ for k in $(seq $1 2 23); do a=$((k*346)); b=$((a+346)); [ $b -gt 8287 ] && b=8287; f=outb/s$(printf %02d $k); [ -f $f.ok ] || { python3 film5b.py seg $a $b $f && touch $f.ok; echo $k $(date +%T); }; done; }
one 0 & one 1 & wait; echo done
