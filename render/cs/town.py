# -*- coding: utf-8 -*-
"""南洲聚居地：立体场景。python3 town.py 起 止 输出名 → 地图 map / 废品站 yard / 广场 plaza / 荒野 wild
手法：细而利的深蓝线，硬边大色块，暗部蓝紫，青和洋红对着打光，金属件密。x 右 y 上 z 往里，米。大门朝 -z，门口 z=-14"""
import sys,time
import plant as PL
PL.LC='#1d2036'

from plant import *
from csfolk import truck
from world import film
LC='#1d2036'; R=np.random.RandomState(77); PL.R=R
def poly(P): return np.array(P,float)
def shard(g,W_,H_,cs,n,smin,smax,op=.5,tall=1.): # 硬边笔触：斜切的大色块
    for _ in range(n):
        x,y=R.uniform(-.05,1)*W_,R.uniform(-.05,1)*H_; a,b=R.uniform(smin,smax),R.uniform(smin,smax)*.5*tall; k=R.uniform(-.5,.5)*a
        g.fill(poly([[x,y],[x+a,y+R.uniform(-.2,.2)*b],[x+a+k,y+b],[x+k*.8,y+b*R.uniform(.7,1.2)]]),cs[R.randint(len(cs))],op*R.uniform(.6,1.2))
def cel(n,w,h,c,seam=None,vert=False,rivet=.6,rust=.4,sc=1.,ext=None,hi=True,hz=False): # 铁皮：亮面、暗面两档，边上一道白高光
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rc(0,0,W_,H_),c); g.fill(poly([[0,H_*.62],[W_*.45,H_*.5],[W_,H_*.7],[W_,H_],[0,H_]]),mix(c,'#2c2f5e',.30)); shard(g,W_,H_,[mix(c,'#ffffff',.35),mix(c,'#2c2f5e',.35),mix(c,'#6fe0e0',.25)],int(3+w*h*1.2),40,190,.45)
        if seam:
            for a in np.arange(seam*U,(W_ if vert else H_)-6,seam*U): P=lambda q:poly([[a+q,0],[a+q,H_]] if vert else [[0,a+q],[W_,a+q]]); g.ln(P(0),2.4,LC,.95,0,0,0); g.ln(P(3.4),1.8,mix(c,'#ffffff',.6),.8,0,0,0)
        for _ in range(int(rust*w*h*1.6)): # 锈：硬边
            x,y=R.uniform(0,W_),R.uniform(0,.8)*H_; q=R.uniform(14,52); P=cr([[x+q*R.uniform(.6,1.3)*math.cos(t),y+q*.6*R.uniform(.6,1.3)*math.sin(t),1] for t in np.linspace(0,5.5,7)],4,True); g.fill(P,'#b0552e',.9); g.fill((P-P.mean(0))*.55+P.mean(0)+[q*.1,q*.1],'#6b2f35',.85); g.fill(poly([[x-q*.2,y],[x+q*.2,y],[x+q*.06,y+q*2.6]]),'#b0552e',.55)
        for _ in range(int(2+w*h*1.2)): x,y=R.uniform(0,W_),R.uniform(0,H_); L=R.uniform(12,60); g.ln(poly([[x,y],[x+L,y-L*.5]]),1.3,mix(c,'#ffffff',.7),.7,.1,.6)
        if rivet:
            for x in np.arange(14,W_,rivet*U):
                for y in (13,H_-13): g.fill(np.array([[x+4.5*math.cos(t),y+4.5*math.sin(t)] for t in np.linspace(0,6.28,9)]),LC); g.fill(np.array([[x-1+2.4*math.cos(t),y-1+2.4*math.sin(t)] for t in np.linspace(0,6.28,8)]),mix(c,'#ffffff',.6))
        if hz:
            b=.16*U
            for yy in (0,H_-b): g.fill(rc(0,yy,W_,b),'#f2b92e'); [g.fill(poly([[x,yy+b],[x+b*.8,yy+b],[x+b*1.7,yy],[x+b*.9,yy]]),LC) for x in np.arange(-b,W_,b*1.7)]; g.ln(poly([[0,yy+(b if yy==0 else 0)],[W_,yy+(b if yy==0 else 0)]]),2.2,LC,1,0,0,0)
        if ext: ext(g,W_,H_)
        g.ln(np.vstack([rc(1.5,1.5,W_-3,H_-3),[[1.5,1.5]]]),3.4,LC,1,0,0,0)
        if hi: g.ln(poly([[5,H_-6],[5,5],[W_-6,5]]),2.2,'#ffffff',.75,0,0,0)
    return bake('c_'+n,W_,H_,d,sc,len(n)+3)
def logs(n,w,h,c='#9a6a48',d_=.26,vert=True,sc=1.): # 原木墙
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rc(0,0,W_,H_),LC); D=d_*U; L=H_ if vert else W_
        for a in np.arange(0,W_ if vert else H_,D):
            v=R.uniform(-.12,.16); cc=mix(c,'#f3cf9a' if v>0 else '#33305c',abs(v)); T=lambda x,y,w_,h_:rc(a+x,y,w_,h_) if vert else rc(y,a+x,h_,w_); g.fill(T(1.6,0,D-3.2,L),cc); g.fill(T(D*.62,0,D*.38-1.6,L),mix(cc,'#2f2c5a',.5)); g.fill(T(D*.14,0,D*.12,L),mix(cc,'#fff0c8',.55),.9)
            for _ in range(int(L/90)): y=R.uniform(0,L); l=R.uniform(16,70); P=poly([[a+D*R.uniform(.3,.8),y],[a+D*R.uniform(.3,.8),y+l]]); g.ln(P if vert else P[:,::-1],1.5,LC,.6,.1,.5)
        for y in ((.18,.8) if vert else ()): g.fill(rc(0,H_*y,W_,13),mix(c,'#33305c',.55)); [g.ln(poly([[x,H_*y-5],[x+D*.5,H_*y+18]]),3.4,'#d8c08a',1,0,0) for x in np.arange(D*.2,W_,D)]
        g.ln(np.vstack([rc(1,1,W_-2,H_-2),[[1,1]]]),3,LC,1,0,0,0)
    return bake('log_'+n,W_,H_,d,sc,len(n)+5)
