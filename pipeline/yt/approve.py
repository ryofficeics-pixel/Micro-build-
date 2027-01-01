"""approve.py : lists the checksums of the finished videos ($MB_V2_WORK/v4) in approved.json; run after an episode is finished or corrected: approve.py NNN changes only that episode (others may be rendered but not looked at yet)."""
import hashlib, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipeline.yt import post as P
S = Path(os.environ['MB_V2_WORK']) / 'v4'; old = json.loads(P.APPROVED.read_text()) if P.APPROVED.exists() else {}; out = {}; only = {int(a) for a in sys.argv[1:]}
for n in P.finished():
    q = [p for p in (S / f'ep{n:03d}/MICRO_BUILD_EP{n:03d}.mp4', S / f'small/MICRO_BUILD_EP{n:03d}_small.mp4') if p.exists()]
    out[str(n)] = [hashlib.md5(p.read_bytes()).hexdigest() for p in q] if len(q) == 2 and (not only or n in only or str(n) not in old) else old[str(n)]      # no master here: a remake is in work, the filed video stays approved
P.APPROVED.write_text(json.dumps(out, indent=0) + '\n'); print(len(out), 'episodes approved; changed:', *[n for n in out if out[n] != old.get(n)][:40])
