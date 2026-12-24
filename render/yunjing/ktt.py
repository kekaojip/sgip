# -*- coding: utf-8 -*-
"""《修仙公开课》样片：第一讲 御剑飞行。时间表，python3 ktt.py 写进 pian.json"""
import json
L=[('kai',4.4,[(.6,1.7,'看黑板'),(2.0,4.2,'御剑飞行，送分题')]),
('ban',3.0,[(.35,2.8,'这三条，年年考')]),
('jiao',3.3,[(.3,1.2,'韩立'),(1.5,3.1,'你上来，给大家演示一下')]),
('fei',6.2,[]),
('zuo',2.8,[(1.1,2.4,'好，坐下')]),
('wen',3.2,[(.4,1.7,'他错在哪儿了？')]),
('dian',3.4,[(.5,1.5,'没人说？'),(1.8,3.0,'那我点名了')]),
('shou',3.4,[(1.7,3.2,'你们看看人家')]),
('xia',5.4,[(.3,1.1,'下课'),(1.95,3.5,'下节课，讲降落')])]
T0={}; t=0.
for n,d,_ in L: T0[n]=round(t,3); t+=d
DUR={n:d for n,d,_ in L}; TOTAL=round(t,3); I={n:i for i,(n,_,_) in enumerate(L)}
if __name__=='__main__':
    d=json.load(open('pian.json')); d['b_kt.json']={'shots':[{'end':round(T0[n]+q,3),'line':n} for n,q,_ in L]}; d['s_kt.json']={'cues':[[round(T0[n]+a,3),round(T0[n]+b,3),s] for n,_,C in L for a,b,s in C]}
    open('pian.json','w').write('{\n'+',\n'.join(json.dumps(k)+': '+json.dumps(v,ensure_ascii=False) for k,v in d.items())+'\n}\n'); print(TOTAL,round(TOTAL*25))
