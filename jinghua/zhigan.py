# 大场面的光色：灰石板、冷影子、漏几块暖太阳、上下大虚化；人小头细胳膊、衣服压旧。照用户 2027-01-02 发的对标图量出来的
import numpy as np
ZHONG=dict(ap=3.5,ex=.98,RR=10,diao=True,sty=dict(tou=.80,si=.80,shen=.86,ron=.5,zhe=1.9,hui=.60,an=.95,pi=.72))
YUAN=dict(ZHONG,ap=2.,ex=1.12)                      # 大全景：虚化轻一点，不然糊成一片
JIN=dict(ap=1.2,ex=1.05,RR=6,diao=True)             # 一群人的近景：只换光色，不动人
def diao(im,sat=.70,leng=1.,tai=.035):
    """压饱和，暗处抬一点发蓝紫，亮处发暖。im 是 BGR。对标图：亮度中位 105，饱和中位 40"""
    f=im.astype(np.float32)/255;l=(f@np.array([.114,.587,.299],np.float32))[...,None];hot=np.clip((l-.45)/.4,0,1);f=l+(f-l)*(sat+.25*hot);d=(1-l)**2.2
    f=np.clip(.5+(f-.5)*1.08,0,1);f=f*(1-tai)+tai*np.array([1.05,.92,.95],np.float32);f+=d*np.array([.030,.002,.006],np.float32)*leng;f*=1+hot*np.array([-.17,-.01,.08],np.float32)*leng;return np.clip(f*255,0,255).astype(np.uint8)
SUN=(1.,.66,.36);SUNK=1.25      # 太阳颜色、比原来亮多少
def tian(a,b,k=1.1):return tuple(np.array(a)*k*[.80,.95,1.15]),tuple(np.array(b)*k*[.80,.93,1.10])
