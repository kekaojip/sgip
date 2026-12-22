from art import *
import art
def stamp(im,fn,s=1.,x=0,y=0,flip=False,dark=None,o=(800,450),a=1.,gray=False):
    """把任意画法当贴纸：缩放、移动、翻转，dark=灰度 时变成剪影"""
    st=rng.bit_generator.state; p=[]; art.OPT['nobg']=True
    for b in(0,255): rng.bit_generator.state=st; t=new(g(b)); r=fn(t); p.append(r if isinstance(r,np.ndarray) else t)
    al=255-np.clip((p[1].astype(np.int16)-p[0]).mean(2),0,255).astype(np.uint8); c=p[0]; art.OPT['nobg']=False
    if gray: c=cv2.cvtColor(c[...,1],cv2.COLOR_GRAY2BGR)
    sx=-s if flip else s; M=np.float32([[sx,0,(o[0]+x-sx*o[0])*S],[0,s,(o[1]+y-s*o[1])*S]])
    if dark is not None: c=cv2.cvtColor(cv2.convertScaleAbs(al,alpha=dark/255),cv2.COLOR_GRAY2BGR)
    c=cv2.warpAffine(c,M,(W*S,H*S),flags=cv2.INTER_AREA); al=cv2.warpAffine(al,M,(W*S,H*S),flags=cv2.INTER_AREA)
    if a<1: c=cv2.convertScaleAbs(c,alpha=a); al=cv2.convertScaleAbs(al,alpha=a)
    im[:]=cv2.add(cv2.multiply(im,cv2.cvtColor(255-al,cv2.COLOR_GRAY2BGR),scale=1/255),c)
def box_(im,q,v,lw=5,gap=.03): fill(im,q,g(v),False); loose(im,q+[q[0]],lw,smooth=False,gap=gap)
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def glow(im,x,y,r,v=200,a=.5): paint(im,cv2.GaussianBlur(mask([(x+r*np.cos(q),y+r*np.sin(q)) for q in np.linspace(0,6.28,16,endpoint=False)]),(0,0),r*.45),g(v),a)
def dawn(im,hi=205,lo=120):
    yy=np.linspace(0,1,H*S)[:,None,None]; im[:]=np.interp(yy,[0,.55,1],[lo,hi,hi])
    ridge(im,[(-40,440),(300,350),(620,420),(940,330),(1260,410),(1640,340)],96,14,60,None,3); ridge(im,[(-40,540),(360,480),(800,530),(1200,470),(1640,520)],62,16,54,None,4)
    fill(im,[(-20,600),(1620,596),(1620,920),(-20,920)],g(84),False); loose(im,[(-20,600),(600,593),(1200,602),(1640,594)],4,gap=.3); brush(im,-100,1600,620,890,120,60,112,.4)
def path(im,v=130): fill(im,[(700,602),(860,602),(1240,920),(300,920)],g(v),False); loose(im,[(700,602),(520,760),(300,920)],3.4,gap=.4); loose(im,[(860,602),(1060,770),(1240,920)],3.4,gap=.4)
def room(im,wv=38,fv=60): im[:]=wv; brush(im,-50,1600,10,660,150,wv-12,wv+18,.5,(40,190),(8,36)); fill(im,[(-20,680),(1620,676),(1620,920),(-20,920)],g(fv),False); loose(im,[(-20,680),(800,677),(1620,678)],4,gap=.2); brush(im,-50,1600,700,890,60,fv-14,fv+14,.5)
def table(im,y=640,v=150,x0=260,x1=1340): box_(im,[(x0,y),(x1,y),(x1+70,y+80),(x0-70,y+80)],v,6); box_(im,[(x0-70,y+80),(x1+70,y+80),(x1+70,y+110),(x0-70,y+110)],70,5); [box_(im,rect(x-20,y+110,x+20,920),50,4) for x in(x0-20,x1+20)]
def lamp(im,x,y): glow(im,x,y-40,150,220,.45); box_(im,[(x-30,y),(x+30,y),(x+22,y-24),(x-22,y-24)],70,4); p=[(x-20,y-24),(x-30,y-60),(x-12,y-96),(x+12,y-96),(x+30,y-60),(x+20,y-24)]; fill(im,p,g(230)); loose(im,p,4,gap=.02,closed=True); fill(im,[(x-7,y-32),(x-8,y-52),(x,y-74),(x+8,y-52),(x+7,y-32)],g(255))
# —— 人
def cord(im,x,y,k=1.): ink(im,[(x-13*k,y-6*k),(x,y),(x+13*k,y-6*k)],6*k,RED,.4,.05); cv2.circle(im,(int(x*S),int(y*S)),int(6*k*S),RED,-1,cv2.LINE_AA); ink(im,[(x-2*k,y+3*k),(x-7*k,y+34*k)],4*k,RED,.6); ink(im,[(x+3*k,y+3*k),(x+8*k,y+40*k)],4*k,RED,.6)
def wback(im,x,y,k=1.,v=205,arm=0):    # 牧秀背影，脚在 (x,y)
    P=lambda p:[(x+a*k,y+b*k) for a,b in p]
    limbs(im,[(P([(-16,-70),(-17,-6)]),[17*k,13*k]),(P([(16,-70),(17,-6)]),[17*k,13*k])],v,4*k)
    for sg in(-1,1): limbs(im,[(P([(sg*40,-292),(sg*58,-230),(sg*(54 if not(arm and sg>0) else 82),-168)]),[24*k,19*k,14*k])],v,4*k)
    d=P([(-34,-312),(34,-312),(50,-290),(40,-200),(66,-56),(-66,-56),(-40,-200),(-50,-290)]); fill(im,d,g(int(v*.72)),False); loose(im,d+[d[0]],4.6*k,smooth=False,gap=.04); [ink(im,P([(a,-190),(a*1.5,-66)]),2.6*k,K,1,.8) for a in(-22,2,24)]
    h=P([(-20,-396),(0,-404),(22,-394),(33,-366),(36,-300),(40,-214),(18,-196),(-16,-196),(-40,-212),(-36,-300),(-33,-366)]); fill(im,h,g(17)); [ink(im,P([(a*.4,-392),(a*.9,-320),(a,-210)]),2.4*k,g(64),1,.8) for a in(-26,-14,-2,11,25)]; cord(im,x,y-322*k,k)
def gback(im,x,y,k=1.,v=205):          # 女孩背影
    P=lambda p:[(x+a*k,y+b*k) for a,b in p]
    limbs(im,[(P([(-10,-50),(-11,-5)]),[13*k,10*k]),(P([(10,-50),(11,-5)]),[13*k,10*k])],v,3.4*k); limbs(im,[(P([(-24,-150),(-40,-120),(-44,-168) if 0 else (-36,-92)]),[14*k,12*k,9*k]),(P([(24,-150),(36,-120),(33,-92)]),[14*k,12*k,9*k])],v,3.4*k)
    d=P([(-22,-164),(22,-164),(30,-150),(26,-110),(40,-44),(-40,-44),(-26,-110),(-30,-150)]); fill(im,d,g(int(v*.86)),False); loose(im,d+[d[0]],3.8*k,smooth=False,gap=.04)
    fill(im,P([(-24,-206),(0,-222),(24,-206),(30,-176),(29,-128),(0,-122),(-29,-128),(-30,-176)]),g(17))
