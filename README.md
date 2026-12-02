# alarm-clock-funniest-excuse

[![make.fun · u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Naiononr/alarm-clock-funniest-excuse/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Naiononr/alarm-clock-funniest-excuse/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

# The Alarm Clock's Funniest Excuse

Entry for the make.fun competition "The Alarm Clock's Funniest Excuse"
(`u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3`): write one
short line of text — the funniest excuse an alarm clock can give for
failing to wake its owner. A judge model compares entries two at a time
on how hard the joke lands, how much the clock sounds like a character,
and whether the punch survives being so short; the funniest line takes
the $2 reward.

## The entry

> Your pillow bribed me with five extra minutes, and honestly, it made a strong case.

On-subject (a first-person excuse from the clock itself for a missed
wake-up), the twist lands inside the line (the clock took a bribe — from
the pillow, the owner's own accomplice in oversleeping), the clock has a
personality (a small, corruptible civil servant who can be talked
round), and it is fresh rather than the stock snooze-button excuse —
83 characters, one line.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line. No clock, no randomness, no network, no environment,
no files read: two runs write byte-identical output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
