#!/usr/bin/env python3
"""用 Bob 算火车撞路障：写 zhuang.pipe → bob 出动画 GLB → 抽成 zhuang.js（每件东西每帧的位置和转角）。
坐标按 three.js 写（y 朝上，火车往 +z 开），送进 Bob 时换成 z 朝上。用法：wuli.py bob路径 输出.js"""
import json,math,random,struct,subprocess,sys
import numpy as np
from scipy.spatial.transform import Rotation as R
BOB,OUT=sys.argv[1:3];FPS=120;N=360;V=13.0;GAP=.25   # 第 0 帧车头离路障 GAP 米
C=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)          # three → bob
rnd=random.Random(5);I=[]
def add(k,size,pos,rot=(0,0,0),den=500):I.append(dict(k=k,s=size,p=list(pos),r=R.from_euler('YXZ',rot),d=den))
F=.125
# 前排油桶，靠火车那边是 -z
for x in(-1.28,-.66,.02,.68,1.3):add('tong',(.29,.86),(x,F+.43,-.35+rnd.uniform(-.05,.05)),(rnd.uniform(0,6),0,0),150)
add('tong',(.29,.86),(.35,F+.86+.43+.005,-.33),(1,0,0),150)
# 木箱：四根角柱加一圈木条，都是散的
def xiang(x,y,z,w,yaw):
    q=R.from_euler('YXZ',(yaw,0,0));o=np.array([x,y,z]);h=w*.8;sl=h/3-.012
    def P(s,p,ry=0):I.append(dict(k='ban',s=s,p=list(o+q.apply(p)),r=q*R.from_euler('YXZ',(ry,0,0)),d=420))
    for i in range(3):
        yy=.03+sl/2+i*(h/3)
        for s in(-1,1):P((w,sl,.022),(0,yy,s*w/2));P((w-.06,sl,.022),(s*(w/2-.02),yy,0),math.pi/2)
    for i in range(3):P((w/3-.012,.024,w+.02),((i-1)*w/3,h+.045,0))
    for i in range(5):                                                   # 箱里的罐头
        a=i*1.257;add('guan',(.045,.1),o+q.apply([.15*math.cos(a),.055,.15*math.sin(a)]),(a,0,0),900)
xiang(-.95,F,.42,.62,.08);xiang(-.22,F,.45,.62,-.06);xiang(.55,F,.43,.66,.05);xiang(1.25,F,.42,.58,-.1)
xiang(-.6,F+.57,.42,.6,.14);xiang(.25,F+.6,.44,.6,-.1);xiang(.98,F+.6,.42,.52,.1)
# 轮胎、麻袋、横木
for x,z,n in((-1.85,.1,4),(1.85,.05,3)):
    for i in range(n):add('tai',(.36,),(x+rnd.uniform(-.03,.03),F+.1+i*.204,z+rnd.uniform(-.03,.03)),(rnd.uniform(0,6),0,0),350)
for x,y,z in((-.98,.87,-.33),(-.3,.87,-.36),(1.0,.87,-.34),(-.5,0,1.05),(.3,0,1.08),(-1.3,0,1.0)):add('dai',(.4,.3,.34),(x,F+y+.155,z),(rnd.uniform(-.3,.3),0,0),700)
for i,(x,y,z,ry,l) in enumerate(((0,1.2,.44,.05,2.9),(-.1,1.27,.62,-.07,2.6),(.1,1.27,.27,.09,2.4))):add('mu',(l,.06,.16),(x,F+y,z),(ry,0,0),550)
L=['render(frames=%d,fps=%d,size=(640,360),spp=8)'%(N,FPS)]
names=[]
for i,o in enumerate(I):
    n='p%03d'%i;names.append(n);k,s=o['k'],o['s']
    sh={'tong':lambda:f'cyl({s[0]},{s[1]},segs=20)','guan':lambda:f'cyl({s[0]},{s[1]},segs=10)','tai':lambda:f'cyl({s[0]},.2,segs=18)|bevel(rim,.05)'}.get(k,lambda:f'box({s[0]},{s[2]},{s[1]})')()
    M=C@o['r'].as_matrix()@C.T;p=C@np.array(o['p']);e=R.from_matrix(M).as_euler('xyz',degrees=True)
    L.append(f'{n} = {sh} | rot({e[0]:.5f},{e[1]:.5f},{e[2]:.5f}) | move({p[0]:.5f},{p[1]:.5f},{p[2]:.5f})')