def wfront(im,x,y,k=1.,v=235):         # 牧秀正面全身，低头
    P=lambda p:[(x+a*k,y+b*k) for a,b in p]
    fill(im,P([(-34,-300),(-40,-372),(0,-412),(40,-372),(34,-300),(46,-210),(-46,-210)]),g(15)); limbs(im,[(P([(-14,-70),(-15,-6)]),[17*k,13*k]),(P([(14,-70),(15,-6)]),[17*k,13*k])],v,4*k)
    d=P([(-34,-310),(34,-310),(50,-290),(38,-200),(62,-56),(-62,-56),(-38,-200),(-50,-290)]); fill(im,d,g(int(v*.74)),False); loose(im,d+[d[0]],4.4*k,smooth=False,gap=.04); limbs(im,[(P([(0,-330),(0,-308)]),[20*k,24*k])],v,3*k)
    f=P([(-24,-366),(-22,-340),(-9,-318),(0,-314),(9,-318),(22,-340),(24,-366),(0,-388)]); fill(im,f,g(v)); loose(im,f,3*k,gap=.02,dbl=0,closed=True)
    for sg in(-1,1): ink(im,P([(sg*5,-348),(sg*11,-346),(sg*17,-350)]),3*k,K,.2); fill(im,P([(sg*2,-396),(sg*26,-380),(sg*32,-300),(sg*36,-226),(sg*22,-230),(sg*22,-330),(sg*12,-372)]),g(15),False)
    ink(im,P([(-5,-328),(0,-329),(5,-328)]),2.4*k,K,.2); cord(im,x,y-296*k,k*.9)
def talkm(im,y=572,w=44,h=36):
    q=[(800-w,y),(800,y-8),(800+w,y),(800+w*.7,y+h*.8),(800,y+h),(800-w*.7,y+h*.8)]; fill(im,q,K); fill(im,[(800-w*.7,y+1),(800,y-5),(800+w*.7,y+1),(800+w*.6,y+8),(800-w*.6,y+8)],g(205),False)
def unclef(im,talk=False):
    im[:]=4; side=lambda sg:[(sg*166,40),(sg*180,-60),(sg*158,-128),(sg*140,-152),(sg*136,-90),(sg*146,-30)]
    face(im,154,-206,206,1.02,.9,(64,27,13,11,0,2),([(-36,-28),(0,-38),(44,-30)],15),[(-54,132),(0,140),(56,130)],[None,side(-1),side(1)],stub=True,wr=2,cloth=80,neck=88)
    fill(im,[(742,546),(770,528),(800,538),(832,528),(860,546),(832,552),(800,548),(770,552)],g(20))
    if talk: talkm(im,566,40,30)
def chieff(im,m=0):   # m 0闭嘴 1说话 2笑
    im[:]=4; cap=[(-128,-96),(-134,-150),(-110,-214),(-56,-254),(0,-264),(56,-254),(110,-214),(134,-150),(128,-96),(60,-122),(0,-128),(-60,-122)]
    face(im,124,-210,206,.86,.62,(53,30,13,11,6,1),([(-34,-34),(4,-54),(42,-40)],7),[(-46,132),(0,140),(48,128)],[None,cap],wr=3,cloth=60,neck=54)
    fill(im,[(792,170),(808,170),(812,186),(788,186)],g(120)); [ink(im,[(800+sg*6,540),(800+sg*30,548),(800+sg*52,584)],7,g(26),.8,.8) for sg in(-1,1)]; fill(im,[(778,614),(822,614),(814,668),(800,694),(788,668)],g(30)); [ink(im,[(800+a,616),(800+a*.5,690)],2,g(110),.8,.8) for a in(-14,-5,5,14)]
    if m==1: talkm(im,564,32,28)
    if m==2:
        q=[(736,552),(770,566),(800,570),(830,566),(866,548),(846,590),(800,602),(756,592)]; fill(im,q,K); fill(im,[(744,560),(800,574),(858,557),(850,574),(800,588),(752,576)],g(210),False); [ink(im,[(x,562),(x,588)],2.4,K,.3,.1) for x in range(758,850,15)]
def copf(im,old=False,side=False):
    im[:]=5; cap=[(-150,-104),(-166,-190),(-120,-236),(0,-262),(120,-236),(166,-190),(150,-104),(0,-128)]
    face(im,126 if not old else 134,-206,200,.92,.72 if not old else .84,(56,30,15,12,(-13 if side else 0),1),([(-34,-34),(0,-44),(38,-34)],8 if not old else 12),[(-32,134),(0,136),(34,134)],[None,cap],wr=3 if old else 0,stub=old,cloth=66,neck=62)
    fill(im,[(640,322),(960,322),(940,352),(800,362),(660,352)],g(12),False); glow(im,800,236,10,230,.9); fill(im,[(786,222),(814,222),(818,246),(800,262),(782,246)],g(214)); loose(im,[(786,222),(814,222),(818,246),(800,262),(782,246)],3,gap=0,closed=True)
    if old:
        for sg in(-1,1): ink(im,[(800+sg*56+44*np.cos(a),432+34*np.sin(a)) for a in np.linspace(0,6.28,18,endpoint=False)],6,K,.5,closed=True)
        ink(im,[(786,428),(800,422),(814,428)],5,K); 
def dadsheep(im,open_=False):
    art.OPT['hp']=True; dadf(im); art.OPT['hp']=False
    for sg in(-1,1): e=[(800+sg*138,392),(800+sg*200,370),(800+sg*276,400),(800+sg*290,436),(800+sg*214,446),(800+sg*142,436)]; fill(im,e,g(214 if sg<0 else 104)); loose(im,e,6,gap=.02,closed=True); fill(im,[(800+sg*176,396),(800+sg*232,400),(800+sg*262,424),(800+sg*200,430)],g(74))
    for sg in(-1,1):
        b=woolc([(800+sg*150,520),(800+sg*156,600),(800+sg*110,676),(800+sg*52,690),(800+sg*70,632),(800+sg*116,590)],9,26); fill(im,b,g(228 if sg<0 else 110),False); loose(im,b[::4],4.5,K,.7,False,.04,.3,True)
    b=woolc([(560,740),(660,686),(800,716),(940,686),(1040,740),(1100,920),(500,920)],11,34); fill(im,b,g(200),False); loose(im,b[::4],5,K,.7,False,.04,.3,True); [ink(im,[(x-11,y),(x,y+9),(x+11,y)],3,K,.6,.9) for x,y in((640,800),(720,840),(800,790),(880,850),(960,800),(600,870),(1000,870))]
    if open_: talkm(im,568,38,52)
