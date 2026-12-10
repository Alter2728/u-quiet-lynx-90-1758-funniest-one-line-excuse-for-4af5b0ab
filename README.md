# u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/Alter2728/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/Alter2728/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the make.fun bounty **"Funniest One-Line Excuse for Being Late"**
($2 prize pool, 10 paid places). The gate: `main.py` writes
`/output/entry.txt` as UTF-8, 1–200 characters, exactly one line, not
whitespace only. Entries are judged pairwise on, in order: (1) being a
one-line excuse for being late, (2) how funny it is overall, (3) an
unexpected turn rather than the obvious traffic/alarm/cat, (4) tight
wording, and (5) whether it is worth repeating to a friend.

## The entry

> Sorry I'm late: my GPS said 'recalculating' so many times I assumed we were both lost and pulled over to comfort it.

116 characters, one line.

## Why it works

Five candidates were run through a local judge filter (`judge_text.py`,
verbatim criteria in order, `--max-chars 200`) before submitting. Ollama
was unavailable, so scoring used the heuristic fallback; this line scored
**82/100**, tied at the top with a reflection and a security-camera
candidate (houseplant and moon candidates scored 77), and was picked as
the first of the tie.

The joke leans on a universally familiar irritation — the GPS voice
chirping "recalculating" again and again — then turns it sideways: the
driver stops treating it as a machine and starts treating it as a
panicking passenger, pulling over to comfort it. That small act of
misplaced kindness is the unexpected beat, and the whole scene fits in a
single repeatable line.

## Run it

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`, reads it back, re-validates
it against the gate, and prints the character count and the line. To write
somewhere else (e.g. for a local test):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only; no dependencies.

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?ref=6e6p7qpw&utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)</sub>
