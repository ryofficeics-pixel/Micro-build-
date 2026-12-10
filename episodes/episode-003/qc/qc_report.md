# QC report — episode-003

**Result: PASS — episode may be marked complete**  (0 fail, 1 warn)

| level | check | detail |
|---|---|---|
| PASS | `video.frames` | 1350 frames (required 1350) |
| PASS | `video.duration` | 45.000s (required 45s ±0.017) |
| PASS | `video.resolution` | 1080x1920 (required 1080x1920) |
| PASS | `video.fps` | 30 fps (required 30) |
| PASS | `video.aspect` | 1080:1920 SAR 1:1 (required 9:16, square pixels) |
| PASS | `video.codec` | h264/yuv420p (required h264/yuv420p) |
| PASS | `video.decode` | decodes cleanly |
| PASS | `video.black_frames` | no black gaps |
| PASS | `video.freeze` | no frozen segments |
| PASS | `visual.blank_frames` | no blank/flat frames |
| PASS | `visual.character.s1-hook.Max` | Max vest colour (#F07832) visible in 5/5 sampled frames |
| PASS | `visual.character.s1-hook.Bob` | Bob vest colour (#4C9B58) visible in 5/5 sampled frames |
| PASS | `visual.character.s2-plan.Luna` | Luna vest colour (#347FB7) visible in 15/15 sampled frames |
| PASS | `visual.character.s2-plan.Max` | Max vest colour (#F07832) visible in 15/15 sampled frames |
| PASS | `visual.character.s3-build.Max` | Max vest colour (#F07832) visible in 12/12 sampled frames |
| PASS | `visual.character.s3-build.Luna` | Luna vest colour (#347FB7) visible in 12/12 sampled frames |
| PASS | `visual.character.s3-build.Bob` | Bob vest colour (#4C9B58) visible in 12/12 sampled frames |
| PASS | `visual.character.s4-result.Max` | Max vest colour (#F07832) visible in 8/8 sampled frames |
| PASS | `visual.character.s4-result.Luna` | Luna vest colour (#347FB7) visible in 8/8 sampled frames |
| PASS | `visual.character.s4-result.Bob` | Bob vest colour (#4C9B58) visible in 8/8 sampled frames |
| PASS | `visual.character.s5-end.Max` | Max vest colour (#F07832) visible in 5/5 sampled frames |
| PASS | `visual.character.s5-end.Luna` | Luna vest colour (#347FB7) visible in 5/5 sampled frames |
| PASS | `visual.character.s5-end.Bob` | Bob vest colour (#4C9B58) visible in 5/5 sampled frames |
| PASS | `audio.present` | aac 48000 Hz 2ch |
| PASS | `audio.duration` | audio 45.000s vs video 45s |
| PASS | `audio.sample_rate` | 48000 Hz |
| PASS | `audio.loudness` | integrated -15.8 LUFS (target -16.0 ±1.5); re-run mix |
| PASS | `audio.true_peak` | true peak -3.9 dBTP (limit -1.5); clipping risk |
| PASS | `audio.clipping` | 0 clipped samples |
| PASS | `audio.clean_ending` | audio fades out cleanly |
| PASS | `audio.sync.n1` | speech onset 0.43s vs cue 0.40s (tol 0.15s) |
| PASS | `audio.fit.n1` | line ends 4.03s, window closes 5.00s |
| PASS | `audio.music_under_voice.n1` | narration -20.0 dB vs music-in-mix -49.4 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n1` | 7 words in 3.63s = 1.93 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n1` | longest silence inside line 0.50s (max 1.2s) |
| PASS | `audio.sync.n2` | speech onset 5.33s vs cue 5.30s (tol 0.15s) |
| PASS | `audio.fit.n2` | line ends 8.00s, window closes 10.60s |
| PASS | `audio.music_under_voice.n2` | narration -20.8 dB vs music-in-mix -49.2 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n2` | 8 words in 2.70s = 2.96 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n2` | longest silence inside line 0.45s (max 1.2s) |
| PASS | `audio.sync.n3` | speech onset 10.73s vs cue 10.70s (tol 0.15s) |
| PASS | `audio.fit.n3` | line ends 12.81s, window closes 15.20s |
| PASS | `audio.music_under_voice.n3` | narration -20.0 dB vs music-in-mix -48.8 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n3` | 5 words in 2.11s = 2.37 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n3` | longest silence inside line 0.25s (max 1.2s) |
| PASS | `audio.sync.n4` | speech onset 15.53s vs cue 15.50s (tol 0.15s) |
| PASS | `audio.fit.n4` | line ends 17.67s, window closes 20.20s |
| PASS | `audio.music_under_voice.n4` | narration -20.0 dB vs music-in-mix -48.8 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n4` | 8 words in 2.17s = 3.68 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n4` | longest silence inside line 0.10s (max 1.2s) |
| PASS | `audio.sync.n5` | speech onset 20.53s vs cue 20.50s (tol 0.15s) |
| PASS | `audio.fit.n5` | line ends 23.41s, window closes 25.20s |
| PASS | `audio.music_under_voice.n5` | narration -20.0 dB vs music-in-mix -48.6 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n5` | 9 words in 2.91s = 3.10 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n5` | longest silence inside line 0.05s (max 1.2s) |
| PASS | `audio.sync.n6` | speech onset 25.53s vs cue 25.50s (tol 0.15s) |
| PASS | `audio.fit.n6` | line ends 28.54s, window closes 32.20s |
| PASS | `audio.music_under_voice.n6` | narration -20.0 dB vs music-in-mix -49.0 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n6` | 11 words in 3.04s = 3.62 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n6` | longest silence inside line 0.05s (max 1.2s) |
| PASS | `audio.sync.n7` | speech onset 32.53s vs cue 32.50s (tol 0.15s) |
| PASS | `audio.fit.n7` | line ends 34.58s, window closes 36.50s |
| PASS | `audio.music_under_voice.n7` | narration -20.0 dB vs music-in-mix -49.9 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n7` | 6 words in 2.08s = 2.89 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n7` | longest silence inside line 0.10s (max 1.2s) |
| PASS | `audio.sync.n8` | speech onset 36.83s vs cue 36.80s (tol 0.15s) |
| PASS | `audio.fit.n8` | line ends 38.71s, window closes 40.20s |
| PASS | `audio.music_under_voice.n8` | narration -20.5 dB vs music-in-mix -48.7 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n8` | 4 words in 1.91s = 2.09 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n8` | longest silence inside line 0.15s (max 1.2s) |
| PASS | `audio.sync.n9` | speech onset 40.43s vs cue 40.40s (tol 0.15s) |
| PASS | `audio.fit.n9` | line ends 43.74s, window closes 44.60s |
| PASS | `audio.music_under_voice.n9` | narration -20.0 dB vs music-in-mix -49.5 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n9` | 7 words in 3.34s = 2.09 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n9` | longest silence inside line 0.50s (max 1.2s) |
| WARN | `audio.dead_air` | longest narration gap 3.96s (max 2.5s) |
| PASS | `audio.opening_hook` | first narration at 0.4s (hook needs ≤1.0s) |
| PASS | `audio.voice_profile` | profile MB-VOICE-001 v1.0 provider=qwen3 approved=True |
| PASS | `audio.voice_consistency` | F0 Δ0.9% centroid Δ2.7% vs baseline (limits 12% / 18%) |
| PASS | `editorial.pacing` | 2.72 words/s while speaking (profile 2.2-2.9); 65 words |
| PASS | `editorial.learning_objective` | learning objective + claim check present |
| PASS | `editorial.ending` | takeaway ends at 43.744s |
| INFO | `editorial.status` | episode status is 'test-production' (prototype characters, provisional voice): not a release candidate |
| PASS | `scene.scene_01` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_02` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_03` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_04` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_05` | geometry/camera/ground-contact checks clean |
