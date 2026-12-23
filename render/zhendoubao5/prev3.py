import sys, film3 as f, yt
S,_=f.make(); a=sys.argv[2:]; L=[]
for q in a:
    n,*r=q.split(':'); i=f.NAMES[n]; L.append((i, float(r[0]) if r else S[i].dur*.55))
yt.still(S,L,sys.argv[1],3,640)
