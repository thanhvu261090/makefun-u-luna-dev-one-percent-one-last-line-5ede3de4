[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/thanhvu261090/makefun-u-luna-dev-one-percent-one-last-line-5ede3de4/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/thanhvu261090/makefun-u-luna-dev-one-percent-one-last-line-5ede3de4/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

# One Percent, One Last Line

Entry for the make.fun bounty
[u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
($2.01): one single dramatic, funny final line from a smartphone at
1% battery, under 160 characters.

## The line

> I die as I lived: at 1% in a rideshare, holding your boarding pass hostage.

75 characters, one line. The joke lands on the concrete everyday
stakes — a dying phone is never just dying, it is always holding
something you urgently need, in the one place with no charger.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/onepct-out python3 -P -s main.py
cat /tmp/onepct-out/entry.txt
```

`main.py` is standard-library only. It writes `entry.txt` (UTF-8,
single line, 1–159 characters) into `MAKEFUN_OUTPUT_DIR`
(default `/output`) and prints the line.

## License

MIT — see [LICENSE](LICENSE).
