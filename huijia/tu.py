# 镜头 2 3 5 7 8 9 的定格图：python3 tu.py 2 宽 高 光线
import sys,os
TV=sys.argv[:];os.environ.setdefault('SEED','1');sys.argv=[TV[0],'f','0','0','1',*TV[2:]]
sys.modules['__main__'].__dict__['TU']=1
src=open(os.path.dirname(os.path.abspath(__file__))+'/pian.py').read();src=src[:src.index("if MODE=='base':")];exec(compile(src,'pian','exec'))
K=int(TV[1]);import wu
CA={2:((-.6,Y+1.4,-1.9),28.,.50,.30,25.5,.10,1.5),3:((6.2,Y+4.6,4.4),15.,.40,-.42,25.,.09,1.35),5:((6.9,Y+1.0,-6.4),25.,.43,-.42,23.,.07,1.75),7:((-2.1,BF+.70,BZ1-.4),15.,.42,.30,16.,.055,1.12),8:((-.35,.78,.0),12.5,.60,.52,22.5,.035,1.9),9:((-.55,.80,.05),11.5,.50,.62,21.,.04,1.75)}
def door_(s):
    g=s.at(-2.6,0,-.05,0,PI/2);g.b('漆木',1.24,2.14,.10,0,1.07,.03,c='#5a3526');a,b=np.meshgrid(np.linspace(0,1.0,30),np.linspace(0,2.02,50),indexing='ij');pan=lambda x0,x1,y0,y1:.014*np.clip(np.minimum(np.minimum(a-x0,x1-a),np.minimum(b-y0,y1-b))/.03,0,1);g.add('门漆',sheet(np.stack([a-.5,b,.085+pan(.13,.87,.16,.92)+pan(.13,.87,1.04,1.88)],-1),np.stack([a*1.06,b],-1)))
    g.b('铜',.05,.20,.02,.41,1.02,.10);g.t('铜',[(.41,1.05,.11),(.41,1.05,.15),(.30,1.05,.15)],.011);g.c('铜',.028,.02,.41,1.22,.10,rx=PI/2);g.c('铜',.016,.02,0,1.52,.115,rx=PI/2);g.pic('福',.34,.34,0,1.70,.115,rz=PI/4,wav=.003);[g.t('铁',[(.34,1.36,.11),(.44,1.35,.13),(.53,1.37,.10)],.006)]
