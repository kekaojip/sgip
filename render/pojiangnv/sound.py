"""全片音效（不含音乐）：python3 sound.py 输出.wav"""
import sys, full, numpy as np
from sfx2 import *
from full import ev, P, CUM, fx, bump
import sfx2 as X
def drip(): t=t_(.5); return norm(np.sin(2*np.pi*np.cumsum(900+900*np.exp(-t*60)+500*t)/SR)*np.exp(-t*26))
def clink(): return modal([(2480,1,14),(3910,.6,20),(5630,.35,26)],.5,.2,6000)
def clang(): return modal([(410,1,5),(923,.8,7),(1540,.6,9),(2710,.4,13),(4020,.2,18)],1.3,.5,5000)
LONG=('wind','crowd','crickets','birds','fire','engine','hoofs')
F=dict(boom=boom,rustle=rustle,step=step,blade=blade,wind=wind,bleat=bleat,wood=wood,creak=creak,latch=latch,crowd=crowd,heart=heart,crickets=crickets,birds=birds,dig=dig_,drag=drag,hoofs=hoofs,scratch=scratch,growl=growl,pour=pourw,fire=fire,whet=whet,engine=engine_,drip=drip,clink=clink,clang=clang,slap=slap,snip=snip,rattle=rattle)
# ===== 开头十六镜（原配乐全部去掉，只留音效） =====
D={s.name:s.dur for s in P}
fx('棺材',0,'wind',13.,v=.2,r=(1.6,.3),p=-.3); fx('棺材',3.88,'wood',1.2,v=.5); fx('棺材',4.16,'wood',1.,v=.36)
fx('开棺',0,'wind',5.,v=.17); fx('开棺',.1,'creak',1.5,v=.32); fx('开棺',1.5,'wood',1.7,v=.42); fx('开棺',1.95,'boom',2.6,v=.36)
fx('排队',0,'wind',7.,v=.12); [fx('排队',.4+i*1.3,'step',v=.16,p=-.6+i*.25) for i in range(5)]
fx('喜宴',0,'crowd',7.,v=.24,r=(.9,.5)); [fx('喜宴',.8+i*1.5,'clink',v=.12,p=(-.5,.4)[i%2]) for i in range(4)]
fx('夜路',0,'crickets',4.2,v=.06,p=.5); fx('夜路',0,'wind',4.2,v=.15); [fx('夜路',.36+i*.71,'step',v=.34,p=-.35+i*.17) for i in range(5)]
fx('羊圈',0,'wind',8.,v=.09,r=(.8,.3)); fx('羊圈',1.6,'bleat',.6,430,v=.08,p=-.4); fx('羊圈',4.2,'bleat',.6,400,v=.07,p=.4); fx('羊圈',.8,'rustle',.6,v=.1)
fx('巴掌',1.48,'slap',v=.8,r=(.7,.3)); fx('巴掌',1.5,'boom',1.6,v=.4)
[fx('撞栏',.53+i*1.15,'wood',1.35,v=.72,r=(.9,.3),p=-.2) for i in range(5)]; [fx('撞栏',.55+i*1.15,'rattle',.6,v=.16,r=(.9,.3),p=.2) for i in range(5)]; fx('撞栏',2.9,'bleat',1.,260,v=.14)
fx('妈妈',0,'wind',7.,v=.1,r=(3.,.5))
fx('剪铁丝',1.44,'snip',v=.5,r=(.7,.25)); fx('剪铁丝',1.5,'rattle',.5,v=.2)
fx('刀影',.2,'hoofs',1.6,7,v=.3); fx('刀影',2.1,'blade',v=.28,r=(1.3,.35)); fx('刀影',4.2,'bleat',.6,440,v=.09,p=.4)
fx('母羊',.1,'heart',D['母羊']-.35,v=.62,r=(.8,.15))
fx('直立',0,'wind',5.6,v=.22); fx('直立',.3,'creak',1.5,v=.15); fx('直立',1.9,'boom',4.,v=.85,r=(3.2,.42))
fx('奶奶',0,'wind',7.6,v=.12); fx('奶奶',D['奶奶']-1.05,'wood',1.5,v=.5,r=(2.8,.5))
IX={s.name:i for i,s in enumerate(P)}; assert len(IX)==len(P)
TOT=CUM[-1]; E=[]
FIT=('scratch','whet','drag','pour','heart','rustle','creak')   # 跟着画面长短走的声音
for n,at,k,a,v,r,p in ev:
    s=P[IX[n]]; o=s.at(at); a=list(a)
    if k in LONG and a:
        a[0]=max(.5,s.real-o if s.fade[1] else min(s.at(at+a[0])-o,s.real-o+.35))
    elif k in FIT and a: a[0]=max(.3,min(s.at(at+a[0])-o,s.real-o+.25))
    E.append((CUM[IX[n]]+o,space(F[k](*a),r[0],r[1],p),v))
# 空气底噪：很轻，免得特写时像断音
for i in range(int(TOT//28)+1): E.append((i*28-(1.2 if i else 0),space(norm(band(nz(int(30*SR)),70,340,2)*env(int(30*SR),1.6,1.6)),1.2,.3),.035))
at=lambda n,o:CUM[IX[n]]+P[IX[n]].at(o)
VO=sys.argv[2] if len(sys.argv)>2 else None
mixdown(TOT,E,sys.argv[1],voice=VO,duck=.72,cuts=[(at('巴掌',1.2),at('巴掌',1.47)),(at('直立',0)-.18,at('直立',.05)),(at('奶奶也是',1.2),at('奶奶也是',1.46)),(at('不响了',1.),at('不响了',P[IX['不响了']].dur))])
print(len(E),'个声音',round(TOT,1),'秒')
