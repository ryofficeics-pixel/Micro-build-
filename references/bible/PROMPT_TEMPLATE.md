# MICRO BUILD --- AI Image & Video Prompt Template

**Document ID:** `MB-PROMPT-001`\
**Version:** 1.0

Use this template for each generated scene. Replace bracketed fields.
Attach approved character and world reference images whenever the tool
supports reference inputs.

------------------------------------------------------------------------

## A. Scene brief

-   Episode:
-   Scene number:
-   Scene duration:
-   Location:
-   Time of day:
-   Weather:
-   Characters visible:
-   Character actions:
-   Engineering action:
-   Props/equipment:
-   Camera shot:
-   Camera movement:
-   Start-frame continuity:
-   End-frame continuity:
-   Dialogue:
-   Sound effects:

## B. Prompt assembly

### 1. Canonical identity

Paste the relevant character prompt anchors from `MAX.md`, `LUNA.md` and
`BOB.md`. Include only characters visible in the shot, but keep their
approved reference images available.

### 2. Canonical world

Paste the world prompt anchor from `WORLD_BIBLE.md`.

### 3. Global visual style

"Premium stylized 3D animated-feature aesthetic, family-friendly,
expressive character animation, tactile miniature construction
environment, coherent physical interactions, cinematic lighting, smooth
motivated camera movement, vertical 9:16 composition."

### 4. Scene-specific action

"Show \[CHARACTER\] performing \[SPECIFIC ACTION\] at \[LOCATION\]. The
action begins with \[START STATE\], proceeds through \[ACTION\], and
ends with \[END STATE\]. Preserve object positions, character identity
and project progress. The engineering action must be visually coherent."

### 5. Camera

"\[SHOT TYPE\], \[CAMERA MOVEMENT\], subject clearly framed, important
action visible, no abrupt unmotivated camera changes."

### 6. Negative constraints

"No character redesign, no costume changes, no scale drift, no extra
limbs, no fused fingers, no duplicate characters, no floating tools, no
object teleportation, no impossible machinery movement, no inconsistent
site geography, no random text, no watermark, no logo."

------------------------------------------------------------------------

## C. Character continuity checklist

-   [ ] Correct character reference attached.
-   [ ] Face matches canonical reference.
-   [ ] Eye color and hairstyle match.
-   [ ] Helmet and vest colors match.
-   [ ] Body proportions match.
-   [ ] Signature prop is correct.
-   [ ] Height relationship matches the other characters.

## D. World continuity checklist

-   [ ] Correct location and site layout.
-   [ ] Correct miniature scale.
-   [ ] Correct materials and equipment.
-   [ ] Weather and lighting match adjacent scenes.
-   [ ] Construction progress is cumulative.
-   [ ] Screen direction is consistent.
-   [ ] No unexplained object changes.

## E. Generation note

AI image/video tools may not obey exact pixel measurements or hex colors
perfectly. Use the master reference images as the primary visual
identity anchor, and use this file as the written specification. For
exact geometry and color matching, use a controllable 3D or
image-editing workflow.