def stone(n,w,h,c='#a59c94',sc=1.):
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rc(0,0,W_,H_),'#3a3858'); y=0
        while y<H_:
            rh=R.uniform(.28,.46)*U; x=-R.uniform(0,60)
            while x<W_:
                rw=R.uniform(.35,.8)*U; j=lambda:R.uniform(-5,5); P=poly([[x+4+j(),y+4+j()],[x+rw-4+j(),y+4+j()],[x+rw-4+j(),y+rh-4+j()],[x+4+j(),y+rh-4+j()]]); cc=mix(c,['#e6c9a0','#6f7aa0','#c9a08a'][R.randint(3)],R.uniform(0,.35)); g.fill(P,cc); g.fill(poly([P[3],P[2],P[1],P[1]*.45+P[0]*.55+[0,rh*.45]]),mix(cc,'#3a3570',.42)); g.ln(poly([P[3]+[3,-4],P[0]+[3,3],P[1]+[-6,3]]),2,'#fff3d8',.8,0,0); x+=rw
            y+=rh
        g.ln(np.vstack([rc(1,1,W_-2,H_-2),[[1,1]]]),3,LC,1,0,0,0)
    return bake('st_'+n,W_,H_,d,sc,len(n)+6)
def soil(): # 地面：x -60..60, z -50..70，硬边色块
    S=24.; W_=H_=120*S; X=lambda x:(x+60)*S; Z=lambda z:(70-z)*S
    def d(g):
        g.fill(rc(0,0,W_,H_),'#d9a25e'); shard(g,W_,H_,['#e8bd78','#c98a52','#b87652','#f0cf92'],420,60,330,.5,.7)
        C=lambda x,z,a,b,n=26,j=.06:cr([[X(x+a*math.cos(t)*R.uniform(1-j,1+j)),Z(z+b*math.sin(t)*R.uniform(1-j,1+j)),1] for t in np.linspace(0,6.28,n)[:-1]],9,True)
        for x,z,a,b in ((0,8,21,20),): g.fill(C(x,z,a,b),'#ecc584'); shard_=0
        g.fill(C(0,8,10,9),'#f6d89c'); [g.ln(C(0,8,q,q*.9,30,.03),3,'#b87652',.55,0,0) for q in (10,14)]
        road=lambda P,w_:(lambda Q,nn:g.fill(np.vstack([Q+nn*w_*S,(Q-nn*w_*S)[::-1]]),'#f3d296',.95))(*(lambda Q:(Q,(lambda d_:np.stack([-d_[:,1],d_[:,0]],1)/(np.linalg.norm(d_,axis=1)[:,None]+1e-6))(np.gradient(Q,axis=0))))(cr([[X(a),Z(b)] for a,b in P],12)))
        for P,w_ in (([[0,2],[0,-14],[1,-26],[-8,-50]],2.1),([[0,6],[-9,0],[-14,-3]],1.5),([[0,10],[12,14],[18,18]],1.4),([[0,14],[0,24]],1.8),([[2,4],[12,-2],[16,-3]],1.4),([[1,-26],[22,-34],[60,-38]],1.6)): road(P,w_); [g.ln(cr([[X(a+q),Z(b)] for a,b in P],12),5,'#a8693f',.55,.02,.02) for q in (-.7,.7)]
        Rv=cr([[X(a),Z(b)] for a,b in ((46,74),(37,44),(40,22),(33,4),(41,-16),(37,-34),(46,-54))],12); nn=(lambda d_:np.stack([-d_[:,1],d_[:,0]],1)/(np.linalg.norm(d_,axis=1)[:,None]+1e-6))(np.gradient(Rv,axis=0)); wv=(1+.22*np.sin(np.linspace(0,26,len(Rv))))[:,None]; band=lambda q:np.vstack([Rv+nn*wv*q*S,(Rv-nn*wv*q*S)[::-1]])
        g.fill(band(8.),'#b9a552',.9); g.fill(band(5.6),'#7f9a52',.95); g.fill(band(3.6),'#6a4f5e'); g.fill(band(3.2),'#2aa3ae'); g.fill(band(1.7),'#5fd8d6',.8)
        for _ in range(90): i=R.randint(len(Rv)-30); p=Rv[i]+nn[i]*R.uniform(-2.2,2.2)*S; a=R.uniform(16,60); g.fill(poly([[p[0],p[1]],[p[0]+a*.2,p[1]-a],[p[0]+a*.35,p[1]-a*.9],[p[0]+a*.14,p[1]]]),'#e2fffa',.75)
        for x,z,a,b,c in ((-40,-24,15,11,'#a8625a'),(-38,38,17,12,'#a8625a'),(-50,10,12,12,'#b8704c'),(10,-38,20,9,'#c9ae5e'),(-18,-38,14,8,'#c9ae5e'),(26,52,15,9,'#a8625a')): g.fill(C(x,z,a,b,22,.16),c,.55); g.fill(C(x-1,z+1,a*.7,b*.7,20,.2),c,.5)
        for _ in range(170): crack(g,R.uniform(0,W_),R.uniform(0,H_),R.randint(3,8),15,'#8a4f48')
        for _ in range(2600): x,y=R.uniform(0,W_),R.uniform(0,H_); q=R.uniform(2,7); g.fill(poly([[x-q,y],[x,y-q*.8],[x+q,y],[x,y+q*.5]]),['#8a5a52','#fbe6b8','#6a4a68'][R.randint(3)],.8)
        g.fill(C(-17,-4,8.5,7.5),'#a87a5a',.6); [g.fill(C(-17+R.uniform(-6,6),-4+R.uniform(-5,5),R.uniform(.5,1.6),R.uniform(.4,1.1),12,.2),'#4a3a58',.45) for _ in range(12)] # 废品站地上的油污
    return bake('zsoil',W_,H_,d,1.,9)
