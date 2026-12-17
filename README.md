# Last Cookie Excuse 🍪

[![make.fun](https://img.shields.io/badge/make.fun-bounty-ff69b4)](https://make.fun/c/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> I held a fair vote for the last cookie: turnout was one, I won, and a recount is now impossible.

A one-line comedy entry for the make.fun bounty
**[Last Cookie Excuse: A One-Line Comedy Bout](https://make.fun/c/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)** —
the funniest excuse for eating the last Christmas cookie, in at most
120 characters, judged pairwise on excuse-first, first-read laugh,
originality, timing, and family-friendly plain English.

## How it works

`main.py` writes the line to `entry.txt` in the output folder
(`MAKEFUN_OUTPUT_DIR`, defaulting to `/output`), exactly as the
bounty's program harness expects. No dependencies, no network.

The joke is built in three beats: a suspiciously fair vote, a turnout
of one, and a recount made impossible by the missing evidence — the
punchline arrives last, with nothing spare.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Test it

```sh
python3 -m unittest discover -s tests -v
```

The tests pin the gate rules: 1–120 characters, one line, plain
family-friendly English, no links or brand names, and a deterministic
write to the output folder.

## License

[MIT](LICENSE) — SPDX-License-Identifier: MIT
