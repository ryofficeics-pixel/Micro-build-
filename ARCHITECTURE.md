# Architecture
```
episode.toml + scenes.py ─┐
characters/*/spec.toml ───┼─> pipeline/blender (bl, characters, props, stage, validate, build_scene)
                          │      └─ pipeline/animation/clips.py (poses, IK, look_at, face, talk)
config/*.toml ────────────┘
 -> pipeline/rendering/render.py (Cycles CPU, per-frame resumable)
 -> pipeline/voice (tts adapters: piper|elevenlabs|azure; narrate fits lines into windows)
 -> pipeline/audio/synth.py (SFX+music stems)
 -> pipeline/editing (ASS captions; ffmpeg mix: duck, loudnorm; mp4)
 -> pipeline/qc/qc.py (report)
```
- `pipeline/common`: config validation, hash-based `Stages` resumability.
- CLI: `scripts/mb`. Tests: `tests/` (44).
- Generated (gitignored): scenes/*.blend, renders/, voice/*.wav, final/, models/.
