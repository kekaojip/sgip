# -*- coding: utf-8 -*-
"""场景 CM 嘉元城外：城墙、门洞、城楼、麦田、土路。样子和人海的用法都在这里。python3 cheng.py 图.jpg"""
import sys
from film import *
import film
from sets7 import *
from kuozhang import *
from parts import *
import people
INK=people.INK; WZ=25.; WH=7.0
# ---------- 贴图 ----------
def arch(g): # 城门洞：石券一圈，里头暗，两扇门敞着
    W_,H_=5.2*U,WH*U; g.fill(rect(W_,H_),'#a9a48e'); paving(g,0,W_,0,H_,.46*U,.6*U,1.15*U,['#b3ae98','#a7a48f','#beb79d','#9d9e8c'],.22,1.5)
    a=np.linspace(math.pi,2*math.pi,40); cx=W_/2; y0=H_-2.6*U
    def A(R): return np.vstack([[[cx-R,H_+8]],np.stack([cx+R*np.cos(a),y0+R*np.sin(a)],1),[[cx+R,H_+8]]])
    g.shp(A(2.02*U),'#d0c8aa',3,'#3a4242'); [g.ln(np.array([[cx+1.62*U*math.cos(t),y0+1.62*U*math.sin(t)],[cx+2.02*U*math.cos(t),y0+2.02*U*math.sin(t)]]),2.2,'#3a4242',.9,0,0) for t in np.linspace(math.pi,2*math.pi,15)]; [g.ln(np.array([[cx+s*1.62*U,H_-q*U],[cx+s*2.02*U,H_-q*U]]),2.2,'#3a4242',.9,0,0) for s in (-1,1) for q in (.55,1.1,1.65,2.2)]
    g.shp(A(1.62*U),g.lg([(0,'#2c3236'),(.7,'#4a4a44'),(1,'#8a7c5c')],0,y0-1.6*U,0,H_),2.6,'#2a3234')
def maizi(g): # 一丛熟麦子
    q=np.random.RandomState(3)
    for i in range(26):
        x=70+q.normal(0,26); h=q.uniform(70,112); d=(x-70)*.35+q.normal(0,9); P=cr([[x,176],[x+d*.4,176-h*.6],[x+d,176-h]],4); g.ln(P,2.3,['#b98a34','#d8ac4c','#9a7430','#e4c26a'][q.randint(4)],1,.1,.2)
        for k in range(7): u=k/6; px,py=x+d+q.normal(0,.6)+d*.10*u,176-h-24*u; [g.shp(El(px+s*3.6,py,3.6,5.4),['#e6bc56','#f0cf78','#cf9d3c'][q.randint(3)],.8,'#7a5520') for s in (-1,1)]
        for s in (-1,0,1): g.ln(np.array([[x+d*1.1,176-h-24],[x+d*1.1+s*6,176-h-46]]),.9,'#c99a40',.8,0,.6)
    for i in range(9): x=q.uniform(20,120); g.ln(cr([[x,176],[x+q.normal(0,8),140],[x+q.normal(0,26),118]],4),4.4,'#a99a4a',.9,.1,.8)
def lianf(g): # 扔在地上的镰刀
    g.ln(cr([[14,58],[60,50],[112,46]],4),9,'#8a5a34',1,0,0); g.shp(cr('106,50! 122,14 160,4 196,20! 164,18 136,30 122,54!',4,True),'#cfd8d4',2.4,'#2c3a3c')
def build():
    w=World(sun=(-.62,.62,-.48)); S=tian7(tian(hxthings())); turf(w,'#c9b264',('#d9bf74','#b9a452'))
    def lu(g): # 土路接石板，两边麦地垄
        X=lambda x:(x+13)*U*.75; Z=lambda z:(24.6-z)*U*.75
        g.fill(np.array([[X(-1.9)+r.normal(0,6),Z(z)] for z in np.linspace(24.6,-4,60)]+[[X(1.9)+r.normal(0,6),Z(z)] for z in np.linspace(-4,24.6,60)]),'#a89468',1,7); paving(g,X(-1.62),X(1.62),Z(24.6),Z(-4),.62*U,.5*U,.95*U,STC,.12)
        for s in (-1,1):
            for x in np.arange(2.5,12.6,.62): g.ln(cr([[X(s*x)+r.normal(0,3),Z(z)] for z in np.linspace(-4,23,14)],3),6,'#8f7436',.5,.1,.1)
    w.quad([(-13,0,24.6),(13,0,24.6),(13,0,-4),(-13,0,-4)],t_grass('cmgr',26*.75,28.6*.75,1.15,lu,('#c4a850',['#d6bb68','#b1963f','#e0c97c','#a98f3e'])),fl=2)
    st=t_slabs('chengq',8,WH,.46,['#b3ae98','#a7a48f','#beb79d','#9d9e8c'],.24,1.1,(.6,1.15)); sd=t_slabs('chengs',3,WH,.46,['#a9a590','#9a9988'],.24,.8,(.6,1.1)); tp=t_slabs('chengt',8,3,.7,['#c4bea4'],.1,.8)
    for a in np.arange(2.6,42,8): [w.box(x0,x0+8,0,WH,WZ,WZ+3.2,st,sd,tp) for x0 in (a,-a-8)]
    w.box(-2.6,2.6,0,WH,WZ,WZ+3.2,bake('cmen',5.2*U,WH*U,arch,1.5),sd,tp); br=t_slabs('duo',1.,.95,.32,['#b8b39c','#a9a691'],.2,1.5,(.35,.6))
    for x in np.arange(-41.6,41.6,1.6): w.box(x,x+1.0,WH,WH+.95,WZ-.12,WZ+.32,br)
    w.box(-42,42,WH-.10,WH+.05,WZ-.16,WZ,t_slabs('yan',8,.2,.2,['#cfc8ac'],0))
    # 城楼
    Y=WH; red=t_wood('bpillar',1.4,3.8,'#9a4f3c',edge=False); la=t_lattice(); zf,zb=WZ+.55,WZ+2.9; n0=len(w.T)
    for x in (-4.2,-2.1,0-.0001-2.1+2.1-1.05+1.05,2.1,4.2)[:0] or (-4.4,-2.2,2.2,4.4): w.cyl(x,zf,.17,Y,Y+2.7,red)
    for a in np.arange(-4.4,4.3,2.2): w.quad([(a,Y+2.7,zf+.35),(a+2.2,Y+2.7,zf+.35),(a+2.2,Y,zf+.35),(a,Y,zf+.35)],la)
    b2=t_wood('beam2',4.6,.3,'#8d5a40',False)
    for a in (-4.6,0): w.box(a,a+4.6,Y+2.62,Y+3.0,zf-.12,zf+.12,t_beam(4.6,.38),b2); w.box(a,a+4.6,Y+3.0,Y+3.45,zf-.22,zb+.3,t_dou(4.8,.54,6))
    hiproof(w,0,(zf+zb)/2,6.0,2.6,3.6,Y+3.45,Y+5.9,.6,ux=4.6,uz=1.3,S=S)
    w.box(-1.35,1.35,5.02,5.92,WZ-.16,WZ-.05,t_sign('嘉元城',2.7,.9),b2)
    return w,S
