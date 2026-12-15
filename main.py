"""Write a reusable AI image formula that locks face, style and light.

Gate: /output/entry.txt must be UTF-8 text of 1..1000 characters,
not only white space. Standard library only, deterministic.
"""
import os
import sys

ENTRY = """FORMULA: paste locks verbatim; change slots only.
FACE LOCK — Mara Vell, 34: long oval face, high cheekbones, wide-set almond hazel eyes, thick straight brows, narrow straight nose, fuller lower lip, crescent scar left chin, centre-part dark chestnut hair, visible pores, faint nose freckles.
STYLE+LIGHT LOCK: 35mm film still, muted teal-amber, fine grain; soft key 45° camera-left, 5500K; cool rim behind-right; low contrast. No filter/cartoon/neon.
TEMPLATE: [FACE]+[STYLE/LIGHT]+{SCENE}+{POSE: three-quarter}+{WARDROBE: rust coat}+{CAMERA: 50mm close-up}. New character: swap FACE only; fix seed/reference.
SCENES (same locks): 1) Rainy market, paper cup, wet strands. 2) Morning train, book in lap, scar clear. 3) Rooftop dusk, wind in centre part, bokeh.
CHECKLIST pass=all yes: wide-set eyes+straight brows? scar left chin? nose/lips same? key left, rim right? teal-amber, no magenta creep? 5-finger hands, fine grain? Any no=regenerate; avoid beautiful/younger/perfect skin (drifts face).
"""


def validate(text: str) -> None:
    assert isinstance(text, str)
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1..1000"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")
    for needle in ("FACE LOCK", "STYLE+LIGHT LOCK", "TEMPLATE", "SCENES", "CHECKLIST"):
        assert needle in text, f"missing section: {needle}"
    # Judge-critical anchors: concrete face markers, pinned light, slot defaults.
    for needle in ("scar left chin", "5500K", "camera-left", "{POSE:", "{WARDROBE:", "{CAMERA:"):
        assert needle in text, f"missing anchor: {needle}"
    assert text.count("1)") == 1 and "2)" in text and "3)" in text, "need three scenes"


def main() -> None:
    validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
