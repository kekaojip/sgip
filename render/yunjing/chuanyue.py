# -*- coding: utf-8 -*-
"""《这段我看过》的人和道具：穿越者（现代衣服、短发）、窗口大姐、卖板凳的大妈、韩立、大厅窗口、号纸、长队、风油精"""
import math,numpy as np,cv2
import people,soft
from leng import *
from leng import _svg,_big,_svgn
from ink import mix
C=people.CAST
def _c(n,cloth,light,hair='#2b2a30',cut='luan',top='hood',**k): C[n]=dict(dict(cloth=cloth,light=light,belt=cloth,tie=hair,hair=hair,cut=cut,top=top,c1=cloth,c2=light),**k)
_c('ni','#d9532c','#ee7a44',hair='#33262a',cut='song',top='wei') # 你：橘红连帽卫衣、青绿双肩包、蓬松短发。用户嫌灰蓝那版「差劲，像贴图」：跟天一个色，衣服没褶子没厚度
_c('cy1','#d9704a','#ee946c',top='tee',cut='mao',cap='#3a5f9a'); _c('cy2','#5f8f5a','#7fae78',top='gezi',cut='ping',glass=1); _c('cy3','#e39ab0','#f3bccb',cut='wei',hair='#4a3028')
_c('cy4','#3a4258','#525b76',top='xifu',cut='ping'); _c('cy5','#e8c95a','#f4dd86',top='shui',cut='luan',hair='#3a322c'); _c('cy6','#8a6fb0','#a98fcb',cut='wei',hair='#2a2630',glass=1)
_c('dajie','#34507c','#4a6a9a',top='zhifu',cut='juan',hair='#5a3a2c',glass=1); _c('dama','#b5523f','#d0735c',top='weiqun',cut='jin',hair='#6b625a')
C['hanli']=dict(cloth='#3f6f86',light='#5d8da2',belt='#26404e',hair='#25262b',tie='#26404e',tan=.13) # 储物袋挂腰上
QUE=('cy1','cy2','cy3','cy4','cy5','cy6')
_bun=soft.bun
def bun(P,O,c,ink,k,st):
    if st==1 and c.get('tan'): O(0,0,41,40,'#b07c48',op=c['tan'])
    cut=c.get('cut')
    if not cut: return _bun(P,O,c,ink,k,st)
    h=c['hair']; x=3.5*k
    if st==0:
        if cut=='juan': [O(38*math.cos(a)+x*0,-10+33*math.sin(a),17,16,h) for a in np.linspace(math.pi*.92,math.pi*2.08,9)]; O(-40,8,13,14,h); O(40,8,13,14,h)
        if cut=='wei': P('M-30 -22C-62 -30 -66 6 -52 34C-46 20 -40 10 -34 2Z',h); O(-38,-14,5,8,'#e2604a')
        if cut in('luan','ping','song'): O(-1,-6,42.5,38,h)
        if cut=='song': P('M-34 -22C-38 -42 -26 -54 -10 -57C0 -62 14 -64 27 -60C21 -58 18 -56 16 -54C26 -55 36 -51 42 -43C37 -44 34 -43 32 -41L36 -20Z',h)
        if cut=='luan': P('M-32 -26C-34 -44 -22 -54 -12 -56C-2 -62 16 -62 24 -54C34 -50 38 -38 34 -24Z',h)
        return
    # 前面的头发：顺着头顶一整片，刘海各不一样
    if cut=='song': return song(P,x,h)
    base='M-41 6C-48 -46 -18 -52 2 -51C34 -50 47 -24 40 6'
    fr=dict(luan=f'C39 -4 37 -9 {31+x*.5} -14Q{28+x} -7 {20+x} -6Q{22+x} -14 {14+x} -19Q{10+x} -9 {0+x} -7Q{2+x} -14 {-5+x} -20Q{-10+x} -9 {-21+x*.6} -6Q{-20+x*.6} -12 {-27+x*.5} -16Q-33 -8 -37 0Z',ping=f'C38 -12 30 -20 {x} -21C-28 -20 -36 -12 -41 6Z',wei=f'C36 -18 22 -24 {6+x} -25C-6 -14 -24 -8 -37 -4Z',juan=f'C38 -14 26 -22 {8+x} -24C{-6+x} -12 -26 -8 -38 0Z',mao=f'L37 -12Q0 -22 -37 -12Z',jin='L38 -14Q0 -26 -38 -14Z')[cut]
    P(base+fr,h)
    dk,md,lt=mix(h,'#120a10',.5),mix(h,'#c08a68',.26),mix(h,'#e8b48c',.42)
    if cut in('ping','luan','wei'): # 刘海一缕缕分开，头顶一道软高光。色块不许盖到脸上
        z=-26 if cut=='wei' else -21
        P(f'M{26+x} -31C{22+x} -25 {14+x} {z-1} {3+x} {z}C{11+x} -28 {15+x} -36 14 -46C24 -44 30 -39 {26+x} -31ZM-3 -30C-10 -24 -20 -19 -30 -14C-24 -22 -18 -30 -14 -40C-7 -39 -3 -36 -3 -30Z',md,op=.9); P(f'M-14 -40C-18 -30 -24 -22 -31 -15C-30 -24 -26 -34 -20 -40ZM14 -46C16 -38 12 -30 4 {z-1}C7 -31 8 -39 7 -46Z',dk,op=.6); P('M-30 -29C-25 -40 -15 -46 -3 -47C-13 -42 -21 -36 -26 -27ZM8 -42C17 -42 25 -38 30 -31C23 -35 16 -37 9 -37Z',lt,op=.6)
    if cut=='luan': P('M-13 -46C-18 -54 -16 -62 -10 -64C-10 -58 -4 -56 2 -56C2 -62 10 -66 18 -62C14 -59 14 -56 18 -53C24 -55 30 -52 33 -46C24 -44 -4 -42 -13 -46Z',h); P('M-10 -64C-10 -58 -4 -56 2 -56C-1 -52 -6 -50 -11 -51C-14 -56 -13 -61 -10 -64ZM18 -62C14 -59 14 -56 18 -53C13 -51 8 -51 5 -53C7 -58 11 -62 18 -62Z',md,op=.9)
    if cut=='juan': [(O(-30+i*12,-36-9*math.sin((i+.6)/6*math.pi),11,10,h),O(-28+i*12,-38.5-9*math.sin((i+.6)/6*math.pi),7.4,6,md,op=.9),P(f'M{-35+i*12} {-39-9*math.sin((i+.6)/6*math.pi):.0f}q6 -7 12 -1',None,lt,1.7,.8),P(f'M{-36+i*12} {-31-9*math.sin((i+.6)/6*math.pi):.0f}q6 6 13 0',None,dk,1.8,.6)) for i in range(6)]
    if cut=='mao': f=c['cap']; fd,fl=mix(f,'#0c1020',.42),mix(f,'#e4f0ff',.34); P('M-42 -12C-46 -50 -16 -56 0 -56C28 -56 46 -40 42 -12Q0 -24 -42 -12Z',f); P('M-42 -12C-46 -44 -24 -54 -12 -55C-24 -42 -26 -28 -24 -17Q-34 -15 -42 -12Z',fd,op=.6); P('M8 -52C24 -50 34 -40 35 -26C28 -36 18 -42 4 -43Z',fl,op=.6); P('M-3 -56C-6 -44 -6 -32 -4 -20M20 -53C27 -44 29 -32 28 -18',None,fd,1.4,.75); O(3,-56,4,2.6,fd); P('M-42 -13Q0 -25 42 -13V-9.5Q0 -21 -42 -9.5Z',fd); P(f'M{-6+x} -18Q{30+x} -25 {53+x} -6Q{30+x} -10 {2+x} -9Z',fd); P(f'M{-6+x} -20Q{30+x} -28 {53+x} -9Q{30+x} -13 {2+x} -12Z',mix(f,'#0c1020',.12)); P(f'M{2+x} -19.5Q{28+x} -24 {46+x} -12',None,fl,1.6,.8)
    if cut=='jin': f='#d8a83a'; P('M-40 -4L-58 6L-48 12Z',f); P('M-41 0L-52 22L-42 16Z','#a8782a'); P('M-43 0C-48 -48 -18 -56 0 -56C30 -56 48 -34 43 0C40 -16 24 -27 0 -27S-40 -16 -43 0Z',f); P('M-43 0C-47 -36 -30 -50 -14 -54C-26 -42 -32 -30 -30 -17C-36 -13 -41 -8 -43 0Z','#8a5a1c',op=.5); P('M4 -52C22 -51 34 -42 38 -26C30 -36 18 -42 2 -43Z','#ffe9a0',op=.6); P('M-36 -10C-24 -20 -12 -23 0 -23.5M-34 -22C-22 -32 -8 -34 4 -34',None,'#8a5a1c',1.3,.55); [(O(-25+i*13,-39.4-6*math.sin((i+.5)/5*math.pi),2.8,2.8,'#8a5a1c',op=.4),O(-26+i*13,-41-6*math.sin((i+.5)/5*math.pi),2.7,2.7,'#fff6dc')) for i in range(5)]
    if c.get('glass'): [O(n*15.4+x*1.1,4,10.5,10,None,'#2a2c34',2) for n in(-1,1)]; P(f'M{-5+x*1.1} 3h10',None,'#2a2c34',2)
