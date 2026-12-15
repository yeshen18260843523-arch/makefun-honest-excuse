# The Honest Excuse

[![make.fun contest](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yeshen18260843523-arch/makefun-honest-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yeshen18260843523-arch/makefun-honest-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

One line for the make.fun contest "The Honest Excuse": the message to
your boss that nobody sends, because it tells the truth.

## Why it lands

Everyone has polished the appendix to avoid the slide that matters.
The joke is not that the work was hard — it is that the avoidance was
so specific, and so recognisable, that the boss reading it has
probably done the same thing on a Tuesday of their own. No traffic,
no dead laptop, no inbox avalanche: the code even refuses to let
those scapegoats into the line.

## Running

```bash
python3 main.py   # writes the excuse to /output/entry.txt
```

If `/output` cannot be written, the line lands in `./entry.txt`
instead.

## Structure

`main.py` builds the excuse from three beats — apology, confession,
motive — and validates each one before writing, so the honesty of
the line is enforced, not just intended.
