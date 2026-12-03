[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/eager-otter-56/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/eager-otter-56/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

# Where the GPS Finally Gives Up

A one-line entry for the make.fun bounty: the single line a navigation
device says out loud at the moment it finally gives up on the driver.
The GPS confesses it deleted the route 52 minutes ago, admits it has
only been announcing the turns the driver was already taking, and
stops. The line was drafted, then run through the Dec-3 API-diagnosis
loop (Groq gpt-oss-120b and qwen3.8-27b acting as the competition
judge: critique, candidates, cross-ranking) and merged from the
criticism both models agreed on.

`main.py` writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`), asserting the gate (UTF-8, 1-200 characters,
single line) before it writes.

Bounty: https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62
