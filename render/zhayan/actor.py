# 带骨架的人和宠物。模型在开头捏一次，之后每帧只转骨头，皮跟着走
from geo import *
import time,sys
BASE=dict(skin='#fbd6b6',hair='#4a3d40',coat='#426a8c',trim='#1f3148',inner='#efe2c8',sash='#b93a26',edge='#e08a2c',pants='#d2b68a',wrap='#efe2c8',leather='#7b4a2c',boot='#4b3129',scarf='#6d9c80',tie='#e08a2c',
    pony=True,stripes=True,use_scarf=True,gourd=True,size=1.,headsize=1.,seed=3)
_Y=np.array([-1,.13,.36,.56,.80,3.]);_YT=np.cumsum(np.r_[-1,np.diff(_Y)*[1,1.62,1.16,1.08,1]])
ymap=lambda y:np.interp(y,_Y,_YT)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])   # 正数：+z 往下、低头
def ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])   # 正数：转向自己右手边(+x)
def rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def swing(a,b): # 最短的转法，把方向 a 转到 b
    a,b=unit(a),unit(b);v=np.cross(a,b);c=a@b
    if c<-.9999: return rx(math.pi)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def rig(R,p,q=None): # 绕 p 转 R，p 挪到 q
    p=np.asarray(p,float);q=p if q is None else np.asarray(q,float);M=np.eye(4);M[:3,:3]=R;M[:3,3]=q-R@p;return M
MAT=dict(body=18,face=20,bead=15,flat=9)
class Actor:
    """parts: [(网格,材质名,权重 n×骨头数,飘动量 n)]"""
    def __init__(s,parts,nb,line=.003):
        s.nb=nb;s.G={};s.ids={};s.line=line;s.M=None
        for m,k,w,sw in parts: s.G.setdefault(k,[]).append((m,w,sw))
        s.R={}
        for k,q in s.G.items():
            V,N,C,T=join([a[0] for a in q]);W=np.concatenate([a[1] for a in q]);s.R[k]=[np.c_[V,np.ones(len(V))],N,C,T,W/np.maximum(W.sum(1,keepdims=True),1e-9),np.concatenate([a[2] for a in q])]
        o=[(m,w,sw) for k in('body','face') for m,w,sw in s.G.get(k,[]) if len(m[0])>250]; V,N,C,T=join([a[0] for a in o]);W=np.concatenate([a[1] for a in o]);s.sh=[np.c_[V,np.ones(len(V))],weld(V,normals(V,T)),np.c_[np.clip(C[:,:3]*.22+[.035,.015,.02],0,1),np.ones(len(C))],T,W/np.maximum(W.sum(1,keepdims=True),1e-9),np.concatenate([a[2] for a in o])]
        for k,(V,N,C,T,W,_) in s.R.items(): s.ids[k]=add((V[:,:3],N,C,T),MAT[k])
        s.ids['line']=add((s.sh[0][:,:3],N[:1].repeat(len(s.sh[0]),0),s.sh[2],s.sh[3]),8); s.ids['extra']=-1; s.ids['extra9']=-1; s.ids['extraL']=-1
        I=np.eye(4)[:3];k=[a for a in s.R if a in('body','face')]; _inst([(s.ids[a],I) for a in k])
        for i,a in enumerate(k):
            lib.bake(i,40,ct.c_float(.30),ct.c_float(0),ct.c_float(0),ct.c_float(0));c=np.zeros((len(s.R[a][0]),4),F);lib.getc(s.ids[a],fp(c));s.R[a][2][:,3]=c[:,3]
    def skin(s,B,wind=None):
        B=np.asarray(B)[:,:3].reshape(s.nb,12)
        def go(V,N,W,sw,off=0):
            A=(W@B).reshape(-1,3,4); P=np.einsum('nij,nj->ni',A,V);Q=np.einsum('nij,nj->ni',A[:,:,:3],N)
            if wind is not None:
                i=sw>0
                if i.any(): P[i]+=wind(V[i,:3],sw[i])
            return P+Q*off,Q
        for k,(V,N,C,T,W,sw) in s.R.items(): P,Q=go(V,N,W,sw); add((P,Q,C,T),MAT[k],s.ids[k])
        V,N,C,T,W,sw=s.sh; P,Q=go(V,N,W,sw,s.line); add((P,Q,C,T),8,s.ids['line'])
    def extra(s,ps): # 每帧现做的：手、五官、拿的东西。ps=[(网格,材质名,4×4)]
        G={'extra':[],'extra9':[],'extraL':[]}
        for(V,N,C,T),k,M in ps:
            V=V@M[:3,:3].T+M[:3,3];N=N@M[:3,:3].T;m=(V,N,C,T)
            if k=='flat':G['extra9'].append(m)
            else:
                G['extra'].append(m)
                if len(V)>700: G['extraL'].append((V+weld(V,normals(V,T))*s.line,N,np.c_[np.clip(C[:,:3]*.22+[.035,.015,.02],0,1),np.ones(len(C))],T))
        for k,m in(('extra',18),('extra9',9),('extraL',8)):
            if G[k]: s.ids[k]=add(join(G[k]),m,s.ids[k])
            s.on=getattr(s,'on',{});s.on[k]=bool(G[k])
    def inst(s,M): return [(i,M,(1,1,1),0) for k,i in s.ids.items() if i>=0 and s.__dict__.get('on',{}).get(k,True)]
def _inst(L):
    m=np.array([l[0] for l in L],np.int32);M=np.array([l[1] for l in L],F).ravel();t=np.ones((len(L),3),F);lib.set_inst(len(L),ip(m),fp(M),fp(t))
