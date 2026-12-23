# -*- coding: utf-8 -*-
"""原版 3D 的做法，全都长在场景里，不往画面上贴：
白天的山路 PO / 三年后 PO3，立着的真手机 SJ*，石台上的小绿瓶 PZ，亮堂的大厅 DT2，大姐柜台里面 DTB。
人的表情 biao(kind)、头上的鸟窝、手里的手机都画在小人身上，跟着人一起吃光、一起有影子。"""
import math,numpy as np,cv2
import people,soft,real,setsyr,leng,world
import real3d as R3
import changjing as CJ
from real3d import B,M,box,cyl,H,R_,E,part,gridT,tube,cylm,rockm,tuftm,sph,boxm,noise3,maple_leaf
from changjing import decal,tx,pth,svgm,reg,hall,bigtree,WZ
from chuanyue import slip
__all__="biao duan g2 gy lu POL PO3L SJL PZL PZ0L DT2L DTBL".split()
# ---------- 近景的小人画得更细，推近了也清楚 ----------
soft.GRN=(lambda r:np.tile(cv2.GaussianBlur(r.normal(0,1,(1600,1600)).astype(np.float32),(0,0),1.0)*2.+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(200,200)).astype(np.float32),(0,0),1.6),(1600,1600),interpolation=cv2.INTER_CUBIC)*2.2,(2,2)))(np.random.default_rng(3))
def _scale(c,x,z,size): D=max(.8,math.hypot(x-c.cam[0],z-c.cam[2])); px=c.cam[5]*1.75*size/D/300; return 1.6 if px<1.05 else 2.2 if px<1.6 else 3.0 if px<2.4 else 4.2 if px<3.6 else 5.6
real.scale=_scale
# ---------- 表情：吐槽脸那套五官，直接长在头上 ----------
def _raw(G,E,s,tf): G(tf+'">'+s+'<g transform="translate(0 0)'); E(); E()
def _wo(): # 鸟窝和小鸡
    b=''.join(f'<path d="M{60+i*9} {150+14*math.sin(i*1.3):.0f}q{60+20*math.sin(i):.0f} {26*math.cos(i*2):.0f} {150+20*math.cos(i*3):.0f} {10*math.sin(i*4):.0f}" stroke="{("#8a5a34","#b07c48","#6b4426","#c79a5e")[i%4]}" stroke-width="{9+i%3*2}" fill="none" stroke-linecap="round"/>' for i in range(20))
    return '<circle cx="196" cy="98" r="44" fill="#ffd95a"/><circle cx="182" cy="90" r="6" fill="#3a2c2c"/><circle cx="212" cy="90" r="6" fill="#3a2c2c"/><path d="M188 102L206 102L197 116Z" fill="#f08a24"/>'+b
def biao(who,kind=None,o=.6,wo=False): # 返回 c.M 的参数。kind 见 leng._tface；None 就用普通五官，只加鸟窝
    lv=int(round(o*4))
    def f(P,O,ink,G,E):
        if kind: _raw(G,E,leng._tface(lv/4,kind)+leng._sig(who,kind,lv/4),'scale(.41)')
        if wo: _raw(G,E,_wo(),'translate(-39.2 -76) scale(.2)')
    q=dict(faceExtra=people._n(f,f'biao{who}{kind}{lv}{wo}'))
    if kind: q.update(eyes='none',mouth='none')
    return q
# ---------- 两只手端着手机 ----------
def _ik(sx,tx_,ty,side): # 肩到手，胳膊肘往外撑
    from rig import U1,U2
    dx,dy=tx_-sx,ty+89-0; d=min(U1+U2+6,max(8,math.hypot(dx,dy))); L=U2+6.5; a=math.atan2(-dx,dy); k=math.acos(max(-1,min(1,(U1*U1+d*d-L*L)/(2*U1*d)))); g=math.acos(max(-1,min(1,(U1*U1+L*L-d*d)/(2*U1*L)))); s=a-side*k; e=side*(math.pi-g); return s+e*.5,e
