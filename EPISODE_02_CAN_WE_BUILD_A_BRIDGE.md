# MICRO BUILD — EPISODE 02 PRODUCTION PACKAGE
**Doc:** MB-EP02-PKG v1.0 · **Canon used:** Character & World Bible v1.0 + Production Bible v1.1 (README, MAX, LUNA, BOB, WORLD_BIBLE, STYLE_AND_CONTINUITY, PROMPT_TEMPLATE, PRODUCTION_MASTER_PROMPT)

## 0. Pre-flight notes (read first)
- **Canon read in full.** No canon conflicts found that block production.
- **Missing assets:** `/references/*.png` (MAX/LUNA/BOB masters, world master) are NOT in the repo. Prompts assume they are attached. Text anchors alone do not lock identity.
- **Ambiguity flagged:** WORLD_BIBLE "1:12 vs equipment" wording is unclear. **Production assumption:** equipment is miniature-sized for the crew: dump-truck cab roof ≈ 2 Max-heights, truck length ≈ 4 Max-heights.
- **Look-alike risk:** Max and Bob both wear yellow hats. Differentiate by vest (orange vs green), Bob's width/shortness, and props (walkie-talkie vs controller).
- **Assumption:** 24 fps, 5 clips × 5 s = 25 s, generated separately.

---

## 1. Concept development and evaluation

| Candidate | Hook | Spectacle | Simplicity | AI feasibility | Originality | Verdict |
|---|---|---|---|---|---|---|
| **Ep 02 Bridge (twisted: pebble-drop hook, cable-carriage build, remote-truck test)** | 8 | 9 | 8 | 6 | 6 | **SELECTED** |
| Ep 06 Tower that wobbles | 8 | 6 | 7 | 7 | 7 | Backup/sequel |
| Ep 25 Windy crane | 7 | 7 | 7 | 5 | 7 | Later (safety-sensitive) |
| Ep 03 Flooded site | 8 | 7 | 6 | 3 | 5 | Rejected (water physics) |

**Why Ep 02:** instantly readable problem (a gap), strongest "reveal" shape of the launch slate, one clean principle, bridge-with-truck payoff works with sound off.
**Improvements over the slate version:**
1. Towers/anchors pre-built (state A) → episode focuses on the *interesting* part: cables + deck.
2. Pebble-drop hook → depth communicated in 1 s without danger to characters.
3. Truck is **remote-controlled by Bob** → no one on an untested bridge (safety canon).
4. Last-deck-segment "closing the gap" = built-in tension beat.

## A. Episode identity
- **Episode number:** 02 · **Working title:** Can We Build a Bridge?
- **Final title:** Can Tiny Workers Bridge a Giant Gap?
- **Playlist:** Build It! · **Duration:** 25 s (600 frames @ 24 fps)
- **Characters:** Max, Luna, Bob · **Location:** Canyon site (Left Cliff base camp ↔ Right Cliff)
- **Engineering topic:** Suspension bridge load path (simplified)
- **Premise:** The crew must link two cliffs, so they hang a deck from cables, then test it with a truck.
- **Takeaway:** *In a suspension bridge, the deck hangs from cables; cables pull on the towers and anchors.*

## B. Creative evaluation
| Criterion | /10 | Note |
|---|---|---|
| First-2-second hook | 8 | Pebble falls into void; scale/danger instantly clear |
| Visual spectacle | 9 | Cable-spin + deck closing + golden reveal |
| Story clarity | 8 | Gap → plan → cables → deck → cross |
| Educational value | 8 | One principle, repeated visually and verbally |
| AI production feasibility | 6 | Cables/hangers/time-lapse are the risk; mitigated by keyframes |
| Originality | 6 | Common topic; novelty from remote-truck test + cable carriage |
| Rewatch/share potential | 7 | Satisfying closing + reveal; "which bridge next?" prompt |

## C. Story structure
- **Hook (0–5):** Pebble tips off cliff edge, falls; pull back to reveal two lonely towers and a huge gap. Max: connect the cliffs.
- **Plan (5–10):** Luna's table model: deck hangs from cables.
- **Action (10–15):** Bob launches cable carriage; main cables span the towers.
- **Complication/solution (15–20):** Hangers drop, deck grows from both towers; one gap left; last segment closes it.
- **Payoff (20–25):** Remote truck crosses; takeaway line; golden-hour reveal; end card.
- **Educational note:** Real suspension bridges are site-specific, designed by qualified engineers for loads, wind, ground. This is a simplified animation.

