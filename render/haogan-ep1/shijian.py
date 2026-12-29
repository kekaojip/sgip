# 按真实录音排时间：写 beats.json story.json shijian.hpp shijian.json
import subprocess,numpy as np,re,json
T=[l for l in open('pangbai.txt').read().split('\n') if l.strip()]
GAP={3:1.0,4:.35,7:.35,9:.3,11:.35,13:.7,14:.75,15:.45,17:.1,20:.35,22:.5,24:.3,26:.6,27:.3,29:.6,31:.4,33:.8,36:.3,39:.3,42:.5,43:.3,44:.3,45:.4,46:.45,47:.45,49:.3,51:.3,53:.7,57:.4,59:.35,61:.6,63:.7,64:.5,65:2.0}
YA={18:1.3,54:1.5,56:1.7}
def vad(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);e=np.sqrt(np.convolve(x**2,np.ones(320)/320,'same'));w=np.where(e>.012)[0];a,b=w[0]/16000,w[-1]/16000
    if f.endswith('063_1.wav'): b=.62
    q=e<.014;P=[];s=None
    for k in range(int(a*16000),int(b*16000),80):
        if q[k]: s=k if s is None else s
        else:
            if s is not None and k-s>16000*.07: P.append((s/16000,k/16000))
            s=None
    return max(0,a-.03),b+.04,P
t=.35;v=0;L=[];C=[];V=[]
n=lambda s:len(re.sub(r'[\W_]','',s))
for k,l in enumerate(T):
    if l.startswith('【'): L.append(dict(a=t,b=t+YA[k],p=[t]));t+=YA[k]+.1;continue
    v+=1;f=f'vo/{v:03d}_1.wav';a,b,P=vad(f);pc=[x for x in re.split(r'(?<=[，。？！])',l.strip('“”')) if n(x)]
    N=n(l);c=0;cut=[a]
    for x in pc[:-1]:
        c+=n(x);g=a+(b-a)*c/N;near=[q for q in P if abs((q[0]+q[1])/2-g)<.6];q=max(near,key=lambda q:(q[1]-q[0])-.25*abs((q[0]+q[1])/2-g),default=(g,g));cut.append((q[0]*.3+q[1]*.7));
    cut=sorted(cut);d=t-a;L.append(dict(a=t,b=t+b-a,p=[c+d for c in cut]));V.append((f,round(d+a,3),round(a,3),round(b,3)))
    E=cut[1:]+[b]
    i=0
    while i<len(pc): # 太短的小句并到一行
        j=i
        while j+1<len(pc) and n(''.join(pc[i:j+2]))<=13: j+=1
        C.append([round(cut[i]+d,2),round(E[j]+d-(.03 if j+1<len(pc) else 0),2),re.sub(r'[，。]$','',''.join(pc[i:j+1])).replace('，',' ')]);i=j+1
    t+=b-a+GAP.get(k,.24)
END=t
# 镜头从哪句（第几小句）开始
JT=[(0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(8,0),(10,0),(11,0),(11,1),(11,2),(12,0),(13,0),(14,0),(15,0),(16,0),(19,0),(21,0),(23,0),(24,0),(24,1),(25,0),(26,0),(27,0),(28,0),(29,0),(30,0),(32,0),(33,0),(34,0),(37,0),(38,0),(38,2),(39,0),(40,0),(43,0),(44,0),(45,0),(46,0),(47,0),(48,0),(50,0),(52,0),(53,0),(54,0),(57,0),(58,0),(60,0),(62,0),(64,0),(65,0)]
S=[0.]+[round((L[k]['p'][i]-.10)*25)/25 for k,i in JT[1:]]+[round(END*25)/25]
json.dump({'shots':[{'end':S[i+1],'line':T[JT[i][0]][:10]} for i in range(len(JT))]},open('beats.json','w'),ensure_ascii=False)
json.dump({'cues':C},open('story.json','w'),ensure_ascii=False);json.dump({'S':S,'L':L,'V':V,'T':T},open('shijian.json','w'),ensure_ascii=False)
q=lambda A:','.join(f'{x:.3f}' for x in A)
open('shijian.hpp','w').write('#pragma once\n// shijian.py 写的，别手改。S_ 镜头起点，La_ Lb_ 每句起止，Lp_ 每句第几小句\n'+f'const double S_[]={{{q(S)}}},La_[]={{{q([l["a"] for l in L])}}},Lb_[]={{{q([l["b"] for l in L])}}},Lp_[][6]={{'+','.join('{'+q((l['p']+[l['b']]*6)[:6])+'}' for l in L)+'};\n')
print(len(JT),'镜',f'{END:.1f} 秒')
for i,(k,p) in enumerate(JT): print(i,f'{S[i]:.2f}',f'{S[i+1]-S[i]:.2f}',T[k][:16],p)
