# 场景库：西山。盘山路、堵车、山顶营地；晴 / 黑云 / 暴雨 / 塌方。python3 ku_xishan.py 名字 宽 高 采样
from ku_base import *
from scipy.spatial import cKDTree
WP=np.array([(96,30),(60,27),(10,20),(-38,14),(-56,9),(-60,3),(-54,-2),(-20,-6),(28,-11),(52,-16),(58,-22),(50,-28),(16,-32),(-22,-38),(-38,-43),(-34,-50),(-8,-55),(16,-60)],float)
RP=spline(np.c_[WP,np.zeros(len(WP))],900)[:,:2];RD=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(RP,axis=0),axis=1))]);RH=1.5+57*(RD/RD[-1])**1.05;KD=cKDTree(RP)
def raw(x,z):
    s=np.clip((38-z)/100,0,1.35);n=2.6*np.sin(x*.07+1.)*np.sin(z*.09+.5)+1.5*np.sin(x*.17-z*.13)+.8*np.sin(x*.41+z*.37)*np.sin(z*.52)+.35*np.sin(x*.93-z*.8);y=60*(s*s*(3-2*np.minimum(s,1)))**.8;return np.where(s>1,58+ (s-1)*8,y)+n*np.clip(s*3,0,1)*np.clip((1.12-s)*4,.15,1)
def slide(x,z):  # 塌方的范围 0..1
    c=-6+.18*(z+20);w=20+.20*(z+60);return np.clip(1.35-np.abs(x-c)/w,0,1)*np.clip((z+58)/7,0,1)
def ht(x,z,sl=0,road=1):
    y=raw(x,z)
    if road:
        d,i=KD.query(np.stack([np.ravel(x),np.ravel(z)],-1));d=d.reshape(np.shape(x));rh=RH[i].reshape(np.shape(x));k=np.clip((9.5-d)/5.,0,1);k=k*k*(3-2*k);y=y*(1-k)+rh*k
    if sl:
        m=slide(x,z);m=m*m*(3-2*m);u=np.clip((z+58)/100,0,1);t=raw(x,z)+(-7.5*np.sin(np.clip(u*2.1,0,1)*PI)+8.5*np.clip((u-.42)*2.2,0,1))+1.3*np.sin(x*.8+z*.5)*np.sin(z*.9-x*.3)+.9*np.sin(x*1.7-z*1.3);t=np.maximum(t,-1.);y=y*(1-m*sl)+t*m*sl
    return y
