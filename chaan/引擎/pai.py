# -*- coding: utf-8 -*-
"""查案片主角「小鸡排」（用户 2026-12-27 19:21 选定）。一块会走路的炸鸡排：右上角缺一口，套油纸袋，不描边，小黑眼睛。比小圆人（185 格）矮一截，约 135 格。
脚底是原点，往上是负，画布跟 pup.py 一样，能直接放进 sea.real()：dict(img=pai.draw(s), head=NO, …)。
用法：A=Pai(KEYS, 总秒, pos, gait, crumbs=[掉渣的秒…], page=('第2271章','马良'))；draw(A.at(t))
KEYS 跟 pup 一样是 [(秒,{参数:目标})]，弹簧自己算收放。参数：
 turn 脸转向 -1~1；rot 身子歪(度)；sq 压扁拉长；hy 下蹲；eo 眼 1睁 0闭 -1笑；es 眼大；lx ly 眼珠；br 眉；ba 生气；mo 嘴张；sm 嘴弯
 rx ry 右手、qx qy 左手（离肩膀多远，往上是负）；pg 掏书页 0 在袋里 → 1 举给观众看"""
import math,numpy as np,svgr
import re
INK='#33282b';WH='#fffdf4';CW,CH,FX,FY=520,570,260,554
class G:
    def __init__(s):s.o=[];s.d=[];s.n=0
    def P(s,d,f=None,b=None,w=1,op=1):s.o.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(s,x,y,a,b,f,op=1,r=0):s.o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a:.2f}" ry="{b:.2f}" fill="{f}" opacity="{op}" transform="rotate({r} {x:.1f} {y:.1f})"/>')
    def g(s,t,ex=''):s.o.append(f'<g transform="{t}" {ex}>')
    def e(s):s.o.append('</g>')
    def lin(s,x0,y0,x1,y1,*st):s.n+=1;s.d.append(f'<linearGradient id="q{s.n}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}">'+''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in st)+'</linearGradient>');return f'url(#q{s.n})'
    def clip(s,d):s.n+=1;s.d.append(f'<clipPath id="q{s.n}"><path d="{d}"/></clipPath>');s.o.append(f'<g clip-path="url(#q{s.n})">')
def smooth(P):
    P=np.array(P,float);n=len(P);d=f'M{P[0][0]:.1f} {P[0][1]:.1f}'
    for i in range(n):a,b,c,e=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n];p,q=b+(c-a)/6,c-(e-b)/6;d+=f'C{p[0]:.1f} {p[1]:.1f} {q[0]:.1f} {q[1]:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d+'Z'
F=np.float32;MPU=1.62/185
FONT="'WenQuanYi Zen Hei','Noto Sans CJK SC','Noto Sans CJK JP',sans-serif"
REST=dict(turn=.25,rot=0.,sq=1.,hy=0.,eo=1.,es=1.,lx=0.,ly=0.,br=0.,ba=0.,mo=0.,sm=.9,rx=26.,ry=27.,qx=-23.,qy=27.,pg=0.)
TUNE=dict(turn=(3.2,.6,-.3),rot=(2.6,.45,-.5),sq=(3.6,.3,-.2),hy=(3.,.48,-.4),eo=(9.,.85,0),es=(5.,.4,0),lx=(8.,.9,0),ly=(8.,.9,0),br=(5.,.45,0),ba=(5.,.6,0),mo=(6.5,.6,0),sm=(5.5,.7,0),rx=(2.8,.52,-.35),ry=(2.8,.52,-.35),qx=(2.5,.52,-.35),qy=(2.5,.52,-.35),pg=(1.9,.72,0))
class Pai:
    def __init__(s,keys,T,pos=lambda t:(0,0),gait=None,crumbs=(),page=('第2271章','马良'),fps=25,sub=8):
        dt=1/(fps*sub);N=int(T*fps*sub)+1;Y={};s.fps=fps;s.S=[]
        for p,r0 in REST.items():
            ev=sorted((t,v[p]) for t,v in keys if p in v);f,z,r=TUNE[p];k1=z/(math.pi*f);k2=1/(2*math.pi*f)**2;k3=r*z/(2*math.pi*f);y=ev[0][1] if ev and ev[0][0]==0 else r0;yd=0.;xs=xp=tg=y;j=0;o=np.zeros(N)
            for i in range(N):
                while j<len(ev) and ev[j][0]<=i*dt+1e-9:tg=ev[j][1];j+=1
                xs+=(tg-xs)*min(1,dt*45);xd=(xs-xp)/dt;xp=xs;q=max(k2,1.1*(dt*dt/4+dt*k1/2));y+=dt*yd;yd+=dt*(xs+k3*xd-y-k1*yd)/q;o[i]=y
            Y[p]=o
        R=np.random.default_rng(7);s.cr=[(t0+R.uniform(0,.12),R.uniform(-44,46),R.uniform(-120,-60),R.uniform(-60,60),R.uniform(-90,10),R.uniform(1.4,3.2),i%3) for t0 in crumbs for i in range(13)]
        for i in range(0,N,sub):
            t=i*dt;c={p:float(Y[p][i]) for p in Y};X,up=pos(t);d,rn=gait(t) if gait else (0.,0.);c['sq']+=.010*math.sin(t*2.3)*(1-rn);c['rot']+=.8*math.sin(t*1.3)*(1-rn);c['ry']+=1.2*math.sin(t*2.3);c['qy']+=1.2*math.sin(t*2.3-.5)
            f=[[-13.,0.],[14.,0.]]
            if rn>0: # 小碎步：一步 26 厘米
                ph=math.pi*d/.26
                for k in(0,1):a=ph+k*math.pi;f[k][0]+=rn*15*math.cos(a);f[k][1]-=rn*13*max(0,math.sin(a))
                c['rot']+=rn*(5+4.5*math.sin(ph));c['hy']-=rn*4*abs(math.sin(ph));c['rx']+=rn*13*math.cos(ph);c['qx']-=rn*11*math.cos(ph);c['ry']-=rn*6;c['qy']-=rn*6
            if up>.01:q=min(1,up/.1);f[0]=[-15,-7*q];f[1]=[17,-3*q]
            c.update(t=t,X=X,up=up,f=f,page=page,cr=[(x+vx*(t-t0),min(-1.,y+vy*(t-t0)+430*(t-t0)**2),r,k) for t0,x,y,vx,vy,r,k in s.cr if 0<=t-t0<1.6]);s.S.append(c)
    def at(s,t):return s.S[min(len(s.S)-1,max(0,int(round(t*s.fps))))]
