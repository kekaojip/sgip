import film2,yt,sys
S,O=film2.make()
P=[(int(q.split(':')[0]),float(q.split(':')[1]) if ':' in q else S[int(q)].dur*.62) for q in sys.argv[2:]]
yt.still(S,P,sys.argv[1],3,640)
