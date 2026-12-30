#!/usr/bin/env python3
"""出片。用法（film.js 所在文件夹为 DIR）：
  chupian.py DIR --at 1.2,5,8.6            出单张图，看画面用（拼成 sheet.jpg）
  chupian.py DIR --every 0.5 [--from a --to b]   每隔几秒一张，拼图查节奏
  chupian.py DIR --at 9.6 --zoom .45 --yaw .6   推近、换角度查手脚和穿插（只改看的角度，不改戏）
  chupian.py DIR --check                    查跳帧一致、数值正常、手脚够不够得着
  chupian.py DIR --out 片子.mp4 [--sub 4] [--from a --to b]   出视频；同目录有 sound.wav 就合进去
  chupian.py DIR --out p0.mp4 --part 0/8    只渲第 0 份（共 8 份），不带声音，云上并行用
  chupian.py DIR --join 'p*.mp4' --out 片子.mp4   把各份接起来并合声音
  chupian.py DIR --single 片子.html         打成一个能离线转着看的网页
"""
import argparse,base64,functools,http.server,io,os,pathlib,re,subprocess,sys,threading,time
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
E=pathlib.Path(__file__).resolve().parent/'engine'
a=argparse.ArgumentParser();a.add_argument('dir');a.add_argument('--at');a.add_argument('--every',type=float);a.add_argument('--from',dest='f',type=float,default=0);a.add_argument('--to',type=float);a.add_argument('--out');a.add_argument('--sub',type=int);a.add_argument('--scale',type=float,default=1);a.add_argument('--check',action='store_true');a.add_argument('--part');a.add_argument('--join');a.add_argument('--single');a.add_argument('--cols',type=int,default=2);a.add_argument('--zoom',type=float,default=1);a.add_argument('--yaw',type=float,default=0);a.add_argument('--pitch',type=float,default=0)
A=a.parse_args();D=pathlib.Path(A.dir).resolve()
def single():
    enc=lambda s:'data:text/javascript;base64,'+base64.b64encode(s.encode()).decode()
    mods={f'/engine/{p.name}':p.read_text() for p in E.glob('*.js')};mods['/film.js']=(D/'film.js').read_text()
    # data: 网址里不能用相对路径，统一改成 importmap 里的名字
    m={}
    for k,v in mods.items(): m['w'+k.replace('/','_')]=enc(re.sub(r"from\s*'(?:\./|/engine/)([\w.]+)'",r"from 'w_engine_\1'",v))
    m['three']=m['w_engine_three.module.min.js']
    import json
    h=(E/'index.html').read_text();h=re.sub(r'<script type="importmap">.*?</script>',lambda _:'<script type="importmap">'+json.dumps({'imports':m})+'</script>',h)
    h=h.replace("'/engine/stage.js'","'w_engine_stage.js'").replace("'/film.js'","'w_film.js'");pathlib.Path(A.single).write_text(h);print('写好',A.single)
