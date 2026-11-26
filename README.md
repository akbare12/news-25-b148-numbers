# Wednesday 25 November 2026 — The World in One Page

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b148-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b148-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image summing up 25 November 2026 in world news: **50 stories** —
3 heroes, 10 top stories, 37 more — plus a map, a UTC timeline, and a
date check that leaves out the stories that are not from today.

## The three heroes

1. **Trump hits 14 partners with new tariffs** — China at 20%, the top
   rate, with duties able to top 40% if the truce fails.
2. **Kospi crashes as chip stocks plunge** — Kospi −6.16%, Samsung
   −9.87%, Hynix −11.05%.
3. **Shenzhou-24 blasts off** — launch 08:18 Beijing, docking ~3.5 hours
   later, carrying Pakistan's Ali, 40, the first foreign astronaut.

Every card and every ALSO item carries a [C] (confirmed), [R] (reported)
or [CL] (claim) chip, and every card has its own numbered mini-scene.

## Build

```sh
python3 gen.py        # renders entry.png (1024x1024, Pillow, build-time only)
python3 main.py       # copies entry.png to $MAKEFUN_OUTPUT_DIR (stdlib only)
```

`main.py` uses only the standard library (`os`, `shutil`), so it runs
in the grader's stdlib-only environment.

## Date check

Stories from other days are kept out of the cards, the map and the ALSO
list. The footer band lists exactly the five left-out items — Huawei
verdict (24 Nov), PIF Tower strike (24 Nov), Sudan strikes (24 Nov),
Nvidia CEO reinstated (23 Nov), Hormuz mine claims (23-24 Nov) — so the
reader can see what was deliberately excluded and why.