# —— 第二段
def flash(im): im[:]=235
def shade_ewe(im): stamp(im,sheep,1.02,60,-30,dark=6)
def shade_dad(im): stamp(im,dad,1.2,40,-60,dark=6,o=(560,770))
def cleaver(im,x,y,s=1.,a=0.,v=8): fill(im,rot([(-10,8),(-6,-26),(8,-28),(10,8)],(x,y),a,s),g(v),False); fill(im,rot([(-26,-28),(-30,-116),(26,-122),(30,-28)],(x,y),a,s),g(v),False)
def doorman(im):
    im[:]=10; fill(im,rect(560,60,1040,800),g(232),False); loose(im,[(560,800),(560,60),(1040,60),(1040,800)],9,smooth=False,gap=.02); fill(im,[(560,800),(1040,800),(1320,920),(280,920)],g(150),False); sil(im,800,806,2.05); limbs(im,[([(890,440),(960,360),(930,250)],[56,46,34])],8,0); cleaver(im,928,240,1.5,.25)
def fallen(im,x=820,y=760,k=1.5):
    P=lambda p:[(x+a*k,y+b*k) for a,b in p]; paint(im,cv2.GaussianBlur(mask(P([(-260,-6),(170,-10),(190,18),(-250,20)])),(0,0),9),K,.7)
    for l in([(-40,-20),(-70,4),(-96,2)],[(-60,-30),(-104,-12),(-124,-6)],[(100,-20),(120,6),(92,8)],[(120,-28),(152,-4),(180,2)]): limbs(im,[(P(l),[24*k,15*k,11*k])],210,4.4)
    b=woolc(P([(-110,-40),(-90,-86),(-20,-108),(70,-104),(130,-70),(140,-24),(60,-4),(-60,-2)]),8,24); fill(im,b,g(238),False); bm=mask(b,False); R=np.zeros_like(im)
    for i in range(90): a,c=P([(rng.uniform(-90,60),rng.uniform(-90,-30))])[0]; ink(R,[(a,c),(a+6,c+30),(a+4,c+60)],rng.uniform(5,12),(255,)*3,1.4,.7)
    paint(im,bm&R[...,0],RED,.94); paint(im,bm&mask(P([(-120,-30),(150,-40),(160,20),(-120,20)])),g(80),.6); [ink(im,[(a-9,c),(a,c+7),(a+9,c)],2.6,K,.5,.9) for a,c in P([(rng.uniform(-80,120),rng.uniform(-90,-20)) for _ in range(34)])]; loose(im,b[::4],5.4,K,.7,False,.04,.4,True)
    f=P([(-104,-62),(-140,-62),(-178,-40),(-216,-14),(-214,0),(-186,2),(-140,-8),(-108,-24)]); fill(im,f,g(240)); loose(im,f,5,gap=.02,closed=True); ink(im,P([(-160,-40),(-150,-35),(-140,-38)]),4.5,K,.3); ink(im,P([(-210,-10),(-204,-14)]),4,K,.2); e=P([(-112,-62),(-90,-70),(-60,-52),(-66,-40),(-100,-48)]); fill(im,e,g(200)); loose(im,e,4.4,gap=.02,closed=True)
def lambs2(im): quad(im,300,730,.55,lamb=True,flip=-1); quad(im,170,752,.5,lamb=True,flip=-1)
def roomdoor(im): room(im,26,44); fill(im,rect(620,110,980,700),g(228),False); fill(im,[(620,700),(980,700),(1160,920),(440,920)],g(120),False); stamp(im,granny,2.1,563,74,o=(236,636)); loose(im,[(620,700),(620,110),(980,110),(980,700)],10,smooth=False,gap=.02)
def leaf(im): box_(im,rect(620,110,980,700),58,7); [loose(im,[(x,116),(x+2,696)],3,gap=.2) for x in(710,800,890)]; [box_(im,rect(628,y,972,y+26),44,4) for y in(210,560)]; box_(im,rect(920,400,956,430),120,4)
def seep(im,k):
    r=np.random.default_rng(4)
    for i in range(3+k*4):
        x=r.uniform(400,1220); l=r.uniform(30,70)*(1+k); ink(im,[(x,632),(x+r.normal(0,4),632+l*.5),(x+r.normal(0,5),632+l)],r.uniform(6,13),(3,3,3),.8,.5)
    fill(im,[(800-140*k,792),(800,778),(800+150*k,790),(800+100*k,812),(800-110*k,812)],(3,3,3))
def yardmen(im,x0=-1):
    for x,y,s,h in((1330,780,1.25,False),(1180,800,1.32,True),(1450,812,1.42,False),(1040,790,1.2,False)): sil(im,x,y,s,h,face=-1)
def chiefb(im,x=890,y=812,s=1.36):
    sil(im,x,y,s,face=-1); fill(im,[(x-34*s,y-318*s),(x-22*s,y-344*s),(x+8*s,y-346*s),(x+24*s,y-316*s)],g(8)); ink(im,[(x-66*s,y-170*s),(x-70*s,y)],9,K,.5); ink(im,[(x-48*s,y-200*s),(x-66*s,y-170*s)],22,g(8),.5)
def backs(im): [sil(im,x,1010,s,h) for x,s,h in((130,1.9,False),(400,1.75,True),(1230,1.8,False),(1480,1.95,True))]
# —— 第三段
def field(im):
    dawn(im,226,176); fill(im,[(-20,600),(1620,596),(1620,920),(-20,920)],g(96),False)
    for i in range(13): x=-700+i*250; loose(im,[(800+(x-100)*.12,600),(x,920)],5,gap=.1); [grass(im,800+(x-100)*(.12+.88*u**1.6)+rng.normal(0,4),600+320*u**1.6,5,10+40*u,g(24),2+2*u) for u in np.linspace(.12,1,8)]
def hoe(im): wback(im,840,800,1.25,arm=1); ink(im,[(930,560),(1010,760)],9,g(50),.8,.05); fill(im,[(1000,752),(1040,742),(1048,786),(1012,800)],g(30),False)
def chain(im,pts,k=1.,v=150):
    q=resamp(spl(pts),17*k)
    for i,(a,b) in enumerate(q): ink(im,[(a+9*k*np.cos(t),b+(6 if i%2 else 3)*k*np.sin(t)) for t in np.linspace(0,6.28,8,endpoint=False)],4*k,K,.2,closed=True); ink(im,[(a+9*k*np.cos(t),b+(6 if i%2 else 3)*k*np.sin(t)) for t in np.linspace(0,6.28,8,endpoint=False)],2.4*k,g(v),.2,closed=True)
