import sys, glob, json, os, wave
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('medium', compute_type='int8'); r = {}
for f in [q for q in sorted(glob.glob(sys.argv[1] + '/*.wav')) if os.path.getsize(q) > 1000]:
    b = os.path.basename(f)[:-4]; w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)[::w.getnchannels()] / 32768.; k = w.getframerate(); d = len(x) / k; x = np.interp(np.arange(0, d, 1 / 16000), np.arange(len(x)) / k, x).astype(np.float32)
    s, _ = m.transcribe(x, language='zh' if b[0] == 'z' else 'en', beam_size=5, word_timestamps=True); s = list(s); r[b] = dict(t=''.join(q.text for q in s).strip(), d=round(d, 3), w=[[z.word, round(z.start, 2), round(z.end, 2)] for q in s for z in (q.words or [])])
json.dump(r, open(sys.argv[1] + '/ting.json', 'w'), ensure_ascii=False, indent=0)