def room(k):
    guang_mats();s=Scn(near=1);W0,W1,Z0,Z1,HH=-2.6,2.9,-2.2,2.3,2.62;q=np.random.default_rng(3)
    s.add('地板',quad((W0,0,Z1),(W1-W0,0,0),(0,0,Z0-Z1),1,(W1-W0,Z1-Z0)));s.add('水泥',quad((-14,-.30,14),(28,0,0),(0,0,-28),1,(28,28)),(.10,.10,.115));s.b('水泥',W1-W0+.3,.26,Z1-Z0+.3,(W0+W1)/2,-.14,(Z0+Z1)/2,bv=.01)
    s.add('家墙',quad((W0,0,Z0),(W1-W0,0,0),(0,HH,0),1,(W1-W0,HH)));s.add('家墙2',quad((W0,0,Z1),(0,0,Z0-Z1),(0,HH,0),1,(Z1-Z0,HH)));s.b('砖',W1-W0+.32,HH+.02,.16,(W0+W1)/2,HH/2,Z0-.085,bv=.006);s.b('砖',.16,HH+.02,Z1-Z0+.16,W0-.085,HH/2,(Z0+Z1)/2-.08,bv=.006);s.b('水泥',W1-W0+.34,.05,.19,(W0+W1)/2,HH+.02,Z0-.085);s.b('水泥',.19,.05,Z1-Z0+.18,W0-.085,HH+.02,(Z0+Z1)/2-.08)
    s.b('水泥',.10,.16,Z1-Z0+.1,W1+.05,.05,(Z0+Z1)/2);s.b('水泥',W1-W0+.2,.16,.10,(W0+W1)/2,.05,Z1+.05)
    s.b('漆木',W1-W0,.10,.02,(W0+W1)/2,.05,Z0+.01,c='#7a4a30');s.b('漆木',.02,.10,Z1-Z0,W0+.01,.05,0,c='#7a4a30');door_(s)
    # 后墙：窗、柜子、电视、照片
    g=s.at(1.35,1.45,Z0+.02);g.b('漆木',1.6,1.25,.05,0,0,0,c='#6d4a30');g.b('窗天',1.46,1.11,.02,0,0,.026);[g.b('漆木',.05,1.15,.05,e,0,.035,c='#6d4a30') for e in(0,)];g.b('漆木',1.5,.05,.05,0,.18,.035,c='#6d4a30')
    for e in(-1,1):u,v=np.meshgrid(np.linspace(0,1,40),np.linspace(0,1,12),indexing='ij');cw=.42 if k==8 else .84;g.add('布',sheet(np.stack([e*(.98-u*cw),.78-v*1.65,.10+.035*np.sin(u*30)*(.5+.5*v)],-1)),'#b98a4a')
    g.t('铁',[(-1.05,.80,.10),(1.05,.80,.10)],.014)
    cabinet(s,-.95,Z0+.26,0,1.5,.52,.44,c='#8a5636',nd=3);tv(s,-1.05,.54,Z0+.24,.1);thermos(s,-.42,.54,Z0+.28);pot(s,-1.85,Z0+.32,.55,4,y=0);s.pic('合影',.42,.30,-.35,1.75,Z0+.004);s.pic('日历',.34,.48,-1.95,1.62,Z0+.004);s.pic('钟面',.32,.32,.12,2.12,Z0+.006)
    shelf(s,W1-.22,-1.2,-PI/2,1.2,1.15,.34,n=3);rug=np.meshgrid(np.linspace(-1,1,50),np.linspace(-1,1,40),indexing='ij');s.add('绒',sheet(np.stack([.95+rug[0]*1.05,.012+.006*np.sin(rug[0]*9+rug[1]*4),.55+rug[1]*.8],-1),flip=True),'#7c3f3a')
    table(s,1.45,.9,.95,.6,.44,.12,c='#a8703f');bowl(s,1.3,.445,.85,1.2,fill='#e6dcc0');bottle(s,1.65,.445,1.0,.24,'#3f7a5a');chair(s,2.2,1.6,-2.3,c='#b0784a')
    bulb(s,.3,2.15,.2,.5,1);dw=s.at(1.9,0,-1.0,0,.4);dw.l('塑',[(0,0),(.09,0),(.12,.05),(.115,.05),(.08,.015),(0,.015)],c='#d8506a',seg=28);dw.l('哑',[(0,.03),(.06,.03),(.095,.02)],c='#7a5030',seg=20)
    if k==8:sofa(s,-1.42,.06,PI/2+.05,c='#3f6a63',w=1.9);[s.t('黑胶',[(-.55+.0*i,.004,z),(-.1,.004,z+.03)],.006,c='#40342c') for i,z in enumerate((-.62,.70))];carton(s,-1.9,0,-1.3,.5,.5,.36,.4);chair(s,.5,1.75,2.2,rz=0,c='#c88a4a')
    else:sofa(s,W0+.56,-.02,PI/2,c='#3f6a63',w=1.9);carton(s,-2.05,.50,.45,.4,.44,.30,.34);carton(s,-2.08,.50,-.35,1.1,.5,.34,.36);chair(s,-1.55,.95,2.6,c='#c88a4a');cushion(s,-1.62,.10,-.55,1.2,.4,.2)
    s.flush();sky((.05,.055,.07),(.10,.12,.16),0.)
    if k==8:rect_light((5.2,5.4,4.6),(1.3,0,-1.5),(-.7,1.3,-.6),(1.,.82,.60),44.);rect_light((1.35,1.5,Z0+.20),(.68,0,0),(0,.5,0),(.80,.90,1.),14.);sph_light((.3,2.10,.2),.05,(1.,.76,.46),260)
    else:rect_light((5.2,5.4,4.6),(1.3,0,-1.5),(-.7,1.3,-.6),(.62,.74,1.),17.);rect_light((1.35,1.5,Z0+.22),(.09,0,0),(0,.5,0),(1.,.80,.5),42.);sph_light((.3,2.10,.2),.05,(1.,.70,.38),520)
    return s