def mesa(v,w=520,h=300): # 石山：几大块错开叠，每块切成亮面、暗面，暗边一道洋红
    def d(g):
        blk=[]; n=4+v%3
        for i in range(n): c=w*(.14+.72*(i+.5)/n)+R.uniform(-16,16); hh=h*R.uniform(.38,.95)*(1-.45*abs(c/w-.5)*2); blk.append((hh,c,w*R.uniform(.13,.24)))
        blk.sort(key=lambda q:-q[0])
        for hh,c,bw in blk:
            t=h-hh; lw=bw*R.uniform(.75,1.); m=c+bw*R.uniform(-.15,.25); TL=[c-lw*.62,t+hh*R.uniform(.02,.10)]; TR=[c+bw*.7,t+hh*R.uniform(.05,.16)]; M=[m,t+R.uniform(0,6)]
            l1=[c-lw*.82,t+hh*.42]; l2=[c-lw*.98,t+hh*.46]; r1=[c+bw*.82,t+hh*.5]; r2=[c+bw*1.02,t+hh*.56]; LP=poly([[c-lw*1.3,h],l2,l1,TL,M,[m+bw*.06,h]]); DP=poly([[m+bw*.06,h],M,TR,r1,r2,[c+bw*1.35,h]]); cl=['#f0b27c','#e8a271','#f4c08c'][R.randint(3)]; cd=['#5d5490','#54508a','#6a5996'][R.randint(3)]
            g.fill(LP,cl); g.fill(DP,cd); g.clip(LP)
            for _ in range(9): x=R.uniform(c-lw*1.2,m); y=R.uniform(t,h); a_=R.uniform(20,70); g.fill(poly([[x,y],[x+a_,y-a_*.25],[x+a_*.9,y+a_*.5],[x-a_*.1,y+a_*.8]]),['#d58a68','#ffd9a4','#c97a6a'][R.randint(3)],.55)
            for y in np.arange(t+hh*.18,h,hh*R.uniform(.16,.26)): g.fill(poly([[c-lw*1.4,y+10],[m+bw*.1,y-4],[m+bw*.1,y+3],[c-lw*1.4,y+20]]),'#c06a62',.5)
            g.end(); g.clip(DP)
            for _ in range(8): x=R.uniform(m,c+bw*1.2); y=R.uniform(t,h); a_=R.uniform(16,60); g.fill(poly([[x,y],[x+a_,y+a_*.2],[x+a_*.8,y+a_*.9],[x+a_*.1,y+a_*.6]]),['#413f74','#7d6cab','#3b5a8c'][R.randint(3)],.55)
            g.fill(poly([TR,r1,r2,[c+bw*1.35,h],[c+bw*1.27,h],[r2[0]-6,r2[1]+5],[r1[0]-7,r1[1]+4],[TR[0]-6,TR[1]+3]]),'#ee6f9c',.9); g.end()
            g.ln(LP[1:5],2.4,LC,1,0,0,0); g.ln(DP[1:5],2.4,LC,1,0,0,0); g.ln(poly([M,[m+bw*.04,t+hh*.7]]),1.9,LC,.9,0,.5); g.ln(poly([TL,M]),3,'#fff3d4',.95,.1,.1); g.ln(poly([l2,l1]),2.6,'#fff3d4',.9,.1,.1)
            x=R.uniform(c-lw*.5,m); g.ln(poly([[x,t+hh*.2],[x-5,t+hh*.34],[x+4,t+hh*.5]]),1.7,LC,.8,.1,.6)
        for x in np.arange(10,w,R.uniform(44,60)): q=R.uniform(10,24); g.fill(poly([[x-q,h],[x-q*.6,h-q*.9],[x+q*.2,h-q*1.2],[x+q*.4,h]]),'#e0a070'); g.fill(poly([[x+q*.4,h],[x+q*.2,h-q*1.2],[x+q*.9,h-q*.6],[x+q*1.2,h]]),'#54508a')
    return bake(f'mesa{v}',w,h,d,1.6,v+20)
def planet(): # 天上的大行星：切面
    def d(g):
        th=np.linspace(0,6.283,90); C=lambda q,ox=0,oy=0:np.stack([400+ox+q*np.cos(th),400+oy+q*np.sin(th)],1); P=C(370); g.fill(P,'#8fdde0'); g.clip(P)
        for _ in range(46): x,y=R.uniform(0,800),R.uniform(0,800); a=R.uniform(60,240); k=R.uniform(-60,60); g.fill(poly([[x,y],[x+a,y-a*.18+k*.2],[x+a*.9+k,y+a*.28],[x-a*.1+k,y+a*.34]]),['#c9f3ee','#6fc4d0','#57a9c2','#e9fbf4'][R.randint(4)],.6)
        g.fill(np.vstack([C(390)[:46],C(520,-210,-230)[:46][::-1]]),'#2f5a92',.62); g.fill(C(372,0,0),'#1f3f7a',0); [g.fill(C(q,a,b),'#4a93b4',.6) for a,b,q in ((-120,60,46),(60,-120,30),(-40,190,36),(150,60,52))]; g.end(); g.ln(P,5,'#e9fffb',.9,0,0)
        E=lambda q,s:np.stack([400+q*np.cos(th),400+q*.16*np.sin(th)+(np.cos(th)*q*-.25)],1); 
        for q,w_,c in ((540,16,'#d7f6f2'),(500,7,'#8fdde0'),(585,6,'#f0a0c0')): g.ln(E(q,1)[0:47],w_,c,.85,.15,.15)
    return bake('planet',800,800,d,1.2,6)
def cloud_(v):
    def d(g):
        for j,(c,o) in enumerate((('#d98ab0',.9),('#f3c9c4',.95),('#fff6e4',1.))):
            for i in range(11): x=60+i*76+R.uniform(-20,20); a=R.uniform(70,170); y=170-j*26+R.uniform(-26,26)-60*math.sin(i/10*math.pi); g.fill(poly([[x-a*.6,y+R.uniform(8,24)],[x-a*.2,y-R.uniform(16,44)],[x+a*.4,y-R.uniform(10,36)],[x+a*.8,y+R.uniform(-4,14)],[x+a*.3,y+R.uniform(14,34)]]),c,o)
    return bake(f'zcloud{v}',920,260,d,1.,v+30)
