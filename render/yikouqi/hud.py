# -*- coding: utf-8 -*-
"""回合制的牌子：名字血条 pai、队伍小头像 dui、竹简招式 jian4、竖排招名 zhaoming、盖章字 zhang。都是叠在画面上的，c.post(lambda V: …)"""
from kit import pic,ov,SF
import people,math,numpy as np,cv2
IK='#231a18'
def _head(g,who,x,y,r,o=None,gray=False): # 圆框里的头像
    i=g.id(); o={**people.LOOK.get(who,{}),**dict(contact=0,armR=.1,armL=-.1,eyes='open',mouth='flat'),**(o or {})}; k=r/46.
    g.d.append(f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{r-3}"/></clipPath>'); g.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efe2bd" stroke="{IK}" stroke-width="9"/><g clip-path="url(#{i})"{" opacity=.55" if gray else ""}>'.replace('opacity=.55','opacity=".45"')); people.person(g,x,y+137*k,185*k,1,who,o); g.add(f'</g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{"#8b8578" if gray else "#ecc878"}" stroke-width="5"/>')
    if gray: d=r*.52; g.add(f'<path d="M{x-d} {y-d}L{x+d} {y+d}M{x+d} {y-d}L{x-d} {y+d}" stroke="#2a1512" stroke-width="13" stroke-linecap="round"/><path d="M{x-d} {y-d}L{x+d} {y+d}M{x+d} {y-d}L{x-d} {y+d}" stroke="#d8412f" stroke-width="7" stroke-linecap="round"/>')
def _bar(g,x,y,w,h,v,c1,c2,back='#3a2020'):
    i=g.id(); g.d.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'); g.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{back}" stroke="{IK}" stroke-width="5"/>')
    if v>.01: q=max(h,w*v); g.add(f'<rect x="{x+3}" y="{y+3}" width="{q-6:.1f}" height="{h-6}" rx="{h/2-3}" fill="url(#{i})"/><rect x="{x+12}" y="{y+6}" width="{max(1,q-30):.1f}" height="{h*.2:.1f}" rx="3" fill="#fff" opacity=".55"/>')
def pai(V,who,name,tag,hp,x,y,foe=False,b2=None,a=1.,o=None): # b2=(名,0~1,浅,深) 第二条：法力 / 金光罩
    W,H=690,196
    def d(g):
        c1,c2=('#7c2f2a','#3f1a1c') if foe else ('#2c5f66','#173339'); i=g.id(); g.d.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')
        g.add(f'<path d="M96 24H640L672 62V136L640 176H96Z" fill="url(#{i})" stroke="{IK}" stroke-width="8" stroke-linejoin="round" opacity=".95"/><path d="M100 34H635L661 66V132L635 166H100" fill="none" stroke="#ecc878" stroke-width="3.5"/><path d="M640 60q-20 0 -20 14t14 12M640 140q-20 0 -20 -14t14 -12" fill="none" stroke="#ecc878" stroke-width="3"/>')
        g.add(f'<text x="196" y="80" {SF} font-size="46" fill="#fff4d6" stroke="{IK}" stroke-width="8" paint-order="stroke">{name}</text>'); w=26*len(tag)+26; g.add(f'<rect x="{614-w}" y="46" width="{w}" height="38" rx="8" fill="#ecc878" stroke="{IK}" stroke-width="3.5"/><text x="{614-w/2}" y="75" {SF} font-size="26" text-anchor="middle" fill="#3a2418">{tag}</text>')
        c=('#a6ec8a','#3f9a4e') if hp>.5 else ('#ffd978','#dd8a1f') if hp>.2 else ('#ff9a80','#cf3324'); _bar(g,196,96,422,32,hp,*c)
        if b2: g.add(f'<text x="196" y="158" {SF} font-size="24" fill="#f6e2ae">{b2[0]}</text>'); _bar(g,196+26*len(b2[0]),139,422-26*len(b2[0]),20,b2[1],b2[2],b2[3],'#2a2622')
        _head(g,who,100,100,84,o)
    ov(V,pic(('pai',who,name,tag,round(hp,3),foe,b2 and (b2[0],round(b2[1],3)),str(o)),W,H,d,.90),x,y,a)
def dui(V,L,x,y,a=1.): # L [(人,倒了没)…]
    def d(g): [_head(g,w,46+i*84,46,36,None,dead) for i,(w,dead) in enumerate(L)]
    ov(V,pic(('dui',tuple(L)),92+84*(len(L)-1),92,d,1.),x,y,a)
def _icon(g,k,x,y):
    P=lambda s:g.add(s)
    if k=='火': P(f'<path transform="translate({x} {y})" d="M0 -27Q16 -8 20 6Q20 26 0 27Q-20 26 -20 6Q-18 -4 -8 -10Q-8 0 -2 2Q4 -10 0 -27Z" fill="#ff7a2a" stroke="{IK}" stroke-width="3.5"/><path transform="translate({x} {y})" d="M1 2Q11 12 7 21Q0 26 -7 20Q-9 12 1 2Z" fill="#ffe07a"/>')
    if k=='物': P(f'<g transform="translate({x} {y}) rotate(38)"><path d="M-5 -28L0 -34L5 -28V10H-5Z" fill="#e8f0ee" stroke="{IK}" stroke-width="3.5"/><path d="M-13 10H13V16H-13Z" fill="#ecc878" stroke="{IK}" stroke-width="3"/><path d="M-3 16H3V28H-3Z" fill="#6b4a32" stroke="{IK}" stroke-width="3"/></g><path d="M{x-24} {y+20}q22 14 44 -6" fill="none" stroke="#5fd0b4" stroke-width="5" stroke-linecap="round"/>')
    if k=='风': P(f'<path d="M{x-26} {y-10}H{x+8}q14 0 12 -11t-15 -5M{x-26} {y+2}H{x+20}M{x-20} {y+14}H{x+6}q13 0 10 9t-13 4" fill="none" stroke="{IK}" stroke-width="10" stroke-linecap="round"/><path d="M{x-26} {y-10}H{x+8}q14 0 12 -11t-15 -5M{x-26} {y+2}H{x+20}M{x-20} {y+14}H{x+6}q13 0 10 9t-13 4" fill="none" stroke="#9be0ea" stroke-width="5" stroke-linecap="round"/>')
    if k=='眼': P(f'<path d="M{x-28} {y}Q{x} {y-27} {x+28} {y}Q{x} {y+27} {x-28} {y}Z" fill="#fffbe6" stroke="{IK}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="11" fill="#4f9ad0" stroke="{IK}" stroke-width="3"/><circle cx="{x-3}" cy="{y-4}" r="3.4" fill="#fff"/>')