def duan(y=-60,w=23): # 端手机的姿势：手机背面朝我们
    aR,eR=_ik(16,w+1,y,1); aL,eL=_ik(-17,-w+1,y,-1)
    def f(P,O,ink,G,E):
        P(f'M{-w+4} {y-12}h{2*w-6}q5 0 5 5v14q0 5 -5 5h{-2*w+6}q-5 0 -5 -5v-14q0 -5 5 -5Z','#23262d'); P(f'M{-w+4} {y-12}h{2*w-6}q5 0 5 5v1.5h{-2*w-4}v-1.5q0 -5 5 -5Z','#6a7380'); P(f'M{-w+5} {y-8}h9v9h-9Z','#0f1114'); O(-w+7.6,y-5.4,1.7,1.7,'#5a7088'); O(-w+11.4,y-1.6,1.7,1.7,'#5a7088')
        for x in (-w-.5,w+2.5): O(x,y+3,6.6,7,'#fbf6ea')
    return dict(armR=aR,eR=eR,armL=aL,eL=eL,over=people._n(f,f'duan{y}{w}'),snap=1)
# ---------- 白天的山路 ----------
def g2(x,z): z=np.asarray(z,float); return CJ.gh(x,np.minimum(z,33))-np.maximum(0,z-33)**1.3*.35
def gy(z): return float(g2(0,z))
def lu(step=.86,z0=5.,z1=31.): return CJ.along(step,z0,z1)
def shan(yr=0):
    b=B(); r=R_(31); nx,nz=240,260; X,Z=np.meshgrid(np.linspace(-34,34,nx),np.linspace(-5,48,nz)); d=np.abs(X-pth(Z)); Y=g2(X,Z)+.10*noise3(np.stack([X*.4,0*X,Z*.4],-1).reshape(-1,3),3,4).reshape(X.shape)*np.clip((d-1.2)/2,0,1)-np.clip(np.abs(X)-9,0,30)**1.3*.12
    b.put(M('shandi',lambda:part(np.stack([X,Y,Z],-1).reshape(-1,3),gridT(nz,nx)[:,[0,2,1]],(1,1,1)),56),(0,-.02,0),tint=(1.05,1.0,.9))
    zz=np.linspace(-5,33,760); x=pth(zz); q=np.gradient(x,zz); n=np.stack([1/np.sqrt(1+q*q),-q/np.sqrt(1+q*q)],1); K=11
    V=np.array([[(x[i]+n[i,0]*u*(1.55+.12*math.sin(zz[i]*2.3+u*3)),float(g2(0,zz[i]+n[i,1]*u))+.015-.03*abs(u)**4,zz[i]+n[i,1]*u) for u in np.linspace(-1,1,K)] for i in range(760)],float)
    b.put(M('shanlu',lambda:part(V.reshape(-1,3),gridT(760,K)[:,[0,2,1]],(1,1,1)),40),tint=(.50,.485,.455))
    for i in range(170): # 路上的石板和碎石
        z=r.uniform(0,30); u=r.uniform(-1.35,1.35); s=r.uniform(.02,.06)*(1 if r.random()<.85 else 2.2); X_=float(pth(z))+u; b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(X_,gy(z)+s*.15,z),r.uniform(0,6),s,tint=np.array(H('#c4a27a'))*r.uniform(.7,1.1))
    # 木桩和红绳
    zs=np.arange(4.6,31,1.3)
    for s in (-1,1):
        P=[]
        for z in zs: j=int(np.interp(z,zz,np.arange(760))); px=float(x[j]+n[j,0]*s*1.62); pz=float(z+n[j,1]*s*1.62); py=float(g2(px,pz)); P.append((px,py,pz)); cyl(b,px,pz,.040,py-.1,py+.70,48,'#8a6240',.034)
        for i,(p,q_) in enumerate(zip(P,P[1:])): p,q_=np.array(p),np.array(q_); m=(p+q_)/2+[0,.46,0]; b.put(M(('sheng2',s,i),lambda p=p,q_=q_,m=m:tube([p+[0,.62,0],m,q_+[0,.62,0]],[.016]*3,(1,1,1),6,16),57),tint=H('#d23a28'))
    g=1.+.28*yr # 三年，树都长高了
    for i,(x_,z,s) in enumerate(((-6.6,9.5,.62),(7.6,11.5,.70),(-9.5,17,.8),(9.8,21,.85),(-5.6,24,.72))): R3.pine(b,x_,z,s*g,i,float(g2(x_,z))-.1,1 if x_<0 else -1)
    for i,(x_,z,s) in enumerate(((-4.7,6.9+4,.50),(5.4,16.5,.62),(-7.4,29,.7))): R3.maple(b,x_,z,s*g,i,float(g2(x_,z))-.1)
    ok=lambda x_,z,m:abs(x_-float(pth(z)))>m
    for i in range(3000): z=r.uniform(-1,33); x_=r.uniform(-13,13); ok(x_,z,1.7) and b.put(M(('tfd',i%4),lambda i=i:tuftm(i%4,col=('#6f8a3c','#b4b85c')),47),(x_,float(g2(x_,z))-.02,z),r.uniform(0,6),r.uniform(.6,1.5)*(1+.5*yr))
    for i in range(30): z=r.uniform(3,30); x_=float(pth(z))+r.choice([-1,1])*r.uniform(2.1,6); s=r.uniform(.14,.5); b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x_,float(g2(x_,z))+s*.2,z),i,s,tint=H('#a09a86'))
    # 远处的石峰和有楼阁的仙山
    for i,(x_,z,w,k) in enumerate(((-34,74,5.2,1.),(-52,96,7.,1.2),(-20,100,5.5,1.1),(40,82,5.6,1.05),(58,110,8.,1.2),(22,112,5.4,1.2),(-78,120,9.,1.1),(84,126,9.,1.),(-8,140,6.5,1.3),(38,150,7.,1.3))): b.put(M(('pk',i%5),lambda i=i:R3.peak(i%5+3),44),(x_,-8,z),i*1.9,w,sy=w*k*1.1)
    R3.isle_(b,-26,24,92,6.5,3); R3.isle_(b,27,27,100,6.5,2,2)
    # 木牌
    px,pz=-2.0,7.2; py=float(g2(px,pz)); [cyl(b,px+u,pz+.05,.05,py-.1,py+1.62,48,'#8a6240') for u in (-.62,.62)]; box(b,px-.90,px+.90,py+.82,py+1.66,pz-.03,pz+.03,42,'#a87a4c',.014)
    decal(b,'paib','<rect width="100%" height="100%" fill="#dcb27c"/><g opacity=".35" stroke="#7a5230" stroke-width="3" fill="none">'+''.join(f'<path d="M0 {40+i*62}Q200 {20+i*62} 400 {44+i*62}T860 {36+i*62}"/>' for i in range(6))+'</g>'+tx(430,170,112,'此处距机缘','#2a1a10',900,'Noto Serif CJK SC')+tx(430,325,142,'约 三 年','#a3180f',900,'Noto Serif CJK SC'),860,400,px,py+1.24,pz-.036,1.70,.79,57,1.,d=420)
    # 大妈的摊
    qx,qz=4.15,6.2; y0_=float(g2(qx,qz))
    for u,v,h in ((0,0,0),(0,0,.28),(0,0,.56),(.55,.1,0),(.55,.1,.28),(-.52,.12,0)):
        h+=y0_; box(b,qx+u-.21,qx+u+.21,h+.24,h+.28,qz+v-.12,qz+v+.12,42,'#c08a56',.01); [box(b,qx+u+i*.15-.02,qx+u+i*.15+.02,h,h+.24,qz+v+j*.07-.02,qz+v+j*.07+.02,42,'#a06c42',.005) for i in (-1,1) for j in (-1,1)]
    pr=('五文','五十文')[yr]; kx=qx+.86; cyl(b,kx,qz+.02,.035,y0_-.05,y0_+.95,48,'#8a6240'); box(b,kx-.40,kx+.40,y0_+.62,y0_+1.26,qz-.03,qz+.0,42,'#a87a4c',.012)
    decal(b,'jiab%d'%yr,'<rect width="100%" height="100%" fill="#f0e2bc"/><rect x="10" y="10" width="380" height="300" fill="none" stroke="#a8442c" stroke-width="8"/>'+tx(200,140,108,'板凳','#2a1a10',900,'Noto Serif CJK SC')+tx(200,270,112,pr,'#c5281c',900,'Noto Serif CJK SC'),400,320,kx,y0_+.94,qz-.036,.74,.592,57,1.,d=420)
    return b
