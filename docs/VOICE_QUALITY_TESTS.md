# Voice Quality Tests

## Audition (operator-selected: Candidate D) — `audition/REPORT.md`
5 Qwen3-TTS VoiceDesign candidates + Piper + Kokoro on one 53-word text. Qwen pitch range ≈ 9.5–11.4 st vs Piper 5.0 st (more expressive). Subjective choice: operator.

## Episode runs (clone narrator, 4 CPU / no GPU)
| ep | line fit (no speed-up) | QC | F0 Hz | centroid Hz |
|---|---|---|---|---|
| 001 | 9/9 | PASS 0 fail, 2 warn | 214 | 1347 |
| 002 | 9/9 | PASS 0 fail, 3 warn | 216 | 1243 |
| 003 | 9/9 | PASS 0 fail, 1 warn | 212 | 1310 |
| 004 | 9/9 | PASS 0 fail, 3 warn | 208 | 1307 |
| 005 | 9/9 | PASS 0 fail, 4 warn | 212 | 1271 |
| 006 | 9/9 | PASS 0 fail, 4 warn | 204 | 1283 |

Consistency across episodes: F0 spread 204–216 Hz, centroid 1243–1347 Hz.
Warnings: music-under-voice margin on a few short lines; dead-air gaps 2.5–4.0 s between lines (windows were tuned for Piper pacing; narration is now shorter).
Time: ≈2.7 min per 45 s episode; model load ≈23 s; RAM ≈5 GB.

## Old vs new
Old Piper (amy): F0 ≈ 202 Hz, 2.4 w/s, pitch range 5 st. New: F0 ≈ 212 Hz, pitch range ≈ 9.5 st (design clip), natural pace, no time-stretch.
Not measured: perceived quality (not listenable by the agent). Operator confirmation of the clone is pending: it is darker than Candidate D itself (centroid ≈1300 vs ≈1950 Hz).

## Not tested
Technical-term-heavy script beyond the episode texts; pronunciation dictionary only unit-tested; GPU path; rollback run (`provider.active="piper"`) not re-run after the change.

## Regression tests
`tests/test_narrator_qwen.py` (7) + existing suite: 51 pass. The worker is mocked; real synthesis is covered by the episode runs above.
