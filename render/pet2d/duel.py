# -*- coding: utf-8 -*-
"""对战样板，12.8 秒 320 帧：全场选招 → 少年喊招 → 青锋斩 → 对手喊招 → 醉火喷，貂跳开 → 空中一剑 → 叫好。
python3 duel.py at 图.jpg 比例 每行几张 秒 秒 秒…      抽几帧看
python3 duel.py 起帧 止帧 输出名(不带.mp4)             出片"""
import sys,os,subprocess
from stage import *;from figs import body,trot;from hud import *
DUR=12.8;TC=11.45;FPS=25;C0=np.array([.3,6.2]);R0=3.0             # 场地中心和阵法半径
A_,B_=RT,FW                                             # A_ 画面右、指向对手；B_ 往画面里
pos=lambda a,b=0.:C0+A_*a+B_*b
def W3(a,b=0.,h=0.):p=pos(a,b);return np.array([p[0],H(*p)+h,p[1]])
pulse=lambda t,a,d:math.sin(math.pi*lin(t,a,a+d))
def back(t,a,d):u=lin(t,a,a+d)-1;return 1+2.7*u**3+1.7*u*u if t>a else 0.   # 冲过头再弹回来
ant=lambda t,a,d:-.22*pulse(t,a,d)                      # 出手前先往回收
T1,TH1,T2,TF0,TF1,TK=3.2,4.86,6.2,7.75,8.75,10.12       # 放招、剑气打中、对手喊招、火起、火停、空中一剑打中
CUT=[0,2.,T1,T2,7.2,8.95,TC]
def frz(t): # 打中那一下停住
    for a,d in((TH1,.10),(TK,.14)):
        if a<t<a+d:return a
    return t
talk=lambda t,S:max([pulse(t,a,d) for a,d in S]+[0.])
blink=lambda t,S,e:'closed' if any(a<t<a+.12 for a in S) else e
# ---------- 四个角色每一刻在干什么：返回 who() ----------
def boy(t):
    o=dict(eyes='angry',mouth='flat',wind=.55,armL=-.15,eL=-1.5,fL='fist',armR=.12);hy=0.
    c=(ant(t,1.98,.24)+back(t,2.2,.30))*(1-ez(lin(t,5.2,5.8))) if t<T2 else (ant(t,8.10,.16)+back(t,8.26,.24))*(1-ez(lin(t,9.2,9.7)))
    if c:o.update(armR=.12-1.62*c,eR=-.06-.3*(1-min(1,abs(c))),fR='jue' if c>.4 else 'open',lean=.10*c,hx=5*c)
    v=talk(t,((2.36,.24),(2.66,.18),(2.88,.14),(3.04,.2))) if t<T2 else talk(t,((8.3,.26),(8.62,.2)))
    if t>=TC:
        j=ant(t,TC+.05,.18)+back(t,TC+.23,.28);h=pulse(t,TC+.25,.34)+.5*pulse(t,TC+.65,.28);hy=.16*h;o.update(armR=.12-2.75*j,eR=-.25,fR='fist',armL=-.2,eyes='happy',mouth='grin',lean=-.06*j);v=0
    if v>.12:o.update(mouth='talk',open=.35+.75*v)
    o['eyes']=blink(t,(.8,1.9,TC+1.),o['eyes']);q=body(t,**o)
    return who('yu',q,pos(-2.75,-.35) if t<TC else pos(-1.55,.30),0,hy)
def rival(t):
    o=dict(eyes='angry',mouth='frown',wind=.45,armR=-.15,eR=-1.5,fR='fist');c=(ant(t,6.16,.22)+back(t,6.36,.30))*(1-ez(lin(t,8.9,9.4)))
    if c:o.update(armL=.0-1.55*c,eL=-.06,fL='palm' if c>.4 else 'open',lean=.08*c)
    v=talk(t,((6.44,.22),(6.70,.18),(6.92,.2)))
    if TH1<t<5.8 or t>TK:k=ez(lin(t,TH1 if t<6 else TK,(TH1 if t<6 else TK)+.16));o.update(eyes='wide',mouth='o',lean=-.12*k);v=0
    if t>TK:o.update(armR=-1.0*k,eR=-1.2,armL=-.9*k,eL=-1.2,fR='palm',fL='palm')
    if v>.12:o.update(mouth='talk',open=.35+.75*v)
    o['eyes']=blink(t,(1.3,6.25),o['eyes']);return who('hong',body(t,**o),pos(3.0 if t<7.3 else 3.3,1.15),1)
