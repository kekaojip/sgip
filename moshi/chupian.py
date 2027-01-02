#!/usr/bin/env python3
"""出片。用法（film.js 所在文件夹为 DIR）：
  chupian.py DIR --at 1.2,5,8.6            出单张图，看画面用（拼成 sheet.jpg）
  chupian.py DIR --every 0.5 [--from a --to b]   每隔几秒一张，拼图查节奏
  chupian.py DIR --film 别名.js ...          片子文件不叫 film.js 时用
  chupian.py DIR --check                    查跳帧一致、数值正常、手脚够不够得着
  chupian.py DIR --chuan [--from a --to b]  查穿模：人身上哪块陷进哪件东西、几秒、多深
  chupian.py DIR --ren                                查人：叠在一起、悬空、抓空、打滑、手停不下来
  （--check、--ren 都干净，才许渲 10 秒以上的片子和云上分份；记录在 guo.json）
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
    # 关卡：--check 和 --ren 都干净才给整片放行，记在片子目录 guo.json；引擎或片子一改，记录就作废
    import json
    ma=hashlib.md5(b''.join(p.read_bytes() for p in [*sorted(E.glob('*.js')),*sorted(D.glob('*.js'))])).hexdigest();GUO=D/'guo.json'
    def du():
        try:z=json.loads(GUO.read_text())
        except Exception:z={}
        return z if z.get('ma')==ma else dict(ma=ma,check=0,ren=[])
    def ji(k,v):
        z=du();z[k]=v if k=='check' else z['ren']+[v];GUO.write_text(json.dumps(z))
    def lou():
        z=du();at=0
        for x,y in sorted(z['ren']):
            if x<=at+1e-6:at=max(at,y)
        return ([] if z['check'] else ['--check 还没过'])+([] if at>=dur-1e-6 else [f'--ren 还没过（查到 {at:.0f} 秒，全片 {dur:.0f} 秒）'])
    if A.out and (A.part or to-A.f>10.5) and lou():
        sys.exit('不许渲整片：'+'；'.join(lou())+'。先把它们跑到干净；改过 film.js 或引擎就要重跑。云上渲要把 guo.json 一起推上去。10 秒以内的小样不拦。')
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
        G=r'''(t=>{st.update(t);st.scene.updateMatrixWorld();st.cam.updateMatrixWorld();let o=[...st.cam.matrixWorld.elements],n=0,ok=1,S=0;const jie=()=>{ok=ok&&o.every(Number.isFinite);S=(S+o.reduce((h,v)=>(h*31+Math.round(v*1e4))|0,7))|0;o=[]};jie();st.scene.traverse(x=>{if(x.isInstancedMesh&&x.count){let v=x;while(v&&v.visible)v=v.parent;if(v)return;const a=x.instanceMatrix.array;for(let i=0;i<x.count*16;i+=7)o.push(a[i])}else if(x.isMesh){let v=x;while(v&&v.visible)v=v.parent;if(!v){const e=x.matrixWorld.elements;o.push(e[12],e[13],e[14],e[5]);const p=x.geometry.attributes.position;if(p&&p.count<2000&&x.parent?.type=='Group')o.push(p.array[9]??0,p.array[p.array.length>>1])}}jie()});return [!!ok,S]})'''
        ts=[t for x,y in shots for t in (x+.01,(x+y)/2,y-.05)];one=[g.evaluate(f'{G}({t})') for t in ts];two=[g.evaluate(f'{G}({t})') for t in reversed(ts)][::-1]
        for t,x,y in zip(ts,one,two):
            if not x[0]:print('有坏数',t);bad+=1
            if x[1]!=y[1]:print('跳回来画面不一样',t);bad+=1
        gaps=[(shots[i][1],shots[i+1][0]) for i in range(len(shots)-1) if abs(shots[i][1]-shots[i+1][0])>1e-6]
        li=g.evaluate(r"""(()=>{const R=[],q=new (st.cam.quaternion.constructor)(),v=new (st.cam.position.constructor)();st.scene.updateMatrixWorld(true);for(const n in st.sets)st.sets[n].group.traverse(x=>{if(!x.userData.di)return;v.set(0,0,1).applyQuaternion(x.getWorldQuaternion(q));if(v.y<.9)R.push(n)});return R})()""")
        yj=g.evaluate(r"""(()=>{const R=[];for(const n in st.sets){let t=0,y=0;st.sets[n].group.traverse(x=>{if(x.userData.tian)t=1;if(x.userData.yuan)y=1});if(t&&!y)R.push(n)}return R})()""")
        # 场景不许只画一小块：室外中景、远景都要有东西，室内要够大，还得有一个拉开看全貌的镜头
        cj=g.evaluate(r'''(()=>{const R=[];for(const n of new Set(film.shots.map(s=>s.set))){const S=st.sets[n];if(S.xiao)continue;let t=0,zh=0,yu=0,x0=9,x1=-9,z0=9,z1=-9;const V=st.cam.position.constructor,c=new V(),M=st.cam.matrixWorld.constructor,a=new M(),cnt=(x,z)=>{const r=Math.hypot(x,z);if(r>6&&r<20)zh++;else if(r>=20&&r<75)yu++};
          S.group.updateMatrixWorld(true);S.group.traverse(x=>{if(x.userData.tian)t=1;if(!x.isMesh||x.userData.ink||x.userData.tian||x.userData.di)return;const g=x.geometry;if(!g.boundingBox)g.computeBoundingBox();if(x.isInstancedMesh){const k=Math.max(1,Math.ceil(x.count/300));for(let i=0;i<x.count;i+=k){x.getMatrixAt(i,a);c.setFromMatrixPosition(a).applyMatrix4(x.matrixWorld);for(let j=0;j<k;j++)cnt(c.x,c.z)}return}g.boundingBox.getCenter(c).applyMatrix4(x.matrixWorld);cnt(c.x,c.z);const b=g.boundingBox.clone().applyMatrix4(x.matrixWorld);x0=Math.min(x0,b.min.x);x1=Math.max(x1,b.max.x);z0=Math.min(z0,b.min.z);z1=Math.max(z1,b.max.z)});
          const L=film.shots.filter(s=>s.set==n),d=(p,l)=>Math.hypot(p[0]-l[0],p[1]-l[1],p[2]-l[2]),kai=Math.max(...L.map(s=>Math.max(d(s.cam.p,s.cam.l),d(s.cam.p2||s.cam.p,s.cam.l2||s.cam.l))));
          if(t&&!S.nei&&(zh<25||yu<40))R.push(`${n}：6~20 米只有 ${zh} 样东西，20 米外只有 ${yu} 样，镜头一拉开就空。用 /engine/da.js 铺：坡、房、树、路、人`);if((!t||S.nei)&&(x1-x0)*(z1-z0)<45)R.push(`${n}：屋里只有 ${(x1-x0).toFixed(1)}×${(z1-z0).toFixed(1)} 米，太挤。加宽、加深、开窗看得见外头；驾驶室这种本来就小的写 st.sets.${n}.xiao=1，破了墙看得见天的屋子写 nei=1`);if(t&&L.length>=3&&kai<5)R.push(`${n}：${L.length} 个镜头全是近的，加一个拉开看全貌的（机位离看的点 5 米以上）`)}return R})()''')
        for n in cj:print('场景太小',n);bad+=1
        cu=g.evaluate(r"""(()=>{const R=[];for(const n of new Set(film.shots.map(s=>s.set))){if(st.sets[n].xiao||st.sets[n].jian===0)continue;let k=0;st.sets[n].group.traverse(x=>{const m=x.material;if(x.isMesh&&m&&[].concat(m).some(q=>q.userData&&q.userData.mi))k++});if(k<4)R.push(n)}return R})()""")
        for n in cu:print('提醒：房子和地面没用 engine/jian.js 的料子，近看是一块平板：',n,'（看 references/jianzao.md；本来就没有房子的写 st.sets.'+n+'.jian=0）')
        for n in yj:print('提醒：室外场景没放远景 yuanjing()，地平线会空：',n)
        for n in li:print('地面立起来了，会变成一堵墙：场景',n);bad+=1
        print(f'{len(shots)} 镜 {len(ts)} 个点，问题 {bad} 处；镜头空档 {gaps or "无"}');ji('check',int(not bad and not gaps))
    elif A.ren:
        # 查人：每镜看 n 个时刻，同一类只报最重的那一下；再看整镜动了多少、脚滑不滑
        g.evaluate("import('/engine/renjian.js').then(m=>{window.renjian=m.renjian;window.dongliang=m.dongliang;window.longjian=m.longjian;window.longshu=m.longshu})");tot=0;lei={};quan=set();ren_n=yong_n=0
        names=g.evaluate("film.shots.map(s=>[s.ming||'',s.jing||0,s.dong||0,s.bai||0])")
        for i,(x,y) in enumerate(shots):
            if y<=A.f or x>=to:continue
            best={};n=max(4,min(12,int((y-x)*4)))
            for j in range(n):
                t=x+.02+(y-x-.06)*j/(n-1)
                for r in g.evaluate('t=>renjian(st,t)',t):
                    k=(r['lei'],re.sub(r'[-\d.]+ 厘米.*|\[.*','',r['hua']))
                    if k not in best or r['zhong']>best[k][1]['zhong']:best[k]=(t,r)
            for d in g.evaluate('([a,b])=>longshu(st,a,b)',[x,y]):
                m={'yi':'异特龙','jian':'剑龙','wan':'腕龙','xiao':'小恐龙'}.get(d['k'],d['k']);best[('恐龙穿树',m,d['x'],d['z'])]=(d['t'],dict(lei='恐龙穿树',zhong=-d['m'],hua=f"{m} 的身子从 ({d['x']},{d['z']}) 的树或石头里穿过去 {-d['m']} 米，挪开路线"))
            for d in g.evaluate('([a,b])=>longjian(st,a,b)',[x,y]):
                m={'yi':'异特龙','jian':'剑龙','wan':'腕龙','xiao':'小恐龙'}.get(d['k'],d['k'])
                if d['hua']>.25:best[('恐龙打滑',m)]=(d['t'],dict(lei='恐龙打滑',zhong=d['hua'],hua=f"{m} 踩着地的脚滑了 {d['hua']} 米/秒。set 里的 lu 要跟 at 挪的米数一样，而且朝着 yaw 的方向挪"))
                if d['piao']>.34:best[('恐龙飘',m)]=(x,dict(lei='恐龙飘',zhong=d['piao'],hua=f"{m} 有 {d['piao']*100:.0f}% 的时间没有脚踩着地"))
                if d['xian']>.06 or d['chao']>.03:best[('恐龙脚没落地',m)]=(x,dict(lei='恐龙脚没落地',zhong=max(d['xian'],d['chao']),hua=f"{m} 脚陷下去 {d['xian']} 米、腿差 {d['chao']} 米够不着"))
            D=g.evaluate('([a,b])=>dongliang(st,a,b)',[x,y]);zu=[d for d in D if d['da']>.3]
            for d in D:
                if d['hua']>(1.8 if d['zs'] else .5) and d['da']>.2:best[('打滑',d['ming'])]=(x,dict(lei='打滑',zhong=d['hua'],hua=f"{d['ming']} 脚贴着地滑 {d['hua']} 米/秒"))
            if zu:
                yong=set(n for d in zu for n in d['yong']);quan|=yong;ren_n+=1;yong_n+=bool(yong);jing,dong,bai=names[i][1:]
                for d in zu:
                    if d['zs']:continue
                    zou=d['shen']>.5   # 走着跑着的，手本来就摆
                    # 说到才动，动完停住。打、爬、追、干活这种一直动的镜头写 dong:1
                    if d['mang']>.65 and y-x>=1.2 and not dong and not zou and not d['zh']:best[('一直在动',d['ming'])]=(x,dict(lei='一直在动',zhong=d['mang'],hua=f"{d['ming']} 整镜有 {d['mang']*100:.0f}% 的时间手没停，改用 P.yixia：说到那句动一下就停"))
                    if d['xing']>.35 and not d['bi'] and not d['zh'] and not bai and not zou:best[('没用真人动作',d['ming'])]=(x,dict(lei='没用真人动作',zhong=d['xing'],hua=f"{d['ming']} 的手走了 {d['xing']*100:.0f} 厘米，全是自己摆的，去 references/dongzuo.md 挑一段；库里真没有就写 bai:1"))
                # 说话讲故事的镜头，一回只有一个人在动，别人端着姿势听
                for d in zu:
                    if not d['zs'] and d['shen']<=.5 and d['fan']>(4.5 if dong else 1.0):best[('来回抖',d['ming'])]=(x,dict(lei='来回抖',zhong=d['fan'],hua=f"{d['ming']} 的手或头一秒来回折返 {d['fan']} 次，像在发抖。换成一个姿势：P.yixia 摆到位停住，P.pai 分几下"))
                if not dong:
                    K={}
                    for d in zu:
                        if d['shen']<=.5 and not d['zs']:
                            for t,v in d['ji']:
                                if v>.35:K.setdefault(t,[]).append(d['ming'])
                    tt=[t for t,v in K.items() if len(v)>1]
                    if len(tt)/12>.45:best[('一起动',)]=(tt[0],dict(lei='一起动',zhong=len(tt)/12,hua=f"{'、'.join(sorted(set(sum((K[t] for t in tt),[]))))} 同时在动 {len(tt)/12:.1f} 秒，看不出该看谁。主角动，别人用 P.bai 端着"))
                if not jing and max(d['lou'] for d in zu)<.006:best[('像照片',)]=(x,dict(lei='像照片',zhong=1,hua='这一镜所有人一点没动，连呼吸都没有，套上 P.xi'))
            for t,r in sorted(best.values(),key=lambda v:(v[1]['lei'],-v[1]['zhong'])):tot+=1;lei[r['lei']]=lei.get(r['lei'],0)+1;print(f"镜{i:02d} {t:6.2f}秒 {names[i][0]} 【{r['lei']}】{r['hua']}",flush=True)
        print(f'真人动作：有人的 {ren_n} 镜里 {yong_n} 镜用了，一共 {len(quan)} 种：'+'、'.join(sorted(quan)))
        print('查人',tot,'处：',' '.join(f'{k}{v}' for k,v in lei.items()) or '干净')
        if not tot:
            # 压着边的镜头也是整镜查的，一起算
            q=[(x,y) for x,y in shots if y>A.f and x<to]
            if q:ji('ren',[0 if q[0][0]==shots[0][0] else q[0][0],dur if q[-1][1]==shots[-1][1] else q[-1][1]])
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
