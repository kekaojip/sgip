import re,sys,math,subprocess,os
src=open('people.py').read();import os
src=src.replace("O(-12,-43,16,14,c['hair'],ink,2);","o.get('bun') and O(-12,-43,16,14,c['hair'],ink,2);").replace("P('M-22 -46Q-14 -56 -4 -50M-23 -41Q-12 -50 0 -44',None,hl,1,.7); P('M-27 -38h30v7h-30Z',c['tie'],ink,2)","pass")
os.path.exists('people_w.py') or open('people_w.py','w').write(src)
import people_w as people; sys.modules['people']=people
from hd import *
person=people.person
C=people.CAST
C.update(hunt=dict(cloth='#8a6f45',light='#b0946a',belt='#4a3626',hair='#6b4a30',tie='#4a3626'),
 son=dict(cloth='#50647a',light='#7f93a6',belt='#38424c',hair='#7a5a3a',tie='#333'),
 old=dict(cloth='#6e6a72',light='#96929a',belt='#4a464e',hair='#c9c6bd',tie='#333'),
 doc=dict(cloth='#33383f',light='#5a626b',belt='#2a2e33',hair='#2b2f33',tie='#333'),
 mus=dict(cloth='#5f6b58',light='#8a967f',belt='#3f473a',hair='#8d857a',tie='#333'),
 ed=dict(cloth='#7a4a42',light='#a87468',belt='#4a2c28',hair='#3a302c',tie='#333'),
 ed2=dict(cloth='#4a5a52',light='#77887e',belt='#2f3a35',hair='#5a4636',tie='#333'))
