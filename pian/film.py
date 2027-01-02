# 《觉醒开锁异能》像素微缩版
def ss(a,b,t):k=min(1,max(0,(t-a)/(b-a)));return k*k*(3-2*k)
ZHAOPAI=('异能觉醒仪式','三号男生宿舍','教学楼','校园超市','书店','学生食堂','图书馆','实验楼','烤肠','煎饼','奶茶','礼堂')          # 场景里要写的中文招牌都登记在这
WIN=[[640-64-i*118-62,640-64-i*118,67,175] for i in range(4)]
def g1(t):
    t=t-2.85;k=.10+.90*ss(.7,1.15,t)+.9*ss(.8,1.1,t)*(1-ss(1.15,1.9,t))      # 石头：暗 → 一下爆亮 → 稳住
    return dict(sun=(-.74,.20,.50),sunc=(4.6,3.1,1.7),sky=(.27,.29,.41),wa=0,win=WIN,shi=(-2,560,-2,640,195),beam=.17,ex=.95,focus=(.42,.20),blur=6.,vig=.5,sat=.88,em=.8,emz=[(300,84,84,34,.25+1.2*k)],
      li=[[300,84,92,2.0*k,2.9*k,4.1*k,310,10],[280,120,190,2.0,1.55,1.0,330,16],[120,90,200,.9,.7,.5,260,16]])
def z1(P):
    def h(r,k):return P(22+k*34+(66 if k>6 else 0),212+r*46,49)
    o=[dict(k='card',s='【F级：开锁】',t=(6.0,99),at=P(271,94,89),dx=2,dy=-46)]
    for s,r,k,t,dx,dy in(('开锁？我没看错吧？',0,3,8.0,-90,-88),('年级第一觉醒了开锁？',2,2,9.0,-36,-36),('还是全班唯一的F级',1,5,9.7,6,-70),('江澈这运气，买彩票不得中五块？',4,4,10.2,66,-30),('以前装得那么厉害',0,9,10.55,64,-52),('结果以后只能蹲在马路边配钥匙',3,8,10.8,120,-34)):o.append(dict(s=s,t=(t,99),at=h(r,k),dx=dx,dy=dy))
    return o
def g5(t):return dict(sun=(-.50,.66,.56),sunc=(1.75,1.20,.68),sky=(.27,.33,.50),soft=.035,leaf=.72,ex=.92,focus=(.34,.34),blur=4.5,vig=.5,sat=.86,em=.55,li=[[2050,1210,40,.9,.6,.3,110,8]])
def z5(P):
    a,b=1700,1180
    return [dict(s='嘀——嘀——',t=(4.6,6.6),at=P(a+232,b+110,26),dx=-54,dy=42,c=(255,214,74,255))]
# w×h 是实际画的格子数，960×540 放大 2 倍，640×360 放大 3 倍。cam 是画面中心；tui 推近：从几倍到几倍、对准哪 (a,b,高)
SHOTS={'1_礼堂觉醒':dict(niao=0,place='hall',cam=(60,168),w=960,h=540,sec=14.2,guang=g1,zi=z1,tui=(lambda t:1.08+.5*ss(.2,5.2,t)-.5*ss(7.4,8.6,t)+.05*ss(9,14,t),0,271,94,60)),
 '5_楼下分手':dict(place='dorm',cam=(770,1530),w=960,h=540,sec=9.,guang=g5,zi=z5,tui=(1.0,1.30,2000,1150,150))}
def gq(t):g=g5(t);g.update(focus=(.44,.22),blur=5.5,vig=.55);return g
SHOTS['0_校园全景']=dict(place='dorm',cam=(800,1470),w=1920,h=1080,sec=4.,guang=gq,zi=lambda P:[],tui=(1.,1.12,2000,1150,150))
SHUNXU=['0_校园全景','1_礼堂觉醒','5_楼下分手']      # 整片的顺序

# ---------- 镜头 2 她上豪车
import numpy as np,cv2
from PIL import Image,ImageDraw
def jijie(d,k):
    """树叶变色：k 0 夏天的绿，1 秋天的金黄"""
    c=d['c'].astype(np.float32);r,g,b=c[...,0],c[...,1],c[...,2];m=((g>r*1.08)&(g>=b*.98)&(d['z']>14)).astype(np.float32)[...,None]
    l=np.maximum(g,b*1.1)[...,None]/255;q=np.concatenate([l*330,l*196,l*48],-1);d['c']=np.clip(c*(1-m*k)+q*m*k,0,255).astype(np.uint8)
def g2(t):return dict(sun=(-.50,.66,.50),sunc=(1.95,1.22,.60),sky=(.27,.31,.46),soft=.035,leaf=.62,ex=.92,focus=(.56,.24),blur=5.,vig=.5,sat=.88,em=.6)
def z2(P):
    car=lambda t:20+max(0,t-3.1)**2*30
    return [dict(s='我们不是一个世界的人',t=(3.6,5.5),at=P(24,338,58),dx=108,dy=-50)]
