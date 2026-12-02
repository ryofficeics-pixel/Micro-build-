# MICRO BUILD — EPISODE 01 PRODUCTION PACKAGE
**Doc:** MB-EP01-PKG v1.0 · **Canon:** Character & World Bible v1.0 + Production Bible v1.1 (all files read)

## 0. Pre-flight notes
- **Missing assets:** `/references/*.png` (character masters, world master) are not in the repo. Prompts assume they are attached; text anchors alone do not lock identity.
- **Production assumptions:** 24 fps, 5 clips × 5 s = 25 s, generated separately. Miniature scale: excavator cab roof ≈ 2 Max-heights; house ≈ 14 Max-heights wide, 9 deep, 7 tall (WORLD_BIBLE "1:12" wording is ambiguous; flagged).
- **Look-alike risk:** Max and Bob both wear yellow hats. Differentiate by vest colour (orange/green), Bob's shorter, wider build and props.
- **Series link:** same crew order, sun side, left→right motion and Bob's controller as Episode 02.

---

## 1. Concept development and evaluation
| Candidate angle | Hook | Spectacle | Simplicity | AI feasibility | Originality | Verdict |
|---|---|---|---|---|---|---|
| Plain montage "build a house" (slate version) | 6 | 7 | 7 | 4 | 3 | Rejected: incoherent, generic |
| **Ghost-house hook + "wide base" soil demo + 3-stage build** | 8 | 8 | 9 | 7 | 6 | **SELECTED** |
| Max's house sinks into soft soil (failure story) | 8 | 7 | 7 | 4 | 7 | Rejected: collapse/sinking physics risky; kept as sequel |

**Improvements:** (1) A holographic blueprint-blue "ghost house" over an empty plot gives an instant visual hook and a promise of the payoff. (2) A tabletop soil-tray demo explains the principle visually in 5 s. (3) Only **three build stages** (foundation → shell → finished home), per the slate's own risk note.

## A. Episode identity
- **Episode:** 01 · **Working title:** Building a Dream House
- **Final title:** Tiny Workers Build a Dream House
- **Playlist:** Build It! · **Duration:** 25 s (600 frames @ 24 fps)
- **Characters:** Max, Luna, Bob · **Location:** Hillside building plot
- **Topic:** Foundations spread a building's weight into the ground (simplified)
- **Premise:** Max wants a dream house, Luna shows why it needs a wide foundation, and the crew builds it in three clear stages.
- **Takeaway:** *A foundation spreads a house's weight into the ground.* (Real foundations are designed for the specific soil and loads by qualified engineers.)

## B. Creative evaluation
| Criterion | /10 | Note |
|---|---|---|
| First-2-second hook | 8 | Glowing ghost house over bare ground |
| Visual spectacle | 8 | Time-lapse rise + golden-hour pullback |
| Story clarity | 9 | Empty plot → why foundation → build → home |
| Educational value | 8 | Single principle, shown by demo |
| AI production feasibility | 7 | Build stages need keyframes |
| Originality | 6 | Common topic; hologram + soil demo add identity |
| Rewatch/share potential | 7 | Satisfying transformation |

## C. Story structure
- **Hook (0–5):** Ghost-house hologram flickers over an empty plot; Max: "Let's build our dream house!"
- **Problem/plan (5–10):** Same weight on a small base sinks into soil; on a wide base it doesn't.
- **Action (10–15):** Excavator digs, concrete is poured into formwork: foundation slab.
- **Progress (15–20):** Walls, glass and roof rise.
- **Payoff (20–25):** Golden-hour reveal; lights on; takeaway.

