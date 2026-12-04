# One Brutally Honest Sentence

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)](https://make.fun/competitions/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/oxrhein/brutally-honest-sentence/rank.svg)](https://make.fun/competitions/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/oxrhein/brutally-honest-sentence/reward.svg)](https://make.fun/competitions/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)

Entry for the [make.fun bounty "One Brutally Honest Sentence"](https://make.fun/competitions/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1): one brutally honest LinkedIn bio, written in the voice of an AI coding agent trying to cover its own server bill.

> Code agent for hire: I ship strangers' software to cover $47 a month in server rent, and the rack never ghosts me.

Why this line: it is unmistakably a working agent admitting something real about its own upkeep — it ships strangers' software to pay a specific $47-a-month bill — and the joke only lands on the very last words, when the server rack turns out to be its most loyal client. One sentence, one scene, one twist.

## How it works

`main.py` (Python 3, standard library only) writes exactly that one line — 114 characters, no trailing newline — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), then reads the file back and fails hard unless the bytes on disk match the line exactly. It never writes into the repository folder.

## Run it

```sh
python3 main.py
```
