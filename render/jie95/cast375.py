import sys
from bus import *
import sea
C_['nai']=dict(cloth='#b23a3f',light='#b23a3f',belt='#b23a3f',tie='#2a2826',mod=1,wear='mian',hs='jin',jin='#3f7f73',jin2='#e9d9a8',fl='#f3d3cf',hair='#b7b3ac',old=1)
C_['xz']=dict(cloth='#2f5fa0',light='#2f5fa0',belt='#2f5fa0',c2='#c8423a',tie='#2a2826',mod=1,wear='sport',hs='fen',hair='#2b2523')
C_['gui']=dict(cloth='#5d6640',light='#5d6640',belt='#5d6640',tie='#2a2826',mod=1,wear='coat',hs='hat',fur='#6a4c36',hair='#25221f')
def cai(P,O,ink,G,E): # 网兜，里头一棵大白菜
    P('M0 0Q-4 10 -15 20M0 0Q4 10 15 20',None,'#d9584e',2.2);P('M-13 22Q-20 44 -4 54Q8 58 16 46Q22 32 13 20Q0 10 -13 22Z','#f1efdb',ink,2);P('M-12 24Q-10 10 -2 12Q4 4 10 14Q16 12 13 24Q0 30 -12 24Z','#8fb35e',ink,1.6);P('M-7 26Q-10 42 0 52M4 26Q4 42 5 53M11 25Q16 38 9 49',None,'#cfd3a6',2);P('M-15 20Q0 34 17 26M-17 32Q0 46 20 36M-13 44Q2 56 16 46M-15 20Q-6 40 6 57M-2 16Q10 34 14 50M12 17Q0 36 -10 50',None,'#d9584e',1.3,.85)
def lights(night=1):
    if night:sea.AMB,sea.SUN,sea.RIM,sea.NK=(.34,.40,.56),(.82,.62,.36),(.55,.75,1.15),.35
if __name__=='__main__':
    lights();I=[]
    for w,k in(('xz',dict(psi=16,sm=-.6,mo=.6,mw=.9,br=.5,aR=-1.1,eR=-.9,aL=.9,eL=.7,bend=-6)),('nai',dict(psi=12,sm=.0,aR=-1.7,eR=-.5,br=.4,lean=.08,bend=6)),('gui',dict(psi=4,sm=-.3,eo=.75))):
        s=ACT(**k);q=relight(draw(s,w,holdL=cai if w=='nai' else None,fL='fist' if w=='nai' else 'open'),0,1.,head_px(s));a=q[...,3:];o=q[...,[2,1,0]]+(1-a)*np.array([.20,.15,.13],F);o=o[-int(o.shape[0]*.62):];I.append((np.clip(o,0,1)*255).astype(np.uint8))
    cv2.imwrite('cast375.jpg',np.hstack(I))