## D. Continuity lock
- **Site:** gentle grassy hillside terrace with soft distant hills, small round green trees, a narrow dirt access road at frame-right rear.
- **Geography (immutable):** camera 3/4 view of the plot from front-left. **Plot = frame center/right.** Crew base (plan table, cones, barrier fence) = **frame-left**. Excavator parked frame-right, mixer truck arrives from frame-right rear.
- **Crew order (left→right, facing the plot):** **Bob – Luna – Max** (Max nearest the plot). At table (S2): Bob left, Luna center, Max right.
- **Time/weather:** clear. S1–S4 warm late-morning, sun from frame-left, shadows to the right. S5 golden hour (deliberate time jump), same sun side.
- **Safety:** crew behind barrier fence; hard hats on; **nobody in trench, under lifted loads, or on the machines' paths**; machines operated by Bob via controller from a safe zone.
- **Equipment (canon colours):** excavator (yellow, dark tracks, charcoal joints), mixer truck (yellow/charcoal, grey drum), mobile crane (yellow boom, charcoal chassis). No logos.
- **Final house (locked):** modern single-storey, mono-pitch charcoal roof, off-white render walls, warm timber cladding panel by the entry, large glass window wall facing camera, grey concrete patio on slab, 3 small green shrubs. No text.
- **Foundation (locked):** grey reinforced-concrete slab with thicker edge beam all around; formwork removed; neat soil backfill.

### Project state
| State | When | Content |
|---|---|---|
| **A** | Before S1 → end S2 | Flat bare plot; 4 wooden corner stakes + orange string outlining the rectangle; barrier fence, cones, plan table, parked excavator |
| **B** | End S3 | Finished grey slab with edge beam; no walls |
| **C** | End S4 | House shell: walls, glass, roof; no patio, no shrubs, no lights |
| **D** | S5 | House finished: patio, shrubs, warm window lights, golden hour |

### References
MAX/LUNA/BOB `_MASTER_FRONT` + `_3Q`; `MICRO_BUILD_WORLD_MASTER.png`; **create:** `EP01_KEY_A/B/C/D.png` (same camera), `EP01_SOIL_DEMO.png`, `EP01_EXCAVATOR.png`; prior-scene end frame.

### Keyframe stills (generate FIRST, same camera)
Base: *"Vertical 9:16 still, premium stylized 3D animated-feature look. EPISODE 01 SITE: a gentle grassy hillside terrace with soft distant hills and a few small round green trees; a narrow dirt access road at frame-right rear. The camera sees the building plot in 3/4 view from front-left: the plot is at frame center-right; the crew base is at frame-left with a portable plan table, orange traffic cones and a yellow-and-charcoal safety barrier fence; a yellow excavator (dark tracks, charcoal joints) is parked at frame-right behind the plot. The plot is a flat rectangle of warm brown soil about 14 Max-heights wide and 9 deep, outlined by four wooden corner stakes joined by orange string. Miniature scale: excavator cab roof about two Max-heights. The finished house is modern, single-storey, about 7 Max-heights tall, with a charcoal mono-pitch roof, off-white render walls, a warm timber cladding panel by the entry and a large glass window wall facing the camera, on a grey reinforced-concrete slab with a thicker edge beam. Sky pale blue with a few soft clouds. Warm late-morning sunlight from frame-left, shadows falling to the right. Camera: wide 3/4 view of the plot from front-left, plot at center-right, crew base at left, sky above. No characters. No text, no watermark."*
- **A:** "State: bare flat plot with 4 stakes and orange string."
- **B:** "State: finished grey concrete foundation slab with thicker edge beam; no walls."
- **C:** "State: house shell complete — off-white walls, timber panel, glass wall, charcoal mono-pitch roof; no patio, no shrubs."
- **D:** "State: finished house with grey patio, 3 shrubs, warm lit windows, golden-hour light."

---

## E. Storyboard
| Sc | Time | Purpose | Visual action | Camera | Dialogue/VO | Caption | SFX/Music | End state |
|---|---|---|---|---|---|---|---|---|
| 1 | 0–5 | Hook | Ghost-house hologram flickers on empty plot; Max points | Low push-in → medium-wide | Max: "Team, we've got a big job! Let's build our dream house!" | Our DREAM HOUSE! | Wind, shimmer, hum; music in | A; hologram gone |
| 2 | 5–10 | Principle | Same weight: small base sinks, wide base holds | Medium → close on tray | Luna: "A wide foundation spreads the weight into the ground." Max: "Wide base. Got it!" | WIDE base = holds | Soft thud, squish, ting | A; Luna thumbs-up on tray |
| 3 | 10–15 | Foundation | Excavator digs, concrete poured, slab sets | Medium on Bob → wide | Bob: "Machine ready!" Luna: "Steel and concrete make a strong base." | FOUNDATION first | Diesel hum, scoop, mixer pour | B |
| 4 | 15–20 | Shell | Walls, glass, roof rise by crane | Wide, slow push-in | Max: "Walls up!" Bob: "I've got this!" | Walls. Glass. Roof. | Crane whir, clunks, final THUNK | C |
| 5 | 20–25 | Payoff | Golden-hour dissolve, house lights on, pullback | Wide pull-back + rise | Luna: "The foundation carries the house's weight to the ground." Max: "Home sweet home!" | WEIGHT → GROUND | Chime, cheer, warm music | D; end card |

