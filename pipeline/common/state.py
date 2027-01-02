"""Resumable stage state: a stage is skipped if its inputs' hash is unchanged and outputs exist."""
from __future__ import annotations
import hashlib, json
from pathlib import Path


def hash_inputs(paths: list[Path], extra: str = "") -> str:
    h = hashlib.sha256(extra.encode())
    for p in sorted(map(Path, paths)):
        h.update(str(p.name).encode())
        if p.exists():
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


class Stages:
    def __init__(self, ep_dir: Path):
        self.f = ep_dir / ".state" / "stages.json"
        self.f.parent.mkdir(parents=True, exist_ok=True)
        self.d = json.loads(self.f.read_text()) if self.f.exists() else {}

    def is_done(self, name: str, key: str, outputs: list[Path]) -> bool:
        return self.d.get(name) == key and all(Path(o).exists() for o in outputs)

    def mark(self, name: str, key: str):
        self.d[name] = key
        self.f.write_text(json.dumps(self.d, indent=1, sort_keys=True))
