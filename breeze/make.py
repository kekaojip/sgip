"""Breeze 配音（在 GitHub 上跑，钥匙在仓库的 Secrets 里，日志不打印）
job.json: {"mode":"design","voices":{"jing":{"desc":"…","text":"…","g":3}}}         每个角色出 3 个候选
          {"mode":"lines","pick":{"jing":"候选 generated_voice_id"},"takes":1,"lines":[["01","jing","台词","语气",2.5]]}"""
import base64, json, os, sys, time, urllib.request, urllib.error
B = os.environ.get('BREEZE_URL', 'https://api.breeze.blue'); K = os.environ['BREEZE_API_KEY'].strip(); J = json.load(open(sys.argv[1])); O = sys.argv[2]; os.makedirs(O, exist_ok=True)
def call(path, body, raw=False):
    for k in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(B + path, json.dumps(body).encode(), {'xi-api-key': K, 'content-type': 'application/json'}), timeout=180).read(); return r if raw else json.loads(r)
        except urllib.error.HTTPError as e:
            m = e.read()[:400].decode('utf8', 'replace')
            if e.code not in (429, 500, 502, 503, 504) or k == 3: sys.exit(f'{path.split("?")[0]} 出错 {e.code} {m}')
        except urllib.error.URLError as e:
            if k == 3: sys.exit(f'连不上 {e.reason}')
        time.sleep(float(os.environ.get('WAIT', 4)) * (k + 1))
log = {}
if J['mode'] == 'design':
    for w, v in J['voices'].items():
        r = call('/v1/voice-previews/design', dict(voice_description=v['desc'], text=v['text'], guidance_scale=v.get('g', 3.), preview_count=3))
        for i, p in enumerate(r['previews'], 1): open(f'{O}/{w}{i}.audio', 'wb').write(base64.b64decode(p['audio_base_64'])); log[f'{w}{i}'] = p['generated_voice_id']
else:
    V = json.load(open(J['saved'])) if J.get('saved') and os.path.exists(J['saved']) else {}
    for w, g in J['pick'].items():
        if w not in V: V[w] = call(f'/v1/voice-previews/{g}/save', dict(voice_name='zhen-' + w, voice_description=J['desc'][w], language_code='zh'))['voice_id']
        json.dump(V, open(f'{O}/voices.json', 'w'))
    for n, w, t, ins, g in J['lines']:
        for k in range(J.get('takes', 1)):
            b = dict(text=t, model_id='breeze-tts-2', language_code='zh', instructions=ins, voice_settings=dict(guidance_scale=g)); open(f'{O}/{n}_{k + 1}.wav', 'wb').write(call(f'/v1/text-to-speech/{V[w]}?output_format=wav_24000', b, True))
    log = V
json.dump(log, open(f'{O}/log.json', 'w'), ensure_ascii=False); print('好了', len(os.listdir(O)), '个文件')
