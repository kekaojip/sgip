cd /home/claude/pian; for t in "$@"; do SPP=4 BGS=.45 python3 xx.py tu $(python3 -c "print($t-.5)") fj/d$t.jpg 2>&1 | grep -iE "error|停|Trace|缺" ; done
