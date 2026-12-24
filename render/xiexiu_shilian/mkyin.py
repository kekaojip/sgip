# 从 yin.py 改出旁白版音效 yinp.py：去掉原来的音乐和泡泡说话声（音乐用他录音里的），加运镜的风声、没电、满电
import re
y=open('yin.py').read()
y=y.replace('from ep1t import T0,DUR,L,TOTAL','from ep1p import T0,DUR,L,TOTAL,at,new2old').replace("a=lambda n,u=0.: T0[n]+u","a=at")
i=y.index('# ================= 说话的声音'); j=y.index('# ================= 音效 ='); y=y[:i]+y[j:]
i=y.index('# ================= 音乐 ='); j=y.index('# ================= 环境 ='); y=y[:i]+"k=a('ka')\n"+y[j:]
y=re.sub(r"\nwhoosh\(a\('wan'\)-\.1.*","",y)
y=y.replace("room(a('dian'),a('wan'))","room(a('huan'),a('luo'))")
y=y.replace("(1.42,1.54,3.0,4.1,5.05)","(1.42,1.54,3.85,4.65,5.35)").replace("k+6.56","k+6.36").replace("k+6.5,","k+6.3,").replace("k+6.45","k+6.25")
y=y.replace("put(ld('punch_heavy_2'),a('hou'),.5)","put(ld('punch_heavy_2'),T0['hou']+1.42,.5)").replace("dong(a('hou'),.9)","dong(T0['hou']+1.42,.8)")
new='''# 运镜的风声：猛冲才有，停住就没
R=lambda n,u:T0[n]+u
whoosh(R('ting',.55),1.35,.40,30); whoosh(R('kua',2.42),.45,.22,16); whoosh(R('tian',.1),2.4,.16,40); whoosh(R('ren',.06),.55,.42,12); whoosh(R('dui',.15),1.9,.30,34); put(ld('step_stone_3'),R('shi',.1),.15)
slide(R('shi',.95),1.05,240,90,.16); dong(R('shi',1.95),.45); put(np.sin(2*np.pi*np.array([1046])[0]*tt(.5))*np.exp(-tt(.5)*9),R('fei',1.62),.10); dong(R('fei',1.62),.45)
[whoosh(R(n,q),.26,.42,9,p) for n,q,p in (('huzi',0.,.3),('he',.0,.4),('he',.64,-.3),('he',1.74,.2),('he',2.46,-.4),('hou',.30,.4),('hou',1.30,-.4))]
whoosh(R('sannian',.85),.9,.22,24); put(ld('step_stone_2',1.6),R('sannian',.2),.12); [put(np.sin(2*np.pi*np.cumsum(np.interp(tt(.09),[0,.09],[3100,3900]))/S)*np.sin(np.pi*tt(.09)/.09),R('sannian',q),.09) for q in (.28,.42,.66)] # 小鸡叽叽
u=1.35; [put(bell(f,1.2),R('jian',1.38+.05*i),.10) for i,f in enumerate((1046,1318,1568,2093,2637))]; whoosh(R('jian',1.26),.28,.35,9)
whoosh(R('zaikan',2.25),.7,.24,24); [put(ld('cloth_%d'%(1+i%4)),R('jiao',2.95+.05*i),.22,(i-3)*.2) for i in range(7)]; whoosh(R('jiao',2.93),.3,.22,9)
put(choir([349.2,440,523.3,698.5],1.7),R('jiao',4.05),.17); [put(bell(f,1.2),R('jiao',4.1+.07*i),.07) for i,f in enumerate((1396,1760,2093))]
whoosh(R('tai',.1),1.4,.22,34); whoosh(R('biao',.05),1.0,.42,14); whoosh(R('dian',.03),1.1,.36,22)
put(choir([293.7,370,440,587.3],1.05),R('gui',.05),.16); slide(R('gui',.98),.28,1400,260,.10); [put(sq(f,.09),R('gui',1.22+.08*i),.05) for i,f in enumerate((784,988,1175,1568))]
# 没电、滴一滴、满电
[put(sq(880,.09),a('mei',.06+.20*i),.10) for i in range(3)]; slide(a('mei',.95),.42,1100,160,.16); put(ld('latch_1'),a('mei',.95),.4); [put(sq(330,.07),a('mei',1.32+.5*i),.05) for i in range(2)]
whoosh(a('luo')-.1,1.3,.34,40); put(ld('cloth_1'),a('di',.10),.35); put(ld('bowl_1'),a('di',.34),.35); put(bell(2093,.9),a('di',.36),.10)
c=T0['chong']; whoosh(c+.02,.35,.22); u=tt(.16); put(np.sin(2*np.pi*np.cumsum(900+1500*(u/.16)**2)/S)*np.sin(np.pi*u/.16),c+.60,.30); put(ld('drink_1'),c+.62,.15)
u=tt(1.0); put(np.sin(2*np.pi*np.cumsum(260*(4.2)**(u/1.0))/S)*env(u,1.,.05,.03)*(.7+.3*np.sign(np.sin(2*np.pi*18*u))),c+.74,.13); [tick(c+.74+.08*i,.05,1200+130*i) for i in range(12)]
[put(bell(f,1.4),c+1.69+.05*i,.13,.2) for i,f in enumerate((1046,1318,1568,2093))]; whoosh(c+1.98,.3,.3,8)
x=T0['xiao']; whoosh(x+.48,2.4,.26,34); FX[int((x+2.99)*S):]*=0; put(ld('latch_1'),x+2.98,.7)
'''
mix='''M=rev(FX); M[int((x+3.25)*S):]*=0; M*=f[:,None]; M=np.tanh(M*1.1)/1.1; M=M/max(1.,np.abs(M).max()/.95)
'''
k=y.index("# ================= 合 ="); i=y.index("M=rev(MU,.35)"); j=y.index("w=wave.open")
y=y[:k]+new+y[k:i]+mix+y[j:]
open('yinp.py','w').write(y)