DAYE=E((.80,.52,-.42),(4.3,3.72,2.88),'#3a77b0','#78aed3','#c6dbe3','#fff1d4','#d3e0e4',fogd=.0034,ctop=-3.4,cden=1.,expo=.96,sk=.92,gk=.4,cl=1.)
def day(k,f): li=dict(setsyr.PKN); reg(k,f,k+'L',DAYE,li,real.DAYL,.66); return li
POL=day('PO',lambda:shan(0)); PO3L=day('PO3',lambda:shan(1))
# ---------- 立着的真手机：机身、屏幕、两只手都是立体的 ----------
def _pt(p,yaw,o): c,s=math.cos(yaw),math.sin(yaw); return (p[0]+o[0]*c+o[2]*s,p[1]+o[1],p[2]-o[0]*s+o[2]*c)
def phone(b,key,svg,p,w=1.16,yaw=0.,skin='#fbf3e6',cloth='#4d8096',hands=((-1,-.10),(1,-.10)),tip=None,k=1.): # svg 是屏幕内容，1580x900
    h=w*900/1580; b.put(M(('jishen',w),lambda:boxm(w+.075,h+.06,.055,.022),50),p,yaw,1.,(0,0),H('#23272f')); b.put(M(('jibian',w),lambda:boxm(w+.085,h+.070,.030,.012),53),_pt(p,yaw,(0,0,.004)),yaw,1.,(0,0),H('#9aa3ae'))
    decal(b,'ping'+key,svg,1580,900,*_pt(p,yaw,(0,0,-.0295)),w,h,57,k,yaw=yaw,d=1250)
    for s,dy in hands:
        q=_pt(p,yaw,(s*(w/2+.055),dy,-.015)); b.put(M('shouq',lambda:sph(40,60),57),q,0,.082,tint=H(skin)); e=np.array(_pt(p,yaw,(s*(w/2+.32),dy-.42,.10)))-q
        b.put(M(('xiu',key,s),lambda e=e:tube([e*.16,e*.5,e],[.066,.085,.10],(1,1,1),24,20),57),q,0,1.,tint=H(cloth)); b.put(M(('xiub',key,s),lambda e=e:tube([e*.12,e*.22],[.070,.074],(1,1,1),24,6),57),q,0,1.,tint=H('#e6eef0'))
    if tip: q=_pt(p,yaw,(tip[0],tip[1],-.085)); b.put(M('shouq',lambda:sph(40,60),57),q,0,.075,tint=H(skin)); e=np.array([.30,-.42,-.10]); b.put(M(('xiut',key),lambda:tube([e*.16,e*.5,e],[.062,.08,.095],(1,1,1),24,20),57),q,0,1.,tint=H(cloth)); b.put(M(('xiutb',key),lambda:tube([e*.12,e*.22],[.066,.070],(1,1,1),24,6),57),q,0,1.,tint=H('#e6eef0'))
