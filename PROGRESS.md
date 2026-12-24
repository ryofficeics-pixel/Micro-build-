# PROGRESS: human layer
Details, licences and install: [README.md](README.md).

## Done (24 Dec 2026)
- [x] Research: 25 projects checked, 5 chosen
- [x] Reference human with 11 muscle shapes, volume-preserving skin (`body.py`, male)
- [x] Clip download and conversion (`fetch.py`)
- [x] Hinge elbows, soft wrist and neck limits, joint audit (`limits.py`)
- [x] Inverse dynamics, ground force, balance, effort (`biomech.py`), 4 tests on known physics
- [x] Skin and muscle-load renders (`demo.py`)
- [x] Same checks on episode shots (`check_shot.py`)

## Measured results
75 kg male, 12 kg box in the lifts.

| Clip | Joint faults | Mean ground force (should be ~1.00) | Peak | Off balance* | Peak low-back moment |
|---|---|---|---|---|---|
| Lift, bent knees | 0 | 1.06 BW incl. box | 2.01 BW | 33 % -> 15 % | ~280 N*m |
| Lift, bent back | 0 | 1.04 BW incl. box | 1.56 BW | 24 % -> 16 % | ~260 N*m |
| Sit and stand | 0 | 1.00 BW | 1.21 BW | 10 % (not corrected) | ~105 N*m |
| Run | **5** | 1.00 BW | 2.11 BW | 94 % of ground frames | not reliable |
| Ep 1 shot C, Bob | 0 | 1.00 BW | 1.17 BW | 51 % | - |
| Ep 1 shot C, Luna | 0 | 1.00 BW | 1.22 BW | 53 % | - |

*Frames where the centre of pressure falls outside the feet. Before the elbow fix, elbows bent up to 31 deg sideways.
The two lifts are different takes at different speeds, so they do not show which technique is safer.

## Open issues
1. Running: hip extension and ankle roll exceed range; loads unreliable.
2. Ep 1 walk: joints are fine but balance is off by up to 23 cm in fast phases. Likely causes: 30 fps sampling and feet snapped to the paper pleats. Not visible as a fall, but not yet physically exact.
3. Hands do not grip.

## Roadmap
| Step | Work | Needs |
|---|---|---|
| 1 | Use `limits.constrain` and the balance shift on Bob and Luna in Ep 2; add muscle shapes to their rigs | nothing new |
| 2 | 60 fps solving and run-tuned foot contact | nothing new |
| 3 | Finger poses for grips; twist bones for forearm and shoulder | nothing new |
| 4 | Text to motion with Kimodo SOMA-RP, retargeted by `solve.py` | GPU, licence read |
| 5 | Video to motion: MediaPipe first, SAM 3D Body for quality | CPU / GPU, licence read |
| 6 | Real muscle forces with MyoSim's 416-muscle body | nothing new, slower |
| 7 | Physics-controlled motion (balance recovery, pushes, falls) in MuJoCo | GPU for training |
