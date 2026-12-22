# 背影行者：六头身，长袍、束腰、发髻。远景用，不画五官。每帧按姿势重新捏（几毫秒）。人面朝 +z，单位米
from geo import *
ROBE=hx('#474c62');ROBE2=hx('#353a4e');SASH=hx('#ece6da');HAIR=hx('#2a262e');SKIN=hx('#e9b996');BOOT=hx('#2c2730');COLL=hx('#d9d4cc')
class Walker:
    def __init__(s):s.i=[-1,-1]
    def pose(s,d,wk,t,wind=(.4,0.)):
        """d 走过的路程，wk 走动的幅度 0~1，wind 袍子被吹的方向（身子坐标 x,z）"""
        ST=.64;ph=math.pi*d/ST;c,sn=math.cos(ph),math.sin(ph);bob=(.020*math.cos(2*ph)-.018)*wk;hp=np.array([.012*sn*wk,.94+bob,0.]);P=[]
        ft=[]
        for b,sd in((0,1),(1,-1)):
            u=(d/(2*ST)+b*.5)%1;A=ST*.5*wk
            if u<.5:z,y=A*(1-4*u),0.
            else:h=(u-.5)*2;z,y=-A*math.cos(math.pi*h),.11*wk*math.sin(math.pi*h)**1.2
            f=np.array([sd*.095,y,z]);ft.append(f);k=(hp+f)/2+[sd*.02,.02,.09*wk*(1 if u>=.5 else .35)+.02]
            P.append(tube([hp+[sd*.09,-.1,0],k,f+[0,.11,0]],[.085,.07,.055],ROBE2,14,14));P.append(tube([f+[0,.24,-.01],f+[0,.08,-.005],f+[0,.05,.05],f+[0,.04,.15]],[.062,.060,.058,.036],BOOT,14,16))
        # 袍子下摆：跟着腿前后撑开，风从一边吹
        g=.6+.4*math.sin(t*2.1);W=np.array(wind)*g;fr=max(f[2] for f in ft);bk=-min(f[2] for f in ft)
        n=26;m=72;a=np.linspace(0,2*np.pi,m,endpoint=False)[None];q=np.linspace(0,1,n)[:,None];y=1.07-.80*q;fold=1+(.075*np.sin(a*7+1.3)+.045*np.sin(a*12+t*1.7))*q**1.3
        rx=(.150+.105*q**.8)*fold;ca=np.cos(a);rz=(.112+.10*q+np.where(ca>0,fr,bk)*.62*q**1.4)*fold;lag=.05*wk*math.sin(ph-.7)*q**2
        X=np.sin(a)*rx+W[0]*.20*q**1.8*(1+.25*np.sin(q*5-t*5+a))+hp[0]+lag;Z=ca*rz+W[1]*.2*q**1.8-.03*wk*q;Y=y+bob+.02*np.sin(a*5+t*3)*q**3+.03*np.abs(W[0])*q**2*np.maximum(0,np.sin(a)*np.sign(W[0]))
        sk=np.stack([X,Y*np.ones_like(X),Z],-1).reshape(-1,3);col=np.where((np.abs(a-math.pi)<.05)*np.ones_like(q)>0,.78,1.)[...,None]*ROBE;col=np.where((q>.955)[...,None]*np.ones_like(col)>0,ROBE2*.8,col);P.append(closed(sk,gridT(n,m,True),col.reshape(-1,3)))
        o=np.array([hp[0],bob,0]);L_=.035*wk
        yy=np.array([1.02,1.08,1.16,1.27,1.36,1.42,1.455,1.475]);T=lathe(yy,[.148,.142,.160,.186,.188,.150,.085,.052],[.108,.104,.114,.122,.112,.090,.066,.050],ROBE,48);P.append((T[0]+o+np.c_[0*yy.repeat(48),0*yy.repeat(48),(yy.repeat(48)-1.02)*L_*2],*T[1:]))
        P.append((lambda b:(b[0]+o,*b[1:]))(lathe([1.035,1.045,1.075,1.105,1.115],[.150,.163,.163,.161,.146],[.108,.124,.123,.121,.106],SASH,48)))
        # 腰带垂头
        e=o+[-.03,1.07,-.125];P.append(strip([e,e+[W[0]*.03,-.12,-.03],e+[W[0]*.09,-.25,-.035+.01*math.sin(t*4)],e+[W[0]*.17,-.36,-.03]],.020,SASH,14))
        P.append(tube([o+[0,1.45,.012],o+[0,1.49,.015]],[.066,.058],COLL,20,6));P.append(tube([o+[0,1.46,.015],o+[0,1.56,.028]],[.050,.050],SKIN,16,6))
        hd=o+[0,1.625,.035+L_]
        P.append(ball(hd,(.082,.105,.092),SKIN));P.append(ball(hd+[0,.022,-.014],(.093,.102,.097),HAIR));[P.append(ball(hd+[k*.088,-.012,.0],(.014,.026,.018),SKIN,None,10,12)) for k in(-1,1)]
        P.append(ball(hd+[0,.150,-.030],(.044,.046,.044),HAIR,None,14,18));P.append(tube([hd+[0,.105,-.026],hd+[0,.128,-.028]],[.030,.030],SASH*.8,14,5));P.append(tube([hd+[-.075,.146,-.03],hd+[.075,.152,-.03]],[.005,.005],hx('#b08a4a'),8,4))
        for sd,sw in((1,-c*wk),(-1,c*wk)): # 袖子
            S0=o+[sd*.165,1.385,L_];E=S0+[sd*.060,-.265,.10*sw-.02];H_=E+[sd*.015,-.215,.15*sw+.045+.03*wk]
            P.append(tube([S0+[-sd*.03,.012,0],S0*.5+E*.5+[sd*.012,0,0],E,E*.35+H_*.65],[.066,.066,.066,.088],ROBE*1.02,20,18));P.append(tube([E*.40+H_*.60,E*.30+H_*.70],[.0885,.089],ROBE2*.85,20,5));P.append(ball(H_+[0,-.005,0],(.034,.048,.040),SKIN,None,12,14))
        m=join(P);s.i[0]=add((m[0],m[1],m[2],m[3]),18,s.i[0]);C=np.c_[m[2][:,:3]*.25,np.ones(len(m[0]))];s.i[1]=add((m[0]+weld(m[0],m[1])*.0055,m[1],C,m[3]),8,s.i[1])
    def inst(s,M):return [(k,M,(1,1,1),0) for k in s.i]
