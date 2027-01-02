"""vobatch.py lines.json batch threads (run in the TTS venv) : the approved narrator, several lines per pass (far faster on a CPU than one by one).
lines.json=[[text, raw.wav], ..]; lines whose file exists are skipped. Same model, reference clip and settings as pipeline/voice/qwen_worker.py, and the same length checks; a line that fails is tried again."""
import sys,json,time,hashlib,os,tomllib; from pathlib import Path
R=Path(__file__).resolve().parents[2]; cfg=next(c for c in (tomllib.load(open(f,'rb')).get('provider',{}).get('qwen3') for f in sorted((R/'config').glob('*.toml'))) if c)
os.environ.update(HF_HOME=str(R/cfg['hf_home']),TOKENIZERS_PARALLELISM='false'); os.environ['OMP_NUM_THREADS']=sys.argv[3]
import torch,numpy as np,soundfile as sf; from qwen_tts import Qwen3TTSModel
torch.set_num_threads(int(sys.argv[3])); m=Qwen3TTSModel.from_pretrained(next((str(p) for p in sorted((R/cfg['hf_home']/'hub'/('models--'+cfg['clone_model'].replace('/','--'))/'snapshots').glob('*'))),cfg['clone_model']),device_map='cuda:0' if os.environ.get('MB_GPU') in('OPTIX','CUDA') and torch.cuda.is_available() else 'cpu',dtype=torch.bfloat16); a,sr=sf.read(R/cfg['reference_audio']); pr=m.create_voice_clone_prompt(ref_audio=(a.astype('float32'),sr),ref_text=(R/cfg['reference_text']).read_text().strip()); print('ready',flush=True)
B=int(sys.argv[2])
for go in range(4):
    L=[q for q in json.load(open(sys.argv[1])) if not os.path.exists(q[1])]
    if not L: break
    L.sort(key=lambda q:len(q[0]))      # similar lengths together
    G=[[]]      # at most B lines and 130 words x lines in one pass: ten long lines need over 9 GB
    for q in L:
        if len(G[-1])>=B or (len(G[-1])+1)*max(len(r[0].split()) for r in G[-1]+[q])>130: G.append([])
        G[-1].append(q)
    for b in filter(None,G):
        t=time.time(); cap=int(12.5*(max(len(q[0].split()) for q in b)/1.5+2)); torch.manual_seed((int(hashlib.sha256(''.join(q[0] for q in b).encode()).hexdigest()[:8],16)+cfg['seed']+7919*go)%2**31)
        w,sr=m.generate_voice_clone(text=[q[0] for q in b],language=[cfg['language']]*len(b),voice_clone_prompt=pr,max_new_tokens=cap)      # cap: a line that never ends would hold up the batch
        bad=0
        for (x,o),y in zip(b,w):
            n=len(x.split()); d=len(y)/sr
            if d<.3 or np.abs(y).max()<.02 or not n/5<=d<=n/1.2+1 or d>=(cap-3)/12.5: bad+=1; print('RETRY',round(d,2),x,flush=True); continue
            Path(o).parent.mkdir(parents=True,exist_ok=True); sf.write(o+'.tmp.wav',y,sr,subtype='PCM_16'); os.replace(o+'.tmp.wav',o)
        d=sum(len(y)/sr for y in w); print(f'batch {len(b)} lines, {d:.0f} s of speech in {time.time()-t:.0f} s, retry {bad}',flush=True)
