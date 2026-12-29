import inspect
def _nz(V,k,s): # 细碎的噪声，-1 到 1 左右
    r=np.random.RandomState(int(s*10)%9999+7);D=r.normal(0,1,(26,3));D/=np.linalg.norm(D,axis=1,keepdims=True);f=k*(.5+3.2*r.rand(26)**1.6);P=r.uniform(0,6.28,26);return (np.sin(V@D.T*f+P)/np.sqrt(f/k)).sum(1)/3.4
def ran(m,a,b,k=6.,s=0,t=.0): # 掉漆：a 是残留的漆，b 是露出来的底，t 越大漆剩得越多
    V,N,C,T=m;C=C.copy();q=_nz(V,k,s);g=.82+.25*_nz(V,k*2.6,s+5);u=np.clip((q+t-.25)*4.5,0,1)[:,None];C[:,:3]=(np.array(H(a))*u+np.array(H(b))*(1-u))*np.clip(g,.45,1.2)[:,None];return V,N,C,T
    V,N,C,T=m;C=C.copy();q=np.sin(V[:,0]*k+s)*np.sin(V[:,1]*k*1.3+s*2)+np.sin(V[:,2]*k*1.7+s*3)*np.sin((V[:,0]+V[:,1])*k*2.3)*.7+.35*np.sin(V[:,1]*k*5+V[:,0]*k*4);u=np.clip((q+t)*3,0,1)[:,None];C[:,:3]=np.array(H(a))*u+np.array(H(b))*(1-u);return V,N,C,T
def shidi(b,X,z0,z1,seed=1,col='#7f7d74'): # 裂了的青砖地，高低不平
    r=R_(seed);z=z0;j=0
    while z<z1:
        d=r.uniform(.55,.75);x=-X-(.4 if j%2 else 0)
        while x<X: w=r.uniform(.6,.95);a,c=max(x,-X),min(x+w,X);c-a>.12 and box(b,round(a+.008,2),round(c-.008,2),-.2,round(r.uniform(-.022,.006),3),round(z+.008,2),round(min(z+d,z1)-.008,2),41,np.array(H(col))*r.uniform(.60,1.08),.02);x+=w
        z+=d;j+=1
    b.put(M(('pl0',X,z0),lambda:plane(-X,X,z0,z1),42),(0,-.05,0),tint=(.05,.045,.035))
def shui(b,x,z,s,seed=0,sz=.55): r=R_(seed);a=np.linspace(0,2*np.pi,60,endpoint=False);R=1+.18*np.sin(a*3+seed)+.10*np.sin(a*5+seed*2);V=np.concatenate([[[0,0,0]],np.stack([np.cos(a)*R,0*a,np.sin(a)*R*sz],1)]);T=np.array([[0,(i+1)%60+1,i+1] for i in range(60)],np.int32);b.put(M(('shui',seed,sz),lambda:(V,np.tile([0,1.,0],(61,1)),np.ones((61,4)),T),50),(x,.012,z),0,s,tint=np.array(H('#3a444c'))*.6)
def daocao(b,x,z,n,seed,sx=.75,sz=.45,h=.16): # 一堆干稻草
    r=R_(seed)
    for i in range(n):
        u,v=r.normal(0,.42),r.normal(0,.42);b.put(M(('dc',i%5),lambda i=i:tube([(-.26,0,0),(0,.02+.012*(i%5),0),(.26,-.01*(i%3),.02*(i%4))],[.0085,.009,.006],(1,1,1),5,8),57),(x+u*sx,.02+h*max(0,1-u*u-v*v)*r.random()+.02*r.random(),z+v*sz),r.uniform(0,6.28),r.uniform(.6,1.2),(r.uniform(-.25,.25),r.uniform(-.2,.2)),np.array(H('#d2ae62'))*r.uniform(.6,1.15))
