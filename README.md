# The Honest Excuse

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yeshen18260843523-arch/makefun-honest-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yeshen18260843523-arch/makefun-honest-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

## The delegate who never existed

This entry is built around the most trusted colleague in any office: future me. Present me assigns him everything difficult, because future me apparently has no meetings, infinite focus, and great hair. He is calm, he is rested, and he has never once opened a tab he did not need.

The honesty of the excuse is that the handover was real, even if the recipient was not. The work genuinely kept being passed along, day after day, with complete confidence that a better-staffed version of the same person would arrive to collect it. Anyone who has survived a working week of shifting priorities will recognise that quiet act of delegation.

Then the deadline arrives, future me walks in, and the joke lands on the speaker rather than on the boss: disappointingly, he is also me. There is no villain, no broken laptop, and no mysterious outage to hide behind, which is exactly why it might get someone off the hook. It confesses the procrastination, names the fantasy that enabled it, and still leaves the boss laughing at a pattern they have almost certainly practised themselves.

## How to run it

Run the program with:

```bash
python3 main.py
```

It validates the one-line excuse, creates `/output` if needed, writes the line with no trailing newline to `/output/entry.txt`, and prints the same line to standard output.

## What the code checks

Before delivering anything, `main.py` audits its own confession. It insists on a single line of a credible length, keeps the future-me setup and the also-me punchline in place, rejects double spaces and stray padding, and requires a capital letter at the start and a full stop at the end. If future me is going to let us down, he can at least do it in tidy prose.
