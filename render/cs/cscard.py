import sys,os,subprocess
from csfolk import *
import ink
SF='font-family="Noto Serif CJK SC" font-weight="900"'; SA='font-family="Noto Sans CJK SC" font-weight="900"'
def T(g,x,y,s,t,c='#33282b',a='middle',f=SF): g.add(f'<text x="{x}" y="{y}" {f} font-size="{s}" text-anchor="{a}" fill="{c}">{t}</text>')
R=lambda x,y,w,h:np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],float)
def sh(g,x,y,w=70,h=9): g.fill(np.array([[x+w*math.cos(t),y+h*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#5a3a28',.35,4)
def dust(g,n,c,x0=0,x1=1920,s=8):
    q=np.random.RandomState(s)
    for _ in range(n): x,y=q.uniform(x0,x1),q.uniform(0,1080); a=q.uniform(20,130); g.fill(np.array([[x+a*math.cos(t),y+a*.5*math.sin(t)] for t in np.linspace(0,6.28,14)]),c,.10,14)
def tag(g,x,y,t,lv='Lv.1',c='#9be07a'): # 头顶昵称
    w=len(t)*27+30; g.add(f'<rect x="{x-w/2}" y="{y-34}" width="{w}" height="44" rx="10" fill="#1f2a30" opacity=".82"/>'); T(g,x,y-3,27,t,c,f=SA); g.add(f'<rect x="{x-w/2+4}" y="{y+14}" width="{w-8}" height="9" rx="4" fill="#33282b"/><rect x="{x-w/2+6}" y="{y+16}" width="{(w-12)*(0 if c=="#c9c4b8" else 1)}" height="5" rx="2" fill="#e2584a"/>')
def boss(g):
    g.fill(R(0,0,1920,1080),g.lg([(0,'#f1dcae'),(.6,'#e2bf86'),(1,'#c89a62')],0,0,0,1080)); dust(g,50,'#8a6238')
    T(g,70,104,60,'你','#5a3420','start'); T(g,150,98,30,'废品回收站老板，穿越过来三个月','#5a3420','start',SA)
    sh(g,400,960,190,16); draw(g,'you',380,960,3.75,dict(eyes='half',mouth='smirk',brow=-.6,armR=-1.25,handR='pole',pr=180,armL=.35))
    for i,(x,y,o,n,d) in enumerate(((960,520,dict(eyes='coin',mouth='grin',armR=-1.5,handR='cash',armL=-.4),'来钱了',''),(1320,520,dict(eyes='closed',mouth='frown',tear=1,brow=.9,tilt=.14,armR=-.75,armL=-.75,fr=1),'节哀顺变',''),(1680,520,dict(eyes='open',look=(3,4),mouth='flat',brow=-1,armR=-1.1,handR='phone',armL=.3),'算账',''),
        (960,960,dict(eyes='wide',mouth='yell',sweat=1,armR=-2.3,armL=2.3,step=1.2,lean=.08),'开溜',''),(1320,960,dict(eyes='happy',mouth='smile',armR=-1.9,armL=.2),'欢迎光临',''),(1680,960,dict(eyes='half',mouth='flat',brow=.4,armR=.1,armL=-.1),'就这？',''))):
        sh(g,x,y); draw(g,'you',x,y,1.8,o); T(g,x,y+50,32,n,'#5a3420')
def players(g):
    g.fill(R(0,0,1920,1080),g.lg([(0,'#bfe0e2'),(.5,'#f3e6bf'),(.62,'#e2bf86'),(1,'#c08e58')],0,0,0,1080)); dust(g,40,'#8a6238')
    T(g,70,100,58,'内测玩家','#3a3a34','start'); T(g,330,95,28,'人手一套布衣、布裤、布靴，死了也不掉','#3a3a34','start',SA)
    L=((240,'mang','徒手打天下',dict(eyes='star',mouth='yell',armR=-2.2,armL=1.1,brow=-1,step=1.1),'见啥打啥'),(620,'mei','我先截个图',dict(eyes='happy',mouth='grin',armR=-1.9,armL=-.5,tilt=.08),'死之前先看风景'),(1000,'fen','理性分析',dict(eyes='open',mouth='flat',armR=-1.25,handR='phone',look=(2,3),armL=.2),'分析完照样送'),(1380,'dao','第十次一定行',dict(eyes='half',mouth='smile',armR=-.9,handR='knife',armL=.3),'聚居地常驻死者'))
    for x,w,n,o,d in L: sh(g,x,640); draw(g,w,x,640,2.25,o); tag(g,x,150,n); T(g,x,694,30,d,'#4a3420')
    sh(g,1730,640); draw(g,'pi',1720,640,2.25,dict(eyes='half',mouth='flat',brow=.6,armR=-1.4,armL=-.3,fl=-1)); T(g,1720,694,30,'聚居地的人','#4a3420'); T(g,1720,730,23,'穿兽皮，觉得来了群疯子','#6a4a30',f=SA)
    T(g,70,800,38,'死一次的流程','#4a3420','start'); S='#4a3420'
    G0=lambda x,y:(sh(g,x,y+4,120,10),draw(g,'mang',x,y,1.3,dict()) if 0 else None)
    # 躺下
    x=330; y=985; sh(g,x,y-30,150,11); out0=len(g.o); draw(g,'mang',0,0,1.5,dict(eyes='x',mouth='o',armR=-1.2,armL=1.2)); body=g.o[out0:]; del g.o[out0:]; g.add(f'<g transform="translate({x-120} {y-62}) rotate(90)"><g transform="translate(0 0)">'.replace('rotate(90)','rotate(82)')+''.join(body)+'</g></g>'); tag(g,x+70,838,'徒手打天下',c='#c9c4b8'); T(g,x,y+54,28,'趴下','#4a3420')
    for a in (560,1010,1440): g.ln(np.array([[a,930],[a+90,930]],float),9,'#8a5a38',1,0,0); g.fill(np.array([[a+84,912],[a+116,930],[a+84,948]],float),'#8a5a38')
    x=840; th=np.linspace(0,6.28,60); g.shp(np.stack([x+78*np.cos(th),920+78*np.sin(th)],1),'#1f2a30',5,'#33282b'); g.ln(np.stack([x+66*np.cos(th[:46]-1.57),920+66*np.sin(th[:46]-1.57)],1),10,'#9be07a',1,0,0,0); T(g,x,944,66,'10','#f3ead2'); T(g,x,1039,28,'等十秒','#4a3420')
    x=1290; y=985; [g.fill(np.array([[x+a-w,y],[x+a+w,y],[x+a+w*.5,y-230],[x+a-w*.5,y-230]],float),'#a9f0e0',.28,8) for a,w in ((0,80),(0,46))]; sh(g,x,y); draw(g,'mang',x,y,1.15,dict(eyes='star',mouth='yell',armR=-2.3,armL=2.3)); T(g,x,y+54,28,'又活了','#4a3420')
    x=1715; [T(g,x,862+i*44,30,t,c,f=SA) for i,(t,c) in enumerate((('第二次 1 分钟','#4a3420'),('第三次 5 分钟','#4a3420'),('第四次 半小时','#7a3a24'),('死满十次 下线','#b8342c')))]
def beasts(g):
    g.fill(R(0,0,1920,1080),g.lg([(0,'#9fcfd6'),(.45,'#f6e3b4'),(.56,'#dcb27a'),(1,'#b98450')],0,0,0,1080)); 
    q=np.random.RandomState(5)
    for x0,w,h in ((300,380,150),(880,300,110),(1500,460,180)): P_=cr([[x0-w,600,1],[x0-w*.6,600-h*.7],[x0-w*.2,600-h],[x0+w*.3,600-h*.85],[x0+w*.7,600-h*.4],[x0+w,600,1]],6,True); g.fill(P_,'#d09a6a',.8,3)
    g.fill(R(0,596,1920,484),g.lg([(0,'#dcb27a'),(1,'#b07a48')],0,596,0,1080))
    for _ in range(90): x,y=q.uniform(0,1920),q.uniform(620,1070); s=q.uniform(8,22); [g.ln(np.array([[x,y],[x+a*s*.4,y-s*.7],[x+a*s*.8,y-s]]),2,['#8f8552','#a9954e','#7a6a3a'][q.randint(3)],.85,.05,.7,0) for a in (-.7,0,.7)]
    T(g,70,100,58,'荒野和家当','#4a3420','start')
    sh(g,330,880,240,18); ape(g,320,880,1.75); T(g,330,950,36,'大猩猩','#4a2a18'); T(g,330,990,25,'比人大一圈，扔那玩意儿能炸死人','#5a3a24',f=SA)
    sh(g,700,880,60); draw(g,'fen',690,880,1.27,dict(eyes='wide',mouth='o',sweat=1,armR=-1.2,armL=.6)); T(g,690,944,24,'人这么大','#5a3a24',f=SA)
    sh(g,960,880,130,11); hyena(g,950,880,1.35); T(g,950,950,36,'灰背鬣狗','#4a2a18'); T(g,950,990,25,'附近最弱的野兽，照样打不过','#5a3a24',f=SA)
    sh(g,1530,880,330,20); truck(g,1520,880,1.08); T(g,1520,950,36,'昨天还是报废的皮卡','#4a2a18'); T(g,1520,990,25,'磁铁吊臂捡装备，喇叭负责吆喝','#5a3a24',f=SA)
CARDS=(('boss',boss),('players',players),('beasts',beasts))
if __name__=='__main__': # python3 cscard.py 起 止 输出名
    import cv2
    a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; ims=[]
    for n,f in CARDS[a:b]: g=Ink(1); f(g); g.render('card_',1.); os.replace('card_.png',f'{o}_{n}.png'); ims.append(f'{o}_{n}.png')
    from world import film
    film(o+'.mp4',lambda i:cv2.imread(ims[i]),len(ims),1)
