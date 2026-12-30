# 脚在地上滑多少、离地多少、头左右晃多少。python3 liangjiao.py 姿势.txt 路线.json [角色…]
import sys,json,math,numpy as np
P={};G={}
for l in open(sys.argv[1]): w=l.split();P[(w[0],int(w[1]))]=list(map(float,w[2:]))
for r in json.load(open(sys.argv[2])): G[(r[1],r[0])]=r
def proj(c,x,y,z):
    X,Y,Z,yw,pt,f=c;dx,dy,dz=x-X,y-Y,z-Z;a=dx*math.cos(yw)-dz*math.sin(yw);q=dx*math.sin(yw)+dz*math.cos(yw);u=dy*math.cos(pt)-q*math.sin(pt);d=q*math.cos(pt)+dy*math.sin(pt);return np.array([960+f*a/d,540-f*u/d]),f/d
def one(n,f):
    p,g=P[(n,f)],G[(n,f)];fl,fr=p[0:3],p[3:6];px,side,lean,pel,yaw,tl,gao=p[6:13];x,z,s,y,el,x0,z0,s0,yy=g[2:11];cam=g[11:17];c,q=math.cos(math.radians(yaw)),math.sin(math.radians(yaw))
    def pt(v): # 模型里一点 → 现在画面上的位置, 真放在地面上该在的位置, 世界坐标
        X,Y=(v[0]*c-v[1]*q)*gao,(v[0]*q+v[1]*c)*gao;Z=v[2]*gao;up=Z*math.cos(el)+Y*math.sin(el);a,_=proj(cam,x+X*s,y+(up+.98*0)*s,z);b,k=proj(cam,x0+X*s0,Z*s0+yy,z0+Y*s0);return a,b,(x0+X*s0,z0+Y*s0),k
    h=(px+tl*math.radians(side),-tl*math.radians(lean),pel+tl+.22);return pt(fl),pt(fr),pt(h),p,g
if __name__=='__main__':
    N=sys.argv[3:] or sorted({k[0] for k in P if P[k][16]>.05})
    print('角色        帧  滑步(cm/步) 画面里脚比地面多漂(像素/帧) 离地(像素) 头左右晃(头宽%) 头上下(头宽%) 身侧倾±度')
    for n in N:
        F=[f for (m,f) in P if m==n and (m,f) in G and P[(m,f)][16]>.3];F.sort()
        if len(F)<8: continue
        R=[one(n,f) for f in F];sl=[];dr=[];fl=[]
        for k in (0,1):
            z=np.array([r[3][2+3*k] for r in R]);yy_=np.array([r[3][1+3*k] for r in R]);st=(np.gradient(yy_)>.002)&(z<.03);w=np.array([r[k][2] for r in R]);a=np.array([r[k][0] for r in R]);b=np.array([r[k][1] for r in R]);i=0
            while i<len(F):
                if not st[i]: i+=1;continue
                j=i
                while j+1<len(F) and st[j+1] and F[j+1]==F[j]+1: j+=1
                if j-i>=4:
                    sl.append(np.linalg.norm(w[j]-w[i])*100)
                    for m in range(i,j): # 地上同一个点，下一帧该在哪
                        g0=G[(n,F[m])];g1=G[(n,F[m+1])];W=(w[m][0],w[m][1]);e0,_=proj(g0[11:17],W[0],0,W[1]);e1,_=proj(g1[11:17],W[0],0,W[1]);dr.append(np.linalg.norm((a[m+1]-a[m])-(e1-e0)))
                    fl+=list((b[i:j+1]-a[i:j+1])[:,1])
                i=j+1
        H=np.array([r[2][0] for r in R]);k=np.array([r[2][3] for r in R]);root=np.array([proj(r[4][11:17],r[4][2],r[4][5]+1.,r[4][3])[0] for r in R]);d=(H-root);W=k*.50*np.array([r[4][9] for r in R]) # 头宽约 .5
        x=d[:,0]/W;yv=d[:,1]/W;t=np.arange(len(x));x=x-np.polyval(np.polyfit(t,x,2),t);yv=yv-np.polyval(np.polyfit(t,yv,2),t);sd=[r[3][7] for r in R]
        print(f'{n:10s} {len(F):4d}  {np.mean(sl) if sl else 0:6.1f}  {np.mean(dr) if dr else 0:12.2f}  {np.mean(fl) if fl else 0:14.1f} {np.ptp(x)*100:14.0f} {np.ptp(yv)*100:12.0f} {np.ptp(sd)/2:12.1f}')
