# 小人：位置、姿势、长相、颜色全照原来的动画；身子融成一整件，不再一截一截拼
from jin import *
P_=dict(
 torso=[(0,-.03),(.15,-.02),(.158,.05),(.152,.2),(.175,.34),(.172,.42),(.125,.485),(.06,.52),(0,.53)],pelvis=[(0,-.1),(.1,-.09),(.155,-.02),(.158,.05),(.14,.12),(0,.13)],
 collar=[(.062,.45),(.078,.47),(.080,.535),(.072,.548),(.062,.54)],hem=[(0,.19),(.150,.19),(.168,.13),(.178,.05),(.186,-.07),(.200,-.205),(.194,-.215),(0,-.215)],hemi=[(0,-.03),(.165,-.05),(.188,-.26),(0,-.26)],
 skirt=[(0,.14),(.12,.14),(.165,.04),(.225,-.35),(.30,-.82),(.294,-.832),(0,-.832)],skirti=[(0,-.42),(.20,-.45),(.285,-.86),(0,-.86)],cuff=[(0,-.04),(.050,-.05),(.066,-.12),(.105,-.262),(.101,-.27),(0,-.27)],cuffi=[(0,-.15),(.05,-.16),(.096,-.30),(0,-.30)],
 pony=[(0,-.30),(.06,-.28),(.095,-.05),(.09,.12),(0,.16)],ring=[(0,.283),(.034,.283),(.040,.29),(.040,.302),(.034,.31),(0,.31)])
def pr(n):return n,P_[n]
def dem(m,w=1):  # 去掉缩放里的胖瘦，单独传
    return m
def smooth_n(v,t):
    n=np.zeros_like(v);f=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    for k in range(3):np.add.at(n,t[:,k],f)
    return nz(n)
def flat(m,uvs=1.,cyl_=None):
    """拆开每个三角形，按朝向给布纹坐标，接缝不拉花"""
    v,n=m.v[m.t],m.n[m.t];f=np.abs(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]));ax=np.argmax(f,1)[:,None,None]
    uv=np.where(ax==0,v[...,[2,1]],np.where(ax==1,v[...,[0,2]],v[...,[0,1]]))*uvs
    if cyl_ is not None:
        i=np.linalg.inv(cyl_);l=v@i[:3,:3].T+i[:3,3];a=np.arctan2(l[...,0],l[...,2]);a=np.where(a-a[:,:1]>PI_,a-2*PI_,np.where(a-a[:,:1]<-PI_,a+2*PI_,a));uv=np.stack([a*.125,l[...,1]],-1)
    return Mesh(v.reshape(-1,3),n.reshape(-1,3),uv.reshape(-1,2),np.arange(v.shape[0]*3).reshape(-1,3),m.c[m.t].reshape(-1,4) if m.c is not None else None)
PI_=np.pi
def crease(m,seed,amp=.0028,I=None):
    f=f32(np.random.default_rng(seed).random(12)*6.28);I=np.eye(4) if I is None else I;m.v,m.n=f32(m.v),f32(m.n);m.c=f32(m.c) if m.c is not None else None;m.t=np.ascontiguousarray(m.t,np.int32);L.crease_c(len(m.v),fp(m.v),fp(m.n),fp(m.c) if m.c is not None else None,len(m.t),fp(m.t),fp(f32(I[:3])),fp(f),C.c_float(amp));return m
def putf(m,mt,cyl_=None):
    """flat 加 put，一步进场景"""
    L.flatput(len(m.t),fp(f32(m.v)),fp(f32(m.n)),fp(f32(m.c)) if m.c is not None else None,fp(np.ascontiguousarray(m.t,np.int32)),None,None,fp(f32(np.linalg.inv(cyl_)[:3])) if cyl_ is not None else None,MATN[mt])
def yan(c):
    """衣服颜色压旧：去饱和、压暗，太白的也压下来"""
    c=np.asarray(c,float)[:3];l=c@[.2126,.7152,.0722];c=(l+(c-l)*STY['hui'])*STY['an'];return c/(1+c.max()*.55)
def bbox(q,pad=.03):
    return q.min(0)-pad,q.max(0)+pad
