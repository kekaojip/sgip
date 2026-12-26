# -*- coding: utf-8 -*-
"""第二版音效：第一版写好的动作音按 seg_v2.json 换算到新时间，新镜头的另写"""
import json,sys,numpy as np
src=open('sfx_hz.py',encoding='utf-8').read(); head,rest=src.split('# ---- 动作 ----'); acts,tail=rest.split('# 开头结尾收一下')
G={}; exec(head.replace("b_hz.json","b_v2.json").replace("    k=int((B[i]+t)*S); x=","    k=int((B[i]+t)*S)\n    if k>=N-8: return\n    x="),G)
Q=json.load(open('seg_v2.json')); SEG={int(k):v for k,v in Q['seg'].items()}; DAY={int(k):v for k,v in Q['day'].items()}; _put=G['put']; ON=[0]
def conv(i,t): # 老时间 → 新时间；不在用到的那段里就不响
    for a,b,w in SEG[i]:
        if not w: continue
        x,y=zip(*w); f=lambda n:float(np.interp(n,x,y))
        if f(a)-.02<=t<=f(b)+.02 and f(b)>f(a): n=np.linspace(a,b,400); return float(n[np.argmin(np.abs(np.interp(n,x,y)-t))])
def put(x,i,t,g):
    if ON[0]:
        t=conv(i,t)
        if t is None: return
    _put(x,i,t,g)
G['put']=put; G['gun']=lambda *a,**k:None
ON[0]=1; exec(acts,G); ON[0]=0
s,steps,whoosh,dong,tick,ding,thunder,clang,shh,bed,wind,noise=[G[k] for k in('s','steps','whoosh','dong','tick','ding','thunder','clang','shh','bed','wind','noise')]
for i,d in DAY.items():
    if d[1]>d[0]: [tick(i,d[2]+d[3]*(k+1),620*2**(k/9),.13) for k in range(d[1]-d[0])]
def crowd(i,a,b,g=.05,n=7): [steps(i,a+.05*q,b,'dirt',g,.24+.017*q) for q in range(n)]
# 新镜头
[ding(0,3.75+.09*k,1180+40*k,.05) for k in range(8)]; s('cloth_1',0,1.4,.08)
whoosh(3,3.42,.35,.28); s('cloth_3',3,3.5,.22); dong(3,3.48,.22,95)
whoosh(5,3.9,.4,.2)
[(whoosh(6,4.8+.19*q,.28,.09),s('coins_%d'%(1+q%4),6,4.9+.19*q,.18)) for q in range(11)]
[s('metal_light_%d'%(1+q%3),8,2.35+.17*q,.2) for q in range(12)]
steps(9,0,3.2,'dirt',.15,.17); [s('plank_%d'%(1+q%2),9,.3+.5*q,.13) for q in range(6)]; [s('metal_light_2',9,.5+.62*q,.07) for q in range(4)]
[(dong(10,h,.5,62),s('rock_%d'%(1+q%2),10,h+.03,.4),s('metal_heavy_1',10,h+.02,.22)) for q,h in enumerate((1.95,2.55,3.05))]; dong(10,3.42,.6,56); s('rock_1',10,3.42,.5)
crowd(11,1.8,4.3,.06); [s('cloth_%d'%(1+q%4),11,1.9+.55*q,.18) for q in range(5)]; [s('leather_1',11,2.1+1.1*q,.2) for q in range(2)]
steps(12,1.3,3.2,'dirt',.11); s('bowl_1',12,3.3,.14)
s('cloth_2',15,5.4,.16); [s('plank_1',15,6.0+.75*q,.06) for q in range(4)]; [s('creak_1',15,5.9+1.5*q,.07) for q in range(2)]
whoosh(16,3.5,.8,.25); [s('draw_knife_%d'%(1+q%3),16,3.5+.17*q,.26) for q in range(5)]; dong(16,5.28,.42); clang(16,5.28,.3)
[clang(17,.12+.21*n,.12,n) for n in range(14)]; [s('soft_drop_1',17,.4+.7*q,.12) for q in range(4)]
whoosh(18,.0,1.4,.26,90); whoosh(18,1.2,1.5,.24,110); whoosh(18,2.5,1.3,.24,80); [shh(18,.3+.4*q,.06) for q in range(8)]
[whoosh(19,3.2+.3*q,.8,.07,100) for q in range(6)]; dong(20,3.12,.3,90)
crowd(21,2.85,7.2,.10,10); dong(21,2.86,.35,60); crowd(22,1.25,3.5,.05,8)
[thunder(25,h,g,1.8) for h,g in((2.76,.75),(3.5,.55),(4.15,.5))]
ding(29,1.42,760,.16)
for a,b in((1,1),): pass
exec(tail.split("print(")[0].replace("'snd_hz.wav'","'snd_v2.wav'").replace('out=np.tanh','out=np.tanh'),G)
