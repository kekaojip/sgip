# 场景1：海水淹了整座城，楼铺到天边。python3 cheng3.py 宽 高 采样
import sys,os,time
_B=sys.argv[:];MODE=(_B+['']*5)[4] or '02全城';sys.argv=['x']
import cheng;from cheng import *
from cheng import _B as _
import tie
DY=bool(os.environ.get('DY'));FL=[Scn(near=0) for _ in range(6)]
sys.argv=_B
X0,X1,Z0,Z1=-450.,450.,-560.,215.;GY=-26.;SB_=-44.
def wv(x,z,t=0.):
    y=0;q=Q(4)
    for lam,am,n in((60,1.25,4),(28,.95,5),(13,.52,6),(6.,.12,7),(3.,.05,6)):
        for i in range(n):a=2.5+q.normal(0,.7);k=2*PI/(lam*(.8+.4*q.random()));p=(x*np.cos(a)+z*np.sin(a))*k-np.sqrt(9.8*k)*t+q.random()*6.28;y=y+am/np.sqrt(n)*1.5*(np.exp(np.sin(p)-1)*1.72-.8)
    return y*1.3+.2
def hill(x,z):
    """西山：左后角"""
    x,z=x-HX,z-HZ;d=lambda a,b,ra,rb,h:h*np.exp(-(((x-a)/ra)**2+((z-b)/rb)**2));n=3.2*np.sin(x*.09+1)*np.sin(z*.11)+1.6*np.sin(x*.21+z*.17)+.7*np.sin(x*.5-z*.43)
    h=d(-170,-116,64,48,86)+d(-112,-146,48,30,60)+d(-230,-62,46,40,60)+d(-150,-60,60,26,16)+d(-300,-130,80,60,95);rg=1-np.abs(np.sin(x*.045+z*.028+1.2*np.sin(z*.03)));h=h*(.86+.24*rg);return GY-1.5+h+n*np.clip(h/30,0,1)
HX,HZ=-46.,-150.
def wintex(name,wall,kind,seed):
    """一面墙的贴图：8 列 8 层，一格 3.4×3.3 米"""
    q=Q(seed);c=96;im=Image.new('RGB',(8*c,8*c),wall);d=ImageDraw.Draw(im);ro=np.full((8*c,8*c),.8,np.float32)
    for i in range(8):
        for j in range(8):
            x,y=i*c,j*c;lit=q.random()<.07;g=['#1b2a33','#22343d','#17232b'][q.integers(3)] if not lit else '#e8b45a'
            if kind=='glass':r=(x+3,y+3,x+c-4,y+c-14);d.rectangle(r,fill=['#3d6274','#466d80','#34586a','#507a8c'][q.integers(4)] if not lit else '#d8b070');d.rectangle((x,y+c-13,x+c,y+c),fill='#aeb6b8')
            else:
                r=(x+22,y+22,x+76,y+68);d.rectangle((r[0]-4,r[1]-4,r[2]+4,r[3]+6),fill='#d9d5c8');d.rectangle(r,fill=g);d.line((x+49,y+22,x+49,y+68),fill='#d9d5c8',width=4)
                if q.random()<.35:d.rectangle((x+60,y+74,x+86,y+92),fill='#c4c6c0');d.ellipse((x+64,y+76,x+78,y+90),fill='#6d706c')
                if q.random()<.18:d.rectangle((x+26,y+70,x+60,y+88),fill=['#b8433a','#3a6ea8','#d8b84a'][q.integers(3)])
            ro[r[1]:r[3],r[0]:r[2]]=.12
    a=np.asarray(im,np.float32)[::-1]/255;f=tie.fbm(8*c,8*c,300,seed,5,wrap=True)
    if kind!='glass':a=a*(.80+.36*f)[...,None]
    tex(name,np.ascontiguousarray(a),np.ascontiguousarray(ro[::-1]),np.zeros((8*c,8*c),np.float32),0,27.2,26.4);mat(name,name,ro=1.,fl=16)
