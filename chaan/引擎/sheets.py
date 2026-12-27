# 每个镜头一张静帧拼总览：python3 sheets.py 静帧目录 输出目录
import pian as f,os,sys,json
from PIL import Image,ImageDraw,ImageFont
txt=dict(zip(f.IDS,json.load(open('sp.json'))['text']));ft=lambda s:ImageFont.truetype(os.environ['F'],s);S=f.SH;W,H=800,450;CAP=112;per=10
def wrap(t,n):
    if len(t)>n and t[n] in '，。？！':n+=1
    return [t[:n],t[n:n*2]]
for p in range(0,len(S),per):
    g=S[p:p+per] if p+per<len(S)-1 else S[p:];r=(len(g)+1)//2;im=Image.new('RGB',(2*W+30,r*(H+CAP)+70),'#17181c');d=ImageDraw.Draw(im);d.text((16,14),f'{f.PIAN["片名"]} · 镜头 {p+1} 到 {p+len(g)} · 低清初稿',font=ft(36),fill='#f0c060')
    for i,s in enumerate(g):
        x,y=10+(i%2)*(W+10),70+(i//2)*(H+CAP);im.paste(Image.open(f'{sys.argv[1]}/{p+i:02d}.jpg').resize((W,H),Image.LANCZOS),(x,y));d.text((x+4,y+H+6),str(p+i+1),font=ft(40),fill='#f0c060')
        e=s['t1'];ids=[k for k in f.IDS if f.t_(k,.25)<e-.05 and f.t_(k,.8)>s['t0']+.05] or [f.IDS[s['b']]]
        for j,l in enumerate(wrap(''.join(txt[k] for k in ids),23)):d.text((x+66,y+H+8+j*42),l,font=ft(31),fill='#f4f1e8')
    im.save(f'{sys.argv[2]}/总览{p//per+1}.jpg',quality=86)
    if p+len(g)==len(S):break