def song(P,x,h): # 蓬松短发：一缕压一缕，亮的在上暗的在下，不用锯齿
    d,m,l='#1f171b','#4d383a','#7d5b52'
    P(f'M-42 8C-50 -44 -20 -53 2 -52C36 -51 49 -24 41 8C40 -2 38 -8 {33+x*.4} -13C{30+x} -7 {25+x} -5 {21+x} -6C{24+x} -11 {24+x} -16 {22+x} -20C{15+x} -10 {4+x} -5 {-6+x} -5C{-1+x} -11 {1+x} -16 {0+x} -21C{-8+x} -10 {-18+x} -4 {-28+x*.6} -3C{-25+x*.6} -8 {-25+x*.6} -12 {-26+x*.6} -15C-33 -9 -38 0 -42 8Z',h)
    P(f'M{22+x} -20C{15+x} -10 {4+x} -5 {-6+x} -5C{6+x} -10 {14+x} -20 16 -34C22 -30 24 -26 {22+x} -20Z',m,op=.9); P(f'M{0+x} -21C{-8+x} -10 {-18+x} -4 {-28+x*.6} -3C{-16+x} -9 {-10+x} -20 -8 -35C-2 -31 {1+x} -27 {0+x} -21Z',m,op=.9); P(f'M{33+x*.4} -13C{30+x} -7 {25+x} -5 {21+x} -6C{28+x*.6} -11 {30+x*.5} -20 28 -32C34 -27 36 -20 {33+x*.4} -13Z',m,op=.75)
    P('M-10 -57C0 -62 14 -64 27 -60C14 -58 4 -54 -4 -47C-2 -52 -4 -55 -10 -57ZM8 -52C20 -55 36 -51 42 -43C30 -46 20 -46 10 -43C12 -46 11 -49 8 -52Z',m,op=.9)
    P('M-31 -28C-27 -40 -16 -47 -3 -48C-13 -43 -22 -37 -27 -27ZM6 -40C16 -42 25 -39 31 -31C23 -35 15 -36 7 -35Z',l,op=.7)
soft.bun=bun
_tails=soft.tails
def _nt(R): # 现代人没有腰带，后面不拖古装飘带
    f,_=_tails(R); return (lambda P,c,ink,layer:None if c.get('cut') else f(P,c,ink,layer)),None
soft.tails=_nt
def weiyi(c): # 立体卫衣：明暗用渐变铺，帽子堆在脖子后面，领口、口袋、罗纹都有厚度
    lg=lambda i,x0,y0,x1,y1,*q:f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}">'+''.join(f'<stop offset="{o}" stop-color="{k}" stop-opacity="{a}"/>' for o,k,a in q)+'</linearGradient>'
    D='<defs>'+lg('wa',-26,-80,27,-62,(0,'#a93a20',1),(.38,'#d9532c',1),(.72,'#f07a44',1),(1,'#e0602f',1))+lg('wb',0,-104,0,-76,(0,'#5a1a14',.62),(1,'#5a1a14',0))+lg('wc',0,-60,0,-40,(0,'#7a2414',0),(1,'#7a2414',.38))+lg('wd',0,-66,0,-48,(0,'#f58e58',1),(1,'#d5532c',1))+lg('we',-24,-100,22,-84,(0,'#b8431f',1),(.6,'#ee7a44',1),(1,'#ffa069',1))+lg('wf',0,-48,0,-38,(0,'#c4482a',1),(1,'#8f2f1c',1))+'</defs>'
    def f(P,O,ink,G,E):
        T='M-21 -98Q0 -106 18 -97C24 -84 25 -72 26 -62L29 -44Q0 -34 -29 -44L-25 -62C-25 -74 -25 -86 -21 -98Z'; _raw(G,E,D); P(T,'url(#wa)')
        P('M-23 -84C-16 -76 -12 -70 -11 -62C-16 -68 -21 -71 -25 -71ZM22 -86C17 -80 14 -76 13 -70C18 -74 22 -76 25 -76Z','#8f2f1c',op=.5) # 腋下两道褶
        P('M-27 -53C-21 -51 -17 -52 -14 -55C-17 -57 -22 -58 -26 -58ZM27 -54C22 -51 18 -52 15 -54C19 -57 23 -58 26 -58Z','#8f2f1c',op=.42)
        P('M8 -90C15 -84 18 -78 19 -70C14 -76 9 -80 3 -82Z','#ffb27c',op=.55); P(T,'url(#wb)'); P(T,'url(#wc)')
        P('M-15 -46L-12.5 -62Q0 -66 13.5 -62L17 -46Q0 -41 -15 -46Z','#7d2716',op=.55); P('M-15 -48L-12.5 -64Q0 -68 13.5 -64L17 -48Q0 -43 -15 -48Z','url(#wd)'); P('M-12.5 -64L-15 -48M13.5 -64L17 -48',None,'#7d2716',1.7,.75); P('M-12 -65.3Q0 -69.3 13 -65.3',None,'#ffc08c',1.2,.8) # 袋鼠兜
        P('M-29.5 -47Q0 -37 29.5 -47L29.5 -40Q0 -30 -29.5 -40Z','url(#wf)'); [P(f'M{x} {-46+4.6*(1-(x/29.5)**2):.1f}v5.2',None,'#6d2114',1.,.55) for x in range(-26,28,4)] # 罗纹下摆
        for a,b in (('M-17.5 -99C-19 -88 -20 -78 -19 -64','M-18.4 -90h.1'),('M14.5 -98C18.5 -88 19.5 -78 19 -64','M16.4 -90h.1')): P(a,None,'#0f4a4c',6.4,.9); P(a,None,'#1f8a86',4.8); P(a,None,'#5cc4b4',1.1,.7) # 书包带
        P('M-24 -99C-20 -107 18 -108 22 -98C23 -90 10 -80 -1 -78C-13 -80 -25 -90 -24 -99Z','#7d2716',op=.55); P('M-24 -102C-20 -110 18 -111 22 -101C23 -93 10 -83 -1 -81C-13 -83 -25 -93 -24 -102Z','url(#we)'); P('M-15 -100C-8 -95 6 -95 13 -100C10 -92 5 -88 -1 -87C-8 -88 -13 -92 -15 -100Z','#5f1c12'); P('M-20 -95C-14 -87 -7 -84 -1 -83',None,'#ffc08c',1.3,.6) # 堆起来的帽子
        for x,y in ((-6,-70),(5,-72)): P(f'M{x} -86C{x-1.4} -80 {x+.8} -76 {x} {y}',None,'#7d2716',3.2,.5); P(f'M{x-.6} -86.5C{x-2} -80 {x+.2} -76 {x-.6} {y}',None,'#fff8ea',2.3); P(f'M{x-.6} {y}v3.4',None,'#d9e0e0',3.)
    return f
