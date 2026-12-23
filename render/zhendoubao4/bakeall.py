import sys, os
os.environ['PLATES'] = sys.argv[2]; import stage, cv2, numpy as np
# 场景: (曝光, 补光, 对比)。白天亮堂，夜里也要看得清
EX = dict(hall0=(.58, .80, 1.45), hall1=(.58, .8, 1.45), hall2=(.58, .85, 1.4), hall3=(.56, .8, 1.45), hall4=(.60, .8, 1.45), hall5=(.52, .75, 1.45), study0=(1.45, .34, 1.4), study1=(1.4, .32, 1.4), study3=(1.3, .30, 1.4),
          car0=(1.25, .24, 1.4), car1=(1.35, .28, 1.45), car10=(1.6, .15, 1.4), car11=(1.6, .16, 1.4), dan0=(1.05, .34, 1.45), dan1=(1.05, .34, 1.45), field0=(.85, .22, 1.5), wall0=(.84, .14, 1.5), dune0=(.84, .14, 1.45), mod0=(1.25, .26, 1.4))
src, dst = sys.argv[1:3]
for n in (sys.argv[3:] or EX):
    f = f'{src}{n}.bin'
    if not os.path.exists(f): continue
    im = stage.bake(f, n, exp=EX[n][0], fill=EX[n][1], gam=EX[n][2], sat=1.12, edge=0, fogk=.5, brush=.4, post=0)
    if im.shape[1] != 1920: cv2.imwrite(f'{dst}/{n}.jpg', cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_CUBIC), [1, 92])
    print(n, end=' ', flush=True)
