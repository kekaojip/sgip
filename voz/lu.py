import json,os,urllib.request,urllib.error,time
from concurrent.futures import ThreadPoolExecutor
B='https://api.breeze.blue';K=os.environ['BREEZE_API_KEY'].strip();O='/tmp/bz';os.makedirs(O,exist_ok=True);log={}
J=json.load(open('voz/job.json'))
def req(p,b=None):
    for k in range(5):
        try:return urllib.request.urlopen(urllib.request.Request(B+p,json.dumps(b).encode() if b else None,{'xi-api-key':K,'content-type':'application/json'}),timeout=180).read()
        except urllib.error.HTTPError as e:
            m=e.read()[:300].decode('utf8','replace')
            if e.code not in(429,500,502,503,504) or k==4:log.setdefault('err',[]).append(f'{p[:30]} {e.code} {m}');return None
        except Exception as e:
            if k==4:log.setdefault('err',[]).append(repr(e)[:200]);return None
        time.sleep(4*(k+1))
V=json.loads(req('/v1/voices?voice_type=personal'))['voices']
hit=[v for v in V if '定版旁白' in v['name'] and '向之礼' in v['name']];log['pick']=[v['name'] for v in hit]
assert len(hit)==1,log
L=[l.rstrip('\n').split('|') for l in open('voz/lines.txt') if l.strip()]
if J.get('only'):L=[l for l in L if l[0] in J['only']]
I='普通话标准，一个字一个字咬清楚，不吞字。像深夜跟朋友讲一个怪故事，沉稳，不播音腔。'
def one(x):
    (n,t,ins),i=x
    a=req(f"/v1/text-to-speech/{hit[0]['voice_id']}?output_format=wav_24000",dict(text=t.replace('祂','他').replace('AI','A I'),model_id='breeze-tts-2',language_code='zh',instructions=I+ins+'。',voice_settings=dict(guidance_scale=J.get('g',2.0))))
    if a:open(f'{O}/{n}_{i}.wav','wb').write(a)
with ThreadPoolExecutor(3) as ex:list(ex.map(one,[(l,i) for l in L for i in range(1,J['takes']+1)]))
json.dump(log,open(O+'/log.json','w'),ensure_ascii=False,indent=1);print(log)
