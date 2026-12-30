# -*- coding: utf-8 -*-
"""镜头工具。项目里的 jingtou.py 和 changjing.py 会在这个文件里执行，下面这些名字都能直接用。
坐标：x 右 y 上 z 往里，单位米，人高约 1.6 米。镜头 (x,y,z, 看向x,y,z, 焦距)，焦距 1100 偏广，1500 偏窄。
c.T 是全片第几秒，c.t 是本镜第几秒。"""
from setsyr import *
import lib6,kit,kit3,world,xzl,soft,real,hgset,subprocess,sys,os
import real3d as R3
_p6=lib6.prep
def _prepx(S): _p6(S); tian7(S); S['cush']=(bake('cush',120,52,cushion,2),.95,.41)
lib6.prep=_prepx; lib6.SETS6=SETSX
PRJ=os.environ.get('PRJ','../..'); FPS=25; PIANMING='片名 · 第一集'; TJN=dict(QJN); puff=real.puff; G_=GOLD; BLUE=(255,210,120)
# ================= 场景和灯 =================
CH=dict(TJ=TJL,PK=PKN,QJ=QJD,HAI=SEA,HSH=HSN,CKD=CKD,GK=DAY,CJG=CJL,CJY=CJN,DG=DGL,KZ=KZL) # 旧仙山场景
def _deng(n,base): d=dict(base);real.NAME[id(d)]=n;CH[n]=d;return d
for n_,b_ in dict(MEN=DAY,PUZ=KZL,YUA=QJN,FAN=KZL,PAI=QJD,PAD=QJD,YUQ=QJN,WUZ=KZL,FAD=KZL,LIA=KZL,YUH=QJN,YUD=DAY).items(): _deng(n_,b_)
def xinjing(ming,jian,guang,xiang='MEN'):
    """登记新场景。jian() 返回搭好的 B()；guang=E(…)；xiang 说人影和雾像哪个旧场景（MEN 白天外头 PUZ 夜里屋内 YUA 月夜 YUH 黄昏 FAD 白天屋内 PAI 山林）。五张表一次登记齐，漏一张就会缺影子或报错"""
    R3.SC[ming]=jian;R3.LITS[ming]=guang;real.REL[ming]=real.REL[xiang];real.TINT[ming]=real.TINT.get(xiang,(1,1,1));real.SHOPS[ming]=real.SHOPS.get(xiang,.16)
    if xiang in real.DIR: real.DIR[ming]=real.DIR[xiang]
    _deng(ming,CH[xiang])
def huanguang(xin,jiu,guang,xiang=None): # 同一个地方换一种天光：huanguang('PAD','PAI',E(…))，镜头里写 jing('PAI',…,guang='PAD')
    xinjing(xin,R3.SC[jiu],guang,xiang or jiu)
# ================= 镜头 =================
HUD_={}
def jing(chang,jitou,hud='',guang=None,dan=0.):
    """第几个 jing 就对应 beats.json 里第几段。jitou 是 [(本镜第几秒,(相机七个数)),…] 或一个相机；hud 写 '第一天|镇上'，可以是 lambda t；dan 是跟前一镜叠化几秒"""
    i=len(SH);t0=E_[i-1] if i else 0.;t1=E_[i];J=jitou if isinstance(jitou,list) else [(0,jitou),(t1-t0,jitou)]
    if J[-1][0]<t1-t0-1e-6: J=J+[(t1-t0,J[-1][1])]
    HUD_[i]=hud
    def dec(fn): SH.append(dict(t0=t0,t1=t1,b=i,set=chang,st=chang,li=CH[guang or chang],cams=[(t0+s,R_(*k),5) for s,k in J],A=R_(*J[0][1]),fn=fn,hud=None,fade=dan,dof=.8,every=.32,jie=False)); return fn
    return dec
# ================= 人物牌子 =================
JUE={};JIAO={};BU_={}
def _juese():
    for l in open(PRJ+'/.rw/_obra/juese.txt'): n,a,b,d=l.split();JUE[n]=(int(a),int(b),float(d))
    f_=PRJ+'/.rw/_obra/jiaodu.txt'
    if os.path.exists(f_):
        for l in open(f_): n,e=l.split();JIAO[n]=float(e)
    f_=PRJ+'/.rw/_obra/jiao.txt'
    if os.path.exists(f_):
        for l in open(f_): w=l.split();BU_[(w[0],int(w[1]))]=list(map(float,w[2:]))
