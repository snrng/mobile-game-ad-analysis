#!/usr/bin/env python3
"""
analyze_sample.py

Recomputes every number used in the competitor analysis from two files:
  data/ad_log_export_2026-12-07.csv          export of the Google Sheet (tabs Ad Log, Hook Types, Toon Blast US pool)
  data/library_pull_2026-12-07.csv           counts typed in from the 7 Dec browser pull (see scripts/library_pull.js)

Usage (from the project folder):
  python3 scripts/analyze_sample.py > results/analysis_output_2026-12-07.txt

Standard library only. No network.
"""
import collections
import csv
import datetime as dt
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AD_LOG = ROOT / "data" / "ad_log_export_2026-12-07.csv"
PULL = ROOT / "data" / "library_pull_2026-12-07.csv"

GAMES = [
    "Toon Blast",
    "Royal Kingdom",
    "Candy Crush Soda Saga",
    "Match Factory",
    "Match Villains",
    "Police Escape",
    "Word Tiles",
]
STUDIO = {
    "Toon Blast": "Peak",
    "Match Factory": "Peak",
    "Match Villains": "Good Job Games",
    "Police Escape": "Good Job Games",
    "Word Tiles": "Agave Games",
    "Royal Kingdom": "Dream Games",
    "Candy Crush Soda Saga": "King",
}
# Ad Log column positions (0-based): A Game ... S Ad copy
C = dict(game=0, studio=1, genre=2, id=3, activity=4, start=5, end=6, collected=7, days=8,
         hook=9, first3=10, text=11, gameplay=12, cta=13, length=14, landing=15, retag=16,
         notes=17, copy=18)


def load_export():
    rows = list(csv.reader(open(AD_LOG, encoding="utf-8")))
    # the export holds three tabs, each starting with "## Sheet name: <tab>"
    marks = {r[0].replace("## Sheet name: ", ""): i for i, r in enumerate(rows) if r and r[0].startswith("## Sheet name:")}
    ad_log, hook_types, pool = marks["Ad Log"], marks["Hook Types"], marks["Toon Blast US pool"]
    ad = [r + [""] * (19 - len(r)) for r in rows[ad_log + 2:hook_types] if len(r) > 3 and r[3].strip().isdigit()]
    pool_rows = [r for r in rows[pool + 2:] if r and r[0].strip().isdigit()]
    return ad, pool_rows


def counts(rows, col, blank="(not coded)"):
    return dict(collections.Counter((r[col] or blank) for r in rows))


def section(title):
    print("\n" + "=" * 8, title)


def main():
    ad, pool = load_export()
    section("SAMPLE SIZE")
    print("ads in Ad Log:", len(ad))
    print({g: sum(r[C["game"]] == g for r in ad) for g in GAMES})

    section("PER GAME (sample)")
    for g in GAMES:
        a = [r for r in ad if r[C["game"]] == g]
        days = [int(r[C["days"]]) for r in a if r[C["days"]].isdigit()]
        lens = sorted(int(r[C["length"]]) for r in a if r[C["length"]].isdigit())
        print(f"\n{g} ({STUDIO[g]}): n={len(a)}, active={sum(r[C['activity']] == 'Active' for r in a)}")
        print("  hook      :", counts(a, C["hook"]))
        print("  gameplay  :", counts(a, C["gameplay"]))
        print("  CTA       :", counts(a, C["cta"]))
        print("  landing   :", counts(a, C["landing"], "(not shown)"))
        print("  length    :", lens)
        print("  days run  :", sorted(days), "median", st.median(days))
        print("  headlines :", dict(collections.Counter(r[C["copy"]].split("|")[0].strip() for r in a if r[C["copy"]].strip())))

    section("ALL ADS")
    coded_h = [r for r in ad if r[C["hook"]]]
    coded_g = [r for r in ad if r[C["gameplay"]]]
    print("hook coded:", len(coded_h), "of", len(ad), counts(ad, C["hook"]))
    fail = sum(r[C["hook"]] == "Fail / mistake" for r in ad)
    print(f"Fail / mistake: {fail} of {len(coded_h)} = {fail / len(coded_h):.0%}; games with a Fail tag:",
          sorted({r[C['game']] for r in ad if r[C['hook']] == 'Fail / mistake'}))
    print("gameplay coded:", len(coded_g), counts(ad, C["gameplay"]))
    not_core = sum(bool(r[C["gameplay"]]) and r[C["gameplay"]] != "Real gameplay - core loop" for r in ad)
    print(f"not core loop: {not_core} of {len(coded_g)}")
    ftxt = [r for r in ad if "FAIL" in r[C["text"]].upper()]
    print("on-screen text contains FAIL:", len(ftxt), dict(collections.Counter(r[C['game']] for r in ftxt)))
    print("hook not coded:", [(r[C["game"]], r[C["id"]]) for r in ad if not r[C["hook"]]])
    print("landing not shown:", len([r for r in ad if not r[C["landing"]]]),
          dict(collections.Counter(r[C["game"]] for r in ad if not r[C["landing"]])))
    print("retag column filled:", sum(bool(r[C["retag"]].strip()) for r in ad))
    lens = collections.Counter(int(r[C["length"]]) for r in ad if r[C["length"]].isdigit())
    near30 = sum(v for k, v in lens.items() if 28 <= k <= 32)
    near60 = sum(v for k, v in lens.items() if 57 <= k <= 60)
    print(f"length near 30s (28-32): {near30}; near 60s (57-60): {near60}; together {near30 + near60} of {sum(lens.values())}")

    section("LONGEST-RUNNING ADS IN SAMPLE (>= 129 days)")
    for r in sorted(ad, key=lambda r: -int(r[C["days"]] or 0)):
        if r[C["days"]].isdigit() and int(r[C["days"]]) >= 129:
            print(r[C["game"]], r[C["id"]], r[C["activity"]], r[C["days"]], "|", r[C["hook"]], "|", r[C["gameplay"]])
    short = {g: max(int(r[C["days"]]) for r in ad if r[C["game"]] == g) for g in ("Match Villains", "Match Factory")}
    print("max days in sample:", short)

    section("LIBRARY PULL, 7 DEC 2026 (from data/library_pull_2026-12-07.csv)")
    pull = list(csv.DictReader(open(PULL, encoding="utf-8")))
    for p in pull:
        n, new = int(p["cards_loaded"]), int(p["started_since_2026-11-07"])
        short_share = int(p["len_le35s"]) / n
        long_share = int(p["len_36_65s"]) / n
        print(f"{p['game']:<22} active={n:<4} new={new:<4} share_new={new / n:.0%} "
              f"multi={int(p['multi_version_cards']) / n:.0%} <=35s={short_share:.0%} 36-65s={long_share:.0%} oldest={p['oldest_active_start']}")
        assert int(p["len_le35s"]) + int(p["len_36_65s"]) + int(p["len_gt65s"]) == n, p["game"]

    section("TOON BLAST US POOL, 23 NOV 2026 (tab 'Toon Blast US pool')")
    cut = dt.date(2026, 10, 24)
    print("ads in pool:", len(pool), "unique:", len({r[0] for r in pool}))
    print("started on/after 24 Oct:", sum(dt.date.fromisoformat(r[1]) >= cut for r in pool))
    plen = collections.Counter(r[2] for r in pool)
    print("length 30s:", plen["30"], "| 60s:", plen["60"], "| share <=35s:", f"{plen['30'] / len(pool):.0%}")
    print("landing not shown:", sum(not r[3] for r in pool))


if __name__ == "__main__":
    main()
