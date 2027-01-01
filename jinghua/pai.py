import sys,time,tie2
from lou import *
import jie,guang
from ren import ren
def start(outs=0):
    L.reset();mats_();print('贴图好了',flush=True)
def mats_():
    import tie,jin,pickle,hashlib
    h=hashlib.md5(open(HERE+'/tie.py','rb').read()+open(HERE+'/tie2.py','rb').read()).hexdigest()[:8];f=f'{HERE}/tc_{h}.pkl'
    if os.path.exists(f):
        for a in pickle.load(open(f,'rb')):
            n,w_,hh,c,g,hs,wm,hm,wr=a;i=TEXN.setdefault(n,len(TEXN));L.tex(i,w_,hh,fp(c),fp(g),C.c_float(hs),C.c_float(wm),C.c_float(hm),wr)
    else:
        rec=[];real=L.tex
        def rt(i,w_,hh,c,g,hs,wm,hm,wr):
            real(i,w_,hh,c,g,hs,wm,hm,wr);cc=np.ctypeslib.as_array(C.cast(c,C.POINTER(C.c_uint8)),(hh,w_,4)).copy();gg=np.ctypeslib.as_array(C.cast(g,C.POINTER(C.c_uint16)),(hh,w_)).copy();rec.append([[k for k,v in TEXN.items() if v==i][0],w_,hh,cc,gg,hs.value,wm.value,hm.value,wr])
        class X:
            def __getattr__(s,k):return rt if k=='tex' else getattr(L,k)
        jin.L=X();tie2.all_();tie2.small();tie2.outside([(48,11),(38,13.5),(30,16.5),(27,18.4)]);jin.L=L;pickle.dump(rec,open(f,'wb'),4)
    mats();mat('头发','发丝',ro=.95,f0=.032,bump=1.6);mat('眼',ro=.12,f0=.045);mat('刀',c='#e8ecee',ro=.38,me=.55,f0=.3);
