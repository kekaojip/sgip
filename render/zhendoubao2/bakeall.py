import sys, os
os.environ['PLATES'] = sys.argv[2]; import stage, cv2, numpy as np
EX = dict(hall0=.40, hall1=.42, hall2=.42, hall3=.40, hall4=.42, hall5=.38, study0=1.25, study1=1.2, study2=1.2, study3=1.0, car0=.85, car1=1.3, car10=1.5, car11=1.8, dan0=1., dan1=1.1, field0=.60, field1=.6, wall0=.52, dune0=.60, mod0=1.05)
src, dst = sys.argv[1:3]
for n in (sys.argv[3:] or EX):
    f = f'{src}{n}.bin'
    if not os.path.exists(f): continue
    im = stage.bake(f, n, exp=EX[n], sat=.82, edge=.5, fogk=.8, brush=1.1)
    if im.shape[1] != 1920: cv2.imwrite(f'{dst}/{n}.jpg', cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_CUBIC), [1, 92])
    print(n, end=' ', flush=True)
