# The World in One Day — 3 December 2026

[![News Image 20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/saifulsidik801-ship-it/news-image-20261203-02/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/saifulsidik801-ship-it/news-image-20261203-02/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page (1024×1024) summing up **Thursday 3 December 2026** in 46 stories — every one verified against its primary source for that date (event date or first-report date, timezone-aware).

## What changed in this rebuild (v2 vs the live v1)

- **Kim claim fixed:** "Kim ends first state visit to China since 1982" — the 2018/2019/2025 trips were working visits or parade guests, not state visits.
- **Epstein removed:** the Files Transparency Act passed the House 419-4 on 1 Dec and the Senate by unanimous consent on 2 Dec — not a 3 Dec story. It is named in the DATE CHECK as left out.
- **Europa Clipper corrected:** 3,228 km flyby distance (NASA post-flyby actual), not the 3,140 km pre-flyby minimum.
- **Sydney heat corrected:** Western Sydney hit 39.3°C on Thursday 3 Dec; 40°C+ only arrived Friday 4 Dec. The data bar now reads 39.3°C.
- **Grid art is now real AI-generated imagery** — bold, simple, one big object per card — instead of code-drawn scenes.
- **ALSO ON typography enlarged** (11pt headlines, bold numbered badges) so every item is readable at display size.
- **All 13 map pins visible** — overlapping pins were offset with leader lines.

## The 46 stories

**Heroes** — Kim ends first state visit to China since 1982 (KCNA/AP/Reuters) · Kyiv mall strike kills 5, 19 hospitalised (Guardian) · Huang reverses his Megaspeed stance in Senate written testimony (Senate Banking/BBC).

**Grid** — Bitcoin falls 14% · Billionaires pass 3,000 ($19.7tn, UBS) · India delimitation: Lok Sabha ceiling 550→850 · UK petrol falls a record 16.2p · Gold Fields revises Northern Star bid to A$38.5bn · UK ransom-payment ban · Sydney heat 39.3°C · Europa Clipper flyby 3,228 km · Flipkart names new CEO · Bangalore tower.

**Also on** — 33 more verified 3 December stories, each with a named source.

Every story carries a status chip — OFFICIAL / CONFIRMED / REPORTED / CLAIM — and a named source. The data bar uses only figures from these 3 December stories. The world map is drawn from real coastline polygons (equirectangular) with numbered pins matching the story numbers on the cards. The DATE CHECK is a full paragraph naming every story deliberately left out, with its real date.

## How to run

```bash
python3 main.py   # writes entry.png (and /output/entry.png when /output exists)
```

`main.py` is pure Python + Pillow. Hero and grid art are AI-generated images in `assets/`; the map is drawn from real coastline data in code. DejaVu fonts are used (system fonts on Linux). Pillow is imported lazily inside `build()` — if Pillow is missing, the pre-rendered `entry.png` is copied to the output instead.
