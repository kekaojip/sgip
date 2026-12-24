# -*- coding: utf-8 -*-
"""第五段：看监控 → 翻一下页 → 倒过头变线稿 → 交卷"""
from eh import *
from huafeng import xian
# 0 有人作弊
@tk(0,0,1,0,'KSR',KSL,[(0,0,R_(2.25,2.58,4.6,2.42,2.44,7.3,1480),6)])
def _(c): u=c.at(0); xz(c,u,.2<u<2.15,look=(4,1) if u<1.6 else (-5*es((u-1.6)/.15),0))
# 1 越过你肩膀推进屏幕：屏保一闪，没了
def pingm(c): # 大屏幕四个角在画面上的位置
    return np.float32([proj(c.cam,.42+sx*1.06,2.26+.58+sy*.40,1.915) for sx,sy in ((-1,1),(1,1),(1,-1),(-1,-1))])
def tiep(c,im,a=1.): P=pingm(c); h,w=im.shape[:2]; q=cv2.warpPerspective(im,cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),P),(1920,1080),flags=cv2.INTER_AREA); c.post(lambda V:ov(V,q,0,0,a))
def ban(): # 台下
    return None
def niv(c,u,x=130,h=940,feet=1300): put_(c,bodyfig('ni',h,dict(sR=-.2,sL=.35,eL=.2,tilt=round(.04+.02*math.sin(u*2),2)),rear=True,lt=((.4,.6,.5),(.50,.52,.54),(.36,.42,.46),(.2,.24,.3))),h,x,feet)
@fei(1,'KJY',KJY,[(0,-.10,3.22,-2.15,.45,2.72,2,1400),(1.05,.62,3.10,-1.35,.90,2.76,2,1620),(1.6,.64,3.09,-1.30,.90,2.76,2,1640)],3.6,mo=.3)
def _(c):
    u=c.at(1); quanchang(c,n=7); tiep(c,_svg('baop',1062,400,BAO),1.) if u<.62 else None; .62<=u<.74 and tiep(c,_svg('baof',1062,400,'<rect width="1062" height="400" fill="#eafff2"/>'),1-(u-.62)/.14); niv(c,u,130-60*es(u/1.05),940,1300)
# 2 猛回头：后面空空的
@tk(2,0,3,0,'KSR',KSL,[(2,0,R_(1.15,3.05,3.6,1.25,3.0,8,1300),7)])
def _(c): u=c.at(2); t=es((u-.10)/.12); ni_(c,u+1,eyes='wide',mouth='flat',look=(7*t if u<.72 else -7,-1),lean=.12*t if u<.72 else -.12,rear=False,armL=1.0,eL=.3,armR=-.6,eR=-.6); u>.95 and c.F(lambda F,J:None)
# 3 4 屏幕里：还在，更挤了。整张画面就是监控
def jkp(c,z=1.): # 监控的样子：发绿、扫描线、机位字
    def f(V):
        q=V.out.astype(F32); g=q@np.array([.2,.6,.2],F32); q=q*.60+g[...,None]*np.array([.36,.45,.32],F32)+4; q[::4]*=.80; q[1::4]*=.92; y=int((c.T*420)%1300)-110; a,b=max(0,y),min(1080,y+110); b>a and q.__setitem__(slice(a,b),q[a:b]*1.10); d=int(c.T*25)
        if d%23<2: q=np.roll(q,9,1)
        V.out[:]=q.clip(0,255).astype(np.uint8)
    c.post(f); s='<rect width="1920" height="78" fill="#06140c" opacity=".72"/>'+tx(40,56,46,'01 号机位　监考台','#d8ffe0',700,SS,'start'); c.post(lambda V:ov(V,_svg('jkh',1920,1080,s),0,0)); int(c.T*2.5)%2 and c.post(lambda V:ov(V,_svg('jky',360,78,tx(330,56,46,'● 异常','#ff5a48',900,SS,'end')),1540,0))
