"""怪诞动画引擎：把画好的图层变成会动的镜头。
图层只画一次（再扭出几份抖线），之后每帧只做位移合成，所以长片也渲得动。"""
import subprocess, numpy as np, cv2
import brush as B
OW,OH=1920,1080
RS=1.5                       # 图层存储倍率，镜头最多推到约 1.3 倍还清楚
_lw,_lh=int(B.W*RS),int(B.H*RS)

def ease(u): u=min(max(u,0),1); return u*u*(3-2*u)
def seg(t,a,b): return ease((t-a)/(b-a)) if b>a else float(t>=a)

class Layer:
    """draw(im) 往画布上画。depth：1=跟镜头走，<1 远景动得少，>1 前景动得多。
    move(t)->dict(x,y,rot,s,a,px,py)：位移/角度/缩放/透明度/转轴（1600x900 坐标）。
    show(t)->bool：何时可见（眨眼、换姿势、换表情都用它切层）。"""
    def __init__(s,draw,depth=1.,move=None,show=None,boil=3,seed=11):
        s.draw,s.depth,s.move,s.show,s.boil,s.seed=draw,depth,move,show,boil,seed; s.v=None
    def build(s):
        if s.v is not None: return
        pair=[]
        for bg in (0,255):              # 黑底白底各画一次，反推透明度
            B.reseed(s.seed); im=B.new(B.g(bg)); r=s.draw(im); im=r if isinstance(r,np.ndarray) else im
            pair.append(cv2.resize(im,(_lw,_lh),interpolation=cv2.INTER_AREA))
        al=255-np.clip((pair[1].astype(np.int16)-pair[0]).mean(2),0,255).astype(np.uint8)
        s.v=[(pair[0],al)]              # pair[0] 即预乘颜色
        # 抖线：同一张画做轻微扭动。不能换种子重画，否则血迹、毛卷会整片乱闪
        q=np.random.default_rng(s.seed); X,Y=np.meshgrid(np.arange(_lw,dtype=np.float32),np.arange(_lh,dtype=np.float32))
        for k in range(s.boil-1):
            n=[cv2.resize(q.normal(0,.95,(68,120)).astype(np.float32),(_lw,_lh),interpolation=cv2.INTER_CUBIC) for _ in(0,1)]
            s.v.append(tuple(cv2.remap(p,X+n[0],Y+n[1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for p in(pair[0],al)))
    def free(s): s.v=None

class Shot:
    """cam=(x,y,zoom) 起止两点；light=(cx,cy,rx,ry,lo,hi) 同 brush.light；
    subs=[(起,止,字)] 镜头内秒数；shake(t)->像素幅度；fade=(淡入秒,淡出秒)。"""
    def __init__(s,name,dur,layers,cam0=(800,450,1.),cam1=None,light=(800,450,900,560,.35,1.08),subs=(),shake=None,fade=(0,0)):
        s.name,s.dur,s.layers,s.c0,s.c1=name,dur,layers,cam0,cam1 or cam0
        s.light,s.subs,s.shake,s.fade=light,list(subs),shake,fade; s.L=None
    def build(s):
        for l in s.layers: l.build()
        y,x=np.mgrid[0:OH:4,0:OW:4].astype(np.float32); k=OW/B.W; cx,cy,rx,ry,lo,hi=s.light
        d=((x/k-cx)/rx)**2+((y/k-cy)/ry)**2; m=lo+(hi-lo)*np.exp(-d*1.1)
        s.L=cv2.cvtColor(np.clip(cv2.resize(m,(OW,OH))*200,0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
    def free(s):
        for l in s.layers: l.free()
        s.L=None
    def frame(s,t,fps=24,n=0):
        if s.L is None: s.build()
        u=ease(t/s.dur); cx,cy,z=(a+(b-a)*u for a,b in zip(s.c0,s.c1))
        z=max(z,1.); hw,hh=B.W/2/z,B.H/2/z; cx=min(max(cx,hw),B.W-hw); cy=min(max(cy,hh),B.H-hh)
        if s.shake:
            q=np.random.default_rng(n); a=s.shake(t); cx+=q.normal()*a; cy+=q.normal()*a
        out=np.zeros((OH,OW,3),np.uint8); k=OW/B.W
        for l in s.layers:
            if l.show and not l.show(t): continue
            m=dict(x=0,y=0,rot=0,s=1.,a=1.,px=800,py=450); m.update(l.move(t) if l.move else {})
            if m['a']<=0: continue
            zz=1+(z-1)*l.depth; c,sn=np.cos(np.radians(m['rot']))*m['s'],np.sin(np.radians(m['rot']))*m['s']
            # 图层坐标 -> 世界 -> 屏幕
            M=np.array([[c,-sn,m['px']+m['x']-c*m['px']+sn*m['py']],[sn,c,m['py']+m['y']-sn*m['px']-c*m['py']]])
            tx=800-(800+(cx-800)*l.depth)*zz; ty=450-(450+(cy-450)*l.depth)*zz
            if l.depth==1: tx,ty=800-cx*zz,450-cy*zz
            M=M*zz; M[0,2]+=tx; M[1,2]+=ty; M[:,2]*=k; M[:,:2]*=k/RS
            im,al=l.v[(n//4)%l.boil]    # 每 4 帧换一份线 = 6 次/秒的轻抖
            f=cv2.warpAffine(im,M,(OW,OH),flags=cv2.INTER_LINEAR); a=cv2.warpAffine(al,M,(OW,OH),flags=cv2.INTER_LINEAR)
            if m['a']<1: f=cv2.convertScaleAbs(f,alpha=m['a']); a=cv2.convertScaleAbs(a,alpha=m['a'])
            out=cv2.add(cv2.multiply(out,cv2.cvtColor(255-a,cv2.COLOR_GRAY2BGR),scale=1/255),f)
        out=cv2.multiply(out,s.L,scale=1/200)
        out=cv2.add(cv2.subtract(out,_grain(n)[0]),_grain(n)[1])
        fi,fo=s.fade; q=1.
        if fi: q=min(q,t/fi)
        if fo: q=min(q,(s.dur-t)/fo)
        if q<1: out=cv2.convertScaleAbs(out,alpha=max(q,0))
        for a,b,tx in s.subs:
            if a<=t<b: _sub(out,tx)
        return out
_G=[]
def _grain(n):
    if not _G:
        r=np.random.default_rng(5)
        for i in range(4):
            q=cv2.resize(r.normal(0,5,(OH//2,OW//2)).astype(np.float32),(OW,OH))
            _G.append(tuple(cv2.cvtColor(np.clip(v,0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR) for v in(-q,q)))
    return _G[(n//2)%4]
_C={}
def _sub(out,s,size=54,y=1012):
    if s not in _C:
        from PIL import Image,ImageDraw,ImageFont
        p=B._font('NotoSansCJK-Black.ttc'); f=ImageFont.truetype(p,size,index=2 if 'CJK' in p else 0)
        r=[]
        for w in(6,0):
            L=Image.new('L',(OW,120),0); ImageDraw.Draw(L).text((OW//2,60),s,255,f,anchor='mm',stroke_width=w); r.append(cv2.cvtColor(np.array(L),cv2.COLOR_GRAY2BGR))
        _C[s]=r
        if f.getlength(s)>OW*.86: print('字幕太长，会出边：',s)
    o,i=_C[s]; R=out[y-60:y+60]; R[:]=cv2.add(cv2.multiply(R,255-o,scale=1/255),i)

def still(shot,t,path): cv2.imwrite(path,shot.frame(t)); print(path)
def sheet(shots,path,per=2):
    """每镜抽几张拼一张检查图，成片前先看它"""
    R=[]
    for s in shots:
        R.append(np.hstack([cv2.resize(s.frame(s.dur*(i+.5)/per,n=i*7),(640,360),interpolation=cv2.INTER_AREA) for i in range(per)])); s.free()
    cv2.imwrite(path,np.vstack(R)); print(path)
def render(shots,out,audio=None,fps=24,crf=18):
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(fps),'-i','-']
    if audio: cmd+=['-i',audio,'-c:a','aac','-b:a','192k']
    cmd+=['-c:v','libx264','-preset','veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-movflags','+faststart',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE); n=0; T=0.
    for s in shots:
        s.build(); a,b=round(T*fps),round((T+s.dur)*fps)
        for i in range(a,b): p.stdin.write(s.frame((i-a)/fps,fps,i).tobytes())
        T+=s.dur; s.free(); print(f'{s.name} 完 {T:.1f}s',flush=True)
    p.stdin.close()
    if p.wait(): raise SystemExit('ffmpeg 出错')
    print(out)