def still(keys=None,page=('第2271章','马良'),crumbs=(),**k):return Pai([(0,dict(keys or {},**k))],1.2,crumbs=crumbs,page=page).at(.4)
def _body():
    R=np.random.default_rng(5);C=np.array([(-31,-130),(-10,-137),(14,-133),(36,-130),(50,-112),(46,-90),(49,-66),(38,-40),(4,-34),(-34,-40),(-47,-64),(-41,-88),(-50,-110)],float);P=[]
    for i in range(len(C)):
        p,q=C[i],C[(i+1)%len(C)];c=C.mean(0)
        for t in(0,.34,.67):v=p+(q-p)*t;o=(v-c)/np.linalg.norm(v-c);P.append(v+o*(R.uniform(-1.6,2.6)+(2.2 if t else 0)))
    return smooth(P),[(R.uniform(-48,50),R.uniform(-134,-52),R.uniform(1.3,2.9),R.uniform(1.,2.),R.uniform(-40,40)) for _ in range(150)]
BD,DOTS=_body()
BITE='M24 -142C20 -134 19 -129 23 -125C27 -121 31 -123 32 -118C33 -112 40 -113 42 -108C44 -103 51 -104 62 -102L72 -146Z'
MEAT='M22 -140C14 -133 13 -127 18 -121C22 -116 26 -118 27 -113C29 -107 36 -107 38 -103C40 -98 47 -98 56 -99V-106C44 -103 44 -104 42 -108C40 -113 33 -112 32 -118C31 -123 27 -121 23 -125C19 -129 20 -134 24 -142Z'
def _arm(g,x,y,hx,hy,col,b):
    L=math.hypot(hx-x,hy-y);b*=min(1,52/max(L,1));mx,my=(x+hx)/2-(hy-y)*b,(y+hy)/2+(hx-x)*b;g.P(f'M{x} {y}Q{mx:.1f} {my:.1f} {hx:.1f} {hy:.1f}',None,col,6.4);a=math.atan2(hy-my,hx-mx);c,s=math.cos(a),math.sin(a)
    return lambda:(g.O(hx+4*c,hy+4*s,7,7,WH),g.P(f'M{hx+6*c-2*s:.1f} {hy+6*s+2*c:.1f}l{2.6*c:.1f} {2.6*s:.1f}',None,INK,1,.6))