def pobu(b,x,y,z,w,h,seed,col='#5e221d'): # 旧红布幔：整幅垂着，下摆烂开，有褶子
    r=R_(seed);nx,ny=int(w*70),60;u=np.linspace(0,1,nx);L=h*(.55+.45*np.interp(u,np.linspace(0,1,9),r.uniform(0,1,9)))-.10*np.abs(np.sin(u*w*23+seed))-.05*r.random(nx);X,K=np.meshgrid(u,np.linspace(0,1,ny));Y=-K*L[None];Z=.055*np.sin(X*w*17+seed+1.2*K)*(.4+.6*K)+.02*np.sin(X*w*41);X_=(X-.5)*w*(1-.10*K)+.03*np.sin(K*5+X*9)
    def m():
        q=grid(X_,Y,Z);V,N,C,T=q;C=C.copy();C[:,:3]*=np.clip(.80+.35*_nz(V,7,seed)+.25*np.cos(X.reshape(-1)*w*17+seed),.35,1.35)[:,None];return two((V,N,C,T))
    b.put(M(('bu',seed),m,57),(x,y,z),tint=H(col))
def zhu(b,x,z,h,r_=.17): b.put(M(('zhu',h),lambda:ran(cylm(0,0,0,48,[(r_,h*u) for u in np.linspace(0,1,60)],False),'#6e2f27','#6f5f4e',4.5,abs(x)+z,.30),42),(x,0,z));cyl(b,x,z,r_+.09,0,.16,41,'#8d8778',r_+.05)
def ding_(b,X,z0,Z,H_,dong): # 椽子和望板，dong(x,z) 为真的地方是窟窿
    r=R_(3)
    for x in np.arange(-X+.18,X,.44): z=z0;[(box(b,x-.05,x+.05,H_-.02,H_+.10,round(a,2),round(a+.8,2),42,np.array(H('#4a382c'))*r.uniform(.8,1.1),.012)) for a in np.arange(z0,Z,.8) if not dong(x,a+.4) or r.random()<.45]
    for i,x in enumerate(np.arange(-X,X,.40)):
        for a in np.arange(z0,Z,.8):
            if not dong(x+.2,a+.4): box(b,round(x,2),round(x+.392,2),H_+.10,H_+.16,round(a,2),round(a+.79,2),42,np.array(H('#3d3028'))*r.uniform(.7,1.1),.008)
    for z in (2.4,5.2): box(b,-X,X,H_-.40,H_-.06,z-.15,z+.15,42,'#54402f',.02,ax=0)
def shenxiang(b,z): # 没了脑袋的泥塑神像
    r=R_(12);[box(b,round(-1.35+.45*i+.006,3),round(-1.35+.45*(i+1)-.006,3),round(.19*j,2),round(.19*j+.182,3),z-.75,z+.72,41,np.array(H('#8a7f6f'))*r.uniform(.72,1.1),.018) for j in range(4) for i in range(6)];y=.76
    N_='#a08060';put=lambda k,m,p,s=1.,rot=(0,0),yaw=0:b.put(M(('sx',k),m,43),p,yaw,s,rot)
    put('tui',lambda:ran(sph(40,60,.02,1,(1,.40,.72)),'#6a3a2c',N_,4,1,-.10),(0,y+.27,z-.08),.88)
    for s in (-1,1): put(('xi',s),lambda:ran(sph(30,40,.02,2,(1,.62,.80)),'#6a3a2c',N_,4,2,-.10),(s*.60,y+.30,z-.38),.40)
    put('shen',lambda:ran(cylm(0,0,0,64,[(.001,0),(.60,.02),(.56,.25),(.50,.55),(.52,.85),(.50,1.02),(.36,1.16),(.17,1.24),(.155,1.34)],False),'#3f5a50',N_,3.6,3,-.15),(0,y+.42,z+.08))
    put('duan',lambda:rockm(3),(0,y+1.76,z+.08),.15) # 断脖子
    for s in (-1,1):
        put(('bi',s),lambda s=s:ran(tube([(s*.42,1.02,.05),(s*.68,.72,-.02),(s*.56,.40,-.35),(s*.18,.34,-.58)],[.19,.18,.15,.11],(1,1,1),20,50),'#3f5a50',N_,3.6,4+s,-.15),(0,y+.42,z+.08));put(('shou',s),lambda:ran(sph(20,28,.03,5,(1,.7,.9)),N_,'#7d6248',9,1,.4),(s*.12,y+.80,z-.52),.12)
    put('dai',lambda:ran(cylm(0,0,0,64,[(.53,0),(.57,.03),(.57,.13),(.53,.16)],False),'#b98a3c',N_,8,6,.1),(0,y+.86,z+.08))
    b.put(M('beiguang',lambda:ran(cylm(0,0,0,64,[(.001,0),(.95,0),(1.0,.03),(1.0,.07),(.95,.10),(.001,.10)],False),'#9c7434','#5b4636',4.,2,.1),42),(0,y+1.85,z+.62),0,1.,(-math.pi/2,0))
