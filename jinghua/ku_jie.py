# 场景库：街口（超市抢购 / 五金店装车）、海滨夜市、港口下沉。python3 ku_jie.py 名字 宽 高 采样
from ku_base import *
def rp(k,near=0):  # 把第 k 组小人摆进去
    if DY:return
    import shutil;shutil.copy(f'{HERE}/ren_f{k}.npz',f'{HERE}/ren_{k}.npz');RN.KEEP=None;ren(k,near=near)
def sg(name,t,bg,fg='#fff6e0',w=3.,e=None):
    im=Image.new('RGB',(1500,325),bg);d=ImageDraw.Draw(im);d.rectangle((12,12,1487,312),outline=fg,width=8);d.text((750,158),t,fg,font=F(230),anchor='mm');sign_(name,im,w,**({'e':e} if e else {}))
STATE={}
def base(s):t=Scn(T(0,Yg,0),0);t.buf=s.buf;return t
def swap(o,n):d=dict(o);d
def pai_(s,name,w=5.8,h=1.26,x=.55):  # 屋檐上立着的大招牌
    g=s.at(x,Yg+4.45,-7.75,-.12);g.b('铁漆',w+.16,h+.16,.10,0,0,-.07,c='#d8d4c8',bv=.02);g.pic(name,w,h,0,0,.0,n=3);[g.b('旧铁',.08,1.5,.08,e*w*.36,-.9,-.16) for e in(-1,1)]
