# 从 film_ep1.py、yin.py 改出旁白版 film_ep1p.py、yinp.py
import re
s=open('film_ep1.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
r('第 1 集：韩立也在排队。','第 1 集：韩立也在排队，旁白版。由 mkp.py 从 film_ep1.py 改来。')
r('from ep1t import T0,DUR,I,L','from ep1p import T0,DUR,I,L,at,new2old,old2new,TOTAL as TT_')
r("    i=I[n]; K=","    class Wp: # 镜头里的动作照旧稿秒数写，这里换成旁白说到的那一刻\n        def __init__(s,c): object.__setattr__(s,'c',c)\n        def __getattr__(s,k): return new2old(n,s.c.t) if k=='t' else getattr(s.c,k)\n        def __setattr__(s,k,v): setattr(s.c,k,v)\n    i=I[n]; K=")
r("; last=i==len(L)-1; return tk(i,0,i if last else i+1,1 if last else 0,st,li,K)","; last=i==len(L)-1; d=tk(i,0,i if last else i+1,1 if last else 0,st,li,K); return lambda fn:d(lambda c:fn(Wp(c)))")
s=re.sub(r"T0\['(\w+)'\]\+((?:\.|\d)[\d.]*(?:\+\.13\*i)?)",r"at('\1',\2)",s) # 砸字、抖一下的时刻
# 片头字多留一会儿
r("a=min(1,(2.7-c.t)*5)*min(1,c.t*6+.2)","a=min(1,(3.75-c.t)*5)*min(1,c.t*6+.2)")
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
# 日月翻年
r("(t['nian']+.42,.34,t['ri2']+.4,t['nian']+.2,","(at('nian',.42),(at('nian',2.46)-at('nian',.42))/6,at('ri2',.4),T0['nian']+.05,") if "(t['nian']+.42,.34,t['ri2']+.4,t['nian']+.2," in s else None
r("(t['nian'],.35,'he')","(t['nian'],.22,'he')")
# 再看一个，没电了；结尾：往下掉 → 滴风油精 → 满电，叫地主
r("@J('jiao','YT3'","""from dianliang import mei,chong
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
@J('xiao','YT3',YT3L,R_(-.10,1.36,4.25,.93,1.20,6.75,1480),R_(.05,1.36,4.55,.93,1.22,6.75,1500),4)
def _(c): u=c.t; d3(c); hk(c,look=(2,6),eyes='happy',mouth='grin',**SHJ,handR=None); c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(V.out,alpha=1-E_((u-1.35)/.45)))) if u>1.35 else None
PX0,PY0=664,640
"""+s[j:]
r("return lambda fn:d(lambda c:fn(Wp(c)))","\n    def dec(fn): d(lambda c:fn(Wp(c))); SH[-1]['raw']=fn; return fn\n    return dec")
open('film_ep1p.py','w').write(s)
print(re.findall(r"T0\['\w+'\][^,)]{0,12}",s)); print(re.findall(r"install\(.*",s))
y=open('yin.py').read()
y=y.replace('from ep1t import T0,DUR,L,TOTAL','from ep1p import T0,DUR,L,TOTAL,at,new2old').replace("a=lambda n,u=0.: T0[n]+u","a=at")
i=y.index('# ================= 说话的声音'); j=y.index('# ================= 音效 ='); y=y[:i]+y[j:]
y=y.replace("S=48000;","S=48000; ONLY=1;",1)
open('yinp.py','w').write(y)
