# 头和表情量一量：python3 liangtou.py a.txt b.txt
import sys,numpy as np,collections
def rd(f):
    D=collections.OrderedDict()
    for l in open(f):
        w=l.split();D.setdefault(w[0],[]).append(list(map(float,w[1:])))
    return {k:np.array(v) for k,v in D.items()}
for f in sys.argv[1:]:
    D=rd(f);T=0;v=[];z=0;hx=[];mo=0;ey=0;hand=[]
    for k,a in D.items():
        T+=len(a)/25;c=a[:,6:9];w=np.diff(c[:,1]+a[:,5]);v+=list(np.abs(np.diff(c,axis=0)).sum(1)*25)
        for i in range(3):
            d=np.diff(c[:,i]);s=[x for x in d if abs(x)>.12];z+=sum(1 for x,y in zip(s,s[1:]) if x*y<0)
        x=a[:,9]+.42*np.radians(a[:,3]);hx.append(np.std(x));ey+=(np.diff(a[:,16])!=0).sum();mo+=(np.diff(a[:,17])!=0).sum()
        hand.append(np.abs(np.diff(a[:,10:16],axis=0)).sum(1).mean()*25)
    print(f,'角色秒',round(T),'| 头转动 度/秒 平均%.1f 最高5%% %.1f'%(np.mean(v),np.percentile(v,95)),'| 头来回变向 每秒%.2f次'%(z/T),'| 换眼 %.2f 换嘴 %.2f 次/秒'%(ey/T,mo/T),'| 手动量%.2f'%np.mean(hand))
