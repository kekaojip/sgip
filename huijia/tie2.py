# 地图用的贴图
import numpy as np,cv2
from tie import *
from tie import _paste,_lian
import tie
def brick(h,w,s=1000,nx=8,ny=20,c0='#8d4a35',mo='#9a9184'):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);Y=y/h*ny;r=np.floor(Y).astype(int);X=x/w*nx+.5*(r%2);wo=.10*(fbm(h,w,w/nx*.5,s,4,wrap=True)-.5);fx,fy=(X%1),(Y%1);ix=np.floor(X).astype(int)%nx;bw=w/nx;bh=h/ny;e=np.minimum(np.minimum(fx,1-fx)*bw,np.minimum(fy,1-fy)*bh)/bh+wo;k=st(.05,.12,e);t=G(s+1).random((ny,nx))[r%ny,ix];q=fbm(h,w,w*.05,s+2,6,wrap=True);c=mx(H(c0)*.62,H(c0)*1.25,t*.65+q*.35);c=mx(c,H('#4b2a22'),.5*(t>.85));m=mx(H(mo)*.75,H(mo),fbm(h,w,w*.03,s+3,4,wrap=True));c=mx(m,c,k)*(1+.05*grain(h,w,s+4,.8)[...,None]);c=mx(c,H('#3b352d'),.35*st(.5,.8,fbm(h,w,w*.4,s+5,5,wrap=True)));return c,.93*np.ones((h,w)),.25+k*(.45+.25*(q-.5)+.12*(t-.5))+.015*grain(h,w,s+6,1.)
def aggre(h,w,s=1100):
    """打断的混凝土：石子和砂浆"""
    r=G(s);b=mx(H('#77736a'),H('#958f83'),fbm(h,w,w*.1,s,6,wrap=True));z=.4+.25*(fbm(h,w,w*.08,s+1,6,wrap=True)-.5)+.03*grain(h,w,s+2,.8);z=z.astype(np.float32);b=b.astype(np.float32)
    for i in range(1500):
        x,y=int(r.random()*w),int(r.random()*h);a=w*(.004+.011*r.random()**2);p=np.array([[x+a*(1+.35*r.normal())*np.cos(q),y+a*(.8+.3*r.normal())*np.sin(q)] for q in np.linspace(0,2*np.pi,8)[:-1]],np.int32);c=H(['#6a655d','#a49c8c','#8b7a66','#57534e','#b8b0a0'][r.integers(5)])*(.8+.4*r.random());cv2.fillPoly(b,[p],c.tolist(),cv2.LINE_AA);cv2.fillPoly(z,[p],float(.45+.25*r.random()),cv2.LINE_AA)
    return b*(1+.05*grain(h,w,s+4,.7)[...,None]),.93*np.ones((h,w)),cv2.GaussianBlur(z,(0,0),1.5)
def tiles(h,w,s,n,c0,gr='#6d675c',v=.06,ro=.16,dirt=.5,gap=.012,sp=0):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);X,Y=x/w*n,y/h*n;fx,fy=X%1,Y%1;ix,iy=np.floor(X).astype(int)%n,np.floor(Y).astype(int)%n;e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy));k=st(gap*.6,gap*1.3,e);t=G(s).random((n,n))[iy,ix];tz=G(s+1).normal(0,1,(n,n,2))[iy,ix];c=H(c0)*(1+v*(t-.5)*2)[...,None];br=(G(s+7).random((n,n))[iy,ix]>.93)*st(.50,.52,fbm(h,w,w*.12,s+8,6,wrap=True));f=fbm(h,w,w*.25,s+2,6,wrap=True)
    if sp:
        sx=nse(h,w,w/500,w/500,s+20,True);c=mx(c,H('#4a4640'),.7*st(.74,.8,sx));c=mx(c,H('#d8cdb8'),.6*st(.74,.8,nse(h,w,w/430,w/430,s+21,True)))
    c=mx(c,H('#5a4a30'),dirt*(.35*st(.5,.8,f)+.65*np.exp(-e/.035)*st(.3,.7,fbm(h,w,w*.1,s+3,4,wrap=True))));c=mx(H(gr)*(.7+.4*f)[...,None],c,k);c=mx(c,H('#8d8474'),br);return c,(ro+.35*dirt*st(.4,.8,f))*k+.9*(1-k)*1+.6*br*k,.5+.30*(k-1)+.05*(tz[...,0]*(fx-.5)+tz[...,1]*(fy-.5))-.2*br
