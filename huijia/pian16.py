# 新前 15 秒（开头就炸）。python3 pian16.py base A 宽 高 光线 / python3 pian16.py f 起 止 步 宽 高 光线
import sys,os
TV=sys.argv[:];D_=os.path.dirname(os.path.abspath(__file__));src=open(D_+'/pian15.py').read();src=src[:src.rindex("if MODE=='base':")];sys.argv=TV;exec(compile(src,'pian15','exec'))
A4=(-2.95,BF+.98,BZ1-.5);EC=((-.4,Y+.7,-1.1),15.5,.93,PI+.05,27.)
SH.clear();SH.update({'A':(0,48,(-.2,Y,-2.2),13.1,.80,-2.84,40.,.011,1.42),'B':(48,96,(2.3,Y+.7,1.4),20.,.50,-.12,13.5,.075,1.45),'C':(96,168,(1.7,Y+.7,1.9),22.,.50,-.30,20.,.08,1.45),'Q':(168,192,*EC,.07,1.40),'D':(192,264,A4,13.5,.27,.26,10.6,.045,1.12),'E':(264,282,*EC,.07,1.40),'F':(282,312,(-.95,Y+1.15,-1.45),14.8,.90,PI+.05,10.6,.055,1.35),'G':(312,360,*EC,.07,1.40)})
FINE={'A':.9,'Q':1.1,'B':1.,'C':1.25,'D':.62,'E':1.1,'F':.62,'G':1.1}
import inspect
_b=inspect.getsource(xian.balcony).split('\n');_b=[l for l in _b if not('2.72,zc' in l or 'y=2.22;zl' in l or 'for e in(-1,1):g.t(' in l)]
_k=[i for i,l in enumerate(_b) if 'enumerate(((1.66' in l][0];del _b[_k:_k+2];_ns=dict(vars(xian));exec('\n'.join(_b).replace('def balcony','def balc_open').replace('q=np.random.default_rng(5)','pass'),_ns);balc_open=_ns['balc_open']
def scene_(c):
    import guang
    guang.CL=1 if c in'BD' else 2
    if c in'AEFGQ':
        _t2=guang.tree2;guang.tree2=lambda s_,x,z,*a,**k:None if(x<-2.5 and z<-3) else _t2(s_,x,z,*a,**k)
    RN.BELT=0;jie.NOPIPE=1;SKIPB.add((1,1,2));start();s=Scn(near=1 if c=='D' else 0);mat('石砖','石砖',bump=1.6);mat('瓦','灰墙',ro=.9,bump=2.);mat('污',c='#1d1a17',ro=.35);mat('车漆',ro=.35,coat=.6);mat('板','铁漆',ro=.7);L.grime(C.c_float(1.))
    for n in('包子铺','小炒','面包房','文具'):mat(n,n)
    jie.outmats();guang.scene(s);(balc_open if c=='A' else balcony)(s);stall(s,-4.9,3.3,PI/2+.08,('#5a9a30','#d8c23a','#b8402a'),'#2f6a5a',('#2f6f9a','#f0ead8'),0,2)
    if c!='A':
        for q in ST:stall_t(s,*q[:-1],1.,1.)
    horns(s,6.7,4.7);ebike(s,-3.2,-4.4,.5,'#d8dcd8');ebike(s,2.4,-7.0,1.4,'#b8352c');ebike(s,3.3,-7.1,1.5,'#3f6f9a');ebike(s,-8.6,-1.9,.1,'#e8e4da');ebike(s,8.6,3.2,1.7,'#30343a')
    if c in'EFGQ':
        chair_(s,1.6,.6,.55,0);paperbits(s,-6,6,-5,4,Y+.01,46,('启事','报纸'));q=np.random.default_rng(4)
        for i in range(13):x,z=q.random()*10-5,q.random()*8-4.6;g=s.at(x,Y+.05,z,0,q.random()*6);g.add('黑胶' if i%2 else '布',soft(.12,.09,.27,1.,0,i,.015),['#d8d4cc','#20242a','#8a3a30'][i%3])
    s.flush();k1=c=='D';f_=1. if k1 else 1.2;sky((.42*f_,.40*f_,.37*f_),(.74*f_,.82*f_,.96*f_),0.);D=nz([-.46,.62,.62]) if k1 else nz([-.50,.80,-.36]);cc=np.array([0,Y,0])+D*90;u=nz(np.cross([0,1,0],D));v=np.cross(D,u);rect_light(cc,u*1.6,-v*1.6 if np.cross(u,v)@D>0 else v*1.6,(1.,.70,.42) if k1 else (1.,.67,.38),11500.*(.8 if k1 else 1));L.gob(C.c_float({'D':.25,'E':.35,'F':.2,'G':.35,'Q':.35,'A':.4}.get(c,.55)),fp(f32(D)))
    for x,z,I in((-1.2,-10.3,700),(-11.5,-4.6,260),(-11.5,2.,260),(14.3,.3,420),(14.3,-6.6,260)):sph_light((x,Y+2.6,z),.05,(1.,.62,.28),I)
    if c not in'AD':dog(T(BX-.12,BF+.463,BZ1-.44)@R('y',.5)@Sc(1.16))
    L.neeall(1);print(L.build(),flush=True);L.freeze()
