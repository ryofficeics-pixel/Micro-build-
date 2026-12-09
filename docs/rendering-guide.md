# Rendering
- Mode A (local): 540×960, 12 spp, OIDN, Lanczos→1080×1920. ≈4.3 s/frame CPU ≈ 97 min/episode (measured on this container, idle).
- Mode B (quality): 1080×1920, 128 spp. Estimate ≈40 CPU-h; use GPU/cloud (not tested here).
- preview: low-res check.
- Resumable per frame (atomic rename). `scripts/mb render EP --mode A [--start N --end M --every K]`.
- Output: `episodes/EP/renders/<mode>/scene_NN/frame_#####.png` (gitignored).
