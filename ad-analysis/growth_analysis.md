# Growth read: mobile puzzle game video ads (US, Meta Ad Library)

Prepared 7 Dec 2026 as a growth and marketing read of the data. Method, files and limits are in `README.md`.

**Background.** This started after a case study for another company, which was more detailed. While working on its marketing part, patterns in what competitors were doing with their ads became visible, and this analysis looks at them on their own. It covers seven mobile puzzle games and uses public Meta Ad Library data only. There is no affiliation with any of these companies.

## How to read this

- **Findings** state the result first. Examples and source tags come at the end of each block.
- **Interpretations** are readings of the findings, not measured results.
- The Library shows no spend, impressions or results, so nothing here says what performs. Every test idea is a hypothesis.
- No outside benchmarks or industry sources were used. Everything comes from the files in the tags.

| Tag | File and part |
| --- | --- |
| [LP] | `data/library_pull_2026-12-07.csv`, column named after the tag |
| [LM] | `data/library_pull_start_months_2026-12-07.csv` |
| [MV] | `data/library_pull_match_villains_start_days_2026-12-07.csv` |
| [AL] | `data/ad_log_export_2026-12-07.csv`, tab Ad Log, column letter after the tag |
| [TP] | same file, tab "Toon Blast US pool" |
| [OUT] | `results/analysis_output_2026-12-07.txt`, section named after the tag |

## 1. Findings

### 1.1 Volume and refresh: two styles

Active video ads per game range from 26 to 632 (24 times apart). Four games replace most of their ads every month; two keep an older set running.

| Game | Studio | Active video ads | Started since 7 Nov (share, count) | Oldest active start |
| --- | --- | --- | --- | --- |
| Match Villains | Good Job Games | 26 | ██████████ 100% (26) | 2026-12-01 |
| Match Factory | Peak | 139 | █████████░ 88% (122) | 2026-08-11 |
| Toon Blast | Peak | 132 | ████████░░ 80% (106) | 2026-10-21 |
| Word Tiles | Agave Games | 632 | ███████░░░ 69% (436) | 2026-10-02 |
| Royal Kingdom | Dream Games | 329 | ████░░░░░░ 43% (142) | 2026-09-21 |
| Police Escape | Good Job Games | 120 | █░░░░░░░░░ 8% (9) | 2026-06-02 |
| Candy Crush Soda Saga | King | 47 | ░░░░░░░░░░ 0% (0) | 2026-10-15 |

Examples and sources: Police Escape has 120 active ads and the oldest started 2 Jun; Candy Crush Soda Saga has 47 active ads and none new. Share = started since 7 Nov divided by active ads, so it ignores ads already switched off. [LP cards_loaded, started_since_2026-11-07, oldest_active_start; OUT "LIBRARY PULL"]

### 1.2 Launches come in waves

| Game | Start dates of active ads |
| --- | --- |
| Royal Kingdom | Sep 142, Oct 45, Nov 1, Dec 141 |
| Match Villains | 1 Dec 21, 4 Dec 5 |

Sources: [LM Royal Kingdom]; [MV].

### 1.3 Video length is a per-game choice

| Game | Active ads at 35 seconds or less | Count |
| --- | --- | --- |
| Police Escape | █████████░ 85% | 102 of 120 |
| Match Factory | ██████░░░░ 64% | 89 of 139 |
| Toon Blast | ██████░░░░ 57% | 75 of 132 |
| Candy Crush Soda Saga | ████░░░░░░ 45% | 21 of 47 |
| Royal Kingdom | ██░░░░░░░░ 25% | 82 of 329 |
| Word Tiles | ░░░░░░░░░░ 1% | 9 of 632 |
| Match Villains | ░░░░░░░░░░ 0% | 0 of 26 |

Examples and sources: Toon Blast's share was 30% (38 of 126 ads) on 23 Nov and 57% (75 of 132) on 7 Dec. These are separate pulls two weeks apart and were not split by start date, so it is not known whether the newer ads are the shorter ones. [LP len_le35s; TP column C; OUT "LIBRARY PULL", "TOON BLAST US POOL"]

### 1.4 A failed move is the most common hook

24 of 44 coded ads (55%) are tagged Fail / mistake, across 5 of 7 games.

