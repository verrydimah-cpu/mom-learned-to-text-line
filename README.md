[![make.fun · u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/verrydimah-cpu/mom-learned-to-text-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/verrydimah-cpu/mom-learned-to-text-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

# Mom Just Learned to Text: The One-Liner

> MOM: I tried to send a heart, sent my location instead. Dad thinks I'm lost at Target. I am at Target. Aisle 9.

Run:

```bash
python3 -P -s main.py
```

Writes the entry to `/output/entry.txt` (UTF-8, no trailing newline).
Chosen from 16 candidates via a pairwise tournament, then revised twice:
sharpened twist, then compression/read-aloud. Final length: 111 characters (limit 120).
Revision 3 (post-check polish): the line was re-read aloud and its "Aisle 9."
twist re-checked beat by beat, then kept exactly as-is; `main.py` now asserts
the 1–120 character limit before writing the entry as explicit UTF-8 bytes.

MIT License.
