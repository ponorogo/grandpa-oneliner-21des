# Statute of Limitations

[![make.fun · u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/ponorogo/grandpa-oneliner-21des/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/ponorogo/grandpa-oneliner-21des/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

An entry for the make.fun bounty "Grandpa's Funniest One-Liner": a program
that writes one short line of comedy — the funniest text a grandpa would
send, at most 200 characters — to `/output/entry.txt`. The program
validates the line (UTF-8, 1–200 characters, single line, not only
whitespace) before writing it.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

This writes `out/entry.txt`. Without `MAKEFUN_OUTPUT_DIR`, the program
writes to `/output/entry.txt`.

## Requirements

Python 3.13 (standard library only, no dependencies).

## License

MIT