## D. Continuity lock
- **Location:** deep canyon; warm brown layered rock; thin blue river + mist far below.
- **Geography (immutable):** camera sees bridge axis **side-on**; **Left Cliff = frame-left (base camp)**, **Right Cliff = frame-right (destination)**. All motion (truck, carriages) goes **left → right**.
- **Gap:** ≈ 8 dump-truck lengths. Cliff tops level.
- **Time/weather:** clear. S1–S4 warm late-morning, sun frame-left, shadows fall right. S5 = golden-hour (deliberate, time-jump), same sun side.
- **Crew order (left→right, facing right):** **Bob – Luna – Max** (Max nearest the gap). At table (S2): Bob left, Luna center, Max right.
- **Height order:** Max tallest (1.00), Luna 0.977, Bob 0.954 and stockiest.
- **Costumes/props:** per canon. Max: walkie-talkie. Luna: blueprint roll + tablet. Bob: tool belt + charcoal controller (operates carriages and truck).
- **Safety:** crew always behind yellow/charcoal barrier line ≥ 2 Max-heights from edge; hard hats on; nobody on the bridge; truck remote-controlled.
- **Left Cliff props:** barrier line, orange cones, plan table, one parked yellow dump truck (yellow cab, charcoal chassis, grey bed) facing right.
- **Right Cliff:** bare rock, small road continuing right, few small round green trees, small yellow marker flag.
- **Towers:** 2 grey concrete H-frames (two legs + crossbeam), ≈ 12 Max-heights tall, one at each cliff edge. Behind each: grey concrete anchor block embedded in rock.
- **Bridge parts (final):** 2 smooth dark-steel main cables (near/far), back-stay cables tower-top → anchor block, **exactly 6 thin vertical hangers per cable**, charcoal asphalt deck with yellow edge lines and low dark railings.

### Project state per scene
| State | When | Content |
|---|---|---|
| **A** | Before S1 → end S2 | Towers + anchors + barrier/table/truck. No cables, no deck. |
| **B** | End S3 | A + main cables + back-stays. No hangers/deck. |
| **C** | End S4 | B + 6 hangers/cable + full deck + railings. |
| **D** | S5 | C, golden-hour; truck crossed to marker flag. |

### Required references
MAX/LUNA/BOB `_MASTER_FRONT` + `_3Q`; `MICRO_BUILD_WORLD_MASTER.png`; **to create:** `EP02_KEY_A.png`, `EP02_KEY_B.png`, `EP02_KEY_C.png` (bridge-state keyframes, same camera), `EP02_TRUCK.png`, `EP02_PLAN_MODEL.png`; prior-scene end frame for S2–S5.

### Keyframe stills (generate FIRST, same camera for A/B/C)
Base: *"Vertical 9:16 still, premium stylized 3D animated-feature look. EPISODE 02 SITE: a deep narrow canyon with warm brown layered rock walls, a thin blue river and soft mist far below. The camera sees the bridge axis side-on, left to right across the frame. Left Cliff (frame-left) and Right Cliff (frame-right) are flat-topped rock plateaus at the same height, separated by a gap about eight dump-truck lengths wide. Left Cliff holds the crew base: a yellow-and-charcoal safety barrier line along the edge, orange traffic cones, a portable plan table, and one parked yellow dump truck (yellow cab, charcoal chassis, grey dump bed) facing right. Right Cliff is bare rock with a small road continuing to the right, a few small round green trees and a small yellow marker flag. Two grey concrete bridge towers stand, one at each cliff edge, each an H-shaped portal frame of two vertical legs joined by a crossbeam near the top, about twelve Max-heights tall; behind each tower a grey concrete anchor block is embedded in the cliff rock. Sky pale blue with a few soft clouds. Miniature scale: truck cab roof about two Max-heights, truck length about four Max-heights. Warm late-morning sunlight from frame-left, shadows falling to the right. Camera: wide side-on view across the canyon, bridge axis horizontal, slightly low angle, gap and both cliffs fully visible, sky above. No characters. No text, no watermark."*
- **KEY A add:** "State: only the two towers and anchor blocks; no cables, no deck."
- **KEY B add:** "State: two smooth dark-steel main cables sag between tower tops, back-stay cables run from tower tops down to anchor blocks; no hangers, no deck."
- **KEY C add:** "State: main cables, back-stays, exactly 6 thin vertical hangers per cable, complete charcoal asphalt deck with yellow edge lines and low dark railings."

