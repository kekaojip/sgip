import sys,math
from ink import *; import people; from people import person
people.CAST.update(ji=dict(cloth='#5f7480',light='#8399a3',belt='#5a4030',hair='#30383e',tie='#5a4030'),
 deng=dict(cloth='#5e7a66',light='#86a18c',belt='#4a3a2a',hair='#3a302c',tie='#b5532f'),
 shu=dict(cloth='#b9a887',light='#dccfb0',belt='#7a3f30',hair='#2b2f33',tie='#7a3f30'))
R=np.random.RandomState(4)
SL='M-50 -170Q-58 -180 -46 -186Q-44 -196 -28 -193Q-16 -202 -2 -195Q12 -203 24 -196Q40 -199 46 -188Q60 -184 54 -172Q44 -164 30 -167Q14 -160 0 -166Q-18 -160 -30 -166Q-42 -162 -50 -170Z'
cr1=[(R.uniform(-40,42),R.uniform(-189,-171)) for _ in range(40)]
def hat(P,O,ink,G,E):
    G('rotate(-7 0 -175)'); P(SL,'#d9963f',ink,2.6); P('M-42 -180Q-26 -190 -4 -189Q20 -194 44 -184',None,'#f4c878',5,.75)
    for i,(x,y) in enumerate(cr1): O(x,y,2.6 if i%3 else 1.7,1.8,'#f7d590' if i%2 else '#a8622a',op=.9)
    P('M-48 -171Q-18 -161 0 -167Q30 -161 52 -173',None,'#9b5722',2.4,.7); E()
def cape(P,O,ink,G,E):
    P('M-22 -98Q-48 -72 -46 -30Q-34 -36 -26 -28Q-10 -36 4 -29Q18 -36 30 -30Q34 -70 18 -97Z','#c9822f',ink,2.4)
    for i in range(16): O(-36+(i*17)%62,-66+(i*11)%30,2.2,1.6,'#f0c070' if i%2 else '#94521f',op=.8)
def collar(P,O,ink,G,E): P('M-24 -98Q0 -84 22 -97L24 -86Q0 -72 -28 -86Z','#d9963f',ink,2); P('M-22 -92Q0 -78 20 -91',None,'#f4c878',2.2,.8)
def lamp(P,O,ink,G,E):
    G('translate(1 43) rotate(80)'); P('M-12 10L20 -16',None,'#6b4a2e',4.6); P('M20 -16V-4',None,ink,1.6); G('translate(20 -40)')
    O(0,60,32,32,'#ffd877',op=.25); O(0,60,24,24,'#ffe39a',op=.35); O(0,60,16,19,'#f7c65a',ink,2.2); P('M-7 44Q-12 60 -7 76M7 44Q12 60 7 76M0 42V78',None,'#b5722b',1.3); P('M-8 38h16v5h-16ZM-8 76h16v5h-16Z','#6b3a2a',ink,1.5); P('M0 81v12',None,'#b5532f',3); E(); E()
def box(P,O,ink,G,E):
    P('M-62 -140L-24 -146L-14 -42L-54 -36Z','#9a6b3e',ink,2.6); P('M-58 -112L-21 -117M-56 -82L-18 -87M-54 -58L-16 -63',None,'#6b4526',2.4); P('M-60 -138L-26 -143',None,'#d3a468',2.4)
    for i,(a,c) in enumerate(((-9,'#efe4c6'),(-2,'#c9d5cf'),(7,'#efe4c6'))): G(f'translate({-52+i*11} -140) rotate({a})'); P('M-5 6V-34H6V6Z',c,ink,1.7); P('M-2 -26v18',None,'#8a4a34',2); E()
def straps(P,O,ink,G,E): P('M-15 -96L-13 -68M14 -95L13 -70',None,'#6b4526',4.6)
def scroll(P,O,ink,G,E): G('translate(1 44) rotate(80)'); P('M-20 -6H22V30H-20Z','#f6ecd0',ink,2); P('M-14 2h28M-14 10h28M-14 18h18',None,'#6b5a4a',2); O(-20,12,4,19,'#d3b98a',ink,1.6); O(22,12,4,19,'#d3b98a',ink,1.6); E()
def pen(P,O,ink,G,E): P('M-56 -26L-16 -14',None,'#8a5a34',4.4); P('M-17 -17q6 0 11 6q-7 3 -13 1Z','#2b2f33',ink,1)
FIG=[('ji',dict(back=cape,front=collar,over=hat,armR=-1.25,armL=.15,eyes='open',look=(3,0),brow=.4,mouth='smile',tilt=.04)),
 ('deng',dict(handR=lamp,armR=-1.4,armL=.15,eyes='open',look=(4,2),mouth='o',lean=.03)),
 ('shu',dict(back=box,front=straps,handR=scroll,faceExtra=pen,armR=-1.15,armL=-.5,eyes='half',brow=0,mouth='flat',look=(3,3)))]