def lou_(s,x,z,ry,w,d,top,mt,seed,glass=0):
    far=z<-190;q=Q(seed);g=s.at(x,0,z,0,ry);h=top-GY;o=q.integers(0,8)*3.4
    for e in(-1,1):
        g.add(mt,quad((-w/2*e,GY,e*d/2),(w*e,0,0),(0,h,0),1,(w,h),(o,-h%26.4)));g.add(mt,quad((e*w/2,GY,d/2*e),(0,0,-d*e),(0,h,0),1,(d,h),(o+7,-h%26.4)))
    if not glass and not (far and z<-330):
        for i in range(int(h/3.3)):
            y=top-i*3.3-3.3
            if i%1==0:g.b('水泥',w+.5,.22,d+.5,0,y,0,c=(1.35,1.3,1.22),bv=.02)
        for j in range(0 if far else int(w/6.8)):
            xx=-w/2+3.4+j*6.8
            for i in range(int(h/3.3)):g.b('水泥',2.9,.95,1.1,xx,top-i*3.3-2.75,d/2+.55,c=(1.45,1.38,1.28),bv=.02)
    g.b('水泥',w+.4,.3,d+.4,0,top,0,c=(1.1,1.08,1.02),bv=.03);[g.b('水泥',w+.6,1.0,.35,0,top+.5,e*d/2,c=(1.3,1.27,1.2),bv=.04) for e in(-1,1)];[g.b('水泥',.35,1.0,d+.6,e*w/2,top+.5,0,c=(1.3,1.27,1.2),bv=.04) for e in(-1,1)]
    g.b('净墙2',4.4,3,3.6,q.uniform(-.2,.2)*w,top+1.6,-d*.18,bv=.06)
    for i in range(0 if z<-330 else 2+int(w/9)):
        xx,zz=q.uniform(-.38,.38)*w,q.uniform(.05,.38)*d
        if q.random()<.4:g.c('铁',1.0,1.9,xx,top+1.4,zz,c='#c3c9cc',seg=16)
        elif q.random()<.6:g.b('干漆',2.2,1.3,1.6,xx,top+.9,zz,c='#cfd2cc',bv=.05)
        else:g.b('黑玻璃',2.6,.06,1.5,xx,top+1.0,zz,rx=.45)
def ground():
    """街道图：路、斑马线、人行道、绿地"""
    k=3;W,H=int((X1-X0)*k),int((Z1-Z0)*k);im=Image.new('RGB',(W,H),'#56585c');d=ImageDraw.Draw(im);q=Q(2)
    for i,xa in enumerate(GX):
        for j,za in enumerate(GZ):
            x,y=(xa-X0)*k,(Z1-za)*k;hw,hh=BW/2*k,BD/2*k;c=['#b9b3a4','#aaa598','#b3ada2','#7f9a5a'][q.integers(4)];d.rounded_rectangle((x-hw,H-y-hh,x+hw,H-y+hh),12,fill=c,outline='#dedacd',width=5)
    for xa in GX:
        x=(xa+PX/2-X0)*k
        for y in range(0,H,20):d.rectangle((x-1,y,x,y+10),fill='#e6e2d2')
    for za in GZ:
        y=H-(Z1-(za+PZ/2))*k
        for x in range(0,W,20):d.rectangle((x,y-1,x+10,y),fill='#e6e2d2')
    a=np.asarray(im,np.float32)/255;f=tie.fbm(H,W,400,9,6);a=a*(.8+.4*f)[...,None];tex('街图',a.astype(np.float32),np.full((H,W),.9,np.float32),np.zeros((H,W),np.float32),0,X1-X0,Z1-Z0,0);mat('街图','街图',fl=16)
def strata():
    H,W=360,4300;y=np.linspace(0,1,H)[:,None];f=tie.fbm(H,W,900,12,6);g=tie.fbm(H,W,60,13,5);v=y+.45*(f-.5);C_=np.array([[.16,.14,.13],[.30,.24,.20],[.40,.33,.26],[.26,.25,.25],[.43,.38,.32],[.34,.34,.34]]);i=np.clip((v*6),0,5.99).astype(int);a=C_[i]*(.72+.56*g)[...,None];a[y[:,0]>.95]=[.45,.45,.46]
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)[::-1]);d=ImageDraw.Draw(im)
    for x in(900,1080,2950):d.ellipse((x-62,120,x+62,244),fill='#8f9296');d.ellipse((x-50,132,x+50,232),fill='#1a242a');d.rounded_rectangle((x-32,152,x+32,218),10,fill='#d8dde0');d.rectangle((x-24,160,x+24,184),fill='#ffd98a');d.rectangle((x-32,192,x+32,199),fill='#c8302a')
    for x in(400,1700,2300,3600):d.rectangle((x-30,20,x+30,60),fill='#7d8084');d.ellipse((x-16,24,x+16,56),fill='#22343a')
    a=np.asarray(im,np.float32)[::-1]/255;tex('土层',np.ascontiguousarray(a),np.full((H,W),.95,np.float32),np.zeros((H,W),np.float32),0,430,18,0);mat('土层','土层',fl=16)