def _page(g,x,y,k,r,pg,mir=False): # mir：整个人左右翻的时候，书页再翻回来，字才是正的
    g.g(f'translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({-k if mir else k:.3f} {k:.3f})');g.P('M-17 -23L11 -24L18 -16V22L-17 24Z','#cdb48a',None,0,.9);b='M-19 -25L10 -25.5L17 -18L16 22Q0 19 -18 23Z';g.P(b,g.lin(-18,-24,17,22,(0,'#fbf3de'),(1,'#ead8b0')));g.P('M10 -25.5L9 -17L17 -18Z','#cfb27c');g.P('M-14.5 -24V21',None,'#c96a4a',.8,.7)
    a,b_=pg;t=lambda s,yy,z,c:g.o.append(f'<text x="1" y="{yy}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{z}" fill="{c}">{s}</text>');t(a,-8,5.4 if len(a)<8 else 4.8,'#a8432f');n=len(b_);t(b_,3.4,min(9,27/max(n,1)),'#33282b')
    for i,q in enumerate((9,13,17)):g.P(f'M-11 {q}h{(23,21,13)[i]}',None,'#b39c72',1.1,.7)
    g.e()
def draw(s,sc=3.2):
    g=G();up=s['up']/MPU;sq=s['sq'];hy=s['hy'];tn=max(-1.3,min(1.3,s['turn']))
    for x,y,r,k in s['cr']:g.O(x,y,r*1.3,r,('#d9963f','#a8622a','#f0c06f')[k])
    g.g(f'translate(0 {-up:.2f})');col='#5a4030'
    for (x,y),e in zip(s['f'],(-1,1)):kx=(x+e*8)*.55+3;g.P(f'M{e*8} {-34+hy*.8:.1f}Q{kx:.1f} {-18+hy*.4+y*.5:.1f} {x:.1f} {y-4:.1f}',None,col,6.2);g.O(x+3,y-4,9.4,4.8,col);g.P(f'M{x-5:.1f} {y-1.2:.1f}h17',None,'#e4d9c0',1.4)
    g.g(f'translate(0 {hy:.2f}) rotate({s["rot"]:.2f} 0 -30) translate(0 -24) scale({sq**-.7:.4f} {sq:.4f}) translate(0 24)')
    _arm(g,-37,-63,-37+s['qx'],-63+s['qy'],'#b8742a',.16 if s['qy']>-8 else -.16)()
    g.o.append('<g mask="url(#bt)">');g.g('translate(3.5 2.5)');g.P(BD,'#9a5a24');g.e();g.clip(BD);g.P('M-70 -150H70V0H-70Z',g.lin(-30,-128,24,-28,(0,'#e8ab50'),(.5,'#d9963f'),(1,'#bd7a2c')));g.P('M-34 -108Q-20 -124 4 -124',None,'#f5cf85',7,.75);g.P('M-52 -70Q0 -48 54 -72V-20H-52Z','#a8652a',None,0,.35)
    fx=11*(tn-.1)
    for i,(x,y,a,b,r) in enumerate(DOTS):
        if not(abs(x-fx)<28 and -109<y<-70):g.O(x,y,a,b,('#f6d594','#a8622a','#c9802f')[i%3],.95,r)
    g.P(MEAT,'#fbeed2');g.P('M19 -127q4 4 6 9M28 -111q5 3 9 7',None,'#e3c190',1.6);g.e();g.e()
    pg=max(0.,min(1.15,s['pg']));q=min(1,pg/.4);o=max(0,(pg-.4)/.6)
    if .02<pg<=.4:_page(g,22,-48-34*q,.95,4,s['page'],s.get('mir'))
    B='M-46 -66L-20 -61.5L4 -60L30 -62L51 -67L46 -22L-41 -22Z';g.P(B,g.lin(-46,0,50,0,(0,'#cda873'),(.35,'#e2c28e'),(1,'#bd945e')));g.clip(B);g.P('M-60 -40H60V-31H-60Z','#5f7480');g.O(-22,-50,7,4.6,'#a9783f',.4);g.O(26,-27,9,4,'#a9783f',.35);g.P('M-34 -64L-30 -22M39 -64L35 -22',None,'#a9804c',1.4,.8);g.P('M-46 -66L-20 -61.5L4 -60L30 -62L51 -67',None,'#f3dcb2',3.4);g.e();g.P('M30 -62L51 -67L43 -50Z','#f0d8ab');g.P('M30 -62L43 -50',None,'#a9804c',1.1,.7)
    # 脸
    x0,y0=-1+11*(tn-.1),-92+s['ly']*.3
    for e in(-1,1):
        w=1-.35*max(0,e*tn);g.O(x0+e*23*(1-.10*abs(tn))+s['lx']*.4,y0+11,6*w,4,'#ee7f66',.5);X=x0+e*14.2*(1-.06*abs(tn))+s['lx'];Yy=y0+s['ly'];w=1-.16*max(0,e*tn);eo=s['eo']
        if eo<.22:h=max(0,-eo);g.P(f'M{X-6.2*w:.1f} {Yy+2.4*h:.1f}Q{X:.1f} {Yy-9*h+1.5*(1-h):.1f} {X+6.2*w:.1f} {Yy+2.4*h:.1f}',None,INK,3)
        elif s['es']>1.12:z=s['es']/1.3;g.O(X,Yy,6.2*z*w,9.2*z*min(1,eo),INK);g.O(X,Yy,5*z*w,8*z*min(1,eo),'#fff');g.O(X+.8+s['lx']*.2,Yy+s['ly']*.2,2.6*w,3.5*min(1,eo),INK)
        else:g.O(X,Yy,3.5*s['es']*w,6.8*s['es']*eo,INK)
        a=abs(s['br'])+abs(s['ba'])
        if a>.12:g.P(f'M{X-6:.1f} {Yy-13-4*s["br"]-e*s["ba"]*-3.4*-1:.1f}Q{X:.1f} {Yy-15-5*s["br"]:.1f} {X+6:.1f} {Yy-13-4*s["br"]+e*s["ba"]*-3.4:.1f}',None,INK,2.8,min(1,a*2.5))
    X,Y,mo,sm=x0+s['lx']*1.1,y0+16+s['ly']*.6,max(0,s['mo']),s['sm']
    if mo<.08:g.P(f'M{X-6.5:.1f} {Y-1.6*sm:.1f}Q{X:.1f} {Y+5.4*sm:.1f} {X+6.5:.1f} {Y-1.6*sm:.1f}',None,INK,2.9)
    else:
        w=4.6+2.6*max(0,sm);h=14*mo;g.P(f'M{X-w:.1f} {Y-2:.1f}Q{X:.1f} {Y-2+3*sm-(1-sm)*h*.5:.1f} {X+w:.1f} {Y-2:.1f}Q{X+w*.9:.1f} {Y+h:.1f} {X:.1f} {Y+h:.1f}Q{X-w*.9:.1f} {Y+h:.1f} {X-w:.1f} {Y-2:.1f}Z','#7a3b32');mo>.35 and g.O(X,Y+h*.72,w*.5,h*.2,'#d9705c')
    hx,hyy=38+s['rx'],-62+s['ry']
    if pg>.02: # 右手先伸进袋口，再把书页举起来
        gx,gy=22,-62-20*q;tx,ty=56,-66;hx=hx*(1-min(1,pg*6))+(gx+(tx-gx)*o)*min(1,pg*6);hyy=hyy*(1-min(1,pg*6))+(gy+(ty-gy)*o)*min(1,pg*6)
    h=_arm(g,38,-61,hx,hyy,'#c9802f',.14 if hyy>-70 else -.14*-1)
    if pg>.4:_page(g,22+(76-22)*o,-82-22*o,.95+.75*o,4+3*o,s['page'],s.get('mir'))
    h();g.e();g.e()
    g.d.append(f'<mask id="bt" maskUnits="userSpaceOnUse" x="-200" y="-300" width="400" height="400"><rect x="-200" y="-300" width="400" height="400" fill="#fff"/><path d="{BITE}" fill="#000"/></mask>')
    return svgr.svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(CW*sc)}" height="{round(CH*sc)}" viewBox="0 0 {CW} {CH}"><defs>{"".join(g.d)}</defs><g transform="translate({FX} {FY}) scale({300/185})">{"".join(g.o)}</g></svg>',round(CW*sc),round(CH*sc))
