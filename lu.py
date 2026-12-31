import json,os,urllib.request,urllib.error,time
B='https://api.breeze.blue';K=os.environ['BREEZE_API_KEY'].strip();O='/tmp/bz';os.makedirs(O,exist_ok=True);log={}
def req(p,b=None):
    for k in range(4):
        try:return urllib.request.urlopen(urllib.request.Request(B+p,json.dumps(b).encode() if b else None,{'xi-api-key':K,'content-type':'application/json'}),timeout=180).read()
        except urllib.error.HTTPError as e:
            m=e.read()[:300].decode('utf8','replace')
            if e.code not in(429,500,502,503,504) or k==3:log.setdefault('err',[]).append(f'{p} {e.code} {m}');return None
        time.sleep(4*(k+1))
V=json.loads(req('/v1/voices?voice_type=personal'))['voices'];log['mine']=[v['name'] for v in V]
hit=[v for v in V if '定版旁白' in v['name'] and '向之礼' in v['name']];log['pick']=[(v['name'],v['voice_id']) for v in hit]
if len(hit)==1:
    I='普通话标准，一个字一个字咬清楚，不吞字。'
    for n,t,ins in(('n1','你家大黄叫得好好的，突然不吭声了，浑身的毛全炸了起来。',I+'像跟朋友讲一件怪事，前半句平常，后半句压低，收着，有点不对劲。'),('n2','你往楼下看，该买菜的买菜，该遛弯的遛弯，啥事没有。',I+'平平淡淡，说得轻松，最后四个字稍微慢一点。')):
        for i in range(4):
            a=req(f"/v1/text-to-speech/{hit[0]['voice_id']}?output_format=wav_24000",dict(text=t,model_id='breeze-tts-2',language_code='zh',instructions=ins,voice_settings=dict(guidance_scale=2.5)))
            if a:open(f'{O}/{n}_{i+1}.wav','wb').write(a)
json.dump(log,open(O+'/log.json','w'),ensure_ascii=False,indent=1)
