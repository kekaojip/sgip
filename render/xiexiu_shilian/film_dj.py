# -*- coding: utf-8 -*-
"""《飞升考试》样图：定妆合影、考场（人各不同）、满天神魂里有一位在打碟、雷夜打碟正面、打碟带跳舞的"""
import sys,math
from leng import *
from leng import _svg
import film_kc as K
from film_kc import *
from renwu import *
import real,setsyr,real3d as R3,world
from changjing import decal,tx,reg,svgm
from riyue import _soft
from real3d import B,M,E,H,box,cyl,boxm,cylm,sph,tube,peaks,isle_,tiles
from film_kc import R_,RS,ground,rail,far,desk,pai,mast,vban
SF='Noto Serif CJK SC'
kit.SH.clear() if hasattr(kit,'SH') else None
F32=np.float32
# ================= 神魂 =================
CY=np.array([255,236,170],F32) # BGR 青白
def hunimg(who,h,rig=None,flip=False,warm=.0,**o): # 半透明的魂：青白、发光的边、下半身化成一缕尾巴
    im=bodyfig(who,h,rig,sc=3.2,lt=((-.4,.7,.6),(.86,.80,.74),(.34,.30,.26),(.5,.46,.36)),psi=12,**o).astype(F32); H_,W_=im.shape[:2]; a=im[...,3]/255
    c=im[...,:3]/np.maximum(a,1e-3)[...,None]; l=(c@np.array([.114,.587,.299],F32))[...,None]; c=c*(.74 if warm else .56)+(l/255)**.8*(np.array([246,252,255],F32) if warm else CY)*(.30 if warm else .44)+np.array([30,28,16],F32); k=h/300; ft=soft.FY*k; y=(np.arange(H_,dtype=F32)[:,None]-(ft-92*1.62*k))/(78*1.62*k); fade=np.clip(1-y,0,1)**.8
    e=np.clip(cv2.GaussianBlur(a,(0,0),max(1,k*3.2)),0,1); rim=np.clip(a-cv2.erode(a,np.ones((max(3,int(k*5)),)*2)),0,1)*.75; c=c*(1-rim[...,None])+np.array([255,252,226],F32)*rim[...,None]
    A=a*((.95 if warm else .84)*fade); gl=np.clip(cv2.GaussianBlur(a*fade,(0,0),k*9)*.55*(1-a),0,1); out=np.dstack([np.clip(c,0,255)*A[...,None]+(np.array([255,250,225],F32) if warm else np.array([255,226,120],F32))*gl[...,None],(A+gl*.42)*255]).clip(0,255)
    # 尾巴
    T=_svgn2(W_,H_,k); m=np.clip(y*1.6,0,1); t=T.astype(F32)*m[...,None]*.9; al=t[...,3:]/255; out=out+t*(1-out[...,3:]/255); q=np.ascontiguousarray(out.clip(0,255).astype(np.uint8)); return q[:,::-1].copy() if flip else q
_tl={}
def _svgn2(W,H_,k):
    if (W,H_) not in _tl:
        u=1.62*k; x,y=soft.FX*k,soft.FY*k; p=lambda a,b:f'{x+a*u:.1f} {y+b*u:.1f}'
        b=f'<defs><linearGradient id="t" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#d8f6ff" stop-opacity=".85"/><stop offset="1" stop-color="#6fd0ff" stop-opacity="0"/></linearGradient></defs><path d="M{p(-27,-66)}C{p(-34,-36)} {p(-14,-24)} {p(-6,-8)}C{p(0,4)} {p(-10,16)} {p(-20,22)}C{p(6,22)} {p(20,2)} {p(16,-20)}C{p(18,-36)} {p(30,-46)} {p(28,-66)}Z" fill="url(#t)"/>'
        _tl[(W,H_)]=_svg('hunwei%d'%W,W,H_,b)
    return _tl[(W,H_)]
def hun(c,who,x,y,z,s=1.,key='',flip=False,op=.95,rig=None,h=380,rot=0.,**o): # 飘着的魂。y 是脚的高度
    t=tex(('hun',who,key,flip,h),lambda:hunimg(who,h,rig,flip,**o)); H_,W_=t.shape[:2] if hasattr(t,'shape') else (h*430/300,h*460/300); k=1.75/300*300/h*s*SIZE.get(who,1.); w_,h_=h*460/300*k*1.0,h*430/300*k; w_*=1; ax=soft.FX/soft.CW; fy=(soft.CH-soft.FY)/soft.CH*h_
    c.w.bill(t,x,z,w_,h_,c.cam,y=y-fy,ax=ax if not flip else 1-ax,fl=36,L=(1.,0),out=c.out,op=op,rot=rot,piv=(0,fy))
