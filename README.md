# MICRO BUILD — 3D animation pipeline
Short-form series (Max, Luna, Bob). 45 s / 1350 f body + 3 s hook question = 48 s / 1440 f export, 1080×1920, 30 fps, 9:16.

```
scripts/mb init-episode episode-002 --title "..."
scripts/mb run episode-002 --mode A      # local CPU
scripts/mb qc episode-002
```
Stages: `validate script storyboard assets fetch-voice voice scenes render subtitles assemble qc`.
Docs: ARCHITECTURE.md, DECISIONS.md, PROJECT_STATUS.md, docs/*.
Voice: docs/VOICE_SYSTEM.md, docs/NARRATOR_PROFILE.md, docs/TTS_DEPLOYMENT.md, docs/VOICE_QUALITY_TESTS.md.
Status: pipeline works; characters are PROTOTYPES; narrator voice provisional.