def people(t,near=1,cars=()):
    d=LOAD(t);M_={k[:-2]:d[k] for k in d.files if k.endswith('.m')};C_={k[:-2]:d[k] for k in d.files if k.endswith('.c')};n=len(M_['pelvis']);used={}
    def mate(k,o):
        if k not in M_:return None
        q=np.linalg.norm(M_[k][:,:3,3]-o,axis=1);j=int(np.argmin(q));return j if q[j]<2e-3 else None
    for i in range(n):
        pel,tor,hd=M_['pelvis'][i],M_['torso'][i],M_['head'][i];o=pel[:3,3]
        if near and not(-.3<o[1]<2.6 and abs(o[2]+1)<1.6 and -4.6<o[0]<2.6):continue
        if o[1]<-40:continue
        if KEEP and not KEEP(o):BAD.append(hd[:3,3].copy());continue
        if o[1]<-5 and any(np.hypot((o[0]-x)/2.4,(o[2]-z)/1.5)<1 for x,z in cars):BAD.append(hd[:3,3].copy());continue
        yield i,dict(pel=pel,tor=tor,col=M_['collar'][i],hd=hd,ua=M_['uarm'][2*i:2*i+2],fa=M_['farm'][2*i:2*i+2],ha=M_['hand'][2*i:2*i+2],th=M_['thigh'][2*i:2*i+2],sh=M_['shin'][2*i:2*i+2],sho=M_['shoe'][2*i:2*i+2],**{k:(M_[k][j],C_[k][j]) for k in('hem','skirt','sash','bib','burn') for j in[mate(k,o)] if j is not None},**{k:(M_[k][j],C_[k][j]) for k in('hair','bun','dao','perm','veil','glass','pin','cap') for j in[mate(k,hd[:3,3])] if j is not None},c=dict(top=C_['torso'][i],pants=C_['pelvis'][i],skin=C_['head'][i],fa=C_['farm'][2*i],shoe=C_['shoe'][2*i]),cuff=[M_['cuff'][j] for j in range(len(M_.get('cuff',[]))) if np.linalg.norm(M_['cuff'][j][:3,3]-M_['farm'][2*i][:3,3])<2e-3 or np.linalg.norm(M_['cuff'][j][:3,3]-M_['farm'][2*i+1][:3,3])<2e-3])
def tail(M):return M[:3,3]
def cp(cl_,M,l,a,b,**q):
    if STY:a*=STY['si'];b*=STY['si'];q['k']=q.get('k',.01)*STY['ron']
    cl_.cap(M[:3,3],(M@[0,-l,0,1])[:3],a*np.linalg.norm(M[:3,1]),b*np.linalg.norm(M[:3,1]),**q)
SHIYI=['#4a5058','#574840','#434a42','#675e50','#4c3a3c','#3c424a','#5e5e5a','#4c4636','#363d45','#5c5048'];KUZI=['#2c2f36','#3a3328','#2e3a4a','#45413a','#262626','#3d4650']
def c0_hui(c):
    t=np.asarray(c['top'],float);k=np.asarray(c['skin'],float);return HUAN and k[1]>k[0] and np.ptp(t)<.06 and t.max()<.12
HUAN=1
DA=0 # 这一镜的人占画面大不大，kuai2 会填；大的才换真布料
YI=1 # 近景换真布料：粗针毛衣、牛仔裤
STY=None # 质感：None 老样子；dict(tou=头多大,si=四肢多粗,shen=身子多宽,ron=融合,zhe=褶子,hui=灰度,an=明度)
BAD=[];BELT=1;KEEP=None;FINE=1.
class _D(dict):
    files=property(lambda s:list(s))
def LOAD(t):
    if not isinstance(t,str):return np.load(f'{HERE}/ren_{t:g}.npz')
    d=_D({k:v for k,v in np.load(f'{HERE}/dong/geo.npz').items()});q=np.load(f'{HERE}/dong/f{t}.npz')
    for k in q.files:
        if k.endswith('.m'):m=q[k].astype(float);d[k]=np.concatenate([m,np.broadcast_to([[[0,0,0,1.]]],(len(m),1,4))],1)
        elif k.endswith('.c'):d[k]=q[k].astype(float)
    return d