def bao(P,O,ink,G,E): # 后面的双肩包，从身子左边露出来一块
    P('M-37 -92C-38 -100 -24 -102 -16 -100L-14 -46C-24 -42 -36 -43 -37 -50Z','#176a69'); P('M-37 -90C-37 -97 -30 -99 -24 -99L-26 -45C-32 -44 -36 -46 -37 -50Z','#2a9a93',op=.8); P('M-36 -66L-18 -64L-18 -48L-35 -49Z','#0f4a4c',op=.55)
def _raw(G,E,s): G('">'+s+'<g transform="'); E(); E()
def _lg(i,x0,y0,x1,y1,*q): return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}">'+''.join(f'<stop offset="{o}" stop-color="{k}" stop-opacity="{a}"/>' for o,k,a in q)+'</linearGradient>'
_T='M-21 -98Q0 -106 18 -97C24 -84 25 -72 26 -62L29 -44Q0 -34 -29 -44L-25 -62C-25 -74 -25 -86 -21 -98Z'
def liti(P,G,E,who,a): # 现代上衣的底子：左暗右亮的渐变、下巴投影、腋下和腰上的褶、下摆压暗。花纹画在 liti 和 liti2 中间，才会跟着暗下去
    b,h,d=mix(a,'#2a1420',.42),mix(a,'#ffd9a0',.38),mix(a,'#24121c',.62); n=who
    _raw(G,E,'<defs>'+_lg(n+'a',-26,-80,27,-62,(0,b,1),(.38,a,1),(.72,h,1),(1,mix(a,h,.3),1))+_lg(n+'b',0,-104,0,-74,(0,'#2a1018',.60),(1,'#2a1018',0))+_lg(n+'c',0,-60,0,-40,(0,'#2a1018',0),(1,'#2a1018',.36))+_lg(n+'s',-26,-80,27,-62,(0,'#2a1018',.46),(.40,'#2a1018',0),(.70,'#fff0c8',.16),(1,'#2a1018',.10))+'</defs>'); P(_T,f'url(#{n}a)'); return d,h
def liti2(P,who,d,h,hua=False): # hua：上面有花纹，明暗再压一层，花纹才不会浮着
    if hua: P(_T,f'url(#{who}s)')
    P('M-23 -84C-16 -76 -12 -70 -11 -62C-16 -68 -21 -71 -25 -71ZM22 -86C17 -80 14 -76 13 -70C18 -74 22 -76 25 -76Z',d,op=.5); P('M-27 -53C-21 -51 -17 -52 -14 -55C-17 -57 -22 -58 -26 -58ZM27 -54C22 -51 18 -52 15 -54C19 -57 23 -58 26 -58Z',d,op=.45); P('M8 -90C15 -84 18 -78 19 -70C14 -76 9 -80 3 -82Z',h,op=.4); P(_T,f'url(#{who}b)'); P(_T,f'url(#{who}c)'); P('M-29 -45Q0 -35 29 -45L29.5 -41.5Q0 -31 -29.5 -41.5Z',d,op=.8)
