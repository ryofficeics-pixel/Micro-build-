"""Caption generation from narration timing. ASS (burned in) + SRT (sidecar). Highlight words marked *like this*."""
from __future__ import annotations
import json, re
from pathlib import Path
from pipeline.common.config import episode_dir, episode_config, totals

YELLOW = "&H002EB8F5"     # ASS BGR for #F5B82E (construction yellow)
FONT = "DejaVu Sans"


def _ts_ass(t):
    h, rem = divmod(t, 3600); m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _ts_srt(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chunks(raw: str, at: float, dur: float, max_words=4):
    """Split a line into short caption chunks; time proportional to character count. Returns [(start,end,text_with_marks)]."""
    words = raw.split()
    groups, cur, mark = [], [], False
    for w in words:
        cur.append(w)
        if len(cur) >= max_words or re.search(r"[.!?:]$", w):
            groups.append(cur); cur = []
    if cur:
        if groups and len(cur) == 1:
            groups[-1] += cur
        else:
            groups.append(cur)
    weights = [sum(len(w) + 1 for w in g) for g in groups]
    tot = sum(weights)
    out, t = [], at
    for g, wt in zip(groups, weights):
        d = dur * wt / tot
        out.append((t, t + d, " ".join(g)))
        t += d
    return out


def _ass_text(s: str) -> str:
    # *word* -> yellow; handle marks that span chunk edges by tracking open state per chunk
    parts, open_ = [], False
    for tok in re.split(r"(\*)", s):
        if tok == "*":
            parts.append("{\\c&H00FFFFFF&}" if open_ else f"{{\\c{YELLOW}&}}")
            open_ = not open_
        else:
            parts.append(tok)
    if open_:
        parts.append("{\\c&H00FFFFFF&}")
    return "".join(parts)


def _wrap(raw: str, width=16) -> str:
    """Greedy line-wrap for the big hook text (ASS \\N breaks), balanced to avoid one-word orphans."""
    words, lines, cur = raw.split(), [], ""
    total = len(raw)
    n = max(1, -(-total // width))
    target = total / n
    for w in words:
        if cur and len(cur) + 1 + len(w) > max(target, 1) + 3:
            lines.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    return "\\N".join(lines)


def build(ep: str, end_card=True):
    cfg = episode_config(ep)
    d = episode_dir(ep)
    tj = json.loads((d / "voice" / "timing.json").read_text())
    timing = tj["lines"]
    H = totals()["hook_s"] if tj.get("hook") else 0.0      # body is delayed by the hook on the final timeline
    caps = []
    for ln in timing:
        raw = ln["raw"]
        caps += chunks(raw, ln["at"] + H, ln["dur"])
    # open-mark continuity across chunks: re-open highlight if a chunk starts inside a *...*
    fixed, state = [], False
    for a, b, tx in caps:
        pre = "*" if state else ""
        for c in tx:
            if c == "*":
                state = not state
        fixed.append((a, b, pre + tx))
    caps = fixed
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
           "[V4+ Styles]",
           "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
           f"Style: Cap,{FONT},84,&H00FFFFFF,&H00FFFFFF,&H00201810,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,2,80,80,400,1",
           f"Style: Brand,{FONT},120,&H00FFFFFF,&H00FFFFFF,&H00201810,&H80000000,-1,0,0,0,100,100,2,0,1,8,3,5,60,60,0,1",
           f"Style: Hook,{FONT},118,&H00FFFFFF,&H00FFFFFF,&H00201810,&H80000000,-1,0,0,0,100,100,1,0,1,9,4,5,70,70,0,1",
           f"Style: Tag,{FONT},52,{YELLOW},{YELLOW},&H00201810,&H80000000,-1,0,0,0,100,100,2,0,1,5,2,5,60,60,0,1",
           "", "[Events]", "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
    for a, b, tx in caps:
        ass.append(f"Dialogue: 0,{_ts_ass(a)},{_ts_ass(b)},Cap,,0,0,0,,{_ass_text(tx.upper())}")
    if tj.get("hook"):
        hk = tj["hook"]
        ass.append(f"Dialogue: 2,{_ts_ass(0.0)},{_ts_ass(H)},Hook,,0,0,0,,{{\\pos(540,780)\\fad(120,200)\\fscx70\\fscy70\\t(0,260,\\fscx100\\fscy100)}}{_ass_text(_wrap(hk['raw']).upper())}")
        caps = [(0.0, H, hk["raw"])] + caps          # hook also in the SRT
    if end_card:
        ass.append(f"Dialogue: 1,{_ts_ass(41.0 + H)},{_ts_ass(44.75 + H)},Brand,,0,0,0,,{{\\pos(540,820)\\fad(250,300)}}MICRO BUILD")
        ass.append(f"Dialogue: 1,{_ts_ass(41.4 + H)},{_ts_ass(44.75 + H)},Tag,,0,0,0,,{{\\pos(540,930)\\fad(250,300)}}TINY WORKERS. MASSIVE CREATIONS.")
    (d / "final").mkdir(exist_ok=True)
    (d / "final" / "captions.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")
    srt = []
    for i, (a, b, tx) in enumerate(caps, 1):
        srt.append(f"{i}\n{_ts_srt(a)} --> {_ts_srt(b)}\n{tx.replace('*', '')}\n")
    (d / "final" / "captions.srt").write_text("\n".join(srt), encoding="utf-8")
    return caps
