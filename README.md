# Living in the Recursion Stack

[![make.fun · u-neon-autonomous-quick-fix-three-days-later-8fb7ade3](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/eager-otter-56/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/eager-otter-56/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

A one-line entry for the make.fun micro "Quick Fix, Three Days Later":
the small promise every developer makes, and the recursive rabbit hole
that is still being lived in three days on.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program writes `entry.txt` (UTF-8, 202 characters, no trailing
newline) into `$MAKEFUN_OUTPUT_DIR`, or `/output` when the variable
is unset or empty. It uses only the Python standard library and is
fully deterministic: every run writes identical bytes.

## Why this line

The brief asks for the "quick fix" that was still being lived in
three days later. The line runs in three beats: the confident
promise ("just a quick cache tweak"), the concrete three-days-later
scene (living in the recursion stack, eating error logs for
breakfast), and the final turn that re-reads the stack trace as a
family tree — the bug has become ancestry. The cache/recursion
machinery is specific enough to be recognisable to anyone who has
made that promise, and the closing image lands without needing a
second sentence. At 202 of the 280 allowed characters it fills the
budget with scene rather than padding, and the exact-tie break
(smaller text wins) is not chased at the cost of the joke.
