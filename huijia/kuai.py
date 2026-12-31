# 提速试验：python3 kuai.py 帧 → 旧法/新法同一帧对比
import sys,time
f=sys.argv[1]
src=open('/root/jin/pian16.py').read();src=src[:src.rindex("if MODE=='base':")].replace('__file__',"'/root/jin/pian16.py'")
sys.argv=['/root/jin/pian16.py','f',f,'0','1','1920','1080','16'];exec(compile(src,'p16','exec'))
f=int(f);c=[k for k,v in SH.items() if v[0]<=f<v[1]][0];scene_(c)
def half(a):return [np.ascontiguousarray(cv2.resize(q,(W//2,H//2),interpolation=cv2.INTER_AREA)) for q in a]
def frame2(c,f,base,B,fine,spp,mb=3,th=(.17,.30)):
    T0=time.time();L.thaw();FINE[c]=fine;dyn(c,f);t1=time.time();n=L.build_dyn();t2=time.time();e,t_,fv,ap,fd,_=cam(c);a=shoot(e,t_,fv,W//2,H//2,2,ap,fd,seed=3);b0=half(base);l=lambda x:x.mean(2);h,w=a[3].shape
    d=np.abs(cv2.blur(a[2],(3,3))-cv2.blur(b0[2],(3,3))).mean(2)+np.abs(cv2.blur(a[1],(3,3))-cv2.blur(b0[1],(3,3))).mean(2);A=cv2.GaussianBlur(l(np.minimum(a[0],4)),(0,0),5);C_=cv2.GaussianBlur(l(np.minimum(b0[0],4)),(0,0),5);m=((d>th[0])|(np.abs(A-C_)>th[1]*C_+.02)).astype(np.uint8);m=(m|((np.abs(a[3]-b0[3])>.05)&(b0[3]<200)).astype(np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)));m=cv2.dilate(m,np.ones((7,7)));m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST);t3=time.time()
    h,w=H,W;TS=24;out=[q.copy() for q in base];n_=0
    for y in range(0,h,TS):
        x=0
        while x<w:
            if not m[y:y+TS,x:x+TS].any():x+=TS;continue
            x1=x
            while x1<w and m[y:y+TS,x1:x1+TS].any():x1+=TS
            c_=(x,y,min(x1,w),min(y+TS,h));r_=shoot(e,t_,fv,W,H,spp,ap,fd,seed=7,crop=c_,mb=mb);n_+=(c_[2]-x)*(c_[3]-y)
            for o,q in zip(out,r_):o[c_[1]:c_[3],c_[0]:c_[2]]=q
            x=x1
    t4=time.time();q=clean(out,.6,5);k=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))).astype(np.float32),(0,0),4)[...,None];X=B*(1-k)+q*k;t5=time.time()
    print(f'帧{f} 面数系数{fine} 光线{spp} 弹{mb}: 捏人{t1-T0:.1f} 建树{t2-t1:.1f}({n/1e6:.1f}百万面) 找动处{t3-t2:.1f} 重画{t4-t3:.1f}({n_/(h*w)*100:.0f}%) 去噪{t5-t4:.1f} 合计{t5-T0:.1f}秒',flush=True);return X
import builtins
base=shot(c,24,1);B=clean(base,.32,5);RR=[]
for fine,spp,mb in((1.7,8,3),):
    x=frame2(c,f,base,B,fine,spp,mb);im=crisp(film(x,SH[c][-1]*1.02,bloom=.03,sat=1.06));cv2.imwrite(f'/tmp/kk_{f}_{len(RR)}.png',im[...,::-1]);RR.append(im)
y,x=250,820;cv2.imwrite('/tmp/kk.png',np.concatenate([r[y:y+560,x:x+640] for r in RR],1)[...,::-1])
