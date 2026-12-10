#!/usr/bin/env bash
# One-time, free, local setup of the narrator TTS (Qwen3-TTS). No API keys, no paid services.
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PYTHON:-python3}
$PY -m venv .venv-tts
.venv-tts/bin/pip install -q --upgrade pip
.venv-tts/bin/pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu   # CPU wheels
.venv-tts/bin/pip install -q qwen-tts soundfile numpy
export HF_HOME="$PWD/models/hf"
# cache the narrator clone model (Apache-2.0, ~4.3 GB) and, only if you need to re-design the voice, the VoiceDesign model
.venv-tts/bin/python - <<'PYEOF'
from huggingface_hub import snapshot_download
snapshot_download("Qwen/Qwen3-TTS-12Hz-1.7B-Base")
print("clone model cached")
PYEOF
if [ "${WITH_DESIGN:-0}" = "1" ]; then
  .venv-tts/bin/python -c 'from huggingface_hub import snapshot_download as s; s("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign")'
fi
echo "ok. narrator reference: assets/narrator/reference.wav  (rollback: provider.active=\"piper\" in config/voice_profile.toml)"