def prop(w,S,cam):
    S['mai']=(bake('mai',140,180,maizi,2.4),.74,.95); S['lian']=(bake('lianf',210,70,lianf,3),.62,.207); o=[]; q=np.random.RandomState(5)
    for k,x,z,s in (('maple',-9.6,17,1.),('pine',10.6,19,1.05),('maple',12.6,14.5,.9),('pine',-13.5,20,1.1)): tree(w,k,x,z,cam,o,s)
    for z in np.arange(23.6,2.4,-.42):
        for x in np.arange(2.45,13.4,.46):
            for s in (-1,1):
                xx=s*(x+q.uniform(-.14,.14)); 
                if abs(xx)>2.25+.0*z: put(w,S,'mai',xx,z+q.uniform(-.15,.15),cam,o,q.uniform(.72,.98),y=-.03,fl=0,L=(1.02+.05*q.normal(),.10))
    for x in (-4.6,4.6): put(w,S,'lantern',x,WZ+.3,cam,o,y=WH+1.9,fl=0,L=(1.05,0),key=-.1,s=1.3)
    mountains(w,o); return o
def ren(c):
    w=c.w
    for i in range(-19,20): abs(i)>5 and w.man(ZR[i%12],i*.86,WZ+.75,c.cam,c.out,y=WH-.25,flip=i>0,eyes='happy',walk=True,**ZT[i%4])
    renhai(c,7.7,21)
    for n,x,z,f in (('mo',-1.62,6.7,0),('cai',1.72,6.55,1),('tu',-2.95,6.95,0),('dama',3.0,6.9,1)): c.M(n,x,z,flip=bool(f),eyes='happy',mouth='grin',armR=-1.65,eR=-.10,armL=-1.2,eL=-.15,lean=.16,fR='palm',fL='palm',hy=4)
    c.M('you',.02,4.75,eyes='wide',mouth='teeth',look=(-5,0),sweat=1,armR=-1.5,eR=-1.35,armL=1.3,eL=-1.4,lean=.20,hy=5,fR='fist',fL='fist',walk=True,tilt=.05)
    tou(c,'1677万',-1.62,6.7); tou(c,'1677万',1.80,6.55)
    c.P('lian',-1.15,6.0,1.,y=.01,fl=0); c.P('lian',1.05,5.6,.9,y=.01,fl=0,rot=.3)
    c.F(lambda F,J:[puff(F,J,x,z,u,.5,6,.55,k) for x,z,u,k in ((-.55,4.8,.35,2),(-.95,4.9,.6,3),(.45,4.9,.5,5))])
SETS7['CM']=(build,prop)
if __name__=='__main__':
    cam=look_at(.25,1.62,.25,.0,1.88,7.2,1180); out=sys.argv[1]
    w,S=build(); prep(S); tian7(S); w.flat=False; V=View(1.3,span=60.,so=(0,2,12)); V.clean=True; st=pack(w.T+prop(w,S,cam)); c=run(ren,mker(w,S,lambda q:cam,0.,4.),0.,1.2,S,w,cam)
    V.draw(w,st,c.out,cam,dict(DAY,amb=(.92,.97,1.0),sun=(.66,.92,1.20)),foc=5.6,dof=.8); [f(V,*a) for f,a in c.fx]
    [V.put(*V.text(k,t)) for k,t in (('cue','连凡人都来了，地里的麦子没人收'),('hud','第25天 · 好感1677万'))]; cv2.imwrite(out,V.out,[1,94])
