# 只画某几个角色的一张：python3 yi.py 图.jpg h1:1000 h2:1000
import sys,cv2,numpy as np;sys.argv0=sys.argv
import importlib.util;a=sys.argv[1:];sys.argv=['xx.py','_']
src=open('xx.py').read().split("if __name__")[0]
g={'__file__':'/home/claude/pian/xx.py','__name__':'xx'};exec(compile(src,'xx.py','exec'),g)
import os,glob
F=[(q.split(':')[0],int(q.split(':')[1])) for q in a[1:]]
g['renwu']([f for _,f in F])
I=[]
for n,f in F: q=cv2.imread(f'dz/{n}_{f:04d}.png',-1).astype(float);print(n,q.shape);I.append((np.full(q.shape[:2]+(3,),(150,160,150.))*(1-q[...,3:]/255)+q[...,:3]).astype(np.uint8))
cv2.imwrite(a[0],np.hstack(I))