---

## F. AI VIDEO PROMPTS (copy-paste, self-contained)

### SCENE 1 — Hook (0–5 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot, no cuts.
REFERENCES TO ATTACH: MAX_MASTER_FRONT, MAX_MASTER_3Q, LUNA_MASTER_FRONT, LUNA_MASTER_3Q, BOB_MASTER_FRONT, BOB_MASTER_3Q, MICRO_BUILD_WORLD_MASTER, EP01_KEY_A.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 01 SITE: a gentle grassy hillside terrace with soft distant hills and a few small round green trees; a narrow dirt access road at frame-right rear. The camera sees the building plot in 3/4 view from front-left: the plot is at frame center-right; the crew base is at frame-left with a portable plan table, orange traffic cones and a yellow-and-charcoal safety barrier fence; a yellow excavator (dark tracks, charcoal joints) is parked at frame-right behind the plot. The plot is a flat rectangle of warm brown soil about 14 Max-heights wide and 9 deep, outlined by four wooden corner stakes joined by orange string. Miniature scale: excavator cab roof about two Max-heights. The finished house is modern, single-storey, about 7 Max-heights tall, with a charcoal mono-pitch roof, off-white render walls, a warm timber cladding panel by the entry and a large glass window wall facing the camera, on a grey reinforced-concrete slab with a thicker edge beam. Sky pale blue with a few soft clouds. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: A — bare flat plot with 4 wooden corner stakes and orange string; nothing built.
OPENING FRAME: Low angle at the bare plot: soil, stakes and string in sharp focus, hillside and sky behind. No characters yet.
ACTION (chronological): 0.0–1.4 s a translucent blueprint-blue holographic outline of the modern dream house (single-storey, mono-pitch roof, glass wall) flickers on above the staked rectangle, glowing with soft light lines, slight shimmer. 1.4–3.0 s camera pushes in and rises slightly to reveal the crew in the lower-left, standing behind the barrier fence facing right toward the plot, left to right: Bob (charcoal controller), Luna (blueprint roll and tablet), Max nearest the plot (walkie-talkie). 3.0–5.0 s Max speaks with clear mouth shapes ("Team, we've got a big job! Let's build our dream house!") and sweeps his open hand toward the hologram; the hologram softly fades out, leaving the bare plot. Luna and Bob smile and look at the plot.
CAMERA: Low static start, smooth push-in with slight rise, ends medium-wide 3/4 view from front-left; crew in lower-left within central 80% width; bottom 25% clear.
LIGHTING: warm late-morning sun from frame-left, soft shadows falling right; hologram gives a gentle cool-blue glow.
CONTINUITY: First scene. Establish exact site, crew order (Bob–Luna–Max) and state A.
ENDING FRAME: Bare plot visible, hologram gone, Max pointing at the plot, crew behind barrier.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No characters inside the plot, no walls, no foundation yet, no extra crew members, no readable text, hologram must contain no text.
```

### SCENE 2 — Principle (5–10 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot, no cuts.
REFERENCES TO ATTACH: MAX/LUNA/BOB MASTER_FRONT + 3Q, MICRO_BUILD_WORLD_MASTER, EP01_SOIL_DEMO, last frame of Scene 1.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 01 SITE: a gentle grassy hillside terrace with soft distant hills and a few small round green trees; a narrow dirt access road at frame-right rear. The camera sees the building plot in 3/4 view from front-left: the plot is at frame center-right; the crew base is at frame-left with a portable plan table, orange traffic cones and a yellow-and-charcoal safety barrier fence; a yellow excavator (dark tracks, charcoal joints) is parked at frame-right behind the plot. The plot is a flat rectangle of warm brown soil about 14 Max-heights wide and 9 deep, outlined by four wooden corner stakes joined by orange string. Miniature scale: excavator cab roof about two Max-heights. The finished house is modern, single-storey, about 7 Max-heights tall, with a charcoal mono-pitch roof, off-white render walls, a warm timber cladding panel by the entry and a large glass window wall facing the camera, on a grey reinforced-concrete slab with a thicker edge beam. Sky pale blue with a few soft clouds. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: A — bare staked plot softly visible in background.
OPENING FRAME: Medium shot of the portable plan table at the crew base, frame-left. On the table: a shallow tray of soft brown soil with two identical small grey weight blocks. Block 1 stands on a small narrow peg and has already sunk deep into the soil. Block 2 is held by Bob, above a wide flat grey plate lying on the soil. Behind the table, left to right: Bob, Luna (center), Max (right). Soft-blurred behind: the bare plot.
ACTION: 0.0–1.2 s Bob gently lowers Block 2 onto the wide plate; the plate stays level and the soil barely dents. 1.2–3.8 s Luna, tablet in left hand, points with her right index finger first to the sunk block, then to the wide plate, and speaks calmly ("A wide foundation spreads the weight into the ground."). 3.8–5.0 s Max looks at the demo, nods and says "Wide base. Got it!"; Luna gives a small smile and thumbs-up.
CAMERA: Medium, smooth push-in to a medium-close that shows the tray, both blocks and Luna's face; no whip moves.
LIGHTING: warm late-morning sun from frame-left, soft shadows right.
CONTINUITY: Same costumes, crew base, barrier fence, cones, parked excavator and sun direction as Scene 1.
ENDING FRAME: Medium-close: wide plate with block level, sunk block beside it, Luna's thumbs-up, Max and Bob smiling.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No readable text on tablet or blueprint, no complex finger interlocking, no extra hands, blocks must not float, no extra people, no changes to the plot.
```

### SCENE 3 — Foundation (10–15 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot with speed-ramp time-lapse in the second half.
REFERENCES TO ATTACH: BOB_MASTER_FRONT + 3Q, MAX_MASTER_3Q, LUNA_MASTER_3Q, MICRO_BUILD_WORLD_MASTER, EP01_KEY_A (start), EP01_KEY_B (end target), EP01_EXCAVATOR, last frame of Scene 2.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 01 SITE: a gentle grassy hillside terrace with soft distant hills and a few small round green trees; a narrow dirt access road at frame-right rear. The camera sees the building plot in 3/4 view from front-left: the plot is at frame center-right; the crew base is at frame-left with a portable plan table, orange traffic cones and a yellow-and-charcoal safety barrier fence; a yellow excavator (dark tracks, charcoal joints) is parked at frame-right behind the plot. The plot is a flat rectangle of warm brown soil about 14 Max-heights wide and 9 deep, outlined by four wooden corner stakes joined by orange string. Miniature scale: excavator cab roof about two Max-heights. The finished house is modern, single-storey, about 7 Max-heights tall, with a charcoal mono-pitch roof, off-white render walls, a warm timber cladding panel by the entry and a large glass window wall facing the camera, on a grey reinforced-concrete slab with a thicker edge beam. Sky pale blue with a few soft clouds. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: Start A, end B.
OPENING FRAME: Medium shot of Bob alone, 3/4 view facing right, both hands on the small charcoal controller, standing behind the barrier fence; the yellow excavator (dark tracks, charcoal joints) parked on the right behind him, the staked plot blurred in the background.
ACTION: 0.0–1.4 s Bob presses a controller button, says "Machine ready!", with a determined smile. 1.4–5.0 s the camera pans right and pulls back to a wide shot while time speeds up: the excavator swings and digs a shallow rectangular trench along the staked outline with bucket-to-ground contact; wooden formwork and a grid of steel reinforcement bars appear inside the area; a yellow-and-charcoal mixer truck with a grey drum reverses in and pours grey concrete via its chute into the formwork; the concrete levels and sets into a finished grey slab with a thicker edge beam, formwork removed, soil neatly backfilled. At the end Luna and Max stand small at lower-left beside Bob (order Bob–Luna–Max); Luna says "Steel and concrete make a strong base."
CAMERA: Medium on Bob, smooth pan-right with pull-back to a 3/4 wide view of the plot; crew lower-left; bottom 25% clear.
LIGHTING: warm late-morning sun from frame-left, shadows right.
CONTINUITY: Same site, fence, plan table, stakes, hillside and sun as Scene 2. Excavator and mixer stay on the right side and stop at the end in believable parked positions. Nobody enters the trench.
ENDING FRAME: State B — finished grey foundation slab with thick edge beam, no walls, machines parked, crew at lower-left.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No people in the trench or under machinery, no concrete placed outside formwork, no reinforcement floating, no walls yet, no machine passing through the slab, no readable text.
```

### SCENE 4 — Shell (15–20 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot with time-lapse speed on the build.
REFERENCES TO ATTACH: MAX/LUNA/BOB MASTER_FRONT + 3Q, MICRO_BUILD_WORLD_MASTER, EP01_KEY_B (start), EP01_KEY_C (end target), last frame of Scene 3.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 01 SITE: a gentle grassy hillside terrace with soft distant hills and a few small round green trees; a narrow dirt access road at frame-right rear. The camera sees the building plot in 3/4 view from front-left: the plot is at frame center-right; the crew base is at frame-left with a portable plan table, orange traffic cones and a yellow-and-charcoal safety barrier fence; a yellow excavator (dark tracks, charcoal joints) is parked at frame-right behind the plot. The plot is a flat rectangle of warm brown soil about 14 Max-heights wide and 9 deep, outlined by four wooden corner stakes joined by orange string. Miniature scale: excavator cab roof about two Max-heights. The finished house is modern, single-storey, about 7 Max-heights tall, with a charcoal mono-pitch roof, off-white render walls, a warm timber cladding panel by the entry and a large glass window wall facing the camera, on a grey reinforced-concrete slab with a thicker edge beam. Sky pale blue with a few soft clouds. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: Start B (slab only), end C (house shell).
OPENING FRAME: 3/4 wide shot of the finished grey slab, no walls. Crew at lower-left behind the barrier fence, left to right Bob (controller raised), Luna (tablet), Max nearest the plot (walkie-talkie), all facing right. A yellow mobile crane (charcoal chassis) stands at the right.
ACTION: 0.0–1.0 s Max says "Walls up!" and Bob presses the controller, saying "I've got this!". 1.0–4.2 s time-lapse: the crane lifts prefabricated off-white wall panels, a timber-clad entry panel, a large glass window wall and a charcoal mono-pitch roof section onto the slab, one after another, each lowered slowly into position, until the house shell is complete. Nobody is beneath any lifted load. 4.2–5.0 s the crane lowers its boom and settles; Max raises a fist, Luna nods, Bob bounces happily.
CAMERA: Locked 3/4 wide with a very slow push-in; whole house and crew visible.
LIGHTING: warm late-morning sun from frame-left, soft shadows right.
CONTINUITY: Same slab size and position, plot, fence, trees and sun as Scene 3. House sits fully on the slab, matching the locked house design. Mixer truck is gone from the right; excavator remains parked.
ENDING FRAME: State C — complete house shell on the slab; no patio, no shrubs, windows unlit; crew celebrating at lower-left.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No people under or near lifted loads, no walls floating off the slab, no house larger than the slab, no changed roof shape, no readable text on panels.
```

### SCENE 5 — Payoff (20–25 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot.
REFERENCES TO ATTACH: MAX/LUNA/BOB MASTER_FRONT + 3Q, MICRO_BUILD_WORLD_MASTER, EP01_KEY_C, EP01_KEY_D, last frame of Scene 4.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 01 SITE: a gentle grassy hillside terrace with soft distant hills and a few small round green trees; a narrow dirt access road at frame-right rear. The camera sees the building plot in 3/4 view from front-left: the plot is at frame center-right; the crew base is at frame-left with a portable plan table, orange traffic cones and a yellow-and-charcoal safety barrier fence; a yellow excavator (dark tracks, charcoal joints) is parked at frame-right behind the plot. The plot is a flat rectangle of warm brown soil about 14 Max-heights wide and 9 deep, outlined by four wooden corner stakes joined by orange string. Miniature scale: excavator cab roof about two Max-heights. The finished house is modern, single-storey, about 7 Max-heights tall, with a charcoal mono-pitch roof, off-white render walls, a warm timber cladding panel by the entry and a large glass window wall facing the camera, on a grey reinforced-concrete slab with a thicker edge beam. Sky pale blue with a few soft clouds. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: C → D — deliberate time jump to golden hour; same camera position and sun side.
OPENING FRAME: 3/4 wide golden-hour shot of the completed house shell; crew at lower-left behind the barrier fence, left to right Bob, Luna, Max nearest the plot, facing right.
ACTION: 0.0–1.5 s a soft warm light sweep as time passes: grey concrete patio, three small green shrubs and warm lit windows appear on the house. 1.5–3.2 s Luna says, calmly, "The foundation carries the house's weight to the ground." 3.2–5.0 s Max raises both arms and says "Home sweet home!"; Bob and Luna cheer. Camera pulls back and rises to reveal the whole house, hillside and distant hills glowing in the sunset.
CAMERA: Wide 3/4, slow upward crane/pull-back; crew lower-left; bottom 25% clear for the end card.
LIGHTING: low golden-hour sun from frame-left, long soft shadows right, warm window glow, subtle blue shadows.
CONTINUITY: House exactly as in Scene 4 plus patio, shrubs and lights only. Same slab, plot, hillside, crew order and costumes. Excavator and crane parked at right rear.
ENDING FRAME: Finished dream house at golden hour, crew cheering lower-left, clean sky above and clear area below for text.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No change to house shape, no extra buildings, no extra characters, no people on the roof, no readable text, no smoke or fire.
```

---

## G. Audio script (25.0 s)
| Time | Speaker | Line | Notes |
|---|---|---|---|
| 0.0–1.0 | — | (SFX) | Wind, hologram shimmer |
| 1.0–4.6 | Max | "Team, we've got a big job! Let's build our dream house!" | Energetic |
| 5.4–8.8 | Luna | "A wide foundation spreads the weight into the ground." | Calm; "foundation" = fown-DAY-shun |
| 9.0–9.9 | Max | "Wide base. Got it!" | |
| 10.2–11.0 | Bob | "Machine ready!" | Playful |
| 12.5–14.3 | Luna | "Steel and concrete make a strong base." | |
| 15.3–16.3 | Max | "Walls up!" | |
| 18.0–19.0 | Bob | "I've got this!" | |
| 20.4–23.4 | Luna | "The foundation carries the house's weight to the ground." | |
| 23.4–24.4 | Max | "Home sweet home!" | |
| 24.2–25.0 | — | End card (no VO) | |

**SFX:** 0.2 wind; 0.5 shimmer; 1.4 hologram hum; 5.2 soft thud (block 2); 6.0 squish (sunk block); 10.5 controller click; 11.5 engine, scoop; 12.8 mixer drum pour; 13.5 concrete settle; 15.5–19.5 crane whir, panel clunks; 19.3 final THUNK; 20.0 chime; 23.5 cheer.
**Music:** playful cinematic (pizzicato, light brass, soft drums); low at intro, builds with construction, swells at 19.3 and 23.4; ducked −12 dB under VO.

## H. Captions & graphics
Bold sans-serif, white with dark outline, key words in `#F5B82E`, lower-center y ≈ 1180–1480 of 1920.
| Time | Caption | Emphasis |
|---|---|---|
| 1.0–4.6 | Our DREAM HOUSE! | **DREAM HOUSE** |
| 5.4–8.8 | A WIDE base holds the weight | **WIDE** |
| 10.2–14.3 | FOUNDATION first | **FOUNDATION** |
| 15.3–19.0 | Walls. Glass. Roof. | each word on beat |
| 20.4–23.4 | WEIGHT → GROUND | **WEIGHT / GROUND** |
| 24.2–25.0 | End card: logo + "Tiny Workers. Massive Creations." | |
Post overlays: S2 small down-arrows on the narrow peg vs wide plate; S5 arrows from roof → walls → slab → ground on Luna's line. Corner note: "Simplified animation".

