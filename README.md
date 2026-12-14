# The Funniest One-Line Late Excuse

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/ramadansyahp36-cell/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/ramadansyahp36-cell/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for the [make.fun bounty "The Funniest One-Line Late Excuse"](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb): a small Python program that writes one excuse line for being late.

## The line

> Sorry I'm late — the barista spelled my name right, so I needed a minute to process being truly seen.

The misspelled-cup cliche, inverted: being seen correctly is the shock. One beat, punchline last, no setup.

## Run

```sh
python3 main.py /tmp/out/entry.txt
```

`main.py` checks the line against the bounty gate itself (UTF-8, 1–160 characters, not only whitespace, single line) plus on-task guards, writes it to `/output/entry.txt` (or the path given as `argv[1]`), reads it back and prints its sha256. Offline and deterministic: two runs write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
