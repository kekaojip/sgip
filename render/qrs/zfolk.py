# -*- coding: utf-8 -*-
"""七日杀：主角和丧尸。圆头小人，脸型、身形照 people.py；造型全部原创。脚底是原点，头心在 -135，全高 185 单位 = 1.75 米"""
from world import *
K='#33282b'; WH='#fffdf4'; DG=57.29578
CW,CH,FX,FY,FK=620,440,310,420,300/185
def q_(v,s=.06): return round(round(v/s)*s,3)
def folk(who,o,sc=2.2):
    o=dict(o)
    for k in ('armL','armR','tilt','lean'):
        if k in o: o[k]=q_(o[k])
    return live(('z',who,key_(o)),lambda:svgimg(CW,CH,lambda g:draw(g,who,FX,FY,FK,o),sc),220)
def put_man(w,who,x,z,cam,out,y=0.,flip=False,rot=0.,dy=0.,L=(1.06,.05),size=1.,key=0.,**o):
    k=1.75/300*size; w.bill(folk(who,o),x,z,CW*k,CH*k,cam,y=y-(CH-FY)*k+dy,ground=y,fl=1,L=L,flip=flip,rot=rot,piv=(0,((CH-FY)+150)*k if rot else (CH-FY)*k),out=out,key=key)
