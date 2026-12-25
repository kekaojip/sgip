# -*- coding: utf-8 -*-
"""妖王的宝贝翅膀，三层羽毛"""
import math,numpy as np
from real3d import M,tube,sph,H
WX,WY_,WZ_=-1.95,1.02,8.35
def yumao(b,s,c1,c2): # 一扇翅膀：三层羽毛，从肩头往外扇开
    o=np.array([WX+s*.10,WY_+.42,WZ_])
    for lay,(n,l0,l1,wd,dz) in enumerate(((11,1.05,1.95,.135,.0),(9,.70,1.15,.125,-.05),(7,.42,.66,.115,-.10))):
        for i in range(n):
            u=i/(n-1); a=math.radians(172-118*u); l=l0+(l1-l0)*math.sin(math.pi*(.18+.62*u)); p=o+[s*(.10+.62*u**.8),.10+.42*math.sin(u*2.0),dz-.004*i]; k=np.array(H(c1))*(1-u*.8)+np.array(H(c2))*u*.8
            b.put(M('yum',lambda:sph(22,20,sc=(.5,1,.10)),50),(p[0]+s*math.sin(a)*l/2,p[1]-math.cos(a)*-l/2*1.,p[2]),0,wd,(0,-s*a),k*(1.-.10*lay),sy=l/2)
    b.put(M(('gu_',s),lambda:tube([(s*.05,-.46,0),(s*.12,.35,0),(s*.52,.62,0),(s*.86,.52,0)],[.05,.07,.06,.03],(1,1,1),12,40),53),(WX,WY_+.35,WZ_-.16),tint=H('#e6c46a'))
