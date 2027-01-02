# 近景的衣服：真布料的样子。粗针毛衣、牛仔裤；褶子按骨头弯多少堆在手肘、腰、膝盖、脚踝；纹路贴在身上，人动纹路跟着动
from jin import *
import tie
from scipy.ndimage import map_coordinates,gaussian_filter
PI=np.pi;_N=None
def N(u,v,s=0):
    """连续的随机起伏，0 附近"""
    global _N
    if _N is None:
        q=np.random.default_rng(11);_N=sum(cv2.resize(np.tile(q.normal(0,1,(n,n)),(3,3)).astype(np.float32),(768,768),interpolation=cv2.INTER_CUBIC)[256:512,256:512]*a for n,a in((8,.55),(16,.3),(32,.15)))
    return map_coordinates(_N,[np.mod(np.asarray(u)*32+s*37.3,256),np.mod(np.asarray(v)*32+s*91.7,256)],order=1,mode='grid-wrap')
def lengths(x):return np.linalg.norm(x,axis=-1)
def leng(x,w=.62):
    """一道一道的褶：鼓的地方圆，凹的地方窄"""
    return (.5+.5*np.cos(2*PI*x))**w-.62
ssm=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def texs():
    """粗针毛衣、牛仔布。图里只有花纹深浅，颜色另给"""
    if '粗针' in TEXN:return
    n=1024;y,x=np.mgrid[0:n,0:n]/n;q=np.random.default_rng(5)
    C_=12;Rw=16;cx=(x*C_)%1;row=y*Rw;v=(row+np.abs(cx-.5)*1.1)%1 # 人字针
    hh=np.clip(1-np.abs(cx-.5)*2,0,1)**.35*(.35+.65*np.sin(PI*np.clip(v,0,1))**.7);side=np.where(cx<.5,(cx*2),(2-cx*2));hh*=.45+.55*np.sin(PI*np.clip(side,0,1))**.5
    fz=gaussian_filter(q.normal(0,1,(n,n)),1.1,mode='wrap');fz/=fz.std();hh=np.clip(hh+.05*fz,0,1);big=gaussian_filter(q.normal(0,1,(n,n)),60,mode='wrap');big/=big.std()
    c=(.50+.50*hh)*(1+.05*big)*(1+.05*fz);tex('粗针',np.repeat(np.clip(c,0,1)[...,None],3,2),np.full((n,n),.98),hh,.0042,.20);mat('粗针','粗针',ro=1.,sheen=.35,bump=1.5)
    rib=(.5+.5*np.cos(2*PI*x*20))**.7;rib=np.clip(rib+.04*fz,0,1);tex('罗纹',np.repeat(np.clip(.48+.52*rib,0,1)[...,None],3,2),np.full((n,n),.98),rib,.0045,.20);mat('罗纹','罗纹',ro=1.,sheen=.3,bump=1.4)
    tw=.5+.5*np.sin(2*PI*(x*110+y*110));th=gaussian_filter(q.normal(0,1,(n,n)),(14,.8),mode='wrap');th/=th.std();sp=gaussian_filter(q.normal(0,1,(n,n)),2.2,mode='wrap');sp/=sp.std()
    c=.80+.07*tw+.035*th+.045*sp;tex('牛仔',np.repeat(np.clip(c,0,1)[...,None],3,2),np.full((n,n),.97),np.clip(.5+.25*tw+.04*th+.05*sp,0,1),.0009,.30);mat('牛仔','牛仔',ro=1.,sheen=.06,bump=1.)
    mat('斜纹','牛仔',ro=1.,sheen=.12,bump=.8)
class Duan:
    """一段骨头：l 顺着往下走多少米，a 绕一圈的角度，r 离轴多远。lo..hi 这段占的范围，R 粗细，ex ez 横向压扁多少"""
    def __init__(s,M,lo,hi,R_,ex=1.,ez=1.):s.M=M;s.I=np.linalg.inv(M);s.lo,s.L,s.R,s.ex,s.ez=lo,hi,R_,ex,ez;s.dir=-nz(M[:3,1])
    def at(s,v):q=v@s.I[:3,:3].T+s.I[:3,3];return -q[...,1],np.arctan2(q[...,0],q[...,2]),np.hypot(q[...,0],q[...,2])
    def gap(s,v):q=v@s.I[:3,:3].T+s.I[:3,3];l=-q[...,1];return np.hypot(np.hypot(q[...,0]/s.ex,q[...,2]/s.ez),l-np.clip(l,s.lo,s.L))-s.R
def wan(A,B):
    """两段之间弯了多少（0 直 1 直角），和往哪边弯（A 的角度）"""
    c=np.clip(A.dir@B.dir,-1,1);d=A.I[:3,:3]@(B.dir-A.dir*c);return float(np.arccos(c)/(PI/2)),float(np.arctan2(d[0],d[2]))
def gui(D_,v):
    g=np.stack([d.gap(v) for d in D_],1);w=np.exp(-(g-g.min(1,keepdims=True))/.014);return g.argmin(1),w/w.sum(1,keepdims=True)