# 丧尸：皮肤、裤子、鞋
SK=dict(gong=('#b9cba0','#8ea27a'),hushi=('#c3cfb4','#94a58a'),pang=('#b4c79c','#869c74'),ban=('#c0c8ae','#929c82'),hua=('#adc5a6','#7f9b7c'),nai=('#bfc6a2','#8f966f'),jing=('#b3c78e','#7f9a5c'),jian=('#cfd0c4','#9c9c94'),zhi=('#b9b596','#8c8566'),pa=('#b3b596','#858a66'))
NAME=dict(you='你',gong='工地工人',hushi='护士',pang='花衬衫游客',ban='西装男',hua='滑板混混',nai='大块头大妈',jing='胖警察',jian='尖叫女',zhi='蜘蛛丧尸',pa='爬行者')
def draw(g,who,x,y,k,o):
    out=[]; z=who!='you'; sk,sk2=SK.get(who,(WH,'#dfd3c0')); t=o.get('t',0)
    def P(d,f=None,b=None,w=1,op=1): mute[0] or out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1): mute[0] or out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a:.2f}" ry="{b_:.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w}" opacity="{op}"/>')
    G=lambda s:out.append(f'<g transform="{s}">'); E=lambda:out.append('</g>')
    def lg(a,b): i=g.id(); g.d.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'); return f'url(#{i})'
    coat=dict(you=('#4fa3ad','#2f7482'),gong=('#6f8fb0','#4d6a8a'),hushi=('#7fb0cf','#4f80a3'),pang=('#e2734e','#b84a3a'),ban=('#5d6070','#3c3f4e'),hua=('#8a6fb0','#5f4a86'),nai=('#b07aa8','#7a4e7c'),jing=('#5a7196','#3b4d70'),jian=('#e6e0d0','#b5ab98'),zhi=('#8a7a5a','#5f5540'),pa=('#a85a4a','#703a34'))[who]
    pant=dict(you='#5b5348',gong='#56658a',hushi='#6a9ab8',pang='#c9b27a',ban='#4a4d5c',hua='#6d7a5a',nai='#bfc6a2',jing='#39445c',jian='#cfd0c4',zhi='#5d6a7a',pa='#4d5a70')[who]; shoe=dict(you='#8a5236',gong='#a8763e',hushi='#e9eeea',pang='#d9a441',ban='#33303a',hua='#d8503f',nai='#b86a6a',jing='#2c2a30',jian='#cfd0c4',zhi='#b9b596',pa='#33303a')[who]
    C=lg(*coat); fat={'pang':1.36,'nai':1.42,'jing':1.42}.get(who,1.); lo_=o.get('lounge'); low=who in('zhi','pa') or lo_; mute=[low]
    # 腿
    s_=o.get('step',None); st=0 if s_ is None else math.sin(s_)
    G(f'rotate({o.get("lean",0)*DG:.2f})')
    G(f'translate(0 {0 if s_ is None else -abs(math.cos(s_))*4:.1f})')
    for j in (-1,1):
        u=12*j*fat+st*j*20; kn=(j*10*fat+u)/2+(6 if z else 2); ly=0 if s_ is None else max(0,st*j)*-9
        d=f'M{j*10*fat} -52Q{kn} -30 {u} {-10+ly}'; P(d,None,K,15); P(d,None,pant,10.5); bare=z and (((who in('gong','ban') and j<0) or who=='jian'))
        if z: P(f'M{u-6} {-19+ly}l4 5l3 -5l4 5l3 -5',None,K,1.6)
        if bare: P(f'M{u} {-14+ly}v8',None,K,9.5); P(f'M{u} {-15+ly}v8',None,sk,5.5); O(u+4,-5+ly,10,5,sk,K,2); P(f'M{u+10} {-8+ly}v4',None,K,1.2)
        else: P(f'M{u-7} {-13+ly}h12q10 3 11 11h-23Z',shoe,K,2.2); P(f'M{u-7} {-2.500+ly}h23',None,'#f3ead6',1.8)
    E()
    def arm(x,a,hand,front):
        G(f'translate({x} -88) rotate({a*DG:.2f})')
        if who in('pang','hushi','hua','jing','nai','jian') or (z and front and who=='gong'): # 短袖，露着胳膊
            P('M-6.500 12L7 12L7 38L-6 38Z',sk,K,2.2); P('M-10 -4Q0 -11 10 -3L13 17l-5 -3l-4 5l-5 -4l-5 4l-5 -3Z',C,K,2.2); P('M2 25h6M3 31h5',None,sk2,1.8)
        else: P('M-10 -4Q0 -11 10 -3L12 36H-11Z',C,K,2.2); P('M-3 8Q-4 20 -2 30M5 9Q8 19 6 30',None,K,1.1,.5); P('M-12 29h25v8h-25Z',mix(coat[0],'#fff6dc',.35),K,1.6) if not z else P('M-11 34l4 5l4 -5l4 6l4 -6l4 5l3 -6',coat[1],K,1.6)
        if hand=='spear': G('translate(1 43) rotate(%g)'%o.get('spa',-96)); P('M-2.800 -64h5.600v150h-5.600Z','#a97c4c',K,2); P('M-2.800 -20h5.600M-2.800 -10h5.600',None,K,1.2); P('M-9 84Q0 78 9 84L0 122Z','#cfd8da',K,2.2); P('M0 86v28',None,'#8b979c',1.6); P('M-5 72h10v12h-10Z','#d9c79a',K,1.6); P('M-5 76h10M-5 80h10',None,'#8a6a44',1.2); E()
        if hand=='wrench': G('translate(1 45) rotate(-8)'); P('M-4 -8h8v40q10 4 8 16l-6 -1v-7h-12v7l-6 1q-2 -12 8 -16Z','#b9c3c6',K,2); P('M0 0v28',None,'#8b979c',2); E()
        if hand=='torch': G('translate(0 47) rotate(-6)'); P('M-5 -6h10v24h-10Z','#3b4148',K,2); P('M-5 18h10l5 11h-20Z','#d8b13e',K,2); O(0,30,9,3,'#fff6cf',K,1.4); E()
        if hand=='can': G('translate(2 46) rotate(%g)'%o.get('canr',60)); G('scale(-1 1)'); P('M-16 6L-16 44Q-16 48 -12 48H18Q22 48 22 44V8L14 -2H-8Z','#d8553f',K,2.3); P('M-10 16L16 40M16 16L-10 40',None,'#8f2f2a',3); P('M-10 -2v-7h20v7',None,K,3); P('M14 -2l9 -9l6 6l-8 9Z','#e0b040',K,1.8); E(); E()
        if z: P('M-6 38Q-9 46 -6 53l3 -5l1 8l4 -7l3 7l2 -8l4 4Q12 44 7 38Z',sk,K,2)
        else: O(1,43,8,8.600,WH,K,2.2); P('M-1 41q4 0 5 3',None,K,1,.6)
        E()
    fr=o.get('fr'); 
    if not fr: arm(16*fat,o.get('armR',-1.35 if z else -.25),o.get('handR'),False)
    if who=='you': P('M-30 -104Q-36 -82 -20 -78H22Q36 -84 28 -104Z','#2b6470',K,2.4) # 兜帽堆在脖子后面
    # 身子
    if who=='pang': P('M-24 -98Q0 -108 22 -97Q40 -80 41 -62Q42 -42 28 -37Q0 -30 -29 -37Q-40 -46 -38 -66Q-36 -84 -24 -98Z',C,K,2.6); P('M14 -60Q26 -54 33 -60Q38 -42 24 -38Q10 -34 2 -36Q14 -46 14 -60Z',sk,K,1.8); O(23,-46,2,2.6,K); [(P(f'M{a} {b}q-7 -6 -3 -10q4 -1 4 5q4 -7 8 -3q1 6 -5 7q4 5 -1 7q-5 0 -3 -6Z','#f7df8a',K,.9)) for a,b in ((-20,-80),(4,-82),(-26,-56),(-6,-58),(-12,-40),(24,-74))]; P('M2 -101Q10 -80 8 -60',None,K,1.6)
    elif who=='nai': P('M-24 -98Q0 -108 22 -97Q42 -80 42 -62Q44 -44 50 -24l-10 6l-9 -6l-10 7l-11 -6l-10 6l-10 -6l-11 6l-9 -6l-12 4l-8 -7Q-42 -46 -40 -64Q-36 -84 -24 -98Z',C,K,2.6); P('M-12 -101Q2 -82 14 -100Z',sk,K,1.7); P('M-40 -60Q0 -48 42 -60',None,'#f0c24a',5); P('M-40 -62.500Q0 -50.500 42 -62.500M-40 -57.500Q0 -45.500 42 -57.500',None,K,1.1); [O(a,b,3.8,3.8,'#f4dfe8',K,.8) for a,b in ((-26,-78),(-6,-76),(18,-80),(30,-70),(-30,-42),(-10,-36),(12,-40),(32,-36))]; P('M2 -44q12 4 10 16q-10 4 -14 -4Z','#7a2c2c',op=.55)
    elif who=='jing': P('M-24 -98Q0 -108 22 -97Q44 -78 46 -58Q46 -38 28 -34Q0 -27 -30 -34Q-44 -42 -42 -62Q-38 -84 -24 -98Z',C,K,2.6); P('M6 -62Q20 -70 36 -58Q42 -40 26 -35Q8 -31 -2 -37Q-4 -52 6 -62Z',sk,K,1.8); [O(a,b,q,q,'#cfe07a',K,1.3) for a,b,q in ((10,-50,5),(22,-55,6.500),(30,-46,4.5),(18,-41,5))]; P('M-8 -101L2 -84L12 -99',None,K,2); P('M-1 -88l5 -1l3 22l-4 6l-5 -6Z','#2b3348',K,1.4); P('M-26 -86l6 3l6 -3l-1 11l-5 5l-5 -5Z','#e8c24e',K,1.5); P('M-42 -44Q-20 -34 2 -36',None,'#2c2a30',6)
    elif who=='jian': P('M-18 -97Q0 -106 16 -96L20 -70Q30 -46 36 -16l-8 7l-8 -8l-8 8l-9 -7l-8 8l-9 -8l-9 6l-8 -8Q-26 -50 -20 -70Z',C,K,2.5); P('M-14 -60Q-18 -36 -22 -18M0 -62Q0 -38 0 -18M12 -60Q18 -40 22 -18',None,K,1.1,.5); P('M-10 -50l14 3l-2 22l-14 4l-6 -12Z','#7a2c2c',op=.4); P('M-30 -22l30 4l34 -6l-6 12l-20 -4l-20 4Z','#5d4c3c',op=.3)
    elif who=='hushi': P('M-20 -97Q0 -108 18 -96L24 -68L27 -36l-8 4l-8 -5l-8 5l-8 -4l-9 5l-9 -4l-9 2L-21 -68Z',C,K,2.5); P('M-8 -100L3 -82L14 -99',None,K,2); P('M-6 -100L3 -86L12 -99Z',sk,K,1.6); [P(f'M{a} {b}q4 -4 8 0q-4 5 -8 0',None,'#d9eaf2',1.5) for a,b in ((-18,-84),(10,-72),(-14,-60),(4,-54),(-20,-46),(14,-48))]; P('M-12 -97Q-16 -70 2 -66Q16 -66 12 -97',None,'#33303a',3.4); O(2,-63,5,5,'#c3c8ca',K,1.6); P('M-18 -58l12 4l-2 14l-12 2Z','#7a2c2c',op=.5); P('M10 -46v7h9v-7',None,K,1.2)
    elif who=='ban': P('M-20 -97Q0 -108 18 -96L22 -68L27 -36L16 -33l-8 4l-8 -5l-9 5l-17 -5L-21 -68Z',C,K,2.5); P('M-8 -101L4 -58L14 -99Z','#efe8d4',K,1.8); P('M1 -90l7 -1l3 8l1 30l-6 9l-7 -8l2 -30Z','#b9433b',K,1.8); P('M2 -76l8 -4M1 -65l9 -4',None,'#f0c8a0',2); P('M-12 -101L-16 -78L4 -56M16 -98L21 -78L4 -56',None,K,2); P('M4 -56V-32',None,K,1.6); O(8,-48,1.8,1.8,'#d8b56c',K,.8); P('M-22 -60l10 4l-3 13l-10 -1Z','#7a2c2c',op=.55); P('M14 -44l9 -2M15 -41l8 -2',None,'#8d90a0',1.2)
    elif who=='hua': P('M-20 -97Q0 -108 18 -96L23 -68L26 -37l-9 5l-8 -5l-9 5l-9 -5l-9 5l-11 -5L-21 -68Z',C,K,2.5); O(2,-74,12,11,'#f2e3b0',K,1.6); P('M-4 -78l5 5m0 -5l-5 5M4 -78l5 5m0 -5l-5 5M-3 -67q5 -4 10 0',None,K,1.7)
    elif who=='gong': P('M-20 -97Q0 -108 18 -96L23 -68L27 -38Q0 -31 -28 -38L-21 -68Z',C,K,2.5); P('M-21 -97L-9 -102L-4 -66L-4 -36L-27 -38L-21 -68ZM18 -96L9 -100L9 -66L10 -35L26 -38L23 -68Z','#ef8a36',K,2); P('M-25 -60L-4 -57M9 -57L25 -60M-26 -50L-4 -47M9 -47L26 -50',None,'#f6eeb0',4.6); P('M-27 -38l5 5l5 -4l5 5l6 -5',coat[1],K,1.6)
    else: # 你：连帽卫衣，自己用轮胎皮做的护肩，皮带上别着扳手
        P('M-20 -97Q0 -109 18 -96L22 -72L28 -38Q0 -31 -28 -38L-21 -72Z',C,K,2.5); P('M-13 -54Q2 -60 18 -54L21 -42Q2 -36 -17 -42Z',mix(coat[1],'#ffffff',.08),K,1.7); P('M-10 -54l-5 11M15 -54l4 11',None,K,1.2,.7); P('M-9 -98Q0 -88 12 -98',None,K,2); P('M-3 -92v14M7 -92v11',None,'#f3ead6',2.6); P('M-3 -92v14M7 -92v11',None,K,.7,.6)
        P('M-24 -96L-18 -100L23 -58L20 -50Z','#6b4a34',K,1.8); P('M-14 -90l3 -3M-4 -80l3 -3M6 -70l3 -3',None,'#d9b36a',1.8)
        P('M-26 -44Q0 -36 26.500 -44L28 -37Q0 -29 -28 -37Z','#6b4a34',K,1.8); P('M0 -42h9v8h-9Z','#d8b56c',K,1.5)
        if o.get('handR')=='wrench': mute[0]=True
        G('translate(-17 -38) rotate(12)'); P('M-3 -8h6v22q7 3 6 11l-4 -1v-5h-10v5l-4 1q-1 -8 6 -11Z','#b9c3c6',K,1.6); E(); mute[0]=low
    if z and who in('gong','hua','pang'): P('M-16 -80l10 -3l5 8l-5 11l-11 -3Z','#7a2c2c',op=.5); P('M4 -56q8 -2 9 6q-4 8 -10 4Z','#7a2c2c',op=.45)
    if fr: arm(16*fat,o.get('armR',-1.35),o.get('handR'),False)
    arm(-17*fat,o.get('armL',-1.15 if z else .2),o.get('handL'),True)
    if who=='you': G(f'translate(-17 -92) rotate({o.get("armL",.2)*DG*.5:.1f})'); P('M-15 9Q-17 -10 0 -13Q15 -12 14 7Q0 14 -15 9Z','#3d4147',K,2.3); P('M-12 -3l6 4l-5 6M-3 -10l3 8l-4 11M6 -10l0 9l-2 10M12 -4l-5 4l3 7',None,'#7d838a',1.8); E()
    mute[0]=False
    if who=='zhi': # 四脚着地，弓着背
        limbs=((-52,-58,-72,-34,-58,-4,0),(30,-62,52,-40,44,-4,1)); st2=math.sin(s_ or 0)*6
        for a1,b1,a2,b2,a3_,b3,h in limbs: d=f'M{a1} {b1}L{a2} {b2}L{a3_+st2} {b3}'; P(d,None,K,13); P(d,None,sk2,8.500)
        P('M-60 -50Q-62 -82 -30 -88Q6 -96 36 -74Q40 -56 22 -50Q-14 -40 -44 -36Q-58 -38 -60 -50Z',sk,K,2.6); P('M-44 -84l4 -9l6 7M-26 -89l5 -9l6 8M-7 -91l6 -8l5 9M12 -87l7 -6l3 9',sk,K,2); P('M-24 -50Q-18 -62 -26 -74M-10 -53Q-4 -66 -11 -79M5 -54Q11 -66 5 -78',None,sk2,2.6); P('M-62 -52Q-60 -74 -42 -84L-32 -66L-36 -36L-52 -34Z',lg('#5d7290','#3d4c66'),K,2.3)
        for a1,b1,a2,b2,a3_,b3 in ((-46,-44,-34,-22,-44,-4),(20,-58,10,-30,24,-4)): d=f'M{a1} {b1}L{a2} {b2}L{a3_-st2} {b3}'; P(d,None,K,14); P(d,None,sk,9.5); P(f'M{a3_-st2-5} -7l-2 6l5 -2l3 4l4 -4l5 3l-1 -7Z',sk,K,1.8)
        for x_ in (-58+st2,44+st2): P(f'M{x_-5} -7l-2 6l5 -2l3 4l4 -4l5 3l-1 -7Z',sk2,K,1.8)
    if who=='pa': # 只剩上半截，拿手扒着走
        P('M-96 -8Q-84 -20 -62 -22L-58 -6Q-78 2 -96 -8Z','#7a2c2c',K,2); P('M-92 -9l-10 -2M-90 -5l-9 4',None,K,2); P('M-70 -6Q-72 -34 -38 -40Q0 -50 24 -36Q30 -16 18 -6Q-20 2 -70 -6Z',C,K,2.6); P('M-70 -22l6 4l-5 5l6 5',None,K,1.8); P('M-40 -26l12 3M-30 -14l14 2',None,K,1.3,.6)
        for d,c_ in (('M4 -30Q34 -44 56 -8',sk2),('M-10 -22Q8 -6 34 -6',sk)): P(d,None,K,14); P(d,None,c_,9.5)
        for x_ in (58,38): P(f'M{x_-6} -9l14 -1l3 4l-5 0l3 4l-6 -1l-1 3l-8 -3Z',sk,K,1.8)
    if lo_: # 躺在折叠椅上，脚翘在油桶上
        b_=o.get('bounce',0.)
        P('M54 -30h34v30h-34Z','#d8553f',K,2.3); P('M60 -24l22 18M82 -24l-22 18',None,'#8f2f2a',2.6); P('M60 -30v-5h14v5',None,K,2.6)
        for d in ('M-36 -58L20 -1','M30 -27L-30 -1'): P(d,None,K,8); P(d,None,'#b9c3c6',4.4)
        G(f'translate(0 {b_*5:.1f})')
        ARM0=len(out)
        for d,c_ in (('M-34 -82Q-70 -92 -66 -112Q-60 -126 -44 -122',coat[1]),): P(d,None,K,19); P(d,None,c_,14)
        ARM1=len(out)
        P('M-54 -84L-44 -90L-8 -32L32 -34L34 -25L-14 -22Z','#e9ddc0',K,2.3); P('M-48 -82L-12 -26M-12 -26L33 -29',None,'#c8493e',4)
        if o.get('empty'): E(); E(); g.add(f'<g transform="translate({x} {y}) scale({k})">'+''.join(out).replace(''.join(out[ARM0:ARM1]),'')+'</g>'); return
        for d,f_ in (('M2 -36Q26 -62 40 -50L64 -38',0),('M4 -32Q30 -54 46 -44L72 -38',4)): P(d,None,K,15.5); P(d,None,pant,11)
        for x_ in (63,73): P(f'M{x_-6} -31L{x_-5} -52Q{x_+3} -57 {x_+7} -50L{x_+9} -31Z',shoe,K,2.2); P(f'M{x_-6} -31h15',None,'#f3ead6',2)
        P('M-46 -74Q-40 -94 -20 -86Q4 -66 16 -44Q16 -28 2 -26Q-18 -26 -26 -40Z',C,K,2.5); P('M-38 -84L6 -34',None,K,8); P('M-38 -84L6 -34',None,'#6b4a34',5); P('M-16 -30Q4 -34 14 -42',None,'#6b4a34',5)
        E()
    # 头
    if lo_: P('M-10 -84Q26 -86 22 -108Q18 -122 4 -120',None,K,19); P('M-10 -84Q26 -86 22 -108Q18 -122 4 -120',None,coat[0],14)
    G(f'translate({-24 if lo_ else dict(zhi=44,pa=30).get(who,4 if z else 0)} {-120+5*o.get("bounce",0.) if lo_ else dict(zhi=-84,pa=-62).get(who,-135)}) rotate({o.get("tilt",.1 if z else 0)*DG:.2f})'); i=g.id(); a3=(mix(sk,'#ffffff',.28),sk,sk2) if z else ('#fffdf4','#f7f2e6','#dfd3c0')
    g.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="46" fx="-14" fy="-14"><stop offset="0" stop-color="{a3[0]}"/><stop offset=".68" stop-color="{a3[1]}"/><stop offset="1" stop-color="{a3[2]}"/></radialGradient>'); F=f'url(#{i})'
    H='#2d2a33'; hl='#80808f'
    def tuft(x,y,a,l,w,c=H): G(f'translate({x} {y}) rotate({a})'); P(f'M{-w} 6Q{-w*.5} {-l*.6} {w*.5} {-l}Q{w*.9} {-l*.4} {w} 6Z',c,K,2); E()
    if who=='you': [tuft(*a) for a in ((-28,-26,-52,18,10),(-14,-37,-26,20,10),(2,-41,4,22,11),(18,-36,30,19,10),(31,-24,56,16,9))]
    if who=='nai': [O(x,y,12,11,'#b0633f',K,2) for x,y in ((-36,-8),(-34,-24),(-22,-36),(-6,-43),(11,-43),(26,-34),(36,-21),(-38,9))]
    if who=='hushi': O(-16,-42,15,13,'#8a4a34',K,2.3); P('M-26 -46q8 -8 18 -3',None,'#c98a64',1.5)
    if who=='jian': P('M-34 -20Q-60 20 -50 78l8 -6l5 10l8 -9l8 8l5 -14Q-10 40 -6 20Z','#25222c',K,2.2); P('M30 -14Q50 20 44 66l-7 -5l-5 8l-6 -10Q24 34 24 10Z','#25222c',K,2.2); P('M-44 10Q-48 40 -42 64M-32 14Q-34 44 -28 66',None,'#6a6478',1.4)
    if who=='hua': P('M-38 -14Q-50 4 -44 22q7 -2 8 -8l5 8l4 -18Z','#d8b13e',K,2)
    O(0,0,41,40,F,K,2.6)
    if z: O(-38,8,6,8,sk,K,2); P('M-42 4l5 3l-4 4',None,K,1.3)
    else: O(-38,8,6,8,WH,K,2); P('M-41 6q4 -3 5 1t-2 5',None,K,1,.6)
    if who=='you':
        P('M-41 4C-50 -38 -22 -48 2 -46C28 -47 45 -28 40 -4L33 -17L25 -10L17 -23L7 -12L-3 -25L-13 -11L-22 -21L-32 4Z',H,K,2); P('M-33 -12C-28 -30 -14 -37 4 -37',None,hl,1.3,.7)
        P('M-42 -13Q0 -36 41 -17L42 -25Q0 -45 -42 -21Z','#d8623c',K,2); G('translate(19 -32) rotate(8)'); P('M-10 -8h20v15h-20Z','#3d4147',K,2.2); O(1,-.5,7,6.500,'#fff3bf' if o.get('lamp',1) else '#cfd8da',K,1.8); O(-1,-2.5,2.4,2,'#ffffff'); E()
        O(-17,16,7,4.4,'#f2a58f',op=.5); O(33,16,6,4.4,'#f2a58f',op=.5)
    elif who=='gong': P('M-39 -12Q-36 8 -33 10L-28 -10Z','#6b5238',K,1.6); P('M-41 -15Q-40 -52 2 -52Q40 -50 41 -19Z',lg('#ffd84e','#dc9a20'),K,2.6); P('M-46 -13Q0 -28 52 -15Q56 -22 46 -24Q0 -36 -43 -22Q-50 -18 -46 -13Z',lg('#ffd84e','#e2a428'),K,2.4); P('M-8 -51Q2 -60 14 -51L16 -31Q2 -35 -8 -32Z','#f7c437',K,2); P('M-30 -26Q-28 -42 -14 -46',None,'#fff6c4',3,.9); P('M22 -47l5 8l-5 4l7 7',None,K,1.8)
    elif who=='hushi': P('M-40 2C-46 -40 -14 -46 4 -45C28 -45 44 -24 38 -4Q32 -22 14 -28Q-6 -14 -30 -14Z','#8a4a34',K,2.2); P('M-32 -18C-26 -34 -12 -39 4 -38',None,'#c98a64',1.6)
    elif who=='pang': P('M-40 4Q-46 -18 -34 -24l4 12l-4 16Z','#6a4a36',K,1.8); P('M-41 -14Q-30 -22 0 -24Q30 -24 41 -16L44 -22Q50 -28 60 -20Q44 -4 0 -12Q-40 -10 -52 -20Q-50 -28 -41 -24Z','#e9d39a',K,2.2); P('M-33 -22Q-30 -52 0 -52Q32 -52 34 -23Q0 -32 -33 -22Z','#f0dcaa',K,2.4); P('M-33 -24Q0 -34 34 -25L33 -34Q0 -42 -32 -33Z','#c8493e',K,1.6); P('M-22 -42q10 6 20 0M4 -46q10 5 18 2',None,'#b89a5c',1.4)
    elif who=='ban': P('M-41 2C-46 -30 -30 -42 -8 -44C22 -46 42 -28 39 -12Q20 -18 4 -34Q-14 -18 -32 -16Z','#4b3a34',K,2.2); P('M-34 -14C-30 -30 -18 -37 -4 -38',None,'#8d7a70',1.5); [P(d,None,K,2) for d in ('M4 -44q4 -12 12 -12','M-2 -44q-2 -10 2 -16')]
    elif who=='hua': P('M-41 -6Q-42 -48 2 -50Q42 -48 41 -12Q10 -24 -41 -6Z',lg('#e2584a','#a8352f'),K,2.5); P('M-38 -10Q-60 -10 -64 2Q-52 4 -36 0Z','#a8352f',K,2.2); O(2,-50,4,3,'#e2584a',K,1.6); P('M10 -24q4 -10 14 -10q8 2 8 12Z','#d8b13e',K,1.7)
    elif who=='nai': P('M-40 2C-44 -34 -20 -42 2 -42C26 -42 42 -26 38 -8Q20 -28 2 -28Q-20 -26 -40 2Z','#c27a4e',K,2); O(26,-38,8,6,'#e88aa8',K,1.6); O(38,-32,7,6,'#e88aa8',K,1.6); O(32,-35,3.4,3.4,'#f6dc8a',K,1); P('M-30 -18q8 -12 20 -15M-4 -36q14 0 22 6',None,'#e8b088',1.5)
    elif who=='jing': P('M-40 2Q-44 -18 -34 -22l5 12l-5 14Z','#4b3a34',K,1.7); P('M-40 -20Q-46 -50 2 -54Q50 -50 42 -20Q0 -32 -40 -20Z',lg('#4d6288','#2c3a56'),K,2.5); P('M-41 -14Q0 -30 42 -14L42 -24Q0 -38 -41 -24Z','#23293a',K,2); P('M6 -20Q34 -26 56 -8Q30 -12 6 -13Z','#23293a',K,2.2); P('M4 -46l5 4l6 -2l-1 9l-6 4l-5 -5Z','#e8c24e',K,1.4); [O(a,b,q,q,'#cfe07a',K,1.5) for a,b,q in ((-20,32,7),(-7,38,6),(30,33,6),(-31,24,4.500))]
    elif who=='jian': P('M-40 6C-48 -40 -18 -46 2 -46C28 -46 46 -28 40 2Q34 -18 18 -34Q8 -10 -14 4Q-8 -14 -8 -26Q-26 -14 -40 6Z','#25222c',K,2.2); P('M-30 -18C-24 -34 -10 -39 6 -39M22 -30q8 6 12 16',None,'#6a6478',1.4)
    elif who=='zhi': P('M-30 -26l3 -14M-22 -31l4 -13M8 -39l3 -11M18 -36l6 -9',None,K,2); P('M-20 -30q8 -8 18 -8',None,sk2,3); P('M12 -38q10 4 8 12l-9 -2Z','#8a3a34',K,1.4)
    elif who=='pa': P('M-40 0C-44 -30 -24 -42 -2 -42L4 -32L-6 -26L-2 -18Q-22 -18 -32 -8Z','#4b3a34',K,2); P('M10 -40q10 -2 18 8l-8 8l-11 -4Z','#8a3a34',K,1.4)
    lx,ly=o.get('look',(0,0)); e=o.get('eyes','open'); b=o.get('brow',0); m=o.get('mouth','z' if z else 'flat')
    if z:
        for n,u in enumerate((-4,25)):
            r1=9.5 if (n==0)^(who in('pang','ban','jing','zhi')) else 7.6; O(u,5,r1+3.4,r1+3.6,sk2,op=.95); (O(u,4,r1+6,r1+6,'#ffb03a',op=.35) if o.get('feral') else None); (O(u,4,r1,r1*1.08,'#4a2028',K,2) if who=='nai' and n else (O(u,4,r1,r1*1.08,'#ffb52e' if o.get('feral') else '#f7f0cf',K,2),O(u+2.4+lx,5+ly+(n*2-1)*1.6,2.1,2.6,'#7a241c',K,1.1)))
        P('M-13 -9q8 -4 15 0' if who!='gong' else 'M-14 -8l15 4',None,K,2.4); P('M19 -8q7 -4 13 1',None,K,2.4)
        if who=='ban': [O(u,4,12.5,12,None,K,2.2) for u in (-4,25)]; P('M8.500 3q2 -2 4 0M-17 2l-20 -2',None,K,2.2); P('M20 -3l6 6l-3 4l6 5' if who=='ban' else 'M-10 0l8 4l-2 5',None,K,1.1)
        if who in('pang','jing','zhi'): P('M2 22Q12 12 24 22Q26 37 13 38Q0 37 2 22Z','#5a2430',K,2.2); P('M5 21l3 5l3 -6l4 6l3 -5M6 35l3 -5l4 5l3 -4',WH,K,1.2); P('M20 34q4 6 1 12q-4 1 -4 -4Z','#b6dc5a',K,1.2)
        elif who=='jian': O(12,27,9,13,'#4a1a24',K,2.3); P('M6 18l3 4l3 -4l3 4l3 -4M7 36l3 -4l4 4l3 -4',WH,K,1.1)
        elif m=='o': O(13,27,7,8.5,'#5a2430',K,2.2); P('M8 22l3 4l3 -4l3 4',WH,K,1.1)
        else: P('M1 22Q14 17 27 23L25 33Q13 38 2 32Z','#5a2430',K,2.2); P('M4 21.500l2 5l4 -6ZM13 20l2 6l4 -5ZM8 34.500l3 -5l3 5.600ZM18 34l2 -5l3 3.500Z',WH,K,1)
        if who in('gong','hua','hushi'): P('M-31 14l12 8M-30 21l5 -7M-25 24l5 -7',None,'#4a3a3a',1.8) # 缝线
        if who in('pang','ban'): P('M-29 -6l-5 9l7 4',None,'#6f8a60',2.6,.8)
    else:
        for u in (-4,25):
            X,Y=u+lx,5+ly
            if e=='closed': P(f'M{X-8} {Y}q8 7 15 0',None,K,3)
            elif e=='happy': P(f'M{X-8} {Y+3}q8 -11 16 0',None,K,3.2)
            elif e=='half': P(f'M{X-8} {Y-3}h15',None,K,3); O(X,Y+1.5,3.6,3,K)
            elif e=='wide': O(u,5,9,12,'#fff',K,2.2); O(u+lx*.5,5+ly*.5,3,3.6,K)
            else: O(X,Y,3.8,7,K)
            if b: P(f'M{u-8} -11l15 {(-b if u<0 else b)*5}',None,K,3)
        if m=='flat': P('M6 23h11',None,K,2.8)
        elif m=='smile': P('M4 20q9 9 18 0',None,K,2.8)
        elif m=='grin': P('M0 18Q13 22 27 18Q25 35 13 35Q2 34 0 18Z','#7a2f2c',K,2.4); P('M3 20Q13 23 24 20L23 24Q13 27 4 24Z',WH)
        elif m=='o': O(12,25,5,6,'#7a3b32',K,2.2)
        elif m=='yell': P('M-6 19Q12 11 31 19Q33 39 12 41Q-7 39 -6 19Z','#7a2f2c',K,2.6); P('M-3 20Q12 14 28 20L26 25Q12 20 -1 25Z',WH,K,1.2); O(13,36,9,4,'#e88478')
        elif m=='grit': P('M-2 19Q12 15 27 19L26 31Q12 35 -1 31Z',WH,K,2.4); P('M-1 25.500Q12 29 26 25.500M5 18v13M12.500 17v16M20 18v13',None,K,1.5)
        if o.get('sweat'): P('M-27 -2Q-36 13 -29 17Q-21 16 -27 -2','#9fd6e4',K,1.6); P('M44 -8Q52 4 46 9Q38 8 44 -8','#9fd6e4',K,1.6)
    E(); E(); g.add(f'<g transform="translate({x} {y}) scale({k})">'+''.join(out)+'</g>')
