import sys
sys.argv=['x'];import pai,ren as RN
from pai import *
start();q=Scn(near=1);q.add('水泥',quad((-3,-.3,3),(6,0,0),(0,0,-6),1,(6,6)),(.5,.5,.5));q.flush()
for i,kd in enumerate(('song0','song1','song2','zhua0','zhua1')):
    for j in(0,1):
        for w in(0,1):put(RN.hand_(j,kd,.0026),'皮肤',T(-.6+i*.28+j*.13,.42-w*.24,0)@R('y',(0,PI/2)[w]*(1 if j==0 else 1)),(.80,.55,.40) if i<3 else (.38,.45,.38))
sky((.5,.5,.5),(.7,.75,.8),0.);rect_light((1.5,2.5,2.5),(.5,0,-.3),(0,.4,-.4),(1.,.9,.8),40.);L.neeall(1);L.build()
a=shoot((0,.5,3.),(0,.27,0),20.,1300,620,40,0.,3.);cv2.imwrite('/tmp/sh.jpg',film(clean(a),1.2)[...,::-1])