TZ=dict(sR=-1.57,eR=0,sL=1.57,eL=0,iR=-1.5,iL=1.5) # 双手张直，原地转圈跳：ju 正面，you 转到背面
POSE=dict(ju=dict(rig=TZ,eyes='happy',mouth='grin'),tan=dict(rig=dict(sR=-1.35,eR=-.3,sL=.5,eL=-.5,lean=.22),eyes='wide',mouth='o'),you=dict(rig=TZ,eyes='happy',mouth='grin',rear=True),kan=dict(rig=dict(sR=-.6,eR=-1.1,sL=.5,eL=-.4,lean=.14,tilt=.1),eyes='open',mouth='flat'),wen=dict(rig=dict(sR=-1.9,eR=-.8,sL=.3,eL=-.3),eyes='wide',mouth='talk'))
def H1(c,who,p,x,y,z,s=1.,flip=False,op=.95,rot=0.,h=380,warm=0.): q=dict(POSE[p],warm=warm); hun(c,who,x,y,z,s,p+('w' if warm else ''),flip,op,rot=rot,h=h,**q)
# ================= 打碟台 =================
def pan_svg(tj): # 罗盘唱片：八卦一圈、刻度、正中太极
    s='<rect width="600" height="600" fill="#05070c"/><circle cx="300" cy="300" r="292" fill="#0a0e18"/>'
    s+=''.join(f'<circle cx="300" cy="300" r="{r}" fill="none" stroke="#123048" stroke-width="2"/>' for r in range(150,270,12))+'<circle cx="300" cy="300" r="281" fill="none" stroke="#35e6ff" stroke-width="15"/><circle cx="300" cy="300" r="128" fill="none" stroke="#35e6ff" stroke-width="9"/>'
    G=((1,1,1),(1,1,0),(1,0,1),(1,0,0),(0,1,1),(0,1,0),(0,0,1),(0,0,0))
    for i,g in enumerate(G): s+=f'<g transform="rotate({i*45+tj} 300 300) translate(300 112)" fill="#7ff6ff">'+''.join((f'<rect x="-38" y="{j*19-24}" width="76" height="11"/>' if v else f'<rect x="-38" y="{j*19-24}" width="32" height="11"/><rect x="6" y="{j*19-24}" width="32" height="11"/>') for j,v in enumerate(g))+'</g>'
    s+=f'<g transform="rotate({tj*1.7} 300 300)"><circle cx="300" cy="300" r="98" fill="#eafcff"/><path d="M300 202A98 98 0 0 1 300 398A49 49 0 0 1 300 300A49 49 0 0 0 300 202Z" fill="#0a1420"/><circle cx="300" cy="251" r="15" fill="#0a1420"/><circle cx="300" cy="349" r="15" fill="#eafcff"/></g>'; return s
def discm(svg,r):
    V,N,C_,T=svgm(svg,600,600,2*r,2*r,460,True); k=np.hypot(V[:,0],V[:,2])<=r*.995; return V,N,C_,T[k[T].all(1)]
RB=lambda i,n:'#%02x%02x%02x'%tuple(int(255*max(0,min(1,abs((i/n*6+o)%6-3)-1))) for o in (0,4,2))
def mix_svg(): # 中间的调音区：推子、按键、水镜波形
    r=RS(5); s='<rect width="700" height="900" fill="#0b0e16"/><rect x="40" y="40" width="620" height="250" rx="18" fill="#02151f"/>'+tx(350,102,54,'第三题　倒带','#8ff6ff',900,SF)+''.join(f'<rect x="{62+i*14}" y="{200-h}" width="8" height="{2*h}" fill="{RB(i,42)}"/>' for i,h in enumerate((18+62*abs(np.sin(np.arange(42)*.7)*np.cos(np.arange(42)*.23)))))
    s+=''.join(f'<rect x="{84+i*112}" y="350" width="12" height="300" rx="6" fill="#26304a"/><rect x="{56+i*112}" y="{380+(i*97)%200}" width="68" height="40" rx="8" fill="#e8f0ff"/><rect x="{56+i*112}" y="{397+(i*97)%200}" width="68" height="6" fill="#ff3a6a"/>' for i in range(5))
    s+=''.join(f'<rect x="{56+i*102}" y="{700+j*92}" width="82" height="72" rx="12" fill="{("#ff3a6a","#ffb52a","#3affa0","#35c6ff","#b05aff","#ff6ad0")[(i+j*2)%6]}" opacity="{1 if (i*3+j)%4 else .35}"/>' for i in range(6) for j in range(2)); return s
def mianban(): # 正面一圈彩灯和字
    s='<rect width="2400" height="300" fill="#0c0f18"/>'+''.join(f'<rect x="{i*20}" y="0" width="21" height="34" fill="{RB(i,120)}"/><rect x="{i*20}" y="270" width="21" height="30" fill="{RB(i+40,120)}"/>' for i in range(120))
    return s+tx(1200,205,150,'大 衍 神 君','#ffffff',900,SF)+''.join(f'<rect x="{60+i*26}" y="{235-h}" width="16" height="{h}" fill="{RB(i,60)}"/><rect x="{2400-76-i*26}" y="{235-h}" width="16" height="{h}" fill="{RB(i+10,60)}"/>' for i,h in enumerate((30+130*abs(np.sin(np.arange(24)*.9)))))
