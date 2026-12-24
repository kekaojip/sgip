# -*- coding: utf-8 -*-
"""第六段：标准答案 → 看缘分，正确 → 五十三份 → 判决书 → 飞升跟丢 → 仙界拉远"""
from eh import *
from leng import kepu
from film_d4 import juanzi,bang,yizhang,laotou_,yunh
from film_lz import ZM,MY,MZ,guangzhu,shuzhu,SF
def kan_(c,u,hu=False): # 全场抬头看天
    for j,z in enumerate(ZK[:8]):
        for i,x in enumerate(XS):
            w={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; h=w=='hanli'; p=i*1.9+j*2.7; J_=abs(math.sin(c.T*8+p)) if hu and not h else 0
            c.M(w,x,z+.62,y=.10+.34*J_,sit=True,contact=0,eyes='half' if h else 'happy' if hu else 'wide',mouth='none' if w in('laotou','man') else 'flat' if h or not hu else 'grin',look=(0,-1) if h else (0,-4),armR=-.4 if h or not hu else -2.5+.3*math.sin(c.T*9+p),armL=.4 if h or not hu else 2.5+.3*math.sin(c.T*9+p+1),size=SIZE.get(w,1.),snap=1,blink=0)
TI=R_(.0,3.3,1.5,.0,3.0,12,1080)
# 0 天上垂下一张卷子：你的
@fei(0,'KJB',KJB,[(0,0,3.5,2.3,0,2.5,12,1080),(.55,0,3.5,2.3,0,4.0,12,1080),(2.6,0,3.5,2.3,0,4.2,12,1100)],12,mo=.4)
def _(c):
    u=c.at(0); kan_(c,u); X,Y=proj(c.cam,0,6.3,13.); guangzhu(c,960,560,.30*es(u/.5)); beams(c,.55*es(u/.5)); e=spr(u-.35,8,5); q=_svg('shiti3',1120,1060,shiti(3)); q=cv2.resize(q,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA); h=q.shape[0]; m=cv2.getRotationMatrix2D((q.shape[1]/2,h/2),2.2*math.sin(u*2.2),1.); q=cv2.warpAffine(q,m,(q.shape[1],h)); c.post(lambda V:ov(V,q,960-q.shape[1]/2,-h+(h+110)*e))
    v=u-1.45
    if v>0: z=1+1.5*math.exp(-v*22); im=_svg('bzda',760,230,f'<g transform="rotate(-7 380 115)"><rect x="40" y="34" width="680" height="160" rx="14" fill="#fffaf0" opacity=".88"/><rect x="40" y="34" width="680" height="160" rx="14" fill="none" stroke="#d8261c" stroke-width="14"/>'+tx(380,158,122,'标准答案','#d8261c',900,SF)+'</g>'); im=cv2.resize(im,None,fx=z,fy=z); c.post(lambda V:ov(V,im,1010-im.shape[1]/2,560-im.shape[0]/2,min(1,v*16))); jolt(c,T(0)+1.47,14)
# 1 第一题，看缘分，正确
@tk(1,0,2,0,'PK',setsyr.PKN,[(1,0,R_(0,1.5,.2,0,1.42,6.4,1420),6)])
def _(c):
    u=c.at(1); kepu(c,'御剑飞行原理',[(.4,'F = 剑 × 灵力²'),(1.2,'v = √(F ÷ 体重)'),(2.0,'h = v × 胆子')],(3.3,'∴ 看缘分'),T(1)-9,'御剑'); k=es((u-.5)/.7)
    zm(c,1+.38*k,1250,640); f=lambda a,d:cl((u-a)/d)
    if u>1.55: g=f(1.55,.22); c.post(lambda V:ov(V,_svg('gou%d'%int(g*8),620,520,f'<g fill="none" stroke="#ff4a38" stroke-linecap="round" stroke-linejoin="round" stroke-width="34"><path d="M60 250L170 380L430 60" stroke-dasharray="600" stroke-dashoffset="{600*(1-int(g*8)/8):.0f}"/></g>'),1330,470))
    if u>2.0: z=1+1.6*math.exp(-(u-2.0)*22); im=cv2.resize(_svg('yibai',640,300,'<text x="320" y="230" transform="rotate(-8 320 150)" font-family="Noto Serif CJK SC" font-weight="900" font-size="200" fill="#ff4a38" text-anchor="middle">100</text>'),None,fx=z,fy=z); c.post(lambda V:ov(V,im,1690-im.shape[1]/2,250-im.shape[0]/2,min(1,(u-2.0)*16))); jolt(c,T(1)+2.02,14)
    flash(c,cl(1-u/.12))
# 2 满分，五十三份
@tk(2,0,3,0,'KJB',KJB,[(2,0,R_(.0,3.5,2.3,0,3.0,12,1080),12)])
def _(c): u=c.at(2); kan_(c,u,u>.30); juanzi(c,16,4,((-6,6),(5.,12.),6.5),1.1,T(2)); e=spr(u-.05,11,7); bang(c,'满分　五十三份',-140+290*e,'w53',1.); jolt(c,T(2)+.33,12); flash(c,cl(1-u/.12))
# 3 你的判决书
PN=dict(KAN,zhi=[('姓名','监考官'),('成绩','满分，五十三份'),('意愿','没问')])
@tk(3,0,4,0,'KJB',KJB,[(3,0,R_(.0,3.5,2.3,0,2.6,12,1080),12)])
def _(c): f=FN('film_d4',3); f(Sh(c,2.58))
card(PN,T(3),3.0)
# 4 飞升：镜头追、追丢了、又找着
def H4(u): return MY-.62+.9*max(0,u-.55)**1.7*2.2 # 你升多高
def lu4(u):
    y=H4(u)+1.0
    if u<1.0: k=ease(max(0,(u-.62)/.38)); return R_(0,3.4,-1.2,0,3.55+.35*k,8,1080)
    P=[(1.0,0,3.9),(1.3,0,6.4),(1.55,0,7.2),(1.85,-4.2,7.6),(2.05,-4.4,7.5),(2.35,3.6,8.0),(2.52,3.8,8.1),(2.80,.55,8.6),(3.6,.35,9.4)]
    from scipy.interpolate import PchipInterpolator
    t=[p[0] for p in P]; X=float(PchipInterpolator(t,[p[1] for p in P])(min(3.6,u))); Yy=float(PchipInterpolator(t,[p[2] for p in P])(min(3.6,u))); return R_(0,3.4,-1.2,X,Yy,8,1080+520*ease((u-2.55)/.5) if u>2.55 else 1080)
@fei(4,'KMF',KML2,lu4,8,mo=.55)
def _(c):
    u=c.at(4); s=math.sin(u*17)
    for j,z in enumerate(ZM):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j+2)%len(ALL)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='wide',mouth='none' if w in('laotou','man') else 'o' if (i+j)%2 else 'flat',look=(-1 if x>0 else 1,-3),armR=-.4,armL=.4,size=SIZE.get(w,1.),blink=0)
    juanzi(c,16,5,((-6,6),(4.6,9.),7.),.7,T(4)-3); on=.35<u<2.1
    if u<2.55: X,Yy,Zz,S=.04*s,H4(u),MZ+.10,1.08
    else: X,Yy,Zz,S=.45+.10*math.sin(u*3),9.35+.35*(u-2.55),12.,1.05
    c.F(lambda F,J:[F.rib([J(X,Yy+lo+v*16,Zz+.3)[0] for v in np.linspace(0,1,14)],w,(190,235,255),a,ta=.10,tb=.02) for lo,w,a in ((-.4,170,.07),(1.95*S,130,.16),(1.95*S,50,.18))])
    c.M('ni',X,Zz,y=Yy,snap=1,contact=0,nosh=1,eyes='wide' if int(u*3)%4 else 'strain',mouth='yell' if on or u>2.6 else 'o',open=.5+.5*abs(math.sin(u*12)),armR=-2.3+.35*math.sin(u*13),eR=-.1,armL=2.3+.35*math.sin(u*13+1),eL=.1,size=S,tilt=.10*math.sin(u*9),blink=0); u<.5 and flash(c,.7*cl(1-u/.18))
# 5 没人救场，越退越远
@fei(5,'KXJ',KXL,[(0,3.2,1.75,2.4,3.35,1.42,6.3,1300),(1.6,3.0,1.78,1.9,3.1,1.45,6.3,1290),(2.6,.6,2.3,-1.2,.6,1.8,8,1180),(4.2,.05,3.3,-6.4,.05,2.35,8,1080)],7,mo=.4)
def _(c): u=c.at(5); s=es((u-.75)/.40)*(1-es((u-1.75)/.35)); laotou_(c,u*.8,1-es((u-.1)/.4),ni=dict(eyes=ey(u,'open',.45) if s<.6 else 'closed',look=(0,0) if u<.35 else (0,2),armR=-.9-.60*s,eR=-1.0-.35*s,tilt=-.08*s)); yunh(c); [yunb(c,x+.2*math.sin(c.T+i),y,z,w,i,.9,(1.,1.,1.)) for i,(x,y,z,w) in enumerate(((-5.5,-1.2,-1.,6.),(5.5,-1.3,-1.2,6.),(0,-1.9,-2.,6.5)))]
if __name__=='__main__': run_(sys.modules[__name__])
