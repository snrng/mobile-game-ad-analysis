# Mobile game video ads: competitor analysis (Meta Ad Library, US)

Competitor analysis of video ads from 7 mobile games by 5 studios, from public Meta Ad Library data. This README explains how the numbers were produced and how to rerun them. The written findings are in `growth_analysis.md` and in the first analysis doc ([Mobile game video ads: competitor analysis](https://claude.ai/artifact/Frpzecdh7Ljh2dgHUG2mEt), left unchanged).

## Why this exists

This started after a case study for another company, which was more detailed. While working on its marketing part, patterns in what competitors were doing with their ads became visible. This project takes that further as a separate analysis: seven mobile puzzle games, public Meta Ad Library data only. There is no affiliation with any of these companies, and nothing here comes from non-public information.

Games and studios: Toon Blast and Match Factory (Peak), Royal Kingdom (Dream Games), Candy Crush Soda Saga (King), Match Villains and Police Escape (Good Job Games), Word Tiles (Agave Games).

## What is in this folder

| Path | What it is |
| --- | --- |
| `data/ad_log_export_2026-12-07.csv` | Export of the Google Sheet "Mobile Game Ad Analysis": tabs Ad Log (49 ads), Hook Types, Toon Blast US pool (126 ads) |
| `data/library_pull_2026-12-07.csv` | Per-game counts from the 7 Dec 2026 Library pull, typed in from the browser output |
| `data/library_pull_start_months_2026-12-07.csv` | Active cards per game by start month, same pull |
| `data/library_pull_match_villains_start_days_2026-12-07.csv` | Match Villains active cards by start day, same pull |
| `scripts/library_pull.js` | Browser snippet that loads an advertiser's Library page and reads each ad card |
| `scripts/analyze_sample.py` | Recomputes every number from the two data files |
| `results/analysis_output_2026-12-07.txt` | Output of `analyze_sample.py` on the files above |
| `growth_analysis.md` | The growth and marketing read of the data |

## How the data was produced

1. **Library pull (volume and churn).** For each game, the advertiser page was opened in the Meta Ad Library with these filters: country US, media type video, status active, no date filter. `scripts/library_pull.js` clicked "See more" until the list stopped growing, then read each card's Library ID, start date, video length, "multiple versions" flag and "N ads use this creative" flag. Pulled on 7 Dec 2026.
2. **Ad Log sample (creative).** 49 ads were picked from the Library lists in Nov and Dec 2026 (active and inactive pulled separately, 23 Oct to 23 Nov window for most games). The metadata columns (dates, CTA, length, landing, ad copy) were filled from the ad cards. The hook type, first 3 seconds, on-screen text and gameplay shown columns were watched and coded by the author of the sheet (Sena). The taxonomy is in the Hook Types tab.
3. **Analysis.** `scripts/analyze_sample.py` counts hooks, gameplay types, CTAs, landings, lengths and days running per game, and computes share of ads started in the last 30 days from the pull.

## Definitions

- **Active video ads:** ad cards loaded on the page. One card can stand for several ads (the card says "N ads use this creative"), so card counts can be lower than the Library's approximate header count.
- **Started since 7 Nov / share new:** cards whose start date is on or after 7 Nov 2026 (30 days before the pull), divided by active cards. It is a churn proxy and ignores ads already switched off.
- **Start date of a multi-version ad:** the earliest version.
- **Days running:** start to end date for inactive ads, start to collection date for active ads (Ad Log column I).
- **Longest-running = probably working, fast churn = heavy testing:** proxies from the project brief, not performance data.

## Rerun

```
python3 -I scripts/analyze_sample.py > results/analysis_output_2026-12-07.txt
```

Standard library only. To refresh the Library pull, open an advertiser page, paste `scripts/library_pull.js` into the console (or a browser tool), run `await loadAll()` until the count stops growing, then `summarize(parseCards())`. The page text is in Turkish, so the script matches Turkish strings. Library page IDs are in `data/library_pull_2026-12-07.csv`.

## Limits and known issues

- **No performance data.** The Library shows no spend, impressions or results for US ads. Nothing here says what works.
- **No funnel analysis.** A funnel needs impressions, clicks and installs, which are not available.
- **Format mix and offer type were not measured.** The pull is filtered to video.
- **Per-ad rows from the 7 Dec pull were not saved.** Only the console summaries were recorded, so the Library CSVs cannot be re-derived from files. `exportRows()` in the script was added afterwards so a rerun can save them.
- **Samples are small.** 4 to 10 ads per game. Counts describe the sample.
- **One coder, no re-check.** The Re-tag column (Q) is empty in all 49 rows.
- **Four Word Tiles IDs are not in the live list on 7 Dec** (1113968997991232, 1422997289156821, 2183655635553178, 28485560534436310). No similar IDs exist. Whether they ever existed or were removed is unknown. Their hook cells are empty.
- **Collection dates are mixed** (23 Nov, 1 Dec, 7 Dec), so "active" in the sample is as of each row's collection date. Only 10 of the 49 sampled IDs were re-checked on 7 Dec.
- **The Library ID search does not work.** Find an ad by opening the advertiser page, loading the whole list and searching the page for the ID.

## Corrections made along the way

- The first draft labelled the page 669947926411298 as "Candy Crush Saga". The advertiser name on its cards is Candy Crush Soda Saga, so the sheet's label is right.
- Match Villains had no ads on 23 and 24 Nov and relaunched on 25 Nov, so an early "no ads" statement was out of date by 1 Dec.