def bg(g,x0,w,sky,lo):
    g.fill([[x0,0],[x0+w,0],[x0+w,1080],[x0,1080]],g.lg([(0,sky),(1,'#efe6cd')],0,0,0,800))
    for k,(y,c) in enumerate((('520','#b9cbc6'),('600','#98b1a9'),('680','#7f9c90'))):
        y=int(y); X=np.linspace(x0,x0+w,60); Y=y+42*np.sin(X/(90+30*k)+k*2)+16*np.sin(X/37+k); g.fill([*zip(X,Y),(x0+w,1080),(x0,1080)],c,.8); g.ln(np.stack([X,Y],1),2.4,'#4f665f',.7)
    g.fill([[x0,800],[x0+w,800],[x0+w,1080],[x0,1080]],'#cdb98d'); g.ln([[x0+i*20,800+3*math.sin(i)] for i in range(int(w/20)+1)],2.6,'#6b5a3e')
    for i in range(26): X=g.r.uniform(x0+20,x0+w-60); Y=g.r.uniform(830,1050); g.ln([[X,Y],[X+20,Y-3],[X+40,Y]],2,'#8f7a52',.6)
def sheet():
    g=Ink(3)
    for i,(w,o) in enumerate(FIG):
        x=i*640; g.clip([[x+4,0],[x+636,0],[x+636,1080],[x+4,1080]]); bg(g,x,640,('#c9dbd6','#7f93a6','#dcd9c0')[i],0); person(g,x+(270 if i==1 else 320),960,680,1,w,dict(o,t=0)); g.end()
        cx=x+66; g.o.append(f'<circle cx="{cx}" cy="66" r="38" fill="#f6ecd0" stroke="#33282b" stroke-width="4"/>')
        d=('M66 44L56 52M66 44V88','M52 54Q54 42 66 43Q80 45 78 57Q76 66 53 87H80','M53 48Q66 38 76 50Q78 63 63 64Q82 64 79 79Q70 93 52 83')[i]
        g.o.append(f'<path transform="translate({x} 0)" d="{d}" fill="none" stroke="#33282b" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return g
def scene():
    g=Ink(8); g.fill([[0,0],[1920,0],[1920,1080],[0,1080]],g.lg([(0,'#aebfc4'),(1,'#e6e2d0')],0,0,0,560))
    for k,(y,c) in enumerate(((400,'#a9bdb9'),(470,'#86a096'))):
        X=np.linspace(-10,1930,90); Y=y+50*np.sin(X/(210+60*k)+k*2)+14*np.sin(X/61+k); g.fill([*zip(X,Y),(1930,600),(-10,600)],c); g.ln(np.stack([X,Y],1),2.6,'#4f665f',.8)
        for i in range(70): x=g.r.uniform(0,1920); yy=np.interp(x,X,Y)+g.r.uniform(14,60); g.ln([[x,yy],[x+3,yy-9],[x+6,yy]],1.8,'#587268',.6)
    g.fill([[0,560],[1920,560],[1920,1080],[0,1080]],g.lg([(0,'#9fbabb'),(1,'#5f858c')],0,560,0,900))
    for i in range(110): x=g.r.uniform(0,1900); y=560+g.r.uniform(0,1)**1.4*360; w=30+(y-560)*.35; g.ln([[x,y],[x+w*.3,y-3],[x+w*.7,y-3],[x+w,y]],2,'#eef4ee' if i%3 else '#46686f',.55)
    M='M600 660Q640 470 560 330Q520 262 575 215Q640 175 712 236Q735 262 690 274Q650 276 664 330Q720 480 730 560Q800 640 850 520Q900 470 960 540Q1000 610 1010 660'
    g.o.append(f'<path d="{M}" fill="#f6ecd0" fill-opacity=".16" stroke="#f9f3df" stroke-width="7" stroke-dasharray="26 20" stroke-linecap="round"/><circle cx="640" cy="238" r="7" fill="#f9f3df"/>')
    g.o.append('<g transform="translate(905 760) scale(1.25)" stroke="#33282b" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"><ellipse cx="0" cy="26" rx="110" ry="13" fill="#dfeae6" fill-opacity=".6" stroke="none"/><path d="M-70 8Q-60 -10 -30 -12H46Q74 -10 82 8Q60 24 0 24T-70 8Z" fill="#7d8f96"/><path d="M-14 -12V-30H16V-12Z" fill="#93a5ab"/><path d="M-6 -30Q-2 -62 -12 -84Q-16 -98 0 -104Q18 -106 28 -94Q26 -86 10 -87Q8 -60 12 -30Z" fill="#8a7a55"/><circle cx="6" cy="-96" r="2.4" fill="#33282b"/><path d="M-66 8Q0 18 78 8M-80 2l-12 -10v24Z" fill="none"/></g>')
    X=np.linspace(1050,1930,40); Y=900-150*((X-1050)/880)**.6+6*np.sin(X/23); g.fill([*zip(X,Y),(1930,1090),(980,1090)],'#cdb98d'); g.ln(np.stack([X,Y],1),3,'#6b5a3e')
    for i in range(30): x=g.r.uniform(1240,1880); y=g.r.uniform(900,1060); g.ln([[x,y],[x+18,y-4],[x+36,y]],2,'#8f7a52',.6)
    w,o=FIG[0]; person(g,1460,985,560,-1,w,dict(o,armR=-1.5,mouth='o',brow=0,eyes='open',t=0)); return g
def out(g,n): open(n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080"><defs>{"".join(g.d)}</defs>{"".join(g.o)}</svg>')
if __name__=='__main__': out(sheet(),'hd'); out(scene(),'xc')
