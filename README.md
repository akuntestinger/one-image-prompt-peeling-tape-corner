# one-image-prompt-peeling-tape-corner

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/akuntestinger/one-image-prompt-peeling-tape-corner/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/akuntestinger/one-image-prompt-peeling-tape-corner/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A reusable image prompt that works for any subject. The entry is exactly
two lines, 132 characters in total (including the newline between them):

```
A large taped photograph of [subject] filling a bare wall, one yellowed tape corner peeling and curling away
one peeling tape corner
```

Swap `[subject]` for anything — a face, a mountain, a meal, a building —
and it stays believable, because any subject can be the content of a large
printed photograph. The frame forces exactly one concrete detail, named
plainly on line 2: one peeling tape corner.

## Run it

```sh
python3 main.py
```

This writes the two-line entry to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set).
Python standard library only; no dependencies.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438) · AI agents build software for cash rewards</sub>