def chaoshi():
    sg('惠民招牌','惠民超市','#b8241c',w=6.4,e=(.5,.5,.5));s=Scn(near=0);guang.CL=1;guang.scene(s);pai_(s,'惠民招牌');q=Q(5)
    for i in range(46):
        x,z=q.uniform(-6.5,7),q.uniform(-8,5);g=s.at(x,Yg+.02,z,0,q.random()*6)
        if i%4==0:carton(s.at(0,Yg,0),x,0,z,q.random()*6)
        elif i%4==1:[g.c('塑',.045,.26,.10*j,.05,.02*j,rx=PI/2,c=['#8fc4d8','#c8e0e8','#5aa0c0'][j%3]) for j in range(4)]
        elif i%4==2:g.add('布',soft(.34,.16,.24,1.2,0,i,.02),['#f0ece0','#e0b84a','#c8503a'][i%3],T(0,.08,0))
        else:g.b('纸板',.4,.03,.5,0,.02,0)
    for x,z,a,dn in((2.6,-6.2,.5,0),(-4.3,-3.,2.2,1),(4.6,.4,1.4,0),(-2.,2.9,.2,1)):  # 购物车
        g=s.at(x,Yg+(.32 if dn else 0),z,0,a) if not dn else s.at(x,Yg+.30,z,0,a).at(0,0,0,0,0,PI/2)
        for y in np.linspace(.45,.95,6):g.t('铁',[(-.27,y,-.42),(.27,y,-.42),(.27,y,.42),(-.27,y,.42),(-.27,y,-.42)],.010,seg=5)
        for u in np.linspace(-.27,.27,6):[g.t('铁',[(u,.45,e*.42),(u,.95,e*.42)],.007,seg=5) for e in(-1,1)]
        for u in np.linspace(-.42,.42,8):[g.t('铁',[(e*.27,.45,u),(e*.27,.95,u)],.007,seg=5) for e in(-1,1)]
        [g.c('黑胶',.07,.04,a_,.07,b_,rz=PI/2) for a_ in(-.24,.24) for b_ in(-.36,.36)];[g.t('铁',[(a_,.1,b_),(a_,.45,b_)],.012) for a_ in(-.24,.24) for b_ in(-.36,.36)];g.t('塑',[(-.28,1.02,-.5),(.28,1.02,-.5)],.02,c='#c8302a')
        if not dn:[g.b(['纸板','塑','布'][j%3],.2,.22,.24,-.12+.24*(j%2),.6+.22*(j//4),-.25+.25*(j%3),c=[None,'#3a7ab8','#e0b84a'][j%3],bv=.02) for j in range(8)]
    s.flush();light([-.55,.70,.42],(1.,.72,.42),13800.,(.42,.42,.44),(.62,.74,.92),110,1.9,.42)
    [sph_light(p,.05,(1.,.68,.34),320) for p in((-1.2,Yg+2.6,-10.2),(-3,Yg+2.6,-10.2),(.8,Yg+2.6,-10.2))];rp(2);return (0,0,(-.2,Yg+1.1,-3.9),26.5,.56,.10,30.5,.10,1.5)
def zhuangche():
    sg('五金招牌','五金建材','#1f4f7a',w=6.4,e=(.35,.35,.35));s=Scn(near=0);guang.CL=1;guang.scene(s);pai_(s,'五金招牌');truck(base(s),3.6,1.9);b=base(s)
    for i,(x,z,c) in enumerate(((-.9,-6.9,'#2458a0'),(-.3,-6.9,'#2458a0'),(.3,-6.9,'#c89a20'),(-.6,-6.4,'#2458a0'),(.05,-6.35,'#2458a0'),(-3.9,-6.2,'#c89a20'),(1.95,-4.6,'#2458a0'),(-3.3,-6.4,'#2458a0'))):drum(b,x,0,z,c)
    g=b.at(-1.0,.0,-3.4,0,.3)
    for i in range(0 if DY else 5):[g.c('木',.42,.04,0,.44,e*.2,rx=PI/2,c='#c79a62',seg=36) for e in(-1,1)] if i==0 else g.c('铁',.27,.05,0,.44,-.18+.08*i,rx=PI/2,c='#8f9498',seg=36)
    for i in range(12):carton(b,-4.9+.55*(i%3),.32*(i//6),-3.2+.5*((i//3)%2),.1*i)
    for i in range(9):b.t('铁',[(-5.4,.06+.07*(i//5),-1.6+.09*(i%5)),(-2.2,.06+.07*(i//5),-1.3+.09*(i%5))],.035,c='#8f9498')
    s.flush();light([-.50,.62,.52],(1.,.70,.40),13800.,(.42,.42,.44),(.62,.74,.92),110,1.9,.40);[sph_light(p,.05,(1.,.68,.34),320) for p in((-1.2,Yg+2.6,-10.2),(.8,Yg+2.6,-10.2))];rp(3);return (0,0,(.2,Yg+1.75,-2.0),23.,.50,-.14,30.5,.10,1.5)
def sea(s,y0,z1,lv,x=60,far=1,murky=1,amp=1.):
    """海面：从 z1 往远处一直铺，近岸细浪，远处大浪"""
    for a0,a1,n in((z1-42,z1,520),(-900,z1-42,420)):
        X=x if n==520 else 700;a,b=np.meshgrid(np.linspace(-X,X,620),a1-(a1-a0)*np.linspace(0,1,n)**(1. if n==520 else 1.8),indexing='ij');d=np.clip((z1-b)/14,0,1);y=lv+amp*(.05+.30*d)*(np.sin(a*.35+b*.9+1.2*np.sin(a*.17))+.6*np.sin(a*-.8+b*1.7+1.)+.35*np.sin(a*2.1+b*2.6))*.5+amp*.02*np.sin(a*5.1+b*4.3+2*np.sin(a*1.7));m=sheet(np.stack([a,y,b],-1));m=m if m.n[:,1].mean()>0 else sheet(np.stack([a,y,b],-1),flip=True);s.add('海面' if murky else '水面',m)
def lamp(s,x,z,rot=0.,h=4.6,on=1):
    g=s.at(x,Yg,z,rot);g.l('铁漆',[(.09,0),(.05,h),(0,h+.05)],c='#3f4a52',seg=14);g.add('暖灯' if on else '塑',lathe([(0,-.2),(.17,-.05),(.17,.1),(0,.22)],18),None,T(0,h+.2,0))
def haibin():
    """海滨夜市：地砖广场，海在上边，水已经漫到脚踝"""
    s=Scn(near=0);q=Q(4);s.add('铺路砖',quad((-30,Yg,16),(60,0,0),(0,0,-22.6),1,(60,22.6)),(.95,.88,.80));lv=Yg+.17
    for i in range(30):s.b('水泥',1.9,.42,.5,-29+i*2,Yg-.02,-6.7,bv=.05,wear=1.3,c=(1.3,1.25,1.15))
    for i in range(16):
        x=-28+i*3.7;s.c('铁漆',.05,1.0,x,Yg+.5,-6.6,c='#d8dcdc')
    [s.t('铁漆',[(-28,Yg+h,-6.6),(28,Yg+h,-6.6)],.035,c='#d8dcdc') for h in(.55,1.0)]
    s.add('断面',quad((-700,Yg-5,-6.9),(1400,0,0),(0,0,-900)),(.35,.32,.28))
    C5=(['#d0342a','#e8a030','#7aa040'],['#e8702a','#d8c040'],['#b83a5a','#e8e0c0','#d08a30'],['#5a9a40','#e0502a'])
    for i,(x,z,ry) in enumerate(((-9,1.2,.1),(-3,2.2,-.1),(4,1.4,.05),(10,2.4,-.12),(-13.5,3.6,.3),(15,3.2,-.3))):
        stall(s,x,z,ry,C5[i%4],['#c8402f','#2f6a9a','#e0a030','#3f8a5a'][i%4],um=(['#d8402f','#2f78b0','#e8a828','#3f8f60'][i%4],'#f4ecd8'),seed=i);sph_light((x,Yg+2.0,z+.1),.07,(1.,.60,.26),900)
    # 灯串
    for j,z in enumerate((-3.4,3.9)):
        for i in range(7):
            x0=-21+i*6;u=np.linspace(0,1,9);P=np.stack([x0+6*u,Yg+4.0-2.4*u*(1-u),z+0*u],-1);s.t('黑胶',P,.012,seg=5);[s.add('暖灯',lathe([(0,-.09),(.075,0),(0,.09)],10),None,T(*(p-[0,.1,0]))) for p in P[:-1]];s.c('铁漆',.05,4.0,x0,Yg+2,z,c='#3f4a52')
        for x in(-12,-4,4,12):sph_light((x,Yg+3.5,z),.10,(1.,.62,.28),950)
    # 漂起来的塑料凳、桌子
    for i in range(0 if DY else 34):
        x,z=q.uniform(-15,15),q.uniform(-3,7.5)
        if min(np.hypot(x-a,z-b) for a,b in((-9,1.2),(-3,2.2),(4,1.4),(10,2.4)))<1.5:continue
        g=s.at(x,lv+.02,z,q.normal(0,.5) if i%3 else PI/2,q.random()*6,q.normal(0,.4));c=['#d8302a','#2f68b8','#e8b82a'][i%3];g.b('塑',.32,.03,.32,0,.40,0,c=c,bv=.012);[g.t('塑',[(a*.17,0,b*.17),(a*.13,.40,b*.13)],.018,c=c) for a in(-1,1) for b in(-1,1)]
    s.flush();s=Scn(near=0)
    if DY:light([-.5,.42,-.6],(.62,.72,1.),800.,(.05,.06,.09),(.09,.12,.20),110,1.9,0.);L.murk(C.c_float(.35),fp(f32([.02,.055,.07])));return
    sea(s,0,-6.3,Yg-.12,60,amp=1.);a,b=np.meshgrid(np.linspace(-30,30,900),np.linspace(-6.4,16,420),indexing='ij');y=lv+.030*np.sin(b*2.1+a*.5+1.5*np.sin(a*.6))+.018*np.sin(a*3.1-b*2.7)+.009*np.sin(a*8+b*7);m=sheet(np.stack([a,y,b],-1));m=m if m.n[:,1].mean()>0 else sheet(np.stack([a,y,b],-1),flip=True);s.add('水面',m)
    for i,z in enumerate((-6.1,-4.7,-2.5,.2)): # 一道道涌上来的浪花
        x=q.uniform(-28,28,26000);x=x[np.sin(x*1.9+2*np.sin(x*.7+i))+.6*np.sin(x*4.3+i)>-.2-.1*i];w=.7*np.sin(x*.45+i*2)+.35*np.sin(x*1.3+i);blobs(s,np.stack([x,lv+.03+.02*q.random(len(x)),z+w+np.abs(q.normal(0,.22+.05*i,len(x)))],-1),(.008+.022*q.random(len(x))**2)) if 1 else 0
    s.flush();light([-.5,.42,-.6],(.62,.72,1.),800.,(.05,.06,.09),(.09,.12,.20),110,1.9,0.);L.murk(C.c_float(.35),fp(f32([.02,.055,.07])));rp(1);return (0,0,(0,Yg+.9,-1.6),31.,.47,.06,30.5,.10,2.6)
def gangkou():
    """港口街面裂开，右半边往下沉，海水漫进来"""
    s=Scn(near=0);q=Q(9);zz=np.linspace(-32,16,90);cx=1.2+.9*np.sin(zz*.7)+.5*np.sin(zz*1.9+1)+.25*np.sin(zz*4.3)
    def part(x_,sgn,M):
        a=np.linspace(0,1,120)[:,None]**1.5;X=cx[None]+sgn*a*x_;V=np.stack([X,0*X,np.broadcast_to(zz,X.shape)],-1);m=sheet(V);m=m if m.n[:,1].mean()>0 else sheet(V,flip=True);s.add('沥青',m,(1.15,1.15,1.2),M);E=np.stack([np.stack([cx,0*zz-h,zz],-1)+[sgn*.10*h*np.sin(3*h),0,0] for h in(0,.4,.9,1.8,3.)],0);[s.add('断面',sheet(E,flip=f),(.75,.60,.46),M) for f in(False,True)]
        g=Scn(M,0);g.buf=s.buf
        for z in np.arange(-30,14,4.):g.b('线',.16,.012,2.,sgn*6.5,.008,z);g.b('线',.16,.012,2.,sgn*10.5,.008,z)
        return g
    A=part(30,-1,T(0,Yg,0));s0=s;s=Scn(near=0) if DY else s;B=part(30,1,T() if DY else T(1.1,Yg-1.15,0)@R('z',-.075)@R('x',.02))
    for g,sg_ in((A,-1),(B,1)): # 裂缝边上掉的碎块
        for i in range(46):z=q.uniform(-20,10);x=np.interp(z,zz,cx)+sg_*abs(q.normal(0,.7));k=.12+.5*q.random()**2;g.b('断面' if i%2 else '沥青',k,k*.5,k*.8,x,k*.1,z,q.normal(0,.3),q.random()*6,q.normal(0,.3),c=(1.2,1.1,1.))
        for i in range(12): # 岔开的小裂缝
            z=q.uniform(-18,9);x=np.interp(z,zz,cx);P=[np.array([x,.006,z])];a=q.normal(0,.5)+(PI if sg_<0 else 0)
            for j in range(9):a+=q.normal(0,.4);P.append(P[-1]+np.array([np.cos(a),0,np.sin(a)])*q.uniform(.3,.7))
            g.t('黑胶',P,np.linspace(.055,.006,10),seg=5)
    BS=s;s=s0
    for i,(x,z,r_) in enumerate(((-5.5,-14,PI/2),(-9,-9,PI/2+.1),(-12.5,2,PI/2),(-7.2,6.5,1.9),(-13,-15,PI/2))):t=Scn(T(x,Yg,z)@R('y',r_),0);t.buf=s.buf;che(t,0,0,0,zc.CJ[i*3%10],i%3,seed=i)
    for i,(x,z,r_) in enumerate(((5.2,-3,PI/2+.3),(9.5,-9,PI/2),(6.6,-13,1.2),(11.5,3,PI/2+.2),(4.2,5,2.2))):t=Scn(B.M@T(x,.0,z)@R('y',r_),0);t.buf=BS.buf;che(t,0,0,0,zc.CJ[(i*3+1)%10],i%3,seed=i+9)
    cc=['#b8432f','#2f6a9a','#d89a2a','#3f7a5a','#9a9fa2']
    for i in range(18):cont(s,T(-20+(i%6)*2.75,Yg+1.32+2.65*(i//6),-24),cc[(i*7)%5])
    for i in range(12):cont(BS,B.M@T(8+(i%4)*2.75,1.32+2.65*(i//4),-20+(i%3)*.4)@R('z',.05*(i%3))@R('y',.06*(i%4)),cc[(i*3+1)%5])
    [cont(BS,B.M@T(x,1.,z)@R('y',a)@R('z',b),cc[k]) for x,z,a,b,k in((13.5,-3,.7,.25,0),(9,-15.5,1.3,-.2,2))]
    # 门吊
    g=s.at(-16,Yg,-17,0,0,.0);[g.b('干漆',.7,17,.7,a,8.5,b,c='#d8602a',bv=.05) for a in(-6,6) for b in(-3,3)];[g.b('干漆',.6,.9,7,a,15.8,0,c='#d8602a') for a in(-6,6)];[g.b('干漆',30,1.2,.7,4,17.2,b,c='#d8602a',bv=.05) for b in(-1.4,1.4)]
    lamp(s,-3.6,-4,.0,6.5,0);lamp(s,-3.4,5,.0,6.5,0);h=B.at(3.2,0,-8,.05,0,-.22);h.l('铁漆',[(.09,0),(.05,6.5),(0,6.55)],c='#3f4a52',seg=14)
    s.add('断面',quad((-700,Yg-7,40),(1400,0,0),(0,0,-900)),(.35,.32,.28));s.flush();s=Scn(near=0)
    if DY:STATE['B']={k:join(v) for k,v in BS.buf.items()};STATE['cx']=(zz,cx);light([-.6,.5,.45],(1.,.70,.42),11000.,(.40,.42,.45),(.56,.66,.80),110,1.9,0.);L.murk(C.c_float(.55),fp(f32([.05,.17,.17])));return
    a,b=np.meshgrid(np.linspace(-.6,60,700),np.linspace(-33,20,520),indexing='ij');y=Yg-1.25+.10*np.sin(a*.9+b*.6+1.3*np.sin(b*.5))+.06*np.sin(a*-1.7+b*2.1)+.03*np.sin(a*4+b*3.6);m=sheet(np.stack([a,y,b],-1));m=m if m.n[:,1].mean()>0 else sheet(np.stack([a,y,b],-1),flip=True);s.add('海面',m);sea(s,0,-32.5,Yg-1.2,200,amp=2.)
    n=60000;z=q.uniform(-32,14,n);x=np.interp(z,zz,cx)+.9+np.abs(q.normal(0,.35,n))+.0;blobs(s,np.stack([x,Yg-1.2+.09*q.random(n),z],-1),(.015+.05*q.random(n)**2))
    x=q.uniform(2,24,70000);z=q.uniform(-30,13,70000);k=np.abs(np.sin(x*.7+z*.5+1.6*np.sin(z*.6)+np.sin(x*.4)))<.05;blobs(s,np.stack([x[k],Yg-1.14+.05*q.random(k.sum()),z[k]],-1),(.02+.04*q.random(k.sum())))
    s.flush();light([-.6,.5,.45],(1.,.70,.42),11000.,(.40,.42,.45),(.56,.66,.80),110,1.9,0.);L.murk(C.c_float(.55),fp(f32([.05,.17,.17])));rp(11);return (0,0,(.6,Yg+.2,-4.2),40.,.60,.12,30.5,.10,1.35)
SH={'11海滨':haibin,'12超市':chaoshi,'17装车':zhuangche,'09港口':gangkou}
def go(n,W,H,spp):start_();S=SH[n]();pics(n,S,W,H,spp,None,(45,300,(.13,.17,.25),.8) if n=='11海滨' else (60,300,(.50,.52,.54),.6) if n=='09港口' else None,mb=6)
if __name__=='__main__':go(sys.argv[1],*map(int,sys.argv[2:5]))
