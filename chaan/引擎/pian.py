# -*- coding: utf-8 -*-
"""一条查案片。python3 pian.py n | at 图 秒… | grid 图 起 止 隔 | mid 图 起镜 止镜 | pick 目录 第几个 隔几个 | one 图 秒 | seg 起帧 止帧 前缀。镜头在同目录 fenjing.py，时间跟 sp.json、beats.json 走"""
from qishou import *
import qishou
PIAN=json.load(open('pian.json'))
for _q in vars(qishou):
    if _q[0]=='_' and _q[1:2]!='_':globals()[_q]=getattr(qishou,_q)
if os.path.exists('renwu.py'):exec(compile(open('renwu.py').read(),'renwu.py','exec'),globals()) # 这条片子自己的人物和场景
exec(compile(open('fenjing.py').read(),'fenjing.py','exec'),globals())
# ---------- 收尾 ----------
lib6.hudof=lambda t:'';lib6.POPS=[];lib6.CUES=[];TJN=dict()
kit.SH.sort(key=lambda s:s['t0']);bad=[(IDS[a['b']],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6];assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6 and SH[0]['t0']==0,(bad,SH[-1]['t1'],TOTAL)
frame=lib6.frame;jolt=lambda *a,**k:None;kit3.install(lib6,sys.modules[__name__])
import film_things
things_=film_things.things
real.install(sys.modules[__name__])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='n':print(len(SH),TOTAL/len(SH),[(IDS[s['b']],round(s['t0'],1),round(s['t1']-s['t0'],1)) for s in SH])
    if a in('grid','at'):
        I=[];ts=[float(x) for x in sys.argv[3:]] if a=='at' else list(np.arange(*map(float,sys.argv[3:6])))
        for t in ts:q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(q,f"{t:.1f}",(560,30),0,.7,(0,0,255),2);I.append(q)
        while len(I)%3:I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,86])
    if a=='mid':
        I=[];s0,s1=int(sys.argv[3]),int(sys.argv[4])
        for s in SH[s0:s1]:
            for u in (.3,.85):
                t=s['t0']+(s['t1']-s['t0'])*u;q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(q,f"{IDS[s['b']]} {t:.1f}",(500,30),0,.7,(0,0,255),2);I.append(q)
        while len(I)%4:I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+4]) for k in range(0,len(I),4)]),[1,88])
    if a=='pick': # 每个镜头存一张静帧
        for i in range(int(sys.argv[3]),len(SH),int(sys.argv[4])):
            s=SH[i];u=PIAN.get('总览取点',{}).get(IDS[s['b']],.7);cv2.imwrite(f'{sys.argv[2]}/{i:02d}.jpg',frame(min(s['t0']+(s['t1']-s['t0'])*u,TOTAL-.65)),[1,90]);print(i,flush=True)
    if a=='one':cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,93])
    if a=='seg':
        n0,n1=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p {sys.argv[4]}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(n0,n1):p.stdin.write(frame(i/25).tobytes())
        p.stdin.close();assert p.wait()==0
    if a=='cover': # cover 出图 h|v：摆法写在 fengmian.py
        v=sys.argv[3]=='v';exec(compile(open('fengmian.py').read(),'fengmian.py','exec'),globals());s=SH[0]
        s.update(set=CHANG,li=li(GUANG),fn=fn,cams=[(0,C_,5.6)]*2,A=C_);cv2.imwrite(sys.argv[2],frame(s['t0']+1.6))