---

## E. Storyboard
| Sc | Time | Purpose | Visual action | Camera | Dialogue/VO | Caption | SFX/Music | End state |
|---|---|---|---|---|---|---|---|---|
| 1 | 0–5 | Hook/problem | Pebble drops off edge → reveal gap, towers, crew | Macro on pebble → pull back + rise to medium-wide | Max: "Team, we've got a big job! Connect these cliffs!" | CONNECT the cliffs! | Wind, pebble ticks, long drop, no impact; music in | A; Max points across |
| 2 | 5–10 | Plan | Luna points at table model: deck, hangers, cable, anchor | Slow push-in medium → close | Luna: "A suspension bridge. The deck hangs from cables." Max: "Let's build it!" | The DECK hangs from CABLES | Paper/plastic taps, ting per part; music builds | A; Luna hand on model |
| 3 | 10–15 | Main action | Bob presses controller; carriage trails cables tower to tower | Medium on Bob → pan right/pull back to wide | Bob: "Machine ready!" Luna: "Cables pull on towers and anchors." | Cables PULL | Servo whir, cable zip, metal ting | B |
| 4 | 15–20 | Progress/closure | Hangers drop, deck grows from both towers, last segment closes middle | Wide, slow push-in | Bob: "I've got this!" Max: "It's connected!" | One last piece… | Ratchets, clanks, final THUNK, cheer | C; Max fist pump |
| 5 | 20–25 | Payoff | Remote truck crosses; pull back to golden reveal | Wide, crane-up/pull-back | Bob: "Truck rolling!" Luna: "Cables pull. Towers push. Anchors hold." | PULL · PUSH · HOLD | Engine, tyre rumble, success chime | D; end card |

---

## F. AI VIDEO PROMPTS (copy-paste, self-contained)