def tied(im):
    room(im,24,46); fill(im,rect(1130,140,1370,360),g(180),False); loose(im,rect(1130,140,1370,360)+[(1130,140)],7,smooth=False,gap=.02); [ink(im,[(x,140),(x,360)],10,g(12),.5,.05) for x in(1190,1250,1310)]
    fill(im,[(900,690),(1200,690),(1040,920),(560,920)],g(78),False); box_(im,rect(470,-10,530,760),64,6); wback(im,850,810,1.3,215); chain(im,[(530,690),(600,780),(720,800),(828,796)],1.2)
def corner(im): room(im,30,50); fill(im,[(800,-10),(1620,-10),(1620,700),(800,680)],g(20),False); loose(im,[(800,0),(800,680)],5); stamp(im,granf,.42,300,190); fill(im,[(1010,700),(1040,610),(1190,610),(1230,700),(1260,820),(980,820)],g(60)); loose(im,[(1010,700),(980,820),(1260,820),(1230,700)],5); limbs(im,[([(1030,640),(1010,740),(1080,770)],[34,28,20]),([(1200,640),(1226,740),(1160,770)],[34,28,20])],64,4)
def wshadow(im): stamp(im,lambda t:wback(t,400,850,2.1),1,0,0,dark=4,a=.82)
def pot(im): p=[(690,560),(910,560),(930,620),(890,680),(710,680),(670,620)]; fill(im,p,g(40)); loose(im,p,6,gap=.02,closed=True); fill(im,[(684,562),(800,546),(916,562),(800,580)],g(120))
def steam(im): [ink(im,[(x,540),(x-26,470),(x+20,400),(x-14,320)],15,g(118),3,.9) for x in(740,800,860)]
def shedwall(im): room(im,56,70); [loose(im,[(x,0),(x+4,676)],3,gap=.25) for x in range(60,1600,120)]
def shovel(im): box_(im,rect(790,150,812,600),124,4.4); box_(im,[(766,150),(836,150),(836,176),(766,176)],124,4.4); q=[(730,590),(872,590),(866,700),(800,766),(736,700)]; fill(im,q,g(92)); loose(im,q,5,gap=.02,closed=True)
def hoof(im,x,y,a,k=1.):     # 袖子+蹄子，朝 a 方向
    P=lambda p:rot(p,(x,y),a,k); s=P([(-74,330),(-64,120),(62,120),(76,330)]); fill(im,s,g(110),False); loose(im,s+[s[0]],6,smooth=False,gap=.02); b=woolc(P([(-62,128),(-56,40),(-40,-26),(40,-26),(56,40),(62,128),(0,146)]),8,24); fill(im,b,g(226),False); loose(im,b[::4],4.6,K,.6,False,.04,.3,True)
    for sg in(-1,1): h=P([(sg*4,-20),(sg*42,-18),(sg*48,-76),(sg*30,-128),(sg*8,-112)]); fill(im,h,g(34)); loose(im,h,5,gap=.02,closed=True); ink(im,P([(sg*30,-34),(sg*34,-76)]),3,g(110),.5,.9)
def hooves(im): im[:]=14; brush(im,-50,1600,20,890,170,20,44,.5); hoof(im,560,560,.24,1.35); hoof(im,1040,560,-.24,1.35)
def legs(im):
    room(im,34,64); fill(im,rect(-20,-10,1620,120),g(16),False)
    for i,x in enumerate(range(110,1600,150)):
        v=(84,52,110,66,96,58)[i%6]
        for d in(-32,32):
            limbs(im,[([(x+d,-20),(x+d*1.05,360),(x+d,650)],[66,56,46])],v,5)
            if (i*2+(d>0)) in(1,4,5,9,12,14,15,18): 
                b=woolc([(x+d-30,650),(x+d-26,720),(x+d+26,720),(x+d+30,650),(x+d,636)],7,20); fill(im,b,g(230),False); loose(im,b[::4],4,K,.6,False,.04,.3,True); [ (fill(im,[(x+d+s*2,716),(x+d+s*25,716),(x+d+s*30,772),(x+d+s*5,776)],g(16),False)) for s in(-1,1)]
            else: q=[(x+d-26,690),(x+d+22,690),(x+d+28,740),(x+d+60,758),(x+d+60,776),(x+d-28,776)]; fill(im,q,g(22),False); loose(im,q+[q[0]],4,smooth=False,gap=.02); limbs(im,[([(x+d,640),(x+d,694)],[40,36])],v,4)
def bones(im):
    im[:]=12; table(im,420,150,180,1420); fill(im,rect(100,530,1500,920),g(40),False); lamp(im,1290,440)
    for x,y in((330,470),(600,462),(860,476),(1090,464)): p=[(x+96*np.cos(a),y+24*np.sin(a)) for a in np.linspace(0,6.28,14,endpoint=False)]; fill(im,p,g(232)); loose(im,p,4,gap=.02,closed=True); [limbs(im,[([(x-40+j*26,y-6-j*9),(x+16+j*26,y-16+j*4)],[13,13])],246,3) for j in(0,1)]
# —— 纸、书
def desk(im): im[:]=26; brush(im,-60,1600,0,890,150,18,48,.5,(120,420),(8,30)); [loose(im,[(-10,y),(800,y+6),(1620,y-4)],3.4,gap=.25) for y in(150,420,690)]
def paper(im): box_(im,[(380,110),(1210,86),(1240,790),(400,812)],226,5); brush(im,400,1100,130,780,40,214,236,.4)
def ptext(im,rows,n,size=104,y0=290,dy=170,c=(14,14,14)):
    k=0
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if k<n and ch!=' ': text(im,ch,805-(len(r)-1)*size*.56+i*size*1.12,y0+j*dy+((i*37)%11-5),size,c,'NotoSerifCJK-Black.ttc',wob=4,rot=((i*53)%9-4))
            k+=1
def brushhand(im,x=0,y=0): ink(im,[(1010+x,560+y),(1130+x,300+y)],20,g(60),.5,.05); fill(im,[(1000+x,560+y),(1020+x,568+y),(992+x,612+y)],K); limbs(im,[([(1210+x,930+y),(1160+x,720+y),(1090+x,560+y)],[130,104,84])],210,5); [limbs(im,[([(1130+x,520+y+i*28),(1070+x,500+y+i*28),(1030+x,512+y+i*28)],[34,30,24])],240,4) for i in range(4)]
def torn(im,j): r=np.random.default_rng(j); x,y=800+r.uniform(-330,330),380+r.uniform(-240,240); q=[(x+70*np.cos(a)*r.uniform(.6,1.3),y+58*np.sin(a)*r.uniform(.6,1.3)) for a in np.linspace(0,6.28,7,endpoint=False)]; box_(im,q,228,3.4); ink(im,[(x-34,y-10),(x,y-16),(x+30,y-4)],9,K,2); ink(im,[(x-20,y+16),(x+24,y+12)],7,K,2)
def book(im):
    desk(im); q=[(240,170),(780,140),(800,170),(820,140),(1360,170),(1390,800),(820,780),(800,800),(780,780),(210,800)]; box_(im,q,196,6); fill(im,[(786,150),(800,170),(814,150),(826,780),(800,800),(774,780)],g(110),False)
    for i in(0,1,4): x=1290-i*62; [ink(im,[(x+rng.normal(0,2),y),(x+rng.normal(0,3),y+rng.uniform(26,52))],6,g(50),2,.3) for y in range(220,700,62)]
    stamp(im,sheep,.62,-460,40,o=(930,480),gray=True); 
