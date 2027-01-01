# 把 14 张样图拼成两条长图，只标序号：python3 pinban.py 样图目录
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1]; F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',40,index=2); I=[]
for i in range(14):
    p=Image.open(f'{D}/s{i:02d}_tu.png').convert('RGB').resize((1440,810),Image.LANCZOS); d=ImageDraw.Draw(p); d.ellipse([18,18,86,86],fill=(40,46,46)); s=str(i+1); w=d.textlength(s,font=F); d.text((52-w/2,22),s,font=F,fill='white'); I.append(np.array(p))
g=np.full((14,1440,3),(40,46,46),np.uint8)
for n,(a,b) in zip('上下',((0,7),(7,14))): L=[]; [L.extend([I[k],g]) for k in range(a,b)]; Image.fromarray(np.vstack(L[:-1])).save(f'{D}/分镜图_{n}.jpg',quality=90)