def dress(who):
    c=C[who]; a,b,t=c['c1'],c['c2'],c['top']
    def f(P,O,ink,G,E): # 盖在长衫上的现代上衣，把长衫全盖住
        d,h=liti(P,G,E,who,a); W=lambda p,k,w,o=1:(P(p.replace('@','1.2'),None,d,w,.35*o),P(p.replace('@','0'),None,k,w,o))
        if t in('hood','shui'): # 卫衣：堆起来的帽子、口袋、抽绳
            if t=='shui': [O(x_,y,3.1,3.1,'#fffaf0',op=.95) for x_,y in((-16,-84),(-5,-74),(12,-86),(17,-68),(-20,-60),(1,-57),(-17,-72),(20,-52),(-9,-48),(10,-47))]
            liti2(P,who,d,h,t=='shui')
            if t=='hood': P('M-15 -46L-12.5 -62Q0 -66 13.5 -62L17 -46Q0 -41 -15 -46Z',d,op=.55); P('M-15 -48L-12.5 -64Q0 -68 13.5 -64L17 -48Q0 -43 -15 -48Z',mix(a,h,.35)); P('M-12 -65.3Q0 -69.3 13 -65.3',None,h,1.2,.8)
            P('M-24 -99C-20 -107 18 -108 22 -98C23 -90 10 -80 -1 -78C-13 -80 -25 -90 -24 -99Z',d,op=.55); P('M-24 -102C-20 -110 18 -111 22 -101C23 -93 10 -83 -1 -81C-13 -83 -25 -93 -24 -102Z',mix(a,h,.4)); P('M-15 -100C-8 -95 6 -95 13 -100C10 -92 5 -88 -1 -87C-8 -88 -13 -92 -15 -100Z',d); P('M-20 -95C-14 -87 -7 -84 -1 -83',None,h,1.3,.7)
            for x,y in ((-6,-71),(5,-73)): P(f'M{x+.8} -86C{x-.6} -80 {x+1.6} -76 {x+.8} {y}',None,d,3.,.5); P(f'M{x} -86.5C{x-1.4} -80 {x+.8} -76 {x} {y}',None,'#fff8ea',2.2)
        if t=='tee': # 条纹跟着身子鼓：两头往上弯
            for y in(-86,-73,-60): P(f'M-25 {y-3}Q0 {y+7} 25 {y-3}V{y+2.6}Q0 {y+12.6} -25 {y+2.6}Z','#fbf3e4')
            liti2(P,who,d,h,True); P('M-14 -101Q0 -90 12 -101L15 -99Q0 -84 -17 -99Z',d); P('M-13 -102Q0 -92 11 -102L14 -100Q0 -87 -16 -100Z',mix(a,h,.5))
        if t=='gezi': # 格子衬衫，里面白 T 恤，敞开一条
            [P(f'M{x_} -100Q{x_*1.25:.0f} -70 {x_*1.4:.0f} -40',None,'#e4edd4',2.4,.75) for x_ in(-15,-8,11,17)]; [P(f'M{-w} {y-3}Q0 {y+7} {w} {y-3}V{y-.2}Q0 {y+9.8} {-w} {y-.2}Z','#2c4634',op=.75) for y,w in((-90,21.6),(-78,23.4),(-66,24.6),(-54,26.6))]; liti2(P,who,d,h,True)
            P('M-8 -103L8 -103L5 -39L-3 -39Z',d,op=.6); P('M-6 -103L7 -103L3.5 -40L-1.5 -40Z','#f4efe2'); P('M-6 -103L7 -103L6 -88Q0 -84 -5 -90Z','#b9b2a4',op=.8); P('M-7 -103L-17 -98L-10 -86L-3 -94ZM8 -103L16 -97L11 -86L5 -94Z',mix(a,h,.45)); P('M-17 -98L-10 -86L-3 -94M16 -97L11 -86L5 -94',None,d,1.4,.8)
        if t=='xifu': # 西装：白衬衫、领带、翻领、扣子、胸袋
            liti2(P,who,d,h); P('M-9 -103L1 -62L10 -103Z','#f6f2e8'); P('M-9 -103L-3 -84Q2 -88 5 -84L10 -103Z','#b8b4b0',op=.7); P('M-3 -95L4 -95L5.4 -74L1 -64L-3.6 -74Z','#b8322a'); P('M.5 -95L4 -95L5.4 -74L1 -64Z','#e8604c'); P('M-3.4 -98L4.4 -98L3 -92L-2 -92Z','#d2453a')
            P('M-9 -104L-19 -92L-13 -86L-17 -82L1 -58L-1 -70ZM10 -104L19 -91L14 -86L18 -81L1 -58L3 -70Z',d,op=.7); P('M-9 -105L-18 -93L-12 -87L-16 -83L0 -60L-2 -72ZM10 -105L18 -92L13 -87L17 -82L1 -60L3 -72Z',mix(a,h,.38)); O(1.6,-54,1.9,1.9,'#d8b56c'); O(2,-47,1.9,1.9,'#d8b56c'); P('M10 -74l8 -1.5v3l-8 1.5Z','#f6f2e8')
        if t=='zhifu': # 制服：衬衫领、红丝巾、名牌、门襟扣子
            liti2(P,who,d,h); P('M.6 -84V-39',None,d,1.8,.9); P('M2 -84V-39',None,h,.9,.5); [O(-2.4,y,1.7,1.7,'#e8c65a') for y in(-74,-63,-52)]; P('M-8 -104L-18 -97L-8 -86L0 -92L9 -86L17 -97L8 -104Z','#f4efe4'); P('M-18 -97L-8 -86L0 -92L9 -86L17 -97',None,d,1.4,.6)
            P('M-11 -101Q0 -90 11 -101L13 -96Q0 -84 -13 -96Z','#c5382e'); P('M-2 -90L-13 -80L-5 -78L0 -84L7 -77L13 -82L3 -90Z','#e8534a'); O(.5,-88.5,4,3.6,'#f2766a'); P('M-2 -90L-13 -80',None,'#8f2018',1.2,.7); P('M8 -73h12v6.4h-12Z',d,op=.6); P('M7.4 -74h12v6.4h-12Z','#f0cc62'); P('M9.6 -70.8h7',None,'#7a5a1c',1.3)
        if t=='weiqun': # 围裙：有厚度，带子、口袋、压线
            liti2(P,who,d,h); P('M-14 -85L-18 -101M13 -85L16 -100',None,d,4.6,.6); P('M-14.6 -86L-18.6 -102M12.4 -86L15.4 -101',None,'#f4ead4',3.6); P('M-14 -84Q0 -80 13 -84L20 -41Q0 -33 -21 -41Z',d,op=.55); P('M-15 -87Q0 -83 12.6 -87L19 -43Q0 -36 -21 -43Z','#f2e8d2'); P('M-15 -87L-21 -43Q-16 -41 -11 -40L-9 -85.6Z','#b8a47e',op=.55); P('M-13.4 -84Q0 -80 11 -84',None,'#b8a07a',1.1,.8)
            P('M-9 -64.6Q0 -62 8 -64.6L9.6 -50Q0 -47 -10.6 -50Z','#a08a62',op=.6); P('M-9 -66.6Q0 -64 8 -66.6L9.6 -52Q0 -49 -10.6 -52Z','#e4d2aa'); P('M-9 -66.6Q0 -64 8 -66.6',None,'#fff8e6',1.4); P('M-20 -58C-13 -56 -9 -57 -6 -60M17 -56C13 -55 11 -56 9 -58',None,'#a08a62',1.3,.6)
    return f
def houmian(who): # 转过去的上衣：没有领带、扣子、口袋
    c=C[who]; a,t=c['c1'],c['top']
    def f(P,O,ink,G,E):
        d,h=liti(P,G,E,who,a)
        if t=='tee': [P(f'M-25 {y-3}Q0 {y+7} 25 {y-3}V{y+2.6}Q0 {y+12.6} -25 {y+2.6}Z','#fbf3e4') for y in(-86,-73,-60)]
        if t=='gezi': [P(f'M{x_} -100Q{x_*1.25:.0f} -70 {x_*1.4:.0f} -40',None,'#e4edd4',2.4,.75) for x_ in(-15,-6,4,13)]; [P(f'M{-w} {y-3}Q0 {y+7} {w} {y-3}V{y-.2}Q0 {y+9.8} {-w} {y-.2}Z','#2c4634',op=.75) for y,w in((-90,21.6),(-78,23.4),(-66,24.6),(-54,26.6))]
        if t=='shui': [O(x_,y,3.1,3.1,'#fffaf0',op=.95) for x_,y in((-14,-70),(-2,-62),(12,-72),(18,-58),(-20,-55),(4,-49))]
        liti2(P,who,d,h,t in('tee','gezi','shui'))
        if t in('hood','shui'): P('M-21 -101C-22 -84 -10 -70 0 -68C10 -70 21 -84 19 -101Z',d,op=.6); P('M-22 -103C-22 -88 -10 -74 -1 -72C9 -74 20 -88 20 -103Z',mix(a,h,.35)); P('M-1 -98V-73',None,d,1.4,.6); P('M-19 -92C-14 -82 -7 -76 -2 -75',None,h,1.4,.7)
        if t in('xifu','zhifu'): P('M0 -98V-40',None,d,1.4,.8); P('M-15 -101Q0 -92 14 -101L15 -97Q0 -87 -17 -97Z',mix(a,h,.35) if t=='xifu' else '#f4efe4')
        if t=='weiqun': P('M-17 -101L12 -66M15 -101L-14 -66',None,'#f2e8d2',3.6); P('M-26 -64Q0 -56 26 -64V-60Q0 -52 -26 -60Z','#f2e8d2'); P('M0 -58C-10 -68 -16 -58 0 -57C12 -68 17 -58 1 -57ZM-1 -57L-7 -43L-2 -44L1 -56L5 -43L10 -45L2 -57Z','#e4d2aa')
    return f
