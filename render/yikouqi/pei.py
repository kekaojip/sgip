# -*- coding: utf-8 -*-
"""整集音效：真录音，只配看得见的动作，不配人声、锣鼓、嗡嗡声。python3 pei.py → pei.wav（48k，按 zong.py 剪辑表排时间）"""
import realsfx,zong,sys,glob,subprocess,numpy as np
from realsfx import SR
OUT=realsfx.Track(zong.SEC); LOG=[]; EDL={e[0]:e for e in zong.EDL}
class T0:
    def __init__(s,*a): s.E=[]; T0.last=s
    def put(s,n,t,g=1.,r=1.): s.E.append((n,t,g,r))
    def steps(s,n,a,b,gap=.33,g=.5): [s.put(n,a+.05+i*gap,g) for i in range(int((b-a)/gap))]
    def save(s,*a): pass
def run(src):
    src=src.replace('from realsfx import Track,SR','from realsfx import SR').replace('from realsfx import Track','').replace('def hum(','def hum(*a,**k): pass\ndef _hum(')
    # sfx_wd / sfx_ds 自己会读 sfx_d2.py 开头，那里的 Track 和 hum 也要换掉
    src=src.replace('exec(src)',"exec(src.replace('from realsfx import Track,SR','from realsfx import SR').replace('def hum(','def hum(*a,**k): pass\\ndef _hum('))")
    exec(src,dict(__name__='x',Track=T0)); return T0.last.E
def put(nm,n,t,g,r=1.): # t 是这场所在模块里的秒；一场拆成两段（名字后面加 b）的，自己找落在哪段
    for e in zong.EDL:
        if e[0].rstrip('b')==nm and (e[2]-.02 if not e[0].endswith('b') else e[2])<=t<e[3]: q=zong.ST[e[0]]+(t-e[2])/e[4]; OUT.put(n,max(0,q),g,r); LOG.append((q,nm,n if isinstance(n,str) else '合成')); return
def old(E,nm,off=0.,skip=None):
    for n,t,g,r in E:
        if not(skip and isinstance(n,str) and skip(n,t+off)): put(nm,n,t+off,g,r)
