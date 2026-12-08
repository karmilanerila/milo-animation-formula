"""Milo Animation Formula — entry for make.fun competition
u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.

Writes the formula text (a prompt template + character lock + sound lock
+ scene-by-scene application + toolchain/settings) to /output/entry.txt.
Deterministic: the same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "MILO THE ORANGE CAT AND THE RAIN LANTERN — 4 scenes, one locked "
    "prompt each. MILO (verbatim in all 4): orange tabby, white chest, "
    "white left hind paw, green eyes, pink nose, head:body 1:2, short "
    "tail, dark tip. SOUND (all 4): rain loop -18dB 48kHz; lantern hum "
    "120Hz sine -30dB; piano 72BPM D-major; no dialogue; Milo purrs, "
    "max 3 meows. THE MECHANISM: the lantern only lights when Milo "
    "meows at it — and hums his meow back a half-step higher. 1) Rainy "
    "alley: Milo under awning, 35mm wide, 6500K blue. 2) Milo finds "
    "paper lantern in a puddle and meows — it lights and hums back, "
    "dolly-in, 3200K amber. 3) Milo carries the lit lantern home "
    "through rain, tracking shot, rain streaks 45deg. 4) Dawn window "
    "glow, rain stops — and the lantern keeps humming his meow after "
    "he falls asleep. TOOLS: Runway Gen-4, 1080p, 24fps, 16:9, seed "
    "90210, CFG 7, motion 4/10, neg: extra limbs, text, blur. "
    "WORKFLOW: stills > img2vid 10s > upscale > mix. GRADE: "
    "teal-orange, 3200K vs 6500K throughout."
)


def main():
    data = ENTRY.encode("utf-8")
    # Gate self-check: the scorer only accepts 1-1000 UTF-8 characters,
    # not whitespace only. Fail loudly here rather than ship invalid.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise SystemExit("entry out of gate: %d chars" % len(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