def ui(kind): # 屏幕上的内容
    import shouji as S; from chuanyue import T2; e=S._e; s=S._ui({'bai':'0','tan':'0','dao':'3000','ying':'99999'}[kind]); D=lambda o:f'<rect x="170" y="70" width="1580" height="900" fill="#0a1a1a" opacity="{o}"/>'
    if kind=='bai': s+=D(.5)+T2(960,560,300,'惨败','#e9eef2',fam='Noto Serif CJK SC',ex=e(1,'#39424c',44))+T2(960,690,84,'-3000 灵石','#ff8a6a',ex=e(1,'#4a1a10',18))
    if kind=='tan': s+=D(.55)+'<rect x="540" y="230" width="840" height="560" rx="44" fill="#fffaf0"/><rect x="540" y="230" width="840" height="120" rx="44" fill="#d8402e"/><rect x="540" y="300" width="840" height="50" fill="#d8402e"/>'+T2(960,316,64,'灵石不足','#fff3d0')+T2(960,470,64,'看一个广告','#3a2c2c')+T2(960,560,80,'领 3000 灵石','#e07a1c')+'<rect x="690" y="604" width="540" height="104" rx="50" fill="#f08a24"/><path d="M800 634L846 656L800 680Z" fill="#fff"/>'+T2(1000,676,56,'看广告','#ffffff')+T2(960,764,36,'不了，我去修仙','#8f887e')
    if kind=='dao': s+=D(.35)+T2(960,540,220,'+3000','#ffe07a',ex=e(1,'#a04a10',40))+T2(960,660,80,'灵石已到账','#ffffff',ex=e(1,'#a04a10',18))
    if kind=='ying': s=s.replace('盖章很累','韩跑跑').replace('>章<','>韩<')+D(.35)+T2(960,560,300,'大胜','#ffe07a',fam='Noto Serif CJK SC',ex=e(1,'#a04a10',44))+T2(960,700,90,'盖章很累 +3000','#ffffff',ex=e(1,'#a04a10',18))
    return '<rect width="1580" height="900" fill="#1f6f66"/><g transform="translate(-170 -70)">'+s+'</g>'