A=run(open('sfx_d1.py').read()); B=run(open('sfx_d2.py').read().split('r=lambda f')[0]); W=run(open('sfx_wd.py').read()); D=run(open('sfx_ds.py').read())
for nm in ('门口','车上','点名'): old(A,nm)
old([q for q in A if q[1]<36.3],'练功')
for nm in ('滴液','认出张铁','绿光团'): old(B,nm,.8)
old(W,'喂毒'); old([q for q in D if not(27.7<q[1]<27.95)],'夺舍')
# 新动作另外补
P=lambda nm:(lambda n,t,g,r=1.: put(nm,n,t,g,r))
def st(p,n,a,b,gap,g): [p(n,a+.05+i*gap,g) for i in range(int((b-a)/gap))]
p=P('门口'); st(p,'脚步_泥地',6.8,7.4,.17,.22); p('身体倒地',7.60,.42,1.25); p('衣服摩擦',7.75,.25,1.3)
p=P('练功'); p('布料',36.3,.3); p('软东西落地',36.36,.25)
p=P('大草'); z=29.3; st(p,'脚步_泥地',z,z+1.9,.33,.26); p('脚步_泥地',z+2.09,.2); p('布料',z+2.1,.35); p('脚步_泥地',z+2.5,.42); p('身体倒地',z+2.86,.55); p('衣服摩擦',z+2.95,.3); p('布料',z+3.6,.2); p('瓷碗',z+4.35,.10,1.3); [p('脚步_泥地',z+5.15+i*.42,.36) for i in range(5)]; [p('布料',z+4.92+i*.42,.16,1.2) for i in range(5)]
p=P('练剑'); z=10.9
for t,r in ((.70,.85),(2.75,1.),(3.35,1.05),(4.15,.85)): p('挥动',z+t-.05,.62,r); p('布料',z+t-.35,.2)
p('脚步_草地',z+.78,.4); p('脚步_草地',z+.98,.35); p('身体倒地',z+1.22,.6); p('衣服摩擦',z+1.35,.3); p('布料',z+2.0,.25); p('脚步_草地',z+2.78,.38); p('脚步_草地',z+3.38,.38); p('布料',z+3.86,.3); p('脚步_草地',z+4.18,.5); p('纸',z+4.26,.35,1.3); [p('拳打中_轻',z+4.69+i*.18,.14,1.6) for i in range(5)]
# ---- 照动画补的八场（dh.py）
p=P('马车'); [p('脚步_石板',.1+i*.31,.22,.72 if i%2 else .80) for i in range(18)]; [p('木头_中',.1+i*.62,.10,1.3) for i in range(9)]; p('木头吱呀',.3,.22); p('木头吱呀',3.6,.2); p('布料',.45,.25); p('布料',1.15,.28); p('软东西落地',1.36,.12,1.3); p('布料',1.65,.2); p('木头_中',2.32,.65,.8); p('石头砸',2.32,.35,.9); p('挥动',2.40,.22,1.4); p('拳打中_轻',3.04,.30,1.4); p('布料',3.35,.25); [p('布料',4.1+i*.24,.12,1.3) for i in range(5)]
p=P('爬崖'); z=5.6; [p('布料',z+.2+i*.75,.24,.8) for i in range(5)]; [p('石头砸',z+.6+i*1.1,.07,1.5) for i in range(3)]; p('挥动',z+2.65,.35,1.1); p('石头砸',z+3.45,.60,1.0); p('布料',z+3.5,.45,.7); p('软东西落地',z+3.85,.6,.9); p('拳打中_轻',z+3.85,.35,.9); p('石头砸',z+4.3,.14,1.6); p('石头砸',z+4.75,.08,1.9); [p('布料',z+4.95+i*.62,.30,.75) for i in range(6)]; [p('石头砸',z+5.4+i*1.2,.07,1.6) for i in range(3)]; p('脚步_草地',z+6.0,.2)
p=P('野狼帮'); z=15.; p('脚步_草地',z+.2,.3); p('衣服摩擦',z+.4,.4,1.2); p('布料',z+.62,.25); st(p,'脚步_泥地',z+1.7,z+2.9,.27,.32); st(p,'脚步_泥地',z+1.85,z+2.8,.31,.24); p('软东西落地',z+2.45,.22,1.3); p('布料',z+2.6,.2); p('挥动',z+2.85,.55,.9); p('拳打中_轻',z+2.95,.85,.8); p('身体倒地',z+3.35,.55); p('脚步_泥地',z+3.7,.25); p('拔刀',z+4.0,.5); p('身体倒地',z+4.18,.4,1.15); st(p,'脚步_泥地',z+4.1,z+4.7,.14,.42); p('挥动',z+4.62,.5); p('铁器_重',z+4.75,.75); p('铁器_轻',z+5.0,.2,1.2); p('挥动',z+5.42,.75,.8); p('拳打中_轻',z+5.56,.9,.75); p('布料',z+5.6,.4,.8); p('身体倒地',z+6.18,.5); p('脚步_泥地',z+5.95,.25); [p('脚步_泥地',z+6.4+i*.15,.38*(1-i*.08)) for i in range(9)]; p('铁器_轻',z+7.05,.28); p('脚步_草地',z+7.3,.22); [p('衣服摩擦',z+7.4+i*.4,.14,1.3) for i in range(4)]
p=P('吃药'); z=24.6; st(p,'脚步_泥地',z,z+1.0,.33,.3); p('脚步_泥地',z+1.25,.36); p('脚步_泥地',z+1.5,.22); p('布料',z+1.8,.3); p('身体倒地',z+2.12,.8,.85); p('铁器_轻',z+2.16,.22); p('瓷碗',z+2.15,.3,1.3); [p('瓷碗',z+2.32+i*.13,.10-.02*i,1.5) for i in range(3)]; st(p,'脚步_泥地',z+1.9,z+2.7,.16,.42); p('衣服摩擦',z+2.8,.25); p('瓷碗',z+3.08,.22,1.3); p('布料',z+3.35,.2); p('布料',z+4.1,.2); p('衣服摩擦',z+4.95,.45); p('布料',z+5.4,.25); p('布料',z+5.8,.3); p('布料',z+6.95,.14); p('布料',z+7.35,.12)
p=P('房顶'); z=32.8; p('布料',z+.45,.32); p('布料',z+1.8,.25); p('布料',z+1.95,.28); p('拳打中_轻',z+2.15,.18,1.4); [p('布料',z+2.3+i*.25,.12,1.3) for i in range(5)]; p('衣服摩擦',z+3.95,.35); p('拳打中_轻',z+4.4,.20,1.3); p('木头吱呀',z+4.9,.10,1.1); p('木头吱呀',z+6.2,.08,1.1)
p=P('捡瓶'); z=40.2; st(p,'脚步_草地',z,z+1.4,.33,.34); p('布料',z+1.5,.28); p('脚步_草地',z+2.45,.3); p('脚步_草地',z+2.85,.3); p('衣服摩擦',z+3.0,.35); p('脚步_草地',z+3.35,.2,1.2); p('瓷碗',z+3.66,.28,1.2); p('布料',z+4.0,.25); p('瓷碗',z+4.95,.08,1.5); p('布料',z+5.35,.2)
p=P('床空'); z=47.2; [p('脚步_石板',z+.05+i*.17,.38,.9) for i in range(7)]; p('布料',z+1.3,.25); p('脚步_石板',z+2.1,.18); p('木头吱呀',z+2.45,.16); p('脚步_石板',z+2.7,.25,.9); p('脚步_石板',z+3.05,.22,.9); p('衣服摩擦',z+3.6,.35); p('布料',z+4.6,.2)
p=P('铁奴'); z=53.2; st(p,'脚步_石板',z,z+1.7,.36,.26); [p('软东西落地',z+.95+i*.62,.62,.65) for i in range(3)]; [p('木头_中',z+.97+i*.62,.30,.6) for i in range(3)]; p('木头吱呀',z+2.9,.22,.8); p('布料',z+2.2,.15); p('布料',z+3.4,.25); [p('布料',z+3.75+i*.22,.14,1.2) for i in range(3)]; p('衣服摩擦',z+5.4,.22,.7)
burp=[f for f in glob.glob(sys.argv[1]+'/*') if '嗝' in f] if len(sys.argv)>1 else []
if burp: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sorted(burp)[0],'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)[:SR]; put('夺舍',x/np.abs(x).max(),27.85,.3)
GAIN=dict(爬崖=1.8,野狼帮=1.35,吃药=1.6,铁奴=1.5,喂毒=1.15,夺舍=1.0,练剑=1.35,大草=1.7,捡瓶=1.9,门口=1.9,认出张铁=1.7); ts=np.arange(len(OUT.x))/SR; st_=[zong.ST[e[0]] for e in zong.EDL]; g_=np.interp(ts,[v for a,b in zip(st_,st_[1:]+[zong.SEC]) for v in (a+.05,b-.05)],[GAIN.get(e[0].rstrip('b'),2.1) for e in zong.EDL for _ in (0,1)]) # 前半场动作轻，提一点，手机上才听得见
X=OUT.x*g_; k=.7; a=np.abs(X); OUT.x=np.where(a>k,np.sign(X)*(k+.25*np.tanh((a-k)/.25)),X).astype(np.float32); OUT.save('pei.wav')
LOG.sort(key=lambda q:q[0]); t=[q[0] for q in LOG]; print(len(LOG),'最大空档',max((round(b-a,1),round(a,1)) for a,b in zip(t,t[1:])),'压过的比例',float((a>k).mean()),burp[:1])
from collections import Counter; print(Counter(q[1] for q in LOG))
