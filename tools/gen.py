#!/usr/bin/env python3
"""Expands compact episode data (tools/data_*.py) into full MB-PRODUCTION-001 Part 2 packages."""
import re, sys, importlib, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "episodes"

ANCH = {
 "M": "Use the exact canonical Max design: compact miniature male construction foreman, rounded-square friendly face, large warm dark-brown eyes, short dark-brown wavy fringe, warm medium-light tan skin, bright yellow hard hat, orange high-visibility vest with pale reflective strips over charcoal shirt, navy work trousers, dark brown work boots, compact charcoal walkie-talkie. Preserve the same face, silhouette, proportions, colors and costume. Do not redesign.",
 "L": "Use the exact canonical Luna design: compact miniature female engineer, softly oval friendly face, large warm chestnut-brown eyes, shoulder-length deep chestnut hair with gently curved ends and a small low ponytail, warm light-peach skin, clean white hard hat, blue high-visibility vest with pale reflective strips over light-grey shirt, charcoal work trousers, dark slate safety boots, blue engineering blueprint and charcoal tablet. Preserve face, hair, silhouette, proportions, colors and costume. Do not redesign.",
 "B": "Use the exact canonical Bob design: shortest and stockiest miniature male machinery operator, round broad-cheeked friendly face, large hazel-green eyes, short tousled dark-brown hair, warm medium-tan skin, yellow hard hat, green high-visibility vest with pale reflective strips over dark-olive shirt, dark-khaki work trousers, dark-brown safety boots, brown tool belt and compact charcoal machinery controller. Preserve face, silhouette, proportions, colors and costume. Do not redesign.",
}
NAME = {"M": "Max", "L": "Luna", "B": "Bob"}
REF = {"M": "MAX_MASTER_FRONT.png, MAX_MASTER_3Q.png", "L": "LUNA_MASTER_FRONT.png, LUNA_MASTER_3Q.png", "B": "BOB_MASTER_FRONT.png, BOB_MASTER_3Q.png"}
HEIGHT = "Height relationship (fixed): Max 100%, Luna 97.7%, Bob 95.4% — Max tallest, Bob shortest and stockiest; the differences are subtle."
WORLD = "Set the scene in the canonical MICRO BUILD miniature construction universe: premium stylized 3D animated world, tiny professional construction crew, consistent miniature scale, tactile concrete/soil/steel/timber materials, organized worksite, construction-yellow machinery with charcoal details, safety barriers and believable equipment operation. Preserve the same site layout, object scale, project progress, weather, lighting direction and screen geography across connected scenes. The completed project must match the construction shown."
STYLE = "Premium stylized 3D animated-feature aesthetic, family-friendly, expressive character animation, tactile miniature construction environment, coherent physical interactions, cinematic lighting, smooth motivated camera movement, vertical 9:16 composition. Keep key action inside the central 80% of the frame width; leave the top ~13% and bottom ~22% of the frame free of essential action (caption/interface zones)."
NEG = "No character redesign, no costume changes, no scale drift, no extra limbs, no fused fingers, no duplicate characters, no floating tools, no object teleportation, no impossible machinery or physics, no inconsistent site geography, no identity drift, no random text, no text artifacts, no captions, no watermark, no logo, no photorealistic humans, no flat 2D look."
VOICES = "Max: friendly energetic masculine mid-range. Luna: clear warm feminine mid-range, measured. Bob: playful masculine mid-range."

def ts(sec):
    return f"0:{int(sec):02d}.{int(round((sec-int(sec))*10))}"

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def lst(items, pre="- "):
    return "\n".join(pre + i for i in items)

