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
| 007 | The Arch That Holds | episodes/episode-007/final/episode-007_A.mp4 (QC PASS) |
| 008 | Gears Trade Speed for Force | episodes/episode-008/final/episode-008_A.mp4 (QC PASS) |
| 009 | The Crane That Needs a Counterweight | episodes/episode-009/final/episode-009_A.mp4 (QC PASS) |
| 010 | Straight Up with a Plumb Line | episodes/episode-010/final/episode-010_A.mp4 (QC PASS) |
| 011 | Can Wind Light a Lamp? | episodes/episode-011/final/episode-011_A.mp4 (QC PASS) |
| 012 | Why Concrete Needs Steel | episodes/episode-012/final/episode-012_A.mp4 (QC PASS) |
| 013 | Water Always Finds Its Level | episodes/episode-013/final/episode-013_A.mp4 (QC PASS) |
| 014 | Why Posts Need Wide Feet | episodes/episode-014/final/episode-014_A.mp4 (QC PASS) |
| 015 | The Paper-Thin Bridge | episodes/episode-015/final/episode-015_A.mp4 (QC PASS) |
| 016 | How a Wedge Splits a Block | episodes/episode-016/final/episode-016_A.mp4 (QC PASS) |
| 017 | A Screw Is a Twisted Ramp | render paused at 149/1350 frames (resumable) |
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

## Paused (graceful stop, 2026-12-10)
Episodes 001-016 done (rendered, voiced, assembled, QC PASS). 017-020: scenes built, renders not finished.
Resume: `for e in 017 018 019 020; do scripts/mb run episode-$e; done` (render is resumable; finished frames are kept).

## Hook intro (2026-12)
- Episodes 001–016 re-voiced/re-assembled with a 3.0 s hook question: 1440 f / 48.0 s, QC PASS (0 fail) all 16. Body still 1350 f. See DECISIONS D-013.
- Episodes 017–020 rendered with hook, QC PASS (0 fail) — all 20 episodes complete (48.0 s / 1440 f each).

## Episodes 021-060 (kit-based)
- Generated from `scripts/kit_episodes.py` via `scripts/gen_kit_episodes.py`; scenes use `pipeline/blender/kits.py` (10 parametric A/B kits).
- Episodes 061-120: specs in `scripts/kit_episodes2.py` (adds truss, arch, ramp kits); render chain in progress (resume: `for n in $(seq 61 120); do scripts/mb run $(printf "episode-%03d" $n); done`).
- Episodes 021-060 rendered, voiced, assembled, QC PASS (0 fail, 1 warn each typical); 40 kit-based A/B demos (see `pipeline/blender/kits.py`, `scripts/kit_episodes.py`). MP4s are local/attached only (gitignored; Drive upload blocked >7 MB, GitHub Releases 403). Re-run any: `scripts/mb run episode-0NN` (~100 min CPU; resumable).