### SCENE 1 — Hook (0–5 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot, no cuts.
REFERENCES TO ATTACH: MAX_MASTER_FRONT, MAX_MASTER_3Q, LUNA_MASTER_FRONT, LUNA_MASTER_3Q, BOB_MASTER_FRONT, BOB_MASTER_3Q, MICRO_BUILD_WORLD_MASTER, EP02_KEY_A (starting-state reference).
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 02 SITE: a deep narrow canyon with warm brown layered rock walls, a thin blue river and soft mist far below. The camera sees the bridge axis side-on, left to right across the frame. Left Cliff (frame-left) and Right Cliff (frame-right) are flat-topped rock plateaus at the same height, separated by a gap about eight dump-truck lengths wide. Left Cliff holds the crew base: a yellow-and-charcoal safety barrier line along the edge, orange traffic cones, a portable plan table, and one parked yellow dump truck (yellow cab, charcoal chassis, grey dump bed) facing right. Right Cliff is bare rock with a small road continuing to the right, a few small round green trees and a small yellow marker flag. Two grey concrete bridge towers stand, one at each cliff edge, each an H-shaped portal frame of two vertical legs joined by a crossbeam near the top, about twelve Max-heights tall; behind each tower a grey concrete anchor block is embedded in the cliff rock. Sky pale blue with a few soft clouds. Miniature scale: truck cab roof about two Max-heights, truck length about four Max-heights. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: A — only two concrete towers and anchor blocks exist; no cables, no deck.
OPENING FRAME: Extreme macro, low angle: a small grey pebble sits at the very lip of the Left Cliff edge, rock grain and dust sharp, a deep blurred canyon behind it.
ACTION (chronological): 0.0–1.2 s a small gust nudges the pebble over the edge; it tips and falls out of frame downward, tiny dust puff. 1.2–3.2 s camera smoothly pulls back and rises, revealing the vast canyon gap, thin river and mist far below, the two lonely concrete towers facing each other across the gap, and the Right Cliff. 3.2–5.0 s camera settles on a medium-wide frame: standing safely behind the yellow-and-charcoal barrier line on the Left Cliff, lower-left of frame, facing right toward the gap, from left to right: Bob (holding charcoal controller), Luna (blueprint roll under one arm, tablet in other hand), Max nearest the gap (walkie-talkie in one hand). Max speaks energetically with clear mouth shapes ("Team, we've got a big job! Connect these cliffs!") and sweeps one arm across the gap toward the Right Cliff; Luna and Bob look across. The parked yellow dump truck is visible behind the crew at far left.
CAMERA: Macro start, smooth pull-back with upward crane motion, ends medium-wide, side-on to bridge axis, slightly low angle; crew within central 80% width, bottom 25% kept clear for captions.
LIGHTING: warm late-morning sun from frame-left, soft shadows falling right, clear faces, soft mist below.
CONTINUITY: This is the first scene. Establish the exact site, crew order (Bob–Luna–Max) and state A.
ENDING FRAME: Crew behind barrier, Max pointing across gap, towers and empty gap fully visible. Keep composition for next scene.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No characters near or beyond the edge, no characters on any bridge, no cables, no deck, no extra towers, no extra crew members, no readable text.
```

### SCENE 2 — Plan (5–10 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot, no cuts.
REFERENCES TO ATTACH: MAX/LUNA/BOB MASTER_FRONT + 3Q, MICRO_BUILD_WORLD_MASTER, EP02_PLAN_MODEL, last frame of Scene 1.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 02 SITE: a deep narrow canyon with warm brown layered rock walls, a thin blue river and soft mist far below. The camera sees the bridge axis side-on, left to right across the frame. Left Cliff (frame-left) and Right Cliff (frame-right) are flat-topped rock plateaus at the same height, separated by a gap about eight dump-truck lengths wide. Left Cliff holds the crew base: a yellow-and-charcoal safety barrier line along the edge, orange traffic cones, a portable plan table, and one parked yellow dump truck (yellow cab, charcoal chassis, grey dump bed) facing right. Right Cliff is bare rock with a small road continuing to the right, a few small round green trees and a small yellow marker flag. Two grey concrete bridge towers stand, one at each cliff edge, each an H-shaped portal frame of two vertical legs joined by a crossbeam near the top, about twelve Max-heights tall; behind each tower a grey concrete anchor block is embedded in the cliff rock. Sky pale blue with a few soft clouds. Miniature scale: truck cab roof about two Max-heights, truck length about four Max-heights. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: A — towers and anchors only in the soft background; no cables, no deck.
OPENING FRAME: Medium shot of the portable plan table on the Left Cliff behind the barrier. On the table: a small physical scale model of a suspension bridge (two small grey towers, one smooth dark cable between them anchored at each table end, four thin vertical hangers, a charcoal deck, wooden base, no text). Behind the table, left to right: Bob, Luna (center), Max (right, nearest the gap), all in correct costume. Softly blurred behind them: the gap, the two real towers and the Right Cliff, same geography as Scene 1.
ACTION: 0.0–0.5 s Luna looks at Max and smiles. 0.5–3.5 s Luna, holding the tablet in her left hand, uses her right index finger to point in sequence at the model's deck, a hanger, the cable, a tower, then an anchor block; speaks calmly ("A suspension bridge. The deck hangs from cables."). Her gestures are slow and clear. 3.5–5.0 s Max and Bob lean in; Max gives a confident nod and says "Let's build it!"; Bob grins. Luna rests her hand on the model deck.
CAMERA: Medium shot, slow smooth push-in toward the model and Luna, ends medium-close with Luna's face and the model both clearly visible; no whip moves.
LIGHTING: warm late-morning sun from frame-left, soft shadows falling right, neutral clean look on the table.
CONTINUITY: Same costumes, same cliff, same barrier and cones, same sun direction as Scene 1. Crew has regrouped at the plan table; the dump truck is parked behind at far left, softly visible. Real bridge still state A.
ENDING FRAME: Medium-close: Luna center with hand on model deck, Max right, Bob left, all smiling.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No readable text on tablet, blueprint or model, no complex finger interlocking, no extra hands, no cables or deck on the real canyon, model not floating, no extra people.
```