FA,FB=-1.25,1.30   # 两只灵宠站的位置
def ferret_(t):
    a,up,rot=FA,0.,0.;o=dict(eyes='angry',mouth='flat',tail=.05*math.sin(t*2.6));L=None
    if t<T2: # 伏低蓄力 → 蹬地一跳、尾剑往前甩 → 落地
        c=ez(lin(t,3.5,4.0))*(1-ez(lin(t,4.10,4.22)));s=back(t,4.16,.24)*(1-ez(lin(t,4.75,5.3)));o['tail']+=-.42*c+1.30*s;o['bob']=5*c+.4*math.sin(t*2.6);o['tilt']=-.10*c+.10*s;a+=-.12*c+.30*ez(lin(t,4.12,4.4))*(1-ez(lin(t,5.0,5.7)));up=.26*pulse(t,4.10,.36);rot=.10*pulse(t,4.10,.36);o['mouth']='o' if 4.12<t<4.5 else 'flat'
        if c>.02:L=(5*c,5*c,-5*c,-5*c)
        if up>.01:L=(15,11,-15,-11)
    elif t<TK+.001: # 让开火：伏低、跳起、翻过去、一剑
        c=ez(lin(t,7.75,7.98))*(1-ez(lin(t,8.0,8.1)));o['bob']=6*c;j=lin(t,8.02,TK)
        if j>0:k=.46*(1-(1-lin(t,8.02,8.95))**2)+.54*lin(t,9.1,TK)**1.5;a=FA+1.78*k;up=1.72*(1-(1-lin(t,8.02,8.9))**2.2)-1.02*lin(t,9.55,TK)**2.0;rot=-.35*ez(lin(t,8.04,8.3))*(1-ez(lin(t,8.6,9.1)))+(-.45*ez(lin(t,9.1,9.55))+.75*ez(lin(t,9.62,TK)));o['tail']=.2*pulse(t,8.0,.5)-.62*ez(lin(t,9.05,9.5))*(1-ez(lin(t,9.70,9.8)))+1.60*lin(t,9.74,TK)**1.4;L=(15,11,-15,-11);o['mouth']='o' if t>9.7 else 'flat'
    else: # 弹开落地
        q=lin(t,TK+.14,TK+.62);a=FA+1.78-1.50*(1-(1-q)**2);up=.70*(1-q)**1.2+.42*math.sin(math.pi*q);rot=.30*(1-ez(q))-.22*pulse(t,TK+.14,.48);o['tail']=1.60*(1-ez(lin(q,.1,.9)));L=(15,11,-15,-11) if q<.94 else None;o['bob']=6*pulse(t,TK+.60,.3)
        if t>=TC:a,up,rot=-.55,.14*abs(math.sin((t-TC-.25)*9))*(TC+.25<t<TC+.25+math.pi/4.5),0.;o.update(eyes='happy',mouth='smile',tail=.22*math.sin(t*9),tilt=-.14+.05*math.sin(t*5))
    q=trot(t,**o)
    if L:q['legs']=tuple(L)
    q['eyes']=blink(t,(1.1,2.7,7.4),q['eyes']);return who('ferret',q,pos(a,0 if t<TC else .02),1 if t>=TC else 0,up,rot)
