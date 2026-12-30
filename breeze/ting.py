import sys, glob, json, os, wave
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('medium', compute_type='int8'); r = {}
for f in sorted(glob.glob(sys.argv[1] + '/*_1.wav')):
    w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)[::w.getnchannels()] / 32768.; k = w.getframerate(); x = np.interp(np.arange(0, len(x) / k, 1 / 16000), np.arange(len(x)) / k, x).astype(np.float32)
    s, _ = m.transcribe(x, language=sys.argv[2], beam_size=5); r[os.path.basename(f)[:2]] = ''.join(q.text for q in s).strip()
json.dump(r, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
