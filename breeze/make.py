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
            if e.code not in (429, 500, 502, 503, 504) or k == 3: raise RuntimeError(f'出错 {e.code} {m}')
        except urllib.error.URLError as e:
            if k == 3: sys.exit(f'连不上 {e.reason}')
        time.sleep(float(os.environ.get('WAIT', 4)) * (k + 1))
log = {}
if J['mode'] == 'list':
    for q in J.get('look', []):   # 只读：再按名字查别的声音库，查不到就记下原因
        try: r = json.loads(urllib.request.urlopen(urllib.request.Request(B + q, headers={'xi-api-key': K}), timeout=60).read()); log.setdefault('look', {})[q] = [{k: str(v.get(k))[:120] for k in ('voice_id', 'name', 'origin', 'category', 'description')} for v in r.get('voices', [])][:60]
        except urllib.error.HTTPError as e: log.setdefault('look', {})[q] = f'{e.code} ' + e.read()[:200].decode('utf8', 'replace')
        except Exception as e: log.setdefault('look', {})[q] = str(e)[:200]
    log['mine'] = [{k: v.get(k) for k in ('voice_id', 'name', 'origin', 'description', 'created_at_unix')} for v in json.loads(urllib.request.urlopen(urllib.request.Request(B + '/v1/voices?voice_type=personal', headers={'xi-api-key': K}), timeout=60).read())['voices']]
elif J['mode'] == 'roll':   # 位置不够时：存一个、录完、删掉、换下一个。只删名字以 zhen- 开头、而且编号写明的
    def dele(v):
        try: urllib.request.urlopen(urllib.request.Request(f'{B}/v1/voices/{v}', headers={'xi-api-key': K}, method='DELETE'), timeout=60).read(); return '已删'
        except urllib.error.HTTPError as e: return f'删除失败 {e.code} {e.read()[:200]}'
    log = {'err': [], 'del': {}, 'voices': {}}
    mine = {v['voice_id']: v['name'] for v in json.loads(urllib.request.urlopen(urllib.request.Request(B + '/v1/voices?voice_type=personal', headers={'xi-api-key': K}), timeout=60).read())['voices']}
    for v in J.get('delete', []):
        if mine.get(v, '').startswith('zhen-'): log['del'][mine[v]] = dele(v)
    for w, g in J['order']:
        try: V = J['have'][w] if w in J.get('have', {}) else call(f'/v1/voice-previews/{g}/save', dict(voice_name='zhen-' + w, voice_description=J['desc'][w], language_code='zh'))['voice_id']
        except RuntimeError as e: log['err'].append(f'存 {w}: {e}'); continue
        log['voices'][w] = V
        for n, who, t, ins, gs, k in J['lines']:
            if who != w: continue
            for i in range(k):
                try: open(f'{O}/{n}_{i + 1}.wav', 'wb').write(call(f'/v1/text-to-speech/{V}?output_format=wav_24000', dict(text=t, model_id='breeze-tts-2', language_code='zh', instructions=ins, voice_settings=dict(guidance_scale=gs)), True))
                except RuntimeError as e: log['err'].append(f'{n}: {e}')
        if w not in J['keep']: log['del'][w] = dele(V)
    [print(q) for q in log['err']]
elif J['mode'] == 'design':
    for w, v in J['voices'].items():
        r = call('/v1/voice-previews/design', dict(voice_description=v['desc'], text=v['text'], guidance_scale=v.get('g', 3.), preview_count=3))
        for i, p in enumerate(r['previews'], 1): open(f'{O}/{w}{i}.audio', 'wb').write(base64.b64decode(p['audio_base_64'])); log[f'{w}{i}'] = p['generated_voice_id']
else:
    V = json.load(open(J['saved'])) if J.get('saved') and os.path.exists(J['saved']) else {}; log = {'err': []}
    for w, g in J['pick'].items():
        try:
            if w not in V: V[w] = call(f'/v1/voice-previews/{g}/save', dict(voice_name='zhen-' + w, voice_description=J['desc'][w], language_code='zh'))['voice_id']
        except RuntimeError as e: log['err'].append(f'存音色 {w}: {e}')
        json.dump(V, open(f'{O}/voices.json', 'w'))
    for n, w, t, ins, g, k in J['lines']:
        if w not in V or os.path.exists('STOP'): log['err'].append(f'{n} 跳过'); continue
        for i in range(k):
            try: open(f'{O}/{n}_{i + 1}.wav', 'wb').write(call(f'/v1/text-to-speech/{V[w]}?output_format=wav_24000', dict(text=t, model_id='breeze-tts-2', language_code='zh', **(dict(instructions=ins) if ins else {}), **(dict(voice_settings=dict(guidance_scale=g)) if g else {})), True))
            except RuntimeError as e: log['err'].append(f'{n}: {e}')
    log['voices'] = V; [print(q) for q in log['err']]
json.dump(log, open(f'{O}/log.json', 'w'), ensure_ascii=False); print('好了', len(os.listdir(O)), '个文件')