def planks(h,w,s=1200,n=10):
    wo,_,wz=wood(h,w,s);y,x=np.mgrid[0:h,0:w].astype(np.float32);Y=y/h*n;r=np.floor(Y).astype(int)%n;of=G(s+1).random(n)[r];X=x/w*1.6+of*3;ix=np.floor(X).astype(int);fx,fy=X%1,Y%1;t=G(s+2).random((n,8))[r,ix%8];sh=(G(s+3).random((n,8))*w).astype(int)[r,ix%8];xi=(x.astype(int)+sh)%w;c=wo[y.astype(int),xi]*(.62+.62*t)[...,None];z=wz[y.astype(int),xi];e=np.minimum(np.minimum(fy,1-fy)*h/n,np.minimum(fx,1-fx)*w/1.6);k=st(.5,3.5*w/2048,e);wr=st(.45,.7,fbm(h,w,w*.35,s+5,6,.5,wrap=True));c=mx(c*np.array([1.,.86,.72]),c*np.array([1.15,1.1,1.02])+.05,wr*.6);c=c*(.25+.75*k)[...,None];sc=np.zeros((h,w),np.float32);q=G(s+6)
    for i in range(260):a=q.normal(0,1.2);l=(.01+q.random()**3*.2)*w;X0,Y0=q.random()*w,q.random()*h;cv2.line(sc,(int(X0),int(Y0)),(int(X0+l*np.cos(a)),int(Y0+l*np.sin(a))),float(q.random()),1,cv2.LINE_AA)
    c=mx(c,c*1.5+.05,.3*sc);c=mx(c,H('#241a12'),.35*st(.55,.8,fbm(h,w,w*.2,s+7,5,wrap=True)));return c,.34+.38*wr+.2*(1-k),(.55+.18*(z-.5))*k+.1*(t-.5)*k-.05*sc+.0