TEAL='#4f9aa0'; ORG='#e08a3c'; CRM='#e6dcc4'; NAVY='#4b5378'; RED='#cf4a44'
def build():
    w=World(sun=(-.60,.62,-.42),amb=.66,dif=.66); sl=soil(); w.quad([(-60,0,70),(60,0,70),(60,0,-50),(-60,0,-50)],sl,fl=2)
    far=bake('zfar2',200,200,lambda g:(g.fill(rc(0,0,200,200),'#d9a25e'),shard(g,200,200,['#e8bd78','#c98a52'],20,30,110,.5)),1); w.grid(lambda a,b:(-260+520*a,-.06,300-760*b),1,1,far,fl=2)
    lg=logs('pal',4,3.4); lo=logs('hor',4,3,'#a87850',.3,False); st=stone('w',4,1.4); sb=stone('b',4,3); bm=logs('beam',3,.3,'#8a5c40',.15,False); rf=cel('roofT',4,3,TEAL,.28,True,0,.5); ro=cel('roofO',4,3,ORG,.28,True,0,.6); rn=cel('roofN',4,3,NAVY,.28,True,0,.4); dk=cel('dark',1,1,'#3f4468',None,False,.4,.2); yl=cel('yel',1,1,'#f2b92e',None,False,.4,.3); gy=cel('grey',2,.6,'#aeb9c4',None,False,.5,.3); thatch=logs('thatch',4,3,'#d8b46a',.11)
    # 外墙：一圈尖木桩加石基
    N=28; ring=[(24*math.cos(a),8+22*math.sin(a)) for a in np.linspace(-math.pi/2+.14,1.5*math.pi-.14,N+1)]
    for i,((x0,z0),(x1,z1)) in enumerate(zip(ring,ring[1:])):
        if (x0+x1)/2<-7 and (z0+z1)/2<.5: continue # 废品站这一段没有围墙，废铁堆就是墙
        L=math.hypot(x1-x0,z1-z0); nx,nz=(z1-z0)/L*.22,-(x1-x0)/L*.22
        for s in (-1,1): w.quad([(x0+nx*s,3.5,z0+nz*s),(x1+nx*s,3.5,z1+nz*s),(x1+nx*s,.0,z1+nz*s),(x0+nx*s,.0,z0+nz*s)],lg,(0,0,min(1,L/4),1)); w.quad([(x0+nx*2*s,1.15,z0+nz*2*s),(x1+nx*2*s,1.15,z1+nz*2*s),(x1+nx*2.3*s,0,z1+nz*2.3*s),(x0+nx*2.3*s,0,z0+nz*2.3*s)],st,(0,0,min(1,L/4),1))
        w.quad([(x0+nx*2,1.15,z0+nz*2),(x1+nx*2,1.15,z1+nz*2),(x1-nx*2,1.15,z1-nz*2),(x0-nx*2,1.15,z0-nz*2)],st,(0,0,1,.2))
        for k in range(int(L/.5)): f=(k+.5)/int(L/.5); x,z=x0+(x1-x0)*f,z0+(z1-z0)*f; beam(w,(x,3.3,z),(x,4.0+.25*((i*7+k*3)%3),z),.2,.2,bm,(1,0,0))
        if i%4==0: beam(w,(x0,0,z0),(x0,4.6,z0),.5,.5,bm,(1,0,0)); w.box(x0-.35,x0+.35,4.6,4.8,z0-.35,z0+.35,gy)
    # 大门、哨塔
    for s in (-1,1):
        X=s*4.6; w.box(X-1.,X+1.,0,2.6,-15.2,-13.2,sb); [beam(w,(X+a,2.4,-14.2+b),(X+a*.9,8.2,-14.2+b*.9),.22,.22,bm,(1,0,0)) for a in (-.85,.85) for b in (-.85,.85)]; w.box(X-1.25,X+1.25,6.0,6.2,-15.4,-13.,bm); [w.box(X+a-.06,X+a+.06,6.2,7.1,-15.4,-13.,lo) for a in (-1.2,1.2)]; w.box(X-1.2,X+1.2,6.2,7.1,-15.4,-15.28,lo)
        w.quad([(X-1.6,8.1,-12.7),(X+1.6,8.1,-12.7),(X+1.6,8.7,-15.8),(X-1.6,8.7,-15.8)],rf); w.quad([(X-1.6,8.0,-12.7),(X+1.6,8.0,-12.7),(X+1.6,8.6,-15.8),(X-1.6,8.6,-15.8)],rn)
        [beam(w,(X-.85*s,2.6,-14.2+b),(X+.85*s,6.,-14.2+b),.1,.1,bm) for b in (-.85,.85)]
    beam(w,(-3.8,5.0,-14.2),(3.8,5.0,-14.2),.5,.6,bm); w.box(-2.5,2.5,4.3,5.7,-14.75,-14.6,dk); w.quad([(-2.5,5.7,-14.77),(2.5,5.7,-14.77),(2.5,4.3,-14.77),(-2.5,4.3,-14.77)],cel('gate',5,1.4,CRM,None,False,.6,.4,1.2,lambda g,W_,H_:txt(g,W_/2,H_*.72,H_*.60,'红土聚居地','#8f2f3c','#f6eed8',sp=10)))
    def house(x0,x1,z0,z1,h,wall,roof,face='s',sign=None,sc='#1f5a66',tilt=.9,door=True):
        w.box(x0,x1,0,h,z0,z1,wall,wall); w.box(x0-.12,x1+.12,0,.5,z0-.12,z1+.12,st); o=.6; w.quad([(x0-o,h+tilt,z1+o),(x1+o,h+tilt,z1+o),(x1+o,h+.05,z0-o),(x0-o,h+.05,z0-o)],roof); w.quad([(x0-o,h+tilt-.14,z1+o),(x1+o,h+tilt-.14,z1+o),(x1+o,h-.09,z0-o),(x0-o,h-.09,z0-o)],rn)
        w.quad([(x0-o,h+.05,z0-o),(x1+o,h+.05,z0-o),(x1+o,h-.12,z0-o),(x0-o,h-.12,z0-o)],gy); [w.quad([(x,h+tilt,z1),(x,h+.1,z0),(x,h-.05,z0),(x,h-.05,z1)],wall) for x in (x0,x1)]; w.quad([(x1,h+tilt,z1),(x0,h+tilt,z1),(x0,h-.05,z1),(x1,h-.05,z1)],wall)
        zf=z0-.02; dr=cel('door',1.1,2.1,'#7d5a4a',.36,True,.5,.2); wn=cel('win',1.3,.9,'#2f4f70',None,False,0,0,1.4,lambda g,W_,H_:(g.fill(poly([[W_*.1,H_*.9],[W_*.45,H_*.1],[W_*.65,H_*.1],[W_*.3,H_*.9]]),'#9ff0ee',.8),fr(g,0,0,W_,14,'#c9a878'),fr(g,0,H_-14,W_,14,'#c9a878'),fr(g,W_*.47,0,14,H_,'#c9a878')),False)
        m=(x0+x1)/2
        if door: w.quad([(m-1.6,2.1,zf),(m-.5,2.1,zf),(m-.5,0,zf),(m-1.6,0,zf)],dr); w.quad([(m+.2,1.95,zf),(m+1.5,1.95,zf),(m+1.5,1.05,zf),(m+.2,1.05,zf)],wn)
        if sign: w.box(m-1.5,m+1.5,h-.1,h+.75,z0-.75,z0-.62,cel('s_'+sign,3,.85,sc,None,False,.5,.15,1.4,lambda g,W_,H_:txt(g,W_/2,H_*.74,H_*.62,sign,'#fff1c8',LC,sp=12)),dk)
    house(9.5,15.5,-3.5,1.5,3.0,lo,ro,sign='武器铺',sc='#8f2f3c'); house(12.5,18.5,6.5,11,2.9,lo,rf,sign='裁缝铺',sc='#6a4a86'); house(9.,15.,17.,21.5,3.1,sb,rn,sign='铁匠铺',sc='#33405e')
    w.box(13.6,14.8,0,6.4,20.2,21.4,sb); w.box(13.4,15.,6.4,6.7,20.,21.6,gy) # 烟囱
    house(-4.5,4.5,22.5,28.,4.4,sb,rf,sign='议事堂',sc='#1f5a66',tilt=1.8); [beam(w,(x,0,21.2),(x,4.2,21.2),.34,.34,bm,(1,0,0)) for x in (-4.6,-2.2,2.2,4.6)]; w.box(-5.1,5.1,4.15,4.4,20.8,22.6,bm)
    for x0,x1,z0,z1,r_,wl in ((-13,-8.5,19.5,23.5,thatch,lo),(-18.5,-14.5,13.5,17.5,thatch,lo),(5.5,8.5,21,24,thatch,lo)): house(x0,x1,z0,z1,2.6,wl,r_)
    # 兽场
    for a,b in (((-20,6.5),(-12.5,6.5)),((-12.5,6.5),(-12.5,12.5)),((-12.5,12.5),(-19.8,12.5))):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=int(L/1.5); [beam(w,(a[0]+(b[0]-a[0])*i/n,0,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*i/n,1.5,a[1]+(b[1]-a[1])*i/n),.18,.18,bm,(1,0,0)) for i in range(n+1)]; [beam(w,(a[0],y,a[1]),(b[0],y,b[1]),.12,.14,bm) for y in (.6,1.2)]
    # 集市棚子
    for x,z,c in ((-6.5,14.5,'a'),(-2.8,16,'b'),(5.6,13.5,'c')):
        cl=cel('aw'+c,2.8,2,{'a':RED,'b':TEAL,'c':ORG}[c],None,False,0,0,1.2,lambda g,W_,H_:[g.fill(rc(W_*i/7,0,W_/14,H_),'#fff1d8') for i in range(7)],False); [beam(w,(x+a,0,z+b),(x+a,2.3+(b>0)*.5,z+b),.1,.1,bm,(1,0,0)) for a in (-1.3,1.3) for b in (-.9,.9)]; w.quad([(x-1.6,2.85,z+1.2),(x+1.6,2.85,z+1.2),(x+1.6,2.25,z-1.3),(x-1.6,2.25,z-1.3)],cl); w.box(x-1.2,x+1.2,0,.85,z-.6,z+.2,lo); [w.box(x-1+i*.5,x-.65+i*.5,.85,1.1+.1*(i%3),z-.45,z-.1,[yl,gy,dk][i%3]) for i in range(5)]
    # 水塔、天线、风车：这颗星有科技
    tx,tz=19.,24.; [beam(w,(tx+a,0,tz+b),(tx+a*.7,6,tz+b*.7),.2,.2,gy,(1,0,0)) for a in (-1.4,1.4) for b in (-1.4,1.4)]; w.cyl(tx,tz,1.7,6,8.8,cel('tank',8,2.8,CRM,1.,True,.5,.7),n=24); w.cyl(tx,tz,1.85,8.8,9.8,rf,n=24,r1=.1)
    for x,z,h in ((-7,27.5,11.),(17.5,3.,9.)):
        tube(w,(x,0,z),(x,h,z),.12,gy); [beam(w,(x,h-2.5*k,z),(x+1.6-.3*k,h-2.5*k,z),.08,.08,gy) for k in range(1,3)]; a0=.5
        for k in range(3): a=a0+k*2.094; beam(w,(x,h,z-.35),(x+2.3*math.cos(a),h+2.3*math.sin(a),z-.35),.34,.06,cel('blade',2.3,.34,CRM,None,False,0,.2),(0,0,1))
        w.box(x-.25,x+.25,h-.22,h+.22,z-.4,z+.5,yl)
    w.grid(lambda a,b:(2.5+1.7*b*math.cos(a*6.283),6.9+1.7*b*math.sin(a*6.283)*.75+.5*b*b,26.-1.3*b*b+1.2*b*math.sin(a*6.283)*.6),20,4,gy,fl=3,nz=1); tube(w,(2.5,5.4,26.3),(2.5,6.9,26.),.12,dk); beam(w,(2.5,6.9,26),(2.5,7.5,24.3),.06,.06,yl)
    yard(w,dict(lo=lo,bm=bm,gy=gy,dk=dk,yl=yl,rf=rf,ro=ro,rn=rn,st=st))
    # 荒野里的旧时代残骸：半埋的大涡轮
    cx,cz=25,-32; big=cel('wreck',6,2,'#7f90a6',.8,True,.5,1.2); n=22
    for i in range(n):
        a0,a1=[-.35+(math.pi+.7)*(i+j)/n for j in (0,1)]
        if i in (6,7,15): continue
        f=lambda a,r,z:(cx+r*math.cos(a),-1.2+r*math.sin(a),cz+z)
        for r,s in ((8.2,1),(6.6,-1)): w.quad([f(a0,r,1.4),f(a1,r,1.4),f(a1,r,-1.4),f(a0,r,-1.4)],big,(i%3/3,0,i%3/3+.33,1))
        for z in (-1.4,1.4): w.quad([f(a0,8.2,z),f(a1,8.2,z),f(a1,6.6,z),f(a0,6.6,z)],big,(i%3/3,0,i%3/3+.33,.5))
    [beam(w,(cx+2*math.cos(a),1+2*math.sin(a),cz),(cx+6.6*math.cos(a),-1.2+6.6*math.sin(a),cz),.9,.2,big) for a in (.5,1.2,1.9,2.6)]
    return w
