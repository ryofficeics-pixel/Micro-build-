# Ep 1 (v2) "The Paper Bridge": 16 s (8 s story + 8 s explainer), 1080x1920, 30 fps

| Time | Shot | Narration |
|---|---|---|
| 0.0-2.4 | A: Bob walks out on one flat sheet; it sags under him | Could one sheet of paper hold you? |
| 2.4-4.4 | B: Luna, unimpressed | Flat? Not a chance. |
| 4.4-8.0 | C: same sheet pleated; both cross, pull-out to the desk | But fold it... and it's six thousand times stiffer. |
| 8.0-10.5 | Diagram: flat sheet, 0.1 mm, sags | Flat paper is thin, so it bends. |
| 10.5-12.9 | Diagram: end view folds up, 80x taller | Folded, it stands eighty times taller. |
| 12.9-16.0 | Diagram: 80 x 80 = 6,400x, both walk across | And stiffness grows with height, squared. |

**Physics**
- Paper: thin-plate equation (E 3 GPa, 0.1 mm, 80 gsm), loaded by each footstep. Feet are solved against the deflected surface.
- Same sheet, flat vs pleated: I = A*t^2/12 vs A*d^2/12, so ratio = (d/t)^2 = (8 mm / 0.1 mm)^2 = 6,400 (about 5,800 with the plate factor 1-nu^2). Basis of "six thousand times". Ideal pleats; ignores buckling and glue-free edge effects.
- Hair: strand guides with gravity, inertia, drag/wind and head/neck/shoulder collision. Hair held under the hat follows the head.
- Vests: cloth simulation. Dust drifts with the air.
- Characters weigh what a 1/25-scale person would; time is scaled so motion reads at human speed.

**Run** (`MB_V2_WORK` = work folder, assets in `$MB_V2_WORK/dl`, needs bpy, scipy, pillow):
`ph.py` > `human.py` > `gear.py` (per character) > `mocap.py` (per clip) > `build.py A|B|C` > `rend.py` > `vo.py` > `steps.py` > `cut.py A|C` > `diagram.js` > `finish.py`

**Credits to include when posting (CC BY 4.0 / CC BY)**
- Motion: 100STYLE dataset (Mason et al.)
- Boots by MaciekG, trousers by Mindfront (MakeHuman community)
- CC0: MPFB/MakeHuman base and other assets, Poly Haven props, textures, HDRI

## Anatomy audit
`MB_V2_WORK=... python pipeline/v2/anatomy.py A|B|C` checks bone length, hip/knee/ankle/elbow/wrist/shoulder/spine/neck range, sideways knee bend, twist and joint speed on every frame.
- Shot C: 0 violations after the leg solver was changed to a one-axis knee tracking the toes, heel lift, ankle range and twist limits.
- Shot A: left ankle yaw 33.6 deg vs 30 limit on 3 frames (rendered with the earlier solver, left as is).
- Shot B: leg pose fails the knee check, but it is a head-and-shoulders close-up and the legs are out of frame. Fix before reusing that pose in a wider shot.

## Final render, 24 Dec 2026
1080x1920, 30 fps, 480 frames, 16.0 s, H.264/AAC, -15.5 LUFS, true peak -1.6 dB, no black or frozen sections. Not in git (videos are never committed).
