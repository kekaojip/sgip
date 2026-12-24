import sys,math; sys.argv=['x','none']
import film_yj; from leng import kit
tot=0
for i,s in enumerate(sorted(kit.SH,key=lambda s:s['t0'])):
    sec=s['t1']-s['t0'];C=[s['lu'](sec*i/40) for i in range(41)];p=sum(math.dist(a[:3],b[:3])+2.2*math.dist(a[3:5],b[3:5])+abs(a[5]-b[5])/900 for a,b in zip(C,C[1:])); n=max(1,math.ceil(p/.42)); tot+=n; print(i,round(s['t0'],2),round(sec,2),'底图',n)
print(tot)
