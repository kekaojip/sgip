P="""你一睁眼穿进了凡人修仙传|ni yi zheng yan chuan jin le fan ren xiu xian zhuan
还得先取个号|hai dei xian qu ge hao
大姐一边盖章一边交代|da jie yi bian gai zhang yi bian jiao dai
韩立那小绿瓶你别抢|han li na xiao lv ping ni bie qiang
他跑了你也别追|ta pao le ni ye bie zhui
还有啊|hai you a
眼睛千万别揉|yan jing qian wan bie rou
你说放心吧姐|ni shuo fang xin ba jie
这书我都看八遍了|zhe shu wo dou kan ba bian le
正吹着呢|zheng chui zhe ne
脚底下地板开了|jiao di xia di ban kai le
落地一道金光照下来|luo di yi dao jin guang zhao xia lai
你心说这段我熟|ni xin shuo zhe duan wo shu
天命之子嘛|tian ming zhi zi ma
结果前头还排着三千七百个天命之子|jie guo qian tou hai pai zhe san qian qi bai ge tian ming zhi zi
你前面这位越看越像韩立|ni qian mian zhe wei yue kan yue xiang han li
一问|yi wen
人家说我叫厉飞雨|ren jia shuo wo jiao li fei yu
话音没落|hua yin mei luo
天上哐当砸下来一块大牌子|tian shang kuang dang za xia lai yi kuai da pai zi
姓名爱好连擅长跑路都给他写上了|xing ming ai hao lian shan chang pao lu dou gei ta xie shang le
他就问了句|ta jiu wen le ju
谁放的|shei fang de
大胡子插队|da hu zi cha dui
他说您先|ta shuo nin xian
仙鹤来了他也让|xian he lai le ta ye rang
连条板凳都让|lian tiao ban deng dou rang
你说大哥那是板凳啊|ni shuo da ge na shi ban deng a
就这么让来让去|jiu zhe me rang lai rang qu
太阳上班还在那儿摸鱼|tai yang shang ban hai zai na er mo yu
到点下班去喊月亮|dao dian xia ban qu han yue liang
月亮还睡着呢|yue liang hai shui zhe ne
愣是给拽起来的|leng shi gei zhuai qi lai de
一晃三年|yi huang san nian
你头上都让鸟做了窝|ni tou shang dou rang niao zuo le wo
队伍跟没动一样|dui wu gen mei dong yi yang
一扭头|yi niu tou
韩立玩上手机了|han li wan shang shou ji le
他说捡的|ta shuo jian de
这叫机缘|zhe jiao ji yuan
牌打得灵石都输没了|pai da de ling shi dou shu mei le
看个广告又能领三千|kan ge guang gao you neng ling san qian
三千刚到手|san qian gang dao shou
一把又没了|yi ba you mei le
你说你排三年就为看广告啊|ni shuo ni pai san nian jiu wei kan guang gao a
他说再看一个|ta shuo zai kan yi ge
叮咚|ding dong
叫到韩立了|jiao dao han li le
他往边上一闪|ta wang bian shang yi shan
说您先|shuo nin xian
你心说这人也太好了|ni xin shuo zhe ren ye tai hao le
别人抢机缘都是拼腿快|bie ren qiang ji yuan dou shi pin tui kuai
你倒好|ni dao hao
光站着就轮上了|guang zhan zhe jiu lun shang le
等了三年|deng le san nian
全天下最厉害的小绿瓶|quan tian xia zui li hai de xiao lv ping
可算到你手里了|ke suan dao ni shou li le
你乐得嘴都合不上|ni le de zui dou he bu shang
转过来一看|zhuan guo lai yi kan
风油精|feng you jing
韩立也掏出一瓶|han li ye tao chu yi ping
跟你说|gen ni shuo
提神的|ti shen de
排队全靠它|pai dui quan kao ta
你当是自己看花眼了|ni dang shi zi ji kan hua yan le
抬手就揉|tai shou jiu rou
这下想起来了|zhe xia xiang qi lai le
大姐说过|da jie shuo guo
千万别揉眼睛|qian wan bie rou yan jing
你肿着俩眼去问能不能换一瓶|ni zhong zhe lia yan qu wen neng bu neng huan yi ping
大姐说能|da jie shuo neng
重新取号|chong xin qu hao
她也不着急|ta ye bu zhao ji
柜台底下正打着牌呢|gui tai di xia zheng da zhe pai ne
刚赢了三千|gang ying le san qian
对面那个叫韩跑跑|dui mian na ge jiao han pao pao
你刚想张嘴|ni gang xiang zhang zui
地板又开了|di ban you kai le
掉到半道你才琢磨过来|diao dao ban dao ni cai zuo mo guo lai
韩立早领过了|han li zao ling guo le
人家就是来打牌的|ren jia jiu shi lai da pai de"""
P=[(a,b.split()) for a,b in (l.split('|') for l in P.split('\n'))]
for a,b in P: assert len(a)==len(b),(a,b)
import re
assert ''.join(a for a,_ in P)==re.sub(r'[，。？\n]','',open('/tmp/v2.txt').read()), '跟稿子不一样'