### SCENE 3 — Cables (10–15 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot with a speed-ramp in the second half.
REFERENCES TO ATTACH: BOB_MASTER_FRONT + 3Q, MAX_MASTER_3Q, LUNA_MASTER_3Q, MICRO_BUILD_WORLD_MASTER, EP02_KEY_A (start), EP02_KEY_B (end target), last frame of Scene 2.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 02 SITE: a deep narrow canyon with warm brown layered rock walls, a thin blue river and soft mist far below. The camera sees the bridge axis side-on, left to right across the frame. Left Cliff (frame-left) and Right Cliff (frame-right) are flat-topped rock plateaus at the same height, separated by a gap about eight dump-truck lengths wide. Left Cliff holds the crew base: a yellow-and-charcoal safety barrier line along the edge, orange traffic cones, a portable plan table, and one parked yellow dump truck (yellow cab, charcoal chassis, grey dump bed) facing right. Right Cliff is bare rock with a small road continuing to the right, a few small round green trees and a small yellow marker flag. Two grey concrete bridge towers stand, one at each cliff edge, each an H-shaped portal frame of two vertical legs joined by a crossbeam near the top, about twelve Max-heights tall; behind each tower a grey concrete anchor block is embedded in the cliff rock. Sky pale blue with a few soft clouds. Miniature scale: truck cab roof about two Max-heights, truck length about four Max-heights. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: Start A, end B. (A thin temporary hairline guide cable is already strung between the two tower tops at the start.)
OPENING FRAME: Medium shot of Bob alone in frame, 3/4 view facing right, both hands on the small charcoal controller, standing behind the barrier line on the Left Cliff, tool belt visible; the concrete tower and canyon softly blurred behind him.
ACTION: 0.0–1.4 s Bob presses a controller button, says "Machine ready!", with a determined smile. 1.4–5.0 s camera pans right and pulls back, following his gaze, to a wide shot: a small yellow cable carriage with charcoal wheels rolls along the hairline guide from the Left tower top toward the Right tower top, trailing a dark steel main cable that settles into a smooth sagging curve over the tower tops; speed-ramp for a second pass so both parallel main cables (near and far) are in place. Back-stay cables run from each tower top down to its anchor block. At the end Luna and Max stand small at lower-left beside Bob (order Bob–Luna–Max, facing right); Luna says "Cables pull on towers and anchors."
CAMERA: Medium on Bob, smooth pan right plus pull-back to side-on wide shot; the full span, both towers and both anchor blocks visible; crew in lower-left, bottom 25% clear.
LIGHTING: warm late-morning sun from frame-left, shadows to the right, subtle glint on steel.
CONTINUITY: Same towers, anchors, cliffs, barrier, truck and sun as Scene 2. Cables must connect to tower tops and anchor blocks, not floating. No hangers or deck yet.
ENDING FRAME: State B wide — two smooth main cables spanning the towers, back-stays to anchors, no hangers, no deck, Bob lowering the controller, Max and Luna beside him.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No cables passing through towers or rock, no tangled or duplicated cables, no hangers, no deck, no floating carriage off the cable path, no one on the cables, no readable text.
```

### SCENE 4 — Deck (15–20 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot with time-lapse speed on the build.
REFERENCES TO ATTACH: MAX/LUNA/BOB MASTER_FRONT + 3Q, MICRO_BUILD_WORLD_MASTER, EP02_KEY_B (start), EP02_KEY_C (end target), last frame of Scene 3.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 02 SITE: a deep narrow canyon with warm brown layered rock walls, a thin blue river and soft mist far below. The camera sees the bridge axis side-on, left to right across the frame. Left Cliff (frame-left) and Right Cliff (frame-right) are flat-topped rock plateaus at the same height, separated by a gap about eight dump-truck lengths wide. Left Cliff holds the crew base: a yellow-and-charcoal safety barrier line along the edge, orange traffic cones, a portable plan table, and one parked yellow dump truck (yellow cab, charcoal chassis, grey dump bed) facing right. Right Cliff is bare rock with a small road continuing to the right, a few small round green trees and a small yellow marker flag. Two grey concrete bridge towers stand, one at each cliff edge, each an H-shaped portal frame of two vertical legs joined by a crossbeam near the top, about twelve Max-heights tall; behind each tower a grey concrete anchor block is embedded in the cliff rock. Sky pale blue with a few soft clouds. Miniature scale: truck cab roof about two Max-heights, truck length about four Max-heights. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: Start B (cables only), end C (hangers + full deck + railings).
OPENING FRAME: Side-on wide shot of state B: two main cables spanning the towers, no hangers, no deck. Crew at lower-left behind the barrier, left to right Bob (controller raised), Luna (tablet), Max nearest the gap (walkie-talkie), all facing right.
ACTION: 0.0–1.0 s Bob says "I've got this!" and presses the controller. 1.0–3.6 s time-lapse: two small yellow carriages roll along the main cables outward from each tower toward the middle; behind each, thin vertical hangers drop from the cables and charcoal asphalt deck segments rise and attach, so the deck grows from both towers toward the center, exactly 6 hangers per cable, until only one segment-sized gap remains mid-span. 3.6–4.4 s the last segment is lowered into the gap and locks in with a visible small settle. 4.4–5.0 s Max raises a fist and says "It's connected!"; Luna nods, Bob bounces happily. Deck gets yellow edge lines and low dark railings.
CAMERA: Locked-off wide shot with a very slow push-in; whole bridge always visible; crew in lower-left within the central 80% width.
LIGHTING: warm late-morning sun from frame-left, soft shadows to the right.
CONTINUITY: Same cliffs, towers, cables, crew order, truck, barrier and sun direction as Scene 3. Cables stay in place. Deck level equals both cliff tops so a vehicle can pass.
ENDING FRAME: State C — complete bridge, 6 hangers per cable, deck continuous cliff-to-cliff, nobody on the bridge, crew celebrating at left.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No more or fewer than 6 hangers per cable, no deck sections floating unattached, no collapsing, no characters on the bridge deck, no gaps at the ends, no cables disappearing, no readable text.
```