def shan(kind):
    sl=kind=='ta';wet=kind in('yu','ta');s=Scn(near=0);q=Q(8)
    nu,nv=900,640;a,b=np.meshgrid(np.linspace(-125,125,nu),np.linspace(-120,70,nv),indexing='ij');y=ht(a,b,sl);m=sheet(np.stack([a,y,b],-1));m=m if m.n[:,1].mean()>0 else sheet(np.stack([a,y,b],-1),flip=True);X,Z=m.v[:,0],m.v[:,2];st=m.n[:,1];d,_=KD.query(np.stack([X,Z],-1));g=np.clip((st-.52)/.22,0,1)*np.clip((d-5)/3,0,1)*(.85+.25*np.sin(X*.31+2*np.sin(Z*.2)));nz_=(.78+.28*np.sin(X*1.3+3*np.sin(Z*.7))*np.sin(Z*1.7)+.12*np.sin(X*4.1)*np.sin(Z*3.7))[:,None];c=hexc('#94795a')*(1-g[:,None])+hexc('#64803a')*g[:,None]
    if wet: # 雨水冲出来的沟
        gu=np.clip(1-np.abs(np.sin(X*.33+1.6*np.sin(Z*.13)+.6*np.sin(Z*.31)))*5.,0,1)*np.clip((d-4.5)/2,0,1);c=c*(1-.8*gu[:,None])+hexc('#5a3a20')*.8*gu[:,None];c=c*.72
    if sl:k=np.clip(slide(X,Z)*1.5,0,1)[:,None];c=c*(1-k)+hexc('#7a5230')*(.62+.5*np.clip(np.sin(X*.9+Z*.35),0,1))[:,None]*k
    m.c=np.ones((len(m.v),4));m.c[:,:3]=c*nz_;s.add('山',m)
    # 路面
    tg=nz(np.gradient(RP,axis=0));nr=np.stack([-tg[:,1],tg[:,0]],-1);keep=np.ones(len(RP),bool) if not sl else slide(RP[:,0],RP[:,1])<.42
    def strip(w0,w1,up,mt,col=None,step=1):
        pr=np.stack([np.stack([RP[:,0]+nr[:,0]*w,RH+up,RP[:,1]+nr[:,1]*w],-1) for w in(w0,w1)],1);m=sheet(pr);m=m if m.n[:,1].mean()>0 else sheet(pr,flip=True);n=len(RP);ok=keep[:-1]&keep[1:];ok=ok if step==1 else ok&(np.arange(n-1)//step%2==0);t=m.t.reshape(2,-1,3);t=t[:,ok[:t.shape[1]]].reshape(-1,3);m.t=t;s.add(mt,m,col)
    strip(-4.3,4.3,.10,'沥青',(1.15,1.15,1.2) if not wet else (.7,.72,.78));strip(-.08,.08,.13,'线',None,6);strip(-3.9,-3.75,.13,'线');strip(3.75,3.9,.13,'线')
    for i in range(0,len(RP)-3,4):
        if keep[i]:
            for e in(-1,1):p=RP[i]+nr[i]*e*4.5;s.b('水泥',.28,.75,.28,p[0],RH[i]+.4,p[1],c=(1.5,1.45,1.4) if i%8 else (1.5,.5,.4))
    for e in(-1,1):
        P=np.stack([RP[:,0]+nr[:,0]*4.5*e,RH+.62,RP[:,1]+nr[:,1]*4.5*e],-1);j=0
        while j<len(P)-8:
            if keep[j:j+8].all():s.t('铁',P[j:j+9],.10,c='#d8dcde',seg=6)
            j+=8
    # 堵着的车：两列都往山上
    n=0
    for e in(-1.85,1.85):
        di=6.+(e>0)*2
        while di<RD[-1]-6:
            i=np.searchsorted(RD,di);k=[0,2,2,1,0][q.integers(5)];x,z=RP[i]+nr[i]*e;pit=np.arctan2(RH[min(i+6,len(RH)-1)]-RH[i-6],RD[min(i+6,len(RD)-1)]-RD[i-6]);yaw=np.arctan2(tg[i][0],tg[i][1])-PI/2;v=slide(x,z) if sl else 0
            if v>.42:
                if q.random()<.62:
                    u=q.uniform(2,15);zz=z+u;xx=x+q.normal(0,5);M=T(xx,float(ht(np.array(xx),np.array(zz),1))+q.uniform(-.7,.25),zz)@R('y',q.random()*6)@R('z',q.normal(0,.7))@R('x',q.normal(0,.6));t=Scn(M,0);t.buf=s.buf;che(t,0,0,0,zc.CJ[n%11],k,seed=n)
            else:t=Scn(T(x,RH[i]+.12,z)@R('y',yaw)@R('z',pit),0);t.buf=s.buf;che(t,0,0,0,zc.CJ[n%11],k,load=(q.integers(2,6) if q.random()<.4 else 0),seed=n)
            di+=q.uniform(5.7,7.0);n+=1
    # 树
    N0=2100;x,z=q.uniform(-122,122,N0),q.uniform(-100,60,N0);d,_=KD.query(np.stack([x,z],-1));ok=(d>7)&~((np.abs(x-4)<40)&(z<-58));sv=slide(x,z);i=0
    for X_,Z_,v in zip(x[ok],z[ok],sv[ok]):
        h=q.uniform(3.2,6.4);y=float(ht(np.array(X_),np.array(Z_),sl));dn=sl and v>.25
        if dn and q.random()<.6:continue
        M=T(X_,y-.2,Z_)@(R('x',q.uniform(.7,1.5)) if dn else np.eye(4))@R('y',q.random()*6);t=Scn(M,0);t.buf=s.buf;t.c('木',.16,h*.5,0,h*.25,0,c='#5a4634',seg=6);nl=110;P=nz(q.normal(size=(nl,3)))*[h*.27,h*.33,h*.27]*(.55+.5*q.random((nl,1)))+[0,h*.66,0];guang.leaves(t,P,.42,q,(1.25,1.5,.55) if not wet else (.75,.95,.40));i+=1
    # 山顶营地
    for j in range(46):
        x_,z_=q.uniform(-32,42),q.uniform(-92,-63);y=float(ht(np.array(x_),np.array(z_),0));g=s.at(x_,y,z_,0,q.random()*6);w=q.uniform(1.5,2.2);cc=['#e8622a','#3a7ab8','#e0c040','#d8d8d0','#4a9a6a','#c8402f'][j%6];V=np.array([[-w,0,w*1.2],[w,0,w*1.2],[0,w*1.25,w*1.2],[-w,0,-w*1.2],[w,0,-w*1.2],[0,w*1.25,-w*1.2]]);f=np.array([V[t] for t in([0,1,2],[4,3,5],[0,2,5],[0,5,3],[1,4,5],[1,5,2])]);n_=nz(np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]));g.add('布',Mesh(f.reshape(-1,3),np.repeat(n_,3,0),np.zeros((18,2)),np.arange(18).reshape(-1,3)),cc)
    if sl:
        for j in range(420):x_,z_=q.uniform(-45,40),q.uniform(-50,52);v=slide(x_,z_);k=q.random()**3*2.6+.25;v>.3 and s.add('土',soft(k,k*.7,k*.9,1.2,0,j%30,.12 if k>.8 else .06),(1.4,1.25,1.1),T(x_,float(ht(np.array(x_),np.array(z_),1))+k*.15,z_)@R('y',j)@R('x',j*.7))
    # 山底下的路和水
    s.add('沥青',quad((-400,-1.6,320),(800,0,0),(0,0,-600),1,(800,600)),(.7,.72,.7));s.flush()