def guang_mats():
    start();mat('石砖','石砖');mat('瓦','灰墙');mat('车漆',ro=.35,coat=.6);mat('窗天',c='#dfe8f0',ro=.6,e=(.42,.47,.54));mat('污',c='#1d1a17',ro=.35);L.grime(C.c_float(.55));mat('板','铁漆',ro=.7)
import wu;from wu import *
DG7=T(BX-1.12,BF,BZ0+1.12)@R('y',-.10)@R('x',-.20)@Sc(1.16)
def go4(k):
    if k<8:
        import guang
        guang.CL=1;RN.BELT=0;SKIPB.add((1,1,2));start();s=Scn(near=0);mat('石砖','石砖',bump=1.6);mat('瓦','灰墙',ro=.9,bump=2.);mat('污',c='#1d1a17',ro=.35);mat('车漆',ro=.35,coat=.6);mat('板','铁漆',ro=.7);L.grime(C.c_float(1.))
        for n in('包子铺','小炒','面包房','文具'):mat(n,n)
        jie.outmats();guang.scene(s);balcony(s);stall(s,-4.9,3.3,PI/2+.08,('#5a9a30','#d8c23a','#b8402a'),'#2f6a5a',('#2f6f9a','#f0ead8'),0,2)
        for q in ST:stall_t(s,*q[:-1],0. if k<7 else 1.,0. if k<7 else 1.)
        horns(s,6.7,4.7);ebike(s,-3.2,-4.4,.5,'#d8dcd8');ebike(s,2.4,-7.0,1.4,'#b8352c');ebike(s,3.3,-7.1,1.5,'#3f6f9a');ebike(s,-8.6,-1.9,.1,'#e8e4da');ebike(s,8.6,3.2,1.7,'#30343a')
        if k in(2,3,5):chair_(s,1.6,.6,.9,0);trike_(s,-1.4,-2.8,.8,0,0,0)
        s.flush();f_=1.2;sky((.42*f_,.40*f_,.37*f_),(.74*f_,.82*f_,.96*f_),0.);D=nz([-.50,.80,-.36]) if k!=7 else nz([-.46,.62,.62]);c=np.array([0,Y,0])+D*90;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(c,u*1.6,-v*1.6 if np.cross(u,v)@D>0 else v*1.6,(1.,.67,.38),11500.*(1 if k!=7 else .8));L.gob(C.c_float(.5 if k!=7 else .3),fp(f32(D)))
        for x,z,I in((-1.2,-10.3,700),(-11.5,-4.6,260),(-11.5,2.,260),(14.3,.3,420),(14.3,-6.6,260)):sph_light((x,Y+2.6,z),.05,(1.,.62,.28),I)
        dog(T(BX-.12,BF+.463,BZ1-.44)@R('y',.5)@Sc(1.16) if k!=7 else DG7)
    else:
        RN.BELT=0;room(k);dog(T(.35,.0,1.05)@R('y',-PI/2-.1)@Sc(1.12) if k==8 else T(-.25,.0,1.05)@R('y',-PI/2+.25)@Sc(1.12))
    if k==7:
        h=RN.LOAD(7)['hand.m'][:2,:3,3];c=(DG7@[0,.60,.29,1])[:3];m=(h[0]+h[1])/2;put(tube(spline([c,(c+m)/2-[0,.05,0],h[0],h[1],h[1]-[0,.25,-.05]],24),.013,8),'漆木',None,hexc('#b3201c'))
    RN.KEEP=None;RN.FINE={2:1.3,3:1.,5:1.3,7:1.}.get(k,.8);RN.ren(k,near=0)
    L.neeall(1);print(L.build(),flush=True);t,Di,pt,yw,fv,ap,ex=CA[k];t=np.array(t);E_=t+Di*np.array([np.sin(yw)*np.cos(pt),np.sin(pt),np.cos(yw)*np.cos(pt)]);a=shoot(E_,t,fv,W,H,SPP,ap,Di,seed=SEED)
    np.savez(f'{HERE}/raw_T{k}_{SEED}.npz',*[q.astype(np.float32 if i==0 else np.float16) for i,q in enumerate(a)],ex=ex,spp=SPP);cv2.imwrite(f'{HERE}/T{k}.jpg',film(clean(a),ex)[...,::-1],[1,95])
go4(K)