def kuangk(c,x,y,z,w,t=''): X,Y=proj(c.cam,x,y,z); s=f'<path d="M4 40V4H40M{w-40} 4H{w-4}V40M{w-4} {w-40}V{w-4}H{w-40}M40 {w-4}H4V{w-40}" transform="translate(0 70)" stroke="#ff4a38" stroke-width="8" fill="none"/>'+(f'<rect width="260" height="60" fill="#ff4a38"/>'+tx(130,45,42,t,'#fff',900,SS) if t else ''); c.post(lambda V:ov(V,_svg('kk%d%s'%(w,t),max(270,w),w+80,s),X-w/2,Y-w/2-70))
def jiankong(c,u,talk=False,nin=None): # 椅子周围全是魂，墨大夫的梯子架到你肩边
    weizhe(c,sk=lambda x,y:1.5<x<3.4 and y<3.6); tizi(c,2.62,8.75,2.0,a=14.); hun(c,'mo',2.42,V0+1.02+.03*math.sin(u*4),8.6,1.02,'jk%d'%(int(u*8)%2 if talk else 0),True,.98,dict(sR=-1.75-(.16 if talk and int(u*8)%2 else 0),eR=-.5,sL=.6,eL=-.6,lean=.34),h=760,rot=.16+.02*math.sin(u*3),eyes='happy',mouth='talk' if talk and int(u*8)%2 else 'smile',warm=1.)
    c.M('ni',1.0,8.35,**dict(dict(NI,eyes='open',mouth='flat',look=(2,5),armL=.9,eL=-1.1,armR=-.95,eR=-1.0,size=1.06),**(nin or {}))); zj(c)
@fei(3,'KSR',KSL,[(0,1.35,3.05,2.6,1.35,3.12,8,1210),(1.6,1.5,3.05,3.5,1.55,3.12,8,1330)],7,mo=0)
def _(c): u=c.at(3); jiankong(c,u); jkp(c); [kuangk(c,x,y,8.8,w,t) for x,y,w,t in ((2.15,3.78,210,'疑似偷看'),(-.25,3.55,130,''),(.35,2.85,130,''),(1.1,4.3,130,'')) if u>.3]; flash(c,.7*cl(1-u/.12))
@fei(4,'KSR',KSL,[(0,1.55,3.05,4.7,1.62,3.12,8,1560),(2.4,1.60,3.08,5.05,1.66,3.16,8,1620)],5,mo=0)
def _(c): u=c.at(4); jiankong(c,u,.2<u<1.9,dict(eyes='wide' if u>1.5 else 'open',look=(2,3) if u<1.5 else (0,0))); jkp(c)
# 5 我倒回去看看
@tk(5,0,6,0,'KJB',KJB,[(5,0,R_(-.6,3.6,1.3,-.4,2.0,9,1100),8)])
def _(c): u=c.at(5); quanchang(c); dim(c,.9,2); speed(c,.7); tucao(c,'ni',T(5)+.02,x=1300,y=520,r=322+24*es(u/2.2),kind='hou',rig=dict(sR=-1.9,eR=-.1,sL=1.3,eL=1.2),say=lambda q:[1.,.55,.85,.4][int(c.T*10)%4] if q<2.2 else .3); jolt(c,T(5)+.16,14)
# 6 咔咔咔咔
def shub(d): # 手按在鼠标上
    return shoub(0,False).replace('</defs>','</defs><g transform="translate(120 40)"><path d="M130 30q-10 -90 60 -130" stroke="#2a2e34" stroke-width="12" fill="none"/><rect x="0" y="20" width="260" height="360" rx="125" fill="#e9eef0" stroke="#9aa6ac" stroke-width="5"/><path d="M130 22V150M4 150H256" stroke="#9aa6ac" stroke-width="5"/>'+('<path d="M8 146Q8 28 126 24V146Z" fill="#ff6a50"/>' if d else '')+'</g>').replace('<circle cx="250" cy="250" r="132"','<circle cx="250" cy="%d" r="132"'%(330+(14 if d else 0))).replace('M150 200q40 -46 96 -30M140 252q46 -36 104 -18M150 306q40 -28 92 -14','M180 230q30 -46 70 -30M250 236q30 -40 70 -20').replace('M150 380L352 380','M150 460L352 460').replace('M136 352H366L374 424H128Z','M136 432H366L374 504H128Z')
