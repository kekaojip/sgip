# -*- coding: utf-8 -*-
"""查动作：把镜头表里每个新骨架人物从头到尾数一遍，列出要看的地方。chaan.py 查动作 目录"""
import sys,os
sys.path.insert(0,'.');exec(compile(open('pian.py',encoding='utf-8').read().split("if __name__=='__main__'")[0],'pian.py','exec'),globals())
import guge as _g
def runs(b,n): # 连着 n 帧以上才算
    o=[];s=None
    for i,v in enumerate(list(b)+[0]):
        if v and s is None:s=i
        if not v and s is not None:
            if i-s>=n:o.append((s,i))
            s=None
    return o
bad=[];R=_g.ALL;tm=lambda a,i:round(a.t0+.4+(i-.4*_g.FPS)/_g.FPS,2)
for a in R:
    a.B or a.build();n=a.n;q=np.array([[a.J[i]['Hc'],a.J[i]['arms'][0][3],a.J[i]['arms'][1][3],(a.J[i]['M']+a.J[i]['H'])*.5] for i in range(n)]);nm=a.who
    sl=[max(_g.tam(a.fp[i][j][0][:2]-a.fp[i-1][j][0][:2]) if a.fp[i][j][3] and a.fp[i-1][j][3] and a.alt[i]<1.5 and a.alt[i-1]<1.5 and a.fp[i][j][2]<=1 and a.fp[i-1][j][2]<=1 else 0 for j in(0,1)) for i in range(1,n)]
    for s,e in runs(np.array(sl)>.6,1):bad.append(f'{nm} {tm(a,s)} 秒 脚滑')
    ln=[max(abs(_g.tam(l[1]-l[2])-29)+abs(_g.tam(l[2]-l[3])-29) for l in a.J[i]['legs']) for i in range(n)]
    for s,e in runs(np.array(ln)>3,2):bad.append(f'{nm} {tm(a,s)} 秒 腿够不着地，被拉开了')
    for j,k in((1,'左'),(2,'右')):
        d=q[:,j]-q[:,0];face=(np.hypot(d[:,0],d[:,2]+8)<27)&(d[:,1]<0)
        for s,e in runs(face,int(.24*_g.FPS)):bad.append(f'{nm} {tm(a,s)} 到 {tm(a,e)} 秒 {k}手挡脸')
    v=q[:,1:3]-q[:,3:4]
    ins=[max((1-np.hypot((v[i,j]@a.J[i]['Sc'])/18,(v[i,j]@a.J[i]['Fc'])/12)) if abs(v[i,j,2])<14 else 0 for j in(0,1)) for i in range(n)]
    for s,e in runs(np.array(ins)>.25,3):bad.append(f'{nm} {tm(a,s)} 秒 手进身子')
full=0;arm=[]
for s in SH: # 这个镜头里有没有人整个身子在动
    m=0
    for a in R:
        if a.t0<s['t1']-.3 and a.t1>s['t0']+.5:
            i,j=a.ix(s['t0']),a.ix(s['t1'])
            if j-i>5:h=np.array([np.r_[a.J[k]['H'],a.J[k]['N']] for k in range(i,j,3)]);m=max(m,np.ptp(h,0).max())
    full+=m>=10
    if m<10:arm.append(IDS[s['b']])
print(f'新骨架人物 {len(R)} 个；{len(SH)} 个镜头里 {full} 个有人在做全身动作')
if arm:print(f'没有全身动作的镜头 {len(arm)} 个（不能超过四分之一，纯物件和空镜除外）：',' '.join(arm))
print('要看的：\n'+'\n'.join(bad) if bad else '没有毛病')
