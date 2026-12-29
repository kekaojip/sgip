# 范例：样片的声音。旁白 wav 放 vo/，没有就只出音效
import sys,os;sys.path.insert(0,'yq')
from yinku import *
for f,t0,a in (('01_2',.35,5.16),('02_1',5.75,None),('03_1',6.95,None),('04_1',10.,3.6)):
    if os.path.exists(f'vo/{f}.wav'): pangbai(f'vo/{f}.wav',t0,a)
F=lambda x,t0,g: fang(xiao,x,t0,g)
F(whoosh(.55,500,4200,.8),0,.75);F(norm(thud(.5,58)),.49,.95);F(ku('body_fall_1'),.49,.6);F(ku('cloth_1'),1.82,.18)
for i,q in enumerate((2.30,2.62,2.94)): F(pop(620+90*i,300+50*i,.10),q,.5)
for i,q in enumerate((3.5,3.9,4.3,4.7,5.1)): F(ding(880*2**([0,2,4,7,9][i]/12),.55,.6),q,.20)
for k in range(16): F(tick(),5.66+.60*(k/16)**1.15,.16)
F(ding(1568,1.0),6.27,.34);F(ku('bowl_1'),6.95,.22);F(munch(1.5,6.5),7.95,.30)
for k in range(7): F(ku(f'cloth_{1+k%4}'),9.95+.44*k,.26)
F(whoosh(.95,200,1600,.6),11.95,.36);F(ku('wood_heavy_1'),12.72,.42);F(low_sting(),12.72,.62)
fang(jing,fade(birds(6.85,.8),.2,.25),0,.30);fang(jing,fade(roomtone(7.9),.3,.4),6.8,.25);fang(jing,fade(crackle(3.1,10),.2,.2),6.85,.10);fang(jing,fade(crickets(4.8),.4,.5),9.85,.16)
chu()
