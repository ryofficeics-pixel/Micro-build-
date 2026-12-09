# Install
```
python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt
sudo apt-get install -y ffmpeg fonts-dejavu-core
scripts/mb fetch-voice          # downloads Piper en_US-amy-medium into models/ (gitignored)
.venv/bin/pytest -q             # 44 tests, ~75 s
```
Env vars (optional providers): `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID`, `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`. Never commit keys. `MB_PYTHON` overrides interpreter.

## Troubleshooting
- Eevee fails headless → expected; pipeline uses Cycles CPU.
- `bpy` import slow first time (~10 s).
- Narration "does not fit window" → shorten text or widen `at/until` in episode.toml.
- Render interrupted → rerun `scripts/mb render`; finished frames skipped.
