"""Episode scene content. Define scene_N(ctx) per scene; see episodes/episode-001/scenes.py.
Frame numbers are GLOBAL."""
from __future__ import annotations
import sys
from pathlib import Path
import bpy
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from pipeline.blender import bl, characters as ch, props, stage
from pipeline.animation import clips
