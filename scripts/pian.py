#!/usr/bin/env python3
"""像素微缩出片。片子目录里要有 film.py scene.js plan.json
  pian.py 目录 tu 镜头 秒[,秒…]        出样图（1080P）
  pian.py 目录 jian 镜头                查穿模：谁进了楼、车、家具，谁叠着谁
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
def zao(D,F,C=''):
    """搭城：复制引擎、写中文招牌点阵、关掉引擎自己的斜影子、加敞篷车。C 是哪座城：scene_C.js 和 plan_C.json"""
    w='_'+C if C else '';c=D/('_city'+w);shutil.rmtree(c,ignore_errors=True);shutil.copytree(UP/'assets/studio',c)
    jizhang(c)
    p=c/'pixel.js';s=p.read_text();a="  shadow[p]=max(shadow[p],78);shadow[p+1]=max(shadow[p+1],78)\n  shadow[p+W]=max(shadow[p+W],78);shadow[p+W+1]=max(shadow[p+W+1],78)\n";assert a in s;p.write_text(s.replace(a,''))
    q=c/'road-cars.js';s=q.read_text();i=s.index('   // Wraparound glass');j=s.index('   // Both mirrors are visible');s=s[:i]+'if(!car.open){\n'+s[i:j]+CP+s[j:];s=s.replace(" const cache=new Map()"," fleet.push({...fleet[1],open:true,paint:0xe02f34})\n const cache=new Map()",1);q.write_text(s)
    (c/'scene.js').write_text('const ZH='+json.dumps({t:bm(t) for t in F.ZHAOPAI},ensure_ascii=False)+'\n'+(H/'ku.js').read_text()+(D/f'scene{w}.js').read_text());shutil.copy(D/f'plan{w}.json',c/'plan.json')
    r=subprocess.run([sys.executable,str(UP/'scripts/atlas.py'),'build',str(c)],capture_output=True,text=True)
    if r.returncode:sys.exit(r.stdout+r.stderr)
    return (c/'index.html').resolve().as_uri()
CP='''}else{ // 敞篷：深色车厢、两排座椅、挡风框
   horizontal(rear+6,3-w,front+1,w-3,belt+2,0x2b1d24)
   for(const x of [-34,-9])for(const y of [-15,1]){horizontal(x,y,x+13,y+14,belt+3,0xc9a070);end(y,belt+2,y+14,belt+(x<-20?10:12),x,0xb08757);end(y,belt+2,y+14,belt+(x<-20?10:12),x+3,0xd9b282);horizontal(x,y,x+3,y+14,belt+(x<-20?10:12),0xeac799)}
   for(const s of [-1,1])L([front+1,s*(w-3),belt+1],[front-9,s*(w-5),belt+14],0xdce8ed,2)
   L([front-9,3-w+2,belt+14],[front-9,w-5,belt+14],0xdce8ed,2);L([front-3,-9,belt+4],[front-7,-3,belt+9],0xa8d4e6);L([front-3,3,belt+4],[front-7,9,belt+9],0xa8d4e6)
   }
'''
JS='''([k,x,y,t,niao,jing])=>{globalThis.JING=jing;walkingShadow=()=>{};if(!niao)birds=()=>{};if(!window.__ok){window.__ok=1;const no=PLAN.zhujue||[];for(const [k,v] of outfits)if(Array.isArray(v)&&typeof v[0]==='number')outfits.set(k,v.map(i=>no.includes(i)?(i+20)%40:i));else if(no.includes(v))outfits.set(k,(v+20)%40)}atlas.seek(k,t,0,1/Math.min(Math.max(innerWidth/2120,innerHeight/1390,.62),1.4));cam.x=x;cam.y=y;dirty=true;paint();const f=q=>{const u=new Uint8Array(q.buffer,q.byteOffset,q.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};return [W,H,L,T,f(pixels),f(depth),f(waterFrame.mask)]}'''
# 记账：谁在哪、占多大，给 jian 查穿模用，不影响画面
def jizhang(c):
    for f,a,b in (('pixel.js','function box(a,b,z,w,d,h,c,l=dark(c,.12),r=dark(c,.34)){','(globalThis.__box??=[]).push([a,b,z,w,d,h]);'),('engine.js','function person(a,b,z,id,row,frame,flip=false,idle=false,walker=null,visitor=null){','if(!visitor?.inside)(globalThis.__ren??=[]).push([id,a,b,z,row,!!walker?.seated]);'),
      ('routes.js','function roadCar({id,a,b,z=1,dx,dy,index=0,travel=0,braking=false,signal=0}){','(globalThis.__che??=[]).push([String(id),a,b,dx,dy,RoadCars.fleet[index].l,RoadCars.fleet[index].w]);'),('streets.js','function lamp(a,b){','(globalThis.__box??=[]).push([a-3,b-3,0,6,6,60]);')):
        q=c/f;t=q.read_text();assert a in t,f;q.write_text(t.replace(a,a+b,1))
def jian(p,S,nm,bu=.25):
    """查穿模：人进楼、进车、进家具，人叠人，车叠车。只报画面里看得见的"""
    BX=None;R={};n=int(S['sec']/bu)+1
    for i in range(n):
        t=min(i*bu,S['sec']-.01);p.g.evaluate('()=>{globalThis.__ren=[];globalThis.__che=[]}');te=min(t,S.get('ding',1e9));d=p.yuan(te);BX=BX or [q for q in p.g.evaluate('__box') if not(-26<q[1]<-22 and -95<q[0]<-80)];ren=p.g.evaluate('__ren');che=p.g.evaluate('__che');W,H_=S['w'],S['h']
        kan=lambda a,b,z:0<a-b-d['L']<W and 0<(a+b)/2-z-d['T']<H_+20
        def bao(k,a,b):R.setdefault(k,[]).append((round(t,2),round(a),round(b)))
        che=list({c[0]:c for c in che}.values())
        q=list({tuple(x) for x in ren});q=[x for x in q if kan(*x[1:4])]
        for id_,a,b,z,row,_ in q:
            if _ or row in(8,9,10):continue                                            # 坐着的
            for x,y,bz,w,dd,h in BX:
                if x+2<a<x+w-2 and y+2<b<y+dd-2 and bz+h>z+9 and bz<z+34:bao(f'人{id_} 进了东西 {[round(v) for v in(x,y,bz,w,dd,h)]}',a,b);break
            for c,x,y,dx,dy,l,w in che:
                u=(a-x)*dx+(b-y)*dy;v=-(a-x)*dy+(b-y)*dx
                if abs(u)<l+2 and abs(v)<w+1 and z<5:bao(f'人{id_} 进了车 {c}',a,b)
        for i1 in range(len(q)):
            for j in range(i1):
                A,B=q[i1],q[j]
                if abs(A[3]-B[3])<12 and np.hypot(A[1]-B[1],A[2]-B[2])<8 and {A[0],B[0]}!={3,7}:bao(f'人{A[0]} 叠着 人{B[0]}',A[1],A[2])
        for i1 in range(len(che)):
            for j in range(i1):
                A,B=che[i1],che[j];hx=lambda c:(c[5]*abs(c[3])+c[6]*abs(c[4]),c[5]*abs(c[4])+c[6]*abs(c[3]))
                (x1,y1),(x2,y2)=hx(A),hx(B)
                if abs(A[1]-B[1])<x1+x2-4 and abs(A[2]-B[2])<y1+y2-4 and kan(A[1],A[2],0):bao(f'车{A[0]} 撞着 车{B[0]}',A[1],A[2])
    print(f'== {nm}：{len(R)} 处');[print('  ',k,f'{len(v)*bu:.1f}秒',v[0]) for k,v in sorted(R.items(),key=lambda x:-len(x[1]))[:30]]
class Pai:
    def __init__(s,url,S):
        s.S=S;s.p=s.b=None
        if url is None:return
        from playwright.sync_api import sync_playwright
        s.p=sync_playwright().start();a=['--use-angle=swiftshader']
        try:s.b=s.p.chromium.launch(args=a)
        except Exception:s.b=s.p.chromium.launch(args=a,channel='chrome')
        s.g=s.b.new_page(viewport={'width':S['w'],'height':S['h']});s.g.on('pageerror',lambda e:print('场景出错：',e));s.g.goto(url);s.g.wait_for_function('window.atlas',timeout=90000)
    def guan(s):
        if s.b:s.b.close();s.p.stop()
    def yuan(s,t):
        r=s.g.evaluate(JS,[s.S['place'],*s.S['cam'],s.S['tt'](t) if 'tt' in s.S else t,s.S.get('niao',1),s.S.get('jing',s.S['ming'])]);W,H_=r[:2];d=lambda q,ty:np.frombuffer(base64.b64decode(q),ty)
        return dict(c=d(r[4],np.uint8).reshape(H_,W,4)[...,:3],z=d(r[5],np.uint16).reshape(H_,W),m=d(r[6],np.uint8).reshape(H_,W),L=r[2],T=r[3])
    def zhen(s,t):
        S=s.S
        te=min(t,S.get('ding',1e9))                                            # ding：从这一秒起整个画面定住，字照常
        if 'hua' in S:return S['hua'](t,zi)                                   # 整张自己画的大特写
        d=s.yuan(te);k=1920//S['w'];g=S['guang'](te);P=lambda a,b,z=0:((a-b-d['L']),((a+b)/2-z-d['T']))
        if 'qian' in S:d={q:(v.copy() if hasattr(v,'copy') else v) for q,v in d.items()};S['qian'](d,te,P)   # 打光之前往画面里加东西
        x=GY.da(d,k,**g)
        # 很慢地推近，中心在主角
        z0,z1,a,b,z_=S.get('tui',(1,1,0,0,0));q=min(1,max(0,te/S['sec']));q=q*q*(3-2*q);zm=z0(t) if callable(z0) else z0+(z1-z0)*q;px,py=P(a,b,z_);cx,cy=px*k,py*k
        if zm!=1:x=cv2.warpAffine(x,np.float32([[zm,0,cx*(1-zm)],[0,zm,cy*(1-zm)]]),(x.shape[1],x.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        im=Image.fromarray(x).convert('RGBA');sz=(S['w'],S['h']);Z=lambda p:(px+(p[0]-px)*zm,py+(p[1]-py)*zm)
        for o in S['zi'](P):
            if not o['t'][0]<=t<o['t'][1]:continue
            n=int(round((t-o['t'][0])*FPS));x1,y1=Z(o['at'](t) if callable(o['at']) else o['at'])
            l=zi.card(sz,o['s'],x1+o.get('dx',0),y1+o.get('dy',-50)) if o.get('k')=='card' else zi.bub(sz,o['s'],x1+o.get('dx',0),y1+o.get('dy',-32),x1,y1,o.get('c',zi.PAPER))
            l=zi.pop(l,n,x1,y1);im.alpha_composite(l.resize(im.size,0))
        if 'hou' in S:im=S['hou'](im,t,lambda *q:Z(P(*q)),zi)                   # 最后再盖一层
        return im.convert('RGB')
def main():
    A=sys.argv[1:];D=pathlib.Path(A[0]).resolve();sp=importlib.util.spec_from_file_location('film',D/'film.py');F=importlib.util.module_from_spec(sp);sys.modules['film']=F;sp.loader.exec_module(F);[v.update(ming=k) for k,v in F.SHOTS.items()];cmd,nm=A[1],A[2]
    if cmd in('quan','hequan'):
        X=[(k,f) for k in getattr(F,'SHUNXU',list(F.SHOTS)) for f in range(round(F.SHOTS[k]['sec']*FPS)) if cmd=='hequan' or 'pin' not in F.SHOTS[k]]
        if cmd=='hequan':
            [S['pin'](D,FPS,F) for k,S in F.SHOTS.items() if 'pin' in S and k in F.SHUNXU]     # 倒放这类要用别的镜头的帧拼
            o=D/'zhen/_quan';shutil.rmtree(o,ignore_errors=True);os.makedirs(o);q=[D/'zhen'/k/f'{f:04d}.jpg' for k,f in X];que=[str(a) for a in q if not a.exists()]
            if que:sys.exit(f'缺 {len(que)} 帧，先跑 quan 0 1 补：{que[:3]}')
            [os.link(a,o/f'{i:05d}.jpg') for i,a in enumerate(q)];return he(D,o,nm,FPS,w=5)
        i,n=int(nm),int(A[3]);c=np.cumsum([{1920:4.,960:1.5}.get(F.SHOTS[k]['w'],1.) for k,f in X]);X=[x for x,v in zip(X,(c-.01)/c[-1]*n) if int(v)==i];url={};cur=p=None;t0=time.time();m=0
        for k,f in X:
            o=D/'zhen'/k/f'{f:04d}.jpg'
            if o.exists():continue
            if k!=cur:
                if p:p.guan()
                S=F.SHOTS[k];C=S.get('cheng','');url.update({C:zao(D,F,C)} if C not in url and 'hua' not in S else {});p=Pai(None if 'hua' in S else url[C],S);cur=k;os.makedirs(o.parent,exist_ok=True)
            p.zhen(f/FPS).save(o,quality=96);m+=1
        print(f'第 {i} 份画了 {m} 帧，{time.time()-t0:.0f} 秒');return
    S=F.SHOTS[nm];Zd=D/'zhen'/nm
    if cmd=='he':return he(D,Zd,A[3],FPS)
    p=Pai(None if 'hua' in S else zao(D,F,S.get('cheng','')),S);N=round(S['sec']*FPS)
    if cmd=='jian':return jian(p,S,nm)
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
