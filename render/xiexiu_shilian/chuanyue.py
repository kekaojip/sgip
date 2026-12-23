# -*- coding: utf-8 -*-
"""《这段我看过》的人和道具：穿越者（现代衣服、短发）、窗口大姐、卖板凳的大妈、韩立、大厅窗口、号纸、长队、风油精"""
import math,numpy as np,cv2
import people,soft
from leng import *
from leng import _svg,_big,_svgn
C=people.CAST
def _c(n,cloth,light,hair='#2b2a30',cut='luan',top='hood',**k): C[n]=dict(dict(cloth=cloth,light=light,belt=cloth,tie=hair,hair=hair,cut=cut,top=top,c1=cloth,c2=light),**k)
_c('ni','#d9532c','#ee7a44',hair='#33262a',cut='song',top='wei') # 你：橘红连帽卫衣、青绿双肩包、蓬松短发。用户嫌灰蓝那版「差劲，像贴图」：跟天一个色，衣服没褶子没厚度
_c('cy1','#d9704a','#ee946c',top='tee',cut='mao',cap='#3a5f9a'); _c('cy2','#5f8f5a','#7fae78',top='gezi',cut='ping',glass=1); _c('cy3','#e39ab0','#f3bccb',cut='wei',hair='#4a3028')
_c('cy4','#3a4258','#525b76',top='xifu',cut='ping'); _c('cy5','#e8c95a','#f4dd86',top='shui',cut='luan',hair='#3a322c'); _c('cy6','#8a6fb0','#a98fcb',cut='wei',hair='#2a2630',glass=1)
_c('dajie','#34507c','#4a6a9a',top='zhifu',cut='juan',hair='#5a3a2c',glass=1); _c('dama','#b5523f','#d0735c',top='weiqun',cut='jin',hair='#6b625a')
C['hanli']=dict(cloth='#3f6f86',light='#5d8da2',belt='#26404e',hair='#25262b',tie='#26404e',tan=.34)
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
        if cut=='luan': P('M-24 -36L-30 -56L-12 -46L-6 -66L4 -49L18 -63L18 -44L34 -50L30 -28Z',h)
        return
    # 前面的头发：顺着头顶一整片，刘海各不一样
    if cut=='song': return song(P,x,h)
    base='M-41 6C-48 -46 -18 -52 2 -51C34 -50 47 -24 40 6'
    fr=dict(luan=f'L36 -8L{27+x} -17L{20+x} -7L{10+x} -20L{0+x} -8L{-11+x} -20L{-20+x} -7L{-29+x} -16L-36 -2Z',ping=f'C38 -12 30 -20 {x} -21C-28 -20 -36 -12 -41 6Z',wei=f'C36 -18 22 -24 {6+x} -25C-6 -14 -24 -8 -37 -4Z',juan=f'C38 -14 26 -22 {8+x} -24C{-6+x} -12 -26 -8 -38 0Z',mao=f'L37 -12Q0 -22 -37 -12Z',jin='L38 -14Q0 -26 -38 -14Z')[cut]
    P(base+fr,h)
    if cut=='luan': P('M-12 -48L-20 -62L-3 -52L4 -65L12 -50L25 -58L24 -44Z',h); P('M-26 -34Q-12 -46 6 -44',None,'#8f959f',1.4,.55)
    if cut=='ping': P('M-27 -34Q-10 -47 14 -43',None,'#8f959f',1.4,.5)
    if cut=='juan': [O(-30+i*12,-36-9*math.sin((i+.6)/6*math.pi),11,10,h) for i in range(6)]; [P(f'M{-32+i*12} {-38-9*math.sin((i+.6)/6*math.pi):.0f}q5 -6 10 0',None,'#a06a4c',1.5,.8) for i in range(6)]
    if cut=='wei': P('M-24 -36Q-8 -47 12 -44',None,'#a58a78',1.4,.6)
    if cut=='mao': f=c['cap']; P('M-42 -12C-46 -50 -16 -56 0 -56C28 -56 46 -40 42 -12Q0 -24 -42 -12Z',f); P(f'M{-6+x} -19Q{30+x} -26 {52+x} -8Q{30+x} -12 {2+x} -11Z','#2c4a7c'); P('M-28 -36Q-14 -50 4 -50',None,'#8fb0dc',2,.7)
    if cut=='jin': f='#d8b44a'; P('M-43 0C-48 -48 -18 -56 0 -56C30 -56 48 -34 43 0C40 -16 24 -27 0 -27S-40 -16 -43 0Z',f); [O(-26+i*13,-41-6*math.sin((i+.5)/5*math.pi),2.6,2.6,'#fff6dc',op=.9) for i in range(5)]; P('M-40 -4L-58 6L-48 12Z',f); P('M-41 0L-52 22L-42 16Z','#b8943a')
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
def _raw(G,E,s): G('">'+s+'<g transform="'); E(); E()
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
def dress(who):
    c=C[who]; a,b,t=c['c1'],c['c2'],c['top']
    def f(P,O,ink,G,E): # 盖在长衫上的现代上衣
        B='M-20 -99Q0 -108 18 -98Q25 -74 23 -46Q0 -40 -23 -46Q-25 -76 -20 -99Z'; P(B,a); P('M-20 -99Q0 -108 18 -98Q22 -86 22 -74Q0 -92 -19 -62Q-24 -78 -20 -99Z',b,op=.75)
        if t=='hood': P('M-19 -99Q-2 -84 17 -98Q10 -76 -2 -78Q-14 -78 -19 -99Z',b); P('M-7 -84v13M5 -84v13',None,'#f4f1e8',1.8); P('M-14 -62h26l4 13h-34Z',b); P('M-23 -49Q0 -43 23 -49V-44Q0 -38 -23 -44Z',b)
        if t=='tee': [P(f'M-23 {y}Q0 {y+6} 23 {y}',None,'#fbf3e4',4.5) for y in(-84,-70,-56)]
        if t=='gezi': [P(f'M{x_} -99V-45',None,'#dfe8d2',2,.8) for x_ in(-14,-4,6,15)]; [P(f'M-23 {y}Q0 {y+5} 23 {y}',None,'#2f4a3a',2.4,.8) for y in(-88,-74,-60)]; P('M-8 -101L0 -88L8 -101Z','#fbf7ee')
        if t=='xifu': P('M-9 -102L0 -66L9 -102Z','#fbf7ee'); P('M-3 -96L3 -96L4 -74L0 -68L-4 -74Z','#c8453a'); P('M-9 -102L-16 -90L0 -62L16 -90L9 -102L0 -68Z',b)
        if t=='shui': [O(x_,y,3,3,'#fffaf0',op=.95) for x_,y in((-14,-86),(-3,-76),(10,-88),(14,-68),(-12,-62),(2,-56),(-18,-72))]; P('M0 -100V-45',None,'#c9a63a',1.6)
        if t=='zhifu': P('M-10 -102L0 -88L10 -102L6 -80L0 -84L-6 -80Z','#e8534a'); P('M0 -84V-45',None,'#223a5c',1.6); P('M7 -76h10v5h-10Z','#e8c65a')
        if t=='weiqun': P('M-14 -86H12L17 -44H-19Z','#f0e6d0'); P('M-14 -86L-17 -100M12 -86L15 -99',None,'#f0e6d0',3); P('M-9 -66h16v12h-16Z','#dcc79c')
    return f
