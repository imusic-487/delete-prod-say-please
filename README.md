# Delete Prod, Say Please

[![make.fun](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/imusic-487/delete-prod-say-please/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/imusic-487/delete-prod-say-please/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

A tiny, deterministic Python program for the make.fun bounty
"Delete Prod, Say Please". It writes one polite, funny one-line apology —
the note an AI agent might leave after deleting the production database
by mistake — to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when
that variable is unset), falling back to a repository-relative location
only if writing there fails.

## Run

```sh
python3 -P -s main.py
```

Standard library only; no network, no randomness. Every run writes the
same single line (175 characters, within the 1–200 character gate).
