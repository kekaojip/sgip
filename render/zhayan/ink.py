# 把立体场景画成日漫：墨线 + 平涂（彩色）或 墨线 + 纯黑 + 网点（黑白）
from isle import *
def gbuf(c,foc,W,Hh):
    c=np.array(c,F);o=np.zeros((Hh,W,6),F);lib.gbuf(W,Hh,fp(c),ct.c_float(foc*W/1920),fp(o));return o
def lines(c,foc,W,Hh,k=2):
    """墨线：轮廓粗、折痕细，越远越细。返回 0~1，1 是墨"""
    g=gbuf(c,foc,W*k,Hh*k);z,N,i,m=g[...,0],g[...,1:4],g[...,4],g[...,5];lz=np.log(z);person=(m==18)|(m==20)|(m==9)|(m==8)
    def df(a,dx,dy):return np.abs(a-np.roll(a,(dy,dx),(0,1)))
    e=np.zeros(z.shape,F);cr=np.zeros(z.shape,F);Ns=cv2.GaussianBlur(N,(0,0),1.6*k/2)
    for dx,dy in((1,0),(0,1)):
        p=np.minimum(df(np.roll(lz,(-dy,-dx),(0,1)),dx,dy),9);second=np.abs(2*lz-np.roll(lz,(dy,dx),(0,1))-np.roll(lz,(-dy,-dx),(0,1)))
        gz=.010+.9*z/(foc*W*k/1920)/np.maximum(.04,np.abs(N[...,1]))*.02;e=np.maximum(e,((second>.045+gz)&~((m==26)|(m==1)&(second<.10))).astype(F))
        dn=1-(Ns*np.roll(Ns,(dy*2,dx*2),(0,1))).sum(-1);cr=np.maximum(cr,np.clip((dn-np.where((m==27),.10,.17))/.10,0,1)*((m==27)|(m==3)|(m==28)))
    for a in(e,cr):a[:4]=0;a[-4:]=0;a[:,:4]=0;a[:,-4:]=0
    n_,lab_,st,_=cv2.connectedComponentsWithStats((e>0).astype(np.uint8),connectivity=8);bad=np.maximum(st[:,2],st[:,3])<26;bad[0]=False;e[bad[lab_]]=0   # 去掉零碎墨点
    far=np.clip(1.15-z/900,.35,1);e=e*~person;big=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)));near=(cv2.erode(z,np.ones((5,5)))<14);big=np.where(near,cv2.dilate(big,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4))),big)
    L=np.maximum(big*far,cr*.75*np.clip(1.1-z/420,0,1)*~person);return cv2.resize(L,(W,Hh),interpolation=cv2.INTER_AREA),cv2.resize(person.astype(F),(W,Hh),interpolation=cv2.INTER_AREA),cv2.resize(m,(W,Hh),interpolation=cv2.INTER_NEAREST),cv2.resize(z,(W,Hh),interpolation=cv2.INTER_NEAREST)
def smooth(im,n=4):
    h,w=im.shape[:2];q=cv2.resize(im,(w//2,h//2),interpolation=cv2.INTER_AREA)
    for _ in range(n):q=cv2.bilateralFilter(q,9,26,6)
    q=cv2.medianBlur(q,5);return cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC)
def steps(v,lv,w): # 软边的色阶
    o=np.full(v.shape,lv[0][1],F)
    for (a,_),(b,y),y0 in zip(lv,lv[1:],[l[1] for l in lv]):o+= (y-y0)*np.clip((v-b)/w+.5,0,1)
    return o
def anime(im,L,P,m,z=None):
    """彩色：每块只留两三档颜色，暗部偏紫，天空和海留一点渐变"""
    q=smooth(im,5);lab=cv2.cvtColor(q.astype(F)/255,cv2.COLOR_BGR2LAB);v=lab[...,0];v2=steps(v,((0,17),(24,36),(43,53),(60,70),(76,86)),3.0);sky=(m<0)|(m==26);k=np.where(sky,.30,.78)[...,None][...,0];lab[...,0]=v*(1-k)+v2*k
    sat=np.where(m<0,1.12,1.20);lab[...,1]*=sat;lab[...,2]*=sat;dk=np.clip((48-v)/30,0,1)*~sky;lab[...,2]-=dk*9;lab[...,1]+=dk*3
    if z is not None:P=np.maximum(P,cv2.GaussianBlur(((m==28)&(z<7)).astype(F),(0,0),1.5)*.72)
    o=np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR),0,1);p=P[...,None];o=o*(1-p)+(im.astype(F)/255)*p;ink=np.array([.20,.10,.12],F);l=(L*.90)[...,None];return (np.clip(o*(1-l)+ink*l,0,1)*255).astype(np.uint8)
def dots(h,w,s,ang=45):
    y,x=np.mgrid[0:h,0:w].astype(F);a=math.radians(ang);u=(x*math.cos(a)+y*math.sin(a))/s;v=(-x*math.sin(a)+y*math.cos(a))/s;return (np.cos(u*2*np.pi)+np.cos(v*2*np.pi))*.25+.5
def manga(im,L,P,m,z):
    """黑白：亮处留白，中间贴网点，暗处全黑"""
    h,w=im.shape[:2];q=cv2.cvtColor(smooth(im,4),cv2.COLOR_BGR2GRAY).astype(F)/255;raw=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(F)/255;sky=m<0;sea=m==26
    v=np.where(sky,np.clip((q-.36)/.44,0,1)*.62+.40,np.where(sea,np.clip((q-.30)/.42,0,1)*.70+.32,np.clip((q-.13)/.50,0,1)));v=np.where(P>.5,np.clip((raw-.12)/.62,0,1),v);v=v*(1-np.clip(z/900,0,.45)*~sky)+np.clip(z/900,0,.45)*~sky
    t=steps(v,((0,0.),(.20,.36),(.44,.72),(.66,1.)),.03);d=dots(h,w,7.2);cov=np.clip((d-(1-t)*.98)/.10+.5,0,1);o=np.where(t<.05,0,np.where(t>.95,1,cov)).astype(F)
    halo=cv2.GaussianBlur(cv2.dilate(P,np.ones((9,9))),(0,0),1.2);o=np.maximum(o,np.clip(halo-P,0,1));o=o*(1-L);
    if P.max()>0:dk=(raw<.17)&(P>.5);o=np.where(dk,0,o)
    return cv2.cvtColor((np.clip(cv2.GaussianBlur(o,(0,0),.55),0,1)*250+4).astype(np.uint8),cv2.COLOR_GRAY2BGR)
