# 三叶人的壳：头盾(带两根颊刺)、触须、背甲；还有还没开智的那只三叶虫。单位米
from geo import *
def plate(f,na,nb,th,col): # f(u,v)->点，做成有厚度的一片
    u,v=np.meshgrid(np.linspace(0,1,na),np.linspace(0,1,nb),indexing='ij');P=f(u,v);T=gridT(na,nb);n=normals(P.reshape(-1,3),T).reshape(na,nb,3);w=np.minimum(1,np.minimum(np.minimum(u,1-u)*na/2,np.minimum(v,1-v)*nb/2))[...,None]*.8+.2
    A=P+n*th*w;B=P-n*th*w;V=np.concatenate([A,B[:,::-1]],1);c=np.asarray(col);c=c if c.ndim==1 else np.concatenate([c,c[:,::-1]],1).reshape(-1,3)
    return closed(V.reshape(-1,3),gridT(na,2*nb,True),c)
def dress(s,A,C):
    SH=C.get('shellc',hx('#2f6163'));ED=C.get('shelle',hx('#d9a24a'));HC=np.array([0,1.,0])
    # 头盾：像一顶半月形的盔，前沿翘起，往两边、往后披
    def dome(u,v):
        a=(u*2-1)*math.pi;fr=np.cos(a);q=v**.85;R=.262*np.sin(np.clip(q/.70,0,1)*np.pi/2)+np.clip((q-.62)/.38,0,1)**1.3*(.016+.125*np.abs(np.sin(a))**3+.030*np.clip(-np.cos(a),0,1))
        y=.262*np.cos(np.clip(q/.70,0,1)*np.pi/2*.93)+.004;dr=np.clip((q-.55)/.45,0,1);y=y+dr*(.014*np.clip(fr,0,1)-.130*np.clip(-fr,0,1)-.075*np.sin(a)**2)
        rg=np.exp(-(np.sin(a)*R/.075)**2)*(fr>-2);seg=.5+.5*np.cos(np.cos(a)*R*58);bump=.060*rg*(1-dr)*(.65+.35*seg)                       # 中间一道鼓起的脊，一节一节
        ey=.050*np.exp(-((np.abs(np.sin(a)*R)-.135)/.026)**2-((np.cos(a)*R-.05)/.085)**2)                                     # 两道月牙形的眼脊
        return np.stack([np.sin(a)*R*(1+bump*.4),y+bump+ey,np.cos(a)*R*1.02-.012],-1)+HC
    na,nb=121,46;u,v=np.meshgrid(np.linspace(0,1,na),np.linspace(0,1,nb),indexing='ij');a=(u*2-1)*np.pi;R_=.262*np.sin(np.clip(v**.85/.7,0,1)*np.pi/2);k=np.exp(-(np.sin(a)*R_/.07)**2)[...,None]
    c=SH*(1+.10*np.sin(v*40))[...,None];g_=(k*(v<.80)[...,None]*(np.cos(a)*R_>-.12)[...,None]>.45);mo=np.exp(-((np.abs(np.sin(a)*R_)-.135)/.030)**2-((np.cos(a)*R_-.05)/.09)**2)[...,None]*(v<.8)[...,None];c=np.where(mo>.42,hx('#17343a'),c);c=np.where((mo>.24)&(mo<=.42),ED,c);c=np.where(g_,hx('#c98f3f')*(.72+.34*(np.cos(np.cos(a)*R_*58)>-.5))[...,None],c);e=(v>.925)[...,None];c=np.where(e,ED,c);A(plate(dome,na,nb,.0065,c),'head')
    for q in(-1,1):
        b=HC+[q*.355,.035,-.06] # 颊刺：从盔沿往后往下弯
        A(tube([b+[q*.020,-.050,.10],b+[q*.058,-.062,-.01],b+[q*.080,-.115,-.13],b+[q*.075,-.225,-.23],b+[q*.045,-.37,-.28]],[.010,.036,.034,.021,.002],SH*1.0,14,40),'head')
        A(tube([b+[q*.040,-.038,.10],b+[q*.088,-.045,-.01],b+[q*.112,-.105,-.13],b+[q*.098,-.215,-.225]],[.006,.0085,.007,.002],ED,8,24),'head')
        t=HC+[q*.085,.205,.225];A(tube([t+[0,-.03,-.03],t+[q*.03,.07,.06],t+[q*.10,.16,.02],t+[q*.19,.19,-.13],t+[q*.25,.12,-.28]],[.0135,.0115,.009,.0065,.003],SH*1.25,8,60),'hpony')
        A(ball(t+[q*.25,.12,-.28],(.012,.012,.012),ED,None,10,12),'hpony')
        e=[(lambda r:r[0]+r[1]*.002)(s.at(q*x,y)) for x,y in((.62,-.36),(.76,-.33),(.90,-.27))];A(tube(e,[.003,.0065,.003],ED,8,12),'head')
    # 背甲：八节，中轴鼓，两边带刺
    for i in range(8):
        k=i/7;y=.735-.300*k;wd=1.95-.62*k;rb=.150+.012*math.sin(k*3)
        def f(u,v,y=y,wd=wd,rb=rb,k=k):
            a=np.pi+(u*2-1)*wd;w=np.abs(u*2-1);ax=np.exp(-((u*2-1)/.20)**2);r=rb+.032*ax+.014*(1-v)+.030*np.clip(w-.72,0,1)*3.2*v;return np.stack([np.sin(a)*r,y-.043*v*(1+.9*np.clip(w-.6,0,1)*2.2)-.05*w**2+.014*(1-v),np.cos(a)*r*.92-.010],-1)
        u,v=np.meshgrid(np.linspace(0,1,49),np.linspace(0,1,9),indexing='ij');ax=np.exp(-((u*2-1)/.2)**2)[...,None];c=np.where((v>.80)[...,None],ED,SH*(1-.25*ax)+hx('#4f8a80')*.25*ax);A(plate(f,49,9,.006,c),'torso' if i<6 else 'skirt')
        for q in(-1,1):
            a=math.pi+q*wd;p=np.array([math.sin(a)*(rb+.02),y-.10,math.cos(a)*(rb+.02)*.92]);o=unit([math.sin(a),-.55,math.cos(a)-.5]);A(shard([p+[0,.035,0],p+o*.045,p+o*.085+[0,-.012,0],p+o*.115+[0,-.035,0]],.017,.012,[0,y,0],SH*1.1),'torso' if i<6 else 'skirt')
