# Voice System

Free, local, open-source narration. No paid API, subscription or network call at render time.

## Flow
Script (`episode.toml` lines) → pronunciation dictionary → Narrator TTS (`pipeline/voice/tts.py`) → per-line polish (trim, level match, 12 ms fades) → timeline placement (`narrate.py`) → music/SFX mix with sidechain ducking, loudnorm −16 LUFS (`assemble.py`) → QC (`qc.py`) → export.

## Engines
| provider | role | cost | notes |
|---|---|---|---|
| `qwen3` | **active narrator** | free, local, Apache-2.0 | Qwen3-TTS 1.7B, voice-clone of approved Candidate D. CPU OK (~4× slower than real time). No speed control. |
| `piper` | rollback | free, local | original provisional voice, supports time-stretch |
| `kokoro` | evaluated fallback (audition only) | free, local | no Asian-accented presets |
| `elevenlabs`, `azure` | legacy adapters | paid | not used |

Switch / roll back: set `provider.active` in `config/voice_profile.toml` (`"piper"` restores the old voice; nothing was deleted). Episodes no longer pin a provider.

## How qwen3 works here
- `qwen_worker.py` runs in `.venv-tts` (torch). The model loads once per `scripts/mb voice` run (~23 s), the clone prompt is built once from `assets/narrator/reference.wav`, then lines are synthesised over stdin/stdout JSON.
- Seed per line = hash(text) + profile seed (+ attempt on retry) → reproducible output.
- Retries up to 3× on empty/implausible audio; otherwise `TTSError` aborts the build (never silently exported without narration).
- Per-line cache key = provider fingerprint (model, reference hash, seed, language) + TTS text + window. Unchanged lines are not regenerated.
- Because there is no rate control, narration is **never sped up**. A line may use the free gap up to 0.3 s before the next line (or end card). If it still overflows, the build fails with a message: shorten the text or widen `[at, until]`.

## Commands
```
scripts/setup_tts.sh               # one-time: venv, CPU torch, model download
scripts/mb voice episode-001       # synth + timing.json + music/SFX
scripts/mb assemble episode-001    # final mix
scripts/mb qc episode-001
```

## QC (voice-related)
audio.present / duration (audio vs video) / sample_rate / loudness / true_peak / clipping / clean_ending / sync.<line> (onset) / fit.<line> / voice_pace.<line> (words per second: catches empty, truncated or garbled lines) / line_silence.<line> / dead_air / music_under_voice / voice_fingerprint (F0 + spectral centroid vs baseline).

See `NARRATOR_PROFILE.md`, `TTS_DEPLOYMENT.md`, `VOICE_QUALITY_TESTS.md`.