def badger_(t):
    a,up,rot=FB,0.,0.;g=math.sin(t*3.4+1);o=dict(eyes='angry',mouth='flat',gourd=.02*g,bob=.5*g);L=None
    if t<T2: # 低头拿葫芦硬扛，往后滑一截
        k=ez(lin(t,4.5,4.72))*(1-ez(lin(t,5.6,6.0)));w=t-TH1;a+=.46*(1-(1-lin(t,TH1+.1,TH1+.65))**3);o['bob']+=5*k;o['tilt']=.16*k;L=(9*k,9*k,-9*k,-9*k)
        if w>0:o.update(eyes='strain' if w<.95 else 'angry',gourd=-.34*math.exp(-w*4)*math.cos(w*15));rot=.10*math.exp(-w*5)
    elif t<TK:
        a+=.46*(1-ez(lin(t,6.3,7.2)));k=ez(lin(t,7.15,7.58))*(1-ez(lin(t,7.66,7.78)));f=ez(lin(t,TF0-.04,TF0+.08))*(1-ez(lin(t,TF1,TF1+.2)));o.update(puff=1.6*k-.5*f,tilt=.22*k-.10*f+.02*math.sin(t*44)*f,mouth='open' if f>.15 else 'flat',eyes='strain' if k>.4 else 'angry',gourd=-.16*k+.10*f+.02*math.sin(t*40)*f);a+=.08*k-.05*f
        u=ez(lin(t,9.1,9.45));o['tilt']+=.26*u;o['eyes']='open' if u>.3 else o['eyes'];o['mouth']='open' if u>.5 else o['mouth']
    else:
        q=lin(t,TK+.14,TK+.78);a=FB+1.05*(1-(1-q)**2);up=.50*math.sin(math.pi*q);rot=-2*math.pi*ez(q);o.update(eyes='strain' if q<1 else 'dizzy',mouth='open' if q<1 else 'flat',tilt=.10*math.sin(t*3),gourd=.3*math.exp(-max(0,t-TK-.78)*4)*math.cos(t*14));L=(12,10,-12,-10) if q<1 else (11,12,-11,-12);o['bob']=13*ez(lin(t,TK+.76,TK+.86))
    q=trot(t,**o)
    if L:q['legs']=tuple(round(x,1) for x in L)
    return who('badger',q,pos(a),1,up,rot)
# ---------- 镜头：(站的 a,b,高) 看 (a,b,高)，焦距 ----------
def cam(t):
    K=lambda p,q,k:(lambda v:(aim(pos(v[0],v[1]),v[2],pos(v[3],v[4]),v[5]),v[6]))([x+(y-x)*k for x,y in zip(p,q)])
    if t<2:return K((-1.5,-7.4,1.75,.35,0,.95,1330),(-1.1,-6.9,1.60,.35,0,.95,1380),ez(t/2))
    if t<T1:return K((-1.7,-3.5,1.05,-2.40,-.35,1.12,1500),(-1.85,-3.2,1.05,-2.42,-.35,1.12,1560),ez(lin(t,2,T1)))
    if t<T2:return K((-.9,-5.0,.95,-.50,0,.72,1500),(.5,-4.7,.85,.50,0,.70,1500),ez(lin(t,4.15,4.95)))
    if t<7.2:return K((1.45,-2.9,1.05,2.25,1.15,1.08,1500),(1.60,-2.6,1.05,2.28,1.15,1.08,1560),ez(lin(t,T2,7.2)))
    if t<8.95:return K((.6,-4.9,.80,.45,0,.72,1500),(-.3,-5.6,.75,-.05,0,1.12,1360),ez(lin(t,7.85,8.45)))
    if t<TC:return K((-.2,-5.3,.55,.35,0,1.35,1400),(.7,-4.9,.75,.95,0,.80,1400),ez(lin(t,9.5,TK)))
    return K((-.75,-4.4,1.0,-1.12,.15,.86,1500),(-.80,-3.8,.95,-1.10,.15,.90,1500),ez(lin(t,TC,DUR)))