def tie_uv(D_,own,P3):
    """每个三角归一段骨头，纹路顺着这段走"""
    uv=np.zeros(P3.shape[:2]+(2,))
    for i,d in enumerate(D_):
        k=own==i
        if not k.any():continue
        l,a,r=d.at(P3[k]);a=a.copy()
        for j in(1,2):a[:,j]+=2*PI*np.round((a[:,0]-a[:,j])/(2*PI))
        uv[k,:,0]=a*d.R;uv[k,:,1]=-l
    return uv
def fang(m,D_,mt,mt_of=None):
    """按骨头贴纹路放进场景；mt_of(三角中心)->布尔 的地方换成罗纹"""
    from ren import smooth_n
    P3=m.v[m.t];ce=P3.mean(1);own,_=gui(D_,ce);uv=tie_uv(D_,own,P3);nn=m.n[m.t];cc=m.c[m.t];sel=np.zeros(len(ce),bool) if mt_of is None else mt_of(ce,own)
    for s_,nm in((~sel,mt),(sel,'罗纹')):
        if s_.any():n_=int(s_.sum())*3;put(Mesh(P3[s_].reshape(-1,3),nn[s_].reshape(-1,3),uv[s_].reshape(-1,2),np.arange(n_).reshape(-1,3),cc[s_].reshape(-1,4)),nm)
def nu(m,d,col=None):
    from ren import smooth_n
    m.v=np.asarray(m.v,float)+np.asarray(m.n,float)*d[:,None];m.n=smooth_n(m.v,m.t)
    if col is not None:m.c=np.asarray(m.c,float).copy();m.c[:,:3]*=col[:,None]
    return m
def xiuzi(l,a,L_,b,ai,up,sd):
    """袖子、裤腿一段的褶。up=1 这段在关节上头"""
    t=l if up else L_-l;e=(L_-l) if up else l;inn=.5+.5*np.cos(a-ai);w=N(a*.5,l*3.,sd)
    zone=np.exp(-(e/.085)**2);f=leng(l/.040+1.3*w+.25*np.sin(a*1+sd))*zone*(.0030+.0125*min(1.2,b)*inn)          # 关节里侧挤出来的
    f+=leng((l+a*.045)/.085+1.5*N(a*.4,l*2,sd+3),.8)*.0042*(1-.5*zone)                                       # 斜着绕的长褶
    return f
def maoyi(m,p,cyl):
    """毛衣：下摆、袖口收紧，上面堆一圈；胳膊肘挤褶；腋下往下拉"""
    texs();Tor,U0,U1,F0,F1=cyl;v=np.asarray(m.v,float);own,w=gui(cyl,v);l,a,r=Tor.at(v);y=-l
    d0=leng((y*1.0+.030*np.cos(a*2)+.022*N(a*.6,y*3,1)*2.2)/.062,.7)*(.0115*np.exp(-((y-.07)/.075)**2)+.0015)   # 腰上堆的
    s=np.abs(np.sin(a));d0+=leng((np.abs(np.abs(a)-PI/2)*.16*1.2+(y-.36)*.55)/.055+1.4*N(a*.5,y*2.5,2),.8)*.0085*np.exp(-((y-.30)/.13)**2)*ssm(.25,.9,s) # 腋下拉出来的
    d0+=leng((a*.14+y*.35)/.13+1.2*N(a*.4,y*1.6,7),.9)*.0045*ssm(.02,.15,y)
    mi=np.linalg.inv(p.get('mx',p['tor']));d0*=ssm(-.075,-.02,(v@mi[:3,:3].T+mi[:3,3])[:,1])                                                                                     # 下摆边上别动，不然会豁口
    d=w[:,0]*d0
    for j,(U,F) in enumerate(((U0,F0),(U1,F1))):
        b,ai=wan(U,F);_,af=wan(F,U);lu,au,_=U.at(v);lf,af_,_=F.at(v);d+=w[:,1+j]*(xiuzi(lu,au,U.L,b,ai,1,5+j)+.004*leng(lu/.05+N(au*.5,lu*3,9+j)*1.4)*np.exp(-(lu/.08)**2));d+=w[:,3+j]*(xiuzi(lf,af_,F.L,b,af,0,15+j)+leng(lf/.034+1.2*N(af_*.5,lf*4,20+j))*.0075*np.exp(-((lf-(F.L-.070))/.045)**2))
    c=1+.9*np.clip(d,-.012,.012)/.012*.28;c*=1+.06*N(v[:,0]*3,v[:,1]*3,4);return nu(m,d,np.clip(c,.55,1.3))
