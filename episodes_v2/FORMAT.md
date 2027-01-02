# v2 episode format (37 s or longer)

**Hard rules (operator, 2026-12-24).** `pipeline/v4/finish.py` checks 1-4 and refuses to pass an episode that breaks them.
1. Animation at least 17 s, explainer at least 20 s, total at least 37 s.
2. No jittering sound, no sudden high pitch. Everything except the voice stays below about 2 kHz.
3. The first 3-4 seconds ask an engaging question or name the topic.
4. File size at most 10 MB (operator, 2026-12-31; episodes up to 140 were about 20 MB).

**Premise:** Luna and Bob are thumb-sized in a human-sized world. An everyday object is a giant obstacle. A real physical law gets them past it.

## Character-led style (operator approved 2026-12-31 on Ep 147; every new or remade episode)
1. Luna or Bob has a problem, and one of them does the experiment with their own hands or body. They cause what happens; they do not watch it.
2. Story: try, fail, idea, physics solves it, both react.
3. At least one close-up of a face that reacts. People large in the picture in at least half of the animated shots; captions never on a face or on the person acting (`CAPY`).
4. Three ideas in the explainer, not six: why it failed, what changed, one number, then the home test. `GAP=.85` between lines.
5. New movement in every episode: captured clips picked for the action, never the old standing takes `ep005:K` / `ep009:U`. No two neighbouring episodes with the same story pattern, camera plan or opening.
6. The explainer uses cut-outs of this episode's own people (`run/cutout.py`, `run/cutlight.py`, folder `epNNN/cut`).
7. Posture: `posture.py` on every take. Standing people: back 8-20 degrees, neck in line. Look at the side view.
8. Clothes: `run/cloth.sh` (simulates, then `vestfix.py`). Look at the chest and shoulders at full size.
9. Never below Ep 147. Look at the whole video before sending it.

Which older episodes are remade: `REMAKE.md`.

| Part | Length | Job |
|---|---|---|
| Hook | 0-3 s | Danger on frame 0. Narrator asks the question. |
| Doubt | 2-4 s | Why the obvious way fails. |
| Physics fix | 3-5 s | Same object, used differently. Show the giant world. |
| Close-up | 3 s+ | Faces, or the law at work, from close by. |
| Explainer | 20 s+ | Animated diagram: why it failed, what changed, the law with one number, where you see it, then "Try it at home". |
| Payoff | 3-4 s | Back in the real scene. End on a question to the viewer. |

**Rules**
- One law per episode. One number, and it must be calculated and written in the episode README.
- The object that fails is the object that saves them (same paper, same spoon, same water).
- One hero per moment; max 5 words per caption; diagram readable on mute.
- The diagram reuses the rendered characters and the episode's own object.

Story arc, one-hero rule, storyboard-first and the diagram scene are adapted from ryofficeics-pixel/ai-video-studio.

Episode list: `PLAN.md`.