def bug(t=0.,look=0.):
    """一只三叶虫，约一米长，头朝 +z。look 是抬头 0~1"""
    SH=hx('#7d6248');ED=hx('#c0965c');P=[]
    def head(u,v):
        a=(u-.5)*math.pi*1.06;R=v;x=np.sin(a)*R*.44;z=np.cos(a)*R*.34;gl=np.exp(-(x/.105)**2)*np.clip(1-(z/.31)**4,0,1);y=.135*np.sqrt(np.clip(1-R**2.4,0,1))+.055*gl*(.8+.2*np.cos(z*52))+.045*np.exp(-((np.abs(x)-.19)/.032)**2-((z-.12)/.075)**2)+.012;return np.stack([x,y,z+.18],-1)
    u,v=np.meshgrid(np.linspace(0,1,81),np.linspace(0,1,40),indexing='ij');V,N,C,T=plate(head,81,40,.006,np.where((v>.93)[...,None],ED,SH));c_,s_=math.cos(look*.5),math.sin(look*.5);M=np.array([[1,0,0],[0,c_,s_],[0,-s_,c_]]);tr=lambda V:(V-[0,.03,.18])@M.T+[0,.03,.18];P.append((tr(V),N@M.T,C,T))
    for q in(-1,1):
        m=tube([[q*.42,.03,.22],[q*.465,.035,.05],[q*.46,.03,-.16],[q*.41,.02,-.36]],[.030,.032,.018,.002],SH*1.1,10,30);P.append((tr(m[0]),*m[1:]))
        m=ball([q*.195,.155,.305],(.030,.034,.050),hx('#17131a'),None,14,18);P.append((tr(m[0]),*m[1:]));m=tube([[q*.06,.05,.50],[q*.14,.13+.02*math.sin(t*3+q),.66],[q*.30,.22+.03*math.sin(t*3+q),.80],[q*.44,.23,.88]],[.010,.009,.006,.003],SH*1.2,7,30);P.append((tr(m[0]),*m[1:]))
    for i in range(13):
        k=i/12;z=.16-.60*k;w=.40*(1-.52*k**1.3);h=.150*(1-.38*k)
        def f(u,v,z=z,w=w,h=h,k=k):
            x=(u*2-1);X=x*w;ax=np.exp(-(X/(.085*(1-.3*k)))**2);return np.stack([X,h*np.sqrt(np.clip(1-np.abs(x)**2.2,0,1))+.035*ax+.010*(1-v)+.012,z-.058*v-.09*np.abs(x)**2.5*(1+k)],-1)
        P.append(plate(f,45,7,.006,SH*(1.08 if i%2 else .94)))
        for q in(-1,1):P.append(tube([[q*w*.93,.035,z-.10-.08*k],[q*(w+.045),.022,z-.17-.10*k],[q*(w+.050),.012,z-.25-.13*k]],[.020,.013,.001],ED*.9,7,10))
    P.append(ball([0,.035,-.50],(.145,.055,.11),SH*.95,None,16,24));return join(P)
