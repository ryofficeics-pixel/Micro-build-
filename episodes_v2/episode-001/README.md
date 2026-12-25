# Ep 1 (v2) "The Paper Bridge": 38.7 s (17.0 s animation + 21.7 s explainer), 1080x1920, 30 fps

Current edit: `v4/ep.json` (shots, narration times), cameras `shots.py`, explainer `v4/diagram.html`. The table below is the first 16 s cut.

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

**Run** (`MB_V2_WORK` = work folder, assets in `$MB_V2_WORK/dl`, needs bpy, scipy, pillow; characters and motion were redone, see `pipeline/v3/`):
`v2/ph.py` > `v3/h3.py` + `v3/vest3.py` (per character) > `v3/perform.py A|B|C` (capture onto body, feet on paper) > `v3/cloth3.py shot name` > `v3/build3.py A|B|C` > `v3/rend.py` > `v2/vo.py` > `v3/steps.py` > `v3/cut.py` > `v2/diagram.js` (`V2DIR=$MB_V2_WORK/v3`) > `v3/finish.py`

**Characters** (PROTOTYPE, not approved): ordinary adult proportions. Luna: 34C / 75C (75 cm under bust, 91.6 cm bust), face features of the first render.

**Credits to include when posting**
- Motion: CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu, funded by NSF EIA-0196217); 100STYLE dataset (Mason et al., CC BY 4.0) for Luna's close-up
- Trousers by Mindfront (CC BY 4.0), boots by madmanny (CC BY), MakeHuman community
- CC0: MPFB/MakeHuman base, polo by Namuhekam, other assets, Poly Haven props, textures, HDRI

## Anatomy audit (redone version)
`pipeline/v2/anatomy.py` limits, shots A and C, every frame:
- Knees, wrists, shoulders, trunk, neck, bone length, joint speed: within limits.
- Elbow "sideways" reads 6-20 deg (limit 12) but is close to constant over time: the rig's built-in arm angle, not sideways bending.
- Hip extension reads up to -40 deg (limit -30) for Luna, total swing about 47 deg; includes the pelvis angle offset between capture and rig.
- Ankles: up to 25.5 deg (limit 25) and 33 deg yaw (limit 30) for a few frames of Bob.


## Final render (redone version)
- 16.0 s, 480 frames, 1080x1920, 30 fps, h264; -15.5 LUFS, true peak -2.6 dB. No black or frozen sections.
- Story rendered at 75 % and enlarged. Shots A, B: 32 samples. Shot C: 10 samples, about 3x faster (107 s > 35 s per frame, 2 threads). Same frame at 10 vs 32: 44 dB PSNR; frame-to-frame flicker over 3 frames equal (8.5 vs 8.6).
- Use 10 samples for wide shots; test close-ups with hair before lowering theirs.
