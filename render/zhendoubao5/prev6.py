import sys, film6 as f, yt
S,_=f.make(); a=sys.argv[2:]; L=[]; I=list(f.NAMES)
if a and a[0].startswith('@'): u,v=map(int,a[0][1:].split('-')); a=[n for n in I[u:v]]
for q in a:
    n,*r=q.split(':'); i=f.NAMES[n]; L.append((i, float(r[0]) if r else S[i].dur*.6))
print(len(I), round(sum(s.dur for s in S),2), I if len(sys.argv)<3 else ''); yt.still(S,L,sys.argv[1],4,480)