def yard(w,t): # 废品站
    bx=lambda n,c,ext=None,hz=False:cel(n,6,2.5,c,.3,True,0,.5,1.,ext,True,hz); c1=bx('conT',TEAL); c2=bx('conO',ORG); side=cel('conS',2.5,2.5,'#3f7f88',.3,True,0,.6); sd2=cel('conS2',2.5,2.5,'#b8682c',.3,True,0,.6)
    w.box(-22,-16,0,2.6,-1.6,1.,c1,side,t['rn']); w.box(-20.4,-14.4,2.6,5.2,-1.2,1.4,c2,sd2,t['ro']) # 两个集装箱叠成屋
    dr=cel('ydoor',1.2,2.1,'#f2b92e',None,False,.5,.4,1.4,lambda g,W_,H_:(fr(g,W_*.2,H_*.12,W_*.6,H_*.22,'#2f4f70',3),g.fill(poly([[W_*.3,H_*.32],[W_*.45,H_*.14],[W_*.58,H_*.14],[W_*.42,H_*.32]]),'#9ff0ee'))); w.quad([(-17.6,2.15,-1.63),(-16.4,2.15,-1.63),(-16.4,.05,-1.63),(-17.6,.05,-1.63)],dr)
    wn=cel('ywin',1.6,1.,'#1f3f5a',None,False,0,0,1.6,lambda g,W_,H_:(g.fill(rc(0,H_*.1,W_,H_*.8),'#ffd27a'),g.fill(poly([[W_*.1,H_*.9],[W_*.4,H_*.1],[W_*.55,H_*.1],[W_*.25,H_*.9]]),'#fff6d8'),[fr(g,W_*a,0,12,H_,'#aeb9c4',2.4) for a in (0,.48,.93)]),False); w.quad([(-21.3,1.95,-1.63),(-19.7,1.95,-1.63),(-19.7,.95,-1.63),(-21.3,.95,-1.63)],wn); w.quad([(-17.6,4.5,-1.23),(-16.,4.5,-1.23),(-16.,3.5,-1.23),(-17.6,3.5,-1.23)],wn)
    sg=cel('ysign',5.6,1.5,'#24304e',None,False,.5,.3,1.3,lambda g,W_,H_:(txt(g,W_/2,H_*.74,H_*.66,'废品回收站','#ffd25e','#8f2f3c',f='Noto Sans CJK SC',sp=16),[g.fill(np.array([[x+9*math.cos(a),y+9*math.sin(a)] for a in np.linspace(0,6.28,12)]),'#8ff3ee') for x in np.arange(30,W_,78) for y in (22,H_-22)]),True); w.box(-20.2,-14.6,5.5,7.0,-1.5,-1.35,sg,t['dk']); [beam(w,(x,5.1,-1.2),(x,6.6,-1.3),.12,.12,t['gy'],(1,0,0)) for x in (-19.4,-15.4)]
    w.quad([(-18.6,2.75,-1.55),(-15.,2.75,-1.55),(-15.,2.35,-3.6),(-18.6,2.35,-3.6)],t['ro']); [beam(w,(x,0,-3.5),(x,2.35,-3.5),.1,.1,t['gy'],(1,0,0)) for x in (-18.5,-15.1)]
    # 外楼梯
    for k in range(11): w.box(-14.3,-13.3,.22*k,.22*k+.1,-1.8+.32*k,-1.4+.32*k,t['gy'])
    tube(w,(-21.2,5.2,.2),(-21.2,7.6,.2),.14,t['dk'])
    # 吊臂加磁铁
    px,pz=-10.6,-7.2; w.box(px-1.,px+1.,0,.9,pz-1.,pz+1.,cel('crb',2,.9,'#f2b92e',None,False,.5,.4,1.,None,True,True)); w.cyl(px,pz,.5,.9,1.5,t['dk']); w.box(px-.8,px+.8,1.5,3.0,pz-.7,pz+.7,cel('crc',1.6,1.5,ORG,None,False,.4,.4,1.2,lambda g,W_,H_:fr(g,W_*.15,H_*.15,W_*.7,H_*.4,'#8fdde0',4)))
    A=np.array([px,2.8,pz]); B=np.array([-12.9,8.6,-9.4]); 
    for dy,dz in ((0,-.3),(0,.3),(.6,0)): beam(w,A+[0,dy,dz],B+[0,dy*.3,dz*.4],.11,.11,t['yl'])
    for k in range(12): a,b=A+(B-A)*k/12,A+(B-A)*(k+1)/12; s=1-.65*k/12; beam(w,a+[0,0,-.3*s],b+[0,.6*s,0],.05,.05,t['dk']); beam(w,a+[0,0,.3*s],b+[0,.6*s,0],.05,.05,t['dk'])
    tube(w,B,(B[0],5.4,B[2]),.035,t['dk'],n=5); w.cyl(B[0],B[2],.85,4.95,5.35,cel('mag',5,.4,RED,None,False,.4,.2),n=22); w.grid(lambda a,b:(B[0]+.85*b*math.cos(a*6.283),5.35,B[2]+.85*b*math.sin(a*6.283)),18,1,t['dk']); w.cyl(B[0],B[2],.78,4.84,4.95,t['gy'],n=22)
    q=np.random.RandomState(11); pl=[cel(f'pl{i}',1.2,.8,c,None,False,.3,1.1,1.2) for i,c in enumerate((TEAL,ORG,'#aeb9c4',CRM,NAVY,RED,'#f2b92e'))]
    for i in range(5): a=q.uniform(0,6.28); c=np.array([B[0]+.45*math.cos(a),4.5-.25*(i%2),B[2]+.45*math.sin(a)]); d=q.normal(0,1,3); d/=np.linalg.norm(d); beam(w,c-d*.5,c+d*.5,.5,.06,pl[i],q.normal(0,1,3))
    for cx,cz,r,h,n in ((-19.2,-8.6,3.,2.6,95),(-13.6,-10.4,2.2,1.8,60),(-9.6,-1.2,1.6,1.2,34)): # 废铁堆
        for i in range(n):
            u=q.uniform(0,1)**.7; a=q.uniform(0,6.28); y=h*(1-u)*q.uniform(.4,1.)+.15; c=np.array([cx+r*u*math.cos(a),y,cz+r*u*.85*math.sin(a)]); d=q.normal(0,1,3)*[1,.45,1]; d/=np.linalg.norm(d); L=q.uniform(.4,1.3)
            if i%6==0: tube(w,c-d*L*.8,c+d*L*.8,q.uniform(.06,.16),pl[q.randint(7)],n=8)
            else: beam(w,c-d*L/2,c+d*L/2,q.uniform(.25,.9),q.uniform(.05,.4),pl[q.randint(7)],q.normal(0,1,3))
    for x,z,n in ((-22.,-3.6,4),(-18.2,-13.2,3),(-21.2,-4.6,2)): [w.cyl(x+.05*(k%2),z,.5,.3*k,.3*k+.28,cel('tyre',3.1,.28,'#34364e',.12,True,0,0),n=16) or w.grid(lambda a,b,k=k:(x+.5*(.45+.55*b)*math.cos(a*6.283),.3*k+.281,z+.5*(.45+.55*b)*math.sin(a*6.283)),16,1,t['dk']) for k in range(n)]
