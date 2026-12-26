import sys; from fanren import *
import film as F_
R=look_at; g=lambda n,d=DAY: next((getattr(m,n) for m in (F_,sys.modules.get('sets6'),sys.modules.get('sets3'),sys.modules.get('sets2')) if m and hasattr(m,n)),d)
REN=[('hli','韩立 · 十岁离家'),('hdie','韩父'),('hniang','韩母'),('hge','二哥'),('hjie','姐姐'),('hmei','小妹'),('sanshu','三叔 韩胖子'),('han0','韩立 · 进黄枫谷前'),('han','韩立 · 黄枫谷黄衫'),('mo','墨大夫 旧定妆（要重画）'),('cai','墨彩环'),('wan','万小山'),('qing','青纹道人'),('wu9','吴九指'),('wuf','吴风'),('xun','巡山师兄'),('shou','守门师兄'),('meng','孟师兄'),('zhou','周师兄'),('jie','炼丹房师姐'),('shen','沈师姐'),('san1','散修甲'),('san2','散修乙'),('san3','散修丙'),('nong1','农夫甲'),('nong2','农夫乙'),('dama','大妈'),('weng','老翁'),('zhang','掌柜'),('tu','屠户'),('shu','书生'),('huo','茶摊伙计')]
CJ=[('JA','韩家门口',MORN,R(1.75,1.78,-2.1,1.8,1.38,5.8,1350)),('LU','村外土路',MORN,R(0,1.86,-4,0,1.28,11,1350)),('CM','嘉元城外',DAY,R(.25,1.62,.25,0,1.88,7.2,1180)),('GK','黄枫谷谷口',DAY,R(3.5,1.85,-1.9,-.15,2.15,11,1400)),('BJ','百机堂院子',DAY,R(-3.4,1.9,-1.2,.9,2.5,12,1330)),('CT','镇口茶摊',DAY,R(-.35,1.46,-.05,.25,1.56,8,1330)),('TP','杂役通铺',g('TPM'),R(.2,1.5,-2.4,.1,1.15,3,1300)),('QS','青石岭百药园',DAY,R(-3.6,2.,-1.5,.5,2.1,10,1350)),('HX','练功小院',DAY,R(-1.5,1.75,-.9,-.75,2.25,9,1400)),('HL','韩立屋里',g('HLD'),R(.1,1.4,-.9,.1,1.05,2.9,1330)),('LN','夜里树林',NIGHT,R(.1,1.45,.6,.35,1.15,6.1)),('DF','炼丹房',g('DFL'),R(.2,1.6,-1.5,-.1,1.5,6,1250)),('YT','药田小圃',DAY,R(.1,2.,1.6,0,1.15,8.4,1400)),('YM','杂役院门口',DAY,R(-.2,1.75,-.8,-.1,1.75,8,1300)),('ZS','执事屋里',g('ZSL'),R(.1,1.6,-1.6,0,1.4,5,1250)),('FT','饭堂',g('FTL'),R(.1,1.7,-1.6,0,1.4,6,1250)),('SJ','山路',DAY,R(0,1.9,-1,0,2.2,10,1300)),('TT','谷口茶亭',DAY,R(-.1,1.75,-.2,-.05,1.75,7,1330))]
F1=ImageFont.truetype(FN+'NotoSansCJK-Black.ttc',26,index=2)
def biao(im,T): p=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(p); w=d.textlength(T,font=F1); d.rectangle([0,p.height-40,p.width,p.height],fill=(40,46,46)); d.text(((p.width-w)/2,p.height-40),T,font=F1,fill='white'); return np.array(p)[...,::-1]
def pin(L,n,fn): 
    while len(L)%n: L.append(np.full_like(L[0],40))
    cv2.imwrite(fn,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),[1,90])
if 'ren' in sys.argv:
    L=[]
    for k,t in REN:
        im=figim(k,300,eyes='open',mouth='smile').astype(np.float32); al=im[...,3:]/255; bg=np.full((im.shape[0],im.shape[1],3),(214,232,240),np.float32); q=(bg*(1-al)+im[...,:3]).clip(0,255).astype(np.uint8); c=q.shape[1]//2; q=q[:,max(0,c-165):c+165]; q=np.vstack([q,np.full((44,q.shape[1],3),40,np.uint8)]); L.append(biao(q,f'{k} {t}' if 0 else t))
    pin(L,8,'renwu.jpg')
if 'jing' in sys.argv:
    L=[]
    os.makedirs('cj',exist_ok=True); only=[a for a in sys.argv if a.isupper()]
    for k,t,li,cam in CJ:
        if only and k not in only: continue
        if os.path.exists(f'cj/{k}.png'): print(k,'已有'); continue
        try: w,S=(SETS7.get(k) or lib6.SETS6.get(k) or SETS[k])[0](); prep(S); tian7(S); w.flat=False; V=View(1.); V.clean=True; V.draw(w,pack(w.T+(lib6.SETS6.get(k) or SETS7.get(k) or SETS[k])[1](w,S,cam)),[],cam,li,foc=7.,dof=.5); cv2.imwrite(f'cj/{k}.png',biao(cv2.resize(V.out,(640,360),interpolation=cv2.INTER_AREA).copy(),f'{k}  {t}')); print(k,flush=True)
        except Exception as e: print('ERR',k,repr(e)[:200],flush=True)
    all(os.path.exists(f'cj/{q[0]}.png') for q in CJ) and pin([cv2.imread(f'cj/{q[0]}.png') for q in CJ],3,'changjing.jpg')