HANDS={}
def hand_(j,kind,h):
    """一只手：j=0 左 1 右。手腕在原点，手指朝 -y，拇指朝前 +z，掌心朝里。捏一次反复用"""
    if (j,kind,h) in HANDS:return HANDS[j,kind,h]
    e=-1 if j==0 else 1;K=dict(song0=(.16,.38,.28,.0),song1=(.28,.52,.36,.0),song2=(.06,.24,.20,.02),zhua0=(.05,.62,.55,.13),zhua1=(-.12,.80,.5,.17))[kind];k=Clay();q=1.10
    k.cap((0,.045,0),(0,-.022,0),.026*q,.0235*q,k=.012);k.bx((0,-.052*q,-.001),(.0125*q,.034*q,.0335*q),.0115*q,k=.014)
    k.el((e*.006*q,-.045*q,.020*q),(.013*q,.026*q,.017*q),k=.012) # 拇指根的肉
    for n,(z,L,r) in enumerate(((.0262,.058,.0096),(.0088,.065,.0100),(-.0088,.060,.0096),(-.0252,.047,.0084))):
        sp=(1.5-n)*(.045+K[3]);a=0.;p=np.array([0,-.080*q,z*q]);
        for m,(l,b) in enumerate(((.44,K[0]),(.32,K[1]),(.27,K[2]))):
            a+=b*(1+.07*n);d=np.array([e*np.sin(a),-np.cos(a)*np.cos(sp),np.cos(a)*np.sin(sp)]);u=p+d*L*l*q*1.12;k.cap(p,u,r*q*(1-.06*m),r*q*(.95-.07*m),k=.0055 if m==0 else .003);p=u
    t=[np.array([e*.004,-.026,.026])*q,np.array([e*.013,-.052,.047+K[3]*.06])*q,np.array([e*.018,-.076,.052+K[3]*.10])*q,np.array([e*.021,-.094,.049+K[3]*.10])*q]
    for m in range(3):k.cap(t[m],t[m+1],(.0135,.0112,.0104)[m]*q,(.0112,.0104,.0088)[m]*q,k=.007 if m==0 else .003)
    HANDS[j,kind,h]=flat(k.mesh((-.085,-.175,-.075),(.085,.075,.095),h));return HANDS[j,kind,h]