def tai(b,x,y,z,ped=True): # 台面中心 (x,y,z)，y 是台面高度。人站在 z+.75
    w,d=3.1,1.25
    box(b,x-w/2,x+w/2,y-.34,y,z-d/2,z+d/2,50,'#1a1e2b',.05); box(b,x-w/2+.12,x+w/2-.12,y-.52,y-.34,z-d/2+.14,z+d/2-.1,53,'#5a6478',.03); decal(b,'mb',mianban(),2400,300,x,y-.17,z-d/2-.004,w-.12,.30,51,.040,d=420)
    for s in (-1,1):
        X=x+s*.98; b.put(M('dpz',lambda:cylm(.53,.51,.05,72),53),(X,y,z),tint=H('#8a94a8')); b.put(M(('dp',s),lambda s=s:discm(pan_svg(18 if s>0 else -30),.50),51),(X,y+.054,z),tint=(.042,)*3)
    decal(b,'mx',mix_svg(),700,900,x,y+.004,z,.82,1.06,51,.034,d=520,flat=True)
    if ped: # 石墩子
        box(b,x-.62,x+.62,y-1.05,y-.52,z-.42,z+.42,41,'#8f8a92',.05); box(b,x-.78,x+.78,y-1.3,y-1.05,z-.52,z+.52,41,'#7d7882',.05)
def ding(b,x,y,z,k=1.): # 丹炉改的音箱：铜鼎，肚子上两个喇叭，炉口冒火
    b.put(M('dingb',lambda:cylm(0,0,0,72,[(.001,.42),(.40,.44),(.62,.62),(.70,.95),(.66,1.30),(.56,1.52),(.60,1.58),(.62,1.66),(.54,1.68),(.50,1.55),(.001,1.5)],False),53),(x,y,z),0,k,tint=H('#b07c34'))
    for a in (.6,2.6,4.7): b.put(M('dingt',lambda:cylm(.10,.07,.52,20),53),(x+.40*k*math.sin(a),y,z+.40*k*math.cos(a)),0,k,tint=H('#8a5c24'))
    for s in (-1,1): b.put(M(('dinge',s),lambda s=s:tube([(s*.56,1.6,0),(s*.62,1.95,0),(s*.44,2.05,0),(s*.40,1.6,0)],[.05]*4,(1,1,1),12,24),53),(x,y,z),0,k,tint=H('#c89440'))
    for yy,r in ((.86,.29),(1.37,.14)): b.put(M(('lb',r),lambda r=r:cylm(0,0,0,60,[(r*1.18,0),(r*1.2,.10),(r*1.02,.13),(r*.95,.10),(r*.45,.02),(r*.36,.03),(r*.2,.08),(.001,.09)],False),50),(x,y+yy*k,z-.60*k),0,k,(-math.pi/2,0),H('#20242f')); b.put(M(('lbr',r),lambda r=r:tube([(r*1.1*math.cos(a),r*1.1*math.sin(a),0) for a in np.linspace(0,2*math.pi,48)],[.011]*48,(1,1,1),8,48),51),(x,y+yy*k,z-.74*k),0,k,tint=np.array([.10,.85,1.])*.055)
    b.put(M('luhuo',lambda:sph(20,30,.25,3,(1,.5,1)),51),(x,y+1.55*k,z),0,.46*k,tint=np.array([1.,.30,.06])*.06)
# ================= 雷夜的考场角上 =================
def kye(): # 考场伸出去的一个角，下面是悬崖
    b=B(); r=RS(4); s=1.3
    for j in range(16):
        for i in range(13): x=-8.4+i*s+(.5*s if j%2 else 0); z=4.6+j*s; box(b,round(x+.008,3),round(x+s-.008,3),-.35,0,round(z+.008,3),round(z+s-.008,3),41,np.array(H('#8f8894'))*r.uniform(.8,1.12),.016)
    for x in (-8.3,8.6): rail(b,x,4.7,24)
    [ (box(b,x-.14,x+.14,0,1.05,24.9,25.2,41,'#b8b2ba',.03),box(b,x+.14,x+1.86,.18,.90,25.,25.1,41,'#a49eaa',.02)) for x in np.arange(-8.2,8,2.)]
    peaks(b,7); isle_(b,-24,12,70,7.,3); isle_(b,27,16,82,7.5,1,2); return b
