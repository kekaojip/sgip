# 从 film_ep1.py、yin.py 改出旁白版 film_ep1p.py、yinp.py
import re
s=open('film_ep1.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
r('第 1 集：韩立也在排队。','第 1 集：韩立也在排队，旁白版。由 mkp.py 从 film_ep1.py 改来。')
r('from leng import _svgn,_svg,_tface','from leng import _svgn,_svg,_tface\nfrom yunjing import fei,Lu')
r('from ep1t import T0,DUR,I,L','from ep1p import T0,DUR,I,L,at,new2old,old2new,TOTAL as TT_')
r("    i=I[n]; K=","    class Wp: # 镜头里的动作照旧稿秒数写，这里换成旁白说到的那一刻\n        def __init__(s,c): object.__setattr__(s,'c',c)\n        def __getattr__(s,k): return new2old(n,s.c.t) if k=='t' else getattr(s.c,k)\n        def __setattr__(s,k,v): setattr(s.c,k,v)\n    i=I[n]; K=")
r("; last=i==len(L)-1; return tk(i,0,i if last else i+1,1 if last else 0,st,li,K)","; last=i==len(L)-1; d=tk(i,0,i if last else i+1,1 if last else 0,st,li,K); return lambda fn:d(lambda c:fn(Wp(c)))")
s=re.sub(r"T0\['(\w+)'\]\+((?:\.|\d)[\d.]*(?:\+\.13\*i)?)",r"at('\1',\2)",s) # 砸字、抖一下的时刻
# 片头字多留一会儿
r("a=min(1,(2.7-c.t)*5)*min(1,c.t*6+.2)","r=c.T; a=min(1,max(0,1.62-r)*6)*min(1,r*6+.2)")
# 吹牛吹到地板开
r("mouth=tk_(c,.1,1.5,e='grin'),armR=-2.6 if c.t>.5 else -.4","mouth=tk_(c,.25,3.4,e='grin') if not 2.6<c.t<2.95 else 'grin',armR=-2.6+.12*math.sin(c.t*7)*(c.t>1.2) if c.t>.5 else -.4")
# 天命之子四个字等旁白念到再砸
r("(dict(TIAN,mouth=tk_(c,.4,1.5)) if u>.5","(dict(TIAN,mouth=tk_(c,.4,1.0)) if u>.5")
# 出场卡：他念到名字、爱好、跑路，哪一条才弹出来
r("jian=(g+1.42,g+3.0,g+4.1,g+5.05)","jian=(g+1.42,g+3.85,g+4.65,g+5.35)")
# 三年后：先给头上的鸟窝，再拉开看队伍
r("R_(-1.05,.98,.4,1.0,2.9,10.4,1040),R_(-1.0,1.10,1.4,.75,1.9,8.4,1150))","R_(-.75,1.40,3.1,-.20,1.72,6.3,1300),R_(-1.05,.98,.4,1.0,2.9,10.4,1040))")
r("TX(c,960,230,150,'三年后','#ffffff','#7a2d12',.2,min(1,u*5)*min(1,(2.1-u)*5))","TX(c,1480,300,150,'三年后','#ffffff','#7a2d12',.2,min(1,u*5)*min(1,max(0,1.5-u)*5))")
r("T0['yuanli'],'机缘')","T0['yuanli'],'机缘')"); r("[(.35,'机缘 = 天意","[(old2new('yuanli',.35),'机缘 = 天意"); r("(1.25,'腿速","(old2new('yuanli',1.25),'腿速"); r("(2.15,'瓶子","(old2new('yuanli',2.15),'瓶子"); r("(3.5,'∴","(old2new('yuanli',3.5),'∴")
# 揉眼睛那镜慢慢推一点
r("@J('rou','JY',JYL,R_(.55,1.60,2.6,.95,1.52,5.8,1330),foc=4)","@J('rou','JY',JYL,R_(.60,1.60,2.8,.95,1.52,5.8,1360),R_(.60,1.60,2.8,.95,1.52,5.8,1360),4)")
# ---------- 手法卡 ----------
r("hk(c,rear=c.t<.35 or None,flip=c.t>.35) if c.t>.35 else c.M('hanli',1.02,6.75,rear=True,faceExtra=NF,armR=-.9); nk(c,eyes='wide',mouth=tk_(c,.4,1.6,e='o'),armR=-1.6,eR=-.2,armL=.7,eL=.4,brow=.7,lean=-.06)","u=c.t; c.M('hanli',1.02,6.75,rear=True,faceExtra=NF,armR=-.9); nk(c,eyes='half' if u<.95 else 'wide',mouth='flat' if u<.95 else 'o',brow=-.4 if u<.95 else .8,look=(5,0),armR=-.3,lean=.05 if u<.95 else -.04)")
r("def _(c): yw(c); dui(c,1.9,15); u=c.t; hk(c,look=(3,0) if u<.35","def _(c):\n    r=c.T-T0['fei'] # 他说「我叫厉飞雨」：你一脸精细，他三笔画完\n    if 1.62<r<2.98: huafeng.lian(c,'ni','hanli',T0['fei']+1.62); return\n    yw(c); dui(c,1.9,15); u=c.t; hk(c,look=(3,0) if u<.35")
r("**(biao('ni','hou',.6+.4*math.sin(u*20)) if u>2.95 else dict(eyes='wide' if u>.5 else 'half',mouth='o'))","**dict(eyes='wide' if u>.5 else 'half',mouth='o')") if "**(biao('ni','hou',.6+.4*math.sin(u*20)) if u>2.95" in s else None
r("nk(c,-.82-.25*k-.2*k2","u<2.95 and nk(c,-.82-.25*k-.2*k2")
r("    xianhe(c,2.80+","    if u>2.95: tucao(c,'ni',at('he',2.95),x=400,y=600,r=285,kind='hou',left=False,rig=dict(sR=-1.9,eR=-.1,sL=1.3,eL=1.2),say=lambda q:.55+.45*abs(math.sin(q*13)))\n    xianhe(c,2.80+")
r("nk(c,**dict(biao('ni','hou',.7+.3*math.sin(c.t*21))","nk(c,eyes='half',mouth='flat',look=(5,2) if c.t>.2 else (-3,0),tilt=.05,**WN) if c.t<1.38 else nk(c,**dict(biao('ni','hou',.7+.3*math.sin(c.t*21))"); r("jolt(c,T0['hou'],18)","jolt(c,T0['hou']+1.45,16)")
r("hk(c,look=(2,6) if c.t<1.2 else (3,1),mouth=tk_(c,.25,1.2),**SHJ,handR=None)","u=c.t; hk(c,look=(2,6) if u<1.28 else (-2,-3),eyes='open' if u<1.28 else 'half',brow=0 if u<1.28 else -.35,mouth=tk_(c,.25,1.2),**SHJ,handR=None); u>1.36 and (beams(c,.42*min(1,(u-1.36)*5)),shine(c,960,640,330,200,1.4,n=9),dutch(c,6*min(1,(u-1.36)*6),1.12))")
r("    u=c.t; d3(c); k=E_((u-1.75)/.6); ","    u=c.t; k=E_((u-1.75)/.6); rr=c.T-T0['jiao']; k2=E_((rr-2.95)/.35) # 他让，后面整条队伍跟着一起让\n    if rr<2.95: d3(c)\n    else: wu(c,[(-9,1.2,24,15,.42),(9,4.,30,14,.4)]); dui(c,1.9,15,eyes='open',mouth='talk' if rr<3.6 else 'flat',flip=True,handR=None,armR=-1.6*k2,eR=-.2,armL=.2)\n    ")
r("    if u<1.6: a=E_(u/.2)*min(1,(1.6-u)*6); TX(c,960,210,130,'叮咚","    r=c.T-T0['jiao']; r>4.0 and shengguang(c,min(1,(r-4.0)*4),1.77,6.9)\n    if u<1.6: a=E_(u/.2)*min(1,(1.6-u)*6); TX(c,960,210,130,'叮咚")
r("# ================= 五、三年后","""def shengguang(c,a,x,z,y=2.02): # 好人，背后有光，头上有圈
    beams(c,.42*a); X,Y=kit.proj(c.cam,x,y,z); k=c.cam[5]/3.; q=_svgn(420,160,'<ellipse cx="210" cy="80" rx="150" ry="40" fill="none" stroke="#fff6c8" stroke-width="34" opacity=".45"/><ellipse cx="210" cy="80" rx="150" ry="40" fill="none" stroke="#ffd95a" stroke-width="16"/><ellipse cx="210" cy="78" rx="150" ry="40" fill="none" stroke="#fffbe0" stroke-width="5"/>'); c.post(lambda V:ov(V,q,X-210,Y-80+5*math.sin(c.T*4),a)); shine(c,X,Y+190,260,260,0.,n=8)
# ================= 五、三年后""")
r("beams(c,.6*a+.01); a>0 and c.post(","beams(c,.55); 0 and c.post(")
r("fount(c,912,606,1.25,2.2); bw(c); seal(","fount(c,960,540,1.25,2.2); c.T-T0['dian']>1.18 and bw(c); seal(")
r("c.M('dajie',-.42,8.62,y=-.34,rear=True","shenmi(c,1-E_((c.T-T0['gui']-.95)/.30)); c.M('dajie',-.42,8.62,y=-.34,rear=True")
r("@J('gui','GT'","""def shenmi(c,a): # 屏幕先是一片神光，退掉才看见在打牌
    if a<=.01: return
    def f(V):
        q=_svg('shenmi',1920,1080,'<defs><radialGradient id="g" gradientUnits="userSpaceOnUse" cx="1330" cy="500" r="900"><stop offset="0" stop-color="#fff"/><stop offset=".26" stop-color="#fff" stop-opacity=".98"/><stop offset=".45" stop-color="#e6fff4" stop-opacity=".62"/><stop offset="1" stop-color="#bff5dc" stop-opacity="0"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#g)"/>'+''.join(f'<path d="M1330 500L{1330+1700*math.cos(b):.0f} {500+1700*math.sin(b):.0f}L{1330+1700*math.cos(b+.08):.0f} {500+1700*math.sin(b+.08):.0f}Z" fill="#fff" opacity=".22"/>' for b in np.linspace(0,6.28,19)[:-1])); V.out[:]=cv2.convertScaleAbs(V.out,alpha=1-.45*a); ov(V,q,0,0,a)
    c.post(f)
@J('gui','GT'""")
r("beams(c,.35+.45*E_((u-1.)/1.5))","beams(c,.22+.26*E_((u-1.)/1.5))")
# 日月翻年
r("(t['nian']+.42,.34,t['ri2']+.4,t['nian']+.2,","(at('nian',.42),(at('nian',2.46)-at('nian',.42))/6,at('ri2',.4),T0['nian']+.05,") if "(t['nian']+.42,.34,t['ri2']+.4,t['nian']+.2," in s else None
r("(t['nian'],.35,'he')","(t['nian'],.22,'he')")
# 再看一个，没电了；结尾：往下掉 → 滴风油精 → 满电，叫地主
r("@J('jiao','YT3'","""from dianliang import mei,chong
import huafeng
@J('mei','YT3',YT3L,KC3)
def _(c): d3(c); mei(c,c.t)
@J('jiao','YT3'""")
i=s.index("@J('wan','KONG'"); j=s.index("class _Sh:"); s=s[:i]+"""@J('luo','KONG',KGL,R_(0,8.,0,0,10.2,9,900),foc=8)
def _(c): SH[I['diao']]['raw'](_Sh(c))
def sh1(P,O,ink,G,E): # 一只手托着手机，黑屏朝上；另一只手空出来拿瓶子
    P('M-6 -66h44q6 0 6 6v16q0 6 -6 6h-44q-6 0 -6 -6v-16q0 -6 6 -6Z','#1b1e24'); P('M-6 -66h44q6 0 6 6v2h-56v-2q0 -6 6 -6Z','#78818e'); O(44,-50,6.6,7,'#fbf6ea')
DC=R_(-.35,1.36,3.75,.92,1.18,6.75,1420)
@J('di','YT3',YT3L,DC,R_(-.10,1.36,4.25,.93,1.20,6.75,1480),4)
def _(c): # 掏出那瓶风油精
    u=c.t; d3(c); k=E_((u-.12)/.22); hk(c,eyes='open',look=(4,-3) if u>.3 else (2,6),mouth='flat' if u<.9 else 'smile',armR=-.3-1.1*k,eR=-.9*k,armL=.75,eL=-1.05,handR=None,over=sh1); oil(c,PX0,PY0+260*(1-k),.32) if k>.02 else None
@J('chong','YT3',YT3L,KC3)
def _(c): d3(c); chong(c,c.t)
@J('xiao','YT3',YT3L,R_(-.10,1.36,4.25,.93,1.20,6.75,1480),foc=5)
def _(c): # 拉远，整条队伍人手一部
    u=c.t; wu(c,[(-9,1.2,24,15,.42),(9,4.,30,14,.4)]); dui(c,1.9,20,**dict(SHJ,eyes='open',look=(2,6),mouth='flat',handR=None,flip=True)); hk(c,look=(2,6),eyes='happy',mouth='grin',**SHJ,handR=None)
    for t,s,i in HAN: # 一个个喊
        if t<u<t+.62: x,y,z=_z(1.9+i*1.32); X,Y=kit.proj(c.cam,x,y+1.95,z); 60<X<1860 and Y>70 and hanpao(c,s,X,Y,u-t)
    if u>2.98: c.post(lambda V:V.out.__setitem__(slice(None),0))
HAN=((1.20,'叫地主',1),(1.52,'不要',5),(1.80,'管上',7),(2.08,'要不起',9),(2.34,'炸弹',11),(2.62,'叫地主',12))
def hanpao(c,s,X,Y,v): # 头顶冒出来的喊牌
    w=70*len(s)+70; q=_svg('hp'+s,w,130,f'<path d="M34 8H{w-34}Q{w-6} 8 {w-6} 36V68Q{w-6} 94 {w-34} 94H{w/2+22}L{w/2} 124L{w/2-16} 94H34Q6 94 6 68V36Q6 8 34 8Z" fill="#fffaf0" stroke="#7a2d12" stroke-width="7"/>'+T2(w/2,74,62,s,'#c8372a',fam=SFC)); z=1+.4*math.exp(-v*14)*math.cos(v*22); im=cv2.resize(cv2.warpAffine(q,np.float32([[z,0,w/2-z*w/2],[0,z,124-z*124]]),(w,130)),None,fx=1.4,fy=1.4); c.post(lambda V:ov(V,im,X-w*.7,Y-174,min(1,(.62-v)*9)))
PX0,PY0=664,640
"""+s[j:]
r("return lambda fn:d(lambda c:fn(Wp(c)))","\n    def dec(fn): d(lambda c:fn(Wp(c))); SH[-1]['raw']=fn; return fn\n    return dec")
r("if __name__=='__main__':\n    t=T0;","from jingp import CAM\nfor q in SH:\n    n=L[q['b']][0]\n    if n in CAM: lu,mo=CAM[n]; q.update(lu=lu if callable(lu) else Lu(lu),mo=mo)\nif __name__=='__main__':\n    t=T0;")
open('film_ep1p.py','w').write(s)
print(re.findall(r"T0\['\w+'\][^,)]{0,12}",s)); print(re.findall(r"install\(.*",s))
y=open('yin.py').read()
y=y.replace('from ep1t import T0,DUR,L,TOTAL','from ep1p import T0,DUR,L,TOTAL,at,new2old').replace("a=lambda n,u=0.: T0[n]+u","a=at")
i=y.index('# ================= 说话的声音'); j=y.index('# ================= 音效 ='); y=y[:i]+y[j:]
y=y.replace("S=48000;","S=48000; ONLY=1;",1)
open('yinp.py','w').write(y)
