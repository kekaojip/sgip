# 气泡后贴，跟着说话的人走，不用重渲。python3 qipao.py 片子文件 进.mp4 声.wav 出.mp4
# 片子文件里要有 SH，和 QP=[(起帧,止帧,谁,字,字号,往右偏,往上抬)]
# 谁：第几个小人（动作稿里 people.put 的顺序，0 起，负数从后往前）；(x,y,z) 是场景里的点；(px,py) 是画面上的点
import sys,subprocess,importlib,os
A=sys.argv[:];sys.argv=A[:1];M=importlib.import_module(os.path.basename(A[1])[:-3]);from kuai import *
from tie import font
from PIL import Image,ImageDraw
sys.argv=A
def bubble(im,txt,x,y,tx,ty,sz):
    k=3;I=Image.new('RGBA',(im.width*k,im.height*k),(0,0,0,0));d=ImageDraw.Draw(I);f=font(int(sz*k));w=f.getlength(txt)/k;pw,ph=sz*.55,sz*.42;b=[x-w/2-pw,y-sz*.62-ph,x+w/2+pw,y+sz*.62+ph];lw=max(3,sz*.085)
    for q,c in((lw,'#1d1915'),(0,'#fbf7ea')):
        d.rounded_rectangle([(b[0]-q)*k,(b[1]-q)*k,(b[2]+q)*k,(b[3]+q)*k],radius=(sz*.42+q)*k,fill=c);bx=min(max(tx,b[0]+sz*.9),b[2]-sz*.9);t=sz*.26;d.polygon([((bx-t-q)*k,(b[3]-2)*k),((bx+t+q)*k,(b[3]-2)*k),(tx*k,(ty+q*2.2)*k)],fill=c)
    d.text((x*k,(y-sz*.04)*k),txt,'#1a1613',font=f,anchor='mm');return Image.alpha_composite(im.convert('RGBA'),I.resize(im.size,Image.LANCZOS)).convert('RGB')
def proj(p,f,W,H):
    S=[v for v in M.SH.values() if v[0]<=f<v[1]][0];e,t,fv,*_=cam(S);F=nz(t-e);R_=nz(np.cross(F,[0,1,0]));U=np.cross(R_,F);v=np.asarray(p,float)-e;s=H/2/np.tan(np.radians(fv/2))/(v@F);return W/2+v@R_*s,H/2-v@U*s
def draw(im,f):
    W,H=im.size
    for a,b,w,txt,sz,dx,up in M.QP:
        if not a<=f<b:continue
        k=(f-a)/4;s=max(.35,min(1,k*(1.9-.9*k)) if k<1 else 1.)
        if isinstance(w,int):x,y=proj(np.load(f'{HERE}/dong/f{f:03d}.npz')['head.m'][w][:3,3]+[0,.36,0],f,W,H)
        else:x,y=w if len(w)==2 else proj(w,f,W,H)
        bw=len(txt)*sz*.55+30;im=bubble(im,txt,min(max(x+dx,bw+14),W-bw-14),max(y-up,60),x,y,sz*s)
    return im
if __name__=='__main__':
    _,_,vi,au,vo=A;W,H,fr=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',vi],text=True).strip().split(',');W,H=int(W),int(H)
    r=subprocess.Popen(['ffmpeg','-loglevel','error','-i',vi,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);o=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',fr,'-i','-','-i',au,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',vo],stdin=subprocess.PIPE);f=0
    while len(d:=r.stdout.read(W*H*3))==W*H*3:
        im=Image.frombytes('RGB',(W,H),d);o.stdin.write((draw(im,f) if any(a<=f<b for a,b,*_ in M.QP) else im).tobytes());f+=1
    o.stdin.close();o.wait();print(f,'帧')