def houtou(c): # 转过去的帽子、头巾。画在脑袋外面，中心在 (0,-135)
    def f(P,O,ink,G,E):
        G('translate(0 -135)')
        if c['cut']=='mao': u=c['cap']; k=mix(u,'#0c1020',.42); P('M-42 -8C-46 -50 -16 -56 0 -56C28 -56 46 -40 42 -8Q0 8 -42 -8Z',u); P('M-42 -8C-46 -44 -24 -54 -12 -55C-24 -40 -26 -20 -24 -2Q-34 -4 -42 -8Z',k,op=.6); P('M8 -52C24 -50 34 -40 35 -26C28 -36 18 -42 4 -43Z',mix(u,'#e4f0ff',.34),op=.6); P('M-3 -56C-6 -36 -6 -16 -4 -1M20 -53C27 -40 29 -20 28 -3',None,k,1.4,.75); O(1,-56,4,2.6,k); P('M-12 -1Q0 -16 13 -1Q0 1.4 -12 -1Z',c['hair'])
        else: P('M-43 4C-48 -48 -18 -56 0 -56C30 -56 48 -34 43 4Q0 26 -43 4Z','#d8a83a'); P('M-43 4C-47 -36 -30 -50 -14 -54C-26 -40 -30 -14 -24 11Q-34 9 -43 4Z','#8a5a1c',op=.5); P('M4 -52C22 -51 34 -42 38 -26C30 -36 18 -42 2 -43Z','#ffe9a0',op=.6); [O(x_,y,2.7,2.7,'#fff6dc') for x_,y in((-18,-30),(0,-38),(18,-30),(-12,-10),(10,-12),(28,-10),(-30,-8))]; P('M0 14L-14 36L-3 33L1 16L8 34L17 30L4 13Z','#b8872e'); O(1,14,6,4.6,'#e8bc4e')
        E()
    return f
for w in ('dajie','dama')+QUE: people.LOOK[w]=dict(beltItems=dress(w))
people.LOOK['hanli']=dict(beltItems=people.pouches(2))
people.LOOK['ni']=dict(beltItems=weiyi(C['ni']),back=bao)
def beimian(P,O,ink,G,E): # 背面：整个双肩包
    _wy(P,O,ink,G,E); P('M-20 -99C-14 -106 14 -106 19 -98C24 -84 24 -66 22 -50Q0 -42 -22 -50C-24 -66 -25 -86 -20 -99Z','#0f4a4c'); P('M-19 -100C-13 -107 13 -107 18 -99C22 -86 22 -68 20 -52Q0 -45 -20 -52C-22 -68 -23 -86 -19 -100Z','#1f8a86'); P('M-16 -99C-10 -104 4 -104 9 -100C2 -92 -10 -84 -19 -82C-20 -90 -19 -95 -16 -99Z','#5cc4b4',op=.5); P('M-14 -74Q0 -78 14 -74L15 -55Q0 -50 -15 -55Z','#176a69'); P('M-14 -74Q0 -78 14 -74',None,'#8fe0d0',1.4,.8); P('M-19 -84Q0 -78 20 -84',None,'#0f4a4c',1.6)
_wy=people.LOOK['ni']['beltItems']; _ps=soft.person
def _per(g,who,o,*a):
    c=C.get(who,{}); o=dict(o) if o.get('rear') else o
    if o.get('rear') and who=='ni': o.update(beltItems=beimian,back=None)
    elif o.get('rear') and c.get('top'):
        o.update(beltItems=houmian(who))
        if c['cut'] in('mao','jin'): o['over']=houtou(c)
    return _ps(g,who,o,*a)
soft.person=_per
def slip(n): # 手里的号纸
    def f(P,O,ink,G,E): P('M-13 34L14 36L12 66L-14 64Z','#fffdf4'); P('M-13 34L14 36L13.6 42L-13.4 40Z','#e2503e'); P('M-7 48l13 .8M-8 55l15 .9',None,'#5a6474',3)
    return people._n(f,'slip'+str(n))
def booth(led='3702'): # 办事窗口，1240x1300，玻璃镂空
    T=lambda x,y,s,t,f='#fff',a='middle',w=700:f'<text x="{x}" y="{y}" font-family="Noto Sans CJK SC" font-weight="{w}" font-size="{s}" text-anchor="{a}" fill="{f}">{t}</text>'
    d='<defs><linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="#eef3f2"/><stop offset="1" stop-color="#b9c8cf"/></linearGradient><linearGradient id="k" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#dfe7ea"/><stop offset="1" stop-color="#8fa3b0"/></linearGradient><linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset=".35" stop-color="#d8f0f4" stop-opacity=".10"/><stop offset="1" stop-color="#bfe0ea" stop-opacity=".22"/></linearGradient><filter id="b"><feGaussianBlur stdDeviation="14"/></filter></defs>'
    p='<path fill-rule="evenodd" d="M40 60Q40 30 70 30H1170Q1200 30 1200 60V1300H40ZM190 330V850H1050V330Z" fill="url(#w)"/><path d="M1130 30H1170Q1200 30 1200 60V1300H1130Z" fill="#8fa3b0" opacity=".55"/><path d="M190 330H1050V352H214V850H190Z" fill="#6d818f"/><path d="M1050 330V850H1034V346Z" fill="#fff" opacity=".7"/><rect x="190" y="330" width="860" height="520" fill="url(#g)"/><path d="M300 340L430 340L250 700L214 700V520Z" fill="#fff" opacity=".20"/>'
    p+=''.join(f'<circle cx="{620+x*26}" cy="{690+y*26}" r="7" fill="#4c6270"/>' for x in range(-2,3) for y in range(-1,2))+'<path d="M480 850Q480 790 540 790H700Q760 790 760 850Z" fill="#33424e"/>'
    p+='<rect x="110" y="846" width="1020" height="70" rx="14" fill="#f6f4ee"/><path d="M110 892H1130V902Q1130 916 1116 916H124Q110 916 110 902Z" fill="#a9b6bd"/><rect x="130" y="916" width="980" height="384" fill="url(#k)"/><rect x="190" y="975" width="860" height="270" rx="16" fill="#fff" opacity=".28"/>'+T(620,1095,64,'穿越有风险','#3c5668')+T(620,1185,64,'下凡需谨慎','#3c5668')
    p+='<rect x="210" y="86" width="820" height="200" rx="22" fill="#1c1416"/><rect x="226" y="102" width="788" height="168" rx="14" fill="#2c1012"/><g opacity=".6" filter="url(#b)">'+T(620,218,92,f'请 {led} 号','#ff3a2a')+'</g>'+T(620,218,92,f'请 {led} 号','#ff6a4e')
    p+='<g transform="translate(118 420)"><rect width="56" height="250" rx="8" fill="#e2503e"/>'+''.join(T(28,62+i*62,44,ch) for i,ch in enumerate('二号口'))+'</g>'
    p+='<g transform="translate(850 760)"><rect x="0" y="60" width="96" height="34" rx="8" fill="#7a2f28"/><rect x="28" y="10" width="40" height="56" rx="14" fill="#b5483c"/><circle cx="48" cy="4" r="24" fill="#d9604e"/></g>'
    return d+p