SEED=int(os.environ.get('SEED','1'))
W_,H_,SP=(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (960,540,24)
def out(name,a,ex,**k):
    if 'SEED' in os.environ:np.savez(f'{HERE}/raw_{name}_{SEED}.npz',*[q.astype(np.float32 if i==0 else np.float16) for i,q in enumerate(a)],ex=ex,spp=SP);return
    np.savez('/tmp/raw_'+name,*a);x=film(clean(a),ex,**k);cv2.imwrite(f'{HERE}/{name}.jpg',x[...,::-1],[1,95]);return x
def near():
    s=Scn(near=1);return s
WARM=np.array([1.,.74,.48]);HALL=np.array([.92,1.,.70]);COOL=np.array([.42,.62,1.])
def go(kind):
    t=time.time();start();s=near()
    if kind=='A':
        corridor(s,0,ext=2.2,home=1);frame(s);leaf_door(s,0.);home(s,ext=1.5);s.flush();ren(5);sky((0,0,0),(0,0,0),.02,(1,.98,.92))
        sph_light((-4.0,2.52,-2.0),.03,HALL,1500);sph_light((.05,2.32,-1.5),.035,WARM,1800);rect_light((-6.9,2.55,-4.0),(.0,.5,.0),(0,0,1.0),COOL,6.);rect_light((-5.6,2.2,1.9),(.6,0,.5),(0,.6,0),(.72,.84,1.),1.5);rect_light((-2.86,2.30,-1.0),(0,0,.46),(-.06,.14,0),WARM,13.)
        L.neeall(1 if kind in 'AB' else 0);print(L.build(),'三角形',time.time()-t,flush=True);a=shoot((-4.42,1.50,1.42),(-3.38,1.33,-1.05),42,W_,H_,SP,.016,2.5,seed=SEED);out('A',a,1.25)
    if kind=='B':
        corridor(s,0,ext=1.5,home=1);frame(s);leaf_door(s,-1.95);home(s,ext=3.4);s.flush();ren(7);sky((0,0,0),(0,0,0),.012,(1,.95,.85));sph_light((-4.0,2.52,-2.0),.03,HALL,700);sph_light((.05,2.32,-1.5),.035,WARM,2300);sph_light((5.6,2.40,-2.2),.03,WARM,1500);rect_light((.6,2.1,2.6),(1.0,0,.3),(0,.5,.1),(1.,.86,.70),15.);rect_light((.3,2.78,-4.0),(1.6,0,0),(0,0,1.3),(1.,.80,.58),1.6)
        L.neeall(1 if kind in 'AB' else 0);print(L.build(),'三角形',time.time()-t,flush=True);a=shoot((-.35,1.42,3.05),(-1.02,1.22,-1.1),35,W_,H_,SP,.014,4.2,seed=SEED);out('B',a,1.25)
    if kind=='C':
        jie.outmats();s.near=0;shell(s);frame(s);leaf_door(s,0.);home(s);jie.street(s);s.flush();ren(1,near=0,cars=[(9.5,6.2),(14.5,8.5),(-13.5,4.9),(-20.5,9.8),(7.4,12.6)]);sky((.006,.009,.015),(.016,.028,.052),.0022,(.75,.88,1.))
        for k in(-2,-1,1,2):sph_light((-4.0,k*FH+2.52,-2.0),.03,HALL,[500,900,0,700,420][k+2])
        sph_light((-4.0,2.52,-2.0),.03,HALL,2200);sph_light((.05,2.32,-1.5),.035,WARM,4600);sph_light((5.6,2.40,-2.2),.03,WARM,3000);rect_light((.4,2.75,-3.2),(2.2,0,0),(0,0,1.8),WARM,1.6);rect_light((5.7,2.75,-3.2),(1.9,0,0),(0,0,1.8),WARM,1.1);sph_light((4.6,-FH+2.3,-3.2),.05,(1.,.10,.06),260);sph_light((1.,FH+1.2,-3.4),.04,COOL,160);sph_light((6.2,2*FH+1.2,-3.4),.04,COOL,120)
        rect_light((-60,70,60),(-9,0,-9),(0,9,0),(.40,.60,1.),78.);[sph_light((x,jie.Y+6.25,z),.10,(1.,.62,.26),I) for x,z,I in((-14.65,8.4,5200),(16.15,17,1800),(27.35,4.2,4500))]
        L.neeall(1 if kind in 'AB' else 0);print(L.build(),'三角形',time.time()-t,flush=True);e=np.array([-.4,-1.9,1.]);yw,pt,D=-.13,.21,40
        a=shoot(e+D*np.array([np.sin(yw)*np.cos(pt),np.sin(pt),np.cos(yw)*np.cos(pt)]),e,25,W_,H_,SP,.05,40,seed=SEED);out('C',a,1.6)
def goD(ppl=True):
    start();s=Scn(near=0);mat('石砖','石砖',bump=1.6);mat('瓦','灰墙',ro=.9,bump=2.);mat('污',c='#1d1a17',ro=.35);L.grime(C.c_float(1.))
    for n in('包子铺','小炒','面包房','文具'):mat(n,n)
    jie.outmats();guang.scene(s);s.flush();sky((.42,.40,.37),(.74,.82,.96),0.);Y=jie.Y
    D=nz([-.50,.80,-.36]);c=np.array([0,Y,0])+D*90;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(c,u*1.6,-v*1.6 if np.cross(u,v)@D>0 else v*1.6,(1.,.66,.36),11500.);L.gob(C.c_float(.90),fp(f32(D)))
    for x,z,I in((-1.2,-10.3,700),(-11.5,-4.6,260),(-11.5,2.,260),(14.3,.3,420),(14.3,-6.6,260)):sph_light((x,Y+2.6,z),.05,(1.,.62,.28),I)
    L.neeall(1);print(L.build(),flush=True);L.freeze();pt,Di=.66,36.;t=np.array([.5,Y+.6,.2]);E_=t+Di*np.array([0,np.sin(pt),np.cos(pt)])
    sh=lambda spp,crop=None,sd=SEED:shoot(E_,t,29.5,W_,H_,spp,.17,36.0,seed=sd,crop=crop)
    if os.environ.get('FULL'): # 整张一起画，不分层，出样图用
        ren(.5,near=0);L.build_dyn();a=sh(SP);out('D',a,1.12);return
    t0=time.time();base=sh(SP);B_=clean(base);print('底图',time.time()-t0)
    from dong import frame_
    for f in range(int(os.environ.get('FR','1'))):
        t1=time.time();L.thaw();ren(.5,near=0);L.build_dyn();print('建小人',time.time()-t1);x=frame_(sh,B_,base,int(os.environ.get('DSP','16')));print('一帧',time.time()-t1);cv2.imwrite(f'{HERE}/D.jpg',film(x,1.12)[...,::-1],[1,95])
if __name__=='__main__':goD() if sys.argv[1]=='D' else go(sys.argv[1])