# 地：道口水泥板、两边路基坡、铁轨
L+=['di0 = box(3.5,80,.3,at=(0,0,-.19))','dk = box(12,3.4,.4,at=(0,0,-.08))']
for s in(-1,1):L.append(f'po{(s+1)//2} = box(9,80,.3) | rot(0,{s*6},0) | move({s*6.15},0,-.66)')
for s in(-1,1):L.append(f'gui{(s+1)//2} = box(.07,80,.17,at=({s*.72},0,.04))')
# 车头：三角排障器 + 底盘 + 机罩 + 驾驶室；车尖在 three z=0
z0=-.35-.29-.05-GAP
mv=f'| move(0,{-z0:.4f}-{V}*t,.13)'
L+=[f'che0 = extrude2d([(0,-.24),(1.38,.1),(1.38,1.2),(-1.38,1.2),(-1.38,.1)],h=.94) | move(0,0,.14) {mv}',
    f'che1 = box(2.8,34,.5,at=(0,17.3,1.2)) {mv}',f'che2 = box(1.75,3,1.35,at=(0,2.1,2.0)) {mv}',f'che3 = box(2.6,30,2.15,at=(0,17.3,2.42)) {mv}','push([che0,che1,che2,che3])']
for d in sorted({o['d'] for o in I}):L.append('drop([%s],density=%d,bounce=.28,friction=.55)'%(','.join(f'"{n}"' for n,o in zip(names,I) if o['d']==d),d))
L.append('camera((7,-7,3),(0,0,1),fov=45)')
open('zhuang.pipe','w').write('\n'.join(L)+'\n')
r=subprocess.run([BOB,'eval','--scene','--out','zhuang.glb','zhuang.pipe'],capture_output=True,text=True);print((r.stdout+r.stderr)[:1800],r.returncode)
if r.returncode:sys.exit(1)
b=open('zhuang.glb','rb').read();jl=struct.unpack('<I',b[12:16])[0];g=json.loads(b[20:20+jl]);B=b[28+jl:]
def acc(i):
    a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];c={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];assert a['componentType']==5126,a
    return np.frombuffer(B,np.float32,a['count']*c,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(a['count'],c)
an=g['animations'][0];T=np.arange(N)/FPS;ch={}
for c in an['channels']:
    s=an['samplers'][c['sampler']];ch.setdefault(c['target']['node'],{})[c['target']['path']]=(acc(s['input'])[:,0],acc(s['output']))
D={'fps':FPS,'n':N,'v':V,'z0':z0,'w':[]}
from scipy.spatial.transform import Slerp
for i,n in enumerate(names):
    k=next(j for j,x in enumerate(g['nodes']) if x.get('name')==n);nd=g['nodes'][k];c=ch.get(k,{})
    def tr(t):
        x,y=c['translation'] if 'translation' in c else (np.array([0.,9]),np.array([nd.get('translation',[0,0,0])]*2));return np.stack([np.interp(t,x,y[:,j]) for j in range(3)],1)
    def rq(t):
        x,y=c['rotation'] if 'rotation' in c else (np.array([0.,9]),np.array([nd.get('rotation',[0,0,0,1])]*2));return Slerp(x,R.from_quat(y))(np.clip(t,x[0],x[-1])) if len(x)>1 else R.from_quat(np.repeat(y,len(t),0))
    t,q=tr(T),rq(T);dq=q*q[0].inv();o=I[i];pos=dq.apply(np.array(o['p'])-t[0])+t;rot=dq*o['r'];Q=rot.as_quat()
    for j in range(1,N):
        if (Q[j]*Q[j-1]).sum()<0:Q[j]*=-1
    D['w'].append({'k':o['k'],'s':o['s'],'m':np.concatenate([pos,Q],1).round(4).ravel().tolist()})
open(OUT,'w').write('export default '+json.dumps(D,separators=(',',':'))+';\n')
P=np.array([w['m'] for w in D['w']]).reshape(len(I),N,7);print(len(I),'件；末帧 x',P[:,-1,0].min(),P[:,-1,0].max(),'z',P[:,-1,2].min(),P[:,-1,2].max(),'最高',P[:,:,1].max(),'最低',P[:,:,1].min(),'没动',(np.linalg.norm(P[:,-1,:3]-P[:,0,:3],axis=1)<.05).sum(),'最快',np.linalg.norm(np.diff(P[:,:,:3],axis=1),axis=2).max()*FPS)
