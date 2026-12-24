# Ep 1 (v2) "The Paper Bridge": 8.0 s, 1080x1920, 30 fps

| Time | Shot | Narration |
|---|---|---|
| 0.0-2.4 | A: Bob walks out on one flat sheet; it sags under him | Could one sheet of paper hold you? |
| 2.4-4.4 | B: Luna, unimpressed | Flat? Not a chance. |
| 4.4-8.0 | C: same sheet pleated; both cross, pull-out to the desk | But fold it... and it's ten thousand times stiffer. |

**Physics**
- Paper: thin-plate equation (E 3 GPa, 0.1 mm, 80 gsm), loaded by each footstep. Feet are solved against the deflected surface.
- Pleat depth 8 mm: bending stiffness ratio about 13,000 vs flat along the span (basis of the "10,000x" line).
- Hair: strand guides with gravity, inertia, drag/wind and head/neck/shoulder collision. Hair held under the hat follows the head.
- Vests: cloth simulation. Dust drifts with the air.
- Characters weigh what a 1/25-scale person would; time is scaled so motion reads at human speed.

**Run** (`MB_V2_WORK` = work folder, assets in `$MB_V2_WORK/dl`, needs bpy, scipy, pillow):
`ph.py` > `human.py` > `gear.py` (per character) > `mocap.py` (per clip) > `build.py A|B|C` > `rend.py` > `vo.py` > `steps.py` > `finish.py`

**Credits to include when posting (CC BY 4.0 / CC BY)**
- Motion: 100STYLE dataset (Mason et al.)
- Boots by MaciekG, trousers by Mindfront (MakeHuman community)
- CC0: MPFB/MakeHuman base and other assets, Poly Haven props, textures, HDRI