def cord(h,w,s=1300):
    """灯芯绒/绒布沙发面"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32);n=26;z=np.abs(np.sin(np.pi*(x/w*n+.10*(fbm(h,w,w*.2,s,3,wrap=True)-.5))))**.7;f=fbm(h,w,w*.35,s+1,5,wrap=True);g=grain(h,w,s+2,.7);c=np.ones((h,w,3),np.float32)*(.50+.42*z+.18*(f-.5)+.05*g)[...,None];wr=st(.55,.8,fbm(h,w,w*.6,s+3,4,wrap=True));return mx(c,c*.72+.18,.6*wr),.95*np.ones((h,w)),z*.8+.03*g
def leaf(h,w,s=1400):f=fbm(h,w,w*.3,s,5,wrap=True);y,x=np.mgrid[0:h,0:w]/h;v=np.clip(1-np.abs(x-.5)/.03,0,1);return mx(H('#33441f'),H('#5d6a30'),f*.8+.2*v),.6*np.ones((h,w)),.5+.2*v
def hairt(h,w,s=1460):a=nse(h,w,h*.35,2.6,s,True)*.55+nse(h,w,h*.2,1.4,s+1,True)*.3+nse(h,w,h*.5,w*.03,s+2,True)*.35;return np.ones((h,w,3),np.float32)*(.45+.65*a)[...,None],.62+.5*(a-.5),a
def ashs(h,w,s=1450):f=fbm(h,w,w*.2,s,7,wrap=True);g=grain(h,w,s+1,.8);return mx(H('#34312f'),H('#8d8881'),f*.8+.1)*(1+.12*g[...,None]),.98*np.ones((h,w)),.4+.5*(f-.5)+.10*g
def floral(h,w,s=1500):
    im=Image.new('RGB',(w,h),'#efe6d2');d=ImageDraw.Draw(im);r=G(s)
    for i in range(90):
        x,y,a=r.random()*w,r.random()*h,w*(.018+.028*r.random());c=['#b2443f','#c96a5a','#5a7a8a','#c79a45'][r.integers(4)]
        for ox in(-w,0,w):
            for oy in(-h,0,h):
                for q in range(5):t=q*1.2566+i;X,Y=x+ox+a*.8*np.cos(t),y+oy+a*.8*np.sin(t);d.ellipse((X-a*.55,Y-a*.55,X+a*.55,Y+a*.55),fill=c)
                d.ellipse((x+ox-a*.35,y+oy-a*.35,x+ox+a*.35,y+oy+a*.35),fill='#e2c25a')
                for q in range(2):t=q*2.4+i*.7;X,Y=x+ox+a*1.9*np.cos(t),y+oy+a*1.9*np.sin(t);d.ellipse((X-a*.5,Y-a*.3,X+a*.5,Y+a*.3),fill='#6d8050')
    c=np.asarray(im,np.float32)/255;f=fbm(h,w,w*.5,s,5,wrap=True);return mx(c,H('#a58b62'),.30*f)*(.95+.05*grain(h,w,s+1,.8))[...,None],.9*np.ones((h,w)),.5+.03*grain(h,w,s+2,.8)
def facade(name,W,Hh,ppm,s,c0,kind='灰'):
    """楼的外墙：水刷石/马赛克，往下淌的雨痕，返潮，补过的水泥"""
    h,w=int(Hh*ppm),int(W*ppm);yy=(np.arange(h)[:,None]/ppm).astype(np.float32);c=mx(H(c0)*.80,H(c0)*1.10,fbm(h,w,3*ppm,s,7));c=c*(1+.05*grain(h,w,s+1,.7)[...,None]);dr=st(.45,.8,fbm(h,w,.16*ppm,s+2,5,16.))*st(.3,.7,fbm(h,w,3*ppm,s+3,4,2.));c=mx(c,H('#2f2c28'),.62*dr);c=mx(c,H('#6f6a60'),.7*st(.62,.64,fbm(h,w,1.6*ppm,s+4,5)));k=st(.715,.725,fbm(h,w,1.3*ppm,s+5,7)+st(2.5,0,yy)*.06);b,_,bz=brick(1024,1024,s+6);n=int(1.6*ppm);b=cv2.resize(b,(n,n),interpolation=cv2.INTER_AREA);b=np.tile(b,(h//n+1,w//n+1,1))[:h,:w];c=mx(c,b,k);fl=np.exp(-np.abs((yy+.12)%3.1-.12)/.035);c=c*(1-.45*fl)[...,None];c=mx(c,H('#25231f'),.6*st(1.6,0,yy+.8*(fbm(h,w,1.2*ppm,s+7,5)-.5)));z=.6-.3*k+.05*(fbm(h,w,.2*ppm,s+8,4)-.5)-.15*fl;tex(name,np.clip(c,0,1),np.full((h,w),.92),np.clip(z,0,1),.04,W,Hh,0)
def street(name='街',W=64,D=34,ppm=62,s=1700,ash=()):
    """路面：x 向右 0..W，v 向远处 0..D。柏油、井盖、褪色的车道线、补丁、积水"""
    h,w=D*ppm,W*ppm;yy,xx=np.mgrid[0:h,0:w].astype(np.float32)/ppm;c=mx(H('#2f3031'),H('#4c4c4a'),fbm(h,w,4*ppm,s,8));c=c*(1+.16*grain(h,w,s+1,.6)[...,None]);ro=.82+.1*(fbm(h,w,ppm,s+2,5)-.5);z=.6+.20*(fbm(h,w,1.4*ppm,s+3,7)-.5)+.03*grain(h,w,s+4,.7)
    for i in range(9):
        r=G(s+30+i);x,y,a,b=r.random()*W,r.random()*D,1+r.random()*4,.6+r.random()*2;k=st(.03,-.03,np.maximum(np.abs(xx-x)-a/2,np.abs(yy-y)-b/2)+.10*(fbm(h,w,.3*ppm,s+31+i,3)-.5));c=mx(c,H(['#232425','#5a5955'][i%2]),.8*k);z=z+.05*k
    ck=np.maximum(cracks(h,w,3*ppm,s+5,.007),.8*cracks(h,w,1.1*ppm,s+6,.012));c=c*(1-.75*ck)[...,None];z=z-.2*ck
    ln=np.zeros((h,w),np.float32);wn=st(.40,.62,fbm(h,w,.25*ppm,s+7,5)+.25*(fbm(h,w,2.5*ppm,s+8,3)-.5))
    for y0,ds in((9.0,1),):ln=np.maximum(ln,(np.abs(yy-y0)<.07)*((xx%6<3.2) if ds else 1))
    ln=np.maximum(ln,(np.abs(yy-15.2)<.06)*1.);zb=((xx>40)&(xx<44)&(yy<15)&((yy%1.0)<.45));ln=np.maximum(ln,zb);c=mx(c,H('#b9b6aa'),.62*ln*(1-wn));
    for x,y in((21,11.2),(47.5,6.2),(33.2,13.4)):
        q=np.hypot(xx-x,yy-y);k=st(.36,.34,q);c=mx(c,H('#3a2f28')*(.8+.4*((np.sin(xx*60)*np.sin(yy*60))>0))[...,None],k);z=z-.1*np.exp(-((q-.36)/.02)**2)
    lo=fbm(h,w,5*ppm,s+9,5)*.75+fbm(h,w,.5*ppm,s+10,4)*.25;pu=st(.575,.605,lo);we=st(.50,.60,lo);c=c*(1-.45*we)[...,None];c=mx(c,H('#0f1011'),.6*pu);ro=ro*(1-.55*we);ro=ro*(1-pu)+.035*pu;z=z*(1-pu)+.42*pu
    tr=st(.62,.8,fbm(h,w,.05*ppm,s+11,3))*st(.5,.75,fbm(h,w,2*ppm,s+12,4));c=mx(c,H('#6a5c44'),.5*tr*(1-pu));
    if len(ash):
        d=np.full((h,w),9.,np.float32)
        for(a0,b0),(a1,b1)in zip(ash[:-1],ash[1:]):vx,vy=a1-a0,b1-b0;t=np.clip(((xx-a0)*vx+(yy-b0)*vy)/(vx*vx+vy*vy),0,1);d=np.minimum(d,np.hypot(xx-a0-t*vx,yy-b0-t*vy))
        k=np.exp(-(d/1.15)**2)*st(.30,.62,fbm(h,w,.7*ppm,s+13,7)+.10);c=mx(c,mx(H('#4b4845'),H('#9d9992'),fbm(h,w,.12*ppm,s+14,5)),.92*k);ro=np.maximum(ro,.95*k);z=z+.25*k
    tex(name,np.clip(c,0,1),np.clip(ro,.03,1),np.clip(z,0,1),.03,W,D,0)
def pave(h,w,s=1800):
    c,r,z=tiles(h,w,s,8,'#8d887c','#4a463f',.16,.75,.8,.02);y,x=np.mgrid[0:h,0:w].astype(np.float32);mo=st(.55,.75,fbm(h,w,w*.2,s+9,6,wrap=True));return mx(c,H('#4c5136'),.35*mo),np.maximum(r,.6),z
def photo(d,im):
    w,h=im.size;im.paste(Image.new('RGB',(w,h),'#b8a27e'));d.rectangle((0,h*.62,w,h),fill='#8d7350')
    for x,y,r,c,hc,ln in((.30,.45,.085,'#55636f','#5d5751',0),(.70,.46,.082,'#a8566a','#2d231e',1),(.50,.58,.075,'#3f7fb8','#17120f',0)):
        X,Y,Q=w*x,h*y,w*r;d.pieslice((X-Q*2,Y+Q*.9,X+Q*2,Y+Q*5),180,360,fill=c);d.ellipse((X-Q*1.08,Y-Q*1.35,X+Q*1.08,Y+Q*(.9 if ln else .2)),fill=hc);d.ellipse((X-Q*.86,Y-Q*.95,X+Q*.86,Y+Q*1.05),fill='#ddb08a')
        for a in(-1,1):d.ellipse((X+a*Q*.34-Q*.09,Y-Q*.02,X+a*Q*.34+Q*.09,Y+Q*.17),fill='#1a1512')
        d.arc((X-Q*.32,Y+Q*.18,X+Q*.32,Y+Q*.62),20,160,fill='#8a3a30',width=max(2,int(Q*.07)))
def cal(d,im):
    w,h=im.size;d.rectangle((0,0,w,h*.22),fill='#b5231b');d.text((w/2,h*.11),'十二月',"#f4e6c4",font=font(int(w*.16)),anchor='mm')
    for i in range(7):d.text((w*(.11+.13*i),h*.29),'日一二三四五六'[i],'#7a746a',font=font(int(w*.06),'mid'),anchor='mm')
    for q in range(31):
        i,j=(q+2)%7,(q+2)//7;x,y=w*(.11+.13*i),h*(.40+.115*j);d.text((x,y),str(q+1),'#b5231b' if i in(0,6) else '#2a2622',font=font(int(w*.075),'mid'),anchor='mm')
        if 23<=q<=29:a=w*.045;d.line((x-a,y-a,x+a,y+a),fill='#c01a12',width=w//90);d.line((x-a,y+a,x+a,y-a),fill='#c01a12',width=w//90)
def clockf(d,im):
    w,h=im.size;d.ellipse((2,2,w-3,h-3),fill='#efe9d8',outline='#8a7a5a',width=w//40)
    for i in range(12):a=i*np.pi/6;d.text((w/2+w*.38*np.sin(a),h/2-h*.38*np.cos(a)),str(i or 12),'#1c1815',font=font(w//11),anchor='mm')
def news(d,im):
    w,h=im.size;r=G(77);y=h*.04;d.text((w/2,y+h*.05),'晚 报','#1c1815',font=font(int(w*.13),'serif'),anchor='mm');y+=h*.12
    while y<h*.95:
        for k in range(3):
            x=w*(.05+.31*k)
            if r.random()<.93:d.rectangle((x,y,x+w*(.28 if r.random()<.85 else .15),y+h*.006),fill='#5a554d')
        y+=h*.014
        if r.random()<.05:d.text((w*(.2+.6*r.random()),y+h*.03),'紧急通知：不要给敲门的人开门'[:r.integers(6,14)],'#1c1815',font=font(int(w*.05)),anchor='mm');y+=h*.06
def sgn(bg,fg,txt,fs=.62,kind='sans'):
    def f(d,im):w,h=im.size;d.rectangle((0,0,w,h),fill=bg);d.text((w/2,h/2),txt,fg,font=font(int(min(h*fs,w*.92/len(txt))),kind),anchor='mm')
    return f
def all_():
    common();tile('砖',2048,1.92,brick,.02);tile('断面',1024,.8,aggre,.03);tile('白瓷砖',2048,1.6,lambda h,w:tiles(h,w,1150,8,'#dfe3dc',v=.03),.004);tile('地砖',2048,2.4,lambda h,w:tiles(h,w,1160,4,'#b3a992',v=.08,ro=.22,sp=1),.004);tile('水磨石',2048,2.4,lambda h,w:tiles(h,w,1170,2,'#8f8a7e',v=.05,ro=.30,gap=.004,sp=1),.002);tile('地板',2048,1.5,planks,.0028);tile('绒',1024,.16,cord,.0016);tile('发丝',1024,.085,hairt,.0012);tile('叶',256,.1,leaf,.001);tile('灰',1024,.9,ashs,.02);tile('花布',1024,.9,floral,.0004);tile('铺路砖',2048,2.4,pave,.012)
    single();paper('合影',photo,1200,800,.9,930,'#b8a27e',.35,.3,.0008);paper('日历',cal,840,1160,.42,931,'#f2ecdc',.8,.2);paper('钟面',clockf,700,700,.30,932,'#efe9d8',.5,.1,.0002);paper('报纸',news,1000,1400,.38,933,'#c9bfa4',.9,.5,.002)
    paper('楼号',sgn('#2b5c8a','#eef2ee','3'),400,400,.36,934,'#2b5c8a',.5,.7,.001);paper('门牌',sgn('#2b5c8a','#eef2ee','301'),500,260,.14,935,'#2b5c8a',.35,.3,.0004);paper('小卖部',sgn('#a3271f','#f0d060','利民小卖部'),2400,480,5.6,936,'#a3271f',.5,.8,.004);paper('标语',sgn('#a3271f','#efe3c0','入夜不出门　敲门不要应'),3000,300,11.,937,'#a3271f',.85,.6,.03)
    r=G(5);A=[(stamp('专业开锁\n138××××2046',64,'#1d3a7a',1,fr=True),2.05,1.62,7),(stamp('疏通下水道',80,'#9a1f18',2),2.75,1.36,-5),(stamp('修锁换锁 随叫随到',50,'#1d3a7a',4,.6),3.55,.95,3),(stamp('高价收长发',64,'#9a1f18',5,.6),1.2,1.75,-8),(stamp('办证',90,'#1a1a1a',6,.75),3.05,1.95,12)]
    S=[(sticker([('高价回收',90,'#c01a12'),('旧冰箱 彩电 洗衣机',38,None),('随叫随到',44,None)],420,260,'#e8d24a','#1a1a1a',3,.35),2.45,1.95,-5),(sticker([('通  知',56,'#b01d16'),('天黑以后不要下楼',36,None),('有人敲门先别开',36,None),('居委会',30,None)],400,340,'#efe9d8','#26211c',8,.12),4.02,1.62,2),(sticker([('送水到家',70,'#ffffff')],360,180,'#2f6fa8','#fff',9,.45),1.65,1.25,9)]
    # 门这面墙：u 从最里面(z=-6)往外
    wall('门墙',7.6,2.98,560,21,ads=A,stk=S,hand=[(4.2,1.15,.22,.35,.5),(5.75,1.2,.18,.3,.45)],peel=.55);wall('楼道后墙',5.6,2.98,520,22,peel=.75,ads=[(stamp('此处禁止堆放杂物',70,'#9a1f18',11,.8),3.6,1.75,0)],stk=[(sticker([('家电维修',80,'#c01a12')],400,170,'#f0ead8','#111',12,.3),4.4,1.45,4)]);wall('破墙',5.7,2.98,400,23,line=0,up='#bdb39a',peel=1.2,old=1.2);wall('家墙',5.9,2.98,520,24,line=0,up='#cfc0a0',low='#fff',peel=-3.2,old=.5);wall('家墙2',7.6,2.98,460,25,line=0,up='#cfc0a0',peel=-3.2,old=.45)
def small():
    tile('石砖',2048,2.6,lambda h,w:brick(h,w,1990,6,12,'#9d9689','#4f493f'),.010)
    for i,(n,t,b,f) in enumerate((('包子铺','老王包子铺','#1f4a4a','#e8c060'),('小炒','家常小炒','#6a2a20','#f0dca0'),('面包房','麦香面包房','#3a2a20','#f0dca0'),('文具','晨光文具','#2a4a6a','#f2eee0'))):paper(n,sgn(b,f,t),1200,260,3.0,960+i,b,.6,.35,.002)
def outside(ash):facade('外墙1',18,28,70,1601,'#8f877a');facade('外墙2',18,28,70,1602,'#7d8078');facade('外墙3',18,28,70,1603,'#97806a');street(ash=ash)
