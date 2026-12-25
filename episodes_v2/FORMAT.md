# v2 episode format (37 s or longer)

**Hard rules (operator, 2026-12-24).** `pipeline/v4/finish.py` checks 1-4 and refuses to pass an episode that breaks them.
1. Animation at least 17 s, explainer at least 20 s, total at least 37 s.
2. No jittering sound, no sudden high pitch. Everything except the voice stays below about 2 kHz.
3. The first 3-4 seconds ask an engaging question or name the topic.
4. File size around 20 MB (17-22).

**Premise:** Luna and Bob are thumb-sized in a human-sized world. An everyday object is a giant obstacle. A real physical law gets them past it.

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