def kye_dj(): b=kye(); tai(b,0,1.30,6.3); ding(b,-3.95,0,7.2,1.12); ding(b,3.95,0,7.2,1.12); return b
YE=E((.30,.42,.80),(.42,.60,1.10),'#0c0e24','#1c1c40','#4a3048','#d8743a','#262440',fogd=.006,ctop=-3.0,cden=1.,expo=1.38,sk=.46,gk=.7,cl=1.,lamps=[(0,3.4,2.6,2.6,2.9,4.2,.7),(0,1.75,6.0,.8,2.6,3.2,.5),(-3.9,3.,6.2,2.9,1.1,.35,.4),(3.9,3.,6.2,2.9,1.1,.35,.4),(-6.5,5.,12.,2.2,.7,3.6,.8),(6.5,5.,12.,.5,2.2,3.6,.8)])
KYL=dict(setsyr.PKN); reg('KYE',kye_dj,'KYL',YE,KYL,((.58,.50,.46),(.40,.34,.26),(.40,.26,.24),(0,2.6,3.2,(.44,.38,.30),7.)),.40,(.35,.55,-.45))
def dian(k,W,HH,seed,n=5): # 一道闪电，画成牌子放在天边
    def f():
        r=RS(seed); im=np.zeros((HH,W,3),F32)
        def bolt(p,q,w,d):
            P=[np.array(p,float)]; m=26
            for i in range(1,m+1): u=i/m; P.append(np.array(p)*(1-u)+np.array(q)*u+[r.normal(0,W*.022)*(1-abs(2*u-1)*.4),r.normal(0,HH*.008)])
            A=np.round(np.array(P)*8).astype(np.int32); cv2.polylines(im,[A],False,(255,235,215),max(1,int(w)),cv2.LINE_AA,3)
            if d>0: [bolt(P[i],P[i]+np.array([r.choice([-1,1])*r.uniform(.12,.36)*W,r.uniform(.12,.34)*HH]),w*.5,d-1) for i in r.choice(np.arange(4,m-3),n-1 if d>1 else 2,replace=False)]
        bolt((W*.5,0),(W*r.uniform(.35,.62),HH*.98),7,2); g=cv2.GaussianBlur(im,(0,0),7)*1.6*np.array([1.,.72,.62],F32)+cv2.GaussianBlur(im,(0,0),34)*2.2*np.array([1.,.52,.46],F32); o=np.clip(im+g,0,255); a=o.max(2); return np.ascontiguousarray(np.dstack([o,a*.8]).astype(np.uint8))
    return tex(('dian',k),f)
def shandian(c,x,y,z,w,h,k,seed): c.w.bill(dian(k,700,1000,seed),x,z,w,h,c.cam,y=y,fl=36,L=(1.,0),out=c.out,key=.2)
def yunb(c,x,y,z,w,k,op,col): # 黑云：现成的云染个色
    t=tex(('hy',k,col),lambda:(real._cloud(k%4).astype(F32)*np.array(list(col)+[1.],F32)).clip(0,255).astype(np.uint8)); c.w.bill(t,x,z,w,w*200/560,c.cam,y=y,fl=36,L=(1,0),out=c.out,op=op,key=.3)
def ribbon(c,x,y,z,L,sd,t,w=.13,side=-1,k=0): # 飘着的白绸带，会翻面
    n=240; u=np.linspace(0,1,n); Y=y+.62*u+.30*np.sin(u*7.2-t*5+sd)*u**.7; tw=np.sin(u*8.4-t*4+sd*1.7); hw=w*(.35+.65*np.abs(tw))*(1-.25*u)/2
    def f():
        W,HH=2400,1400; sx=W/(L*1.1); im=np.zeros((HH,W,4),F32); P=np.stack([(u*L)*sx+60,HH*.62-(Y-y)*sx],1); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]; N=np.stack([-D[:,1],D[:,0]],1)*(hw*sx)[:,None]
        A,B_=P+N,P-N; m=np.zeros((HH,W,4),np.uint8)
        for i in range(n-1): s_=.66+.34*abs(tw[i])*(1 if tw[i]>0 else .72); col=np.array([255,246,240])*s_ if tw[i]>0 else np.array([232,206,190])*s_; cv2.fillConvexPoly(m,np.round(np.array([A[i],A[i+1],B_[i+1],B_[i]])*16).astype(np.int32),(*[int(v) for v in col],255),cv2.LINE_8,4)
        m=cv2.resize(cv2.dilate(m,np.ones((2,2),np.uint8)),(1200,700),interpolation=cv2.INTER_AREA); return np.ascontiguousarray(m if side>0 else m[:,::-1])
    q=tex(('rib',L,sd,round(t,2),side),f); W_=L*1.1; ax=30/1200 if side>0 else 1-30/1200; c.w.bill(q,x,z,W_,W_*700/1200,c.cam,y=y-W_*700/1200*.38,ax=ax,fl=36,L=(1.,0),out=c.out)
def dj(c,x,y,z,s=1.08,**o): c.M('dayan',x,z,**dict(dict(y=y,size=s,snap=1,contact=0,nosh=1,eyes='none',mouth='smile',look=(0,3),armR=-.62,eR=-.75,armL=.62,eL=.75,tilt=.10,lean=.03),**o))
def quan(c,x,y,z,r,sd=0): # 原地转圈带起来的风
    c.F(lambda F,J:[F.rib([J(x+r*q*math.cos(a),y+h,z+r*q*.8*math.sin(a))[0] for a in np.linspace(sd+b,sd+b+2.1,26)],w,(255,250,235),.75,ta=.5,tb=.05) for b,q,h,w in ((0,1.,.02,9),(3.14,1.,.02,9),(1.2,.8,.16,5),(4.3,.8,.16,5))])