def _st(q): q=q.copy(); a=q[...,3:]; q[...,:3]=np.where(a>0,q[...,:3]/np.maximum(a,1)*255,0); return np.clip(q,0,255).astype(np.uint8)
def put_booth(c,x,z,h=4.2): c.w.bill(tex('booth',lambda:_st(_svg('booth',1240,1300,booth()))),x,z,h*1240/1300,h,c.cam,y=0,fl=1,L=(1.02,0),out=c.out)
def inside(c,x,z,h=4.2): c.w.bill(tex('booin',lambda:_st(_svg('booin',900,560,'<defs><linearGradient id="q" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8fb0ae"/><stop offset="1" stop-color="#4f6d74"/></linearGradient></defs><rect width="900" height="560" fill="url(#q)"/><rect x="60" y="50" width="250" height="330" rx="6" fill="#d8c9a4"/>'+''.join(f'<path d="M72 {90+i*52}H298" stroke="#a08a5c" stroke-width="5"/>' for i in range(6))+''.join(f'<rect x="{76+i*27%210}" y="{58+(i%6)*52}" width="20" height="30" fill="{("#c95a48","#4a7a9a","#e0b04a")[i%3]}"/>' for i in range(22))+'<circle cx="760" cy="120" r="62" fill="#fffaf0"/><circle cx="760" cy="120" r="62" fill="none" stroke="#39505a" stroke-width="10"/><path d="M760 120V78M760 120L792 138" stroke="#39505a" stroke-width="8" stroke-linecap="round"/>'))),x,z,h*.72,h*.44,c.cam,y=h*.33,fl=1,L=(1.0,0),out=c.out)
def chairs(c,x,z,n=3,w=2.2): c.w.bill(tex('yizi',lambda:_st(_svg('yizi',900,420,''.join(f'<g transform="translate({30+i*290} 0)"><path d="M20 20Q130 0 240 20L228 190H32Z" fill="#4f8fc0"/><path d="M20 20Q130 0 240 20L238 44Q130 26 22 44Z" fill="#86bce2"/><path d="M10 200H250L262 250H-2Z" fill="#3f7aa8"/></g>' for i in range(3))+'<path d="M20 250H880V272H20Z" fill="#59656e"/><path d="M110 270H134V400H110ZM770 270H794V400H770Z" fill="#59656e"/>'))),x,z,w,w*420/900,c.cam,y=0,fl=1,L=(1.02,0),out=c.out)
def oil(c,x,y,s,u=1.): # 风油精：绿玻璃、黄盖子、白标签，自己画的无牌子
    b='<defs><linearGradient id="v" x1="0" x2="1"><stop offset="0" stop-color="#0f5a34"/><stop offset=".22" stop-color="#4fd18a"/><stop offset=".55" stop-color="#17874c"/><stop offset="1" stop-color="#0a4226"/></linearGradient><linearGradient id="y" x1="0" x2="1"><stop offset="0" stop-color="#c98a14"/><stop offset=".3" stop-color="#ffe27a"/><stop offset="1" stop-color="#b87a10"/></linearGradient></defs><ellipse cx="250" cy="760" rx="190" ry="26" fill="#000" opacity=".28"/><path d="M196 200H304V262Q400 290 400 372V690Q400 756 334 756H166Q100 756 100 690V372Q100 290 196 262Z" fill="url(#v)"/><path d="M118 420H382V690Q382 738 334 738H166Q118 738 118 690Z" fill="#0c6a3a" opacity=".55"/><path d="M134 340Q150 300 196 286" stroke="#d6ffe6" stroke-width="16" fill="none" stroke-linecap="round" opacity=".85"/><path d="M130 380V680" stroke="#c8ffe0" stroke-width="12" stroke-linecap="round" opacity=".6"/><rect x="168" y="56" width="164" height="150" rx="18" fill="url(#y)"/>'+''.join(f'<path d="M{182+i*17} 70V194" stroke="#a87010" stroke-width="4" opacity=".55"/>' for i in range(9))+'<rect x="152" y="430" width="196" height="222" rx="10" fill="#fdfbf0"/><rect x="152" y="430" width="196" height="50" rx="10" fill="#e2503e"/><text x="250" y="468" font-family="Noto Sans CJK SC" font-weight="900" font-size="34" text-anchor="middle" fill="#fff">清凉</text><text x="250" y="560" font-family="Noto Serif CJK SC" font-weight="900" font-size="58" text-anchor="middle" fill="#14663a">风油精</text><path d="M190 600Q250 570 310 600Q250 640 190 600Z" fill="#2f9a5a"/>'
    q=_svg('oil',500,800,b); im=cv2.warpAffine(q,np.float32([[s,0,x-250*s],[0,s,y-420*s]]),(1920,1080),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)*u; c.post(lambda V:ov(V,im,0,0))