### SCENE 5 — Payoff (20–25 s)
```
FORMAT: Vertical 9:16, 1080x1920, 5 seconds, 24 fps, one continuous shot.
REFERENCES TO ATTACH: MAX/LUNA/BOB MASTER_FRONT + 3Q, MICRO_BUILD_WORLD_MASTER, EP02_KEY_C, EP02_TRUCK, last frame of Scene 4.
STYLE: Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition.
CHARACTER LOCKS: Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign. Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign. Height order: Max slightly tallest, Luna slightly shorter, Bob shortest and stockiest.
WORLD LOCK: Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown.
SITE LOCK: EPISODE 02 SITE: a deep narrow canyon with warm brown layered rock walls, a thin blue river and soft mist far below. The camera sees the bridge axis side-on, left to right across the frame. Left Cliff (frame-left) and Right Cliff (frame-right) are flat-topped rock plateaus at the same height, separated by a gap about eight dump-truck lengths wide. Left Cliff holds the crew base: a yellow-and-charcoal safety barrier line along the edge, orange traffic cones, a portable plan table, and one parked yellow dump truck (yellow cab, charcoal chassis, grey dump bed) facing right. Right Cliff is bare rock with a small road continuing to the right, a few small round green trees and a small yellow marker flag. Two grey concrete bridge towers stand, one at each cliff edge, each an H-shaped portal frame of two vertical legs joined by a crossbeam near the top, about twelve Max-heights tall; behind each tower a grey concrete anchor block is embedded in the cliff rock. Sky pale blue with a few soft clouds. Miniature scale: truck cab roof about two Max-heights, truck length about four Max-heights. Warm late-morning sunlight from frame-left, shadows falling to the right.
PROJECT STATE: C — complete bridge (a deliberate time jump to golden hour; same camera position and sun side).
OPENING FRAME: Side-on wide shot, golden-hour light. Crew at lower-left behind the barrier, left to right Bob (controller aimed toward the bridge), Luna, Max nearest the gap, facing right. The yellow dump truck (yellow cab, charcoal chassis, grey bed carrying a small mound of gravel, empty cab, no driver) waits at the left end of the deck.
ACTION: 0.0–0.6 s Bob says "Truck rolling!" and nudges the controller. 0.6–3.6 s the truck drives slowly across the deck from left to right, wheels in contact with the deck, hangers straight and steady, main cables smooth, no sway. 3.6–5.0 s the truck stops at the yellow marker flag on the Right Cliff; the crew cheers (arms raised); Luna says "Cables pull. Towers push. Anchors hold." Camera pulls back and rises to reveal the whole completed bridge glowing in the sunset light.
CAMERA: Wide side-on, slow upward crane/pull-back that reveals the whole bridge, canyon and Right Cliff trees; crew in lower-left; bottom 25% clear for the end card.
LIGHTING: low warm golden-hour sun from frame-left, long soft shadows to the right, warm rim light on cables, cool blue canyon shadows.
CONTINUITY: Bridge exactly as in Scene 4 (towers, cables, 6 hangers per cable, deck, railings). Same crew order and costumes, same truck, same Right Cliff details.
ENDING FRAME: Completed bridge, truck parked at the marker flag, crew cheering at lower-left, clean sky area above and clear lower area for text.
NEGATIVE: No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery movement, no inconsistent site geography, no random text, no watermark, no logo. No driver in the truck, no one on the bridge, truck not sliding or floating, no deck deformation, no changes to the bridge design, no extra vehicles, no readable text.
```