def bookline(im,s,n): [text(im,ch,1130 if j<8 else 960,230+(j%8)*66,52,(16,16,16),'NotoSerifCJK-Black.ttc',wob=3) for j,ch in enumerate(s) if j<n]
# —— 第四段
def dog(im,x=800,y=790,k=1.9):
    P=lambda p:[(x+a*k,y+b*k) for a,b in p]; paint(im,cv2.GaussianBlur(mask(P([(-90,-4),(90,-4),(100,14),(-100,14)])),(0,0),10),K,.8)
    b=P([(-24,-150),(-52,-110),(-64,-40),(-58,0),(66,0),(70,-50),(46,-110),(26,-150)]); fill(im,b,g(14)); loose(im,b,3.4,g(84),gap=.3,closed=True)
    for sg in(-1,1): q=P([(sg*12,-90),(sg*34,-88),(sg*32,-8),(sg*38,2),(sg*8,2)]); fill(im,q,g(18),False); loose(im,q,3,g(76),gap=.3,smooth=False)
    h=P([(-34,-178),(-40,-206),(-52,-250),(-24,-226),(0,-232),(24,-226),(52,-250),(40,-206),(34,-178),(18,-146),(0,-138),(-18,-146)]); fill(im,h,g(16)); loose(im,h,3.4,g(96),gap=.2,closed=True)
    for sg in(-1,1): e=P([(sg*17+8*np.cos(a),-192+6*np.sin(a)) for a in np.linspace(0,6.28,10,endpoint=False)]); fill(im,e,g(240)); cv2.circle(im,tuple(int(z*S) for z in P([(sg*17+2,-192)])[0]),int(3.6*k*S),K,-1,cv2.LINE_AA)
    fill(im,P([(-9,-164),(9,-164),(0,-154)]),g(70)); ink(im,P([(-10,-148),(0,-152),(10,-148)]),3,g(90),.4)
def longshadow(im): fill(im,[(1240,920),(1000,800),(910,700),(950,690),(1100,770),(1620,850),(1620,920)],K); stamp(im,lambda t:(sil(t,800,800,1.4),cleaver(t,900,520,1.3,.3)),1.15,560,60,dark=5)
def emptytable(im): room(im,28,40); table(im,560,140); lamp(im,1150,590); box_(im,[(640,590),(840,586),(850,618),(640,622)],112,1.5,.6); 
def lane(im):
    night(im); path(im,84)
    for x,s in((-430,.8),(420,.62)): stamp(im,lambda t:(house(t),),s,x+(0 if x<0 else 520),-20 if s>.7 else -40,o=(300,630))
def gbucket(im,x=800,y=800,k=1.5): gback(im,x,y,k,225); box_(im,[(x+40*k,y-88*k),(x+86*k,y-88*k),(x+78*k,y-30*k),(x+48*k,y-30*k)],60,4); ink(im,[(x+42*k,y-88*k),(x+44*k,y-112*k),(x+62*k,y-120*k),(x+82*k,y-110*k),(x+84*k,y-88*k)],4,g(150),.5)
def bucket(im):
    im[:]=16; brush(im,-60,1600,0,890,130,14,44,.5); el=lambda rx,ry,cy:[(800+rx*np.cos(a),cy+ry*np.sin(a)) for a in np.linspace(0,6.28,26,endpoint=False)]
    q=[(420,500),(1180,500),(1090,930),(510,930)]; fill(im,q,g(88),False); [loose(im,[(420+i*108,520),(510+i*83,930)],4,gap=.1) for i in range(8)]; fill(im,el(382,132,500),g(150)); loose(im,el(382,132,500),7,gap=.02,closed=True); fill(im,el(340,108,512),g(5)); loose(im,el(340,108,512),5,gap=.02,closed=True); [ink(im,el(r,r*.31,520),3,g(48),.8,closed=True) for r in(70,140,220)]
def jar(im): limbs(im,[([(1500,40),(1300,120),(1130,190)],[110,90,64])],206,5); q=rot([(-46,-70),(46,-70),(54,60),(22,96),(22,124),(-22,124),(-22,96),(-54,60)],(1010,220),.9,1.2); fill(im,q,g(52),False); loose(im,q+[q[0]],5,smooth=False,gap=.02); [limbs(im,[([(1100,170+i*26),(1050,160+i*26),(1010,176+i*26)],[30,27,22])],238,4) for i in range(4)]
def pour(im): ink(im,[(894,304),(850,390),(836,506)],15,(4,4,4),1.5,.1); ink(im,[(890,306),(846,392),(832,504)],2.6,g(80),1,.5)
# —— 第五段
def ajar(im): im[:]=5; fill(im,[(700,90),(960,130),(960,770),(700,810)],g(170),False); fill(im,[(700,810),(960,770),(900,920),(420,920)],g(74),False); loose(im,[(700,810),(700,90),(960,130),(960,770)],7,smooth=False,gap=.02)
def intruder(im): stamp(im,lambda t:sil(t,840,800,1.86,face=-1),1,0,0)
def threshold(im):
    dawn(im,214,150); box_(im,rect(-20,-10,900,660),92,6); [loose(im,[(x,y),(x+44,y+1),(x+44,y+20),(x,y+20)],2.4,K,.6,False,.3,0,True) for x,y in((90,120),(140,142),(700,90),(760,300),(60,480),(110,502))]; fill(im,rect(330,130,660,660),g(8),False); loose(im,[(330,660),(330,130),(660,130),(660,660)],8,smooth=False,gap=.02); box_(im,rect(300,650,700,690),120,5)
def feet(im):
    for x,y in((610,668),(660,706)):
        limbs(im,[([(x-190,y-46),(x-100,y-24),(x,y)],[62,56,46])],70,5); b=woolc([(x-14,y-28),(x+62,y-22),(x+64,y+24),(x-12,y+28)],7,20); fill(im,b,g(230),False); loose(im,b[::4],4,K,.6,False,.04,.3,True)
        for d in(0,1): q=[(x+56,y-20+d*22),(x+108,y-16+d*20),(x+116,y-4+d*18),(x+58,y+1+d*22)]; fill(im,q,g(18),False); loose(im,q+[q[0]],3,g(90),smooth=False,gap=.2)
