# 出静帧大图：python3 still.py 起 止 输出名。每张存成 输出名_图名.png，另写一段 1 帧 1 秒的 mp4 给 get.sh 用
import sys,subprocess,cv2
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
subprocess.run([sys.executable,'card.py'],check=True); subprocess.run([sys.executable,'plant.py','全','桥'],check=True)
from world import film
N=['主角道具','丧尸','全','桥']; EN=['hero','zombie','wide','bridge']
for n,e in zip(N[a:b],EN[a:b]): cv2.imwrite(f'{o}_{e}.png',cv2.imread(f'图_{n}.png'))
film(o+'.mp4',lambda i:cv2.imread(f'图_{N[a+i]}.png'),b-a,1)
