cd /home/claude/pian; mkdir -p tu/fj; n=(x 面摊开张 一百点满 差点让老虎吃了 漏雨滴醒 没脑袋的山神 踮脚找贡品 老鼠屎 行脚商跑进来 头顶上的小字 差点踩到你 面汤卧鸡蛋 连汤底都舔了 打听地方 烤草鞋 门口有人 伥鬼 手缩回来 有脚有影子 穿好)
for t in "$@"; do SPP=10 BGS=.75 python3 xx.py tu $(python3 -c "print($t-.5)") tu/fj/$(printf %02d $t)-${n[$t]}.jpg 2>&1 | grep -iE "error|停|Trace|缺|超出"; done; echo done
