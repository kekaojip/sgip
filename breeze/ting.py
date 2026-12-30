import sys, glob, json, os
from faster_whisper import WhisperModel
m = WhisperModel('medium', compute_type='int8'); r = {}
for f in sorted(glob.glob(sys.argv[1] + '/*_1.wav')):
    try: s, _ = m.transcribe(f, language=sys.argv[2], beam_size=5); r[os.path.basename(f)[:2]] = ''.join(x.text for x in s).strip()
    except Exception as e: r[os.path.basename(f)[:2]] = 'ERR ' + str(e)[:80]
json.dump(r, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
