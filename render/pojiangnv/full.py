import sys
from film import *
from art2 import *
import film
ev=[]   # (镜头名, 秒, 声音代号, 参数, 音量, 空间)
def fx(n,at,k,*a,v=.4,r=(1.2,.3),p=0.): ev.append((n,at,k,a,v,r,p))
for s in film.P: s.subs=s.subs
def sh(n,layers,lines,c0=(800,450,1.),c1=(800,450,1.1),**k): return shot(n,layers,lines.split('|'),c0,c1,**k)
def mk(f,*a,**k): return lambda im:(f(im,*a,**k),None)[1]
def all_(*f): return lambda im:([x(im) for x in f],None)[1]
def tk(f0,f1,end,rate=5.5): on=lambda t:int(t*rate)%2==1 and t<end; return [Layer(f0,show=lambda t:not on(t)),Layer(f1,show=on)]
def ck(f,at): b=lambda t:at<t<at+.14; return [Layer(mk(f),show=lambda t:not b(t)),Layer(mk(f,True),show=b)]
WD=dict(light=(800,470,940,600,.34,1.06)); DY=dict(light=(800,450,1050,680,.5,1.04)); PP=dict(light=(800,440,820,560,.36,1.04))
aft=lambda a:(lambda t:t>=a); bef=lambda a:(lambda t:t<a)
# ===== 二 =====
sh('扑',[Layer(litwall),Layer(shade_dad,1,lambda t:dict(rot=-3*seg(t,.5,.8),px=560,py=770)),Layer(shade_ewe,1,lambda t:dict(x=-150*seg(t,.35,.75),y=30*seg(t,.35,.75),rot=-17*seg(t,.35,.75),px=1000,py=780))],'母羊扑上去|咬住了我爸的耳朵',(800,450,1.),(740,500,1.2),shake=lambda t:6*(.6<t<1.1),**FL); fx('扑',.6,'boom',1.6,v=.5); fx('扑',.35,'rustle',.5,v=.3)
sh('大伯',[Layer(black,boil=1),Layer(doorman,show=bef(2.75))],'大伯正好从门口过|抢过刀就上',(800,470,1.),(810,430,1.2),tail=.45); fx('大伯',.1,'step',v=.4); fx('大伯',.75,'step',v=.45); fx('大伯',2.45,'blade',v=.4); fx('大伯',2.78,'boom',2.4,v=.55)
sh('倒下',[Layer(night,.6),Layer(lambs2),Layer(fallen)],'羊倒下的时候|头还朝着那两只羊羔',(820,560,1.25),(620,620,1.42),**WD); fx('倒下',0,'wind',5.,v=.2); fx('倒下',2.2,'bleat',.7,430,v=.07,p=-.6)
sh('踹',tk(mk(dadf),mk(dadf,True),4.8),'我爸踹了它两脚|说你个畜牲  装什么深情',(800,460,1.04),(800,440,1.2),**CL); fx('踹',.35,'wood',1.6,v=.4); fx('踹',.95,'wood',1.7,v=.45)
sh('出主意',tk(mk(unclef),mk(unclef,True),4.6),'大伯说别糟蹋了|拿它做个破羊女吧',(800,460,1.),(800,440,1.14),**CL)
sh('拦着',[Layer(granf)],'奶奶死活拦着  说这是悬羊|做出来要害死全家',(800,440,1.1),(800,430,1.3),shake=lambda t:1.2,**CL)
sh('关屋',[Layer(roomdoor),Layer(leaf,1,lambda t:dict(x=-420*(1-seg(t,1.7,2.5))),show=aft(1.7))],'我爸嫌她烦|让我把她关进了屋',(800,450,1.05),(800,430,1.2),tail=.5,**WD); fx('关屋',1.7,'creak',.8,v=.35); fx('关屋',2.45,'latch',v=.6)
sh('渗水',[Layer(night,.6),Layer(coffin),Layer(lid)]+[Layer(mk(seep,k),show=(lambda t,k=k:(k==0 and .8<t<2) or (k==1 and 2<=t<3.2) or (k==2 and t>=3.2))) for k in(0,1,2)],'那口棺材只放了一天|就往外渗黑水',(800,560,1.12),(800,640,1.4),**FL); [fx('渗水',.9+i*.62,'drip',v=.3) for i in range(6)]; fx('渗水',0,'wind',6.,v=.12)
sh('看笑话',[Layer(night,.6),Layer(coffin),Layer(lid),Layer(yardmen,1.05,lambda t:dict(x=40*(1-seg(t,0,2)))),Layer(chiefb,1.12,lambda t:dict(x=60*(1-seg(t,0,1.6)),y=-3*abs(np.sin(t*4))))],'村长带着一帮人|来看笑话',(850,480,1.05),(980,480,1.2),**FL); fx('看笑话',0,'crowd',4.6,v=.2)
sh('打赌',tk(mk(chieff),mk(chieff,1),6),'他说一天能长出个啥|你要能成  我输你两个',(800,450,1.),(800,430,1.16),**CL); fx('打赌',0,'crowd',6.5,v=.09)
sh('撬开',[Layer(night,.6),Layer(coffin),Layer(coffin_in),Layer(lid,1,lambda t:dict(x=900*seg(t,.5,1.6),y=80*seg(t,.7,1.6),rot=6*seg(t,.4,1.6))),Layer(backs,1.35)],'棺材撬开|院子里一下就没声了',(800,470,1.),(800,480,1.14),tail=.8,**FL); fx('撬开',0,'crowd',1.2,v=.16); fx('撬开',.3,'creak',1.3,v=.42); fx('撬开',1.6,'wood',1.8,v=.4)
sh('一样',[Layer(mk(lambda im:(black(im),woman(im,mom=True))),show=bef(3.)),Layer(mk(lambda im:(black(im),woman(im))),1,lambda t:dict(a=seg(t,2.6,3.6)),show=aft(2.6))],'里头爬出来的女人|长得跟我妈  一模一样',(800,440,1.02),(800,425,1.28),tail=1.3,light=(760,420,620,560,.25,1.06),fade=(0,.5)); fx('一样',2.7,'boom',3.6,v=.5); fx('一样',4.4,'heart',2.,v=.35)
# ===== 三 =====
sh('牧秀',[Layer(field,.8),Layer(hoe,1,lambda t:dict(rot=2.4*np.sin(t*2.6),px=840,py=800))],'我爸给她起了个名  叫牧秀|白天赶她下地',(800,500,1.),(830,560,1.24),fade=(.5,0),**DY); fx('牧秀',0,'birds',5.,v=.05); [fx('牧秀',.7+i*1.2,'dig',v=.28) for i in range(4)]
sh('拴着',[Layer(tied)],'晚上拿铁链拴着',(800,470,1.05),(760,560,1.25),tail=.5,**WD); fx('拴着',.2,'drag',1.6,v=.24); fx('拴着',0,'crickets',4.,v=.04)
sh('墙角',[Layer(corner),Layer(wshadow,1,lambda t:dict(x=330*seg(t,.6,4.6)))],'奶奶从那天起就说不出话了|看见牧秀  就往墙角躲',(800,480,1.),(960,560,1.2),**WD); [fx('墙角',.8+i*.9,'step',v=.16) for i in range(4)]
sh('膻味',tk(mk(dadf),mk(dadf,True),2.6),'我爸老说屋里有股羊膻味|越闻越馋',(800,460,1.),(800,440,1.16),**CL)
sh('全宰了',[Layer(wall,.7),Layer(feast),Layer(steam,1,lambda t:dict(y=-10*np.sin(t*1.7),x=8*np.sin(t*2.1),a=.8)),Layer(pot)],'他把剩下的羊全宰了|请全村来吃',(800,440,1.),(800,520,1.24),light=(800,460,900,560,.35,1.06)); fx('全宰了',0,'crowd',5.4,v=.24); [fx('全宰了',.5+i*1.1,'clink',v=.12) for i in range(4)]
sh('没要',ck(girlf,2.2),'他没给我留|我也没要',(800,430,1.06),(800,430,1.2),tail=.5,**CL); fx('没要',0,'crowd',3.6,v=.06)
sh('铁锹',[Layer(shedwall),Layer(shovel,1,lambda t:dict(rot=sum(9*np.exp(-((t-c)/.16)**2) for c in(1.2,2.4))+82*seg(t,3.6,4.),px=800,py=766)),Layer(mk(hoof,1330,700,-1.35,1.),1,lambda t:dict(x=-150*sum(np.exp(-((t-c)/.22)**2) for c in(1.1,2.3,3.5))),show=lambda t:False)],'第二天早上  我爸去拿铁锹|拿了三回  都没拿起来',(800,450,1.05),(800,520,1.2),tail=.5,**WD); [fx('铁锹',c,'wood',.8,v=.3) for c in(1.2,2.4)]; fx('铁锹',4.,'clang',v=.45); fx('铁锹',0,'birds',4.,v=.03)
sh('蹄子',[Layer(hooves,1,lambda t:dict(y=60*(1-seg(t,0,1.3)),rot=.6*np.sin(t*13)*(t>1.8)))],'他低头一看|两只手成了羊蹄子',(800,480,1.),(800,400,1.24),tail=.9,**FL); fx('蹄子',1.4,'boom',3.,v=.5); fx('蹄子',2.,'heart',2.6,v=.4)
sh('门口',[Layer(legs)],'村长家门口已经站满了人|有的坏了手  有的坏了脚',(500,560,1.3),(1100,580,1.3),**WD); fx('门口',0,'crowd',6.,v=.22); fx('门口',.4,'hoofs',5.,v=.2)
sh('骨头',[Layer(bones)],'昨晚那顿羊肉|他们都吃了',(760,470,1.05),(640,490,1.3),tail=.7,**WD); fx('骨头',2.6,'clink',v=.12)
# ===== 四 =====
sh('杀狗',tk(mk(chieff),mk(chieff,1),6.),'村长说羊怕狗|把黑狗杀了  拿狗血泡脚',(800,450,1.),(800,430,1.16),**CL); fx('杀狗',0,'crowd',6.,v=.08)
R1=['黑狗死了','没人压得住她']
sh('写字',[Layer(all_(desk,paper))]+[Layer(mk(ptext,R1,k),show=(lambda t,k=k:k==min(10,int(max(0,t-.7)*2.4)))) for k in range(1,11)]+[Layer(brushhand,1,lambda t:dict(x=-430+((min(9,int(max(0,t-.7)*2.4))%4 if t<2.37 else (min(9,int((t-.7)*2.4))-4))*112)+700*seg(t,5.1,5.8)+6*np.sin(t*21),y=(-190 if t<2.37 else -20)+10*np.sin(t*17)))],'奶奶抢过纸笔  写了一行字|黑狗死了|就没东西压得住她了',(800,450,1.),(800,440,1.1),**PP); fx('写字',.6,'scratch',4.4,v=.26)
sh('老狗',[Layer(night,.6),Layer(longshadow,1,lambda t:dict(x=360*(1-seg(t,.2,2.6)))),Layer(dog)],'我爸一把推开她|去找我家那条老狗',(840,500,1.05),(800,520,1.18),**FL); [fx('老狗',.5+i*.7,'step',v=.3) for i in range(5)]; fx('老狗',2.2,'growl',1.6,v=.14)
sh('狗没跑',[Layer(night,.6),Layer(dog,1,lambda t:dict(rot=.4*np.sin(t*2),px=800,py=790))],'狗没跑|就看了牧秀一眼',(800,470,1.5),(800,440,1.85),tail=.4,**FL); fx('狗没跑',0,'wind',4.6,v=.12)
sh('牧秀看狗',[Layer(mk(lambda im,shut=False:(black(im),woman(im,shut))),show=lambda t:not 1.<t<1.14),Layer(mk(lambda im:(black(im),woman(im,True))),show=lambda t:1.<t<1.14),Layer(black,boil=1,show=aft(1.75))],'',(800,420,1.25),(800,410,1.34),tail=2.2,light=(760,420,620,560,.25,1.06)); fx('牧秀看狗',1.72,'blade',v=.4); fx('牧秀看狗',1.95,'wood',1.6,v=.5)
sh('找不着',[Layer(emptytable)],'等奶奶再想写字|纸和笔都找不着了',(800,520,1.05),(760,590,1.3),**WD); fx('找不着',.4,'rustle',.6,v=.12); fx('找不着',1.3,'wood',.6,v=.14)
sh('我藏的',ck(girlf,1.5),'是我藏的',(800,430,1.18),(800,430,1.26),tail=1.2,**CL)
sh('借血',[Layer(lane,.75),Layer(gbucket,1,lambda t:dict(s=1-.05*t,y=-16*t-4*abs(np.sin(t*4.2)),rot=1.3*np.sin(t*4.2),px=800,py=800))],'一条狗的血不够泡|我爸让我去各家借',(800,500,1.08),(800,520,1.2),**WD); [fx('借血',.3+i*.75,'step',v=.24) for i in range(6)]; fx('借血',.5,'creak',.6,v=.08); fx('借血',2.,'growl',1.4,v=.05,p=.6)
sh('兑血',[Layer(bucket),Layer(pour,show=lambda t:2.2<t<4.9),Layer(jar,1,lambda t:dict(rot=-24*(1-seg(t,1.5,2.2))+24*-seg(t,4.9,5.4),px=1130,py=190))],'我借回来满满一桶|路上又往里兑了死老鼠的血',(800,470,1.02),(800,480,1.2),**WD); fx('兑血',2.2,'pour',2.6,v=.3)
# ===== 五 =====
sh('摸进来',[Layer(ajar),Layer(intruder,1,lambda t:dict(x=70*(1-seg(t,.8,3.)),a=seg(t,.7,1.3)))],'那天半夜|大伯摸进了我家',(820,450,1.),(830,430,1.18),tail=.4,light=(820,440,720,620,.3,1.03),fade=(.5,0)); fx('摸进来',.3,'creak',1.6,v=.36); fx('摸进来',1.6,'step',v=.2); fx('摸进来',2.5,'step',v=.24); fx('摸进来',0,'crickets',4.,v=.04)
sh('扑咬',[Layer(mk(lambda im:(black(im),woman(im))),show=bef(4.6)),Layer(black,boil=1,show=aft(4.6))],'牧秀闻见他身上那股小羊味|扑上去就咬',(800,430,1.),(800,415,1.5),tail=1.,light=(760,420,620,560,.25,1.06),shake=lambda t:5*seg(t,3.6,4.6)); fx('扑咬',2.2,'heart',2.4,v=.4); fx('扑咬',4.3,'drag',.5,v=.4); fx('扑咬',4.6,'boom',2.,v=.6)
LB=[(960,730,1),(1110,790,1),(860,820,1),(1290,740,1),(1400,810,1)]
lam=[Layer(mk(quad,x,y,.55,lamb=True,flip=f),1,(lambda t,i=i,x=x,y=y:dict(x=-10*max(0,np.sin(t*2.3+i*1.7)),rot=-2.4*max(0,np.sin(t*2.3+i*1.7)),px=x,py=y))) for i,(x,y,f) in enumerate(LB)]
sh('大伯死了',[Layer(threshold,.9),Layer(feet,.9)],'第二天一早|大伯躺在自家门口|手脚全是蹄子',(640,520,1.1),(680,610,1.45),fade=(.4,0),**DY); fx('大伯死了',0,'birds',5.,v=.05)
sh('五只羊羔',[Layer(threshold,.9),Layer(feet,.9)]+lam,'旁边围着五只羊羔|在舔他的头发',(900,580,1.2),(980,640,1.4),**DY); fx('五只羊羔',.5,'bleat',.6,440,v=.07); fx('五只羊羔',2.5,'bleat',.6,400,v=.06,p=.5)
sh('人眼',[Layer(mk(ewef,red=False,human=True),show=lambda t:not 2.<t<2.14),Layer(mk(ewef,True,red=False,human=True),show=lambda t:2.<t<2.14)],'那五只羊羔|长的是人的眼睛',(800,380,1.),(800,330,1.35),tail=.9,light=(800,350,700,560,.28,1.06)); fx('人眼',1.6,'boom',2.6,v=.42)
sh('大补',tk(mk(chieff),mk(chieff,1),6.2),'村长拿棍子拨了拨|说这是沾了悬羊的气  吃了大补',(800,450,1.),(800,430,1.18),**CL); fx('大补',0,'crowd',6.8,v=.12)
sh('抢',[Layer(grabbg)]+[Layer(mk(grab,j),1.05,(lambda t,j=j:dict(x=-(np.cos(j*.698)*260)*-1*(1-seg(t,.2+j*.12,.6+j*.12)),y=np.sin(j*.698)*200*(1-seg(t,.2+j*.12,.6+j*.12)),rot=1.5*np.sin(t*17+j)*(t>1.2),px=800,py=460))) for j in range(9)],'话没说完|人就抢上去了',(800,460,1.),(800,480,1.4),tail=.6,shake=lambda t:4*(t>1),**DY); fx('抢',0,'crowd',3.6,v=.5); [fx('抢',.4+i*.22,'rustle',.4,v=.3) for i in range(9)]
R2=['报应','快走','那是羊王']
sh('报应',[Layer(all_(desk,paper))]+[Layer(mk(ptext,R2,k,112,250,185),show=(lambda t,k=k:k==min(8,int(max(0,t-.6)*2.6)))) for k in range(1,9)],'奶奶又写了一张|报应  快走  那是羊王',(800,450,1.),(800,450,1.14),**PP); fx('报应',.5,'scratch',3.2,v=.3)
sh('撕了',[Layer(mk(chieff,2),show=bef(2.)),Layer(desk,show=aft(2.))]+[Layer(mk(torn,j),1,(lambda t,j=j:dict(y=-760*(1-seg(t,1.9+j*.12,3.5+j*.14)),x=50*np.sin(t*2.4+j),rot=70*(1-seg(t,1.9+j*.12,3.6+j*.14))*(1 if j%2 else -1),px=800,py=380)),show=aft(2.)) for j in range(9)],'村长看完笑了|把纸撕得粉碎',(800,440,1.04),(800,450,1.12),tail=.7,**PP); fx('撕了',1.75,'rustle',.7,True,v=.5); fx('撕了',2.5,'rustle',.5,True,v=.35)
sh('羊王好',tk(mk(chieff,2),mk(chieff,1),6.2),'他说羊王好啊  有了羊王|全村的羊都值金子',(800,440,1.04),(800,425,1.3),tail=.5,**CL); fx('羊王好',5.,'boom',2.,v=.25)
# ===== 六 =====
sh('越泡越矮',[Layer(mk(dadsheep),show=lambda t:not 4.4<t<5.8),Layer(mk(dadsheep,True),show=lambda t:4.4<t<5.8)],'我爸越泡越矮  话也不会说了|张嘴就是羊叫',(800,460,1.),(800,450,1.2),tail=.7,fade=(.4,0),**CL); fx('越泡越矮',4.4,'bleat',1.3,190,v=.26)
sw=lambda t:dict(rot=-34+48*(.5+.5*np.sin(t*5.2)),px=880,py=400)
sh('铁链',[Layer(litwall),Layer(sh_half,1,lambda t:dict(rot=2.5*np.sin(t*5.2),px=630,py=800)),Layer(sh_chain,1,sw)],'可他手里那根铁链|一天都没停过',(800,460,1.),(860,500,1.2),shake=lambda t:3*(np.sin(t*5.2)>.93),**FL); [fx('铁链',.3+i*1.208,'drag',.35,v=.42) for i in range(4)]; [fx('铁链',.42+i*1.208,'wood',1.2,v=.3) for i in range(4)]
sh('不动了',[Layer(floorh),Layer(fchain,1,lambda t:dict(x=16*np.sin(t*5.2),y=9*np.sin(t*5.2+1)))],'那天晚上|牧秀躺在地上不动了|铁链还在响',(800,500,1.06),(600,560,1.4),**FL); [fx('不动了',.3+i*1.208,'drag',.35,v=.3) for i in range(5)]
sh('拿着刀',[Layer(behind),Layer(bdad,1,lambda t:dict(y=5*np.sin(t*5.2))),Layer(bgirl,1,lambda t:dict(a=seg(t,.5,1.4)))],'我拿着刀|站到了我爸身后',(840,460,1.),(900,480,1.26),tail=.7,**WD); [fx('拿着刀',.3+i*1.208,'drag',.35,v=.26) for i in range(2)]; fx('拿着刀',1.4,'step',v=.16); fx('拿着刀',2.4,'heart',1.7,v=.42)
sh('不响了',[Layer(floorh),Layer(fchain)],'后来|铁链不响了',(1040,560,1.4),(1060,570,1.5),lead=.9,tail=1.5,fade=(.5,.6),**FL); fx('不响了',.2,'drag',.4,v=.3)
sh('一星期',[Layer(bg,.6),Layer(tree,.8),Layer(closedh)],'过了一个星期|也没人来问我爸去哪了',(800,450,1.),(420,500,1.3),fade=(.4,0),**WD); fx('一星期',0,'wind',5.4,v=.2)
sh('说话了',tk(mk(lambda im:(black(im),woman(im))),mk(womtalk),7.6,4.6),'牧秀能说话了|她头一句说的是|孩子  你得逃出去',(800,440,1.),(800,425,1.2),tail=.7,light=(760,420,640,560,.28,1.03))
# ===== 七 =====
sh('长毛',[Layer(wall,.7),Layer(woolmen)],'没人来问  是因为村里顾不上了|泡过狗血的人  又开始长毛',(500,500,1.25),(1100,500,1.25),**FL); fx('长毛',0,'crowd',7.6,v=.2); fx('长毛',.4,'hoofs',7.,v=.18); fx('长毛',5.,'bleat',.9,230,v=.08)
BL='人沾了羊王也能变成悬羊'
sh('古书',[Layer(book)]+[Layer(mk(bookline,BL,k),show=(lambda t,k=k:k==min(11,int(max(0,t-2.)*2.6)))) for k in range(1,12)],'村长翻出一本古书|上头写着  人沾了羊王|也能变成悬羊',(760,460,1.),(960,430,1.3),**PP); fx('古书',.3,'rustle',.7,v=.3); fx('古书',1.2,'rustle',.5,v=.24)
sh('数人头',[Layer(all_(desk,tally)),Layer(mk(num,'578'))],'他连夜数了数|全村五百七十八口',(800,520,1.2),(800,450,1.08),**PP); fx('数人头',.3,'scratch',2.6,v=.26)
sh('减一个',[Layer(all_(desk,tally)),Layer(mk(num,'578'),show=bef(3.)),Layer(strike,show=lambda t:1.7<t<3.),Layer(mk(num,'577'),show=aft(3.))],'想了想  又减掉一个|那是他自己',(800,430,1.1),(800,370,1.45),tail=.8,**PP); fx('减一个',1.6,'scratch',.5,v=.4); fx('减一个',2.9,'scratch',.7,v=.34)
sh('养毛',tk(mk(chieff,2),mk(chieff,1),7.),'第二天他跟大伙说  都别慌|多吃  多泡  把毛养好',(800,440,1.),(800,430,1.18),**CL); fx('养毛',0,'crowd',7.,v=.12)
sh('狗没了',[Layer(collars)],'黑狗杀完了杀黄狗|家家都听他的',(420,620,1.3),(1180,640,1.3),tail=.4,**DY); fx('狗没了',.8,'drag',.4,v=.14); fx('狗没了',0,'wind',5.,v=.2)
# ===== 八 =====
fl=lambda t:dict(y=3*np.sin(t*7),x=2*np.sin(t*11))
sh('来抓我',[Layer(night,.6),Layer(mk(mob,dx=-115),1,lambda t:dict(s=.62+.09*t,x=115,y=-4*abs(np.sin(t*4)),px=685,py=700))],'奶奶偷了钥匙  从柴房跑出去|带着全村人来抓我',(800,480,1.),(800,520,1.12),fade=(.4,0),shake=lambda t:1.4,**WD); fx('来抓我',0,'crowd',7.5,v=.36); fx('来抓我',0,'fire',7.5,v=.16); fx('来抓我',.3,'hoofs',7.,5,v=.22); fx('来抓我',.2,'latch',v=.2)
sh('地窖',[Layer(cellup),Layer(cellw,1,lambda t:dict(y=8*np.sin(t))),Layer(hatch_l,1,lambda t:dict(y=-560*(1-seg(t,3.7,4.5))),show=aft(3.7))],'牧秀把我塞进地窖|自己站在院子里等',(800,450,1.),(800,400,1.15),tail=1.2,light=(800,400,700,520,.3,1.03)); fx('地窖',0,'crowd',5.4,v=.12); fx('地窖',3.7,'creak',.7,v=.36); fx('地窖',4.45,'latch',v=.6)
sh('绑走',[Layer(night,.6),Layer(mob,.9,fl),Layer(post)],'村长说她就是羊王|绑走  晚上烧',(800,470,1.),(800,430,1.32),tail=.5,**WD); fx('绑走',0,'crowd',5.,v=.42); fx('绑走',0,'fire',5.,v=.24)
sh('再搜搜',[Layer(bg,.6),Layer(tree,.8),Layer(closedh),Layer(grann,1,lambda t:dict(rot=1.4*np.sin(t*8),px=930,py=770))],'人一下都走光了|奶奶还在院里喊|说再搜搜  那孩子肯定在',(800,460,1.),(900,540,1.25),**WD); fx('再搜搜',0,'crowd',2.4,v=.12); fx('再搜搜',0,'wind',7.,v=.18)
sh('院门',[Layer(gatebg),Layer(mk(gate,-1),1,lambda t:dict(x=-560*(1-seg(t,1.2,2.6)))),Layer(mk(gate,1),1,lambda t:dict(x=560*(1-seg(t,1.2,2.6))))],'她一回头|院门关上了',(800,460,1.),(800,460,1.14),tail=.8,shake=lambda t:5*(2.55<t<2.8),**FL); fx('院门',1.2,'creak',1.4,v=.45); fx('院门',2.58,'wood',2.,v=.8); fx('院门',2.75,'latch',v=.6)
sh('爬出来',[Layer(hatchf),Layer(peek,1,lambda t:dict(y=230*(1-seg(t,.6,2.4))))],'我从地窖里|爬出来',(800,480,1.),(800,560,1.34),tail=.7,**FL); fx('爬出来',.1,'creak',.9,v=.34)
sh('当人',ck(girlf,2.3),'我说奶奶|你怎么总想当人呢',(800,430,1.1),(800,430,1.34),tail=1.2,**CL); fx('当人',2.9,'heart',2.4,48,60,v=.34)
# ===== 九 =====
sh('奶奶也是',[Layer(mk(granf),show=bef(1.5)),Layer(mk(gran_h),show=aft(1.5))],'我奶奶|也是一只破羊女',(800,430,1.1),(800,420,1.42),tail=1.,**CL); fx('奶奶也是',1.48,'boom',3.4,v=.7)
sh('自己剥皮',[Layer(night,.6),Layer(moon,.4),Layer(coffin),Layer(coffin_in),Layer(oldsheep,1,lambda t:dict(x=-330*(1-seg(t,.3,4.5)),y=-5*abs(np.sin(t*3)),rot=1.5*np.sin(t*3),px=300,py=790))],'别人是让人剥的|她是自己剥了皮|躺进一口没人要的棺材',(760,470,1.),(720,500,1.2),**FL); fx('自己剥皮',0,'wind',7.5,v=.2); fx('自己剥皮',.4,'hoofs',4.,1.6,v=.28); fx('自己剥皮',5.4,'wood',1.6,v=.4)
sh('骗女人',[Layer(lane,.75),Layer(pair,1,lambda t:dict(s=1-.045*t,y=-14*t-4*abs(np.sin(t*4)),px=800,py=800))],'破羊女生不了孩子|她就从外头骗女人进来|替她生',(800,480,1.05),(840,540,1.25),**WD); [fx('骗女人',.4+i*.78,'step',v=.22) for i in range(8)]; fx('骗女人',0,'crickets',7.,v=.05)
sh('我妈这么来',ck(lambda im,shut=False:(black(im),woman(im,shut,mom=True)),1.7),'我妈就是这么来的',(800,430,1.1),(800,425,1.24),tail=.8,light=(780,420,640,560,.28,1.))
sh('八岁以前',[Layer(cellar)],'我八岁以前  跟我妈住在地窖里|我以为天就那么大',(700,520,1.2),(1000,300,1.35),tail=.5,**WD); [fx('八岁以前',.8+i*1.7,'drip',v=.2) for i in range(4)]
sh('挖出人',[Layer(dig,1,lambda t:dict(y=3*np.sin(t*5)))],'后来我妈在地窖里|挖出一个人|是她找了半辈子的亲人',(800,480,1.),(800,510,1.36),**WD); [fx('挖出人',.3+i*.8,'dig',v=.36) for i in range(4)]; fx('挖出人',3.6,'heart',3.,v=.3)
sh('也躺下了',[Layer(mk(cellar,True),show=bef(3.4)),Layer(mk(cellar,False),1,lambda t:dict(a=seg(t,3.,4.6)),show=aft(3.))],'从那天起  她就拼命往外跑|最后也躺在了那儿',(740,520,1.1),(640,640,1.4),tail=.9,**WD); [fx('也躺下了',.7+i*1.9,'drip',v=.18) for i in range(4)]
sh('踹门',[Layer(all_(lambda im:gatebg(im),lambda im:gate(im,-1),lambda im:gate(im,1)),1,lambda t:dict(x=5*bump(t))),Layer(granpush,1,lambda t:dict(x=-24*bump(t),px=800,py=830,rot=3*bump(t)))],'奶奶使劲踹门|没人听见',(800,480,1.05),(800,540,1.25),shake=lambda t:5*bump(t),**FL); [fx('踹门',.55+i*1.15,'wood',1.7,v=.7) for i in range(3)]
sh('磨刀',[Layer(stone),Layer(blade_,1,lambda t:dict(x=-90*np.sin(t*3.5),y=4*np.sin(t*3.5)))],'院子里|就剩我磨刀的声音',(800,560,1.1),(780,630,1.4),tail=2.2,fade=(0,1.1),**WD); [fx('磨刀',.05+i*.897,'whet',.8,v=.42) for i in range(6)]
# ===== 十 =====
cr=lambda x,y,k,f,i:Layer(mk(crawler,x,y,k,f),1,lambda t:dict(x=-f*(16*t)+0,y=-3*abs(np.sin(t*3+i)),rot=1.2*np.sin(t*3+i),px=x,py=y))
sh('没人站着',[Layer(village,.7),cr(860,700,.8,1,0),cr(500,800,1.3,1,1),cr(1050,840,1.5,-1,2)],'等我赶到村口|已经没几个站着的人了',(800,500,1.),(800,560,1.2),fade=(.5,0),**WD); fx('没人站着',.2,'hoofs',5.,3,v=.3); fx('没人站着',1.6,'bleat',1.,210,v=.14,p=-.5); fx('没人站着',3.2,'bleat',1.1,180,v=.12,p=.5); fx('没人站着',0,'fire',6.,v=.08)
sh('抢草',[Layer(barn,.8),cr(460,800,1.4,-1,0),cr(1120,810,1.5,1,1),Layer(hay),Layer(rails,1.05)],'他们趴在圈里抢草',(800,520,1.1),(800,600,1.3),**FL); fx('抢草',.2,'rustle',2.6,v=.3); fx('抢草',.6,'bleat',.9,200,v=.12)
sh('羊坐屋里',[Layer(room),Layer(sheeptable,1,lambda t:dict(y=2*np.sin(t*1.6))),Layer(all_(lambda im:table(im,680),lambda im:lamp(im,560,720)))],'羊坐在屋里|占着他们的椅子',(800,480,1.),(800,420,1.3),tail=.9,**WD); fx('羊坐屋里',1.5,'clink',v=.16)
sh('不肯走',[Layer(hoard),Layer(chiefarm,1,lambda t:dict(x=10*np.sin(t*2.6)))],'村长不肯走|说半辈子的积蓄都在这儿',(740,520,1.05),(700,560,1.3),**WD); [fx('不肯走',.6+i*.9,'clink',v=.2) for i in range(5)]; fx('不肯走',1.5,'bleat',.8,200,v=.05)
B2='羊肚子里能出人人肚子里也能出羊'
sh('小字',[Layer(book)]+[Layer(mk(bookline,B2,k),show=(lambda t,k=k:k==min(15,int(max(0,t-3.4)*2.7)))) for k in range(1,16)],'他又去翻那本书|翻到最后一行小字|羊肚子里能出人|人肚子里  也能出羊',(800,460,1.05),(1040,440,1.5),tail=.6,**PP); fx('小字',.3,'rustle',.6,v=.34); fx('小字',1.2,'rustle',.6,v=.3); fx('小字',2.1,'rustle',.5,v=.26)
sh('他信了',[Layer(lastdoor),Layer(lastsh,1,lambda t:dict(x=240*(1-seg(t,.4,2.4))))],'他信了|把门关上  拿起了刀',(800,460,1.),(800,600,1.4),tail=1.2,**FL); fx('他信了',1.5,'latch',v=.6); fx('他信了',2.9,'blade',v=.34); fx('他信了',4.2,'boom',2.4,v=.5)
sh('我写的',[Layer(all_(book,lambda im:bookline(im,B2,15))),Layer(lambda im:stamp(im,brushhand,.62,100,80),1,lambda t:dict(x=-60+300*seg(t,2.2,3.4),y=30*seg(t,2.2,3.4)+5*np.sin(t*18)*(t<2.2)))],'那行字|是我写的',(1040,440,1.5),(1000,460,1.3),tail=1.2,**PP); fx('我写的',.1,'scratch',2.,v=.32)
# ===== 十一 =====
sh('走出村子',[Layer(leave,.8),Layer(two,1,lambda t:dict(s=1-.05*t,y=-19*t-3*abs(np.sin(t*4)),rot=.8*np.sin(t*4),px=800,py=800))],'天快亮的时候|牧秀拉着我  走出了村子',(800,500,1.),(800,480,1.16),tail=.9,fade=(1.,.3),**DY); [fx('走出村子',.4+i*.78,'step',v=.2) for i in range(7)]; fx('走出村子',0,'birds',6.,v=.07); fx('走出村子',0,'wind',6.,v=.1)
sh('警察',[Layer(police),Layer(cops),Layer(lambda im:gback(im,800,860,1.2))],'警察问我|村里的人呢',(800,500,1.),(800,560,1.2),fade=(.4,0),**WD); fx('警察',0,'engine',4.,v=.2)
sh('羊圈里',ck(girlf,1.9),'我说|都在羊圈里',(800,430,1.1),(800,430,1.26),tail=1.2,**CL)
sh('不信',ck(lambda im,shut=False:copf(im),9),'年轻的那个不信|去问他师傅',(800,450,1.02),(800,440,1.14),**CL)
sh('师傅说',[Layer(all_(desk,report),show=bef(4.6)),Layer(smoke,.9,show=aft(4.6))],'师傅说  人贩子分赃不均|打起来  着了火|就活下来这一个孩子',(800,450,1.),(800,440,1.2),**PP); fx('师傅说',.2,'rustle',.5,v=.24); fx('师傅说',4.6,'fire',4.,v=.12); fx('师傅说',4.6,'wind',4.,v=.2)
sh('跟着谁',[Layer(copf)],'年轻的又问|那跟着她的是谁',(800,440,1.1),(800,430,1.24),**CL)
sh('回头',[Layer(mk(copf,True),show=bef(1.)),Layer(mk(copf,True,True),show=aft(1.))],'师傅回头|看了一眼',(800,440,1.06),(800,430,1.22),tail=.6,**CL)
sh('母羊红绳',[Layer(leave,.8),Layer(ewegirl)],'是一只母羊',(860,520,1.05),(980,580,1.35),tail=.6,**DY); fx('母羊红绳',0,'birds',3.5,v=.05); fx('母羊红绳',.9,'bleat',.9,300,v=.13)
eb=lambda t:3.<t<3.16
sh('红绳',[Layer(mk(lambda im:(ewef(im,red=False),ropef(im))),show=lambda t:not eb(t)),Layer(mk(lambda im:(ewef(im,True,red=False),ropef(im))),show=eb)],'脖子上|系着根红绳',(800,480,1.02),(800,470,1.3),tail=2.6,light=(800,400,720,580,.28,1.06),fade=(0,1.)); fx('红绳',3.02,'boom',4.,v=.5)
P=film.P
FPS=24; CUM=[0]
SPEED=1.16   # 整体语速；配音到了改成每镜各自的 s.k
import os,json
TM=json.load(open('timing.json')) if os.path.exists('timing.json') and not os.environ.get('NOVO') else None   # 有配音时间表就按它走
for i,s in enumerate(P):
    s.k=SPEED; s.real=s.dur/s.k; s.A=np.array([[0,0],[s.real,s.dur]])
    if TM: assert TM['shots'][i][0]==s.name; s.A=np.array(TM['shots'][i][2]); s.real=s.A[-1,0]; s.k=s.dur/s.real
    s.loc=(lambda r,s=s:float(np.interp(r,s.A[:,0],s.A[:,1]))); s.at=(lambda t,s=s:float(np.interp(t,s.A[:,1],s.A[:,0]))+max(0,t-s.dur)/s.k)
    CUM.append(CUM[-1]+s.real)