_c('dajie2','#34507c','#4a6a9a',top='zhifu',cut='juan',hair='#5a3a2c'); people.LOOK['dajie2']=dict(beltItems=dress('dajie2'))
def lay(c,k,body,a=1.,dx=0,dy=0): c.post(lambda V:ov(V,_svg(k,1920,1080,body),dx,dy,a))
T2=lambda x,y,s,t,f,a='middle',w=900,fam='Noto Sans CJK SC',ex='':f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{s}" text-anchor="{a}" fill="{f}" {ex}>{t}</text>'
BOT='M196 200H304V262Q400 290 400 372V690Q400 756 334 756H166Q100 756 100 690V372Q100 290 196 262ZM168 56H332V206H168Z'
def advert(c): # 越劝越像广告：她嘴上说别去，你脑子里在放电视购物
    plain(c,(30,10,70),(70,30,170)); halo_(c,560,560,1.)
    star=' '.join(f'{1610+ (190 if i%2 else 145)*math.cos(i*math.pi/14):.0f},{250+(190 if i%2 else 145)*math.sin(i*math.pi/14):.0f}' for i in range(28)); 
    b='<defs><linearGradient id="au" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff6c0"/><stop offset=".5" stop-color="#ffc93c"/><stop offset="1" stop-color="#e08a12"/></linearGradient><radialGradient id="gr" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#9dffb8"/><stop offset="1" stop-color="#0f7a3c"/></radialGradient></defs><ellipse cx="560" cy="905" rx="330" ry="52" fill="#2a0a14" opacity=".6"/><ellipse cx="560" cy="880" rx="300" ry="46" fill="#b01f3a"/><ellipse cx="560" cy="868" rx="280" ry="38" fill="#e0405a"/>'
    b+=f'<g transform="translate(310 130) scale(1.0)"><path d="{BOT}" fill="#0c2a18" stroke="#c8ffd8" stroke-width="9" stroke-linejoin="round"/></g>'+T2(560,650,250,'？','#c8ffd8')
    b+=T2(1330,400,138,'神秘小绿瓶','url(#au)',ex='stroke="#6a0f1c" stroke-width="14" paint-order="stroke"')+''.join(f'<g transform="translate(960 {510+i*108})"><circle cx="34" cy="-24" r="32" fill="#ffd35a"/><path d="M18 -26l12 14l24 -28" stroke="#8a1228" stroke-width="10" fill="none" stroke-linecap="round"/>'+T2(90,0,66,t,'#fff','start',ex='stroke="#6a0f1c" stroke-width="8" paint-order="stroke"')+'</g>' for i,t in enumerate(('小小的，绿绿的','一滴，死草都能活','谁捡到，谁成仙')))
    b+=f'<rect y="900" width="1920" height="180" fill="#ffd35a"/><rect y="900" width="1920" height="14" fill="#fff3b8"/>'+T2(60,1010,62,'地址：后山，左转','#8a1228','start')+T2(1860,1010,62,'请勿前往','#8a1228','end',700)
    b+=f'<g transform="translate(110 -90) rotate(12 1610 250)"><polygon points="{star}" fill="#ff3a2a" stroke="#fff" stroke-width="8"/>'+T2(1610,240,62,'仅此','#fff')+T2(1610,310,62,'一瓶','#fff')+'</g>'; lay(c,'advert',b)
def wanted(c): # 寻人启事：照片里只拍到一溜烟
    lay(c,'wanted0','<rect width="1920" height="1080" fill="#8fa596"/><rect y="700" width="1920" height="380" fill="#6f9279"/><rect y="690" width="1920" height="12" fill="#4f7a62"/>')
    pf=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>' for x,y,r,f in ((830,560,58,'#e9dcc0'),(900,530,74,'#f3e8d0'),(980,560,62,'#e6d6b6'),(1050,585,44,'#f0e4ca'),(760,590,40,'#f0e4ca'),(1100,600,26,'#e6d6b6')))
    b='<g transform="translate(134 -8) scale(.86) rotate(-2 960 540)"><rect x="592" y="42" width="760" height="1010" fill="#000" opacity=".22"/><rect x="580" y="30" width="760" height="1010" fill="#fbf6e4"/><rect x="600" y="50" width="720" height="970" fill="none" stroke="#c23a2a" stroke-width="6"/>'+T2(960,185,122,'寻人启事','#c23a2a',fam='Noto Serif CJK SC')
    b+='<rect x="690" y="225" width="540" height="430" fill="#8fc0dc"/><path d="M690 560L820 440L930 540L1060 420L1230 570V655H690Z" fill="#6d9a66"/><rect x="690" y="600" width="540" height="55" fill="#c9a574"/>'+pf+'<path d="M690 520h110M700 556h70M690 590h90" stroke="#fff" stroke-width="7" stroke-linecap="round"/><g transform="translate(1120 560) rotate(-20)"><path d="M0 0h34q30 6 34 22h-68Z" fill="#26282e"/></g><rect x="690" y="225" width="540" height="430" fill="none" stroke="#5a4a3a" stroke-width="7"/>'
    b+=''.join(T2(690,738+i*78,54,t,'#2a221c','start',700,'Noto Serif CJK SC') for i,t in enumerate(('姓名：韩立','特征：你看不见他','最后出现：刚才')))+T2(960,985,62,'找到了也别追','#c23a2a',fam='Noto Serif CJK SC')+'<circle cx="960" cy="58" r="17" fill="#d9402e"/><circle cx="954" cy="52" r="6" fill="#ff9a8a"/></g>'; lay(c,'wanted1',b)
def tears(c,t0,eyes=((764,612),(1196,612)),w=62): # 大脸上的两道泪
    u=c.T-t0; b=''
    for i,(x,y) in enumerate(eyes):
        b+=f'<ellipse cx="{x}" cy="{y-34}" rx="150" ry="86" fill="#e8402e" opacity=".30"/>'
        P=[(x+(1 if i else -1)*(.10*q)+7*math.sin(q*.03+u*9),y+q) for q in range(0,520,20)]; b+='<path d="M'+' L'.join(f'{a-w/2-h*.02:.0f} {h:.0f}' for a,h in P)+' L'+' L'.join(f'{a+w/2+h*.02:.0f} {h:.0f}' for a,h in P[::-1])+f'Z" fill="#a6def2" opacity=".92"/><path d="M'+' L'.join(f'{a-w*.2:.0f} {h:.0f}' for a,h in P)+'" stroke="#fff" stroke-width="11" fill="none" opacity=".85" stroke-linecap="round"/>'
    q=_svgn(1920,1080,b); c.post(lambda V:ov(V,q,0,0))
def fount(c,x,y,s,u): # 眼泪喷泉
    b=''; r=np.random.RandomState(int(u*12))
    for n in (-1,1):
        for k in range(5): vx=n*(150+k*62); b+=f'<path d="M{x+n*34*s} {y}Q{x+n*34*s+vx*.62*s:.0f} {y-(210-k*22)*s:.0f} {x+n*34*s+vx*1.5*s:.0f} {y+(330-k*18)*s:.0f}" stroke="#a6def2" stroke-width="{(26-k*3)*s:.0f}" fill="none" stroke-linecap="round" opacity=".95"/><path d="M{x+n*34*s} {y}Q{x+n*34*s+vx*.62*s:.0f} {y-(210-k*22)*s:.0f} {x+n*34*s+vx*1.5*s:.0f} {y+(330-k*18)*s:.0f}" stroke="#fff" stroke-width="{(7-k)*s:.0f}" fill="none" stroke-linecap="round" opacity=".9"/>'
        for k in range(9): b+=f'<ellipse cx="{x+n*r.uniform(120,520)*s:.0f}" cy="{y+r.uniform(-120,300)*s:.0f}" rx="{9*s:.0f}" ry="{13*s:.0f}" fill="#c4ecf8"/>'
    q=_svgn(1920,1080,b); c.post(lambda V:ov(V,q,0,0))