def zp(c,x,y,z,s=1.,rear=False,tilt=0.,sd=0,**o): quan(c,x,max(0,y-.22),z,.62*s,sd); c.M('zipi',x,z,y=y,size=s,snap=1,contact=0,nosh=1,rear=rear,armR=-1.57,eR=0,armL=1.57,eL=0,lean=tilt,blink=0,**o) # 紫皮蒙眼的，转圈跳
# ================= 满天神魂 =================
def kchun(): # 考场，天上多一块浮石，台子在上面
    b=B(); ground(b,17,-2,44); [rail(b,s*12.4,1,42) for s in (-1,1)]; far(b); n=0
    for z in ZH:
        for x in XS: n+=1; desk(b,x,z,n,False)
    pai(b,33.,'诚信飞升　沉着冷静',back=True)
    for s in (-1,1): mast(b,s*9.3,26.,7.4); box(b,s*9.3-.85,s*9.3+.85,7.0,7.1,25.9,26.,42,RD,.01); vban(b,'sd%d'%s,'严禁夺舍' if s<0 else '禁止代考',s*9.3,4.6,25.86,1.3,4.7)
    X,Y,Z_=DJP; b.put(M(('pk',4),lambda:R3.peak(7),44),(X,Y-.9,Z_+.5),.6,1.75,sy=-.62); b.put(M('fst',lambda:sph(40,60,.10,2,(1.25,.18,1.0)),56),(X,Y-1.0,Z_+.5),0,1.75); tai(b,X,Y+.35,Z_,False); box(b,X-.5,X+.5,Y-.85,Y-.17,Z_-.35,Z_+.35,41,'#a8a29c',.05); return b
ZH=[6.2+2.0*i for i in range(9)]; DJP=(4.35,4.35,9.4)
KHL=dict(setsyr.PKN); reg('KHU',kchun,'KHL',KE,KHL,real.DAYL,.66)
ALL=('hanq',)+KS+('jie','dizi')
# ================= 镜头 =================
@tk(0,0,1,0,'KCA',KCAL,[(0,0,R_(0,1.62,-4.25,0,1.36,6,1625),7)])
def _(c): # 定妆合影
    for w,x,o in (('mo',-2.72,dict(eyes='half',mouth='flat',armR=-.2,armL=.2)),('yu',-1.64,dict(eyes='open',mouth='talk',open=.9,armR=-1.15,eR=-.5,armL=1.1,eL=.5,brow=.3)),('ni',-.52,dict(eyes='open',mouth='flat',armR=-.25,armL=.3,eL=.1)),('hanli',.58,dict(eyes='open',mouth='flat',look=(3,0),armR=-.2,armL=.2)),('xiang',1.60,dict(eyes='happy',mouth='none',lean=.10,armR=-.95,eR=-.2,handR=zhou_,armL=.15)),('dayan',2.76,dict(eyes='none',mouth='smile',armR=-.35,eR=-.2,armL=.35,eL=.2,tilt=.12))): c.M(w,x,1.55,size=SIZE.get(w,1.),blink=0,**o)
    f=lambda x,t,s_:T2(x,1000,46,t,'#ffffff',fam=SF,ex='stroke="#1c2a3c" stroke-width="12" paint-order="stroke" stroke-linejoin="round"')+T2(x,1046,27,s_,'#ffe9a8',w=700,ex='stroke="#1c2a3c" stroke-width="9" paint-order="stroke" stroke-linejoin="round"')
    P_=[(960+1625*x/5.82,t,s_) for x,t,s_ in ((-2.72,'墨大夫','钻别人身子最熟'),(-1.64,'于坤','嘴没停过'),(-.52,'你','监考官'),(.58,'韩立','随时能跑'),(1.60,'向之礼','扫地的，什么都知道'),(2.76,'大衍神君','不考试，自己玩'))]; c.post(lambda V:ov(V,_svg('mingz',1920,1080,''.join(f(*p) for p in P_)),0,0))
@tk(1,0,2,0,'KCB',KCBL,[(1,0,R_(.0,3.30,-.35,0,1.55,12,1120),9)])
def _(c): # 台上往下看：考生各不一样
    sp={(1,0):'mo',(4,0):'hanli',(2,1):'yu'}; k=0
    for j,z in enumerate(ZB[:8]):
        for i,x in enumerate(XS):
            if (i*5+j*3)%7==2 and (i,j) not in sp: continue
            w=sp.get((i,j)) or ALL[(i*4+j*5+i*j)%len(ALL)]; k+=1; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed' if w=='mo' else ('open','open','half')[(i+j)%3],mouth='talk' if w=='yu' else 'none' if w in('laotou','man') else 'flat',look=(0,-1),armR=-.5,armL=.5,size=SIZE.get(w,1.),blink=0)
