#!/bin/bash
# 分镜图上 GitHub 出：bash fenjing_gh.sh 出图.sh 提交说明 1 2 3 …（不写就全部 19 张）
S=/home/claude/sgip; N=haogan-ep1; cd /home/claude/pian
[ $# -gt 0 ] || set -- $(seq 19)
python3 - "$@" <<'P'
import shutil,json,sys,time
t='/home/claude/sgip/render/haogan-ep1';shutil.rmtree(t,ignore_errors=True)
shutil.copytree('/home/claude/pian',t,ignore=shutil.ignore_patterns('dz','.rw','vo','sounds','__pycache__','*.so','*.wav','*.mp4','*.jpg','*.png','pangbai.txt','peiyin.json','.git','fj','tu','cao.sh','chu.sh','pin.sh','yi.py','zong.py','fenjing_gh.sh'))
open(t+'/tu.sh','w').write('#!/bin/bash\n# 第几张分镜，出到哪\nset -e\npython3 xx.py tu $(python3 -c "print($1-.5)") $2.jpg\ntest -s $2.jpg\n')
json.dump({'shijian':time.strftime('%F %T'),'name':'haogan-ep1-fenjing','dir':'render/haogan-ep1','cmd':'bash tu.sh {a} {o}','from':1,'to':20,'parts':18,'segs':[[int(i),int(i)+1] for i in sys.argv[1:]],'clean':False,'env':{'SPP':'18','BGS':'1'}},open('/home/claude/sgip/render/job.json','w'),ensure_ascii=False)
P
cd $S; [ "$(git rev-parse HEAD)" = "$(git ls-remote origin refs/heads/render | cut -f1)" ] || { echo 远端有新提交，先看; exit 1; }
git add render/$N render/job.json; git commit -qm "haogan ep1 storyboard stills: $*" --allow-empty; git push -q origin HEAD:render && git log --oneline -1