SHOTS['2_她上豪车']=dict(cheng='wai',place='men',niao=0,cam=(-250,165),w=960,h=540,sec=8.4,guang=g2,zi=z2,hou=lambda im,t,P,zi:piao(im,t,P,zi),qian=lambda d,t,P:jijie(d,1.),tui=(1.3,1.,40,290,0))
# ---------- 镜头 3 怪人降临
def ss3(a,b,t):return ss(a,b,t)
def guairen(H,W,cx,top,G0,t,kk=1.):
    """巨大的黑影：肩膀、头、冠、六只眼、两只按在楼上的手。返回 (在哪, 颜色, 边光, 眼睛)"""
    y,x=np.mgrid[0:H,0:W].astype(np.float32);x=(x-cx)/kk;y=(y-top)/kk
    n=lambda f,s:np.sin(x*f+s+2*np.sin(y*f*.7+s))*np.sin(y*f*1.3+s*2)
    def cap(x0,y0,x1,y1,r0,r1):
        dx,dy=x1-x0,y1-y0;q=np.clip(((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(x-x0-dx*q,y-y0-dy*q)-(r0+(r1-r0)*q)
    def un(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
    s=cap(0,92,0,120,62,56);s=un(s,cap(0,150,0,230,54,90),40)                     # 头、脖子
    s=un(s,cap(-250,300,250,300,110,110),80);s=un(s,cap(0,330,0,700,260,330),60)    # 肩、身子
    for e in(-1,1):
        s=un(s,cap(e*300,310,e*470,470,96,70),50);s=un(s,cap(e*470,470,e*400,620,70,50),40)      # 胳膊
        for k in range(4):a=(k-1.5)*.34;s=un(s,cap(e*400,620,e*400+np.sin(a)*92-e*8,620+np.cos(a)*92,24,8),14)   # 手指
    for k in range(-3,4):s=np.minimum(s,cap(k*20,60-abs(k)*-5,k*34,-24+abs(k)*13,11,2))     # 冠
    s=s+n(.05,1)*3.5+n(.13,4)*2
    return s,x,y
def qian3(d,t,P):
    H,W=d['z'].shape;y=np.mgrid[0:H,0:W][0];cx,cy=P(330,330);k=ss(1.2,3.,t);top=cy+60-k*(cy+36);G0=cy+40
    s,X,Y=guairen(H,W,cx,top,G0,t,.82);foot=y+d['z'].astype(np.float32);m=(s<0)&(foot<G0+12*np.sin(X*.035+t*.8)+7*np.sin(X*.11-t*1.3)+10)
    rim=np.clip(1+s/11,0,1)**1.3*(s<0);fold=np.clip(np.sin(X*.021+np.sin(Y*.017+t*.5)*2.6+t*.4)*np.sin(Y*.026-X*.008),0,1)**2*.5
    col=np.stack([26+rim*190+fold*60,17+rim*70+fold*30,48+rim*255+fold*96],-1);d['c'][m]=np.clip(col,0,255).astype(np.uint8)[m];d['z'][m]=np.clip(G0-y,0,900).astype(np.uint16)[m];d['m'][m]=0
    o=ss(2.9,3.25,t)*np.clip(1,0,1)
    for ex,ey,w,h in((-27,100,19,9),(27,100,19,9),(-42,76,11,6),(42,76,11,6),(-15,126,9,4),(15,126,9,4)):
        e=((X-ex)/w)**2+((Y-ey+abs(X-ex)*.18)/max(.3,h*o))**2<1;e&=m
        if o>.05:d['c'][e]=(255,196,214);d['m'][e]=2
    xx=np.mgrid[0:H,0:W][1]
    def dian(px,py,r,c,em=1):
        x0,x1,y0,y1=int(px-r),int(px+r+1),int(py-r),int(py+r+1)
        if x0<0 or y0<0 or x1>=W or y1>=H:return
        q=np.hypot(xx[y0:y1,x0:x1]-px,y[y0:y1,x0:x1]-py)<=r;d['c'][y0:y1,x0:x1][q]=c;d['m'][y0:y1,x0:x1][q]=em;d['z'][y0:y1,x0:x1][q]=np.maximum(d['z'][y0:y1,x0:x1][q],300)
    R=np.random.default_rng(6)
    # 导弹：冲上去，半路哑火，翻着往下掉，拖一条断了的灰烟
    for i in range(11):
        sx=cx+(i-5)*150+R.normal(0,30);t0=2.9+R.random()*.5;u=t-t0;side=np.sign(5-i) or 1
        if u<0 or u>3.4:continue
        up=min(u,.95);px=sx+side*up*95;py=H*.80-up*430;v=max(0,u-.95);ang=-np.pi/2+side*.25+v*2.6*side;px+=side*v*34;py+=-60*v+190*v*v
        for q in np.linspace(0,up,70):dian(sx+side*q*95+np.sin(q*19+i)*(4+v*5),H*.80-q*430-v*6,3.5+6*(up-q)+v*2.5,(112+int(q*30),104+int(q*28),126+int(q*26)),0)
        for q in np.linspace(-24,24,49):dian(px+np.cos(ang)*q,py+np.sin(ang)*q,6 if q<13 else max(1.5,6-(q-13)*.42),(226,228,234) if q<9 and not -12<q<-7 else (214,62,54),0)
        for w in(-1,1):
            for q in range(13):dian(px-np.cos(ang)*(25-q*.5)+np.cos(ang+w*1.57)*q,py-np.sin(ang)*(25-q*.5)+np.sin(ang+w*1.57)*q,2.6,(128,132,148),0)
        if v==0:dian(px-np.cos(ang)*17,py-np.sin(ang)*17,5,(255,214,120),1)
    # 二十七个光点：从城里升起来，一起冲向他，同时灭
    MIE=7.55
    for i in range(27):
        a=(i-13)/13;u=ss(5.1+R.random()*.35,MIE-.15,t);x0=cx+a*720;y0=H*.72+abs(a)*-60+R.normal(0,40);x1=cx+a*250;y1=top+150+abs(a)*150+R.normal(0,26);px=x0+(x1-x0)*u;py=y0+(y1-y0)*u-np.sin(u*np.pi)*60
        if t<5.1:continue
        C=[(255,226,140),(150,220,255),(255,170,190),(190,255,200)][i%4]
        if t<MIE:
            for q in range(16):
                w=max(0,u-q*.018);dian(x0+(x1-x0)*w,y0+(y1-y0)*w-np.sin(w*np.pi)*60,3.4-q*.17,C)
            dian(px,py,5,(255,252,240));[dian(px+q*e,py,1,C) or dian(px,py+q*e,1,C) for q in range(5,13) for e in(-1,1)]
        elif t<MIE+.5:dian(px,py+(t-MIE)*40,2.5,(96,90,110),0)
def g3(t):
    k=.86+.14*ss(.3,1.8,t);o=ss(2.9,3.25,t);e=np.exp(-max(0,t-7.55)*5)*(t>7.55)
    mix=lambda a,b:tuple(np.array(a)*(1-k)+np.array(b)*k);P=(-60,-60)
    return dict(sun=(-.50,.66,.56),sunc=mix((1.75,1.2,.7),(.07,.05,.13)),sky=mix((.27,.33,.5),(.10,.085,.20)),soft=.04,leaf=.5*(1-k),ex=1.05,focus=(.52,.34),blur=5.,vig=.55,sat=.9,em=.35+.65*k,
      li=[[480,480,330,2.0*o,.25*o,.75*o,760,60]]+([[60,60,300,7*e,6*e,9*e,900,50]] if e>.01 else []))
SHOTS['3_怪人降临']=dict(cheng='cheng',place='shi',niao=0,cam=(0,330),w=1920,h=1080,sec=9.1,guang=g3,qian=qian3,zi=lambda P:[],tui=(1.,1.06,70,70,200))

# ---------- 镜头 4 他站出来：金锁从胸口一层层亮到全身
import json,pathlib,functools
@functools.lru_cache(None)
def TX(n):
    """特效帧图（透明底，一张大图里排好）"""
    D=next(p for p in(pathlib.Path(__file__).resolve().parent/'../texiao',pathlib.Path(__file__).resolve().parent/'texiao') if p.exists());return np.array(Image.open(D/f'{n}.png').convert('RGBA')),json.load(open(D/f'{n}.json'))
def suo(d,t,P):
    H,W=d['z'].shape;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);w=min(1,max(0,t/3.2))*70;fx,fy=P(70+w*.5,40+w*.5,1);gx=75
    A=(d['z']>fx*0+2)&(np.hypot((xx-fx)/15,(yy-fy+30)/33)<1)                    # 他身上的点
    G=np.array((255,196,62));GL=np.array((255,240,170));DK=np.array((150,84,20));base=BASE
    def pu(m,c,em=1,dz=0):d['c'][m]=c;d['m'][m]=em;d['z'][m]=np.maximum(d['z'][m],np.clip(fy-yy+dz,3,400).astype(np.uint16)[m])
    u=t-base
    if u<0:return
    # 地上的金阵和光柱：Jeff-FX 的帧图，后半圈垫在他身后，前半圈盖在他脚前
    K=min(16+(u-1.1)*24,46) if u<2.4 else 74+abs(((u-2.4)*24)%52-26);who=(d['z']>6)&A if u>1.1 else None
    def tie(n,hou):
        I,q=TX(n);k=int(min(K,q['n']-1));S=I[k//q['cols']*q['h']:(k//q['cols']+1)*q['h'],k%q['cols']*q['w']:(k%q['cols']+1)*q['w']]
        x0=int(round(fx-q['ox']));y0=int(round(fy-q['oy']));l,r_,o_,b=max(0,-x0),min(q['w'],W-x0),max(0,-y0),min(q['h'],H-y0);S=S[o_:b,l:r_];sl=np.s_[y0+o_:y0+b,x0+l:x0+r_]
        a=S[...,3:]/255.*min(1,(u-1.1)/.25);a=a*(~who[sl])[...,None] if hou else a;d['c'][sl]=(d['c'][sl]*(1-a)+S[...,:3]*a).astype(np.uint8);d['m'][sl]=np.where((a[...,0]>.45)&(S[...,0]>170),1,d['m'][sl])
    if u>1.1:tie('zhen_hou',True)
    # 身上的锁链：从胸口往上往下一道道缠开
    for i,(h,rx,tl) in enumerate(((23,10,.16),(23,10,-.16),(13,9,.10),(5,8,-.08))):
        o=min(1,max(0,(u-.35-i*.16)/.2))
        if o<=0:continue
        for k in range(44):
            a=np.pi*k/43*o*1.0+(1-o)*np.pi/2*0;px=fx-np.cos(a)*(rx+3);py=fy-h+np.sin(a)*4+np.cos(a)*tl*rx*2
            m=(np.abs(xx-round(px))<=1)&(np.abs(yy-round(py))<=(1 if k%4<2 else 0));pu(m,GL if k%4<2 else G,1,2)
    # 胸前那把锁
    s=min(1.25,max(0,u/.16));s=s if u<.16 else 1+.25*np.exp(-(u-.16)*9);o=np.clip((u-KAI)/.12,0,1)                  # 4.05 秒后锁扣弹开
    cx,cy=fx,fy-22;X=(xx-round(cx))/s;Y=(yy-round(cy))/s
    bd=(np.abs(X)<=7)&(np.abs(Y-3)<=6);ed=bd&((np.abs(X)>6)|(np.abs(Y-3)>5));kh=(np.hypot(X,Y-2)<2.1)|((np.abs(X)<1)&(Y>2)&(Y<7));Y2=Y+o*4;X2=X-o*3
    sh=(np.abs(np.hypot(X2,(Y2+4))-5)<1.3)&(Y2<-3.5)|((np.abs(np.abs(X2)-5)<1.2)&(Y2>=-4)&(Y2<-2+(0 if not o else -2)))
    pu(sh,DK*.9+70,0,5);pu(sh&(np.abs(np.hypot(X2,Y2+4)-5)<.7),GL,1,5);pu(bd,G,1,5);pu(ed,DK,0,5);pu(bd&(X<-3)&(X>-6)&(Y<1)&(Y>-2),GL,1,5);pu(kh,(70,34,10),0,5)
    if u>1.1:tie('zhen_qian',False)
    # 轮廓金边
    o=min(1,max(0,(u-1.1)/.5))
    if o>0:
        Af=cv2.morphologyEx(A.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)));B=(Af>0)&(cv2.erode(Af,np.ones((3,3)))==0)&(yy>fy-62*o);pu(B,GL,1,0)
    R=np.random.default_rng(4)
    for i in range(90):
        q=(R.random()+t*(.35+R.random()*.5))%1;a=R.random()*6.28;r=12+R.random()*78;px=fx+np.cos(a)*r;py=fy+np.sin(a)*r*.5-q*95
        if u<.9+R.random()*1.2:continue
        m=(np.abs(xx-round(px))<=(1 if i%5==0 else 0))&(np.abs(yy-round(py))<=(2 if i%3==0 else 1));pu(m,GL if i%2 else G,1,30)
def g4(t):
    u=t-4.25;k=ss(0,.4,u)*.5+ss(.9,1.9,u)*.6+.9*np.exp(-max(0,u-4.05)*3)*(u>4.05);w=min(1,max(0,t/3.2))*35;a=70+w;b=40+w
    return dict(sun=(-.50,.66,.56),sunc=(.10,.07,.17),sky=(.17,.15,.30),soft=.04,ex=1.12,focus=(.52,.24),blur=5.5,vig=.55,sat=.94,em=.75,li=[[a+16,b+16,36,2.3*k,1.45*k,.45*k,230,12],[a+150,b+150,300,.55,.10,.24,520,50]])
def z4(P):
    h=P(105,75,62);return [dict(s='使用开锁异能！',t=(3.9,5.6),at=h,dx=0,dy=-26),dict(s='谁言人族无大帝？',t=(9.3,99),at=h,dx=-92,dy=-34),dict(s='无所谓，我会出手',t=(10.9,99),at=h,dx=92,dy=-30)]
SHOTS['4_他站出来']=dict(cheng='cheng',place='shi',niao=0,cam=(30,62),w=640,h=360,sec=12.9,guang=g4,qian=suo,zi=z4,tui=(1.,1.12,105,75,30))

# ---------- 镜头 6 项链：整张自己画的大特写（480×270 放大 4 倍），只框锁骨和领口，不画脸
def xianglian(t,zi):
    W,H=480,270;y,x=np.mgrid[0:H,0:W].astype(np.float32);X=x-240
    B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[(y%4).astype(int),(x%4).astype(int)]/16-.5
    hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
    def ramp(v,cs,dz=.35):
        n=len(cs);return np.array([hx(c) for c in cs],np.float32)[np.clip(np.floor(np.clip(v,0,.999)*n+B*dz),0,n-1).astype(int)]
    SK=['7c3f3a','a65c4a','cf8763','e6a67c','f2bd94'];RD=['4a0f2a','741a38','9c2540','c0344c','d64d5c'];HR=['120d16','1e151d','2c1e26','3e2a30','5a3d3c']
    # 皮肤：脖子两道筋、锁骨、上面下巴的影子
    v=.80-X/620-np.clip(66-y,0,66)*.0105;v-=np.exp(-((np.abs(X)-26-(150-y)*.10)/7)**2)*.11*(y<158);ck=142+np.abs(X)*.16-np.exp(-(np.abs(X)/16)**2)*-9
    v-=np.exp(-((y-ck-6)/5)**2)*.20*(np.abs(X)>11);v+=np.exp(-((y-ck+3)/4)**2)*.13*(np.abs(X)>11);v-=np.exp(-(X/9)**2-((y-152)/9)**2)*.22
    im=ramp(v,SK)
    # 毛衣：V 领，一道道针脚
    vy=250-np.abs(X)*1.02;cloth=y>vy
    k=(np.abs(X)*.72+y)/1;rib=np.sin(X*.78+np.where((y//5)%2==0,.9,-.9));c=.62-X/620-(y-vy)*.0009+rib*.10;im=np.where(cloth[...,None],ramp(c,RD),im)
    q=(y-vy);col=(q>-1)&(q<13);im=np.where(col[...,None],ramp(.86-X/700+np.sin(X*1.05)*.10-(np.abs(q-6)/6)**4*.25,['8d6a62','c4a08e','e4cbb4','f6e6d2']),im)
    im=np.where(((q<-1)&(q>-9))[...,None],im*.78,im)                                   # 领子压在皮肤上的影子
    # 肩膀外面：虚掉的宿舍
    far=y<(168+np.abs(X)**1.5*.020);far&=np.abs(X)>70
    bg=np.zeros((H,W,3),np.float32);bg[:]=ramp(.72-y/H*.5,['2a2030','4a3a50','75606a','b08c7c','e6c09a'],0)
    for X0,w_,c in((34,44,'8fd0e0'),(120,16,'f0c070'),(400,30,'4f8f86'),(458,26,'f6dfa8')):m=(np.abs(x-X0)<w_)&(y>10)&(y<150);bg[m]=hx(c)
    bg=cv2.GaussianBlur(bg,(0,0),9);im=np.where(far[...,None],bg,im)
    # 头发：从两边披下来，一绺一绺，尖端收进去
    hair=np.zeros((H,W),bool)
    for e in(-1,1):
        for n in range(7):
            u=n/6;x0=e*(66+u*64);en=(178,236,300,300,262,205,150)[n];sw=e*(np.sin(y*.016+n*.55)*(7-u*3)-np.clip(y-70,0,230)*.05*(1-u))+np.sin(t*1.2+n)*.8*np.clip(y/270,0,1)
            w=(13.5-np.clip((y-en+70)/70,0,1)*13.5);m=np.abs(X-x0-sw)<w;z=(X-x0-sw)/np.maximum(w,1);l=.50-np.abs(z+.25)*.34+np.sin((X-x0-sw)*1.35)*.10-u*.10+np.exp(-((y-84-u*22)/17)**2)*.40*(1-np.abs(z))
            im=np.where(m[...,None],ramp(l,HR,.25),im);hair|=m
    sd=np.roll(np.roll(hair,5,0),5,1)&~hair;im[sd]*=.72
    # 项链
    hw=62;top,bot=118,206;ya=lambda q:top+(bot-top)*(1-(1-np.clip(1-(q/hw)**2,0,1))**1.0)
    pts=[];a=np.linspace(-1,1,700)
    for s in a:pts.append((240+hw*s,top+(bot-top)*(1-abs(s)**2.1)))
    L=0;lp=pts[0]
    for p in pts:
        L+=np.hypot(p[0]-lp[0],p[1]-lp[1]);lp=p;xi,yi=int(p[0]),int(p[1])
        if hair[yi,xi]:continue
        k=int(L)%5;im[yi+2:yi+4,xi+1]*=.90;im[yi:yi+2,xi:xi+2]=hx(('fff0b8','f2c860','d59a3c','a86a28','d59a3c')[k])
    gx,gy=240,bot+17;sh=(np.abs(x-gx-3)*1.2+np.abs(y-gy-4)<18)&~cloth;im[sh]*=.7
    q=np.abs(x-gx)*1.2+np.abs(y-gy);im[q<18]=hx('7a4a20');im[q<16.5]=hx('e8b64c');im[(q<16.5)&(y-gy+x-gx<-8)]=hx('fff0b8');im[q<13]=hx('1d4f8c')
    g=q<12;th=np.mod(np.arctan2(y-gy,x-gx)+np.pi/8,2*np.pi)//(np.pi/4);FC=np.array([hx(c) for c in('2f7cc4','2464a8','1d4f8c','3a8fd4','6cc0ee','b8ecff','8ad6f8','4aa4e0')],np.float32);im=np.where(g[...,None],FC[np.clip(th,0,7).astype(int)],im);im=np.where((q<5)[...,None],np.array(hx('9be0fa'),np.float32),im);im[(q<5)&(y-gy+x-gx<-1)]=hx('effcff')
    im[gy-20:gy-15,gx-2:gx+2]=hx('f2c860')
    # 光：斜着一道窗光，四角压暗
    band=.5+.5*np.tanh((34-np.abs((x-250)*.55+(y-150)*.8-6))/16);im*=(.60+.34*band)[...,None]*np.array([1.04,1.0,.95])+(1-band)[...,None]*np.array([.0,.015,.06])
    im*=(1.06-.42*np.clip(np.hypot((x-240)/270,(y-178)/180),0,1.2)**2)[...,None]
    o=cv2.resize(np.clip(im,0,255).astype(np.uint8),(1920,1080),interpolation=cv2.INTER_NEAREST).astype(np.float32)
    # 一闪
    a=.35+.65*max(0,np.sin(t*2.1-.9))**4;cx,cy=(gx-5)*4,(gy-7)*4
    for dx,dy,l in((1,0,120*a),(0,1,92*a),(.7,.7,40*a),(.7,-.7,40*a)):
        for s in np.arange(-l,l+1,4):
            w=4 if abs(s)>l*.45 else 8;X0,Y0=int((cx+dx*s)//4*4),int((cy+dy*s)//4*4);v=max(0,1-abs(s)/max(l,1))**.7;o[Y0:Y0+w,X0:X0+w]=o[Y0:Y0+w,X0:X0+w]*(1-v)+np.array((255,255,246))*v
    yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32);o+=(np.exp(-((xx-cx)**2+(yy-cy)**2)/150**2)*46*a)[...,None]*np.array([.8,1.,1.15])
    zm=1+.22*ss(0,4,t);o=cv2.warpAffine(o,np.float32([[zm,0,960*(1-zm)],[0,zm,860*(1-zm)]]),(1920,1080),borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
SHOTS['6_项链']=dict(w=480,h=270,sec=2.9,hua=xianglian)
# 没拆的围巾盒
def gh(t):return dict(sun=(-.50,.66,.52),sunc=(2.1,1.35,.72),sky=(.25,.28,.42),soft=.04,leaf=.78,ex=.92,focus=(.50,.25),blur=7.,vig=.6,sat=.9,em=.4,li=[[520,120,150,.9,.6,.3,330,20]])
SHOTS['6b_围巾盒']=dict(cheng='zhuo',place='he',niao=0,cam=(0,210),w=640,h=360,sec=4.45,guang=gh,zi=lambda P:[],tui=(1.,1.12,250,250,70))

# ---------- 镜头 7 反击：她那堆气泡被一句话撞碎
TA=['你能不能成熟一点？','我们已经不是一个世界的人了','赵峥是C级异能，毕业就能进英雄协会','你呢？F级开锁','除了给人开门，你还能做什么？','我不想过那种一眼望得到头的生活','每天算计房租，算计饭钱','买条裙子都要等你攒几个月']
TT=[0.2,1.7,3.5,5.7,7.1,8.9,10.8,12.2];PX=[12,24,44,-18,26,4,-22,20]      # 每句冒出来的秒（跟 scene.js 的 TUI 一样）、左右错开多少
def zhan(sz,P,zi,t,quan=False):
    """她那堆气泡：新的从下面顶进来，旧的往上挪，越叠越高"""
    hx_,hy=P(2032,1120,197);L=Image.new('RGBA',sz);n=sum(t>=a for a in TT) if not quan else 8
    for j in range(n):
        row=sum(min(1,max(0,(t-TT[q])/.12)) if not quan else 1 for q in range(j+1,n));x=hx_+PX[j];y=hy-25-21*row;new=j==n-1
        b=zi.bub(sz,TA[j],x,y,hx_ if new else x,hy if new else y+2);L.alpha_composite(zi.pop(b,int((t-TT[j])*24),hx_,hy) if new and not quan else b)
    return L
def suipian(L,u,cj,n=230,box=None,g=150,seed=8):
    """一张气泡图碎成片飞出去。cj 撞的那一点；u 撞了几秒"""
    w,h=L.size;A=np.array(L);ys,xs=np.nonzero(A[...,3]);R=np.random.default_rng(seed);a0,a1,b0,b1=xs.min(),xs.max(),ys.min(),ys.max();pt=np.stack([a0+R.random(n)*(a1-a0),b0+R.random(n)*(b1-b0)],1);yy,xx=np.mgrid[0:h,0:w];bd=np.full((h,w),1e9);id_=np.zeros((h,w),int)
    for i,(a,b) in enumerate(pt):d=(xx-a)**2+(yy-b)**2;m=d<bd;bd[m]=d[m];id_[m]=i
    O=Image.new('RGBA',(w,h));k=1-np.exp(-u*3.2)
    for i,(a,b) in enumerate(pt):
        m=(id_==i)&(A[...,3]>0);v=150+R.random()*150;e1,e2,e3=R.normal(),R.normal(),R.normal()
        if m.sum()<6:continue
        ys,xs=np.nonzero(m);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;S=A[y0:y1,x0:x1].copy();S[~m[y0:y1,x0:x1]]=0
        dx,dy=a-cj[0],b-cj[1];r=np.hypot(dx,dy)+1;v=v*(160/(r+70))*(g/150);px=int(x0+dx/r*v*k+e1*7*k);py=int(y0+(dy/r*v+e2*26*g/150)*k+(150+g)*.75*u*u)
        G=Image.fromarray(S).rotate(e3*150*k,0,True)
        if px<w and py<h and px+G.width>0 and py+G.height>0:
            q=(max(0,-px),max(0,-py));O.alpha_composite(G,(max(0,px),max(0,py)),q)
    return O
def sui(im,t,P,zi,T=10.2):
    sz=(640,360);u=t-T
    if u<0:im.alpha_composite(zhan(sz,P,zi,99,True).resize(im.size,0));return im
    if u>2.2:return im
    jx,jy=P(1984,1158,197);im.alpha_composite(suipian(zhan(sz,P,zi,99,True),u,(jx-20,jy+5)).resize(im.size,0));D=ImageDraw.Draw(im);R=np.random.default_rng(8)
    if u<.5:
        for i in range(26):                                                       # 撞开的那一下：白道子
            an=-1.5+2.0*R.random();r0=(70+R.random()*50+u*260);r1=r0+(30+R.random()*70)*(1-u*2);cx,cy=(jx+46)*3,(jy-30)*3
            for s in np.arange(r0,r1,3):X0,Y0=int((cx+np.cos(an)*s*1.5)//3*3),int((cy+np.sin(an)*s)//3*3);D.rectangle((X0,Y0,X0+5,Y0+5),(255,250,236,255))
    return im
def piao(im,t,P,zi):
    """镜头 2：车开走，她那句话飘回他脚边，碎了"""
    u=t-5.5
    if u<0:return im
    sz=(960,540);x0,y0=P(24,338,58);x1,y1=P(-96,282,6);k=ss(0,1.7,u);x=x0+108+(x1+6-x0-108)*k;y=y0-50+(y1+8-y0+50)*k-np.sin(k*3.14)*34+np.sin(u*5)*3
    L=zi.bub(sz,'我们不是一个世界的人',x,y,x,y+2);im.alpha_composite((L if u<1.75 else suipian(L,u-1.75,(x,y+14),60,g=60)).resize(im.size,0)) if u<2.9 else None
    return im
def g7(t):g=g5(t);g.update(focus=(.52,.27),blur=5.,em=.5);return g
TB=(862,1370)                                                                     # 楼上这几个镜头机位全一样，接得上
JA=lambda P:(lambda t:P(1700+207+77*min(1,max(0,(t-8.7)/1.35)),1180-20-2*min(1,max(0,(t-8.7)/1.35)),197))
HE=lambda P:P(1984,1158,197)
TAP=lambda P,x=0:P(2032+x,1120,197)
def hua_(at,L,dx,dy=-30):return [dict(s=s,t=(a,b),at=at,dx=dx,dy=dy-(19*s.count(chr(10))//2),**k) for s,a,b,*r in L for k in [r[0] if r else {}]]
def z5b(P):
    return hua_(TAP(P),[('我们不合适',.5,2.1),('江澈，我们分手吧',2.1,5.5),('昨晚我在赵峥那里',5.5,7.3),('既然你都看见了，\n我也没必要再瞒',7.3,9.9),('我们好聚好散',9.9,12.9),('你非要说得这么难听吗？',15.9,19.9)],64)+hua_(HE(P),[('你再说一遍？',3.7,5.9),('所以，我们还没分手，\n你就跟他在一起了？',13.0,16.2),('你做得，我说不得？',17.9,99)],-66)
SHOTS['5b_对话']=dict(place='dorm',cam=TB,w=640,h=360,sec=19.9,guang=g7,zi=z5b)
SHOTS['5c_气泡堆']=dict(place='dorm',cam=TB,w=640,h=360,sec=14.4,guang=g7,zi=lambda P:[],hou=lambda im,t,P,zi:(im.alpha_composite(zhan((640,360),P,zi,t).resize(im.size,0)),im)[1])
def hui(im,t,P,zi):
    """出局：那堆话还压在头上，颜色褪下去，只剩他"""
    im.alpha_composite(zhan((640,360),P,zi,99,True).resize(im.size,0));k=ss(0,.8,t);a=np.array(im.convert('RGB')).astype(np.float32);x,y=P(1907,1160,175);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];m=np.clip(1.35-np.hypot(xx-x*3,(yy-y*3)*1.1)/430,0,1)[...,None];g=a.mean(2,keepdims=True)
    return Image.fromarray(np.clip(a*(1-k)+k*((a*m+g*(1-m))*(.34+.66*m)),0,255).astype(np.uint8)).convert('RGBA')
SHOTS['6c_出局']=dict(place='dorm',cam=TB,w=640,h=360,sec=3.3,guang=g7,zi=lambda P:[],hou=hui,tui=(1.,1.25,1907,1160,170))
YEL={'c':(255,214,74,255)}
def z7(P):return hua_(JA(P),[('你想过好日子，可以',.5,2.4),('你可以先跟我分手，\n再去坐他的车，\n住他的房，花他的钱',2.4,6.2),('可你一边让我给你\n复习、占座、送饭',6.2,8.7),('一边跟他开房',8.7,10.2)],-66)+hua_(HE(P),[('林薇，出轨就是出轨',10.2,12.6,YEL),('别把自己说得那么干净',12.6,99)],-50)
SHOTS['7_撞碎气泡']=dict(place='dorm',cam=TB,w=640,h=360,sec=14.6,guang=g7,zi=z7,hou=lambda im,t,P,zi:sui(im,t,P,zi))
def z7a(P):return hua_(TAP(P,8),[('随你怎么说',.4,2.0),('反正我不可能再把一辈子\n押在一个F级身上',2.0,5.6),('你别后悔',9.6,11.6)],64)+hua_(HE(P),[('那就别押',5.0,6.5),('你的东西还你',6.5,8.1),('以后别找我',8.1,10.0),('放心，我只后悔\n没早点看清你',11.4,15.2)],-60)
def reng(d,t,P):
    """他扔出来的挂件：画一道弧，落在她脚边弹一下，就一直躺在那儿"""
    u=(t-5.95)/.5
    if u<0:return
    v=max(0,u-1);k=min(1,u);h=170-27*k+np.sin(k*3.14)*26+(np.sin(min(1,v*2)*3.14)*7 if v else 0);a=1992+34*k+5*min(1,v*2);b=1152-16*k+4*min(1,v*2);x,y=map(int,P(a,b,h));H=d['z'].shape
    for X,Y,c in((0,-4,(240,214,130)),(-1,-3,(240,214,130)),(1,-3,(240,214,130)),(0,-2,(190,150,70)),(-2,-1,(226,70,84)),(-1,-1,(250,110,120)),(1,-1,(226,70,84)),(2,-1,(226,70,84)),(-2,0,(226,70,84)),(-1,0,(226,70,84)),(0,0,(226,70,84)),(1,0,(190,40,60)),(2,0,(190,40,60)),(-1,1,(200,50,66)),(0,1,(190,40,60)),(1,1,(170,30,50)),(0,2,(150,26,44))):s_=np.s_[y+Y*2:y+Y*2+2,x+X*2:x+X*2+2];d['c'][s_]=c;d['z'][s_]=int(h)+4
SHOTS['7a_转身出门']=dict(place='dorm',cam=TB,w=640,h=360,sec=17.2,guang=g7,zi=z7a,qian=reng,tui=(1.,1.14,2010,1140,175))
def xiao(d,t,P):
    """他抬头冲楼上笑，眼镜闪一下"""
    if t<.5:return
    x,y=map(int,P(1962,1258,3));k=ss(1.0,1.15,t)*(1-ss(1.3,1.5,t))
    for q in range(-2,4):d['c'][y-34-(q in(-2,3))-(q==3),x+q]=(120,40,44)
    if k>.1:
        for q in range(-5,6):
            if abs(q)<=6*k:d['c'][y-42+q,x+5]=(255,255,250);d['m'][y-42+q,x+5]=1;d['c'][y-42,x+5+q]=(255,255,250);d['m'][y-42,x+5+q]=1
SHOTS['7b_扑进怀里']=dict(place='dorm',cam=(740,1548),w=640,h=360,sec=4.9,guang=lambda t:dict(g5(t),focus=(.52,.30),blur=4.),zi=lambda P:[],tui=(1.,1.08,1962,1250,60))
SHOTS['7b2_抬头笑']=dict(place='dorm',cam=(704,1556),w=480,h=270,sec=4.3,guang=lambda t:dict(g5(t),focus=(.5,.34),blur=3.5),qian=xiao,zi=lambda P:[],tui=(1.,1.35,1962,1258,44))
# 尾气：一团团圆的，从车屁股后面一直拱到楼上他脸上
def yan(d,t,P):
    H,W=d['z'].shape;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);R=np.random.default_rng(5);t=t-1.9;x0,y0=P(1917+62*max(0,t),1284,12);x1,y1=P(1962,1168,188);fx,fy=P(1962,1168,143);ren=(d['z']>149)&(np.abs(xx-fx)<15)&(yy<fy+1)&(yy>fy-66);C0=d['c'].copy();Z0=d['z'].copy();M0=d['m'].copy()
    ps=[]
    for i in range(95):
        q=(i/94)**.85;s=min(1,max(0,(t-.35-q*.85)/.3))
        if s<=0:continue
        w=np.sin(q*5.2+.4)*26*(1-q*.6);ps.append((x0+(x1-x0)*q-w+R.normal()*(7+q*13),y0+(y1-y0)*q**.8+R.normal()*(3+q*7),(5+q*12+R.random()*5)*s,R.random()))
    for X,Y in((-25,-3),(-17,9),(22,-8),(27,6),(14,15)):                             # 糊到脸边上
        s=min(1,max(0,(t-1.15)/.3));ps.append((x1+X,y1+Y,(8+(X*X)%5)*s,.5)) if s else None
    for dr in(2,0):                                                                # 先一圈深边，再一团一团亮的
        for qx,qy,r,k in ps:
            rr=r+dr;b=(xx-qx)**2+(yy-qy)**2;m=b<rr*rr
            if dr:c=np.broadcast_to(np.array((86,78,92)),(H,W,3))
            else:
                l=((qx-xx)*.45+(qy-yy)*.9)/max(r,1);c=np.array([(150,140,150),(186,176,180),(216,207,204),(240,232,222)])[np.clip(np.floor(l*2+1.9+k*.5),0,3).astype(int)]
            d['c'][m]=c[m];d['m'][m]=0;d['z'][m]=int(np.clip(y0+30-qy,3,400))
    d['c'][ren]=C0[ren];d['z'][ren]=Z0[ren];d['m'][ren]=M0[ren]                        # 他站在烟前面
    if t>1.3:                                                                      # 脸上、衣服上几道灰印
        for X,Y,w,h in((-8,-37,5,2),(-7,-35,3,1),(5,-36,4,2),(-3,-47,6,1),(2,-26,5,2),(-6,-20,4,3)):q=(np.abs(xx-fx-X-w/2)<=w/2)&(np.abs(yy-fy-Y-h/2)<=h/2)&ren;d['c'][q]=(d['c'][q]*.3+np.array((96,88,94))*.7).astype(np.uint8)
        for qx,qy,r_ in((-13,-14,7),(12,-9,8),(-17,-60,8)):                         # 前面再飘两小团
            m=(xx-fx-qx)**2+(yy-fy-qy)**2<r_*r_;l=(yy-fy-qy)/r_;c=np.where((l<0)[...,None],np.array((236,228,220)),np.array((186,176,180)));d['c'][m]=c[m];d['z'][m]=200
def ding(im,t,P,zi):
    """定住：颜色褪掉一半，四边压黑"""
    k=ss(3.95,4.05,t)
    if k<=0:return im
    a=np.array(im.convert('RGB')).astype(np.float32);g=a.mean(2,keepdims=True);a=a*(1-.62*k)+g*np.array([1.06,1.,.90])*.62*k;return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
SHOTS['7c_尾气喷脸']=dict(place='dorm',cam=(800,1519),w=640,h=360,sec=6.6,ding=4.,guang=lambda t:dict(g5(t),focus=(.48,.34),blur=4.),qian=yan,zi=lambda P:[dict(k='card',s='第一集 完',t=(5.0,99),at=P(1962,1168,60),dx=40,dy=70)],hou=ding,tui=(1.,1.,1960,1168,170))

# ---------- 镜头 2 到 3 的过渡：接着镜头 2 最后一格往上升，叶子黄了又绿，天突然黑
def g2b(t):
    k=ss(2.5,3.0,t);g=g2(t);mix=lambda a,b:tuple(np.array(a)*(1-k)+np.array(b)*k);a=.66+.5*np.sin(t*2.2)*(1-k);g.update(sun=(-.50,a,.56),sunc=mix(g['sunc'],(.16,.12,.25)),sky=mix(g['sky'],(.14,.12,.25)),blur=5.+4*ss(0,3,t),focus=(.56-.06*ss(0,3,t),.24),leaf=.62*(1-k),em=.6+.3*k);return g
SHOTS['2b_过渡']=dict(cheng='wai',place='men',niao=1,cam=(-250,165),w=1920,h=1080,sec=4.3,guang=g2b,zi=lambda P:[],qian=lambda d,t,P:jijie(d,1-ss(.9,1.9,t)),tui=(2.,1.,40,290,0))
# ---------- 黑屏，飞快倒放，停在宿舍楼下：用前面渲好的帧拼
def daofang(D,FPS,F):
    o=D/'zhen/4b_倒放';o.mkdir(parents=True,exist_ok=True);X=[D/'zhen'/k/f'{f:04d}.jpg' for k in('1_礼堂觉醒','2_她上豪车','2b_过渡','3_怪人降临','4_他站出来') for f in range(round(F.SHOTS[k]['sec']*FPS))][::-1];N=round(F.SHOTS['4b_倒放']['sec']*FPS);R=np.random.default_rng(2);B=9
    for f in range(N):
        if f<B:Image.new('RGB',(1920,1080),(6,5,12)).save(o/f'{f:04d}.jpg');continue
        u=(f-B)/(N-B);a=np.array(Image.open(X[int(min(.999,u**1.0)*(len(X)-1))]).convert('RGB')).astype(np.float32)
        for q in range(7):
            y=int((R.random()*1080+f*67)%1040);h=int(8+R.random()*46);a[y:y+h]=np.roll(a[y:y+h],int(R.normal()*90),1)
        a[...,0]=np.roll(a[...,0],8,1);a[...,2]=np.roll(a[...,2],-8,1);a[::6]*=.72;a[1::6]*=.72;a=a*.92+10
        for q in range(2):
            for x in range(34):X0=96+q*44+x;a[96+34-x-1:96+34+x+1,X0:X0+1]=(255,250,236)
        Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(o/f'{f:04d}.jpg',quality=94)
SHOTS['4b_倒放']=dict(w=1920,h=1080,sec=1.75,pin=daofang)
SHUNXU=['1_礼堂觉醒','2_她上豪车','2b_过渡','3_怪人降临','4_他站出来','4b_倒放','5_楼下分手','5b_对话','5c_气泡堆','6_项链','6b_围巾盒','6c_出局','7_撞碎气泡','7a_转身出门','7b_扑进怀里','7b2_抬头笑','7c_尾气喷脸']

# ================= 加强版：近景半身像、光跟着情绪走、重音、气泡分轻重 =================
@functools.lru_cache(None)
def LIAN(n):
    D=pathlib.Path(__file__).resolve().parent/'lian';return Image.open(D/f'{n}.png').convert('RGBA')
LENG,NUAN=(.80,.80,1.10),(1.16,.98,.80)                                            # 他站冷处，她站暖处
def gx(t,k=0.,**o):
    """傍晚的屋子。k 0 夕阳还在，1 几乎全黑"""
    g=dict(sun=(.30,.80,.34),sunc=(2.7*(1-.93*k),1.22*(1-.93*k),.50*(1-.90*k)),sky=(.17-.09*k,.20-.10*k,.44-.17*k),soft=.045,leaf=.45,ex=1.,focus=(.40,.26),blur=5.,vig=.55+.25*k,sat=.95,em=.55-.2*k,li=[[2010,1070,190,1.3*(1-k),.72*(1-k),.28*(1-k),130,14]]);g.update(o);return g
def zhendong(im,t,T,d=18,f=.16):
    """震屏：T 里每个重音震一下"""
    a=sum(np.exp(-(t-q)/f)*(t>=q)*(t<q+.6) for q in T)*d
    if a<.8:return im
    n=int(t*24);R=np.random.default_rng(n);dx,dy=(R.random(2)*2-1)*a;dy=dy*1.2;dx,dy=int(dx//3*3),int(dy//3*3);return im.transform(im.size,Image.AFFINE,(1,0,dx,0,1,dy),0,fillcolor=(10,8,18,255)) if 0 else Image.fromarray(cv2.copyMakeBorder(np.array(im),60,60,60,60,cv2.BORDER_REPLICATE)[60+dy:60+dy+im.height,60+dx:60+dx+im.width])
def shan(im,t,T,l=.13,c=(255,250,238)):
    """闪白"""
    a=max([max(0,1-(t-q)/l)*(t>=q) for q in T]+[0])
    return Image.blend(im,Image.new('RGBA',im.size,(*c,255)),min(.92,a)) if a>.02 else im
def daqi(im,zi,s,cx,cy,px,t,tx=None,ty=None,c=(255,250,236,255),dou=0.):
    """大气泡：px 一个字点占几个屏幕像素。砸下来：大 → 小 → 正常。cx cy 屏幕像素"""
    if t<0:return im
    sz=(1920//px+1,1080//px+1);n=int(t*24);R=np.random.default_rng(n//2+len(s));j=(R.random(2)*2-1)*dou if dou else (0,0);x,y=(cx+j[0])/px,(cy+j[1])/px
    b=zi.bub(sz,s,x,y,x if tx is None else tx/px,y+2 if ty is None else ty/px,c)
    k=(1.55,1.22,.95)[n] if n<3 else 1
    if k!=1:b=b.transform(b.size,Image.AFFINE,(1/k,0,x-x/k,0,1/k,y-y/k),0)
    im.alpha_composite(b.resize((sz[0]*px,sz[1]*px),0).crop((0,0,1920,1080)));return im
def banshen(im,n,t,bian,px=7,tint=(1,1,1),kai=0.,xs=0.,dy=0,jin=1.06,sec=2.,hu=7):
    """近景：背景虚掉、压暗，半身像贴在 bian（左/右）。kai 进场时从侧面滑多少，xs 离边多远（像素）"""
    a=np.array(im.convert('RGB'));a=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(960,540),interpolation=cv2.INTER_AREA),(0,0),hu),(1920,1080)).astype(np.float32)*np.array(tint)*.74
    P_=LIAN(n);w,h=P_.size;e=np.exp(-t/.07);br=round(np.sin(t*2.3)*.6);ox=int((xs-kai*e)//px*px) if bian=='左' else int((1920-xs-w*px+kai*e)//px*px);oy=1080-h*px+px*2+br*px+dy
    A=np.array(P_.resize((w*px,h*px),0)).astype(np.float32);C=A[...,:3]*np.array(tint);al=A[...,3:]/255
    # 脚下投一层虚影，人就不像贴上去的
    sh=np.zeros((1080,1920),np.float32);x0,y0=max(0,ox),max(0,oy);x1,y1=min(1920,ox+w*px),min(1080,oy+h*px);S=np.s_[y0-oy:y1-oy,x0-ox:x1-ox];sh[y0:y1,x0:x1]=al[S][...,0];sh=cv2.GaussianBlur(sh,(0,0),38);a*=(1-.45*np.roll(sh,-30 if bian=='左' else 30,1))[...,None]
    a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-al[S])+C[S]*al[S];u,v=np.meshgrid(np.linspace(-1,1,1920),np.linspace(-1,1,1080));a*=(1-.38*np.clip(u*u*.7+v*v*.5,0,1)**1.3)[...,None]
    z=1+(jin-1)*ss(0,sec,t);cx=ox+w*px*.5;a=cv2.warpAffine(np.clip(a,0,255).astype(np.uint8),np.float32([[z,0,cx*(1-z)],[0,z,520*(1-z)]]),(1920,1080),borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(a).convert('RGBA')
def chongji(im,t,cx,cy,c=(255,214,74),c2=(255,250,236)):
    """冲击线：从外往里扎的像素尖条"""
    L=Image.new('RGBA',(320,180));D=ImageDraw.Draw(L);R=np.random.default_rng(int(t*12)+5);x,y=cx/6,cy/6
    for i in range(74):
        an=i/74*6.283+R.random()*.06;r0=(66+R.random()*44)*(1.5 if abs(np.sin(an))<.35 else 1);w=.010+R.random()*.022;q=lambda a,r:(x+np.cos(a)*r,y+np.sin(a)*r*.72)
        D.polygon([q(an,r0),q(an-w,420),q(an+w,420)],(*(c if i%3 else c2),235))
    im.alpha_composite(L.resize((1920,1080),0));return im
S3=lambda **k:dict(dict(place='dorm',w=640,h=360,zi=lambda P:[]),**k)
HONG=[(255,250,236,255),(255,243,226,255),(255,232,214,255),(255,220,200,255),(255,206,188,255),(255,190,174,255),(255,172,158,255),(255,150,138,255)]
SHOTS['x1_好聚好散']=S3(w=320,h=180,cam=(930,1392),sec=1.9,guang=lambda t:gx(t),hou=lambda im,t,P,zi:daqi(banshen(im,'lin0',t,'右',7,NUAN,420,150,sec=1.9),zi,'我们好聚好散',560,430,7,t-.25,1010,520))
SHOTS['x2_停两秒']=S3(w=320,h=180,cam=(800,1392),sec=2.1,guang=lambda t:gx(t,.25+.35*ss(0,2,t)),hou=lambda im,t,P,zi:banshen(im,'jiang0',t,'左',7,tuple(np.array((1,1,1))*(1-ss(.1,1.4,t))+np.array(LENG)*.92*ss(.1,1.4,t)),0,420,jin=1.16,sec=2.1))
def h3(im,t,P,zi):
    im=banshen(im,'jiang1',t,'左',7,LENG,0,150,jin=1.05,sec=3.);im=daqi(im,zi,'所以，我们还没分手，',1310,330,6,t-.2,880,470);im=daqi(im,zi,'你就跟他在一起了？',1345,640,7,t-1.45,900,560,(255,226,120,255));return zhendong(im,t,[1.45],16)
SHOTS['x3_质问']=S3(w=320,h=180,cam=(800,1392),sec=3.1,guang=lambda t:gx(t,.5),hou=h3)
SHOTS['x4_嘴硬']=S3(w=320,h=180,cam=(930,1392),sec=1.7,guang=lambda t:gx(t,.15),hou=lambda im,t,P,zi:daqi(banshen(im,'lin1',t,'右',7,NUAN,300,130,sec=1.7),zi,'你非要说得这么难听吗？',590,380,6,t-.15,980,470))
SHOTS['x5_说不得']=S3(w=320,h=180,cam=(800,1392),sec=1.8,guang=lambda t:gx(t,.6),hou=lambda im,t,P,zi:zhendong(daqi(banshen(im,'jiang1',t,'左',10,LENG,0,-60,dy=560,jin=1.06,sec=1.8),zi,'你做得，我说不得？',1390,400,7,t-.2,1000,480),t,[.2],12))
# 八句话从四面砸过来：越来越大、越来越红、越来越快
TX8=[.3,1.25,2.1,2.9,3.6,4.3,4.9,5.4];WEI=[(1180,530,4),(1360,405,4),(1290,280,4),(1150,650,5),(1430,770,4),(1290,1010,5),(640,140,5),(530,885,5)]
def wei(zi,t,dou=0.):
    L=Image.new('RGBA',(1920,1080))
    for j,(x,y,p) in enumerate(WEI):daqi(L,zi,TA[j],x,y,p,t-TX8[j],c=HONG[j],dou=dou)
    return L
def h6(im,t,P,zi):
    im.alpha_composite(wei(zi,t,7*ss(5.4,6.4,t)*(t<6.5)));return zhendong(im,t,TX8[3:],13)
def g6(t):
    k=ss(.3,5.6,t);return gx(t,k,li=[[1907,1172,230,.55*k,.75*k,1.5*k,95,10]],focus=(.42,.22),blur=6.)
SHOTS['x6_围攻']=S3(cam=TB,sec=7.1,guang=g6,hou=h6,tui=(lambda t:1+.5*ss(.2,6.4,t),0,1907,1160,170))
def h7(im,t,P,zi):
    im=banshen(im,'jiang2',t,'左',8,(1.12,1.0,.86),260,60,jin=1.10,sec=.5,hu=14);a=np.array(im)
    F=chongji(Image.new('RGBA',im.size,(0,0,0,0)),t,760,520);P_=LIAN('jiang2');im=Image.alpha_composite(im,F)
    im=banshen_qian(im,'jiang2',t,8,60);im=daqi(im,zi,'林薇，出轨就是出轨',1010,800,11,t-.1,760,560,(255,214,74,255),dou=5*(t>.25));return shan(zhendong(im,t,[.1],42,.2),t,[0,.1],.1)
def banshen_qian(im,n,t,px,xs):
    """冲击线画完再把人盖回最上面"""
    P_=LIAN(n);w,h=P_.size;e=np.exp(-t/.07);br=round(np.sin(t*2.3)*.6);ox=int((xs-260*e)//px*px);oy=1080-h*px+px*2+br*px;z=1+.10*ss(0,.5,t);cx=ox+w*px*.5;A=np.array(P_.resize((w*px,h*px),0));A[...,:3]=np.clip(A[...,:3]*np.array((1.12,1.0,.86)),0,255);L=np.zeros((1080,1920,4),np.uint8);x0,y0=max(0,ox),max(0,oy);x1,y1=min(1920,ox+w*px),min(1080,oy+h*px);L[y0:y1,x0:x1]=A[y0-oy:y1-oy,x0-ox:x1-ox]
    L=cv2.warpAffine(L,np.float32([[z,0,cx*(1-z)],[0,z,520*(1-z)]]),(1920,1080),flags=0);im.alpha_composite(Image.fromarray(L));return im
SHOTS['x7_出轨就是出轨']=S3(w=320,h=180,cam=(800,1392),sec=1.6,guang=lambda t:gx(t,.1),hou=h7)
def g8(t):
    k=np.exp(-t*2.6);return gx(t,.55*(1-ss(0,.7,t)),sunc=(2.0+2.2*k,1.25+1.5*k,.62+.8*k),li=[[1984,1150,205,9*k,6.4*k,2.6*k,420,20],[2010,1070,190,1.3,.72,.28,130,14]],ex=1.+.35*k)
def h8(im,t,P,zi):
    if t<1.9:u=max(0,t-.28)*.72;L=wei(zi,99).resize((640,360),0);im.alpha_composite((suipian(L,u,(225,190),260) if t>.28 else L).resize(im.size,0))
    if .28<t<.52:im=chongji(im,t,680,560)
    return shan(zhendong(im,t,[.28],34,.2),t,[.28],.16)
SHOTS['x8_全碎']=S3(cam=TB,sec=2.1,guang=g8,hou=h8,tui=(lambda t:1.5-.5*ss(.15,.7,t),0,1907,1160,170))
def h9(im,t,P,zi):
    im=banshen(im,'lin2',t,'右',7,(1.06,1.0,.94),0,360,jin=1.10,sec=1.3)
    L=Image.new('RGBA',(320,180));D=ImageDraw.Draw(L);R=np.random.default_rng(3)
    for i in range(20):
        x,y=R.random()*340-20+t*(R.random()*24+10),R.random()*190-40+t*(36+R.random()*46);s=3+R.random()*8;a=R.random()*6+t*(R.random()*5-2);q=[(x+np.cos(a+j*2.1+R.random()*.4)*s,y+np.sin(a+j*2.1)*s) for j in range(3)];D.polygon([(u+1,v+1) for u,v in q],(33,29,49,255));D.polygon(q,HONG[int(R.random()*8)])
    im.alpha_composite(L.resize((1920,1080),0));return zhendong(im,t,[0],10)
SHOTS['x9_她慌了']=S3(w=320,h=180,cam=(930,1392),sec=1.4,guang=lambda t:gx(t,0),hou=h9)
QIANG=['x1_好聚好散','x2_停两秒','x3_质问','x4_嘴硬','x5_说不得','x6_围攻','x7_出轨就是出轨','x8_全碎','x9_她慌了']

# ######################## 第一集正片：每个镜头钉在旁白的字上 ########################
BASE=3.35;KAI=2.37                                                                # 金锁从场景第几秒亮、亮后几秒弹开
LEAD,TZ,GAP=.30,108.20,.55                                                        # 片头空多少；「林薇」前面静多久
TING=[]                                                                           # 正片镜头表
def GG(n):return n+LEAD+(GAP if n>=TZ else 0)                                    # 录音里的第 n 秒 → 片子里第几秒
def zheng(nm,a,b,**k):
    """a b 是录音的秒。k 里的 T(n) 把录音的秒换成这个镜头里的秒"""
    f0=round(GG(a)*24) if a>0 else 0;f1=round(GG(b)*24) if b<TZ or b>TZ+.01 else round((TZ+LEAD+GAP)*24);T=lambda n:(round(GG(n)*24)-f0)/24
    S=k.pop('f')(T,(f1-f0)/24);S.update(k);S['sec']=(f1-f0)/24;SHOTS[nm]=S;TING.append(nm)
def jin(jing,cam,g,h,cheng='',place='dorm',**k):
    """近景镜头：320×180 的虚背景 + 半身像"""
    d=dict(place=place,cam=cam,w=320,h=180,jing=jing,niao=0,zi=lambda P:[],guang=g,hou=h)
    if cheng:d['cheng']=cheng
    d.update(k);return d
WU=(800,1392);WUL=(930,1392);JIE=(700,1580)
def Hb(*L):
    """按顺序一层层做：每个是 im→im 的函数（收 im,t,zi）"""
    def h(im,t,P,zi):
        for q in L:im=q(im,t,zi) or im
        return im
    return h
R_=lambda n,bian,px,tint,xs=0,dy=0,jin=1.06,sec=3.,kai=0.,hu=7:lambda im,t,zi:banshen(im,n,t,bian,px,tint,kai,xs,dy,jin,sec,hu)
Q_=lambda s,cx,cy,px,t0,tx=None,ty=None,c=(255,250,236,255),dou=0.:lambda im,t,zi:daqi(im,zi,s,cx,cy,px,t-t0,tx,ty,c,dou)
Z_=lambda T,d=14,f=.16:lambda im,t,zi:zhendong(im,t,T,d,f)
S_=lambda T,l=.13,c=(255,250,238):lambda im,t,zi:shan(im,t,T,l,c)
BAI=(1,1,1);HUANG=(255,226,120,255);JINH=(255,214,74,255)
# ---- A 觉醒
def gA(t,an=0.,ju=0.):
    g=g1(t);g['sunc']=tuple(c*(1-an) for c in g['sunc']);g['sky']=tuple(c*(1-.6*an) for c in g['sky']);g['li']=[[*q[:3],*(c*(1-.7*an) for c in q[3:6]),*q[6:]] if i else q for i,q in enumerate(g['li'])]
    if ju:g['li'].append([271,94,120,1.1*ju,1.2*ju,1.6*ju,75,8])
    return g
LIT=dict(place='hall',niao=0,cam=(60,168),w=960,h=540);HALLJ=dict(place='hall',cam=(120,112))
zheng('A1_上台',0,3.2,f=lambda T,s:dict(LIT,jing='1',guang=lambda t:gA(t,.15),zi=lambda P:[],tui=(lambda t:1.05+.45*ss(.2,3.4,t),0,271,94,60)))
def lizi(im,t,c,n=70,bei=1.,seed=3):
    """往上飘的光点"""
    L=Image.new('RGBA',(320,180));D=ImageDraw.Draw(L);R=np.random.default_rng(seed)
    for i in range(n):
        x,v,p,s=R.random()*330-5,22+R.random()*60*bei,R.random()*200,int(R.random()*3);y=185-((p+t*v)%200);x+=np.sin(t*2+p)*4;D.rectangle((x,y,x+(s>1),y+s),(*c[i%len(c)],255))
    im.alpha_composite(L.resize((1920,1080),0));return im
zheng('A2_白光',3.2,5.0,f=lambda T,s:jin('k',(177,120),lambda t:gA(3.3+t,.35),Hb(R_('jiang3','左',8,(1.05,1.08,1.14),120,70,1.10,s),lambda im,t,zi:lizi(im,t,[(255,255,255),(190,225,255)],60),S_([.28],.45),Z_([.28],12)),place='hall'))
zheng('A3_F级开锁',5.0,6.75,f=lambda T,s:dict(LIT,jing='1',tt=lambda t:5.+t,guang=lambda t:gA(5.+t,.3),zi=lambda P:[dict(k='card',s='【F级：开锁】',t=(T(5.98),99),at=P(271,94,89),dx=2,dy=-30)],hou=lambda im,t,P,zi:zhendong(im,t,[T(5.98)],12),tui=(lambda t:1.55+.18*ss(0,1.8,t),0,271,94,70)))
def zA(P,T):
    h=lambda r,k:P(22+k*34+(66 if k>6 else 0),212+r*46,49);return [dict(k='card',s='【F级：开锁】',t=(-1,99),at=P(271,94,89),dx=2,dy=-46),dict(s='开锁？我没看错吧？',t=(.25,99),at=h(0,3),dx=-90,dy=-88),dict(s='还是全班唯一的F级',t=(.72,99),at=h(1,5),dx=6,dy=-70)]
zheng('A4_炸了',6.75,8.04,f=lambda T,s:dict(LIT,jing='1',tt=lambda t:7.7+t*1.9,guang=lambda t:gA(8,.1),zi=lambda P:zA(P,T),hou=lambda im,t,P,zi:zhendong(im,t,[.05],16),tui=(lambda t:1.73-.65*ss(0,.4,t),0,271,94,60)))
TA_=(.94,.95,1.06);gT=lambda t:gA(8,.25)
zheng('A5_寸头',8.04,10.6,f=lambda T,s:jin('k',(-170,190),gT,Hb(R_('tong0','左',8,TA_,40,20,1.08,s,200),Q_('年级第一觉醒了开锁？',1290,330,6,T(9.05),860,420),Z_([T(9.05)],7)),place='hall'))
zheng('A6_马尾',10.6,13.9,f=lambda T,s:jin('k',(-40,200),gT,Hb(R_('tong1','右',8,TA_,120,20,1.08,s,-200),Q_('江澈这运气，\n买彩票不得中五块？',590,400,6,T(11.65),1000,470),Z_([T(12.75)],7)),place='hall'))
zheng('A7_眼镜',13.9,18.5,f=lambda T,s:jin('k',(-250,230),gT,Hb(R_('tong2','左',8,TA_,40,20,1.12,s,200),Q_('以前装得那么厉害',1290,300,6,T(15.05),900,420),Q_('结果以后只能蹲在\n马路边配钥匙',1330,700,7,T(16.4),930,470,HUANG),Z_([T(16.4)],14)),place='hall'))
def hA8(im,t,P,zi):
    L=Image.new('RGBA',(1920,1080))
    for s,x,y,p,c in(('开锁？我没看错吧？',430,200,5,0),('年级第一觉醒了开锁？',1480,170,5,1),('还是全班唯一的F级',330,470,5,2),('江澈这运气，买彩票不得中五块？',1480,345,4,3),('以前装得那么厉害',420,740,6,4),('结果以后只能蹲在马路边配钥匙',1330,960,5,5)):daqi(L,zi,s,x,y,p,t+1-c*.03,c=HONG[c+1],dou=5)
    im.alpha_composite(L);return im
zheng('A8_喽啰',18.5,20.75,f=lambda T,s:dict(place='hall',niao=0,cam=(120,112),w=640,h=360,jing='1',tt=lambda t:9+t,guang=lambda t:gA(9,.45+.4*ss(0,2,t),1.5*ss(0,1.2,t)),zi=lambda P:[],hou=hA8,tui=(lambda t:1.1+.35*ss(0,s,t),0,271,94,62)))
# ---- B 豪车
zheng('B1_上车',20.75,23.9,f=lambda T,s:dict(cheng='wai',place='men',jing='2_',niao=0,cam=(-250,165),w=960,h=540,tt=lambda t:.3+t,guang=g2,zi=lambda P:[],qian=lambda d,t,P:jijie(d,1.),hou=Hb(Z_([2.87],9)),tui=(1.25,1.5,0,320,30)))
zheng('B2_一句话',23.9,26.9,f=lambda T,s:jin('2x',(-330,150),lambda t:dict(g2(t),ex=.95),Hb(R_('lin0','右',8,(1.06,.99,.90),150,110,1.08,s),Q_('我们不是一个世界的人',640,420,6,T(25.45),1060,500)),cheng='wai',place='men',qian=lambda d,t,P:jijie(d,1.)))
def g2c(t):
    k=ss(1.85,2.2,t);g=g2(t);mix=lambda a,b:tuple(np.array(a)*(1-k)+np.array(b)*k);g.update(sun=(-.50,.66+.5*np.sin(t*4)*(t>.95)*(1-k),.56),sunc=mix(g['sunc'],(.10,.08,.18)),sky=mix(g['sky'],(.12,.10,.23)),leaf=.62*(1-k),em=.6+.3*k,blur=5.+3*ss(.9,2.4,t));return g
def hB3(im,t,P,zi):
    x1,y1=P(-96,282,6);x1*=3;y1*=3
    if 0:return im
    return im
def piao2(im,t,P,zi):
    sz=(960,540);f=1920/960/1.;x0,y0=P(24,338,58);x1,y1=P(-96,282,6);x0,y0,x1,y1=[q/2 for q in(x0,y0,x1,y1)];k=ss(0,.62,t);x=x0+50+(x1+6-x0-50)*k;y=y0-20+(y1+10-y0+20)*k-np.sin(k*3.14)*20
    L=zi.bub(sz,'我们不是一个世界的人',x,y,x,y+2)
    if t<1.3:im.alpha_composite((L if t<.66 else suipian(L,t-.66,(x,y+14),60,g=60)).resize(im.size,0))
    return zhendong(im,t,[1.95],14,.3)
zheng('B3_一年',26.9,29.62,f=lambda T,s:dict(cheng='wai',place='men',jing='2c',niao=1,cam=(-250,165),w=1920,h=1080,guang=g2c,zi=lambda P:[],hou=piao2,qian=lambda d,t,P:jijie(d,1-ss(.95,1.5,t)),tui=(lambda t:2.05-1.05*ss(.55,2.6,t),0,40,290,0)))
# ---- C 怪人：贴着地面往上看
def tian(t,H=180,W=320):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);n=np.sin(x*.030+t*.25+2*np.sin(y*.045-t*.2))*np.sin(y*.07+x*.012+t*.35)+.5*np.sin(x*.085-t*.5+y*.05);v=np.clip(.35+.25*n+.3*(1-y/H),0,.999);B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[(y%4).astype(int),(x%4).astype(int)]/16-.5
    return np.array([(12,8,26),(22,14,44),(36,20,66),(56,28,90),(84,40,118)],np.float32)[np.clip(np.floor(v*5+B*.8),0,4).astype(int)]
@functools.lru_cache(None)
def PNG(n):return np.array(LIAN(n)).astype(np.float32)
@functools.lru_cache(None)
def DENG():
    """楼上亮着的窗，一块一块编号"""
    a=PNG('jie');m=(a[...,0]>165)&(a[...,1]>95)&(a[...,2]<150)&(a[...,3]>0);n,l,_,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);return l,np.random.default_rng(5).random(n+1)
def guai_(im,t,P,zi,T):
    """t=0 黑云压城 → 怪人站起来，灯一片片灭 → 导弹哑火砸下来"""
    H,W=180,320;a=tian(t);yy,xx=np.mgrid[0:H,0:W];G_=PNG('guai');k=ss(.35,2.1,t);dy=int(round(150*(1-k)**1.5+np.sin(t*1.7)*1));m=G_.copy()
    eye=(m[...,0]>215)&(m[...,2]>215)&(m[...,1]>120)&(yy<50)&(np.abs(xx-160)<22);op=ss(1.75,1.95,t);C=m[...,:3].copy();C[eye]=C[eye]*op+np.array((20,10,30))*(1-op)
    def tie(src,al,oy):
        y0=max(0,oy);h=H-y0
        if h<=0:return
        A=al[:h,:,None];a[y0:]=a[y0:]*(1-A)+src[:h]*A
    tie(C,(m[...,3]>0)*1.,dy)
    if op>.1 and dy<40:
        g=np.exp(-(((xx-160)/34)**2+((yy-dy-37)/15)**2))[...,None]*op*(70+20*np.sin(t*9));a+=g*np.array((1.,.45,1.))
    R=np.random.default_rng(9);huo=np.zeros((H,W),np.float32);u0=T(31.9)
    def dot(x,y,c,r=0):
        x,y=int(round(x)),int(round(y));s=np.s_[max(0,y-r):max(0,y+r+1),max(0,x-r):max(0,x+r+1)];a[s]=c
    for i in range(9):
        st=u0+R.random()*.18;u=t-st;x0=160+(i-4)*15+R.normal()*4;side=np.sign(i-4) or 1;v=150+R.random()*40
        if u<0:continue
        up=min(u,.40);top=150-v*up;x=x0+side*up*14
        fd=np.exp(-max(0,u-.4)*3.2)
        for q in np.linspace(0,up,60):
            X_,Y_=int(x0+side*q*14+np.sin(q*26+i)*(1+2*(1-fd))),int(150-v*q)
            if 0<=X_<W-1 and 0<=Y_<H-1:a[Y_:Y_+2,X_:X_+2]=a[Y_:Y_+2,X_:X_+2]*(1-.75*fd)+np.array((206,196,214))*.75*fd
        if u<.4:dot(x,top-1,(255,240,200),1);dot(x,top+2,(255,170,60),1);continue
        w=u-.4;xx_=x+side*w*16;y=top-6*w+230*w*w;an=w*9*side
        if y<138:
            for q in(-3,-2,-1,0,1,2,3):dot(xx_+np.cos(an)*q,y+np.sin(an)*q,(226,60,52) if q>1 else (232,232,240),1 if abs(q)<3 else 0)
        else:
            e=w-np.sqrt((138-top)/230);r=5+34*min(1,e/.3)
            if e<.9:huo+=np.exp(-((xx-xx_)**2+(yy-140)**2)/(r*r+30))*np.exp(-e*2.2)*1.5
            for j in range(16):
                an2=j*.8+i;rr=e*(18+R.random()*26);dot(xx_+np.cos(an2)*rr,140-abs(np.sin(an2))*rr*1.1+30*e*e,(255,210,90) if j%2 else (255,120,40),1 if e<.3 else 0)
    mie2=T(35.42)                                                                  # 二十七个人冲上去，被它一眼扫灭
    for i in range(27):
        cc=i%9-4;tx,ty=160+cc*10.5+(i//9-1)*3.5,58+i//9*17+cc*cc*.9+R.random()*4;st=T(33.02)+.02*i+R.random()*.1;u=t-st
        if u<0:continue
        k_=1-np.exp(-min(u,1.2)*3.);x=160+(tx-160)*(.55+.45*k_);y=172+(ty-172)*k_+np.sin(t*5+i)*1.2;c=[(150,220,255),(255,226,130),(190,255,190),(255,180,210)][i%4]
        if t<mie2:
            for q in range(1,16):
                kq=1-np.exp(-max(0,min(u,1.2)-q*.018)*3.);X_,Y_=160+(tx-160)*(.55+.45*kq),172+(ty-172)*kq
                if y+1<Y_<150:dot(X_,Y_,np.array(c)*(1-q/17.))
            dot(x,y,c,1);dot(x,y,(255,255,255));dot(x-2,y,c);dot(x+2,y,c);dot(x,y-2,c);dot(x,y+2,c);a+=np.exp(-((xx-x)**2+(yy-y)**2)/22.)[...,None]*np.array(c)*.38
        else:
            w=t-mie2;y+=8*w+120*w*w
            if y<150:dot(x+np.sin(i)*w*6,y,(120,108,136))
    w=t-mie2
    if 0<=w<.5:
        d_=np.hypot(xx-160,(yy-40)*1.5);a+=(np.exp(-((d_-w*560)/16)**2)*(1-w*1.6).clip(0) if hasattr(w,'clip') else np.exp(-((d_-w*560)/16)**2)*max(0,1-w*1.6))[...,None]*np.array((255,170,255))
    hb=np.clip(huo,0,1.6)[...,None];a=a*(1-np.clip(hb,0,.9))+np.array((255,150,50))*hb;a=np.where(huo[...,None]>1.05,np.array((255,236,170)),a)
    J=PNG('jie').copy();l,r_=DENG();mie=ss(.5,2.2,t)*1.05;off=(l>0)&(r_[l]<mie);J[off,:3]=J[off,:3]*.10+np.array((16,14,34))
    c=J[...,:3]*(.92-.25*k)+np.array((60,10,90))*.16*k+hb*np.array((120,55,15))*.55;A=(J[...,3]>0)[...,None]*1.;sw=int(round(np.sin(t*5)*.6));a=a*(1-A)+c*A
    o=cv2.resize(np.clip(a,0,255).astype(np.uint8),(1920,1080),interpolation=cv2.INTER_NEAREST).astype(np.float32);br=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(o-150,0,255),(480,270)),(0,0),9),(1920,1080));o+=br*.55
    z=1.02+.16*ss(0,3.6,t)+(.16+.10*ss(3.4,6.6,t) if t>=C1S else 0);o=cv2.warpAffine(np.clip(o,0,255).astype(np.uint8),np.float32([[z,0,960*(1-z)],[0,z,330*(1-z)]]),(1920,1080),borderMode=cv2.BORDER_REPLICATE);im=Image.fromarray(o).convert('RGBA');return zhendong(im,t,[.9,1.45,1.85,u0+.95,u0+1.2],16,.22)
zheng('C1_怪人',29.62,33.0,f=lambda T,s:dict(w=1920,h=1080,hua=lambda t,zi:guai_(None,t,None,zi,T).convert('RGB')))
TC1=lambda n:(round(GG(n)*24)-round(GG(29.62)*24))/24
C1S=TC1(33.0)-1e-6
zheng('C2_秒杀',33.0,36.1,f=lambda T,s:dict(w=1920,h=1080,hua=lambda t,zi:zhendong(shan(guai_(None,t+TC1(33.0),None,zi,TC1),t,[T(35.42)],.2,(255,200,255)),t,[T(35.42)],40,.25).convert('RGB')))
# ---- D 他站出来
g4b=lambda t:g4_(t)
def g4_(t):
    u=t-BASE;k=ss(0,.35,u)*.5+ss(.7,1.5,u)*.6+.9*np.exp(-max(0,u-KAI)*3)*(u>KAI);w=min(1,max(0,t/3.2))*35;a=70+w;b=40+w;k=max(0,k)*(u>0)
    return dict(sun=(-.50,.66,.56),sunc=(.10,.07,.17),sky=(.17,.15,.30),soft=.04,ex=1.12,focus=(.52,.24),blur=5.5,vig=.55,sat=.94,em=.75,li=[[a+16,b+16,36,2.3*k+.35,1.45*k+.33,.45*k+.5,230,12],[a+150,b+150,300,.55,.10,.24,520,50]])
DS=dict(cheng='cheng',place='shi',niao=0,cam=(30,62),w=640,h=360,zi=lambda P:[])
zheng('D1_站出来',36.1,39.0,f=lambda T,s:dict(DS,jing='4_',tt=lambda t:t*1.08,guang=lambda t:g4_(t*1.08),tui=(1.05,1.55,95,65,30)))
zheng('D2_开锁异能',39.0,40.0,f=lambda T,s:jin('4x',(30,62),lambda t:dict(g4_(3.3)),Hb(R_('jiang1','左',9,(.86,.86,1.12),60,160,1.12,s,260),Q_('使用开锁异能！',1330,420,9,T(39.16),980,520,JINH),Z_([T(39.16)],26),S_([T(39.16)],.12)),cheng='cheng',place='shi'))
SH=3.25
zheng('D3_锁开',40.0,42.86,f=lambda T,s:dict(DS,jing='4_',tt=lambda t:SH+t,guang=lambda t:g4_(SH+t),qian=lambda d,t,P:suo(d,SH+t,P),hou=Hb(S_([T(42.42)],.2,(255,236,170)),Z_([T(42.42)],26)),tui=(lambda t:1.15+.95*ss(.2,2.35,t)-.45*ss(2.45,2.6,t),0,105,75,26)))
KAI2=T_=None
zheng('D4_我会出手',42.86,45.8,f=lambda T,s:jin('4x',(30,62),lambda t:dict(g4_(5.9)),Hb(lambda im,t,zi:chongji(im,t,620,560,(255,196,62),(255,240,170)) if t<.3 else im,R_('jiang4','左',8,(1.08,1.02,.92),150,60,1.10,s,0,9),lambda im,t,zi:lizi(im,t,[(255,214,74),(255,244,190)],90,1.5),Q_('谁言人族无大帝？',1330,350,7,T(42.9),930,470,JINH),Q_('无所谓，我会出手',1330,680,7,T(44.48),930,560),Z_([T(42.9)],14)),cheng='cheng',place='shi'))
def dao2(D,FPS,F):
    X=[D/'zhen'/k/f'{f:04d}.jpg' for k in TING[:TING.index('E0_倒放')] for f in range(round(SHOTS[k]['sec']*FPS))][::-1];o=D/'zhen/E0_倒放';o.mkdir(parents=True,exist_ok=True);N=round(SHOTS['E0_倒放']['sec']*FPS);R=np.random.default_rng(2);B=5
    for f in range(N):
        if f<B:Image.new('RGB',(1920,1080),(6,5,12)).save(o/f'{f:04d}.jpg');continue
        u=(f-B)/(N-B);a=np.array(Image.open(X[int(min(.999,u)*(len(X)-1))]).convert('RGB')).astype(np.float32)
        for q in range(7):y=int((R.random()*1080+f*67)%1040);h=int(8+R.random()*46);a[y:y+h]=np.roll(a[y:y+h],int(R.normal()*90),1)
        a[...,0]=np.roll(a[...,0],8,1);a[...,2]=np.roll(a[...,2],-8,1);a[::6]*=.72;a[1::6]*=.72;a=a*.92+10
        for q in range(2):
            for x in range(34):X0=96+q*44+x;a[96+34-x-1:96+34+x+1,X0:X0+1]=(255,250,236)
        Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(o/f'{f:04d}.jpg',quality=94)
zheng('E0_倒放',45.8,47.05,f=lambda T,s:dict(w=1920,h=1080,pin=dao2))
# ---- E 分手
gY=lambda t:dict(gx(0,0),focus=(.36,.30),blur=4.5,leaf=.5,li=[[2050,1210,40,.9,.6,.3,110,8],[2010,1070,190,1.2,.66,.26,130,14]])      # 傍晚的校园
zheng('E1_楼下',47.05,50.3,f=lambda T,s:dict(place='dorm',jing='5_',cam=(770,1530),w=960,h=540,guang=gY,zi=lambda P:[],tui=(1.05,1.4,1990,1170,110)))
zheng('E2_按喇叭',50.3,52.9,f=lambda T,s:jin('x0',JIE,gY,Hb(R_('zhao0','右',8,(1.1,.98,.86),170,70,1.08,s,-240),Q_('嘀——',430,300,9,T(50.42),760,470,HUANG),Q_('嘀——嘀——',500,640,10,T(51.3),860,830,HUANG),Z_([T(50.42),T(51.3)],9))))
zheng('E3_分手吧',52.9,55.56,f=lambda T,s:jin('x1_',WUL,lambda t:gx(t),Hb(R_('lin0','右',7,NUAN,330,150,1.08,s),Q_('我们不合适',520,330,6,T(53.82),1020,480),Q_('江澈，我们分手吧',590,620,7,T(55.02),1020,560))))
zheng('E4_再说一遍',55.56,56.86,f=lambda T,s:jin('x3_',WU,lambda t:gx(t,.3),Hb(R_('jiang0','左',8,BAI,60,90,1.08,s),Q_('你再说一遍？',1310,400,8,T(56.0),900,520),Z_([T(56.0)],9))))
def zE5(P,T):return hua_(TAP(P),[('昨晚我在赵峥那里',T(57.5),T(58.62)),('既然你都看见了，\n我也没必要再瞒',T(58.62),99)],60)
zheng('E5_在他那里',56.86,60.86,f=lambda T,s:dict(place='dorm',jing='5b',cam=TB,w=640,h=360,guang=lambda t:gx(t,.12+.13*ss(0,4,t),li=[[2010,1070,190,1.2,.66,.26,130,14],[1984,1158,230,.10,.16,.34,90,10]]),zi=lambda P:zE5(P,T),hou=lambda im,t,P,zi:zhendong(im,t,[T(57.5)],15),tui=(lambda t:1.25+.25*ss(0,4,t),0,2008,1140,165)))
zheng('E6_好聚好散',60.86,62.0,f=lambda T,s:jin('x1_',WUL,lambda t:gx(t),Hb(R_('lin0','右',9,NUAN,240,250,1.05,s),Q_('我们好聚好散',560,430,7,.05,930,520))))
zheng('E7_停两秒',62.0,63.56,f=lambda T,s:jin('x2_',WU,lambda t:gx(t,.25+.35*ss(0,1.4,t)),lambda im,t,P,zi:banshen(im,'jiang0',t,'左',8,tuple(np.array(BAI)*(1-ss(.05,1.,t))+np.array(LENG)*.92*ss(.05,1.,t)),0,380,70,1.16,1.6)))
zheng('E8_质问',63.56,66.4,f=lambda T,s:jin('x3_',WU,lambda t:gx(t,.5),Hb(R_('jiang1','左',7,LENG,150,0,1.07,s),Q_('所以，我们还没分手，',1310,330,6,T(63.62),880,470),Q_('你就跟他在一起了？',1345,640,7,T(65.18),900,560,HUANG),Z_([T(65.18)],18))))
zheng('E9_嫌难听',66.4,67.7,f=lambda T,s:jin('x4_',WUL,lambda t:gx(t,.15),Hb(R_('lin1','右',7,NUAN,300,130,1.06,s),Q_('你非要说得\n这么难听吗？',560,400,7,.06,940,560))))
zheng('E10_说不得',67.7,70.35,f=lambda T,s:jin('x5_',WU,lambda t:gx(t,.6),Hb(R_('jiang1','左',10,LENG,-60,560,1.08,s),Q_('你做得，',1290,330,7,T(68.4),1000,470),Q_('我说不得？',1330,620,9,T(69.2),1000,560,HUANG),Z_([T(69.2)],22))))
WEI=[(1180,530,4),(1360,405,4),(1290,280,4),(1150,650,5),(1430,770,4),(1290,1010,5),(640,140,5),(530,885,5)]
def hwei(TX,dou0=99):
    def h(im,t,P,zi):im.alpha_composite(wei(zi,t,6*ss(dou0,dou0+1,t),TX));return zhendong(im,t,[q for q in TX if 0<q<90],12)
    return h
def wei(zi,t,dou=0.,TX=(-9,)*8):
    L=Image.new('RGBA',(1920,1080))
    for j,(x,y,p) in enumerate(WEI):daqi(L,zi,TA[j],x,y,p,t-TX[j],c=HONG[j],dou=dou)
    return L
def g6_(t,a,b,T):
    k=a+(b-a)*ss(0,T,t);return gx(t,k,li=[[2010,1070,190,1.3*(1-k),.72*(1-k),.28*(1-k),130,14],[1907,1172,230,.55*k,.75*k,1.5*k,95,10]],focus=(.42,.22),blur=6.)
def e11(T,s):
    A=[T(72.05),T(73.05)];return dict(place='dorm',jing='x6@'+','.join(f'{q:.2f}' for q in A),cam=TB,w=640,h=360,zi=lambda P:[],guang=lambda t:g6_(t,0,.3,s),hou=hwei(A+[99]*6),tui=(lambda t:1.05+.13*ss(0,s,t),0,1907,1160,170))
zheng('E11_来劲了',70.35,74.7,f=e11)
zheng('E12_数落',74.7,79.58,f=lambda T,s:jin('x1_',WUL,lambda t:gx(t,.3+.2*ss(0,5,t)),Hb(R_('lin1','右',8,(1.10,.92,.78),90,90,1.10,s,-240),Q_('赵峥是C级异能，\n毕业就能进英雄协会',600,330,6,T(74.8),1080,520,HONG[2]),Q_('你呢？F级开锁',600,720,9,T(77.72),1010,600,HONG[5]),Z_([T(77.72),T(78.34)],16))))
def e13(T,s):
    A=[T(79.62),T(81.5),T(83.98),T(86.4)];return dict(place='dorm',jing='x6b@'+','.join(f'{q:.2f}' for q in A),cam=TB,w=640,h=360,zi=lambda P:[],guang=lambda t:g6_(t,.42,1.,7.),hou=hwei([-9]*4+A,A[3]),tui=(lambda t:1.18+.34*ss(0,8.4,t),0,1907,1160,170))
zheng('E13_围死',79.58,88.5,f=e13)
# ---- F 项链
zheng('F1_项链',88.5,90.95,f=lambda T,s:jin('x1_',WUL,lambda t:gx(t,.35),Hb(lambda im,t,zi:banshen(im,'lin0',t,'左',16,(.98,.93,.92),0,-16,440,1.14,s),lambda im,t,zi:shan4(im,t,T(88.9),160,93),lambda im,t,zi:shan4(im,t,T(90.1),162,94))))
zheng('F2_围巾盒',90.95,95.02,f=lambda T,s:dict(SHOTS['6b_围巾盒'],jing='6b',tui=(1.,1.16,250,250,70)))
def hF3(im,t,P,zi):
    im.alpha_composite(wei(zi,99));k=ss(0,.7,t);a=np.array(im.convert('RGB')).astype(np.float32);x,y=P(1907,1160,175);yy,xx=np.mgrid[0:1080,0:1920];m=np.clip(1.35-np.hypot(xx-x*3,(yy-y*3)*1.1)/430,0,1)[...,None];g=a.mean(2,keepdims=True);return Image.fromarray(np.clip(a*(1-k)+k*((a*m+g*(1-m))*(.30+.70*m)),0,255).astype(np.uint8)).convert('RGBA')
zheng('F3_出局',95.02,97.62,f=lambda T,s:dict(place='dorm',jing='6c',cam=TB,w=640,h=360,zi=lambda P:[],guang=lambda t:g6_(t,.9,.9,1.),hou=hF3,tui=(1.45,1.7,1907,1160,172)))
# ---- G 反击
zheng('G1_可以',97.62,99.74,f=lambda T,s:jin('x3_',WU,lambda t:gx(t,.6),Hb(R_('jiang1','左',7,LENG,170,0,1.05,s),Q_('你想过好日子，可以',1330,420,7,T(98.1),880,520))))
zheng('G2_先分手',99.74,104.0,f=lambda T,s:jin('x5_',WU,lambda t:gx(t,.55),Hb(R_('jiang1','左',10,LENG,-60,560,1.10,s),Q_('你可以先跟我分手',1340,200,6,T(99.8)),Q_('再去坐他的车',1290,420,7,T(101.4)),Q_('住他的房',1230,650,8,T(102.28),c=HONG[2]),Q_('花他的钱',1270,890,9,T(103.38),c=HONG[4]),Z_([T(101.4),T(102.28),T(103.38)],9))))
zheng('G3_复习占座送饭',104.0,107.0,f=lambda T,s:jin('x1_',WUL,lambda t:gx(t,.3),Hb(R_('lin0','右',7,(1.0,.92,.90),330,150,1.08,s),Q_('可你一边让我给你',540,310,6,T(104.02),150,480),Q_('复习、占座、送饭',540,640,7,T(105.26),130,860,HUANG),Z_([T(105.26),T(106.0),T(106.62)],8))))
def hG4(im,t,P,zi,T):
    im.alpha_composite(wei(zi,99,5*(t<1.1)));im=daqi(im,zi,'一边跟他开房',560,1000,6,t-.05,620,800,(255,250,236,255)) if t<T(108.2)+9 else im;return im
zheng('G4_静',107.0,108.2,f=lambda T,s:dict(place='dorm',jing='g4',cam=TB,w=640,h=360,zi=lambda P:[],guang=lambda t:g6_(t,1.,1.,1.),hou=lambda im,t,P,zi:hG4(im,t,P,zi,T),tui=(1.5,1.56,1907,1160,170)))
def hG5(im,t,P,zi,T):
    im=banshen(im,'jiang2',t,'左',8,(1.12,1.0,.86),260,60,0,1.10,.5,14);im=chongji(im,t,760,520);im=banshen_qian(im,'jiang2',t,8,60);a=T(108.94);im=daqi(im,zi,'林薇，',1210,420,10,t-.02,900,440,JINH) if t<a else daqi(im,zi,'林薇，出轨就是出轨',1010,800,11,t-a,760,560,JINH,dou=5);return shan(zhendong(im,t,[.02,a],42,.2),t,[0,a],.1)
zheng('G5_出轨就是出轨',108.21,109.8,f=lambda T,s:jin('x7_',WU,lambda t:gx(t,.1),lambda im,t,P,zi:hG5(im,t,P,zi,T)))
def hG6(im,t,P,zi,T):
    if t<1.5:u=max(0,t-.14)*.72;L=wei(zi,99).resize((640,360),0);im.alpha_composite((suipian(L,u,(225,190),260) if t>.14 else L).resize(im.size,0))
    if .14<t<.38:im=chongji(im,t,680,560)
    im=daqi(im,zi,'别把自己说得那么干净',760,290,7,t-.45,870,540);return shan(zhendong(im,t,[.14],34,.2),t,[.14],.16)
def g8_(t):
    k=np.exp(-t*2.6);return gx(t,.55*(1-ss(0,.5,t)),sunc=(2.0+2.2*k,1.25+1.5*k,.62+.8*k),li=[[1984,1150,205,9*k,6.4*k,2.6*k,420,20],[2010,1070,190,1.3,.72,.28,130,14]],ex=1.+.35*k)
zheng('G6_全碎',109.8,111.34,f=lambda T,s:dict(place='dorm',jing='x8_',cam=TB,w=640,h=360,zi=lambda P:[],guang=g8_,hou=lambda im,t,P,zi:hG6(im,t,P,zi,T),tui=(lambda t:1.5-.42*ss(.08,.5,t),0,1907,1160,170)))
zheng('G7_随你',111.34,113.12,f=lambda T,s:jin('x9_',WUL,lambda t:gx(t,0),lambda im,t,P,zi:daqi(h9(im,t,P,zi),zi,'随你怎么说',540,430,7,t-T(112.25),1000,520)))
zheng('G8_押一辈子',113.12,116.08,f=lambda T,s:jin('x4_',WUL,lambda t:gx(t,.05),Hb(R_('lin1','右',7,NUAN,300,130,1.07,s),Q_('反正我不可能\n再把一辈子',540,320,6,T(113.16),980,470),Q_('押在一个F级身上',560,650,7,T(114.66),980,560,HONG[3]),Z_([T(115.28)],9))))
zheng('G9_别押',116.08,117.46,f=lambda T,s:jin('x3_',WU,lambda t:gx(t,.1),Hb(R_('jiang1','左',8,(1.02,.96,.94),80,90,1.08,s),Q_('那就别押',1290,430,9,T(116.6),900,540,HUANG),Z_([T(116.6)],14))))
def zG10(P,T):return hua_(HE(P),[('你的东西还你',T(117.5),T(118.55))],-58)+hua_(HE(P),[('以后别找我',T(118.55),99)],-58)
G10=lambda t:t+5.72
zheng('G10_还你',117.46,119.72,f=lambda T,s:dict(place='dorm',jing='7a',tt=G10,cam=TB,w=640,h=360,guang=lambda t:gx(t,0),qian=lambda d,t,P:reng(d,G10(t),P),zi=lambda P:zG10(P,T),hou=Hb(Z_([.75],8)),tui=(1.3,1.5,2012,1142,165)))
zheng('G11_别后悔',119.72,120.58,f=lambda T,s:jin('x4_',WUL,lambda t:gx(t,.05),Hb(R_('lin1','右',8,NUAN,150,90,1.05,s),Q_('你别后悔',560,430,8,.12,960,520))))
zheng('G12_看清你',120.58,123.5,f=lambda T,s:jin('x3_',WU,lambda t:gx(t,0),Hb(R_('jiang1','左',7,(1.06,.98,.90),170,0,1.10,s),Q_('放心，',1180,330,7,T(121.36),880,470),Q_('我只后悔没早点看清你',1350,610,6,T(121.66),900,560))))
# ---- H 赵峥
H1=lambda t:14.3+t*2.
zheng('H1_出门',123.5,124.4,f=lambda T,s:dict(place='dorm',jing='7a',tt=H1,cam=TB,w=640,h=360,guang=lambda t:gx(t,0),qian=lambda d,t,P:reng(d,H1(t),P),zi=lambda P:[],tui=(1.3,1.36,2040,1120,165)))
gJ=lambda t:dict(gY(t),focus=(.52,.30),blur=4.)
zheng('H2_扑进怀里',124.4,126.0,f=lambda T,s:dict(place='dorm',jing='h2',cam=(740,1548),w=640,h=360,guang=gJ,zi=lambda P:[],tui=(1.15,1.45,1968,1254,45)))
zheng('H3_赵峥',126.0,129.2,f=lambda T,s:jin('x0',JIE,gY,Hb(R_('zhao2','右',8,(1.08,.98,.88),180,70,1.08,s,-260),lambda im,t,zi:(im.alpha_composite(zi.card((480,270),'C级：钢筋铁骨',130,110).resize((1920,1080),0)),im)[1] if t>T(126.42) else im,Q_('赵氏安保的独子',500,800,6,T(127.78),980,640),Z_([T(126.42)],16),S_([T(126.42)],.08))))
def shanguang(im,t,T):return shan4(im,t,T,184,66)
def shan4(im,t,T,x,y):
    k=ss(T-.05,T+.1,t)*(1-ss(T+.25,T+.5,t))
    if k<.05:return im
    L=Image.new('RGBA',(320,180));D=ImageDraw.Draw(L);r=26*k
    for a,b in((1,0),(0,1)):D.line((x-a*r,y-b*r,x+a*r,y+b*r),(255,255,250,255),1)
    D.rectangle((x-1,y-1,x+1,y+1),(255,255,255,255));im.alpha_composite(L.resize((1920,1080),0));return im
zheng('H4_冲我笑',129.2,131.8,f=lambda T,s:jin('x0',JIE,gY,lambda im,t,P,zi:banshen(im,'zhao1',t,'左',9,(1.06,.98,.90),0,510,200,1.16,s)))
zheng('H5_给我看的',131.8,132.86,f=lambda T,s:jin('x3z',WU,lambda t:gx(t,.5),Hb(R_('jiang1','左',12,LENG,-130,860,1.06,s))))
# ---- I 尾气
I1=lambda t:1.9+t*1.12
zheng('I1_开走',132.86,134.62,f=lambda T,s:dict(place='dorm',jing='7c',tt=I1,cam=(800,1519),w=640,h=360,guang=lambda t:dict(gY(t),focus=(.48,.34),blur=4.),qian=lambda d,t,P:yan(d,I1(t),P),zi=lambda P:[],tui=(1.,1.05,1960,1230,90)))
def yanwu(im,t):
    R=np.random.default_rng(4);yy,xx=np.mgrid[0:180,0:320].astype(np.float32);Hh=np.full((180,320),-1.,np.float32);k=np.exp(-max(0,t-.25)*2.2);s=min(1,t/.1)
    for i in range(150):
        x,y=R.random()*380-30,35+R.random()*165;r=(7+R.random()**2*24)*s*(k+(1-k)*(.55 if y>150 else 0));d=(1-k)*(70+40*R.random());an=np.arctan2(y-62,x-112);x+=np.cos(an)*d+(1-k)*14;y+=np.sin(an)*d*.8
        if t>.3 and ((x-112)/62)**2+((y-58)/58)**2<1:continue
        if r>2:q=r*r-(xx-x)**2-(yy-y)**2;Hh=np.maximum(Hh,np.where(q>0,np.sqrt(np.maximum(q,0))+r*.15,-1))
    m=Hh>0;gy,gx_=np.gradient(cv2.GaussianBlur(np.maximum(Hh,0),(0,0),.8));l=(gx_*.5+gy*.9)/np.sqrt(1+gx_**2+gy**2);B=((xx+yy)%2-.5)*.10;c=np.array([(104,96,112),(146,136,148),(184,174,180),(212,203,202),(236,228,220)],np.uint8)[np.clip(np.floor(l*2.6+2.5+B*2),0,4).astype(int)]
    ed=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);c[ed]=(82,74,92);im.alpha_composite(Image.fromarray(np.dstack([c,np.where(m,255,0).astype(np.uint8)])).resize((1920,1080),0));return im
def hI2(im,t,P,zi,T):
    te=min(t,1.35);im=banshen(im,'jiang5',te,'左',8,(.98,.95,.95),0,380,70,1.05,1.35);im=yanwu(im,te);im=zhendong(im,t,[.03],30,.2);k=ss(1.3,1.42,t);a=np.array(im.convert('RGB')).astype(np.float32);g=a.mean(2,keepdims=True);a=a*(1-.6*k)+g*np.array([1.06,1.,.90])*.6*k;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA');im=shan(im,t,[1.32],.12)
    if t>1.95:im.alpha_composite(zi.card((480,270),'第一集 完',376,206).resize((1920,1080),0))
    return im
zheng('I2_喷脸',134.62,138.3,f=lambda T,s:jin('x3z',WU,lambda t:gx(t,.05),lambda im,t,P,zi:hI2(im,t,P,zi,T)))
SHUNXU=TING