for w in ('dajie','dama')+QUE: people.LOOK[w]=dict(beltItems=dress(w))
people.LOOK['ni']=dict(beltItems=weiyi(C['ni']),back=bao)
def beimian(P,O,ink,G,E): # 背面：整个双肩包
    _wy(P,O,ink,G,E); P('M-20 -99C-14 -106 14 -106 19 -98C24 -84 24 -66 22 -50Q0 -42 -22 -50C-24 -66 -25 -86 -20 -99Z','#0f4a4c'); P('M-19 -100C-13 -107 13 -107 18 -99C22 -86 22 -68 20 -52Q0 -45 -20 -52C-22 -68 -23 -86 -19 -100Z','#1f8a86'); P('M-16 -99C-10 -104 4 -104 9 -100C2 -92 -10 -84 -19 -82C-20 -90 -19 -95 -16 -99Z','#5cc4b4',op=.5); P('M-14 -74Q0 -78 14 -74L15 -55Q0 -50 -15 -55Z','#176a69'); P('M-14 -74Q0 -78 14 -74',None,'#8fe0d0',1.4,.8); P('M-19 -84Q0 -78 20 -84',None,'#0f4a4c',1.6)
_wy=people.LOOK['ni']['beltItems']; _ps=soft.person
def _per(g,who,o,*a): return _ps(g,who,dict(o,beltItems=beimian,back=None) if who=='ni' and o.get('rear') else o,*a)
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