def gongzhuo(b,z): # 供桌：缺一条腿，垫着砖
    W_=1.25;c='#6a4632';box(b,-W_,W_,.86,.93,z-.38,z+.38,42,c,.015);box(b,-W_+.06,W_-.06,.74,.86,z-.33,z-.29,42,'#5a3a2a',.008)
    for x,q in ((-W_+.12,-.30),(W_-.12,.30),(-W_+.12,.30)): box(b,x-.05,x+.05,0,.86,z+q-.05,z+q+.05,42,c,.01)
    for i in range(5): box(b,W_-.27+.02*(i%2),W_-.02+.02*(i%2),round(.17*i,2),round(.17*i+.165,3),z-.40,z-.24,41,np.array(H('#7f8580'))*(.85+.1*(i%3)),.012)
    r=R_(6);b.put(M('hui',lambda:two(grid(*(lambda X,Z:(X,.004+.004*np.sin(X*9)*np.sin(Z*17),Z))(*np.meshgrid(np.linspace(-1.2,1.2,60),np.linspace(-.34,.34,20))))),57),(0,.93,z),tint=H('#a39a8a'))
    die=lambda:cylm(0,0,0,48,[(.05,0),(.055,.014),(.10,.03),(.155,.05),(.158,.056),(.10,.038),(.001,.03)],False)
    for i,(x,q) in enumerate(((-.62,-.10),(.02,-.14),(.62,-.08))):
        b.put(M('die',die,50),(x,.935,z+q),0,1.1,(0,.10 if i==2 else 0),tint=H(('#b9c2bd','#c9bfa8','#a8b4b8')[i]))
        for k in range(5 if i==1 else 2): b.put(M('shi',lambda:sph(8,10,sc=(1,.55,.45)),57),(x+r.uniform(-.06,.06),.978,z+q+r.uniform(-.05,.05)),r.uniform(0,6),.013,tint=H('#1f1814'))
    b.put(M('lu_',lambda:ran(cylm(0,0,0,48,[(.001,0),(.10,0),(.15,.05),(.17,.13),(.15,.19),(.17,.21),(.15,.22),(.12,.17),(.001,.15)],False),'#7a7f74','#5b4a38',9,1,.2),53),(-.18,1.02,z+.16),.3,1.,(0,1.35)) # 倒了的香炉
    for x in (.36,1.0): cyl(b,x,z+.14,.026,.93,1.03+.05*(x>.5),57,'#a8372a')