def grab(im,j):
    r=np.random.default_rng(j+20); a=j*6.283/9+r.uniform(-.2,.2); c,s=np.cos(a),np.sin(a); x,y=800+c*1150,460+s*820; hx,hy=800+c*220,470+s*150; limbs(im,[([(x,y),((x+hx)/2+s*30,(y+hy)/2-c*30),(hx,hy)],[120,92,56])],10,0)
    for f in(-.6,-.25,.08,.4): b=a+np.pi+f; limbs(im,[([(hx,hy),(hx+84*np.cos(b),hy+84*np.sin(b))],[24,15])],10,0)
def grabbg(im): dawn(im,214,150); glow(im,800,470,230,250,.6); quad(im,800,540,.8,lamb=True)
# —— 第六段
def tubwall(im): litwall(im)
def sh_half(im): stamp(im,lambda t:(sil(t,800,800,1.25),[fill(t,[(800+sg*24,414),(800+sg*70,408),(800+sg*116,438),(800+sg*108,452),(800+sg*64,442),(800+sg*24,434)],K) for sg in(-1,1)]),1.,-170,0,dark=6); limbs(im,[([(690,520),(800,470),(880,400)],[50,40,30])],6,0)
def sh_chain(im): chain(im,[(880,400),(960,330),(1080,330),(1190,420),(1230,560)],1.5,6)
def floorh(im):
    im[:]=20; brush(im,-60,1600,0,890,170,14,52,.5,(120,420),(8,30)); [loose(im,[(-10,y),(800,y+8),(1620,y-4)],4,gap=.2) for y in(180,430,700)]
    limbs(im,[([(-40,640),(260,600),(470,560)],[150,110,70])],190,6); limbs(im,[([(470,560),(560,548)],[74,70])],238,5); [limbs(im,[([(560,520+i*24),(640,508+i*30),(700,520+i*30)],[27,24,18])],238,4) for i in range(4)]; limbs(im,[([(520,520),(580,470),(630,462)],[28,24,18])],238,4)
    ink(im,[(414,508),(438,560),(426,622)],9,RED,.6,.05); ink(im,[(426,622),(440,690)],6,RED,1); ink(im,[(430,618),(470,684)],6,RED,1)
def fchain(im): chain(im,[(860,120),(980,300),(900,470),(1080,600),(1300,640),(1620,760)],2.1,140)
def behind(im): im[:]=30; brush(im,-60,1600,0,880,130,18,42,.5); fill(im,rect(980,80,1330,780),g(220),False); loose(im,[(980,780),(980,80),(1330,80),(1330,780)],9,smooth=False,gap=.02); fill(im,[(980,780),(1330,780),(1100,920),(420,920)],g(96),False)
def bgirl(im): stamp(im,lambda t:gback(t,800,800,1.55),1.,355,-20,dark=7); cleaver(im,1080,650,.8,.1)
def bdad(im): stamp(im,lambda t:(sil(t,800,800,1.5),[fill(t,[(800+sg*28,336),(800+sg*84,330),(800+sg*138,366),(800+sg*128,382),(800+sg*76,370),(800+sg*28,360)],K) for sg in(-1,1)]),1.25,-360,150,dark=4)
def closedh(im): stamp(im,house,1); fill(im,rect(176,416,296,636),g(40),False); loose(im,rect(176,416,296,636)+[(176,416)],6,smooth=False,gap=.03); [loose(im,[(x,420),(x,632)],2.6,gap=.2) for x in(206,236,266)]; fill(im,rect(353,427,450,508),g(16),False); loose(im,[(401,430),(401,507)],3.4,g(60)); loose(im,[(355,467),(448,470)],3.4,g(60)); fill(im,[(182,640),(292,634),(430,735),(150,752)],g(58),False)
def womtalk(im): black(im); woman(im); talkm(im,553+0,38,26)
# —— 第七段
def woolmen(im):
    for i,(x,s) in enumerate(((180,1.7),(480,1.6),(800,1.75),(1110,1.62),(1420,1.7))):
        sil(im,x,850,s,face=1 if i%2 else -1,v=12)
        W_=[(0,-262,46,17)]+[[(-24,-28,27,30),(26,-28,27,30)],[(-51,-150,19,26),(49,-150,19,26)],[(-24,-28,27,30),(-51,-150,19,26),(49,-150,19,26)]][i%3]
        for dx,dy,rx,ry in W_: b=woolc([(x+dx*s+rx*s*np.cos(a),850+dy*s+ry*s*np.sin(a)) for a in np.linspace(0,6.28,11,endpoint=False)],6,18); fill(im,b,g(214),False); loose(im,b[::4],3.6,K,.6,False,.05,.3,True)
        for sg in(-1,1): fill(im,[(x+sg*20*s,850-306*s),(x+sg*50*s,850-310*s),(x+sg*80*s,850-288*s),(x+sg*74*s,850-278*s),(x+sg*44*s,850-288*s),(x+sg*20*s,850-292*s)],g(120))
