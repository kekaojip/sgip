import re
from fj import *
s=open('people_w.py').read().replace("def P(d,f=None,b=None,w=1,op=1): ","def P(d,f=None,b=None,w=1,op=1):\n        b=None if (b==ink and f and w>=1.15) else b; ").replace("def O(x,y,a,b_,f=None,b=None,w=1,op=1): ","def O(x,y,a,b_,f=None,b=None,w=1,op=1):\n        b=None if (b==ink and f and w>=1.4) else b; ")
s=s.replace("P('M2 17h23v9h-23Z',WHITE,ink,1.8)","P('M2 17h23v9h-23Z',WHITE,'#33282c',1.8)")
ns=dict(__name__='pp'); exec(compile(s,'pp','exec'),ns); ns['CAST'].update(C); pr=ns['person']
def coat(c,lo=-34,tc='#8a3a34',shirt='#f3efe2',vest=None):
    d=mix(c,'#14161c',.35); l=mix(c,'#fff0d8',.22)
    def f(P,O,ink,G,E):
        P(f'M-21 -98Q0 -106 18 -97L22 -70L33 {lo}Q0 {lo+8} -33 {lo}L-23 -70Z',c); P(f'M-21 -98Q-28 -66 -33 {lo}L-24 {lo+4}Q-20 -66 -12 -98Z',d,op=.5)
        P('M-11 -100L2 -66L13 -99Z',shirt); P('M-2 -93h7l2 20l-5 8l-6 -8Z',tc); P('M-14 -100L-17 -84L0 -62L-7 -86Z',l); P('M14 -99L18 -84L3 -62L9 -86Z',l)
        P(f'M2 -63Q4 -48 3 {lo+6}',None,d,1.6); [O(-3,y,1.8,1.8,d) for y in (-57,-48)]; P('M-23 -56h10M12 -56h11',None,d,2.2)
    return f
def W(c,**k): 
    lo=k.pop('lo',-30); tc=k.pop('tc','#8a3a34'); return dict(beltItems=coat(c,lo,tc),**k)