CHA=None; ZHEN=[None]
def ren(c,who,x,z,size=1.,y=0.,di=None,sx=1.,sy=1.,ying=1,ding=None):
    """把 renwu.hpp 里的角色 who 放到 (x,z)。y 离地多高（跳、坐炕、站墙头），di 影子落在哪个高度；sx sy 落地时压扁用。
    ding=k：人得站在前景道具（棺材沿、桌子）前面、又怕被它挡住时用 .7，会按镜头投影挪近，看着位置不变"""
    n=int(round(c.T*FPS))
    if CHA is not None: CHA.append((who,n)); return
    if who not in JUE: raise SystemExit(f'renwu.hpp 里没有角色 {who}')
    lo,hi,dx=JUE[who];n=max(lo,min(hi,n));f=f'{PRJ}/dz/{who}_{n:04d}.png'
    if not os.path.exists(f):
        k=[int(q[len(who)+1:-4]) for q in os.listdir(PRJ+'/dz') if q[:len(who)+1]==who+'_' and q[len(who)+1:-4].isdigit()]
        if ZHEN[0]==int(round(c.T*FPS)): raise SystemExit(f'缺图：{who} 第 {n} 帧没画出来')
        if not k: return
        n=min(k,key=lambda q:abs(q-n));f=f'{PRJ}/dz/{who}_{n:04d}.png'
    el=JIAO.get(who,.05)
    if ding is None and el>.1: ding=1-min(.2,.44*math.sin(el)*size/max(.5,c.cam[1])) # 往下看时脚会探到身前，整张牌子顺着视线挪近一点，不让地面削掉
    if el>.17 and ding!=1: h_=.30*math.sin(el)*size;d_=(z-c.cam[2])*h_/(c.cam[1]+h_);[real.blob(c,x+q*size,0,z-d_,.36*size) for q in (-.15,.15)] # 往前伸的两只脚底下也要有影子
    if ding: X,Y,Z=c.cam[:3];real.blob(c,x,0,z,.85*size);x,z,size,y=X+ding*(x-X),Z+ding*(z-Z),size*ding,Y*(1-ding);ying=0
    H_=1080/390*size*sy;W_=468/390*size*sx;y0=(1.3846-.98*math.cos(el)-.022)*size*sy;g=y if di is None else di
    b_=BU_.get((who,n))
    if b_: # 走路的人：踩着的脚底下影子实，抬起来的影子小；身子底下只留淡淡一块
        real.blob(c,x,g,z,size*.62)
        for X_,Y_,h_ in (b_[:3],b_[3:]): real.blob(c,x+X_*size,g,z+Y_*size,size*.40*min(1,max(.35,1-5*h_)))
    elif ying: real.blob(c,x,g,z,size*.85*max(.25,1-(y-g)*.25))
    c.w.bill(world.live(('dz',who,n),lambda:cv2.imread(f,-1)),x,z,W_,H_,c.cam,y=y-y0,ground=g,fl=1,ax=.5+dx*390/468,L=(1,0),out=c.out);c.out[-1][-3]=c.out[-2][-3]=36
# ================= 画面上的字 =================
def _zi(k,w,h,s): return pic(k,w,h,lambda g:g.add(s),1.)
def biao(c,who,n,x,y,z,hong=0,t0=0.,tan=.28,dan=1): # 头顶那行小字【谁，好感度N】。t0 起出现并轻轻弹一下；数字变了再给新 t0、dan=0
    s=c.T-t0
    if s<0 or CHA is not None: return
    X,Y=proj(c.cam,x,y,z)[:2];im=_zi(('bi',who,n,hong),780,110,f'<text x="390" y="78" text-anchor="middle" {SF} font-size="44" stroke="#1c1512" stroke-width="9" stroke-linejoin="round" paint-order="stroke" fill="#fffaf0">【{who}，好感度<tspan font-size="{66 if hong else 52}" fill="{"#ff4a30" if hong else "#ffd75a"}">{n}</tspan>】</text>')
    v=1+tan*math.exp(-s*11);im=cv2.resize(im,None,fx=v,fy=v,interpolation=cv2.INTER_LINEAR) if v>1.01 else im
    c.post(lambda V:ov(V,im,min(1910-im.shape[1],max(10,X-im.shape[1]/2)),max(8,Y-im.shape[0]),min(1,s*12) if dan else 1.))