def qiang(b,x0,x1,y0,y1,z0,z1,seed,col='#8d816c'): b.put(M(('qi',round(x1-x0,2),round(y1-y0,2),round(z1-z0,2),seed),lambda:boxm(round(x1-x0,3),round(y1-y0,3),round(z1-z0,3),.01),43),((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),tint=H(col))
def luokuang(b,x,z,s=1.,seed=0,huo_=1): # 箩筐，里头堆着货
    b.put(M('kuang',lambda:(lambda m:(m[0],m[1],m[2]*np.concatenate([(np.where((np.floor(np.arctan2(m[0][:,2],m[0][:,0])*9)+np.floor(m[0][:,1]*26))%2,1.12,.72))[:,None].repeat(3,1),np.ones((len(m[0]),1))],1),m[3]))(cylm(0,0,0,110,[(.001,.02),(.22,0),(.25,.03)]+[(.25+.07*u,.03+.36*u) for u in np.linspace(.03,1,40)]+[(.345,.39),(.345,.42),(.31,.42),(.29,.38),(.001,.30)],False)),57),(x,0,z),seed,s,tint=H('#b98d4e'))
    r=R_(seed+40)
    if huo_:
        for i in range(5): a=i*1.26+seed;b.put(M(('bao',i%3),lambda i=i:sph(16,22,.05,i,(1,.75,.9)),57),(x+.14*math.cos(a)*s,.42*s+.05*(i%2),z+.14*math.sin(a)*s),a,.14*s,tint=H(('#8b4a3a','#4f6f7f','#c2a873','#6b7a4a','#d8cdb4')[(i+seed)%5]))
def houqiang(b,X,Z,H_): qiang(b,-X-.2,X+.2,-.1,H_+.2,Z,Z+.2,1);[qiang(b,*sorted((s*X,s*(X+.2))),-.1,H_+.2,-3,Z,2) for s in (-1,1)]
def miao(): # 庙里，朝神像看
    b=B();X,Z,H_=4.0,8.8,3.7;shidi(b,X,-3,Z);houqiang(b,X,Z,H_);ding_(b,X,-3,Z,H_,lambda x,z:(x-1.35)**2/1.2+(z-6.9)**2/1.6<1 or (x+2.4)**2/.7+(z-3.9)**2/.9<1)
    [zhu(b,x,z,H_) for x in (-2.45,2.45) for z in (5.2,)];shenxiang(b,6.35);gongzhuo(b,4.75);pobu(b,-1.55,3.32,5.0,.95,2.3,1);pobu(b,1.62,3.32,5.0,.80,1.7,2);pobu(b,0,3.32,5.02,2.2,.55,3)
    daocao(b,2.15,7.55,190,5,.95,.55,.20);daocao(b,-3.2,6.4,60,6,.5,.5,.1);shui(b,-2.4,3.7,.62,1);shui(b,1.0,7.0,.34,2);r=R_(9)
    for i in range(46): # 掉下来的瓦片和碎木头
        x,z=r.uniform(-3.8,3.8),r.uniform(1.2,8.4)
        if abs(x)<1.6 and z>4: continue
        b.put(M(('swa',i%4),lambda i=i:rockm(i%4),41),(x,.03,z),r.uniform(0,6),r.uniform(.03,.10),tint=H(('#59646a','#7b7466','#6b5340')[i%3]))
    for i,(x,z,l,a) in enumerate(((-3.1,4.6,1.5,.5),(3.2,4.3,1.2,-.6),(-2.7,2.6,.9,1.3))): b.put(M(('mu',l),lambda:boxm(l,.09,.13,.012,ax=0),42),(x,.06,z),a,1.,tint=H('#5b4434'))
    tufts(b,36,4,lambda x,z:abs(x)>2.7 and z>1.5,3.9,(1.5,8.6),.7);return b
def men_(huo_=0): # 庙里，朝大门看。门扇早没了，外头是雨夜的林子
    b=B();X,Z,H_=4.0,7.2,3.7;shidi(b,X,-3,Z,2);[qiang(b,*sorted((s*X,s*(X+.2))),-.1,H_+.2,-3,Z,2) for s in (-1,1)];ding_(b,X,-3,Z,H_,lambda x,z:(x+2.5)**2/.8+(z-4.6)**2/1.<1)
    for s in (-1,1):
        qiang(b,*sorted((s*1.42,s*(X+.2))),-.1,1.05,Z,Z+.22,3);qiang(b,*sorted((s*1.42,s*1.72)),1.05,2.55,Z,Z+.22,4);qiang(b,*sorted((s*3.55,s*(X+.2))),1.05,2.55,Z,Z+.22,5);qiang(b,*sorted((s*1.42,s*(X+.2))),2.55,H_+.2,Z,Z+.22,6)
        for i,x in enumerate(np.linspace(1.78,3.5,9)): (i+s)%4 and box(b,*sorted((s*(x-.018),s*(x+.018))),1.05,2.55 if i%3 else 1.9,Z+.06,Z+.10,42,'#4a3628',.004) # 烂窗棂
        for y in (1.4,1.78,2.16): box(b,*sorted((s*(1.75 if y<2 else 2.2),s*3.52)),y-.016,y+.016,Z+.05,Z+.09,42,'#4a3628',.004)
        b.put(M('mz',lambda:boxm(.20,2.85,.30,.02),42),(s*1.32,1.42,Z+.08),tint=H('#5e2f27'))
    qiang(b,-1.42,1.42,2.95,H_+.2,Z,Z+.22,7);box(b,-1.5,1.5,2.72,2.97,Z-.06,Z+.26,42,'#5c3a2c',.02,ax=0);b.put(M('kan',lambda:ran(boxm(2.5,.24,.16,.02,ax=0),'#6a4632','#8b7358',4,1,.1),42),(0,.12,Z+.08))
    [zhu(b,x,4.9,H_) for x in (-2.6,2.6)];pobu(b,2.0,3.3,4.7,.7,1.5,4)
    b.put(M('waidi',lambda:plane(-40,40,7.3,70),40),(0,-.18,0),tint=H('#3f4436'));[box(b,-1.6-.2*i,1.6+.2*i,-.35,round(-.02-.10*i,2),7.4+.45*i,7.86+.45*i,41,np.array(H('#77766d'))*(1-.06*i),.03) for i in range(3)]
    q=R_(4)
    for i,(x,z,s) in enumerate(((-2.5,12.5,.95),(3.0,13.5,1.05),(-5.8,15,1.2),(5.9,16.5,1.2),(-.9,19,1.1),(1.9,21,1.2),(-3.6,22,1.3),(6.5,24,1.3),(-8,24,1.4),(.6,28,1.4),(-5,31,1.4),(4.2,32,1.5))): pine(b,x,z,s,i,-.2,1 if i%2 else -1)
    deadtree(b,1.9,10.8,.85,.6);[b.put(M(('tf',i%4,0),lambda i=i:tuftm(i%4),47),(q.uniform(-6,6),-.18,q.uniform(9,17)),q.uniform(0,6),q.uniform(.8,1.6)) for i in range(170)];[shui(b,x,z,s,i+3) for i,(x,z,s) in enumerate(((-.7,9.2,.5),(.9,10.2,.6)))]
    daocao(b,-3.3,5.8,60,7,.4,.6,.12);r=R_(19)
    for i in range(30): x,z=r.uniform(-3.8,3.8),r.uniform(1.2,7.);abs(x)>1.4 and b.put(M(('swa',i%4),lambda i=i:rockm(i%4),41),(x,.03,z),r.uniform(0,6),r.uniform(.03,.09),tint=H(('#59646a','#7b7466','#6b5340')[i%3]))
    if huo_:
        FX,FZ=-.25,4.35
        for i in range(9): a=i*.698;b.put(M(('hs',i%4),lambda i=i:rockm(i%4),41),(FX+.40*math.cos(a),.05,FZ+.34*math.sin(a)),a,.10,tint=H('#6c675e'))
        for i in range(7): a=i*.9+.3;b.put(M('chai',lambda:tube([(-.30,0,0),(0,.015,.01),(.30,0,0)],[.035,.040,.032],(1,1,1),10,12),48),(FX+.05*math.cos(a),.09+.02*(i%3),FZ+.04*math.sin(a)),a,1.,(0,.22*(-1)**i),tint=H('#4b352a'))
        for a in (.4,2.5,4.6): b.put(M(('sj',a),lambda a=a:tube([(.52*math.cos(a),0,.46*math.sin(a)),(0,1.18,0),(-.05*math.cos(a),1.28,-.05*math.sin(a))],[.020,.017,.015],(1,1,1),8,10),48),(FX,0,FZ),tint=H('#6a4c38'))
        cyl(b,FX,FZ,.006,.80,1.16,53,'#3a3634');b.put(M('guo',lambda:cylm(0,0,0,56,[(.001,0),(.14,.02),(.23,.09),(.26,.19),(.275,.20),(.275,.22),(.245,.22),(.235,.17),(.001,.15)],False),53),(FX,.56,FZ),tint=H('#3c3a3a'));b.put(M('tang',lambda:cylm(.236,.236,.006,48),50),(FX,.745,FZ),tint=H('#e6cf9c'))
        for i,(x,z) in enumerate(((2.05,5.9),(2.75,5.95),(3.35,5.5),(-2.0,6.25),(-2.75,6.1))): luokuang(b,x,z,1.05,i)
        b.put(M('bian',lambda:tube([(-1.0,0,0),(0,.05,0),(1.0,0,0)],[.022,.03,.022],(1,1,1),8,20),42),(2.5,1.0,6.75),0,1.,(-.25,1.15),H('#b08a55'));b.put(M('bian',lambda:0,42),(2.95,1.0,6.8),0,1.,(-.25,1.3),H('#a07a48'))
    return b
def miaow(): # 庙外：雨里一座塌了半边瓦的小庙
    b=B();G=9.6;b.put(M('dd',lambda:plane(-60,60,-8,130),40),tint=H('#4c4f3c'));q=R_(8)
    for i in range(3): box(b,-4.9+.3*i,4.9-.3*i,round(.16*i-.1,2),round(.16*i+.15,2),G-1.9+.35*i,G+4,41,np.array(H('#7f7d72'))*(.9+.05*i),.03)
    B0=.47;F=G-.4
    for s in (-1,1):
        qiang(b,*sorted((s*1.35,s*4.1)),B0,1.35,F,F+.24,3,'#94866e');qiang(b,*sorted((s*1.35,s*1.8)),1.35,2.7,F,F+.24,4,'#94866e');qiang(b,*sorted((s*3.3,s*4.1)),1.35,2.7,F,F+.24,5,'#94866e');qiang(b,*sorted((s*1.35,s*4.1)),2.7,3.5,F,F+.24,6,'#94866e')
        for i,x in enumerate(np.linspace(1.86,3.24,8)): (i+s)%3 and box(b,*sorted((s*(x-.018),s*(x+.018))),1.35,2.7,F+.08,F+.12,42,'#4a3628',.004)
        for y in (1.7,2.05,2.4): box(b,*sorted((s*1.82,s*3.28)),y-.016,y+.016,F+.07,F+.11,42,'#4a3628',.004)
        for x in (s*1.45,s*3.95): b.put(M(('wz',x),lambda x=x:ran(cylm(0,0,0,48,[(.16,3.1*u) for u in np.linspace(0,1,50)],False),'#6e2f27','#6f5f4e',4.5,abs(x),.30),42),(x,B0,F-.75));cyl(b,x,F-.75,.25,B0-.02,B0+.15,41,'#8d8778',.2)
    qiang(b,-1.35,1.35,3.0,3.5,F,F+.24,7,'#94866e');box(b,-4.2,4.2,3.32,3.60,F-.90,F-.60,42,'#5c3a2c',.02,ax=0);qiang(b,-4.1,4.1,B0,3.6,F+3.2,F+3.3,8,'#3a342c');[qiang(b,*sorted((s*4.0,s*4.1)),B0,3.6,F,F+3.3,9,'#6a604f') for s in (-1,1)]
    b.put(M('bian2',lambda:boxm(2.15,.74,.09,.02),42),(0,3.06,F-1.10),0,1.,(0,.075),H('#3a2a22'));b.put(M('bianzi',lambda:textm('伏风庙',2.0,.62,'#efc97a','#2a2420',False,.74,None),50),(0,3.06,F-1.155),0,1.,(0,.075))
    f=lambda u:3.62+1.75*u**1.35
    tiles(b,-4.75,-.9,f,F-1.55,F+1.5,'#55625f');tiles(b,1.6,4.75,f,F-1.55,F+1.5,'#55625f');tiles(b,-.9,1.6,lambda u:3.62+1.75*(.42+.58*u)**1.35,F-1.55+3.05*.42,F+1.5,'#4d5a58') # 中间檐口缺了一大块瓦
    for x in np.arange(-.85,1.6,.36): b.put(M(('luchuan',round(x%2,2)),lambda:tube([(0,0,0),(0,.30,.60),(0,.66,1.25)],[.045]*3,(1,1,1),8,10),42),(x,3.56,F-1.5),tint=H('#5a4334'))
    b.put(M('wuji',lambda:tube([(-4.95,.40,0),(-4.5,.10,0),(0,-.05,0),(4.5,.10,0),(4.95,.40,0)],[.10,.13,.13,.13,.10],(1,1,1),12,80),55),(0,5.45,F+1.5),tint=H('#46534f'))
    for s in (-1,1): b.put(M(('cj',s),lambda s=s:tube([(0,1.75,3.05),(s*.05,.55,1.2),(s*.10,.02,0),(s*.16,.22,-.35)],[.09,.085,.08,.03],(1,1,1),12,40),55),(s*4.75,3.70,F-1.55),tint=H('#46534f'))
    for i in range(14): w=1.05+.25*q.random();z=7.4-.62*i;box(b,round(-w+.3*math.sin(i*.8),2),round(w+.3*math.sin(i*.8),2),-.12,.03,round(z-.27,2),round(z+.27,2),41,np.array(H('#807d70'))*q.uniform(.75,1.1),.05)
    for i,(x,z,s) in enumerate(((-6.6,8.2,1.15),(6.9,9.4,1.2),(-8.6,12.5,1.4),(9.4,13.5,1.4),(-4.9,16.5,1.35),(4.6,17.,1.35),(0,19,1.4),(-11.5,17,1.5),(12.5,18,1.5),(-7.,22,1.5),(7.8,23,1.5),(2.5,26,1.5),(-3,27,1.5))): pine(b,x,z,s,i,-.05,1 if x<0 else -1)
    deadtree(b,4.7,5.6,1.0,.3);deadtree(b,-5.3,6.6,.8,2.)
    for i in range(70): z=q.uniform(28,100);x=q.uniform(-1,1)*(z*.95+6);pine(b,x,z,q.uniform(1.2,1.8)*(1+z*.006),i%6,-.3+.05*max(0,z-40),1 if i%2 else -1)
    for i in range(900):
        x,z=q.uniform(-11,11),q.uniform(.3,15)
        if abs(x-.3*math.sin((7.4-z)/.62*.8))<1.5 and z<8 or (abs(x)<5. and z>7.5): continue
        b.put(M(('tf',i%4,0),lambda i=i:tuftm(i%4),47),(x,-.02,z),q.uniform(0,6),q.uniform(.8,1.9))
    for i in range(34): x=q.uniform(1.8,8)*(1 if i%2 else -1);z=q.uniform(1.5,8);s=q.uniform(.06,.40);b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,s*.2,z),i,s,tint=H('#74746a'))
    [shui(b,x,z,s,i+5) for i,(x,z,s) in enumerate(((-2.4,4.6,.75),(2.3,3.4,.6),(-1.9,2.2,.5),(2.6,6.2,.55)))];return b
