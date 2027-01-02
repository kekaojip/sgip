#!/usr/bin/env python3
"""像素微缩出片。片子目录里要有 film.py scene.js plan.json
  pian.py 目录 tu 镜头 秒[,秒…]        出样图（1080P）
  pian.py 目录 pian 镜头 出.mp4 [--cao]  渲一个镜头；--cao 草稿，隔帧、小图
  pian.py 目录 fen 镜头 i n            只渲第 i 份（共 n 份）到 zhen/，云上并行用
  pian.py 目录 he 镜头 出.mp4           把 zhen/ 里的帧接成片子，同目录有 sound.wav 就合进去
  pian.py 目录 quan i n                整片分 n 份渲第 i 份（按 film.py 里 SHUNXU 的顺序），云上用；0 1 就是全渲
  pian.py 目录 hequan 出.mp4            整片按顺序接起来"""
import sys,os,json,base64,time,pathlib,subprocess,shutil,importlib.util
import numpy as np,cv2
from PIL import Image,ImageFont,ImageDraw
H=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(H));import guangying as GY,zi
UP=H.parent/'engine/up';FPS=24;UNI=zi.ziti('unifont.otf','/usr/share/fonts/opentype/unifont/unifont.otf')
def bm(t):
    f=ImageFont.truetype(UNI,16);w=int(f.getlength(t));im=Image.new('1',(w,18));ImageDraw.Draw(im).text((0,1),t,1,font=f);return [''.join('1' if im.getpixel((x,y)) else '0' for x in range(w)) for y in range(18)]
def zao(D,F):
    """搭城：复制引擎、写中文招牌点阵、关掉引擎自己的斜影子"""
    c=D/'_city';shutil.rmtree(c,ignore_errors=True);shutil.copytree(UP/'assets/studio',c)
    p=c/'pixel.js';s=p.read_text();a="  shadow[p]=max(shadow[p],78);shadow[p+1]=max(shadow[p+1],78)\n  shadow[p+W]=max(shadow[p+W],78);shadow[p+W+1]=max(shadow[p+W+1],78)\n";assert a in s;p.write_text(s.replace(a,''))
    (c/'scene.js').write_text('const ZH='+json.dumps({t:bm(t) for t in F.ZHAOPAI},ensure_ascii=False)+'\n'+(H/'zhao.js').read_text()+(D/'scene.js').read_text());shutil.copy(D/'plan.json',c/'plan.json')
    r=subprocess.run([sys.executable,str(UP/'scripts/atlas.py'),'build',str(c)],capture_output=True,text=True)
    if r.returncode:sys.exit(r.stdout+r.stderr)
    return (c/'index.html').resolve().as_uri()