def build(e):
    n = e["num"]; L = []
    a = L.append
    vis_all = "".join(sorted(set("".join(s["vis"] for s in e["scenes"])), key="MLB".index))
    mc = ", ".join(NAME[c] for c in vis_all)
    a(f"# MICRO BUILD — Episode {n}: {e['final']}\n")
    a("> Production package per `MB-PRODUCTION-001` Part 2 (sections A–L). Canon files (MAX, LUNA, BOB, WORLD_BIBLE, STYLE_AND_CONTINUITY, PROMPT_TEMPLATE) govern; nothing here redesigns canon.\n")
    a("## A. Episode identity\n")
    a(f"- Episode number: {n}\n- Working title: {e['working']}\n- Final title: {e['final']}\n- Series/playlist: {e['series']}\n- Duration: 25 s (5 scenes × 5 s)\n- Main characters: {mc}\n- Location: {e['loc']}\n- Engineering topic: {e['topic']}\n- Story engine: {e['engine']}\n- One-sentence premise: {e['premise']}\n- Intended audience takeaway: {e['take']}\n")
    a("## B. Creative evaluation\n")
    a("| Criterion | Score | Note |\n|---|---:|---|")
    crit = ["First-two-second hook","Visual spectacle","Story clarity","Educational value","AI production feasibility","Originality","Rewatch/share potential"]
    for c,(s,note) in zip(crit, e["scores"]):
        a(f"| {c} | {s}/10 | {note} |")
    avg = sum(s for s,_ in e["scores"])/7
    a(f"\nAverage {avg:.1f}/10. {e['improve']}\n")
    a("## C. Story structure\n")
    st = e["story"]
    for k,lab in [("hook","Opening hook"),("problem","Problem"),("plan","Discovery / plan"),("action","Construction / action"),("complication","Complication"),("solution","Solution"),("payoff","Payoff"),("take","Educational takeaway")]:
        a(f"- **{lab}:** {st[k]}")
    a("\nStands alone: no prior episode needed." + (f" Optional callback: {e['callback']}" if e.get("callback") else "") + "\n")
    c = e["cont"]
    a("## D. Continuity lock\n")
    a(f"- **Location layout:** {c['layout']}\n- **Time and weather:** {c['time']}\n- **Lighting direction:** {c['light']}\n- **Ground and background:** {c['ground']}\n- **Visible characters:** {mc}\n- **Costume and props:** canonical costumes only (hard hats on, vests on, boots on). " + c["props"] + f"\n- **Equipment used:** {c['equip']}\n- **Screen direction / camera geography:** {c['dir']}\n- **Project condition before Scene 1:** {c['start']}")
    for i,s in enumerate(e["scenes"],1):
        a(f"- **After Scene {i}:** {s['end']}")
    a(f"- **Final project condition:** {c['final']}\n")
    a("## E. Scene-by-scene storyboard\n")
    a("| Scene | Time | Purpose | Visual action | Camera | Dialogue/VO | On-screen caption | SFX/Music | End state |\n|---|---|---|---|---|---|---|---|---|")
    for i,s in enumerate(e["scenes"],1):
        t0=(i-1)*5
        s.setdefault("action_short", s["action"].split(". ")[0].rstrip(".")+".")
        d = "<br>".join(f"**{NAME[sp]}:** “{ln}”" for sp,ln in s["dlg"]) or "— (visual only)"
        a(f"| {i} | {t0}–{t0+5} s | {s['purpose']} | {s['action_short']} | {s['camera']} | {d} | {s['cap'][0]} | {s['sfx']} | {s['end']} |")
    a("")
    a("## F. AI video prompts — one per scene\n")
    a("Each prompt is self-contained. Format: 9:16, 5 s, 24 fps (24 fps used for the whole project), 1080×1920 target. Regenerate freely; QC per section K.\n")
    for i,s in enumerate(e["scenes"],1):
        vis = s["vis"]
        prev = e["scenes"][i-2]["end"] if i>1 else c["start"]
        refs = ", ".join(REF[x] for x in vis) + ", MICRO_BUILD_WORLD_MASTER.png" + (f", {e['propref']}" if e.get("propref") else "") + (f", final frame of Scene {i-1} clip (use as start frame/image reference)" if i>1 else "")
        locks = "\n".join(f"  [{NAME[x]}] {ANCH[x]}" for x in vis)
        light = s.get("light", c["light"])
        contn = (f"Scene starts from the exact end state of the previous scene: {prev} " if i>1 else "First scene: establish the project and site geography exactly as follows: ") + f"Site: {c['layout']} Time/weather: {c['time']} Keep screen direction: {c['dir']} Keep unchanged: costumes, character heights, site geography, equipment positions unless moved in this scene. " + s.get("cont","")
        a(f"### Scene {i} prompt ({(i-1)*5}–{i*5} s) — {s['purpose']}\n")
        a("```text")
        a(f"FORMAT: Vertical 9:16, 5 seconds, 24 fps, 1080x1920.")
        a(f"REFERENCES TO ATTACH: {refs}.")
        a(f"CHARACTER LOCKS (visible characters only: {', '.join(NAME[x] for x in vis)}):\n{locks}\n  {HEIGHT if len(vis)>1 else 'Single character in shot; keep canonical proportions.'}")
        a(f"WORLD LOCK: {WORLD}")
        a(f"STYLE: {STYLE}")
        a(f"OPENING FRAME: {s.get('start', prev)}")
        a(f"ACTION (chronological): {s['action']}")
        a(f"CAMERA: {s['camera']}")
        a(f"LIGHTING: {light}")
        a(f"CONTINUITY: {contn.strip()}")
        a(f"ENDING FRAME: {s['end']}")
        a(f"NEGATIVE PROMPT: {NEG} {e.get('neg','')}".strip())
        a("```\n")
    a("## G. Audio script\n")
    a("**Voices:** " + VOICES + "\n")
    a("| Timestamp | Speaker | Line |\n|---|---|---|")
    for i,s in enumerate(e["scenes"],1):
        t0=(i-1)*5
        for k,(sp,ln) in enumerate(s["dlg"]):
            a(f"| {ts(t0+0.5+k*2.3)} | {NAME[sp]} | {ln} |")
    a("")
    a(f"**Pronunciation notes:** {e['pron']}\n")
    a("**Sound effects by timestamp:**")
    for i,s in enumerate(e["scenes"],1):
        a(f"- {(i-1)*5}–{i*5} s: {s['sfx']}")
    a(f"\n**Music:** {e['music']} Duck music 6–8 dB under dialogue; swell only in the final 3 seconds (payoff).\n")
    a("**Pauses:** leave ≥0.6 s of dialogue-free picture after every visual change that carries the story (the reveal beats), so the idea is readable with sound off.\n")
    a("## H. Caption and graphics plan\n")
    a("| Time | Caption | Emphasis (construction yellow `#F5B82E`) | Placement |\n|---|---|---|---|")
    for i,s in enumerate(e["scenes"],1):
        t0=(i-1)*5
        a(f"| {ts(t0+0.4)}–{ts(t0+4.4)} | {s['cap'][0]} | {s['cap'][1]} | Centered, lower-middle safe zone (≈y 1150–1450 px of 1920); move up if it covers action |")
    a("\nStyle per `STYLE_AND_CONTINUITY.md` §8: bold clean sans-serif, white with dark outline/shadow, yellow key word. Added in editing only. " + (f"Graphics: {e['graphics']}" if e.get('graphics') else "") + "\n")
    a("## I. Editing instructions\n")
    a(f"- **Clip order:** Scene 1 → 2 → 3 → 4 → 5.\n- **Trim points:** trim ~0.2 s from the head and tail of each clip if the model drifts at the edges; keep each beat ≥ 4.6 s; total 25 s ±1 s.\n- **Transitions:** clean hard cuts. {e['match']}\n- **SFX placement:** align impact sounds to the visible contact frame; place ambience bed under all scenes.\n- **Music ducking:** −6 to −8 dB under every dialogue line; release 0.3 s after each line.\n- **Caption timing:** per section H; hold each ≥ 1.2 s and ≤ 4 s.\n- **End card:** MICRO BUILD logo + tagline “Tiny Workers. Massive Creations.” overlaid on the last 1.5 s of Scene 5 (added in post; no extra runtime).\n- **Export:** 1080×1920, 24 fps, H.264 MP4, ~12–16 Mbps, AAC stereo 48 kHz, dialogue ≈ −14 LUFS integrated; no third-party watermarks.\n")
    p = e["pub"]
    a("## J. Thumbnail and publishing package\n")
    a(f"- **Thumbnail concept:** {p['thumb']}\n- **Thumbnail image prompt:**\n\n```text\nVertical 9:16 key art. {p['thumb_prompt']} Characters: " + " ".join(f"[{NAME[x]}] {ANCH[x]}" for x in p['thumb_vis']) + f" {WORLD} {STYLE} No text, no logo, no watermark; titles are added in post.\n```\n")
    a("- **Short title options:**\n" + lst([f"{i+1}. {t}" for i,t in enumerate(p['titles'])], "  ") )
    a(f"- **Recommended title:** {p['titles'][p['rec']]}\n- **Short description:** {p['desc']}\n- **Hashtags:** #MicroBuild #Engineering #3DAnimation #STEM {p['tags']}\n- **Engagement question:** {p['q']}\n")
    a("**Platform notes**\n")
    a(f"- **TikTok:** Hook frame = Scene 1 first 2 s. Enable the platform's AI-generated-content label. Confirm audience designation honestly (family-friendly ≠ automatically “made for kids”). Use licensed/original music only. Post cut: 25 s master, caption {p['tags'].split()[0]} first.\n- **Instagram Reels:** Same master; add the AI-generated label where offered; keep captions inside the Reels safe zone (bottom ~22% reserved for UI). Cover frame = thumbnail art.\n- **YouTube Shorts:** Title ≤ 60 chars, add #Shorts, disclose altered/synthetic content in the upload flow, pick the audience setting per YouTube's current rules, add to playlist “{e['series']}”.\n- All: Follow each platform's current monetization, synthetic-media and music-rights rules; do not use misleading titles or engagement bait.\n")
    a("## K. Production checklist\n")
    for t in ["Character references ready (Max, Luna, Bob — approved masters).","World reference ready (`MICRO_BUILD_WORLD_MASTER.png`)."+(f" Episode set reference: {e['propref']}." if e.get('propref') else ""),"Props and equipment references ready: "+e["cont"]["equip"],"Story and engineering principle checked (see section L facts).","Five scene prompts complete.","Voice-over recorded/generated.","Sound effects and music ready.","Captions prepared.","Continuity QC passed (identity, costume, heights, scale, project progress, screen direction).","9:16 export checked.","Platform upload package ready."]:
        a(f"- [ ] {t}")
    a("")
    r = e["risks"]
    a("## L. Production risk report\n")
    a(f"- **Scenes most likely to fail generation:** {r['fail']}\n- **Character interactions that may distort:** {r['distort']}\n- **Difficult machinery / physics:** {r['physics']}\n- **Continuity risks:** {r['cont']}\n- **Possible factual/engineering errors to avoid:** {r['facts']}\n- **Lower-cost alternative shots:** {r['cheap']}\n- **Simplest visual solution preserving the story:** {r['simple']}\n- **Safety framing:** {e['safety']}\n- **Fact-check status:** principle is textbook-level and stated in qualified language; verify any added number, material or code claim before finalizing. No specifications, capacities or guarantees are stated.\n")
    return "\n".join(L)

