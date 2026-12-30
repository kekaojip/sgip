#!/bin/bash
# 取回分镜图
cd /home/claude/sgip; H=$(git rev-parse HEAD); n=(x 面摊开张 一百点满 差点让老虎吃了 漏雨滴醒 没脑袋的山神 踮脚找贡品 老鼠屎 行脚商跑进来 头顶上的小字 差点踩到你 面汤卧鸡蛋 连汤底都舔了 打听地方 烤草鞋 门口有人 伥鬼 手缩回来 有脚有影子 穿好)
for i in $(seq 54); do git fetch -q --depth 1 origin +render-out:refs/remotes/origin/render-out +render-log:refs/remotes/origin/render-log; [ "$(git show origin/render-out:sha.txt)" = "$H" ] && ok=1 && break; [ "$(git show origin/render-log:sha.txt)" = "$H" ] && { git show origin/render-log:log.txt | tail -30; exit 1; }; sleep 10; done
[ -n "$ok" ] || { echo 还没好; exit 2; }
D=$(mktemp -d); git archive origin/render-out | tar x -C $D; ls $D | grep err; python3 - $D "${n[@]}" <<'P'
import json,sys,shutil,os
D=sys.argv[1];n=sys.argv[2:];j=json.load(open(D+'/job.json'))
for k,(a,b) in enumerate(j['segs']):
    f=f'{D}/s{k:02d}.jpg'
    if os.path.exists(f): shutil.copy(f,f'/home/claude/pian/tu/fj/{a:02d}-{n[a]}.jpg');print(a,json.load(open(f[:-3]+'json'))['sec'],'秒')
    else: print('缺',a,open(f[:-3]+'err').read()[-500:] if os.path.exists(f[:-3]+'err') else '')
P
cd /home/claude/pian && python3 zong.py
