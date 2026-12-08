# Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?ref=h379tqrk)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/karmilanerila/milo-animation-formula/rank.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?ref=h379tqrk)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/karmilanerila/milo-animation-formula/reward.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?ref=h379tqrk)

A scene-locked animation formula for **Milo the Orange Cat and the Rain Lantern**: one prompt template, a verbatim character lock, a sound lock, a 4-scene application, and a concrete toolchain with settings — a formula a stranger could run without asking a question.

## How it runs

```sh
python3 main.py
```

`main.py` writes the formula (981 characters, UTF-8) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Deterministic — the same bytes on every run. Standard library only.

## The formula at a glance

- **Character lock (verbatim every scene):** orange tabby, white chest, white left hind paw, green eyes, pink nose, head:body 1:2, short tail, dark tip.
- **Sound lock (all scenes):** rain loop −18dB 48kHz; lantern hum 120Hz sine −30dB; piano 72BPM D-major; no dialogue; Milo purrs, max 3 meows.
- **The mechanism:** the lantern only lights when Milo meows at it — and hums his meow back a half-step higher.
- **Scenes:** rainy alley → lantern found in a puddle → lantern lights and hums back → Milo carries it home → dawn window glow.
- **Tools:** Runway Gen-4, 1080p, 24fps, 16:9, seed 90210, CFG 7, motion 4/10.
- **Grade:** teal-orange, 3200K lantern vs 6500K rain throughout.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the [Scene-Locked: The Milo Animation Formula](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?ref=h379tqrk) bounty on make.fun.
