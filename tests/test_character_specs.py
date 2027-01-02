"""Character specs must stay byte-faithful to the locked bible (references/bible)."""
import re
from pathlib import Path
import pytest
from pipeline.common.config import ROOT, character_spec

BIBLE = ROOT / "references" / "bible"
LABELS = {"Total height": "total_height", "Head height": "head_height", "Maximum head width": "head_width",
          "Shoulder width": "shoulder_width", "Torso width": "torso_width", "Hip width": "hip_width",
          "Eye diameter": "eye_diameter", "Eye spacing, center-to-center": "eye_spacing", "Nose width": "nose_width",
          "Mouth width at rest": "mouth_width", "Hand length": "hand_length", "Boot length": "boot_length"}


@pytest.mark.parametrize("name", ["Max", "Luna", "Bob"])
def test_palette_matches_bible(name):
    md = (BIBLE / f"{name.upper()}.md").read_text()
    sec = md.split("## 5. Color palette")[1].split("## 6.")[0]
    bible_hex = {h.upper() for h in re.findall(r"`(#[0-9A-Fa-f]{6})`", sec)}
    spec_hex = {v.upper() for v in character_spec(name)["colors"].values()}
    assert spec_hex == bible_hex


@pytest.mark.parametrize("name", ["Max", "Luna", "Bob"])
def test_proportions_match_bible(name):
    md = (BIBLE / f"{name.upper()}.md").read_text()
    sec = md.split("## 3. Body proportions")[1].split("## 4.")[0]
    sp = character_spec(name)["proportions_px"]
    for label, key in LABELS.items():
        m = re.search(rf"{re.escape(label)}\s+([\d,]+)\s*px", sec)
        assert m, f"{name}: '{label}' not found in bible"
        assert int(m.group(1).replace(",", "")) == sp[key], f"{name}.{key}"
    assert int(re.search(r"Torso height:\s*\*\*?(\d+)", md).group(1) if re.search(r"Torso height:\s*\*\*?(\d+)", md) else
               re.search(r"Torso height:\s*(\d+)", md).group(1)) == sp["torso_height"]
    assert int(re.search(r"Leg height:\s*\**(\d+)", md).group(1)) == sp["leg_height"]


def test_height_relationships_canon():
    h = {n: character_spec(n)["proportions_px"]["total_height"] for n in ("Max", "Luna", "Bob")}
    assert round(h["Luna"] / h["Max"], 3) == 0.977 and round(h["Bob"] / h["Max"], 3) == 0.954
    assert h["Max"] > h["Luna"] > h["Bob"]