def props(w,cam,top=False):
    out=[]; q=np.random.RandomState(6); Bl=w.bill; far=[(-95,110,0,1.5),(-50,130,1,1.9),(5,140,2,1.5),(60,125,0,2.0),(105,100,1,1.6),(-120,60,2,1.7),(125,45,0,1.5),(-100,-20,1,1.3),(95,-30,2,1.2),(-75,-75,0,1.2),(60,-90,1,1.4),(-10,-110,2,1.6),(-40,-95,1,1.2)]
    if top: far=[f for f in far if f[1]>40]
    for x,z,v,s in far: Bl(mesa(v),x,z,52*s,21*s,cam,y=-1.,fl=2,out=out,flip=(v+int(x))%2==0)
    for x,z,v,s in ((-40,-22,0,.3),(-31,-26,1,.18),(-34,38,1,.34),(-44,32,2,.26),(26,52,0,.36),(-50,12,2,.32),(-39,8,0,.16),(14,-41,0,.1),(-16,-42,1,.13),(4,46,2,.22)): Bl(mesa(v),x,z,52*s,30*s,cam,y=-.3,fl=3,out=out,flip=v%2==0)
    tr=lambda v:bake(f'ctree{v}',300,360,lambda g:(g.fill(poly([[140,360],[134,230],[90,170],[100,164],[146,208],[150,120],[160,120],[160,214],[206,160],[216,168],[168,238],[170,360]]),'#5a3d4e'),g.fill(poly([[152,360],[154,214],[160,214],[166,238],[170,360]]),'#2f2848'),[(g.fill(poly([[x-q,y+q*.2],[x-q*.6,y-q*.6],[x+q*.1,y-q*.85],[x+q*.8,y-q*.5],[x+q,y+q*.15],[x+q*.3,y+q*.5],[x-q*.5,y+q*.45]]),'#1f5f62'),g.fill(poly([[x-q,y+q*.2],[x-q*.6,y-q*.6],[x+q*.1,y-q*.85],[x+q*.3,y-q*.3],[x-q*.2,y+q*.1]]),'#8fbf5a'),g.fill(poly([[x-q*.55,y-q*.55],[x+q*.1,y-q*.82],[x+q*.1,y-q*.5],[x-q*.3,y-q*.3]]),'#e6e88a'),g.ln(poly([[x-q,y+q*.2],[x-q*.6,y-q*.6],[x+q*.1,y-q*.85],[x+q*.8,y-q*.5],[x+q,y+q*.15]]),2.4,LC,1,0,0)) for x,y,q in ((90,150,70),(210,140,74),(150,86,80))]),1.3,v+3)
    for x,z,s in ((29,14,1.),(30,28,1.2),(46,8,1.1),(47,30,1.2),(31,-12,.9),(48,-14,1.1),(32,-30,1.),(30,42,1.1),(50,48,1.3),(-9,10.5,.9),(8.2,10.2,.8),(6.6,-8.,.9),(20,14,.9),(-27,16,1.),(28,-4,.8)): Bl(tr(int(abs(x))%2),x,z,5.4*s,6.5*s,cam,y=-.05,fl=3,out=out)
    if not top:
        for x,z,y,s,v in ((-120,230,62,90,0),(60,250,80,110,1),(150,200,50,80,2),(-30,260,110,100,2),(-200,-60,60,90,1),(40,-230,66,110,0),(-90,-220,84,90,2)): Bl(cloud_(v),x,z,s,s*.28,cam,y=y,fl=36,out=out,L=(1,0))
    tf=bake('cstuft',120,90,lambda g:[g.fill(poly([[60+a*5-4,88],[60+a*5+4,88],[60+a*12,88-h]]),c) for a,h,c in ((-4,50,'#7a5a68'),(-2.5,74,'#c9a04e'),(-1,60,'#8a7a4a'),(.6,82,'#e0bd62'),(2,58,'#7a5a68'),(3.4,70,'#b8964a'),(4.6,44,'#e0bd62'))],1.6,3)
    for _ in range(420):
        x,z=q.uniform(-58,58),q.uniform(-48,66); r_=math.hypot(x/24,(z-8)/22)
        if .0<r_<.93 and q.rand()<.93 or abs(x)<3.5 and z<-10: continue
        s=q.uniform(.8,1.9); Bl(tf,x,z,.8*s,.6*s,cam,y=-.02,fl=0,out=out)
    return out
