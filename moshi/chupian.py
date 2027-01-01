#!/usr/bin/env python3
"""出片。用法（film.js 所在文件夹为 DIR）：
  chupian.py DIR --at 1.2,5,8.6            出单张图，看画面用（拼成 sheet.jpg）
  chupian.py DIR --every 0.5 [--from a --to b]   每隔几秒一张，拼图查节奏
  chupian.py DIR --film 别名.js ...          片子文件不叫 film.js 时用
  chupian.py DIR --check                    查跳帧一致、数值正常、手脚够不够得着
  chupian.py DIR --chuan [--from a --to b]  查穿模：人身上哪块陷进哪件东西、几秒、多深
  chupian.py DIR --ren                                查人：叠在一起、悬空、抓空、打滑、动得太少
  chupian.py DIR --out 片子.mp4 [--sub 4] [--from a --to b]   出视频；同目录有 sound.wav 就合进去
  chupian.py DIR --out p0.mp4 --part 0/8    只渲第 0 份（共 8 份），不带声音，云上并行用
  chupian.py DIR --join 'p*.mp4' --out 片子.mp4   把各份接起来并合声音
  chupian.py DIR --single 片子.html         打成一个能离线转着看的网页
"""
import argparse,base64,functools,http.server,io,os,pathlib,re,subprocess,sys,threading,time
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
E=pathlib.Path(__file__).resolve().parent/'engine'
a=argparse.ArgumentParser();a.add_argument('dir');a.add_argument('--at');a.add_argument('--every',type=float);a.add_argument('--from',dest='f',type=float,default=0);a.add_argument('--to',type=float);a.add_argument('--out');a.add_argument('--sub',type=int);a.add_argument('--scale',type=float,default=1);a.add_argument('--check',action='store_true');a.add_argument('--chuan',action='store_true');a.add_argument('--ren',action='store_true');a.add_argument('--min',type=float,default=.03);a.add_argument('--part');a.add_argument('--join');a.add_argument('--single');a.add_argument('--cols',type=int,default=2);a.add_argument('--film',default='film.js')
A=a.parse_args();D=pathlib.Path(A.dir).resolve()
def single():
    enc=lambda s:'data:text/javascript;base64,'+base64.b64encode(s.encode()).decode()
    mods={f'/engine/{p.name}':p.read_text() for p in E.glob('*.js')};mods['/film.js']=(D/A.film).read_text()
    # data: 网址里不能用相对路径，统一改成 importmap 里的名字
    m={}
    for k,v in mods.items(): m['w'+k.replace('/','_')]=enc(re.sub(r"from\s*'(?:\./|/engine/)([\w.]+)'",r"from 'w_engine_\1'",v))
    m['three']=m['w_engine_three.module.min.js']
    import json
    h=(E/'index.html').read_text();h=re.sub(r'<script type="importmap">.*?</script>',lambda _:'<script type="importmap">'+json.dumps({'imports':m})+'</script>',h)
    h=h.replace('/engine/jiankong.jpg','data:image/jpeg;base64,'+base64.b64encode((E/'jiankong.jpg').read_bytes()).decode()) if (E/'jiankong.jpg').exists() else h;h=h.replace("'/engine/stage.js'","'w_engine_stage.js'").replace("'/film.js'","'w_film.js'");hs={p.name.split('_')[0]:p.read_text() for p in (D/'.hong').glob('*.txt')} if (D/'.hong').exists() else {}
    if not hs:print('提醒：先出一遍图把光烘好，网页版才带得上弹射光')
    h=h.replace('<script type="module">','<script>window.__hong='+json.dumps(hs)+'</script><script type="module">',1);pathlib.Path(A.single).write_text(h);print('写好',A.single)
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
        return str(E/'index.html') if p=='/' else str(E/p[8:]) if p.startswith('/engine/') else str(D/A.film) if p=='/film.js' else str(D/p.lstrip('/'))
    def log_message(s,*x):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