C.update(hunt=dict(C['hunt'],cloth='#8a6f45',light='#a58858'),son=dict(C['son'],cloth='#4a5e74',light='#5d728a'),doc=dict(C['doc'],cloth='#2f343b',light='#434a53'),mus=dict(C['mus'],cloth='#56624f',light='#6b7863'),ed=dict(C['ed'],cloth='#6e3f38',light='#85514a'),ed2=dict(C['ed2'],cloth='#40524a',light='#55685f'),old=dict(C['old'],cloth='#625e68',light='#7a7680')); ns['CAST'].update(C)
HUW=lambda **k:dict(HU,**W('#8a6f45',tc='#5a4a30'),**k)
SO=lambda **k:W('#4a5e74',tc='#33424f',**k); DOW=lambda **k:dict(over=topper,**W('#2f343b',**k)); MU=lambda **k:dict(faceExtra=gls,**W('#56624f',**k)); ED=lambda **k:W('#6e3f38',tc='#2f3a45',**k); E2=lambda **k:W('#40524a',**k)
def noink(g): g.o=[re.sub(r'stroke="#33282b" stroke-width="[345]"','stroke="none"',a) for a in g.o]
CUT={}
def P1(n,w,o,h=300): CUT[n]=lambda g:pr(g,260,444,h,1,w,dict(o,t=o.get('t',0),contact=0))
P1('ji_walk','ji',dict(JI,armR=-.6,armL=.5,mouth='o',look=(4,-5),walk=1,t=.25,tilt=-.12)); P1('ji_pull','ji',dict(JI,armR=-1.45,armL=-1.1,lean=-.16,mouth='teeth',look=(3,0),brow=1,legs=20)); P1('ji_foot','ji',dict(JI,armR=.1,armL=.2,legs=22,look=(3,6),tilt=.16,mouth='flat',brow=.6)); P1('ji_watch','ji',dict(JI,armR=-1.1,armL=.3,eyes='wide',look=(4,0),mouth='o')); P1('ji_hat','ji',dict(back=cape,front=collar,bun=1,handR=hatheld,armR=-.75,armL=-.55,mouth='flat',brow=-.4,look=(3,-1))); P1('ji_think','ji',dict(JI,armR=-2.4,armL=.2,tilt=.18,mouth='flat',brow=.8,look=(3,1))); P1('ji_meh','ji',dict(JI,armR=-1.2,eyes='half',mouth='smile',look=(3,0)))
P1('hu_find','hunt',HUW(armR=-1.35,armL=-1.1,eyes='wide',mouth='grin',lean=.12)); P1('hu_sweat','hunt',HUW(sweat=1,eyes='wide',mouth='o',armR=-.3,armL=.3)); P1('hu_sad','hunt',HUW(eyes='half',mouth='frown',brow=1,tilt=.14,red=.3)); P1('hu_vow','hunt',dict(faceExtra=mst,**W('#8a6f45',tc='#5a4a30',eyes='angry',mouth='teeth',armR=-1.5,armL=.2,lean=.06))); P1('hu_shoot','hunt',HUW(armR=-1.45,armL=-1.2,eyes='half',mouth='smile')); P1('hu_smug','hunt',HUW(eyes='half',mouth='smile')); P1('hu_happy','hunt',HUW(eyes='happy',mouth='smile'))
P1('mus','mus',MU(armR=-1.25,mouth='flat',brow=-.6,look=(3,4))); P1('l1','ed',ED(eyes='happy',mouth='grin',armR=-1.4,lean=.1)); P1('l2','ed2',E2(eyes='happy',mouth='grin',armR=-.9,armL=-.9)); P1('l3','mus',MU(eyes='happy',mouth='grin',armR=-1.45,lean=.1)); P1('l4','son',SO(eyes='happy',mouth='grin',armR=-1.))
P1('so_look','son',SO(eyes='wide',mouth='o',armR=.1)); P1('so_make','son',SO(eyes='half',mouth='flat',look=(3,6),armR=-1.35,armL=-1.2,tilt=.1)); P1('so_put','son',SO(armR=-1.2,armL=-1.,lean=.2,look=(3,5),mouth='smile',legs=22))
P1('doc','doc',DOW(armR=-1.35,handR=ph,mouth='flat')); P1('ed_want','ed',ED(armR=-1.3,armL=-1.1,eyes='wide',mouth='grin')); P1('ed_pay','ed',ED(armR=-1.35,handR=money,eyes='happy',mouth='grin'))
P1('old','old',dict(chair=1,**{k:v for k,v in W('#625e68',eyes='closed',mouth='o',armR=-.8,armL=-.5).items()},faceExtra=lines))
CUT['sub']=lambda g:(sub(g,260,416,1.5,1,0),noink(g)); CUT['subline']=lambda g:(sub(g,260,380,1.6,1,0,-16,1),g.__setattr__('o',[a.replace('#33282b','#fdf6df').replace('stroke-width="3"','stroke-width="4"') for a in g.o]))
CUT['cam']=lambda g:(cam(g,260,150,1.55),noink(g)); CUT['hippo']=lambda g:(hippo(g,260,440,2.4),noink(g)); CUT['lamp']=lambda g:(lampd(g,260,444),noink(g)); CUT['pith']=lambda g:raw(g,'<g transform="translate(260 440) scale(2.4)"><path d="M-54 0Q0 14 54 0Q50 10 0 14Q-50 10 -54 0Z" fill="#cbb98c"/><path d="M-38 0Q-36 -36 0 -38Q36 -36 38 0Q0 10 -38 0Z" fill="#dccb9e"/></g>')
CUT['chair']=lambda g:raw(g,'<path d="M150 444V190Q150 130 210 130H320Q380 130 380 190V444Z" fill="#7d4038"/><path d="M165 330V200Q165 146 215 146H315Q365 146 365 200V330Z" fill="#95504a"/>')
CUT['arms']=lambda g:raw(g,'<path d="M118 300q26 -26 52 0V444H118Z M360 300q26 -26 52 0V444H360Z" fill="#8a4840"/><path d="M160 360h210v84H160Z" fill="#8a4840"/>')
def phot(g,wide):
    rect(g,10,40,500,400,'#efe8d4',0); g.clip([[26,56],[494,56],[494,424],[26,424]]); g.fill([[0,0],[520,0],[520,460],[0,460]],g.lg([(0,'#b2b5b2'),(1,'#7a8180')],0,40,0,440))
    if wide: g.fill([[0,40],[520,40],[520,150],[0,150]],'#c4c6c2'); g.fill([*[(x,128+7*math.sin(x/38)+4*math.sin(x/11)) for x in range(0,530,10)],(530,156),(0,156)],'#5f6766')
    for i in range(110 if wide else 46):
        x=g.r.uniform(20,490);y=g.r.uniform(165 if wide else 70,420);l=g.r.uniform(8,26) if wide else g.r.uniform(20,60); g.ln([[x,y],[x+l*.5,y-(1.5 if wide else 3)],[x+l,y]],1.3 if wide else 2.4,'#dfe2dd' if i%2 else '#4c5453',.65)
    neckonly(g,250,300 if wide else 310,.22 if wide else 1.05); g.end()
    if wide: raw(g,'<rect x="176" y="208" width="150" height="120" fill="none" stroke="#fff6dc" stroke-width="3.4" stroke-dasharray="11 8"/>')
CUT['ph1']=lambda g:phot(g,0); CUT['ph2']=lambda g:phot(g,1)
CUT['ghost']=lambda g:neckonly(g,250,330,1.95,1)
if __name__=='__main__':
    import sys
    for n,f in CUT.items():
        g=Ink(3); f(g); b=''.join(g.o)
        for k,c in (('w','#ffffff'),('b','#000000')): open(f'c2/{n}_{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="2040" height="1804" viewBox="0 0 520 460"><defs>{"".join(g.d)}</defs><rect x="-10" y="-10" width="540" height="480" fill="{c}"/>{b}</svg>')