## Making an episode (Eps 8-30 workflow)
1. `episodes_v2/episode-NNN/`: `stage.py` (props, `SHOTS`, faces), `shots.py` (cameras), `edit_spec.py` (lines, shot order), `diagram.html` (one drawing per explainer line), `README.md` (what is calculated, what is only chosen).
2. Reuse solved takes with `cast={'Bob':('ep005:K',(x,y,z,turn),0)}`. A 4th value `'grip'` pins his hands; `carry=` moves someone with an object. A take shorter than the scene eases back through itself.
3. Prefer standing cameras: `lock=(first,last)` plus `lock_objs` renders one background plate and only the moving box. The slow push-in is added in `finish.py`. A locked shot ignores camera movement: it stands still at `cam(middle frame)`. Something that travels must fit into one still picture, so let it come towards the lens rather than cross the frame. Before the test frames run `pipeline/v4/framing.py NNN --fix`: it finds people cut by the picture edge from the solved bodies and opens the cameras.
- Before the clothes are made: `inbody.py NNN` (arms against the trunk's volume, film frames only; must say ok). Arm through the body -> `square='hands'` or `square=degrees` in the cast line (chest turns to the work, head and feet stay), then more room between body and object. Look at the pose in `peek.py` from the front as well. Arms that rise from the waist to the face drag the vest along: keep the hands at chest height and lift with the tool (Ep 65), `gap.py EP T Who` at least 7 cm while they move; `vestslip.py EP` after the clothes (runs in `v.sh`). `fxcheck.py` once after writing edit specs.
4. Glass and water: put profiles through `props.tight()`. Without the extra edge points, smooth shading turns straight glass walls black. Set `visible_shadow=False` on clear glass.
5. Narration: `pipeline/v4/vobatch.py` (TTS venv, 8-10 lines per pass, nothing else running), then `vo.py`. One line at a time beside a render takes minutes per line.
6. `pipeline/v4/run/ready.sh NNN` lays out, draws and audio-checks; `need.py` lists lines too long for their shot. `master2.sh` then builds, renders, finishes and cleans up in episode order.
7. Look at the contact sheet and at legs, hands and cloth at full size before sending: the automatic checks do not see a trouser leg that has ridden up. Hard knee bends need `INNER=.045 CQ=8 QL=16 HOLD=16` in `cloth.py`. `PATCH` + `PATCH_OBJS` re-renders just those parts.
8. Memory: two render processes plus one more Blender is the limit; not together with narration.
9. Tools in `pipeline/v4/run/` are the copies used in production; paths at their top point to the work folder.
10. Standing cameras (`cam.py`): the background picture is rendered without anything that moves. Every frame then redraws only the outlines of the moving things and of the shadows they throw (sun direction, onto whatever stands still). Glass, water and mirror-like metal stay in the background picture and are always redrawn whole, because what is seen through them changes. `grow=40` widens the outlines when things move behind glass.

## Render speed (2026-12-25)
- `cam.py` renders 40 % of the sample count in the lists (`SPP_K`), each frame with its own random pattern; the still background picture gets 40 samples. `finish.py` removes the noise with `temporal.py`: neighbours moved into place, used only where they agree.
- Measured on Ep 11 shot W against 96 samples (error, 0-255 scale): old 10 samples 1.7, new 4 samples + filter 2.0, 4 samples alone 2.3. Time per frame 14.7 s -> 7.3 s with all 4 cores.
- No help, not used: ribbon hair, fewer bounces, no light tree, faster denoiser. Fast GI changes the light (looks wrong).
- Background jobs next to a render: `nice` alone does nothing (Linux groups processes per session); write 8 to `/proc/$$/autogroup` in the job's shell. Without it frames took twice as long.
- `edit_spec.py`: the third value of a shot is the MOST frames it may use, not its last frame; `auto.py` also stops at the end of the scene.
- Standing cameras: `render.sh` renders every second frame, `between.py` computes the ones in between from both neighbours and keeps them where the two agree; elsewhere only the uncertain spots are rendered (Ep 11 X: 15 s -> 7 s, no visible difference to a full frame). Never for moving cameras.
- Shot keys: `full=True` = standing camera but the light changes, so the whole picture is rendered; `every=True` = never compute frames (one-frame flashes such as a spark).

## Checking and framing
- `run/quick.sh NNN..` builds an episode with stand-ins (green = Bob, blue = Luna), renders 2-4 small frames per shot in about a minute; `run/stk.sh NNN..` stacks the sheets. Run it on every new or changed scene.
- `run/frame.py NNN "A=7 W=6.6"` sets how many units fit across the picture. Wide shot 6.4-8.8, medium 5.6-7.8. The experiment fills most of the width.
- People stand at the sides (|x| about 2.3-3.2) or low in front (y about -2.7) under a raised camera. They must never cover the experiment.
- Clear water jets and splashes need a tint; dark episodes keep a fill light so props stay readable.
- `props.tank()`: rings near each rim keep the glass flat. Without them a wall goes black when seen from above.
- Moving light is found and reported by `cam.py`: give that shot `full=True`.

## Sound names (`edit_spec.py` FX)
step, whoosh, pop, splash, thud, chime, hum (600 Hz at most, gain .3-.8), rustle. No ticks.

## Drawings (`diagram.html`)
x 60-1020, y 420-1300, US spelling. Do not reuse names already declared in `dlib.js` (F X al at books chg cl dash disc line load play poly rect sec table arrow bg book head img init pop txt back IMG L S INK RED YEL GRN BLUE).

- Arms: `pipeline/v3/mv.py clear()` keeps free arms outside the trunk; run `pipeline/v4/armcheck.py epNNN` after every solve (r below .7 on a visible arm = look at it). Something held in front of the body: stand beside it, not behind it, and give `hold` a 5th value (elbow out, 1.8-5).