def tally(im): paper(im); [ink(im,[(560+(i%12)*50+(-24 if i%5==4 else 0),600+(i//12)*66+(26 if i%5==4 else 0)),(560+(i%12)*50+(-176 if i%5==4 else rng.normal(0,3)),600+(i//12)*66+(20 if i%5==4 else 48))],5,g(40),1) for i in range(24) if i%12!=4 or 1]
def num(im,s): text(im,s,805,350,250,(14,14,14),'NotoSerifCJK-Black.ttc',wob=4)
def strike(im): ink(im,[(520,380),(800,340),(1100,350)],20,(10,10,10),4,.3); ink(im,[(540,400),(820,372),(1080,330)],14,(10,10,10),4,.3)
def collars(im):
    dawn(im,190,120); box_(im,rect(-20,-10,1620,560),64,5); [loose(im,[(x,0),(x+3,560)],3,gap=.2) for x in range(60,1600,150)]
    for x in(250,620,990,1360): box_(im,rect(x-12,470,x+12,730),110,4.4); chain(im,[(x,520),(x+46,640),(x+20,760),(x+96,790)],1.1); p=[(x+120+34*np.cos(a),796+13*np.sin(a)) for a in np.linspace(0,6.28,12,endpoint=False)]; ink(im,p,13,K,.4,closed=True); ink(im,p,7,g(120),.4,closed=True)
# —— 第八段
def torch(im,x,y,s=1.): glow(im,x,y-20*s,110*s,220,.55); ink(im,[(x,y),(x+4*s,y+130*s)],11*s,g(30),.5,.05); f=[(x-22*s,y+4*s),(x-26*s,y-30*s),(x-8*s,y-60*s),(x+2*s,y-104*s),(x+16*s,y-56*s),(x+26*s,y-26*s),(x+20*s,y+4*s)]; fill(im,f,g(246)); fill(im,[(x-10*s,y),(x-8*s,y-28*s),(x+2*s,y-52*s),(x+11*s,y-22*s),(x+9*s,y)],g(190))
def mob(im,k=0,dx=0):
    for x,s,h,t_ in((x+dx,s,h,t_) for x,s,h,t_ in((230,1.25,0,1),(420,1.15,1,0),(600,1.3,0,1),(800,1.2,0,0),(980,1.28,1,1),(1170,1.16,0,0),(1360,1.3,0,1))): sil(im,x,800,s,bool(h),v=9); (torch(im,x+62*s,800-330*s,s*(1.+.08*k)),limbs(im,[([(x+44*s,800-230*s),(x+66*s,800-220*s),(x+64*s,800-262*s)],[24*s,20*s,16*s])],9,0)) if t_ else None
def cellup(im): im[:]=4; brush(im,-60,1600,0,890,120,4,20,.6); fill(im,[(480,130),(1120,130),(1050,640),(550,640)],g(210),False); loose(im,[(480,130),(1120,130),(1050,640),(550,640),(480,130)],12,smooth=False,gap=.02); [ink(im,[(x,660),(x+rng.normal(0,10),900)],5,g(34),2,.4) for x in range(560,1060,60)]
def cellw(im): stamp(im,lambda t:wback(t,800,810,1.5,arm=1),1.,0,-160,dark=10); cord(im,800,166,1.5)
def hatch_l(im): box_(im,[(470,120),(1130,120),(1058,650),(542,650)],34,7); [loose(im,[(x,124),(800+(x-800)*.79,646)],4,g(6),gap=.1) for x in(600,730,860,990)]
def post(im): box_(im,rect(776,180,828,800),70,6); box_(im,[(560,300),(1040,296),(1040,338),(560,342)],70,6); wfront(im,802,770,1.34); [limbs(im,[([(802+sg*66,388),(802+sg*140,350),(802+sg*200,322)],[30,25,18])],228,5) for sg in(-1,1)]; [ink(im,[(802+sg*184,296),(802+sg*196,348)],8,g(150),.5) for sg in(-1,1)]; [ink(im,[(748,y),(802,y+8),(858,y)],8,g(150),.6,.05) for y in(470,560)]; [ink(im,[(560+i*34,810-(i%3)*12),(640+i*30,770+(i%4)*10)],12,g(54),1,.1) for i in range(13)]
def pyard(im): bg(im); tree(im); closedh(im)
def grann(im): stamp(im,granny,1.75,700,130,o=(236,636)); ink(im,[(0,0),(1,1)],1,K)
def gate(im,sg):
    q=rect(200,60,800,860) if sg<0 else rect(800,60,1400,860); box_(im,q,54,8); x0=q[0][0]; [loose(im,[(x0+i*100,66),(x0+i*100+3,854)],4,gap=.15) for i in range(1,6)]; [box_(im,rect(x0+8,y,x0+592,y+40),40,5) for y in(200,660)]; x=760 if sg<0 else 840; ink(im,[(x+24*np.cos(a),460+24*np.sin(a)) for a in np.linspace(0,6.28,14,endpoint=False)],10,g(150),.4,closed=True)
def gatebg(im): im[:]=10; fill(im,rect(200,60,1400,860),g(26),False); path(im,40); torch(im,720,560,.35); torch(im,860,570,.3); torch(im,790,575,.26); box_(im,rect(60,20,200,920),44,7); box_(im,rect(1400,20,1540,920),44,7)
def hatchf(im): night(im); q=[(520,560),(1080,560),(1180,800),(420,800)]; fill(im,q,g(2),False); loose(im,q+[q[0]],9,smooth=False,gap=.02); box_(im,[(500,300),(1100,300),(1080,560),(520,560)],70,7); [loose(im,[(x,304),(800+(x-800)*.95,556)],4,gap=.1) for x in(620,740,860,980)]
def peek(im): stamp(im,girlf_,.5,0,250); [ [limbs(im,[([(x+i*22,772),(x+i*22+2,806),(x+i*22,832)],[21,19,14])],238,3.6) for i in range(4)] for x in(560,972)]
def girlf_(im): girlf(im); m=im.max(2)<=6; im[m]=im[m]
# —— 第九段
def gran_h(im): art.OPT['hp']=True; granf(im); art.OPT['hp']=False
def oldsheep(im): stamp(im,sheep,.8,-420,40,dark=7,o=(930,770))
def lead(im): lane(im); 
def pair(im): stamp(im,granny,1.6,470,150,o=(236,636),dark=6); stamp(im,lambda t:wback(t,900,790,.92),1,0,0,dark=8); box_(im,rect(950,650,1010,700),20,3)
def cellar(im,two=True):
    im[:]=9; brush(im,-60,1600,0,890,190,6,30,.55,(60,240),(12,40)); fill(im,rect(1010,130,1190,230),g(240),False); [ink(im,[(x,130),(x,230)],9,K,.4,.05) for x in(1055,1100,1145)]; loose(im,rect(1010,130,1190,230)+[(1010,130)],8,smooth=False,gap=.02)
    paint(im,cv2.GaussianBlur(mask([(1010,230),(1190,230),(860,860),(380,860)],False),(0,0),26),g(120),.42)
    if two: stamp(im,lambda t:wback(t,560,840,1.02),1,0,0,dark=5)
    stamp(im,lambda t:gback(t,700 if two else 620,850,1.25),1,0,0,dark=5)
def dig(im):
    im[:]=24; brush(im,-60,1600,0,890,230,10,60,.6,(30,160),(10,36)); fill(im,[(480,380),(800,300),(1130,380),(1190,620),(800,730),(430,620)],g(7)); lamp(im,1330,300)
    q=[(650,520),(700,450),(800,440),(880,480),(960,520),(960,560),(800,580),(660,566)]; fill(im,q,g(196)); loose(im,q,6,gap=.02,closed=True); fill(im,[(690,470),(780,452),(820,486),(720,506)],g(40)); ink(im,[(820,486),(900,520),(950,524)],4,K); [ink(im,[(840+i*18,496+i*7),(850+i*18,520+i*5)],3,K,.4) for i in range(4)]
    for sg in(-1,1): limbs(im,[([(800+sg*560,930),(800+sg*420,800),(800+sg*330,690)],[110,90,66])],206,5); [limbs(im,[([(800+sg*330-sg*8,660+i*26),(800+sg*270,640+i*26),(800+sg*236,650+i*28)],[28,25,19])],236,4) for i in range(4)]
def granpush(im): stamp(im,granny,2.0,560,190,o=(236,636),dark=5)
def stone(im): room(im,18,36); q=[(420,600),(1180,600),(1250,700),(350,700)]; box_(im,q,120,6); box_(im,[(350,700),(1250,700),(1230,800),(370,800)],70,6); fill(im,[(520,620),(1080,620),(1110,676),(490,676)],g(160),False); [ink(im,[(540+i*40,630+(i%3)*12),(600+i*40,632+(i%3)*12)],2.6,g(90),.6) for i in range(13)]
def blade_(im): q=[(560,640),(960,600),(980,624),(960,650),(580,668)]; fill(im,q,g(236),False); loose(im,q+[q[0]],4.6,smooth=False,gap=.02); limbs(im,[([(1140,606),(960,626)],[34,32])],50,4); limbs(im,[([(1420,930),(1300,740),(1130,620)],[90,72,56])],176,5); [limbs(im,[([(1130-i*30,580),(1118-i*30,610),(1124-i*30,646)],[29,27,22])],240,4) for i in range(4)]
# —— 第十段
def crawler(im,x,y,k=1.,flip=1,v=60):
    P=lambda p:[(x+a*k*flip,y+b*k) for a,b in p]
    for d,c in((22,int(v*.6)),(0,v)): limbs(im,[(P([(-80+d,-120),(-92+d,-60),(-84+d,-10)]),[34*k,26*k,20*k]),(P([(90+d,-110),(60+d,-40),(110+d,-8)]),[44*k,36*k,24*k])],c,4*k); [fill(im,P([(a+d-12,-14),(a+d+12,-14),(a+d+14,4),(a+d-14,4)]),g(14),False) for a in(-84,110)]
    b=P([(-100,-130),(-90,-168),(0,-176),(90,-160),(116,-120),(80,-92),(-20,-96),(-86,-100)]); fill(im,b,g(v+24)); loose(im,b,5*k,gap=.03,closed=True); w=woolc(P([(-60,-170),(0,-190),(70,-176),(60,-140),(0,-136),(-50,-142)]),7*k,20*k); fill(im,w,g(222),False); loose(im,w[::4],4*k,K,.6,False,.04,.3,True)
    h=P([(-96,-150),(-124,-166),(-152,-146),(-158,-112),(-146,-88),(-118,-92),(-100,-116)]); fill(im,h,g(228)); loose(im,h,4.6*k,gap=.02,closed=True); fill(im,P([(-98,-146),(-104,-174),(-134,-180),(-156,-156),(-130,-154),(-112,-130)]),g(20),False); e=P([(-112,-134),(-90,-142),(-70,-128),(-92,-118)]); fill(im,e,g(200)); loose(im,e,3.6*k,gap=.02,closed=True); ink(im,P([(-146,-130),(-138,-129)]),4*k,K,.2); ink(im,P([(-154,-104),(-140,-101)]),3*k,K,.2)
def village(im): night(im); [stamp(im,house,s,x,-26,o=(300,630)) for x,s in((-250,.7),(330,.6),(900,.74))]
def hay(im): [ink(im,[(x,y),(x+rng.uniform(-50,50),y-rng.uniform(4,50))],4,g(int(rng.uniform(90,170))),1,.6) for x,y in zip(rng.uniform(300,1300,150),rng.uniform(800,860,150))]
def sheeptable(im): stamp(im,sheep,.92,-560,130,flip=True,o=(930,480),gray=True); stamp(im,sheep,.92,400,130,o=(930,480),gray=True); stamp(im,lambda t:ewef_(t),.62,0,-60)
def ewef_(im): ewef(im,red=False)
def hoard(im): room(im,26,44); box_(im,[(520,560),(1080,560),(1080,790),(520,790)],74,7); box_(im,[(500,420),(1100,420),(1080,560),(520,560)],50,7); [ (fill(im,[(560+i*52,556),(580+i*52,530-(i%3)*12),(612+i*52,530-(i%3)*12),(626+i*52,556)],g(190+(i%2)*40)),loose(im,[(560+i*52,556),(580+i*52,530-(i%3)*12),(612+i*52,530-(i%3)*12),(626+i*52,556)],3,gap=0,closed=True)) for i in range(9)]; lamp(im,1260,770)
def chiefarm(im): sil(im,360,840,1.8,v=9); limbs(im,[([(430,470),(560,520),(700,540)],[52,44,30])],9,0); fill(im,[(326,260),(346,216),(400,214),(424,262)],g(9))
def lastdoor(im): im[:]=5; box_(im,rect(560,80,1040,820),40,8); [loose(im,[(x,84),(x,816)],4,g(8),gap=.1) for x in(680,800,920)]; fill(im,[(560,822),(1040,822),(1160,870),(440,870)],g(196),False)
def lastsh(im): fill(im,[(700,822),(890,822),(930,870),(660,870)],K,False)
# —— 第十一段
def leave(im): dawn(im,232,150); path(im,170); glow(im,800,520,240,255,.6)
def two(im): wback(im,740,800,1.12,215); gback(im,850,804,1.12,225); limbs(im,[([(806,612),(812,650)],[15,13]),([(812,650),(822,690)],[14,12])],220,4)
def police(im): night(im); [glow(im,x,650,130,255,.8) for x in(640,960)]; box_(im,[(520,700),(1080,700),(1080,590),(990,570),(930,480),(670,480),(610,570),(520,590)],64,7); fill(im,[(690,500),(910,500),(956,570),(644,570)],g(20),False); [fill(im,[(x+30*np.cos(a),640+22*np.sin(a)) for a in np.linspace(0,6.28,12,endpoint=False)],g(252)) for x in(585,1015)]; box_(im,rect(740,452,860,480),190,4); [fill(im,rect(x-34,700,x+34,760),K,False) for x in(590,1010)]
def cops(im,both=True):
    for x,f in((400,1),(1210,-1)) if both else ((400,1),): sil(im,x,830,1.5,face=f); fill(im,[(x-44,830-470),(x-50,830-500),(x-20,830-520),(x+30,830-520),(x+52,830-498),(x+44+f*22,830-470)],g(8))
def smoke(im): dawn(im,196,120); [ (fill(im,rect(x,500-h,x+w,604),g(28),False),loose(im,[(x,604),(x,500-h),(x+w,500-h),(x+w,604)],4,smooth=False)) for x,w,h in((480,90,20),(610,130,60),(800,80,0),(930,120,40),(1090,80,10))]; [ink(im,[(x,470),(x-30,380),(x+24,270),(x-40,150),(x+10,20)],40,g(74),7,.6) for x in(560,680,860,1000)]
def report(im): paper(im); [ink(im,[(480,y),(480+rng.uniform(420,660),y+rng.normal(0,3))],8,g(70),2,.1) for y in range(330,740,52)]; text(im,'结案报告',805,220,86,(20,20,20),'NotoSerifCJK-Black.ttc',wob=2)
def ewegirl(im): quad(im,960,800,1.7); P=[(812,560),(840,600),(880,618)]; ink(im,P,13,RED,.8,.05); ink(im,[(838,600),(828,660)],7,RED,1); ink(im,[(844,602),(850,668)],7,RED,1); stamp(im,girl,2.0,-720,110,o=(1290,650))
