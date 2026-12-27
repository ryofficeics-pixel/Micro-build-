# CLAUDE.md
- Source of truth: `references/bible/`, `PRODUCTION_MASTER_PROMPT.md`. Never redesign characters/voice silently.
- Run via `scripts/mb`; python = `.venv/bin/python` (`MB_PYTHON`).
- Tests: `.venv/bin/pytest -q`. Don't claim untested features.
- Never commit: frames, videos, *.blend, models/, .venv, keys. Credentials via env vars only.
- Episode must tile exactly 1350 frames. Narration must fit its window (fit_line errors otherwise).
- Export = 3.0 s hook question (post-only: frame 0 held + push-in, narrator voice, big caption; `hook = "..."` in episode.toml, ≤8 words, fits 2.55 s) + 1350-frame body = 1440 frames / 48.0 s. Scenes/narration timings stay on the 1350 body timeline; `config/pipeline.toml hook_s`.
- v2 (current direction): `episodes_v2/FORMAT.md`, `pipeline/v2/`; Luna + Bob only, realistic. **Hard rules: animation >=17 s + explainer >=20 s = total >=37 s; no jittery or sudden high-pitched sound; question/topic in first 3-4 s; ~20 MB.** Finish with `pipeline/v4/finish.py` (enforces them). List: `episodes_v2/PLAN.md` (target: Eps 1-255, "until the physics laws run out", operator 2026-12-27; look at every contact sheet before sending). The 1350-frame rules above are for v1 only.
- Prototype characters tagged `mb_status=PROTOTYPE-NOT-APPROVED`; don't mark production-ready.
- Branch: `ccr-1b6e8146-lxehy7`. No PR unless asked.
