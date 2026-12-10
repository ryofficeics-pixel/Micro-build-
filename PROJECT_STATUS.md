# Project status (2026-12-09)

## Done & tested
- Headless Blender (bpy 5.3.1) pipeline; 44 tests pass.
- Locked-bible character library (3 prototypes), validation "LIBRARY OK".
- Episode 001 "Why Bridges Love Triangles": 5 scenes, 1350 frames, Mode A rendered, assembled, QC **PASS (0 fail, 1 warn)**.
  - Output: `episodes/episode-001/final/episode-001_A.mp4` (gitignored, 29.5 MB) + captions.srt/ass; QC: `episodes/episode-001/qc/qc_report.md`.
- Measured: 1350 f, 45.000 s, 1080×1920, 30 fps, −15.8 LUFS, −4.4 dBTP, narration sync ≤0.15 s.

## Episodes (Mode A; 001-006 re-voiced with narrator MB-VOICE-002, QC PASS 0 fail)
| ep | title | output |
|---|---|---|
| 001 | Why Bridges Love Triangles | episodes/episode-001/final/episode-001_A.mp4 |
| 002 | Why Levers Lift Big Loads | episodes/episode-002/final/episode-002_A.mp4 |
| 003 | Why Wide Bases Stand Tall | episodes/episode-003/final/episode-003_A.mp4 |
| 004 | Why Ramps Make Heavy Work Easier | episodes/episode-004/final/episode-004_A.mp4 |
| 005 | Why Pulleys Make Lifting Easy | episodes/episode-005/final/episode-005_A.mp4 |
| 006 | Why Rollers Beat Sliding | episodes/episode-006/final/episode-006_A.mp4 |
| 007 | The Arch That Holds | scenes built; render in progress |
| 008 | Gears Trade Speed for Force | scenes built; queued |
| 009 | The Crane That Needs a Counterweight | scenes built; queued |
| 010 | Straight Up with a Plumb Line | scenes built; queued |
| 011 | Can Wind Light a Lamp? | scenes built; queued |
| 012 | Why Concrete Needs Steel | scenes built; queued |
| 013 | Water Always Finds Its Level | scenes built; queued |
| 014 | Why Posts Need Wide Feet | scenes built; queued |
| 015 | The Paper-Thin Bridge | scenes built; queued |
| 016 | How a Wedge Splits a Block | scenes built; queued |
| 017 | A Screw Is a Twisted Ramp | scenes built; queued |
| 018 | Why Roofs Slope | scenes built; queued |
| 019 | Heavy Goes on the Bottom | scenes built; queued |
| 020 | The Biggest Build Yet (season finale) | scenes built; queued |
All include narration (Piper, provisional voice), SFX, music, captions, end card. Videos are gitignored (regenerate: `scripts/mb run episode-00N --mode A`; frames resumable).
Blender MCP: `.mcp.json` (pinned, telemetry off); connected in-session, not used in the render path.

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

## Voice
Narrator MB-VOICE-002 (Qwen3-TTS clone of Candidate D) active; see docs/VOICE_SYSTEM.md. Eps 1-6 re-voiced, assembled, QC PASS. Awaiting operator confirmation of the clone sound.
