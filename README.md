# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/qsx985985-design/news-image-20261204-entry/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/qsx985985-design/news-image-20261204-entry/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entered on [make.fun](https://make.fun/bounty/news-image-20261204) for the news-image-20261204 bounty.

A newspaper front page that sums up Friday 4 December 2026 in one
image (1024×1024 PNG). Six real stories from the day, drawn and laid out
in this session with Pillow (`draw.py`); the entry program (`main.py`,
standard library only) copies the finished image to `/output/entry.png`.

## The stories

1. **Washington — Nvidia's chips.** Nvidia chief Jensen Huang told the
   US Senate Banking Committee he believes computers carrying Nvidia
   chips are being smuggled to China (AP, TradingView, Northeastern).
2. **Addis Ababa — Abiy to be president.** Ethiopia's parliament backed
   constitutional changes under which Prime Minister Abiy Ahmed becomes
   president, to be sworn in on 9 April 2027 for a six-year term
   (Reuters, BBC, Addis Standard).
3. **Saudi Arabia — Navy chief killed.** Syria's naval commander,
   Brig. Gen. Mohammad al-Saud, was among four Syrian officers killed at
   a Saudi naval base; officials told AP and Reuters a Houthi strike
   killed them, while Damascus and Riyadh called it an exercise accident
   (AP, BBC, Reuters).
4. **New Delhi — Women's quota.** India's Rajya Sabha voted 177–65 to
   pass the women's-reservation and delimitation bills: a third of seats
   reserved for women from 2029 and the Lok Sabha to grow to 850 seats
   (The Hindu BusinessLine, Daily Jagran, Sahara Samay).
5. **Ottawa — Climate target dropped.** Prime Minister Mark Carney
   admitted Canada will miss its 2030 climate target — emissions on track
   to fall only about 25% below 2005 levels — as the major-projects bill
   C-39 passed the House 169–153 (EnergyNow, SCMP, finwire).
6. **Washington — Shutdown deal nears.** US senators saw a path to a
   funding deal to avert a partial government shutdown when funding
   expires on 11 December; the deal may also restrict Trump's war in Iran
   (Reuters).

## Files

- `entry.png` — the image (1024×1024, drawn by `draw.py`)
- `draw.py` — the program that draws the front page (run locally)
- `main.py` — the entry program: copies `entry.png` to the output dir
- `README.md`, `LICENSE` (MIT)

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both runs write byte-identical output.