DAYC=dict(amb=(.98,.70,.70),sun=(.36,.66,.90),lamps=((-17,2.2,-3.,.18,.42,.62,4.),),fog=('#a9d9dc',46,300,.78),sky=sky('#136a86','#bfeee6','#fff2cf',-.75,.7),sat=1.12,bright=1.02)
def proj(cam,p):
    x,y,z=[a-b for a,b in zip(p,cam[:3])]; c,s=math.cos(cam[3]),math.sin(cam[3]); X=x*c-z*s; Z=x*s+z*c; cp,sp=math.cos(cam[4]),math.sin(cam[4]); Y=y*cp-Z*sp; Z=y*sp+Z*cp; return 960+cam[5]*X/Z,540-cam[5]*Y/Z
def planetat(w,cam,out,x,y,z,r): w.bill(planet(),x,z,2*r,2*r,cam,y=y-r,fl=36,out=out,L=(1.,0),op=.92)
def labels(im,cam):
    L=(((-17,7.2,-1),'废品回收站','你家',1,-230,40),((0,.2,6),'广场','玩家从这儿冒出来',1,0,-6),((12.5,4,-1),'武器铺','',0,120,10),((15.5,4,8.5),'裁缝铺','',0,130,0),((12,4.4,19),'铁匠铺','',0,120,0),((0,6.6,24),'议事堂','',0,0,0),((-4.6,3,15.2),'集市','',0,-96,10),((-16.2,1.6,9.5),'兽场','',0,-210,-20),((0,5.8,-14.5),'大门','',0,120,30),((25,7.4,-32),'旧时代残骸','',0,0,0),((-38,8,-22),'石山','大猩猩的地盘',2,20,0),((2,.3,-33),'荒野','灰背鬣狗出没',2,-120,20),((36,.2,12),'取水的河','',0,0,0))
    g=Ink(1)
    for p,a,b,k,dx,dy in L:
        x,y=proj(cam,p); w_=34*len(a)+46; w2=24*len(b)+30; W2=max(w_,w2 if b else 0); c=('#2fd0d8','#ffd25e','#ff6f8f')[k]; h=58+(36 if b else 0); Y=min(max(y-60-h+dy,24),1060-h); X=min(max(x-W2/2+dx,24),1896-W2)
        q_=min(max(x,X+10),X+W2-10); g.ln(poly([[x,y],[q_,min(Y+h,y)-(0 if Y+h<y else 0)]]),3,c,1,0,0,0); g.fill(poly([[x,y-9],[x+9,y],[x,y+9],[x-9,y]]),c); g.fill(poly([[X+14,Y],[X+W2,Y],[X+W2,Y+h-14],[X+W2-14,Y+h],[X,Y+h],[X,Y+14]]),'#12182e',.88); g.ln(poly([[X+14,Y],[X+W2,Y],[X+W2,Y+h-14],[X+W2-14,Y+h],[X,Y+h],[X,Y+14],[X+14,Y]]),2.4,c,1,0,0,0); g.fill(poly([[X+14,Y],[X+64,Y],[X+54,Y+7],[X+8,Y+7]]),c)
        g.add(f'<text x="{X+W2/2}" y="{Y+42}" font-family="Noto Sans CJK SC" font-weight="900" font-size="33" text-anchor="middle" fill="#fff">{a}</text>'); b and g.add(f'<text x="{X+W2/2}" y="{Y+76}" font-family="Noto Sans CJK SC" font-weight="700" font-size="23" text-anchor="middle" fill="{c}">{b}</text>')
    g.fill(poly([[40,36],[560,36],[530,124],[40,124]]),'#12182e',.9); g.ln(poly([[40,124],[530,124],[560,36]]),4,'#2fd0d8',1,0,0,0); g.add('<text x="66" y="98" font-family="Noto Sans CJK SC" font-weight="900" font-size="52" fill="#fff">南洲 · 红土聚居地</text>')
    g.render('lab_',1.); L_=cv2.imread('lab_.png',-1).astype(np.float32); a=L_[...,3:]/255; return (im*(1-a)+L_[...,:3]*a).astype(np.uint8)
