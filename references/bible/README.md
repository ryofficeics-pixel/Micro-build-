# MICRO BUILD --- Character & World Bible

**Version:** 1.0\
**Status:** Canonical design specification\
**Brand:** MICRO BUILD\
**Tagline:** Tiny Workers. Massive Creations.\
**Primary format:** 9:16 short-form animation, 20--30 seconds per
episode

## Purpose

This repository is the single source of truth for the visual identity of
MICRO BUILD. Every image, video, storyboard, thumbnail, and promotional
asset must follow these specifications unless a deliberate, versioned
design change is approved.

## Canonical files

  -----------------------------------------------------------------------
  File                                Authority
  ----------------------------------- -----------------------------------
  `MAX.md`                            Max's identity, anatomy, clothing,
                                      palette and pose rules

  `LUNA.md`                           Luna's identity, anatomy, clothing,
                                      palette and pose rules

  `BOB.md`                            Bob's identity, anatomy, clothing,
                                      palette and pose rules

  `WORLD_BIBLE.md`                    Scale, geography, architecture,
                                      materials, props and world rules

  `STYLE_AND_CONTINUITY.md`           Shared rendering, camera, lighting,
                                      animation and continuity rules

  `PROMPT_TEMPLATE.md`                Reusable prompt structure for
                                      image/video generation
  -----------------------------------------------------------------------

## Priority order

1.  Character files define each character's identity.
2.  `WORLD_BIBLE.md` defines the world and relative scale.
3.  `STYLE_AND_CONTINUITY.md` defines the shared visual treatment.
4.  `PROMPT_TEMPLATE.md` is an implementation template, not a source of
    new canon.

If a generated result conflicts with a canonical file, the generated
result is wrong. Regenerate or correct it; do not silently alter the
character.

## Pixel measurement convention

The canonical character design canvas is **2048 × 2048 px**, square,
transparent background, full-body three-quarter neutral pose. Pixel
measurements are target design-guide measurements, not a claim that an
image generator can reproduce exact geometry. Use the stated ratios and
silhouette first, then refine in an image editor or 3D package where
exact pixel precision is required.

For vertical production, compose the characters inside a 1080 × 1920 px
frame. Do not stretch characters to fit.

## Reference asset naming

Use these filenames consistently:

-   `MAX_MASTER_FRONT.png`
-   `MAX_MASTER_3Q.png`
-   `MAX_MASTER_SIDE.png`
-   `LUNA_MASTER_FRONT.png`
-   `LUNA_MASTER_3Q.png`
-   `LUNA_MASTER_SIDE.png`
-   `BOB_MASTER_FRONT.png`
-   `BOB_MASTER_3Q.png`
-   `BOB_MASTER_SIDE.png`
-   `MICRO_BUILD_WORLD_MASTER.png`

Store approved reference images in `/references/`. A new image becomes
canonical only after human approval and a version update.

## Change control

Do not change face shape, eye design, body proportions, costume colors,
signature equipment, height relationships, or world scale casually. Any
intentional change must: - identify the affected file and version; -
state the reason; - update all dependent prompts and reference images; -
preserve backward compatibility where possible.

## Universal negative constraints

No random costume changes, no changing eye colors, no changing character
height relationships, no photorealistic humans, no flat 2D redesign, no
extra limbs or fingers, no fused hands, no duplicate characters, no
floating tools, no unexplained scale changes, no logos or text generated
inside scenes unless explicitly requested.