PX,PZ,BW,BD=47.,41.,35.,30.;GX=[-190+PX*i for i in range(-5,14)];GZ=[-128+PZ*j for j in range(-10,9)]
def leavesq(s,P,sz,q):guang.leaves(s,P,sz,q,(1.2,1.5,.55))
def scene_ban():
    s=Scn(near=0);q=Q(21);plates()
    for i,ch in enumerate('天穹大厦'):im=Image.new('RGB',(400,400),'#16303c');d=ImageDraw.Draw(im);d.text((200,192),ch,'#ffe9b0',font=F(350),anchor='mm');sign_('字'+ch,im,5.6,e=(1.3,1.1,.75))
    mat('塔玻',c='#2f6478',ro=.10,f0=.30,me=.35,coat=.4,fl=16);mat('塔金',c='#e2b86a',ro=.28,me=.8,fl=16);mat('塔框',c='#cfd6d8',ro=.4,fl=16);mat('命脉层',c='#60ffb0',ro=.3,e=(.7,5.2,2.6));mat('海面',c='#ffffff',f0=.045,fl=33);mat('白沫',c='#f2f6f4',ro=.8,fl=16);mat('远海',c='#23504f',ro=.30,f0=.06,fl=16);mat('桌面',c='#2b3844',ro=.8,fl=16);mat('山',c='#ffffff',ro=.95,fl=16)
    for i,(c,k) in enumerate((('#e0cfae','home'),('#d4d8d4','home'),('#d9b48e','home'),('#c4cdd0','glass'),('#e9e2d0','home'),('#b7c2c6','glass'))):wintex(f'窗{i}',c,k,40+i)
    ground();s.add('街图',quad((X0,GY,Z1),(X1-X0,0,0),(0,0,Z0-Z1),1,(X1-X0,Z1-Z0)))
    BLD.clear();n=0
    for i,xa in enumerate(GX):
        for j,za in enumerate(GZ):
            if abs(xa-TX)<30 and abs(za-TZ)<28:continue
            if hill(np.array(xa),np.array(za))>GY+7:continue
            r_=np.hypot(xa-TX,(za-TZ)*1.1);cbd=np.exp(-(r_/88)**2);edge=np.clip((-za-150)/300,0,1);m=1 if q.random()<.45*cbd+.05 else 2 if q.random()<.6 else 3
            for u in range(m):
                gl=q.random()<.15+.6*cbd;hh=14+q.random()*17+cbd*(14+30*q.random()**1.3)+(q.random()<.10)*12;hh=min(hh+(q.random()<.16)*edge*q.uniform(15,45),82)
                if m==1:w,d,x,z=q.uniform(21,27),q.uniform(18,23),xa,za
                elif m==2:w,d,x,z=q.uniform(12,15),q.uniform(18,24),xa+(u-.5)*17.2,za
                else:w,d,x,z=q.uniform(12,15),q.uniform(10,12.5),xa+(u%2-.5)*17.2,za+(u//2-.5)*14.5+(3 if u<2 else 0)*0
                
                if MODE[:2]=='26':
                    hh-=37 if hh<70 else 44
                    if hh<25.4:continue
                top=GY+hh;mt='窗%d'%((3,5)[q.integers(2)] if gl else (0,1,2,4)[q.integers(4)]);lou_(s,x,z,q.normal(0,.012),w,d,top,mt,300+n,gl);n+=1
                if top>-.5:BLD.append((x,z,w,d,0.))
                elif top<-6 and q.random()<.5:wa(s,x,top+.2,z,w+.8,d/2+.5,2.4,0,n)
    print('楼',n);cheng.TWX,cheng.TWZ=0,0;t=s.at(TX,0,TZ,0,0,0,1.72);t.buf=s.buf;cheng.tianqiong(t);BLD.append((TX,TZ,42,42,.32))
    # 西山
    nu,nv=460,340;a,b=np.meshgrid(np.linspace(X0-80,HX-20,nu),np.linspace(HZ-250,HZ+40,nv),indexing='ij');y=np.maximum(hill(a,b),GY-.3)-(400 if MODE[:2]=='26' else 0);m=sheet(np.stack([a,y,b],-1));m=m if m.n[:,1].mean()>0 else sheet(np.stack([a,y,b],-1),flip=True);sl=m.n[:,1];g_=np.clip((sl-.62)/.2,0,1)[:,None];nz1=(.8+.4*np.sin(m.v[:,0]*.7+3*np.sin(m.v[:,2]*.31))*np.sin(m.v[:,2]*.9))[:,None];m.c=np.ones((len(m.v),4));m.c[:,:3]=(hexc('#8a7a62')*(1-g_)+hexc('#5f7a3a')*g_)*nz1;s.add('山',m)
    if MODE[:2]=='26':return sea_(s,q)
    # 盘山路和堵着的车、山顶帐篷
    P=[];turn=[(-88,-60),(-140,-76),(-92,-92),(-150,-104),(-112,-116),(-168,-120)]
    pts=np.array([(-70,-46),(-88,-54)]+[(-138,-66),(-146,-74),(-138,-79),(-104,-84),(-98,-91),(-106,-97),(-150,-93),(-157,-99),(-150,-104),(-128,-106),(-124,-112),(-134,-117),(-164,-116)],float)+[HX,HZ];c=spline(np.c_[pts,np.zeros(len(pts))],420)[:,:2];hy=hill(c[:,0],c[:,1]);hy=np.convolve(np.pad(hy,12,'edge'),np.ones(25)/25,'valid')+.9
    tg=nz(np.gradient(c,axis=0));nr=np.stack([-tg[:,1],tg[:,0]],-1)
    for w,y_,mt,col in((5.2,.0,'沥青',(1.25,1.25,1.3)),(.18,.06,'线',None)):
        pr=np.stack([np.c_[c+nr*e*w/2,hy+y_][:,[0,2,1]] for e in(-1,1)],1);m=sheet(pr);m=m if m.n[:,1].mean()>0 else sheet(pr,flip=True);s.add(mt,m,col)
    for e in(-1,1):s.t('水泥',np.c_[c+nr*e*2.7,hy+.35][:,[0,2,1]],.35,c=(1.4,1.35,1.25),seg=6)
    dd=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))])
    for i,di in enumerate(np.arange(6,dd[-1]-4,5.6)):
        k=np.searchsorted(dd,di)
        for e in(-1.25,1.25):
            if q.random()<.08:continue
            x,z=c[k]+nr[k]*e;g=s.at(x,hy[k]+.05,z,0,np.arctan2(tg[k][0],tg[k][1]));cc=CJ_[q.integers(len(CJ_))];g.b('新漆',1.9,.85,4.4,0,.75,0,c=cc,bv=.22);g.b('黑玻璃',1.65,.62,2.4,0,1.42,-.1,bv=.2);g.b('新漆',1.5,.08,1.7,0,1.76,-.1,c=cc,bv=.03);[g.b('尾灯',.4,.22,.08,a*.65,.85,-2.22) for a in(-1,1)]
    for i in range(46):
        x,z=q.normal(-172,13)+HX,q.normal(-122,8)+HZ;h=float(hill(np.array(x),np.array(z)))
        if x<X0+3 or z<Z0+3:continue
        g=s.at(x,h,z,0,q.random()*6);cc=['#e8622a','#3a7ab8','#e0c040','#d8d8d0','#4a9a6a'][i%5];V=[[-1.7,0,2],[1.7,0,2],[0,2.1,2],[-1.7,0,-2],[1.7,0,-2],[0,2.1,-2]];T_=[[0,1,2],[4,3,5],[0,2,5],[0,5,3],[1,4,5],[1,5,2]];m=np.array(V,float);f=np.array([m[t] for t in T_]);n_=nz(np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]));g.add('哑',Mesh(f.reshape(-1,3)*1.35,np.repeat(n_,3,0),np.zeros((18,2)),np.arange(18).reshape(-1,3)),cc)
    N0=15000;x,z=q.uniform(X0-60,HX-30,N0),q.uniform(HZ-230,HZ+30,N0);h=hill(x,z);dr=np.min(np.hypot(x[:,None]-c[None,::4,0],z[:,None]-c[None,::4,1]),1);ok=(h>GY+5)&(dr>5.)&(np.hypot(x+172-HX,(z+122-HZ)*1.3)>19);C_=np.stack([x,h+2.0,z],-1)[ok];nn=len(C_);k=36;P=np.repeat(C_,k,0)+nz(q.normal(size=(nn*k,3)))*np.repeat(q.uniform(1.3,2.5,nn),k)[:,None]*[1,1.15,1];leavesq(s,P,.62,q);print('树',nn)
    # 出城高架：从市中心通到山脚，后半截已经进水
    for i in range(40):
        u=(i+.5)/40;p=np.array([TX-20,TZ+26])*(1-u)+np.array([-72+HX,-46+HZ])*u;v=np.array([-72+HX,-46+HZ])-[TX-20,TZ+26];L_=np.hypot(*v)/40+.3;y_=1.7+2.2*u;g=s.at(p[0],y_,p[1],0,np.arctan2(v[0],v[1]));g.b('沥青',11,1.0,L_,0,0,0,c=(1.2,1.2,1.25));[g.b('水泥',.4,1.1,L_,e*5.4,.7,0,c=(1.5,1.45,1.35)) for e in(-1,1)];g.b('线',.25,.05,L_*.55,0,.53,0)
        if i%3==0:g.b('水泥',1.8,30,1.8,0,-15.4,0)
        for e in(-3.6,-1.2):
            if q.random()<.8:cc=CJ_[q.integers(len(CJ_))];g.b('新漆',1.9,.85,4.3,e,1.05,0,c=cc,bv=.22);g.b('黑玻璃',1.65,.6,2.3,e,1.7,0,bv=.2);g.b('新漆',1.5,.08,1.6,e,2.03,0,c=cc);[g.b('尾灯',.4,.22,.08,e+a*.65,1.15,-2.18) for a in(-1,1)]
    # 水里和水上的车船
    for i in range(620):
        if q.random()<.5:x,z=GX[q.integers(19)]+PX/2+q.uniform(-3,3),q.uniform(-260,Z1-3);ry=0
        else:x,z=q.uniform(X0+5,X1-3),GZ[q.integers(8,19)]+PZ/2+q.uniform(-3,3);ry=PI/2
        up=q.random()<.42
        if hill(np.array(x),np.array(z))>GY+2 or any(abs(x-a)<w/2+3 and abs(z-b)<d/2+3 for a,b,w,d,_ in BLD):continue
        if up:g=(FL[i%6] if DY else s).at(x,float(wv(x,z))-.7,z,q.normal(0,.2),q.random()*6,q.normal(0,.2))
        else:g=s.at(x,GY+.05,z,0,ry+q.normal(0,.25))
        cc=CJ_[q.integers(len(CJ_))];g.b('新漆',1.9,.85,4.4,0,.75,0,c=cc,bv=.22);g.b('黑玻璃',1.65,.62,2.4,0,1.42,-.1,bv=.2);g.b('新漆',1.5,.08,1.7,0,1.76,-.1,c=cc,bv=.03)
    for i in range(44):
        x,z=q.uniform(-190,200),q.uniform(-90,190)
        if any(abs(x-a)<w/2+8 and abs(z-b)<d/2+8 for a,b,w,d,_ in BLD):continue
        M=T(x,float(wv(x,z))-1.4,z)@R('y',q.random()*6)@R('z',q.normal(0,.2))@R('x',q.normal(0,.12))
        if i%2:bus(FL[i%6] if DY else s,M,['#d8a020','#2f7a5a','#c8402f','#2f6a9a'][i%4])
        else:cont(FL[i%6] if DY else s,M@T(0,1.2,0),['#b8432f','#2f6a9a','#d89a2a','#3f7a5a'][i//2%4])
    # 一条搁在楼边的大货轮
    M=T(118,float(wv(118,96))-1.6,96)@R('y',1.95)@R('z',.13)@R('x',.03);g=(FL[0] if DY else s).at();g.M=M;k=Clay();cc=(*hexc('#a83226'),1);k.bx((0,1.5,0),(6.2,3.6,27),1.2,col=cc);k.bx((0,3.4,29),(4,2.4,5),2.2,k=3.,col=cc);k.bx((0,-1.2,0),(6.6,1.6,34),.5,k=.4,op=2,col=(*hexc('#3a1a16'),1));k.q[-1].d=1.;g.add('干漆',k.mesh((-8,-3,-29),(8,8,37),.22));g.b('干漆',10.5,9,6,0,9,-22,c='#eceae0',bv=.2);g.b('黑玻璃',10.6,1.4,6.1,0,11.6,-22);g.c('干漆',1.5,5,0,15,-24,c='#2f5a8a')
    for i in range(3):
        for j in range(5):
            for h_ in range(1+q.integers(3)):cont(FL[0] if DY else s,M@T(-3.2+i*3.2,6.4+h_*2.65,-13+j*6.5),['#b8432f','#2f6a9a','#d89a2a','#3f7a5a','#9a9fa2'][q.integers(5)])
    sea_(s,q)
def sea_(s,q):
    s.flush()
    if not DY:near_(q)
    far_(q)
def near_(q):
    # 海水：上面是浪，四边切得整整齐齐
    nu,nv=1500,1300;a,b=np.meshgrid(np.linspace(X0,X1,nu),np.linspace(Z0,Z1,nv),indexing='ij');y=wv(a,b);m=sheet(np.stack([a,y,b],-1));put(m,'海面')
    for x0,z0,w_,d_ in((-3500,Z0,7000,3200),(-3500,Z1,3500+X0,Z1-Z0),(X1,Z1,3500-X1,Z1-Z0)):put(quad((x0,-.5,z0),(w_,0,0),(0,0,-d_)),'远海')
def far_(q):
    h_,w_=800,2600;yy_=np.linspace(0,1,h_)[:,None];f1=tie.fbm(h_,w_,760,31,7);f2=tie.fbm(h_,w_,240,32,6);cl=np.clip((f1*.75+f2*.45-.34+.55*yy_)*2.4,0,1);hor=np.exp(-(yy_/.16)**2);c0=np.array([.66,.70,.74])*(1-yy_[...,None])+np.array([.34,.44,.56])*yy_[...,None]+hor[...,None]*np.array([.30,.17,.02]);dk=np.array([.10,.12,.15])+.42*(f2[...,None]-.42)+hor[...,None]*np.array([.40,.25,.10]);im_=np.clip(c0*(1-cl[...,None])+dk*cl[...,None],0,1);tex('云天',im_.astype(np.float32),np.full((h_,w_),.9,np.float32),np.zeros((h_,w_),np.float32),0,6400,1100,0);mat('云天','云天',ro=1,e=(.62,.62,.64) if MODE[:2]!='26' else (.26,.28,.32),fl=20);put(quad((-3200,-8,-3300),(6400,0,0),(0,1100,0),1,(6400,1100)),'云天')
    # 天边的楼和远山
    s=Scn(near=0)
    for i in range(420 if MODE[:2]!='26' else 0):
        x,z=q.uniform(-1100,1100),q.uniform(-1500,-575);hh=GY+22+q.random()**2*46+(q.random()<.10)*50
        if hh>0 and not(x<-150 and z>-760):w=q.uniform(14,30);lou_(s,x,z,0,w,q.uniform(14,22),hh,'窗%d'%q.integers(6),900+i,1)
    s.flush();nu,nv=500,60;a,b=np.meshgrid(np.linspace(-2600,2600,nu),np.linspace(-2900,-1700,nv),indexing='ij');rg=tie.fbm(nu,nv,46,77,6);rg=(rg-rg.min())/(rg.max()-rg.min());m=sheet(np.stack([a,-30+260*rg*np.sin(np.clip((b+2900)/1200,0,1)*PI)**.7,b],-1));m=m if m.n[:,1].mean()>0 else sheet(m.v.reshape(nu,nv,3),flip=True);m.c=np.ones((len(m.v),4));m.c[:,:3]=hexc('#46583e');put(m,'山')
    if DY:return
    n=5200000;pz=Z1-(Z1-Z0)*q.random(n)**1.5;px=q.uniform(-1,1,n)*np.minimum(X1,150+.62*(Z1+90-pz));yy=wv(px,pz);md=np.full(n,99.)
    for x,z,w,d,ry in BLD:
        k=(np.abs(px-x)<w/2+14)&(np.abs(pz-z)<d/2+14);dx,dz=np.maximum(np.abs(px[k]-x)-w/2,0),np.maximum(np.abs(pz[k]-z)-d/2,0);v=np.hypot(dx,dz);v=np.where(v==0,99,v);md[k]=np.minimum(md[k],v)
    hh=hill(px,pz)-(400 if MODE[:2]=='26' else 0);md=np.minimum(md,np.where(px<HX-20,np.abs(hh-yy)*1.3+(hh>yy)*99,99));nn=lambda x,z,f,sd:np.sin(x*f+sd+1.7*np.sin(z*f*.7+sd*2))*np.sin(z*f*1.1-sd+1.5*np.sin(x*f*.6+sd));web=1-np.abs(nn(px,pz,.30,1)+.6*nn(px,pz,.7,2)+.35*nn(px,pz,1.6,3));cr=np.clip((yy-2.1)/1.5,0,1);pr=cr**1.3*(.05+.95*(web>.72))*.9+np.exp(-md/.7)*.8+np.exp(-md/4.)*.5*(web>.82)+.55*(web>.972);k=(q.random(n)<pr*.8)&(hh<yy);px,pz=px[k],pz[k];m=len(px);sz=.06+.17*q.random(m)**2.5;an=q.random(m)*6.28;ca,sa=np.cos(an)*sz,np.sin(an)*sz
    V=np.stack([np.stack([px+i*ca-j*sa,wv(px+i*ca-j*sa,pz+i*sa+j*ca)+.08,pz+i*sa+j*ca],-1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],1);t_=(np.arange(m)[:,None]*4+np.array([0,2,1,0,3,2])).reshape(-1,3);put(Mesh(V.reshape(-1,3),np.tile([[0,1,0.]],(4*m,1)),np.zeros((4*m,2)),t_),'白沫');print('白沫',m)
    s=Scn(near=0)
    for i,(x,z,w,d,ry) in enumerate(BLD):
        if z>-200 and q.random()<.4:u=q.uniform(-.5,.5)*d;spray(s,(x+w/2+.4,float(wv(x+w/2,z+u)),z+u),(2.2,8+4*q.random(),1.2),1500,100+i,.32,1.4,.09,-2)
    s.flush()
TX,TZ=12.,-8.;CJ_=['#eceae4','#9c2422','#2d62a8','#d8a83a','#1e2024','#9aa1a6','#3c5550','#f4f2ec']
SC2=(0,0,(6.,26.,-30.),430.,.235,.13,33.,1.5,1.5)
SM={'02全城':SC2,'10楼淹没':(0,0,(-24.,3.,26.),150.,.30,-.30,33.,.7,1.75),'26孤岛':(0,0,(12.,26.,-20.),330.,.17,.10,33.,1.2,2.4)}
if __name__=='__main__':
    import ku_base as KB
    W,H,spp=map(int,sys.argv[1:4]);t0=time.time();start();basemats();mats2();scene_ban();dk=MODE[:2]=='26';f=.38 if dk else .8
    sky((.30*f,.31*f,.33*f),(.52*f,.62*f,.76*f),0.);D=nz([-.55,.62,.42]);cc=D*2200;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(cc,u*34,-v*34 if np.cross(u,v)@D>0 else v*34,(1.,.76,.52) if not dk else (.6,.72,1.),10500. if not dk else 1500.);L.gob(C.c_float(.0),fp(f32(D)));L.murk(C.c_float(.05),fp(f32([.050,.105,.105] if not dk else [.012,.026,.030])))
    L.neeall(1);L.grime(C.c_float(.5));print(L.build(),'三角形 %.0f秒'%(time.time()-t0),flush=True);S=SM[MODE];e,t,fv,ap,fd,ex=cam(S);a=shoot(e,t,fv,W,H,spp,ap,fd,seed=3,mb=5);x=kuai.ai(a);x=KB.haze(x,a,330,1500 if not dk else 900,(.34,.35,.36) if not dk else (.07,.08,.10),.9,3560)
    im=crisp(film(x,ex*1.02,bloom=.06,sat=1.06),.8);im=KB.rain(im,5,3000 if not dk else 5200,.16,.16 if not dk else .24) if MODE[:2]!='10' else im;os.makedirs(HERE+'/../tu',exist_ok=True);cv2.imwrite(f'{HERE}/../tu/{MODE}.jpg',im[...,::-1],[1,94]);print('好了 %.0f秒'%(time.time()-t0))
