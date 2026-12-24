# MICRO BUILD — 3D animation pipeline
Short-form series (Max, Luna, Bob). 45 s / 1350 f body + 3 s hook question = 48 s / 1440 f export, 1080×1920, 30 fps, 9:16.

```
scripts/mb init-episode episode-002 --title "..."
scripts/mb run episode-002 --mode A      # local CPU
scripts/mb qc episode-002
```
Stages: `validate script storyboard assets fetch-voice voice scenes render subtitles assemble qc`.
Docs: ARCHITECTURE.md, DECISIONS.md, PROJECT_STATUS.md, docs/*.
Voice: docs/VOICE_SYSTEM.md, docs/NARRATOR_PROFILE.md, docs/TTS_DEPLOYMENT.md, docs/VOICE_QUALITY_TESTS.md.
Status: pipeline works; characters are PROTOTYPES; narrator voice provisional.

# Human layer: anatomy, motion, biomechanics
Checked December 2026. Code: `pipeline/human/`. Status and roadmap: [PROGRESS.md](PROGRESS.md).

**Selection rule:** the videos are published, so anything whose licence forbids commercial use is out, however good it is. After that: runs on a CPU, few dependencies, fits the existing Blender rig.

## What was chosen
| Need | Component | Licence | Why |
|---|---|---|---|
| Body, skin, muscle shapes | MakeHuman via MPFB (Blender extension) | code GPL-3.0, core assets CC0 | already our rig; adult proportions, SSS skin, per-muscle shape targets; no download gate |
| Motion: walking styles | 100STYLE | CC BY 4.0 | already used in Ep 1 |
| Motion: sit, lift, bend, run, climb | CMU Mocap (GLB conversion by codepawl) | free in products, no resale of raw data | 2,426 clips, same bone names as our rig |
| Retargeting | `pipeline/v2/motion.py` + `human/limits.py` | ours | foot locking, leg IK, hinge knees and elbows |
| Physics | MuJoCo 4.2.0 | Apache-2.0 | inverse dynamics on CPU, ~30 MB, released Dec 2026 |
| Filters, solver | SciPy | BSD-3 | already used |

New runtime dependencies: **mujoco** and **scipy**. No PyTorch, no GPU, no model weights.

## Evaluation
Activity = latest package/model date or cached repository page. GitHub was not queried directly, so star counts are approximate. "n/v" = not verified.

### Body models
| Project | Activity | Licence for our use | Weights | Quality | Fit / dependencies | Decision |
|---|---|---|---|---|---|---|
| MakeHuman / MPFB | 2.0.x, active | OK | bundled, CC0 | good shape, real skin textures; muscles are shapes, not simulated | native Blender | **use** |
| Anny (Naver) | 0.6.2, Oct 2026 | code Apache-2.0, base assets CC0; package may fetch extra non-commercial assets | bundled | MakeHuman-based, differentiable, all ages | PyTorch, Warp | later: fitting a body to photos |
| MHR (Meta) | 1.2.2, Nov 2026 | Apache-2.0 | open | high; separates skeleton and flesh | PyTorch; new rig | later: with SAM 3D Body |
| SMPL / SMPL-X | pip package from 2021 | **non-commercial**; paid licence via Meshcapade | sign-up | research standard | PyTorch; new rig | reject |
| STAR | n/v | **non-commercial** | sign-up | better joints than SMPL | PyTorch | reject |
| SKEL | n/v | research; licence text n/v | sign-up | real bone skeleton inside SMPL | PyTorch | reject |

### Motion data and generation
| Project | Activity | Licence for our use | Runs here | Decision |
|---|---|---|---|---|
| CMU Mocap | dataset static; GLB conversion Nov 2026 | OK, no resale | yes | **use** |
| 100STYLE | static | CC BY 4.0, credit needed | yes | **use** |
| AMASS | static | **non-commercial**, also bars commercial training | - | reject |
| HumanML3D | static | text n/v; motion is built on AMASS | - | reject |
| LAFAN1 | static | **CC BY-NC-ND** | - | reject |
| MDM (text to motion) | last commit Oct 2025, ~4.1k stars | code MIT, but trained on HumanML3D/AMASS | GPU advised | reject |
| Kimodo SOMA-RP v1.2 (text to motion) | 2026, ~2-3k stars | model card: ready for commercial use (NVIDIA Open Model License); the SMPL-X variant is not | ~17 GB GPU, or <3 GB with the text encoder on CPU | **best text-to-motion option; needs a GPU; not tested** |
| HY-Motion 1.0 | Dec 2025 | reported to exclude EU, UK and South Korea | GPU | reject |

### Video to motion
| Project | Activity | Licence for our use | Runs here | Decision |
|---|---|---|---|---|
| MediaPipe Pose | 1.5.0, Dec 2026 | Apache-2.0 | CPU | light option; 33 points, weak depth; not tested |
| SAM 3D Body (Meta) | Dec 2025 | SAM License; secondary sources say commercial use is allowed; read the text first | GPU, gated download | **best quality option; needs a GPU; not tested** |
| MotionBERT | ~1.5k stars, last commit n/v | code Apache-2.0; training-data terms of the weights n/v | GPU advised | hold |
| GVHMR | low (3 commits in 12 months), ~2.3k stars | **non-commercial**, needs SMPL-X | GPU | reject |
| WHAM | n/v | research only, needs SMPL | GPU | reject |

### Biomechanics and retargeting
| Project | Activity | Licence | Decision |
|---|---|---|---|
| MuJoCo | 4.2.0, Dec 2026 | Apache-2.0 | **use** |
| MyoSim / MyoSuite (416-muscle body) | Dec / Nov 2026 | Apache-2.0; its motion datasets are non-commercial | next step for real muscle forces |
| OpenSim | 4.6, Apr 2026 | Apache-2.0 | reference tool; overlaps MuJoCo |
| mink (IK on MuJoCo) | 1.5.0, Dec 2026 | Apache-2.0 | optional; our IK already locks feet |
| GMR (retargeting) | 2026 | MIT | built for robots; not needed |

## Architecture
```
fetch.py    CMU clip ----------------> v2/<clip>.npz
body.py     MPFB human + muscle shapes -> human.blend
solve.py    v2/motion.py retarget  ->  limits.py  hinge joints, range limits, audit
                                   ->  biomech.py MuJoCo: joint moments, ground force, balance, effort
                                   ->  hip shift if off balance, solve again -> solved.npz
demo.py     solved.npz -> skin view | muscle-load view
check_shot.py   same checks on a finished episode shot
```
Modules exchange plain arrays: `{bone: (frames, 4, 4)}` world matrices. A new motion source only has to write the clip `.npz`; a new body only needs the same bone names. `biomech.py` and `limits.py` run without Blender.

**What the physics does.** Segment masses follow de Leva (1996). Inverse dynamics gives the total force and moment the ground must supply; that is spread over the sole points that touch the floor with push-only forces, then joint moments follow. Effort = moment / typical adult strength, and drives the muscle bulge.

## Install
```
pip install -r requirements.txt -r requirements-human.txt
```
MPFB: download the extension from https://extensions.blender.org/add-ons/mpfb/ and the CC0 packs (makehuman_system_assets, skins01, hair01, eyebrows01, eyelashes01) from https://files.makehumancommunity.org/asset_packs/ , then once:
```
python -c "import bpy; bpy.ops.extensions.package_install_files(filepath='mpfb.zip', repo='user_default', enable_on_install=True); bpy.ops.wm.save_userpref()"
```
Unpack the asset packs into the MPFB user data folder (`~/.config/blender/5.3/extensions/.user/user_default/mpfb/data`).

## Run
```
export MB_V2_WORK=/path/to/work
python pipeline/human/fetch.py lift_knees=115_07 lift_back=115_03 sit=113_15 run=09_01
python pipeline/human/body.py male human.blend
python pipeline/human/solve.py human.blend lift_knees lift.npz --load 12
python pipeline/human/solve.py human.blend sit sit.npz --seat .12 --heading 121
python pipeline/human/solve.py human.blend run run.npz --heading 90 --no-balance
python pipeline/human/demo.py human.blend lift.npz load out 8 70 2      # or: skin
python pipeline/human/check_shot.py shot.blend
pytest -q tests/test_human_biomech.py
```

## Limitations
- Muscles: visible bulge is a shape blend driven by computed load. There is no tissue, tendon or fat simulation, and no anatomical bone meshes.
- Loads are estimates for a 75 kg adult. Strength limits and the 6 cm back-muscle lever arm are textbook round numbers. Not for medical or ergonomic decisions.
- The motion is captured, then corrected; it is not generated by a physics controller, so the body cannot react to a push.
- Running looks right and its ground force has the right shape, but joint loads are **not reliable**: 30 fps is too coarse and foot locking was tuned for walking.
- Fingers stay in rest pose (not in the capture), so grips look flat.
- `--female` bodies: the builder accepts it, not tested.

## Credits
Motion: mocap.cs.cmu.edu (NSF EIA-0196217); The 100STYLE Dataset, Ian Mason (CC BY 4.0). Body: MakeHuman community. Segment data: P. de Leva, J. Biomech. 29(9), 1996.

## Sources
[SMPL-X licence](https://smpl-x.is.tue.mpg.de/modellicense.html) · [Meshcapade](https://meshcapade.com/assets/body-models) · [STAR](https://star.is.tue.mpg.de/) · [SKEL](https://skel.is.tue.mpg.de/) · [AMASS licence](https://amass.is.tue.mpg.de/license.html) · [Anny](https://pypi.org/project/anny/) · [MHR](https://pypi.org/project/mhr/) · [MPFB](https://extensions.blender.org/add-ons/mpfb/) · [Kimodo model card](https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2) · [Kimodo code](https://github.com/nv-tlabs/kimodo) · [HY-Motion](https://huggingface.co/tencent/HY-Motion-1.0) · [MDM](https://github.com/GuyTevet/motion-diffusion-model) · [SAM 3D Body](https://huggingface.co/facebook/sam-3d-body-dinov3) · [SAM License summary](https://roboflow.com/model-licenses/segment-anything-3) · [MotionBERT](https://github.com/Walter0807/MotionBERT) · [GVHMR](https://github.com/zju3dv/GVHMR) · [GVHMR weights note](https://huggingface.co/ryanrudes/gvhmr) · [WHAM](https://wham.is.tue.mpg.de/) · [LAFAN1](https://github.com/NeoZng/LAFAN) · [100STYLE](https://ianxmason.github.io/100style) · [CMU GLB](https://huggingface.co/datasets/codepawl/cmu-mocap-glb) · [MuJoCo](https://pypi.org/project/mujoco/) · [MyoSim](https://pypi.org/project/myo-sim/) · [MyoSuite](https://pypi.org/project/MyoSuite/) · [OpenSim](https://pypi.org/project/opensim/) · [GMR](https://github.com/YanjieZe/GMR/wiki) · [segment masses](https://wiki.has-motion.com/Adjusted_Zatsiorsky-Seluyanov%27s_segment_inertia_parameters)
