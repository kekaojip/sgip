# -*- coding: utf-8 -*-
"""《飞升考试》补图：众魂指着你、刻杠特写、开场重画、问大衍神君、掀耳机、于坤的卡、图4和图44重画"""
import sys,os,math
if __name__=='__main__' and sys.argv[1]=='one' and float(sys.argv[3])>=200: # 200 以上：借 film_dj 重渲满天神魂
    os.environ.update(BEATS='b_dj.json',STORY='s_dj.json'); os.execvp('python3',['python3','film_dj.py','one',sys.argv[2],{200:'7.5',201:'10.5',202:'13.5'}[int(float(sys.argv[3]))]])
import film_gg as G_
from film_gg import *
from film_lz import khl5,KE5,dao,XF,ZF
from film_dj import kye_dj,zp
from renwu import both,ga,erji
import people
from leng import _svg,_big
SF='Noto Serif CJK SC'; F32=np.float32; ALL=('hanq',)+KS+('jie','dizi'); kit.SH.clear()
KO=dict(setsyr.PKN); reg('KO3',lambda:khl5(3,0),'KO3L',KE2,KO,real.DAYL,.66)
KO4=dict(setsyr.PKN); reg('KO4',lambda:khl5(4,1),'KO4L',KE2,KO4,real.DAYL,.66)
# 0 众魂一起指着你：左右两边伸直胳膊，并起两根手指，全指中间那一个；墨大夫的帽子已经从你肩膀后面露出来了
ZW=[('lv',330,170,300,-.05),('fen',610,130,290,.05),('jie',1300,130,290,.05),('zi',1590,170,300,-.05),
 ('wan2',130,330,380,.0),('shusheng',440,330,390,.06),('heshang',1490,330,390,.06),('chan',1790,330,380,.0),
 ('daozhang',250,560,470,-.10),('diao',1680,560,470,-.10),
 ('man',90,770,560,-.22),('yu',470,800,560,-.30),('hanq',1450,800,560,-.30),('yatou',1840,770,560,-.22)]
@tk(0,0,1,0,*DAY,[(0,0,R_(0,3.4,1.6,0,3.0,12,1100),12)])
def _(c):
    dim(c,.74,4)
    def one(w,x,y,h,up,**o):
        L=x<960; im=hunimg(w,h,dict(sR=-1.57+up,eR=0,sL=.15,eL=-.2,iR=-1.5),not L,1.,**dict(dict(eyes='open',mouth='flat',fR='jue'),**o)); k=h/300; fx=soft.FX*k if L else im.shape[1]-soft.FX*k; c.post(lambda V:ov(V,im,int(x-fx),int(y-(soft.FY-219)*k)))
    for q in ZW[:-4]: one(*q)
    im=hunimg('mo',700,dict(sR=.2,sL=-.2),False,1.,eyes='happy',mouth='smile'); k=700/300; c.post(lambda V:ov(V,im,int(1130-soft.FX*k),int(640-(soft.FY-219)*k)))
    tucao(c,'ni',.1,x=930,y=600,r=205,kind='jing',tilt=0,calm=True,say=lambda u:.7)
    for q in ZW[-4:]: one(*q)
# 1 刻杠特写
def shoudao(): # 握着小刀的手，从右边伸进来
    return '<defs><radialGradient id="a" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fbf1e2"/><stop offset="1" stop-color="#dcb98f"/></radialGradient><linearGradient id="b" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#f4fafc"/><stop offset=".5" stop-color="#b9c8d0"/><stop offset="1" stop-color="#7f929c"/></linearGradient><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#58b0cc"/><stop offset="1" stop-color="#1f5f7c"/></linearGradient></defs><path d="M560 210L1100 20V560L640 470Z" fill="url(#s)"/><path d="M548 196L640 172L720 470L610 486Z" fill="#cfe0e2"/><g transform="rotate(20 470 340)"><path d="M20 322L260 286V372L90 372Q44 366 20 322Z" fill="url(#b)"/><path d="M20 322L260 286V302L60 334Z" fill="#fff" opacity=".8"/><rect x="254" y="278" width="26" height="104" rx="6" fill="#d9a13a"/><rect x="278" y="288" width="300" height="84" rx="34" fill="#6b3f1c"/><path d="M296 304H540" stroke="#a8703a" stroke-width="10" stroke-linecap="round"/></g><circle cx="500" cy="338" r="128" fill="url(#a)"/><path d="M396 300q-30 34 -6 74M412 392q22 40 66 34M486 440q34 10 62 -10" stroke="#c9a07a" stroke-width="10" fill="none" stroke-linecap="round"/>'
@tk(1,0,2,0,'KO4',KO4,[(1,0,R_(.40,.44,2.86,.44,.36,3.72,1500),1.)])
def _(c):
    q=_svg('sd',1100,640,shoudao(),1.); c.post(lambda V:ov(V,q,1130,330))
    c.post(lambda V:ov(V,_svg('mx',400,300,''.join(f'<path d="M{x} {y}q14 -22 30 -6q12 14 -4 22" stroke="#f4d49a" stroke-width="9" fill="none" stroke-linecap="round"/>' for x,y in ((60,60),(150,20),(210,96),(90,150),(260,40),(180,190)))),980,560))
# 2 开场重画：跟结尾同一张桌子，三道旧杠
@tk(2,0,3,0,'KO3',KO,[(2,0,R_(.06,1.42,.62,.04,1.06,4.4,1230),5)])
def _(c):
    for j,z in enumerate(ZF):
        for i,x in enumerate(XF): w=KS[(i*5+j*7)%len(KS)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='half',mouth='none' if w in('laotou','man') else 'flat',look=(0,-2),armR=-.4,armL=.4,size=SIZE.get(w,1.),blink=0)
    c.M('hanli',0,4.62,y=.22,sit=True,contact=0,eyes='half',mouth='flat',look=(0,-1),armR=-.55,armL=.55,size=1.08,blink=0)
