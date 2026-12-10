# Narrator Profile — MB-VOICE-002 (permanent)

Config: `config/voice_profile.toml` (profile v1.0, approved). Design source: `assets/narrator/design.json`. Reference: `assets/narrator/reference.wav` + `reference.txt`.

| field | value |
|---|---|
| persona | female, perceived 30–40, neutral international English, subtle East-Asian warmth, medium-low pitch, smooth/soft, calm, patient teacher |
| origin | audition **Candidate D** (operator-selected), Qwen3-TTS VoiceDesign, seed 1234 |
| active model | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (voice clone from the reference clip) |
| design model | `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` (only to regenerate the reference) |
| inference | seed 1234 (+ per-text hash), retries 3, 24 kHz, 4 threads, bf16 CPU, no speed/pitch control |
| processing | trim silence, level-match (≤ ±6 dB, target RMS 0.07), peak ≤ 0.95, 12 ms fades; final mix loudnorm −16 LUFS |
| pronunciation | `[pronunciation]` table in the profile, applied to TTS text only (captions unchanged) |
| licence | Qwen3-TTS code and weights: Apache-2.0. Generated narration has no per-use cost. |

## Known caveat
The clone is slightly darker (lower spectral centroid, ~1430 Hz vs ~1950 Hz for the design clip) than Candidate D itself but far more consistent line-to-line. The operator should confirm the clone sample.

## Changing the narrator
Never silently. Re-audition (`scripts/tts_audition.py`), update `design.json`, regenerate `reference.wav`, bump the profile version, re-baseline QC (`scripts/mb qc <ep> --set-voice-baseline`), log in `DECISIONS.md`.
