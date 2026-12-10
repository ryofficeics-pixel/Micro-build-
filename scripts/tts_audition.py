"""Voice audition: render the same test narration with several Qwen3-TTS VoiceDesign candidates (CPU, offline after model download).
Run in the TTS venv:  HF_HOME=models/hf .venv-tts/bin/python scripts/tts_audition.py [--only A B]
Output: audition/<id>.wav + audition/candidates.json (timings). Deterministic via fixed seed."""
import argparse, json, time
from pathlib import Path
import torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audition"
TEXT = ("Have you ever wondered how something so small can build something so big? Today, we're going to discover the "
        "fascinating world of engineering! Every great invention starts with a simple idea. And sometimes, the smallest "
        "details make the biggest difference. So, are you ready to explore? Let's build something amazing!")
BASE = ("Female narrator, around 35 years old, medium-pitched feminine voice, smooth and soft with a slightly bright texture, "
        "clear articulation, natural conversational rhythm with gentle pauses, warm and patient like a caring teacher, "
        "genuinely happy to teach but never over-excited, not breathy, not childish, not an advertisement or news voice. ")
CANDIDATES = {
    "A": ("Singaporean-English accent, cheerful, medium pace", BASE + "Fluent Singaporean-English accent with subtle Asian warmth. Cheerful and friendly, medium speaking pace."),
    "B": ("Hong Kong-English accent, calm, slightly slower", BASE + "Fluent Hong Kong-English accent. Calm and reassuring, slightly slow and unhurried speaking pace."),
    "C": ("Neutral international English, subtle East-Asian warmth, bright", BASE + "Neutral international English accent with a subtle East-Asian warmth. Bright, happy, and gently playful when introducing discoveries. Medium pace."),
    "D": ("Neutral international English, subtle East-Asian warmth, lower pitch, soothing", BASE + "Neutral international English accent with subtle East-Asian warmth. Slightly lower pitch, soothing and calming, relaxed pace, soft smile in the voice."),
    "E": ("Malaysian-English accent, enthusiastic teacher", BASE + "Fluent Malaysian-English accent. Naturally enthusiastic about teaching, expressive with slightly playful emphasis, medium-fast pace."),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--seed", type=int, default=1234)
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    t = time.time()
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.bfloat16)
    print(f"model load {time.time() - t:.1f}s", flush=True)
    meta_p = OUT / "candidates.json"
    meta = json.loads(meta_p.read_text()) if meta_p.exists() else {}
    for cid, (label, instruct) in CANDIDATES.items():
        if a.only and cid not in a.only:
            continue
        torch.manual_seed(a.seed)
        t = time.time()
        w, sr = m.generate_voice_design(text=TEXT, language="English", instruct=instruct)
        dt = time.time() - t
        sf.write(OUT / f"candidate_{cid}.wav", w[0], sr)
        meta[cid] = dict(label=label, instruct=instruct, seed=a.seed, sr=sr, audio_s=round(len(w[0]) / sr, 2), gen_s=round(dt, 1),
                         engine="Qwen3-TTS-12Hz-1.7B-VoiceDesign")
        meta_p.write_text(json.dumps(meta, indent=1))
        print(cid, label, f"{len(w[0]) / sr:.1f}s audio in {dt:.0f}s", flush=True)


if __name__ == "__main__":
    main()