if A.single: single();sys.exit()
if A.join:
    import glob
    ps=sorted(glob.glob(A.join),key=lambda p:int(re.findall(r'(\d+)\.mp4$',p)[0]));L=pathlib.Path('join.txt');L.write_text(''.join(f"file '{pathlib.Path(p).resolve()}'\n" for p in ps))
    c=['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(L)]
    if (D/'sound.wav').exists():c+=['-i',str(D/'sound.wav'),'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k']
    subprocess.run(c+['-c:v','copy','-movflags','+faststart',A.out],check=True);print('接好',len(ps),'份',A.out);sys.exit()
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        p=p.split('?')[0]
        return str(E/'index.html') if p=='/' else str(E/p[8:]) if p.startswith('/engine/') else str(D/p.lstrip('/'))
    def log_message(s,*x):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
sub=A.sub or (4 if A.out else 3)
with sync_playwright() as p:
    args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-webgl']
    try:b=p.chromium.launch(args=args)
    except Exception:b=p.chromium.launch(args=args,channel='chrome')
    g=b.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.on('console',lambda m:err.append(m.text) if m.type=='error' and 'favicon' not in m.text else None)
    g.goto(f'http://127.0.0.1:{srv.server_port}/?render=1&sub={sub}&scale={A.scale}')
    t0=time.time()
    while not g.evaluate('window.ready||0'):
        if err or time.time()-t0>240: sys.exit('打不开：'+'\n'.join(err or ['超时']))
        time.sleep(.2)
    fps,dur=g.evaluate('[film.fps,film.duration]');shots=g.evaluate('film.shots.map(s=>[s.t0,s.t1])');to=A.to or dur
    g.evaluate(f'st.user={{yaw:{A.yaw},pitch:{A.pitch},zoom:{A.zoom}}}')
    snap=lambda t:base64.b64decode(g.evaluate(f'snap({t})').split(',')[1])
    if A.check:
        import hashlib;bad=0
        G=r'''(t=>{const s=st.shot(t);film.update(t,s,st);st.aim(s,t);let o=[...st.cam.matrixWorld.elements],n=0;st.scene.traverseVisible(x=>{if(x.isInstancedMesh&&x.count){const a=x.instanceMatrix.array;for(let i=0;i<x.count*16;i+=7)o.push(a[i])}else if(x.isMesh)o.push(x.position.x,x.position.y,x.rotation.x)});return [o.every(Number.isFinite),o.reduce((h,v)=>(h*31+Math.round(v*1e4))|0,7)]})'''
        ts=[t for x,y in shots for t in (x+.01,(x+y)/2,y-.05)];one=[g.evaluate(f'{G}({t})') for t in ts];two=[g.evaluate(f'{G}({t})') for t in reversed(ts)][::-1]
        for t,x,y in zip(ts,one,two):
            if not x[0]:print('有坏数',t);bad+=1
            if x[1]!=y[1]:print('跳回来画面不一样',t);bad+=1
        gaps=[(shots[i][1],shots[i+1][0]) for i in range(len(shots)-1) if abs(shots[i][1]-shots[i+1][0])>1e-6]
        print(f'{len(shots)} 镜 {len(ts)} 个点，问题 {bad} 处；镜头空档 {gaps or "无"}；手脚最多差 {max(0,g.evaluate("Math.max(...Object.values(window.__people||[]).map(p=>p.reachErr||0),0)")):.3f} 米够不着')
    elif A.out:
        # 按帧号取时间，不累加，长片不会漂
        i0,i1=round(A.f*fps),round(to*fps);wav=D/('没有' if A.part else 'sound.wav')
        if A.part:k,n=map(int,A.part.split('/'));N=i1-i0;i0,i1=i0+N*k//n,i0+N*(k+1)//n
        W,Hh=g.evaluate('[st.w,st.h]')
        cmd=['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(fps),'-i','-']
        if wav.exists():cmd+=['-ss',str(i0/fps),'-i',str(wav),'-c:a','aac','-b:a','192k','-t',str((i1-i0)/fps)]
        cmd+=['-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',A.out]
        ff=subprocess.Popen(cmd,stdin=subprocess.PIPE);t0=time.time()
        for i in range(i0,i1):
            ff.stdin.write(snap(i/fps))
            if (i-i0)%24==23:print(f'{i-i0+1}/{i1-i0} 每帧{(time.time()-t0)/(i-i0+1):.2f}秒',flush=True)
        ff.stdin.close();ff.wait();print('写好',A.out)
    else:
        ts=[float(x) for x in A.at.split(',')] if A.at else [A.f+i*A.every for i in range(int((to-A.f)/A.every+.999))]
        ims=[]
        for t in ts:
            s=time.time();im=Image.open(io.BytesIO(snap(t))).convert('RGB');im.save(D/f'tu_{t:06.2f}.jpg',quality=94);ims.append((t,im));print(f'{t:.2f} {time.time()-s:.1f}秒',flush=True)
        if len(ims)>1:
            c=A.cols;w=1500//c;h=w*ims[0][1].height//ims[0][1].width;S=Image.new('RGB',(w*c,h*((len(ims)+c-1)//c)))
            for i,(t,im) in enumerate(ims):
                S.paste(im.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h));ImageDraw.Draw(S).text((i%c*w+8,i//c*h+6),f'{t:.2f}',fill='yellow',stroke_width=2,stroke_fill='black')
            S.save(D/'sheet.jpg',quality=88);print('写好',D/'sheet.jpg')
    if err:print('网页报错：',*err[:5],sep='\n')
    b.close()
