# 莱德利基：定妆和跪拜。python3 king.py 图.jpg sheet|kneel 倍率
from isle import *
import actor
from actor import Person
LOOK=dict(shell=True,skin='#d9a37c',hair='#3c3436',coat='#cdbd9c',trim='#7a4a2c',inner='#b98d5e',sash='#8c3b2a',edge='#c9963e',pants='#d9a37c',wrap='#d9a37c',leather='#2f6163',boot='#7a5236',use_scarf=False,gourd=False,stripes=False,pony=False,headsize=.86,iris='#b8791f',shellc='#2f6163',shelle='#d9a24a')
KNEEL=dict(hipy=-.325,hipz=-.02,lean=9,hiplean=4,footL=(.035,0,.20,0),footR=(.02,.0,-.33,72),armR=(28,6,62,-25),handR='fist',armL=(42,16,60,0),handL='relax',headup=16,headyaw=-5,tilt=-3,mood='sad',talk=.22,look=(0,.7),brow=.5)
if __name__=='__main__':
    mode=sys.argv[2];sc=float(sys.argv[3]);W=int(1920*sc)//2*2;Hh=int(1080*sc)//2*2;S=Isle(1);P=Person(**LOOK);I=[]
    def shot(o,x,z,yaw,c,f,t=1.):
        P.pose(o,t);M=xf((x,H(x,z)-.01,z),yaw);S.draw(P.inst(M));return shoot(c,f,t,W,Hh,14)
    x,z=.2,-9.;g=H(x,z)
    if mode=='sheet':
        W=Hh*2//3
        for o,y in((dict(),.45),(dict(mood='happy',headup=5),-.6),(dict(armR=(150,20,30),handR='palm',mood='shock'),.2),(dict(),math.pi+.5)):I.append(shot(o,x,z,math.pi+y,[x,g+.78,z-4.,0,-.03],Hh*2.05/sc*sc*1920/W))
        cv2.imwrite(sys.argv[1],np.hstack(I),[1,94])
    else:
        x,z=.0,-8.6;g=H(x,z);cv2.imwrite(sys.argv[1],shot(KNEEL,x,z,math.pi-.22,[x+.28,g+.92,z-2.75,-.175,-.060],1330.),[1,95])