def towel2(s,hl,hr,u):
    """手一松，毛巾掉地上"""
    a,b=np.array(hl),np.array(hr);tl=.92;f=max(0,u-tl);n,m=40,34;U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij');L_=.60
    if f>0:a0=np.array([-3.55+.26,BF+1.24,-9.98]);b0=np.array([-3.55-.22,BF+1.20,-9.98]);a,b=a0,b0
    dr=min(4.9*f*f,3);P=a+(b-a)*U[...,None];yy=-V*L_-.035*np.sin(PI*U)*(1-V)-.03;z=.03+.020*np.sin(U*13+V*2)*V+.012*np.sin(U*24)*np.minimum(1,V*4)+.05*np.sin(f*9+U*3)*V*(f>0);Yy=P[...,1]+yy-dr;fl=BF+.03;ov=np.clip(fl-Yy,0,None)
    P[...,1]=np.maximum(Yy,fl)+np.where(ov>0,.030*np.abs(np.sin(U*17+V*9))+.02*np.abs(np.sin(V*21-U*5)),0);P[...,2]+=z+ov.clip(0,.6)*.33*(1 if 1 else 0)*np.sin(V*3.1+.4);P[...,0]+=np.where(ov>0,.05*np.sin(V*9+U*4),0)
    c=np.ones(U.shape+(4,));st=(np.abs(V-.80)<.03)|(np.abs(V-.90)<.018)|(np.abs(V-.08)<.02);c[...,:3]=np.where(st[...,None],hexc('#3f7f9a'),hexc('#e6e0cc'));s.add('布',sheet(P,c=c))
def dact(u,bk):
    v=(u-bk)/.34;k=(np.sin(min(1,v*1.4)*PI) if v<.714 else 0) if 0<=v<1 else 0;cr=gou.ks(u,(bk-.35,0),(bk-.06,1),(bk+.02,0));g=1-.0*u
    return dict(b=gou.ks(u,(0,.75),(.5,1.05),(.8,1.)),jaw=max(k*1.5,.60*(1+.13*np.sin(u*31))),hx=.16-.50*k+.12*cr,hy=.0,tail=0.,low=.95-.8*k+.25*cr,hop=1.9*k,sh=(.0030*np.sin(u*2*PI*9.3)+.0016*np.sin(u*2*PI*5.1))*(1-k))
def dyn(c,f):
    s=Scn(near=0);t=f/FPS;pr=json.loads(str(np.load(f'{HERE}/dong/f{f:03d}.npz')['props']));e,tg,fv,_,_,_=cam(c);F=nz(tg-e);Rr=nz(np.cross(F,[0,1,0]));U=np.cross(Rr,F);ty=np.tan(np.radians(fv/2));tx=ty*W/H
    def keep(o):
        v=np.asarray(o)-e;z=v@F;return z>0 and abs(v@Rr)<z*tx+1.6 and -z*ty-1.8<v@U<z*ty+2.2
    RN.KEEP=keep;RN.FINE=FINE[c];ren(f'{f:03d}',near=0)
    if c=='D':gou.dog_(T(BX-.12,BF+.463,BZ1-.44)@R('y',.98)@Sc(1.16),**dact(pr['u'],pr['bk']));towel2(s,*pr['tw'][:3])
    elif c in'ABC':
        if c=='A':gou.dog_(T(BX-.12,BF+.463,BZ1-.44)@R('y',.25)@Sc(1.16),b=.62,jaw=.6+.08*np.sin(t*31),hx=.10,low=.7,sh=.0028*np.sin(t*2*PI*9.3))
        trike_(s,*pr['trike']);chair_(s,*pr['wheel']);t=pr['sim']
        if c=='A':
            for q in ST:
                k=np.clip((t-q[-1])/.42,0,1);k=k*k if k<1 else 1.;b=np.clip((t-q[-1]-.42)/.3,0,1);k=k-.07*np.sin(b*PI)*(b>0);stall_t(s,*q[:-1],float(k),float(np.clip((t-q[-1]-.16)/1.0,0,1)))
    s.flush()
BS=lambda c:'E' if c in'GQ' else c
if MODE=='base':
    c=TV[2];scene_(c);a=shot(c,SPP,SEED);np.savez(f'{HERE}/raw_B{c}_{SEED}.npz',*[q.astype(np.float32 if i==0 else np.float16) for i,q in enumerate(a)])
else:
    f0,f1,st_=map(int,TV[2:5]);cur=None;os.makedirs(f'{HERE}/zhen',exist_ok=True)
    for f in range(f0,f1,st_):
        c=[k for k,v in SH.items() if v[0]<=f<v[1]][0]
        if c!=cur:
            if cur is not None:os.execv(sys.executable,[sys.executable,*TV[:2],str(f),*TV[3:]])
            scene_(c);cur=c;base=loadb(BS(c));B=clean(base,.32,5)
        t0=time.time();x,r_=frame(c,f,base,B);im=crisp(film(x,SH[c][-1]*1.02,bloom=.03,sat=1.06));cv2.imwrite(f'{HERE}/zhen/{f:04d}.jpg',im[...,::-1],[1,97]);print('帧',f,'重画%.0f%%'%(r_*100),'%.0f秒'%(time.time()-t0),flush=True)
