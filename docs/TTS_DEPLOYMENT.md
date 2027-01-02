# TTS Deployment

Requirements: Python ≥3.10, ffmpeg, ~6 GB free disk, ≥8 GB RAM (measured ~5 GB for the 1.7B Base model). GPU optional (not required).

1. `scripts/setup_tts.sh` → creates `.venv-tts` (CPU torch + `qwen-tts` + soundfile), caches weights in `models/hf` (gitignored; downloaded once, then fully offline-capable).
2. `scripts/mb voice episode-001` — the main venv launches the worker in `.venv-tts` automatically (`provider.qwen3.python`).
3. Optional `WITH_DESIGN=1 scripts/setup_tts.sh` — also fetch the VoiceDesign model (only to regenerate the reference clip).

Performance (4 CPU cores, no GPU): model load ~23 s; ~4–5 s of audio per ~15 s wall; a full 45 s episode ≈ 2.7 min. Cached lines are free. Model is loaded once per run, one worker process, no services or databases.

Rollback: `provider.active = "piper"` (Piper voice via `scripts/mb fetch-voice`).
Never commit `models/`, `.venv-tts/`, WAV/MP4.