CL=[.18,.44,.60,.70,.78,.85,.91,.97,1.02,1.07,1.12,1.17]
@tk(6,0,7,0,'KJY',KJY,[(6,0,R_(.95,3.25,-.35,1.0,2.28,1.7,1500),2)])
def _(c): u=c.at(6); d=any(0<=u-t<.05 for t in CL); q=_svg('shub%d'%d,700,1500,shub(d)); k=3*math.sin(u*90)*(u>.6); c.post(lambda V:ov(V,cv2.resize(q,None,fx=1.25,fy=1.25,interpolation=cv2.INTER_AREA),690+k,230)); n=sum(u>=t for t in CL); n and c.post(lambda V:ov(V,_svg('dj%d'%min(n,12),760,150,'<g fill="#ff5a48" stroke="#fff" stroke-width="6" paint-order="stroke">'+''.join(f'<path d="M{70+i*52} 30L{20+i*52} 70L{70+i*52} 110Z"/>' for i in range(n))+'</g>'),110,110)); zm(c,1+.10*es(u/1.2),960,560)
# 7 倒过头了：全是铅笔稿
def gao(c,w,h,rig,x,f,j,**o): put_(c,xian(w,h,rig,**o),h,x+(0,3,-2)[j],f+(0,-2,3)[(j+1)%3])
def xg(c,u,tk_on,wide=True):
    j=int(c.T*8)%3; quanchang(c,shut=lambda i,k:False,eyes='wide',mouth='o',armR=-1.6,eR=0,armL=1.6); c.post(xiangao)
    s='<g fill="none" stroke-linecap="round"><path d="M960 330L-40 1010M960 330L1960 1010M960 330L420 1090M960 330L1500 1090M0 330H1920" stroke="#5a9adf" stroke-width="2.5" opacity=".55"/><path d="M960 0V1080" stroke="#5a9adf" stroke-width="2" opacity=".35" stroke-dasharray="14 10"/><rect x="60" y="46" width="1800" height="988" stroke="#3a3a40" stroke-width="3"/><path d="M60 46l-26 -26M1860 46l26 -26M60 1034l-26 26M1860 1034l26 26" stroke="#3a3a40" stroke-width="3"/></g><g transform="rotate(-4 1500 160)">'+tx(1560,150,46,'背景待画','#d8402e',900,SS)+'<path d="M1430 172Q1560 190 1690 166" stroke="#d8402e" stroke-width="5" fill="none"/></g>'
    c.post(lambda V:ov(V,_svg('gaozi2',1920,1080,s),(0,2,-2)[j],0)); gao(c,'mo',720,dict(sR=-1.0,eR=-1.35,sL=1.0,eL=1.35),330,1090,j,eyes='wide',mouth='teeth')
    b=int(c.T*9)%2 if tk_on else 0; gao(c,'yu',1020,dict(sR=-2.5+.2*b,eR=-.2,sL=.4,eL=-.3),900,1330,(j+1)%3,eyes='open',mouth='talk',open=.3+.4*b)
    n=.0<u-3.2; gao(c,'ni',1000,dict(sR=-.95,eR=-.55,sL=1.9 if not n else 1.5,eL=.6),1480,1310,(j+2)%3,eyes='wide',mouth='o' if n else 'yell' if u<.6 else 'flat',open=1.)
@tk(7,0,8,0,'KJB',KJB,[(7,0,R_(-.2,4.6,-3.2,.05,1.75,9,1080),9)])
def _(c): u=c.at(7); xg(c,u,.7<u<2.8); zm(c,1+.32*es((u-.5)/1.6),880,560); jolt(c,T(7)+.02,18); flash(c,cl(1-u/.12))
# 8 你低头看看自己，也没上色
@tk(8,0,9,0,'KJB',KJB,[(8,0,R_(-.2,4.6,-3.2,.05,1.75,9,1080),9)])
def _(c): u=c.at(8); xg(c,3.3+u,False); zm(c,1.75,1490,640); u>.95 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,np.float32([[1,0,6*math.sin(c.T*90)],[0,1,5*math.cos(c.T*77)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)))
# 9 ……交卷？  您要的胶卷
@tk(9,0,9,1,'KJB',KJB,[(9,0,R_(.3,3.5,2.3,.3,2.5,12,1150),12)])
def _(c):
    u=c.at(9); g=u>1.3; quanchang(c,ZK,8,shut=lambda i,j:False,eyes='happy',mouth='grin' if True else 0); dim(c,.80,3)
    b=0
    if g:
        v=u-1.3; on=.45<v<1.75; e=spr(v-.02,9,6); b=5*abs(math.sin(v*9))*on; X=-900*(1-e); put_(c,bodyfig('yu',900,dict(sR=-1.35,eR=-.35,sL=1.1,eL=.8),eyes='happy',mouth='talk' if on and int(v*9)%2 else 'grin'),900,400+X,1270-b); w=es((v-.4)/.5); c.post(lambda V:ov(V,_svg('jj',1500,700,film_bq.jiaojuan())[:,:int(470+1030*w)],520+X,400-b))
    s=es((u-1.25)/.18); tucao(c,'ni',T(9)-1,x=1130+470*s,y=520+10*osc_(u-1.9,14,6),r=300-30*s,kind='sheng' if u<1.75 and u>1.2 else 'jing' if u<=1.2 else 'wu',calm=True,say=lambda q:.55 if .2<u<1.05 and int(u*9)%2 else .25)
if __name__=='__main__': run_(sys.modules[__name__])
