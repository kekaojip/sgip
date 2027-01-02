"""大头爽文渲染器。片子目录里要有 film.js（写法见 example/film.js）
xuan.py 目录 tu 镜头 0.5,2        出样图，每个时间一张，放 目录/tu/
xuan.py 目录 yang i n             每个镜头抽三帧拼成一张大图，检查用，放 目录/yang.jpg
xuan.py 目录 pian 镜头 出.mp4      单个镜头
xuan.py 目录 quan i n             整片分 n 份渲第 i 份（云上用；0 1 是全渲，已有的帧跳过）
xuan.py 目录 hequan 出.mp4 [声音]   按顺序接成整片
环境变量 GE=几个浏览器同时画（默认 CPU 核数）"""
import sys,os,glob,json,subprocess,shutil,multiprocessing as mp
from pathlib import Path
from playwright.sync_api import sync_playwright
H=Path(__file__).resolve().parent;FPS=24
CSS="""*{margin:0}body{background:#000;overflow:hidden;width:1920px;height:1080px}#t{position:absolute;inset:0;overflow:hidden;filter:brightness(1.06) saturate(1.1)}
#j{position:absolute;inset:0;transform-origin:960px 540px}#j img{position:absolute;left:0;top:0;width:1920px;height:1080px}svg{position:absolute;left:0;top:0;overflow:visible}
.bb{font-family:'Noto Sans CJK SC','Noto Sans CJK JP';font-weight:900}.cap{font-family:'Noto Sans CJK SC','Noto Sans CJK JP';font-weight:900;fill:#fff;stroke:#120a14;stroke-width:14px;paint-order:stroke;stroke-linejoin:round;letter-spacing:3px}"""
FIL="""<filter id="blur20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="hand"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
<filter id="paint" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".014 .02" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter>
<filter id="wash"><feTurbulence type="fractalNoise" baseFrequency=".006 .01" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.5 0 0 0 -.6"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  .9 0 0 0 -.28"/></filter>"""
JS="""
const _svg=b=>`<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">${b}</svg>`;
window.BEI=n=>{uid=0;const FN=typeof BEIJING!=='undefined'&&BEIJING[n]||JING[n],Z=FN.jing;   // FN.jing=1 是精细背景：不抖线、不盖灰，只留一点纸纹
 document.body.innerHTML=_svg(`<defs>${DEFS}${JX.defs}${FIL}</defs><g transform="translate(-11,-7) scale(1.0125)"><g ${Z?'':'filter="url(#hand)"'}>${FN()}</g></g>${Z?'<rect width="1920" height="1080" fill="url(#jan)"/>':'<rect width="1920" height="1080" filter="url(#wash)" opacity=".1"/>'}<rect width="1920" height="1080" filter="url(#grain)" opacity="${Z?.08:.16}" style="mix-blend-mode:overlay"/>`)};
window.XIN=()=>({sec:Object.fromEntries(Object.entries(SHOTS).map(([k,v])=>[k,v.sec])),bei:Object.fromEntries(Object.entries(SHOTS).map(([k,v])=>[k,v.bei||'hei'])),shun:typeof SHUNXU==='undefined'?Object.keys(SHOTS):SHUNXU});
let _b='';
window.KAI=()=>{document.body.innerHTML=`<div id="t"><div id="j"><img id="g"><div id="h"></div></div><div id="q"></div></div>`};
window.HUA=async(n,t,url)=>{const S=SHOTS[n];uid=0;if(_b!==url){g.src=url;await g.decode();_b=url}
 // jing: {x,y,z,r} 看哪个点、放大几倍（z 不小于 1）、歪几度；mo: 背景虚化多少像素
 const c=Object.assign({x:960,y:540,z:1,r:0,mo:0},S.jing?S.jing(t):{}),s=S.zhen?S.zhen(t):[0,0],z=Math.max(1,c.z)*(1+Math.min(.06,(Math.abs(s[0])+Math.abs(s[1]))/700)),mx=960*(z-1)/z,my=540*(z-1)/z,X=Math.max(-mx,Math.min(mx,c.x-960-s[0])),Y=Math.max(-my,Math.min(my,c.y-540-s[1]));
 j.style.transform=`rotate(${c.r}deg) scale(${z}) translate(${-X}px,${-Y}px)`;g.style.filter=c.mo?`blur(${c.mo}px)`:'';g.style.transform=c.mo?'scale(1.06)':'';
 h.innerHTML=_svg(`<defs>${DEFS}${JX.defs}</defs>`+(S.hua?S.hua(t):''));
 q.innerHTML=_svg(`<rect width="1920" height="1080" fill="url(#vig)"/>`+(S.ding?S.ding(t):'')+(S.zi?zimu(t,S.zi):''));await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))};
"""
def ma(D):
    f=(D/'film.js').read_text();e=''.join((D/x).read_text()+'\n' for x in ('ren.js','jing.js') if (D/x).exists())
    return '(()=>{const FIL='+json.dumps(FIL)+';\n'+''.join((H/x).read_text()+'\n' for x in('ren.js','xiao.js','jing.js','jingxi.js'))+e+f+JS+'})()'
