# Narrator voice (MB-VOICE-001, provisional)
Target: female, Asian woman, mid-30s, calm/warm/teacher-like, 2.2–2.9 wps.
Current: Piper en_US-amy-medium — US female, calm; NOT Asian-accented → `approved=false`, QC WARN `audio.voice_approved`.
Candidates (need credentials + human audition): Azure `en-SG-LunaNeural`, `en-HK-YanNeural`; ElevenLabs library voice. Adapters implemented, mock-tested only.
Swap: set `tts_provider` in episode.toml / `config/voice_profile.toml`. Fingerprint baseline: `scripts/mb qc EP --set-voice-baseline`.
