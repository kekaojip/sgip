# -*- coding: utf-8 -*-
"""好感片子的头顶数字、天数角标、手里的道具"""
from leng import *
from leng import _svg
import kit
from chuanyue import *
Y=lambda x,z:float(dg(x,z)); n_=people._n
# ---------- 头顶的数字和左上角的天数 ----------
XIN='M0 9C-3 3 -14 2 -14 -6C-14 -13 -4 -14 0 -7C4 -14 14 -13 14 -6C14 2 3 3 0 9Z'
SE={0:('#5a6470','#c9d2da'),1:('#d8506a','#ffd0d8'),2:('#e0344e','#ffc2cc'),3:('#c0142e','#ffb0a8')}
def hao(c,x,y,z,t,k=1,s=44,dy=0.): # 头顶的好感：一颗心加一个数。k 越大越红
    X,Y_=kit.proj(c.cam,x,y,z); a,b=SE[k]; w=int(s*(sum(1. if ord(q)>255 else .30 if q=='.' else .60 for q in t)+1.85)); h=int(s*1.45); p=14
    im=_svg(f'hao{t}{k}{s}',w+2*p,h+2*p+10,f'<rect x="{p}" y="{p+5}" width="{w}" height="{h}" rx="{h/2}" fill="#1c1418" opacity=".35"/><rect x="{p}" y="{p}" width="{w}" height="{h}" rx="{h/2}" fill="#fffaf2" stroke="{a}" stroke-width="{s*.10:.1f}"/><path transform="translate({p+s*.82:.1f} {p+h/2+s*.05:.1f}) scale({s*.030:.3f})" d="{XIN}" fill="{a if k else "none"}" stroke="{a}" stroke-width="2.4"/><text x="{p+(w+s*1.25)/2:.1f}" y="{p+h/2+s*.36:.1f}" font-family="Noto Sans CJK SC" font-weight="900" font-size="{s}" text-anchor="middle" fill="{a}">{t}</text>')
    c.post(lambda V:ov(V,im,X-im.shape[1]/2,Y_-im.shape[0]+dy))
def tian(c,d,n): # 左上角：第几天，好感多少
    w=int(206+44*len(d)); w2=int(104+sum(46 if ord(q)>255 else 14 if q=='.' else 28 for q in n)); im=_svg('tian'+d+n,760,250,f'<g><rect x="16" y="22" width="{w}" height="104" rx="18" fill="#1a1216" opacity=".78"/><text x="42" y="98" font-family="Noto Sans CJK SC" font-weight="900" font-size="68" fill="#fff6e4">第 <tspan fill="#ffc83a">{d}</tspan> 天</text><rect x="16" y="138" width="{w2}" height="72" rx="16" fill="#c8203a" opacity=".92"/><path transform="translate(56 176) scale(1.5)" d="{XIN}" fill="#fff"/><text x="90" y="192" font-family="Noto Sans CJK SC" font-weight="900" font-size="46" fill="#fff">{n}</text></g>'); c.post(lambda V:ov(V,im,30,24))
def fen(d): n=2**(d-1); return str(n) if n<10**6 else '%d万'%(n//10**4) if n<10**8 else ('%.1f亿'%(int(n/10**7)/10)).replace('.0亿','亿') if n<2*10**9 else '%d亿'%(n//10**8)
def gun_(c,d0,d1,per=.24,hold=.45): # 左上角的天数一天一天翻过去
    k=int(min(d1-d0,max(0,(c.t-hold)/per))) if d1>d0 else 0; tian(c,str(d0+k),fen(d0+k)); return d0+k
def A(c,w,x,z,**o): c.M(w,x,z,**dict(dict(eyes='open',mouth='flat',blink=9),**o))
def Z(c,x,z,**o): A(c,'zj',x,z,**o)
HD=1.92 # 头顶数字的高度
def shi(P,O,ink,G,E): P('M-8 50L-2 42L8 43L11 52L2 60Z','#3fa8b0'); P('M-2 42L1 51L11 52M1 51L-8 50',None,'#d8fbff',1.4); P('M-2 42L8 43L11 52L1 51Z','#a8eef0')
def dan(P,O,ink,G,E): O(2,53,7.,7.,'#b06a1c'); O(1.4,52.2,6.4,6.4,'#f0b03c'); O(-.6,50,2.4,2.,'#fff2c8')
def dai_(col): # 储物袋
    def f(P,O,ink,G,E): P('M-9 40C-20 48 -22 66 -12 72H14C24 66 22 48 11 40Z',mix(col,'#1a1010',.45)); P('M-8 40C-18 48 -20 64 -11 70H11C20 64 19 48 10 40Z',col); P('M-10 41L-15 31L-4 36L2 29L7 36L16 32L11 41Z',mix(col,'#ffffff',.18)); P('M-10 41H11',None,'#f0c860',3.2); P('M-9 50C-12 56 -12 62 -9 66',None,mix(col,'#ffffff',.5),2.,.7)
    return n_(f,'dai'+col[1:])
def wan2_(P,O,ink,G,E): # 一碗冒尖的饭
    P('M-15 44H19C18 58 11 64 2 64S-14 58 -15 44Z','#d8dfe2'); P('M-14 45H18C17 57 10 62 2 62S-13 57 -14 45Z','#f6f4ec'); P('M-12 45C-10 32 14 32 16 45Z','#fffdf6'); P('M-14 51Q2 56 18 51',None,'#4a86b8',2.)
def yaoshi(P,O,ink,G,E): G('translate(1 46) rotate(8)'); O(0,8,9,9,None,'#8a5a14',5.4); O(0,8,9,9,None,'#f0c040',3.4); P('M-2.4 17H2.4V46H-2.4Z','#e0a828'); P('M2.4 34h9v4h-9ZM2.4 41h7v4h-7Z','#e0a828'); P('M-1 18V45',None,'#fff0b0',1.2); E()
def chu(P,O,ink,G,E): G('translate(1 44) rotate(-168)'); P('M-2.4 -24H2.6V84H-2.4Z','#8a5a32'); P('M-1 -24V84',None,'#c89a62',1.2); P('M-13 80H13L11 106Q0 112 -11 106Z','#6a7682'); P('M-13 80H13L12.4 86H-12.6Z','#a8b4be'); E()
def yujian(P,O,ink,G,E): G('translate(3 47) rotate(-12)'); P('M-8 -13H9V17H-8Z','#2f8a6a'); P('M-7 -14H8V15H-7Z','#7ad8a8'); P('M-5 -12H-1V13H-5Z','#c8ffe0',op=.7); [P(f'M{x} -9V10',None,'#1a4a38',1.2) for x in(1,4.6)]; E()
def jian_(ang,L=70,k='#cfe0ea'):
    def f(P,O,ink,G,E): G(f'translate(1 43) rotate({ang})'); P('M-3 -18h6v20h-6Z','#2a2028'); P('M-10 0h20v4.6h-20Z','#c89a3c'); P('M-10 0h20v1.8h-20Z','#ffe39a'); P(f'M-4.4 4.6H4.4L3.4 {L*.88:.0f}L0 {L}L-3.4 {L*.88:.0f}Z',mix(k,'#405060',.35)); P(f'M-4.4 4.6H0V{L}L-3.4 {L*.88:.0f}Z',k); P(f'M0 6V{L-6}',None,'#fff',1.); O(0,-19,3.4,3.2,'#c89a3c'); E()
    return n_(f,f'jian{ang}_{L}{k[1:]}')
