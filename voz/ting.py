import glob,json,os,wave,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',compute_type='int8');r={}
for f in sorted(glob.glob('/tmp/bz/*.wav')):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16)[::w.getnchannels()]/32768.;k=w.getframerate();x=np.interp(np.arange(0,len(x)/k,1/16000),np.arange(len(x))/k,x).astype(np.float32)
    s,_=m.transcribe(x,language='zh',beam_size=4,initial_prompt='以下是普通话的句子。');s=list(s)
    r[os.path.basename(f)[:-4]]=[''.join(q.text for q in s).strip(),round(len(x)/16000,2),round(float(np.mean([q.avg_logprob for q in s])) if s else -9,3)]
json.dump(r,open('/tmp/bz/ting.json','w'),ensure_ascii=False,indent=0)