def wen(c,txt,x,y,z,t0=0.,t1=1e9,da=52,se='#fffaf0'): # 随便一行字挂在三维位置上
    if CHA is not None or not t0<=c.T<t1: return
    X,Y=proj(c.cam,x,y,z)[:2];w=int(da*(len(txt)+2));im=_zi(('wen',txt,da,se),w,int(da*2),f'<text x="{w/2}" y="{da*1.4}" text-anchor="middle" {SF} font-size="{da}" stroke="#1c1512" stroke-width="{da*.2}" stroke-linejoin="round" paint-order="stroke" fill="{se}">{txt}</text>');a=min(1,(c.T-t0)*10,(t1-c.T)*8);c.post(lambda V:ov(V,im,X-w/2,max(8,Y-da*2),a))
def jiayi(c,who,x,y,z,t0,txt='＋1',T_=.38): # 从那行小字右边冒上去的 ＋1
    s=c.T-t0
    if CHA is not None or not 0<=s<T_: return
    X,Y=proj(c.cam,x,y,z)[:2];X+=22*(len(who)+6)+88;Y+=8-64*(1-(1-s/T_)**2);im=_zi(('jia',txt),200,80,f'<text x="100" y="58" text-anchor="middle" {SF} font-size="50" stroke="#1c1512" stroke-width="8" stroke-linejoin="round" paint-order="stroke" fill="#ffd75a">{txt}</text>');c.post(lambda V:ov(V,im,X-100,Y-60,1-(s/T_)**3))
# ================= 常用效果 =================
_DV=[None]
def _dk(V,a):
    if _DV[0] is None: yy,xx=np.mgrid[0:270,0:480].astype(np.float32); _DV[0]=cv2.resize(np.clip(((xx-240)/290)**2+((yy-150)/170)**2,0,1),(1920,1080))
    V.out[:]=(V.out*(1-a*(.35+.65*_DV[0]))[...,None]).astype(np.uint8)