# ================= 人 =================
# 注意：画面是镜像坐标，+x 是他自己的右手边。骨头：0 胯 1 胸 2 头 3/4 大臂(右+x/左) 5/6 小臂 7/8 手 9/10 大腿 11/12 小腿 13/14 脚 15 马尾 16 围巾尾
HC=np.array([0,1.0,0]); HS=.85
SHO=lambda s:np.array([s*.110,ymap(.705),-.005]); ELB=lambda s:np.array([s*.212,ymap(.600),-.004]); WRI=lambda s:np.array([s*.300,ymap(.505),.012])
HIP=lambda s:np.array([s*.070,ymap(.375),0.]); ANK=lambda s:np.array([s*.092,.125,-.002]); KNE=lambda s:(HIP(s)+ANK(s))/2+np.array([0,.0,.004])
PEL=np.array([0,ymap(.50),0]);CHE=np.array([0,ymap(.545),0]);NEC=np.array([0,ymap(.795),-.01])
def hmap(V,k=1.): # 头：捏的时候大一号，这里缩回来
    V=(V-[0,.80,0])*HS*k+[0,.795,0];V[:,1]+=ymap(.80)-.80;return V
class Person:
    def __init__(s,**look):
        s.L=L={**BASE,**look};C={k:hx(v) for k,v in L.items() if isinstance(v,str)};s.C=C;r_=np.random.default_rng(L['seed']);P=[];s.ht=L['headsize'];s.skip=False
        def A(m,tag,k='body',sw=None):
            V,N,c,T=m;V=V.copy();n=len(V);W=np.zeros((n,17));hd=tag[0]=='h'
            if s.skip and k=='body' and tag=='head' or s.skip and tag=='hpony':return
            V=hmap(V,s.ht) if hd else np.c_[V[:,0],ymap(V[:,1]),V[:,2]]; N=N if hd else normals(V,T);x,y,z=V.T;sd=1 if tag[-1]=='+' else -1;i=0 if sd>0 else 1
            if tag=='head':W[:,2]=1
            elif tag=='hpony':W[:,15]=1
            elif tag in('torso','collar'):
                c_=ss(CHE[1]-.07,CHE[1]+.09,y);W[:,0]=1-c_;W[:,1]=c_
                if tag=='torso':
                    for s_,j in((1,3),(-1,4)):q=ss(.085,.15,x*s_)*ss(.80,.87,y)*.55;W*=(1-q)[:,None];W[:,j]+=q
            elif tag[:3]=='arm':
                a,b,e=SHO(sd),ELB(sd),WRI(sd);t=(V-b)@unit(b-a);q=ss(-.045,.045,t);u=(V-a)@unit(b-a);k0=(1-ss(-.02,.07,u))*.55;W[:,5+i]=q;W[:,3+i]=(1-q)*(1-k0);W[:,1]=(1-q)*k0
            elif tag=='scarf':W[:,1]=.75;W[:,2]=.25
            elif tag=='tail':W[:,16]=1
            elif tag=='skirt':
                q=ss(PEL[1]+.02,PEL[1]-.20,y)*.62;l=ss(-.09,.09,x);W[:,0]=1-q;W[:,9]=q*l;W[:,10]=q*(1-l)
            elif tag[:3]=='leg':
                kn=KNE(sd)[1];q=ss(kn+.05,kn-.05,y);h0=ss(HIP(sd)[1]-.02,HIP(sd)[1]+.07,y)*.6;W[:,11+i]=q;W[:,9+i]=(1-q)*(1-h0);W[:,0]=(1-q)*h0
                q=ss(.125,.085,y);W*=(1-q)[:,None];W[:,13+i]+=q
            elif tag[:4]=='foot':q=ss(.14,.10,y);W[:,13+i]=q;W[:,11+i]=1-q
            P.append(((V,N,c,T),k,W,np.zeros(n) if sw is None else sw(V)))
        # --- 头
        hd=[ell(HC,(.228,.205,.212)),ell((.085,.925,.065),(.125,.105,.125),0,.10),ell((-.085,.925,.065),(.125,.105,.125),0,.10)];s.hh=hh=hd+[ell((q*.236,.965,-.005),(.032,.054,.042),0,.010) for q in(-1,1)]
        V,N,c,T=net(hh,.0055,C['skin'])
        for q in(-1,1): e=((V-(HC+D(q*.74,-.33)*.23))*[1,1.4,1]);w=np.exp(-(e**2).sum(1)/.0020)[:,None]*.40;c[:,:3]=c[:,:3]*(1-w)+hx('#e0644c')*w
        A((V,N,c,T),'head','face'); s.on={}
        s.skip=bool(L.get('shell'))
        for q in(-1,1): # 耳朵的边和里面那道弯，侧脸靠它认
            e=lambda y,z,k:(lambda r:r[0]+r[1]*k)(surf(hh,(q*.12,.965,-.005),(q*.12,y,z)))
            A(tube([e(.034*math.cos(a),-.004+.030*math.sin(a),.002) for a in np.linspace(-.5,-5.2,16)],[.0016,.0034,.0036,.0034,.0016],C['skin']*[.50,.30,.28],6,40),'head')
            A(tube([e(y,z,.003) for y,z in((.016,.004),(.014,-.012),(-.002,-.014),(-.012,-.004))],[.0014,.0030,.0030,.0014],C['skin']*[.66,.42,.38],6,20),'head')
        if L['stripes']:
            for k in(0,1):A(tube([(lambda q:q[0]+q[1]*.002)(s.at(-a,-.28-.095*k)) for a in(.66,.76,.86)],[.003,.0075,.0045],hx('#d3402c'),8,12),'head')
        Q=lambda az,el,l=1.:HC+np.array([.238,.215,.226])*l*D(math.radians(az),math.radians(el));H=lambda:C['hair']*r_.uniform(.94,1.08)
        A(net([ell(HC+[0,.022,-.030],(.240,.215,.215)),[1,-.03,0,.885,.235,.40,.215,.215,0,0,0,0,0,0]],.006,C['hair']*.9),'head')
        # (发根角度,发梢角度,发梢高度,宽)：改这张表就换刘海
        for a0,a1,e1,w in L.get('bangs',((-34,-76,-2,.056),(36,76,-4,.058),(50,98,-30,.054),(-48,-100,-30,.054),(-22,-50,14,.056),(26,48,15,.056),(-10,-27,10,.050),(14,23,6,.054),(1,-3,17,.048),(62,116,-44,.050),(-62,-120,-44,.050),(56,86,-20,.034),(-56,-86,-20,.034))):
            A(shard([Q(a0,82),Q(a0*.45+a1*.55,52,1.13),Q(a1*.95,32,1.22),Q(a1*1.03+3,e1+(32-e1)*.42,1.25),Q(a1*1.08+8,e1,1.22)],w,.030,HC,H(),.55),'head')
        lg=L.get('back',-46)
        for a1 in(132,156,180,204,228): A(shard([Q(180,55),Q(a1,20,1.10),Q(a1,(lg+14)/2,1.12),Q(a1+6,lg,1.04 if lg>-60 else 1.25)],.056 if lg>-60 else .072,.030,HC,H()),'head')
        for a1 in range(-160,200,36): A(shard([Q(a1,14,1.03),Q(a1*.9+18,42,1.09),HC+[0,.21,-.06],HC+[0,.245,-.10]],.064,.022,HC,H(),.5),'head')
        B=HC+np.array([0,.232,-.095]);ax=unit([.10,.80,-.50]);s.PB=hmap(B[None],s.ht)[0]
        if L['pony']:
            for tip,m1,w in(((.34,.06,-.10),(.17,.23,-.10),.060),((.30,.17,-.02),(.15,.25,-.04),.052),((.27,-.04,-.17),(.16,.17,-.16),.056),((.16,.02,-.26),(.10,.20,-.20),.056),((.10,.27,-.10),(.03,.19,-.10),.050),((.21,.25,-.14),(.09,.22,-.13),.055),((.02,.04,-.25),(.02,.18,-.19),.052)):
                m1,tip=np.array(m1),np.array(tip);A(shard([B+ax*.005,B+ax*.09+m1*.30,B+m1*1.08,B+(m1+tip)/2+[.035,.035,0],B+tip*1.12],w*1.35,.044,B+[.12,.02,-.10],H(),.45,24),'hpony')
            for i in range(5):A(tube([B+ax*(.016+.0125*i)+ring(ax,12)[j]*(.046+.003*math.sin(i*2+j*.5)) for j in range(13)],[.0078]*13,C['tie']*(.92+.04*i),10,60),'head')
        else:
            A(ball(B+ax*.055,(.085,.078,.085),C['hair']),'head');A(tube([B+ax*.012+q*.062 for q in ring(ax,14)],[.012]*15,C['tie'],10,60),'head')
        s.skip=False
        if L.get('shell'):
            from trilo import dress;dress(s,A,C)
        # --- 身子：衣褶用折线，干脆
        tri=lambda q:np.abs((q/np.pi)%2-1)*2-1
        w1=lambda V:.0075*(np.abs(np.sin(V[:,1]*27+V[:,0]*17+2*np.sin(V[:,2]*14)))**.6-.5)
        to=[cone((0,.700,0),(0,.515,0),.108,.128,.05,((0,0,1),.84))];A(net(to,.005,C['coat'],disp=w1),'torso')
        for sd in(1,-1):
            g='+' if sd>0 else '-';a,b,c=[np.array([p[0],np.interp(p[1],_YT,_Y),p[2]]) for p in(SHO(sd),ELB(sd),WRI(sd))];d=unit(c-b)
            A(net([cone(a,b,.054,.053,.04),cone(b,b+(c-b)*.45,.053,.054,.04)],.0045,C['coat']*1.03,disp=w1),'arm'+g)
            p0=b+(c-b)*.36;A(net([cone(p0,c,.055,.046,0)],.004,C['leather']),'arm'+g)
            for k in(.38,.95):A(tube([b+(c-b)*k+q*(.056 if k<.5 else .048) for q in ring(d,14)],[.0062]*15,C['edge'],8,60),'arm'+g)
            for k in range(3):e=b+(c-b)*(.50+.14*k);n=np.array([0,0,1.]);n=unit(n-d*(n@d));y=np.cross(d,n);e2=e+n*(.054-.005*k);A(tube([e2-y*.017-d*.008-n*.003,e2+n*.003,e2+y*.017+d*.008-n*.003],[.003]*3,C['inner'],6,8),'arm'+g)
        fold=lambda q,a:1+q**1.1*(.060*tri(a*7+.5)+.030*np.sin(a*3+2.1*q));q=np.linspace(0,1,30);y=.535-.215*q;rr=np.interp(q,[0,.3,1],[.128,.158,.208])
        A(lathe(np.r_[y,y[::-1]+.003],np.r_[rr,rr[::-1]-.010],np.r_[rr,rr[::-1]-.010]*.86,C['coat'],168,lambda q,a:fold(1-np.abs(2*q-1),a)),'skirt')
        an=np.linspace(0,2*np.pi,168);k=np.interp(.323,y[::-1],rr[::-1])*fold((.535-.323)/.215,an);A(tube(np.stack([np.sin(an)*k,0*an+.323,np.cos(an)*k*.86],1),[.0085]*5,C['edge'],8,240),'skirt')
        yy=np.linspace(.565,.500,14);b_=np.sin(np.linspace(0,np.pi,14))**.45;A(lathe(yy,.124+.016*b_,(.124+.016*b_)*.88,C['sash'],100,lambda q,a:1+.014*np.sin(q*15+a*2)),'torso')
        A(tube([[.146*math.sin(t),.533,.129*math.cos(t)] for t in np.linspace(0,6.283,25)],[.0058]*25,C['edge'],8,90),'torso');A(net([ell((-.060,.532,.125),(.028,.026,.020),0,.01)],.003,C['sash']),'torso')
        for dx,l in((-.005,.20),(-.045,.15)):A(strip([[-.060+dx*.3,.525,.130],[-.066+dx,.44,.172],[-.072+dx*1.4,.53-l,.214]],.026,C['sash'],26),'skirt',sw=lambda V:np.clip((ymap(.50)-V[:,1])/.25,0,1)*.25)
        # 领口：一片压一片，底下那片到交叉处为止
        tz=lambda x,y:surf(to,(x*.2,y,0),(x*.8,0,max(.04,.115-abs(x)*.3)),.2)
        def band(P2,w,lift,col):
            X=curve([(lambda r:r[0]+r[1]*lift)(tz(a,b)) for a,b in P2],30);t=np.gradient(X,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);n=np.array([tz(a,b)[1] for a,b in curve(np.c_[np.array(P2),np.zeros(len(P2))],30)[:,:2]]);B_=np.cross(t,n);g=np.linspace(-1,1,9)
            a=X[:,None]+B_[:,None]*(w*g)[None,:,None]+n[:,None]*(.006*(1-g**2))[None,:,None];V=np.concatenate([a,(a-n[:,None]*.006)[:,::-1]],1);A(closed(V.reshape(-1,3),gridT(30,18,True),col),'collar')
        band([(0,.75),(0,.70),(0,.655)],.044,.003,C['inner']);band([(.072,.755),(.040,.695),(-.004,.628)],.017,.006,C['trim']);band([(-.076,.755),(-.030,.675),(.052,.572)],.019,.012,C['trim'])
        # 围巾
        s.SB=np.array([.04,ymap(.765),-.10])
        if L['use_scarf']:
            r=lambda t,y,R,q:np.array([R*math.sin(t),y+q*math.cos(t),R*.95*math.cos(t)]);tt=np.linspace(0,6.2832,20)
            for y0,R,q,w in((.768,.096,-.016,.027),(.797,.092,-.008,.026)):A(net([cone(r(tt[i],y0,R,q),r(tt[i+1],y0,R,q),w*(1+.13*math.sin(i*2.1)),w*(1+.13*math.sin(i*2.1+2.1)),.02) for i in range(19)],.005,C['scarf'],disp=lambda V:.0035*np.sin(np.arctan2(V[:,0],V[:,2])*6+V[:,1]*170)),'scarf')
            for dy,l,w in((0,.50,.062),(-.022,.40,.052)): # 尾巴朝 -z 平放，风和惯性每帧算
                A(strip([[.04,.765+dy,-.10],[.04,.765+dy*1.5,-.10-l*.33],[.04,.765+dy*2,-.10-l*.66],[.04,.765+dy*2,-.10-l]],w,C['scarf'],44,0.,(1.,0,0)),'tail',sw=lambda V:np.clip((-.10-V[:,2])/.5,0,1)+1e-4+(2. if dy else 0))
        # 腿
        for sd in(1,-1):
            g='+' if sd>0 else '-';hp=np.array([sd*.070,.375,0]);a=np.array([sd*.092,.125,-.002]);f=np.array([sd*.030,0,.102])
            A(net([cone(hp,a+[0,.10,0],.078,.074,.05)],.005,C['pants'],disp=lambda V:.007*(np.abs(np.sin(V[:,1]*38+V[:,0]*20))**.6-.5)),'leg'+g)
            A(net([cone(a+[0,.095,0],a,.058,.052,0)],.004,C['wrap']*.95,disp=lambda V:.0045*np.abs(np.sin((V@np.array([.4*sd,1,.25]))*85))),'leg'+g);A(tube([a+[0,.100,0]+q*.076 for q in ring(np.array([0,1.,0]),14)],[.008]*15,C['sash'],8,60),'leg'+g)
            A(net([cone(a,a+[0,-.06,0],.060,.056,.03),cone(a+[0,-.068,-.010],a+[0,-.078,0]+f,.055,.050,.04)],.0045,C['boot']*1.15),'foot'+g);A(net([cone(a+[0,-.112,-.012],a+[0,-.112,0]+f*1.02,.060,.055,.02,((0,1,0),.24))],.004,hx('#b98f63')),'foot'+g)
        if L['gourd']:
            g=np.array([.158,.455,.090]);A(net([ell(g,(.040,.042,.038)),ell(g+[0,.052,0],(.025,.026,.025),0,.018),cone(g+[0,.07,0],g+[.004,.092,0],.009,.007,.01)],.003,hx('#c98b3c')),'skirt');A(tube([g+[0,.030,0]+q*.030 for q in ring(np.array([0,1.,0]),12)],[.005]*13,C['sash'],8,40),'skirt')
        s.a=Actor(P,17);s.hands={(n,sd):s.hand(n,sd) for n in('relax','fist','point','jue','palm') for sd in(1,-1)};s.last={}
    def at(s,az,el):
        k=(round(az,3),round(el,3));s.on_=getattr(s,'on_',{})
        if k not in s.on_:s.on_[k]=surf(s.hh,HC,D(az,el))
        return s.on_[k]
    def hand(s,n,sd): # 以手腕为原点，d 往指尖，f 是拇指那一侧，p 是掌心
        d=unit(WRI(sd)-ELB(sd));f=np.array([0,0,1.]);f=unit(f-d*(f@d));p=np.cross(d,f)*-sd if np.cross(d,f)[0]*sd>0 else np.cross(d,f)*sd;p=unit(p) if p[0]*sd<0 else -unit(p)
        c=d*.045;h=[ell(c,(.001,.001,.001)),cone(d*-.01,d*.02,.030,.031,.02),cone(c+f*.012,c-f*.012,.032,.031,.02,(p,.72))]
        curl=dict(relax=(.45,.55,.6,.65),fist=(1.75,1.75,1.75,1.75),point=(.02,1.75,1.75,1.75),jue=(.0,.0,1.8,1.8),palm=(.05,.0,.0,.05))[n];sp=dict(palm=.16,jue=0.).get(n,.05)
        for j in range(4):
            u=(1.5-j);q=c+d*.026+f*(.0165*u);a=curl[j];l=(.033,.036,.034,.028)[j]*(1.25 if a<.1 else 1.);r=.0128 if j<3 else .0115;d1=unit(d*math.cos(a)+p*math.sin(a)+f*sp*u);d2=unit(d*math.cos(a*1.75)+p*math.sin(a*1.75)+f*sp*u);m=q+d1*l;h+=[cone(q,m,r,r*.96,.006),cone(m,m+d2*l*.8,r*.96,r*.80,.003)]
        t0=c-d*.006+f*.026;fs=n in('fist','point','jue');t1=t0+(d*.016+f*.018+p*.014 if not fs else d*.020+f*.004+p*.026);t2=t1+(d*.026+f*.004+p*.004 if not fs else d*.012-f*.024+p*.006);h+=[cone(t0,t1,.0145,.0132,.014),cone(t1,t2,.0130,.0105,.004)]
        return net(h[1:],.0030,s.C['skin'])
    def face(s,o):
        """mood: calm happy angry sad shock effort；blink 0~1；look(左右,上下)；talk 0~1"""
        md=o.get('mood','calm');bl=o.get('blink',0.);lx,ly=o.get('look',(0,0));tk=o.get('talk',0.);r=[];HM=s.C['hair']*1.0;INK=hx('#1a1216')
        def A(m,k='body'):V,N,C,T=m;r.append(((hmap(V,s.ht),N,C,T),k))
        op=max(.06,(1-bl)*dict(shock=1.12,effort=.62,angry=.86,sad=.88).get(md,1.))
        for sd in(-1,1):
            p,n=s.at(sd*.40,-.12);R=frame_(n)
            if md=='happy':A(tube([(lambda q:q[0]+q[1]*.003)(s.at(sd*.40+a,-.13+b)) for a,b in((-.115,-.045),(-.06,.05),(0,.085),(.06,.05),(.115,-.045))],[.004,.0085,.0095,.0085,.004],INK,8,24));
            else:
                if op<.3:A(tube([(lambda q:q[0]+q[1]*.003)(s.at(sd*.40+a,-.15+b)) for a,b in((-.11,.02),(0,-.015),(.11,.02))],[.004,.0075,.004],INK,8,20))
                else:
                    p=p+R[:,0]*lx*.010+R[:,1]*ly*.010;e=ball(p-n*.002,(.0265,.043*op,.016),INK,R);q=(e[0]-p)@R;k=np.clip((-.004-q[:,1])/.022,0,1)*np.clip(1-np.hypot(q[:,0]/.021,(q[:,1]+.006)/(.036*op))**6,0,1);e[2][:,:3]=e[2][:,:3]*(1-k[:,None])+hx(s.L.get('iris','#8f5228'))*k[:,None];r.append(((hmap(e[0],s.ht),*e[1:]),'flat'))
                    A(ball(p+R@np.array([-.007+lx*.003,.015*op,.0135]),(.0065,.0085*op,.004),(1.,1.,1.),R,10,12),'flat')
            di,do=dict(calm=(0,0),happy=(.07,.05),angry=(-.045,.05),sad=(.11,-.05),shock=(.13,.13),effort=(-.04,.02)).get(md,(0,0));b=o.get('brow',0.)*.08
            A(net([cone(a,b_,r1,r2,.01) for a,b_,r1,r2 in(lambda X:((X[0],X[1],.009,.0118),(X[1],X[2],.0118,.0045)))([(lambda q:q[0]+q[1]*.003)(s.at(sd*az,el+b)) for az,el in((.20,.052+di),(.37,.118+(di+do)/2),(.60,.128+do))])],.0028,HM))
        M=dict(calm=((-.17,-.43),(-.06,-.465),(.07,-.46),(.19,-.405)),happy=((-.24,-.40),(-.1,-.49),(.1,-.49),(.24,-.40)),angry=((-.15,-.47),(-.05,-.44),(.05,-.44),(.15,-.47)),sad=((-.14,-.48),(-.05,-.445),(.05,-.445),(.14,-.48)),effort=((-.16,-.45),(-.05,-.455),(.05,-.455),(.16,-.45)),shock=None)[md]
        if tk<.08 and md=='shock':tk=.75
        if tk>=.08:
            p,n=s.at(.0,-.47);R=frame_(n);w,h=(.030+.006*tk,.008+.030*tk) if md!='shock' else(.020,.034*tk);A(ball(p-n*.004,(w,h,.0075),hx('#6b2420'),R,20,28),'flat');tk>.3 and A(ball(p-n*.0025+R[:,1]*-h*.48,(w*.62,h*.40,.0075),hx('#d5675a'),R,14,20),'flat')
        else:A(tube([(lambda q:q[0]+q[1]*.001)(s.at(a,b)) for a,b in M],[.0025,.0045,.0045,.0025],hx('#7a3027'),8,20))
        return r
    def pose(s,o,t=0.):
        """o 里全用度和米，见 SKILL.md 的动作表"""
        R_=math.radians;g=lambda k,d=0.:o.get(k,d)
        hip=PEL+np.array([g('hipx'),g('hipy'),g('hipz')]);P=ry(R_(g('hipyaw')))@rz(R_(g('hiproll')))@rx(R_(g('hiplean')));B=[None]*17;B[0]=rig(P,PEL,hip)
        C=P@ry(R_(g('twist')))@rz(R_(g('side')))@rx(R_(g('lean')));cp=(B[0]@np.r_[CHE,1])[:3];B[1]=rig(C,CHE,cp)
        N=C@ry(R_(g('headyaw')))@rx(R_(-g('headup')))@rz(R_(g('tilt')));nk=(B[1]@np.r_[NEC,1])[:3];B[2]=rig(N,NEC,nk)
        wr=o.get('wind',(0,0,0));pl=o.get('pony',(0,0));B[15]=B[2]@rig(rz(R_(pl[0]))@rx(R_(pl[1])),s.PB)
        for sd,nm,i in((1,'armR',0),(-1,'armL',1)):
            f,ou,e,tw=(tuple(o.get(nm,(4,16,14,0)))+(0,))[:4];a,b,w=SHO(sd),ELB(sd),WRI(sd)
            so,co,sf,cf=math.sin(R_(ou)),math.cos(R_(ou)),math.sin(R_(f)),math.cos(R_(f));u=np.array([so*sd,-co*cf,co*sf]);bend=_about(u,R_(tw)*sd)@np.array([0,sf,cf]);v=u*math.cos(R_(e))+bend*math.sin(R_(e))
            U=C@swing(b-a,u);sh=(B[1]@np.r_[a,1])[:3]+C@np.array([0,g('shrug')*.03,0]);B[3+i]=rig(U,a,sh);el=(B[3+i]@np.r_[b,1])[:3];E=swing(U@unit(w-b),C@v)@U;B[5+i]=rig(E,b,el);B[7+i]=rig(E@rz(0),w,(B[5+i]@np.r_[w,1])[:3])
        for sd,nm,i in((1,'footR',0),(-1,'footL',1)):
            x,y,z,pt=(tuple(o.get(nm,(0,0,0,0)))+(0,0,0,0))[:4];a,k,h=ANK(sd),KNE(sd),HIP(sd);l1,l2=np.linalg.norm(k-h),np.linalg.norm(a-k);hp=(B[0]@np.r_[h,1])[:3];Fy=ry(R_(g('footyaw')));Fr=Fy@rx(R_(pt));hl=np.array([a[0],0,-.03]);to=np.array([a[0],0,.115]);pv=to if pt>0 else hl   # 抬脚跟绕脚尖，抬脚尖绕脚跟
            an=Fy@(pv+np.array([x,y,z]))+Fr@(a-pv);d=an-hp;l=np.linalg.norm(d);l_=min(l,(l1+l2)*.998)
            if l>l_:an=hp+d/l*l_;d=an-hp;l=l_
            c=np.clip((l1*l1+l*l-l2*l2)/(2*l1*l),-1,1);ax=unit(d);fw=P@unit([sd*.16,0,1.]);fw=unit(fw-ax*(fw@ax));kn=hp+ax*l1*c+fw*l1*math.sqrt(1-c*c);T1=swing(P@(k-h),kn-hp)@P;B[9+i]=rig(T1,h,hp);B[11+i]=rig(swing(T1@(a-k),an-kn)@T1,k,kn);B[13+i]=rig(Fr,a,an)
        B[16]=rig(np.eye(3),s.SB,(B[1]@np.r_[s.SB,1])[:3]);W=np.array(wr,float)
        def wind(V,sw):
            o_=np.zeros_like(V);ta=V[:,2]<-.08;k=np.where(sw>=2,sw-2,sw);L=.5*k
            if ta.any():  # 围巾尾：沿着（风+惯性+一点下垂）的方向展开，波往外跑
                i=ta;k_=k[i][:,None];L_=L[i][:,None];b=C@np.array([0,0,-.42]);d=unit(b+W+np.array([0,-.42,0]));ph=(sw[i]>=2)*1.6;sd=unit(np.cross(d,[0,1.,0]));up=np.cross(sd,d);x=V[i]-s.SB;v=x[:,1:2];u=x[:,0:1]
                am=.030+.055*min(1.5,np.linalg.norm(W));q=sw[i][:,None];c=d*L_+unit(C@np.array([0,0,-1.]))*.03*np.exp(-k_*6)
                P_=c+up*(v+am*k_*np.sin(L_*13-t*7+ph[:,None]))+sd*(u+am*1.1*k_*np.sin(L_*10-t*5.6+ph[:,None]*1.3));o_[i]=P_-x
            i=~ta
            if i.any():o_[i]=(W*.10+np.array([.012*math.sin(t*5),0,.012*math.sin(t*4+1)]))*sw[i][:,None]*4*k[i][:,None]
            return o_
        s.a.skin(B,wind);ex=[(m,k,B[2]) for m,k in s.face(o)]
        for sd,nm,i in((1,'handR',0),(-1,'handL',1)):
            M=B[7+i]@rig(np.eye(3),np.zeros(3),WRI(sd));ro=o.get('wr'+nm[-1]);
            if ro:d=unit(WRI(sd)-ELB(sd));M=M@rig(_about(d,R_(ro[0])*sd)@_about([0,0,1.],R_(ro[1])*sd),np.zeros(3))
            ex.append((s.hands[o.get(nm,'relax'),sd],'body',M));s.last[nm]=M
            if o.get('hold'+nm[-1]):ex+=[(m,k,M@grip(sd)) for m,k in o['hold'+nm[-1]]]
        s.a.extra(ex);s.last.update(head=B[2]@np.r_[hmap(HC[None])[0],1],chest=B[1]@np.r_[CHE+[0,.12,0],1],tip={q:(s.last['hand'+q]@np.r_[unit(WRI(g_)-ELB(g_))*.142,1])[:3] for q,g_ in(('R',1),('L',-1))});return s
    def inst(s,M):return s.a.inst(M)
