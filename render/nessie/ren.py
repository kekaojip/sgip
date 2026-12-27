"""查案片的人和道具：把鸡排帽小人、猎人、继子、医生、报社的人接到会动的小人上"""
import numpy as np,math
import cards2 as C2
from cards2 import *
import pup,figs,svgr
from pup import Actor,draw,head_px
L=people.LOOK
def swing(f): # 大衣下摆跟着身子甩
    def g(P,O,ink,G,E):h=pup.EXT.get('hem',0)-1.4;G(f'translate(0 -72) skewX({max(-9,min(9,-h*1.1)):.2f}) translate(0 72)');f(P,O,ink,G,E);E()
    return g
ct_=lambda c,tc='#8a3a34':swing(coat(c,-30,tc))
L.update(ji=dict(back=cape,front=collar,hat=hat),jib=dict(back=cape,front=collar),
 hunt=dict(beltItems=ct_('#8a6f45','#5a4a30'),hat=pith,faceExtra=mst),huntb=dict(beltItems=ct_('#8a6f45','#5a4a30'),faceExtra=mst),
 son=dict(beltItems=ct_('#4a5e74','#33424f')),doc=dict(beltItems=ct_('#2f343b'),hat=lambda P,O,ink,G,E:(G('translate(0 7)'),P('M-43 -165H42Q30 -156 0 -150Q-30 -156 -43 -165Z','#23272d'),topper(P,O,ink,G,E),E())),mus=dict(beltItems=ct_('#56624f'),faceExtra=gls),
 ed=dict(beltItems=ct_('#6e3f38','#2f3a45')),ed2=dict(beltItems=ct_('#40524a')),old=dict(beltItems=ct_('#625e68'),faceExtra=lines,chair=1))
people.CAST.update(jib=people.CAST['ji'],huntb=people.CAST['hunt'])
SC=3.
_u=lambda:-pup.EXT.get('aR',0)*.5*57.3
def ph(P,O,ink,G,E): # 拿在手里的照片，始终正着
    G(f'rotate({_u():.1f} 1 43) translate(20 44) rotate(-6)');P('M-25 -20H25V21H-25Z','#efe8d4','#4a4038',1);P('M-20 -15H20V15H-20Z','#8f9896');P('M-20 -5q6 -3 12 0t14 -1t14 1',None,'#c9cec9',1);P('M-4 13Q0 2 -4 -5Q-7 -11 -1 -12Q7 -13 10 -8Q8 -6 2 -7Q0 -6 2 0Q4 6 4 13Z','#23282a');P('M-14 13h9M6 13h9M-16 9h7M8 8h8',None,'#dfe2dd',1.2);E()
def money(P,O,ink,G,E):
    G(f'rotate({_u():.1f} 1 43) translate(20 42)')
    for i,a in enumerate((-16,-6,5)):G(f'rotate({a} -18 6)');P('M-22 -11H26V11H-22Z',('#aebd98','#bccaa6','#c9d6b4')[i],'#5d6b4e',1);O(2,0,6,6,None,'#5d6b4e',1.2);P('M-17 -7h6M17 7h5',None,'#5d6b4e',1);E()
    E()
def cut(f,sc=SC,seed=3):
    g=Ink(seed);f(g);return svgr.svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(520*sc)}" height="{round(570*sc)}" viewBox="0 -110 520 570"><defs>{"".join(g.d)}</defs>{"".join(g.o)}</svg>',round(520*sc),round(570*sc))
_K={}
def card(n):
    if n not in _K:_K[n]=cut(CUTS[n])
    return _K[n]
HULL='<path d="M-78 6Q-66 -12 -34 -14H50Q82 -11 92 5Q74 24 0 25Q-62 24 -78 6Z" fill="#7d8f96"/><path d="M-72 9Q0 21 86 8Q70 24 0 25Q-56 24 -72 9Z" fill="#5d6e76"/><path d="M-40 -8H46" stroke="#b9c7cb" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M-22 -13V-31H22V-13Z" fill="#93a5ab"/><path d="M-22 -31H22V-27H-22Z" fill="#b9c7cb"/><path d="M-74 4L-92 -10L-88 6L-92 22L-72 11Z" fill="#a4643f"/><circle cx="-94" cy="6" r="3.4" fill="#4a4a48"/><path d="M-94 -8Q-101 0 -94 5Q-87 0 -94 -8ZM-94 7Q-101 13 -94 21Q-87 13 -94 7Z" fill="#c9a050"/><circle cx="58" cy="2" r="4" fill="#39444a"/><circle cx="36" cy="3" r="4" fill="#39444a"/>'
g_=lambda t,b:lambda g:raw(g,f'<g transform="{t}">{b}</g>')
CUTS=dict(CUT);BIG='translate(260 407) scale(1.5)'
CUTS.update(sub=g_(BIG,HULL+NECK),hull=g_(BIG,HULL),neck=g_('translate(260 444) scale(1.5) translate(0 30)',NECK),
 bust=g_('translate(260 440)','<ellipse cx="0" cy="0" rx="70" ry="8" fill="#6a4a30"/>'))
def subline(g):b=re.sub(r'fill="#[0-9a-f]+"','fill="#24363c" fill-opacity=".42"',HULL+NECK);raw(g,f'<g transform="{BIG}" stroke="#fdf6df" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round">{b}</g>')
CUTS['subline']=subline
def pose(k,sc=1.,who='ji',**kw):
    A=Actor(who,[(0,k)],.2,lambda t:(0,0));s=A.at(0);return draw(s,who,sc=sc,**kw),s
if __name__=='__main__':
    import sys,cv2
    T=[('ji',{}),('ji',dict(psi=-10,tilt=.15,aR=-1.4)),('jib',dict(sm=-.4),dict(ex=dict(bun=1),holdR=hatheld,fR='fist')),('hunt',dict(aR=-1.4,mo=.6)),('hunt',dict(psi=-15,sm=-.8,br=.6),dict(ex=dict(sweat=1))),('huntb',dict(ba=1.,aR=-1.5),dict(ex=dict(teeth=1,red=.6))),('son',dict(eo=-1.,mo=.7)),('doc',dict(aR=-1.2),dict(holdR=ph,fR='fist')),('mus',dict(pitch=-.4,hy=8)),('ed',dict(aR=-1.2,eo=-1,mo=.6),dict(holdR=money,fR='fist')),('ed2',dict(aR=-1.5,aL=1.8)),('old',dict(eo=0.,mo=.3))]
    I=[pose(t[1],.8,t[0],**(t[2] if len(t)>2 else {}))[0] for t in T]+[cut(CUTS[n],.8) for n in ('sub','hull','neck','subline')]
    I=[(np.clip(q[...,:3]+(1-q[...,3:])*[.55,.6,.6],0,1)*255).astype(np.uint8)[...,::-1] for q in I];cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+8]) for i in range(0,len(I),8)]))
