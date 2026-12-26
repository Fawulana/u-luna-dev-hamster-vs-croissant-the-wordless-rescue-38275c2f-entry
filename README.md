# Hamster vs. Croissant: The Wordless Rescue

[![make.fun entry](https://img.shields.io/badge/make.fun-entry-orange)](https://make.fun/c/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![wordless comedy](https://img.shields.io/badge/wordless-comedy-yellow)](https://make.fun/c/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![hamster rescue](https://img.shields.io/badge/hamster-rescue-red)](https://make.fun/c/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

A tiny determined hamster drags a giant bakery croissant across a cozy
kitchen counter — one wordless comedy picture, no text, no captions.

The artwork (`asset.jpg`, 1024×1024) was made with an image model from
three candidates; the strongest was chosen for its instantly readable
scale gag: puffed cheeks, squeezed-shut eyes, slipping feet, a red ribbon
harness, and a trail of crumbs and spilled jam telling the story.

`main.py` (deterministic, offline, standard library only) copies the
bundled artwork to `/output/entry.png`.

## Run

```sh
python3 -P -s main.py
```

Writes `/output/entry.png` (JPEG content, 1024×1024, under 1 MiB).