shaky=lambda t:sum(a*math.exp(-(t-b)*9) for a,b in((.012,TH1),(.020,TK),(.010,TK+.78)) if t>=b)
# ---------- 血条、台词 ----------
TE=(.45,.95,.86);SUB=[(2.3,3.19,'剑鞘貂，青锋斩！'),(6.4,7.19,'葫芦獾，醉火喷！'),(8.26,8.94,'就是现在，跳！'),(TC+.25,DUR,'好样的，剑鞘貂！')]
hp=lambda t:(1-.42*ez(lin(t,TH1+.1,5.5))-.58*ez(lin(t,TK+.2,TK+.7)),.95-.25*ez(lin(t,4.1,4.5))-.35*ez(lin(t,9.7,10.1)))
def smoke(S,t,c,foc): # 扬起来的沙
    L=[]
    for i,(t0,a,b,n,s) in enumerate(((4.10,FA,0,8,.5),(4.46,FA+.25,0,7,.5),(TH1,FB,-.05,13,.9),(TH1+.25,FB+.35,0,8,.6),(8.02,FA,0,12,.8),(TK+.02,FB,0,10,.9),(TK+.61,FA+.28,0,8,.5),(TK+.76,FB+1.05,0,16,1.))):
        for k in range(n):
            g=np.random.default_rng(i*100+k);e=(t-t0)/(.5+.4*g.random())
            if 0<=e<1 and not(i==6 and t>=TC):an=k/n*6.283+g.random();d=s*(.2+.6*g.random())*(1-(1-e)**2.5);r=.15*s**.5*(.5+.7*g.random())*math.sin(math.pi*min(1,e*.82+.18))**.8;L.append((W3(a+d*math.cos(an),b+d*math.sin(an)*.6,r*.7+.10*s*e),r,(.95,.80,.62),(.78,.56,.42)))
    return L
def fire(t,m): # 一团团往前喷的火
    L=[];CL=((0,(1.,.97,.74)),(.30,(1.,.86,.36)),(.62,(1.,.60,.18)),(1,(.86,.30,.14)))
    for k in range(int((min(t,TF1)-TF0)*44)+1 if t>TF0 else 0):
        te=TF0+k/44;g=np.random.default_rng(900+k);e=(t-te)/(.62+.2*g.random())
        if 0<=e<1 and t<TF1+.48:
            d=3.5*.7*(e-.22*e*e);z=g.normal(0,1,2);x,y,w=m;r=(.05+.30*e**.8)*(1-max(0,e-.72)/.28*.9)*(.85+.3*g.random())*(1-lin(t,TF1+.1,TF1+.5));h=max(r*.85,y-.12*d+z[0]*.10*d+.34*e**2);cc=np.array([np.interp(e,[q for q,_ in CL],[p[i] for _,p in CL]) for i in range(3)]);L.append((W3(x-d,w+z[1]*.10*d,h),r,tuple(cc),tuple(cc*[.93,.52,.32])))
    return L[::-1]
