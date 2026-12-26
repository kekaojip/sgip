# -*- coding: utf-8 -*-
"""第10集的门、锁、钥匙、好感条、吊着胳膊的青纹"""
from fanren import *
from sets2 import QE,QZ,NT_QS
from sets3 import HTZ,HLN
import people,sets2 as s2_,sets3 as s3_
for k_ in ('QS','HL','HX'):
    if k_ not in lib6.SETS6: q_={**s2_.SETS,**getattr(s3_,'SETS3',{})}[k_]; lib6.SETS6[k_]=(q_[0],wind3.grab(q_[1]))
GOLDH='#f2b63a'
def tiao(c,p,x,z,y=2.15,lit=0,a=1.15,num=True): # 好感条：满了是金的；lit 最后几格发亮
    full=p>=100
    def d(g):
        w=150; g.add(f'<rect x="4" y="4" width="{w}" height="26" rx="13" fill="#efe6cf" stroke="{INK}" stroke-width="3.4"/><rect x="8" y="8" width="{max(.1,(w-8)*p/100):.1f}" height="18" rx="9" fill="{GOLDH if full else "#d9784f"}"/>')
        full and g.add(f'<rect x="14" y="10.5" width="{w-22}" height="4" rx="2" fill="#fff3c0"/>')
        lit and g.add(f'<rect x="{8+(w-8)*(p-lit)/100:.1f}" y="1" width="{(w-8)*lit/100:.1f}" height="32" rx="5" fill="#fffbe0" stroke="#e0702e" stroke-width="2.6"/>')
        num and g.add(f'<text x="{w+12}" y="27" {SF} font-size="27" fill="{"#ffe08a" if full else "#fff2dc"}" stroke="{INK}" stroke-width="6" paint-order="stroke">{p}</text>')
    c.w.bill(world.live(('t10',p,lit,num),lambda:svgimg(212,36,d,2.8)),x+.12,z,1.35*a,.23*a,c.cam,y=y,fl=36,key=-.9,L=(1.05,0),out=c.out)
    full and c.F(lambda F,J:F.glow(*J(x,y+.1,z)[0],J(0,1,z)[1]*.42,(90,190,255),.34))
import world
def suo(g,x,y,s=1.,col='#c99a3c',dk='#6b4a1c'):
    T=lambda a,b:[x+a*s,y+b*s]; g.ln(cr([T(-17,-6),T(-17,-30),T(0,-46),T(17,-30),T(17,-6)],5),12*s,INK,1,0,0,0); g.ln(cr([T(-17,-6),T(-17,-30),T(0,-46),T(17,-30),T(17,-6)],5),6.5*s,'#aeb6b8',1,0,0,0)
    g.shp(cr([T(-30,-8)+[1],T(30,-8)+[1],T(33,22),T(22,44)+[1],T(-22,44)+[1],T(-33,22)],4,True),col,3.4*s,INK,lambda:g.ln(np.array([T(-22,-1),T(20,-1)]),3.4*s,'#ffe9ae',.9,.1,.2)); g.shp(El(x,y+13*s,6.5*s,6.5*s),dk,1.6*s,INK); g.shp(np.array([T(-3,15),T(3,15),T(5.5,31),T(-5.5,31)]),dk,1.2*s,INK)
def lian10(g,y,x0=6,x1=544): # 铁链
    n=22
    for i in range(n): x=x0+(x1-x0)*(i+.5)/n; yy=y+9*math.sin(i/(n-1)*3.1416); g.ln(El(x,yy,15,8 if i%2 else 4.5,20),5.5,INK,1,0,0,0); g.ln(El(x,yy,15,8 if i%2 else 4.5,20),2.8,'#a9b3b6',1,0,0,0)
