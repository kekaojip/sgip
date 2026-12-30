import json,re,wave,numpy as np
S=json.load(open('x/hsr/som/subs.json'))
def silen(L):
    w=wave.open('x/hsr/som/voz_%s.wav'%L);r=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;n=r//100;e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));return e<.012
def corta(L,s):
    if L=='zh':
        P=[p for p in re.split('(?<=[，。？！])',s) if p]; o=[];fim=''
        for p in P:
            c=re.sub('[，。！]$','',p)
            if o and len(o[-1])+len(c)<=9 and fim=="，": o[-1]+=' '+c   # 太短的并在一起
            else:o.append(c)
            fim=p[-1]
        return o
    import math
    F=re.findall(r'.+?[.?!]+"?(?= |$)',s) or [s];F=[x.strip() for x in F];o=[]
    for x in F:
        n=math.ceil(len(x)/42)
        while n>1:
            alvo=len(x)/n;E=[m.start() for m in re.finditer(' ',x)]
            k=min(E,key=lambda e:abs(e-alvo)-(9 if x[e-1]==',' or x[e-2:e]==',"' else 0));o.append(x[:k]);x=x[k+1:];n-=1
        if o and len(x)<16 and len(o[-1])+len(x)<34: o[-1]+=' '+x
        else:o.append(x)
    return o
f=lambda t:'%d:%02d:%05.2f'%(t//3600,t%3600//60,t%60)
for L in('zh','en'):
    q=silen(L);ev=[]
    for k,(a,b,i,s) in enumerate(S[L]):
        P=corta(L,s);ln=[len(re.sub(r'[^\w]','',p))+.6 for p in P];tot=sum(ln);t=[a];c=0
        for x in ln[:-1]:
            c+=x;y=a+(b-a)*c/tot;best=y
            z=[m for m in range(int((y-.45)*100),int((y+.45)*100)) if 0<=m<len(q) and q[m]]
            if z:
                m=min(z,key=lambda m:abs(m/100-y));e=m
                while e+1<len(q) and q[e+1]:e+=1
                best=e/100-.02
            t.append(max(best,t[-1]+.25))
        t.append(b+.12)
        for j,p in enumerate(P): ev.append((t[j],t[j+1],p))
    sz=100 if L=='zh' else 92; fn='Noto Sans CJK SC' if L=='zh' else 'Noto Sans CJK SC'
    H='[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: D,%s,%d,&H00F4FBFF,&H00FFFFFF,&H00140C12,&H80000000,-1,0,0,0,100,100,1,0,1,7,3,2,50,50,380,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'%(fn,sz)
    open('leg_%s.ass'%L,'w').write(H+''.join('Dialogue: 0,%s,%s,D,,0,0,0,,%s\n'%(f(a),f(b),p) for a,b,p in ev))
    print(L,len(ev),max(len(p) for *_,p in ev),[p for a,b,p in ev if b-a<.4]);print(' / '.join(p for *_,p in ev[:60]))
