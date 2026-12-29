#!/bin/bash
# 第几张分镜，出到哪
set -e
python3 xx.py tu $(python3 -c "print($1-.5)") $2.jpg
test -s $2.jpg