def main():
    mods = sys.argv[1:] or ["data_a","data_b","data_c"]
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    eps=[]
    for m in mods:
        eps += importlib.import_module(m).EPISODES
    d={}
    for e in eps: d[e["num"]]=e   # later modules override earlier ones
    eps=sorted(d.values(), key=lambda x:x["num"])
    OUT.mkdir(exist_ok=True)
    for e in eps:
        for i,s in enumerate(e["scenes"]):
            for sp,ln in s["dlg"]:
                assert len(ln.split())<=11, (e["num"],i+1,ln)
            assert len(s["dlg"])<=2
        assert len(e["scenes"])==5 and len(e["scores"])==7
        (OUT/f"EP{e['num']}_{slug(e['final'])}.md").write_text(build(e))
    idx=["# MICRO BUILD — Episodes 40–60\n","Assumption: the canon slate defines Episodes 01–30; Episodes 31–39 are not specified and are left for separate development. Episodes 40–60 are new concepts following `PRODUCTION_MASTER_PROMPT.md` Part 4 (rotated story engines, mixed playlists). Each file is a complete Part 2 package. Regenerate with `python3 tools/gen.py`.\n","| # | Title | Playlist | Engine | Principle | Depth |\n|---|---|---|---|---|---|"]
    for e in eps:
        idx.append(f"| {e['num']} | [{e['final']}](EP{e['num']}_{slug(e['final'])}.md) | {e['series']} | {e['engine']} | {e['topic']} | {'Full' if min(len(x['action']) for x in e['scenes'])>=90 else 'Compact draft: deepen scene actions before generating'} |")
    (OUT/"README.md").write_text("\n".join(idx)+"\n")
    print(len(eps),"episodes written")
main()
