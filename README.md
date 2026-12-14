# Tamsin Lock — Lock the Character, Lock the Look

[![make.fun bounty u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/fouroneadoa/lock-character-1214/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/fouroneadoa/lock-character-1214/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

One reusable AI video formula (998 characters, cap 1,000) that keeps an
original animated character recognizable in every shot with one steady
voice and a polished finish.

The formula is a fill-once passport: bracket slots are set once and only
`[ACTION/CAMERA/BG]` change per shot. Tamsin carries asymmetric, checkable
anchors (white forelock LEFT, 5-freckle arc on the right cheek, 3 scarf
bells, red LEFT / teal RIGHT boots) so drift is visible at a glance. Six
numbered steps cover the reference sheet, verbatim identity block, shot
template with negative prompt, seed/reference/LoRA continuity, a
voice-first sound lock with lip-sync and loudness numbers, and a numeric
QC gate (9/9 anchors, face-sim >= .62, palette dE <= 3) before the
deflicker/interpolate/upscale/export finish. A FIX ladder rescues drift,
outfit, hands, flicker, lip-sync and voice failures without recasting.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

`main.py` is Python standard library only. It writes `entry.txt` to
`MAKEFUN_OUTPUT_DIR`, falling back to `OUT_DIR`, after validating the
1,000-character cap and that every judged block is present.
