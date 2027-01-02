# QC report — episode-075

**Result: PASS — episode may be marked complete**  (0 fail, 1 warn)

| level | check | detail |
|---|---|---|
| PASS | `video.frames` | 1440 frames (required 1440 = 1350 body + 90 hook) |
| PASS | `video.duration` | 48.000s (required 48.0s ±0.017) |
| PASS | `video.resolution` | 1080x1920 (required 1080x1920) |
| PASS | `video.fps` | 30 fps (required 30) |
| PASS | `video.aspect` | 1080:1920 SAR 1:1 (required 9:16, square pixels) |
| PASS | `video.codec` | h264/yuv420p (required h264/yuv420p) |
| PASS | `video.decode` | decodes cleanly |
| PASS | `video.black_frames` | no black gaps |
| PASS | `video.freeze` | no frozen segments |
| PASS | `visual.blank_frames` | no blank/flat frames |
| PASS | `visual.character.s1-hook.Max` | Max vest colour (#F07832) visible in 5/5 sampled frames |
| PASS | `visual.character.s1-hook.Luna` | Luna vest colour (#347FB7) visible in 5/5 sampled frames |
| PASS | `visual.character.s1-hook.Bob` | Bob vest colour (#4C9B58) visible in 5/5 sampled frames |
| PASS | `visual.character.s2-plan.Luna` | Luna vest colour (#347FB7) visible in 15/15 sampled frames |
| PASS | `visual.character.s2-plan.Max` | Max vest colour (#F07832) visible in 15/15 sampled frames |
| PASS | `visual.character.s2-plan.Bob` | Bob vest colour (#4C9B58) visible in 15/15 sampled frames |
| PASS | `visual.character.s3-build.Bob` | Bob vest colour (#4C9B58) visible in 12/12 sampled frames |
| PASS | `visual.character.s3-build.Luna` | Luna vest colour (#347FB7) visible in 12/12 sampled frames |
| PASS | `visual.character.s3-build.Max` | Max vest colour (#F07832) visible in 12/12 sampled frames |
| PASS | `visual.character.s4-result.Max` | Max vest colour (#F07832) visible in 8/8 sampled frames |
| PASS | `visual.character.s4-result.Luna` | Luna vest colour (#347FB7) visible in 8/8 sampled frames |
| PASS | `visual.character.s4-result.Bob` | Bob vest colour (#4C9B58) visible in 8/8 sampled frames |
| PASS | `visual.character.s5-end.Max` | Max vest colour (#F07832) visible in 5/5 sampled frames |
| PASS | `visual.character.s5-end.Luna` | Luna vest colour (#347FB7) visible in 5/5 sampled frames |
| PASS | `visual.character.s5-end.Bob` | Bob vest colour (#4C9B58) visible in 5/5 sampled frames |
| PASS | `audio.present` | aac 48000 Hz 2ch |
| PASS | `audio.duration` | audio 48.000s vs video 48.0s |
| PASS | `audio.sample_rate` | 48000 Hz |
| PASS | `audio.loudness` | integrated -16.1 LUFS (target -16.0 ±1.5); re-run mix |
| PASS | `audio.true_peak` | true peak -3.5 dBTP (limit -1.5); clipping risk |
| PASS | `audio.clipping` | 0 clipped samples |
| PASS | `audio.clean_ending` | audio fades out cleanly |
| PASS | `audio.sync.n1` | speech onset 0.45s vs cue 0.40s (tol 0.15s) |
| PASS | `audio.fit.n1` | line ends 2.78s, window closes 5.00s |
| PASS | `audio.music_under_voice.n1` | narration -20.6 dB vs music-in-mix -49.0 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n1` | 9 words in 2.38s = 3.78 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n1` | longest silence inside line 0.40s (max 1.2s) |
| PASS | `audio.sync.n2` | speech onset 5.33s vs cue 5.30s (tol 0.15s) |
| PASS | `audio.fit.n2` | line ends 6.45s, window closes 10.60s |
| PASS | `audio.music_under_voice.n2` | narration -20.0 dB vs music-in-mix -48.5 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n2` | 4 words in 1.15s = 3.49 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n2` | longest silence inside line 0.10s (max 1.2s) |
| PASS | `audio.sync.n3` | speech onset 10.75s vs cue 10.70s (tol 0.15s) |
| PASS | `audio.fit.n3` | line ends 12.73s, window closes 15.20s |
| PASS | `audio.music_under_voice.n3` | narration -20.0 dB vs music-in-mix -48.8 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n3` | 8 words in 2.03s = 3.94 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n3` | longest silence inside line 0.05s (max 1.2s) |
| PASS | `audio.sync.n4` | speech onset 15.53s vs cue 15.50s (tol 0.15s) |
| PASS | `audio.fit.n4` | line ends 17.34s, window closes 20.20s |
| PASS | `audio.music_under_voice.n4` | narration -20.0 dB vs music-in-mix -48.9 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n4` | 5 words in 1.84s = 2.72 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n4` | longest silence inside line 0.15s (max 1.2s) |
| PASS | `audio.sync.n5` | speech onset 20.54s vs cue 20.50s (tol 0.15s) |
| PASS | `audio.fit.n5` | line ends 23.11s, window closes 25.20s |
| PASS | `audio.music_under_voice.n5` | narration -20.5 dB vs music-in-mix -49.0 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n5` | 6 words in 2.62s = 2.29 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n5` | longest silence inside line 0.35s (max 1.2s) |
| PASS | `audio.sync.n6` | speech onset 25.54s vs cue 25.50s (tol 0.15s) |
| PASS | `audio.fit.n6` | line ends 28.77s, window closes 32.20s |
| PASS | `audio.music_under_voice.n6` | narration -20.0 dB vs music-in-mix -49.2 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n6` | 10 words in 3.27s = 3.06 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n6` | longest silence inside line 0.10s (max 1.2s) |
| PASS | `audio.sync.n7` | speech onset 32.52s vs cue 32.50s (tol 0.15s) |
| PASS | `audio.fit.n7` | line ends 33.52s, window closes 36.50s |
| PASS | `audio.music_under_voice.n7` | narration -20.0 dB vs music-in-mix -49.6 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n7` | 4 words in 1.02s = 3.93 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n7` | longest silence inside line 0.00s (max 1.2s) |
| PASS | `audio.sync.n8` | speech onset 36.82s vs cue 36.80s (tol 0.15s) |
| PASS | `audio.fit.n8` | line ends 37.85s, window closes 40.20s |
| PASS | `audio.music_under_voice.n8` | narration -24.3 dB vs music-in-mix -49.5 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n8` | 4 words in 1.05s = 3.81 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n8` | longest silence inside line 0.00s (max 1.2s) |
| PASS | `audio.sync.n9` | speech onset 40.41s vs cue 40.40s (tol 0.15s) |
| PASS | `audio.fit.n9` | line ends 43.68s, window closes 44.60s |
| PASS | `audio.music_under_voice.n9` | narration -20.0 dB vs music-in-mix -49.1 dB (stem -20 dB gain, -10 dB duck); need ≥8 dB margin |
| PASS | `audio.voice_pace.n9` | 7 words in 3.28s = 2.13 w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise) |
| PASS | `audio.line_silence.n9` | longest silence inside line 0.55s (max 1.2s) |
| WARN | `audio.dead_air` | longest narration gap 4.25s (max 2.5s) |
| PASS | `audio.opening_hook` | first narration at 0.4s (hook needs ≤1.0s) |
| PASS | `hook.present` | hook 'Where should a lever pivot sit?' |
| PASS | `hook.fit` | hook voice 0.15-1.74s inside 3.0s hook; 6 words (max 8) |
| PASS | `hook.audible` | hook mix RMS -19.3 dB, peak 0.56 |
| PASS | `audio.voice_profile` | profile MB-VOICE-001 v1.0 provider=qwen3 approved=True |
| PASS | `audio.voice_consistency` | F0 Δ5.7% centroid Δ1.1% vs baseline (limits 12% / 18%) |
| PASS | `editorial.pacing` | 3.06 words/s while speaking (profile 2.2-2.9); 57 words |
| PASS | `editorial.learning_objective` | learning objective + claim check present |
| PASS | `editorial.ending` | takeaway ends at 43.684s |
| INFO | `editorial.status` | episode status is 'test-production' (prototype characters, provisional voice): not a release candidate |
| PASS | `scene.scene_01` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_02` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_03` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_04` | geometry/camera/ground-contact checks clean |
| PASS | `scene.scene_05` | geometry/camera/ground-contact checks clean |
