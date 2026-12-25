# -*- coding: utf-8 -*-
"""《第一次御剑》样片时间表：(镜名, 秒, [(起,止,谁,字)])。python3 yjt.py 写出 b_yj.json s_yj.json"""
import json
L=[('zhan',3.9,[(.5,3.7,'旁','第一次踩上飞剑，你是不是觉得')]),
('meng',2.6,[(.1,2.3,'旁','自己马上就要上天了')]),
('zou',4.0,[(.35,.95,'姐','起')]),
('wen',4.5,[(.35,2.35,'姐','剑都走了，你怎么没走？'),(2.8,4.2,'弟','我也想问啊')]),
('zuan',2.4,[(.2,2.1,'旁','毛病出在你肚子里')]),
('shui',4.3,[(.4,4.0,'旁','你的灵力，平时都躺在丹田里睡大觉')]),
('xing',2.6,[(.55,2.3,'旁','得先把它们叫起来')]),
('pao',3.0,[(.15,2.7,'旁','顺着腿，一路跑到脚底')]),
('bao',2.5,[(.5,2.0,'旁','抱住那把剑')]),
('fei',4.2,[(.4,1.8,'弟','我飞起来了！'),(2.1,3.2,'姐','别往下看')]),
('pa',3.0,[(.3,2.7,'旁','你一害怕，它们跑得比你还快')]),
('diao',4.2,[])]
T0={}; t=0.
for n,d,_ in L: T0[n]=round(t,3); t+=d
DUR={n:d for n,d,_ in L}; TOTAL=round(t,3); I={n:i for i,(n,_,_) in enumerate(L)}
if __name__=='__main__':
    json.dump({'shots':[{'end':round(T0[n]+q,3),'line':n} for n,q,_ in L]},open('b_yj.json','w'),ensure_ascii=False); json.dump({'cues':[[round(T0[n]+a,3),round(T0[n]+b,3),('“%s”'%s if w!='旁' else s)] for n,_,C in L for a,b,w,s in C]},open('s_yj.json','w'),ensure_ascii=False); print(TOTAL,round(TOTAL*25))
