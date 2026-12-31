# 把几台机器算的合起来，去噪，出图
import glob,sys
from jin import *
from tie import font
from PIL import Image,ImageDraw
def bubble(im,txt,x,y,tx,ty,sz):
    k=3;I=Image.new('RGBA',(im.width*k,im.height*k),(0,0,0,0));d=ImageDraw.Draw(I);f=font(sz*k);w=f.getlength(txt)/k;pw,ph=sz*.55,sz*.42;b=[x-w/2-pw,y-sz*.62-ph,x+w/2+pw,y+sz*.62+ph];lw=max(3,sz*.085)
    for q,c in((lw,'#1d1915'),(0,'#fbf7ea')):
        d.rounded_rectangle([(b[0]-q)*k,(b[1]-q)*k,(b[2]+q)*k,(b[3]+q)*k],radius=(sz*.42+q)*k,fill=c);bx=min(max(tx,b[0]+sz*.9),b[2]-sz*.9);t=sz*.26;g=q*1.0;d.polygon([((bx-t-g)*k,(b[3]-2)*k),((bx+t+g)*k,(b[3]-2)*k),((tx)*k,(ty+g*2.2)*k)],fill=c)
    d.text((x*k,(y-sz*.04)*k),txt,'#1a1613',font=f,anchor='mm');return Image.alpha_composite(im.convert('RGBA'),I.resize(im.size,Image.LANCZOS)).convert('RGB')
for n in ['A','B','C','D','X1','X2','X3','T2','T3','T5','T7','T8','T9']:
    F=sorted(glob.glob(f'raw_{n}_*.npz'))
    if not F:continue
    S=None
    for f in F:
        d=np.load(f);a=[d[f'arr_{i}'].astype(np.float32) for i in range(5)];ex=float(d['ex'])
        S=a if S is None else [p+q for p,q in zip(S,a)]
    N=len(F);a=[np.ascontiguousarray(q/N) for q in S];a[4]=a[4]/N;print(n,N,flush=True)
    x=crisp(film(clean(a,.32,5),ex*1.02,bloom=.03,sat=1.06));im=Image.fromarray(x);
    if n=='X2':h=im.height;im=bubble(im,'演习？',.594*im.width,.502*h,.594*im.width,.566*h,h*.036)
    if n=='T3':h=im.height;im=bubble(im,'滋滋滋……',.34*im.width,.20*h,.435*im.width,.33*h,h*.040)
    if n=='T9':h=im.height;im=bubble(im,'咚 咚 咚',.47*im.width,.115*h,.345*im.width,.215*h,h*.046)
    im.save(f'{n}_净.jpg',quality=96)
