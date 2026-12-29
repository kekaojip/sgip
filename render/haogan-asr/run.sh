#!/bin/bash
# 把 breeze-out 里的配音听写成字
set -e
pip install -q --break-system-packages faster-whisper
git fetch -q --depth 1 origin breeze-out; mkdir -p /tmp/v; git -C "$(git rev-parse --show-toplevel)" archive FETCH_HEAD | tar x -C /tmp/v
python3 - "$1" <<'P'
import glob,json,sys,subprocess,numpy as np
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8');R={}
for f in sorted(glob.glob('/tmp/v/*.wav')):
    s,_=m.transcribe(rd(f),language='zh',beam_size=5,initial_prompt='以下是普通话的句子。',word_timestamps=True);s=list(s)
    R[f.split('/')[-1]]=dict(t=''.join(x.text for x in s),w=[(w.word,round(w.start,2),round(w.end,2)) for x in s for w in x.words])
json.dump(R,open(sys.argv[1]+'_asr.json','w'),ensure_ascii=False)
P
