# 把整段动作导出来：几何只存一份，每帧只存位置。python3 daoquan.py 片子目录 起帧 止帧 dong [步]
import re,sys,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'daochu.py')).read()
D_,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];st=int(sys.argv[5]) if len(sys.argv)>5 else 1
src=src[:src.index("    for t in [float(x)")]+f'''    os.makedirs({o!r},exist_ok=True)
    for f in range({a},{b},{st}):
        r=g.evaluate("""(q=>{{const[t,first]=q;{{const s=st.shot(t);st.film.update(t,s,st);st.aim&&st.aim(s,t)}};const F=a=>{{const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}};const o=[];const P=window.__people[0];for(const k in P.m){{const m=P.m[k];const g=first&&/^(fb|fx|fm|glass|pin|cap|eyes)$/.test(k)?(m.geometry.index?m.geometry.toNonIndexed():m.geometry):null;if(!m.count&&!g)continue;o.push({{k,n:m.count,p:g?F(new Float32Array(g.attributes.position.array)):null,nn:g?F(new Float32Array(g.attributes.normal.array)):null,m:F(new Float32Array(m.instanceMatrix.array.slice(0,m.count*16))),c:m.instanceColor?F(new Float32Array(m.instanceColor.array.slice(0,m.count*3))):null,col:m.material.color.toArray()}})}}return[o,window.__props||null]}})""",[f/24,f=={a}])
        dec=lambda s:np.frombuffer(base64.b64decode(s),np.float32);d={{}};G={{}}
        for q in r[0]:
            if q['p']:G[q['k']+'.p']=dec(q['p']).reshape(-1,3);G[q['k']+'.n']=dec(q['nn']).reshape(-1,3)
            if q['n']:d[q['k']+'.m']=dec(q['m']).reshape(-1,4,4).transpose(0,2,1)[:,:3].astype(np.float32);d[q['k']+'.c']=((dec(q['c']).reshape(-1,3) if q['c'] else np.ones((q['n'],3)))*np.array(q['col'])).astype(np.float16)
        if G:np.savez_compressed({o!r}+'/geo.npz',**G)
        np.savez_compressed({o!r}+f'/f{{f:03d}}.npz',props=json.dumps(r[1]),**d)
    print('导出',{a},{b},[e for e in err][:3]);b.close()
'''
src=src.replace('sub={sub}&scale={A.scale}','sub=1&scale=.1');src=src.replace("err=[];g.on('pageerror'","err=[];g.on('console',lambda m:print(m.text[:600]) if m.text.startswith('CATCH') else None);g.on('pageerror'")
sys.argv=['x',D_];src=src.replace('__file__',repr(os.path.join(os.path.dirname(os.path.abspath(__file__)),'daochu.py'))) if 0 else src;exec(compile(src,os.path.join(os.path.dirname(os.path.abspath(__file__)),'daochu.py'),'exec'))
