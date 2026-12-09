# Project status (2026-12-09)

## Done & tested
- Headless Blender (bpy 5.3.1) pipeline; 44 tests pass.
- Locked-bible character library (3 prototypes), validation "LIBRARY OK".
- Episode 001 "Why Bridges Love Triangles": 5 scenes, 1350 frames, Mode A rendered, assembled, QC **PASS (0 fail, 1 warn)**.
  - Output: `episodes/episode-001/final/episode-001_A.mp4` (gitignored, 29.5 MB) + captions.srt/ass; QC: `episodes/episode-001/qc/qc_report.md`.
- Measured: 1350 f, 45.000 s, 1080×1920, 30 fps, −15.8 LUFS, −4.4 dBTP, narration sync ≤0.15 s.

## Not done / limits
- Characters are PROTOTYPES (not approved art); rigid-skin rig, talk = jaw flap not lip-sync.
- Narrator voice PROVISIONAL (Piper en_US-amy): not Asian-woman/mid-30s. ElevenLabs/Azure adapters mock-tested only; need keys + audition.
- Mode B (1080×1920, 128 spp) untested; est. ≈40 CPU-h → GPU/cloud.
- Eevee unavailable (no GPU). BlendRelay, blender-skills, ComfyUI, claude-3d-harness not run (see docs/tool-evaluation.md).
- Procedural SFX/music: functional, not final-quality.

## Cost / time
- Cost/episode: $0 (local CPU, local TTS).
- Mode A render ≈ 4–5 s/frame ≈ 90–100 min (4 vCPU-class container, idle).

## Next episode
```
scripts/mb init-episode episode-002 --title "..."
# edit episodes/episode-002/{episode.toml,scenes.py}
scripts/mb run episode-002 --mode A
```
