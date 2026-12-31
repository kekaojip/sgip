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
    for n,t,ins in(('m1','丧尸冲进菜市场那天，坐轮椅的大爷跑得比谁都快。',I+'像跟朋友讲一件离谱的真事，语速稍快，后半句一本正经，不要笑。'),('m2','你在三楼，本来啥事没有。',I+'松一口气的语气，平平淡淡。'),('m3','偏偏大黄，叫了一声。',I+'压低声音，慢一点，每个字都很轻，发毛的感觉。')):
        for i in range(4):
            a=req(f"/v1/text-to-speech/{hit[0]['voice_id']}?output_format=wav_24000",dict(text=t,model_id='breeze-tts-2',language_code='zh',instructions=ins,voice_settings=dict(guidance_scale=2.5)))
            if a:open(f'{O}/{n}_{i+1}.wav','wb').write(a)
json.dump(log,open(O+'/log.json','w'),ensure_ascii=False,indent=1)