def _about(d,a):d=unit(d);K=np.array([[0,-d[2],d[1]],[d[2],0,-d[0]],[-d[1],d[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def grip(sd): # 手里的东西：东西自己沿 +y 长，握点在原点，转成从拳眼那头伸出去
    d=unit(WRI(sd)-ELB(sd));f=np.array([0,0,1.]);f=unit(f-d*(f@d));M=np.eye(4);x=np.cross(f,d);M[:3,:3]=np.stack([x,f,np.cross(x,f)],1);M[:3,3]=d*.052;return M
def sword(col='#dfe6ea',guard='#c9963e',wrap='#b93a26',L=.62):
    y=np.linspace(.06,L,30);w=.019*np.interp(y,[.06,L-.07,L],[1,.82,0]);V=[]
    for q,z in((-1,0),(0,.0055),(1,0),(0,-.0055)):V.append(np.stack([w*q,y,np.full(30,z)*np.interp(y,[L-.05,L],[1,0])],1))
    V=np.array(V).transpose(1,0,2);Vs=[];Ts=[]
    for i in range(4):Vs.append(np.stack([V[:,i],V[:,(i+1)%4]],1).reshape(-1,3));Ts.append(gridT(30,2)+i*60)
    g=np.linspace(-.07,.045,40);return [(closed(np.concatenate(Vs),np.concatenate(Ts),hx(col)),'body'),(net([cone((-.045,.052,0),(.045,.052,0),.010,.010,0),ell((0,.052,0),(.020,.016,.014),0,.01)],.003,hx(guard)),'body'),(lock2(np.stack([0*g,g,0*g],1),.0105+.0016*np.abs(np.sin(g*420)),hx(wrap),12),'body'),(ball((0,-.078,0),(.014,.014,.014),hx(guard)),'body')]
# ================= 剑鞘貂 =================
# 骨头：0 身(胯) 1 前胸 2 头颈 3..6 腿(左前 右前 左后 右后) 7 尾剑
class Ferret:
    NK=np.array([0,.255,.125]);TL=np.array([0,.285,-.305]);LEG=[np.array([q*.058,.15,z]) for z in(.10,-.20) for q in(1,-1)]
    def __init__(s,fur='#e6dccd',sock='#3a3036',sheath='#2b4a4a',brass='#c9963e',red='#b93a26',eye='#140d10'):
        WH,DK,BR,RD=map(hx,(fur,sock,brass,red));P=[];s.eye=eye
        def A(m,tag,k='body'):
            V=m[0];x,y,z=V.T;W=np.zeros((len(V),8))
            if tag=='head':W[:,2]=1
            elif tag=='tail':W[:,7]=1
            elif tag=='neck':W[:,2]=.35;W[:,1]=.65
            else:
                c=ss(-.12,.04,z);h=ss(.25,.37,y)*ss(.0,.06,z);tl=ss(.255,.31,y)*ss(-.22,-.27,z);W[:,0]=(1-c)*(1-tl);W[:,1]=c*(1-h);W[:,2]=c*h;W[:,7]=(1-c)*tl;lg=ss(.165,.085,y)
                fr=z>-.05
                for i in range(4):q=lg*((x>0)==(i%2==0))*(fr==(i<2));W*=(1-q)[:,None];W[:,3+i]+=q
            P.append((m,k,W,np.zeros(len(V))))
        bd=[cone((0,.175,-.22),(0,.190,-.06),.088,.074,.06),cone((0,.190,-.06),(0,.195,.09),.074,.084,.06),cone((0,.22,.11),(0,.385,.155),.080,.056,.07),cone((0,.205,-.26),(0,.335,-.335),.058,.034,.06)]
        for q in(-1,1):bd+=[cone((q*.052,.16,.09),(q*.066,.045,.115),.044,.033,.04),ell((q*.067,.030,.135),(.036,.027,.046),0,.02),cone((q*.056,.16,-.20),(q*.074,.045,-.205),.056,.034,.04),ell((q*.075,.030,-.185),(.036,.027,.046),0,.02)]
        V,N,C,T=net(bd,.005,WH);w=np.clip((.080-V[:,1]+.016*np.abs(np.sin(V[:,0]*60+V[:,2]*50)))/.006,0,1)[:,None];C[:,:3]=C[:,:3]*(1-w)+DK*1.25*w;A((V,N,C,T),'body')
        O=np.array([0,.452,.175]);s.O=O;mv=lambda m:(m[0]+O,*m[1:]);c0=np.zeros(3)
        s.hd=hd=[ell(c0,(.094,.078,.100)),ell((.038,-.026,.036),(.044,.037,.052),0,.05),ell((-.038,-.026,.036),(.044,.037,.052),0,.05),cone((0,-.014,.07),(0,-.026,.146),.040,.019,.05)]
        ea=[]
        for q in(-1,1):ea+=[cone((q*.054,.048,-.022),(q*.090,.128,-.040),.034,.007,.018,((0,0,1),.42))]
        V,N,C,T=net(hd+ea,.0040,WH/[.93,.91,.97])
        for q in(-1,1): # 耳朵里的粉、耳尖的黑
            e=V-[q*.072,.086,-.018];w=np.exp(-((e*[1.5,.8,1])**2).sum(1)/.00045)[:,None]*(N[:,2]>.2)[:,None]*.8;C[:,:3]=C[:,:3]*(1-w)+hx('#d98d78')*w
        w=np.clip((V[:,1]-.108)/.004,0,1)[:,None];C[:,:3]=C[:,:3]*(1-w)+DK*1.25*w;A(mv((V,N,C,T)),'head','face')
        A(mv(net([ell((0,-.014,.164),(.0145,.0105,.010))],.0016,hx('#2a1a1c'))),'head','bead')
        p,n=surf(hd,c0,D(0,.62));R=frame_(n);v=net([ell((0,0,0),(.010,.016,.006))],.0015,RD);A(mv((v[0]@R.T+p+n*.006,v[1]@R.T,v[2],v[3])),'head')
        for q in(-1,1):
            f=lambda a:np.array([a[0]*q,a[1],a[2]])+O
            for a,b,c_,w in(((.058,-.008,.035),(.102,-.026,.010),(.140,-.052,-.028),.030),((.050,-.032,.030),(.084,-.064,.008),(.104,-.104,-.020),.028)):A(shard([f(a),f(b),f(c_)],w,.017,O,WH,.8),'head')
            for e in(((.055,.22,.10),(.085,.16,.09),(.088,.105,.055)),((.060,.19,-.19),(.092,.14,-.21),(.098,.085,-.245)),((.058,.20,-.22),(.084,.17,-.28),(.085,.13,-.325))):A(shard([np.array(k)*[q,1,1] for k in e],.036,.018,(0,.2,e[0][2]),WH,.8),'trunk')
        for x,y,w in((0,.0,.046),(-.036,.022,.038),(.036,.022,.038),(-.018,-.045,.034),(.020,-.040,.034)):A(shard([[x*.8,.300+y,.165],[x*1.1,.240+y,.198],[x*1.3,.170+y,.188]],w,.020,(0,.25,.05),WH,.8),'neck')
        for i in range(8):z=i*math.pi/4;u=np.array([math.sin(z),math.cos(z)*.75,math.cos(z)*.65]);b=np.array([0,.315,-.322]);A(shard([b+u*.030-[0,.035,-.02],b+u*.052+[0,.015,-.012],b+u*.058+[0,.085,-.045]],.030,.014,b,WH,.8),'tail')
        d=unit([0,.115,.055]);e=np.array([0,.325,.138]);A(tube([e+q*.074 for q in ring(d,16)],[.010]*17,RD,10,70),'neck');b=e+np.array([0,-.022,.084]);A(ball(b,(.024,.024,.024),BR*1.1),'neck');A(tube([b+np.array([x,-.006,math.sqrt(.0246**2-x*x-.000036)]) for x in np.linspace(-.016,.016,7)],[.0025]*7,DK,6,12),'neck')
        K=curve([[0,.305,-.315],[0,.42,-.385],[0,.56,-.425],[0,.72,-.435],[0,.86,-.420]],60);t=np.gradient(K,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);x=np.array([1.,0,0]);n=np.cross(x,t);a=np.linspace(0,2*np.pi,32,endpoint=False);sp=lambda q,p:np.sign(q)*np.abs(q)**p;s.K=K
        def sh(i0,i1,col,k=1.):j=np.arange(i0,i1);w=np.interp(j,[0,59],[.024,.034])*k;V=K[j][:,None]+n[j][:,None]*(w[:,None]*sp(np.cos(a),.8)[None])[...,None]+x*((.0165*k)*sp(np.sin(a),.8))[None,:,None];V=np.concatenate([K[j[0]][None,None].repeat(32,1),V,K[j[-1]][None,None].repeat(32,1)]);A(closed(V.reshape(-1,3),gridT(len(V),32,True),col),'tail')
        sh(6,59,hx(sheath));[sh(i,j,BR,k) for i,j,k in((8,13,1.16),(27,30,1.16),(44,47,1.16),(53,60,1.18))]
        e=K[-1];u=t[-1];f=n[-1];A(net([cone(e+u*.010-f*.062,e+u*.010+f*.062,.013,.013,.0,(x,.8)),ell(e+u*.010,(.022,.018,.030),0,.02)],.003,BR),'tail');g=np.linspace(0,1,60);A(lock2(e+u*(.02+.11*g)[:,None],.0155+.0028*np.abs(np.sin(g*34)),RD*.9,16),'tail');A(ball(e+u*.145,(.021,.021,.021),BR),'tail')
        q=e+u*.150;A(tube([q,q+[0,.03,-.03],q+[0,0,-.065],q+[0,-.06,-.075]],[.004]*4,RD,8,24),'tail')
        for i in range(16):z=i*2.4;w=.012*math.sqrt(i/16);A(tube([q+[0,-.06,-.075],q+[w*math.cos(z),-.10,-.078+w*math.sin(z)],q+[w*1.7*math.cos(z)+.012,-.175,-.08+w*1.7*math.sin(z)]],[.003,.003,.0012],RD,5,8),'tail')
        s.a=Actor(P,8)
    def pose(s,o,t=0.):
        """bob 起伏 pitch 抬前身 bend 身子左右弯 headyaw headup tilt tail(左右,前后) legs 四条腿(前后米,抬高米) mood blink"""
        R_=math.radians;g=lambda k,d=0.:o.get(k,d);B=[None]*8;c=np.array([0,.19,-.05]);R=rx(-R_(g('pitch')))@rz(R_(g('roll')));b=np.array([0,g('bob'),0])
        B[0]=rig(R@ry(-R_(g('bend'))*.5),c,c+b);B[1]=rig(R@ry(R_(g('bend'))*.5),c,c+b);NK=s.NK;Q=B[1][:3,:3]@ry(R_(g('headyaw')))@rx(-R_(g('headup')))@rz(R_(g('tilt')));B[2]=rig(Q,NK,(B[1]@np.r_[NK,1])[:3]);tl=o.get('tail',(0,0));B[7]=rig(B[0][:3,:3]@rz(R_(tl[0]))@rx(R_(tl[1])),s.TL,(B[0]@np.r_[s.TL,1])[:3])
        for i,h in enumerate(s.LEG):
            z,y=o.get('legs',((0,0),)*4)[i];p=(B[1 if i<2 else 0]@np.r_[h,1])[:3];f=np.array([h[0]*1.2,y,h[2]+z+(.015 if i<2 else 0)]);d=f-p;a=math.atan2(d[2]-.015*(i<2),-d[1]);k=min(1.15,np.linalg.norm(d)/.152);M=rx(-a)@np.diag([1,max(.55,k),1]);B[3+i]=rig(M,h,p)
        s.a.skin(B);ex=[];md=o.get('mood','calm');bl=o.get('blink',0.)
        for q in(-1,1):
            p,n=surf(s.hd,(0,0,0),D(q*.47,.12)) if not hasattr(s,'_e%d'%q) else getattr(s,'_e%d'%q);setattr(s,'_e%d'%q,(p,n));R=frame_(n)@rz(-q*.22)
            if md=='happy' or bl>.7:z=1 if md=='happy' else -.5;ex.append((tube([p+s.O+R@np.array([u*.019,z*.010*(1-u*u)-.002,.004]) for u in np.linspace(-1,1,7)],[.0022,.0042,.005,.005,.005,.0042,.0022],hx(s.eye),8,20),'body',B[2]))
            else:ex.append((ball(p+s.O-n*.002,(.0185,.0225*(1-bl),.013),hx(s.eye),R),'flat',B[2]));ex.append((ball(p+s.O+R@np.array([-.005,.0078*(1-bl),.0112]),(.005,.006*(1-bl),.003),(1,1,1),R,10,12),'flat',B[2]))
            ex.append((tube([surf(s.hd,(0,-.03,.06),v)[0]+s.O for v in((0,-.42,1),(q*.22,-.62,1),(q*.45,-.52,1))],[.0022,.0026,.0014],hx('#3a3036'),6,14),'body',B[2]))
        s.a.extra(ex);s.last=dict(blade=[(B[7]@np.r_[k,1])[:3] for k in s.K[6::8]],head=(B[2]@np.r_[s.O,1])[:3]);return s
    def inst(s,M):return s.a.inst(M)
