# Analysis Report: Retention Decline Investigation
**Generated:** 2026-03-05
**Dataset:** game-events (BigQuery: bi-recruitment-452004.da_mock_test_dataset)
**Confidence Grade:** B (findings validated, some data quirks noted)

## Executive Summary

D1 retention has declined from 60.2% to 54.2% over 10 weeks (Jul 28 - Oct 6, 2024 install cohorts), a **6.0 percentage point drop**. D7 retention shows a parallel decline from 38.0% to 33.4% (-4.6pp). The decline is **systemic** — present across all countries, all acquisition sources, and all app versions — but is amplified by two factors:

1. **Level 15 difficulty spike** in newer versions (fail rate jumped from 44.2% to 63.6%, +19.4pp)
2. **UA install volume decline** (from 14K/day peak to 3K/day), which may reflect budget cuts or natural decay

The data suggests a **game design issue compounded by UA mix shift**, not a single root cause.

## Key Findings

### Finding 1: Retention decline is broad-based, not segment-specific
- **D1 retention dropped in ALL top 10 countries** (range: -2.9pp Brazil to -4.5pp Mexico)
- **All acquisition networks declined** (Network A: -2.9pp, Network B: -1.4pp, Organic: -1.9pp)
- **All app versions show a downward trend** (v1.68: 59.1% → v1.91: 54.5%)
- This rules out a simple "one bad channel" or "one bad country" hypothesis

**Source:** tbl_installs + tbl_sessions, Jul 31 - Oct 15, 2024

### Finding 2: Level 15 is a major churn wall in newer versions
- Level 15 fail rate jumped from **44.2% → 63.6%** (+19.4pp) in versions 1.85-1.93 vs 1.68-1.76
- Level 9 also shows increased difficulty: **66.2% → 69.7%** (+3.5pp)
- Interestingly, many higher levels (14, 17-20) got *easier* — suggesting a level rebalance that overcorrected on level 15
- Players hitting a 64% fail rate at level 15 are likely churning before reaching monetization hooks

**Source:** tbl_level_status, action_type='_end', result='_win'/'_lose'

### Finding 3: Install volume declined sharply after August peak
- Daily installs peaked at ~14K/day in mid-August, declined to ~3K/day by mid-October
- DAU grew from 9K to 141K (Aug-Oct) due to cohort stacking, then started declining
- Lower install volumes may reflect UA budget cuts or campaign fatigue
- Smaller late cohorts have slightly different geo/source mix

**Source:** tbl_installs + tbl_sessions, daily aggregation

### Finding 4: Organic users have significantly lower retention
- Organic D1 retention: 44.6% (early) / 42.7% (late) — 12-15pp below paid channels
- As paid installs declined, organic share may have increased, pulling down blended retention
- Network A (79% of installs) declined from 59.4% to 56.5% D1

**Source:** tbl_installs (source_network) + tbl_sessions

### Finding 5: App version progression shows steady erosion
- v1.68 (59.1% D1) → v1.83 (56.5%) → v1.86 (55.1%) → v1.91 (54.5%) → v1.93 (46.1%)
- v1.93 has a very small cohort (6,453) and may be truncated
- The ~4pp drop from v1.68 to v1.86 across 100K+ user cohorts is statistically significant

**Source:** tbl_installs (version) + tbl_sessions

## Data Quality Notes
- `tbl_engagement_time`, `tbl_level_status`, `tbl_monetization` have max dates of 2041-04-21 — likely erroneous future-dated events. Analysis filtered to 2024 dates only.
- `tbl_level_status` enum values are lowercase with underscore prefix: `_start`, `_end`, `_revive`, `_win`, `_lose` (differs from definition doc)
- Install data ends Oct 15; session data extends to Oct 29 (allowing D14 retention for Oct 15 cohort)
- 61 duplicate installs (618,556 rows vs 618,495 distinct users) — negligible

## Segments Most Affected (D1 Retention Decline, Early → Late)
| Segment | Early D1 | Late D1 | Delta |
|---------|----------|---------|-------|
| Mexico | 53.4% | 48.9% | -4.5pp |
| India | 66.7% | 62.6% | -4.1pp |
| United Kingdom | 57.8% | 53.1% | -4.7pp |
| Poland | 59.4% | 55.2% | -4.2pp |
| France | 59.4% | 55.8% | -3.6pp |
| Egypt | 64.1% | 60.6% | -3.5pp |
| Germany | 60.6% | 57.4% | -3.2pp |
| Russia | 60.5% | 57.5% | -3.0pp |
| Network A | 59.4% | 56.5% | -2.9pp |
| Brazil | 51.5% | 48.6% | -2.9pp |

## Recommendations (ordered by confidence)

### High Confidence
1. **Rebalance Level 15 difficulty** — The 63.6% fail rate is a churn wall. Reduce difficulty to match the ~44% fail rate of earlier versions. Monitor D7 retention of players who reach level 15.

### Medium Confidence
2. **Investigate v1.93 retention cliff** — The 46.1% D1 is a sharp drop from v1.91's 54.5%. Check for bugs or UI changes specific to this version.
3. **Review UA channel allocation** — Install volume dropped from 14K to 3K/day. If this is intentional budget optimization, ensure the remaining spend targets highest-retention segments.

### Low Confidence
4. **Monitor organic share as installs decline** — Organic retention is 12-15pp lower than paid. If organic share is growing as paid declines, blended retention will naturally fall.