def ren(t,near=1,cars=()):
    h=.0062 if near else .0085*FINE;am=(1. if near else 2.6 if FINE>.7 else .95)*(STY['zhe'] if STY else 1);nw=0
    BAD.clear();HD=[];B_=STY['shen'] if STY else 1.;R0_=STY['ron'] if STY else 1.
    PL=list(people(t,near,cars));NR_=len(PL)
    for i,p in PL:
        p['c0fa'],p['c0top']=np.asarray(p['c']['fa']),np.asarray(p['c']['top'])
        if STY:
            p['hd']=p['hd']@Sc(STY['tou']);p['c']={a:(yan(b) if a in('top','pants','shoe') else np.asarray(b)*STY['pi'] if a in('skin','fa') else b) for a,b in p['c'].items()};p['c']['fa']=p['c']['top'] if np.allclose(p['c0fa'],p['c0top']) else p['c']['fa']
        if c0_hui(p['c']): # 丧尸、灰衣服的人：每人换一种旧颜色，别全是一个黑
            q_=p['c'];s_=SHIYI[i*7%len(SHIYI)];q_['fa']=np.array(hexc(s_)) if np.allclose(q_['fa'],q_['top']) else q_['fa'];q_['top']=np.array(hexc(s_));q_['pants']=np.array(hexc(KUZI[i*5%len(KUZI)]))
        c=p['c'];top=(*c['top'],1);pt=(*c['pants'],1);sk='skirt' in p;pel=p['pel'];sd=i+3
        yi_=0;q=np.array([tail(p[a]) if p[a].ndim==2 else tail(p[a][0]) for a in('pel','tor','hd')]+[tail(m) for a in('ua','fa','ha','th','sh','sho') for m in p[a]])
        lo,hi=bbox(q,.36 if sk else .27);k=Clay()
        if not sk:
            for j in(0,1):cp(k,p['th'][j],.44,.092,.070,k=.03,col=pt);cp(k,p['sh'][j],.41,.070,.054,k=.03,col=pt)
            k.lat(pel,pr('pelvis'),1.05*B_,.76*B_,k=.04*R0_,col=pt);hi2=hi.copy();lo2=lo.copy();hi2[1]=(pel@[0,.12,0,1])[1];lo2[1]=min(tail(m)[1] for m in p['sho'])-.02;lie=pel[1,1]<.75*np.linalg.norm(pel[:3,1])
            if lie:lo2,hi2=lo.copy(),hi.copy()
            yi_=YI and DA and not near and 'sash' not in p and 'bib' not in p;yh=.0036*max(1.,min(2.2,FINE/.62)) if NR_<8 else .0078;zhen=yi_ and 'hem' not in p and (float(np.ptp(np.asarray(c['top'])))>.25 or i%5==0)
            if yi_:import yi as Y_;m=k.mesh(lo2,hi2,yh);Dx=Y_.duan_xia(p);Y_.niuzai(m,p,Dx,pel);Y_.fang(m,Dx,'牛仔')
            else:m=k.mesh(lo2,hi2,h);crease(m,sd,.0030*am,np.linalg.inv(pel));putf(m,'人布')
            k=Clay()
        k.lat(p['tor'],pr('torso'),1.12*B_,.72*B_,col=top)
        if yi_ and 'hem' not in p:P_['xb'],P_['xk']=Y_.XB,Y_.XK;p['mx']=Y_.zhong(p['tor'],p['pel']);k.lat(p['mx'],pr('xb'),1.10*B_,.90*B_,k=.016,col=top)
        if 'hem' in p:k.lat(p['hem'][0],pr('hem'),1.08*B_,.86*B_,k=.045*R0_,col=top,f=(.030,.10,sd*1.,5));k.lat(p['hem'][0],pr('hemi'),1.08*B_,.86*B_,k=.004,op=1,col=(1,1,1,-1))
        if sk:k.lat(p['skirt'][0],pr('skirt'),1,.95,k=.06,col=top,f=(.050,.02,sd*1.3,6));k.lat(p['skirt'][0],pr('skirti'),1,.95,k=.006,op=1,col=(1,1,1,-1))
        k.lat(p['col'],pr('collar'),1.04,.98,k=.012,col=tuple(np.array(top[:3])*.94)+(1,))
        if 'sash' in p:
            s,sc=p['sash'];sc=(*sc,1);k.add(2,s@T(0,.075,0),.5,.040,.5,.004,op=3,col=sc);k.q[-1].d=.0075
            k.add(2,s@T(0,.075,.128),.030,.034,.020,.012,k=.006,col=sc)
            for x,l,a in((.026,.30,.06),(-.016,.25,-.05)):k.add(2,s@T(x,.05-l/2,.158+l*.045)@R('z',a)@R('x',-.15),.019,l/2,.0035,.003,k=.003,col=sc)
        if 'bib' in p:
            s,sc=p['bib'];sc=(*sc,1)
            for at,hs,dd in(((0,-.035,.18),(.150,.175,.16),.0062),((0,.245,.18),(.088,.125,.16),.0062),((0,.128,0),(.5,.015,.5),.0085)):k.add(2,s@T(*at),*hs,.02 if hs[0]<.4 else .003,op=3,col=sc);k.q[-1].d=dd
            for x in(-.07,.07):k.add(2,s@T(x,.44,.05)@R('z',-x*2.2),.011,.12,.3,.003,op=3,col=sc);k.q[-1].d=.006
        for j in(0,1): # 胳膊自己一组，只在肩膀跟身子融
            k.add(0,T(),1,1,1,op=10);cp(k,p['ua'][j],.285,.064,.052,col=top);cp(k,p['fa'][j],.235,.052,.040,k=.03,col=(*c['fa'],1))
            if yi_ and np.allclose(c['fa'],c['top']):k.lat(p['fa'][j],pr('xk'),1,1,k=.014,col=top)
            for m in p['cuff']:
                if np.linalg.norm(m[:3,3]-p['fa'][j][:3,3])<2e-3:k.lat(m,pr('cuff'),1,1.15,k=.035,col=top);k.lat(m,pr('cuffi'),1,1.15,k=.006,op=1,col=(1,1,1,-1))
            q_=T();q_[:3,3]=p['ua'][j][:3,3];k.add(0,q_,.20,1,1,k=.075,op=11);k.q[-1].M[3],k.q[-1].M[7],k.q[-1].M[11]=[float(e) for e in q_[:3,3]]
        if 'cap' in p and BELT:k.add(2,pel@T(0,.10,0),.5,.028,.5,.004,op=3,col=(.05,.03,.015,1));k.q[-1].d=.012;k.add(2,p['tor']@T(0,.30,0)@R('z',.75),.5,.020,.5,.004,op=3,col=(.05,.035,.02,1));k.q[-1].d=.009
        lo2=lo.copy();
        if not sk and pel[1,1]>=.75*np.linalg.norm(pel[:3,1]):lo2[1]=(pel@[0,-.26,0,1])[1]
        if yi_:
            m=k.mesh(lo2,hi,yh);Ds=Y_.duan_shang(p);Y_.maoyi(m,p,Ds);Y_.fang(m,Ds,'粗针' if zhen else '斜纹',Y_.luowen(p,Ds) if zhen else None);yi_=2
        else:m=k.mesh(lo2,hi,h);crease(m,sd+50,.0026*am,np.linalg.inv(p['tor']))
        if sk:
            L_=np.linalg.inv(p['skirt'][0]);l=m.v@L_[:3,:3].T+L_[:3,3];a=np.arctan2(l[:,0],l[:,2]);y=l[:,1]
            g=np.clip((-.45-y)/.38,0,1)**2*.45*(.6+.4*np.sin(a*7+y*23)*np.sin(a*3-y*11));m.c[:,:3]*=1-g[:,None]*np.array([.75,.85,1.])  # 下摆的土
            if 'burn' in p:
                j=.07+.09*np.abs(np.sin(a*3.5+1))*np.abs(np.sin(a*8.3))+.05*np.sin(a*13)**2+.012*np.sin(a*61)+.008*np.sin(a*117+2);e=np.clip((y+.83-j)/.012,-1,1);b=np.clip((y+.83-j)/.075,0,1);bc=p['burn'][1];w=(l[:,1]<-.3);br=np.where(b[:,None]<1,m.c[:,:3]*(hexc('#7a4a22')*(1-b[:,None])+b[:,None]),m.c[:,:3]);z_=np.where(e[:,None]<0,bc*(.35+.5*np.sin(a*91+y*140)[:,None]**2),br);m.c[:,:3]=np.where(w[:,None],z_,m.c[:,:3])
        if yi_!=2:putf(m,'人布')
        # 头、头发、手、鞋
        H_=p['hd'];HD.append(H_[:3,3]);s=np.linalg.norm(H_[:3,0]);hk=.0042 if near else .0065*FINE;ctr=(H_@[0,.16,-.02,1])[:3];rr=.21*s
        k=Clay();skn=(*c['skin'],1);k.add(0,H_@T(0,.155,.004),.120,.1375,.1275,k=.01,col=skn);yt=nz(p['tor'][:3,1]);k.cap(H_[:3,3]-yt*.055,(H_@[0,.075,-.006,1])[:3],.053*s,.051*s,k=.03,col=skn);k.add(0,H_@T(0,.145,.132),.016,.0225,.020,k=.010,col=skn)
        for x in(-.122,.122):k.add(0,H_@T(x,.15,-.005),.0135,.026,.020,k=.010,col=skn);k.add(0,H_@T(x*1.10,.15,.004),.006,.014,.010,k=.006,op=1,col=(1,1,1,-1))
        for x in(-.060,.060):k.add(0,H_@T(x,.120,.118),.030,.022,.03,k=.02,op=2,col=(c['skin'][0]*1.08,c['skin'][1]*.80,c['skin'][2]*.76,1));k.q[-1].d=.55
        if c['skin'][1]>c['skin'][0]: # 丧尸：眼窝塌、下巴掉下来、满嘴黑红
            BAD.append(H_[:3,3].copy());no=(1,1,1,-1)
            k.add(0,H_@T(0,.040,.050),.064,.044,.066,k=.032,col=skn)
            for x in(-1,1):k.add(0,H_@T(x*.082,.095,.108),.021,.034,.024,k=.022,op=1,col=no);k.add(0,H_@T(x*.047,.166,.134),.0285,.0225,.024,k=.012,op=1,col=no)
            k.add(0,H_@T(0,.070,.128)@R('z',.08),.034,.050,.044,k=.007,op=1,col=no)
            for x in(-1,1):k.add(0,H_@T(x*.047,.162,.118),.046,.040,.034,k=.02,op=2,col=(.075,.055,.050,1));k.q[-1].d=.92
            k.add(0,H_@T(0,.066,.110),.043,.058,.046,k=.010,op=2,col=(.055,.010,.010,1));k.q[-1].d=.97
            k.add(0,H_@T(.010,.020,.105),.044,.045,.05,k=.03,op=2,col=(.20,.030,.022,1));k.q[-1].d=.75
            if FINE<1.:
                for n_ in range(7):t_=(n_-3)*.0092;k.add(1,H_@T(t_,.112-abs(n_-3)*.0022,.110-abs(n_-3)*.0024)@R('x',np.pi),.0052,.0034,.012,k=.001,col=(.80,.74,.56,1))
                for n_ in range(5):t_=(n_-2)*.0100;k.add(1,H_@T(t_,.026+abs(n_-2)*.003,.108-abs(n_-2)*.003),.0050,.0034,.010,k=.001,col=(.74,.68,.50,1))
            for x in(-1,1):k.add(0,H_@T(x*.047,.166,.1075),.0165,.0165,.0165,k=.001,col=(1.25,1.25,1.12,1));k.add(0,H_@T(x*.0475,.169,.1235),.0050,.0050,.006,k=.002,op=2,col=(.02,.02,.02,1));k.q[-1].d=1.
        m=k.mesh(ctr-rr*.95,ctr+rr*.95,hk);putf(m,'皮肤')
        for st_ in('hair','bun','dao','perm','veil'):
            if st_ not in p:continue
            G,hc=p[st_];hc=(*hc,1);k=Clay();cap=H_@T(0,.162,-.012)@Sc(.99,1.08,1.07)@R('x',-.62)
            k.add(0,cap,.1315,.1315,.1315,col=hc);k.add(2,cap@T(0,-.158,0),.3,.15,.3,.001,k=.012,op=1,col=(1,1,1,-1))
            # 发际线碎一点，鬓角往下带
            for x in(-1,1):k.add(1,H_@T(x*.118,.085,.020)@R('z',-x*.10),.010,.020,.10,k=.022,col=hc)
            if st_=='bun':k.add(0,H_@T(0,.125,-.045),.122,.122,.090,k=.02,col=hc);k.add(0,H_@T(0,.19,-.155),.056,.056,.056,k=.010,col=hc)
            if st_=='dao':
                k.add(0,H_@T(0,.14,-.035),.121,.136,.1085,k=.02,col=hc);k.add(0,H_@T(0,.335,-.02),.050,.0525,.050,k=.008,col=hc);k.lat(H_@T(0,0,-.10),pr('pony'),1,.42,k=.03,col=hc,f=(.10,.10,1.,9))
                for a in np.linspace(-1.1,1.1,7):k.add(1,H_@T(np.sin(a)*.050,.30,.062*np.cos(a)-.01)@R('x',.9),.004,.007,.05,k=.010,op=1,col=(1,1,1,-1)) if 0 else None
            if st_=='perm':
                for e in range(46):
                    y=1-(e+.5)/46*1.35;a=e*2.4;r_=np.sqrt(max(0,1-y*y));X,Z=np.cos(a)*r_,np.sin(a)*r_
                    if Z>.35 and y<.55:continue
                    k.add(0,H_@T(X*.125,.165+y*.132,Z*.128-.018),*[.036+.008*np.sin(e*7)]*3,k=.013,col=hc)
            if st_=='veil' and c['skin'][0]>=c['skin'][1]:
                k.add(0,H_@T(0,.13,-.050),.128,.140,.098,k=.02,col=hc)
                for e in range(22):a=np.pi-1.75+e/21*3.5;Le=.17+.025*np.sin(e*5.3);k.add(1,H_@T(np.sin(a)*.112,.12-Le*2,np.cos(a)*.108-.012),.014,.026,Le*2,k=.022,col=hc)
            elif st_=='veil':
                k.add(0,H_@T(0,.16,-.012),.1397,.153,.1425,k=.01,col=hc)
                for e in range(26):a=-2.6+e/25*5.2;Le=.42+.14*np.sin(e*5.3);k.add(1,H_@T(np.sin(a)*.118,.13-Le,np.cos(a)*.122-.004),.008,.021,Le,k=.016,col=hc)
            r2=rr*(1.35 if st_ in('dao','perm') else 1.1);lo_,hi_=ctr-r2,ctr+r2
            if st_=='veil':lo_=lo_-np.array([0,.46*s,0]);hi_=hi_+.02
            if st_=='dao':lo_=lo_-np.array([.05,.30,.05])
            m=k.mesh(lo_,hi_,hk*(1.15 if st_!='veil' else 1.6));putf(m,'头发',H_)
        zb=c['skin'][1]>c['skin'][0]
        for j,M in enumerate(p['ha']):put(hand_(j,('zhua%d'%(i%2)) if zb else 'song%d'%((i+j)%3),round(max(.0026,min(.0055 if FINE<1.3 else .0078,hk*.62)),4)),'皮肤',M,c['skin'])
        for M in p['sho']:
            sc=(*c['shoe'],1);k=Clay();k.add(0,M@T(0,-.038,.055),.054,.0465,.131,col=sc);k.add(2,M@T(0,-.075,.055),.050,.011,.125,.008,k=.02,col=sc);x=(M@[0,-.04,.05,1])[:3];putf(k.mesh(x-.17,x+.17,h),'哑')
        nw+=1
    # 五官和零碎照搬
    d=LOAD(t)
    for k in('fb','fx','fm','glass','pin','cap','knife0','knife1'):
        if k+'.p' not in d.files:continue
        if k+'.m' not in d.files:continue
        P,n,m,c=d[k+'.p'],d[k+'.n'],d[k+'.m'],d[k+'.c'];ok=m[:,1,3]>-40;m,c=m[ok],c[ok];pos=m[:,:3,3]
        if near:ok=(pos[:,1]>-.3)&(pos[:,1]<2.6)&(np.abs(pos[:,2]+1)<1.6)&(pos[:,0]>-4.6)&(pos[:,0]<2.6);m,c=m[ok],c[ok]
        elif BAD:ok=np.all([np.linalg.norm(pos-b,axis=1)>.32 for b in BAD],0);m,c=m[ok],c[ok]
        if k.startswith('knife') and pos[0,1]<-900:continue
        if not len(m):continue
        if STY and HD and not k.startswith('knife'): # 五官跟着头一起缩
            hp=np.array(HD);pos=m[:,:3,3].copy();o=hp[np.argmin(np.linalg.norm(pos[:,None]-hp[None],axis=2),1)];near_=np.linalg.norm(pos-o,axis=1)<.5;f_=np.where(near_,STY['tou'],1.);m=m.copy();m[:,:3,3]=o+(pos-o)*f_[:,None];m[:,:3,:3]*=f_[:,None,None]
        A=m[:,:3,:3];v=np.einsum('nij,pj->npi',A,P)+m[:,None,:3,3];nn=nz(np.einsum('nij,pj->npi',np.transpose(np.linalg.inv(A+np.eye(3)*1e-9),(0,2,1)),n));N_=len(P);t_=np.arange(len(m)*N_).reshape(len(m),-1,3);det=np.linalg.det(A);t_[det<0]=t_[det<0][:,:,::-1];col=np.ones((len(m),N_,4));col[...,:3]=c[:,None];put(Mesh(v.reshape(-1,3),nn.reshape(-1,3),np.zeros((len(m)*N_,2)),t_.reshape(-1,3),col.reshape(-1,4)),{'knife0':'刀','knife1':'漆木','fb':'眼','pin':'铁'}.get(k,'哑'))
    if not isinstance(t,str):print('小人',nw)
