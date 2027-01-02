import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[2]))
from pathlib import Path; from pipeline.voice.tts import get_provider; from pipeline.voice.narrate import read_wav,trim_speech,finish_line,write_wav
o=Path(__import__('os').environ['MB_V2_WORK']+'/v2/vo'); p=get_provider()
for i,t in enumerate(["But fold it... and it's six thousand times stiffer.","Flat paper is thin, so it bends.","Folded, it stands eighty times taller.","And stiffness grows with height, squared."],10):
    p.synth(t,o/f'{i}.wav'); x=finish_line(trim_speech(read_wav(o/f'{i}.wav'))); write_wav(o/f'{i}t.wav',x); print(t,round(len(x)/48000,2),flush=True)
p.close()
