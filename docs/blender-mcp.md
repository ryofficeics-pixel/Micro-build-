# Blender MCP (mcp-for-blender 2.5.2) — interactive layer
Role: live scene inspection/iteration in a GUI Blender session. Render path stays headless `bpy` (reproducible, resumable).
Setup: install the addon from the pinned package into Blender, enable it, click Connect; `.mcp.json` registers the server (telemetry off).
Rules: GPL-3.0 → used as external tool, never vendored. Anything learned interactively must be written back into `episodes/*/scenes.py` / `pipeline/` — scenes are only valid if built by `scripts/mb scenes`.
Tested: addon handlers `get_scene_info`, `execute_code` under headless bpy after `register()`. NOT tested: socket server/GUI path, asset-download features (PolyHaven etc. disabled; licences unreviewed).