JS='''([k,x,y,t,niao])=>{walkingShadow=()=>{};if(!niao)birds=()=>{};if(!window.__ok){window.__ok=1;const no=PLAN.zhujue||[];for(const [k,v] of outfits)if(Array.isArray(v)&&typeof v[0]==='number')outfits.set(k,v.map(i=>no.includes(i)?(i+20)%40:i));else if(no.includes(v))outfits.set(k,(v+20)%40)}atlas.seek(k,t,0,1/Math.min(Math.max(innerWidth/2120,innerHeight/1390,.62),1.4));cam.x=x;cam.y=y;dirty=true;paint();const f=q=>{const u=new Uint8Array(q.buffer,q.byteOffset,q.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};return [W,H,L,T,f(pixels),f(depth),f(waterFrame.mask)]}'''
class Pai:
    def __init__(s,url,S):
        from playwright.sync_api import sync_playwright
        s.S=S;s.p=sync_playwright().start();a=['--use-angle=swiftshader']
        try:s.b=s.p.chromium.launch(args=a)
        except Exception:s.b=s.p.chromium.launch(args=a,channel='chrome')
        s.g=s.b.new_page(viewport={'width':S['w'],'height':S['h']});s.g.on('pageerror',lambda e:print('场景出错：',e));s.g.goto(url);s.g.wait_for_function('window.atlas',timeout=90000)
    def yuan(s,t):
        r=s.g.evaluate(JS,[s.S['place'],*s.S['cam'],t,s.S.get('niao',1)]);W,H_=r[:2];d=lambda q,ty:np.frombuffer(base64.b64decode(q),ty)
        return dict(c=d(r[4],np.uint8).reshape(H_,W,4)[...,:3],z=d(r[5],np.uint16).reshape(H_,W),m=d(r[6],np.uint8).reshape(H_,W),L=r[2],T=r[3])
    def zhen(s,t):
        S=s.S;d=s.yuan(t);k=1920//S['w'];g=S['guang'](t);x=GY.da(d,k,**g);P=lambda a,b,z=0:((a-b-d['L']),((a+b)/2-z-d['T']))
        # 很慢地推近，中心在主角
        z0,z1,a,b,z_=S.get('tui',(1,1,0,0,0));q=min(1,max(0,t/S['sec']));q=q*q*(3-2*q);zm=z0+(z1-z0)*q;px,py=P(a,b,z_);cx,cy=px*k,py*k
        if zm!=1:x=cv2.warpAffine(x,np.float32([[zm,0,cx*(1-zm)],[0,zm,cy*(1-zm)]]),(x.shape[1],x.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        im=Image.fromarray(x).convert('RGBA');sz=(S['w'],S['h']);Z=lambda p:(px+(p[0]-px)*zm,py+(p[1]-py)*zm)
        for o in S['zi'](P):
            if not o['t'][0]<=t<o['t'][1]:continue
            n=int(round((t-o['t'][0])*FPS));x1,y1=Z(o['at'])
            l=zi.card(sz,o['s'],x1+o.get('dx',0),y1+o.get('dy',-50)) if o.get('k')=='card' else zi.bub(sz,o['s'],x1+o.get('dx',0),y1+o.get('dy',-32),x1,y1,o.get('c',zi.PAPER))
            l=zi.pop(l,n,x1,y1);im.alpha_composite(l.resize(im.size,0))
        return im.convert('RGB')
def main():
    A=sys.argv[1:];D=pathlib.Path(A[0]).resolve();sp=importlib.util.spec_from_file_location('film',D/'film.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F);cmd,nm=A[1],A[2]
    if cmd in('quan','hequan'):
        X=[(k,f) for k in getattr(F,'SHUNXU',list(F.SHOTS)) for f in range(round(F.SHOTS[k]['sec']*FPS))]
        if cmd=='hequan':
            o=D/'zhen/_quan';shutil.rmtree(o,ignore_errors=True);os.makedirs(o);q=[D/'zhen'/k/f'{f:04d}.jpg' for k,f in X];que=[str(a) for a in q if not a.exists()]
            if que:sys.exit(f'缺 {len(que)} 帧，先跑 quan 0 1 补：{que[:3]}')
            [os.link(a,o/f'{i:05d}.jpg') for i,a in enumerate(q)];return he(D,o,nm,FPS,w=5)
        i,n=int(nm),int(A[3]);X=X[len(X)*i//n:len(X)*(i+1)//n];url=zao(D,F);cur=p=None;t0=time.time();m=0
        for k,f in X:
            o=D/'zhen'/k/f'{f:04d}.jpg'
            if o.exists():continue
            if k!=cur:
                if p:p.b.close();p.p.stop()
                p=Pai(url,F.SHOTS[k]);cur=k;os.makedirs(o.parent,exist_ok=True)
            p.zhen(f/FPS).save(o,quality=96);m+=1
        print(f'第 {i} 份画了 {m} 帧，{time.time()-t0:.0f} 秒');return
    S=F.SHOTS[nm];Zd=D/'zhen'/nm
    if cmd=='he':return he(D,Zd,A[3],FPS)
    p=Pai(zao(D,F),S);N=round(S['sec']*FPS)
    if cmd=='tu':
        for t in A[3].split(','):p.zhen(float(t)).save(D/f'{nm}_{t}.png');print('出图',nm,t)
        return
    os.makedirs(Zd,exist_ok=True);fs=list(range(N))
    if cmd=='fen':i,n=int(A[3]),int(A[4]);fs=fs[N*i//n:N*(i+1)//n]
    cao='--cao' in A;t0=time.time()
    if cao:fs=fs[::3]
    for j,f in enumerate(fs):
        o=Zd/(f'c{j:04d}.jpg' if cao else f'{f:04d}.jpg')
        if cao or not o.exists():im=p.zhen(f/FPS);(im.resize((960,540)) if cao else im).save(o,quality=96)
        if j%24==23:print(f'{j+1}/{len(fs)} 帧，平均 {(time.time()-t0)/(j+1):.2f} 秒一帧',flush=True)
    print(f'{len(fs)} 帧共 {time.time()-t0:.0f} 秒')
    if cmd=='pian':he(D,Zd,A[3],FPS/3 if cao else FPS,'c' if cao else '')
def he(D,Zd,out,r,pre='',w=4):
    c=['ffmpeg','-y','-loglevel','error','-framerate',str(r),'-i',str(Zd/f'{pre}%0{w}d.jpg')]
    if (D/'sound.wav').exists():c+=['-i',str(D/'sound.wav'),'-c:a','aac','-b:a','192k','-shortest']
    subprocess.run(c+['-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True);print('片子',out)
if __name__=='__main__':main()