# 3 你怎么不抄？
def crowd(c,sd=9,ok=lambda x:1):
    r=RS(sd)
    for i in range(26): z=r.uniform(10.5,16); x=r.uniform(-9,11)*(z/12); y=r.uniform(-.3,1.)+(z-10)*.3; p=ALL[(i*7+2)%len(ALL)]; q=('ju','you')[i%2]; t=r.uniform(-.16,.16); ok(x) and H1(c,p,q,x,y,z,.95,flip=bool(i%2),op=.9,rot=t,h=300)
@tk(3,0,4,0,'KYE',KYL,[(3,0,R_(.1,2.15,.9,-.25,1.72,7,1330),6)])
def _(c):
    ye(c); crowd(c); ribbon(c,.42,2.36,7.02,2.7,.6,.35,.24,1); dj(c,0,.70,7.0,1.24,armR=-1.02,eR=.1,armL=1.02,eL=-.1,stR=1.32,stL=1.32,mouth='smile',tilt=.14)
    c.M('ni',-1.72,5.35,y=.02,eyes='open',mouth='talk',open=.6,look=(6,1),lean=.12,armR=-1.35,eR=-.1,armL=.25,size=1.22,blink=0); zp(c,1.95,.32,5.6,1.02,tilt=.08); guan(c,.8)
# 4 掀开耳机：放！
def erji2(P,O,ink,G,E): # 一只罩子被扯开了
    G('translate(0 -135)'); P('M-45 0C-50 -58 -22 -61 0 -61C40 -62 62 -44 78 -26',None,'#10352e',10); P('M-45 0C-50 -58 -22 -61 0 -61C40 -62 62 -44 78 -26',None,'#3fae92',6.4)
    for s,dx,dy,a in ((-1,0,0,0),(1,34,-14,-28)): G(f'translate({dx} {dy}) rotate({a} {s*50} 0)'); P(f'M{s*36} -16Q{s*40} -22 {s*50} -20Q{s*60} -14 {s*60} 3T{s*50} 25Q{s*40} 26 {s*36} 20Z','#14463c'); O(s*51,2,10.5,19,'#3fae92'); O(s*52,2,7,14,'#7fe8cc'); O(s*52,2,3.6,8,'#14463c'); E()
    O(41,8,6,7,'#fffdf4'); P('M44 5q-4 -3 -5 1t2 5',None,'#c9b494',.9,.8); E()
from chuanyue import C as C_
C_['dayan2']=dict(C_['dayan']); people.LOOK['dayan2']=dict(people.LOOK['dayan'],over=erji2)
@tk(4,0,5,0,'KYE',KYL,[(4,0,R_(.0,2.3,2.4,.15,2.02,7,1330),6)])
def _(c):
    ye(c); crowd(c,4,lambda x:x<1.5 or x>6); c.M('dayan2',-.45,7.0,**dict(y=.70,size=1.24,snap=1,contact=0,nosh=1,eyes='none',look=(0,3),lean=.03,armR=-1.02,eR=.1,armL=1.02,eL=-.1,stR=1.32,stL=1.32,mouth='o',tilt=-.06))
    guan(c,.7); tucao(c,'ni',12.1,x=1500,y=560,r=235,kind='hou',tilt=-4,rig=dict(sR=-1.95,eR=-.05,sL=1.5,eL=1.5),say=lambda u:.95)
# 5 唰地坐回去，桌上有显示器
@tk(5,0,5,1,'KJK',KKL,[(5,0,R_(.42,4.02,.62,.42,1.30,8,1010),9)])
def _(c):
    seats(c,ZK,skip=((3,0),(1,1)),n=8); D_=ZK[0]-ZB[0]
    c.M('man',.72,8.75+D_,eyes='closed',mouth='flat',walk=True,armR=-1.35,eR=-1.2,armL=1.0,eL=1.4,lean=.22,legs=26,size=1.12,blink=0)
    c.M('fen',-4.55,ZK[1]+.66,y=.10,sit=True,contact=0,eyes='closed',mouth='flat',size=.84,blink=0); c.M('heshang',-3.85,ZK[1]+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='flat',size=1.0,blink=0)
    for i,(x,z,w) in enumerate(((-6.5,8.3,2.),(-2.7,8.1,2.1),(4.4,8.2,2.2),(6.8,9.9,2.),(-.6,10.6,2.),(2.7,12.2,2.))): chen(c,x,-.10,z+D_,w*1.5,i)
import ka
KY_=dict(who='yu',name='于坤',zi='话',col='#b8281c',tou='考试可以输　嘴不能停',xiao='全场举手最快，卷子一个字没写',zhi=[('开口','一直'),('闭嘴','没学过'),('第三题','再放一遍')],zhu=[('木','#2f9a4a',0),('火','#d8402a',0),('土','#c8902a',0),('金','#d8b04a',0),('水','#2f7fc8',0)])
from film_lz import KAN
if __name__=='__main__' and sys.argv[1]=='one' and float(sys.argv[3])>=100: K_=ka.Ka((KY_,KAN)[int(float(sys.argv[3]))-100],dict(gun=0.,men=.5,zhuan=.8,ban=1.2,jian=(1.5,2.,2.5,3.),tui=99.),int(os.environ.get('SPP','28'))); cv2.imwrite(sys.argv[2],K_.draw(6.,np.zeros((1080,1920,3),np.float32)),[1,93]); sys.exit()
if __name__=='__main__': run(sys.modules[__name__])