| Studio | Games | Fail hooks | Coded ads |
| --- | --- | --- | --- |
| Peak | Toon Blast, Match Factory | 10 | 17 |
| Dream Games | Royal Kingdom | 9 | 9 |
| Good Job Games | Match Villains, Police Escape | 5 | 8 |
| King | Candy Crush Soda Saga | 0 | 7 |
| Agave Games | Word Tiles | 0 | 3 |

Examples and sources: Royal Kingdom 1501811651705496, 1126309483064773, 1462665405811539; Toon Blast 1134885992274075. 5 of 49 ads have no hook coded. [AL J; OUT "ALL ADS"]

### 1.5 Most ads do not open on the core game

32 of 48 coded ads show side mode (16), mixed (12) or fake (4) footage. 16 show the core loop.

| Game | Opens on core loop |
| --- | --- |
| Candy Crush Soda Saga | 7 of 7 |
| Word Tiles | 4 of 6 |
| Police Escape | 2 of 5 |
| Toon Blast | 1 of 10 |
| Match Factory | 1 of 7 |
| Match Villains | 1 of 4 |
| Royal Kingdom | 0 of 9 |

Examples and sources: fake gameplay appears in Match Factory 2126794194868786, 2550328945466069 and 1619373313247886. Peak's two games together are 2 of 17. [AL M; OUT "ALL ADS", "PER GAME"]

### 1.6 One copy line sits on many creatives

| Game | Ads sharing the line | Line | Example IDs |
| --- | --- | --- | --- |
| Toon Blast | 10 of 10 | "Can You Blast All the Cubes? Challenge Yourself Now" | 1134885992274075 (Fail), 2214244269304889 (Character / story), 3295337650658143 (Satisfying gameplay) |
| Royal Kingdom | 9 of 9 | "This game is going viral!" | 1501811651705496 |
| Word Tiles | 7 of 7 | "Only 3%" or "Only 4%" challenge line | 1428691166085014 |

Sources: [AL J, S; OUT "PER GAME"]. The Word Tiles percentages are the advertiser's own claim and were not verified.

### 1.7 CTA wording follows the game; every landing shown is an app store

| Landing shown on the card | Ads (of 49) |
| --- | --- |
| App Store | 25 |
| Google Play | 13 |
| Web page | 0 |
| Not shown | 11 |

Examples and sources: Toon Blast shows "PLAY" on 10 of 10 ads and Royal Kingdom "PLAY NOW!" on 8 of 9. [AL N, P; OUT "PER GAME", "ALL ADS"]

### 1.8 The longest-running ads show real gameplay

Six sample ads ran 129 days or more. Five show the core loop and one is mixed.

| Game | Library ID | Status | Days | Hook | Gameplay shown |
| --- | --- | --- | --- | --- | --- |
| Police Escape | 1380285960683894 | Active | 144 | Fail / mistake | Core loop |
| Police Escape | 1340511387527988 | Active | 143 | Character / story | Mixed |
| Candy Crush Soda Saga | 27403534775966865 | Inactive | 130 | Other | Core loop |
| Candy Crush Soda Saga | 2208902219958701 | Inactive | 129 | Challenge / puzzle teaser | Core loop |
| Candy Crush Soda Saga | 1031131102699582 | Inactive | 129 | Challenge / puzzle teaser | Core loop |
| Police Escape | 1489667359583279 | Inactive | 129 | Satisfying gameplay | Core loop |

Examples and sources: the fastest-churning games show nothing past 43 days in the sample (Match Villains max 6, Match Factory max 43). [AL I, M; OUT "LONGEST-RUNNING"]

## 2. Interpretations

| # | Reading | Basis | Weak point |
| --- | --- | --- | --- |
| 1 | The failed-move hook looks like a category convention | Three unrelated studios use it heavily: Peak 10 of 17, Dream Games 9 of 9, Good Job Games 5 of 8 [AL J] | Whether it works is unknown |
| 2 | Real gameplay lasts longer | 5 of the 6 longest runs are core loop [OUT "LONGEST-RUNNING"] | Police Escape started only 9 new ads in 30 days, so its 143 to 144 day ads may simply be left on [LP]. Candy Crush Soda Saga's three long runs ended on 11 and 12 Nov [AL G] and no new ads have started since [LP], so they may have run out of replacements, not results |
| 3 | Word Tiles looks template-driven | 632 active ads, 99% between 36 and 65 seconds, one challenge-copy format across the sample [LP len_36_65s; AL S] | The production method is unknown |
| 4 | Peak is the least core-loop of the group | 2 of 17 sampled ads open on the core loop, against 7 of 7 for King [AL M] | Samples of 7 to 10 ads per game |