---

## G. Audio script (25.0 s)
| Time | Speaker | Line | Notes |
|---|---|---|---|
| 0.0–1.2 | — | (SFX only) | Wind, pebble ticks, long falling hush |
| 1.2–4.4 | Max | "Team, we've got a big job! Connect these cliffs!" | Energetic mid-range |
| 5.3–8.4 | Luna | "A suspension bridge. The deck hangs from cables." | Calm; "suspension" = suh-SPEN-shun |
| 8.6–9.6 | Max | "Let's build it!" | |
| 10.2–11.2 | Bob | "Machine ready!" | Playful |
| 12.8–14.6 | Luna | "Cables pull on towers and anchors." | "anchors" = AN-kerz |
| 15.3–16.3 | Bob | "I've got this!" | |
| 18.7–19.7 | Max | "It's connected!" | Joyful |
| 20.2–21.2 | Bob | "Truck rolling!" | |
| 21.8–24.2 | Luna | "Cables pull. Towers push. Anchors hold." | Pause between each phrase |
| 24.2–25.0 | — | Tagline on end card (no VO) | |

**SFX:** 0.0 wind; 0.3 pebble ticks; 1.0 deep whoosh (fall); 5.5/6.3/7.0/7.7/8.2 soft tings synced to each model part; 10.5 servo click; 11.5–14.5 cable zip + metallic hum; 15.5–19.0 ratchets, clanks, hanger drops; 18.2 final THUNK; 19.5 cheer; 20.5 truck engine; 21–23.5 steady tyre rumble on deck; 23.5 success chime.
**Music:** playful cinematic (pizzicato, light brass, soft percussion); low at 0–1.2, rises 1.2; ducked −12 dB under dialogue; swell at 18.2 and 23.5; warm resolve final 1.5 s.

## H. Captions & graphics (added in editing)
Bold clean sans-serif, white with dark outline, key word in construction yellow `#F5B82E`. Placement: lower-center, y ≈ 1180–1480 of 1920; never on faces or bridge.
| Time | Caption | Emphasis |
|---|---|---|
| 1.2–4.4 | CONNECT the cliffs! | **CONNECT** |
| 5.3–8.4 | The DECK hangs from CABLES | **DECK / CABLES** |
| 12.8–14.6 | Cables PULL on towers + anchors | **PULL** |
| 16.0–19.7 | One last piece… IT'S CONNECTED! | **CONNECTED** |
| 21.8–24.2 | PULL · PUSH · HOLD | each word on its beat |
| 24.2–25.0 | End card: logo + "Tiny Workers. Massive Creations." | |
Graphic overlays (post): S2 simple glowing arrows on the model (cable pull = up/out, tower push = down); S5 faint arrows on the real bridge synced to Luna's three words. Add small corner note at 0.0–25.0: "Simplified animation".

## I. Editing instructions
- **Order:** S1→S2→S3→S4→S5; trim 3–5 frames from each clip's start/end for AI drift; keep each at exactly 5.0 s (120 f).
- **Transitions:** S1→S2 hard cut + soft whoosh; S2→S3 hard cut on Luna's hand; S3→S4 hard cut (carriage motion carries); S4→S5 6-frame cross-dissolve with warm color shift (time jump).
- **Audio:** dialogue −6 dB peak; music −12 dB ducked under VO; SFX at timestamps above; final mix −14 LUFS.
- **Color:** match S1–S4; S5 deliberately warmer.
- **End card:** 24.2–25.0, tagline small, over the final frame, no separate black card.
- **Export:** H.264, 1080×1920, 24 fps, 12–16 Mbps, AAC 48 kHz stereo; captions burned in for master, separate SRT.
- **Alt export:** 30 fps if platform requires; keep one fps across the project.

