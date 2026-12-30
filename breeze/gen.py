import json,re,sys
Z='讲故事的旁白，讲一件真事，沉稳，压着声音，不夸张，语速中等偏快，每个字咬清楚，第一个字和最后一个字都念完整，普通话标准。'
N="A guy telling a true, scary story to a friend late at night. Native American English, low and steady, dry, understated, natural contractions and pauses, a little fast, never announcer-like, never dramatic."
zx={'许的是让自己死':'后半句很慢，压得很低。','自己蜷下去了':'慢，压低。','记得给我留点':'小宇的话念得轻松，带点笑。','他不说话':'很轻，慢。','低着头说，二十万':'前面平，“二十万”慢，很轻。','看了一眼那个抽屉':'慢，压低。','那是你儿子':'媳妇的话带着气，不喊。','让小宇活过来':'“让小宇活过来”很轻，发抖。','你说，是风':'“是风”小声。','贴着门根':'慢，压低。','一下，一下':'越来越慢，压低。','你摸着了':'快，短。','两根指头，都是蜷着':'很慢，压得很低。','妈给你开':'媳妇的话带着哭腔，急，但不喊。','慢慢蜷了下去':'很慢，很轻。','门外不响了':'很轻。','才到你膝盖':'慢，压低。','他是爬回来的':'很慢，很轻，像不想说出口。','亲手盖的棺':'后半句慢，压低。'}
nx={'to die':'Slow and very low at the end.','All by itself':'Slow, hushed.','save me some':"The son's line is light and smiling.","He doesn't answer":'Quiet, slow.','He can\'t look at you':'Flat, then very quiet and slow on the number.','at that drawer':'Slow, low.','scared of him':'The wife is hurt and angry, not shouting.','Bring him back':'The wish is whispered, shaky.','by the ground':'Slow, low.','Back and forth':'Slower and slower, hushed.','Your hand closes':'Quick, short.','Two of the fingers':'Very slow, very low.',"Mom's coming":"The mother's words are tearful and urgent, not shouted.",'slowly curls':'Very slow, very quiet.','The banging stops':'Very quiet.','up to your knee':'Slow, low.','He crawled':'Very slow, very quiet, as if he does not want to say it.','yourself.':'Slow and low at the end.'}
L=[]
for p,f,B,X in(('z','zh.txt',Z,zx),('e','en.txt',N,nx)):
    ls=[l.strip() for l in open(f) if l.strip()];i=0
    for l in ls:
        i+=1
        if re.fullmatch(r'(咚[，。]?)+|(Thud\. ?)+',l): continue
        t=B+(' ' if p=='e' else '').join(['']+[v for k,v in X.items() if k in l][:1])
        L.append([f'{p}{i:02d}','xiang',l.replace('“','"').replace('...',','),t,1.5,1])
for g,lang in(('z','zh'),('e','en')): json.dump(dict(mode='lines',lang=lang,saved='breeze/voices.json',pick={'xiang':''},desc={'xiang':''},lines=[l for l in L if l[0][0]==g]),open(f'breeze/job-{lang}.json','w'),ensure_ascii=False,indent=0)
print(len(L),sum(len(l[2]) for l in L));print(sum(1 for l in L if l[3] not in(Z,N)))