def crygrass(c,u): # 一滴下去，草活了，还哭了
    r=np.random.RandomState(3); k=ease(u); sh=5*math.sin(c.T*60); b='<ellipse cx="1010" cy="985" rx="330" ry="40" fill="#000" opacity=".35"/>'; L=[]
    for i in range(30): a=(i-14.5)/14.5; h=(820-300*abs(a)**1.5)*k*r.uniform(.86,1.05)+60; x0=1010+a*90; x1=1010+a*430+sh; L.append((abs(a),f'<path d="M{x0-20:.0f} 985Q{x0+a*60-14:.0f} {985-h*.6:.0f} {x1:.0f} {985-h:.0f}Q{x0+a*60+30:.0f} {985-h*.55:.0f} {x0+22:.0f} 985Z" fill="{("#58c23a","#3fa02c","#86dc4e","#2f8426")[i%4]}"/>'))
    b+=''.join(q for _,q in sorted(L,reverse=True))+f'<path d="M820 985Q790 640 1010 560Q1230 640 1200 985Z" fill="#6fd043"/><g transform="translate({sh:.1f} 0)">'
    for n in (-1,1): X=1010+n*84; b+=f'<ellipse cx="{X}" cy="720" rx="62" ry="70" fill="#fff" stroke="#1d3a16" stroke-width="9"/><path d="M{X-50} 700q24 10 34 30M{X+50} 700q-24 10 -34 30M{X-44} 754q22 -8 32 -18M{X+44} 754q-22 -8 -32 -18" stroke="#e2402e" stroke-width="5" fill="none"/><circle cx="{X}" cy="724" r="19" fill="#1a2214"/><path d="M{X-26} 786q-14 80 -6 180h60q8 -100 -4 -180Z" fill="#a6def2" opacity=".94"/><path d="M{X-8} 796q-6 80 0 160" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>'
    b+='<path d="M960 838q18 -20 34 0t34 0t34 0" stroke="#1d3a16" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M890 620l70 26M1130 620l-70 26" stroke="#1d3a16" stroke-width="13" stroke-linecap="round"/></g>'+''.join(f'<path d="M{1010+n*(480+i*46)} {420+i*150}l{n*56} {-20+i*20}" stroke="#fff" stroke-width="11" stroke-linecap="round"/>' for n in(-1,1) for i in range(3))
    q=_svgn(1920,1080,b); c.post(lambda V:ov(V,q,0,0))
def shoes(c,L): # 一地跑掉的鞋
    b='<path d="M10 70Q6 30 40 26L96 22Q120 40 160 48Q196 56 192 82H14Z" fill="{}"/><path d="M8 78H194V94Q100 102 8 94Z" fill="#f4f1e8"/><path d="M84 34l22 18M100 30l22 18" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M34 28Q58 44 92 24L88 16Q58 26 34 18Z" fill="#2a2a30"/>'
    for i,(x,y,z,f) in enumerate(L): col=('#d9503a','#3a6fb0','#e0b040','#4a9a62','#8a6fb0')[i%5]; c.w.bill(tex('xie%d'%(i%5),lambda col=col:_st(_svg('xie'+col,200,110,b.format(col)))),x,z,.46,.253,c.cam,y=y,fl=1,L=(1.02,0),flip=f,out=c.out)
def _hesvg(): # 立体的仙鹤：身子是蛋、脑袋是球、脖子是管子，都吃光；画布 460x900，脚在底边
    g=lambda i,a,b,d,x=.60,y=.26,r=.86:f'<radialGradient id="{i}" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{a}"/><stop offset=".52" stop-color="{b}"/><stop offset="1" stop-color="{d}"/></radialGradient>'
    d='<defs>'+g('b','#fffdf6','#f3eddf','#a79f94')+g('k','#6a6e78','#33363e','#15161b')+g('h','#fffef8','#f6f0e2','#b3a798',.60,.28,.78)+g('r','#f0644c','#cc3828','#7c1c18')+'<linearGradient id="n" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#17181d"/><stop offset=".62" stop-color="#5c606b"/><stop offset="1" stop-color="#22242a"/></linearGradient><linearGradient id="z" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#f3cd7e"/><stop offset="1" stop-color="#a87432"/></linearGradient><filter id="s" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter><clipPath id="c"><path d="M120 470C150 420 250 410 320 470C390 530 420 610 400 690C330 724 200 720 140 660C96 612 92 530 120 470Z"/></clipPath></defs>'
    leg=''.join(f'<path d="M{x} 690V868" stroke="#3a3436" stroke-width="15" stroke-linecap="round"/><path d="M{x+4} 700V860" stroke="#6d6466" stroke-width="4" stroke-linecap="round"/><path d="M{x} 868L{x-44} 886M{x} 868L{x-12} 892M{x} 868L{x+24} 886" stroke="#3a3436" stroke-width="12" stroke-linecap="round" fill="none"/>' for x in (222,286))
    tail='<path d="M330 560C410 590 446 660 440 760C410 740 396 736 384 760C372 726 352 724 336 742C330 700 316 640 330 560Z" fill="url(#k)"/>'
    body='<path d="M120 470C150 420 250 410 320 470C390 530 420 610 400 690C330 724 200 720 140 660C96 612 92 530 120 470Z" fill="url(#b)"/><g clip-path="url(#c)"><path d="M90 640C190 740 340 730 420 660V760H90Z" fill="#7d766f" opacity=".55" filter="url(#s)"/><path d="M130 480C150 520 210 520 236 470L230 420H120Z" fill="#5f5a58" opacity=".55" filter="url(#s)"/></g>'
    wing='<path d="M206 500C280 470 372 540 402 690C350 712 300 690 262 650C226 612 196 560 206 500Z" fill="url(#b)"/>'+''.join(f'<path d="M{a} {b}q{c} {e} {f} {h}" stroke="#b9afa0" stroke-width="5" fill="none" stroke-linecap="round"/>' for a,b,c,e,f,h in ((246,560,40,14,60,54),(270,610,40,10,64,46),(236,524,50,4,86,44)))
    neck='<path d="M176 500C120 440 206 372 190 292C182 250 176 226 178 190" stroke="url(#n)" stroke-width="50" fill="none" stroke-linecap="round"/>'
    beak='<path d="M150 150C90 156 44 170 14 190C60 204 110 202 160 196Z" fill="url(#z)"/><path d="M22 189C70 184 110 182 156 178" stroke="#7a4f20" stroke-width="5" fill="none" stroke-linecap="round"/>'
    head='<circle cx="196" cy="150" r="80" fill="url(#h)"/><path d="M130 105C150 58 244 54 264 108C230 90 166 88 130 105Z" fill="url(#r)"/>'
    eye=''.join(f'<circle cx="{x}" cy="152" r="21" fill="#fff"/><circle cx="{x-6}" cy="156" r="9" fill="#17181d"/><path d="M{x-23} 152A23 23 0 0 1 {x+23} 152Z" fill="#d9cfbd"/><path d="M{x-25} 152H{x+25}" stroke="#26262c" stroke-width="6" stroke-linecap="round"/>' for x in (166,226))
    return d+leg+tail+body+wing+neck+beak+head+eye
def xianhe(c,x,z,h=2.1,y=0.,rot=0.): # 站在场景里的仙鹤，脚下有影子
    from riyue import _soft
    c.w.bill(_soft('xianhe',460,900,_hesvg()),x,z,h*460/900,h,c.cam,y=y-.02*h,fl=37,L=(1.,0),out=c.out,rot=rot,piv=(0,0),key=-.2,ground=y+.01); __import__('real').blob(c,x,y,z,h*.62)
