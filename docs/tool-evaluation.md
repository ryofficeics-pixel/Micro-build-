# Tool evaluation (Phase 2)

Tested = executed in this container. Reviewed = README/code read only.

| Repo | Status | Evidence | License | Decision |
|---|---|---|---|---|
| mcp-for-blender (Blender MCP) 2.5.2 | TESTED (partial) | pip-installed; addon `BlenderMCPServer.execute_command` run under headless `bpy` after `register()`: `get_scene_info` + `execute_code` OK. Without `register()` → AttributeError (`blendermcp_use_polyhaven`). Socket/MCP client path not tested. Default telemetry minimal (opt-out `DISABLE_TELEMETRY=true`) | GPL-3.0 | ADOPTED as interactive layer (`.mcp.json`, docs/blender-mcp.md). Not in the render path (pipeline is headless scripts). GPL: never vendored |
| BlendRelay | REVIEWED | README only; not run | MIT/GPL mix | REJECT: redundant with headless bpy, extra moving part |
| blender-skills | REVIEWED | README only; targets product turntables / Meshy | none stated | REJECT: no license, off-target |
| ComfyUI workflows | REVIEWED | not run (needs 24 GB+ GPU, none here) | repo MIT, models/nodes mixed | REJECT for core; optional future for concept art only (identity-drift risk vs locked bible) |
| claude-3d-harness | REVIEWED | README only; Windows-oriented | MIT | REJECT for core; ideas (QC loops) reused independently |

## Adopted
- Headless `bpy==5.3.1` (pip wheel), Cycles CPU + OIDN. Tested end-to-end (44 tests, scenes, renders).
- ffmpeg for assembly/QC. Piper (local TTS) behind adapter; ElevenLabs/Azure adapters (mock-tested only).

## Why smallest toolset
Reproducible CLI, no GUI/socket dependency, pinned, resumable, CI-able.
