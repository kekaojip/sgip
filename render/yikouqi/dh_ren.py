# -*- coding: utf-8 -*-
"""照动画剧情补的人和车：少年厉飞雨、野狼帮三个、能坐三个孩子的宽马车。from dh_ren import *"""
from qixuan import *
import inspect,fanren
_src=inspect.getsource(fanren.che).replace('def che(','def che3(').replace('BY,HW,L0,L1=.62,.62,','BY,HW,L0,L1=.62,1.02,').replace('1.50*math.sin','1.72*math.sin'); _g=dict(vars(fanren)); _g['_TX']=fanren._TX; exec(_src,_g); che3=_g['che3']
def maob(P,O,ink,G,E): mawei_(P,O,ink,G,E)
cs('lfk','#59606c','#8b93a0','#b8372c','#26282c','#c8372c',faceExtra=limei,back=maob)
def langl(P,O,ink,G,E): # 狼皮领子和斜挎的绳
    P('M-28 -98L-34 -84L-24 -86L-22 -74L-12 -84L-4 -72L4 -84L14 -73L18 -85L30 -80L27 -98Q0 -108 -28 -98Z','#8d8478',ink,2); P('M-22 -94L-18 -84M-8 -97L-4 -84M8 -97L8 -86M20 -95L18 -88',None,'#c9c0b2',1.8); P('M-18 -78L20 -40',None,'#4a3526',4)
def langm(k):
    def f(P,O,ink,G,E):
        P('M-40 -14Q-30 -34 0 -35Q28 -34 40 -17L40 -7Q26 -20 0 -20Q-28 -19 -40 -4Z',['#5b5048','#6a4038','#4c5347'][k],ink,1.9); P('M-14 -13L4 -5M19 -5L36 -13',None,'#26221f',5.4)
        if k==0: P('M22 4L32 24M20 12l9 -4M24 20l9 -4',None,'#a8574a',2)
        if k==1: P('M-12 25Q8 34 30 24Q26 38 9 40Q-6 38 -12 25Z','#3a322c',ink,1.4,.9)
    f.__name__=f'langm{k}'; return f
for k,(a,b,t) in enumerate((('#6f6254','#94866f','#3d3029'),('#7a4f42','#a3776a','#3d3029'),('#5a6450','#828d72','#3d3029'))): cs(f'lang{k}',a,b,t,'#2b2724',t,faceExtra=langm(k),front=langl)
def lingz(P,O,ink,G,E): P('M1 60Q-2 46 2 32',None,'#8a4a2c',5); P('M-20 60Q-18 46 2 44Q24 46 24 60Q12 68 2 67Q-10 68 -20 60Z','#b8503a',ink,2); P('M-13 58Q0 50 17 57M-7 63Q2 58 11 62',None,'#e8a878',2)
