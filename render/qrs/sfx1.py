# 音效：python3 sfx1.py 输出.wav。时间点和 ep1.py 对齐，没有配乐
import sys,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import ep1 as E
SR=48000; N=int(E.END*SR); M=np.zeros((N,2)); R=np.random.RandomState(1)
T=lambda d:np.arange(int(d*SR))/SR
def bp_(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def add(t,x,g=1.,pan=0.):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,N-i)]; M[i:i+len(x),0]+=x*g*min(1,1-pan); M[i:i+len(x),1]+=x*g*min(1,1+pan)
nz=lambda d:R.normal(0,1,int(d*SR))
def clang(f=420,d=.7,dk=7): t=T(d); return sum(a*np.sin(2*np.pi*f*k*t+i)*np.exp(-t*dk*(1+i*.5)) for i,(k,a) in enumerate(((1,1),(1.52,.7),(2.31,.6),(3.17,.4),(4.63,.3),(6.2,.2))))*.35+bp_(nz(d),1500,7000)*np.exp(-t*60)*.5
def thump(f=70,d=.4): t=T(d); return np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*18))/18))*np.exp(-t*11)+lp(nz(d),900)*np.exp(-t*35)*1.2
def whoosh(d=.45,lo=300,hi=2400): t=T(d); return bp_(nz(d),lo,hi)*np.sin(np.pi*t/d)**2
def wail(d=1.,f=300): t=T(d); g=f*(1+.5*np.sin(np.pi*t/d*.9)-.5*t/d); p=2*np.pi*np.cumsum(g+9*np.sin(2*np.pi*7*t))/SR; s=sum(np.sin(p*k)/k*w for k,w in ((1,1),(2,.8),(3,.6),(4,.35),(5,.3))); return np.tanh(s*1.3)*np.clip(t/.05,0,1)*(1-t/d)**.8*.5
def groan(d=1.2,f=95): t=T(d); p=2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*1.1*t+R.rand()*6)+.03*np.interp(t,np.arange(0,d+.05,.05),R.normal(0,1,len(np.arange(0,d+.05,.05))))))/SR; s=sum(np.sin(p*k)/k**.6 for k in range(1,14)); s=bp_(s,250,900)*1.1+bp_(s,900,1800)*.4; return s*np.sin(np.pi*t/d)**.7*.3
def boing(): t=T(.5); return np.sin(2*np.pi*np.cumsum(170+90*np.sin(2*np.pi*13*t)*np.exp(-t*6))/SR)*np.exp(-t*8)*.5
t=T(E.END); C=E.CUT; J=C+3.45
wind=bp_(nz(E.END),120,700)*(.5+.3*np.sin(t*1.1)+.2*np.sin(t*.43+1)); nite=1/(1+np.exp(-(t-(C+3.6))*4)); add(0,wind,.05); add(0,lp(nz(E.END),160)*nite,.22)
dr=(np.sin(2*np.pi*55*t)+.7*np.sin(2*np.pi*58.3*t)+.5*np.sin(2*np.pi*82.4*t))*nite*(1-.0*t); add(0,dr,.05)
for k in range(3): add(.105+k*.42-.0,clang(760,.4,16),.45,-.2); add(.105+k*.42,thump(150,.15),.4,-.2)
add(.95,whoosh(.3),.35); add(1.0,np.concatenate([np.sin(2*np.pi*f*T(.09))*np.exp(-T(.09)*22) for f in (523,659,784,1046)]),.16)
add(1.4,whoosh(3.2,90,900),.28)
for q in np.arange(2.2,4.0,.39): add(q,thump(95,.12),.12,-.4)
add(2.9,groan(1.0),.3,-.4); HIT=4.05
add(HIT-.16,whoosh(.2,500,4000),.5,-.3); add(HIT,clang(310,.9,5),.75,-.3); add(HIT,thump(60,.5),.9,-.3); add(HIT+.05,wail(1.3,420),.45,-.4); add(HIT+1.42,thump(48,.5),.8,-.4); add(HIT+1.5,boing(),.25,-.4)
# 加油、点火
for k in range(13): d=T(.13); f=260+R.uniform(-40,90)+k*16; add(C+.32+k*.15+R.uniform(0,.03),np.sin(2*np.pi*(f*d+f*1.6*d*d))*np.sin(np.pi*d/.13)**1.5,.28,.2)
add(C+.1,clang(900,.2,30),.15,.2); st=C+2.35
for k in range(3): add(st-.02+k*.11,thump(80+k*14,.14),.45,.25)
e=T(E.END-st-.3); fr=34+5*(1-np.exp(-e*3)); ph=2*np.pi*np.cumsum(fr)/SR; en=np.tanh(sum(np.sin(ph*k+k)/k**.7 for k in range(1,12))*.8)*(1+.25*np.sin(ph*.5)); add(st+.3,lp(en,1300)*np.clip(e/.2,0,1)*np.interp(e,[0,.8,1.6],[1,.8,.42]),.13,.25)
add(C+2.95,whoosh(.35,400,2600),.4); add(J,thump(110,.25),.6); add(J,boing(),.22); add(J+.02,bp_(nz(.25),900,3200)*np.exp(-T(.25)*16),.35)
# 血月：一声闷雷
d=T(2.6); add(C+3.15,lp(nz(2.6),140)*np.exp(-d*1.5)*np.clip(d/.03,0,1)*(1+.6*np.sin(d*17)),2.2); add(C+3.15,np.sin(2*np.pi*41*d)*np.exp(-d*1.6),.35)
hits=[E.T0+k*E.GAP for k in range(9) if k!=E.LEAK]
for i,h in enumerate(hits):
    if C+h<E.END-.02: add(C+h-.14,whoosh(.18,500,4000),.28,-.4); add(C+h,clang(310+12*(i%3),.7,6),.42,-.4); add(C+h,thump(62,.35),.5,-.4); add(C+h+.04,wail(.9,360+60*(i%4)),.24,-.3)
h2=E.T0+E.LEAK*E.GAP+(E.H2-.55-(E.H1-.62))/2.6
if C+h2<E.END: add(C+h2,clang(350,.7,6),.6,-.15); add(C+h2,thump(64,.4),.6,-.15); add(C+h2+.03,wail(.8,500),.3,-.2)
for k in range(9): add(C+3.5+k*.5+R.uniform(0,.2),groan(R.uniform(.8,1.4),R.uniform(75,125)),.2,R.uniform(-.7,-.1))
H=C+6.35; add(H-.45,np.sin(2*np.pi*np.cumsum(1500-1500*T(.45))/SR)*T(.45)/.45,.07); add(H,clang(1150,.3,22),.4); add(H,thump(170,.15),.5); add(H+.35,clang(1250,.2,30),.16); add(H+.62,clang(1300,.15,36),.08); add(H+.1,-boing(),.15)
f=np.ones(N); f[-int(.25*SR):]=np.linspace(1,0,int(.25*SR)); M=np.tanh(M*f[:,None]*1.1); M/=abs(M).max()/.89; wavfile.write(sys.argv[1],SR,(M*32767).astype(np.int16)); print('音效',N/SR,'秒')