def niuzai(m,p,cyl,pel):
    """牛仔裤：胯下放射褶，膝盖后头挤褶，裤脚堆在鞋上；大腿面、膝盖磨白，侧缝和口袋走线"""
    texs();Pe,T0,T1,S0,S1=cyl;v=np.asarray(m.v,float);own,w=gui(cyl,v);l,a,r=Pe.at(v);y=-l
    d=w[:,0]*(leng((np.abs(a)*.10+ (y+.1)*.9)/.050+1.2*N(a*.5,y*4,31),.8)*.0100*np.exp(-((y+.07)/.08)**2));c=np.ones(len(v))
    for j,(U,F) in enumerate(((T0,S0),(T1,S1))):
        b,ai=wan(U,F);_,af=wan(F,U);b=max(b,.35);lu,au,_=U.at(v);lf,af_,_=F.at(v)
        d+=w[:,1+j]*(1.5*xiuzi(lu,au,U.L,b,ai,1,35+j)+leng((lu+.05*np.cos(au))/.060+1.4*N(au*.5,lu*3,40+j))*.0100*np.exp(-(lu/.13)**2));st=np.exp(-((lf-(F.L-.045))/.075)**2)
        d+=w[:,3+j]*(1.5*xiuzi(lf,af_,F.L,b,af,0,45+j)+leng((lf+.012*np.sin(au+j))/.046+1.3*N(af_*.6,lf*4,50+j),.7)*.0190*st+.013*ssm(F.L-.10,F.L-.01,lf))
        fr=ssm(.1,.95,np.cos(au));c+=w[:,1+j]*(.95*fr*ssm(.05,.2,lu)*(1+.5*N(au,lu*5,60))+.70*fr*np.exp(-((lu-U.L)/.07)**2));c+=w[:,3+j]*(.60*ssm(.1,.95,np.cos(af_))*np.exp(-(lf/.13)**2))
        for q,(A,lo_) in((1+j,(au,lu)),(3+j,(af_,lf))):
            o=(PI/2 if j==0 else -PI/2);e=np.abs(np.angle(np.exp(1j*(A-o))))*.06;c*=1-w[:,q]*(.45*np.exp(-(e/.0035)**2)) # 侧缝
    c*=1+np.clip(d,-.016,.016)/.016*.42
    q=v@Pe.I[:3,:3].T+Pe.I[:3,3];f=q[:,2]>0                                                            # 口袋弧线、门襟
    for e in(-1,1):rr=np.hypot(q[:,0]-e*.165,q[:,1]-.075);c*=1-.5*f*np.exp(-((rr-.085)/.0035)**2)*(q[:,1]<.085)
    c*=1-.45*f*np.exp(-((q[:,0]-.018*ssm(-.05,-.01,q[:,1]))/.0032)**2)*(q[:,1]>-.055)
    return nu(m,d,np.clip(c,.30,2.6))

def zhong(A,B,w=.55):
    """下摆的朝向：弯腰时一半跟上身一半跟胯，不会插进裤子"""
    M=A.copy();k=np.linalg.norm(A[:3,1]);y=nz(nz(A[:3,1])*(1-w)+nz(B[:3,1])*w);x=nz(np.cross(y,nz(A[:3,2])));z=np.cross(x,y);M[:3,0],M[:3,1],M[:3,2]=x*k,y*k,z*k;return M
def liang(p,u,v,c,sh,sd):
    """晾着的衣服、毛巾：从夹子往下垂的褶、布料深浅、缝线"""
    q=p.copy();f=leng(u*1.9+.55*N(u*.5,v*.7,sd)+.25*v,.75)*(.25+.9*v)+.45*leng((np.abs(np.abs(u)-.45)*1.5+v*.9)/.42+N(u,v,sd+2),.9)*np.exp(-(v/.35)**2);f+=.5*N(u*1.5,v*1.5,sd+4);q[...,2]+=.030*f
    k=(1+.16*f+.05*N(u*4,v*5,sd+6)).clip(.6,1.25);b=np.exp(-((v-.955)/.008)**2)
    if sh:b=b+np.exp(-((np.abs(u)-.60-.1*v)/.018)**2)*(v<.34)+np.exp(-((np.hypot(u*.9,v*1.25)-.235)/.022)**2)
    C_=np.ones(u.shape+(4,));C_[...,:3]=hexc(c)*(k*(1-.38*np.clip(b,0,1)))[...,None];return q,C_
XB=[(0,.10),(.148,.10),(.182,.055),(.188,.012),(.170,-.034),(.173,-.086),(.162,-.093),(0,-.093)]  # 下摆：上面鼓，罗纹收住
XK=[(0,-.09),(.050,-.10),(.062,-.160),(.047,-.190),(.0485,-.240),(.042,-.246),(0,-.246)]          # 袖口
def duan_shang(p):return[Duan(p['tor'],-.47,.09,.155,1.12,.72)]+[Duan(M,0,.285,.058) for M in p['ua']]+[Duan(M,0,.245,.048) for M in p['fa']]
def duan_xia(p):return[Duan(p['pel'],-.13,.07,.135,1.05,.76)]+[Duan(M,.06,.44,.080) for M in p['th']]+[Duan(M,0,.42,.060) for M in p['sh']]
def luowen(p,D_):
    ci=np.linalg.inv(p['col']);mi=np.linalg.inv(p.get('mx',p['tor']))
    def f(c,own):
        y=(c@mi[:3,:3].T+mi[:3,3])[:,1];r=(own==0)&(y<-.036);r|=(own==0)&((c@ci[:3,:3].T+ci[:3,3])[:,1]>.462)
        for j in(0,1):r|=(own==3+j)&(D_[3+j].at(c)[0]>.190)
        return r
    return f