def shot(k,V,w):
    out=[]; cams=dict(map=look_at(0,64,-54,0,0,0.5,1420),yard=look_at(-12.2,2.5,-22.,-15.2,4.1,-2,1080),plaza=look_at(-2.6,2.6,-9.5,1.6,4.3,20,1150),wild=look_at(-9,3.0,-13.5,9,4.6,-40,1050)); cam=cams[k]
    if k=='yard': planetat(w,cam,out,44,108,235,40)
    if k=='plaza': planetat(w,cam,out,-62,100,230,46)
    if k=='wild': planetat(w,cam,out,60,92,-240,42)
    st=pack(w.T+props(w,cam,k=='map')+out); dyn=[]
    if k in('yard',):
        t=live(('truck',),lambda:svgimg(760,400,lambda g:truck(g,370,390,1.08),2.4)); w.bill(t,-11.0,-15.0,5.6,2.95,cam,y=-.06,fl=1,out=dyn,L=(1.1,.12))
    V.so=np.array((0,2,0) if k=='map' else (-12,3,-4) if k=='yard' else (2,3,8) if k=='plaza' else (4,3,-22),np.float32); V.span={'map':110.,'yard':46.,'plaza':64.,'wild':84.}[k]; V.last=None
    li=dict(DAYC,fog=('#9fd3d6',110,420,.5)) if k=='map' else DAYC
    im=V.draw(w,st,dyn,cam,li=li,foc={'map':80,'yard':16,'plaza':24,'wild':30}[k],dof=0).copy(); return labels(im,cam) if k=='map' else im
KS=('map','yard','plaza','wild')
if __name__=='__main__':
    a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; w=build(); V=View(ss=1.8,span=60.); V.clean=True; V.vg[:]=255; V.gr[:]=128; L=[]
    for k in KS[a:b]: t0=time.time(); L.append(shot(k,V,w)); cv2.imwrite(f'{o}_{k}.png',L[-1]); print(k,round(time.time()-t0,1),'秒',flush=True)
    film(o+'.mp4',lambda i:L[i],len(L),1)
