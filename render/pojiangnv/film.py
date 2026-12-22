from art import *
from engine import *
import engine,sfx,sys
def T(s): return len(s.replace(' ',''))*.235+.42
P=[]
def shot(name,layers,lines,cam0=(800,450,1.),cam1=(800,450,1.08),tail=.25,lead=.15,**k):
    t=lead; subs=[]
    for l in lines: subs.append((t,t+T(l)-.12,l)); t+=T(l)
    s=Shot(name,t+tail,layers,cam0,cam1,subs=subs,**k); P.append(s); return s
FL=dict(light=(800,430,820,560,.3,1.08)); CL=dict(light=(780,420,640,560,.28,1.06))
def blinkers(f,at): b=lambda t:at<t<at+.14; return [Layer(lambda im:f(im),show=lambda t:not b(t)),Layer(lambda im:f(im,True),show=b)]
ev=[]
def E(s,at,a,v): ev.append((P.index(s),at,a,v))
s=shot('棺材',[Layer(night,.6),Layer(coffin),Layer(lid,1,lambda t:dict(y=-5*abs(np.sin(t*21))*(3.9<t<4.3),rot=.35*np.sin(t*25)*(3.9<t<4.3),px=800))],['你听说过破羊女吗','我们村有一门祖传的手艺','把养了一年的肥羊  封进棺材'],(800,480,1.),(800,520,1.2),fade=(.9,0),**FL); E(s,3.9,sfx.knock(2,.2),.55)
s=shot('开棺',[Layer(night,.6),Layer(coffin),Layer(coffin_in),Layer(hand,show=lambda t:t>1.95),Layer(lid,1,lambda t:dict(x=1500*seg(t,.2,1.5),y=60*seg(t,.4,1.5),rot=5*seg(t,.3,1.5)))],['开棺的时候','爬出来的  是个女人'],(800,500,1.1),(740,500,1.42),tail=.5,**FL); E(s,.1,sfx.creak(1.4),.4); E(s,1.95,sfx.hit(),.55)
shot('排队',[Layer(wall,.8),Layer(queue)],['村里娶不上媳妇的  都来求我爸','我爸做这个  是一把好手'],(760,450,1.02),(900,450,1.16),**FL)
shot('喜宴',[Layer(wall,.7),Layer(feast)],['那天村长办喜事  娶第十八个','我爸喝了一肚子闷酒'],(800,430,1.),(640,470,1.14),light=(800,420,900,560,.35,1.06))
s=shot('夜路',[Layer(night,.6),Layer(moon,.4),*[Layer(lambda im,k=k:drunk(im,k),1,lambda t:dict(x=-180+95*t,y=-6*abs(np.sin(t*4.4)),rot=2.2*np.sin(t*2.2),px=620,py=790),show=lambda t,k=k:int((t+.36)/.71)%2==k) for k in(0,1)]],['嫌人家抠门  桌上连块肉都没有'],(760,480,1.05),(860,480,1.12),**FL)
for i in range(5): E(s,.35+i*.71,sfx.step(),.3)
shot('羊圈',[Layer(barn,.8),Layer(lambda im:quad(im,900,740,1.5),1,lambda t:dict(y=1.5*np.sin(t*2.4))),Layer(lambda im:quad(im,520,770,.62,lamb=True),1,lambda t:dict(x=14*np.sin(t*.9),y=-4*abs(np.sin(t*3.6)),px=520,py=770)),Layer(lambda im:quad(im,1290,790,.6,lamb=True,flip=-1),1,lambda t:dict(rot=1.5*np.sin(t*2.7),px=1290,py=790))],['回来就盯上了我家羊圈','里头有两只刚生的羊羔','名字还是我起的'],(800,470,1.),(720,560,1.2),**FL)
shot('女孩',blinkers(girlf,1.9),['我说阿爸  我给你杀只鸡吧'],(800,430,1.02),(800,430,1.12),**CL)
s=shot('巴掌',[Layer(litwall,1),Layer(sh_arm,1,lambda t:dict(rot=-9+7*seg(t,0,.9)+26*seg(t,1.35,1.5),px=560,py=800),show=lambda t:t<1.5),Layer(black,show=lambda t:t>=1.5,boil=1)],['他一巴掌扇过来'],(800,450,1.02),(820,430,1.1),tail=.2); E(s,1.48,sfx.hit(1.4),.95)
shot('父亲',[Layer(dadf,show=lambda t:int(t*5.5)%2==0 or t>5),Layer(lambda im:dadf(im,True),show=lambda t:int(t*5.5)%2==1 and t<=5)],['他说畜牲就是畜牲','饿急了  先咬的是自己的崽'],(800,470,1.),(800,450,1.16),**CL)
bump=lambda t:np.exp(-((t%1.15)-.55)**2/.006)
s=shot('撞栏',[Layer(barn,.8),Layer(lambda im:quad(im,960,790,2.,True),1,lambda t:dict(x=-75*bump(t),y=6*bump(t))),Layer(rails,1.05,lambda t:dict(x=-9*bump(t),rot=-.3*bump(t)))],['母羊在圈里  疯了一样撞栏杆','铁丝扎进肉里  毛都红了'],(800,500,1.),(700,560,1.16),shake=lambda t:5*bump(t),**FL)
for i in range(5): E(s,.5+i*1.15,sfx.knock(1),.75)
shot('妈妈',blinkers(lambda im,shut=False:(black(im),woman(im,shut,mom=True))[1],3.4),['我妈走之前  跟我说过一句话','我不在了  你就把这只羊当成我'],(800,440,1.),(800,425,1.14),light=(780,420,660,580,.3,1.0))
s=shot('剪铁丝',[Layer(wire,show=lambda t:t<1.5),Layer(lambda im:wire(im,True),show=lambda t:t>=1.5),Layer(lambda im:scis(im,.24),1,lambda t:dict(y=60*(1-seg(t,0,1.2))),show=lambda t:t<1.45),Layer(lambda im:scis(im,.03),show=lambda t:t>=1.45)],['我爬起来  剪开了圈门'],(800,450,1.05),(800,500,1.2),tail=.6,shake=lambda t:4*(1.5<t<1.7),**FL); E(s,1.45,sfx.grind(.16),.9); E(s,1.5,sfx.knock(1),.4)
s=shot('刀影',[Layer(litwall),Layer(sh_lamb,1,lambda t:dict(rot=.8*np.sin(t*22),px=1130,py=800)),Layer(sh_knife,1,lambda t:dict(rot=-6*(1-seg(t,1.6,2.4)),px=540,py=800))],['母羊冲出去的时候','我爸的刀  已经架在羊羔脖子上','他说  你敢过来试试'],(800,460,1.),(960,560,1.3),**FL); E(s,2.2,sfx.grind(.9),.35)
s=shot('母羊',blinkers(ewef,2.6),['母羊停住了','它盯着我爸  看了很久'],(800,400,1.0),(800,360,1.26),tail=1.0,light=(800,360,700,560,.28,1.06)); E(s,.2,sfx.heart(s.dur-.3,58),.5); E(s,s.dur-1.2,sfx.riser(1.15),.22)
rise=lambda t:dict(px=1000,py=772,rot=26*(1-seg(t,.1,2.1)),s=.7+.3*seg(t,.1,2.1),y=30*(1-seg(t,.1,2.1)))
s=shot('直立',[Layer(bg,.55),Layer(tree,.8),Layer(house,.8),Layer(granny,.8),Layer(girl,.9),Layer(fence,.95),Layer(shadow),Layer(sheep,1,rise),Layer(knife),Layer(dad,1,lambda t:dict(x=-18*seg(t,1.4,2.3),rot=-2.5*seg(t,1.4,2.3),px=560,py=770)),Layer(fg,1.35)],['然后  它站起来了','像人一样  两条腿站着'],(800,450,1.),(830,420,1.18),tail=.9,light=(800,520,900,540,.34,1.08),shake=lambda t:4*seg(t,1.6,2.)*(1-seg(t,2.,2.7))); E(s,1.9,sfx.hit(3.),.95)
s=shot('奶奶',[Layer(granf)],['奶奶的脸一下就白了','她说血羊直立','这是要出人命的'],(800,440,1.),(800,430,1.22),tail=1.1,fade=(0,.9),**CL); E(s,s.dur-1.1,sfx.knock(1),.5)
if __name__=='__main__':
    if sys.argv[1:]==['sheet']: sheet(P,'sheet.jpg',3)
    else:
        st=np.cumsum([0]+[x.dur for x in P]); tot=st[-1]; print('总长',tot)
        A=[(0,sfx.drone(tot),.2),(0,sfx.wind(st[2]),.2),(st[4],sfx.wind(P[4].dur),.2),(st[-3],sfx.wind(tot-st[-3]),.16)]+[(st[i]+a,x,v) for i,a,x,v in ev]
        sfx.mix(tot,A,'a.wav'); render(P,'out.mp4','a.wav',crf=21)