def kai(p):
    a=['--force-color-profile=srgb','--font-render-hinting=none']
    try:return p.chromium.launch(args=a)
    except Exception:
        for c in [shutil.which('google-chrome'),shutil.which('chromium'),shutil.which('chromium-browser')]+glob.glob('/opt/pw-browsers/**/chrome',recursive=True):
            if c:return p.chromium.launch(executable_path=c,args=a)
        raise
def ye(b,js,dpr=1):
    g=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=dpr);g.on('pageerror',lambda e:print('脚本出错：',e,file=sys.stderr));g.set_content(f'<meta charset=utf8><style>{CSS}</style><body></body>')
    g.evaluate('c=>{const s=document.createElement("script");s.textContent=c;document.head.appendChild(s)}',js);return g
def zhunbei(D):
    """先把用到的背景画成 1.5 倍大的图，推近了也不糊。改了 jing.js 会自动重画"""
    import hashlib
    js=ma(D);o=D/'_bei';o.mkdir(exist_ok=True);bh=hashlib.md5(((H/'jing.js').read_text()+((D/'jing.js').read_text() if (D/'jing.js').exists() else '')+(H/'ren.js').read_text()+(H/'jingxi.js').read_text()+Path(__file__).read_text()).encode()).hexdigest()[:8]
    with sync_playwright() as p:
        b=kai(p);g=ye(b,js,1.5);X=g.evaluate('XIN()')
        for n in set(X['bei'].values()):
            f=o/f'{n}_{bh}.jpg'
            if not f.exists():
                g.evaluate('n=>BEI(n)',n);a=b''
                for _ in range(8):   # 背景很重，画没画完要看连拍两张一不一样，不然会缺黑块
                    g.wait_for_timeout(350);c=g.screenshot(type='jpeg',quality=94)
                    if c==a:break
                    a=c
                f.write_bytes(c)
        b.close()
    return js,X,bh
def gong(a):
    D,js,X,bh,Q=a;import base64
    with sync_playwright() as p:
        b=kai(p);g=ye(b,js);g.evaluate('KAI()');U={}
        for n,t,f in Q:
            k=X['bei'][n]
            if k not in U:U[k]='data:image/jpeg;base64,'+base64.b64encode((D/'_bei'/f'{k}_{bh}.jpg').read_bytes()).decode()
            g.evaluate('([n,t,u])=>HUA(n,t,u)',[n,t,U[k]]);Path(f).parent.mkdir(parents=True,exist_ok=True);g.screenshot(path=str(f)+'.tmp.jpg',type='jpeg',quality=95);os.replace(str(f)+'.tmp.jpg',f)
        b.close()
def xuan(D,js,X,bh,Q):
    n=max(1,min(int(os.environ.get('GE',os.cpu_count() or 2)),len(Q)))
    with mp.get_context('spawn').Pool(n) as P:P.map(gong,[(D,js,X,bh,Q[i::n]) for i in range(n)],chunksize=1)
def he(F,out,yin=None):
    T=Path(out).with_suffix('.txt');T.write_text(''.join(f"file '{Path(f).resolve()}'\nduration {1/FPS:.8f}\n" for f in F))
    c=['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-r',str(FPS),'-i',str(T)]+(['-i',yin,'-c:a','aac','-b:a','192k','-shortest'] if yin else [])+['-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-r',str(FPS),'-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(out)]
    subprocess.run(c,check=True);T.unlink()
if __name__=='__main__':
    D=Path(sys.argv[1]).resolve();cmd=sys.argv[2];A=sys.argv[3:];js,X,bh=zhunbei(D);zs=lambda k:round(X['sec'][k]*FPS);fz=lambda k,i:D/'zhen'/k/f'{i:04d}.jpg'
    if cmd=='tu':xuan(D,js,X,bh,[(A[0],float(t),D/'tu'/f'{A[0]}_{t}.jpg') for t in A[1].split(',')]);print(D/'tu')
    elif cmd=='yang':
        from PIL import Image
        K=X['shun'][int(A[0])::int(A[1])] if A else X['shun'];Q=[(k,X['sec'][k]*p,D/'_yang'/f'{i:03d}_{j}.jpg') for i,k in enumerate(K) for j,p in enumerate((.12,.5,.93))];xuan(D,js,X,bh,Q)
        S=Image.new('RGB',(3*640,len(K)*360));[S.paste(Image.open(f).resize((640,360)),((q%3)*640,q//3*360)) for q,(_,_,f) in enumerate(Q)];S.save(D/'yang.jpg',quality=88);print(D/'yang.jpg',K)
    elif cmd=='pian':
        k=A[0];shutil.rmtree(D/'zhen'/k,ignore_errors=True);Q=[(k,i/FPS,fz(k,i)) for i in range(zs(k))];xuan(D,js,X,bh,Q);he([q[2] for q in Q],A[1])
    elif cmd in('quan','hequan'):
        Q=[(k,i/FPS,fz(k,i)) for k in X['shun'] for i in range(zs(k))]
        if cmd=='quan':
            i,n=int(A[0]),int(A[1]);q=[x for x in Q[i::n] if not x[2].exists()];q and xuan(D,js,X,bh,q);print('渲了',len(q),'帧')
        else:
            que=[str(x[2]) for x in Q if not x[2].exists()]
            if que:sys.exit(f'缺 {len(que)} 帧，先跑 quan 0 1 补：{que[:3]}')
            he([x[2] for x in Q],A[0],A[1] if len(A)>1 else None);print(A[0],len(Q),'帧')
