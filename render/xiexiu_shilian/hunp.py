# -*- coding: utf-8 -*-
"""旁白版混音：python3 hunp.py 录音.wav 音效.wav 斗地主.wav 输出.wav。录音按 ep1p.CUTS 剪开，音效给人声让路，斗地主的喊牌放在他换气的空里"""
import sys,os,numpy as np,wave
FILM=os.environ.get("FILM") # FILM=1：录音已经由 baiyin.py 摆成片子时间，不再剪开
from ep1p import *
S=48000
def rd(f):
    w=wave.open(f); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(np.float64)/32768; assert w.getframerate()==S; return x if x.shape[1]==2 else np.repeat(x,2,1)
V,F,D=rd(sys.argv[1]),rd(sys.argv[2]),rd(sys.argv[3]); N=int(TOTAL*S)
def fit(x): return x[:N] if len(x)>=N else np.vstack([x,np.zeros((N-len(x),2))])
F=fit(F); O=np.zeros((N,2)); P=[0.]+[c for c,_ in CUTS]+[len(V)/S]
if FILM: O=fit(V)
for i,(a,b) in enumerate([] if FILM else zip(P,P[1:])):
    x=V[int(a*S):int(b*S)].copy(); t=int(film(a+1e-6)*S); m=int(.14*S); n=int(.03*S)
    if i<len(P)-2: x[-m:]*=np.linspace(1,0,m)[:,None]
    else: m=int(.12*S); x[-m:]*=np.linspace(1,0,m)[:,None]
    if i: x[:n]*=np.linspace(0,1,n)[:,None]
    x=x[:max(0,N-t)]; O[t:t+len(x)]+=x
O*=10**(float(os.environ.get('DB','9.5'))/20)
def env(x,up=.01,dn=.25):
    h=480; e=np.sqrt((x[:len(x)//h*h].mean(1).reshape(-1,h)**2).mean(1)); o=np.zeros_like(e); y=0
    for i,v in enumerate(e): k=(.01/up if v>y else .01/dn); y+=(v-y)*min(1,k); o[i]=y
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o)
duck=1-.55*np.clip((env(O)-.03)/.09,0,1); G=F*duck[:,None]*10**(-1/20)
C=dict(qu=(.32,2.25),buyao=(2.86,3.62),zha=(5.92,7.45),guan=(9.05,9.85),yaobuqi=(12.33,13.25),jiao=(15.03,15.85)); K=np.zeros((N,2))
def kou(n,t,g,p=0.): # 喊牌
    a,b=C[n]; x=D[int(a*S):int(b*S)].copy(); x/=np.abs(x).max(); m=int(.05*S); x[-m:]*=np.linspace(1,0,m)[:,None]; i=int(t*S); x=x[:N-i]; K[i:i+len(x)]+=x*g*np.array([1-max(0,p),1+min(0,p)]); print(n,round(t,2))
if FILM: [kou(*q) for q in (('qu',57.80,.30),('zha',62.52,.55),('yaobuqi',64.22,.55),('guan',82.50,.55),('zha',film(109.97),.45))]
else: [kou('qu',film(57.80),.30), kou('zha',film(62.52),.55), kou('yaobuqi',film(64.50),.55), kou('guan',film(67.84),.55), kou('buyao',film(68.94),.55), kou('zha',film(109.97),.45)]
kou('jiao',T0['chong']+2.24,.85)
for t,n,g,p in ((1.20,'jiao',.50,.3),(1.52,'buyao',.50,-.2),(1.80,'guan',.48,.35),(2.08,'yaobuqi',.46,-.35),(2.34,'zha',.50,.2),(2.62,'jiao',.60,0.)): kou(n,T0['xiao']+t,g,p)
K[int((T0['xiao']+2.98)*S):]*=0
M=O+G+K*(1-.35*np.clip((env(O)-.03)/.09,0,1))[:,None]
M=np.tanh(M*.98)/.98; e=int(.35*S); M[-e:]*=np.linspace(1,0,e)[:,None]
w=wave.open(sys.argv[4],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(M,-.98,.98)*32767).astype(np.int16).tobytes()); w.close()