def pith(P,O,ink,G,E): P('M-54 -160Q0 -146 54 -160Q50 -150 0 -146Q-50 -150 -54 -160Z','#cbb98c',ink,2.4); P('M-38 -160Q-36 -196 0 -198Q36 -196 38 -160Q0 -150 -38 -160Z','#dccb9e',ink,2.4); P('M-38 -165Q0 -154 38 -165',None,'#7a5a34',4)
def topper(P,O,ink,G,E): P('M-32 -164L-29 -204H27L31 -164Z','#33383f',ink,2.4); P('M-48 -163Q0 -150 48 -163Q46 -156 0 -148Q-46 -156 -48 -163Z','#33383f',ink,2.4); P('M-31 -172H30',None,'#8a4a40',5)
def mst(P,O,ink,G,E): P('M12 13Q0 10 -7 20Q4 23 12 17Q22 23 32 20Q26 10 12 13Z','#6b4a30',ink,1.2)
def gls(P,O,ink,G,E): O(-3,4,10,10,'#fff',ink,2,.5); O(26,4,10,10,'#fff',ink,2,.5); O(-3,4,10,10,None,ink,2); O(26,4,10,10,None,ink,2); P('M7 3h9',None,ink,2)
def lines(P,O,ink,G,E): P('M-20 -14q8 -3 14 0M18 -14q8 -3 14 0M-14 26q3 4 1 8M36 22q0 5 -4 8',None,ink,1.2,.6)
def tie(P,O,ink,G,E): P('M-12 -96L0 -74L10 -96Z','#f3efe2',ink,1.6); P('M-3 -92h7l3 22l-6 8l-6 -8Z','#8a3a34',ink,1.4)
HU=dict(over=pith,faceExtra=mst); DO=dict(over=topper,front=tie)
JI=dict(back=cape,front=collar,over=hat)
def ph(P,O,ink,G,E): G('translate(2 46) rotate(80)'); P('M-20 -14H24V18H-20Z','#e9e2cf',ink,2); P('M-15 -9H19V13H-15Z','#8f9a9a',None,1); P('M-1 9Q2 -4 -3 -6q5 -2 7 1q-3 2 -1 14',None,'#2b2f33',2.4); E()
def money(P,O,ink,G,E): G('translate(2 46) rotate(80)'); [P(f'M{-18+i*3} {-10+i*5}H{22+i*3}V{8+i*5}H{-18+i*3}Z','#c9d6b8',ink,1.8) for i in range(3)]; O(8,7,5,5,None,ink,1.4); E()
def hatheld(P,O,ink,G,E): G('translate(12 52) rotate(20) scale(.8) translate(0 178)'); P(SL,'#d9963f',ink,2.6); [O(x,y,2.4,1.7,'#f7d590' if i%2 else '#a8622a',op=.9) for i,(x,y) in enumerate(cr1[:26])]; E()
def raw(g,s): g.o.append(s)
def rect(g,x,y,w,h,c,lw=4,op=1,lc='#33282b'): raw(g,f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" fill-opacity="{op}" stroke="{lc}" stroke-width="{lw}" stroke-linejoin="round"/>')
def lake(g,hy=520,shore=None,seed=1,sky='#aebfc4',dark=0):
    g.fill([[0,0],[1920,0],[1920,1080],[0,1080]],g.lg([(0,sky),(1,'#e6e2d0')],0,0,0,hy))
    for k,(dy,c) in enumerate(((-150,'#a9bdb9'),(-80,'#86a096'))):
        X=np.linspace(-10,1930,90); Y=hy+dy+45*np.sin(X/(210+60*k)+k*2+seed)+12*np.sin(X/61+k); g.fill([*zip(X,Y),(1930,hy+5),(-10,hy+5)],c); g.ln(np.stack([X,Y],1),2.6,'#4f665f',.8)
        for i in range(90): x=g.r.uniform(0,1920); yy=np.interp(x,X,Y)+g.r.uniform(12,60); g.ln([[x,yy],[x+4,yy-12],[x+8,yy]],2,'#587268',.6)
    g.fill([[0,hy],[1920,hy],[1920,1080],[0,1080]],g.lg([(0,'#9fbabb'),(1,'#5f858c')],0,hy,0,980))
    for i in range(130): x=g.r.uniform(0,1900); y=hy+g.r.uniform(0,1)**1.3*(1060-hy); w=30+(y-hy)*.35; g.ln([[x,y],[x+w*.3,y-3],[x+w*.7,y-3],[x+w,y]],2,'#eef4ee' if i%3 else '#46686f',.5)
    if shore:
        P=cr(shore,8); g.fill([*P,(1930,1090),(-10,1090)],'#cdb98d'); g.ln(P,3.4,'#6b5a3e')
        lo=max(p[1] for p in P)
        for i in range(60):
            x=g.r.uniform(20,1880); y0=np.interp(x,P[:,0],P[:,1])+20
            if y0<1050: y=g.r.uniform(y0,1070); g.shp(cr([[x,y],[x+9,y-7],[x+20,y-5],[x+24,y+3],[x+10,y+6]],3,True),'#b7a57c' if i%2 else '#dccb9e',1.6,'#7a6848')
def room(g,wall='#b9a88a',fl='#8a6a48',fy=760,night=0):
    g.fill([[0,0],[1920,0],[1920,fy],[0,fy]],g.lg([(0,mix(wall,'#2a2430',.25)),(1,wall)],0,0,0,fy))
    for x in range(0,1921,96): g.ln([[x,0],[x+1,fy-90]],2,mix(wall,'#3a2c20',.35),.5)
    g.fill([[0,fy-90],[1920,fy-90],[1920,fy],[0,fy]],mix(wall,'#5a4030',.55)); g.ln([[0,fy-90],[1920,fy-92]],4,'#33282b',.8); g.ln([[0,fy],[1920,fy]],4,'#33282b',.8)
    g.fill([[0,fy],[1920,fy],[1920,1080],[0,1080]],fl)
    for i in range(1,6): y=fy+i*i*11; g.ln([[0,y],[1920,y+2]],2.4,mix(fl,'#2a1c14',.5),.7)
    for i in range(24): x=g.r.uniform(0,1920); k=int(g.r.randint(1,5)); g.ln([[x,fy+k*k*11],[x-(960-x)*.02,fy+(k+1)**2*11]],2,mix(fl,'#2a1c14',.5),.6)
def desk(g,x,y,w,h=230,c='#8a5a38',d=70):
    rect(g,x+20,y+20,w-40,h,mix(c,'#2a1c14',.25)); [g.ln([[x+20,y+20+h*j/3],[x+w-20,y+20+h*j/3]],2.4,'#33282b',.5) for j in (1,2)]
    raw(g,f'<path d="M{x+d*.6} {y-d}H{x+w-d*.6}L{x+w} {y}H{x}Z" fill="{c}" stroke="#33282b" stroke-width="4" stroke-linejoin="round"/><rect x="{x}" y="{y}" width="{w}" height="26" fill="{mix(c,"#f0d0a0",.18)}" stroke="#33282b" stroke-width="4"/>')
SUB='<path d="M-70 8Q-60 -10 -30 -12H46Q74 -10 82 8Q60 24 0 24T-70 8Z" fill="#7d8f96"/><path d="M-14 -12V-30H16V-12Z" fill="#93a5ab"/><path d="M-66 8Q0 18 78 8M-80 2l-12 -10v24Z" fill="none"/>'
NECK='<path d="M-6 -30Q-2 -62 -12 -84Q-16 -98 0 -104Q18 -106 28 -94Q26 -86 10 -87Q8 -60 12 -30Z" fill="#8a7a55"/><circle cx="6" cy="-96" r="2.4" fill="#33282b"/>'
def sub(g,x,y,s,neck=1,water=1,rot=0,line=0):
    b=SUB+(NECK if neck else '')
    if line: b=re.sub(r'fill="#[0-9a-f]+"','fill="none"',b)
    raw(g,f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="#33282b" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">'+('<ellipse cx="0" cy="26" rx="110" ry="13" fill="#dfeae6" fill-opacity=".6" stroke="none"/>' if water else '')+b+'</g>')
def neckonly(g,x,y,s,dash=0,c='#3a4246'):
    d='M-30 60Q-14 -20 -44 -84Q-60 -124 -22 -142Q18 -154 50 -122Q50 -108 20 -104Q-2 -100 6 -66Q20 -10 24 60'
    raw(g,f'<path transform="translate({x} {y}) scale({s})" d="{d}" fill="{c if not dash else "#f6ecd0"}" fill-opacity="{.16 if dash else 1}" stroke="{"#f9f3df" if dash else "#22282b"}" stroke-width="{7/s if dash else 2}" {f"""stroke-dasharray="{26/s} {20/s}" """ if dash else ""}stroke-linecap="round"/>')
def photo(g,x,y,w,h,fn,b=26):
    raw(g,f'<rect x="{x+14}" y="{y+18}" width="{w}" height="{h}" fill="#2a2430" fill-opacity=".25"/>'); rect(g,x,y,w,h,'#f3ecd9'); g.clip([[x+b,y+b],[x+w-b,y+b],[x+w-b,y+h-b],[x+b,y+h-b]]); g.fill([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],g.lg([(0,'#a9adab'),(1,'#7e8584')],0,y,0,y+h)); fn(); g.end(); rect(g,x+b,y+b,w-2*b,h-2*b,'none',3)
def rip(g,x,y,w,h,n,c='#e4e6e0'):
    for i in range(n): a=g.r.uniform(x,x+w); q=g.r.uniform(y,y+h); l=g.r.uniform(30,110); g.ln([[a,q],[a+l*.5,q-4],[a+l,q]],2.4,c if i%2 else '#565d5d',.6)
def crowd(g,L): [person(g,x,y,h,f,w,dict(o,t=0)) for x,y,h,f,w,o in L]
def f1(g): room(g,'#8f9a92','#6f6456',900); photo(g,360,60,1200,800,lambda:(rip(g,360,300,1200,540,60),neckonly(g,960,620,2.0),)); neckonly(g,960,545,3.25,1); person(g,1700,1040,470,-1,'ji',dict(JI,armR=-.5,armL=.3,mouth='o',look=(2,-5),walk=1,t=.25,tilt=-.12))
def f2(g):
    room(g,'#8f9a92','#6f6456',900)
    def far(): g.fill([[100,260],[1500,230],[1500,330],[100,330]],'#6a7170'); g.ln([[100,262],[500,235],[900,258],[1500,230]],3,'#3f4645'); rip(g,100,350,1400,540,90); neckonly(g,700,560,.42)
    photo(g,90,70,1360,800,far); raw(g,'<rect x="470" y="310" width="480" height="330" fill="none" stroke="#f9f3df" stroke-width="7" stroke-dasharray="26 20"/>'); person(g,1585,1040,560,-1,'ji',dict(JI,armR=-1.45,armL=-1.0,lean=-.16,mouth='teeth',look=(3,0),brow=1,legs=20)); 
def foot(g,x,y,s,r=0): raw(g,f'<g transform="translate({x} {y}) rotate({r}) scale({s} {s*.55})" fill="#8f7a52" stroke="#5a4a30" stroke-width="3"><ellipse cx="0" cy="0" rx="46" ry="42"/>'+''.join(f'<ellipse cx="{a}" cy="{b}" rx="15" ry="19"/>' for a,b in ((-46,-40),(-17,-58),(17,-58),(46,-40)))+'</g>')
def f3(g):
    lake(g,430,[[-10,640],[500,600],[1100,640],[1500,600],[1930,630]],2); [foot(g,x,y,s,8) for x,y,s in ((980,690,.8),(860,760,1.0),(1010,850,1.25),(820,950,1.5),(1060,1040,1.7))]
    person(g,560,930,560,1,'hunt',dict(HU,armR=-1.35,armL=-1.1,eyes='wide',mouth='grin',lean=.12)); person(g,1420,980,540,-1,'ji',dict(JI,armR=.1,armL=.2,legs=24,look=(0,5),tilt=.14,mouth='flat',brow=.6))
def hippo(g,x,y,s): raw(g,f'<g transform="translate({x} {y}) scale({s})" stroke="#33282b" stroke-width="3" stroke-linejoin="round"><path d="M-34 -120Q-30 -60 -44 -14Q-46 4 -30 4H34Q48 2 44 -16Q32 -60 34 -120Z" fill="#8d7a72"/><ellipse cx="0" cy="-120" rx="34" ry="10" fill="#5a4640"/><path d="M-30 4q-2 -16 9 -17q11 0 10 17M-9 4q0 -19 9 -19q10 0 10 19M12 4q0 -17 10 -17q10 1 10 16" fill="#e4d9c0"/><path d="M-28 -90q28 10 56 0M-30 -60q30 10 58 0M-34 -36q34 10 70 0" fill="none" stroke-width="2" opacity=".5"/></g>')
def f4(g):
    room(g,'#a9a07c','#7a5a40',720); [ (rect(g,x,90,300,420,'#8a6a48'),[g.ln([[x,90+q],[x+300,90+q]],3,'#33282b') for q in (140,280)]) for x in (90,1530)]
    for x in (150,240,330,1590,1690,1780): raw(g,f'<path d="M{x-24} 225q0 -50 24 -50t24 50Z M{x-18} 365h36l-6 -60h-24Z" fill="#e4d9c0" stroke="#33282b" stroke-width="3"/>')
    person(g,560,900,540,1,'mus',dict(faceExtra=gls,armR=-1.25,mouth='flat',brow=-.6,look=(3,4),front=tie)); person(g,1390,900,540,-1,'hunt',dict(HU,sweat=1,eyes='wide',mouth='o',armR=-.3,armL=.3))
    desk(g,520,840,880,260); hippo(g,960,815,1.7); rect(g,700,790,130,26,'#d8c79a',3)
def f5(g):
    room(g,'#b39a78','#7a5a40',740); rect(g,700,70,520,330,'#cfd8d4',5); [g.ln([[700,q],[1220,q]],3,'#33282b') for q in (235,)]; g.ln([[960,70],[960,400]],3,'#33282b')
    crowd(g,[(330,900,500,1,'ed',dict(eyes='happy',mouth='grin',armR=-1.4,front=tie,lean=.1)),(610,850,470,1,'ed2',dict(eyes='happy',mouth='grin',armR=-.9,armL=-.9,front=tie)),(1600,900,500,-1,'mus',dict(eyes='happy',mouth='grin',armR=-1.45,front=tie,lean=-.1,red=.2)),(1340,850,470,-1,'son',dict(eyes='happy',mouth='grin',armR=-1.0,front=tie))])
    person(g,960,990,560,1,'hunt',dict(HU,eyes='half',mouth='frown',brow=1,tilt=.16,armR=.05,armL=-.05,red=.35))
def glow(g,x,y,r,a=.55): raw(g,f'<circle cx="{x}" cy="{y}" r="{r}" fill="{g.rg([(0,"#ffdf8a",a),(1,"#ffdf8a",0)],x,y,r)}"/>')
def nightov(g,a=.34): raw(g,f'<rect width="1920" height="1080" fill="#1c2340" fill-opacity="{a}"/>')
def lampd(g,x,y): raw(g,f'<g transform="translate({x} {y})" stroke="#33282b" stroke-width="4" stroke-linejoin="round"><path d="M-34 0h68l-10 -16h-48Z M-7 -16V-90H7V-16Z" fill="#8a6a34"/><path d="M-60 -90L-34 -150H34L60 -90Z" fill="#f7d06a"/></g>')
def win(g,x,y,w,h): rect(g,x,y,w,h,'#2c3a5a',8,1,'#5a4030'); raw(g,f'<circle cx="{x+w*.7}" cy="{y+h*.3}" r="26" fill="#f3ecc9"/>'); g.ln([[x+w/2,y],[x+w/2,y+h]],6,'#5a4030'); g.ln([[x,y+h/2],[x+w,y+h/2]],6,'#5a4030')
def f6(g):
    room(g,'#8a7a68','#5f4836',740); win(g,1280,100,330,360); person(g,1430,930,430,-1,'son',dict(eyes='wide',mouth='o',armR=.1)); nightov(g); glow(g,640,640,620); desk(g,430,880,560,230); lampd(g,530,846)
    g.o.insert(len(g.o),''); person(g,1010,1000,600,-1,'hunt',dict(faceExtra=mst,eyes='angry',mouth='teeth',armR=-1.5,armL=.2,lean=-.06)); raw(g,'<g transform="translate(850 838) rotate(-14)" stroke="#33282b" stroke-width="4">'+'<path d="M-54 0Q0 14 54 0Q50 10 0 14Q-50 10 -54 0Z" fill="#cbb98c"/><path d="M-38 0Q-36 -36 0 -38Q36 -36 38 0Q0 10 -38 0Z" fill="#dccb9e"/></g>')
def f7(g):
    room(g,'#8a7a68','#5f4836',700); win(g,180,90,330,340); rect(g,1240,200,480,20,'#6b4a30'); [rect(g,1270+i*70,200-h,50,h,c,3) for i,(h,c) in enumerate(((110,'#a3543f'),(90,'#50647a'),(120,'#8a7a55'),(80,'#c9b98c'),(100,'#5f6b58')))]; nightov(g,.3); glow(g,1000,620,760,.5)
    person(g,760,960,600,1,'son',dict(eyes='half',mouth='flat',look=(3,6),armR=-1.35,armL=-1.25,tilt=.1)); desk(g,560,860,1010,260); sub(g,1130,800,2.3,1,0); lampd(g,1440,836); raw(g,'<g stroke="#33282b" stroke-width="3"><path d="M760 842l70 -10l4 12l-70 10Z" fill="#c98a3a"/><ellipse cx="900" cy="838" rx="34" ry="14" fill="#8a7a55"/></g>')
def cam(g,x,y,s): raw(g,f'<g transform="translate({x} {y}) scale({s})" stroke="#33282b" stroke-width="3" stroke-linejoin="round"><path d="M0 30L-50 190M0 30L50 190M0 30L6 194" stroke-width="6" stroke="#6b4a30"/><path d="M-44 -34H30V34H-44Z" fill="#5a4030"/><path d="M-44 -26L-70 -18V18L-44 26Z" fill="#33383f"/><ellipse cx="-72" cy="0" rx="8" ry="16" fill="#9fb7bb"/></g>')
def f8(g):
    lake(g,430,[[-10,1060],[500,1020],[900,900],[1300,770],[1930,700]],4,'#c3cfca'); sub(g,560,760,1.35); [raw(g,f'<ellipse cx="560" cy="795" rx="{r}" ry="{r*.16}" fill="none" stroke="#eef4ee" stroke-width="3" opacity=".6"/>') for r in (190,260)]
    person(g,960,960,480,-1,'son',dict(armR=-1.2,armL=-1.0,lean=-.2,look=(3,5),mouth='smile',legs=22)); person(g,1640,960,520,-1,'hunt',dict(HU,eyes='angry',mouth='smile',armR=-1.4,lean=-.06)); cam(g,1330,760,1.15)
def f9(g):
    room(g,'#b39a78','#7a5a40',740); rect(g,120,80,440,400,'#6b4a30'); [rect(g,150+i%4*100,110+i//4*120,80,100,'#d8c79a',3) for i in range(12)]; person(g,1380,960,560,-1,'doc',dict(DO,armR=-1.35,handR=ph,mouth='flat',brow=0,eyes='open')); person(g,620,985,540,1,'ed',dict(front=tie,armR=-1.3,armL=-1.1,eyes='wide',mouth='grin')); desk(g,330,900,760,240); person(g,1760,820,380,-1,'hunt',dict(HU,eyes='half',mouth='smile',armR=.1))
def f10(g):
    room(g,'#a39a90','#6f5a4a',740); rect(g,1270,90,360,380,'#cfd8d4',6); g.ln([[1450,90],[1450,470]],4,'#33282b'); raw(g,'<path d="M430 980V520Q430 440 520 440H700Q780 440 780 520V980Z" fill="#8a5a50" stroke="#33282b" stroke-width="5"/>'); person(g,620,960,560,1,'old',dict(faceExtra=lines,eyes='closed',mouth='o',chair=1,armR=-.7,armL=-.5)); raw(g,'<path d="M400 720q40 -30 60 0V990H400Z M760 720q40 -30 60 0V990H760Z" fill="#a37266" stroke="#33282b" stroke-width="5"/>')
    person(g,1230,1000,500,-1,'ji',dict(back=cape,front=collar,bun=1,handR=hatheld,armR=-.75,armL=-.55,eyes='open',mouth='flat',brow=-.5,look=(2,1)))
def f11(g):
    lake(g,430,None,6,'#b9c4c6'); sub(g,840,720,2.3,1,0,-16,1); raw(g,'<ellipse cx="850" cy="800" rx="260" ry="30" fill="none" stroke="#eef4ee" stroke-width="4" opacity=".7"/>'); raw(g,'<path d="M1120 1090Q1180 900 1400 880T1930 840V1090Z" fill="#cdb98d" stroke="#6b5a3e" stroke-width="4"/>'); person(g,1540,1030,560,-1,'ji',dict(JI,armR=-2.4,armL=.2,tilt=.18,mouth='flat',brow=.8,look=(2,0)))
def f12(g):
    room(g,'#b39a78','#7a5a40',740); win(g,1330,90,420,430); g.clip([[1338,98],[1742,98],[1742,512],[1338,512]]); person(g,1540,760,560,-1,'hunt',dict(HU,eyes='happy',mouth='smile',armR=0)); g.end(); g.ln([[1540,90],[1540,520]],6,'#5a4030')
    person(g,420,960,560,1,'ed',dict(front=tie,armR=-1.35,handR=money,eyes='happy',mouth='grin')); person(g,1130,960,560,-1,'doc',dict(DO,armR=-1.35,handR=ph,mouth='flat')); desk(g,470,930,560,200); person(g,1650,1050,420,-1,'ji',dict(JI,armR=-1.2,look=(3,0),mouth='flat',eyes='half'))
FS=[f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12]
if __name__=='__main__':
    os.makedirs('fj',exist_ok=True)
    for i in ([int(a) for a in sys.argv[1:]] or range(1,13)):
        g=Ink(i+20); FS[i-1](g); out(g,f'fj/{i:02d}')