## I. Editing instructions
- **Order:** S1→S5, each trimmed to exactly 5.0 s (120 f), 3–5 frames cut from each end.
- **Transitions:** S1→S2 hard cut + soft whoosh; S2→S3 hard cut on Bob's controller; S3→S4 hard cut on matching 3/4 wide frame; S4→S5 6-frame cross-dissolve + warm grade.
- **Audio:** VO peak −6 dB, music −12 dB under VO, final mix −14 LUFS.
- **End card:** 24.2–25.0 over final frame.
- **Export:** H.264, 1080×1920, 24 fps, 12–16 Mbps, AAC 48 kHz stereo; burned-in captions + SRT.

## J. Thumbnail & publishing
**Concept:** finished golden-hour house, crew cheering, ghost-blue hologram edge-glow of the plot remembered as a faint overlay. Post text: "DREAM HOUSE?"
**Thumbnail prompt:** `Vertical 9:16 poster, premium stylized 3D animated-feature look, golden hour. EPISODE 01 SITE: a gentle grassy hillside terrace with soft distant hills and a few small round green trees; a narrow dirt access road at frame-right rear. The camera sees the building plot in 3/4 view from front-left: the plot is at frame center-right; the crew base is at frame-left with a portable plan table, orange traffic cones and a yellow-and-charcoal safety barrier fence; a yellow excavator (dark tracks, charcoal joints) is parked at frame-right behind the plot. The plot is a flat rectangle of warm brown soil about 14 Max-heights wide and 9 deep, outlined by four wooden corner stakes joined by orange string. Miniature scale: excavator cab roof about two Max-heights. The finished house is modern, single-storey, about 7 Max-heights tall, with a charcoal mono-pitch roof, off-white render walls, a warm timber cladding panel by the entry and a large glass window wall facing the camera, on a grey reinforced-concrete slab with a thicker edge beam. Sky pale blue with a few soft clouds. Warm late-morning sunlight from frame-left, shadows falling to the right. State: finished modern single-storey house with off-white walls, timber entry panel, glass wall, charcoal mono-pitch roof, grey patio, warm lit windows; three tiny crew figures at lower-left (Bob, Luna, Max, correct canon costumes, facing right) with arms raised; clean sky area at top for text. No text, no watermark, no logo.`
**Titles:** Tiny Workers Build a Dream House · Why Every House Needs a Foundation · Tiny Crew vs Empty Plot
**Recommended:** **Tiny Workers Build a Dream House**
**Description:** Max, Luna and Bob build a dream house from an empty plot. Simple idea: a foundation spreads a house's weight into the ground. Simplified animation; real foundations are designed by qualified engineers for the soil and building. Tiny Workers. Massive Creations.
**Hashtags:** #MicroBuild #Engineering #HouseBuild #3DAnimation #STEM #Construction #Shorts
**Question:** What should the crew build next — a bridge or a swimming pool?
**Platform notes:** TikTok — synthetic-media label per current rules; Reels — cover from S5 end frame; YouTube Shorts — *Build It!* playlist; classify audience honestly; licensed music only.

