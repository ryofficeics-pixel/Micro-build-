# CLAUDE.md
- Source of truth: `references/bible/`, `PRODUCTION_MASTER_PROMPT.md`. Never redesign characters/voice silently.
- Run via `scripts/mb`; python = `.venv/bin/python` (`MB_PYTHON`).
- Tests: `.venv/bin/pytest -q`. Don't claim untested features.
- Never commit: frames, videos, *.blend, models/, .venv, keys. Credentials via env vars only.
- Episode must tile exactly 1350 frames. Narration must fit its window (fit_line errors otherwise).
- Prototype characters tagged `mb_status=PROTOTYPE-NOT-APPROVED`; don't mark production-ready.
- Branch: `ccr-1b6e8146-lxehy7`. No PR unless asked.