@tk(2,0,3,0,'KHU',KHL,[(2,0,R_(-.3,3.2,-2.9,.45,4.55,11,1060),11)])
def _(c): # 满天的魂都凑过去看一个人的卷子，只有一位在打碟
    r=RS(11); T=(-1.9,ZH[1]) # 大家围着的那个人
    for j,z in enumerate(ZH[:8]):
        for i,x in enumerate(XS): w=ALL[(i*4+j*5+i*j)%len(ALL)]; me=(i,j)==(2,1); w='mo' if me else w; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='closed',mouth='none' if w in('laotou','man') else 'flat',armR=-.35,armL=.35,tilt=0 if me else .10*r.uniform(-1,1),size=SIZE.get(w,1.),blink=0)
    L_=[]
    for i in range(230): # 一条魂的河，从天边卷过来，压在那个人头顶
        u=(i/230)**.75; a=u*10.5+.8; R=.9+9.5*u; x=T[0]+R*math.cos(a)*1.05-.8*u; y=2.75+9.6*u*(.66+.34*math.sin(a*1.1+.6))+r.uniform(-.35,.35); z=T[1]+1.2+R*math.sin(a)*.55+11*u+r.uniform(-.4,.4)
        if z<4.6 or y>2.9+.74*z or (x>DJP[0]-2.9-.12*max(0,z-9) and y>1.2 and x<13 and z<30 and y<11): continue
        L_.append((z,x,y,i))
    for z,x,y,i in sorted(L_,reverse=True): H1(c,ALL[(i*7)%len(ALL)],('tan','kan','tan','wen')[i%4],x,y,z,.98,flip=x>T[0],op=.97,rot=(.18 if x<T[0] else -.18)*r.uniform(.3,1.4),h=300,warm=1.)
    X,Y,Z_=DJP
    for i,(a,b_,w,o) in enumerate(((-2.0,1.95,4.2,.95),(0,2.35,5.0,1.),(1.9,1.9,4.2,.95),(-.6,2.0,4.6,.9),(1.0,2.05,4.4,.9))): yunb(c,X+a,Y+b_,Z_+1.2-.1*i,w,i,o,(.42,.30,.34))
    shandian(c,X-1.15,Y+.55,Z_+1.0,1.25,1.95,'a',3); shandian(c,X+1.65,Y+.35,Z_+1.0,1.25,2.1,'b',8)
    ribbon(c,X+.30,Y+1.52,Z_+.80,1.9,1.,.4,.15,1); ribbon(c,X+.30,Y+1.50,Z_+.81,1.6,3.,.7,.15,1); dj(c,X,Y-.02,Z_+.76)
    for x,y,z,w,p,fl in ((X-2.15,Y-.75,Z_+.3,'yatou','ju',0),(X+2.2,Y-.55,Z_+.4,'heshang','ju',1),(X-1.5,Y-1.9,Z_-.5,'fen','ju',0),(X+1.3,Y-2.0,Z_-.5,'man','ju',1)): H1(c,w,p,x,y,z,.92,flip=bool(fl),warm=1.)
    zp(c,X-3.35,Y-.55,Z_-.3,1.0,tilt=.08)
def ye(c,near=1): # 雷夜的天
    for i,(x,y,z,w,o) in enumerate(((-30,15,60,34,.95),(2,19,64,42,.95),(32,15,60,34,.95),(-14,20,56,30,.9),(18,21,57,32,.9),(-40,8,66,30,.8),(42,8,66,30,.8))): yunb(c,x,y,z,w,i,o,(.26,.18,.20))
    shandian(c,-15,3,55,15,24,'c',5); shandian(c,17,2,55,13,25,'d',12); shandian(c,33,4,58,10,20,'e',21)
def guan(c,n=1): # 台前台后的光柱
    def f(V):
        im=np.zeros((270,480,3),F32)
        for x0,a,col in ((60,.30,(255,120,220)),(130,.12,(255,230,90)),(350,-.12,(255,230,90)),(420,-.30,(255,120,220)),(240,-.55,(120,160,255)),(240,.55,(120,160,255))):
            m=np.zeros((270,480),F32); cv2.fillConvexPoly(m,np.array([[x0-3,262],[x0+3,262],[x0+a*430+26,-10],[x0+a*430-26,-10]],np.int32),1.); m=cv2.GaussianBlur(m,(0,0),4)*np.linspace(.35,1,270,dtype=F32)[:,None]; im+=m[...,None]*np.array(col,F32)*.17*n
        V.out[:]=cv2.add(V.out,cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8))
    c.post(f)
@tk(3,0,4,0,'KYE',KYL,[(3,0,R_(0,2.15,.55,0,2.02,7,1300),6)])
def _(c): # 正面
    ye(c); r=RS(6)
    for i in range(34): a=r.uniform(-1,1); z=r.uniform(10.5,17); x=a*(z*.62); y=r.uniform(-.3,1.)+(z-10)*.34; abs(x)>1.2 and H1(c,ALL[(i*7)%len(ALL)],('ju','you')[i%2],x,y,z,.95,flip=bool(i%2),op=.9,rot=r.uniform(-.16,.16),h=300)
    ribbon(c,-.42,2.32,7.02,3.0,.6,.35,.24,-1); ribbon(c,-.42,2.28,7.03,2.5,2.6,.8,.22,-1); dj(c,0,.70,7.0,1.24,armR=-1.02,eR=.1,armL=1.02,eL=-.1,stR=1.32,stL=1.32)
    H1(c,'yu','ju',-2.25,.75,7.7,1.05,rot=.12,h=560); H1(c,'yatou','you',2.15,1.0,7.8,1.05,flip=True,rot=-.12,h=560); zp(c,2.02,.34,5.35,.98,tilt=.10); guan(c)
