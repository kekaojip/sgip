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
E=(pathlib.Path(__file__).resolve().parent.parent/'engine')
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
    import numpy as np,json
    for t in [float(x) for x in A.at.split(',')]:
        r=g.evaluate("""(t=>{st.frame(t);const f=a=>{const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};const o=[];
        const P=window.__people[0];for(const k in P.m){const m=P.m[k];if(!m.count)continue;const g=m.geometry.index?m.geometry.toNonIndexed():m.geometry;o.push({k,n:m.count,p:f(new Float32Array(g.attributes.position.array)),nn:f(new Float32Array(g.attributes.normal.array)),m:f(new Float32Array(m.instanceMatrix.array.slice(0,m.count*16))),c:m.instanceColor?f(new Float32Array(m.instanceColor.array.slice(0,m.count*3))):null,col:m.material.color.toArray()})}
        if(window.__kn){window.__kn.updateMatrixWorld(true);window.__kn.children.forEach((m,i)=>{const g=m.geometry.index?m.geometry.toNonIndexed():m.geometry;o.push({k:'knife'+i,n:1,p:f(new Float32Array(g.attributes.position.array)),nn:f(new Float32Array(g.attributes.normal.array)),m:f(new Float32Array(m.matrixWorld.elements)),c:null,col:m.material.color.toArray()})})}
        return o})"""+f'({t})')
        d={};dec=lambda s:np.frombuffer(base64.b64decode(s),np.float32)
        for q in r:
            d[q['k']+'.p']=dec(q['p']).reshape(-1,3);d[q['k']+'.n']=dec(q['nn']).reshape(-1,3);d[q['k']+'.m']=dec(q['m']).reshape(-1,4,4).transpose(0,2,1);d[q['k']+'.c']=(dec(q['c']).reshape(-1,3) if q['c'] else np.ones((q['n'],3)))*np.array(q['col'])
        np.savez(str(pathlib.Path(__file__).resolve().parent/f'ren_{t:g}.npz'),**d);print(t,[(q['k'],q['n']) for q in r])
    b.close()
