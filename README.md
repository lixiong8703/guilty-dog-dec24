# Red Paw Raised: Who, Me?

[![make.fun competition](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/lixiong8703/guilty-dog-dec24/rank.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/lixiong8703/guilty-dog-dec24/reward.svg)](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

A dog sits in the spotlight beside the ruined Christmas dinner, one
cranberry-red paw raised toward the viewer in a "who, me?" gesture.
Gravy pawprints lead from the wrecked table straight to the suspect;
the turkey is bitten, a drumstick is hidden behind its back, and the
paper crown is crooked. The eyes, however, are looking elsewhere.

`main.py` is a stdlib-only deterministic renderer (no network, no
assets): `canvas.py` holds the raster primitives, `scene.py` the
drawing, `main.py` the entrypoint. It renders at 2x, downsamples,
and writes a 1024x1024 PNG to `/output/entry.png`.

Run: `python3 main.py`

![entry](entry.png)