sub=A.sub or (4 if A.out else 3)
with sync_playwright() as p:
    args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-webgl']
    try:b=p.chromium.launch(args=args)
    except Exception:b=p.chromium.launch(args=args,channel='chrome')
    g=b.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.on('console',lambda m:err.append(m.text) if m.type=='error' and 'favicon' not in m.text else None)
    g.goto(f'http://127.0.0.1:{srv.server_port}/?render=1&sub={sub}&scale={A.scale}',wait_until='commit',timeout=120000)
    t0=time.time()
    while not g.evaluate('window.ready||0'):
        if err or time.time()-t0>240: sys.exit('打不开：'+'\n'.join(err or ['超时']))
        time.sleep(.2)
    fps,dur=g.evaluate('[film.fps,film.duration]');shots=g.evaluate('film.shots.map(s=>[s.t0,s.t1])');to=A.to or dur
    # 弹射光烘一次存在片子目录 .hong/ 里，引擎或 film.js 改了才重烘
    import hashlib
    key=os.environ.get('HKEY') or hashlib.md5(b''.join(p.read_bytes() for p in [*sorted(E.glob('*.js')),*sorted(E.glob('*.jpg')),D/A.film])).hexdigest()[:10];HD=D/'.hong';HD.mkdir(exist_ok=True)
    def hong(ts):
        for n in {g.evaluate(f'st.shot({t}).set') for t in ts}:
            f=HD/f'{n}_{key}.txt'
            if f.exists(): g.evaluate('([n,b])=>st.qu(n,b)',[n,f.read_text()]);continue
            s=time.time();g.evaluate(f'st.hong("{n}")');b=g.evaluate(f'st.cun("{n}")')
            if b:
                for o in HD.glob(f'{n}_*'):o.unlink()
                f.write_text(b);print(f'烘光 {n} {time.time()-s:.0f}秒',flush=True)
    snap=lambda t:base64.b64decode(g.evaluate(f'snap({t})').split(',')[1])
    if A.check:
        import hashlib;bad=0
        G=r'''(t=>{st.update(t);st.scene.updateMatrixWorld();st.cam.updateMatrixWorld();let o=[...st.cam.matrixWorld.elements],n=0;st.scene.traverse(x=>{if(x.isInstancedMesh&&x.count){let v=x;while(v&&v.visible)v=v.parent;if(v)return;const a=x.instanceMatrix.array;for(let i=0;i<x.count*16;i+=7)o.push(a[i])}else if(x.isMesh){let v=x;while(v&&v.visible)v=v.parent;if(!v){const e=x.matrixWorld.elements;o.push(e[12],e[13],e[14],e[5]);const p=x.geometry.attributes.position;if(p&&p.count<2000&&x.parent?.type=='Group')o.push(p.array[9],p.array[p.array.length>>1])}}});return [o.every(Number.isFinite),o.reduce((h,v)=>(h*31+Math.round(v*1e4))|0,7)]})'''
        ts=[t for x,y in shots for t in (x+.01,(x+y)/2,y-.05)];one=[g.evaluate(f'{G}({t})') for t in ts];two=[g.evaluate(f'{G}({t})') for t in reversed(ts)][::-1]
        for t,x,y in zip(ts,one,two):
            if not x[0]:print('有坏数',t);bad+=1
            if x[1]!=y[1]:print('跳回来画面不一样',t);bad+=1
        gaps=[(shots[i][1],shots[i+1][0]) for i in range(len(shots)-1) if abs(shots[i][1]-shots[i+1][0])>1e-6]
        li=g.evaluate(r"""(()=>{const R=[],q=new (st.cam.quaternion.constructor)(),v=new (st.cam.position.constructor)();st.scene.updateMatrixWorld(true);for(const n in st.sets)st.sets[n].group.traverse(x=>{if(!x.userData.di)return;v.set(0,0,1).applyQuaternion(x.getWorldQuaternion(q));if(v.y<.9)R.push(n)});return R})()""")
        yj=g.evaluate(r"""(()=>{const R=[];for(const n in st.sets){let t=0,y=0;st.sets[n].group.traverse(x=>{if(x.userData.tian)t=1;if(x.userData.yuan)y=1});if(t&&!y)R.push(n)}return R})()""")
        for n in yj:print('提醒：室外场景没放远景 yuanjing()，地平线会空：',n)
        for n in li:print('地面立起来了，会变成一堵墙：场景',n);bad+=1
        print(f'{len(shots)} 镜 {len(ts)} 个点，问题 {bad} 处；镜头空档 {gaps or "无"}')
    elif A.ren:
        # 查人：每镜看 n 个时刻，同一类只报最重的那一下；再看整镜动了多少、脚滑不滑
        g.evaluate("import('/engine/renjian.js').then(m=>{window.renjian=m.renjian;window.dongliang=m.dongliang})");tot=0;lei={};quan=set();ren_n=yong_n=0
        names=g.evaluate("film.shots.map(s=>[s.ming||'',s.jing||0])")
        for i,(x,y) in enumerate(shots):
            if y<=A.f or x>=to:continue
            best={};n=max(4,min(12,int((y-x)*4)))
            for j in range(n):
                t=x+.02+(y-x-.06)*j/(n-1)
                for r in g.evaluate('t=>renjian(st,t)',t):
                    k=(r['lei'],re.sub(r'[-\d.]+ 厘米.*|\[.*','',r['hua']))
                    if k not in best or r['zhong']>best[k][1]['zhong']:best[k]=(t,r)
            D=g.evaluate('([a,b])=>dongliang(st,a,b)',[x,y]);zu=[d for d in D if d['da']>.3]
            for d in D:
                if d['hua']>(1.8 if d['zs'] else .5) and d['da']>.2:best[('打滑',d['ming'])]=(x,dict(lei='打滑',zhong=d['hua'],hua=f"{d['ming']} 脚贴着地滑 {d['hua']} 米/秒"))
            if zu:
                yong=set(n for d in zu for n in d['yong']);quan|=yong;ren_n+=1;z=max(zu,key=lambda d:d['da']);ok=z['bi']>=.5;yong_n+=ok
                if not ok and not names[i][1]:best[('没用真人动作',)]=(x,dict(lei='没用真人动作',zhong=1,hua=f"{z['ming']} 只有 {z['bi']*100:.0f}% 的时间在演录像（两只手都自己摆的不算），去 references/dongzuo.md 挑一段"))
            if zu and not names[i][1]:
                m=max(zu,key=lambda d:max(d['shou'],d['shen']*1.5,d['tou']*2));v=max(m['shou'],m['shen']*1.5,m['tou']*2)
                if v<.3:best[('动得少',)]=(x,dict(lei='动得少',zhong=v,hua=f"最会动的 {m['ming']} 手走 {m['shou']*100:.0f}、身子 {m['shen']*100:.0f}、头 {m['tou']*100:.0f} 厘米"))
            for t,r in sorted(best.values(),key=lambda v:(v[1]['lei'],-v[1]['zhong'])):tot+=1;lei[r['lei']]=lei.get(r['lei'],0)+1;print(f"镜{i:02d} {t:6.2f}秒 {names[i][0]} 【{r['lei']}】{r['hua']}",flush=True)
        print(f'真人动作：有人的 {ren_n} 镜里 {yong_n} 镜用了，一共 {len(quan)} 种：'+'、'.join(sorted(quan)))
        print('查人',tot,'处：',' '.join(f'{k}{v}' for k,v in lei.items()) or '干净')
    elif A.chuan:
        g.evaluate("import('/engine/chuan.js').then(m=>{window.chuan=m.chuan})");tot=0
        for i,(x,y) in enumerate(shots):
            if y<=A.f or x>=to:continue
            n=max(3,int((y-x)/.3)+1);best={}
            for j in range(n):
                t=x+.02+(y-x-.06)*j/(n-1)
                for r in g.evaluate('([t,m])=>chuan(st,t,m)',[t,A.min]):
                    k=(r['ri'],r['k'],tuple(r['c']),tuple(r['z']))
                    if k not in best or r['d']>best[k][1]['d']:best[k]=(t,r)
            for t,r in sorted(best.values(),key=lambda v:-v[1]['d']):
                tot+=1;print(f"镜{i:02d} {t:6.2f}秒 镜头被挡住 {r['d']*100:.0f}% 画面，机位{r['at']}" if r['ri']=='镜头' else f"镜{i:02d} {t:6.2f}秒 人{r['ri']} {r['k']} 陷进 {r['d']*100:.0f} 厘米（{r['n']}点）在{r['at']} 东西中心{r['c']} 大小{r['z']}")
        print('穿模',tot,'处')
    elif A.out:
        # 按帧号取时间，不累加，长片不会漂
        i0,i1=round(A.f*fps),round(to*fps);wav=D/('没有' if A.part else 'sound.wav')
        if A.part:k,n=map(int,A.part.split('/'));N=i1-i0;i0,i1=i0+N*k//n,i0+N*(k+1)//n
        W,Hh=g.evaluate('[st.w,st.h]')
        cmd=['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(fps),'-i','-']
        if wav.exists():cmd+=['-ss',str(i0/fps),'-i',str(wav),'-c:a','aac','-b:a','192k','-t',str((i1-i0)/fps)]
        cmd+=['-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',A.out]
        hong([i/fps for i in range(i0,i1)]);ff=subprocess.Popen(cmd,stdin=subprocess.PIPE);t0=time.time()
        for i in range(i0,i1):
            ff.stdin.write(snap(i/fps))
            if (i-i0)%24==23:print(f'{i-i0+1}/{i1-i0} 每帧{(time.time()-t0)/(i-i0+1):.2f}秒',flush=True)
        ff.stdin.close();ff.wait();print('写好',A.out)
    else:
        ts=[float(x) for x in A.at.split(',')] if A.at else [A.f+i*A.every for i in range(int((to-A.f)/A.every+.999))]
        ims=[];hong(ts)
        for t in ts:
            s=time.time();im=Image.open(io.BytesIO(snap(t))).convert('RGB');im.save(D/f'tu_{t:06.2f}.jpg',quality=94);ims.append((t,im));print(f'{t:.2f} {time.time()-s:.1f}秒',flush=True)
        if len(ims)>1:
            c=A.cols;w=1500//c;h=w*ims[0][1].height//ims[0][1].width;S=Image.new('RGB',(w*c,h*((len(ims)+c-1)//c)))
            for i,(t,im) in enumerate(ims):
                S.paste(im.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h));ImageDraw.Draw(S).text((i%c*w+8,i//c*h+6),f'{t:.2f}',fill='yellow',stroke_width=2,stroke_fill='black')
            S.save(D/'sheet.jpg',quality=88);print('写好',D/'sheet.jpg')
    if err:print('网页报错：',*err[:5],sep='\n')
    b.close()