LKY={1:(300,),3:(215,315,415),4:(175,262,349,436)}
def men(n,eyes=False,of=0):
    def d(g):
        rr=np.random.RandomState(3)
        for s in (0,1):
            for k in range(4):
                x=4+s*272+k*67; cc=['#8a5b3d','#7d5038','#93664a','#845640'][(k+s)%4]; g.shp(R4(x,4,x+66,536),cc,2.4,'#33211a'); [g.ln(cr([[x+rr.uniform(8,58),rr.uniform(10,200)],[x+rr.uniform(8,58),rr.uniform(220,330)],[x+rr.uniform(8,58),rr.uniform(340,530)]],5),1.6,'#4d3022',.5,.2,.4) for _ in range(4)]
            for y in (52,470): g.shp(R4(4+s*272,y,272+s*272,y+22),'#3f4a4c',2.2,'#1f2628'); [g.shp(El(24+s*272+i*44,y+11,6,6),'#9aa6a8',1.4,'#1f2628') for i in range(6)]
        g.ln(np.array([[274.,4],[274,536]]),7,'#2a1a13',1,0,0,0)
        if eyes: # 门板上开个小窗，露出一双眼睛
            g.shp(R4(300,112,430,174),'#1d1512',5,'#33211a'); 
            for x in (342,392): g.shp(El(x,144,17,19),'#fbf6ea',2.4,INK); g.shp(El(x-7,146,6.5,8),INK,.5,INK)
            g.ln(cr([[322,124],[358,120]],3),5.5,INK,1,.1,.1); g.ln(cr([[376,120],[412,124]],3),5.5,INK,1,.1,.1)
        ys=LKY.get(of or n,())[:n]
        for y in ys: lian10(g,y)
        for i,y in enumerate(ys): suo(g,274,y+12,.98 if n>1 else 1.1,*(('#5fae7c','#24583c') if n==4 and i==3 else ()))
    return bake(f'men10_{n}{int(eyes)}{of or ""}',548,540,d,2)
def damen(c,n,eyes=False,op=1.,z=QZ-.03): c.w.quad([(-1.38,QE+2.72,z),(1.38,QE+2.72,z),(1.38,QE,z),(-1.38,QE,z)],men(n,eyes),fl=32,key=-.02 if op==1 else -.6,out=c.out,op=op,L=(1.03,.0) if op<1 else (1.0,.12))
# --- 青纹：斗笠，一条胳膊吊着 ---
LQ=dict(people.LOOK.get('qing',{})); fq=LQ.get('faceExtra')
def diao(P,O,ink,G,E): P('M-15 -92L18 -58L22 -44L-24 -46L-26 -60Z','#ece4cf',ink,2.2); P('M-15 -92L18 -58M-20 -54Q0 -48 18 -52',None,'#b5aa8e',1.5)
def qd(P,O,ink,G,E): fq and fq(P,O,ink,G,E); G('translate(0 0) scale(.96 .72)'); douly(P,O,ink,G,E); E()
people.CAST['qg']=dict(people.CAST['qing']); people.LOOK['qg']=dict(LQ,front=diao); people.CAST['qgd']=dict(people.CAST['qing']); people.LOOK['qgd']=dict(LQ,front=diao,faceExtra=qd)
def yaoshi(P,O,ink,G,E): # 一串三把钥匙
    P('M0 44a15 15 0 1 1 .1 0Z',None,ink,6.5); P('M0 44a15 15 0 1 1 .1 0Z',None,'#c3cbcc',3)
    for a in (-34,0,34): G(f'translate(0 73) rotate({a})'); P('M0 0V46M0 34h11M0 44h13',None,ink,8.5); P('M0 0V46M0 34h11M0 44h13',None,'#e2b04a',4.4); O(0,2,8,8,'#e2b04a',ink,2); O(0,2,3,3,ink); E()
JIAN=blade(1.)
M_=lambda c,w,x,z,**o:c.M(w,x,z,**dict(dict(eyes='open',mouth='flat'),**o))
def moke(c,x,y,z,r,n='suo10',s=.42):
    t=bake('suo10',90,110,lambda g:suo(g,45,58,.95),3); c.w.bill(t,x,z,s,s*1.22,c.cam,y=y,fl=32,key=-.3,rot=r,piv=(0,s*.6),out=c.out,L=(1.05,0))
def kc(i,*r,foc=5.): return [(i,0,look_at(*r),foc),(i,1,look_at(*r),foc)]
def ysp(g): # 一串三把钥匙，往下垂
    g.ln(El(75,38,26,26,40),11,INK,1,0,0,0); g.ln(El(75,38,26,26,40),5.5,'#c3cbcc',1,0,0,0)
    for a in (-32,32,0):
        q=math.radians(a); T=lambda x,y:[75+x*math.cos(q)-y*math.sin(q),62+x*math.sin(q)+y*math.cos(q)]
        for w,co in ((15,INK),(8,'#e2b04a')): g.ln(np.array([T(0,14),T(0,104)]),w,co,1,0,0,0); g.ln(np.array([T(0,78),T(17,78)]),w,co,1,0,0,0); g.ln(np.array([T(0,100),T(21,100)]),w,co,1,0,0,0)
        o=T(0,6); g.shp(El(*o,15,15),'#e2b04a',3.4,INK); g.shp(El(*o,5.5,5.5),INK,.5,INK)