## J. Thumbnail & publishing
**Thumbnail concept:** the finished bridge at golden hour, truck mid-span, three tiny crew at lower-left, deep canyon below. Overlay text added in post: "BRIDGE?"
**Thumbnail prompt:** `Vertical 9:16 poster, premium stylized 3D animated-feature look, golden hour. EPISODE 02 SITE: a deep narrow canyon with warm brown layered rock walls, a thin blue river and soft mist far below. The camera sees the bridge axis side-on, left to right across the frame. Left Cliff (frame-left) and Right Cliff (frame-right) are flat-topped rock plateaus at the same height, separated by a gap about eight dump-truck lengths wide. Left Cliff holds the crew base: a yellow-and-charcoal safety barrier line along the edge, orange traffic cones, a portable plan table, and one parked yellow dump truck (yellow cab, charcoal chassis, grey dump bed) facing right. Right Cliff is bare rock with a small road continuing to the right, a few small round green trees and a small yellow marker flag. Two grey concrete bridge towers stand, one at each cliff edge, each an H-shaped portal frame of two vertical legs joined by a crossbeam near the top, about twelve Max-heights tall; behind each tower a grey concrete anchor block is embedded in the cliff rock. Sky pale blue with a few soft clouds. Miniature scale: truck cab roof about two Max-heights, truck length about four Max-heights. Warm late-morning sunlight from frame-left, shadows falling to the right. State: complete suspension bridge with 6 hangers per cable, a yellow dump truck mid-span, three tiny crew figures at lower-left behind the barrier (Bob, Luna, Max, correct canon costumes, facing right), dramatic canyon depth, strong warm rim light, clean sky area at the top for text. No text, no watermark, no logo.`
**Title options:** Can Tiny Workers Bridge a Giant Gap? · How Does a Suspension Bridge Work? · Tiny Crew vs. Giant Canyon
**Recommended:** **Can Tiny Workers Bridge a Giant Gap?**
**Description:** Max, Luna and Bob connect two cliffs with a suspension bridge. Simple idea: the deck hangs from cables. Simplified animation; real bridges are designed by qualified engineers for site conditions. Tiny Workers. Massive Creations.
**Hashtags:** #MicroBuild #Engineering #Bridge #3DAnimation #STEM #Construction #Shorts
**Engagement question:** Which bridge should the crew build next — arch or truss?
**Platform notes:** TikTok — synthetic-media label per current rules; Reels — cover from S5 end frame; YouTube Shorts — add to *Build It!* playlist, classify audience honestly. Use licensed music only; no third-party watermarks.

## K. Production QC checklist
- [ ] Character references attached to every scene
- [ ] World + bridge keyframes (A/B/C) approved
- [ ] Props (controller, walkie-talkie, blueprint + tablet, truck, model) verified
- [ ] Engineering principle verified (deck hangs from cables, cables in tension, towers carry vertical load, anchors resist cable pull)
- [ ] 5 scene prompts complete
- [ ] VO generated (3 consistent voices)
- [ ] SFX + music ready
- [ ] Captions + arrow overlays done
- [ ] Faces/costumes/colors per canon; height order fixed
- [ ] Hanger count exactly 6 per cable in S4/S5
- [ ] Bridge identical between S4 end and S5
- [ ] Nobody on bridge / beyond barrier
- [ ] Screen direction left→right everywhere
- [ ] No garbled text/logos
- [ ] 9:16 export checked, captions in safe zone
- [ ] Platform package ready
**Severity:** Critical (identity, safety, bridge design drift) → regenerate. Major (cable tangles, truck slides) → regenerate if possible. Minor (small dust, minor glints) → edit/accept.

## L. Production risk report
| Risk | Scene | Mitigation |
|---|---|---|
| Cables/hangers distort, wrong count | 3, 4 | Keyframes A/B/C as start/end frames; split into 2×2.5 s clips |
| Carriage + speed-ramp incoherent | 3 | Fallback: match cut A→B (no travel), keep Bob close-up |
| Deck "growing" incoherent | 4 | Fallback: dissolve B→C in editing, keep last-segment lowering as a separate 2 s clip |
| Truck wheel slip / sway | 5 | Short side-tracking shot; truck only on the deck 3 s |
| Identity drift at small scale | 3, 4, 5 | Crew large enough in frame; regenerate on drift; face fix in editing |
| Lighting jump S4→S5 | 5 | Intentional; dissolve + color grade |
| Engineering oversimplification | all | Caption "Simplified animation"; qualified description |
**Lowest-cost alternative:** 5 keyframe stills (image-to-video 5 s each) with pans; skip carriage travel.

## M. Sequel hooks
- Ep 06/08: "Windy day" — the same bridge swaying in storm (Luna: wind matters; bridge needs design for it).
- Ep 27: arch vs suspension comparison.