@tk(4,0,4,1,'KYE',KYL,[(4,0,R_(-2.7,2.25,2.0,.55,1.86,7.1,1350),6)])
def _(c): # 斜着，前面一只大盘，后面于坤在跳
    ye(c); r=RS(9)
    for i in range(26): z=r.uniform(10.5,16); x=r.uniform(-2,11)*(z/12); y=r.uniform(-.3,1.)+(z-10)*.3; H1(c,ALL[(i*7+2)%len(ALL)],('ju','you')[i%2],x,y,z,.95,flip=bool(i%2),op=.9,rot=r.uniform(-.16,.16),h=300)
    ribbon(c,-.42,2.32,7.02,2.7,.6,.35,.24,-1); ribbon(c,-.42,2.28,7.03,2.3,2.6,.8,.22,-1); dj(c,0,.70,7.0,1.24,armR=-1.02,eR=.1,armL=1.02,eL=-.1,stR=1.32,stL=1.32,mouth='grin',tilt=-.12); H1(c,'yu','ju',2.75,.75,7.7,1.22,rot=.12,h=640); zp(c,2.55,.30,5.6,1.0,tilt=-.10,sd=1.); guan(c,.8)
# ================= 开场三秒：韩立是个复读生 =================
HZ=4.0
def shu(b,x,y,z,t,col,yaw=0.,w=.52,h=.105,k=0): # 躺着的一本书，书脊朝镜头
    box(b,x-w/2,x+w/2,y,y+h,z-.18,z+.18,50,col,.012); box(b,x-w/2+.012,x+w/2+.004,y+.014,y+h-.014,z-.166,z+.186,57,'#f6efd8',.002); decal(b,'sj'+t,f'<rect width="{int(200*w/h)}" height="200" fill="{col}"/><path d="M0 14H2000M0 186H2000" stroke="#ffe39a" stroke-width="8"/>'+tx(int(100*w/h),146,128,t,'#fff6dc',900,SS_),int(200*w/h),200,x,y+h/2,z-.183,w,h,57,1.,d=900)
SS_='Noto Sans CJK SC'
def kfd():
    b=B(); ground(b,17,-2,42); [rail(b,s*12.4,1,40) for s in (-1,1)]; far(b); n=0
    for j,z in enumerate(ZF):
        for x in XF: n+=1; desk(b,x,z,n+20,False)
    pai(b,30.,'诚信飞升　沉着冷静',back=True)
    for s in (-1,1): mast(b,s*8.4,24.,8.2); box(b,s*8.4-.85,s*8.4+.85,7.8,7.9,23.9,24.,42,RD,.01); vban(b,'sf%d'%s,'严禁夺舍' if s<0 else '今年必过',s*8.4,5.5,23.86,1.35,4.5)
    c_='#b07c4a'; t=.62; w=1.02; box(b,-w,w,t-.06,t,HZ-.36,HZ+.36,42,c_,.018); [box(b,k*(w-.10)-.045,k*(w-.10)+.045,0,t-.06,HZ-.30,HZ+.30,42,'#8a5c36',.012) for k in (-1,1)]; box(b,-w+.14,w-.14,.20,t-.06,HZ-.27,HZ-.23,42,'#9a6a3e',.01)
    # 桌子正面的考生牌
    decal(b,'kaosp','<rect width="1000" height="330" fill="#fffdf4"/><rect x="10" y="10" width="980" height="310" fill="none" stroke="#c5281c" stroke-width="12"/>'+tx(50,140,112,'韩立','#1d1a1c',900,SF,'start')+tx(330,132,62,'黄枫谷　四灵根','#3a3632',700,SS_,'start')+tx(50,272,92,'第 4 次报考','#c5281c',900,SS_,'start')+'<g transform="rotate(-9 800 210)"><rect x="652" y="160" width="296" height="118" rx="12" fill="none" stroke="#c5281c" stroke-width="11"/>'+tx(800,250,88,'往届生','#c5281c')+'</g>',1000,330,-.12,.385,HZ-.275,1.02,.336,57,1.,d=800)
    # 三道杠刻在桌腿上边的木头里
    for i in range(3): box(b,.60+i*.075,.618+i*.075,.30,.47,HZ-.275,HZ-.268,57,'#3a2010',.002)
    # 书
    y=t
    for i,(q,k,x_) in enumerate((('五年筑基 三年模拟','#c5382a',0),('长春功 必刷题','#2f7a5a',.02),('渡劫错题本','#3a5f9a',-.02),('血色禁地 真题卷','#8a2a3a',.015))): shu(b,-.66+x_,y,HZ+.02,q,k,w=.60,h=.098); y+=.099
    # 卷子、毛笔
    box(b,-.20,.32,t,t+.004,HZ-.24,HZ+.16,57,'#fffaf0',.001); decal(b,'hjz','<rect width="520" height="400" fill="#fffaf0"/>'+tx(260,62,46,'飞升统一考试','#1d1a1c',900,SF)+tx(30,130,36,'姓名　韩立','#1d1a1c',700,SS_,'start')+''.join(f'<path d="M30 {180+i*42}H{480-(i*67)%140}" stroke="#5a564e" stroke-width="7" opacity=".6"/>' for i in range(5)),520,400,.06,t+.006,HZ-.04,.50,.385,57,1.,d=700,flat=True)
    # 小绿瓶，会发一点光
    X=.70; b.put(M('xlp',lambda:cylm(0,0,0,56,[(.001,0),(.070,.004),(.092,.03),(.105,.09),(.098,.15),(.066,.20),(.040,.225),(.036,.275),(.050,.285),(.050,.30),(.001,.302)],False),50),(X,t,HZ+.02),0,1.12,tint=H('#1f9a58')); b.put(M('xlg',lambda:cylm(0,0,0,40,[(.001,.05),(.060,.055),(.072,.09),(.060,.14),(.001,.16)],False),51),(X,t,HZ+.02),0,.01,tint=np.array([.2,1.,.5])*.03); b.put(M('xls',lambda:cylm(.034,.040,.07,28),57),(X,t+.33,HZ+.02),tint=H('#c5281c')); [b.put(M('xly',lambda:sph(12,16,sc=(1,1.7,.25)),50),(X+.055*q,t+.10+.055*abs(q),HZ+.02-.108),0,.024,(0,.5*q),H('#7fe8a8')) for q in (-1,0,1)]
    # 升仙令当准考证
    b.put(M('sxl',lambda:boxm(.17,.25,.022,.02),53),(.47,t+.125,HZ+.10),0,1.,(-.16,0),H('#d9a13a')); decal(b,'sxlz','<rect width="170" height="250" fill="#7a5214"/><rect x="8" y="8" width="154" height="234" fill="none" stroke="#ffe39a" stroke-width="6"/>'+''.join(tx(85,82+i*66,58,ch,'#ffe9a8',900,SF) for i,ch in enumerate('升仙令')),170,250,.47,t+.128,HZ+.082,.14,.205,57,1.,d=900); return b
