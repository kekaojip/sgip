# 走路。d 是走过的米数，wk 是 0 站着到 1 走起来。四个关键姿势：落脚(前腿直,手摆到头) → 下沉(最低) → 经过(支撑腿直) → 上(最高)
import math
STEP=.37   # 一步多长；速度 .70~.85 米每秒，一秒两步出头
def foot(u,wk,step=STEP,lift=.040):
    """一只脚，u 是 0~1：0 脚跟着地，0~.56 踩着不动往后退，之后往前摆。返回 (高,前后,俯)"""
    st=.56;a=step*wk;z0=a*st;s2=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,x)))
    if u<st:return 0.,z0-2*a*u,wk*(-20*(1-s2(u/.09))+34*s2((u-.34)/(st-.34)))
    h=(u-st)/(1-st);e=h*h*(3-2*h);z=-z0+2*z0*(e*.75+h*.25)
    return lift*wk*math.sin(math.pi*h)**1.1,z,wk*(34*(1-s2(h/.55))-20*s2((h-.55)/.45)+10*math.sin(math.pi*h))
def walk(d,wk,swing=30.,bounce=1.,step=STEP):
    """返回整套姿势，动作里再往上加别的"""
    u=(d/(2*step))%1;fR=foot(u,wk,step);fL=foot((u+.5)%1,wk,step);p=2*math.pi*u;c=math.cos(p);q=p-.35;ca=math.cos(q);w=wk
    bob=-math.cos(2*(p-.30))                      # 刚落脚最低，快到下一步前最高
    o=dict(footR=(-.022*w,fR[0],fR[1],fR[2]),footL=(.022*w*-1,fL[0],fL[1],fL[2]),
        hipy=(-.030+.013*bob*bounce)*w,hipx=.016*math.sin(p)*w,hipz=.006*math.sin(2*p)*w,
        hipyaw=-8*c*w,hiproll=3.2*math.sin(p-.2)*w,hiplean=2.*w,   # 哪条腿在前，哪边胯往前；悬空那边往下掉
        twist=(8+9)*ca*w,side=-2.6*math.sin(p-.2)*w,lean=(5.5+1.3*math.cos(2*(p-.75)))*w,   # 肩跟胯反着转
        headyaw=-9*ca*w,headup=(3.+1.6*math.cos(2*(p-1.0)))*w,tilt=-1.*math.sin(p-.5)*w,
        pony=(6*math.sin(p-1.2)*w,(4+9*math.sin(2*(p-1.1)))*w))
    for k,s in(('armR',-1),('armL',1)):           # 手跟对面的腿一起往前，小臂慢半拍
        f=s*ca;g=s*math.cos(q-.45);o[k]=(4+(-6+swing*f)*w,14-4*w,14+(8+16*max(0,g)+4*g)*w,8*max(0,f)*w)
    return o