exec(inspect.getsource(paif).replace('def paif','def xsz_').replace("'青云山'","'玄霜宗'").replace("'#23453f'","'#2b3f63'").replace("'#56706c'","'#5b7590'").replace("'#46605c'","'#49627c'"))
def xsz(): # 你想象里的面摊，摆在玄霜宗山门口
    b=xsz_();x,z=-1.35,5.6;box(b,x-1.15,x+1.15,.78,.86,z-.36,z+.36,42,'#7a5638',.015);[box(b,x+s*1.02-.05,x+s*1.02+.05,0,.78,z+q-.05,z+q+.05,42,'#8a5f3a',.01) for s in (-1,1) for q in (-.28,.28)];box(b,x-1.12,x+1.12,.16,.78,z-.34,z-.31,42,'#6b4a30',.01);sign(b,'面',x-.45,.48,z-.350,.42,.42,'#b8321f','#f3e6c4')
    b.put(M('mg',lambda:cylm(0,0,0,56,[(.001,0),(.18,.0),(.26,.10),(.27,.26),(.30,.27),(.30,.30),(.25,.30),(.24,.22),(.001,.20)],False),53),(x+.62,.86,z+.02),tint=H('#4a4442'));[b.put(M('mw',lambda:cylm(0,0,0,48,[(.05,0),(.055,.014),(.10,.055),(.128,.115),(.123,.119),(.10,.075),(.001,.05)],False),50),(x-.75+.30*(i%3),.86+.07*(i//3),z-.05+.02*(i%2)),tint=H('#e4e0d2')) for i in range(5)]
    for s in (-1,1): cyl(b,x+s*1.08,z+.30,.028,0,2.35,42,'#7d5638')
    for i in range(10): x0=x-1.35+.27*i;X_,U=np.meshgrid(np.linspace(0,.272,4),np.linspace(0,1,20));b.put(M(('peng',i%2),lambda:two(grid(X_,-.42*U-.05*np.sin(U*3.1),-1.05*U)),57),(x0,2.44,z+.42),tint=H('#2b4d74' if i%2 else '#f1ead8'))
    return b
_F=R3.FIRE
xinjing('MIAO',miao,R3.E((-.18,.90,-.38),(.45,.55,.72),'#3a4654','#56636e','#76828a','#a8b4ba','#5a6670',fogd=.012,cl=.9,gk=.3,expo=1.58,sk=.62,lamps=[(-.6,2.6,.2,3.4,4.2,5.2,.9),(1.5,3.9,6.9,2.6,3.2,4.2,.45),(-2.4,3.9,3.9,1.8,2.3,3.0,.35)]),'PUZ')
huanguang('MIAOH','MIAO',R3.E((-.18,.90,-.38),(.12,.16,.26),'#1a2230','#28323e','#3a4650','#a8b4ba','#2a323a',fogd=.010,cl=.9,gk=.3,expo=1.35,sk=.5,lamps=[_F(-1.6,.9,3.2,6.5,.35),_F(.4,1.6,2.2,3.2,.5),(1.5,3.9,6.9,1.2,1.6,2.4,.45)]))
xinjing('MEN1',lambda:men_(0),R3.E((.35,.55,.62),(.30,.38,.52),'#33404e','#51606c','#7c8c94','#a8b4ba','#66747c',fogd=.022,cl=.9,gk=.3,expo=1.62,sk=.75,lamps=[(0,2.9,.4,3.0,3.6,4.4,.9),(-2.5,3.9,4.6,1.8,2.3,3.0,.35)]),'PUZ')
xinjing('MEN2',lambda:men_(1),R3.E((.35,.55,.62),(.10,.15,.28),'#141c2c','#222e3e','#36444f','#a8b4ba','#2c3842',fogd=.026,cl=.9,gk=.3,expo=1.32,sk=.70,lamps=[_F(-.25,.55,4.25,5.2,.22),_F(.2,1.5,2.6,2.2,.5),(0,3.0,.2,.8,.9,1.2,.9)]),'PUZ')
xinjing('MIAOW',miaow,R3.E((-.5,.62,-.45),(.55,.66,.84),'#3d4a58','#5d6b76','#8a979c','#b8c2c6','#7d8a90',fogd=.019,cl=1.,gk=.3,expo=1.16,sk=.85,lamps=[]),'YUD')
xinjing('XSZ',xsz,R3.LITS['PAI'],'PAI')
xinjing('XSZ0',xsz_,R3.LITS['PAI'],'PAI') # 没有面摊的山门，回忆用
