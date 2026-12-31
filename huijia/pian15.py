# 前 15 秒动起来。python3 pian15.py base 1|2|3|4 宽 高 光线 / python3 pian15.py f 起 止 步 宽 高 光线
import sys,os
TV=sys.argv[:];D_=os.path.dirname(os.path.abspath(__file__));src=open(D_+'/pian.py').read();src=src[:src.index("if MODE=='base':")].replace("AV=sys.argv[:]","AV=list(TV)");exec(compile(src,'pian','exec'))
import gou
A1=(-2.72,BF+1.08,BZ1-.5)
SH.clear();SH.update({'1':(0,134,A1,13.5,.33,.30,13.2,.045,1.12),'2':(134,242,(-.6,Y+1.4,-1.9),28.,.50,.30,25.5,.10,1.5),'3':(242,300,(6.2,Y+4.6,4.4),15.,.40,-.42,25.,.09,1.35),'4':(300,360,(.9,Y+1.5,-1.9),37.,.61,0.,29.5,.17,1.58)})
def scene_(c):
    import guang
    guang.CL=1;RN.BELT=0;jie.NOPIPE=1;SKIPB.add((1,1,2));start();s=Scn(near=1 if c=='1' else 0);mat('石砖','石砖',bump=1.6);mat('瓦','灰墙',ro=.9,bump=2.);mat('污',c='#1d1a17',ro=.35);mat('车漆',ro=.35,coat=.6);mat('板','铁漆',ro=.7);L.grime(C.c_float(1.))
    for n in('包子铺','小炒','面包房','文具'):mat(n,n)
    jie.outmats();guang.scene(s);balcony(s);stall(s,-4.9,3.3,PI/2+.08,('#5a9a30','#d8c23a','#b8402a'),'#2f6a5a',('#2f6f9a','#f0ead8'),0,2)
    for q in ST:stall_t(s,*q[:-1],0.,0.)
    horns(s,6.7,4.7);ebike(s,-3.2,-4.4,.5,'#d8dcd8');ebike(s,2.4,-7.0,1.4,'#b8352c');ebike(s,3.3,-7.1,1.5,'#3f6f9a');ebike(s,-8.6,-1.9,.1,'#e8e4da');ebike(s,8.6,3.2,1.7,'#30343a')
    if c in'23':trike_(s,-1.4,-2.8,.8,0,0,0)
    s.flush();k1=c=='1';f_=1. if k1 else 1.2;sky((.42*f_,.40*f_,.37*f_),(.74*f_,.82*f_,.96*f_),0.);D=nz([-.46,.62,.62]) if k1 else nz([-.50,.80,-.36]);cc=np.array([0,Y,0])+D*90;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(cc,u*1.6,-v*1.6 if np.cross(u,v)@D>0 else v*1.6,(1.,.70,.42) if k1 else (1.,.67,.38),11500.*(.8 if k1 else 1));L.gob(C.c_float({'1':.25,'2':.5,'3':.5,'4':.62}[c]),fp(f32(D)))
    for x,z,I in((-1.2,-10.3,700),(-11.5,-4.6,260),(-11.5,2.,260),(14.3,.3,420),(14.3,-6.6,260)):sph_light((x,Y+2.6,z),.05,(1.,.62,.28),I)
    if not k1:dog(T(BX-.12,BF+.463,BZ1-.44)@R('y',.5)@Sc(1.16))
    L.neeall(1);print(L.build(),flush=True);L.freeze()
def towel(s,tw,t):
    """手里那条毛巾：抖一抖，最后搭到栏杆外面"""
    a,b,bt,wk=np.array(tw[0]),np.array(tw[1]),tw[2],tw[3];w=(b-a);n=36;m=30;u,v=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij');th=1.75*np.sin(PI*np.clip((t-4.02)/.72,0,1))**1.0*(1 if t<4.74 else 0)+.30*bt*v+.10*np.sin(t*3.1);L_=.62
    dy=-np.cos(th);dz=np.sin(th)*np.ones_like(u);seg=L_/(m-1);yy=np.cumsum(dy*np.ones_like(u),1)*seg;zz=np.cumsum(dz,1)*seg;yy-=yy[:,:1];zz-=zz[:,:1];amp=.018+.03*abs(bt)
    P=a+w*u[...,None];P[...,1]+=yy-.035*np.sin(PI*u)*(1-v)-.055;P[...,2]+=zz+.035+(.03*wk)+amp*np.sin(u*13+v*2.+t*4)*v+.012*np.sin(u*24)*np.minimum(1,v*4)
    c=np.ones(u.shape+(4,));st=(np.abs(v-.80)<.03)|(np.abs(v-.90)<.018)|(np.abs(v-.08)<.02);c[...,:3]=np.where(st[...,None],hexc('#3f7f9a'),hexc('#e6e0cc'));s.add('布',sheet(P,c=c))
def dyn(c,f):
    s=Scn(near=0);t=f/FPS;pr=json.loads(str(np.load(f'{HERE}/dong/f{f:03d}.npz')['props']));e,tg,fv,_,_,_=cam(c);F=nz(tg-e);Rr=nz(np.cross(F,[0,1,0]));U=np.cross(Rr,F);ty=np.tan(np.radians(fv/2));tx=ty*W/H
    def keep(o):
        v=np.asarray(o)-e;z=v@F;return z>0 and abs(v@Rr)<z*tx+2.0 and -z*ty-1.8<v@U<z*ty+2.6
    RN.KEEP=keep;RN.FINE={'1':.62,'2':1.3,'3':1.,'4':1.7}[c];ren(f'{f:03d}',near=0)
    if c=='1':gou.dog_(T(BX-.12,BF+.463,BZ1-.44)@R('y',.98)@Sc(1.16),**gou.act(t));towel(s,pr['tw'],t)
    else:
        if c=='4':trike_(s,*pr['trike'])
        chair_(s,*pr['wheel'])
    s.flush()
if MODE=='base':
    c=TV[2];scene_(c);a=shot(c,SPP,SEED);np.savez(f'{HERE}/raw_B{c}_{SEED}.npz',*[q.astype(np.float32 if i==0 else np.float16) for i,q in enumerate(a)])
else:
    f0,f1,st_=map(int,TV[2:5]);cur=None;os.makedirs(f'{HERE}/zhen',exist_ok=True)
    for f in range(f0,f1,st_):
        c=[k for k,v in SH.items() if v[0]<=f<v[1]][0]
        if c!=cur:
            if cur is not None:os.execv(sys.executable,[sys.executable,*TV[:2],str(f),*TV[3:]])
            scene_(c);cur=c;base=loadb(c);B=clean(base,.32,5)
        t0=time.time();x,r_=frame(c,f,base,B);im=crisp(film(x,SH[c][-1]*1.02,bloom=.03,sat=1.06));cv2.imwrite(f'{HERE}/zhen/{f:04d}.jpg',im[...,::-1],[1,97]);print('帧',f,'重画%.0f%%'%(r_*100),'%.0f秒'%(time.time()-t0),flush=True)
