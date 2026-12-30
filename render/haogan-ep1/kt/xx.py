#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""黑边立体小人 + 写实场景，一条命令干完。

开新片（在技能目录里跑）：python3 xx.py xin 新目录
以下都在片子目录里跑：
  python3 xx.py huan                 查环境缺什么
  python3 xx.py ding                 定妆照：所有角色排一张（ding.jpg）
  python3 xx.py cha                  查角色时间、镜头段数、旁白原文，不渲染
  python3 xx.py tu 秒 图.jpg          一张大图，给用户看用这个
  python3 xx.py kan 起 止 隔 图.jpg    低清连看
  python3 xx.py duan 起帧 止帧 输出    渲一段，输出不带后缀（GitHub 上也是跑这句）
  python3 xx.py dou                  量每个角色抖不抖，交片前必跑
  python3 xx.py yin                  跑 yin.py 出 yin.wav
  python3 xx.py he 画面.mp4 成片.mp4   合声音并检查帧数、黑帧、闪烁
  python3 xx.py peiyin sgip目录       按 pangbai.txt 写 BreezeBlue 配音单（不提交）
  python3 xx.py yun sgip目录 名字      打包到 GitHub 渲染仓库（不提交）
  python3 xx.py qu sgip目录 画面.mp4   等渲完、取回、查缺段"""
import sys,os,tarfile,subprocess as sp,json,shutil,hashlib,glob,re,time
W=os.path.dirname(os.path.abspath(__file__));P=os.getcwd();FPS=25
def run(c,**k): return sp.run(c,shell=isinstance(c,str),**k)
def die(m): sys.exit('停：'+m)
def total(): return json.load(open('beats.json'))['shots'][-1]['end']
def nf(): return int(round(total()*FPS))
def xin(d):
    d=os.path.abspath(d);os.path.exists(d) and os.listdir(d) and die(d+' 不是空目录')
    M=os.path.join(W,'..','motor');os.path.isdir(M) or die('找不到 assets/motor')
    shutil.copytree(W+'/moban',d,dirs_exist_ok=True);y=d+'/yq';os.makedirs(y+'/motor/tex')
    shutil.copytree(W+'/renwu',y+'/renwu')
    for a in ('changjing.tar.xz','sounds.tar'): # 打成包是因为一个技能最多 200 个文件；要改场景引擎就解开改完再压回去
        with tarfile.open(f'{W}/{a}') as t: t.extractall(y,filter='data')
    for a in ('cpp','fontes'): shutil.copytree(f'{M}/{a}',f'{y}/motor/{a}')
    for a in ('historia.sh','LICENSE','tex/ceu_dia.webp'): shutil.copy(f'{M}/{a}',f'{y}/motor/{a}')
    shutil.copy(W+'/yinku.py',y);shutil.copy(W+'/xx.py',d);print('建好了：'+d+'\n改 renwu.hpp（人物动作）、jingtou.py（镜头）、beats.json 和 story.json（时间和字幕）、pangbai.txt（旁白原文）')
def huan():
    ok=1
    for c in ('g++','gcc','ffmpeg','rsvg-convert','fc-list'): (shutil.which(c) or (print('缺命令',c),0)[1]) or (ok:=0)
    for m in ('numpy','scipy','cv2','PIL'):
        if run([sys.executable,'-c','import '+m],capture_output=True).returncode: print('缺 Python 包',m);ok=0
    if 'Noto Serif CJK' not in run('fc-list',capture_output=True,text=True).stdout: print('缺字体 Noto Serif CJK，画面上的字会变方块');ok=0
    print('环境齐了' if ok else '缺的先装上');return ok
def so():
    d=P+'/yq/changjing'
    for n,c in (('pt','g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC pt.cpp -o pt.so'),('sdf','g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.cpp -o sdf.so'),('r3','gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread')):
        if not os.path.exists(f'{d}/{n}.so'): run(c,cwd=d).returncode and die('场景引擎没编译过')
def renwu(F,raios=5): # 画这些帧要用的人物，画过的不重画
    r=P+'/.rw';os.makedirs(r,exist_ok=True);os.makedirs(P+'/dz',exist_ok=True);src=[f for f in glob.glob(P+'/yq/renwu/*')+glob.glob(P+'/*.hpp')];h=hashlib.md5()
    for f in sorted(src): h.update(open(f,'rb').read())
    h.update(str(raios).encode());h=h.hexdigest();old=open(P+'/dz/.ban').read() if os.path.exists(P+'/dz/.ban') else ''
    if old!=h: shutil.rmtree(P+'/dz');os.makedirs(P+'/dz')
    for f in src:
        t=r+'/'+os.path.basename(f)
        if not os.path.exists(t) or open(t,'rb').read()!=open(f,'rb').read(): shutil.copy(f,t)
    env={**os.environ,'PROJ':r}
    def eng(K,n,su=0):
        su and os.path.exists(r+'/_obra/juese.txt') and os.remove(r+'/_obra/juese.txt')
        shutil.rmtree(r+'/_obra/seg',ignore_errors=True);q=run(['sh',P+'/yq/motor/historia.sh','segmento',r,'0',str(n),r+'/k.mp4','--limpo','--raios',str(raios)],env={**env,'SHIKE':','.join(map(str,K))},capture_output=True,text=True)
        if q.returncode and not(su and os.path.exists(r+'/_obra/juese.txt')): e=r+'/_obra/erro.txt';t=open(e,errors='ignore').read() if os.path.exists(e) else '';die('人物没画成\n'+('\n'.join([l for l in t.split('\n') if 'error' in l][:8]) or (q.stdout+q.stderr)[-1500:]))
    if old!=h or not os.path.exists(r+'/_obra/juese.txt'): eng([0],1,1)
    J=[l.split() for l in open(r+'/_obra/juese.txt')]
    need=sorted({g for f in F for n,a,b,_ in J if int(a)<=f<=int(b) for g in [f] if not os.path.exists(f'{P}/dz/{n}_{g:04d}.png')}) # 人物隔一帧画一次，镜头每帧都动
    if need:
        env['SHIKE']=','.join(map(str,need));run([r+'/_obra/filme','segmento',r,'0','0',r+'/k.mp4','--limpo'],env={**env,'SKILL':P+'/yq/motor'},capture_output=True)
        L=[l.split() for l in open(r+'/_obra/lista.txt')];eng(need,(max(int(l[0]) for l in L)+1)*2);kou()
    import cv2,numpy as np
    for g in need:
        f=f'{P}/dz/k_liu_{g:04d}.png';p=cv2.imread(f,-1)
        if p is None: continue
        p=p.astype(np.float32);al=p[...,3];y,xx=np.nonzero(al>20);top=y.min();yy=np.mgrid[0:p.shape[0],0:p.shape[1]][0];e=cv2.GaussianBlur(al,(0,0),9)/255;d=np.roll(e,14,0);rim=np.clip((al/255)*(1-d)*1.5,0,1)[...,None]*np.clip(1-(yy-top)/520.,0,1)[...,None]
        L=p[...,:3].mean(2,keepdims=True)*np.float32([1.15,1.0,.86]);p[...,:3]=np.clip(L*(.10+.62*rim),0,255);cv2.imwrite(f,p.clip(0,255).astype(np.uint8))
    open(P+'/dz/.ban','w').write(h);return J
def kou():
    import cv2,numpy as np,collections
    S=P+'/.rw/_obra/seg';L=collections.defaultdict(list)
    for l in open(P+'/.rw/_obra/lista.txt'): k,i,w,f=l.split();L[int(k)].append((int(i),w,int(f)))
    for k,v in L.items():
        a=f'{S}/K{k:04d}/q{2*k:04d}.jpg';b=f'{S}/W{k:04d}/q{2*k+1:04d}.jpg'
        if not(os.path.exists(a) and os.path.exists(b)): continue
        B=cv2.imread(a).astype(np.float32);Q=cv2.imread(b).astype(np.float32);al=np.clip((np.clip(1-(Q-B).mean(2)/255.,0,1)-.05)/.90,0,1);im=np.dstack([np.minimum(B,al[...,None]*255),al*255]).astype(np.uint8)
        for i,w,f in v:
            cx=int(round(960+(-.6,.6,-1.8,1.8)[i]*390));q=im[:,max(0,cx-234):cx+234]
            if max(q[:,0,3].max(),q[:,-1,3].max())>60: print(f'· {w} 第 {f} 帧超出画框左右边，动作收一点，或在角色表最后加 dx 挪一下')
            cv2.imwrite(f'{P}/dz/{w}_{f:04d}.png',q)
def cj(*a,**e): so();return run([sys.executable,'gongju.py',*map(str,a)],cwd=P+'/yq/changjing',env={**os.environ,'PRJ':P,'BEATS':P+'/beats.json','STORY':P+'/story.json',**e}).returncode
def pangbai():
    if not os.path.exists('pangbai.txt'): return True
    z=lambda s:re.sub(r'[\W_]+','',s);t=z(re.sub(r'(?m)^【.*】$','',open('pangbai.txt',encoding='utf8').read()));c=z(''.join(x[2] for x in json.load(open('story.json'))['cues']))
    if t==c: print('字幕和旁白原文一字不差');return True
    i=next((i for i,(a,b) in enumerate(zip(t,c)) if a!=b),min(len(t),len(c)));print(f'✗ 字幕和旁白原文对不上，从这里开始不同：\n  原文 …{t[max(0,i-8):i+14]}\n  字幕 …{c[max(0,i-8):i+14]}');return False
def cha(): renwu([]);a=cj('cha');b=pangbai();return a==0 and b
def pic_(F): # 角色牌子铺在灰底上
    import cv2,numpy as np
    I=[]
    for f in F: q=cv2.imread(f,-1).astype(float);o=(np.full(q.shape[:2]+(3,),(150,160,150.))*(1-q[...,3:]/255)+q[...,:3]).astype(np.uint8);I.append(o)
    return I
def ding():
    import cv2,numpy as np
    J=renwu([]);K=[(n,(int(a)+int(b))//2) for n,a,b,_ in J];renwu([f for _,f in K]);I=pic_([f'{P}/dz/{n}_{f:04d}.png' for n,f in K])
    for o,(n,f) in zip(I,K): cv2.putText(o,f'{n} {f/FPS:.2f}s',(12,34),0,.9,(30,30,120),2)
    while len(I)%5: I.append(np.full_like(I[0],150))
    cv2.imwrite('ding.jpg',cv2.resize(np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]),None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA),[1,90]);print('ding.jpg，共',len(K),'个角色')
def dou(m=8): # 只画黑底、少打光线，量头部有没有来回跳
    import cv2,numpy as np,collections
    J=renwu([]);R=[(n,max(int(a),(int(a)+int(b)-m)//2),int(b)) for n,a,b,_ in J];r=P+'/.rw';env={**os.environ,'PROJ':r,'HEI':'1','SHIKE':','.join(map(str,sorted({f for n,a,b in R for f in range(a,min(b+1,a+m))})))}
    H=['sh',P+'/yq/motor/historia.sh','segmento',r,'0'];run(H+['0',r+'/k.mp4','--limpo'],env=env,capture_output=True);L=[l.split() for l in open(r+'/_obra/lista.txt')];N=max(int(l[0]) for l in L)+1;print(f'要画 {N} 张，约 {N*6//60+1} 分钟',flush=True)
    shutil.rmtree(r+'/_obra/seg',ignore_errors=True);run(H+[str(N),r+'/k.mp4','--limpo','--raios','1'],env=env,capture_output=True);G=collections.defaultdict(dict);bad=0
    for k,i,w,f in L:
        cx=int(round(960+(-.6,.6,-1.8,1.8)[int(i)]*390));q=cv2.imread(f'{r}/_obra/seg/K{int(k):04d}/q{int(k):04d}.jpg',0)
        if q is not None: G[w][int(f)]=q[:,max(0,cx-234):cx+234]
    for n,a,b in R:
        I=[G[n][f] for f in range(a,min(b+1,a+m)) if f in G[n]]
        if len(I)<5: print(f'{n}：帧太少，没量');continue
        y=int(np.argmax(I[0].max(1)>60));o=[]
        for p,q in zip(I,I[1:]):
            k=cv2.goodFeaturesToTrack(p[y:y+330],80,.02,5);w,s,_=cv2.calcOpticalFlowPyrLK(p[y:y+330],q[y:y+330],k,None,winSize=(21,21));o.append(np.median((w-k)[s[:,0]==1].reshape(-1,2),0))
        o=np.array(o);d=np.diff(o,axis=0);zf=[(np.sign(d[1:,i])*np.sign(d[:-1,i])<0).mean() for i in(0,1)];e=np.sqrt((d**2).mean(0));x=any(v>1.2 and z>.5 for v,z in zip(e,zf));bad+=x
        print(f'{"✗" if x else "✓"} {n}：头部来回跳 {e.max():.2f} 像素'+('，在抖，查动作里有没有太快的 sin 或 mola' if x else ''))
    print('有人在抖，先改' if bad else '都稳');return not bad
def he(v,o):
    import cv2,numpy as np
    run(['ffmpeg','-v','error','-y','-i',v,'-i','yin.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{total():.3f}','-movflags','+faststart',o]).returncode and die('没合成')
    c=cv2.VideoCapture(o);p=None;D=[];L=[]
    while 1:
        ok,f=c.read()
        if not ok: break
        g=cv2.cvtColor(cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float);L.append(g.mean());D.append(0 if p is None else abs(g-p).mean());p=g
    L=np.array(L);cut={int(np.ceil(b['end']*FPS-1e-6)) for b in json.load(open('beats.json'))['shots']};print('帧数',len(L),'对' if len(L)==nf() else f'不对，应该 {nf()}');bk=[i for i,l in enumerate(L) if l<6 and i<len(L)-8];bk and print('✗ 黑帧',bk[:9])
    j=[i for i,d in enumerate(D) if d>38 and i>10 and not any(abs(i-k)<=1 for k in cut)];j and print('· 不在切镜处的大跳，放大看一眼：第',[round(i/FPS,2) for i in j[:9]],'秒')
    s=L-np.convolve(np.pad(L,12,'edge'),np.ones(25)/25,'valid');z=[i for i in range(12,len(L)-12) if np.ptp(s[i-6:i+7])>.16*L[i] and (np.diff(np.sign(np.diff(s[i-10:i+11])))!=0).sum()>=4 and not any(abs(i-k)<=12 for k in cut)];z and print('· 明暗闪得厉害：第',f'{z[0]/FPS:.1f} 到 {z[-1]/FPS:.1f} 秒');print(o)
def peiyin(d):
    L=[l.strip() for l in open('pangbai.txt',encoding='utf8') if l.strip() and not l.startswith('【')];q=json.load(open('peiyin.json')) if os.path.exists('peiyin.json') else {};k=q.get('voice_id') or die('先在 peiyin.json 里写 voice_id');n=q.get('名','xiang')
    json.dump({n:k},open(d+'/breeze/voices-xx.json','w'));json.dump(dict(mode='lines',saved='breeze/voices-xx.json',pick={n:''},desc={n:''},lines=[[f'{i+1:03d}',n,l,q.get('语气','讲故事的旁白，像跟朋友讲一件离谱的事，自然，语速中等偏快，普通话标准，每个字咬清楚，不吞字。')+q.get('逐句',{}).get(l,''),1.5,q.get('遍',2)] for i,l in enumerate(L)]),open(d+'/breeze/job.json','w'),ensure_ascii=False);print(len(L),'句，写进',d+'/breeze/job.json。提交前先把 breeze-out 分支上一批声音备份；推上去就会花配音额度')
def yun(d,n):
    t=f'{d}/render/{n}';shutil.rmtree(t,ignore_errors=True);shutil.copytree(P,t,ignore=shutil.ignore_patterns('dz','.rw','vo','sounds','__pycache__','*.so','*.wav','*.mp4','*.jpg','*.png','pangbai.txt','peiyin.json','.git'))
    N=nf();c={0,N}|{min(N,int(-(-b['end']*FPS//1))) for b in json.load(open('beats.json'))['shots']}
    if len(c)>19: c={0,N}
    while len(c)<19 and len(c)<=N:
        s=sorted(c);a,b=max(zip(s,s[1:]),key=lambda q:q[1]-q[0])
        if b-a<2: break
        c.add((a+b)//2)
    json.dump({'name':n,'dir':'render/'+n,'cmd':'python3 xx.py duan {a} {b} {o}','from':0,'to':N,'parts':18,'cuts':sorted(c),'clean':False,'env':{'SPP':'16','BGS':'1'}},open(d+'/render/job.json','w'),ensure_ascii=False)
    print(f'{t} 和 render/job.json 写好了，{N} 帧分 {len(c)-1} 段。没问题就在 {d} 里：git add render/{n} render/job.json，提交并推到 render 分支')
def qu(d,o):
    r=run(['bash','render/get.sh',os.path.abspath(o)],cwd=d,env={**os.environ,'WAIT':os.environ.get('WAIT','540')}).returncode;e=run('git ls-tree --name-only origin/render-out | grep err$',shell=True,cwd=d,capture_output=True,text=True).stdout.split()
    if r==2: print('还没好，再跑一次');return
    for x in e: print('✗ 缺段',x);print(run(f'git show origin/render-out:{x} | tail -5',shell=True,cwd=d,capture_output=True,text=True).stdout)
    r or e or print('段都齐')
if __name__=='__main__':
    a=sys.argv[1:] or die(__doc__);c,a=a[0],a[1:]
    if c=='xin': xin(a[0]);sys.exit()
    os.path.isdir('yq') or die('到片子目录里跑')
    if c=='huan': sys.exit(0 if huan() else 1)
    elif c=='ding': ding()
    elif c=='cha': sys.exit(0 if cha() else 1)
    elif c=='tu': f=int(round(float(a[0])*FPS));renwu([f]);sys.exit(cj('tu',os.path.abspath(a[1]),a[0],SPP=os.environ.get('SPP','12'),BGS=os.environ.get('BGS','.75')))
    elif c=='kan':
        s,e,g=map(float,a[:3]);T=[];t=s
        while t<min(e,total()-1/FPS)+1e-6: T.append(round(round(t*FPS)/FPS,3));t+=g
        renwu([int(round(t*FPS)) for t in T],2);sys.exit(cj('kan',os.path.abspath(a[3]),','.join(map(str,T)),SPP=os.environ.get('SPP','3'),BGS=os.environ.get('BGS','.4')))
    elif c=='duan': f,b=int(a[0]),int(a[1]);renwu(range(max(0,f-2),b));sys.exit(cj('duan',f,b,os.path.abspath(a[2])))
    elif c=='dou': sys.exit(0 if dou() else 1)
    elif c=='yin': run([sys.executable,'yin.py']).returncode and die('声音没做成')
    elif c=='he': he(*a[:2])
    elif c=='peiyin': peiyin(a[0])
    elif c=='yun': yun(*a[:2])
    elif c=='qu': qu(*a[:2])
    else: die(__doc__)
