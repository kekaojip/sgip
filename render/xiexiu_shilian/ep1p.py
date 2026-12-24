# -*- coding: utf-8 -*-
"""第 1 集旁白版时间表：镜头长短跟着他的录音走。A 是录音里的秒，片子里广告、手机没电、风油精冷场这三处要多停，录音就从那个停顿剪开。
W 里 [(新秒,旧秒)…]：镜头里的动作还是照旧稿的秒数写，这里把它们挪到旁白说到的那一刻。python3 ep1p.py 写进 pian.json"""
import json,numpy as np
CUT,AD=66.82,14.1; CUT2=90.83; CUTS=[(CUT,AD),(72.80,2.1),(CUT2,1.2)] # 录音第几秒，多停几秒
film=lambda a:a+sum(d for q,d in CUTS if a>=q) # 录音秒 → 片子秒
S=[('ting',0,[(0,0),(1.95,1.05),(3.9,2.7)]),('jie1',3.9,None),('gou',6.05,None),('xun',7.9,[(0,0),(1.45,2.3)]),('lian',9.35,None),('kua',11.55,None),('diban',15.0,None),('diao',16.25,None),
('tian',17.45,[(0,0),(.7,.7),(2.72,.79),(2.73,.8),(3.7,1.77)]),('ren',21.15,[(0,0),(1.85,2.4)]),('dui',23.0,[(0,0),(2.1,2.9)]),
('shi',25.1,None),('fei',27.65,[(0,0),(.55,.62),(1.15,.75),(2.9,1.9),(3.4,2.5)]),('ka',31.05,None),('sheifang',37.85,[(0,0),(1.1,.95),(1.9,1.9)]),
('huzi',39.75,[(0,0),(.7,1.0),(1.0,1.75),(1.85,2.95)]),('he',41.6,[(0,0),(.6,.55),(1.85,2.1),(2.75,2.95),(3.9,4.1)]),
('ri1',45.5,[(0,0),(1.7,2.38)]),('ri2',47.2,[(0,0),(2.15,2.38)]),('ri3',49.35,[(0,0),(1.6,.88),(3.1,1.15),(3.45,1.36),(4.1,2.0),(4.45,2.5)]),
('nian',53.8,[(0,0),(.25,.42),(1.33,2.46),(1.4,2.55)]),('sannian',55.2,None),('hou',57.95,None),('jian',60.3,None),
('bai',62.6,[(0,0),(1.3,.7),(2.1,1.6)]),('tan',64.7,[(0,0),(1.4,1.58),(2.12,2.28)]),('ad',None,None),
('dao',66.82,[(0,0),(.9,.7),(1.75,1.35),(2.38,2.0)]),('zaikan',69.2,[(0,0),(2.0,1.7),(2.45,2.15),(3.6,3.4)]),('mei',72.79999,None),
('jiao',72.95,[(0,0),(1.4,1.55),(1.95,1.75),(2.7,1.95),(3.5,2.4),(4.1,3.0),(5.85,4.55)]),('yuanli',78.8,[(0,0),(.3,.35),(1.0,1.25),(1.75,2.15),(2.75,3.5),(4.1,5.0)]),
('tai',82.9,None),('biao',88.95,None),('ban',CUT2,[(0,0),(.4,.55),(1.3,2.0)]),('tishen',91.0,[(0,0),(.7,.4),(.8,.46),(4.35,2.0),(4.75,2.4)]),
('rou',95.75,[(0,0),(1.6,.33),(1.75,.42),(2.2,1.2),(2.45,1.95),(3.0,2.5)]),('dian',98.75,[(0,0),(1.2,.34),(1.21,.35),(3.7,2.84)]),
('huan',102.45,[(0,0),(2.3,1.9),(3.65,2.4),(3.85,2.6),(4.85,3.6)]),('gui',107.3,None),('zai',113.35,[(0,0),(.5,.5),(1.6,1.75),(2.4,2.55)]),
('luo',115.75,None),('di',117.85,None),('chong',119.45,None),('xiao',122.55,None)]
END=122.55+3.4
T0={};DUR={};W={}
for i,(n,a,w) in enumerate(S): T0[n]=round(film(a) if a is not None else CUT,3); W[n]=w
T0['ad']=CUT; T0['ban']=round(film(CUT2-.01),3) # 冷场算在「……」这一镜里
_n=[s[0] for s in S]; TOTAL=round(film(END),3)
q=lambda t:round(round(t*25)/25,3) # 切在整帧上
T0={k:q(v) for k,v in T0.items()}; TOTAL=q(TOTAL)
for a,b in zip(_n,_n[1:]+[None]): DUR[a]=round((T0[b] if b else TOTAL)-T0[a],3)
L=[(n,DUR[n],[]) for n in _n]; I={n:i for i,n in enumerate(_n)}
def new2old(n,u):
    w=W.get(n)
    if not w: return u
    if u>=w[-1][0]: return w[-1][1]+(u-w[-1][0])
    return float(np.interp(u,*zip(*w))) if u>0 else u
def old2new(n,u):
    w=W.get(n)
    if not w: return u
    if u>=w[-1][1]: return w[-1][0]+(u-w[-1][1])
    return float(np.interp(u,[p[1] for p in w],[p[0] for p in w])) if u>0 else u
at=lambda n,u=0.:T0[n]+old2new(n,u)
if __name__=='__main__':
    d=json.load(open('pian.json')); d['b_ep1p.json']={'shots':[{'end':round(T0[n]+DUR[n],3),'line':n} for n in _n]}; d['s_ep1p.json']={'cues':[]}
    open('pian.json','w').write('{\n'+',\n'.join(json.dumps(k)+': '+json.dumps(v,ensure_ascii=False) for k,v in d.items())+'\n}\n')
    print(TOTAL,round(TOTAL*25)); [print(n,T0[n],DUR[n]) for n in _n]