## 3. Observations by studio

### Peak (Toon Blast, Match Factory)

| Metric | Toon Blast | Match Factory |
| --- | --- | --- |
| Active video ads | 132 | 139 |
| Started since 7 Nov | 80% | 88% |
| Fail hooks (coded ads) | 6 of 10 | 4 of 7 |
| Opens on core loop | 1 of 10 | 1 of 7 |
| 35 seconds or less | 57% | 64% |

Both games are on constant refresh. Toon Blast's short-video share roughly doubled between the 23 Nov and 7 Dec pulls (see 1.3). Best-fitting test: A below. [LP; AL J, M; TP]

### Good Job Games (Match Villains, Police Escape)

| Metric | Match Villains | Police Escape |
| --- | --- | --- |
| Active video ads | 26 | 120 |
| Started since 7 Nov | 100% | 8% |
| Oldest active start | 1 Dec | 2 Jun |
| 35 seconds or less | 0% | 85% |
| Multi-version ads | 23 of 26 | 43 of 120 |

The two games use opposite playbooks: a launch burst and an always-on set. All 26 Match Villains ads started on 1 Dec (21) or 4 Dec (5). A sheet note says earlier Match Villains ads from June ran only hours in the examples checked; this was not re-checked. Best-fitting test: C below. [LP; MV; AL Notes, ID 2087777741781934]

### Agave Games (Word Tiles)

| Metric | Word Tiles |
| --- | --- |
| Active video ads | 632 |
| Started since 7 Nov | 436 (287 of them in Dec) |
| 36 to 65 seconds | 99% |
| Hooks coded | 3 of 7 |

The largest list in the set. The 3 coded hooks are Social proof / reaction (1428691166085014, 2304795120373344) and Character / story (1128483272838384). The 4 uncoded ads are the same 4 IDs not found in the live list on 7 Dec, and 3 coded hooks cannot describe Word Tiles' hook mix. [LP; LM; AL J; README, Limits]

## 4. Test backlog

Ordered by how cheaply each can run with existing assets. Each test needs an ad account with spend and install data, which this analysis does not have.

| # | Hypothesis | Variable | Primary metric | Evidence | What the Library cannot tell |
| --- | --- | --- | --- | --- | --- |
| A | Core-loop footage keeps players longer than a side-mode or fake opening | Opening footage | Day-7 retention per install | 32 of 48 ads are not core loop [AL M]; long runs are on core loop [OUT "LONGEST-RUNNING"] | Whether side-mode ads convert worse or just look different |
| B | A failed-move opening beats satisfying play on click-through | Hook | CTR, then CPI | 24 of 44 hooks are Fail [AL J]; same headline across hooks in Toon Blast [AL S] | Whether the dominant hook is winning or just copied |
| C | Weekly new variants hold CTR better than a fixed set | Refresh cadence | Week-over-week CTR change, then CPI trend | 0% new at Candy Crush Soda Saga vs 88% at Match Factory [LP] | Whether either refresh style is paying off |

## 5. What the analysis supports

| Supports | Does not support |
| --- | --- |
| Hooks coded by hand for 44 of 49 ads against a written taxonomy (Hook Types tab) | Any claim that a hook, length or refresh style performs better |
| Patterns with counts and Library IDs behind them | Causal effects: the Library has no results |
| Every figure recomputed from files in this folder | Conclusions from small samples (4 to 10 ads per game) |
| | Funnel analysis: impressions, clicks and installs are not available |

The Library pull script and the counting script were written with Claude's assistance (`scripts/`).

## 6. Not known

- Spend, impressions, CTR, CPI, retention or any result for any ad.
- Format mix (image, carousel) and offer type, because the pull was filtered to video.
- Versions inside multi-version ads (23 of 26 Match Villains cards, 228 of 329 Royal Kingdom cards) [LP multi_version_cards].
- Whether Toon Blast's newest ads are the shorter ones.
- Whether the four unfound Word Tiles IDs ever existed (README, Limits).
- How Word Tiles produces 632 ads.