POSE=dict(stand={},point=dict(rx=46,ry=-8,mo=.4,br=.5,turn=.7),scare=dict(es=1.32,mo=.6,sm=0,br=1,rx=34,ry=-38,qx=-34,qy=-36,sq=1.06),think=dict(rx=-22,ry=-9,turn=-.3,lx=2,ly=-3,br=.5,sm=-.3,rot=-4),show=dict(pg=1,mo=.35,turn=.6),happy=dict(eo=-1,mo=.55,rx=30,ry=-40,qx=-30,qy=-40),sad=dict(sm=-.8,br=.7,ly=3,hy=4,rx=14,ry=28,qx=-12,qy=28),angry=dict(ba=1,sm=-.7,rx=2,ry=20,qx=-2,qy=20),peek=dict(turn=1.1,rot=9,es=1.15,sm=0,lx=2))
def st(n,page=('第2271章','马良'),**k):return still(dict(POSE[n]),page,(.25,) if n=='scare' else (),**k)
if __name__=='__main__':
    import sys;from PIL import Image
    I=[]
    for n in('stand','point','scare','think','show','happy','sad','angry'):q=draw(st(n),2.);B=np.ones(q.shape[:2]+(3,),F)*np.array([.93,.945,.95],F);B=q[...,:3]+B*(1-q[...,3:]);I.append(B[560:,160:920])
    Image.fromarray((np.vstack([np.hstack(I[:4]),np.hstack(I[4:])])*255).clip(0,255).astype(np.uint8)).save(sys.argv[1])