class Duel(Stage):
    def __init__(s):super().__init__((*C0,R0+.9));s.ring=None
    def frame(s,t0,W=1920,Hh=1080,ex=12):
        t=frz(t0);c,foc=cam(t0);c=np.array(c,float);sh=shaky(t0);c[3]+=sh*math.sin(t0*97);c[4]+=sh*math.cos(t0*83);s.ring=(*C0,R0,(.62,1.,.90),.80*ez(lin(t0,-.2,.5)))
        cast=[boy(t),rival(t),ferret_(t),badger_(t)];im=super().frame(t,c,foc,cast,W,Hh,ex)
        if W!=1920:im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC)
        pr=lambda P:(lambda q:(q[0][0][0],q[0][0][1],q[1][0]))(proj(c,foc,P));P2=lambda L:[(*pr(P)[:2],r*pr(P)[2],a,b) for P,r,a,b in L]
        im=blobs(im,P2(fire(t,(FB-.64,.62,-.02))));im=blobs(im,P2(smoke(s,t,c,foc)),.94)
        G=Glow(im,c,foc);on=False;f=cast[2];fp_=lambda h:(lambda p:np.array([p[0],H(*p)+f['up']+h,p[1]]))(f['xz'])
        if 4.16<t<TH1: # 剑气
            u=lin(t,4.26,TH1);P=W3(FA+.55+u*(FB-.45-FA-.55),0,.62);k=.30+.32*min(1,u*3)
            if t>4.26:
                for i,y in enumerate((-.34,-.12,.10,.30)):G.line([P-np.array([A_[0],0,A_[1]])*(.15+.1*(i%2)+x*.7)+np.array([0,y,0]) for x in np.linspace(0,1,8)],.012,TE,.6)
                on=True
        if 9.1<t<TK: # 空中聚剑光
            k=ez(lin(t,9.1,9.5));G.motes(fp_(.1),.6,1.,22,t,TE,8,.9*k*(1-lin(t,9.8,10.)));on=True
        if 7.2<t<7.7:G.motes(W3(FB,0,.2),.5,1.1,18,t,(1.,.62,.2),5,ez(lin(t,7.2,7.5)));on=True
        if on:im=G.put(.9)
        if 4.26<t<TH1:im=crescent(im,c,foc,P,A_,k,TE)
        if 9.78<t<TK+.02: # 劈下来的弧光
            u=lin(t,9.78,TK);cn=fp_(.35);an=np.linspace(2.5-2.5*u,2.5-2.5*u+min(1.5,2.4*u)+.05,26);o=im.copy();w=np.linspace(.02,.30,26)[::-1];e3=lambda r,a:cn+np.array([A_[0]*math.cos(a),0,A_[1]*math.cos(a)])*r+np.array([0,math.sin(a)*r,0])
            for wk,cc in((1.,TE),(.5,(.95,1,1))):q=np.array([pr(e3(1.02,a))[:2] for a in an]+[pr(e3(1.02-x*wk,a))[:2] for a,x in list(zip(an,w))[::-1]]);cv2.fillPoly(o,[np.round(q*16).astype(np.int32)],tuple(v*255. for v in cc[::-1]),cv2.LINE_AA,4)
            im=cv2.addWeighted(o,.85,im,.15,0)
        for a,h,r,tt in((FB-.42,.62,230,TH1),(FB-.12,1.02,360,TK)):
            if tt<=t0<tt+.28:im=star(im,*pr(W3(a,0,h))[:2],r,(t0-tt)/.28+.02,2)
        if t>TK+.95 and t<TC:
            x,y,z=pr(W3(FB+1.05,0,1.15))
            for i in range(5):a=t*5+i*1.2566;cv2.circle(im,(int(x-60+.30*z*math.cos(a)),int(y+.06*z*math.sin(a))),int(.04*z),(60,200,255),-1,cv2.LINE_AA)
        if 2.2<t0<2.75:im=speedlines(im,860,500,.5*(1-ez(lin(t0,2.4,2.75))),int(t0*25))
        if 6.36<t0<6.9:im=speedlines(im,1060,500,.5*(1-ez(lin(t0,6.55,6.9))),int(t0*25))
        if 9.8<t0<TK+.24:im=speedlines(im,*pr(W3(FB-.1,0,1.))[:2],.45,int(t0*25))
        if TK<=t0<TK+.045:im=cv2.addWeighted(im,.45,im*0+255,.55,0)
        def h(d):
            fo,mp=hp(t0)
            if not(2<=t0<T1 or T2<=t0<7.2 or t0>=TC):
                ox=int(560*(1-ez(lin(t0,.1,.5))));plate(d,1380+ox,60,'葫芦獾','炼气三层',fo);plate(d,70-ox,60,'剑鞘貂','炼气三层',1.,mp)
                if t0<2:menu(d,726,850,('青锋斩','疾影步','铃音定魂','剑鞘护体'),0,t0,.25)
            if 2.2<t0<T1:vname(d,1560,170,'青锋斩',(t0-2.4)/.7,(30,52,58))
            if 6.4<t0<7.2:vname(d,110,150,'醉火喷',(t0-6.5)/.6,(84,30,22))
            for a,b,x in SUB:
                if a<=t0<b:sub(d,x)
        return hud(im,h)
if __name__=='__main__':
    S=Duel()
    if sys.argv[1]=='at':
        sc=float(sys.argv[3]);W=int(1920*sc)//2*2;n=int(sys.argv[4]);I=[cv2.resize(S.frame(float(a),W,W*9//16,5 if sc<.7 else 12),(0,0),fx=1./n,fy=1./n,interpolation=cv2.INTER_AREA) for a in sys.argv[5:]];I+=[I[0]*0]*(-len(I)%n);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,92])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',o+'.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(np.ascontiguousarray(S.frame(i/FPS)).tobytes())
        p.stdin.close();sys.exit(p.wait())
