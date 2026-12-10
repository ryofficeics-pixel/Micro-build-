"""Persistent Qwen3-TTS worker (runs in the TTS venv, NOT the main venv).
Protocol: JSON lines on stdin -> JSON lines on stdout.
  {"cmd":"synth","text":..., "out": "/path.wav", "seed": int}  ->  {"ok":true,"dur":sec,"sr":24000} | {"ok":false,"error":...}
  {"cmd":"quit"}
The model loads once per process; the narrator is the clone prompt built from the stored reference clip."""
from __future__ import annotations
import json, sys, time
from pathlib import Path

def main():
    cfg = json.loads(sys.argv[1])
    import torch, soundfile as sf
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(cfg.get("threads", 4))
    t = time.time()
    model = Qwen3TTSModel.from_pretrained(cfg["clone_model"], device_map="cpu", dtype=torch.bfloat16)
    ref_audio, sr0 = sf.read(cfg["reference_audio"])
    prompt = model.create_voice_clone_prompt(ref_audio=(ref_audio.astype("float32"), sr0), ref_text=Path(cfg["reference_text"]).read_text().strip())
    sys.stdout.write(json.dumps({"ready": True, "load_s": round(time.time() - t, 1)}) + "\n"); sys.stdout.flush()
    for line in sys.stdin:
        req = json.loads(line)
        if req["cmd"] == "quit":
            break
        try:
            torch.manual_seed(int(req.get("seed", 0)))
            t = time.time()
            wavs, sr = model.generate_voice_clone(text=req["text"], language=cfg.get("language", "English"), voice_clone_prompt=prompt)
            sf.write(req["out"], wavs[0], sr, subtype="PCM_16")
            resp = {"ok": True, "dur": round(len(wavs[0]) / sr, 3), "sr": sr, "gen_s": round(time.time() - t, 1)}
        except Exception as e:   # report, never crash silently
            resp = {"ok": False, "error": f"{type(e).__name__}: {e}"}
        sys.stdout.write(json.dumps(resp) + "\n"); sys.stdout.flush()


if __name__ == "__main__":
    main()