def an(c,a): a>.01 and c.post(lambda V:_dk(V,a)) # 压暗，四角更暗。反复一明一暗时 a 别超过 .2，晃眼
def shan(c,a,col=(225,245,255)): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,col),a,0))) # 闪白，col 是 BGR
def zhen(c,t0,amp=8.,k=10.): # 震一下镜头，amp 像素。只给最重的那一下
    s=c.T-t0
    if 0<=s<.6: a=amp*math.exp(-s*k);n=int(c.T*25);c.post(lambda V:V.out.__setitem__(slice(None),cv2.warpAffine(V.out,np.float32([[1,0,a*math.sin(n*2.4)],[0,1,a*.8*math.sin(n*3.1+1)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)))
def yan(c,x,y,z,n=6,a=.17): c.F(lambda F,J:[F.soft(*J(x+.07*i-.2+.05*math.sin(c.t*1.3+i*2),y+(.13*(i%4)+.03*i+.22*c.t)%.62,z)[0],J(0,1,z)[1]*(.05+.014*i),(236,240,244),a) for i in range(n)]) # 饭菜热气、香烟
def tu_(c,x,z,t0,s=1.): c.F(lambda F,J:[puff(F,J,x+.12*d,z-.15,(c.T-t0)/.95,d,11,1.25*s,3+d) for d in(-1,1)]) # 落地扬尘
def guangzhu(c,x,z,a,h=6.2): a>0 and c.F(lambda F,J:[F.rib([J(x,h,z)[0]+(J(x,0,z)[0]-J(x,h,z)[0])*v for v in np.linspace(0,1,8)],J(x,h,z)[1]*w,k,q*a,False,ta=.98,tb=.98) for w,k,q in((.95,(255,236,190),.34),(.42,(255,248,226),.55))]) # 从天上打下来的光
def lingguang(c,x,y,z,r=.30,a=.6,col=(214,242,120)): c.F(lambda F,J:F.glow(*J(x,y,z)[0],J(0,1,z)[1]*r,col,a)) # 灵石、法宝发光
def bengdian(c,x,y,z,t0,col=(90,200,255)): # 炸开一圈小亮点
    s=c.T-t0
    if 0<=s<.6: q=1-math.exp(-s*4);c.F(lambda F,J:[F.dot(*J(x+(.35+.9*q)*math.cos(a),y+(.2+.55*q)*math.sin(a)-.4*s*s,z)[0],J(0,1,z)[1]*.018,col,1-s/.6,False) for a in np.linspace(0,6.28,17)[:-1]])
_t={}
def tex(k,f):
    if k not in _t: _t[k]=world.reg(k,f())
    return _t[k]
def _ftex(k,n=20):
    t=k/12.5;W_,H_=300,420;im=np.zeros((H_,W_,3),np.float32);a=np.zeros((H_,W_),np.float32)
    for lay,(col,sz) in enumerate((((30,95,235),1.),((60,165,255),.74),((150,232,255),.46))):
        m=np.zeros((H_,W_),np.uint8)
        for i in range(n):
            T_=n/12.5*1.6;u=((t/1.6+i*.6180339)%1);b=(i*.7548%1-.5)*2;x=W_/2+b*78*sz*(1-u*.75);y=H_-30-(40+250*sz*(1-abs(b)*.45))*u;r=(1-u)**.8*46*sz*(1-abs(b)*.35)+3;w=.30*math.sin(6.2832*(t/1.6*2+i*.37))
            P=[(x+r*math.sin(q)+w*r*max(0,-math.cos(q)+.2),y-r*(1.9*math.cos(q) if math.cos(q)>0 else math.cos(q))) for q in np.linspace(0,6.2832,26)];cv2.fillPoly(m,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4)
        q=cv2.GaussianBlur(m,(0,0),(9,6,5)[lay]).astype(np.float32)/255;q=q[...,None];im=im*(1-q)+np.array(col,np.float32)*q;a=np.maximum(a,q[...,0]*(.88 if lay==0 else 1))
    return np.dstack([im,a*255]).clip(0,255).astype(np.uint8)
def huo(c,x,y,z,s=1.,a=1.): # 一簇火。大小 s
    k=int((c.T+x)*25)//2%20
    if a>.02 and CHA is None: c.w.bill(tex('fire%d'%k,lambda:_ftex(k)),x,z,.62*s,.87*s,c.cam,y=y-.06*s,fl=36,out=c.out,L=(1.,0),op=min(.97,a),key=-.05); c.F(lambda F,J:F.glow(*J(x,y+.3*s,z)[0],J(x,y,z)[1]*.55*s,G_,.16*a))
# ================= 接上项目 =================
jolt=lambda *a:None;lib6.POPS=[];lib6.huaye=lambda *a:None
def hudof(t):
    i=next((i for i,s in enumerate(SH) if t<s['t1']-1e-6),len(SH)-1);h=HUD_.get(i,'');h=h(t) if callable(h) else h
    return f'{PIANMING}|{h}' if h else ''
lib6.hudof=hudof;frame=lib6.frame;things_=lambda:tian(hlthings(hxthings()))
for f_ in ('changjing.py','jingtou.py'):
    # 场景文件用搭景的那套名字（B box cyl E R_ 随机数…），跟镜头文件分开，两边的 R_ 不是一回事
    if os.path.exists(f'{PRJ}/{f_}'): exec(compile(open(f'{PRJ}/{f_}',encoding='utf8').read(),f_,'exec'),globals() if f_=='jingtou.py' else {**vars(hgset),'xinjing':xinjing,'huanguang':huanguang,'R3':R3,'__name__':'changjing'})
if len(SH)!=len(E_): raise SystemExit(f'jingtou.py 有 {len(SH)} 个镜头，beats.json 有 {len(E_)} 段，要一样多')
kit3.install(lib6,sys.modules[__name__]);real.LK[0]=lambda lit,T_:None;real.install(sys.modules[__name__])
def _zhen(t): ZHEN[0]=int(round(t*FPS));return frame(t)
class _Kong: # 不画，只收集用了谁
    def __getattr__(s,k): return _Kong()
    def __call__(s,*a,**k): return _Kong()
def cha(): # 空跑所有镜头，查角色有没有在那段时间画出来
    global CHA;bad={};use=set();N=int(round(TOTAL*FPS))
    for n in range(N):
        t=n/FPS;s=next(s for s in SH if t<s['t1']-1e-6 or s is SH[-1]);c=_Kong();c.T=t;c.t=t-s['t0'];c.cam=kit.track(s,t)[0];c.b=s['b'];CHA=[]
        s['fn'](c)
        for w,k in CHA:
            use.add(w)
            if w not in JUE: bad.setdefault((s['b'],w,'renwu.hpp 里没有这个角色'),[]).append(n)
            elif not JUE[w][0]-1<=k<=JUE[w][1]+1: bad.setdefault((s['b'],w,f'只画了第 {JUE[w][0]/FPS:.2f} 到 {(JUE[w][1]+1)/FPS:.2f} 秒'),[]).append(n)
    CHA=None
    for (b,w,m),k in bad.items(): print(f'✗ 第 {b+1} 镜 {w}：{m}，镜头里 {k[0]/FPS:.2f} 到 {(k[-1]+1)/FPS:.2f} 秒也用了他')
    for w in set(JUE)-use: print(f'· {w} 画了但没有镜头用')
    print(f'镜头 {len(SH)} 个，{TOTAL:.2f} 秒，{N} 帧，角色 {len(use)} 个',('有问题，先改' if bad else '都对得上'));return not bad
def guiji(o):
    global ren
    R=[];old=ren
    def ren(cc,who,x,z,size=1.,y=0.,di=None,sx=1.,sy=1.,ying=1,ding=None):
        el=JIAO.get(who,.05);X0,Z0,S0,Y0=x,z,size,y
        if ding is None and el>.1: ding=1-min(.2,.44*math.sin(el)*size/max(.5,cc.cam[1]))
        if ding: X,Y,Z=cc.cam[:3];x,z,size,y=X+ding*(x-X),Z+ding*(z-Z),size*ding,Y*(1-ding)
        R.append([int(round(cc.T*FPS)),who,x,z,size*sy,y,el,X0,Z0,S0,Y0]+list(map(float,cc.cam)))
    globals()['ren']=ren;N=int(round(TOTAL*FPS));global CHA;CHA=[]
    for n in range(N):
        t=n/FPS;s=next(s for s in SH if t<s['t1']-1e-6 or s is SH[-1]);c=_Kong();c.T=t;c.t=t-s['t0'];c.cam=kit.track(s,t)[0];c.b=s['b'];s['fn'](c)
    json.dump(R,open(o,'w'));print(len(R))
if __name__=='__main__':
    if sys.argv[1]=='guiji': guiji(sys.argv[2]);sys.exit()
    a=sys.argv[1];os.path.exists(PRJ+'/.rw/_obra/juese.txt') and _juese()
    if a=='cha': sys.exit(0 if cha() else 1)
    if a=='kan':
        I=[];ts=[float(x) for x in sys.argv[3].split(',')]
        for t in ts: q=cv2.resize(_zhen(t),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{t:.2f}',(545,30),0,.7,(0,0,255),2);I.append(q)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,88])
    if a=='tu': cv2.imwrite(sys.argv[2],_zhen(float(sys.argv[3])),[1,94])
    if a=='duan':
        n0,n1=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[4];ff=lambda n:subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p {n}.mp4'.split(),stdin=subprocess.PIPE);P=ff(o);W=lib6.TWIN[0]=ff(o+'_clean') if os.environ.get('WUZI') else None
        for n in range(n0,n1): P.stdin.write(np.ascontiguousarray(_zhen(n/FPS)).tobytes())
        for p in (P,W):
            if p: p.stdin.close();assert p.wait()==0