XF=(-4.6,-2.5,2.5,4.6); ZF=[5.2+2.1*i for i in range(6)]
KFL=dict(setsyr.PKN); reg('KFD',kfd,'KFDL',KE,KFL,real.DAYL,.66)
@tk(5,0,5,1,'KFD',KFL,[(5,0,R_(.10,1.36,.72,.02,1.02,4.4,1330),4.2)])
def _(c):
    r=RS(2)
    for j,z in enumerate(ZF):
        for i,x in enumerate(XF): w=KS[(i*5+j*7)%len(KS)]; c.M(w,x,z+.62,y=.10,sit=True,contact=0,eyes='half',mouth='none' if w in('laotou','man') else 'flat',look=(0,-2),armR=-.4,armL=.4,size=SIZE.get(w,1.),blink=0)
    c.M('hanli',0,HZ+.62,y=.22,sit=True,contact=0,eyes='half',mouth='flat',look=(0,-1),armR=-.55,armL=.55,size=1.08,blink=0)
# ================= 出场卡 =================
import ka
Z5=[('木','#2f9a4a',0),('火','#d8402a',0),('土','#c8902a',0),('金','#d8b04a',0),('水','#2f7fc8',0)]
KAP=[dict(who='hanli',name='韩立',zi='凡',tou='能跑就跑　绝不逞强',xiao='伪灵根，靠升仙令进的黄枫谷',zhi=[('报考','第 4 次'),('作弊','从不，太显眼'),('寿命','未完待续')],zhu=[Z5[0],Z5[1],Z5[2],('缺','#999',1),Z5[4]]),
 dict(who='mo',name='墨大夫',zi='医',col='#2c3a3c',tou='人还坐着　魂已出门',xiao='七玄门神医，专治自己没有身子',zhi=[('夺舍','1 次，没成'),('翻页','求人'),('答案','在你肩上看')],zhu=Z5),
 dict(who='xiang',name='向之礼',zi='扫',col='#8a5a1c',tou='弟子修为低微　见笑',xiao='杂务弟子，扫地的，真的只是扫地的',zhi=[('修为','炼气期（自称）'),('知道','全部'),('提醒你','不会')],zhu=Z5),
 dict(who='dayan',name='大衍神君',zi='衍',col='#1f6f8a',tou='不考不抄　只管打碟',xiao='千竹教老祖，就剩一缕神魂',zhi=[('神识','满格'),('肉身','没有'),('考试','弃考')],zhu=Z5)]
def kapian(i,fn): P=KAP[i]; K_=ka.Ka(P,dict(gun=0.,men=.5,zhuan=.8,ban=1.2,jian=(1.5,2.,2.5,3.),tui=99.),int(os.environ.get('SPP','28'))); cv2.imwrite(fn,K_.draw(6.,np.zeros((1080,1920,3),np.float32)),[1,93])
if __name__=='__main__' and sys.argv[1]=='one' and float(sys.argv[3])>=100: kapian(int(float(sys.argv[3]))-100,sys.argv[2]); sys.exit()
if __name__=='__main__': run(sys.modules[__name__])