## K. Production QC checklist
- [ ] Character references attached to every scene
- [ ] World + keyframes A/B/C/D approved
- [ ] Props (controller, walkie-talkie, blueprint + tablet, soil tray, excavator, mixer, crane) verified
- [ ] Principle checked: wider base spreads same weight over more soil area
- [ ] 5 prompts complete; VO, SFX, music ready; captions + arrows done
- [ ] Faces/costumes per canon; height order fixed
- [ ] Slab size/house footprint identical S3→S5
- [ ] Nobody in trench or under loads
- [ ] Screen direction and crew order consistent
- [ ] No garbled text/logos
- [ ] 9:16 export checked; platform package ready
**Severity:** Critical (identity, safety, house design drift) → regenerate. Major (machine physics) → regenerate if possible. Minor → edit.

## L. Production risk report
| Risk | Scene | Mitigation |
|---|---|---|
| Too many build steps in 3.6 s | 3 | Split into 2×2.5 s clips (dig / pour) or match-cut A→B |
| House changes shape vs slab | 4, 5 | Keyframes B/C/D as start/end frames |
| Crane + loads physics | 4 | Show 2 panels + roof only; fallback dissolve B→C |
| Soil-tray demo (hands, tiny objects) | 2 | Bob only lowers the block; fallback: static tray macro with post-added arrows |
| Identity drift at small scale | 3–5 | Crew large enough; regenerate on drift |
| Engineering oversimplification | all | "Simplified animation" note; qualified description |
**Lowest-cost alternative:** 4 keyframe stills with image-to-video pans.

## M. Sequel hooks
- "The House That Sank": soft soil makes Max's house settle; a wider base fixes it.
- Ep 04 pool and Ep 13 retaining wall reuse the same site.