TOTAL=round(CUM[-1]*FPS)
def seg_render(a,b,out):
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-','-vf','hqdn3d=2:1.5:3:3','-c:v','libx264','-preset','medium','-crf','22','-g','48','-pix_fmt','yuv420p',out+'.mp4']
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i,s in enumerate(P):
        x,y=round(CUM[i]*FPS),round(CUM[i+1]*FPS)
        if y<=a or x>=b: continue
        s.build()
        for n in range(max(a,x),min(b,y)): p.stdin.write(s.frame(min(s.loc((n-x)/FPS),s.dur),FPS,n-x).tobytes())
        s.free()
    p.stdin.close(); assert p.wait()==0
import subprocess
from engine import OW,OH
if __name__=='__main__':
    m=sys.argv[1]
    if m=='info': print(len(P),'镜',TOTAL,'帧',round(CUM[-1],1),'秒')
    if m=='seg': seg_render(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    if m=='sheet':
        i0,i1=int(sys.argv[2]),int(sys.argv[3]); R=[]
        for s in P[i0:i1]: R.append(np.hstack([cv2.resize(s.frame(s.dur*q,n=int(i*7)),(480,270),interpolation=cv2.INTER_AREA) for i,q in enumerate((.12,.5,.86))])); cv2.putText(R[-1],str(P.index(s)),(6,24),0,.7,(0,220,255),2); s.free()
        if len(R)%2: R.append(R[0]*0)
        cv2.imwrite(sys.argv[4],np.vstack([np.hstack(R[j:j+2]) for j in range(0,len(R),2)]))
