import sys; sys.path.insert(0,'/tmp/work'); import importlib,numpy as np,dong,kit,kit3
O=dong.Yan.__init__; L=[]
def I(s,*a,**k): O(s,*a,**k); L.append(s)
dong.Yan.__init__=I
m=importlib.import_module(sys.argv[1]); from lib6 import frame; kit.SH.sort(key=lambda q:q['t0'])
if len(sys.argv)>2: [frame(float(t)) for t in sys.argv[2:]]
for s in L:
    v=np.gradient(s.X)*50; bad=(v*s.fl<-.35)&(s.U<.03); i=np.flatnonzero(bad)
    if len(i)>12: 
        for g in np.split(i,np.flatnonzero(np.diff(i)>5)+1):
            if len(g)>12: print(sys.argv[1],s.who,round(s.T0+g[0]/50,2),'-',round(s.T0+g[-1]/50,2),'移',round(s.X[g[-1]]-s.X[g[0]],2))