def go(name,W,H,spp):
    kind={'12盘山路':'qing','13死局':'yun','14暴雨':'yu','15塌方':'ta','04塌方近':'ta'}[name];start_();shan(kind)
    if kind=='qing':light([-.55,.62,.55],(1.,.72,.44),13800.,(.42,.42,.40),(.70,.82,1.),900,15.5,.0)
    elif kind=='yun':light([-.75,.34,.45],(1.,.52,.26),9000.,(.22,.22,.24),(.26,.30,.38),900,15.5,.62)
    else:light([-.3,.8,.5],(.75,.85,1.),2300.,(.20,.22,.25),(.42,.48,.56),900,15.5,0.)
    S=(0,0,(0,27,-14),150.,.36,.10,31.,.42,1.45)
    if name=='04塌方近':S=(0,0,(-6,20,2),104.,.42,-.22,31.,.34,1.75)
    if name=='14暴雨':S=(0,0,(8,30,-20),118.,.34,.34,31.,.36,1.9)
    if name=='15塌方':S=(0,0,(-4,26,-10),142.,.38,.0,31.,.40,1.8)
    def post(im):
        if kind=='yun': # 一道红圈
            h,w=im.shape[:2];yy=np.linspace(0,1,h)[:,None];f=tie.fbm(h,w,int(h*.6),5,5);k=np.clip((.60+.55*(f-.5)-yy)*4.5,0,1)[...,None];im=(im.astype(np.float32)*(1-k)+(im.astype(np.float32)*np.array([.30,.37,.50])+np.array([10,13,20]))*k).astype(np.uint8);o=im.copy();a=np.linspace(-.35,2*PI+.25,140);r_=1+.018*np.sin(a*3)+0.0003*np.arange(140);P=np.stack([w*(.5+.37*r_*np.cos(a)),h*(.50+.41*r_*np.sin(a))],-1).astype(np.int32)
            for i in range(139):cv2.line(o,tuple(map(int,P[i])),tuple(map(int,P[i+1])),(214,24,18),max(2,int(h*(.013+.005*np.sin(i*.06)))),cv2.LINE_AA)
            return cv2.addWeighted(im,.10,o,.90,0)
        if kind in('yu','ta'):return rain(grade(im,(.94,.98,1.04),1.03,.95),7,6500)
        return im
    pics(name,S,W,H,spp,post,(150,900,(.50,.50,.52),.6) if kind=='qing' else (120,260,(.30,.33,.37),.8) if kind in('yu','ta') else (150,500,(.20,.19,.21),.7))
if __name__=='__main__':go(sys.argv[1],*map(int,sys.argv[2:5]))
