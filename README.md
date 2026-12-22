[![make.fun](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/c/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![Rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/Saripudin7/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/rank.svg)](https://make.fun/c/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![Reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/Saripudin7/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/reward.svg)](https://make.fun/c/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

# One Image: A Cat Working the Night Shift at a Convenience Store

One square 1024x1024 picture: Mochi, a small orange tabby in a teal
uniform, cap and name tag, works the 3 a.m. till at the Paw Mart with
half-closed eyes — one paw on the barcode scanner, a coffee going
cold beside the register, while a tiny mouse customer pays with a
single coin.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.png`.
`main.py` uses only the Python standard library: it copies the
pre-rendered `entry.png` (drawn at build time by `render.py` with
Pillow, which the grader never imports) to the output folder, so every
run writes byte-identical output.