def jian4(V,L,sel,x,y,a=1.): # 一卷竹简，四根横着；L [(图标,招名,小字,能不能用)…]
    W,H,h=640,470,104
    def d(g):
        for i,(k,n,s,ok) in enumerate(L):
            X,Y=(6 if i==sel else 46),16+i*(h+6); q='#f6dc8e' if i==sel else '#d8bd7c' if ok else '#a89c80'; i_=g.id(); g.d.append(f'<linearGradient id="{i_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#fff3c2" if i==sel else "#ecd699" if ok else "#bfb59c"}"/><stop offset=".55" stop-color="{q}"/><stop offset="1" stop-color="{"#dba645" if i==sel else "#a9874c" if ok else "#857b66"}"/></linearGradient>')
            if i==sel: g.add(f'<rect x="{X-4}" y="{Y-6}" width="{W-X}" height="{h+12}" rx="22" fill="#ffe9a0" opacity=".75"/>')
            g.add(f'<rect x="{X}" y="{Y}" width="{W-X-10}" height="{h}" rx="16" fill="url(#{i_})" stroke="{IK}" stroke-width="{8 if i==sel else 6}"/><path d="M{X+22} {Y+16}H{W-40}" stroke="#fffbe0" stroke-width="4" opacity=".6" stroke-linecap="round"/><path d="M{X+130} {Y+h-14}H{W-60}M{W-150} {Y+30}h70" stroke="#7a5a2c" stroke-width="2" opacity=".45" stroke-linecap="round"/>')
            g.add(f'<circle cx="{X+62}" cy="{Y+h/2}" r="40" fill="{"#fff8e0" if ok else "#c9c1ac"}" stroke="{IK}" stroke-width="4.5"/>'); _icon(g,k,X+62,Y+h/2); g.add(f'<text x="{X+122}" y="{Y+h*.68}" {SF} font-size="58" fill="{"#7a1f16" if i==sel else "#33241a" if ok else "#5f584a"}">{n}</text><text x="{W-38}" y="{Y+h*.64}" {SF} font-size="29" text-anchor="end" fill="{"#7a1f16" if i==sel else "#5a4024" if ok else "#6b6352"}">{s}</text>')
        for cx in (W-26,): [g.add(f'<path d="M{cx} {16+i*(h+6)-8}q14 {h/2+7} 0 {h+14}" fill="none" stroke="{IK}" stroke-width="11" stroke-linecap="round"/><path d="M{cx} {16+i*(h+6)-8}q14 {h/2+7} 0 {h+14}" fill="none" stroke="#c8382c" stroke-width="6" stroke-linecap="round"/>') for i in range(len(L))]
    ov(V,pic(('jian4',tuple(L),sel),W,H,d,1.),x,y,a)
def zhaoming(V,s,x,y,c='#fff4d6',bg='#7a1f16',a=1.,sz=128): # 竖排招名，压一道墨笔
    H=int(sz*1.12*len(s)+90); W=int(sz*1.75)
    def d(g):
        q=np.random.RandomState(len(s)); m=W/2; [g.add(f'<path d="M{m+dx-sz*.10:.0f} {16+abs(dx)*.4:.0f}Q{m+dx+q.uniform(-14,14):.0f} {H*.5:.0f} {m+dx+q.uniform(-8,8):.0f} {H-14-abs(dx)*q.uniform(.3,1.1):.0f}" fill="none" stroke="{bg}" stroke-width="{sz*.34:.0f}" stroke-linecap="round" opacity=".93"/>') for dx in np.linspace(-sz*.44,sz*.52,5)]
        for i,ch in enumerate(s): g.add(f'<text x="{m}" y="{44+sz*(i*1.12+.86):.0f}" {SF} font-size="{sz}" text-anchor="middle" fill="{c}" stroke="{IK}" stroke-width="13" stroke-linejoin="round" paint-order="stroke">{ch}</text>')
    ov(V,pic(('zm',s,c,bg,sz),W,H,d,1.),x,y,a)
def zhang(V,s,x,y,rot=-9,sz=104,c='#d8412f',a=1.): # 斜着的大字：无效、夺了、破绽
    W=int(sz*len(s)*1.12+130); H=int(sz*2.3)
    ov(V,pic(('zh',s,rot,sz,c),W,H,lambda g:g.add(f'<g transform="translate({W/2} {H/2}) rotate({rot})"><text x="0" y="{sz*.36:.0f}" {SF} font-size="{sz}" text-anchor="middle" fill="{IK}" stroke="{IK}" stroke-width="30" stroke-linejoin="round">{s}</text><text x="0" y="{sz*.36:.0f}" {SF} font-size="{sz}" text-anchor="middle" fill="{c}" stroke="#fff6de" stroke-width="13" stroke-linejoin="round" paint-order="stroke">{s}</text></g>'),1.),x-W/2,y-H/2,a)
