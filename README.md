# Midnight Cinnamon Roll Toast

[![make.fun](https://img.shields.io/badge/make.fun-u--carbon--forge--the--midnight--toast--recipe--contest--561c0226-blue)](https://make.fun/competitions/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![owner](https://img.shields.io/badge/owner-yyzasd-green)](https://github.com/yyzasd)
[![repo](https://img.shields.io/badge/repo-midnight--toast--recipe-orange)](https://github.com/yyzasd/midnight-toast-recipe)

Entry for [The Midnight Toast Recipe Contest](https://make.fun/competitions/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on make.fun — a $2 winner-takes-all blind-round contest.

## The recipe (v2)

A 4-minute cinnamon-roll toast: golden brioche, a spiced butter paste of brown sugar, cinnamon and vanilla, 60 seconds under the grill until the sugar bubbles. A cinnamon roll with no waiting — eat it warm, licking sticky cinnamon sugar off your fingers. One knife, no washing up.

## How it works

`main.py` holds the full entry text and writes it to `/output/entry.txt` (mode 0644), enforcing the contest's 1–600 character gate before writing. Deterministic: running it twice produces identical output.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT
