# 把整片切成若干段分给 20 台机器：先按镜头估要多久，太长的镜头从中间切开，再长短搭配。写 duan.json
import pian as f,kit,math,json,sys
K=int(sys.argv[1]) if len(sys.argv)>1 else 20
C=dict(BI=30,BING=260,CITY=50,DIAN=190,GUAN=100,KENG=45,LUO=85,MAPT=40,MISHI=80,PK=77,SHU=125,YUN=33,ZHEN=50,ZIQI=120) # 一张底图多少秒，马良那次实测倒推的；新场景按 100 估
def kn(s):
    n=s['t1']-s['t0'];c=[kit.track(s,s['t0']+n*i/40)[0] for i in range(41)];p=sum(math.dist(a[:3],b[:3])+2.2*math.dist(a[3:5],b[3:5])+abs(a[5]-b[5])/900 for a,b in zip(c,c[1:]));return max(1,math.ceil(p/.42))+1
J=[]
for s in f.SH:
    a,b=round(s['t0']*25),round(s['t1']*25);J.append([a,b,kn(s)*C.get(s['set'],100)+(b-a)*4.])
tot=sum(j[2] for j in J);cap=tot/(2*K)*1.15;P=[]
for a,b,w in J: # 太贵的镜头切开
    k=min(max(1,math.ceil(w/cap)),max(1,(b-a)//25));P+=[[a+(b-a)*i//k,a+(b-a)*(i+1)//k,w/k] for i in range(k)]
B=[[0.,[]] for _ in range(2*K)] # 每台两个进程，共 2K 条线
for p in sorted(P,key=lambda p:-p[2]):m=min(B,key=lambda b:b[0]);m[0]+=p[2]+15;m[1].append(p[:2])
B.sort(key=lambda b:-b[0]);M=[[sorted(B[i][1]),sorted(B[2*K-1-i][1])] for i in range(K)]
al=sorted(q for m in M for l in m for q in l);assert al[0][0]==0 and al[-1][1]==round(f.TOTAL*25) and all(x[1]==y[0] for x,y in zip(al,al[1:]))
json.dump(dict(总帧=al[-1][1],台=M),open('duan.json','w'));print(f'{len(al)} 段，{K} 台，最长一条约 {B[0][0]/60:.0f} 分钟')