SJP=(.85,1.36,2.7)
def sj(kind): b=shan(1); phone(b,kind,ui(kind),SJP,yaw=.10,hands=((-1,-.10),(1,-.10)) if kind!='tan' else ((-1,-.10),),tip=(.255,-.125) if kind=='tan' else None); return b
SJL={k:day('SJ'+k,lambda k=k:sj(k)) for k in ('bai','tan','dao')}
# ---------- 石台上的小绿瓶 ----------
def bottle(b,x,y,z,k=1.,label=True):
    b.put(M('pingzi',lambda:cylm(0,0,0,72,[(.001,0),(.135,0),(.150,.012),(.155,.03),(.155,.30),(.150,.345),(.125,.385),(.075,.41),(.066,.42),(.066,.46)]),50),(x,y,z),0,k,tint=H('#1f9a58')); b.put(M('pinggai',lambda:(lambda q:(q[0]*np.c_[1+.018*np.sign(np.sin(np.arctan2(q[0][:,0],q[0][:,2])*22)),np.ones(len(q[0])),1+.018*np.sign(np.sin(np.arctan2(q[0][:,0],q[0][:,2])*22))],q[1],q[2],q[3]))(cylm(0,0,0,176,[(.001,.43),(.082,.43),(.088,.44),(.088,.545),(.080,.56),(.001,.56)])),50),(x,y,z),0,k,tint=H('#f2bf2c'))
    if label:
        def lab():
            V,N,C,T=svgm('<rect width="600" height="420" fill="#fdfbf0"/><rect width="600" height="92" fill="#e2503e"/>'+tx(300,70,66,'清 凉','#fff')+tx(300,236,128,'风油精','#14663a',900,'Noto Serif CJK SC')+'<path d="M190 310Q300 250 410 310Q300 370 190 310Z" fill="#2f9a5a"/><path d="M200 310H400" stroke="#c9f0d6" stroke-width="6"/>',600,420,.30,.21,2600); a=V[:,0]/.157; return np.stack([np.sin(a)*.157,V[:,1],-np.cos(a)*.157],1),np.stack([np.sin(a),0*a,-np.cos(a)],1),C,T
        b.put(M('biaoqian',lab,57),(x,y+.175*k,z),0,k)
def tai(lab=True): # 仙山顶上一方石台，机缘就放在上面。lab 标签朝不朝我们
    b=R3.pk('plain'); box(b,-.62,.62,0,.12,4.35,5.25,41,'#c9b48c',.03); box(b,-.42,.42,.12,.74,4.5,5.1,41,'#d8c49c',.03); box(b,-.54,.54,.74,.86,4.4,5.2,41,'#e0cda6',.03); bottle(b,0,.86,4.72,.62,lab); return b
PZ0L=dict(setsyr.PKN); reg('PZ0',lambda:tai(False),'PZ0L',R3.LITS['PK'],PZ0L,real.DAYL,.66); PZL=dict(setsyr.PKN); reg('PZ',tai,'PZL',R3.LITS['PK'],PZL,real.DAYL,.66)
# ---------- 亮堂的大厅：左边大窗照进来一束强光 ----------
W0=dict(real.DAYL and {}) ; _L=[(-4.3,3.1,1.4,24.,21.5,17.5,.30)]+[(x,3.35,z,1.7,1.85,1.8,.35) for x in (-1.4,1.4,4.2) for z in (1.,5.)]+[(-1.1,3.2,8.8,1.5,1.6,1.55,.3)]
DTREL=((.58,.61,.63),(.32,.41,.46),(.14,.17,.18),None)
DT2E=E((0,1,0),(0,0,0),'#c4d4d4','#c4d4d4','#ccd6d2','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=.92,sk=.40,lamps=_L); DT2L=dict(setsyr.CJL); reg('DT2',hall,'DT2L',DT2E,DT2L,DTREL,.46,(-.72,.62,.50))
def guitai(): # 柜台里面：台面底下藏着一部手机
    b=hall(); box(b,-6.6,6.6,-.1,3.95,-5.2,-5.,43,'#d3d5c8'); box(b,-1.6,1.6,0,2.5,-5.,-4.95,50,'#8fb4c4',.01); [box(b,x-.05,x+.05,0,2.55,-5.,-4.9,50,'#f0f2ee',.01) for x in (-1.6,0,1.6)]; phone(b,'ying',ui('ying'),(-.72,1.46,7.72),w=1.1,yaw=math.pi+.12,cloth='#46669a',hands=((-1,-.08),(1,-.08))); return b
DTBL=dict(setsyr.CJL); reg('DTB',guitai,'DTBL',E((0,1,0),(0,0,0),'#c4d4d4','#c4d4d4','#ccd6d2','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=.86,sk=.40,lamps=_L+[(-2.4,2.9,9.2,4.2,3.9,3.4,.3)]),DTBL,DTREL,.40,(-.72,.62,.50))
